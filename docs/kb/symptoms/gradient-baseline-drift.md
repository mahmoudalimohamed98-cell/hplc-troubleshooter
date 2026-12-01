# Baseline rise, drift or humps during gradient runs

**Category:** [Baseline & detector](../README.md#baseline)

<img src="../sketches/gradient-drift.svg" alt="Schematic: Baseline rise, drift or humps during gradient runs" width="360">

> In gradient runs the baseline rises, falls or shows broad humps as the mobile-phase composition changes. Some drift is expected when solvents A and B absorb differently, but excessive drift or humps can hide impurities and make late peaks hard to integrate.

**Also called:** gradient drift, rising gradient baseline, baseline hump, gradient hump, sloping baseline, blank gradient profile

## First checks

1. Run a blank gradient and compare it with a blank from the last good run; this shows what comes from the system and mobile phase rather than from the sample.
2. Check the absorbance of solvents A and B at the detection wavelength, including additives such as TFA, formic acid, acetate or buffer salts.
3. Hold the column at the starting composition for longer before a blank gradient; humps that grow with the hold time come from contaminants accumulating on the column.
4. Confirm that both mobile phases were freshly prepared from HPLC-grade solvents, water and additives at the specified concentrations.

## Quick triage

**What does the blank gradient show?**

- *A smooth rise or fall that follows the gradient profile* → Solvents A and B absorb differently at the detection wavelength; DAD reference wavelength affected by the gradient; Refractive-index changes in the flow cell during the gradient
- *Broad humps or peaks that grow with a longer hold at the starting composition* → Impurities in the mobile phase concentrated on the column at low %B
- *Humps that depend on which samples were injected before* → Material from earlier samples eluting during the gradient
- *Steps, waves or an uneven slope* → Inaccurate or unstable solvent proportioning; Incomplete mixing of A and B

**Does the drift stay the same when the column is replaced by a union?**

- *Yes, the same drift appears without the column* → Solvents A and B absorb differently at the detection wavelength; Refractive-index changes in the flow cell during the gradient; Inaccurate or unstable solvent proportioning; DAD reference wavelength affected by the gradient
- *No, the drift or humps disappear without the column* → Impurities in the mobile phase concentrated on the column at low %B; Material from earlier samples eluting during the gradient

## Likely causes

### 1. Solvents A and B absorb differently at the detection wavelength

**Likelihood:** High

As the proportion of B changes, the background absorbance changes with it. Methanol, TFA, formic acid, acetate and many other buffers absorb strongly at low UV wavelengths, and the absorbance of an additive such as TFA also depends on the organic content, so equal concentrations in A and B do not guarantee a flat baseline at 210–220 nm.

**How to confirm**

- Run a blank gradient with the column replaced by a union; a smooth drift that follows the gradient profile points to the solvents.
- Compare the detection wavelength with the UV cutoff of each solvent and additive used.

**How to fix**

- Prepare A and B exactly as written with fresh, high-purity reagents; errors in additive concentration are a common cause of new drift.
- If the drift is inherent to the method and similar to what was seen during validation, handle it with the integration approach defined in the method rather than changing the chemistry.

**Prevention**

- During method development, choose a higher wavelength where possible, prefer acetonitrile at low UV, or balance the absorbance of A and B, for example with a slightly lower TFA concentration in B.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

> **GMP note:** Changing additive concentrations, solvents or the detection wavelength of a validated method is a method change and needs change control.

### 2. Impurities in the mobile phase concentrated on the column at low %B

**Likelihood:** High

While the column equilibrates at the starting composition, trace impurities in solvent A, most often from the water, buffer salts or additives, are retained and concentrated at the head of the column. When %B rises they elute as humps or ghost peaks whose size grows with the equilibration time.

**How to confirm**

- Vary the hold time at the starting composition before a blank gradient; humps that grow in proportion point to contaminants in solvent A or in the flow path before the column.
- Repeat with freshly purified water and new lots of salts and additives.

**How to fix**

- Prepare solvent A from freshly purified HPLC-grade water and high-purity salts and additives, and clean or replace the reservoir and inlet filter.

**Prevention**

- Do not store purified water for long periods, and maintain the water purification system on schedule.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 3. Material from earlier samples eluting during the gradient

**Likelihood:** Medium

Strongly retained sample components that the gradient does not fully remove elute in later runs as broad humps or drifting regions. Unlike mobile-phase contamination, they depend on which samples were injected before, not on the equilibration time.

**How to confirm**

- Compare a blank injected after a series of samples with a blank injected after a strong-solvent column wash.

**How to fix**

- Extend the final high-organic wash of the gradient where the method allows it, or wash the column between sequences.
- Clean or replace a heavily contaminated column.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 4. Inaccurate or unstable solvent proportioning

**Likelihood:** Medium

A sticking proportioning valve, a faulty check valve on one channel or air in one solvent line makes the delivered composition differ from the programmed gradient. The baseline shows steps, waves or an uneven slope, and retention times shift at the same time.

**How to confirm**

- Run a step-gradient test with a UV-absorbing tracer in B and compare the measured steps with the set compositions.
- Purge each channel and repeat; an improvement points to air in a solvent line.

**How to fix**

- Purge all channels and service the check valves.
- Clean or replace the proportioning valve following the manufacturer's procedure.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md), [Clean or replace check valves](../procedures/check-valve-service.md), [Measure gradient dwell volume](../procedures/dwell-volume-measurement.md)

### 5. DAD reference wavelength affected by the gradient

**Likelihood:** Medium

With a reference wavelength, the detector subtracts the signal measured in the reference band. If the mobile phase absorbs in that band, or refractive-index changes affect the two wavelengths differently, the subtraction adds a drift that can even push the baseline below zero.

**How to confirm**

- Compare the reference wavelength and bandwidth with the method, using the audit trail if needed.

**How to fix**

- Use exactly the reference setting the method was validated with.

### 6. Refractive-index changes in the flow cell during the gradient

**Likelihood:** Low

Mixing water with acetonitrile or methanol changes the refractive index of the liquid. In a UV flow cell this changes how light passes through the cell and can give a smooth drift or small steps even when neither solvent absorbs. Some flow-cell designs are much less sensitive to this effect than others.

**How to confirm**

- Check whether the disturbance also appears at a longer wavelength where neither solvent absorbs; if it does, refractive-index effects are likely.

**How to fix**

- Keep the column and detector at stable temperatures and insulate the tubing to the detector.
- A flow cell designed for gradient work reduces the effect, but it is a hardware change to assess under change control.

### 7. Incomplete mixing of A and B

**Likelihood:** Low

With UV-absorbing additives, small packets of unmixed solvent reach the detector and produce a periodic ripple on top of the gradient drift. It is most visible with small mixers and steep gradients, and its period matches the pump stroke or the proportioning cycle.

**How to confirm**

- Check whether the ripple period matches the pump stroke or the proportioning cycle.

**How to fix**

- A larger mixer reduces the ripple but increases the dwell volume; assess the effect on the method before using it.

## Notes for regulated laboratories

- Blank subtraction, baseline correction or changes to integration events used to handle gradient drift must be part of the validated method, or be scientifically justified, documented and applied equally to standards and samples.
- Inject a blank gradient in each sequence so that system-related humps can be told apart from sample impurities, and disregard blank peaks only in the way the procedure allows.

## Related symptoms

- [Baseline drift in isocratic runs](baseline-drift.md)
- [Ghost or unexpected peaks](ghost-peaks.md)
- [Late-eluting peaks from previous injections](late-eluting-peaks.md)
- [Negative peaks or baseline dips](negative-peaks.md)
- [Gradient method behaves differently on another instrument](method-transfer-retention-change.md)

## References

- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
