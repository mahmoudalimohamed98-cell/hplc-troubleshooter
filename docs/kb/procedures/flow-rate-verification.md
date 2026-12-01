# Verify pump flow-rate accuracy

> Measure the flow rate the pump actually delivers and compare it with the set value. Flow-rate errors shift the void time and, in isocratic methods, all retention times by the same percentage (gradient-eluted peaks move less), and they change peak areas with concentration-sensitive detectors such as UV.

## When to use

- As part of instrument qualification and periodic performance checks.
- When the void time and retention times have shifted with no change in the method, or after pump repairs such as seal or check-valve replacement.

## Safety

- Use a collection vessel that cannot tip over, and keep solvent away from the balance's electrical parts.
- Wear eye protection when working at outlet connections of a running system.

## Materials

- Calibrated volumetric flask (class A, for example 10 mL or 25 mL) and calibrated stopwatch, or
- Calibrated analytical balance, capped collection vial and calibrated timer
- Calibrated thermometer (gravimetric method)
- HPLC-grade water (or the solvent defined in the qualification procedure)
- Column or back-pressure restrictor to load the pump

## Steps

1. Equilibrate the system with HPLC-grade water, or the solvent named in the qualification procedure, with a column or back-pressure restrictor installed so that the pump works against a realistic pressure.
2. Set the flow rate to be tested (the method flow rate, or the low, medium and high settings in the qualification protocol) and wait until the pressure is stable.
3. For the volumetric method, move the outlet tubing into a clean, dry volumetric flask and start the stopwatch at the same moment; stop timing when the meniscus reaches the mark.
4. Calculate the flow rate as the flask volume (mL) divided by the collection time (min).
5. For the gravimetric method, tare a clean, capped vial on the balance, collect the effluent for an exactly timed period (for example 10 minutes), close the vial and weigh it.
6. Measure the temperature of the collected water and convert mass to volume with the density of water at that temperature (0.9982 g/mL at 20 °C, 0.9970 g/mL at 25 °C).
7. Calculate the flow rate in mL/min as mass (g) divided by the product of density (g/mL) and collection time (min).
8. Calculate the accuracy as (measured flow − set flow) / set flow × 100%.
9. Repeat the measurement as the SOP requires (for example in duplicate) and at each required flow rate.
10. If the result is outside the limit, check for leaks, air in the pump, faulty check valves and worn pump seals, then repeat the measurement.
11. Record the results and the identification and calibration status of the flask, balance, timer and thermometer.

## Typical acceptance

- Typically, the measured flow is within the limit of the SOP or the manufacturer's specification; limits of about ±1–5% of the set flow are common in qualification protocols, depending on the flow rate and pump type.
- Typically, replicate measurements agree closely; poor agreement suggests a leak, air in the pump or a timing error.

## Notes

- Collect for at least several minutes; timing errors matter more at low flow rates.
- The gravimetric method is usually more precise than the volumetric method, especially at low flow rates.
- Evaporation lowers gravimetric results; keep the vial capped or use a narrow opening, and use water unless the density of another solvent at the measured temperature is known.
- Many data systems can also check flow by the retention time of an unretained marker, but that check depends on the column and is not a substitute for a direct measurement.

<sub>Typical values only - your SOP, the method and the manufacturer's specification take precedence.</sub>

## Related symptoms

- [Retention times drifting gradually](../symptoms/retention-time-drift.md)
- [Sudden shift in retention times (all peaks)](../symptoms/retention-time-shift.md)
- [Retention times scattering from run to run](../symptoms/retention-time-variable.md)
- [System pressure lower than normal or zero](../symptoms/low-pressure.md)
- [Poor injection precision (high area %RSD)](../symptoms/poor-area-precision.md)

## References

- United States Pharmacopeia. General Chapter &lt;1058&gt; Analytical Instrument Qualification. USP–NF.
- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Dong M.W. HPLC and UHPLC for Practicing Scientists, 2nd ed. Wiley, 2019.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
