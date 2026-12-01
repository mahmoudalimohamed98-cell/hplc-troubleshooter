# SST failure: resolution

**Category:** [System suitability failures (GMP)](../README.md#sst)

<img src="../sketches/resolution-loss.svg" alt="Schematic: SST failure: resolution" width="360">

> Resolution between the critical pair in the system suitability solution is below the limit in the monograph or validated method, so the run cannot be used for reporting. Resolution falls when peaks broaden, when their relative retention changes, or when the data system measures it differently from the method.

**Also called:** resolution failure, critical pair not resolved, Rs below limit, peaks co-eluting in system suitability

## First checks

1. Stop the sequence, do not report results for samples in the run, and record the failure as the site SOP requires.
2. Confirm that the system suitability solution shows both peaks of the critical pair, that the peaks are correctly identified and that integration follows the method.
3. Check that the data system calculates resolution as the method prescribes, normally from widths at half height, and uses the correct pair of peaks.
4. Overlay with the last passing run and decide whether the peaks moved closer together (selectivity) or became broader (efficiency).
5. Check that mobile phase composition, pH, column temperature, flow rate and column type match the method.

## Quick triage

**Compared with a passing run, did the peaks move closer together or become broader?**

- *Peaks moved closer together, but their widths are unchanged* → Mobile phase composition, pH or additive prepared incorrectly; Column temperature different from the method or not controlled; New column lot or brand with different selectivity; Column aging with loss of efficiency or bonded phase; Different gradient delay (dwell) volume in a gradient method
- *Peaks are broader, but their spacing is unchanged* → Column aging with loss of efficiency or bonded phase; Extra-column volume after maintenance
- *The chromatogram looks like a passing run and only the value differs* → Data system measures resolution differently from the method; System suitability solution prepared, stored or chosen incorrectly

**Is one of the critical-pair peaks missing, smaller or larger than usual?**

- *Yes, one peak is missing or clearly smaller or larger* → System suitability solution prepared, stored or chosen incorrectly
- *No, both peaks look normal in size* → Mobile phase composition, pH or additive prepared incorrectly; Column aging with loss of efficiency or bonded phase; Column temperature different from the method or not controlled; Data system measures resolution differently from the method

## Likely causes

### 1. Column aging with loss of efficiency or bonded phase

**Likelihood:** High

Worn columns give broader peaks and, as the bonded phase is lost, can also retain compounds differently. Either change lowers the resolution of a critical pair. The decline is usually gradual and visible in the column log, and it is faster when the column is used near its pH or temperature limits.

**How to confirm**

- Plot resolution and plate number for this column from the column log.
- Run the system suitability solution on a new or known-good column of the specified type.

**How to fix**

- Clean the column following the manufacturer's procedure and repeat the test; replace it if resolution does not recover.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md), [Systematic troubleshooting approach](../procedures/systematic-approach.md)

### 2. Mobile phase composition, pH or additive prepared incorrectly

**Likelihood:** High

The organic proportion, buffer pH and concentration, and additives such as ion-pair reagents control selectivity. A preparation error, a component taken from the wrong bottle, or evaporation of the organic part of a premixed mobile phase can move a critical pair together without making the peaks broader.

**How to confirm**

- Check whether the failure started with a new mobile phase batch and review its preparation record.
- Re-measure the pH of the aqueous component and confirm the reagents, grades and proportions used.

**How to fix**

- Prepare a fresh mobile phase exactly as written, equilibrate the column and repeat the test.
- If needed, make an adjustment within the allowed adjustments of USP &lt;621&gt; or the validated method, and document it.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 3. New column lot or brand with different selectivity

**Likelihood:** Medium

Columns of the same USP L-category, and even different lots of the same brand, can differ in surface chemistry. A critical pair that depends on subtle selectivity may merge on a new column although plate number and symmetry look normal. The failure typically appears when a column is replaced.

**How to confirm**

- Check whether the failure started with a new column, and compare its brand, lot and serial number with the column used in validation.
- Run the system suitability solution on the previous column, if it is still usable, to separate a column effect from other causes.

**How to fix**

- Use the column brand and type specified in the method, or an alternative column listed in the validated procedure.
- Report a lot-to-lot difference to the column manufacturer with supporting chromatograms.

> **GMP note:** For an in-house method, a different column brand needs change control unless validation or robustness data cover it; for a compendial method, a column that meets the monograph description may be used once system suitability is verified and documented. A change of column chemistry is never an allowed adjustment.

### 4. Column temperature different from the method or not controlled

**Likelihood:** Medium

Temperature changes retention and, for ionizable or closely related compounds, selectivity. A wrong set point, a column oven that was switched off, or a column installed outside the oven can move a critical pair together. Room-temperature changes also matter when the method specifies ambient conditions.

**How to confirm**

- Confirm the oven set point and actual temperature, and that the column is installed inside the oven.

**How to fix**

- Set the specified column temperature, allow the column to equilibrate and repeat the test.

### 5. System suitability solution prepared, stored or chosen incorrectly

**Likelihood:** Medium

The resolution test relies on both peaks of the critical pair being present at suitable sizes. A wrong reference substance, a dilution error, or a solution kept beyond its validated stability can leave one peak missing or too small, or let a new degradation peak overlap the pair, so the measured resolution falls.

**How to confirm**

- Check that both critical-pair peaks are present with responses similar to earlier passing runs.
- Review the preparation record, the reference standards used and the age of the solution against its validated stability.

**How to fix**

- Prepare a fresh system suitability solution from the specified reference standards and repeat the test.

### 6. Data system measures resolution differently from the method

**Likelihood:** Medium

USP &lt;621&gt; and Ph. Eur. 2.2.46 calculate resolution from the retention times and the peak widths at half height. A tangent (baseline width) calculation, the wrong pair of peaks, or peak names swapped after a retention shift give a different value for the same chromatogram.

**How to confirm**

- Confirm in the processing method which two peaks are used and which resolution equation is applied.
- Recalculate resolution from the retention times and half-height widths with the calculators and compare with the reported value.

**How to fix**

- Correct the processing method through change control, then reprocess the run with the reason documented.

**Procedures:** [Laboratory investigation checklist for SST failures and OOS results](../procedures/lab-investigation-checklist.md)

> **GMP note:** Reprocessing to correct a demonstrably wrong calculation must be justified, documented, reviewed and visible in the audit trail; reprocessing only to obtain a passing value is not acceptable.

### 7. Different gradient delay (dwell) volume in a gradient method

**Likelihood:** Low

In gradient methods, the volume between the point where the gradient is formed and the column inlet delays the gradient. Running the method on an instrument with a different dwell volume, or after a mixer or pump change, shifts early peaks and can change the spacing of a critical pair.

**How to confirm**

- Check whether the run used a different instrument, or whether the mixer, pump or autosampler was recently changed.
- Compare the measured dwell volume of the instrument with that of the instrument used in validation.

**How to fix**

- Run the method on a qualified instrument with a dwell volume close to the validated one, or apply an adjustment that the method or USP &lt;621&gt; allows.

**Procedures:** [Measure gradient dwell volume](../procedures/dwell-volume-measurement.md)

### 8. Extra-column volume after maintenance

**Likelihood:** Low

Longer or wider connection tubing, or a badly made fitting, adds volume outside the column and broadens every peak. Narrow, early peaks are affected most, so a critical pair that elutes early can lose resolution after maintenance. Short and small-bore columns are the most sensitive.

**How to confirm**

- Check the instrument log for recent work on tubing, fittings or the detector, and inspect those connections.

**How to fix**

- Re-make the fittings and restore the specified tubing length and internal diameter.

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md)

## Notes for regulated laboratories

- Results from a run that fails system suitability are not reported; document the failure and the investigation as the site SOP requires.
- Changing mobile phase composition, pH, temperature or flow rate to restore resolution is acceptable only within the allowed adjustments of USP &lt;621&gt; or the validated method; anything beyond is a method change requiring change control.
- The resolution limit comes from the monograph or validated method; the resolution equation is in the project calculators.

## Related symptoms

- [Loss of resolution](loss-of-resolution.md)
- [Changed selectivity or elution order](selectivity-change.md)
- [New column of the same type separates differently](new-column-different-separation.md)
- [Broad peaks or low efficiency](broad-peaks.md)
- [Gradient method behaves differently on another instrument](method-transfer-retention-change.md)
- [SST failure: plate count](sst-plate-count-failure.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- European Pharmacopoeia. 2.2.46 Chromatographic separation techniques. EDQM, Council of Europe. Harmonized version implemented 1 January 2023 (Ph. Eur. 11.0); S/N noise window revised in Supplement 11.3.
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
