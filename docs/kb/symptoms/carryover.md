# Carryover

**Category:** [Ghost peaks & carryover](../README.md#contamination)

<img src="../sketches/carryover.svg" alt="Schematic: Carryover" width="360">

> A peak at the analyte's retention time appears in a blank injected after a concentrated sample or standard, and usually gets smaller with each following blank. Carryover inflates low-level results, such as impurities, cleaning-verification samples and the low end of a calibration, and can cause false out-of-specification results.

**Also called:** sample carryover, carry-over, memory effect, analyte in blank, cross-contamination between injections, peak in blank after standard

## First checks

1. Inject the highest standard followed by two or three blanks, and express each blank peak as a percentage of the standard peak.
2. Check that the needle-wash solvent is present, fresh and able to dissolve the analyte, and that the wash is enabled in the method.
3. Inject a blank from a new vial before any standard to confirm that the blank itself is clean.
4. Note whether the carryover developed gradually, suggesting wear, or appeared suddenly after a method or wash-solvent change.

## Quick triage

**How does the blank peak change over successive blanks?**

- *It gets smaller with each blank* → Inadequate needle wash; Analyte adsorbing to the needle, seat, rotor seal, loop or tubing; Scratched rotor seal or stator in the injection valve; Worn or dirty needle, needle seat or sample loop
- *It stays about the same in every blank* → Contaminated blank, diluent or reused vial
- *It appears mainly after a long series of concentrated injections and reappears in gradient blanks* → Strongly retained analyte released from the column in later runs

**Does a stronger or better-matched needle-wash solvent reduce the carryover?**

- *Yes, the carryover falls with a stronger wash* → Inadequate needle wash; Analyte adsorbing to the needle, seat, rotor seal, loop or tubing
- *No, it stays about the same* → Scratched rotor seal or stator in the injection valve; Worn or dirty needle, needle seat or sample loop; Strongly retained analyte released from the column in later runs; Contaminated blank, diluent or reused vial

## Likely causes

### 1. Inadequate needle wash

**Likelihood:** High

Sample left on the outside or inside of the needle is carried into the next injection if the wash solvent cannot dissolve the analyte, the wash is too short, the wash reservoir is empty or the wash function is switched off. Poorly soluble or sticky analytes need a wash solvent at least as strong as the sample diluent.

**How to confirm**

- Check the wash reservoir level and the wash settings in the method (solvent, volume or time, inside and outside wash).
- Repeat the high-standard and blank sequence with a stronger or better-matched wash solvent and compare the carryover.

**How to fix**

- Refill or replace the wash solvent and enable the wash; increase the wash volume or time within what the method allows.
- Use a wash solvent that dissolves the analyte well, adjusting its organic content or pH as appropriate.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

> **GMP note:** If the needle wash is specified in the method, changing it is a method change; demonstrate acceptable carryover after the change and document it.

### 2. Analyte adsorbing to the needle, seat, rotor seal, loop or tubing

**Likelihood:** Medium

Some compounds, such as basic drugs, peptides and proteins, very hydrophobic molecules and metal-chelating compounds, bind to metal or polymer surfaces in the injection path and are released slowly over the following injections.

**How to confirm**

- Compare the carryover of the problem analyte with that of a less adsorptive compound in the same solution.
- Test wash solvents of different pH or strength to see which removes the residue best.

**How to fix**

- Use a wash solvent that disrupts the interaction, for example an acidified or higher-organic wash for basic or hydrophobic compounds, and a multi-solvent wash if the autosampler allows it.
- Replace parts made of a material the analyte binds to with alternatives recommended by the manufacturer, under change control for validated methods.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 3. Scratched rotor seal or stator in the injection valve

**Likelihood:** Medium

Scratches or grooves in the rotor seal trap sample and release it in later injections, and can also cause small internal leaks. Carryover from a worn valve usually grows gradually with the number of injections.

**How to confirm**

- Check the injection count against the service interval; carryover that persists after the wash has been optimized points to worn parts.

**How to fix**

- Replace the rotor seal, and the stator if it is scored, then repeat the carryover test.

**Prevention**

- Include rotor-seal replacement in the preventive maintenance schedule.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 4. Worn or dirty needle, needle seat or sample loop

**Likelihood:** Medium

A damaged needle tip, a worn or contaminated needle seat, or deposits in the sample loop hold sample between injections. Residues trapped in crevices are not removed by the normal wash or by the mobile phase flowing through these parts.

**How to confirm**

- Inspect the needle for bends or burrs, clean the seat, and repeat the carryover test.

**How to fix**

- Clean or replace the needle seat, needle or loop following the manufacturer's procedure.

**Procedures:** [Test autosampler precision and carryover](../procedures/injector-precision-and-carryover-test.md)

### 5. Contaminated blank, diluent or reused vial

**Likelihood:** Medium

A blank prepared in glassware that held standard, a diluent contaminated with analyte, or a reused vial can mimic carryover. In that case the peak does not decrease from one blank to the next.

**How to confirm**

- Inject a blank prepared in a new vial from a fresh bottle of diluent and compare it with the original blank.

**How to fix**

- Prepare blanks in clean, dedicated glassware, never reuse vials, and use fresh diluent.

### 6. Strongly retained analyte released from the column in later runs

**Likelihood:** Low

When the run does not fully elute a hydrophobic analyte, or a large load is injected, part of it stays on the column. In gradient methods the residue elutes in the next run at the usual retention time, so it looks like injector carryover.

**How to confirm**

- After the high standard, run a blank with an extended strong-solvent wash; if the following blank is clean, part of the analyte was being retained on the column.

**How to fix**

- Add or lengthen a strong-solvent wash at the end of the gradient, or flush the column between sample sets.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

> **GMP note:** Adding or lengthening a wash step changes the gradient program; make the change only within the allowed adjustments of USP &lt;621&gt; or through change control.

## Notes for regulated laboratories

- Set a carryover acceptance criterion that suits the purpose of the method, for example relative to the reporting threshold or quantitation limit for impurities and cleaning samples, and include a blank after the highest standard where carryover is a known risk.
- If carryover may have contributed to a reported result, such as an impurity or cleaning sample run after a high standard, evaluate it through the laboratory investigation procedure rather than by simply re-injecting.

## Related symptoms

- [Ghost or unexpected peaks](ghost-peaks.md)
- [Late-eluting peaks from previous injections](late-eluting-peaks.md)
- [Peak areas higher than expected](high-response.md)
- [Poor injection precision (high area %RSD)](poor-area-precision.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- U.S. FDA. Guidance for Industry: Investigating Out-of-Specification (OOS) Test Results for Pharmaceutical Production. Revision 1, May 2022. <https://www.fda.gov/media/158416/download>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
