# Purge and prime the pump

> Remove air from the solvent lines and pump heads so that the pump delivers a steady, accurate flow. Air in the pump causes pressure cycling, retention-time scatter, noisy baselines and, in the worst case, no flow at all.

## When to use

- After changing solvent bottles or mobile phase, after the system has been idle, or after a reservoir has run empty.
- When the pressure cycles with the pump strokes, the pump will not build pressure, or bubbles are visible in the inlet lines.

## Safety

- Direct the purge outlet to a closed waste container and wear eye protection; purge streams can splash.
- Isopropanol, methanol and acetonitrile are flammable; keep ignition sources away and work with good ventilation.
- Do not exceed the pump pressure limit when pumping viscous solvents such as isopropanol.

## Materials

- Fresh, filtered and degassed mobile phase
- HPLC-grade water and isopropanol
- Spare solvent inlet filters
- Priming syringe (typically 10–20 mL) with an adapter that fits the purge outlet or inlet line
- Waste container

## Steps

1. Check that every reservoir in use holds enough mobile phase and that each inlet line and its filter sit at the bottom of the bottle, fully immersed.
2. Inspect the solvent inlet filters and replace any that are discolored or clogged.
3. Check that the solvent lines are not kinked or pinched and that the online degasser, if fitted, is switched on and has reached its operating vacuum.
4. Open the purge valve so that the pump flow goes to waste instead of through the column.
5. Purge each solvent channel in turn at a high flow rate within the pump's purge specification (typically several mL/min) for a few minutes, until the purge stream is free of bubbles and the solvent in the inlet line moves steadily.
6. If a channel will not draw solvent (air lock), connect the syringe at the point the manufacturer describes, draw solvent through the line until liquid reaches the pump, then purge again.
7. If air stays trapped in the pump heads, flush any buffer out with water first, then prime with isopropanol, which wets the pump chambers and seals and displaces bubbles more easily than water; flush with water again before returning to a buffered mobile phase.
8. After an isopropanol prime, flush with HPLC-grade water or another solvent miscible with both, before switching back to a buffered mobile phase, so that buffer salts do not precipitate.
9. Close the purge valve, start the flow at the method rate and watch the pressure trace until it is stable.
10. If the pressure still cycles, purge the affected channel again; if that does not help, service the check valves.
11. Never run the pump dry; stop it immediately if a reservoir empties and purge again before restarting.
12. Before a shutdown of more than a few hours, flush buffer salts out of the pump, autosampler and column with buffer-free, water-rich solvent, then change to the storage solvent.
13. Record the purge and any parts replaced in the instrument logbook.

## Typical acceptance

- Typically, no bubbles are visible in the purge stream or inlet lines after purging.
- Typically, the pressure trace is stable, with a ripple no larger than the pump specification or the value recorded when the pump was working well.

## Notes

- Bubbles that reappear after a good purge usually point to a degasser fault, a loose inlet fitting drawing air, a blocked inlet filter or a faulty inlet check valve.
- Mobile phases degassed by sonication or helium sparging re-absorb air over time; an online degasser keeps them gas-free during long sequences.
- If the pump has a seal-wash system, keep it filled and running whenever buffers are used.

<sub>Typical values only - your SOP, the method and the manufacturer's specification take precedence.</sub>

## Related symptoms

- [Pump will not prime or deliver solvent](../symptoms/pump-not-priming.md)
- [Pressure fluctuating or cycling](../symptoms/pressure-fluctuation.md)
- [System pressure lower than normal or zero](../symptoms/low-pressure.md)
- [Retention times scattering from run to run](../symptoms/retention-time-variable.md)
- [Regular (periodic) baseline noise](../symptoms/baseline-noise-regular.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
