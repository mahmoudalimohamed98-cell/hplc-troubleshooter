# SST failure: tailing (symmetry) factor

**Category:** [System suitability failures (GMP)](../README.md#sst)

<img src="../sketches/tailing.svg" alt="Schematic: SST failure: tailing (symmetry) factor" width="360">

> The symmetry (tailing) factor of the system suitability peak is outside the limit given in the monograph or validated method, so results from the run cannot be reported. The cause can be the peak itself (tailing or fronting), the column or system, or the way the data system calculates the value.

**Also called:** tailing factor failure, symmetry factor out of limit, USP tailing failed, asymmetry fails system suitability

## First checks

1. Stop the sequence, do not report results for samples in the run, and record the failure as the site SOP requires.
2. Confirm that the correct solution and peak were evaluated and that the peak is integrated with the method's processing parameters.
3. Check that the data system reports the parameter the method prescribes, the symmetry (tailing) factor at 5% of peak height, and not an asymmetry value at 10% height.
4. Overlay the chromatogram with the last passing run on the same column and note whether the peak tails or fronts and whether other peaks changed too.
5. Confirm that the installed column is the specified type and serial number, and review its log for injections, pressure and earlier symmetry values.

## Quick triage

**Is the symmetry factor above the upper limit or below the lower limit?**

- *Above the upper limit, so the peak tails* → Column aging, contamination or loss of end-capping; Mobile phase pH or buffer concentration prepared incorrectly; Partially blocked inlet frit, guard column or in-line filter; Void or settled bed at the column inlet; Extra-column volume after maintenance (tubing or fittings); System suitability solution more concentrated than intended
- *Below the lower limit, so the peak fronts* → Diluent stronger than the mobile phase, giving a symmetry factor that is too low; Void or settled bed at the column inlet

**Did the value change suddenly or drift over the column's life?**

- *Suddenly, after maintenance, a new column, a new mobile phase batch or a software change* → Mobile phase pH or buffer concentration prepared incorrectly; Extra-column volume after maintenance (tubing or fittings); Void or settled bed at the column inlet; Data system calculates a different parameter than the method prescribes
- *Gradually, with an upward trend in the column log* → Column aging, contamination or loss of end-capping; Partially blocked inlet frit, guard column or in-line filter

**Does a manual calculation from the peak widths agree with the data system?**

- *No, the values differ* → Data system calculates a different parameter than the method prescribes
- *Yes, the peak really is out of shape* → Column aging, contamination or loss of end-capping; Mobile phase pH or buffer concentration prepared incorrectly; Partially blocked inlet frit, guard column or in-line filter; Void or settled bed at the column inlet

## Likely causes

### 1. Column aging, contamination or loss of end-capping

**Likelihood:** High

With use, the bonded phase and end-capping slowly wear away and strongly retained sample components collect at the column inlet. Both create active sites that hold back part of the analyte, so the symmetry factor rises gradually over the column's life. Basic and metal-chelating compounds are affected first.

**How to confirm**

- Plot the symmetry factor from earlier runs in the column log; a steady upward trend points to an aging column.
- Run the system suitability solution on a new or known-good column of the specified type.

**How to fix**

- Clean the column following the manufacturer's instructions and repeat the system suitability test.
- Replace the column with a new one of the specified type if the symmetry factor does not recover.

**Prevention**

- Trend system suitability results for each column so that replacement can be planned before failures occur.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md), [Systematic troubleshooting approach](../procedures/systematic-approach.md)

### 2. Mobile phase pH or buffer concentration prepared incorrectly

**Likelihood:** High

For ionizable analytes, a small error in pH or buffer concentration changes how strongly the analyte interacts with residual silanols, and a pH close to the analyte pKa gives broad, tailing peaks. A new mobile phase batch that coincides with the failure is a strong clue.

**How to confirm**

- Check whether the failure started with a new mobile phase batch, and review its preparation record for salt, weights, pH reading and order of mixing.
- Re-measure the pH of the aqueous component with a freshly calibrated pH meter.

**How to fix**

- Prepare a fresh mobile phase exactly as written, adjusting the pH of the aqueous portion before adding organic solvent unless the method states otherwise.
- Equilibrate the column with the new mobile phase before repeating the system suitability test.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 3. Data system calculates a different parameter than the method prescribes

**Likelihood:** Medium

USP &lt;621&gt; and Ph. Eur. 2.2.46 define the symmetry (tailing) factor from the peak width at 5% of peak height. Data systems can also report an asymmetry factor at 10% height or use other conventions, and these give different numbers for the same peak. A processing method copied from another product, a changed report template or a software update can switch the parameter without anyone noticing.

**How to confirm**

