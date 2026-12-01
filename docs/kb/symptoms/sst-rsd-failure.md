# SST failure: replicate-injection %RSD

**Category:** [System suitability failures (GMP)](../README.md#sst)

<img src="../sketches/precision-scatter.svg" alt="Schematic: SST failure: replicate-injection %RSD" width="360">

> The relative standard deviation of replicate injections of the reference solution is above the limit set by the monograph or validated method, so the run cannot be used for reporting. The cause is usually the autosampler, inconsistent integration, a system that was not yet equilibrated, or a solution changing in the vial, rather than the column.

**Also called:** repeatability failure, system precision failure, high RSD of standard injections, replicate injections not reproducible, area RSD failure

## First checks

1. Stop the sequence, do not report results for samples in the run, and record the failure as the site SOP requires.
2. Look at the individual values and decide whether one injection is an outlier, the values trend up or down, or they scatter randomly.
3. Confirm that every replicate peak is integrated the same way with the method's processing parameters, and that the %RSD uses the response and number of injections the method specifies.
4. Check the retention times of the replicates; if they scatter too, suspect the pump or mobile phase rather than the injector.
5. Inspect the vial fill volume, septum and cap, and the autosampler for leaks, air in the syringe line and the wash solvent level.

## Quick triage

**What pattern do the replicate values show?**

- *One injection is clearly different from the others* → Air in the syringe, sample loop or needle line; Partly blocked needle or worn, leaking needle seat; Inconsistent integration of the replicate peaks
- *The first one or two injections differ, then the values settle* → System not equilibrated before the replicate injections
- *Values trend steadily up or down* → Reference solution changing in the vial (evaporation or degradation); System not equilibrated before the replicate injections
- *Values scatter randomly* → Worn or scratched injection valve rotor seal; Air in the syringe, sample loop or needle line; Unstable pump flow from air in the pump or a sticking check valve; Peak too small compared with the baseline noise

**Do retention times scatter as well as areas?**

- *Yes, retention times also vary* → Unstable pump flow from air in the pump or a sticking check valve
- *No, retention times are stable* → Air in the syringe, sample loop or needle line; Partly blocked needle or worn, leaking needle seat; Worn or scratched injection valve rotor seal; Inconsistent integration of the replicate peaks; Reference solution changing in the vial (evaporation or degradation)

## Likely causes

### 1. Air in the syringe, sample loop or needle line

**Likelihood:** High

A bubble in the metering syringe or sample path means part of the drawn volume is air, so less sample reaches the column. Common reasons are an undegassed wash or flush solvent, too little solution in the vial, a draw speed too fast for a viscous or volatile solution, and a needle set too high in the vial.

**How to confirm**

- Check the fill volume of the vial against the needle depth and the volume drawn per injection.
- Look for bubbles in the syringe and sample lines, and check the wash and flush solvent levels.

**How to fix**

- Purge the autosampler syringe and lines with degassed solvent as the manufacturer describes.
- Fill vials to the volume the method or instrument requires, and reduce the draw speed for viscous solutions where the method allows.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 2. Partly blocked needle or worn, leaking needle seat

**Likelihood:** Medium

Particles or septum fragments can partly block the needle, and a worn needle seat leaks a variable part of each injection. Results scatter, often with occasional low values, and carryover may increase at the same time. The problem often follows injections of samples containing particles or the use of unsuitable septa.

**How to confirm**

- Inspect the needle tip and the needle seat for damage, deposits and septum particles.
- Inject the same solution several times from one vial and look for random low values.

**How to fix**

- Clean or replace the needle and needle seat following the manufacturer's instructions.
- Use septa suited to the needle type and avoid overtightened caps that cause septum coring.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 3. Worn or scratched injection valve rotor seal

**Likelihood:** Medium

Scratches in the rotor seal let a variable amount of sample leak between ports when the valve switches. Injection precision gets worse over time, and small leaks or carryover may appear at the valve. Wear is faster with buffers that crystallize in the valve and with abrasive particles in samples.

**How to confirm**

- Check the injection valve for wetness or salt deposits and look for increasing carryover in blanks.
- Review the number of valve switches or injections against the manufacturer's maintenance interval.

**How to fix**

- Replace the rotor seal, and the stator if it is scratched, then repeat the precision test.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 4. Inconsistent integration of the replicate peaks

**Likelihood:** Medium

If the peak sits on a noisy or drifting baseline, has a shoulder, or is small compared with the noise, integration events can place the baseline or the peak end differently from one injection to the next. The area varies although the injected amount does not.

**How to confirm**

- Overlay the replicate injections with their baselines and check that start and end points are placed the same way.
- Compare the %RSD of peak height with that of peak area; much better height precision points to inconsistent integration of the tail or baseline.

**How to fix**

- If integration is inconsistent, correct the processing parameters under change control and reprocess with the reason documented.

**Procedures:** [Laboratory investigation checklist for SST failures and OOS results](../procedures/lab-investigation-checklist.md)

> **GMP note:** Integration changes must be scientifically justified, applied consistently to all injections and visible in the audit trail; manual integration must follow the site SOP.

### 5. System not equilibrated before the replicate injections

**Likelihood:** Medium

The first injections after start-up, a mobile phase change or a long idle period can give different responses while the column, detector and temperatures settle, or while active sites in the flow path adsorb part of the analyte. The values trend at first and then stabilize.

**How to confirm**

- Check whether the first one or two injections differ from the rest and whether the baseline and pressure were stable before the sequence started.

**How to fix**

- Equilibrate until baseline and pressure are stable, and use conditioning injections where the method or SOP provides for them, before injecting the replicates.

**Procedures:** [Systematic troubleshooting approach](../procedures/systematic-approach.md)

> **GMP note:** Conditioning injections must be defined in the method or SOP in advance; they cannot be added afterwards to exclude failing results.

### 6. Reference solution changing in the vial (evaporation or degradation)

**Likelihood:** Medium

Evaporation of a volatile diluent through a pierced septum raises the concentration, while degradation, adsorption to the vial or precipitation lowers it. Either gives a steady trend across the replicates, which is worse with warm autosamplers and long sequences. Light-sensitive compounds may also degrade in clear vials.

**How to confirm**

- Look for a steady upward or downward trend in the replicate areas.
- Check the vial caps, the autosampler temperature and the validated stability period of the solution.

**How to fix**

- Prepare a fresh solution, use suitable vials and caps, and set the autosampler temperature specified in the method.

### 7. Unstable pump flow from air in the pump or a sticking check valve

**Likelihood:** Medium

With concentration-sensitive detectors such as UV, peak area depends on flow rate, so an unstable flow gives scattered areas. Retention times then scatter as well, and the pressure trace often shows more ripple than usual. The usual sources are poor degassing, an empty or blocked solvent line, or a dirty check valve.

**How to confirm**

- Check whether retention times also scatter and whether the pressure ripple is larger than usual.

**How to fix**

- Purge the pump, check the solvent supply and degasser, and clean or replace any sticking check valve.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md), [Clean or replace check valves](../procedures/check-valve-service.md)

