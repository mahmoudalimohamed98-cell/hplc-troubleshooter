# Locate a pressure restriction

> Find which part of the flow path causes abnormally high pressure by opening the flow path one connection at a time, starting at the detector and working back toward the pump. The pressure falls sharply as soon as the restricting part is removed from the flow path.

## When to use

- The system pressure is higher than the value recorded in the logbook for the same method, flow rate, mobile phase and temperature.
- The pump stops with an over-pressure error, or the pressure keeps rising during a sequence.

## Safety

- Stop the pump and wait until the pressure reads zero before opening any fitting; solvent can spray from a pressurized connection.
- Collect the effluent from each open connection in a beaker or on absorbent pads, and keep flammable solvents away from hot surfaces and electrical parts.
- Never back-flush any part into the detector; flow cells are usually rated for much lower pressure than the rest of the system and their windows can crack.

## Materials

- Instrument and column logbooks with normal pressure values
- Open-end wrenches and spare fittings
- Small beaker or absorbent pads for effluent
- Zero-dead-volume union
- Spare guard cartridge, in-line filter element, capillaries and purge-valve frit
- HPLC-grade water (warm water if buffer precipitation is suspected)

## Steps

1. Record the current pressure, flow rate, mobile phase and column temperature, and compare the pressure with the normal value in the logbooks for the same conditions.
2. Confirm that the method settings are correct (flow rate, composition, temperature) and that the purge valve is closed; a wrong composition or a cold column raises pressure without any blockage.
3. If the pressure is close to the system or column limit, reduce the flow rate, for example to half; pressure is roughly proportional to flow, so compare with half of the normal value.
4. Stop the pump, disconnect the tubing at the detector inlet so that the effluent goes to a beaker, restart the flow and read the pressure. A large drop means the restriction is in the detector flow cell, its inlet heat exchanger or the waste line.
5. Reconnect the detector, remove the guard column or in-line filter and connect the column directly. A large drop now means the guard cartridge or filter element is blocked.
6. Disconnect the column inlet and let the flow run into a beaker. If the pressure falls to the normal system-only value, the column, usually its inlet frit, is the restriction.
7. If the pressure is still high without the column, open the connection at the injector outlet. A drop now places the restriction in the tubing or filter between the injector and the column.
8. If the pressure is still high, open the connection at the injector inlet. A drop now places the restriction inside the autosampler (needle, needle seat, sample loop or rotor seal).
9. If the pressure is still high at the pump outlet, the restriction is in the pump outlet path (purge-valve frit, outlet filter, pulse damper or mixer); follow the pump manual to inspect and replace these parts.
10. Replace the restricting part (capillary, guard cartridge, filter element, needle seat or purge-valve frit); clean or reverse-flush a column to waste only if the manufacturer allows it, otherwise replace the column.
11. If buffer precipitation is suspected, flush the affected part with warm HPLC-grade water at low flow before any organic solvent reaches it.
12. Reassemble the flow path, check every opened fitting for leaks, and confirm that the pressure at method conditions is back in the normal range.
13. Record the location of the restriction, the part replaced and the pressures measured in the instrument and column logbooks.

## Typical acceptance

- Typically, the system pressure without a column is low and stable; compare it with a reference value recorded when the system was known to be working correctly.
- Typically, after the restriction is removed, the pressure at method conditions returns to the normal range recorded in the logbooks.

## Notes

- Record a system-only pressure (column replaced by a union) at installation or after qualification; it makes this procedure much faster.
- Methanol–water mixtures in the middle of the composition range are considerably more viscous than either pure solvent, and low temperatures raise viscosity; both increase pressure without any blockage.
- A restriction that comes back soon after it is removed points to a source of particles, such as unfiltered samples, worn pump seals, a shedding rotor seal or microbial growth in aqueous mobile phases.

<sub>Typical values only - your SOP, the method and the manufacturer's specification take precedence.</sub>

## Related symptoms

- [System pressure higher than normal](../symptoms/high-pressure.md)
- [Pressure gradually increasing over injections or days](../symptoms/pressure-rising-over-time.md)
- [Leaks or leak-sensor alarm](../symptoms/leaks.md)
- [Split, doubled or shouldered peaks](../symptoms/split-peaks.md)
- [Peak tailing](../symptoms/peak-tailing.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
