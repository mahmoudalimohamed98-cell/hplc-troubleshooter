# Peak areas or heights lower than expected

**Category:** [Response, precision & calibration](../README.md#response)

<img src="../sketches/small-peaks.svg" alt="Schematic: Peak areas or heights lower than expected" width="360">

> Peaks appear at the right retention time but are smaller than usual, for standards, samples or both. Low response can bias assay results, push impurities below the reporting threshold or fail sensitivity requirements, so first decide whether the injection, the solution, the detector or the integration is responsible.

**Also called:** low response, small peaks, decreased peak area, low sensitivity, low recovery, peak area too low, loss of sensitivity

## First checks

1. Decide whether standards, samples or both are low by comparing each with previous runs of the same method.
2. Compare the peak areas and heights of the standard with the last good run, using the response per unit concentration.
3. Check the injection volume, vial fill level and needle height in the method and sequence.
4. Check the detector lamp hours, the result of the last intensity test, and the wavelength and bandwidth settings.
5. Review the integration of the low peaks for split peaks, wrong baselines or missed peak parts.

## Quick triage

**Which injections are low?**

- *Both standards and samples* → Less sample injected than set (partial or short injection); Flow rate higher than specified; Wrong wavelength, bandwidth, reference wavelength or response time; Ageing UV lamp; Dirty flow-cell windows; Integration missing part of the peak
- *Only the samples; the standards are normal* → Weighing, dilution or dissolution error in the sample preparation; Analyte degraded or adsorbed before injection
- *Only the standards, compared with previous runs* → Standard solution weaker than intended (potency, expiry, weighing or dilution); Analyte degraded or adsorbed before injection

**Did the response fall suddenly or gradually?**

- *Gradually, over weeks or months* → Ageing UV lamp; Dirty flow-cell windows
- *Suddenly, from one run or one solution onwards* → Less sample injected than set (partial or short injection); Weighing, dilution or dissolution error in the sample preparation; Standard solution weaker than intended (potency, expiry, weighing or dilution); Wrong wavelength, bandwidth, reference wavelength or response time
- *During a sequence, with later injections lower* → Analyte degraded or adsorbed before injection

## Likely causes

### 1. Less sample injected than set (partial or short injection)

**Likelihood:** High

Air in the metering syringe or sample line, a partly blocked needle, a needle that does not reach the liquid in a low-volume vial or insert, a leaking rotor seal or needle seat, or a draw speed too fast for a viscous sample all reduce the volume that actually reaches the column. Areas fall for every affected injection, often with poor precision.

**How to confirm**

- Inject the same standard six times; low and variable areas point to the injector.
- Inspect the metering syringe and sample lines for air bubbles, and the injection valve and needle seat for leaks.
- Check the vial fill level and the needle height setting for the vial type used.

**How to fix**

- Purge the metering device, replace a worn needle seat or rotor seal, and reduce the draw speed for viscous samples.
- Fill vials to a suitable level and set the needle height correctly for inserts.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 2. Weighing, dilution or dissolution error in the sample preparation

**Likelihood:** High

A wrong weighing, an extra dilution, the wrong pipette or volumetric flask, incomplete dissolution or extraction from the dosage form, or precipitation when the solution is cooled (for example in a cooled autosampler) lowers the amount of analyte in the injected solution.

**How to confirm**

- Review the preparation record, balance printouts and calculations against the method.
- Inspect the solution for undissolved particles, haze or crystals.
- Check that the shaking, sonication and dilution steps were performed as written.

**How to fix**

- Prepare the solution again exactly as written, once the laboratory investigation allows a re-preparation.

> **GMP note:** If low response gives an out-of-specification or atypical result, do not re-prepare or re-inject before the laboratory investigation plan allows it.

### 3. Analyte degraded or adsorbed before injection

**Likelihood:** Medium

Light-, heat- or pH-sensitive analytes degrade in solution. Some compounds adsorb to glass vials, plastics or syringe-filter membranes, especially at low concentrations, so impurity standards and quantitation-limit solutions are most vulnerable.

**How to confirm**

- Compare a freshly prepared solution with the aged solution, and check for new degradation peaks.
- Compare a filtered portion with a centrifuged portion of the same solution to detect adsorption on the filter.
- Check the age and storage of the solution against the solution-stability data from validation.

**How to fix**

- Use the filter type and discard volume specified in the method, and protect solutions from light or heat as required.
- Prepare solutions fresh and use them within the validated stability period.

**Prevention**

- Evaluate filter adsorption and solution stability during method validation.

### 4. Standard solution weaker than intended (potency, expiry, weighing or dilution)

**Likelihood:** Medium

A standard solution that is too dilute, made from a degraded or expired reference standard, or prepared without the correct potency, water-content or salt-form correction gives low standard responses. Because sample results are calculated against the standard, low standard responses make sample results too high.

**How to confirm**

- Compare the standard response per unit concentration with previous runs.
- Prepare a second, independent standard solution and compare the two responses.
- Check the certificate of the reference standard for potency, expiry, storage and drying requirements.

**How to fix**

- Prepare a fresh standard from a valid reference standard lot, applying the correct potency factors.

### 5. Ageing UV lamp

**Likelihood:** Medium

An ageing deuterium lamp emits less light, especially at low wavelengths. Because absorbance is a ratio, peak areas often change little at first, but noise rises, the signal-to-noise ratio of small peaks falls and stray light reduces the response of concentrated peaks. Very low energy eventually triggers detector errors.

**How to confirm**

- Compare the lamp hours with the rated lifetime and check the result of the intensity test.
- Compare the baseline noise with earlier runs of the same method.

**How to fix**

- Replace the lamp, then perform the checks your SOP requires after lamp replacement, such as wavelength accuracy and intensity.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

### 6. Wrong wavelength, bandwidth, reference wavelength or response time

**Likelihood:** Medium

Detecting away from the absorbance maximum, a wide bandwidth on a narrow absorption band, a diode-array reference wavelength where the analyte absorbs, or a slower response time changes peak height and, for some settings, area. Settings can change when an old method version or another instrument's defaults are used.

**How to confirm**

- Compare the detector settings stored with the raw data with the approved method.
- With a diode-array detector, check the analyte spectrum to see where it absorbs.

**How to fix**

- Repeat the run with the detector settings of the approved method.

> **GMP note:** Reportable results must use the approved detection settings; reprocessing at another wavelength is a diagnostic step only.

### 7. Integration missing part of the peak

**Likelihood:** Medium

A threshold or peak-width setting that is too high, a baseline drawn through the peak, an incorrect tangent skim, or a peak split into two by the integrator gives areas lower than the true value. Small and tailing peaks are affected most.

**How to confirm**

- Zoom in on the baseline and peak start and end points and compare them with previous, correctly integrated runs.

**How to fix**

- Apply the integration parameters defined in the method or SOP consistently to standards and samples.

> **GMP note:** Integration changes must be scientifically justified, applied consistently and documented; manual integration needs review and must be visible in the audit trail.

### 8. Flow rate higher than specified

**Likelihood:** Medium

With a concentration-sensitive detector such as UV, the peak area is inversely proportional to the flow rate, because the analyte spends less time in the flow cell. A higher flow - from a wrong method setting, a leak or a pump fault - changes the areas of standards and samples alike, together with a shift in retention times.

**How to confirm**

- Check whether retention times and the void time are earlier than usual and the pressure higher than usual.
- Confirm the flow rate in the instrument method and measure the delivered flow.

**How to fix**

- Correct the flow setting or repair the pump, and verify the delivered flow before repeating the run.

**Procedures:** [Verify pump flow-rate accuracy](../procedures/flow-rate-verification.md)

### 9. Dirty flow-cell windows

**Likelihood:** Low

Films of precipitated buffer, adsorbed sample components or microbial growth on the flow-cell windows absorb or scatter light. Less energy reaches the detector, noise increases and, at high absorbance, the response of concentrated peaks falls.

**How to confirm**

- Run the intensity test; low energy with a lamp that is not old points to the flow cell.

**How to fix**

- Flush the flow cell with water and then an organic solvent, and clean it following the manufacturer's procedure if the energy does not recover.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

## Notes for regulated laboratories

- If low response leads to an out-of-specification or atypical result, inform the supervisor and follow the laboratory investigation procedure before re-injecting or re-preparing anything.
- Trend the standard response per unit concentration across runs; a downward trend is an early warning of detector or injector problems.

## Related symptoms

- [No peaks detected](no-peaks.md)
- [Poor injection precision (high area %RSD)](poor-area-precision.md)
- [Peak areas higher than expected](high-response.md)
- [Low lamp energy or failed intensity test (UV/DAD)](lamp-energy-low.md)
- [Response drifting through a sequence (bracketing standards fail)](response-drift-in-sequence.md)
- [SST failure: signal-to-noise (sensitivity)](sst-sn-failure.md)

## References

- U.S. FDA. Guidance for Industry: Investigating Out-of-Specification (OOS) Test Results for Pharmaceutical Production. Revision 1, May 2022. <https://www.fda.gov/media/158416/download>
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>
- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