### 8. Peak too small compared with the baseline noise

**Likelihood:** Low

When the system suitability peak is small, for example in a low-level solution, baseline noise becomes a large part of the measured area and precision worsens. Higher noise from the lamp, flow cell or mobile phase has the same effect.

**How to confirm**

- Compare the signal-to-noise ratio of the peak with earlier passing runs.

**How to fix**

- Find and remove the source of the extra noise, then repeat the test.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

## Notes for regulated laboratories

- Results from a run that fails system suitability are not reported; document the failure and the investigation as the site SOP requires.
- Do not discard or add injections to bring the %RSD within the limit. Exclude an injection only for a documented assignable cause found independently of its value (for example an injection error logged by the instrument), as the SOP defines; all injections stay in the record.
- The permitted %RSD and number of injections come from the monograph or validated method; Ph. Eur. 2.2.46 gives an equation for the maximum permitted %RSD in assays of active substances, available in the project calculators.

## Related symptoms

- [Poor injection precision (high area %RSD)](poor-area-precision.md)
- [Response drifting through a sequence (bracketing standards fail)](response-drift-in-sequence.md)
- [Retention times scattering from run to run](retention-time-variable.md)
- [Carryover](carryover.md)
- [SST failure: signal-to-noise (sensitivity)](sst-sn-failure.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- European Pharmacopoeia. 2.2.46 Chromatographic separation techniques. EDQM, Council of Europe. Harmonized version implemented 1 January 2023 (Ph. Eur. 11.0); S/N noise window revised in Supplement 11.3.
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>
- MHRA. Guidance on GxP data integrity. Medicines and Healthcare products Regulatory Agency, March 2018. <https://www.gov.uk/government/publications/guidance-on-gxp-data-integrity>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
