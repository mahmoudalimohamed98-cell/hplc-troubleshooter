# Laboratory investigation checklist for SST failures and OOS results

> A checklist for the first, laboratory phase of an investigation when system suitability fails or a result is out of specification (OOS). It helps the analyst and supervisor find an assignable laboratory error, or show that none exists, without discarding evidence or testing into compliance. The site SOP always takes precedence.

## When to use

- A system suitability criterion fails during a GMP analysis.
- A reportable result is out of specification or out of trend.
- An unexpected observation (pressure alarm, aborted injection, unusual peak) occurs during a GMP run.

## Safety

- Keep retained solutions labeled, closed and stored safely; some contain potent or hazardous substances.

## Materials

- Investigation form or checklist from the site SOP
- Raw data - chromatograms, sequence and injection log, processing methods and audit trail
- Standard, sample, reagent and mobile phase preparation records
- Instrument and column logbooks, calibration and qualification status
- Retained solutions, vials and sample containers

## Steps

1. Inform the supervisor immediately and record the event as the site SOP requires; do not discard any solutions, vials, containers or data.
2. Keep all standard, sample and mobile phase solutions and the original sample containers under suitable conditions until the investigation is closed, because they may be needed for hypothesis testing.
3. Do not re-inject, re-integrate, re-prepare or re-test outside a documented and approved investigation plan.
4. Check all calculations and transcriptions, including weights, dilution factors, standard potency, units and any spreadsheet or data-system custom calculations.
5. Review the chromatograms - peak identification, integration events and baselines consistent with the method and the standards, any manual integration and its justification - and review the audit trail for the run.
6. Review system suitability, bracketing standards and the trend through the sequence for signs of drift or a single abnormal injection.
7. Check the instrument records - logbook, qualification and calibration status, recent maintenance, and any errors or alarms during the run.
8. Check the column identity (type, dimensions, serial number) and usage history, and the mobile phase preparation record (composition, pH, expiry).
9. Check the reference standards and reagents - identity, lot, assigned potency used in the calculation, storage, expiry, weights, dilutions and the class of volumetric glassware.
10. Check the sample preparation - sample identity and labels, weights, extraction or sonication time, dilutions, filtration and filter type, and that solutions were analyzed within their validated stability time.
11. Discuss the analysis with the analyst to find any deviation, interruption or unusual observation that was not recorded.
12. Where the SOP allows, perform only predefined and approved hypothesis tests (for example re-injection of the same solutions to test an instrument hypothesis) and document each test and its result.
13. If a clear, documented laboratory error is found, invalidate the original result as the SOP describes, record the root cause and the corrective and preventive actions, and repeat the analysis as defined.
14. If no assignable laboratory cause is found, escalate to a full-scale investigation with QA as the SOP requires; never average an OOS result with passing results to hide it.
15. Document the investigation completely and at the time each step is done, and submit it for QA review and approval.

## Typical acceptance

- Typically, the record shows what was checked, by whom, when and with what result, so that a reviewer can reconstruct the investigation.
- Typically, the investigation either identifies an assignable laboratory root cause with corrective and preventive actions, or documents that none was found and escalates.

## Notes

- When system suitability fails, the run is not valid and its sample results are not used; the cause of the failure still needs to be investigated and documented.
- An OOS result from a valid run must be investigated before any retest; retesting and resampling follow the site SOP and the FDA OOS guidance.
- Trial or test injections of samples to see whether they pass are not acceptable; all injections and data belong in the official record.
- Under the FDA OOS guidance, the analyst is responsible for reporting the problem and preserving the evidence, and the supervisor for an objective and timely assessment of the laboratory work.

<sub>Typical values only - your SOP, the method and the manufacturer's specification take precedence.</sub>

## Related symptoms

- [SST failure: tailing (symmetry) factor](../symptoms/sst-tailing-failure.md)
- [SST failure: plate count](../symptoms/sst-plate-count-failure.md)
- [SST failure: resolution](../symptoms/sst-resolution-failure.md)
- [SST failure: replicate-injection %RSD](../symptoms/sst-rsd-failure.md)
- [SST failure: signal-to-noise (sensitivity)](../symptoms/sst-sn-failure.md)
- [Peak areas higher than expected](../symptoms/high-response.md)
- [Peak areas or heights lower than expected](../symptoms/low-response.md)

## References

- U.S. FDA. Guidance for Industry: Investigating Out-of-Specification (OOS) Test Results for Pharmaceutical Production. Revision 1, May 2022. <https://www.fda.gov/media/158416/download>
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>
- MHRA. Guidance on GxP data integrity. Medicines and Healthcare products Regulatory Agency, March 2018. <https://www.gov.uk/government/publications/guidance-on-gxp-data-integrity>
- PIC/S PI 041-1. Good Practices for Data Management and Integrity in Regulated GMP/GDP Environments, July 2021.
- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
