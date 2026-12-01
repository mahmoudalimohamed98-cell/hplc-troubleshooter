# Regular (periodic) baseline noise

**Category:** [Baseline & detector](../README.md#baseline)

<img src="../sketches/noise-regular.svg" alt="Schematic: Regular (periodic) baseline noise" width="360">

> The baseline shows a repeating, wave-like pattern with a fixed period instead of a flat line. Periodic noise raises detection and quantitation limits, can cause a signal-to-noise failure and usually points to the pump, solvent mixing or temperature control rather than to the column.

**Also called:** periodic noise, cyclic baseline noise, wavy baseline, sinusoidal baseline, baseline ripple, pump pulsation noise

## First checks

1. Measure the period of the noise and compare it with the pressure trace; noise that rises and falls with the pressure ripple points to the pump.
2. Stop the flow for a few minutes with the detector on; if the pattern disappears, the cause is in the flow path (pump, mixing, temperature), not in the detector electronics.
3. Check whether the noise appears only with online-mixed mobile phases or with UV-absorbing additives such as TFA at low wavelengths.
4. Compare the column-oven readout and the room temperature with the noise period; slow cycles of several minutes often follow an air-conditioning unit.

## Quick triage

**How does the noise relate to the pump and the flow?**

- *It follows the pressure ripple or the pump stroke* → Air bubble trapped in a pump head; Sticking or leaking check valve; Worn pump piston seal
- *It appears only when solvents are mixed online, worst with TFA or other UV-absorbing additives* → Incomplete mixing of online-blended solvents; Faulty or dirty proportioning valve (low-pressure mixing pumps)
- *It has a long period of minutes that matches oven or room temperature cycles* → Cycling column or flow-cell temperature
- *It continues with the flow stopped* → Electrical interference or poor grounding; Detector response time shorter than the method requires

## Likely causes

### 1. Air bubble trapped in a pump head

**Likelihood:** High

A bubble in a pump chamber compresses on each stroke, so that stroke delivers less solvent. Pressure and flow pulse with the pump cycle, and any absorbance or refractive-index difference in the mobile phase turns the pulsation into a regular baseline wave. Air usually enters when a reservoir runs low, an inlet filter is blocked or the degasser fails.

**How to confirm**

- Compare the pressure ripple with the normal value recorded for the instrument; a much larger ripple in step with the noise points to the pump.
- Look for bubbles in the solvent inlet lines and check that every inlet filter is fully immersed and the degasser shows no error.

**How to fix**

- Purge the affected channel with degassed solvent at a high flow rate through the purge valve.
- If the air does not clear, prime the channel with a syringe at the purge outlet, then purge again.

**Prevention**

- Degas mobile phases, keep inlet filters clean and submerged, and never let a reservoir run dry during a sequence.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md)

### 2. Sticking or leaking check valve

**Likelihood:** High

Check valves that close late or leak back, because of buffer crystals, particles or a worn ball and seat, make one stroke of the pump deliver less than the others. The pressure trace shows a regular dip at the same point of every pump cycle, and the baseline follows it. The problem often appears after buffers were left standing in the pump.

**How to confirm**

- Watch the pressure trace; a regular dip on every cycle that remains after purging points to a check valve rather than to air.
- Check the instrument logbook for when the check valves were last cleaned or replaced, and whether buffer was left in the pump.

**How to fix**

- Flush the pump with water to dissolve buffer salts, then with isopropanol or methanol, and re-test the pressure ripple.
- Clean or replace the check valve or its cartridge following the manufacturer's procedure, observing the flow-direction mark.

**Prevention**

- Flush buffers out of the pump with water before shutdown and storage.

**Procedures:** [Clean or replace check valves](../procedures/check-valve-service.md)

### 3. Incomplete mixing of online-blended solvents

**Likelihood:** High

When the pump blends solvents online, each proportioning cycle or pump stroke delivers small packets of each solvent. If the mixer cannot smooth them out, the packets reach the detector as a regular ripple. The effect is strongest with UV-absorbing additives at low wavelengths, for example TFA at 210–220 nm, where a tiny change in composition gives a large change in absorbance.

**How to confirm**

- Run the same composition from a single premixed bottle through one channel; if the ripple disappears, mixing is the cause.
- Check whether the noise period matches the proportioning cycle or the pump stroke.

**How to fix**

- For isocratic methods, prepare the mobile phase premixed as written in the method instead of blending it online.
- For gradient methods, a larger mixer smooths the ripple but adds dwell volume; assess the effect on the method before using it.