- Open the processing method and report template and confirm which parameter, height and peak are used.
- Recalculate the symmetry factor from the width at 5% height and the front segment at that height, using the calculators, and compare with the reported value.

**How to fix**

- Correct the processing or report method through change control, then reprocess the run with the reason documented.

**Procedures:** [Laboratory investigation checklist for SST failures and OOS results](../procedures/lab-investigation-checklist.md)

> **GMP note:** Reprocessing to correct a demonstrably wrong calculation must be justified, documented, reviewed and visible in the audit trail; reprocessing only to obtain a passing value is not acceptable.

### 4. Partially blocked inlet frit, guard column or in-line filter

**Likelihood:** Medium

Particles from samples, pump seals or the injector collect on the inlet frit or in the guard column and distort the flow entering the packed bed. All peaks tail or split in a similar way, and the backpressure is usually higher than in earlier runs.

**How to confirm**

- Compare the current backpressure with the column log at the same flow rate and mobile phase.
- Remove the guard column or in-line filter and repeat the injection; recovery of the peak shape identifies the blocked part.

**How to fix**

- Replace the guard cartridge or in-line filter.
- If the column inlet is blocked, reverse-flush the column to waste only if the manufacturer allows it; otherwise replace the column.

**Procedures:** [Locate a pressure restriction](../procedures/isolate-blockage.md)

### 5. Void or settled bed at the column inlet

**Likelihood:** Medium

A pressure shock, a dropped column or use outside the column's pH or temperature limits can leave a gap at the top of the packed bed. The symmetry factor fails suddenly, peaks may also broaden or split, and early peaks are affected most.

**How to confirm**

- Look for a sudden change after a pressure surge, a dropped column or operation outside the column limits.
- Install a new column of the same type; if the peak shape recovers, the original column is damaged.

**How to fix**

- Replace the column; reversing a voided column rarely gives a lasting repair.

### 6. Extra-column volume after maintenance (tubing or fittings)

**Likelihood:** Medium

A fitting made with the ferrule at the wrong depth, or longer or wider connection tubing fitted during maintenance, adds volume between the injector and the detector. Early, narrow peaks tail most, and small-bore columns are much more sensitive to this than 4.6 mm columns.

**How to confirm**

- Check the instrument log for recent work on tubing, fittings, the column oven or the detector.
- Inspect the fittings between injector, column and detector and re-make any that were changed.

**How to fix**

- Re-make the fittings so the tubing seats fully in each port, and restore the specified tubing length and internal diameter.

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md)

### 7. System suitability solution more concentrated than intended

**Likelihood:** Medium

A weighing or dilution error, or evaporation of the solvent from the vial, puts more analyte on the column than the method intends. The peak becomes triangular, with a steep front and a long tail, and its retention time moves slightly earlier.

**How to confirm**

- Compare the peak area or height with previous runs; a clearly larger response supports overload.
- Review the preparation record and inject a freshly prepared solution.

**How to fix**

- Prepare a fresh system suitability solution at the specified concentration and repeat the test.

### 8. Diluent stronger than the mobile phase, giving a symmetry factor that is too low

**Likelihood:** Low

If the system suitability solution is prepared in a diluent with more organic solvent than the mobile phase, or a larger volume than specified is injected, the analyte moves too fast at the column inlet. The peak fronts or splits, and the symmetry factor can fall below the lower limit.

**How to confirm**

- Confirm the diluent composition and injection volume against the method.
- Inject the solution diluted in mobile phase; a more symmetrical peak confirms a diluent effect.

**How to fix**

- Prepare the solution in the specified diluent and inject the specified volume.

## Notes for regulated laboratories

- A failed system suitability test means results from that run cannot be reported; investigate and document the cause according to the site SOP before repeating the analysis.
- Do not re-integrate, change processing parameters or re-inject only to obtain a passing value; any reprocessing must be justified, documented and visible in the audit trail.
- The acceptance limit comes from the monograph or validated method; the symmetry factor equation is in the project calculators.

## Related symptoms

- [Peak tailing](peak-tailing.md)
- [Peak fronting](peak-fronting.md)
- [Split, doubled or shouldered peaks](split-peaks.md)
- [SST failure: plate count](sst-plate-count-failure.md)
- [SST failure: resolution](sst-resolution-failure.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- European Pharmacopoeia. 2.2.46 Chromatographic separation techniques. EDQM, Council of Europe. Harmonized version implemented 1 January 2023 (Ph. Eur. 11.0); S/N noise window revised in Supplement 11.3.
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>
- MHRA. Guidance on GxP data integrity. Medicines and Healthcare products Regulatory Agency, March 2018. <https://www.gov.uk/government/publications/guidance-on-gxp-data-integrity>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
