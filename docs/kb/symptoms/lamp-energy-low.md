# Low lamp energy or failed intensity test (UV/DAD)

**Category:** [Baseline & detector](../README.md#baseline)

<img src="../sketches/lamp-energy.svg" alt="Schematic: Low lamp energy or failed intensity test (UV/DAD)" width="360">

> The detector reports low lamp intensity, fails its intensity test, or shows high noise because too little light reaches the photodiode. Low energy raises noise and detection limits, can stop the lamp from igniting, and puts the detector outside its qualified state.

**Also called:** low lamp intensity, lamp energy low, lamp error, lamp ignition failure, intensity test failed, reference energy low, deuterium lamp low

## First checks

1. Read the lamp hours and compare them with the manufacturer's expected lifetime and with the intensity history in the instrument logbook.
2. Fill the flow cell with the solvent specified for the test, usually HPLC-grade water, and make sure it is free of air before repeating the test.
3. Allow the warm-up time required by the test procedure, then repeat the test.
4. If the lamp was just replaced, confirm that it is the correct type, fully seated, and that the lamp counter or lamp data were reset if the detector does not do this automatically.

## Quick triage

**Is the intensity low across the whole range or mainly at low UV wavelengths?**

- *Low across the whole wavelength range* → Lamp at or near the end of its life; Wrong lamp type, lamp not seated or optics misaligned; Dirty or damaged flow-cell windows
- *Mainly at low UV wavelengths* → UV-absorbing liquid in the flow cell during the test; Dirty or damaged flow-cell windows; Lamp at or near the end of its life

**Did the problem appear right after a lamp change, transport or service work?**

- *Yes, right after a lamp change, transport or service* → Wrong lamp type, lamp not seated or optics misaligned; Lamp not warmed up before the test; Air bubble trapped in the flow cell
- *No, it developed gradually* → Lamp at or near the end of its life; Dirty or damaged flow-cell windows

## Likely causes

### 1. Lamp at or near the end of its life

**Likelihood:** High

Deuterium lamp output declines with burning hours, often most noticeably at low UV wavelengths. Once the intensity falls below the detector's limit, noise rises and the lamp may fail to ignite. Lamp life depends on the lamp type and is shortened by frequent switching on and off.

**How to confirm**

- Compare the lamp hours with the rated lifetime and review the intensity trend recorded at previous qualifications.

**How to fix**

- Replace the lamp with the type specified by the manufacturer, allow the warm-up time, and repeat the intensity and wavelength accuracy checks before use.
- Before replacing, switch the detector off (and disconnect mains power where the manual requires it) and let the lamp cool completely, because the housing gets hot enough to burn; handle the new lamp by its base, as fingerprints on the glass reduce output.

**Prevention**

- Record the intensity at each qualification or maintenance visit and plan replacement from the trend rather than waiting for failure.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

> **GMP note:** After a lamp change, complete the post-maintenance checks required by your qualification program, typically intensity and wavelength accuracy, and record them before GMP use.

### 2. Dirty or damaged flow-cell windows

**Likelihood:** High

Deposits from samples, buffer salts or microbial growth on the cell windows, or a scratched or cracked window, absorb or scatter light so that less reaches the photodiode even with a good lamp. The intensity stays low however long the lamp warms up.

**How to confirm**

- If the detector allows it, run the intensity test with the flow cell removed or with a test cell; normal intensity without the cell points to the cell.
- Compare the intensity with the cell filled with fresh water and with the mobile phase.

**How to fix**

- Flush the cell with water to remove buffer, then with isopropanol, and repeat the test.
- If the intensity does not recover, clean the cell with a solution approved by the manufacturer or replace the windows, gaskets or cell.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

### 3. UV-absorbing liquid in the flow cell during the test

**Likelihood:** Medium

Intensity tests assume that the cell contains a transparent liquid, usually water. Mobile phases with additives such as TFA or acetate, acetone used as a tracer, or residual sample absorb at low wavelengths and make a good lamp look weak. The reading recovers as soon as the cell is flushed.

**How to confirm**

- Confirm what the cell contained during the test.

**How to fix**

- Flush the cell thoroughly with the test solvent, usually HPLC-grade water, and repeat the test.

### 4. Air bubble trapped in the flow cell

**Likelihood:** Medium

A bubble in the light path scatters light and gives a low or fluctuating intensity reading that often changes between repeated tests. Bubbles are common after the cell has been drained, disconnected or flushed with poorly degassed solvent.

**How to confirm**

- If the mobile phase contains buffer, flush with water first; then flush the cell with degassed methanol or isopropanol at a flow within the cell's pressure rating and repeat the test. A higher reading confirms trapped air.

**How to fix**

- Flush with water (to remove any buffer), then degassed methanol or isopropanol, then water again, and check the cell fittings for leaks that could draw in air.

### 5. Lamp not warmed up before the test

**Likelihood:** Medium

Lamp output and spectral stability improve during the first period of operation after ignition, and the optical bench also needs time to reach a stable temperature. A test run too soon after switch-on can give a low or unstable intensity reading that passes on repetition.

**How to confirm**

- Check how long the lamp had been on before the test.

**How to fix**

- Allow the warm-up time specified by the manufacturer or the test procedure, then repeat the test.

### 6. Wrong lamp type, lamp not seated or optics misaligned

**Likelihood:** Low

A lamp that is not fully seated, the wrong lamp type, or a lamp or optical component that moved during transport sends less light through the optical path. Some detectors need a lamp-data reset or an alignment step after a lamp change.

**How to confirm**

- With the lamp switched off and cool, check the part number and that the lamp is correctly seated and connected; never look directly at a lit lamp, as its UV light can damage the eyes.

**How to fix**

- Re-install the lamp following the manual; if a new lamp and a clean cell still give low intensity, call a service engineer for optical alignment.

### 7. Lamp power supply or detector electronics fault

**Likelihood:** Low

If a new lamp and a clean, bubble-free cell still give low intensity or ignition errors, the lamp power supply, igniter or photodiode electronics may be faulty. These parts are not user-serviceable.

**How to confirm**

- Note any detector error messages and whether they persist with a new lamp.

**How to fix**

- Label the detector out of use and call a qualified service engineer.

## Notes for regulated laboratories

- A failed intensity test puts the detector outside its qualified state; label it out of use, do not run GMP samples, and assess the impact on results generated since the last passing check according to your SOP.
- Record lamp replacements, lamp hours and intensity results in the instrument logbook.

## Related symptoms

- [Irregular (random) baseline noise](baseline-noise-irregular.md)
- [Wavelength accuracy check fails (UV/DAD)](wavelength-accuracy-failure.md)
- [Peak areas or heights lower than expected](low-response.md)
- [SST failure: signal-to-noise (sensitivity)](sst-sn-failure.md)
- [Baseline drift in isocratic runs](baseline-drift.md)

## References

- United States Pharmacopeia. General Chapter &lt;1058&gt; Analytical Instrument Qualification. USP–NF.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
