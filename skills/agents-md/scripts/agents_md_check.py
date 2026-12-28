#!/usr/bin/env python3
"""Measure and audit an AGENTS.md file and its harness mirrors.

Reports byte and line counts, the heading map, referenced `just <recipe>`
commands checked against a nearby justfile, referenced repo-relative paths,
the mirror status of CLAUDE.md, .github/copilot-instructions.md, and
GEMINI.md relative to the canonical AGENTS.md, and whether a CLAUDE.md file
stops Claude Code from reading AGENTS.md.

Caps: OpenAI Codex concatenates AGENTS.md files from the repository root down
to the working directory. It stops adding files when the combined size
reaches 32 KiB, so the files nearest the working directory drop first (see
references/harness-matrix.md). The script sums every root-to-directory chain
that ends at or below the checked file and applies the cap to the largest
one. A line count over ~200 is a soft readability flag, not a hard cap.

Root discovery and skip rules match Codex:
- The root is the nearest directory at or above the checked file that
  contains `.git`. With no `.git`, each chain is the checked file only.
- Per directory, `AGENTS.override.md` counts when present, else `AGENTS.md`.
- Sizes are raw on-disk bytes, so CRLF line endings count in full.
- The walk skips dot directories, `node_modules`, broken symlinks, and any
  subdirectory that contains its own `.git` (a nested project root).

Claude Code shadow: by default, Claude Code reads AGENTS.md only when no
CLAUDE.md, .claude/CLAUDE.md, or CLAUDE.local.md exists in the working
directory or above it. The script looks for those files from the checked
file's directory up to the root. A file delivers AGENTS.md when it imports it
with `@path` (up to four hops, outside code spans and fences), links to it as
a symlink, or holds the same text. External or unreadable Claude files and
imports are not verified. When no file delivers AGENTS.md, `claude_shadow`
is "project" (a CLAUDE.md or .claude/CLAUDE.md exists) or "local" (only a
personal CLAUDE.local.md exists). The script cannot see the Project
instructions setting, so "local" is a warning, not a failure.

Decision records: the script looks in the directory of the checked file for
docs/adr, docs/adrs, docs/decisions, doc/adr, adr, and decisions. It lists
each one that is a directory in `decision_dirs`. When one exists and
AGENTS.md has no pointer to any of them, `decision_pointer_missing` is true
and the script prints `WARN decision records`. A pointer is a backticked
path that contains a slash, or a Markdown link target, that equals such a
directory or lies under it. The path is relative to the directory of the
checked file. This is a warning and never changes the exit code. The script
does not report on the wording of a rule.

Exit 0 when every chain is under the byte cap, no mirror has diverged, every
referenced recipe and path exists, and `claude_shadow` is not "project".
Exit 1 on a cap breach, on any drift (diverged mirror, missing recipe, or
missing path), on a "project" shadow, or when the file does not exist.
`--json` prints the report dict: path, bytes, chain_bytes, chain_dir
(relative to the root), root_marker, lines, byte_cap, cap_breach, near_cap,
line_warn, headings, justfile, referenced_just_recipes, missing_recipes,
referenced_paths, missing_paths, mirrors, diverged_mirrors, drift,
claude_files (relative to the root), claude_shadow, claude_unverified,
decision_dirs, and decision_pointer_missing.
`--self-test` runs embedded fixtures instead of scanning a tree.
"""
from __future__ import annotations

import argparse
import json
import os
import posixpath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from contextlib import redirect_stderr, redirect_stdout
from functools import cache
from io import StringIO
from pathlib import Path
from typing import Any

BYTE_CAP = 32 * 1024
NEAR_CAP_RATIO = 0.9
LINE_WARN = 200
INSTRUCTION_NAMES = ("AGENTS.override.md", "AGENTS.md")
MIRROR_NAMES = ("CLAUDE.md", ".github/copilot-instructions.md", "GEMINI.md")
CLAUDE_PROJECT_NAMES = ("CLAUDE.md", ".claude/CLAUDE.md")
CLAUDE_NAMES = (*CLAUDE_PROJECT_NAMES, "CLAUDE.local.md")
IMPORT_MAX_HOPS = 4
QUOTE_PREFIX_RE = re.compile(r"^(?: {0,3}>[ \t]?)*")
FENCE_RE = re.compile(r"^ {0,3}(````*|~~~~*)(.*)$")
CODE_SPAN_RE = re.compile(r"(?<![`\\])(`+)(?!`)(?:(?!\n[ \t]*\n).)*?(?<!`)\1(?!`)", re.DOTALL)
IMPORT_RE = re.compile(r"(?<![\w@`])@((?:\\ |[^\s`])+)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$", re.MULTILINE)
BACKTICK_RE = re.compile(r"`([^`\n]+)`")
JUST_RECIPE_RE = re.compile(r"^just\s+([A-Za-z_][\w-]*)")
PATH_LIKE_RE = re.compile(r"^[.\w][\w./-]*/[\w./-]*$")
RECIPE_LINE_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*$")
DECISION_DIR_NAMES = ("docs/adr", "docs/adrs", "docs/decisions", "doc/adr", "adr", "decisions")
LINK_TARGET_RE = re.compile(r"\]\(\s*<?([^)\s>]+)")
LINK_DEFINITION_RE = re.compile(r"^ {0,3}\[[^\]\n]+\]:[ \t]*(?:\n[ \t]*)?<?([^\s>]+)>?[ \t]*(?:$|[\"'(])", re.MULTILINE)
LINK_ESCAPE_RE = re.compile(r"\\([!-/:-@\[-`{-~])")


def _find_justfile(start: Path) -> Path | None:
    for directory in [start, *start.parents]:
        for name in ("justfile", "Justfile"):
            candidate = directory / name
            if candidate.is_file():
                return candidate
    return None


