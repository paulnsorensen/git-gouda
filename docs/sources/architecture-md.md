# ARCHITECTURE.md

An essay from the matklad blog, dated 2021-02-06 in its address and last verified 2026-12-28, supports the claim that an architecture document must name the invariants that a reader cannot see in the code.
Canonical source: [ARCHITECTURE.md](https://raw.githubusercontent.com/matklad/matklad.github.io/master/content/posts/2021-02-06-ARCHITECTURE.md.dj)

## What the ARCHITECTURE.md essay recommends

The ARCHITECTURE.md essay recommends a short architecture document for an open-source project of 10,000 to 200,000 lines of code.

- Keep the document short. A shorter document is less likely to become invalid after a change.
- "only specify things that are unlikely to frequently change."
- "Don't try to keep it synchronized with code." Revisit it a few times each year.

## What the ARCHITECTURE.md essay says about invariants

The ARCHITECTURE.md essay tells an author to state architectural invariants explicitly. Its reason: "important invariants are expressed as an _absence_ of something, and it's pretty hard to divine that from reading the code."

An example of such an invariant is that one layer never depends on another layer.

## Limits of the ARCHITECTURE.md essay

The ARCHITECTURE.md essay is the opinion of one author. It was written in 2021 for human contributors, before coding agents. It gives no data.

The wiki uses this source in [instruction file content evidence](../instruction-file-content-evidence.md).

_Source: capture of the canonical source, fetched 2026-12-28 · Updated: 2026-12-28 · Supersedes: none._
