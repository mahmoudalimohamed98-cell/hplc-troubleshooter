# Knowledge-base style guide

This guide keeps the knowledge base consistent, accurate and easy to use at the
instrument. Read it before adding or editing a symptom or procedure. The entry
[`kb/symptoms/peak-shape/peak-tailing.yaml`](../kb/symptoms/peak-shape/peak-tailing.yaml)
is the reference example.

## Who we write for

Analysts and supervisors in QC, R&D and contract laboratories who are standing
next to an HPLC that is misbehaving. They need the most likely causes first,
checks they can do in minutes, and fixes that do not create new problems.

## Structure of a symptom

| Field | What goes in it |
|---|---|
| `id` | kebab-case, equal to the file name. Describe what is **seen**, not the cause (`peak-tailing`, not `silanol-activity`). |
| `title` | Sentence case, as an analyst would say it: "Peak tailing", "Pressure fluctuating or cycling". |
| `category` | One of the ids in `kb/categories.yaml`; equal to the folder name. |
| `sketch` | Optional schematic picture. Choose from the names in `hplc_troubleshooter/sketches.py`. |
| `summary` | 1–3 sentences: what the chromatogram or instrument shows and why it matters. |
| `aliases` | Other words people search for ("ghost peaks", "system peaks"). |
| `first_checks` | 2–6 quick checks, in the order you would do them. |
| `triage` | Optional 1–3 questions whose answers point to specific causes. |
| `causes` | 3–8 causes, ordered by likelihood, then by how easy they are to check. |
| `gmp_notes` | Optional notes for regulated laboratories (change control, data integrity, investigations). |
| `related` | Ids of related symptoms. |
| `references` | Ids from `kb/references.yaml`. |

Each cause has `id`, `cause`, `likelihood`, `explanation`, `checks`, `fixes`, and
optionally `prevention`, `procedures` and `gmp_note`.

### Likelihood

- **high** – among the most common root causes in day-to-day practice.
- **medium** – seen regularly, but less often.
- **low** – uncommon, yet worth ruling out (or serious when it happens).

### Shared cause ids

Use these ids whenever the meaning is the same, so the same root cause can be
followed across symptoms:

`air-in-pump`, `check-valve-failure`, `pump-seal-wear`, `proportioning-valve`,
`leak`, `blocked-inlet-frit`, `blocked-tubing`, `column-void`,
`column-contamination`, `column-degradation`, `extra-column-volume`,
`mobile-phase-ph`, `mobile-phase-preparation-error`, `mobile-phase-evaporation`,
`buffer-precipitation`, `inadequate-degassing`, `inadequate-equilibration`,
`temperature-fluctuation`, `sample-solvent-too-strong`, `volume-overload`,
`mass-overload`, `injector-rotor-seal`, `needle-or-seat-problem`,
`autosampler-wash`, `air-in-flow-cell`, `flow-cell-contamination`, `lamp-aging`,
`detector-settings`, `dwell-volume-difference`, `contaminated-mobile-phase`,
`sample-degradation`, `integration-parameters`.

## Writing rules

1. **Own words only.** Do not copy text from books, articles or vendor manuals;
   cite them in `references` instead.
2. **Concrete and testable.** A check says what to do and what result confirms
   or rules out the cause. A fix says exactly what to do.
3. **Imperative voice** for checks, fixes and steps: "Disconnect the column…",
   "Replace the guard cartridge…".
4. **Short.** Explanations 40–120 words; each check or fix one sentence,
   at most about 35 words.
5. **Vendor-neutral.** Use generic names (purge valve, rotor seal, needle seat).
   Vendor examples are fine in parentheses with "e.g.".
6. **American English**, sentence case, no exclamation marks.
7. **Units and symbols:** µm, mm, mL/min, µL, °C, %, ±, ≥, ≤, ×, and an en dash
   for ranges (2–3). Write pKa, UV, DAD, %RSD.
8. **Numbers:** give typical values only when they are widely accepted, label
   them "typical", and defer to the SOP, the method or the manufacturer.
9. **Regulatory limits:** apart from the pH (±0.2 units) and buffer
   concentration (±10%) adjustments, do not quote numeric limits from
   USP <621> / Ph. Eur. 2.2.46 in symptom text. Say "within the allowed
   adjustments of USP <621>" and let the calculators and
   [`docs/calculators.md`](calculators.md) hold the numbers in one place.
10. **Safety first.** Mention hazards where relevant: high pressure, flammable
    or toxic solvents, UV light from lamps, hot lamp housings, electrical parts
    that only service engineers should open.
11. **Plain text.** No Markdown, HTML or emoji inside YAML strings.

## GMP and data-integrity notes

Use `gmp_notes` / `gmp_note` for points that matter in a regulated laboratory:

- A fix that goes beyond the allowed adjustments (different column chemistry,
  new additive, changed wavelength, changed gradient profile outside the
  allowed adjustments) is a **method change** that needs change control.
- When system suitability fails, sample results from that run are not reported;
  investigate and document according to the site SOP.
- Never re-integrate, re-inject or re-prepare only to obtain a passing result
  ("testing into compliance"). Integration changes must be justified,
  documented and visible in the audit trail.
- Record what was found and done in the instrument and column logbooks.

Keep these notes short and general; the site SOP always takes precedence.

## YAML formatting

- Two-space indentation; folded scalars (`>-`) for explanations and summaries.
- Flow-style lists for ids: `points_to: [column-void, extra-column-volume]`.
- Quote a string if it contains `: ` or ` #`, or starts with a special
  character (`[`, `{`, `*`, `&`, `!`, `%`, `@`, `` ` ``).
- Never write a bare `Yes`, `No`, `On` or `Off` as an answer: YAML reads them as
  true/false. Write a full answer ("Yes, all peaks are affected") or quote it.
- Run `hplc-ts validate` before opening a pull request.
