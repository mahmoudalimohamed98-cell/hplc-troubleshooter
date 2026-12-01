# System pressure lower than normal or zero

**Category:** [Pressure, flow & leaks](../README.md#pressure)

<img src="../sketches/pressure-low.svg" alt="Schematic: System pressure lower than normal or zero" width="360">

> The pressure is well below the normal value for the method, or close to zero, although the pump is running. Low pressure usually means that less solvent than set is reaching the column, because of a leak, air in the pump or a failed pump part, so retention times lengthen and peak areas change.

**Also called:** low backpressure, no pressure, pressure drop, pressure too low, pump not building pressure, loss of flow

## First checks

1. Check the solvent reservoirs, and confirm that each inlet filter is fully below the liquid surface.
2. Check that the purge (prime) valve is closed and that the flow rate and composition in the method are correct.
3. Look for liquid or dried salt at every fitting, the pump heads, the injector, the column ends and the detector, and check the leak trays.
4. Confirm that the specified column is installed; a union, a missing column, or a shorter or wider column gives a much lower pressure.

## Quick triage

**Is the pressure steady but low, unstable, or close to zero?**

- *Steady but lower than normal* → Leak in the high-pressure flow path; Purge (prime) valve open or leaking internally; Wrong flow rate, mobile phase, temperature or column for the method
- *Low and fluctuating* → Air bubble trapped in a pump head; Dirty, sticking or leaking check valve; Worn piston seals; Partly blocked solvent inlet filter
- *Close to zero* → Empty reservoir or inlet tube out of the solvent; Air bubble trapped in a pump head; Purge (prime) valve open or leaking internally; Leak in the high-pressure flow path

**Is there visible liquid or dried salt anywhere in the flow path?**

- *Yes, liquid or salt deposits are visible* → Leak in the high-pressure flow path; Worn piston seals
- *No, everything is dry* → Air bubble trapped in a pump head; Dirty, sticking or leaking check valve; Purge (prime) valve open or leaking internally; Empty reservoir or inlet tube out of the solvent; Partly blocked solvent inlet filter; Wrong flow rate, mobile phase, temperature or column for the method

## Likely causes

### 1. Leak in the high-pressure flow path

**Likelihood:** High

A loose or damaged fitting, a worn pump seal, a leaking injection valve or a cracked flow cell lets part of the flow escape. Large leaks are obvious; small leaks of organic solvent can evaporate as fast as they form, leaving only buffer crystals, a steady drop in pressure and longer retention times.

**How to confirm**

- Touch each connection from the pump to the detector with a folded dry tissue and check the leak trays and drains.
- Look for white buffer crystals around fittings and pump heads, a sign of an old, slow leak.

**How to fix**

- With the pressure released, tighten or remake the leaking fitting; replace damaged ferrules or tubing.
- Replace worn pump seals, rotor seals or flow-cell gaskets as indicated by the leak location.

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md)

### 2. Air bubble trapped in a pump head

**Likelihood:** High

Air enters when a reservoir runs dry, after bottles are changed, through a loose inlet connection, or when poorly degassed solvent releases gas inside the pump. With a compressible bubble in the chamber, the piston compresses air instead of delivering liquid, so the pressure falls and usually fluctuates.

**How to confirm**

- Look for bubbles in the solvent inlet lines and check the degasser status.
- Open the purge valve, purge each channel at high flow and watch for bubbles at the purge outlet; check whether the pressure recovers after the valve is closed.

**How to fix**

- Purge and prime each affected channel; if bubbles persist, draw solvent through the pump with a syringe at the purge outlet.
- If air will not clear, flush out any buffer with water, prime with a solvent that wets well such as isopropanol, then return to the mobile phase.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md)

### 3. Dirty, sticking or leaking check valve

**Likelihood:** Medium

Check valves let solvent move through the pump head in one direction only. A particle, buffer crystal or worn ball and seat stops a valve closing properly, so solvent flows back during part of the stroke and delivery drops. The pressure is low and often cycles in time with the pump stroke.

**How to confirm**

- Watch the pressure trace; a regular dip in step with the piston stroke points to one pump head or check valve.
- Measure the actual flow rate by collecting the outlet flow for a timed period.

