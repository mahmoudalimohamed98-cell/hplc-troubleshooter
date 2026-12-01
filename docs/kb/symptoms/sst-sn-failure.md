# SST failure: signal-to-noise (sensitivity)

**Category:** [System suitability failures (GMP)](../README.md#sst)

<img src="../sketches/noise-irregular.svg" alt="Schematic: SST failure: signal-to-noise (sensitivity)" width="360">

> The signal-to-noise ratio of the peak in the sensitivity or reporting-threshold solution is below the limit in the monograph or validated method, so results near that level cannot be relied on. Either the peak is too small, the noise is too high, or the ratio is not measured the way the method prescribes.

**Also called:** S/N failure, sensitivity solution fails, signal to noise too low, LOQ solution not detected, reporting threshold check fails

## First checks

1. Stop the sequence, do not report results from the run, and record the failure as the site SOP requires.
2. Confirm that the sensitivity solution was prepared at the correct dilution, is within its validated stability period, and that the right peak is evaluated.
3. Check how the data system measures noise against the method, including which blank or region is used, the width and position of the noise window, and the noise definition.
4. Compare the blank baseline and the peak with the last passing run to decide whether the noise rose or the peak became smaller.
5. Confirm wavelength, bandwidth, reference wavelength, response time and data rate against the method.

## Quick triage

**Compared with the last passing run, is the noise higher or the peak smaller?**

- *Noise is higher and the peak height is similar* → Aging UV lamp with low light energy; Dirty or contaminated flow cell windows; Air bubbles in the flow cell; Mobile phase with a high UV background or impurities; Detector settings different from the method
- *The peak is smaller or broader and the noise is similar* → Sensitivity solution diluted, stored or prepared incorrectly; Broader peak from column wear, with the same area but lower height; Detector settings different from the method
- *Both look like a passing run and only the ratio differs* → Noise measured in the wrong region, from the wrong blank or by another definition

**What does the baseline of the blank look like in the noise window?**

- *Random, fuzzy noise* → Aging UV lamp with low light energy; Dirty or contaminated flow cell windows; Mobile phase with a high UV background or impurities
- *Sharp spikes* → Air bubbles in the flow cell
- *Drift or small peaks inside the noise window* → Noise measured in the wrong region, from the wrong blank or by another definition; Mobile phase with a high UV background or impurities

## Likely causes

### 1. Sensitivity solution diluted, stored or prepared incorrectly

**Likelihood:** High

Sensitivity solutions are very dilute, so small dilution errors, adsorption onto glass or filters, degradation and evaporation change the peak noticeably. The peak is smaller than in earlier runs even though the baseline noise is unchanged. Problems are more likely when the solution is made by several serial dilutions.

**How to confirm**

- Compare the peak height and area with previous passing runs at the same level.
- Review the dilution scheme, glassware, filters and the age of the solution against its validated stability.

**How to fix**

- Prepare a fresh sensitivity solution exactly as written and inject it promptly.

### 2. Aging UV lamp with low light energy

**Likelihood:** High

As a deuterium lamp ages its light output falls, especially at short UV wavelengths, and the baseline noise rises. The signal-to-noise ratio declines gradually over the lamp's life and fails first at the lowest concentrations. Lamp hours are only a guide; the detector intensity test shows the actual light output.

**How to confirm**

- Check the lamp operating hours and run the detector intensity test, comparing the result with earlier tests.

**How to fix**

- Replace the lamp, allow it to warm up and stabilize, and run the detector checks required after a lamp change.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

### 3. Noise measured in the wrong region, from the wrong blank or by another definition

**Likelihood:** Medium

USP &lt;621&gt; and Ph. Eur. 2.2.46 calculate the signal-to-noise ratio as 2H/h, where H is the peak height and h is the peak-to-peak noise of a blank injection measured over a defined window around the retention time of the peak. A different blank, a region with drift or small peaks, a different window or a root-mean-square noise definition all give a different ratio.

**How to confirm**

- Check in the processing method which injection supplies the noise, where the noise window lies and how wide it is.
- Recalculate S/N from the peak height and the peak-to-peak noise of the blank with the calculators and compare with the reported value.

**How to fix**

- Correct the noise settings under change control so that they match the method, then reprocess with the reason documented.

**Procedures:** [Laboratory investigation checklist for SST failures and OOS results](../procedures/lab-investigation-checklist.md)

### 4. Dirty or contaminated flow cell windows

**Likelihood:** Medium

Films deposited from samples, buffers or mobile phase additives absorb or scatter light, so less light reaches the detector and noise increases. The effect looks like an aging lamp but does not improve with a new lamp. Proteins, surfactants and buffer salts left to dry in the cell are common sources.

**How to confirm**

- Run the intensity test with the flow cell filled with clean water and compare with earlier results.

**How to fix**

- Flush the flow cell with water and then a suitable organic solvent; clean or replace it as the manufacturer describes if the noise stays high.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

### 5. Air bubbles in the flow cell

**Likelihood:** Medium

Gas coming out of solution in the flow cell, often after poor degassing or when the pressure at the cell outlet is very low, produces spikes and irregular noise that can fall inside the noise window. Methanol and water release dissolved gas when they mix, which makes thorough degassing especially important.

**How to confirm**

- Look for sharp spikes in the blank, and check the degasser and the detector outlet tubing.

**How to fix**

- Degas the mobile phase and flush the cell at a higher flow rate; if the manufacturer recommends it, fit a back-pressure restrictor to the detector outlet within the cell's pressure rating.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

### 6. Mobile phase with a high UV background or impurities

**Likelihood:** Medium

Low-grade solvents, old or contaminated additives such as trifluoroacetic acid, and buffers that absorb at the detection wavelength raise the background absorbance. Less light reaches the detector and noise increases, particularly at short wavelengths. Aqueous buffers kept too long can grow bacteria, which has a similar effect and can add peaks.

**How to confirm**

- Compare the background absorbance or reference energy reported by the detector with earlier runs of the same method.
- Prepare the mobile phase from fresh reagents of the specified grade and compare the noise.

**How to fix**

- Use fresh solvents, water and additives of the grade the method specifies, and replace aged mobile phase.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 7. Detector settings different from the method

**Likelihood:** Medium

Wavelength, bandwidth, slit, reference wavelength, response time and data rate all affect signal and noise. A wrong wavelength lowers the signal, a reference wavelength at which the analyte absorbs reduces the peak, and a short response time or high data rate increases the measured noise.

**How to confirm**

- Compare every detector parameter in the instrument method with the written method.

**How to fix**

- Restore the specified detector settings and repeat the test.

> **GMP note:** The detection wavelength is not an allowed adjustment; changing it, or other detector settings fixed in the validated method, is a method change.

### 8. Broader peak from column wear, with the same area but lower height

**Likelihood:** Medium

The signal-to-noise ratio uses peak height. When a worn column broadens the peak, the area stays about the same but the height falls, so S/N drops even though the detector is working normally. Plate number and symmetry usually show the same trend.

**How to confirm**

- Compare the width and plate number of the sensitivity peak with earlier passing runs.

**How to fix**

- Clean or replace the column, then repeat the test.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

## Notes for regulated laboratories

- Results from a run that fails system suitability are not reported; document the failure and the investigation as the site SOP requires.
- The blank, noise region and calculation settings are part of the validated processing method; changing them needs justification, documentation and review in the audit trail.
- The S/N limit comes from the monograph or validated method; the S/N equation is in the project calculators.

## Related symptoms

- [Irregular (random) baseline noise](baseline-noise-irregular.md)
- [Regular (periodic) baseline noise](baseline-noise-regular.md)
- [Spikes on the baseline](baseline-spikes.md)
- [Low lamp energy or failed intensity test (UV/DAD)](lamp-energy-low.md)
- [Peak areas or heights lower than expected](low-response.md)
- [SST failure: replicate-injection %RSD](sst-rsd-failure.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- European Pharmacopoeia. 2.2.46 Chromatographic separation techniques. EDQM, Council of Europe. Harmonized version implemented 1 January 2023 (Ph. Eur. 11.0); S/N noise window revised in Supplement 11.3.
- ICH Q2(R2) Validation of Analytical Procedures. International Council for Harmonisation, Step 4, 1 November 2023 (FDA final guidance March 2024; EMA effective 14 June 2024). <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures>
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
