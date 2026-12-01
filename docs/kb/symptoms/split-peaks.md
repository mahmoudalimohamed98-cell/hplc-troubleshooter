# Split, doubled or shouldered peaks

**Category:** [Peak shape](../README.md#peak-shape)

<img src="../sketches/split.svg" alt="Schematic: Split, doubled or shouldered peaks" width="360">

> A peak shows two maxima, a doublet or a shoulder. When every peak splits in the same way the cause is usually physical, at the injector or the column inlet; when only one peak splits it is more often a second compound or a chemical effect. Split peaks cannot be integrated reliably and often fail system suitability.

**Also called:** double peaks, doublet peaks, twin peaks, peak shoulder, shouldered peaks, notched peak

## First checks

1. Check whether all peaks are split in the same way (a physical cause at the injector or column inlet) or only one or a few (co-elution or a chemical cause).
2. Compare the backpressure with the column log at the same flow rate and mobile phase.
3. Compare the sample diluent with the mobile phase, then inject a smaller volume or the sample diluted in mobile phase.
4. Inject a single-component reference standard; if the standard peak is not split but the sample peak is, a second compound is co-eluting.

## Quick triage

**Are all peaks split, or only some?**

- *All peaks, in the same way* → Partially blocked column inlet frit, guard column or in-line filter; Void or channel at the column inlet; Injector fault such as a scratched rotor seal or partially blocked needle; Mobile phase entering the column much colder than the column
- *Mainly early-eluting peaks* → Sample solvent much stronger than, or immiscible with, the mobile phase
- *Only one peak, or a few* → Two compounds eluting almost together; Mobile phase pH close to the analyte pKa, or poorly buffered; Analyte converting between forms, or degrading, during the separation

**Is the backpressure higher than usual for this column?**

- *Yes, clearly higher* → Partially blocked column inlet frit, guard column or in-line filter
- *No, it is normal* → Void or channel at the column inlet; Sample solvent much stronger than, or immiscible with, the mobile phase; Two compounds eluting almost together; Injector fault such as a scratched rotor seal or partially blocked needle

## Likely causes

### 1. Partially blocked column inlet frit, guard column or in-line filter

**Likelihood:** High

Particles from samples, pump seals or a worn rotor seal collect on the inlet frit and block part of it. The sample then enters the packed bed through two or more paths and every peak splits or shows a shoulder in the same way. The backpressure is usually higher than normal.

**How to confirm**

- Compare the backpressure with the column log at the same flow rate and mobile phase.
- Remove the guard column or in-line filter and re-inject; if the split disappears, the guard or filter was the problem.

**How to fix**

- Replace the guard cartridge or in-line filter.
- If the manufacturer allows it, reverse the column and flush it to waste at low flow (never into the detector); otherwise replace the column.

**Prevention**

- Filter or centrifuge samples and use a guard column or in-line filter, especially for samples with excipients or particles.

**Procedures:** [Locate a pressure restriction](../procedures/isolate-blockage.md), [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 2. Void or channel at the column inlet

**Likelihood:** High

A gap at the top of the packed bed, caused by pressure shocks, dissolution of silica at high pH or long use, lets the sample spread before it enters the bed and split into two zones. All peaks split or show shoulders, early peaks most, and the onset is often sudden. The backpressure is normal or slightly lower.

**How to confirm**

- Look for a sudden onset after a pressure surge, a dropped column or use outside the column's pH or temperature limits.
- Install a new column of the same type; if the peaks recover, the old column is damaged.

**How to fix**

- Replace the column; reversing a voided column rarely gives a lasting repair.

**Prevention**

- Ramp the flow rate gradually and stay within the column's pressure, pH and temperature limits.

### 3. Sample solvent much stronger than, or immiscible with, the mobile phase

**Likelihood:** High

A strong diluent carries part of the analyte ahead of the rest until the injection plug mixes with the mobile phase, giving a doublet or a shoulder, mostly for early peaks and larger injection volumes. A diluent that does not mix with the mobile phase, or a very viscous one, forms a separate plug and distorts peaks in the same way.

**How to confirm**

- Compare the diluent with the mobile phase composition at the time of injection.
- Inject half the volume, or the sample diluted in mobile phase; if the split disappears, the diluent is the cause.

**How to fix**

- Prepare the sample in the diluent the method specifies; where the method allows, use the mobile phase or a weaker solvent.
- Reduce the injection volume within the allowed adjustments of USP &lt;621&gt;, provided system suitability is still met.

> **GMP note:** Changing the diluent is a change to the procedure unless the method already permits it.

### 4. Two compounds eluting almost together

**Likelihood:** Medium

An impurity, degradation product, excipient or isomer eluting very close to the analyte produces a shoulder or a doublet on that peak only. The size ratio of the two parts often differs between standard and sample, or between samples, and the UV spectrum changes across the peak.

**How to confirm**

- Inject a single-component reference standard and a placebo or blank and compare the peak shape with the sample.
- Check peak purity across the peak with a diode-array detector, or use mass spectrometry if available.
- Change the column temperature slightly within the allowed adjustments; two compounds usually move apart or closer together.

**How to fix**

- Identify the second compound before reporting results; if the method cannot resolve it, raise it with the method owner.

> **GMP note:** An unexpected shoulder in a sample may be a new impurity or degradation product; investigate it according to the site SOP rather than integrating it away.

### 5. Injector fault such as a scratched rotor seal or partially blocked needle

**Likelihood:** Medium

A scratched rotor seal or damaged stator lets part of the sample bypass or be released late, and a partially blocked needle, needle seat or loop can load the sample in two portions. Every peak can then appear doubled, often together with poor area precision, carryover or a small leak at the injection valve.

**How to confirm**

- Check whether poor area precision or carryover started at the same time as the split peaks.
- Inject the same solution several times and look for a changing ratio between the two parts of each peak.
- Inspect the rotor seal, needle and needle seat according to the instrument manual.

**How to fix**

- Replace the rotor seal (and the stator if it is scratched), and replace or clean a blocked needle, needle seat or sample loop.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 6. Mobile phase pH close to the analyte pKa, or poorly buffered

**Likelihood:** Low

Near its pKa an analyte's retention is very sensitive to small pH changes. The ionized and neutral forms exchange far faster than the separation, so they elute as one band; but with a weak buffer, or a sample diluent at a different pH that overwhelms the buffer, the local pH within the band shifts and the peak becomes distorted or split.

**How to confirm**

- Re-measure the pH of the aqueous component with a freshly calibrated pH meter and check the buffer concentration in the preparation record.
- Inject the sample diluted in mobile phase; if the peak recovers, the sample diluent is overwhelming the buffer.

**How to fix**

- Prepare fresh buffer exactly as written; where the method permits, adjust the pH within ±0.2 units and the buffer concentration within ±10%.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 7. Analyte converting between forms, or degrading, during the separation

**Likelihood:** Low

Some compounds interconvert on the time scale of the separation, such as cis and trans isomers, tautomers, rotamers or sugar anomers, or degrade on the column. The result is two peaks joined by a raised plateau, and the shape changes with column temperature, flow rate and sample age.

**How to confirm**

- Change the flow rate or temperature slightly within the allowed adjustments; a change in the height of the plateau between the peaks points to interconversion.
- Inject a freshly prepared solution and an older one; growth of the second peak with time points to degradation.

**How to fix**

- Run at exactly the temperature and conditions in the method, which may have been chosen to control the interconversion.
- If the analyte degrades, prepare solutions fresh and store them as the method specifies (for example cooled and protected from light).

### 8. Mobile phase entering the column much colder than the column

**Likelihood:** Low

At elevated column temperatures, mobile phase that has not been preheated creates a temperature difference between the center and the wall of the column. Analytes travel at different speeds across the column, so all peaks broaden and can split, more so at high flow rates.

**How to confirm**

- Confirm that the eluent preheater or heat exchanger is installed and that the column sits fully inside the column compartment.

**How to fix**

- Connect the column through the preheater or heat exchanger provided for the column compartment, as configured during method validation.

## Notes for regulated laboratories

- Do not integrate the two parts of a split peak as one, or drop a shoulder, without a documented scientific justification that is visible in the audit trail.
- Split peaks in the system suitability solution invalidate the run; find and correct the cause before re-running.

## Related symptoms

- [Peak fronting](peak-fronting.md)
- [Peak tailing](peak-tailing.md)
- [Broad peaks or low efficiency](broad-peaks.md)
- [Loss of resolution](loss-of-resolution.md)
- [System pressure higher than normal](high-pressure.md)
- [SST failure: resolution](sst-resolution-failure.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Neue U.D. HPLC Columns: Theory, Technology, and Practice. Wiley-VCH, 1997.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
