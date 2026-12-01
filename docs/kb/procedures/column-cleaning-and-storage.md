# Clean, regenerate and store reversed-phase columns

> Remove buffer salts and strongly retained contaminants from a reversed-phase column, restore its performance where possible, and store it so that it stays usable. Correct cleaning extends column life; cleaning cannot repair a void or a dissolved packing bed.

## When to use

- Backpressure has risen, peaks tail or split, or ghost peaks and baseline humps appear, and contamination is suspected.
- Before storing a column, or when changing it to another method.

## Safety

- Work below the column's pressure and temperature limits; viscous solvents such as isopropanol raise the pressure, so reduce the flow rate.
- Handle flammable solvents in a ventilated area away from ignition sources, with gloves and eye protection.

## Materials

- Column manufacturer's care and use instructions
- HPLC-grade water, methanol, acetonitrile and isopropanol
- End plugs for the column
- Column logbook
- Waste container

## Steps

1. Read the manufacturer's care instructions for the pH range, temperature and pressure limits, recommended cleaning and storage solvents, and whether the flow may be reversed.
2. Disconnect the column outlet from the detector and direct it to waste, so that released contaminants do not enter the flow cell.
3. Estimate the column volume as Vm ≈ 0.5 × L × dc² (L and dc in cm gives mL); for example, about 2.6 mL for a 250 × 4.6 mm column.
4. Wash out the buffer with about 10–20 column volumes of buffer-free, water-rich solvent of low organic content (for example 5–10% methanol or acetonitrile in water); never go directly from a buffered mobile phase to high organic, because salts can precipitate.
5. Avoid 100% water on conventional C18 phases unless the column is designed for it; highly aqueous solvents can de-wet the pores and change retention.
6. Flush with about 10–20 column volumes of methanol or acetonitrile.
7. For strongly retained, hydrophobic contaminants, flush with isopropanol at a reduced flow rate; use stronger solvents only if the manufacturer recommends them.
8. If the inlet frit is suspected to be blocked and the manufacturer allows it, reverse the column and flush to waste at a low flow rate.
9. Return to the mobile phase in the same steps in reverse order (strong solvent, then water-rich solvent without buffer, then the buffered mobile phase) and equilibrate until the baseline and retention times are stable.
10. Re-test the column with the system suitability solution or a test mixture and compare backpressure, plate count, symmetry and retention with the column logbook.
11. For storage, flush out all buffer first, then fill the column with the storage solvent the manufacturer recommends (usually a high-organic solvent such as acetonitrile or methanol, often with some water).
12. Close both ends with end plugs so the column cannot dry out, label it with the storage solvent and date, and store it at room temperature away from vibration and shocks.
13. Record the cleaning or storage, the solvents used and the test results in the column logbook.

## Typical acceptance

- Typically, after cleaning, the backpressure, plate count, symmetry and retention of the test mixture return close to the values in the column logbook; if they do not, replace the column.

## Notes

- Never store a column in buffer or in a purely aqueous solvent; salts crystallize and microorganisms grow.
- Replace guard cartridges and in-line filter elements instead of cleaning them.
- The column-volume estimate applies to fully porous particles; columns with superficially porous particles have a smaller volume, so the same number of flushes needs less solvent.
- Normal-phase, HILIC, ion-exchange and size-exclusion columns need different cleaning solvents; follow the manufacturer's instructions for those phases.

<sub>Typical values only - your SOP, the method and the manufacturer's specification take precedence.</sub>

## Related symptoms

- [System pressure higher than normal](../symptoms/high-pressure.md)
- [Pressure gradually increasing over injections or days](../symptoms/pressure-rising-over-time.md)
- [Peak tailing](../symptoms/peak-tailing.md)
- [Split, doubled or shouldered peaks](../symptoms/split-peaks.md)
- [Ghost or unexpected peaks](../symptoms/ghost-peaks.md)
- [Late-eluting peaks from previous injections](../symptoms/late-eluting-peaks.md)
- [Column performance degrades quickly](../symptoms/short-column-lifetime.md)
- [Loss of resolution](../symptoms/loss-of-resolution.md)

## References

- Neue U.D. HPLC Columns: Theory, Technology, and Practice. Wiley-VCH, 1997.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.
- Meyer V.R. Practical High-Performance Liquid Chromatography, 5th ed. Wiley, 2010.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
