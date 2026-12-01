# Pressure gradually increasing over injections or days

**Category:** [Pressure, flow & leaks](../README.md#pressure)

<img src="../sketches/pressure-rising.svg" alt="Schematic: Pressure gradually increasing over injections or days" width="360">

> Under the same conditions, the pressure creeps up from one injection, sequence or day to the next. A slow rise means that particles or contaminants are accumulating somewhere, usually on a filter, guard column or column inlet, and it is the best early warning before a run stops on over-pressure or peaks start to distort.

**Also called:** increasing backpressure, pressure creep, pressure build-up, rising pressure, column pressure increasing

## First checks

1. Compare the starting pressure of recent runs from the instrument logs or logbook and see whether the rise follows the number of sample injections or simply time.
2. Replace the column with a union to find out whether the rise is in the column (guard, inlet frit) or in the instrument.
3. Check the age of the aqueous mobile phase and look for cloudiness or growth in the bottle and on the inlet filters.
4. Review sample preparation; check whether samples are filtered or centrifuged and whether they contain excipients, oils or proteins that could accumulate.

## Quick triage

**Does the pressure rise with the number of sample injections, or with time even when only mobile phase is pumped?**

- *With the number of sample injections* → Particles collecting on the in-line filter, guard column or column inlet frit; Sample matrix accumulating in the column
- *With time, even without injections* → Microbial growth in aqueous mobile phases or reservoirs; Buffer salt crystallizing in the system or column; Debris from worn pump seals loading filters downstream of the pump

**Does the pressure return to normal when the column is replaced by a union?**

- *Yes, the rise is in the column or guard column* → Particles collecting on the in-line filter, guard column or column inlet frit; Sample matrix accumulating in the column; Buffer salt crystallizing in the system or column
- *No, the instrument itself has become more restricted* → Debris from worn pump seals loading filters downstream of the pump; Particles shed by a worn injection-valve rotor seal; Microbial growth in aqueous mobile phases or reservoirs; Buffer salt crystallizing in the system or column

## Likely causes

### 1. Particles collecting on the in-line filter, guard column or column inlet frit

**Likelihood:** High

Unfiltered samples, undissolved excipients, septum fragments and fine debris from pump seals and the injector rotor seal collect on the first fine frit in the flow path. Each injection adds a little, so the pressure rises step by step until the frit is replaced or cleaned.

**How to confirm**

- Remove the guard cartridge or in-line filter and compare the pressure; a large drop shows where the particles are.
- Check whether the rise follows sample injections rather than blank or standard injections.

**How to fix**

- Replace the guard cartridge or in-line filter frit.
- If the column inlet frit is affected and the manufacturer permits it, back-flush the column to waste at low flow; otherwise replace the column.

**Prevention**

- Filter or centrifuge samples as the method allows and use septa that do not core.
- Replace guard cartridges and in-line filters on a fixed schedule or at a defined pressure increase.

**Procedures:** [Locate a pressure restriction](../procedures/isolate-blockage.md), [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 2. Sample matrix accumulating in the column

**Likelihood:** High

Components that the mobile phase does not elute, such as lubricants, polymers, lipids or proteins from formulations and biological samples, build up in the column bed. The pressure rises gradually, often together with peak tailing, shifting retention and ghost peaks.

**How to confirm**

- Clean the column with a stronger solvent following the manufacturer's procedure and see whether the pressure falls.
- Review whether the method ends each gradient with a strong-solvent wash and whether a guard column is used.

**How to fix**

- Clean the column with the manufacturer's recommended solvent sequence and re-test system suitability; replace the column if pressure or performance does not recover.

**Prevention**

- Use a guard column and appropriate sample clean-up, and include a strong-solvent wash at the end of gradient runs where the method allows.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 3. Microbial growth in aqueous mobile phases or reservoirs

**Likelihood:** Medium

Aqueous buffers without organic solvent, particularly near neutral pH, can support bacterial and algal growth within days. The growth clogs inlet filters, in-line filters and column frits, raises the pressure even when no samples are injected, and can also produce ghost peaks.

**How to confirm**

- Inspect bottles and inlet filters for cloudiness, slime or discoloration.
- Check the preparation date of the aqueous mobile phase against the expiry period in the SOP.

**How to fix**

- Discard the mobile phase, clean or replace the bottle and the inlet filters, and flush the system with fresh solvent.

**Prevention**

- Prepare aqueous buffers in amounts that will be used within their expiry period, never top up old bottles, and leave the system in a water–organic mixture rather than buffer when it is idle.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 4. Buffer salt crystallizing in the system or column

**Likelihood:** Medium

Buffer salt crystallizes when buffered mobile phase meets a high proportion of organic solvent, at the end of a gradient, during washing or at storage, or when water evaporates from buffer left standing in the system. Small deposits in the mixer, check valves or frits build up from day to day.

**How to confirm**

- Look for white crystals at fittings, the mixer, the purge outlet and the column inlet.
- Check the highest organic percentage reached with the buffer, and whether buffer was flushed out of the system before shutdown.

**How to fix**

- Flush the system, and the column at low flow, with buffer-free water or a low-organic water mixture to redissolve the salt, then re-equilibrate.

**Prevention**

- At the end of each day, flush buffer out of the system with buffer-free solvent of similar organic content before switching to storage solvent.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md), [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 5. Debris from worn pump seals loading filters downstream of the pump

**Likelihood:** Medium

As piston seals wear, they shed fine particles that collect on the purge-valve frit, on a pre-injector in-line filter or at the column inlet. The pressure rises slowly even when only mobile phase is pumped, and seals near the end of their life may also leak.

**How to confirm**

- Inspect the purge-valve frit or the pre-injector in-line filter, where fitted, for grey or black deposits.
- Check the date of the last seal replacement against the preventive maintenance schedule.

**How to fix**

- Replace the contaminated frit or filter and the worn piston seals.

**Prevention**

- Include seal and frit replacement in the preventive maintenance schedule.

### 6. Particles shed by a worn injection-valve rotor seal

**Likelihood:** Low

A worn rotor seal sheds fine particles into the connecting capillaries and onto the column inlet frit at every valve switch. The pressure rises gradually with the number of injections, and precision may also deteriorate.

**How to confirm**

- Check the valve's injection count against the manufacturer's service interval and inspect the rotor seal for grooves.

**How to fix**

- Replace the rotor seal, and the stator if it is scored, then flush the downstream path before reconnecting the column.

## Notes for regulated laboratories

- Define a pressure action limit, for example a set increase over the column's initial pressure, in the column logbook or SOP so that guard and filter changes happen before a run fails.
- Do not change the flow rate or temperature to keep a rising pressure within limits unless the change is within the allowed adjustments of USP &lt;621&gt;.

## Related symptoms

- [System pressure higher than normal](high-pressure.md)
- [Column performance degrades quickly](short-column-lifetime.md)
- [Peak tailing](peak-tailing.md)
- [Split, doubled or shouldered peaks](split-peaks.md)
- [Ghost or unexpected peaks](ghost-peaks.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Neue U.D. HPLC Columns: Theory, Technology, and Practice. Wiley-VCH, 1997.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
