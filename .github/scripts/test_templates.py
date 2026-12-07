#!/usr/bin/env python3
"""Regression tests for shipped template assets."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import yaml

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
SETTINGS_PATH = REPO_ROOT / "skills" / "safe-settings" / "assets" / "settings.yml"
PR_TITLE_PATH = REPO_ROOT / "skills" / "pr-title-lint" / "assets" / "pr-title.yml"
RENOVATE_PATH = (
    REPO_ROOT / "skills" / "bot-dependency-automerge" / "assets" / "renovate-automerge.json"
)


class SafeSettingsTemplateTest(unittest.TestCase):
    def test_settings_yaml_loads_without_active_labels(self) -> None:
        data = yaml.safe_load(SETTINGS_PATH.read_text(encoding="utf-8"))
        self.assertIsInstance(data, dict)
        self.assertNotIn("labels", data)

    def test_labels_exclude_entries_are_named_mappings_if_present(self) -> None:
        data = yaml.safe_load(SETTINGS_PATH.read_text(encoding="utf-8"))
        labels = data.get("labels")
        if labels is None:
            return
        for item in labels.get("exclude", []):
            self.assertIsInstance(item, dict)
            self.assertIsInstance(item.get("name"), str)


class PrTitleTemplateTest(unittest.TestCase):
    def setUp(self) -> None:
        data = yaml.safe_load(PR_TITLE_PATH.read_text(encoding="utf-8"))
        # YAML 1.1 parses the bare `on` key as boolean True.
        self.triggers = data[True]
        self.job = data["jobs"]["pr-title"]

    def test_merge_group_trigger_reports_required_check_in_queue(self) -> None:
        self.assertIn("merge_group", self.triggers)

    def test_title_edits_rerun_the_check(self) -> None:
        self.assertIn("edited", self.triggers["pull_request"]["types"])

    def test_job_runs_only_on_pull_request_events(self) -> None:
        self.assertEqual(self.job.get("if"), "github.event_name == 'pull_request'")


class RenovateTemplateTest(unittest.TestCase):
    def test_lockfile_maintenance_keeps_cooldowns_for_version_updates_only(self) -> None:
        data = json.loads(RENOVATE_PATH.read_text(encoding="utf-8"))
        maintenance = data["lockFileMaintenance"]
        self.assertIsNone(maintenance["minimumReleaseAge"])
        self.assertIs(maintenance["automerge"], False)
        version_rules = [
            rule for rule in data["packageRules"]
            if set(rule.get("matchUpdateTypes", [])) == {"minor", "patch"}
        ]
        self.assertEqual(len(version_rules), 1)
        self.assertEqual(version_rules[0]["minimumReleaseAge"], "3 days")
        self.assertIs(version_rules[0]["automerge"], True)


if __name__ == "__main__":
    unittest.main()
