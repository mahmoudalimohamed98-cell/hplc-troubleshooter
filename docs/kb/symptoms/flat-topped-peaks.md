# Flat-topped (clipped) peaks

**Category:** [Peak shape](../README.md#peak-shape)

<img src="../sketches/flat-top.svg" alt="Schematic: Flat-topped (clipped) peaks" width="360">

> The top of a large peak is cut off flat or looks squared, because the detector or the data system cannot record a higher signal. Area and height are then no longer proportional to the amount injected, so results calculated from clipped peaks are wrong.

**Also called:** clipped peaks, saturated peaks, truncated peaks, square peaks, off-scale peaks, detector overload

## First checks

1. Read the absorbance (or signal) at the peak apex and compare it with the detector's linear range and the data system's input range.
2. Inject a two-fold or five-fold dilution; if the apex becomes rounded and the area falls in proportion, the signal was saturated.
3. Check whether only the largest peak is affected and whether smaller peaks look normal.
4. Confirm that sample concentration, injection volume and detection wavelength match the method.

## Quick triage

**Which peaks are flat-topped?**

- *Only the main peak in an impurity method, as on previous runs* → Detection wavelength gives a very large signal for the main compound; Sample or standard more concentrated than intended
- *Peaks that are normally on scale are now clipped* → Sample or standard more concentrated than intended; Output or data-system range set lower than the signal; High background absorbance or low lamp energy

**How high is the signal at the apex?**

- *Above the detector's specified linear range* → Signal above the detector's linear range; Sample or standard more concentrated than intended; Detection wavelength gives a very large signal for the main compound
- *Within the detector's range, yet the recorded peak is still flat* → Output or data-system range set lower than the signal

## Likely causes

### 1. Signal above the detector's linear range

**Likelihood:** High

A UV detector follows the Beer–Lambert law only up to a certain absorbance; above it, stray light and the falling amount of light reaching the photodiode make the response bend over and finally flatten. Linearity typically ends somewhere around 1–2 AU, depending on detector design and wavelength, so check the manufacturer's specification.

**How to confirm**

- Read the apex absorbance and compare it with the detector's specified linear range.
- Inject a dilution; an area that does not fall in proportion to the dilution confirms the response was non-linear.

**How to fix**

- Bring the solution into the working range by preparing it exactly as the method specifies, or by a dilution the method or SOP permits.
- Reduce the injection volume only within the allowed adjustments of USP &lt;621&gt;, and confirm system suitability.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

### 2. Sample or standard more concentrated than intended

**Likelihood:** High

A missed dilution step, a wrong volumetric flask, a weighing error or a larger injection volume than the method states can push a peak that is normally on scale into saturation. Usually only the affected solution shows clipped peaks.

**How to confirm**

- Review the preparation record (weights, flasks, pipettes, dilution factors) and the injection volume in the sequence.
- Compare the peak area with the expected area from the standard; a large excess points to a preparation error.

**How to fix**

- Prepare a fresh solution exactly as the method specifies and correct the injection volume in the sequence.

**Procedures:** [Laboratory investigation checklist for SST failures and OOS results](../procedures/lab-investigation-checklist.md)

> **GMP note:** A preparation error discovered after injection is a laboratory error; document and investigate it according to the site SOP before any re-preparation.

### 3. Output or data-system range set lower than the signal

**Likelihood:** Medium

The detector may be linear while the recorded signal is cut off by the analog output range or attenuation, the input range of an analog-to-digital converter or external integrator, or a maximum-signal setting in the data system. Clipping then occurs at exactly the same level for every peak that reaches it.

**How to confirm**

- Check whether several clipped peaks are flat at exactly the same signal level.
- Review the detector output range, attenuation and data-system input settings against the method and the instrument configuration.

**How to fix**

- Set the output and input ranges specified for the method or by the manufacturer; use digital data acquisition where available.

### 4. Detection wavelength gives a very large signal for the main compound

**Likelihood:** Medium

Methods for related substances often use a concentrated test solution and a wavelength chosen for the impurities, so the main peak may be deliberately off scale and is not used for calculation. A wrong wavelength entered in the method, or an assay run at a wavelength near the absorbance maximum with too strong a solution, also clips the main peak.

**How to confirm**

- Confirm the detection wavelength and bandwidth in the instrument method against the written method.
- Check whether the method expects the main peak to exceed the detector range and how it is handled in the calculations.

**How to fix**

- Correct the wavelength and bandwidth to the method values; do not quantify from a main peak the method treats as off scale.

> **GMP note:** The detection wavelength is not an adjustable parameter; changing it is a method change.

### 5. High background absorbance or low lamp energy

**Likelihood:** Low

A mobile phase that absorbs strongly at the detection wavelength, or a weak lamp, leaves less light for measuring the analyte. The detector then becomes non-linear or saturates at a lower analyte absorbance than usual, and baseline noise is usually higher too.

**How to confirm**

- Check the lamp intensity or reference energy reported by the detector, and the background absorbance of the mobile phase at the detection wavelength.
- Compare the solvent and additive grades with those specified in the method.

**How to fix**

- Use solvents and additives of the grade specified and with a UV cutoff well below the detection wavelength; replace the lamp if its intensity is low.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

## Notes for regulated laboratories

- Results calculated from clipped or saturated peaks are invalid; re-inject or re-prepare only as the method and SOP allow, and document the reason.
- Detector linearity over the working range is shown in method validation and instrument qualification; do not report results from signals above the validated range.

## Related symptoms

- [Peak areas higher than expected](high-response.md)
- [Non-linear calibration or poor linearity](nonlinear-calibration.md)
- [Broad peaks or low efficiency](broad-peaks.md)
- [Low lamp energy or failed intensity test (UV/DAD)](lamp-energy-low.md)

## References

- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.
- ICH Q2(R2) Validation of Analytical Procedures. International Council for Harmonisation, Step 4, 1 November 2023 (FDA final guidance March 2024; EMA effective 14 June 2024). <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures>
- United States Pharmacopeia. General Chapter &lt;1058&gt; Analytical Instrument Qualification. USP–NF.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
