# Test autosampler precision and carryover

> Check that the autosampler injects reproducible volumes and that a high-concentration injection does not leave analyte behind for the next injection. Poor precision and carryover are common causes of failed replicate-injection %RSD and of false positive results in blanks and low-level samples.

## When to use

- As part of instrument qualification and periodic performance checks.
- When replicate-injection %RSD fails, or analyte peaks appear in blanks injected after standards or samples.
- After autosampler maintenance (rotor seal, needle, needle seat, syringe or loop replacement).

## Safety

- Handle potent or hazardous standards with the protective equipment their safety data sheets require, and dispose of waste accordingly.

## Materials

- Standard solution at the relevant concentration, and the highest standard or sample concentration used in the method
- Blank (sample diluent, unless the method defines another blank)
- Vials and septa of the type specified in the method
- Wash solvent suitable for the analyte's solubility

## Steps

1. Check the autosampler set-up - enough liquid in each vial above the needle depth, the specified vials and septa, no air in the syringe or metering device, a filled wash reservoir and the correct sample temperature.
2. Equilibrate the system until the pressure and baseline are stable; make conditioning injections only if the method or SOP defines them in advance.
3. Inject the standard the number of times required (commonly five or six), from the same vial or from separate vials as the procedure specifies, using the same method throughout.
4. Process all injections with the same processing method and calculate the mean area, the standard deviation and %RSD = standard deviation / mean × 100; calculate the retention-time %RSD as well.
5. For carryover, inject the highest-concentration standard or sample, followed immediately by one or more blanks with the same injection volume and wash settings.
6. Calculate carryover (%) as the analyte area in the first blank divided by the area in the preceding high-concentration injection, × 100, and compare with the requirement of the method or SOP.
7. To tell injector carryover from column carryover, run a blank gradient or run without an injection after the high standard; a peak that also appears without an injection comes from the column or system, not the injector.
8. If precision fails, look for air in the syringe or sample line, a leaking rotor seal or needle seat, a partly blocked needle, a draw speed too fast for viscous samples, cored septa or evaporation, and correct one cause at a time before repeating the test.
9. If carryover fails, improve the needle wash (a solvent that dissolves the analyte well, a larger wash volume, washing inside and outside the needle), then inspect or replace the needle seat and rotor seal, and repeat the test.
10. Record the results, the solutions used and any corrective actions in the instrument logbook.

## Typical acceptance

- Typically, the area %RSD meets the method's system suitability requirement or, for an instrument check, the limit in the qualification procedure (often ≤1.0% for a stable, well-retained standard).
- Typically, carryover is below the limit of the method or SOP, which is often set relative to the reporting threshold or quantitation limit; instrument qualification limits are often about 0.1% or lower.

## Notes

- Partial-loop injections on fixed-loop injectors are less precise than full-loop injections; follow the injector manual for the recommended fill range.
- Evaporation through pierced septa raises areas over long sequences; compare the first and last injections of a standard.
- Adsorptive analytes, such as some bases and peptides, need wash solvents with a matching pH or organic content; plain water or methanol may not remove them.

<sub>Typical values only - your SOP, the method and the manufacturer's specification take precedence.</sub>

## Related symptoms

- [Poor injection precision (high area %RSD)](../symptoms/poor-area-precision.md)
- [Carryover](../symptoms/carryover.md)
- [SST failure: replicate-injection %RSD](../symptoms/sst-rsd-failure.md)
- [Ghost or unexpected peaks](../symptoms/ghost-peaks.md)
- [Response drifting through a sequence (bracketing standards fail)](../symptoms/response-drift-in-sequence.md)
- [Peak areas higher than expected](../symptoms/high-response.md)

## References

- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- United States Pharmacopeia. General Chapter &lt;1058&gt; Analytical Instrument Qualification. USP–NF.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