def _repo_root(start: Path, *, ceiling: Path | None = None) -> Path | None:
    for directory in [start, *start.parents]:
        if (directory / ".git").exists():
            return directory
        if directory == ceiling:
            break
    return None


def _instruction_bytes(directory: Path) -> int:
    for name in INSTRUCTION_NAMES:
        candidate = directory / name
        if candidate.is_file():
            return candidate.stat().st_size
    return 0


def _largest_chain(agents_path: Path, own_bytes: int, *, ceiling: Path | None = None) -> tuple[int, str, bool]:
    base = agents_path.parent.resolve()
    base_bytes = _instruction_bytes(base) or own_bytes
    root = _repo_root(base, ceiling=ceiling.resolve() if ceiling else None)
    if root is None:
        return base_bytes, ".", False
    prefix = sum(_instruction_bytes(d) for d in base.parents if d.is_relative_to(root))
    totals = {base: prefix + base_bytes}
    best_bytes, best_dir = totals[base], base
    for dirpath, dirnames, filenames in os.walk(base):
        directory = Path(dirpath)
        dirnames[:] = [
            d for d in dirnames
            if not d.startswith(".") and d != "node_modules" and not (directory / d / ".git").exists()
        ]
        if directory == base:
            continue
        total = totals[directory.parent]
        if any(name in filenames for name in INSTRUCTION_NAMES):
            total += _instruction_bytes(directory)
        totals[directory] = total
        if total > best_bytes:
            best_bytes, best_dir = total, directory
    return best_bytes, best_dir.relative_to(root).as_posix(), True


def _justfile_recipes(justfile: Path) -> set[str]:
    if shutil.which("just"):
        try:
            result = subprocess.run(
                ["just", "--justfile", str(justfile), "--summary"],
                capture_output=True, text=True, timeout=10, check=True,
            )
            names = result.stdout.split()
            if names:
                return set(names)
        except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
            pass
    recipes: set[str] = set()
    for line in justfile.read_text(encoding="utf-8").splitlines():
        if not line or line[0] in " \t#[@":
            continue
        if ":" not in line:
            continue
        head, _sep, rest = line.partition(":")
        if rest.startswith("="):
            continue
        tokens = head.split()
        if tokens and RECIPE_LINE_RE.match(tokens[0]):
            recipes.add(tokens[0])
    return recipes


def _headings(text: str) -> list[dict[str, Any]]:
    return [{"level": len(m.group(1)), "text": m.group(2).strip()} for m in HEADING_RE.finditer(text)]


def _referenced_just_recipes(text: str) -> list[str]:
    recipes = []
    for span in BACKTICK_RE.findall(text):
        match = JUST_RECIPE_RE.match(span.strip())
        if match:
            recipes.append(match.group(1))
    return recipes


def _referenced_paths(text: str) -> list[str]:
    paths = []
    for span in BACKTICK_RE.findall(text):
        candidate = span.strip()
        if candidate.startswith(("http://", "https://", "just ")):
            continue
        if PATH_LIKE_RE.match(candidate):
            paths.append(candidate)
    return paths


def _is_dir(path: Path) -> bool:
    try:
        return path.is_dir()
    except OSError:
        return False


def _decision_records(base: Path, text: str) -> tuple[list[str], bool]:
    """Return the decision directories beside AGENTS.md and whether it names none of them."""
    dirs = [name for name in DECISION_DIR_NAMES if _is_dir(base / name)]
    if not dirs:
        return dirs, False
    # CODE_SPAN_RE reads multi-backtick spans, and BACKTICK_RE reads a span that a stray backtick hides from it.
    spans = {match.group(0).strip("`").strip() for match in CODE_SPAN_RE.finditer(text)}
    spans.update(span.strip() for span in BACKTICK_RE.findall(text))
    # A link destination can escape punctuation with a backslash. A code span is literal.
    links = (LINK_ESCAPE_RE.sub(r"\1", target) for target in (*LINK_TARGET_RE.findall(text), *LINK_DEFINITION_RE.findall(text)))
    targets = (*(span for span in spans if "/" in span), *links)
    pointers = {posixpath.normpath(target.split("#", 1)[0]) for target in targets}
    named = any(pointer == name or pointer.startswith(f"{name}/") for pointer in pointers for name in dirs)
    return dirs, not named


def _mirror_status(agents_text: str, mirror_path: Path) -> str:
    if not mirror_path.is_file():
        return "absent"
    text = mirror_path.read_text(encoding="utf-8")
    stripped = text.strip()
    if stripped == "@AGENTS.md":
        return "pointer"
    if len(stripped) <= 200 and "AGENTS.md" in stripped and stripped != agents_text.strip():
        return "pointer"
    if text == agents_text:
        return "mirror"
    return "diverged"


def _import_references(text: str) -> list[str]:
    prose: list[str] = []
    fence = ""
    fence_depth = 0
    for line in text.splitlines(keepends=True):
        quote_prefix = QUOTE_PREFIX_RE.match(line)
        prefix = quote_prefix[0] if quote_prefix else ""
        depth = prefix.count(">")
        match = FENCE_RE.match(line[len(prefix):])
        if fence and depth < fence_depth:
            fence = ""
        if fence:
            if match and depth == fence_depth:
                marker, rest = match.groups()
                if marker[0] == fence[0] and len(marker) >= len(fence) and not rest.strip():
                    fence = ""
            continue
        if match:
            marker, rest = match.groups()
            if marker[0] == "~" or marker[0] not in rest:
                fence = marker
                fence_depth = depth
                prose.append("\n")
                continue
        prose.append(line)
    references = IMPORT_RE.findall(CODE_SPAN_RE.sub(" ", "".join(prose)))
    return list(dict.fromkeys(raw.replace("\\ ", " ") for raw in references))


