# Retention times scattering from run to run

**Category:** [Retention time](../README.md#retention)

<img src="../sketches/rt-scatter.svg" alt="Schematic: Retention times scattering from run to run" width="360">

> Retention times jump back and forth between injections instead of staying constant or drifting in one direction. The scatter usually comes from unstable solvent delivery, poor re-equilibration between gradient runs or temperature swings, and it makes peak identification, integration and relative retention unreliable.

**Also called:** retention time variability, RT scatter, irregular retention times, retention time not reproducible, poor retention time precision, retention time RSD high

## First checks

1. Look at the pressure trace of several runs; an unstable or cycling pressure points to the pump.
2. Check whether all peaks move together, or mainly the early peaks of a gradient run, which points to re-equilibration.
3. Inspect the pump, purge valve, injector and column fittings for leaks or salt deposits.
4. Confirm that the solvents are degassed, the degasser shows no error and the reservoirs are not running low.
5. Check that the column oven is on and stable, and that the time between injections is the same throughout the sequence.

## Quick triage

**Does the pump pressure fluctuate more than usual?**

- *Yes, the pressure is cycling or unstable* → Air bubbles in a pump head; Sticking or dirty check valve; Worn pump piston seals; Leak between the pump and the column
- *No, the pressure is steady* → Inaccurate or inconsistent solvent proportioning; Insufficient or inconsistent re-equilibration between gradient runs; Column temperature fluctuating

**How is the mobile phase delivered?**

- *Gradient, and mainly the early peaks vary* → Insufficient or inconsistent re-equilibration between gradient runs; Inaccurate or inconsistent solvent proportioning
- *Isocratic, mixed online from two or more channels* → Inaccurate or inconsistent solvent proportioning; Air bubbles in a pump head
- *Isocratic, from a single premixed reservoir* → Air bubbles in a pump head; Sticking or dirty check valve; Leak between the pump and the column; Column temperature fluctuating

## Likely causes

### 1. Air bubbles in a pump head

**Likelihood:** High

Air that enters a pump chamber, from insufficiently degassed solvent, a failed degasser, an empty reservoir or a loose inlet connection, is compressed on each stroke instead of liquid being delivered. The flow becomes irregular, the pressure fluctuates and retention times scatter from run to run.

**How to confirm**

- Compare the pressure ripple with the value recorded when the pump was working well.
- Check the degasser status, the reservoir levels and the inlet lines for visible bubbles.

**How to fix**

- Purge each channel through the purge valve until the pressure is stable, then re-equilibrate the column.
- Make sure every solvent inlet filter is fully submerged and every inlet connection is tight.

**Prevention**

- Keep reservoirs well filled, use the online degasser and allow cold solvents to reach room temperature before use.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md)

### 2. Sticking or dirty check valve

**Likelihood:** High

A check valve that sticks open or closes slowly, often because of particles, buffer crystals or a valve that has dried out, lets solvent flow backwards on some pump strokes. The delivered volume then varies from stroke to stroke, so the pressure cycles and retention times scatter.

**How to confirm**

- Watch the pressure trace for a pattern that repeats with the pump strokes.
- Purge the pump; if the problem returns quickly, a check valve is the likely cause.

**How to fix**

- Flush the pump with water to remove buffer, then with an organic solvent such as isopropanol, and re-test.
- Clean or replace the check valve cartridge following the manufacturer's instructions.

**Prevention**

- Flush buffers out of the pump with water at the end of each working day.

**Procedures:** [Clean or replace check valves](../procedures/check-valve-service.md)

### 3. Insufficient or inconsistent re-equilibration between gradient runs

**Likelihood:** High

After each gradient the column must return to the starting composition. If the re-equilibration time is too short, or the time between injections varies (for example after a pause, a long autosampler wash or a change in injection cycle), each run starts from a slightly different column state. Early-eluting peaks are affected most.

**How to confirm**

- Compare the retention of the first injection after a pause with that of consecutive injections.
- Check that the post-run or re-equilibration time in the instrument method matches the approved method.

