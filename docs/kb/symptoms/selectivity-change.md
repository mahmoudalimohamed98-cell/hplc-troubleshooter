# Changed selectivity or elution order

**Category:** [Resolution, selectivity & column life](../README.md#separation)

<img src="../sketches/selectivity-change.svg" alt="Schematic: Changed selectivity or elution order" width="360">

> Peaks have moved relative to each other: the spacing between them has changed or two peaks have swapped places. Because relative retention changes, peaks can be misidentified, merge or fail system suitability even when every peak looks sharp.

**Also called:** elution order changed, peaks swapped, peak order reversed, relative retention changed, RRT changed, different peak spacing

## First checks

1. Confirm peak identities with individual standards or UV spectra before assuming the elution order has changed.
2. Compare relative retention times with the method or the last good run to see which peaks moved.
3. Check the mobile phase preparation record for organic solvent type and ratio, buffer, pH and additives.
4. Confirm the column type, brand, serial number and temperature against the method.

## Quick triage

**Which peaks moved?**

- *Mainly ionizable compounds (acids or bases)* → Mobile phase pH different from the method; Buffer or ion-pair reagent concentration wrong; Column temperature different from the method
- *Neutral compounds as well* → Organic solvent type or ratio wrong; Column temperature different from the method; Column surface changed by use, or a different lot or brand; Wrong column installed or selected

**When did it start?**

- *With a new batch of mobile phase* → Mobile phase pH different from the method; Organic solvent type or ratio wrong; Buffer or ion-pair reagent concentration wrong
- *With a new or different column* → Column surface changed by use, or a different lot or brand; Wrong column installed or selected; Column not fully equilibrated with the mobile phase
- *Gradually, over many injections* → Column surface changed by use, or a different lot or brand; Column not fully equilibrated with the mobile phase

## Likely causes

### 1. Mobile phase pH different from the method

**Likelihood:** High

Ionizable analytes change retention strongly when the pH is near their pKa, and each by a different amount, so their spacing, and even their order, can change with small pH errors. Common causes are a pH meter that was not calibrated, pH measured after the organic solvent was added, the wrong buffer salt, or a buffer that has absorbed carbon dioxide.

**How to confirm**

- Re-measure the pH of the aqueous component with a freshly calibrated pH meter and compare with the method.
- Review the buffer preparation record for the salt, its form and the order of pH adjustment and solvent addition.

**How to fix**

- Prepare fresh buffer exactly as written; where the method permits, adjust the pH within ±0.2 units.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 2. Organic solvent type or ratio wrong

**Likelihood:** High

Methanol, acetonitrile and tetrahydrofuran give clearly different selectivity, so using the wrong solvent can reorder peaks. A wrong ratio, evaporation of the organic solvent from a premixed mobile phase, or a fault in online mixing also changes spacing, because each compound responds differently to the organic content.

**How to confirm**

- Check solvent bottle labels, solvent line assignments and the composition entered in the instrument method.
- Prepare the mobile phase premixed by hand and compare with online mixing; a difference points to the proportioning system.

**How to fix**

- Prepare a fresh mobile phase exactly as written, connect each solvent to the correct channel and keep reservoirs capped.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 3. Column temperature different from the method

**Likelihood:** Medium

Temperature affects the retention of different compounds by different amounts, especially ionizable compounds and ion-pair separations, so a change of a few degrees can alter peak spacing or reverse a close pair. A column compartment that is off or faulty, an open door or a column mounted outside the compartment are common causes.

**How to confirm**

- Confirm the column temperature setpoint and actual value, and that the column is inside the compartment.

**How to fix**

- Restore the method temperature and have a faulty column heater serviced; use the allowed temperature adjustment only if documented.

### 4. Buffer or ion-pair reagent concentration wrong

**Likelihood:** Medium

Buffer concentration changes the ionic strength and the competition for silanol sites, and the ion-pair reagent concentration controls the retention of ionized analytes directly. A weighing error, the wrong hydrate form of a salt, or a reagent from a different supplier or grade can therefore change spacing between ionizable peaks.

**How to confirm**

- Review the preparation record for weights, salt form (anhydrous or hydrate) and reagent grade.
- Prepare a fresh mobile phase and re-run the system suitability solution after full equilibration.

**How to fix**

- Prepare the buffer or ion-pair mobile phase exactly as written, correcting the weight for the salt form used; adjust buffer concentration only within ±10% if the method permits.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 5. Column surface changed by use, or a different lot or brand

**Likelihood:** Medium

With use, especially at low or high pH and elevated temperature, the bonded phase is gradually lost and more silanols are exposed, which changes selectivity, mostly for bases. A new column of a different lot, or a different brand of the same USP L-category, can also have noticeably different selectivity.

**How to confirm**

- Review the column log for usage and for gradual changes in relative retention.
- Run the method on a new column of the specified brand and type and compare.

**How to fix**

- Replace the column with one of the brand and type specified in the method, from a lot shown to work.

> **GMP note:** For an in-house method, a different column brand needs change control unless validation or robustness data cover it; for a compendial method, a column that meets the monograph description may be used once system suitability is verified and documented. A change of column chemistry is never an allowed adjustment.

### 6. Wrong column installed or selected

**Likelihood:** Medium

Columns of different chemistry or dimensions can look alike, labels can be confused in storage, and a column-switching valve can select the wrong position. A wrong column may still give peaks that look acceptable, so the change can go unnoticed until selectivity is checked.

**How to confirm**

- Read the column label and serial number and compare them with the method and the column log.
- Check the position of any column-selection valve in the instrument method.

**How to fix**

- Install or select the correct column and equilibrate it before re-running.

> **GMP note:** Record the column serial number in the raw data for every run, so that the column actually used can be verified during review.

### 7. Column not fully equilibrated with the mobile phase

**Likelihood:** Low

Ion-pair reagents, amine additives, some buffers and HILIC phases need many column volumes to reach equilibrium. Until they do, retention and relative retention keep changing from one injection to the next, typically after a new column is installed or the mobile phase is changed.

**How to confirm**

- Plot retention and relative retention across the first injections; a steady trend shows the column is still equilibrating.

**How to fix**

- Equilibrate longer, until consecutive injections of the system suitability solution agree, before starting the sequence.

**Prevention**

- Dedicate columns to ion-pair methods and do not switch them between methods.

## Notes for regulated laboratories

- Peak identification by retention time alone can fail when selectivity changes; confirm identities with standards or spectra before reporting.
- If an impurity has moved under the main peak or swapped places with another impurity, results from that run are not reliable; investigate and document before re-running.

## Related symptoms

- [Loss of resolution](loss-of-resolution.md)
- [New column of the same type separates differently](new-column-different-separation.md)
- [Sudden shift in retention times (all peaks)](retention-time-shift.md)
- [Retention times drifting gradually](retention-time-drift.md)
- [Column performance degrades quickly](short-column-lifetime.md)
- [SST failure: resolution](sst-resolution-failure.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- Neue U.D. HPLC Columns: Theory, Technology, and Practice. Wiley-VCH, 1997.
- Meyer V.R. Practical High-Performance Liquid Chromatography, 5th ed. Wiley, 2010.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