**How to fix**

- Flush the pump with water and then isopropanol or methanol; a sticking valve often frees after flushing.
- Clean or replace the check valve cartridge following the manufacturer's procedure, noting the flow direction when reinstalling it.

**Procedures:** [Clean or replace check valves](../procedures/check-valve-service.md), [Verify pump flow-rate accuracy](../procedures/flow-rate-verification.md)

### 4. Worn piston seals

**Likelihood:** Medium

Piston seals wear with use, and much faster when buffer crystals scratch them or the pump runs dry. Liquid then escapes past the seal, often into the seal-wash circuit or out of the back of the pump head, so the delivered flow and the pressure fall and the flow becomes unsteady.

**How to confirm**

- Look for liquid or crystals behind the pump heads and check whether the seal-wash solution level rises or turns cloudy.
- Check the seal replacement date against the preventive maintenance schedule.

**How to fix**

- Replace the piston seals, inspect the pistons for scratches, and follow the manufacturer's run-in procedure for new seals.

**Prevention**

- Use the seal-wash function with buffered mobile phases and never leave buffer standing in the pump.

### 5. Purge (prime) valve open or leaking internally

**Likelihood:** Medium

With the purge valve open, most of the flow goes to waste instead of to the column, so the pressure stays close to zero. A worn purge-valve seal can leak internally and divert part of the flow, which lowers the pressure without any visible leak.

**How to confirm**

- Check that the purge valve is fully closed, or that the software shows an automated purge valve as closed.
- Watch the purge waste line; continuous dripping while the valve is closed means it leaks internally.

**How to fix**

- Close the purge valve; replace its seal or frit if it leaks internally.

### 6. Empty reservoir or inlet tube out of the solvent

**Likelihood:** Medium

When a bottle runs dry or an inlet filter is pulled above the liquid surface, the pump draws air and delivery collapses. In gradient methods this can affect one channel only, giving a low pressure together with a wrong mobile phase composition.

**How to confirm**

- Check the solvent level in every reservoir used by the method and the position of each inlet filter.

**How to fix**

- Refill the reservoir, place the inlet filter at the bottom of the bottle and prime the channel.

**Prevention**

- Prepare enough mobile phase for the whole sequence, including equilibration and purging.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md)

### 7. Partly blocked solvent inlet filter

**Likelihood:** Medium

A clogged inlet filter (sinker), whether from microbial growth, particles or precipitated buffer, restricts suction. The pump chamber cannot fill completely on the intake stroke, so delivery and pressure drop, especially at high flow rates or with viscous solvents.

**How to confirm**

- Disconnect the inlet line at the pump or degasser and check that solvent flows freely by siphon; slow flow points to a blocked filter.
- Inspect the filter for discoloration, deposits or growth.

**How to fix**

- Clean the inlet filter (for example by sonication in a suitable solvent) or replace it.

**Prevention**

- Replace aqueous mobile phases regularly and never top up old bottles.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 8. Wrong flow rate, mobile phase, temperature or column for the method

**Likelihood:** Low

A lower flow rate, a higher temperature, a less viscous mobile phase, or a shorter, wider or larger-particle column than intended all lower the pressure without any fault. A union or a missing column gives a very low pressure.

**How to confirm**

- Compare the method parameters and the installed column with the method and the column logbook.

**How to fix**

- Correct the method parameter or install the specified column.

## Notes for regulated laboratories

- A pressure outside the normal range for the method is a warning sign even when system suitability passes; record it, investigate it and assess the affected runs according to the site SOP.
- After repairing a leak or a pump part, perform the post-maintenance checks required by the instrument qualification program, such as a flow-rate check, before returning the instrument to GMP use.

## Related symptoms

- [Leaks or leak-sensor alarm](leaks.md)
- [Pressure fluctuating or cycling](pressure-fluctuation.md)
- [Pump will not prime or deliver solvent](pump-not-priming.md)
- [Sudden shift in retention times (all peaks)](retention-time-shift.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- United States Pharmacopeia. General Chapter &lt;1058&gt; Analytical Instrument Qualification. USP–NF.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