**How to fix**

- Use the re-equilibration time specified in the method and keep the injection cycle identical for every injection.
- Run a blank gradient before the system suitability injections so the first injections start from the same state as later ones.

**Prevention**

- Establish a re-equilibration time during method development that gives reproducible retention, and write it into the method.

### 4. Leak between the pump and the column

**Likelihood:** Medium

A leak at a fitting, the purge valve, the injection valve or a pump seal loses part of the flow before it reaches the column. Because the leak rate changes with pressure and with how the seal or fitting moves, the delivered flow and therefore the retention times vary between runs.

**How to confirm**

- Inspect each connection from pump to column inlet with a lint-free tissue, and check leak trays and leak-sensor messages.
- Compare the operating pressure with the usual value for the method.

**How to fix**

- Re-make or replace the leaking fitting, or replace the worn rotor seal or pump seal.

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md)

### 5. Worn pump piston seals

**Likelihood:** Medium

Worn piston seals let solvent slip past the piston irregularly, so the delivered flow varies from stroke to stroke and from run to run. Liquid or buffer crystals at the seal-wash outlet or behind the pump head are common signs.

**How to confirm**

- Check the seal-wash outlet and the area behind the pump head for liquid or crystals.
- Measure the flow rate volumetrically and compare it with the set flow.

**How to fix**

- Replace the piston seals, inspect the pistons, and verify the flow rate before returning the pump to use.

**Prevention**

- Use seal wash with buffered mobile phases and replace seals on a preventive maintenance schedule.

**Procedures:** [Verify pump flow-rate accuracy](../procedures/flow-rate-verification.md)

### 6. Inaccurate or inconsistent solvent proportioning

**Likelihood:** Medium

Low-pressure mixing pumps meter each solvent through a proportioning valve in short pulses. A sticking valve, a partly blocked solvent inlet filter on one channel or a very small percentage of one channel gives a composition that changes from run to run. In reversed-phase a change of only a fraction of a percent of organic solvent shifts the retention of strongly retained peaks noticeably.

**How to confirm**

- As a diagnostic run, deliver a premixed mobile phase from a single channel; if retention becomes stable, the proportioning is at fault.
- Inspect the solvent inlet filter of each channel for discoloration or partial blockage.

**How to fix**

- Clean or replace blocked solvent inlet filters and purge every channel.
- Have the proportioning valve tested and, if necessary, replaced by a qualified service engineer.

> **GMP note:** Switching between premixed and online-mixed mobile phase can change retention slightly; use the diagnostic run only for troubleshooting and analyze samples as the method is written.

### 7. Column temperature fluctuating

**Likelihood:** Medium

Without stable temperature control, retention follows changes in room temperature, such as air-conditioning cycles, that can be fast enough to change retention from one run to the next. Mobile phase entering a heated column without pre-heating can also make the column temperature less stable at high flow rates.

**How to confirm**

- Confirm that the oven is on, closed, at the setpoint and showing a stable actual temperature.
- Compare the pattern of retention times with the air-conditioning cycle or the laboratory temperature record.

**How to fix**

- Use a column oven at the method temperature, with the pre-heater or heat exchanger the method or system design requires.

**Prevention**

- Keep the instrument away from air-conditioning outlets and direct sunlight.

## Notes for regulated laboratories

- Retention time scatter that moves a peak outside its identification window or fails a system suitability limit invalidates the affected run; investigate according to the SOP rather than widening the windows afterwards.
- After pump repairs such as seal or check-valve replacement, perform the post-maintenance checks required by your qualification program, for example flow-rate verification, before returning the instrument to GMP use.

## Related symptoms

- [Retention times drifting gradually](retention-time-drift.md)
- [Sudden shift in retention times (all peaks)](retention-time-shift.md)
- [Pressure fluctuating or cycling](pressure-fluctuation.md)
- [Poor injection precision (high area %RSD)](poor-area-precision.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- United States Pharmacopeia. General Chapter &lt;1058&gt; Analytical Instrument Qualification. USP–NF.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
