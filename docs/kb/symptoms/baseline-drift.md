# Baseline drift in isocratic runs

**Category:** [Baseline & detector](../README.md#baseline)

<img src="../sketches/drift.svg" alt="Schematic: Baseline drift in isocratic runs" width="360">

> During an isocratic run the baseline moves steadily up or down instead of staying flat. Drift distorts the integration of broad and late peaks and can hide small impurities; it usually means the system is not yet stable or the mobile phase is changing.

**Also called:** drifting baseline, rising baseline, falling baseline, wandering baseline, unstable baseline, baseline not stable

## First checks

1. Note when the drift happens (only after start-up, throughout the day, or only after certain samples), because each pattern points to a different cause.
2. Check how long the column and detector were equilibrated before the first injection and compare this with the method or SOP.
3. Compare the column-oven setpoint with its readout and note any change in room temperature or air flow around the instrument.
4. Check the preparation date of the mobile phase and whether the reservoir was kept covered.

## Quick triage

**When does the drift occur?**

- *Mainly in the first hour after the instrument is switched on* → Detector lamp and optics not yet stable after switch-on; Column not fully equilibrated with the mobile phase; Changes in column, mobile-phase or flow-cell temperature
- *Throughout the day, following the room or oven temperature* → Changes in column, mobile-phase or flow-cell temperature
- *Gradually over hours as the mobile phase ages* → Mobile phase composition changing through evaporation; UV-absorbing impurities or degradation products in the mobile phase
- *After certain samples, together with broad humps* → Strongly retained material bleeding from the column

**Which detector and settings are used?**

- *Refractive index (RI) detector* → Refractive index detector not thermally stable or reference cell not purged
- *DAD with a reference wavelength switched on* → DAD reference wavelength where the mobile phase absorbs, or different from the method
- *UV or DAD without a reference wavelength* → Changes in column, mobile-phase or flow-cell temperature; Column not fully equilibrated with the mobile phase; Detector lamp and optics not yet stable after switch-on

## Likely causes

### 1. Changes in column, mobile-phase or flow-cell temperature

**Likelihood:** High

Temperature affects the refractive index of the liquid in the flow cell, the absorbance of some mobile-phase components and the amount of mobile-phase additive held on the column. A column without an oven, an oven that is still settling, or an instrument standing in the air stream of a vent gives slow drift that follows the temperature. Refractive-index and low-UV detection are affected most.

**How to confirm**

- Compare the drift with the oven readout and the room temperature over the same period.
- Check that the column is actually inside the oven and that no vent, window or heat source affects the instrument.

**How to fix**

- Thermostat the column at the method temperature and allow the system to stabilize before injecting.
- Shield the instrument from drafts and insulate the tubing between the column and the detector.

**Prevention**

- Place instruments away from air-conditioning vents, windows and heat sources.

### 2. Column not fully equilibrated with the mobile phase

**Likelihood:** High

After a change of mobile phase, or after storage in another solvent, the stationary phase slowly takes up buffer ions, additives or ion-pair reagents. Until equilibrium is reached, the baseline drifts and retention times move. Ion-pair, HILIC and normal-phase methods need much longer equilibration than plain reversed-phase methods.

**How to confirm**

- Inject a standard repeatedly and watch whether the baseline and the retention times settle with time.
- Compare the equilibration time used with the method or SOP.

**How to fix**

- Equilibrate for longer before starting the sequence; typically 10–20 column volumes for reversed phase, and considerably more for ion-pair and HILIC methods.

**Prevention**

- Dedicate columns to ion-pair methods and define the equilibration time in the SOP or sequence.

### 3. Detector lamp and optics not yet stable after switch-on

**Likelihood:** Medium

After the lamp is switched on, its output and the temperature of the optical bench change for some time, and the baseline drifts until both are stable. A new lamp may need a longer burn-in period. Drift from warm-up decreases steadily with time, which distinguishes it from temperature cycling.

**How to confirm**

- Check how long the lamp had been on before the first injection.
- Record the baseline with the flow on and see whether the drift decreases with time.

**How to fix**

- Allow the warm-up time recommended by the manufacturer or SOP before starting; for UV detectors this is typically 30 minutes or more, and longer for RI detectors.

### 4. Mobile phase composition changing through evaporation

**Likelihood:** Medium

Volatile components such as acetonitrile, methanol, ammonia, formic acid or TFA evaporate selectively from an open or vigorously sparged reservoir, so the composition and the background absorbance change slowly during the day. The effect is larger for small volumes, warm laboratories and long sequences.

**How to confirm**

- Check whether the reservoir is covered and how long the mobile phase has been in use or sparged.
- Compare the drift with that of a freshly prepared mobile phase.

**How to fix**

- Prepare fresh mobile phase and keep reservoirs covered with vented caps.
- Limit helium sparging, if it is used at all, to a short initial degassing, because it strips volatile components.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 5. UV-absorbing impurities or degradation products in the mobile phase

**Likelihood:** Medium

Impurities in solvents or water, degraded additives, peroxides in unstabilized tetrahydrofuran or microbial growth in aqueous buffers raise and change the background absorbance over time, which appears as drift and sometimes as extra noise.

**How to confirm**

- Compare the baseline with a mobile phase freshly prepared from new reagent lots and freshly purified water.
- Check the age of the buffer and inspect the reservoir for cloudiness or growth.

**How to fix**

- Replace the mobile phase with a fresh batch made from HPLC-grade reagents, and clean the reservoir.

**Prevention**

- Prepare aqueous buffers in amounts that will be used within their assigned expiry, and do not top up old mobile phase.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 6. Strongly retained material bleeding from the column

**Likelihood:** Medium

Sample components such as excipients, oils or polymers that the isocratic mobile phase elutes only slowly leave the column over many runs. The baseline rises or wanders, and broad humps appear that change from run to run.

**How to confirm**

- Replace the column with a zero-dead-volume union; if the drift disappears, the column is the source.
- Inject blanks before and after a strong-solvent wash and compare the baselines.

**How to fix**

- Wash the column with a strong solvent following the manufacturer's instructions, and replace it if the baseline does not recover.
- Add a column wash at the end of sample sequences and use a guard column.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 7. Refractive index detector not thermally stable or reference cell not purged

**Likelihood:** Medium

Refractive-index detectors respond to very small changes in temperature and composition. The reference cell must contain the same mobile phase as the sample cell, and the optical unit must be at a stable temperature; otherwise the baseline drifts for a long time.

**How to confirm**

- Check that the reference cell was purged with the current mobile phase and that the detector temperature control is on and stable.

**How to fix**

- Purge the reference cell with fresh mobile phase, set the detector temperature control as the method specifies, and allow a long stabilization time.
- Insulate the tubing from the column to the detector and keep the room temperature stable.

### 8. DAD reference wavelength where the mobile phase absorbs, or different from the method

**Likelihood:** Low

A reference wavelength compensates for lamp fluctuations and refractive-index changes only if nothing absorbs within the reference band. If the background absorbance at the reference wavelength changes, for example as the mobile phase ages, the corrected signal drifts. Switching the reference on or off also changes the baseline compared with the validated method.

**How to confirm**

- Compare the reference wavelength and bandwidth with the method, using the audit trail if needed.

**How to fix**

- Use exactly the reference setting the method was validated with, including no reference if that was validated.

> **GMP note:** The reference wavelength is part of the detection conditions; changing it alters peak areas and needs justification and change control.

## Notes for regulated laboratories

- Start system suitability injections only when the baseline and retention times are stable, and define the equilibration time in the SOP so it is applied consistently.
- Do not change integration events selectively for individual injections to compensate for drift; any change must be justified, applied consistently and documented.

## Related symptoms

- [Baseline rise, drift or humps during gradient runs](gradient-baseline-drift.md)
- [Retention times drifting gradually](retention-time-drift.md)
- [Late-eluting peaks from previous injections](late-eluting-peaks.md)
- [Irregular (random) baseline noise](baseline-noise-irregular.md)
- [Low lamp energy or failed intensity test (UV/DAD)](lamp-energy-low.md)

## References

- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Meyer V.R. Practical High-Performance Liquid Chromatography, 5th ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
