# Response drifting through a sequence (bracketing standards fail)

**Category:** [Response, precision & calibration](../README.md#response)

<img src="../sketches/response-drift.svg" alt="Schematic: Response drifting through a sequence (bracketing standards fail)" width="360">

> The response of the same standard changes steadily from the beginning to the end of a sequence, so bracketing standards fail their agreement criterion or sample results depend on their position in the run. Drift is usually caused by evaporation, unstable solutions or a system that was not fully equilibrated when the sequence started.

**Also called:** response drift, bracketing standard failure, standard drift, area drift, check standard fails, drifting peak areas

## First checks

1. Plot the standard areas against injection time to see whether the drift is steady, levels off, or jumps at one point.
2. Check whether retention times drift at the same time; if they do, also work through the causes of retention-time drift.
3. Check the autosampler temperature, the vial caps and how long each solution stayed in the tray.
4. Compare the age of the solutions with the solution-stability period established during validation.
5. Check how long the lamp and the column were equilibrated before the first injection.

## Quick triage

**How do the areas change during the sequence?**

- *They increase steadily* → Diluent evaporating from vials during the sequence
- *They decrease steadily* → Analyte degrading, adsorbing or precipitating in solution
- *They change over the first few injections and then stabilize* → Detector, column temperature or column not equilibrated at the start; Active sites in the column or flow path being saturated during the first injections
- *They follow the laboratory temperature, for example day and night* → Laboratory temperature changes during the sequence

**Are the retention times drifting as well?**

- *Yes, retention times drift too* → Mobile phase composition changing during a long sequence; Detector, column temperature or column not equilibrated at the start; Laboratory temperature changes during the sequence
- *No, retention times are stable* → Diluent evaporating from vials during the sequence; Analyte degrading, adsorbing or precipitating in solution; Active sites in the column or flow path being saturated during the first injections

## Likely causes

### 1. Diluent evaporating from vials during the sequence

**Likelihood:** High

Volatile diluents evaporate through pierced or pre-slit septa and loose caps during long sequences, faster in a warm autosampler. The solutions become more concentrated and their areas rise steadily; vials that are injected many times are affected most, so bracketing standards injected from one vial can drift away from the initial standards.

**How to confirm**

- Compare the first and last injections from the same vial, and check the cap and septum type and the autosampler temperature.

**How to fix**

- Use the caps and septa specified, limit the number of injections per vial, and use separate vials for bracketing standards where the method allows.
- Use the autosampler cooling the method specifies.

**Prevention**

- Include evaporation from the vial in the solution-stability study during validation.

### 2. Analyte degrading, adsorbing or precipitating in solution

**Likelihood:** High

Light-, temperature- or pH-sensitive analytes degrade in the vial during long sequences, often with degradation peaks growing at the same time. Low-concentration solutions can lose analyte to the vial surface, and poorly soluble compounds can precipitate in a cooled autosampler.

**How to confirm**

- Look for degradation peaks that grow through the sequence.
- Inject a freshly prepared solution at the end of the sequence and compare it with the aged solution.

**How to fix**

- Protect solutions as the method requires (amber vials, cooled tray), shorten the sequence, and use solutions only within their validated stability period.

### 3. Detector, column temperature or column not equilibrated at the start

**Likelihood:** Medium

A detector lamp that was only just switched on, a column oven still approaching its setpoint, or a column not yet in equilibrium with the mobile phase gives baseline drift and changing peak responses during the first part of a sequence. The effect levels off once the system is stable.

**How to confirm**

- Check when the lamp was switched on and how long the column was equilibrated before the first injection.
- Look for baseline drift at the start of the sequence.

**How to fix**

- Allow the warm-up and equilibration time defined in the SOP before injecting the system suitability solution.

**Prevention**

- Start the lamp and the flow early, for example with the instrument's scheduling function, so the system is stable when the sequence starts.

### 4. Active sites in the column or flow path being saturated during the first injections

**Likelihood:** Medium

Some analytes, especially bases, metal-chelating compounds and peptides, adsorb to active sites on a new or freshly cleaned column, on frits or in tubing. The first injections lose part of the analyte, so areas increase over several injections until the sites are saturated.

**How to confirm**

- Check whether the areas rise over the first injections and then level off.
- Compare the pattern on a new column with that on a well-used column of the same type.

**How to fix**

- Perform the conditioning injections defined in the method or SOP before system suitability.

> **GMP note:** Conditioning injections must be predefined and documented; they must not be used to choose which injections count for system suitability.

### 5. Laboratory temperature changes during the sequence

**Likelihood:** Medium

Changes in room temperature over a long sequence, such as day and night or air conditioning switched off overnight, affect columns without thermostatting, autosamplers without temperature control, the detector baseline and even the volume of solutions.

**How to confirm**

- Compare the drift with the laboratory temperature record for the same period.

**How to fix**

- Use the column oven and autosampler temperature control specified in the method, and keep the instrument away from drafts.

**Prevention**

- Monitor and control the laboratory temperature, including nights and weekends.

### 6. Mobile phase composition changing during a long sequence

**Likelihood:** Low

Evaporation of the organic component or of volatile additives from the reservoirs changes retention and peak shape during long sequences. At low UV wavelengths, a change in the absorbance of the mobile phase also shifts the baseline and can change the integrated response.

**How to confirm**

- Check whether retention times drift together with the areas, and how old the mobile phase is.

**How to fix**

- Prepare enough fresh mobile phase for the whole sequence and keep the reservoirs capped.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

## Notes for regulated laboratories

- Acceptance criteria for bracketing standards are defined in the method or SOP; when they fail, sample results between the failing brackets are not reportable and the cause must be investigated.
- Solution-stability periods established during validation define how long standards and samples may be used; do not extend them without supporting data.

## Related symptoms

- [Poor injection precision (high area %RSD)](poor-area-precision.md)
- [Retention times drifting gradually](retention-time-drift.md)
- [Peak areas higher than expected](high-response.md)
- [Peak areas or heights lower than expected](low-response.md)
- [SST failure: replicate-injection %RSD](sst-rsd-failure.md)

## References

- ICH Q2(R2) Validation of Analytical Procedures. International Council for Harmonisation, Step 4, 1 November 2023 (FDA final guidance March 2024; EMA effective 14 June 2024). <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures>
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