def _claude_shadow(
    agents_path: Path, agents_text: str, *, ceiling: Path | None = None,
) -> tuple[list[str], str | None, bool, str]:
    base = agents_path.parent.resolve()
    root = _repo_root(base, ceiling=ceiling.resolve() if ceiling else None) or base
    target = agents_path.resolve()
    unverified = False

    @cache
    def resolve_file(path: Path) -> tuple[tuple[Path, Path] | None, bool]:
        # Distinguish absent candidates from candidates we cannot verify.
        nonlocal unverified
        try:
            resolved = path.resolve()
            if resolved.is_relative_to(root):
                if not stat.S_ISREG(path.stat().st_mode):
                    return None, False
                # Relative imports use the candidate's directory, not its symlink target's.
                return (path.parent.resolve(), resolved), True
        except (FileNotFoundError, NotADirectoryError):
            return None, False
        except (OSError, RuntimeError, ValueError):
            pass
        unverified = True
        return None, True

    @cache
    def read(path: Path) -> str | None:
        nonlocal unverified
        try:
            return path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            unverified = True
            return None

    @cache
    def imports(directory: Path, resolved: Path, hops: int) -> bool:
        nonlocal unverified
        text = read(resolved)
        if text is None:
            return False
        delivered = False
        for reference in _import_references(text):
            if reference.startswith("~"):
                unverified = True
                continue
            source, _ = resolve_file(directory / reference)
            if source is not None and not delivered:
                parent, path = source
                delivered = path == target or (hops > 1 and imports(parent, path, hops - 1))
        return delivered

    names: list[str] = []
    project = delivered = False
    mirror = "absent"
    for directory in [base, *base.parents]:
        if not directory.is_relative_to(root):
            break
        for name in CLAUDE_NAMES:
            candidate = directory / name
            source, present = resolve_file(candidate)
            if not present:
                continue
            names.append(candidate.relative_to(root).as_posix())
            project |= name in CLAUDE_PROJECT_NAMES
            is_mirror = candidate == base / "CLAUDE.md"
            if delivered and not is_mirror:
                continue
            status = "diverged"
            if source is not None:
                parent, path = source
                if path == target:
                    status = "pointer"
                elif read(path) == agents_text:
                    status = "mirror"
                elif imports(parent, path, IMPORT_MAX_HOPS):
                    status = "pointer"
            if is_mirror:
                mirror = status
            delivered |= status != "diverged"
    shadow = None if delivered or not names else "project" if project else "local"
    return names, shadow, unverified, mirror


def _missing_agents_hint(agents_path: Path) -> str | None:
    found = []
    for name in CLAUDE_PROJECT_NAMES:
        try:
            if (agents_path.parent / name).is_file():
                found.append(name)
        except OSError:
            continue
    if not found:
        return None
    return (
        f"{' and '.join(found)} found without {agents_path.name}: Codex does not load CLAUDE.md by default; "
        "it can still load an override or inherited instructions"
    )


def _failed(report: dict[str, Any]) -> bool:
    return bool(report["cap_breach"] or report["drift"] or report["claude_shadow"] == "project")


def check(agents_path: Path, *, ceiling: Path | None = None) -> dict[str, Any]:
    text = agents_path.read_text(encoding="utf-8")
    raw_bytes = agents_path.stat().st_size
    lines = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
    base = agents_path.parent

    justfile = _find_justfile(base)
    known_recipes = _justfile_recipes(justfile) if justfile else set()
    referenced_recipes = _referenced_just_recipes(text)
    missing_recipes = sorted({r for r in referenced_recipes if r not in known_recipes}) if justfile else sorted(set(referenced_recipes))

    referenced_paths = _referenced_paths(text)
    missing_paths = sorted({p for p in referenced_paths if not (base / p).exists()})
    decision_dirs, decision_pointer_missing = _decision_records(base, text)

    claude_files, claude_shadow, claude_unverified, claude_mirror = _claude_shadow(agents_path, text, ceiling=ceiling)
    mirrors = {name: claude_mirror if name == "CLAUDE.md" else _mirror_status(text, base / name) for name in MIRROR_NAMES}
    diverged = sorted(name for name, status in mirrors.items() if status == "diverged")

    chain_bytes, chain_dir, root_marker = _largest_chain(agents_path, raw_bytes, ceiling=ceiling)
    cap_breach = chain_bytes > BYTE_CAP
    near_cap = chain_bytes > BYTE_CAP * NEAR_CAP_RATIO
    line_warn = lines > LINE_WARN

    return {
        "path": str(agents_path),
        "bytes": raw_bytes,
        "chain_bytes": chain_bytes,
        "chain_dir": chain_dir,
        "root_marker": root_marker,
        "lines": lines,
        "byte_cap": BYTE_CAP,
        "cap_breach": cap_breach,
        "near_cap": near_cap,
        "line_warn": line_warn,
        "headings": _headings(text),
        "justfile": str(justfile) if justfile else None,
        "referenced_just_recipes": referenced_recipes,
        "missing_recipes": missing_recipes,
        "referenced_paths": referenced_paths,
        "missing_paths": missing_paths,
        "mirrors": mirrors,
        "diverged_mirrors": diverged,
        "drift": bool(diverged) or bool(missing_recipes) or bool(missing_paths),
        "claude_files": claude_files,
        "claude_shadow": claude_shadow,
        "claude_unverified": claude_unverified,
        "decision_dirs": decision_dirs,
        "decision_pointer_missing": decision_pointer_missing,
    }


