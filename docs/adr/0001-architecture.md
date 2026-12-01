# ADR-0001: YAML knowledge base with generated, dependency-free outputs

**Status:** Accepted
**Date:** 2026-12-01
**Deciders:** Project maintainer

## Context

The project has to be easy to contribute to for people who are chromatographers
first and programmers second, and easy to use at the instrument, where the
analyst may be on a phone, on a locked-down company PC, or offline. Content
accuracy matters more than anything else: entries are used in regulated (GMP)
laboratories, so every change must be reviewable line by line.

Forces at play:

- Contributors are QC analysts and lab managers; most know Git only through the
  GitHub web editor.
- One body of knowledge has to feed several outputs: a web troubleshooter, a
  command-line tool, browsable docs and an AI-agent skill.
- Calculations (USP <621> / Ph. Eur. 2.2.46) exist in Python (CLI) and
  JavaScript (web) and must never disagree.
- Hosting must be free and long-lived; there is no budget for servers.

## Decision

1. **One YAML file per symptom or procedure** under `kb/` is the single source
   of truth, validated by JSON Schema plus cross-reference checks
   (`hplc-ts validate`).
2. **Generated outputs are committed**: `web/data/kb.js`, `docs/kb/` and
   `skills/hplc-troubleshooting/SKILL.md` are produced by `hplc-ts build`, and CI
   fails if they are out of date (`hplc-ts build --check`). Anyone can open the
   web app straight from a downloaded ZIP.
3. **The web app is plain HTML, CSS and JavaScript with no build step and no
   runtime dependencies.** It reads the data from a `<script>` file, so it also
   works from `file://`, and is deployed to GitHub Pages by a workflow.
4. **The Python package depends only on PyYAML**; `jsonschema` and `pytest`
   are development dependencies.
5. **Shared test vectors** (`tests/vectors/calculators.json`) are checked by
   both the Python and the JavaScript test suites.

## Options considered

### Option A: YAML files + generated static outputs (chosen)

| Dimension | Assessment |
|---|---|
| Complexity | Low |
| Cost | Free (GitHub, GitHub Pages) |
| Scalability | Hundreds of entries without change; search runs in the browser |
| Contributor familiarity | High: small text files, readable diffs, web-editor friendly |

**Pros:** reviewable diffs per entry; works offline; no server; one source for every output.
**Cons:** generated files must be rebuilt and committed; YAML has pitfalls (bare `Yes`/`No` become booleans), mitigated by the schema.

### Option B: Database or headless CMS

| Dimension | Assessment |
|---|---|
| Complexity | High |
| Cost | Hosting and maintenance |
| Scalability | High |
| Contributor familiarity | Medium (web forms), but changes are hard to review |

**Pros:** form-based editing. **Cons:** needs a server, accounts and backups; no line-by-line review history; no offline use.

### Option C: Static-site generator (e.g., MkDocs) from Markdown

| Dimension | Assessment |
|---|---|
| Complexity | Medium |
| Cost | Free |
| Scalability | High |
| Contributor familiarity | High |

**Pros:** excellent docs site. **Cons:** free-form Markdown cannot drive guided triage, likelihood ranking or the CLI; structure would drift between entries.

### Option D: React or another SPA framework for the web app

| Dimension | Assessment |
|---|---|
| Complexity | Medium–high (toolchain, dependency updates) |
| Cost | Free to host, ongoing maintenance |
| Scalability | High |
| Contributor familiarity | Low for the target contributors |

**Pros:** component model, ecosystem. **Cons:** build step, frequent dependency updates and security advisories; harder to open from a ZIP; overkill for one page.

### Option E: JSON instead of YAML

**Pros:** no parser surprises, native to JavaScript. **Cons:** no comments, no multi-line text, noisy for prose; contributors edit prose far more than structure.

## Trade-off analysis

The deciding factors are reviewability and longevity. Small YAML files give
domain experts readable diffs and keep the knowledge independent of any
software stack; the cost is a build step, which CI enforces so it cannot be
forgotten. A framework-free web app trades some developer convenience for zero
maintenance and offline use, which matters more at the bench.

## Consequences

- Easier: reviewing content, adding new outputs (e.g., PDF), translating
  entries, reusing the data in other tools.
- Harder: very large content growth would make `kb.js` heavy; at that point,
  split it per category and load on demand.
- To revisit: translations (one YAML file per language or translated fields),
  and whether a print-ready PDF should be another generated output.

## Action items

1. [x] JSON Schemas and validator with cross-reference checks
2. [x] `hplc-ts build` / `--check`, wired into CI
3. [x] Shared calculator test vectors for Python and JavaScript
4. [ ] Decide the translation model before adding Arabic
5. [ ] Add a per-entry reviewer field once outside reviewers join
