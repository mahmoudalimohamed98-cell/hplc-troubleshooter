# Irregular (random) baseline noise

**Category:** [Baseline & detector](../README.md#baseline)

<img src="../sketches/noise-irregular.svg" alt="Schematic: Irregular (random) baseline noise" width="360">

> The baseline is rough or erratic with no repeating pattern. Random noise raises detection and quantitation limits, makes small peaks hard to integrate and is most often caused by air, contamination or a weak lamp rather than by the column.

**Also called:** random noise, noisy baseline, erratic baseline, high baseline noise, fuzzy baseline, short-term noise

## First checks

1. Stop the flow with the detector on; noise that continues points to the lamp, the flow-cell windows or the electronics, while noise that stops points to bubbles, contamination or the pump.
2. Run the detector's lamp intensity test and compare the result with the value recorded at the last qualification.
3. Check that the degasser is working and that the mobile phase is fresh, filtered and made from HPLC-grade reagents.
4. Look for leaks at the column outlet, the flow-cell connections and the pump.

## Quick triage

**Does the noise continue when the flow is stopped?**

- *It continues with no flow* → Ageing lamp with low energy; Dirty flow-cell windows; Poor grounding, loose cables or electrical interference
- *It stops when the flow stops* → Air bubbles in the detector flow cell; Contaminated or particle-laden mobile phase; Degasser failure or insufficient degassing; Small leak in the flow path

**Did the noise start after a particular event?**

- *Gradually, as the lamp hours increased* → Ageing lamp with low energy
- *After a new mobile phase batch or a change of solvent* → Contaminated or particle-laden mobile phase; Degasser failure or insufficient degassing; Air bubbles in the detector flow cell
- *After work on fittings, the column or the flow cell* → Small leak in the flow path; Air bubbles in the detector flow cell
- *After injecting dirty or concentrated samples* → Dirty flow-cell windows

## Likely causes

### 1. Air bubbles in the detector flow cell

**Likelihood:** High

Dissolved air comes out of solution when the mobile phase warms up or the pressure drops after the column. Small bubbles passing through or sticking in the flow cell scatter light and give a rough, erratic baseline with occasional spikes. When air-saturated water and organic solvent are mixed, the mixture can hold less gas than the two solvents held separately, so un-degassed mixtures release bubbles readily.

**How to confirm**

- Confirm that the degasser is switched on and that its status or vacuum reading is normal.
- If the mobile phase contains buffer, flush with water first; then flush the cell with degassed methanol or isopropanol at a flow within the cell's pressure rating. A quieter baseline afterwards confirms trapped air.

**How to fix**

- Remove the bubbles with degassed methanol or isopropanol (after a water flush if the mobile phase contains buffer), flush with water again, then return to the degassed mobile phase.
- If the manufacturer recommends it, fit a back-pressure restrictor to the detector outlet; never block the outlet completely, as excess pressure can crack the cell windows.

**Prevention**

- Degas mobile phases, let them reach room temperature before use, and maintain the degasser.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md), [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 2. Ageing lamp with low energy

**Likelihood:** High

Lamp output falls with burning hours, and an old lamp may also flicker. With less light reaching the photodiode, each reading contains relatively more noise. The effect is largest where little light gets through, such as at low UV wavelengths with an absorbing mobile phase, and it does not depend on the flow.

**How to confirm**

- Compare the lamp hours with the manufacturer's expected lifetime.
- Run the lamp intensity test and compare it with the qualification record and the intensity trend in the logbook.

**How to fix**

- Replace the lamp, allow the specified warm-up time, and repeat the intensity and wavelength accuracy checks before use.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

> **GMP note:** After a lamp change, complete the post-maintenance checks required by your qualification program and record them before releasing the detector for GMP work.

### 3. Dirty flow-cell windows

**Likelihood:** Medium

Films of sample residue, precipitated buffer or microbial growth on the cell windows reduce the light reaching the photodiode, so the relative noise rises even with a good lamp. A contaminated cell also traps bubbles more easily, which adds further noise and spikes.

**How to confirm**

- Fill the cell with clean water and run the intensity test; low intensity with a lamp that is not old points to dirty windows.
- Review recent samples for concentrated, oily or poorly soluble materials.

**How to fix**

- Flush the cell with water to remove buffer, then with isopropanol, and repeat the intensity test.
- If the intensity does not recover, clean the cell with a solution approved by the manufacturer or replace the windows and gaskets.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

### 4. Contaminated or particle-laden mobile phase

**Likelihood:** Medium

Low-grade solvents, poorly purified water, microbial growth in old aqueous buffers or particles from unfiltered salts raise the background absorbance and pass through the cell as random noise. A high background absorbance also reduces the light reaching the detector, which makes the noise worse.

**How to confirm**

- Prepare fresh mobile phase from HPLC-grade solvents and freshly purified water, filter it and compare the noise.
- Check the age of the aqueous phase and inspect the reservoir and inlet filter for cloudiness or growth.

**How to fix**

- Replace the mobile phase with a freshly prepared, filtered batch; clean the reservoir and replace the inlet filter if it is discolored.

**Prevention**

- Do not top up old mobile phase with new, and label each batch with its preparation and expiry date.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 5. Degasser failure or insufficient degassing

**Likelihood:** Medium

A failed or leaking vacuum degasser, or a mobile phase that was never degassed, lets dissolved gas reach the pump and the detector. The result is a noisy baseline, bubbles in the flow cell and often an unstable pressure as well. The problem can appear gradually as the degasser's vacuum pump or chamber deteriorates.

**How to confirm**

- Check the degasser status, vacuum reading and error log.
- Compare the noise with a mobile phase degassed offline.

**How to fix**

- Have the degasser repaired or serviced; degas offline as a temporary measure where the method allows it.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md), [Purge and prime the pump](../procedures/pump-purge-and-prime.md)

