# Non-linear calibration or poor linearity

**Category:** [Response, precision & calibration](../README.md#response)

<img src="../sketches/calibration-nonlinear.svg" alt="Schematic: Non-linear calibration or poor linearity" width="360">

> The responses of calibration or linearity standards do not follow a straight line; the curve bends at the top or bottom, the residuals show a pattern, or the intercept is unexpectedly large. Non-linearity biases results away from the calibration point and can fail linearity criteria in validation or routine calibration.

**Also called:** poor linearity, calibration curve bending, low correlation coefficient, linearity failure, curved calibration line, large intercept

## First checks

1. Plot the response against concentration together with the residuals, and note whether the curve bends at the high end, the low end, or scatters without a pattern.
2. Check the peak height of the highest standard, in absorbance units, against the linear range in the detector specification.
3. Review the standard preparation records, including weights, the dilution scheme, the volumetric glassware and the purity value of the reference standard.
4. Check the integration of the lowest standards for consistent baselines and peak boundaries.
5. Confirm that the regression model, weighting and range are those specified in the validated method.

## Quick triage

**Where does the curve depart from a straight line?**

- *At the highest standards, where the response flattens* → Detector response outside its linear range at the top standards; Column overload at the highest standards
- *At the lowest standards, which respond less than expected* → Adsorption losses at low concentrations; Inconsistent integration of the low-level peaks
- *At the lowest standards, which respond more than expected* → Carryover from high standards into low standards; Interfering peak or reference standard problem; Inconsistent integration of the low-level peaks
- *No single region, the points scatter around the line* → Errors in standard preparation, especially serial dilutions; Inconsistent integration of the low-level peaks
- *Low levels are inaccurate although the correlation coefficient looks good* → Unweighted regression over a wide concentration range

## Likely causes

### 1. Detector response outside its linear range at the top standards

**Likelihood:** High

At high absorbance, stray light and the detector electronics make the response rise less than the concentration, so the curve bends down at the top. Very high peaks may also look flat-topped. Where saturation starts depends on the detector, the wavelength and bandwidth, and the analyte's absorptivity at that wavelength.

**How to confirm**

- Compare the peak height of the highest standard, in absorbance units, with the linear range in the detector specification.
- Inject the top standard diluted; if its response per unit amount then matches the lower standards, the detector was saturating.

**How to fix**

- Keep standards and samples within the detector's linear range, for example by dilution, as the validated method allows.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

> **GMP note:** Changing the detection wavelength or the calibration range is a method change that needs change control and supporting validation data.

### 2. Adsorption losses at low concentrations

**Likelihood:** Medium

A roughly fixed amount of analyte can bind to glass vial surfaces, filters, tubing or active sites in the column. At high concentrations the loss is negligible, but at the lowest levels it is a large fraction of the total, so response factors fall and the line shows a negative intercept.

**How to confirm**

- Calculate the response factor (area divided by concentration) at each level; a fall at the lowest levels suggests adsorption.
- Compare filtered with centrifuged low standards, or polypropylene with glass vials, to locate the loss.

**How to fix**

- Use vial and filter materials shown not to adsorb the analyte, discard the first portion of filtrate, and use a diluent that limits adsorption, as the method allows.

### 3. Carryover from high standards into low standards

**Likelihood:** Medium

When standards are injected from high to low concentration, or concentrated samples come just before the lowest standards, carryover adds a small, roughly constant area to the next injection. This inflates the low levels and gives a positive intercept. Strongly adsorbing compounds and worn injector parts make it worse.

**How to confirm**

- Inject a blank after the highest standard and look for a peak at the analyte retention time.
- Re-run the standards from low to high concentration and compare the response factors of the low levels.

**How to fix**

- Remove the source of carryover, and improve the needle wash or injection order where the method allows.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 4. Inconsistent integration of the low-level peaks

**Likelihood:** Medium

Small peaks close to the noise are sensitive to baseline placement, peak-detection thresholds and minimum-area settings. Part of the peak may be lost, or baseline noise included, so the lowest standards scatter or are biased. Settings chosen for the top standards are often unsuitable for the lowest ones.

**How to confirm**

- Overlay the low-level chromatograms with their integration baselines and check the start and end points.
- Compare the signal-to-noise ratio of the lowest standard with the quantitation limit established in validation.

**How to fix**

- Apply the validated integration parameters consistently to all levels; any change must be justified and documented.

### 5. Errors in standard preparation, especially serial dilutions

**Likelihood:** Medium

In a serial dilution each standard is made from the previous one, so a single pipetting or volumetric error is carried into every lower level. Uncalibrated glassware, evaporation of volatile diluents and incomplete mixing add further scatter. Independent preparations from separate weighings reduce this risk.

**How to confirm**

- Review the preparation record for the dilution scheme, glassware and weights.
- Prepare an independent check standard from a separate weighing and compare it with the curve.

**How to fix**

- Re-prepare the standards with calibrated glassware, preferably from independent stock solutions where the method allows.

### 6. Unweighted regression over a wide concentration range

**Likelihood:** Medium

Over a wide concentration range the absolute error usually grows with concentration. Ordinary least squares then lets the highest standards dominate, so the line misses the low levels even when the correlation coefficient is high. A fan-shaped or curved residual plot is the typical sign.

**How to confirm**

- Plot the residuals against concentration; a fan shape or curved pattern shows that the model does not fit the data.
- Back-calculate each standard and check the relative error at the lowest levels.

**How to fix**

- Use the regression model and weighting defined in the validated method; introduce weighting or a narrower range only with justification and validation.

### 7. Column overload at the highest standards

**Likelihood:** Low

At high concentrations the column can overload, so peaks tail or broaden and retention moves slightly. Peak height then rises less than the concentration, and area can be underestimated if part of the tail is excluded by the integration. Basic compounds on silica columns overload at lower amounts than neutral ones.

**How to confirm**

- Compare the peak shape and retention time of the highest standard with the lower levels.

**How to fix**

- Reduce the amount injected, for example by dilution, within the limits of the validated method.

### 8. Interfering peak or reference standard problem

**Likelihood:** Low

A peak from the diluent, the blank or an impurity in the standard at the analyte retention time adds a constant area, which inflates the lowest levels. A wrong purity or water-content value, or stock solutions made from different standard lots, biases the slope or shifts some levels relative to others.

**How to confirm**

- Inject the diluent and a blank and look for a peak at the analyte retention time.
- Check the reference standard certificate and the purity and water-content values used in the calculation.

**How to fix**

- Remove the source of the interference, or use a reference standard of suitable purity with the correct assigned value.

## Notes for regulated laboratories

- The calibration model, range and weighting are part of the validated procedure; changing them or removing calibration levels needs scientific justification and change control.
- Do not exclude a calibration level only because it fails; investigate the cause and document any exclusion as the SOP allows.
- A high correlation coefficient alone does not prove linearity; examine the plot of the data and the residuals, in line with ICH Q2(R2).

## Related symptoms

- [Flat-topped (clipped) peaks](flat-topped-peaks.md)
- [Peak areas or heights lower than expected](low-response.md)
- [Peak areas higher than expected](high-response.md)
- [Carryover](carryover.md)
- [Poor injection precision (high area %RSD)](poor-area-precision.md)

## References

- ICH Q2(R2) Validation of Analytical Procedures. International Council for Harmonisation, Step 4, 1 November 2023 (FDA final guidance March 2024; EMA effective 14 June 2024). <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures>
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
