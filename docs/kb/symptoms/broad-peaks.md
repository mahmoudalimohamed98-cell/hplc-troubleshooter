# Broad peaks or low efficiency

**Category:** [Peak shape](../README.md#peak-shape)

<img src="../sketches/broad.svg" alt="Schematic: Broad peaks or low efficiency" width="360">

> Peaks are wider than usual and the plate count is lower, so neighboring peaks overlap, peak heights fall and sensitivity suffers. Whether all peaks or only some are broad, and whether early or late peaks suffer most, points to the cause.

**Also called:** wide peaks, fat peaks, low plate count, low efficiency, loss of efficiency, band broadening

## First checks

1. Compare the plate count and peak widths with the column log or the last good run under the same conditions.
2. Check whether all peaks are broad or only some, and whether early or late peaks are worst.
3. Confirm that flow rate, column temperature, column dimensions, injection volume and detector settings match the method.
4. Ask what changed recently, such as tubing, fittings, column, flow cell or injection volume.

## Quick triage

**Which peaks are broad?**

- *Mainly early, narrow peaks* → Extra-column volume from tubing, fittings or flow cell; Sample solvent stronger than the mobile phase; Injection volume too large for the column; Detector response time too slow or data rate too low
- *All peaks, early and late* → Column has lost efficiency through use; Flow rate far from the column's optimum, or not what was set; Column temperature lower than specified
- *One unusually broad peak, sometimes at a different time in each run* → Late-eluting compound from an earlier injection

**Did the broadening appear suddenly or gradually?**

- *Suddenly, after a change of tubing, fittings, column, detector settings or injection volume* → Extra-column volume from tubing, fittings or flow cell; Detector response time too slow or data rate too low; Injection volume too large for the column; Sample solvent stronger than the mobile phase
- *Gradually, over weeks or many injections* → Column has lost efficiency through use
- *It varies from run to run* → Late-eluting compound from an earlier injection; Column temperature lower than specified

## Likely causes

### 1. Extra-column volume from tubing, fittings or flow cell

**Likelihood:** High

Every microliter between the injector and the detector outside the column adds to peak width. A gap in a badly made fitting, replacement tubing that is longer or wider than before, or a larger flow cell broadens early, narrow peaks most. Short, narrow and sub-2 µm columns are far more sensitive than 4.6 mm columns.

**How to confirm**

- Inspect every fitting between injector, column and detector, especially any changed recently.
- Compare the plate count of early and late peaks; a much larger loss for early peaks points to extra-column volume.
- Check that tubing length and internal diameter, and the flow cell, match the configuration used during validation.

**How to fix**

- Re-make fittings so the tubing bottoms out in each port, using the correct ferrule for each port type.
- Use the shortest practical tubing with an internal diameter suited to the column, and the flow cell specified for the method.

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md)

### 2. Column has lost efficiency through use

**Likelihood:** High

With use the packed bed settles, contaminants build up and the bonded phase wears away, especially outside the recommended pH and temperature range. All peaks broaden, often with increasing tailing and a change in backpressure, and the loss develops gradually over many injections.

**How to confirm**

- Review the plate-count and pressure trend in the column log.
- Run the system suitability solution on a new column of the same type; if efficiency recovers, the old column has degraded.

**How to fix**

- Clean the column following the manufacturer's procedure, and replace it if efficiency does not recover.

**Prevention**

- Use a guard column, filter samples and keep within the column's pH, temperature and pressure limits.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

### 3. Flow rate far from the column's optimum, or not what was set

**Likelihood:** Medium

Column efficiency depends on flow rate. Very high flow rates broaden peaks because analytes cannot move in and out of the particles fast enough, and very low flow rates broaden them by diffusion along the column. A wrong setpoint, a leak or a worn pump can make the real flow rate differ from the method.

**How to confirm**

- Confirm the flow rate in the method and in the instrument settings.
- Measure the actual flow rate and look for leaks; a real flow error also shifts all retention times in proportion.

**How to fix**

- Set the flow rate specified in the method, and repair any leak or pump fault before re-running.

**Procedures:** [Verify pump flow-rate accuracy](../procedures/flow-rate-verification.md)

### 4. Injection volume too large for the column

**Likelihood:** Medium

A large injection volume starts the band wide, especially when the diluent is close in strength to the mobile phase so the analyte is not focused at the column inlet. Early peaks become broad and flat-topped, and small columns are most affected.

**How to confirm**

- Compare the injection volume with the method, then inject half the volume and compare peak widths.

**How to fix**

- Use the injection volume in the method; if a reduction is needed, keep it within the allowed adjustments and confirm system suitability.

### 5. Sample solvent stronger than the mobile phase

**Likelihood:** Medium

A strong diluent prevents the analyte from focusing in a narrow band at the column inlet, so early peaks broaden or distort. Later peaks, which are retained more strongly, are much less affected.

**How to confirm**

- Compare the diluent with the mobile phase at the start of the run, and inject the sample diluted in mobile phase.

**How to fix**

- Prepare samples in the diluent specified in the method; where the method allows, use the mobile phase or a weaker solvent.

### 6. Detector response time too slow or data rate too low

**Likelihood:** Medium

A long detector time constant or response time, or a low data acquisition rate, smears narrow peaks and lowers the measured plate count. Fast, early and UHPLC peaks suffer most; the change usually follows a new method, a copied instrument method or a firmware or software update.

**How to confirm**

- Compare response time and data rate with the method, and count the data points across the narrowest peak (aim for at least 20).

**How to fix**

- Set the response time and data rate specified in the method; if none are specified, choose settings that give enough points across the narrowest peak.

### 7. Late-eluting compound from an earlier injection

**Likelihood:** Medium

A strongly retained compound from a previous injection can elute during a later run as a single very broad peak or hump, at a position that changes with the run sequence. It is not a broadened analyte peak and can interfere with integration.

**How to confirm**

- Inject a blank with a run time two to three times longer than usual and look for broad peaks eluting late.
- Check whether the broad peak appears only in runs that follow a sample injection.

**How to fix**

- Add or lengthen a strong-solvent wash at the end of each run, or extend the run time, as the method and SOP allow.

### 8. Column temperature lower than specified

**Likelihood:** Low

At lower temperatures the mobile phase is more viscous and analytes diffuse more slowly, so peaks broaden, retention times increase and backpressure rises. Causes include a column compartment that is switched off or faulty, an open door, or a column mounted outside the compartment.

**How to confirm**

- Check the column temperature setpoint and actual value, and whether retention times and pressure are higher than usual.

**How to fix**

- Set the column temperature specified in the method and keep the column inside the compartment; have a faulty heater serviced.

## Notes for regulated laboratories

- A falling plate count can fail system suitability before the change is obvious to the eye; trend plate count in the column log so degradation is seen in advance.
- Detector response time and data rate are method conditions; keep them consistent with the validated settings and document any change.

## Related symptoms

- [Peak tailing](peak-tailing.md)
- [Peak fronting](peak-fronting.md)
- [Split, doubled or shouldered peaks](split-peaks.md)
- [Loss of resolution](loss-of-resolution.md)
- [Late-eluting peaks from previous injections](late-eluting-peaks.md)
- [Peak areas or heights lower than expected](low-response.md)
- [SST failure: plate count](sst-plate-count-failure.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- Neue U.D. HPLC Columns: Theory, Technology, and Practice. Wiley-VCH, 1997.
- Meyer V.R. Practical High-Performance Liquid Chromatography, 5th ed. Wiley, 2010.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
