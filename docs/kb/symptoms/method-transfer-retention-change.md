# Gradient method behaves differently on another instrument

**Category:** [Retention time](../README.md#retention)

<img src="../sketches/rt-shift.svg" alt="Schematic: Gradient method behaves differently on another instrument" width="360">

> A gradient method that works on one HPLC gives different retention times, resolution or even elution order when it is run on another instrument, model or laboratory. The most common reason is a different dwell (gradient delay) volume, but solvent mixing, column temperature control, extra-column volume and detector settings also differ between systems.

**Also called:** method transfer problem, dwell volume difference, gradient delay volume, different results on another HPLC, HPLC to UHPLC transfer, instrument-to-instrument differences

## First checks

1. Compare the dwell volumes of the two instruments, and measure them if they are not known.
2. Check whether peaks near the start of the gradient are affected more than late peaks; that pattern points to the dwell volume.
3. Run the same column and the same mobile phase batch on both instruments to separate instrument effects from column or mobile phase effects.
4. Compare the column oven design, pre-heating, connection tubing and flow-cell volume of the two systems.
5. Compare every method parameter stored with the raw data, including detector data rate, response time, bandwidth and reference wavelength.

## Quick triage

**Which peaks are affected most?**

- *Peaks near the start of the gradient shift and their resolution changes; late peaks change less* → Different dwell (gradient delay) volume; Different gradient formation and mixing (pump design, mixer volume)
- *Peaks are broader or tail more on the new system, especially early ones* → Different extra-column volume (tubing, fittings, flow cell); Different detector settings or flow cell
- *Selectivity changes for particular pairs, independent of where they elute* → Different column thermostatting (still air, forced air, block heater, pre-heating); Different gradient formation and mixing (pump design, mixer volume)
- *Early peaks are distorted or split only on the new system* → Different injector design, loop size or injection behavior; Different extra-column volume (tubing, fittings, flow cell)

**What kind of transfer is it?**

- *From HPLC to UHPLC, or to a system with much smaller internal volumes* → Different dwell (gradient delay) volume; Different extra-column volume (tubing, fittings, flow cell); Different detector settings or flow cell
- *Between two HPLC models or brands* → Different dwell (gradient delay) volume; Different gradient formation and mixing (pump design, mixer volume); Different column thermostatting (still air, forced air, block heater, pre-heating)
- *From a low-pressure mixing (quaternary) pump to a high-pressure mixing (binary) pump, or the reverse* → Different dwell (gradient delay) volume; Different gradient formation and mixing (pump design, mixer volume)

## Likely causes

### 1. Different dwell (gradient delay) volume

**Likelihood:** High

The dwell volume is the volume between the point where the solvents are mixed and the column inlet. On a system with a larger dwell volume the gradient reaches the column later, so each run starts with a longer, unplanned isocratic hold at the initial composition; on a smaller one the gradient arrives earlier. Peaks eluting near the start of the gradient move most and their resolution can change. Dwell volumes differ several-fold between instrument designs.

**How to confirm**

- Measure the dwell volume of both systems and calculate the expected time difference as the dwell-volume difference divided by the flow rate.
- Compare that calculated time difference with the observed shift of the gradient-eluted peaks.

**How to fix**

- Where the method or the allowed adjustments of USP &lt;621&gt; permit it, compensate for the difference, for example by adjusting the initial isocratic hold or using an instrument feature that offsets the gradient start.
- Otherwise, choose a receiving instrument whose dwell volume is close to the one used during validation.

**Prevention**

- State the dwell volume of the instrument used for validation in the method, and record each instrument's dwell volume in its qualification file.

**Procedures:** [Measure gradient dwell volume](../procedures/dwell-volume-measurement.md)

> **GMP note:** Compensating for dwell volume beyond what the method or USP &lt;621&gt; allows is a method change and needs change control.

### 2. Different gradient formation and mixing (pump design, mixer volume)

**Likelihood:** Medium

Low-pressure mixing (quaternary) pumps proportion the solvents before the pump, while high-pressure mixing (binary) pumps combine the output of two pumps; mixer volumes also differ. These designs form the gradient with different accuracy and smoothness, especially at very low or very high percentages of one solvent and with additives such as trifluoroacetic acid, which can change retention and add baseline noise.

**How to confirm**

- Compare the pump type and installed mixer on both instruments.
- Run the step-gradient test used for dwell-volume measurement on both systems and compare the shape and height of the steps.

**How to fix**

- Install the mixer specified in the method or used during validation.
- Where differences remain, evaluate them in the transfer protocol before routine use.

**Procedures:** [Measure gradient dwell volume](../procedures/dwell-volume-measurement.md)

### 3. Different column thermostatting (still air, forced air, block heater, pre-heating)

**Likelihood:** Medium

Column ovens differ in how they heat the column and the incoming mobile phase. Still-air ovens, forced-air ovens and block heaters, with or without an eluent pre-heater, give different actual temperatures inside the column at the same setpoint, especially at high flow rates or far from room temperature. Because the retention and selectivity of ionizable compounds depend on temperature, critical pairs can move.

**How to confirm**

- Compare the oven designs and whether a pre-heater or heat exchanger is used on each instrument.
- Verify the actual oven temperature of the receiving instrument with a calibrated probe.

**How to fix**

- Use the same pre-heating arrangement as during validation, and keep any temperature change within the allowed adjustments.

### 4. Different extra-column volume (tubing, fittings, flow cell)

**Likelihood:** Medium

Connection tubing, fittings, the injector and the detector flow cell broaden peaks outside the column. Moving a method to a system with larger internal volumes, or running a small column on an older system, lowers efficiency and resolution, mainly for early and narrow peaks.

**How to confirm**

- Compare the internal diameter and length of the connection tubing and the flow-cell volume on both systems.
- Compare the plate count of an early peak obtained on both instruments with the same column.

**How to fix**

- Use connection tubing and a flow cell suited to the column dimensions, and re-make fittings so the tubing bottoms out in each port.

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md)

