# Pump will not prime or deliver solvent

**Category:** [Pressure, flow & leaks](../README.md#pressure)

<img src="../sketches/pressure-low.svg" alt="Schematic: Pump will not prime or deliver solvent" width="360">

> After a bottle change, maintenance or a period of standstill, the pump runs but no solvent reaches the purge outlet or the column, and the pressure stays close to zero. Usually air is trapped in the pump or degasser, or solvent cannot reach the pump inlet.

**Also called:** pump not priming, no flow, air lock, pump lost prime, no solvent delivery, pump running dry

## First checks

1. Check that each reservoir contains enough solvent and that its inlet filter is fully immersed.
2. Make sure the correct solvent channel is selected and that the purge valve is open while priming.
3. Follow each solvent line from the bottle to the pump and look for kinks, pinches and loose connections that could draw in air.
4. Purge at high flow and watch the purge outlet; bubbles followed by a steady stream mean priming is working.

## Quick triage

**What comes out of the purge outlet while the channel is purged?**

- *Nothing at all* → Empty reservoir or inlet tube out of the solvent; Wrong solvent channel selected or connected; Kinked, pinched or loosely connected solvent inlet line; Blocked solvent inlet filter; Inlet check valve stuck closed or open
- *Spurts of air and solvent, but never a steady stream* → Air trapped in the pump head (air lock); Air in the degasser channel or a failed degasser; Blocked solvent inlet filter
- *Nothing, and the pressure rises as if the outlet were closed* → Purge valve closed during priming
- *A steady stream, but the pressure does not build once the valve is closed* → Inlet check valve stuck closed or open; Air trapped in the pump head (air lock)

## Likely causes

### 1. Air trapped in the pump head (air lock)

**Likelihood:** High

When a large air bubble sits in the pump chamber, the piston only compresses and expands the air and cannot open the check valves, so no liquid is drawn in. This happens after a bottle runs dry, after maintenance, or when the pump is started with empty lines.

**How to confirm**

- Purge at the highest flow the manufacturer allows; bubbles that never clear indicate an air lock.

**How to fix**

- With the purge valve open, draw solvent through the pump with a syringe connected to the purge outlet or priming port until it flows free of bubbles, then purge again.
- If the air still will not clear, flush out any buffer with water and prime with a solvent that wets easily, such as isopropanol, before returning to the mobile phase.

**Prevention**

- Do not let reservoirs run dry, and never run the pump dry for long, because it damages the piston seals.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md)

### 2. Empty reservoir or inlet tube out of the solvent

**Likelihood:** High

If a bottle runs dry or the inlet filter rises above the liquid surface, for example when a bottle is swapped, the pump draws air into the whole line and loses its prime.

**How to confirm**

- Check the solvent level in each reservoir and the position of each inlet filter, and check any solvent-level monitoring settings.

**How to fix**

- Refill the reservoir, place the inlet filter at the bottom of the bottle and prime the channel.

**Prevention**

- Prepare enough mobile phase for the whole sequence, including equilibration and purging.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md)

### 3. Blocked solvent inlet filter

**Likelihood:** Medium

A clogged inlet filter (sinker), whether from microbial growth, particles or precipitated buffer, restricts suction. The pump cannot fill on the intake stroke and pulls dissolved gas out of the solvent instead.

**How to confirm**

- Remove the inlet filter temporarily and see whether the channel now primes.
- Inspect the filter for discoloration, deposits or growth.

**How to fix**

- Clean the inlet filter (for example by sonication in a suitable solvent) or replace it.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 4. Air in the degasser channel or a failed degasser

**Likelihood:** Medium

Online degasser channels hold a significant volume of solvent. A channel left dry fills with air, and priming must continue until the whole channel volume has been replaced. A failed vacuum or a leaking membrane can keep releasing gas into the line.

**How to confirm**

- Check the degasser vacuum status and error messages.
- Look for liquid in the vacuum tubing or chamber, a sign of a leaking membrane.

**How to fix**

- Purge each channel long enough to replace the full degasser volume.
- Have the degasser repaired or replaced if the vacuum fails or a membrane leaks; degas solvents offline in the meantime.

### 5. Inlet check valve stuck closed or open

**Likelihood:** Medium

An inlet check valve stuck closed by dried buffer or deposits stops solvent entering the pump chamber; a valve stuck open stops the pump building pressure. Pumps that have stood with buffer inside are the most affected.

**How to confirm**

- Fill the inlet line with liquid using a syringe; if the pump still does not deliver, remove and inspect the inlet check valve.

**How to fix**

- Flush with water to dissolve buffer deposits, then clean the check valve (for example by sonication in a suitable solvent) or replace the cartridge, following the manufacturer's procedure; for active inlet valves follow the manufacturer's instructions.

**Prevention**

- Flush buffers out of the pump with water before the instrument is left standing.

**Procedures:** [Clean or replace check valves](../procedures/check-valve-service.md)

### 6. Purge valve closed during priming

**Likelihood:** Medium

Priming relies on an open purge valve so that air and solvent can leave the pump with almost no back pressure. With the valve closed, the air is compressed against the column restriction instead of being expelled, and the pump cannot prime.

**How to confirm**

- Confirm that the manual purge valve is open, or that the automated purge is active, while priming.

**How to fix**

- Open the purge valve, purge until the stream is free of bubbles, then close the valve before starting the flow to the column.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md)

### 7. Kinked, pinched or loosely connected solvent inlet line

**Likelihood:** Low

A suction line pinched by a bottle cap, kinked in the solvent tray or loosely connected to the degasser or pump either restricts the flow or draws in air, so the pump cannot fill.

**How to confirm**

- Trace each line from the bottle to the pump and check that the low-pressure connections are tight.

**How to fix**

- Re-route or replace kinked tubing and tighten or replace loose low-pressure fittings.

### 8. Wrong solvent channel selected or connected

**Likelihood:** Low

The method or the purge program uses a channel whose line sits in an empty bottle, is connected to a different solvent, or is not connected at all.

**How to confirm**

- Compare the bottle labels, the line labels and the channel assignments in the method.

**How to fix**

- Correct the channel assignment or the connections, and label bottles and lines by channel.

> **GMP note:** A swapped solvent line also gives a wrong mobile phase composition; check whether any runs were made with the wrong solvent and assess them according to the site SOP.

## Notes for regulated laboratories

- After priming, let the system equilibrate and confirm a stable pressure before the first injection.
- Record mobile phase batches and bottle changes so that every run can be traced to the solvents actually used.

## Related symptoms

- [System pressure lower than normal or zero](low-pressure.md)
- [Pressure fluctuating or cycling](pressure-fluctuation.md)
- [No peaks detected](no-peaks.md)
- [Sudden shift in retention times (all peaks)](retention-time-shift.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
