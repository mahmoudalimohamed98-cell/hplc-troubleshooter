# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[semantic versioning](https://semver.org/).

## [Unreleased]

### Added

- Share button on every page of the web troubleshooter: WhatsApp, LinkedIn,
  Facebook, X, Telegram, email and copy link (plus the phone's own share sheet
  where available). Links open the exact symptom or procedure being viewed.
- Social preview card and Open Graph tags, so shared links show an image and a
  description.
- Ask AI chat (English/Arabic): answers come only from this guide, retrieved in
  the browser and sent to a Cloudflare Worker that calls Gemini. Answers show
  bold, italic and bullet formatting.

## [0.1.0] - 2026-12-01

First public draft.

### Added

- Knowledge base: 41 symptoms in 8 categories, 12 procedures, 40 glossary terms
  and 18 references, with JSON Schemas and a validator.
- Offline web troubleshooter: search, trace sheet, guided triage, checklists,
  calculators and an allowed-adjustments table; GitHub Pages workflow.
- `hplc-ts` command-line tool: search, show, triage, system-suitability
  calculators, method scaling for column changes, validate and build.
- Generated Markdown docs (`docs/kb/`) and an Agent Skill
  (`skills/hplc-troubleshooting/SKILL.md`).
- Shared calculator test vectors for the Python and JavaScript implementations.
