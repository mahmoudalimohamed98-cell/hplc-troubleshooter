# Wavelength accuracy check fails (UV/DAD)

**Category:** [Baseline & detector](../README.md#baseline)

<img src="../sketches/wavelength-shift.svg" alt="Schematic: Wavelength accuracy check fails (UV/DAD)" width="360">

> During calibration or qualification, the wavelengths measured by the detector differ from the reference values by more than the allowed tolerance. An inaccurate wavelength changes the response of analytes measured on the slope of their spectrum and can bias assay and impurity results, so the detector must not be used for GMP work until the cause is corrected.

**Also called:** wavelength calibration failure, wavelength accuracy out of tolerance, holmium oxide test failed, holmium filter test failed, wavelength verification failed, deuterium line check failed

## First checks

1. Confirm that the lamp had warmed up for the time required by the test procedure before the check was run.
2. Check that the flow cell contained the solvent specified for the test, usually water, and was free of air bubbles.
3. Confirm that the measured values were compared with the correct reference values (deuterium emission lines, the built-in holmium oxide or similar filter, or a certified reference material) and with the tolerance in your procedure.
4. Repeat the test once after correcting any obvious setup error, and record both the original and the repeat results.

## Quick triage

**Which reference points fail?**

- *The deuterium emission lines, such as 486.0 nm and 656.1 nm* → Lamp and optics not stable at the time of the test; Wavelength calibration shifted after transport, a shock or service work; Ageing lamp with weak or unstable emission
- *The deuterium lines pass but the holmium oxide filter bands fail* → Absorbing liquid in the flow cell during the test; Air bubble in the flow cell during the test; Built-in holmium oxide filter not positioned correctly or damaged; Wrong reference values or tolerance used in the evaluation
- *All points are off by a similar amount* → Wavelength calibration shifted after transport, a shock or service work; Wrong reference values or tolerance used in the evaluation

**Did the failure follow transport, a lamp change or service work?**

- *Yes, it followed transport, a lamp change or service* → Wavelength calibration shifted after transport, a shock or service work; Lamp and optics not stable at the time of the test
- *No, nothing changed since the last passing check* → Ageing lamp with weak or unstable emission; Absorbing liquid in the flow cell during the test; Wrong reference values or tolerance used in the evaluation

## Likely causes

### 1. Lamp and optics not stable at the time of the test

**Likelihood:** High

Lamp output and the temperature of the optical bench change for some time after the lamp is switched on, which slightly shifts and destabilizes the measured line positions. Test procedures usually specify a minimum warm-up time for this reason, and a test started too early may pass when repeated later.

**How to confirm**

- Check how long the lamp had been on before the test.

**How to fix**

- Allow the warm-up time specified by the manufacturer or the test procedure, then repeat the test.

### 2. Absorbing liquid in the flow cell during the test

**Likelihood:** Medium

Wavelength checks rely on sharp emission lines or absorption bands. A mobile phase that absorbs, or residual sample in the cell, weakens or distorts these features and shifts their apparent maxima, especially at low wavelengths.

**How to confirm**

- Confirm what the cell contained during the test.

**How to fix**

- Flush the cell thoroughly with the test solvent, usually HPLC-grade water, and repeat the test.

### 3. Air bubble in the flow cell during the test

**Likelihood:** Medium

A bubble in the light path scatters light and weakens and distorts the measured bands, so the detector may locate them incorrectly and report low intensity at the same time. Bubbles are common after the cell has been drained, disconnected or flushed with poorly degassed solvent.

**How to confirm**

- Look for a low or unstable intensity reading in the same test, which points to air in the cell.

**How to fix**

- Flush the cell with water (to remove any buffer), then degassed methanol or isopropanol, then water again, and repeat the test.

### 4. Wrong reference values or tolerance used in the evaluation

**Likelihood:** Medium

Reference positions differ between deuterium emission lines, holmium oxide glass filters and holmium oxide solutions, and certified filters come with their own values. Comparing against the wrong table, or using a tolerance that does not match the detector specification or the SOP, gives a false failure or a false pass.

**How to confirm**

- Check which reference values and tolerance the test or software used, and compare them with the certificate, the instrument specification and the SOP.

**How to fix**

- Correct the reference values or tolerance and re-evaluate the original raw data, documenting the reason.

> **GMP note:** Re-evaluating raw data with corrected reference values must be justified and documented; it must never be used to pass an instrument that genuinely failed.

### 5. Ageing lamp with weak or unstable emission

**Likelihood:** Medium

An old deuterium lamp gives weaker and noisier emission, so the detector cannot locate the line maxima as precisely and the result becomes erratic or fails. Low intensity at the line wavelengths also lowers the signal-to-noise ratio of the test itself, so repeated tests give scattered results.

**How to confirm**

- Run the lamp intensity test and compare the lamp hours with the expected lifetime.

**How to fix**

- Replace the lamp, allow it to warm up, then repeat the wavelength accuracy test.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

### 6. Wavelength calibration shifted after transport, a shock or service work

**Likelihood:** Medium

The position of the grating, diode array or lamp can shift when the instrument is moved, bumped or serviced, giving a similar offset at all reference points. Many detectors can recalibrate their wavelength scale with the deuterium emission lines; others need a service engineer.

**How to confirm**

- Check whether all reference points are offset in the same direction, and review the instrument history for transport or service.

**How to fix**

- Run the detector's wavelength calibration routine if your SOP allows it, then verify independently, for example with the holmium oxide filter.
- If the check still fails, label the detector out of use and call a service engineer.

> **GMP note:** Recalibration is an adjustment of a qualified instrument; record the as-found and as-left results under the qualification SOP.

### 7. Built-in holmium oxide filter not positioned correctly or damaged

**Likelihood:** Low

Detectors with a built-in holmium oxide or similar filter move it into the light path during the test. A sticking filter mechanism or a damaged filter gives weak, distorted or missing bands while the deuterium lines still pass.

**How to confirm**

- Check the test report for missing or weak filter bands and for filter-related error messages.

**How to fix**

- Have the filter mechanism serviced, and keep the detector out of use until the check passes.

## Notes for regulated laboratories

- A failed wavelength accuracy check puts the detector outside its qualified state; label it out of use, record the as-found result and assess the impact on data acquired since the last passing check according to your SOP.
- Wavelength errors matter most for analytes measured on the steep side of their spectrum; a small shift can bias results even when system suitability passes.

## Related symptoms

- [Low lamp energy or failed intensity test (UV/DAD)](lamp-energy-low.md)
- [Peak areas or heights lower than expected](low-response.md)
- [Peak areas higher than expected](high-response.md)
- [Irregular (random) baseline noise](baseline-noise-irregular.md)

## References

- United States Pharmacopeia. General Chapter &lt;1058&gt; Analytical Instrument Qualification. USP–NF.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.
- United States Pharmacopeia. General Chapter &lt;857&gt; Ultraviolet-Visible Spectroscopy. USP–NF.
- European Pharmacopoeia. 2.2.25 Absorption spectrophotometry, ultraviolet and visible. EDQM, Council of Europe.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
