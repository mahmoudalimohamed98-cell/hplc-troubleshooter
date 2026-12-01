# Peak tailing

**Category:** [Peak shape](../README.md#peak-shape)

<img src="../sketches/tailing.svg" alt="Schematic: Peak tailing" width="360">

> The back of the peak returns to the baseline more slowly than the front, so the peak looks stretched to the right. Tailing lowers resolution and plate count, makes integration less reliable and is a common reason for a high symmetry (tailing) factor in system suitability.

**Also called:** tailing peaks, asymmetric peaks, high tailing factor, high symmetry factor, peak asymmetry

## First checks

1. Compare with the last good chromatogram of the same method and column, and note whether the tailing appeared suddenly or grew gradually.
2. Check whether all peaks tail (usually a physical problem) or only some, typically bases or metal-chelating compounds (usually a chemical problem).
3. Inject one tenth of the usual amount; if the peak becomes more symmetrical, the column is overloaded.
4. Confirm that the mobile phase pH, buffer concentration and column type match the method.

## Quick triage

**Do all peaks tail, including neutral compounds, or only some?**

- *All peaks tail, including neutral and early-eluting compounds* → Partially blocked column inlet frit, guard column or in-line filter; Void or channel at the column inlet; Extra-column (dead) volume from tubing or badly made fittings
- *Mainly basic (amine-containing) compounds* → Secondary interactions between basic analytes and residual silanols; Mobile phase pH close to the analyte pKa, or prepared incorrectly; Buffer too dilute for the sample load
- *Compounds that can chelate metals (e.g., tetracyclines, catechols, phosphates)* → Chelation with metal ions in the column, hardware or sample matrix
- *Only the main, high-concentration peak* → Too much analyte on the column (mass overload)
- *Only in sample injections, not in the reference standard* → A co-eluting compound hidden in the tail; Chelation with metal ions in the column, hardware or sample matrix

**Did the tailing appear suddenly or develop gradually?**

- *Suddenly, after a pressure shock, new fitting, new column or new mobile phase batch* → Void or channel at the column inlet; Partially blocked column inlet frit, guard column or in-line filter; Extra-column (dead) volume from tubing or badly made fittings; Mobile phase pH close to the analyte pKa, or prepared incorrectly
- *Gradually over many injections* → Strongly retained contaminants on the column; Secondary interactions between basic analytes and residual silanols; Partially blocked column inlet frit, guard column or in-line filter

## Likely causes

### 1. Secondary interactions between basic analytes and residual silanols

**Likelihood:** High

Ionized residual silanol groups on silica-based phases act as weak cation exchangers. Protonated bases are held back by this second, slower retention mechanism, which produces a tail. The effect is strongest at intermediate pH (about 4–7), on older high-metal (type A) silica, and as the bonded phase and end-capping wear away with use.

**How to confirm**

- Compare a neutral compound with the basic analyte in the same run; if only the base tails, suspect silanol activity.
- Review the column log; tailing of bases that grows with the number of injections points to an ageing column.
- Run the method on a new column of the specified type; if the tailing disappears, the old column surface has degraded.

**How to fix**

- Replace the column with a new one of the type and dimensions specified in the method.
- Increase the buffer concentration within the permitted adjustment so buffer cations compete for silanol sites.

**Prevention**

- During method development, choose high-purity (type B), end-capped or hybrid-particle columns for basic analytes, and consider a low pH (about 2–3), where most silanols are not ionized, within the column's pH range.
- Keep a column logbook (injections, pressure, plate count, tailing) so a worn column is recognized early.

> **GMP note:** A different column chemistry, a pH more than ±0.2 units from the method, or adding an amine modifier such as triethylamine is a change to the procedure, not an allowed adjustment; handle it through change control and appropriate verification or validation.

### 2. Mobile phase pH close to the analyte pKa, or prepared incorrectly

**Likelihood:** High

Near the analyte pKa, retention and peak shape are very sensitive to small pH errors. If the buffer capacity is low, the sample or its diluent can shift the local pH within the band and give a distorted, tailing peak. pH errors also change how many silanols are ionized, so an incorrectly prepared buffer can produce tailing that was not seen before.

**How to confirm**

- Re-measure the pH of the aqueous component with a freshly calibrated pH meter and compare with the method.
- Check the preparation record for the buffer salt, its concentration and whether the pH was adjusted before the organic solvent was added.

**How to fix**

- Prepare a fresh buffer exactly as written, adjusting the pH of the aqueous portion before mixing with organic solvent.
- Where the method permits, adjust the pH within the allowed range (USP &lt;621&gt; allows ±0.2 units unless the procedure says otherwise).

**Prevention**

- Choose a buffer with a pKa within about ±1 unit of the target pH, and set the method pH well away from analyte pKa values during development.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 3. Buffer too dilute for the sample load

**Likelihood:** Medium

A weak buffer cannot hold the pH when a concentrated acidic or basic sample passes through the column, so the local pH inside the peak zone shifts and the peak tails. Very low buffer concentrations also leave silanol sites uncovered.

**How to confirm**

- Compare the buffer concentration with the method and check the sample diluent pH.
- Inject the sample diluted in mobile phase; improved shape points to a buffer-capacity problem.

**How to fix**

- Prepare the buffer at the specified concentration; increase it within the permitted adjustment (±10%) if needed.
- Dissolve or dilute the sample in the mobile phase or a weaker, buffered diluent where the method allows.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 4. Chelation with metal ions in the column, hardware or sample matrix

**Likelihood:** Medium

Compounds that chelate metals, such as tetracyclines, catechols, phosphates and some hydroxy acids, bind to trace metals in older silica, stainless-steel frits and tubing, or to metal ions released by excipients in the sample. This secondary binding gives tailing and can lower recovery.

**How to confirm**

- Inject a pure reference standard and the sample preparation; tailing that is worse in the sample points to metal ions from the matrix.
- Check whether the method specifies a chelating additive (for example EDTA or oxalic acid) and that it was added at the correct concentration.

**How to fix**

- Prepare the mobile phase with any chelating additive the method specifies, and flush the system with it before injecting.
- Replace the column with a new one of the specified type; low-metal silica reduces the effect.

> **GMP note:** Adding a chelating agent or changing to metal-free (bio-inert) hardware is a method change unless the procedure already includes it.

### 5. Too much analyte on the column (mass overload)

**Likelihood:** Medium

When the amount injected saturates the stationary phase, the peak becomes a right-angled triangle with a steep front and a long tail, and retention time decreases slightly as the load increases. Basic compounds on silica overload at much lower amounts than neutrals.

**How to confirm**

- Inject one half and one tenth of the usual amount; overload is confirmed if the tail shrinks and retention time increases slightly.

**How to fix**

- Reduce the sample concentration or injection volume within the limits of the method.

**Prevention**

- Check loading capacity during method development, especially for assay methods with concentrated solutions.

### 6. Partially blocked column inlet frit, guard column or in-line filter

**Likelihood:** Medium

Particles from samples, pump seals or a worn injector rotor seal collect on the inlet frit and distort the flow into the packed bed. All peaks tail or split in a similar way, and the backpressure is usually higher than normal.

**How to confirm**

- Compare the current backpressure with the column log at the same flow rate and mobile phase.
- Remove the guard column or in-line filter and re-inject; if the peak shape recovers, the guard or filter was the problem.

**How to fix**

- Replace the guard cartridge or in-line filter.
- If the manufacturer allows it, reverse the column and flush it to waste at low flow (never into the detector); otherwise replace the column.

**Prevention**

- Filter or centrifuge samples (0.45 µm, or 0.2 µm for sub-2 µm columns) and use a guard column or in-line filter.

**Procedures:** [Locate a pressure restriction](../procedures/isolate-blockage.md), [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 7. Void or channel at the column inlet

**Likelihood:** Medium

Pressure shocks, dropping the column, use above its pH or temperature limits, or simply long use can settle the packed bed and leave a gap at the inlet. All peaks tail, broaden or split, and early peaks are affected most.

**How to confirm**

- Look for a sudden onset after a pressure surge, a dropped column or use outside the column's limits.
- Install a new column of the same type; if the peak shape recovers, the old column is damaged.

**How to fix**

- Replace the column; reversing a voided column rarely gives a lasting repair.

**Prevention**

- Increase the flow rate gradually, avoid pressure shocks and stay within the column's pH, temperature and pressure limits.

### 8. Extra-column (dead) volume from tubing or badly made fittings

**Likelihood:** Medium

A gap in a fitting (ferrule set at the wrong depth), tubing that is too long or too wide, or an oversized flow cell adds volume between injector and detector. Early, narrow peaks tail most, and small columns (2.1 mm internal diameter, UHPLC) are affected far more than 4.6 mm columns.

**How to confirm**

- Inspect every fitting between injector, column and detector, especially any changed recently.
- Check whether early peaks tail more than late peaks; that pattern points to extra-column volume.

**How to fix**

- Re-make fittings so the tubing bottoms out in each port, using the correct ferrule for each port type.
- Use the shortest practical connection tubing with an internal diameter suited to the column (for example 0.12–0.17 mm for conventional HPLC).

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md)

### 9. Strongly retained contaminants on the column

**Likelihood:** Medium

Matrix components, excipients or late-eluting compounds build up at the head of the column and create new active sites. Tailing worsens gradually, often together with rising pressure and ghost peaks.

**How to confirm**

- Review the sample type (oils, polymers, excipients) and whether the method includes a strong-solvent wash step.
- Flush the column with a strong solvent and re-test; improvement confirms contamination.

**How to fix**

- Clean the column following the manufacturer's procedure; replace it if performance does not recover.

**Prevention**

- Use a guard column, appropriate sample clean-up and a final high-organic wash in gradient methods.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 10. A co-eluting compound hidden in the tail

**Likelihood:** Medium

An impurity, degradant or excipient eluting just after the main peak can merge with it and look like tailing. The apparent tailing then differs between standard and sample, or between batches, and changes when the selectivity changes slightly.

**How to confirm**

- Compare the peak shape of the reference standard with that of the sample; tailing only in the sample points to a co-eluting compound.
- Check peak purity across the peak with a DAD, or compare spectra from the front and back of the peak.
- Inject a placebo or blank matrix to see whether an excipient elutes at the same time.

**How to fix**

- Report the finding; resolving a co-elution usually needs method development and change control rather than an adjustment.

### 11. Detector response time (time constant) too slow or data rate too low

**Likelihood:** Low

A long detector time constant or a low sampling rate smears narrow peaks towards later times, which looks like tailing and lowers the apparent plate count. The effect is most visible on fast, narrow peaks.

**How to confirm**

- Compare the detector response time and data rate with the method and with the narrowest peak width (aim for at least 20 data points across a peak).

**How to fix**

- Set the response time and data rate specified in the method; if none is specified, choose settings that give enough points across the narrowest peak.

## Notes for regulated laboratories

- Do not change integration parameters or integrate manually just to make a tailing peak pass system suitability; integration changes must be scientifically justified, documented and reviewed in the audit trail.
- The acceptance limit for the symmetry (tailing) factor is set by the monograph or validated method; record the column serial number and history when investigating a failure.

## Related symptoms

- [SST failure: tailing (symmetry) factor](sst-tailing-failure.md)
- [Peak fronting](peak-fronting.md)
- [Split, doubled or shouldered peaks](split-peaks.md)
- [Broad peaks or low efficiency](broad-peaks.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- McCalley D.V. The challenges of the analysis of basic compounds by high performance liquid chromatography: some possible approaches for improved separations. J. Chromatogr. A 1217 (2010) 858–880.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
