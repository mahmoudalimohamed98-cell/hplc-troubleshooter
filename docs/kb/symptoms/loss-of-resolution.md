# Loss of resolution

**Category:** [Resolution, selectivity & column life](../README.md#separation)

<img src="../sketches/resolution-loss.svg" alt="Schematic: Loss of resolution" width="360">

> Two peaks that used to be separated now overlap, either because the peaks have become wider (lower efficiency) or because they have moved closer together (lower selectivity). The critical pair may fail its resolution requirement and both peaks become hard to integrate reliably.

**Also called:** poor separation, peaks merging, overlapping peaks, co-elution, critical pair not resolved, resolution failure

## First checks

1. Compare peak widths and retention times with a good run to decide whether the peaks have become wider (efficiency) or closer together (selectivity).
2. Confirm that the column, mobile phase composition and pH, flow rate and column temperature match the method.
3. Review the column log for the number of injections and the trend in pressure, plate count and resolution.
4. For a gradient method, check whether it was recently moved to a different instrument.

## Quick triage

**Compared with a good run, what has changed?**

- *Peaks are wider, retention times about the same* → Column performance has deteriorated with use; Extra-column band broadening from tubing, fittings or flow cell; Main peak overloaded into a neighboring impurity
- *Peaks are as narrow as before but closer together* → Mobile phase composition or buffer prepared incorrectly; Mobile phase pH different from the method; Column temperature or flow rate different from the method; New column lot or brand with different selectivity
- *The problem started after moving a gradient method to another instrument* → Different gradient dwell volume on another instrument; Extra-column band broadening from tubing, fittings or flow cell; Column temperature or flow rate different from the method

**When did it start?**

- *With a new column* → New column lot or brand with different selectivity
- *With a new batch of mobile phase* → Mobile phase composition or buffer prepared incorrectly; Mobile phase pH different from the method
- *Gradually, over many injections* → Column performance has deteriorated with use

## Likely causes

### 1. Column performance has deteriorated with use

**Likelihood:** High

With use the packed bed settles, contaminants accumulate and the bonded phase is gradually lost, especially outside the recommended pH and temperature range. Peaks broaden and tail, and selectivity can drift as the surface changes, so the critical pair slowly moves toward co-elution.

**How to confirm**

- Review the plate-count and resolution trend in the column log.
- Run the system suitability solution on a new column of the same type; if resolution recovers, the old column has degraded.

**How to fix**

- Clean the column following the manufacturer's procedure, and replace it if resolution does not recover.

**Prevention**

- Use a guard column, filter samples and operate within the column's pH, temperature and pressure limits.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 2. Mobile phase composition or buffer prepared incorrectly

**Likelihood:** High

In reversed phase, retention changes steeply with organic content; typically a 10% change in organic solvent changes retention factors two- to three-fold for small molecules, and different compounds respond by different amounts. Wrong volumes, evaporation from a premixed mobile phase, or the wrong buffer salt, concentration or ion-pair reagent can therefore move peaks closer together.

**How to confirm**

- Review the preparation record for volumes, weights, salt form and reagent grades.
- Prepare a fresh mobile phase carefully and re-run the system suitability solution.
- Check whether reservoirs were left uncovered or sparged for a long time, which removes the more volatile organic solvent.

**How to fix**

- Prepare a fresh mobile phase exactly as written and keep the reservoirs capped.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 3. Mobile phase pH different from the method

**Likelihood:** High

The retention of acids and bases changes sharply when the pH is near their pKa, and each ionizable compound responds differently. A small pH error, a pH measured after the organic solvent was added, or a buffer that has absorbed carbon dioxide can move ionizable peaks closer together or apart.

**How to confirm**

- Re-measure the pH of the aqueous component with a freshly calibrated pH meter and compare with the method.
- Check that the pH was adjusted before mixing with organic solvent, unless the method says otherwise.

**How to fix**

- Prepare fresh buffer exactly as written; where the method permits, adjust the pH within ±0.2 units to restore resolution.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 4. Column temperature or flow rate different from the method

**Likelihood:** Medium

Retention typically falls by about 1–2% for each degree Celsius rise in temperature, and compounds respond differently, so a few degrees can change the spacing of a critical pair. In gradient elution the flow rate changes the effective steepness of the gradient and therefore peak spacing; in isocratic elution it mainly affects efficiency.

**How to confirm**

- Confirm the column temperature setpoint and actual value, and that the column is inside the compartment.
- Confirm the flow rate setpoint and measure the actual flow if retention times have also shifted.

**How to fix**

- Restore the method temperature and flow rate; have a faulty column heater or pump serviced before re-running.

**Procedures:** [Verify pump flow-rate accuracy](../procedures/flow-rate-verification.md)

### 5. Extra-column band broadening from tubing, fittings or flow cell

**Likelihood:** Medium

Additional volume between injector and detector, from a badly made fitting, longer or wider tubing or a larger flow cell, broadens peaks and can merge a closely eluting pair, especially early peaks and on small-volume columns.

**How to confirm**

- Inspect fittings and tubing changed recently and compare the configuration with the one used during validation.
- Compare the plate count of early and late peaks; a larger loss for early peaks points to extra-column volume.

**How to fix**

- Re-make fittings correctly and use the shortest practical tubing with a suitable internal diameter.

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md)