def _print_report(report: dict[str, Any]) -> None:
    print(f"{report['path']}: {report['bytes']} bytes, {report['lines']} lines")
    if report["chain_bytes"] != report["bytes"]:
        start = "repository root" if report["root_marker"] else "file directory"
        print(f"Combined chain: {report['chain_bytes']} bytes ({start} to {report['chain_dir']})")
    if report["cap_breach"]:
        print(f"FAIL cap breach: {report['chain_bytes']} bytes exceeds the {report['byte_cap']} byte (32 KiB) Codex combined cap")
    elif report["near_cap"]:
        print(f"WARN near cap: {report['chain_bytes']} of {report['byte_cap']} bytes")
    if report["line_warn"]:
        print(f"WARN {report['lines']} lines exceeds the ~200 line soft ceiling")
    print("Headings:")
    for heading in report["headings"]:
        print(f"  {'#' * heading['level']} {heading['text']}")
    if report["justfile"]:
        print(f"Justfile: {report['justfile']}")
    else:
        print("Justfile: not found")
    if report["missing_recipes"]:
        print(f"FAIL missing just recipes: {', '.join(report['missing_recipes'])}")
    if report["missing_paths"]:
        print(f"FAIL missing referenced paths: {', '.join(report['missing_paths'])}")
    print("Mirrors:")
    for name, status in report["mirrors"].items():
        print(f"  {name}: {status}")
    if report["diverged_mirrors"]:
        print(f"FAIL diverged mirrors: {', '.join(report['diverged_mirrors'])}")
    if report["claude_shadow"]:
        level = "FAIL" if report["claude_shadow"] == "project" else "WARN"
        print(
            f"{level} Claude Code: could not verify delivery of this AGENTS.md from {', '.join(report['claude_files'])}. "
            "Use `@path` relative to the importing file; a Markdown link is not an import."
        )
    if report["claude_unverified"]:
        print("WARN Claude delivery not verified for one or more external or unreadable files or imports")
    if report["decision_pointer_missing"]:
        print(f"WARN decision records in {', '.join(report['decision_dirs'])}: AGENTS.md names none")
    if _failed(report):
        print("RESULT: FAIL")
    else:
        print("RESULT: OK")


