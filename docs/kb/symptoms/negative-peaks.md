# Negative peaks or baseline dips

**Category:** [Baseline & detector](../README.md#baseline)

<img src="../sketches/negative.svg" alt="Schematic: Negative peaks or baseline dips" width="360">

> Peaks point downward below the baseline, or the baseline dips briefly at one point. Negative peaks are often a normal consequence of the detection principle, for example at the solvent front, but unexpected ones can distort the integration of nearby peaks or reveal a wrong detector setting.

**Also called:** inverted peaks, baseline dip, peak below baseline, upside-down peak, vacancy peak, system peak

## First checks

1. Note whether the dip occurs at the solvent front, at the retention time of a known analyte, or at a time where no compound is expected.
2. Inject the sample diluent alone; if the dip appears, it comes from the diluent rather than from the analyte.
3. Compare the detector reference-wavelength and signal-polarity settings with the method.
4. Check whether the mobile phase contains a UV-absorbing additive or an ion-pair reagent.

## Quick triage

**Where does the negative peak appear?**

- *At or near the solvent front* → Sample diluent absorbs less than the mobile phase; Refractive-index difference between the sample plug and the mobile phase
- *At the retention time of an analyte that should give a positive peak* → DAD reference wavelength set where the analyte absorbs; Detector signal polarity or output inverted
- *At a fixed time, also in blank and diluent injections* → System (vacancy) peaks from mobile-phase additives; Sample diluent absorbs less than the mobile phase

**Does an injection of the diluent alone give the same dip?**

- *Yes, the diluent alone gives the dip* → Sample diluent absorbs less than the mobile phase; Refractive-index difference between the sample plug and the mobile phase; System (vacancy) peaks from mobile-phase additives
- *No, the dip appears only with the analyte* → DAD reference wavelength set where the analyte absorbs; Detector signal polarity or output inverted

## Likely causes

### 1. Sample diluent absorbs less than the mobile phase

**Likelihood:** High

When the mobile phase absorbs at the detection wavelength, because of buffers, additives or methanol at low UV, a plug of more transparent diluent passing through the cell lowers the background absorbance and appears as a negative peak, usually near the solvent front. Its size changes with the injection volume and the diluent composition.

**How to confirm**

- Inject the diluent alone and compare its dip with the one in the sample chromatogram.
- Compare the UV absorbance of the diluent and the mobile phase at the detection wavelength.

**How to fix**

- Check that the diluent was prepared exactly as the method specifies.
- Make sure analyte peaks are not integrated across the dip, following the integration approach in the method.

**Prevention**

- During method development, use the mobile phase or a closely matched solution as the diluent.

> **GMP note:** Changing the sample diluent of a validated method is a method change and can affect accuracy, so it needs change control.

### 2. Refractive-index difference between the sample plug and the mobile phase

**Likelihood:** Medium

A sample zone with a different refractive index, for example a different organic content or a high salt concentration, bends light differently in the flow cell and gives positive or negative disturbances near the solvent front, even in UV detection. With refractive-index detectors, compounds with a lower refractive index than the mobile phase give negative peaks by principle.

**How to confirm**

- Check whether the disturbance changes when the diluent composition is changed slightly in a test injection.

**How to fix**

- Use the diluent specified in the method.
- With RI detection, handle negative peaks with the polarity setting and integration approach defined in the method.

### 3. DAD reference wavelength set where the analyte absorbs

**Likelihood:** Medium

The detector subtracts the signal measured in the reference band. If the analyte also absorbs in that band, which is common for compounds that absorb into the visible region or when a wide reference bandwidth is used, its peak becomes smaller or even negative.

**How to confirm**

- Look at the analyte spectrum recorded by the DAD and check whether it absorbs within the reference band.
- Compare the reference wavelength and bandwidth with the method, using the audit trail if needed.

**How to fix**

- Use the reference wavelength and bandwidth specified in the method.

**Prevention**

- During method development, choose a reference band where no analyte absorbs, or use no reference.

> **GMP note:** The reference setting is part of the detection conditions; an incorrect setting biases peak areas, so assess the impact on any results already generated.

### 4. System (vacancy) peaks from mobile-phase additives

**Likelihood:** Medium

With UV-absorbing mobile-phase components or ion-pair reagents, an injection disturbs the equilibrium of these components on the column. The disturbance travels through the column and appears as positive or negative system peaks at reproducible times, also in blanks, and their size changes with the sample composition.

**How to confirm**

- Inject a blank and the diluent; system peaks appear at constant times in both.
- Check the concentration of the additive or ion-pair reagent against the method.

**How to fix**

- Prepare the mobile phase with the additive at exactly the specified concentration and equilibrate fully.
- Confirm that the analytes are separated from the system peaks as shown in the method validation.

**Prevention**

- During method development, adjust conditions so that system peaks do not elute close to analytes.

### 5. Detector signal polarity or output inverted

**Likelihood:** Low

Some detectors and data systems allow the signal polarity to be inverted, for example for RI or indirect detection. If all peaks, including those of the standards, point downward, an inverted polarity setting is the most likely cause.

**How to confirm**

- Compare the detector and data-system polarity settings with the method and review the audit trail for changes.

**How to fix**

- Restore the settings specified in the method and investigate how the change occurred.

## Notes for regulated laboratories

- Negative peaks next to an analyte can change its integrated area; the integration approach must follow the validated method and be applied consistently to standards and samples.
- Changing the sample diluent, the detector reference wavelength or the signal polarity is a method change unless the procedure already allows it.

## Related symptoms

- [Baseline rise, drift or humps during gradient runs](gradient-baseline-drift.md)
- [Baseline drift in isocratic runs](baseline-drift.md)
- [Ghost or unexpected peaks](ghost-peaks.md)
- [Split, doubled or shouldered peaks](split-peaks.md)

## References

- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Meyer V.R. Practical High-Performance Liquid Chromatography, 5th ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
