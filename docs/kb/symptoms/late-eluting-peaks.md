# Late-eluting peaks from previous injections

**Category:** [Ghost peaks & carryover](../README.md#contamination)

<img src="../sketches/late-eluter.svg" alt="Schematic: Late-eluting peaks from previous injections" width="360">

> A broad peak or hump appears at an unexpected position, often in a later injection or a blank, because a strongly retained compound from an earlier injection is still on the column. Late eluters can overlap analyte peaks, disturb the baseline and be mistaken for impurities.

**Also called:** late eluters, wrap-around peaks, peaks from previous injection, broad unexpected peak, strongly retained compounds, rogue peaks

## First checks

1. Check whether the extra peak is much broader than other peaks at a similar retention time; a peak that is too broad for its position often comes from an earlier injection.
2. Run one injection with the run time extended well beyond normal (typically two to three times) and look for peaks after the usual end of the run.
3. Inject a blank after a sample and see whether the broad peak appears in the blank.
4. Change the run time or the injection interval; a peak whose apparent retention time moves with the cycle time comes from an earlier injection.

## Quick triage

**Is the method isocratic or gradient?**

- *Isocratic* → Run time too short to elute every compound in an isocratic method; Strongly retained sample matrix (excipients, lipids, polymers)
- *Gradient* → Gradient ends before strongly retained compounds are eluted; Strongly retained sample matrix (excipients, lipids, polymers)

**When do the late peaks appear?**

- *Only after real samples, not after standards* → Strongly retained sample matrix (excipients, lipids, polymers)
- *After standards as well as samples* → Run time too short to elute every compound in an isocratic method; Gradient ends before strongly retained compounds are eluted
- *Since a column with an unknown or different history was installed* → Contaminants left on the column from previous use

## Likely causes

### 1. Run time too short to elute every compound in an isocratic method

**Likelihood:** High

In isocratic methods every compound in the sample must elute before the next injection, or it appears in a later chromatogram. A compound retained longer than the run time shows up in the following run at an apparent retention time equal to its true retention time minus the cycle time, and it is broad because it has spent so long on the column.

**How to confirm**

- Run a sample with an extended run time and note where the last peak elutes.
- Compare the width of the extra peak with the width expected at its apparent position; a much broader peak belongs to a later true retention time.

**How to fix**

- Extend the run time so that the last compound elutes before the next injection, where the method allows it.
- Add a strong-solvent flush of the column at the end of each sample set.

> **GMP note:** Extending the run time does not change the separation conditions, but it is still a change to the documented method; check whether the method or SOP allows it and record the justification.

### 2. Gradient ends before strongly retained compounds are eluted

**Likelihood:** High

If the gradient does not reach a strong enough composition, or does not hold it long enough, very hydrophobic sample components stay on the column. They move a little further with each run and finally elute in a later run, often as broad peaks or humps.

**How to confirm**

- Add a temporary high-organic hold at the end of one run and see whether extra peaks elute during it.
- Compare the composition and duration of the final gradient step with the retention of the most strongly retained sample components.

**How to fix**

- Include or lengthen a high-strength wash at the end of the gradient, followed by adequate re-equilibration.
- Flush the column with a strong solvent between sample sets.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

> **GMP note:** Changing the gradient program to add or extend a wash step must stay within the allowed adjustments of USP &lt;621&gt; or go through change control.

### 3. Strongly retained sample matrix (excipients, lipids, polymers)

**Likelihood:** Medium

Formulation excipients such as oils, surfactants, waxes and polymers, or components of biological matrices, can be far more strongly retained than the analytes. They stay invisible until they elute in a later run or bleed slowly as a rising baseline, and as they accumulate they can raise the pressure and change retention.

**How to confirm**

- Inject a placebo or matrix blank with an extended run time and compare it with the sample chromatograms.

**How to fix**

- Use exactly the sample preparation specified in the method; if matrix still accumulates, wash the column between sample sets and replace the guard column more often.

**Prevention**

- Use a guard column, and inject placebo and stressed samples with long run times during method development to reveal late eluters.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 4. Contaminants left on the column from previous use

**Likelihood:** Low

A column previously used for other methods or sample types can release strongly retained material from earlier work for many injections, as broad peaks or humps that are unrelated to the current samples.

**How to confirm**

- Check the column logbook for previous methods and sample types, and compare with a new or dedicated column.

**How to fix**

- Clean the column with the manufacturer's recommended solvent sequence, or replace it with a dedicated column.

**Prevention**

- Dedicate columns to a method and record every use in a column logbook.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

## Notes for regulated laboratories

- A late-eluting peak can fall on top of an analyte or impurity peak and bias results; when one is suspected, assess the affected injections before results are reported.
- Specificity work during validation should include placebo and stressed samples run long enough to reveal strongly retained compounds.

## Related symptoms

- [Ghost or unexpected peaks](ghost-peaks.md)
- [Carryover](carryover.md)
- [Broad peaks or low efficiency](broad-peaks.md)
- [Pressure gradually increasing over injections or days](pressure-rising-over-time.md)
- [Baseline drift in isocratic runs](baseline-drift.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- ICH Q2(R2) Validation of Analytical Procedures. International Council for Harmonisation, Step 4, 1 November 2023 (FDA final guidance March 2024; EMA effective 14 June 2024). <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
