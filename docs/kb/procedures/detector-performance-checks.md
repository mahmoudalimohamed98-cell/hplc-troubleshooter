# Check UV/DAD detector performance

> Check that a UV or diode-array detector has enough lamp intensity, reads the correct wavelength, and gives a quiet, stable baseline, and clean the flow cell when it is the cause of a problem. Low intensity, a dirty cell or air in the cell raise noise and lower sensitivity; a wavelength error changes responses.

## When to use

- As part of instrument qualification (OQ/PQ) and periodic performance checks.
- When baseline noise, drift or spikes increase, when signal-to-noise fails, or when the detector reports low lamp energy.
- After a lamp change, flow-cell work or relocation of the instrument.

## Safety

- Never look into a lit lamp; deuterium lamps emit ultraviolet light that harms the eyes and skin.
- Before touching or replacing a lamp, switch the detector off (and disconnect mains power where the manual requires it, because lamp supplies use high ignition voltages) and let the lamp cool; lamp housings get very hot.
- Handle a new lamp by its base and do not touch the glass envelope; fingerprints burn onto it.
- Do not open detector covers beyond the lamp and flow-cell access described in the user manual.

## Materials

- Detector user manual and the qualification (OQ/PQ) procedure
- HPLC-grade water, methanol or isopropanol
- Flow-cell cleaning solutions approved by the detector manufacturer
- Spare lamp
- Restriction capillary, if the manufacturer recommends one for removing bubbles
- Instrument logbook

## Steps

1. Switch on the lamp and let the detector warm up with mobile phase or water flowing for the time the manufacturer specifies (typically at least 30 minutes, and longer for noise and drift tests).
2. Flush the flow cell with filtered, degassed HPLC-grade water or methanol at a steady flow and confirm that the signal is stable and free of spikes.
3. Run the lamp intensity test from the detector or data system with a transparent solvent in the cell; compare the result with earlier results and the replacement limit, and note the lamp hours.
4. Run the wavelength accuracy test with the built-in holmium oxide filter or the deuterium emission lines at 486.0 and 656.1 nm, with a transparent solvent in the cell, and compare with the acceptance limit.
5. Record the baseline under the conditions in the qualification procedure and calculate noise and drift the way the procedure defines them.
6. Compare all results with the acceptance criteria and with the trend of earlier checks; falling intensity with rising noise points to an ageing lamp or a dirty flow cell.
7. If intensity is low or noise is high, clean the flow cell by flushing with water, then with methanol or isopropanol; use only cleaning solutions the manufacturer approves for that cell, and flush with water afterwards.
8. To remove trapped air, flush at a higher flow within the cell's pressure rating with degassed solvent, or fit a restriction capillary at the cell outlet if the manufacturer recommends it; never block the outlet completely.
9. Repeat the intensity test after cleaning; if it is still low, let the lamp cool, replace it as the manual describes, warm up again and repeat the wavelength test and any checks the SOP requires after a lamp change.
10. Check the detector settings in the method (wavelength, bandwidth, reference wavelength, response time and data rate), because wrong settings can look like a performance problem.
11. Record the results, lamp hours and any work done in the instrument logbook.

## Typical acceptance

- Typically, lamp intensity is above the minimum given by the manufacturer or the SOP and in line with the trend of earlier checks.
- Typically, wavelength accuracy is within the specification of the detector or the qualification procedure (commonly ±1 to ±2 nm).
- Typically, noise and drift are within the qualification limits under the defined test conditions.

## Notes

- Methods at low UV wavelengths (around 200–230 nm), where lamp intensity is already low, usually show the effect of an aging lamp first.
- A wavelength test that fails right after a lamp change often needs the recalibration routine in the manual before it is repeated.
- Plan detector checks within the instrument qualification schedule described in USP &lt;1058&gt;.

<sub>Typical values only - your SOP, the method and the manufacturer's specification take precedence.</sub>

## Related symptoms

- [Low lamp energy or failed intensity test (UV/DAD)](../symptoms/lamp-energy-low.md)
- [Wavelength accuracy check fails (UV/DAD)](../symptoms/wavelength-accuracy-failure.md)
- [Irregular (random) baseline noise](../symptoms/baseline-noise-irregular.md)
- [Regular (periodic) baseline noise](../symptoms/baseline-noise-regular.md)
- [Baseline drift in isocratic runs](../symptoms/baseline-drift.md)
- [Spikes on the baseline](../symptoms/baseline-spikes.md)
- [SST failure: signal-to-noise (sensitivity)](../symptoms/sst-sn-failure.md)
- [Peak areas or heights lower than expected](../symptoms/low-response.md)

## References

- United States Pharmacopeia. General Chapter &lt;1058&gt; Analytical Instrument Qualification. USP–NF.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.
- United States Pharmacopeia. General Chapter &lt;857&gt; Ultraviolet-Visible Spectroscopy. USP–NF.
- European Pharmacopoeia. 2.2.25 Absorption spectrophotometry, ultraviolet and visible. EDQM, Council of Europe.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
