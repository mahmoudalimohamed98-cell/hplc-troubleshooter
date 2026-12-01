# Systematic troubleshooting approach

> A structured way to find the root cause of an HPLC problem quickly and without creating new problems. It replaces trial-and-error part swapping with a sequence of precise observations, simple tests and single changes, and it leaves a record that supports a laboratory investigation.

## When to use

- Any time a chromatogram, pressure trace or detector signal differs from what the method normally gives.
- Before replacing parts, changing the column or calling a service engineer.
- When a system suitability test fails and the cause is not obvious.

## Safety

- Treat the system as pressurized until the pump is stopped and the pressure reads zero; open fittings slowly and point them away from your face.
- Handle solvents and buffers with the gloves and eye protection required by their safety data sheets, and clean up spills promptly.

## Materials

- Reference (last good) chromatogram for the same method, column and instrument
- Instrument, column and maintenance logbooks
- Method document and system suitability records
- Known-good spare parts where available (column, guard cartridge, check valve, lamp)

## Steps

1. Describe the problem in observable terms - which peaks or signal, which parameter (pressure, retention, area, shape, baseline), by how much, and since when.
2. Overlay the current chromatogram with a reference chromatogram from the same method, column and instrument, and note every difference, including pressure, baseline and the retention time of the unretained peak.
3. Find out what changed since the last good run (mobile phase batch, column, lamp, seals, fittings, method version, analyst, sample lot or room conditions) by checking the logbooks, preparation records and audit trail.
4. Decide whether the problem affects all peaks, which usually points to a physical or instrument cause, or only some peaks, which usually points to a chemical cause, and whether it appeared suddenly or developed gradually.
5. Do the quick, low-cost checks first - solvent levels, correct bottles and lines, method parameters, visible leaks, the pressure trace, lamp status and the purge-valve position.
6. Form one hypothesis at a time and choose a test whose result will clearly confirm or rule it out.
7. Change only one thing at a time (rule of one), then re-test and compare with the reference before making the next change.
8. Divide the system into modules (solvent delivery, autosampler, column, detector, data system) and isolate the faulty module, for example by replacing the column with a union or by injecting a known-good standard.
9. Substitute known-good parts such as a reference column, guard cartridge, check valve or lamp to confirm a suspected fault instead of repairing by guesswork.
10. When the cause is found, put back any parts that were exchanged but made no difference, unless they were due for replacement anyway.
11. Confirm the repair with a system suitability test or a reference injection before returning the system to routine use.
12. Record the symptom, the tests performed, their results, the root cause and the corrective action in the instrument logbook, and in the investigation report if one is required.

## Typical acceptance

- Typically, the system again meets the method's system suitability criteria and the chromatogram matches the reference chromatogram.
- Typically, the root cause is identified and documented, or the problem is escalated with a clear record of what was checked and ruled out.

## Notes

- Call a service engineer when the fault lies inside a module (pump drive, valve motors, detector optics or electronics), when an error message or safety interlock persists, or when the repair would require recalibration or requalification.
- In a GMP laboratory, follow the site procedure for system suitability failures and out-of-specification results; never re-inject or re-integrate only to obtain a passing result.
- A reference column and a set of tested spare parts turn guesswork into quick substitution tests; keep them labeled and logged.

<sub>Typical values only - your SOP, the method and the manufacturer's specification take precedence.</sub>

## Related symptoms

- [System pressure higher than normal](../symptoms/high-pressure.md)
- [Sudden shift in retention times (all peaks)](../symptoms/retention-time-shift.md)
- [Peak tailing](../symptoms/peak-tailing.md)
- [Irregular (random) baseline noise](../symptoms/baseline-noise-irregular.md)
- [SST failure: replicate-injection %RSD](../symptoms/sst-rsd-failure.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- U.S. FDA. Guidance for Industry: Investigating Out-of-Specification (OOS) Test Results for Pharmaceutical Production. Revision 1, May 2022. <https://www.fda.gov/media/158416/download>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