### 6. Small leak in the flow path

**Likelihood:** Medium

A slow leak at the column outlet, the detector inlet or a pump fitting makes the flow and pressure unsteady, and a loose connection on the suction side can draw in air. Both give an irregular baseline. Leaks on the high-pressure side usually also show as a lower pressure than normal.

**How to confirm**

- Touch each fitting with a folded tissue and look for dampness or salt crystals.
- Check the pressure trace for small, irregular fluctuations.

**How to fix**

- Tighten or remake the leaking fitting without over-tightening it, and replace damaged tubing or ferrules.

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md)

### 7. Poor grounding, loose cables or electrical interference

**Likelihood:** Low

Loose signal cables, a poor earth connection or electrically noisy equipment nearby can add random noise and spikes to the signal. Because it does not come from the flow path, this noise continues with the flow stopped and looks the same with any mobile phase or column.

**How to confirm**

- Stop the flow and observe the baseline; check whether the noise coincides with the use of other equipment.
- With the instrument switched off, check that signal and power cables are firmly connected.

**How to fix**

- Connect the instrument to a properly grounded outlet and separate signal cables from power cables.
- Leave electrical faults inside the instrument to a qualified service engineer.

### 8. Detector settings that admit more noise

**Likelihood:** Low

A shorter response time, a narrower bandwidth or a narrower slit than the method specifies lets more noise through or reduces the light reaching the photodiode, so the baseline looks noisier without any hardware fault.

**How to confirm**

- Compare the response time, data rate, bandwidth and slit settings with the method and the last good run, using the audit trail if needed.

**How to fix**

- Restore the detector settings specified in the method.

## Notes for regulated laboratories

- Higher noise can make a run fail signal-to-noise or LOQ system suitability; correct the cause rather than relying on smoothing or changed integration events.
- After repairs to the detector, such as a lamp or flow-cell change, perform the checks required by your qualification program before GMP use.

## Related symptoms

- [Regular (periodic) baseline noise](baseline-noise-regular.md)
- [Spikes on the baseline](baseline-spikes.md)
- [Low lamp energy or failed intensity test (UV/DAD)](lamp-energy-low.md)
- [Pressure fluctuating or cycling](pressure-fluctuation.md)
- [SST failure: signal-to-noise (sensitivity)](sst-sn-failure.md)

## References

- United States Pharmacopeia. General Chapter &lt;1058&gt; Analytical Instrument Qualification. USP–NF.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