> **GMP note:** Changing the mixer or the way the mobile phase is blended can alter gradient retention times and must be assessed and documented before validated gradient methods are run.

### 4. Worn pump piston seal

**Likelihood:** Medium

A worn piston seal lets solvent escape past the piston during the delivery stroke, so flow and pressure pulse with the pump cycle. Leaking solvent, salt crystals behind the pump head or an increasing seal-wash volume are typical signs. Seals wear faster with buffers, abrasive particles and high pressures.

**How to confirm**

- Inspect the back of each pump head and the seal-wash outlet for liquid or salt crystals.
- Compare the age of the seals or the volume pumped with the preventive maintenance schedule.

**How to fix**

- Replace the piston seals and inspect the pistons for scratches, replacing any that are damaged.
- If the manufacturer specifies a wear-in procedure for new seals, run it before returning the pump to use.

**Prevention**

- Use the seal-wash function when running buffers, and flush buffers out before shutdown.

### 5. Faulty or dirty proportioning valve (low-pressure mixing pumps)

**Likelihood:** Medium

In pumps that mix solvents at low pressure, a proportioning valve that sticks or leaks delivers inaccurate solvent packets. The composition ripples with the proportioning cycle, giving periodic noise that is worse for some channel combinations, often together with retention-time variability.

**How to confirm**

- Compare the noise using different channel combinations, or with a premixed solvent through one channel; noise linked to one channel points to its valve.
- Run a step-gradient composition test with a UV-absorbing tracer and compare the measured steps with the set values.

**How to fix**

- Purge all channels and flush them with water, then with organic solvent, to remove deposits.
- Clean or replace the proportioning valve following the manufacturer's procedure, or call a service engineer.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md), [Measure gradient dwell volume](../procedures/dwell-volume-measurement.md)

### 6. Cycling column or flow-cell temperature

**Likelihood:** Medium

Air-conditioning units, drafts and poorly controlled column ovens produce slow temperature cycles. Temperature changes the refractive index of the liquid in the flow cell and the equilibrium of mobile-phase components on the column, so the baseline rises and falls with a period of minutes. Refractive-index detection and low-UV detection are the most sensitive.

**How to confirm**

- Compare the noise period with the oven readout and a room temperature log, and look for air vents or sunlight on the instrument.
- Check that the column is inside a working oven and that the tubing from the column to the detector is not exposed to drafts.

**How to fix**

- Thermostat the column at the method temperature and allow the system to stabilize before injecting.
- Shield the instrument from air vents and insulate the tubing between the column and the detector.

### 7. Electrical interference or poor grounding

**Likelihood:** Low

Equipment that switches on and off on the same power supply, such as compressors, heaters or refrigerators, or a poor earth connection can couple a regular signal into the detector or its signal cables. This noise continues when the flow is stopped and often matches the switching cycle of the other equipment.

**How to confirm**

- Stop the flow; if the pattern continues, note whether it coincides with other equipment switching on and off.
- With the instrument switched off, check that signal and power cables are secure and that the instrument is connected to a properly grounded outlet.

**How to fix**

- Connect the instrument to a dedicated, grounded supply or a line conditioner, and route signal cables away from power cables.
- Leave electrical fault-finding inside the instrument to a qualified service engineer.

### 8. Detector response time shorter than the method requires

**Likelihood:** Low

The detector response time (time constant or filter) and the data rate control how much short-term fluctuation reaches the data system. A response time much shorter than the method specifies lets pump pulsation and electronic noise through, so a small periodic disturbance becomes clearly visible.

**How to confirm**

- Compare the response time, data rate and bandwidth with the method and with the last good run, using the audit trail if needed.

**How to fix**

- Restore the detector settings specified in the method.

> **GMP note:** Detector settings are part of the analytical procedure; changing them to suppress noise needs justification and, for validated methods, change control.

## Notes for regulated laboratories

- Periodic noise can cause a signal-to-noise system suitability failure; correct the cause rather than adding smoothing or changing integration settings.
- Record pump maintenance such as seal, check-valve and mixer changes in the instrument logbook.

## Related symptoms

- [Pressure fluctuating or cycling](pressure-fluctuation.md)
- [Irregular (random) baseline noise](baseline-noise-irregular.md)
- [Baseline rise, drift or humps during gradient runs](gradient-baseline-drift.md)
- [Retention times scattering from run to run](retention-time-variable.md)
- [SST failure: signal-to-noise (sensitivity)](sst-sn-failure.md)

## References

- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
