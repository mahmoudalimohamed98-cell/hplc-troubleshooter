# No peaks detected

**Category:** [Response, precision & calibration](../README.md#response)

<img src="../sketches/no-peaks.svg" alt="Schematic: No peaks detected" width="360">

> The chromatogram shows a flat baseline, or only the solvent front, where peaks are expected. The cause can lie anywhere from the vial to the data system, so check the simple things first: was anything injected, did mobile phase flow, and was the detector on and recording the right signal?

**Also called:** missing peaks, flat chromatogram, nothing detected, blank chromatogram, empty chromatogram, peak not found

## First checks

1. Check that the pump runs at the method flow rate with normal pressure and that mobile phase drips from the detector outlet.
2. Check that the detector lamp is on and the detector shows no error message.
3. Confirm the vial position, that the vial contains enough solution, and that the injector log shows no error.
4. Inject a freshly prepared reference standard; if it gives peaks, look at the sample preparation.
5. Check that the data system records the correct detector signal and wavelength channel.

## Quick triage

**Is there any baseline disturbance (solvent front or injection dip) near the void time?**

- *No, the baseline is completely flat* → Nothing injected (empty or wrong vial, needle not reaching the liquid, blocked needle, air drawn); Detector lamp off, failed or not ready; No mobile phase flow; Data system not recording the detector signal
- *Yes, the injection disturbance is visible but there are no analyte peaks* → Sample prepared incorrectly or analyte degraded; Wrong detection wavelength, reference wavelength or signal channel; Analyte not eluting within the run time, or eluting in the void; Analyte has no usable UV absorbance under the chosen conditions

**Does a freshly prepared reference standard give peaks?**

- *Yes, the standard is normal; only the sample shows nothing* → Sample prepared incorrectly or analyte degraded
- *No, the standard shows no peaks either* → Nothing injected (empty or wrong vial, needle not reaching the liquid, blocked needle, air drawn); Detector lamp off, failed or not ready; Wrong detection wavelength, reference wavelength or signal channel; No mobile phase flow; Data system not recording the detector signal; Analyte not eluting within the run time, or eluting in the void

## Likely causes

### 1. Nothing injected (empty or wrong vial, needle not reaching the liquid, blocked needle, air drawn)

**Likelihood:** High

The autosampler may sample from the wrong or an empty position, the needle may not reach the liquid in a low-volume vial or insert, a blocked needle or sample line can stop sample uptake, and the metering device may draw air. Some autosamplers log an error in these cases; others continue without any warning.

**How to confirm**

- Compare the vial positions in the sequence with the tray, and check the fill level of each vial.
- Check the autosampler log for errors, and confirm that the liquid level in a vial drops after several injections.
- Check the needle height setting when vial inserts or low-volume vials are used.

**How to fix**

- Correct the vial positions, fill vials to a suitable level, and set the needle height for the vial type in use.
- Clean or replace a blocked needle, needle seat or sample loop, and purge the metering device.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 2. Detector lamp off, failed or not ready

**Likelihood:** High

If the lamp is off, for example switched off by a timer or at the end of the previous sequence, has failed to ignite, or the detector is in an error state, the signal stays flat. Some data systems still record a baseline from a detector whose lamp is not lit.

**How to confirm**

- Check the lamp status, lamp hours and error log on the detector or in the data system.
- Run the detector's intensity or self test.

**How to fix**

- Switch on the lamp and allow the warm-up time required by the SOP or the manufacturer before injecting.
- Replace a failed lamp, letting the housing cool first and never looking directly at a lit lamp, then perform the checks your SOP requires after lamp replacement.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

### 3. Wrong detection wavelength, reference wavelength or signal channel

**Likelihood:** Medium

If the method uses a wavelength where the analyte barely absorbs, because of a typing error, an old method version or a diode-array signal set to the wrong channel, peaks may be tiny or invisible even though the injection worked. A diode-array reference wavelength set where the analyte absorbs can also cancel most of the signal.

**How to confirm**

- Compare the wavelength, bandwidth and reference wavelength stored with the raw data with the approved method.
- With a diode-array detector, inspect the stored spectra or extract the chromatogram at another wavelength to see whether the analyte is present.

**How to fix**

- Correct the detector settings in the method and repeat the run.

> **GMP note:** Extracting a different wavelength from stored spectra is a diagnostic step only; reportable results must use the detection settings of the approved method.

### 4. No mobile phase flow

**Likelihood:** Medium

If the pump has stopped, for example after an over-pressure or leak shutdown, an empty reservoir or an air lock, or a valve is in the wrong position, the sample never reaches the detector. The pressure reading is usually zero or far below normal.

**How to confirm**

- Check the pump status, the pressure reading and whether mobile phase drips from the detector outlet.
- Check the reservoir levels and the pump log for shutdown messages.

**How to fix**

- Refill the reservoirs, purge the pump, clear the cause of any shutdown and re-equilibrate before re-injecting.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md)

