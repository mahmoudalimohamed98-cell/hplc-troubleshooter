# SST failure: plate count

**Category:** [System suitability failures (GMP)](../README.md#sst)

<img src="../sketches/broad.svg" alt="Schematic: SST failure: plate count" width="360">

> The plate number (column efficiency) of the system suitability peak is below the limit in the monograph or validated method, so the run cannot be used for reporting. A low plate count usually means broader peaks, caused by a worn or damaged column, extra-column dispersion or wrong conditions, or a calculation that does not match the method.

**Also called:** low plate count, theoretical plates failure, column efficiency failure, N below limit

## First checks

1. Stop the sequence, do not report results for samples in the run, and record the failure as the site SOP requires.
2. Confirm that the correct solution and peak were evaluated and that the peak start and end points follow the method's processing parameters.
3. Check that the data system uses the plate-number equation the method prescribes, normally based on the width at half height, rather than a tangent, sigma or moment method.
4. Compare peak width, retention time and backpressure with the last passing run on the same column.
5. Confirm flow rate, column temperature, injection volume, column type and column dimensions against the method.

## Quick triage

**Are all peaks broader than usual, or mainly the early ones?**

- *All peaks are broader* → Column aging or contamination; Void or settled bed at the column inlet; Flow rate, temperature or column dimensions differ from the method
- *Mainly the early peaks* → Extra-column volume from tubing, fittings or flow cell; Diluent stronger than the mobile phase or injection volume too large
- *Peak widths look normal and only the reported value is low* → Data system calculates the plate number differently from the method; Detector response time too slow or data rate too low

**Did the plate count fall suddenly or gradually?**

- *Suddenly, after maintenance, a pressure event, a new column or a method edit* → Void or settled bed at the column inlet; Extra-column volume from tubing, fittings or flow cell; Flow rate, temperature or column dimensions differ from the method; Data system calculates the plate number differently from the method; Detector response time too slow or data rate too low
- *Gradually over the life of the column* → Column aging or contamination

## Likely causes

### 1. Column aging or contamination

**Likelihood:** High

Over its life a column loses efficiency as the packed bed settles, the bonded phase wears and contaminants build up at the inlet. Peaks broaden gradually and the plate number falls in step, often together with rising backpressure and a higher symmetry factor.

**How to confirm**

- Plot the plate number for this column from the column log; a steady fall points to an aging column.
- Run the system suitability solution on a new or known-good column of the specified type.

**How to fix**

- Clean the column following the manufacturer's instructions and repeat the test.
- Replace the column with a new one of the specified type if the plate number does not recover.

**Prevention**

- Use guard columns, filter samples and record plate number per run so that column replacement can be planned.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md), [Systematic troubleshooting approach](../procedures/systematic-approach.md)

### 2. Void or settled bed at the column inlet

**Likelihood:** Medium

A pressure shock, a dropped column or use outside the column's pH or temperature limits can leave a gap at the top of the bed. The plate number drops suddenly, and peaks often tail, split or show shoulders as well.

**How to confirm**

- Look for a sudden drop after a pressure surge, a dropped column or use outside the column limits.
- Install a new column of the same type; if efficiency recovers, the original column is damaged.

**How to fix**

- Replace the column; reversing a voided column rarely gives a lasting repair.

### 3. Extra-column volume from tubing, fittings or flow cell

**Likelihood:** Medium

Volume outside the column, such as a gap in a badly made fitting, longer or wider connection tubing, or a larger flow cell, broadens every peak by a fixed amount. Early, narrow peaks lose the most efficiency, and small-bore columns are far more sensitive than 4.6 mm columns.

**How to confirm**

- Check the instrument log for recent work on tubing, fittings, the column oven or the detector flow cell.
- Compare early and late peaks; a much larger loss for early peaks points to extra-column volume.

**How to fix**

- Re-make fittings so the tubing seats fully in each port, and restore the specified tubing and flow cell.

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md)

### 4. Data system calculates the plate number differently from the method

**Likelihood:** Medium

USP &lt;621&gt; and Ph. Eur. 2.2.46 calculate the plate number from the retention time and the peak width at half height. Data systems also offer tangent, sigma-based and statistical-moment methods; for the same peak these give different results, and the difference grows as the peak tails. A copied processing method, a changed default or a software update can switch the method unnoticed.

**How to confirm**

- Confirm in the processing method which plate-number equation is applied and to which peak.
- Recalculate the plate number from the retention time and half-height width with the calculators and compare with the reported value.

**How to fix**

- Correct the processing method through change control, then reprocess the run with the reason documented.

**Procedures:** [Laboratory investigation checklist for SST failures and OOS results](../procedures/lab-investigation-checklist.md)

> **GMP note:** Reprocessing to correct a demonstrably wrong calculation must be justified, documented, reviewed and visible in the audit trail; reprocessing only to obtain a passing value is not acceptable.

### 5. Diluent stronger than the mobile phase or injection volume too large

**Likelihood:** Medium

A diluent with more organic solvent than the mobile phase, or a larger injection volume than specified, spreads the analyte band at the column inlet before separation starts. Early peaks broaden or distort most, and the plate number of the system suitability peak falls.

**How to confirm**

- Confirm the diluent composition and the injection volume against the method.
- Inject the solution diluted in mobile phase or at a smaller volume; a sharper peak confirms the effect.

**How to fix**

- Prepare the solution in the specified diluent and inject the specified volume.

### 6. Flow rate, temperature or column dimensions differ from the method

**Likelihood:** Low

The plate number depends strongly on column length and particle size and, to a lesser extent, on flow rate and temperature. A shorter column, larger particles, a flow rate far from the specified one, or a lower temperature that raises viscosity all lower efficiency. Typing errors in the instrument method and a wrong column taken from the cabinet are common sources.

**How to confirm**

- Compare every parameter in the instrument method with the written method, and read the column label and serial number.

**How to fix**

- Restore the specified conditions and column, equilibrate and repeat the test.

### 7. Detector response time too slow or data rate too low

**Likelihood:** Low

A long detector response time (time constant) or a low data rate smears narrow peaks and lowers the measured plate number even though the column is fine. This often appears after a method is moved to another instrument or after detector settings are edited.

**How to confirm**

- Compare the response time and data rate in the instrument method with the written method.
- Count the data points across the system suitability peak; aim for at least about 20 points across the peak.

**How to fix**

- Set the response time and data rate specified in the method, then repeat the test.

## Notes for regulated laboratories

- Results from a run that fails system suitability are not reported; document the failure and the investigation as the site SOP requires.
- If the plate count fails only because the processing method uses the wrong equation, correct it under change control and reprocess with a documented justification visible in the audit trail.
- The plate-number limit comes from the monograph or validated method; the calculation is in the project calculators.

## Related symptoms

- [Broad peaks or low efficiency](broad-peaks.md)
- [Peak tailing](peak-tailing.md)
- [Split, doubled or shouldered peaks](split-peaks.md)
- [SST failure: tailing (symmetry) factor](sst-tailing-failure.md)
- [SST failure: resolution](sst-resolution-failure.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- European Pharmacopoeia. 2.2.46 Chromatographic separation techniques. EDQM, Council of Europe. Harmonized version implemented 1 January 2023 (Ph. Eur. 11.0); S/N noise window revised in Supplement 11.3.
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