### 5. Different detector settings or flow cell

**Likelihood:** Medium

Data rate, response time, bandwidth, slit width, reference wavelength and flow-cell path length often have different defaults on different instruments. They change peak height, noise, apparent efficiency and sometimes the area of small or partly resolved peaks.

**How to confirm**

- Compare every detector parameter stored with the raw data on both instruments.

**How to fix**

- Set the detector parameters specified in the method; where the method is silent, use the settings applied during validation and document them.

### 6. Different injector design, loop size or injection behavior

**Likelihood:** Low

Autosamplers differ in loop size, injection mode and needle design. Flow-through needle designs place the sample path in the gradient flow, which adds to the dwell volume. With strong sample solvents or large injection volumes, early peaks can distort on one system and not on another.

**How to confirm**

- Compare the injection mode, loop volume and needle-wash settings of the two autosamplers.
- As a diagnostic only, inject a smaller volume and check whether early peak shape recovers.

**How to fix**

- Use the injection settings applied during validation, and keep the sample solvent and volume as specified in the method.

## Notes for regulated laboratories

- Transfer methods between instruments or laboratories according to a documented protocol with predefined acceptance criteria (see USP &lt;1224&gt;).
- Adjustments made to run the method on the new instrument must stay within the allowed adjustments of USP &lt;621&gt;; anything beyond them is a method change that needs change control and verification or validation.
- Record instrument-specific settings (dwell volume, mixer, oven type, tubing) used for the transfer so the conditions can be reproduced.

## Related symptoms

- [Sudden shift in retention times (all peaks)](retention-time-shift.md)
- [Loss of resolution](loss-of-resolution.md)
- [Changed selectivity or elution order](selectivity-change.md)
- [Broad peaks or low efficiency](broad-peaks.md)
- [Baseline rise, drift or humps during gradient runs](gradient-baseline-drift.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- United States Pharmacopeia. General Chapter &lt;1224&gt; Transfer of Analytical Procedures. USP–NF.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
