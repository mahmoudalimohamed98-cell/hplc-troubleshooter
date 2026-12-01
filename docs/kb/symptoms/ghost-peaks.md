# Ghost or unexpected peaks

**Category:** [Ghost peaks & carryover](../README.md#contamination)

<img src="../sketches/ghost.svg" alt="Schematic: Ghost or unexpected peaks" width="360">

> Peaks appear in blank injections, or in samples at positions where no known compound should elute. Ghost peaks can be mistaken for impurities, interfere with integration and make blanks fail, so their source must be found before results are trusted.

**Also called:** extra peaks, unknown peaks, peaks in blank, spurious peaks, artifact peaks, system peaks, contaminant peaks

## First checks

1. Run the gradient without any injection (a no-injection or zero-volume run), then a diluent blank, and compare them; peaks present without any injection come from the mobile phase or the system, not from the sample path.
2. Repeat the no-injection gradient after a longer equilibration at the starting composition; a ghost peak that grows comes from impurities in the weak solvent.
3. Inject two blanks after the highest standard to check for carryover.
4. Compare the extra peak's UV spectrum (DAD) with the analytes and known impurities.

## Quick triage

**Do the peaks also appear in a run without any injection?**

- *Yes, they appear even without an injection* → Contaminants in the mobile phase concentrated on the column; Contamination inside the instrument (degasser, pump, autosampler or tubing)
- *No, only when something is injected* → Extractables from the diluent, glassware, vials, septa or syringe filters; Carryover or late eluters from earlier injections; Degradation of the sample or standard in solution; System peaks from a diluent that differs from the mobile phase

**Does the ghost peak grow when the column is equilibrated longer at the starting composition?**

- *Yes, it grows with longer equilibration* → Contaminants in the mobile phase concentrated on the column
- *No, its size does not change* → Contamination inside the instrument (degasser, pump, autosampler or tubing); Extractables from the diluent, glassware, vials, septa or syringe filters; Carryover or late eluters from earlier injections

**Does the extra peak grow as sample solutions get older?**

- *Yes, it grows over hours or across the sequence* → Degradation of the sample or standard in solution
- *No, it is about the same in fresh and old solutions* → Extractables from the diluent, glassware, vials, septa or syringe filters; Carryover or late eluters from earlier injections; System peaks from a diluent that differs from the mobile phase

## Likely causes

### 1. Contaminants in the mobile phase concentrated on the column

**Likelihood:** High

In gradient methods, traces of organic contaminants in the weak solvent, often from the water, buffer salts, additives such as TFA or ion-pair reagents, detergent residues on glassware, or microbial growth, collect at the head of the column during equilibration. They elute as sharp peaks when the organic proportion rises, and their size grows with the volume of weak solvent passed through the column.

**How to confirm**

- Run no-injection gradients after two different equilibration times; peaks that grow with equilibration time come from the weak solvent.
- Replace one component at a time (fresh water, a new lot of salt or additive, a new bottle of organic solvent) and repeat the blank gradient.

**How to fix**

- Prepare fresh mobile phase from HPLC-grade (or better) water, reagents and solvents in clean, detergent-free glassware; never top up old bottles.
- Replace the contaminated component with a different lot or source and record the lots used.

**Prevention**

- Use freshly purified water, dedicated mobile phase glassware and aqueous mobile phases prepared within their expiry period.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 2. Extractables from the diluent, glassware, vials, septa or syringe filters

**Likelihood:** High

The diluent itself, residues on glassware, plasticizers from plastic containers or pipette tips, vial septa in contact with organic diluents, and syringe filters can all add peaks. These peaks appear in diluent blanks and samples but not in a no-injection run.

**How to confirm**

- Inject diluent taken directly from its bottle in a new vial and septum, and compare it with a diluent blank prepared exactly like the samples.
- Pass diluent through the syringe filter used for samples and inject it to test for filter extractables.

**How to fix**

- Prepare a fresh diluent and use clean glassware, and vials and septa of a type shown to be clean for the method.
- Discard the first portion of filtrate if the method allows it.

**Prevention**

- Keep a reference diluent-blank and placebo chromatogram for each method so that normal blank peaks are known.

> **GMP note:** Changing the vial, septum or filter type for a validated method is a change; confirm there is no interference, and for filters show compatibility and recovery, under change control.

### 3. Carryover or late eluters from earlier injections

**Likelihood:** High

A peak at an analyte's retention time in a blank after a concentrated injection is carryover. A broad peak at an unexpected time may be a strongly retained compound from an earlier injection eluting in a later run. Both have their own entries with detailed checks and fixes.

**How to confirm**

- Inject two blanks after the highest standard; carryover decreases from the first to the second blank.
- Extend the run time of one injection and look for broad peaks eluting after the normal end of the run.

**How to fix**

- Improve needle washing, service the injection valve, or add or lengthen the strong wash at the end of the run, as described in the carryover and late-eluting peaks entries.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 4. Contamination inside the instrument (degasser, pump, autosampler or tubing)

**Likelihood:** Medium

Residues from previous methods, such as ion-pair reagents, plasticizers or strongly retained samples, contaminated autosampler wash solvent or seal-wash solution, or microbial growth in the lines, can bleed continuously from the system. They give peaks or humps even in runs without injection and do not disappear when the mobile phase is replaced.

**How to confirm**

- If the peaks persist with fresh mobile phase and a different column, the contamination is in the instrument.
- Check the age and cleanliness of the autosampler wash solvent and the seal-wash solution.

**How to fix**

- Flush the instrument, without the column, with a sequence of solvents that dissolve the suspected contaminant (for example water, then a strong organic solvent such as isopropanol), and replace wash solvents and inlet filters.

**Prevention**

- Dedicate a system or flow path to ion-pair methods where possible, and flush thoroughly when changing between methods.

### 5. Degradation of the sample or standard in solution

**Likelihood:** Medium

Some analytes degrade in the diluent, in light or at autosampler temperature and form new peaks that grow with time. These peaks appear only in sample or standard injections and increase across a sequence.

**How to confirm**

- Re-inject the same solution after several hours and compare it with a freshly prepared solution.
- Check the validated solution stability period and the autosampler temperature.

**How to fix**

- Prepare fresh solutions, protect them from light if needed, and use the autosampler temperature and stability period established during validation.

### 6. System peaks from a diluent that differs from the mobile phase

**Likelihood:** Low

With UV-absorbing additives or ion-pair reagents in the mobile phase, injecting a diluent that differs from the mobile phase disturbs the equilibrium in the column and gives positive or negative system peaks at fixed retention times, even in blanks. They are real detector responses, not contamination.

**How to confirm**

- Inject the mobile phase itself as a sample; system peaks shrink or disappear when the diluent matches the mobile phase.

**How to fix**

- Match the diluent to the mobile phase where the method allows, or identify the system peaks in the method so they are excluded consistently.

## Notes for regulated laboratories

- An unexpected peak in a sample may be a real impurity or degradation product; do not dismiss it as a ghost peak without evidence, such as its presence in a no-injection run or a diluent blank, and investigate according to the site SOP.
- Exclude blank-related peaks from integration only by a documented, consistent approach defined in the method or SOP, never case by case to obtain a passing result.

## Related symptoms

- [Carryover](carryover.md)
- [Late-eluting peaks from previous injections](late-eluting-peaks.md)
- [Baseline rise, drift or humps during gradient runs](gradient-baseline-drift.md)
- [Negative peaks or baseline dips](negative-peaks.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
