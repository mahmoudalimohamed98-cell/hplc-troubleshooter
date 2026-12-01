# System pressure higher than normal

**Category:** [Pressure, flow & leaks](../README.md#pressure)

<img src="../sketches/pressure-high.svg" alt="Schematic: System pressure higher than normal" width="360">

> The pump pressure is clearly above the value normally seen for this method, column and flow rate, or the pump stops with an over-pressure error. High pressure shortens the life of columns and pump seals and usually means that something in the flow path is partly blocked.

**Also called:** high backpressure, high back pressure, over-pressure, overpressure shutdown, pressure limit exceeded, pressure too high, blocked column

## First checks

1. Compare the pressure with the value recorded in the instrument or column logbook for the same method, column, flow rate and temperature; pressure is only high relative to its normal value.
2. Confirm the method settings (flow rate, mobile phase composition, column temperature) and that the specified column, with the right length, internal diameter and particle size, is installed.
3. Note whether the pressure rose suddenly, for example after an injection or a mobile phase change, or crept up over many runs.
4. Replace the column with a union and measure the pressure again to find out whether the restriction is in the column or in the instrument.

## Quick triage

**Does the pressure return to normal when the column (and guard) is replaced by a union?**

- *Yes, the column or guard column is restricted* → Blocked in-line filter, guard column or column inlet frit; Buffer salt precipitating at high organic solvent content; Sample or excipients precipitating when they meet the mobile phase
- *No, the pressure stays high with a union in place of the column* → Blocked, crushed or kinked capillary tubing; Blocked purge-valve frit, pump outlet filter or mixer; Blocked autosampler needle, needle seat or sample loop; Worn injection-valve rotor seal shedding particles; Restriction after the column (detector flow cell or outlet tubing)
- *The pressure is normal for the method once the settings are corrected* → Method conditions that raise the pressure (flow rate, viscosity, temperature or column)

**Did the pressure rise suddenly or gradually?**

- *Suddenly, after a mobile phase change or at high organic content in a gradient* → Buffer salt precipitating at high organic solvent content; Method conditions that raise the pressure (flow rate, viscosity, temperature or column)
- *Suddenly, after injecting a particular sample* → Sample or excipients precipitating when they meet the mobile phase; Blocked in-line filter, guard column or column inlet frit; Blocked autosampler needle, needle seat or sample loop
- *Gradually, over many injections* → Blocked in-line filter, guard column or column inlet frit; Worn injection-valve rotor seal shedding particles

## Likely causes

### 1. Blocked in-line filter, guard column or column inlet frit

**Likelihood:** High

Particles from unfiltered samples and mobile phases, from worn pump seals and from the injector rotor seal collect at the first fine filter in the flow path. The in-line filter, guard cartridge or column inlet frit is the usual location, and the pressure rises as more of the frit is covered. Peak tailing or splitting often appears at the same time.

**How to confirm**

- Replace the column with a union; if the pressure falls to the normal system value, the restriction is in the column, guard column or pre-column filter.
- Remove the guard cartridge or in-line filter and measure again; a large drop in pressure identifies the blocked part.

**How to fix**

- Replace the in-line filter frit or the guard cartridge.
- If the column inlet frit is blocked and the manufacturer permits it, reverse the column and flush it to waste at low flow, never into the detector; otherwise replace the column.

**Prevention**

- Filter or centrifuge samples and filter buffered mobile phases (typically 0.45 µm, or 0.2 µm for sub-2 µm columns).
- Use an in-line filter or guard column and replace it on a schedule or at a defined pressure increase.

**Procedures:** [Locate a pressure restriction](../procedures/isolate-blockage.md), [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 2. Buffer salt precipitating at high organic solvent content

**Likelihood:** Medium

Phosphate and other inorganic buffers become much less soluble as the proportion of organic solvent rises. When buffered mobile phase meets a high-organic solvent, at the end of a gradient, in the mixer, or when a system is switched from buffer straight to pure organic solvent, salt can crystallize in the mixer, capillaries, frits or column and the pressure jumps.

**How to confirm**

- Check whether the pressure jumped when the organic proportion was highest or right after switching from a buffered mobile phase to pure organic solvent.
- Look for white deposits at fittings, the mixer, the purge outlet and the column inlet.
- Mix the buffer and the organic solvent in a clear vial at the highest proportion the method reaches and look for cloudiness.

**How to fix**

- Flush the affected parts, and the column at low flow, with buffer-free water or a low-organic water mixture to redissolve the salt, then re-equilibrate with the method mobile phase.
- Always pass through a buffer-free intermediate solvent (same water–organic ratio without buffer) before switching to high-organic solvent for washing or storage.

**Prevention**

- During method development, keep the buffer concentration and the maximum organic proportion within the buffer's solubility limit and confirm it with a mixing test.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md), [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 3. Sample or excipients precipitating when they meet the mobile phase

**Likelihood:** Medium

A sample dissolved in a solvent much stronger than, or poorly miscible with, the mobile phase, or close to its solubility limit, can precipitate in the injector or at the column head when it mixes with the mobile phase. Insoluble excipients that pass sample preparation do the same. The pressure rises after injections of that sample but not after blanks or standards.

**How to confirm**

- Mix a few drops of the sample solution with mobile phase in a clear vial and look for cloudiness or particles.
- Check whether the pressure steps up after each sample injection but not after blank or standard injections.

**How to fix**

- Prepare the sample exactly as described in the method, including the specified diluent and any filtration or centrifugation step.
- Replace the guard cartridge or in-line filter, then clean or replace the column if the pressure does not recover.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

> **GMP note:** Changing the sample diluent or adding a filtration step is a change to the procedure unless the method already allows it; filter compatibility and recovery must be shown before a new filter is used.

### 4. Method conditions that raise the pressure (flow rate, viscosity, temperature or column)

**Likelihood:** Medium

Column pressure is proportional to flow rate, mobile phase viscosity and column length, and inversely proportional to the square of the particle diameter and, at a fixed flow rate, to the square of the column internal diameter. A wrong flow-rate entry, a column oven that is off or below its set point, a viscous solvent mixture (methanol–water mixtures are much more viscous than either pure solvent), or a longer or smaller-particle column than intended all raise the pressure without any blockage.

**How to confirm**

- Compare the flow rate, temperature, mobile phase and installed column (length, internal diameter, particle size) with the method and the column logbook.
- Check that the column oven is switched on and has reached its set temperature before the run starts.

**How to fix**

- Correct the method parameter or install the specified column.
- Let the column oven reach its set point and the pressure stabilize before starting injections.

> **GMP note:** Any change to flow rate, column temperature or column dimensions made to lower the pressure must stay within the allowed adjustments of USP &lt;621&gt; or be handled through change control.

### 5. Blocked, crushed or kinked capillary tubing

**Likelihood:** Medium

Narrow-bore capillaries between pump, injector, column and detector can be blocked by particles or salt, or crushed by overtightened fittings and sharp bends. The pressure stays high even when the column is replaced by a union.

**How to confirm**

- With a union in place of the column, stop the pump and wait for zero pressure before opening each connection, working from the detector back towards the pump; restart at low flow and read the pressure. When the pressure falls sharply, the restriction is in the part just removed from the flow path.
- Inspect capillaries for kinks, flattened sections and ferrules swaged onto crushed tubing.

**How to fix**

- Replace the blocked or damaged capillary with one of the same internal diameter and length.
- Back-flushing a short capillary with water can clear it, but replacement is usually quicker and more reliable.

**Procedures:** [Locate a pressure restriction](../procedures/isolate-blockage.md), [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md)

### 6. Blocked autosampler needle, needle seat or sample loop

**Likelihood:** Medium

Particles from samples or cored septum fragments can block the needle, the needle-seat capillary or the sample loop. In flow-through-needle designs these parts are in the high-pressure flow path during the run, so a blockage raises the system pressure and can also cause small or missing peaks.

**How to confirm**

- Switch the injection valve to bypass (or disconnect the autosampler from the flow path) and see whether the pressure falls.
- Look for septum fragments in vials and check that the septa and needle type are those recommended for the autosampler.

**How to fix**

- Clean or replace the needle seat, needle or loop following the manufacturer's maintenance procedure.

**Prevention**

- Filter or centrifuge samples and use septa that do not core.

### 7. Blocked purge-valve frit, pump outlet filter or mixer

**Likelihood:** Medium

Many pumps have a frit in the purge valve, an outlet filter or a static mixer between the pump heads and the injector. Debris from worn piston seals, check valves or unfiltered mobile phase collects there first, so the pressure stays high even with a union in place of the column.

**How to confirm**

- Stop the pump, wait for zero pressure, disconnect the line after the purge valve or mixer, then restart at low flow; a pressure close to zero with the line open places the restriction downstream, while a high reading places it in the purge valve, filter or mixer.
- Check the maintenance log for when the purge-valve frit or outlet filter was last replaced.

**How to fix**

- Replace the purge-valve frit or outlet filter element, or flush or replace the mixer, following the manufacturer's procedure.
- Look for the source of the debris, such as worn piston seals, and replace those parts too.

**Procedures:** [Locate a pressure restriction](../procedures/isolate-blockage.md)

### 8. Worn injection-valve rotor seal shedding particles

**Likelihood:** Low

As the rotor seal of the injection valve wears, it can shed fine particles that lodge in the stator ports, connecting capillaries or downstream frits. The pressure rises gradually, and the valve may also leak or give poor injection precision.

**How to confirm**

- Check the valve's injection count against the manufacturer's service interval.
- When the valve is serviced, look for scratches or grooves on the rotor seal and dark particles on downstream frits.

**How to fix**

- Replace the rotor seal (and the stator if it is scored), then flush the downstream path before reconnecting the column.

**Prevention**

- Include rotor-seal replacement in the preventive maintenance schedule.

### 9. Restriction after the column (detector flow cell or outlet tubing)

**Likelihood:** Low

A blocked or crushed outlet capillary, a blocked flow-cell inlet or a blocked waste line raises the system pressure. Detector flow cells are rated for much lower pressure than the rest of the system, so an outlet restriction can also make the cell leak or crack its windows.

**How to confirm**

- Stop the pump and wait for zero pressure, disconnect the tubing at the detector inlet into a beaker, then restart at low flow; a large pressure drop places the restriction in the detector or the outlet line.
- Check that the waste line is not kinked, blocked or submerged under a crust of dried salt.

**How to fix**

- Clear or replace the outlet tubing and waste line.
- Flush or service the flow cell following the manufacturer's instructions, and check the cell's maximum pressure rating before reconnecting.

**Procedures:** [Locate a pressure restriction](../procedures/isolate-blockage.md), [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

## Notes for regulated laboratories

- Do not raise the pump pressure limit above the column or instrument rating to keep a run going; locate and remove the restriction first.
- Injections interrupted by an over-pressure shutdown are not valid; document the event and the corrective action before repeating the run, following the site SOP.
- Record the normal operating pressure for each method and column in the logbook; it is the reference that makes a pressure problem visible.

## Related symptoms

- [Pressure gradually increasing over injections or days](pressure-rising-over-time.md)
- [Leaks or leak-sensor alarm](leaks.md)
- [Peak tailing](peak-tailing.md)
- [Split, doubled or shouldered peaks](split-peaks.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
