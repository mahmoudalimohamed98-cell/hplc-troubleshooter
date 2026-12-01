# Peak fronting

**Category:** [Peak shape](../README.md#peak-shape)

<img src="../sketches/fronting.svg" alt="Schematic: Peak fronting" width="360">

> The front of the peak rises slowly and the back drops steeply, so the peak leans forward. Fronting gives a symmetry (tailing) factor below 1, can merge a peak with an earlier neighbor and may fail the lower limit of a system suitability requirement.

**Also called:** fronting peaks, leading peaks, leading edge, shark-fin peak, low tailing factor, symmetry factor below 1

## First checks

1. Compare the sample diluent with the mobile phase at the start of the run; a diluent containing more organic solvent than the mobile phase is the most common cause.
2. Inject half the usual volume, then the sample diluted ten-fold in mobile phase, and compare the peak shapes.
3. Check whether all peaks front or only one, and compare with the last good chromatogram on the same column.
4. Review the column log for pressure shocks or a sudden fall in plate count.

## Quick triage

**Do all peaks front, or only some?**

- *All peaks, early and late* → Void or channeling in the column bed; Mobile phase entering the column much colder than the column
- *Mainly early-eluting peaks* → Sample dissolved in a solvent stronger than the mobile phase; Injection volume too large for the column
- *Only the main, high-concentration peak* → Too much analyte for the column (concentration overload); Analyte poorly soluble in the mobile phase
- *One peak, with a shoulder or step on its front* → Another compound eluting on the front of the peak

**What happens when you inject less?**

- *A smaller volume of the same solution improves the shape* → Sample dissolved in a solvent stronger than the mobile phase; Injection volume too large for the column; Too much analyte for the column (concentration overload)
- *Only diluting the sample in mobile phase improves the shape* → Sample dissolved in a solvent stronger than the mobile phase; Too much analyte for the column (concentration overload); Analyte poorly soluble in the mobile phase
- *Neither makes a difference* → Void or channeling in the column bed; Another compound eluting on the front of the peak; Mobile phase entering the column much colder than the column

## Likely causes

### 1. Sample dissolved in a solvent stronger than the mobile phase

**Likelihood:** High

When the sample diluent has a higher elution strength than the mobile phase (for example more acetonitrile or methanol in reversed phase), analyte molecules travel quickly through the column inlet until the injection plug mixes with the mobile phase. Part of the band runs ahead of the rest, so the peak fronts or even splits. Early peaks and larger injection volumes are affected most.

**How to confirm**

- Compare the diluent composition in the method or preparation record with the mobile phase composition at the time of injection.
- Inject a smaller volume, or the sample diluted in mobile phase; a clear improvement confirms a solvent-strength effect.

**How to fix**

- Prepare the sample in the diluent the method specifies; if the method allows, use the mobile phase or a weaker solvent.
- Reduce the injection volume within the allowed adjustments of USP &lt;621&gt;, provided system suitability and sensitivity are still met.

**Prevention**

- During method development, match the diluent to the initial mobile phase or keep injection volumes small when a strong diluent is unavoidable.

> **GMP note:** Changing the sample diluent changes the procedure; it needs change control unless the method already permits it.

### 2. Injection volume too large for the column

**Likelihood:** High

A large injection volume occupies a significant part of the column volume, so the band starts wide. With a diluent close in strength to the mobile phase the peak becomes broad and flat-fronted; the effect is strongest for early peaks and for small columns such as 2.1 mm internal diameter or short UHPLC columns.

**How to confirm**

- Compare the injection volume with the method and with the column dimensions used during validation.
- Inject half the volume; if the peak becomes narrower and more symmetrical, the column was volume-overloaded.

**How to fix**

- Use the injection volume specified in the method; if a reduction is needed, keep it within the allowed adjustments and confirm system suitability.

### 3. Too much analyte for the column (concentration overload)

**Likelihood:** Medium

Most compounds tail when they overload a reversed-phase column, but some show the opposite behavior and front, because analyte molecules already held by the stationary phase make it easier for more to be retained. The fronting grows with the amount injected and retention time often increases slightly with load.

**How to confirm**

- Inject the sample diluted two-fold and ten-fold at the same volume; fronting that shrinks with dilution confirms overload.
- Check the sample concentration against the method and the preparation record.

**How to fix**

- Prepare the sample at the concentration in the method; correct any dilution error.
- If the overload is inherent to the method, raise it with the method owner; a lower concentration is a method change.

### 4. Void or channeling in the column bed

**Likelihood:** Medium

A gap at the column inlet or a channel through the packed bed lets part of the sample band travel faster than the rest. All peaks are distorted in a similar way, often with fronting, shoulders or splitting, and the onset is usually sudden after a pressure shock, a dropped column or use outside the column's pH or temperature limits.

**How to confirm**

- Look for a sudden onset after a pressure surge, column handling or operation outside the column's limits.
- Install a new column of the same type; if the peak shape recovers, the old column is damaged.

**How to fix**

- Replace the column; reversing or repacking a voided column rarely gives a lasting repair.

**Prevention**

- Ramp the flow rate up and down gradually and stay within the column's pressure, pH and temperature limits.

### 5. Another compound eluting on the front of the peak

**Likelihood:** Medium

A small impurity, degradation product or excipient eluting just before the main compound can look like fronting or a shoulder on the leading edge. Unlike true fronting, only that peak is affected, the shape may differ between standard and sample, and the UV spectrum changes across the peak.

**How to confirm**

- Inject a single-component reference standard and a placebo or blank; if only the sample peak fronts, suspect co-elution.
- Compare UV spectra across the peak with a diode-array detector (peak purity) or check with mass spectrometry if available.

**How to fix**

- Identify the co-eluting compound before reporting; a separation that cannot resolve it needs investigation through the method owner.

> **GMP note:** A new shoulder in a sample may be a degradation product; investigate it according to the site SOP instead of integrating it as part of the main peak.

### 6. Analyte poorly soluble in the mobile phase

**Likelihood:** Low

If the analyte is much less soluble in the mobile phase than in the sample diluent, for example a hydrophobic compound injected at high concentration into a largely aqueous mobile phase, it can come out of solution at the column inlet and redissolve slowly. The peak fronts or broadens, and pressure and carryover may increase.

**How to confirm**

- Check whether the shape improves when the sample is diluted, and whether the solution stays clear when mixed with mobile phase in a test tube.

**How to fix**

- Prepare the sample at the concentration and in the diluent specified; make sure the analyte is fully dissolved before injection.

### 7. Mobile phase entering the column much colder than the column

**Likelihood:** Low

At elevated column temperatures, mobile phase that has not been preheated warms unevenly as it passes through the column, so the center and the wall of the column run at different temperatures. Analytes then move at different speeds across the column and peaks broaden, front or split, more so at higher flow rates and with wider columns.

**How to confirm**

- Confirm that the eluent preheater or heat exchanger is installed and that the column sits fully inside the column compartment.
- Compare peak shapes at the method temperature with and without the preheater, or at a slightly lower temperature within the allowed adjustments.

**How to fix**

- Connect the column through the preheater or heat exchanger provided for the column compartment, as configured during method validation.

## Notes for regulated laboratories

- A symmetry factor below the method's lower limit fails system suitability just as tailing does; record the column serial number and history when investigating.
- Do not integrate a shoulder into the main peak, or split it off, without a documented scientific justification that is visible in the audit trail.

## Related symptoms

- [Peak tailing](peak-tailing.md)
- [Split, doubled or shouldered peaks](split-peaks.md)
- [Broad peaks or low efficiency](broad-peaks.md)
- [SST failure: tailing (symmetry) factor](sst-tailing-failure.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
