<p align="center"><img src="docs/assets/logo.svg" width="88" alt=""></p>

<h1 align="center">HPLC Troubleshooter</h1>

<p align="center">
An open, offline guide for diagnosing HPLC and UHPLC problems: symptoms, likely causes,
checks and fixes, step-by-step procedures, and USP &lt;621&gt; / Ph. Eur. 2.2.46 calculators.
</p>

<p align="center">
<a href="https://github.com/mahmoudalimohamed98-cell/hplc-troubleshooter/actions/workflows/ci.yml"><img src="https://github.com/mahmoudalimohamed98-cell/hplc-troubleshooter/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
<img src="https://img.shields.io/badge/code-MIT-0b4f8a" alt="Code: MIT">
<img src="https://img.shields.io/badge/content-CC%20BY%204.0-0b4f8a" alt="Content: CC BY 4.0">
<img src="https://img.shields.io/badge/python-3.9%2B-0b4f8a" alt="Python 3.9+">
</p>

---

When a chromatogram goes wrong, the answer is usually in a book on the shelf or
in the head of the most experienced analyst. This project puts that knowledge in
one open place, structured so you can go from **what you see** to **what to check
first** in under a minute, at the bench, on a phone or offline.

It is written from a pharmaceutical QC perspective, so every symptom also carries
notes for regulated (GMP) laboratories: when a fix becomes a method change, what
to do when system suitability fails, and how to stay on the right side of data
integrity.

## What's inside

| | |
|---|---|
| **Knowledge base** | 41 symptoms in 8 categories, each with first checks, guided triage questions, causes ranked by likelihood, how to confirm and fix each cause, prevention, GMP notes and references. Plus 12 step-by-step procedures and a 40-term glossary. |
| **Web troubleshooter** | One offline page: search, a sheet of example traces to pick the one that looks like yours, guided triage, printable checklists and calculators. |
| **Command line (`hplc-ts`)** | Search and read entries, interactive triage, system-suitability calculators, method scaling for column changes, validation and build tools. |
| **AI-agent skill** | [`skills/hplc-troubleshooting/SKILL.md`](skills/hplc-troubleshooting/SKILL.md) lets Claude and other agents troubleshoot with the same knowledge base. |
| **Readable docs** | Every entry as a Markdown page in [`docs/kb/`](docs/kb/README.md). |

Categories: pressure, flow and leaks · baseline and detector · peak shape · retention time ·
resolution, selectivity and column life · response, precision and calibration ·
ghost peaks and carryover · system suitability failures (GMP).

## Quick start

### At the bench (no installation)

- **Online:** open `https://mahmoudalimohamed98-cell.github.io/hplc-troubleshooter/`.
- **Offline:** download this repository as a ZIP, unzip it and open `web/index.html` in any browser.

### Command line

```bash
pip install git+https://github.com/mahmoudalimohamed98-cell/hplc-troubleshooter
hplc-ts search "peak tailing basic compound"
hplc-ts show peak-tailing
hplc-ts triage high-pressure
hplc-ts calc rsd-limit --b 2.0 --n 6
hplc-ts adjust --from 250x4.6x5 --to 150x4.6x3 --flow 1.0 --injection 20
```

Run `hplc-ts --help` for every command. The calculators are documented in
[`docs/calculators.md`](docs/calculators.md).

### AI agents

Copy the folder `skills/hplc-troubleshooting/` into the skills folder of your
agent (for Claude Code, `~/.claude/skills/`), or add it as a skill in any tool
that supports Agent Skills. The skill works on its own and uses `hplc-ts` when
it is installed.

## How it works

```mermaid
flowchart LR
  A["kb/*.yaml<br>one file per symptom<br>or procedure"] --> B["hplc-ts validate<br>JSON Schema +<br>cross-reference checks"]
  B --> C["hplc-ts build"]
  C --> D["web/data/kb.js<br>web troubleshooter"]
  C --> E["docs/kb/*.md<br>readable docs"]
  C --> F["skills/.../SKILL.md<br>AI-agent skill"]
  A --> G["hplc-ts CLI"]
```

The YAML files in [`kb/`](kb) are the single source of truth. Everything else is
generated, committed, and checked by CI. The reasoning is in
[ADR-0001](docs/adr/0001-architecture.md).

```
kb/                 knowledge base (YAML): symptoms/<category>/, procedures/, glossary, references
schema/             JSON Schemas for symptoms and procedures
hplc_troubleshooter/  Python package: loader, validator, calculators, CLI, exporters, sketches
web/                offline web troubleshooter (HTML, CSS, JS; no build step)
docs/               style guide, calculators, architecture decision, generated docs/kb/
skills/             generated Agent Skill
tests/              pytest suite, shared calculator test vectors, JS tests
```

## Contributing

You do not need to write code to help. The most valuable contributions are
corrections and real-world experience from people who run HPLCs every day.

- Found something wrong? Open a **Correction** issue.
- Know a problem that is missing? Open a **New symptom** issue.
- Comfortable with GitHub? Edit the YAML directly and open a pull request.

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the
[style guide](docs/style-guide.md) first. Never share confidential product,
method or batch information.

## Status and roadmap

**Version 0.1.0 – first public draft.** The entries were drafted and
cross-checked with AI assistance and are being reviewed by practising
chromatographers. Please report anything that looks wrong.

Planned:

- Arabic translation of the web troubleshooter and knowledge base
- More detector-specific content (fluorescence, RI, CAD/ELSD, MS)
- Example chromatograms contributed by users (anonymized)
- Printable PDF edition of the knowledge base

## Disclaimer

This guide supports, and does not replace, your SOPs, validated analytical
procedures, the current pharmacopoeias and the instrument manufacturer's
instructions. In regulated laboratories, follow your site procedures for
system suitability failures, deviations, out-of-specification results and
change control. Work safely: HPLC systems run at high pressure with flammable
and toxic solvents.

## License and citation

- Code: [MIT](LICENSE)
- Knowledge base and documentation (`kb/`, `docs/`, `skills/`): [CC BY 4.0](LICENSE-CONTENT.md)

If you use this work, please cite it using [CITATION.cff](CITATION.cff).

Maintained by Mahmoud Khazbak.
