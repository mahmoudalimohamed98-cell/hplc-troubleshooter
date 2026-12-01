# Peak areas higher than expected

**Category:** [Response, precision & calibration](../README.md#response)

<img src="../sketches/large-peaks.svg" alt="Schematic: Peak areas higher than expected" width="360">

> Peaks are larger than usual for their concentration, or sample results are higher than expected, such as an assay result above its usual level (sometimes above 100% of label claim or the upper specification limit) or impurities above their usual levels. A high result can be a genuine out-of-specification result, so rule out laboratory causes systematically and document each check.

**Also called:** high response, large peaks, high recovery, assay above 100%, peak area too high, high assay result, results too high

## First checks

1. Decide whether the standards are low or the samples are high by comparing each with previous runs.
2. Check vial caps, septa and fill levels for signs of evaporation, especially for solutions that stayed in the autosampler for a long time.
3. Review the preparation records and calculations for weighing, dilution and potency errors.
4. Check peak shape and, with a diode-array detector, peak purity for signs of a co-eluting compound.
5. Check the integration baselines and drop lines of the high peaks.

## Quick triage

**Compared with previous runs, which responses are unusual?**

- *Sample responses are high and the standards are normal* → Diluent evaporating from vials, concentrating the solution; Weighing, dilution or calculation error in the sample preparation; Co-eluting impurity, excipient or matrix peak; Integration including too much area
- *Standard responses are low, which makes the sample results high* → Standard solution weaker than intended
- *Both standards and samples are higher than usual* → Flow rate lower than specified; More volume injected than set; Detector settings changed (wavelength, bandwidth or reference wavelength); Diluent evaporating from vials, concentrating the solution

**How does the response behave over repeated injections?**

- *Areas increase the longer the vial stays in the autosampler* → Diluent evaporating from vials, concentrating the solution
- *Only an injection that follows a concentrated solution is affected* → Carryover from a previous concentrated injection
- *The high value is stable from injection to injection* → Weighing, dilution or calculation error in the sample preparation; Co-eluting impurity, excipient or matrix peak; Integration including too much area; Standard solution weaker than intended

## Likely causes

### 1. Diluent evaporating from vials, concentrating the solution

**Likelihood:** High

Volatile diluents such as methanol or acetonitrile evaporate through pierced or pre-slit septa, loose caps or uncapped vials, faster in a warm autosampler and during long sequences. The solution becomes more concentrated and later injections give higher areas. If samples stay in the tray longer, or are injected more often, than the standards, the results are biased high.

**How to confirm**

- Compare the areas of repeated injections from the same vial over time.
- Check the cap and septum type, how many times each vial was pierced, and the autosampler temperature.

**How to fix**

- Use intact caps and the septum type specified, limit the number of injections per vial, and use the autosampler cooling the method requires.
- Prepare fresh solutions and use them within the validated solution-stability period.

**Prevention**

- Include evaporation from the vial in the solution-stability study during validation, and define the maximum time a solution may stay in the autosampler.

### 2. Weighing, dilution or calculation error in the sample preparation

**Likelihood:** Medium

Too little diluent, a skipped dilution step, the wrong pipette or volumetric flask, a weight transcribed wrongly, or the wrong average unit weight in the calculation raises the calculated result.

**How to confirm**

- Verify the balance printouts, glassware used and every step of the calculation against the method.
- Check that the correct average weight, dilution factors and units were used.

**How to fix**

- Correct a calculation error, or prepare the sample again once the laboratory investigation allows a re-preparation.

> **GMP note:** A confirmed preparation or calculation error is an assignable cause; document it in the laboratory investigation before invalidating the original result.

### 3. Standard solution weaker than intended

**Likelihood:** Medium

If the standard solution is too dilute, because of a weighing or dilution error, a degraded or expired reference standard, or a missing potency, water-content or salt-form correction, its response is low and every sample result calculated against it is too high by the same factor.

**How to confirm**

- Compare the standard response per unit concentration with previous runs.
- Prepare a second, independent standard solution and compare the two responses.
- Check the reference standard certificate for potency, expiry, storage and drying requirements.

**How to fix**

- Prepare a fresh standard from a valid reference standard lot, applying the correct potency factors.

### 4. Co-eluting impurity, excipient or matrix peak

**Likelihood:** Medium

Another compound eluting at the same time adds its area to the analyte peak. Typical sources are excipients, degradation products, diluent impurities and late eluters from a previous injection. Signs include a changed peak width or shape, a shoulder, a small shift in retention time or a failed peak-purity check.

**How to confirm**

- Inject the diluent blank and, for products, a placebo prepared in the same way as the sample.
- Compare the peak width and shape of the sample peak with those of the standard, and check peak purity with a diode-array detector.

**How to fix**

- Identify and remove the source of the interfering compound, for example contaminated diluent or a late eluter.

> **GMP note:** A specificity problem found in a validated method needs evaluation under change control and may affect results that were already reported.

### 5. Integration including too much area

**Likelihood:** Medium

A baseline drawn below the true baseline, a drop line that includes part of a neighboring peak or tail, or fused peaks not separated as the method specifies increase the integrated area.

**How to confirm**

- Inspect the baselines and drop lines and compare them with the integration rules of the method or SOP.

**How to fix**

- Apply the integration events of the method consistently to standards and samples.

> **GMP note:** Integration changes must be scientifically justified, applied consistently and documented; manual integration needs review and must be visible in the audit trail.

### 6. Flow rate lower than specified

**Likelihood:** Medium

With a concentration-sensitive detector such as UV, the peak area is inversely proportional to the flow rate, because the analyte spends more time in the flow cell. A lower flow - from a wrong method setting, a leak or a pump fault - changes the areas of standards and samples alike, together with a shift in retention times.

**How to confirm**

- Check whether retention times and the void time are later than usual and the pressure lower than usual.
- Confirm the flow rate in the instrument method and measure the delivered flow.

**How to fix**

- Correct the method setting, or repair the leak or pump fault, and verify the delivered flow before repeating the run.

**Procedures:** [Verify pump flow-rate accuracy](../procedures/flow-rate-verification.md)

### 7. More volume injected than set

**Likelihood:** Low

A wrong injection volume in the method or sequence, an old method version, a larger loop installed for full-loop injections, or a metering fault increases the volume injected. If standards and samples are affected equally the calculated result may still be correct, but if only some injections are affected the results are biased.

**How to confirm**

- Check the injection volume stored with the raw data and the audit trail for changes.
- Check the loop volume installed if the autosampler uses full-loop injection.

**How to fix**

- Correct the method or install the specified loop, then repeat the run.

### 8. Detector settings changed (wavelength, bandwidth or reference wavelength)

**Likelihood:** Low

A different detection wavelength, a wider bandwidth, or a reference wavelength that was switched off or moved changes the signal of every peak. A copied or edited instrument method is the usual source.

**How to confirm**

- Compare the detector settings stored with the raw data with the method and with the last good run, and review the audit trail for method edits.

**How to fix**

- Restore the specified detector settings through a controlled method version and repeat the analysis.

### 9. Carryover from a previous concentrated injection

**Likelihood:** Low

Analyte retained in the needle, needle seat, injection valve or column after a concentrated injection is added to the next injection. Low-concentration samples and impurity results are affected most, and the effect is largest for sticky or poorly soluble analytes and when the needle wash is weak.

**How to confirm**

- Inject a blank directly after the most concentrated standard and look for the analyte peak.

**How to fix**

- Improve the needle wash, replace worn injector parts and order the sequence so that low-level solutions do not follow concentrated ones.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

## Notes for regulated laboratories

- An unexpectedly high result may be a genuine out-of-specification result; notify the supervisor and follow the laboratory investigation procedure, and do not re-prepare or re-inject until the investigation plan allows it.
- Trend assay results even when they are within specification; a result above its usual range can reveal evaporation, standard or integration problems early.

## Related symptoms

- [Peak areas or heights lower than expected](low-response.md)
- [Carryover](carryover.md)
- [Poor injection precision (high area %RSD)](poor-area-precision.md)
- [Ghost or unexpected peaks](ghost-peaks.md)
- [Response drifting through a sequence (bracketing standards fail)](response-drift-in-sequence.md)

## References

- U.S. FDA. Guidance for Industry: Investigating Out-of-Specification (OOS) Test Results for Pharmaceutical Production. Revision 1, May 2022. <https://www.fda.gov/media/158416/download>
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