def _write_fixture(root: Path, name: str, content: str) -> Path:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def self_test() -> int:
    failures: list[str] = []

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write_fixture(root, "justfile", "build:\n\techo build\ntest:\n\techo test\n")
        agents = _write_fixture(
            root, "AGENTS.md",
            "# Agent Instructions\n\nRun `just build` then `just test`.\nSee `README.md`.\n",
        )
        _write_fixture(root, "README.md", "catalog\n")
        report = check(agents, ceiling=root)
        if report["cap_breach"] or report["drift"] or report["missing_recipes"] or report["missing_paths"]:
            failures.append(f"clean fixture: expected pass, got {report}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write_fixture(root, "justfile", "build:\n\techo build\n")
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n\nRun `just deploy`.\n")
        report = check(agents, ceiling=root)
        if "deploy" not in report["missing_recipes"] or not report["drift"]:
            failures.append(f"missing recipe: expected drift, got {report}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n\nSee `docs/missing.md`.\n")
        report = check(agents, ceiling=root)
        if "docs/missing.md" not in report["missing_paths"] or not report["drift"]:
            failures.append(f"missing path: expected drift, got {report}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n\nShort file.\n")
        _write_fixture(root, "CLAUDE.md", "@AGENTS.md\n")
        report = check(agents, ceiling=root)
        if report["mirrors"]["CLAUDE.md"] != "pointer" or report["drift"]:
            failures.append(f"pointer mirror: expected pointer, got {report['mirrors']}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        agents_text = "# Agents\n\nCanonical rules.\n"
        agents = _write_fixture(root, "AGENTS.md", agents_text)
        _write_fixture(root, "GEMINI.md", agents_text)
        report = check(agents, ceiling=root)
        if report["mirrors"]["GEMINI.md"] != "mirror" or report["drift"]:
            failures.append(f"identical mirror: expected mirror, got {report['mirrors']}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n\nCanonical rules.\n")
        _write_fixture(root, ".github/copilot-instructions.md", "# Agents\n\nDifferent rules entirely.\n")
        report = check(agents, ceiling=root)
        if report["mirrors"][".github/copilot-instructions.md"] != "diverged" or not report["drift"]:
            failures.append(f"diverged mirror: expected diverged, got {report['mirrors']}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n\n" + ("x" * (BYTE_CAP + 100)) + "\n")
        report = check(agents, ceiling=root)
        if not report["cap_breach"]:
            failures.append("cap breach: expected cap_breach True for oversized file")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n\n" + "line\n" * (LINE_WARN + 5))
        report = check(agents, ceiling=root)
        if not report["line_warn"] or report["cap_breach"]:
            failures.append(f"line warn: expected line_warn True, got {report['lines']} lines")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        half = "# Agents\n\n" + ("x" * (20 * 1024)) + "\n"
        agents = _write_fixture(root, "AGENTS.md", half)
        nested = _write_fixture(root, "pkg/AGENTS.md", half)
        report = check(agents, ceiling=root)
        if report["bytes"] > BYTE_CAP or not report["cap_breach"] or report["chain_bytes"] <= BYTE_CAP:
            failures.append(f"combined chain from root: expected cap_breach True, got {report['chain_bytes']} bytes")
        if report["chain_dir"] != "pkg" or not report["root_marker"]:
            failures.append(f"combined chain from root: expected chain_dir pkg, got {report['chain_dir']}")
        report = check(nested, ceiling=root)
        if not report["cap_breach"] or report["chain_dir"] != "pkg":
            failures.append(f"combined chain from nested: expected cap_breach True, got {report['chain_bytes']} bytes")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        _write_fixture(root, "AGENTS.md", "r" * 10)
        _write_fixture(root, "a/AGENTS.md", "a" * 20000)
        _write_fixture(root, "b/AGENTS.md", "b" * 25600)
        report = check(root / "AGENTS.md", ceiling=root)
        if report["chain_bytes"] != 25610 or report["chain_dir"] != "b" or report["cap_breach"]:
            failures.append(f"sibling subtrees: expected 25610 at b, got {report['chain_bytes']} at {report['chain_dir']}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        agents = root / "AGENTS.md"
        agents.write_bytes(b"line\r\n" * 6000)
        report = check(agents, ceiling=root)
        if report["bytes"] != 36000 or not report["cap_breach"]:
            failures.append(f"CRLF raw bytes: expected 36000 and cap_breach, got {report['bytes']}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        half = "x" * (20 * 1024)
        agents = _write_fixture(root, "AGENTS.md", half)
        _write_fixture(root, "ext/lib/AGENTS.md", half)
        (root / "ext/lib/.git").mkdir()
        report = check(agents, ceiling=root)
        if report["cap_breach"] or report["chain_bytes"] != report["bytes"]:
            failures.append(f"nested .git boundary: expected no breach, got {report['chain_bytes']} at {report['chain_dir']}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        half = "x" * (20 * 1024)
        agents = _write_fixture(root, "AGENTS.md", half)
        _write_fixture(root, "pkg/AGENTS.md", half)
        report = check(agents, ceiling=root)
        if report["cap_breach"] or report["chain_bytes"] != report["bytes"] or report["root_marker"]:
            failures.append(f"no root marker: expected one-file chain, got {report['chain_bytes']} bytes")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n")
        (root / "pkg").mkdir()
        (root / "pkg/AGENTS.md").symlink_to(root / "missing.md")
        report = check(agents, ceiling=root)
        if report["chain_bytes"] != report["bytes"]:
            failures.append(f"broken symlink: expected one-file chain, got {report['chain_bytes']} bytes")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n")
        _write_fixture(root, "pkg/AGENTS.md", "# Pkg\n")
        _write_fixture(root, "pkg/AGENTS.override.md", "x" * (40 * 1024))
        report = check(agents, ceiling=root)
        if not report["cap_breach"] or report["chain_dir"] != "pkg":
            failures.append(f"override file: expected breach at pkg, got {report['chain_bytes']} at {report['chain_dir']}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n")
        _write_fixture(root, "node_modules/dep/AGENTS.md", "x" * (40 * 1024))
        _write_fixture(root, ".cache/AGENTS.md", "x" * (40 * 1024))
        report = check(agents, ceiling=root)
        if report["cap_breach"] or report["chain_dir"] != ".":
            failures.append(f"skip rules: expected no breach at root, got {report['chain_bytes']} at {report['chain_dir']}")

    with tempfile.TemporaryDirectory() as tmp:
        outer = Path(tmp)
        (outer / ".git").mkdir()
        root = outer / "fixture"
        half = "x" * (20 * 1024)
        agents = _write_fixture(root, "AGENTS.md", half)
        _write_fixture(root, "pkg/AGENTS.md", half)
        report = check(agents, ceiling=root)
        if report["cap_breach"] or report["chain_bytes"] != report["bytes"] or report["root_marker"]:
            failures.append(f"ceiling above outer .git: expected one-file chain, got {report['chain_bytes']} bytes")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n\nCanonical rules.\n")
        report = check(agents, ceiling=root)
        if report["claude_files"] or report["claude_shadow"] is not None or _failed(report):
            failures.append(f"no CLAUDE.md: expected no shadow, got {report['claude_files']} {report['claude_shadow']}")
        local = _write_fixture(root, "CLAUDE.local.md", "# My notes\n\nUse the staging sandbox.\n")
        report = check(agents, ceiling=root)
        if report["claude_shadow"] != "local" or report["claude_files"] != ["CLAUDE.local.md"] or _failed(report):
            failures.append(f"local shadow: expected a local warning without failure, got {report['claude_shadow']}")
        local.write_text("@AGENTS.md\n\n# My notes\n", encoding="utf-8")
        report = check(agents, ceiling=root)
        if report["claude_shadow"] is not None:
            failures.append(f"local import: expected no shadow, got {report['claude_shadow']}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n\nCanonical rules.\n")
        claude = _write_fixture(root, "CLAUDE.md", "See [AGENTS.md](AGENTS.md) for the rules.\n")
        report = check(agents, ceiling=root)
        if report["claude_shadow"] != "project" or not _failed(report):
            failures.append(f"link pointer: expected a project shadow failure, got {report['claude_shadow']}")
        claude.write_text("Write `@AGENTS.md` to import it.\n\n```text\n@AGENTS.md\n```\n", encoding="utf-8")
        report = check(agents, ceiling=root)
        if report["claude_shadow"] != "project":
            failures.append(f"import in code: expected a project shadow, got {report['claude_shadow']}")
        claude.write_text("@AGENTS.md\n\n## Claude Code\n\nUse plan mode.\n", encoding="utf-8")
        report = check(agents, ceiling=root)
        if report["claude_shadow"] is not None:
            failures.append(f"import with extras: expected no shadow, got {report['claude_shadow']}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        _write_fixture(root, "AGENTS.md", "# Agents\n")
        _write_fixture(root, "CLAUDE.md", "@AGENTS.md\n")
        nested = _write_fixture(root, "pkg/AGENTS.md", "# Pkg\n")
        report = check(nested, ceiling=root)
        if report["claude_shadow"] != "project" or report["claude_files"] != ["CLAUDE.md"]:
            failures.append(f"nested shadow: expected the root CLAUDE.md to shadow pkg, got {report['claude_files']}")
        _write_fixture(root, "pkg/CLAUDE.md", "@AGENTS.md\n")
        report = check(nested, ceiling=root)
        if report["claude_shadow"] is not None:
            failures.append(f"nested import: expected no shadow, got {report['claude_shadow']}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n")
        _write_fixture(root, ".claude/CLAUDE.md", "@../docs/agent.md\n")
        _write_fixture(root, "docs/agent.md", "@../AGENTS.md\n")
        report = check(agents, ceiling=root)
        if report["claude_shadow"] is not None or report["claude_files"] != [".claude/CLAUDE.md"]:
            failures.append(f"chained import: expected no shadow, got {report['claude_shadow']}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n")
        (root / "CLAUDE.md").symlink_to(agents)
        report = check(agents, ceiling=root)
        if report["claude_shadow"] is not None or _failed(report):
            failures.append(f"symlinked CLAUDE.md: expected no shadow, got {report['claude_shadow']}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        if _missing_agents_hint(root / "AGENTS.md") is not None:
            failures.append("missing AGENTS.md: expected no hint without CLAUDE.md")
        _write_fixture(root, "CLAUDE.md", "# Claude\n\nRun the tests.\n")
        hint = _missing_agents_hint(root / "AGENTS.md")
        if hint is None or "CLAUDE.md" not in hint:
            failures.append(f"CLAUDE.md only: expected a hint that names CLAUDE.md, got {hint}")

    # Check the CLI's exit decision and diagnostics, not only the shadow flag.
    def cli(agents: Path, *args: str) -> tuple[int, str, str]:
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            try:
                status = main([str(agents), *args])
            except (OSError, RuntimeError, UnicodeError) as exc:
                return -1, "", type(exc).__name__
        return status, out.getvalue(), err.getvalue()

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n\nCanonical rules.\n")
        local = _write_fixture(root, "CLAUDE.local.md", "# Private fixture\n")
        status, out, err = cli(agents)
        if status != 0 or "WARN Claude Code" not in out or "# Private fixture" in out or err:
            failures.append("CLI personal-only: expected exit 0 and a warning without personal content")
        claude = _write_fixture(root, "CLAUDE.md", "See [AGENTS.md](AGENTS.md).\n")
        status, out, err = cli(agents)
        if status != 1 or "FAIL Claude Code" not in out or err:
            failures.append("CLI link-only: expected exit 1 and a Claude shadow failure")
        _write_fixture(root, "missing/AGENTS.override.md", "# Override rules\n")
        _write_fixture(root, "missing/CLAUDE.md", "# Claude rules\n")
        inaccessible = root / "missing/.claude"
        inaccessible.mkdir(mode=0)
        try:
            status, out, err = cli(root / "missing/AGENTS.md")
        finally:
            inaccessible.chmod(0o700)
        if status != 1 or out or "ERROR:" not in err or "Codex does not load CLAUDE.md by default" not in err or "override" not in err:
            failures.append("CLI missing file: expected exit 1 and a qualified hint despite inaccessible .claude")
        claude.write_text(agents.read_text(encoding="utf-8"), encoding="utf-8")
        status, out, err = cli(agents, "--json")
        report = json.loads(out) if out else {}
        if status != 0 or err or report.get("claude_shadow", "missing") is not None or report.get("mirrors", {}).get("CLAUDE.md") != "mirror":
            failures.append("CLI identical copy: expected exit 0 without a shadow and mirror status")
        _write_fixture(root, "docs/rules.md", "@../AGENTS.md\n")
        for label, content in [
            ("root chain", "@docs/rules.md\n"),
            ("long root import", "@AGENTS.md\n\n" + "Extra Claude rules. " * 20 + "\n"),
        ]:
            claude.write_text(content, encoding="utf-8")
            status, out, err = cli(agents, "--json")
            report = json.loads(out) if out else {}
            if status != 0 or report.get("mirrors", {}).get("CLAUDE.md") != "pointer" or err:
                failures.append(f"CLI {label}: expected exit 0 without mirror drift")
        _write_fixture(root, "GEMINI.md", "# Other rules\n")
        if cli(agents)[0] != 1:
            failures.append("CLI unrelated mirror: expected exit 1 despite valid Claude delivery")
        local.write_text("@AGENTS.md\n", encoding="utf-8")
        claude.write_text("# Other rules\n", encoding="utf-8")
        status, out, err = cli(agents, "--json")
        report = json.loads(out) if out else {}
        if status != 1 or report.get("claude_shadow") is not None or "CLAUDE.md" not in report.get("diverged_mirrors", []):
            failures.append("CLI root mirror: local delivery must not hide root mirror drift")

        nested = _write_fixture(root, "pkg/AGENTS.md", "# Package rules\n")
        claude.write_text("@AGENTS.md\n", encoding="utf-8")
        status, out, err = cli(nested)
        if status != 1 or err or "Use `@path` relative to the importing file" not in out:
            failures.append("CLI ancestor shadow: expected import guidance relative to the importing file")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n")
        _write_fixture(root, "Design Docs/rules.md", "@../AGENTS.md\n")
        _write_fixture(root, "Design", "@AGENTS.md\n")
        for label, content, expected in [
            ("double backticks", "Example: ``@../AGENTS.md``\n", 1),
            ("multiline span", "Example: ``literal `tick`\n@../AGENTS.md\n``\n", 1),
            ("real after fence", "  ~~~\nexample\n  ~~~\n@../AGENTS.md\n", 0),
            ("indented tilde fence", "   ~~~~ text\n~~~\n@../AGENTS.md\n  ~~~~~\n", 1),
            ("quoted tilde fence", "> ~~~~ text\n> ~~~\n> @../AGENTS.md\n> ~~~~~\n", 1),
            ("nested quoted backtick fence", "> > ````text\n> > ```\n> > @../AGENTS.md\n> > `````\n", 1),
            ("real after quoted fence", "> ~~~\n> example\n> ~~~\n@../AGENTS.md\n", 0),
            ("real after unterminated quote fence", "> ~~~\n> @../AGENTS.md\n@../AGENTS.md\n", 0),
            ("open fence", "   ~~~\n@../AGENTS.md\n", 1),
            ("unquoted import", "@../AGENTS.md\n", 0),
            ("escaped space", "@../Design\\ Docs/rules.md\n", 0),
            ("escaped missing path", "@../Design\\ Missing/rules.md\n", 1),
            ("ordinary separator", "@../Design extra text\n", 0),
        ]:
            _write_fixture(root, ".claude/CLAUDE.md", content)
            if cli(agents)[0] != expected:
                failures.append(f"CLI {label}: expected exit {expected}")
        for source, dest in [("CLAUDE.md", "one.md"), ("one.md", "two.md"), ("two.md", "three.md")]:
            _write_fixture(root, source, f"@{dest}\n")
        _write_fixture(root, ".claude/CLAUDE.md", "# Other rules\n")
        _write_fixture(root, "three.md", "@AGENTS.md\n")
        if cli(agents)[0] != 0:
            failures.append("CLI four hops: expected verified delivery")
        _write_fixture(root, "three.md", "@four.md\n")
        _write_fixture(root, "four.md", "@AGENTS.md\n")
        if cli(agents)[0] != 1:
            failures.append("CLI five hops: expected a project shadow failure")
        _write_fixture(root, "CLAUDE.md", "@one.md\n@three.md\n")
        if cli(agents)[0] != 0:
            failures.append("CLI shorter route: an exhausted longer route must not hide delivery")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n")
        for i in range(5):
            (root / str(i)).mkdir()
        claude = _write_fixture(root, "CLAUDE.md", "".join(f"@{i}/../CLAUDE.md\n" for i in range(5)))
        if cli(agents)[0] != 1:
            failures.append("CLI alias cycle: expected a project shadow without a reachable import")

        rules = _write_fixture(root, "docs/notes/rules.md", "@../AGENTS.md\n")
        (root / "docs" / "0").mkdir()
        (root / "docs/0/rules.md").symlink_to(rules)
        (root / "1/rules.md").symlink_to(rules)
        claude.write_text("@docs/0/rules.md\n@1/rules.md\n", encoding="utf-8")
        if cli(agents)[0] != 0:
            failures.append("CLI file symlink aliases: expected imports relative to each symlink's location")

    with tempfile.TemporaryDirectory() as tmp:
        outer = Path(tmp)
        root = outer / "repo"
        root.mkdir()
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n")
        outside = _write_fixture(outer, "synthetic-private.md", f"@{agents}\nFixture-only text\n")
        (root / "outside.md").symlink_to(outside)
        loop = root / "loop.md"
        loop.symlink_to(loop)
        local = _write_fixture(root, "CLAUDE.local.md", "")
        for label, reference in [
            ("absolute", str(outside)),
            ("parent traversal", "../synthetic-private.md"),
            ("external symlink", "outside.md"),
            ("symlink loop", "loop.md"),
            ("home alias", "~unknown-user/notes.md"),
        ]:
            local.write_text(f"@{reference}\n", encoding="utf-8")
            status, out, err = cli(agents, "--json")
            report = json.loads(out) if out else {}
            if (status != 0 or err or reference in out or report.get("claude_shadow") != "local"
                    or report.get("claude_unverified") is not True):
                failures.append(f"CLI {label}: expected unverified local delivery without the import path")
        (root / "invalid.md").write_bytes(b"\xff")
        for label, content in [
            ("unreadable before delivery", "@invalid.md\n@AGENTS.md\n"),
            ("external after delivery", "@AGENTS.md\n@outside.md\n"),
        ]:
            local.write_text(content, encoding="utf-8")
            status, out, err = cli(agents, "--json")
            report = json.loads(out) if out else {}
            if status != 0 or err or report.get("claude_shadow") is not None or report.get("claude_unverified") is not True:
                failures.append(f"CLI {label}: expected verified delivery with an unverified import")
        local.write_text("# Private fixture\n", encoding="utf-8")
        (root / "CLAUDE.md").symlink_to(outside)
        status, out, err = cli(agents)
        if (status != 1 or err or str(outside) in out or "Fixture-only text" in out
                or "WARN Claude delivery not verified" not in out
                or "FAIL Claude Code: could not verify delivery" not in out):
            failures.append("CLI external root Claude symlink: expected an unverified delivery failure without private details")

    # Decision records: a WARN, never a failure, when a decision directory exists and AGENTS.md names none.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n\nKeep one rule.\n")
        _write_fixture(root, "docs/adr/0001-example.md", "# Example\n")
        report = check(agents, ceiling=root)
        if report.get("decision_dirs") != ["docs/adr"] or report.get("decision_pointer_missing") is not True or _failed(report):
            failures.append("decision records missing pointer: expected one directory, a missing pointer, and no failure")
        status, out, err = cli(agents)
        if status != 0 or err or out.count("WARN decision records") != 1 or not out.rstrip().endswith("RESULT: OK"):
            failures.append("CLI decision records missing pointer: expected one WARN line, RESULT: OK, and exit 0")
        for label, line in [
            ("backticked directory", "See `docs/adr/`."),
            ("backticked record", "Read `./docs/adr/0001-example.md` first."),
            ("Markdown link", "See the [decision records](docs/adr/#index)."),
        ]:
            agents.write_text(f"# Agents\n\n{line}\n", encoding="utf-8")
            status, out, err = cli(agents, "--json")
            report = json.loads(out) if out else {}
            if status != 0 or err or report.get("decision_dirs") != ["docs/adr"] or report.get("decision_pointer_missing") is not False:
                failures.append(f"CLI decision records {label}: expected a named pointer")
        if "WARN decision records" in cli(agents)[1]:
            failures.append("CLI decision records named pointer: expected no WARN line")
        _write_fixture(root, "decisions/0001-other.md", "# Other\n")
        report = check(agents, ceiling=root)
        if report.get("decision_dirs") != ["docs/adr", "decisions"] or report.get("decision_pointer_missing") is not False:
            failures.append("decision records two directories: expected both listed and one pointer to be enough")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n\nRecords are in `adr`.\n")
        _write_fixture(root, "adr/0001-example.md", "# Example\n")
        report = check(agents, ceiling=root)
        if report.get("decision_dirs") != ["adr"] or report.get("decision_pointer_missing") is not True or _failed(report):
            failures.append("decision records bare word: a backticked name without a slash is not a pointer")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n\nSee `docs/guide.md`.\n")
        _write_fixture(root, "docs/guide.md", "# Guide\n")
        _write_fixture(root, "adr", "A file, not a directory.\n")
        status, out, err = cli(agents, "--json")
        report = json.loads(out) if out else {}
        if status != 0 or err or report.get("decision_dirs") != [] or report.get("decision_pointer_missing") is not False:
            failures.append("CLI no decision directory: expected an empty list and no missing pointer")
        if "WARN decision records" in cli(agents)[1]:
            failures.append("CLI no decision directory: expected no WARN line")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        agents = _write_fixture(root, "AGENTS.md", "")
        _write_fixture(root, "docs/adr/0001-example.md", "# Example\n")
        if check(agents, ceiling=root).get("decision_pointer_missing") is not True:
            failures.append("decision records empty AGENTS.md: expected a missing pointer")
        for label, line, missing in [
            ("link with a title", 'See [records](docs/adr "Records").', False),
            ("link in angle brackets", "See [records](<docs/adr/>).", False),
            ("reference-style link", "See [records][adr].\n\n[adr]: docs/adr/", False),
            ("pointer after a double-backtick span", "Run ``x`` and then read `docs/adr/`.", False),
            ("backticked glob", "Records match `docs/adr/*.md`.", False),
            ("pointer after a stray backtick", "- Press the ` key to open the console.\n- Records are in `docs/adr/`.", False),
            ("link definition with a title", 'See [records][adr].\n\n[adr]: docs/adr/ "Records"', False),
            ("prose after a bracketed label", "[note]: docs/adr is where the owner writes.", True),
            ("link definition on the next line", "See [records][adr].\n\n[adr]:\n  docs/adr/", False),
            ("prose on the line after a label", "[note]:\ndocs/adr is where the owner writes.", True),
            ("escaped slash in a link", r"See [records](docs\/adr/).", False),
            ("escaped slash in a link definition", "See [records][adr].\n\n[adr]: docs\\/adr/", False),
            ("escaped slash in a code span", r"Records are in `docs\/adr/`.", True),
            ("prefix collision", "See [old](docs/adr-old/) and [other](docs/adrs/0001.md).", True),
            ("parent traversal out", "See [guide](docs/adr/../guide.md).", True),
            ("URL", "See [records](https://example.com/docs/adr).", True),
        ]:
            agents.write_text(f"# Agents\n\n{line}\n", encoding="utf-8")
            if check(agents, ceiling=root).get("decision_pointer_missing") is not missing:
                failures.append(f"decision records {label}: expected decision_pointer_missing {missing}")
        nested = _write_fixture(root, "pkg/AGENTS.md", "# Package\n")
        report = check(nested, ceiling=root)
        if report.get("decision_dirs") != [] or report.get("decision_pointer_missing") is not False:
            failures.append("decision records nested AGENTS.md: expected only its own directory to be searched")
        for name in ("decisions", "adr", "doc/adr", "docs/decisions", "docs/adrs"):
            (root / name).mkdir(parents=True)
        expected = ["docs/adr", "docs/adrs", "docs/decisions", "doc/adr", "adr", "decisions"]
        if check(agents, ceiling=root).get("decision_dirs") != expected:
            failures.append("decision records six directories: expected all listed in the documented order")

    # No repository marker, so only the decision record lookup reads below docs/.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        agents = _write_fixture(root, "AGENTS.md", "# Agents\n")
        (root / "docs").mkdir(mode=0)
        try:
            check(agents, ceiling=root)
        except OSError as exc:
            failures.append(f"decision records unreadable docs: check() raised {type(exc).__name__}")
        finally:
            (root / "docs").chmod(0o700)

    total = 96
    print(f"self-test: {total - len(failures)}/{total} passed")
    for failure in failures:
        print(f"FAIL {failure}", file=sys.stderr)
    return 0 if not failures else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("path", nargs="?", default="AGENTS.md", help="Path to the AGENTS.md file to check (default: ./AGENTS.md)")
    parser.add_argument("--json", action="store_true", help="Print the report as JSON")
    parser.add_argument("--self-test", action="store_true", help="Run embedded fixtures instead of scanning a real tree")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()

    agents_path = Path(args.path)
    if not agents_path.is_file():
        print(f"ERROR: {agents_path} not found", file=sys.stderr)
        hint = _missing_agents_hint(agents_path)
        if hint:
            print(f"FAIL {hint}", file=sys.stderr)
        return 1

    report = check(agents_path)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        _print_report(report)
    return 1 if _failed(report) else 0


if __name__ == "__main__":
    sys.exit(main())