### 6. Main peak overloaded into a neighboring impurity

**Likelihood:** Medium

In impurity methods the main peak is large. If the test solution is more concentrated than intended, or the column has lost loading capacity, the main peak broadens and tails into a nearby impurity, and the resolution between them falls as the load increases.

**How to confirm**

- Inject the solution diluted two-fold; if the resolution improves, the main peak is overloaded.
- Check the sample concentration against the method and the preparation record.

**How to fix**

- Prepare the test solution at the concentration specified; replace the column if it has lost capacity.

### 7. Different gradient dwell volume on another instrument

**Likelihood:** Medium

The dwell volume is the volume from the point where the gradient is formed to the column inlet. A larger or smaller dwell volume delays or advances the gradient at the column, so early-eluting peaks shift relative to each other and a critical pair can merge after a method is moved between instruments.

**How to confirm**

- Compare the dwell volumes of the original and the current instrument.
- Check whether the early part of the chromatogram is affected more than the later part.

**How to fix**

- Compensate with the initial isocratic hold, within the allowed adjustments of USP &lt;621&gt;, or with the instrument's gradient-delay settings, and document the adjustment.

**Procedures:** [Measure gradient dwell volume](../procedures/dwell-volume-measurement.md)

### 8. New column lot or brand with different selectivity

**Likelihood:** Medium

Stationary phases differ from lot to lot in surface chemistry, residual silanol activity and metal content, and much more between brands of the same USP L-category. Ionizable and closely related compounds are most sensitive, so a new column can separate the critical pair less well than the old one.

**How to confirm**

- Compare the column brand, product and lot number with the method and the previous column.
- If the previous column is still usable, run both under identical conditions.

**How to fix**

- Use a column brand and lot shown to work for the method; apply only allowed adjustments to meet system suitability and document them.

> **GMP note:** For an in-house method, a different column brand needs change control unless validation or robustness data cover it; for a compendial method, a column that meets the monograph description may be used once system suitability is verified and documented. A change of column chemistry is never an allowed adjustment.

## Notes for regulated laboratories

- Resolution of the critical pair is a system suitability requirement; if it fails, do not report results from the run and investigate before re-running.
- Adjustments made to restore resolution must stay within the allowed adjustments of USP &lt;621&gt; and be documented; anything beyond them is a method change.

## Related symptoms

- [Changed selectivity or elution order](selectivity-change.md)
- [New column of the same type separates differently](new-column-different-separation.md)
- [Broad peaks or low efficiency](broad-peaks.md)
- [Gradient method behaves differently on another instrument](method-transfer-retention-change.md)
- [Column performance degrades quickly](short-column-lifetime.md)
- [SST failure: resolution](sst-resolution-failure.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- European Pharmacopoeia. 2.2.46 Chromatographic separation techniques. EDQM, Council of Europe. Harmonized version implemented 1 January 2023 (Ph. Eur. 11.0); S/N noise window revised in Supplement 11.3.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- Neue U.D. HPLC Columns: Theory, Technology, and Practice. Wiley-VCH, 1997.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