### 5. Sample prepared incorrectly or analyte degraded

**Likelihood:** Medium

The wrong solution placed in the vial, a missed weighing or dilution step, a sample that did not dissolve or extract, or an analyte that degraded in solution can all give no peak at the expected time while the standard injection is normal.

**How to confirm**

- Review the preparation record and calculations against the method.
- Inspect the sample solution for undissolved material or haze, and check how long it has been kept and under what conditions.

**How to fix**

- Prepare the sample again exactly as written, once the laboratory investigation allows a re-preparation.

> **GMP note:** A missing peak in a sample with a normal standard must be investigated before any re-preparation; keep all solutions until the investigation is complete.

### 6. Data system not recording the detector signal

**Likelihood:** Low

A disconnected or misconfigured detector, an analog cable connected to the wrong input, the wrong signal selected in the acquisition method, or a detector missing from the instrument configuration means that the data system stores a flat line even though the detector sees peaks.

**How to confirm**

- Compare the detector's own real-time signal or display with the signal recorded by the data system.
- Check the instrument configuration and the signal selected in the acquisition method.

**How to fix**

- Correct the configuration or cabling, then repeat the run.

> **GMP note:** Changes to the data-system configuration of a qualified instrument should go through the site's change control for computerized systems.

### 7. Analyte not eluting within the run time, or eluting in the void

**Likelihood:** Low

With a mobile phase that is far too weak, the analyte stays on the column and may appear in a later run as a ghost peak. With one far too strong, or the wrong column, it may elute unresolved in the solvent front.

**How to confirm**

- Check whether the solvent front is unusually large, and whether peaks appear when the run is extended or a strong-solvent wash is run.
- Compare the mobile phase and column with the method.

**How to fix**

- Correct the mobile phase or column, and clean the column if strongly retained material has accumulated.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 8. Analyte has no usable UV absorbance under the chosen conditions

**Likelihood:** Low

Compounds without a suitable chromophore, such as sugars and many aliphatic compounds, give little or no UV response unless they are detected at low wavelength, derivatized or measured with another detector (refractive index, evaporative light scattering, charged aerosol or mass spectrometry). This usually appears during method development or when a method written for another detector is run on a UV system.

**How to confirm**

- Check which detector the method specifies and look up the UV spectrum of the analyte.

**How to fix**

- Use the detector and detection conditions specified in the method.

## Notes for regulated laboratories

- Treat a missing peak in a sample, when the standards are normal, as a potential out-of-specification result; notify the supervisor and keep all solutions until the laboratory investigation is complete.
- Record instrument errors and their resolution in the instrument logbook.

## Related symptoms

- [Peak areas or heights lower than expected](low-response.md)
- [Pump will not prime or deliver solvent](pump-not-priming.md)
- [Low lamp energy or failed intensity test (UV/DAD)](lamp-energy-low.md)
- [Late-eluting peaks from previous injections](late-eluting-peaks.md)
- [System pressure lower than normal or zero](low-pressure.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- U.S. FDA. Guidance for Industry: Investigating Out-of-Specification (OOS) Test Results for Pharmaceutical Production. Revision 1, May 2022. <https://www.fda.gov/media/158416/download>
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
