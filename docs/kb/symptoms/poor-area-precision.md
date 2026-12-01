# Poor injection precision (high area %RSD)

**Category:** [Response, precision & calibration](../README.md#response)

<img src="../sketches/precision-scatter.svg" alt="Schematic: Poor injection precision (high area %RSD)" width="360">

> Replicate injections of the same solution give peak areas that vary more than usual, so the %RSD of the standard injections is high or fails system suitability. The autosampler is the most common source, but integration of small or noisy peaks, unstable solutions and an unstable flow rate can also be responsible.

**Also called:** poor repeatability, poor precision, high %RSD, area RSD fails, injection repeatability, variable peak areas, irreproducible peak areas

## First checks

1. Check whether retention times vary as well; if they do, suspect the pump or temperature rather than the injector.
2. Look at the order of the areas; random scatter suggests the injector or integration, a steady trend suggests evaporation or an unstable solution.
3. Inspect the metering syringe, sample loop and lines for air bubbles, and the injection valve and needle seat for leaks.
4. Check the vial fill level, the needle height and the draw speed settings.
5. Overlay the replicate chromatograms and compare the baseline placement of each integration.

## Quick triage

**How do the replicate areas vary?**

- *Randomly up and down* → Air in the metering syringe, sample loop or autosampler flush lines; Sample uptake problems (low vial volume, needle height, draw speed, partial loop fill); Worn or scratched injection valve rotor seal; Leaking or partly blocked needle or needle seat; Inconsistent integration of small or noisy peaks
- *Steadily increasing or decreasing through the replicates* → Unstable, evaporating or inhomogeneous solution
- *Only small peaks (impurities or quantitation-limit level) vary; the main peak is precise* → Inconsistent integration of small or noisy peaks

**Do the retention times vary as well?**

- *Yes, retention times and areas both vary* → Unstable flow rate or temperature
- *No, retention times are stable* → Air in the metering syringe, sample loop or autosampler flush lines; Sample uptake problems (low vial volume, needle height, draw speed, partial loop fill); Worn or scratched injection valve rotor seal; Leaking or partly blocked needle or needle seat; Unstable, evaporating or inhomogeneous solution

## Likely causes

### 1. Air in the metering syringe, sample loop or autosampler flush lines

**Likelihood:** High

Autosamplers measure the injected volume with a syringe or metering pump. An air bubble in the syringe, the sample line or the flush solvent line compresses during sample uptake, so the volume drawn varies from injection to injection. Bubbles come from undegassed wash solvent, warm solvent releasing gas, or a loose fitting.

**How to confirm**

- Inspect the metering syringe and the sample and flush lines for bubbles.
- Check the level and degassing of the flush or wash solvent reservoir.

**How to fix**

- Purge or prime the metering device and lines following the manufacturer's procedure.
- Degas the wash solvent, keep its reservoir filled, and tighten or replace leaking fittings on the metering device.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 2. Sample uptake problems (low vial volume, needle height, draw speed, partial loop fill)

**Likelihood:** Medium

If the needle tip sits close to the liquid surface or to the bottom of an insert, it can draw air or a variable volume. Viscous samples need slower draw speeds to fill the loop or syringe completely. Partial-loop injections that use a large part of the loop volume are less precise than smaller fractions or full-loop injections.

**How to confirm**

- Check the vial fill level, the insert type and the needle height setting.
- As a diagnostic, reduce the draw speed and check whether precision improves.
- Compare the injection volume with the installed loop volume.

**How to fix**

- Fill vials sufficiently and set the needle height for the vial or insert in use.
- Use slower draw and eject speeds for viscous samples.
- Where the method allows, use a larger loop or full-loop mode; for partial-loop filling, a typical guideline is to inject no more than half the loop volume.

### 3. Worn or scratched injection valve rotor seal

**Likelihood:** Medium

Scratches on the rotor seal or stator face let a variable part of the sample leak across ports or to waste during injection. Precision worsens gradually, and carryover and leaks at the valve often appear at the same time.

**How to confirm**

- Look for liquid at the valve drain or weep port, and check how many injections the rotor seal has made since it was last replaced.
- Run a carryover test; carryover together with poor precision points to the valve.

**How to fix**

- Replace the rotor seal, and the stator if its face is scored, then repeat the precision test.

**Prevention**

- Flush buffers out of the injector at the end of each day, filter samples, and replace rotor seals on a preventive maintenance schedule.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 4. Leaking or partly blocked needle or needle seat

**Likelihood:** Medium

A worn needle seat, a bent needle or a partly blocked needle or seat capillary lets sample leak back or restricts uptake. The injected volume varies, and carryover or a pressure disturbance at the moment of injection is often seen as well.

**How to confirm**

- Inspect the needle tip for damage and the needle seat for leaks after injection.
- Look for an unusual pressure disturbance at the moment of injection.

**How to fix**

- Replace the needle seat or needle, or back-flush a blocked seat capillary as the manufacturer describes.

**Prevention**

- Filter or centrifuge samples to remove particles.

### 5. Inconsistent integration of small or noisy peaks

**Likelihood:** Medium

Near the quantitation limit, baseline noise and drift make the start and end points of a peak vary from injection to injection, so the area scatters even when the injected amount is constant. Tailing peaks and shoulders on a drifting baseline are affected in the same way.

**How to confirm**

- Overlay the replicates and compare where the baseline and peak limits are placed in each.
- Check the signal-to-noise ratio of the peak; low values mean integration scatter is expected.

**How to fix**

- Apply the integration parameters of the method consistently to every injection, and reduce baseline noise at its source.

> **GMP note:** Use the same integration rules for every injection in the run; integrating selected replicates manually to improve the %RSD is not acceptable.

### 6. Unstable, evaporating or inhomogeneous solution

**Likelihood:** Medium

If the analyte degrades, precipitates or adsorbs, or the diluent evaporates while the replicates are run, the areas trend up or down. A solution that was not mixed after dilution, or that contains undissolved material, gives random variation instead.

**How to confirm**

- Look for a trend in the areas, and inspect the solution for particles or haze.
- Compare injections from a freshly prepared and thoroughly mixed solution.

**How to fix**

- Mix solutions thoroughly after each dilution, cap vials properly and use solutions within their validated stability period.

### 7. Unstable flow rate or temperature

**Likelihood:** Low

With concentration-sensitive detectors such as UV, peak area is inversely proportional to the flow rate, so flow variations caused by air in the pump, a sticking check valve or a leak change the areas, usually together with the retention times. Large temperature changes also affect retention and detector response.

**How to confirm**

- Check the retention time variability and the pressure ripple of the same runs.

**How to fix**

- Purge the pump, service sticking check valves, repair leaks and use the column oven at the method temperature.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md), [Clean or replace check valves](../procedures/check-valve-service.md)

## Notes for regulated laboratories

- When the %RSD of replicate standard injections fails system suitability, do not report sample results from the run; investigate and document the cause, and repeat the run only as the SOP allows.
- Do not exclude individual replicate injections to bring the %RSD within limits unless a documented, assignable cause, such as an injection error recorded by the instrument, justifies it.
- The maximum permitted %RSD depends on the method and the number of replicate injections; see the calculators for the USP &lt;621&gt; and Ph. Eur. 2.2.46 equation.

## Related symptoms

- [SST failure: replicate-injection %RSD](sst-rsd-failure.md)
- [Peak areas or heights lower than expected](low-response.md)
- [Carryover](carryover.md)
- [Retention times scattering from run to run](retention-time-variable.md)
- [Response drifting through a sequence (bracketing standards fail)](response-drift-in-sequence.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- European Pharmacopoeia. 2.2.46 Chromatographic separation techniques. EDQM, Council of Europe. Harmonized version implemented 1 January 2023 (Ph. Eur. 11.0); S/N noise window revised in Supplement 11.3.
- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
