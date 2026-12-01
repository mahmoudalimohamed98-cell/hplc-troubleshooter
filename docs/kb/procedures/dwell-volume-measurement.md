# Measure gradient dwell volume

> Measure the dwell (gradient delay) volume - the volume between the point where the gradient is formed and the column inlet. Differences in dwell volume between instruments shift gradient retention times and can change the resolution of early peaks when a method is transferred.

## When to use

- Before transferring a gradient method to another instrument, and when gradient results differ between instruments.
- After changing the mixer, sample loop or autosampler configuration.

## Safety

- Acetone is highly flammable; keep it away from ignition sources and work with good ventilation.
- In this test the restriction capillary replaces the column, upstream of the detector, so that the flow cell is not over-pressurized.

## Materials

- Zero-dead-volume union or restriction capillary
- HPLC-grade water
- HPLC-grade acetone
- Data system with a gradient method for the test

## Steps

1. Remove the column and connect the tubing from the injector to the detector inlet with a zero-dead-volume union, or with a restriction capillary if the pump needs back-pressure for stable operation.
2. Prepare solvent A as HPLC-grade water and solvent B as water containing about 0.1% (v/v) acetone, and purge both channels.
3. Set the detector to about 265 nm and record the signal at a data rate fast enough to define the gradient curve.
4. Program a linear gradient from 0% to 100% B over a known time tG (for example 20 minutes) at the method flow rate F, followed by a hold at 100% B until the signal is flat, and a return to 0% B.
5. Start the run in the same way the method starts (normally with an injection of blank solvent, so that the autosampler is in the configuration the method uses).
6. Find the baseline signal at 0% B and the plateau signal at 100% B, and read t50, the time at which the signal reaches half of the step height.
7. Calculate the dwell volume as VD = (t50 − tG/2) × F; for example, t50 = 11.5 min, tG = 20 min and F = 1.0 mL/min give VD = 1.5 mL.
8. Alternatively, program an instant step from 0% to 100% B at time zero and calculate VD = t50 × F.
9. Check that the ramp is straight between about 10% and 90% of the step height; curves or steps in the ramp point to mixing or proportioning problems.
10. Repeat the measurement (for example in duplicate) and record the dwell volume together with the system configuration (mixer, loop, tubing and autosampler mode).
11. Reinstall the column, flush the acetone out of the system and re-equilibrate with the mobile phase.
12. Compare the result with the dwell volume of the system used for method development or validation, and adjust only within the allowed adjustments of USP &lt;621&gt; or as the transfer protocol defines.

## Typical acceptance

- Typically, duplicate measurements agree closely and the gradient ramp is linear; record the value in the instrument configuration record.

## Notes

- Whether the autosampler (needle, loop or metering device) is in the gradient flow path depends on the injector design and its settings; measure in the configuration used for the method.
- Typical dwell volumes range from about 0.1 mL on some UHPLC systems to 1 mL or more on many conventional HPLC systems.
- A difference ΔVD between two systems moves the gradient by about ΔVD / F minutes; early peaks and closely eluting pairs are affected most.

<sub>Typical values only - your SOP, the method and the manufacturer's specification take precedence.</sub>

## Related symptoms

- [Gradient method behaves differently on another instrument](../symptoms/method-transfer-retention-change.md)
- [Sudden shift in retention times (all peaks)](../symptoms/retention-time-shift.md)
- [Changed selectivity or elution order](../symptoms/selectivity-change.md)
- [Loss of resolution](../symptoms/loss-of-resolution.md)
- [Baseline rise, drift or humps during gradient runs](../symptoms/gradient-baseline-drift.md)

## References

- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- United States Pharmacopeia. General Chapter &lt;1224&gt; Transfer of Analytical Procedures. USP–NF.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
