# Column performance degrades quickly

**Category:** [Resolution, selectivity & column life](../README.md#separation)

<img src="../sketches/broad.svg" alt="Schematic: Column performance degrades quickly" width="360">

> Columns lose plate count, develop tailing or split peaks, lose retention or build up pressure far sooner than expected for the method. Premature failure raises costs and causes repeated system suitability failures; the cause is usually in the mobile phase, the samples or the way the column is handled and stored.

**Also called:** short column life, column dies quickly, premature column failure, column deterioration, columns not lasting

## First checks

1. Review the column log for the number of injections, the pressure trend, plate count and tailing over time, and how the column was stored.
2. Compare the mobile phase pH and the column temperature with the column manufacturer's operating limits.
3. Check how samples are prepared (filtration, matrix, solubility) and whether a guard column or in-line filter is used.
4. Note how the failure shows itself, such as rising pressure, loss of efficiency, split peaks or loss of retention.

## Quick triage

**How does the column fail?**

- *Pressure rises until the column cannot be used* → Contamination from samples without enough clean-up or a guard column; Buffer salts precipitating in the column
- *Peaks broaden, tail or split while pressure stays normal* → Silica dissolving in an alkaline mobile phase; Phosphate buffer used at elevated temperature or near-neutral to high pH; Pressure shocks and rough handling
- *Retention falls and peaks of basic compounds tail more* → Bonded phase hydrolyzed at low pH
- *Performance is poor right after storage or after a change of solvents* → Column stored in buffer or purely aqueous mobile phase; Solvents outside the column's compatibility

## Likely causes

### 1. Silica dissolving in an alkaline mobile phase

**Likelihood:** High

Silica slowly dissolves in alkaline solutions, and many conventional silica-based columns are rated only up to about pH 8 (typical; check the manufacturer's range). Dissolution creates voids at the inlet, so peaks broaden, tail or split. It is faster at higher temperature and higher buffer concentration, and phosphate and carbonate buffers are particularly aggressive.

**How to confirm**

- Compare the pH of the aqueous component and the column temperature with the column's specified operating range.

**How to fix**

- Operate within the column's pH and temperature limits; lower the temperature only within the allowed adjustments.
- Where a high pH is essential, the method needs a column designed for it, such as hybrid or polymer-based particles, introduced through change control.

**Prevention**

- During method development, choose columns rated for the method's pH and temperature, and flush buffers out after use.

### 2. Contamination from samples without enough clean-up or a guard column

**Likelihood:** High

Particles and strongly retained matrix components such as excipients, polymers, lipids and proteins accumulate at the column inlet. Pressure rises, peaks tail or split and ghost peaks appear, especially when samples are not filtered or centrifuged, no guard column is used, or gradients lack a strong-solvent wash.

**How to confirm**

- Review the pressure trend and the sample preparation, and check whether a guard column or in-line filter is fitted and how often it is changed.

**How to fix**

- Filter or centrifuge samples, fit a guard column or in-line filter, and clean the column regularly following the manufacturer's procedure.

**Prevention**

- Add a strong-solvent wash at the end of gradient runs where the method allows, and replace guard cartridges on a fixed schedule.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md), [Locate a pressure restriction](../procedures/isolate-blockage.md)

### 3. Bonded phase hydrolyzed at low pH

**Likelihood:** Medium

At low pH, typically below about pH 2, the bond between the silica and the bonded ligand hydrolyzes, faster at elevated temperature and for phases without steric protection. Retention falls, more silanols are exposed so bases tail more, and bleed increases with mass-spectrometric detection.

**How to confirm**

- Compare the mobile phase pH and column temperature with the column's limits.
- Look for a steady fall in retention and a rise in tailing for basic compounds in the column log.

**How to fix**

- Operate within the column's pH and temperature limits; a column designed for low pH, introduced through change control, may be needed.

### 4. Phosphate buffer used at elevated temperature or near-neutral to high pH

**Likelihood:** Medium

Phosphate buffers dissolve silica faster than many organic buffers, and the effect increases with temperature and pH. Methods that combine phosphate with a warm column compartment can therefore shorten column life even within the rated pH range.

**How to confirm**

- Review the buffer type, pH and column temperature in the method, and whether the column is left at temperature when idle.

**How to fix**

- Lower the column temperature when the system is idle and flush the buffer out at the end of each sequence.
- If column life remains unacceptable, raise it with the method owner; a different buffer or column is a method change.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 5. Pressure shocks and rough handling

**Likelihood:** Medium

Starting the pump at full flow, abrupt valve switching, running above the column's pressure rating or dropping the column can compress or crack the packed bed and leave a void at the inlet. Peaks then broaden or split, usually suddenly.

**How to confirm**

- Check how flow is started and stopped, review the pressure log for sudden spikes, and ask whether the column was dropped.

**How to fix**

- Program flow-rate ramps at the start and end of sequences, stay within the column's pressure rating and handle columns carefully.

### 6. Buffer salts precipitating in the column

**Likelihood:** Medium

Buffer salts, especially phosphates, have limited solubility in high concentrations of organic solvent. Precipitation can occur during high-organic gradient steps, or when a buffered column is flushed directly with pure organic solvent, and the crystals block the inlet frit and the packed bed.

**How to confirm**

- Compare the highest organic percentage in the method and in the flushing procedure with the solubility of the buffer used.

**How to fix**

- Flush buffers out with water or a low-organic mixture before switching to high organic solvent, and keep gradients within the buffer's solubility.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md), [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 7. Column stored in buffer or purely aqueous mobile phase

**Likelihood:** Medium

Buffer left in a column overnight or over a weekend allows microbial growth, salt crystallization as solvent evaporates from the ends, and continued slow attack on the silica. Reversed-phase columns kept in purely aqueous solvent can also lose retention because the pores stop being wetted.

**How to confirm**

- Review the column log and storage practice, and check whether the column ends were capped.

**How to fix**

- Flush the buffer out, store the column in the solvent the manufacturer recommends and cap both ends.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 8. Solvents outside the column's compatibility

**Likelihood:** Low

Some stationary phases, particle types and column hardware are damaged by particular solvents, pH ranges or switching between immiscible solvents without an intermediate solvent. Polymer-based and specialty columns are often more restricted than standard silica columns.

**How to confirm**

- Compare all solvents used, including washing and storage solvents, with the column's care and use instructions.

**How to fix**

- Use only compatible solvents and an intermediate solvent, such as isopropanol, when changing between immiscible solvents.

## Notes for regulated laboratories

- Trend column performance (injections, plate count, tailing, pressure) in a column logbook; a sudden fall in column life after a method, supplier or reagent change may point to a change that needs investigation.
- A column used outside the manufacturer's pH, temperature or pressure limits can give unreliable results before system suitability fails.

## Related symptoms

- [System pressure higher than normal](high-pressure.md)
- [Pressure gradually increasing over injections or days](pressure-rising-over-time.md)
- [Broad peaks or low efficiency](broad-peaks.md)
- [Peak tailing](peak-tailing.md)
- [Split, doubled or shouldered peaks](split-peaks.md)
- [New column of the same type separates differently](new-column-different-separation.md)
- [Loss of resolution](loss-of-resolution.md)

## References

- Neue U.D. HPLC Columns: Theory, Technology, and Practice. Wiley-VCH, 1997.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.
- Meyer V.R. Practical High-Performance Liquid Chromatography, 5th ed. Wiley, 2010.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
