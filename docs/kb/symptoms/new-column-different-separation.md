# New column of the same type separates differently

**Category:** [Resolution, selectivity & column life](../README.md#separation)

<img src="../sketches/selectivity-change.svg" alt="Schematic: New column of the same type separates differently" width="360">

> A newly installed column described the same way as the old one gives different retention, peak spacing or resolution, sometimes enough to fail system suitability. Stationary phases vary between lots, and much more between brands that share a USP L-category, and a new column also differs from one that has aged in use.

**Also called:** column-to-column variability, lot-to-lot variability, new column different selectivity, column replacement problem, column equivalence, same L1 different result

## First checks

1. Compare the new column's brand, product name, dimensions, particle size and pore size with the method and with the column that worked.
2. Equilibrate the new column fully, longer for ion-pair or additive-containing mobile phases, and inject the system suitability solution twice to confirm the result is stable.
3. If the old column is still usable, run both under identical conditions to separate a column difference from a system or mobile phase difference.
4. Check the validation or robustness report for the columns, lots or brands shown to work.

## Quick triage

**How does the new column differ from the old one?**

- *Same brand and product, different lot* → Normal lot-to-lot variability of the stationary phase; New column not yet fully equilibrated; The old column had changed with use
- *Different brand within the same USP L-category* → A different brand within the same USP L-category
- *Different dimensions, particle size or particle type* → Different column dimensions, particle size, pore size or particle type

**Does the separation keep changing over the first injections on the new column?**

- *Yes, retention or spacing is still moving* → New column not yet fully equilibrated; Storage solvent not compatible with the mobile phase
- *No, it is stable but different* → Normal lot-to-lot variability of the stationary phase; A different brand within the same USP L-category; Different column dimensions, particle size, pore size or particle type; The old column had changed with use

## Likely causes

### 1. Normal lot-to-lot variability of the stationary phase

**Likelihood:** High

Each lot of silica and bonded phase differs slightly in surface area, bonding density, end-capping, residual silanol activity and metal content. Manufacturers test lots with their own test mixtures, which may not reflect your critical pair, so bases, chelating compounds and closely related impurities can separate differently on a new lot.

**How to confirm**

- Compare lot and serial numbers on the column certificates of the old and new columns.
- Review robustness data from validation for the lots tested, and ask the manufacturer about the lot if the difference is large.

**How to fix**

- Use a lot shown to work; some manufacturers can supply columns from a specific or reserved lot.
- If needed, apply only the allowed adjustments of USP &lt;621&gt; to meet system suitability, and document them.

**Prevention**

- Test more than one column lot during method development or validation, and keep a qualified spare column for critical methods.

### 2. A different brand within the same USP L-category

**Likelihood:** High

USP L-categories describe the type of packing in broad terms; one category contains many columns with very different purity, carbon load, end-capping and silanol activity. Two columns with the same L-number are not necessarily equivalent, and selectivity for ionizable and polar compounds can differ markedly.

**How to confirm**

- Compare the column brand and product with the column named in the method or used during validation.
- Use a column-comparison database based on the hydrophobic-subtraction model to judge how similar the two columns are.

**How to fix**

- Return to the column brand and product named in the method or proven during validation.
- If a substitute is unavoidable, choose a demonstrated close equivalent and qualify it through change control.

> **GMP note:** For an in-house validated method, a different column brand is a method change unless validation or robustness data cover it; for a compendial method, verify and document that the column meets system suitability.

### 3. New column not yet fully equilibrated

**Likelihood:** Medium

A new column arrives in a storage solvent and its surface needs time to equilibrate with the mobile phase. Ion-pair reagents, amine additives, some buffers and HILIC phases need many column volumes, so retention and spacing drift over the first injections.

**How to confirm**

- Plot retention and relative retention over the first injections; a steady trend shows equilibration is still in progress.

**How to fix**

- Flush out the storage solvent, then equilibrate with mobile phase until consecutive system suitability injections agree.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 4. Different column dimensions, particle size, pore size or particle type

**Likelihood:** Medium

Length, internal diameter, particle size, pore size and particle type (fully or superficially porous) change efficiency, retention and pressure. In gradient elution a different column volume also changes the gradient relative to the column, so peak spacing changes unless flow rate and gradient times are scaled accordingly.

**How to confirm**

- Compare the column label with the method for each dimension, particle size, pore size and particle type.

**How to fix**

- Use the dimensions specified, or keep the change within the allowed adjustments of USP &lt;621&gt; and scale flow rate, injection volume and gradient times with the equations in that chapter.

> **GMP note:** Column changes beyond the allowed adjustments are method changes and need change control.

### 5. The old column had changed with use

**Likelihood:** Medium

A column that has been used for months loses bonded phase and changes selectivity slowly, and reference chromatograms and expectations tend to drift with it. The new column may actually be closer to the separation seen during validation than the old one was.

**How to confirm**

- Compare the new column's chromatogram with the validation report or the original reference chromatogram, not only with the last run.

**How to fix**

- If the new column matches the validated separation, update the working reference chromatogram and review the old column's trend data.

### 6. Storage solvent not compatible with the mobile phase

**Likelihood:** Low

Columns are shipped in a storage solvent that is often high in organic solvent. Pumping a buffered mobile phase straight into it can precipitate buffer salts at the column inlet, and a storage solvent that does not mix with the mobile phase leaves parts of the bed poorly wetted.

**How to confirm**

- Read the shipping solvent on the column certificate or label and compare it with the mobile phase.
- Check for higher-than-expected backpressure after installation.

**How to fix**

- Flush with a buffer-free solvent miscible with both the storage solvent and the mobile phase, then introduce the mobile phase.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

## Notes for regulated laboratories

- Record the column brand, part number, serial number and lot in the analytical record so that column differences can be traced.
- Columns or lots shown to work in validation or robustness studies can be used as documented; any other change of column is handled through change control.

## Related symptoms

- [Changed selectivity or elution order](selectivity-change.md)
- [Loss of resolution](loss-of-resolution.md)
- [Column performance degrades quickly](short-column-lifetime.md)
- [Sudden shift in retention times (all peaks)](retention-time-shift.md)
- [SST failure: resolution](sst-resolution-failure.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- Neue U.D. HPLC Columns: Theory, Technology, and Practice. Wiley-VCH, 1997.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- ICH Q14 Analytical Procedure Development. International Council for Harmonisation, Step 4, 1 November 2023.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
