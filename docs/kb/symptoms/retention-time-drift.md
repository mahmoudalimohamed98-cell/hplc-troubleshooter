# Retention times drifting gradually

**Category:** [Retention time](../README.md#retention)

<img src="../sketches/rt-shift.svg" alt="Schematic: Retention times drifting gradually" width="360">

> Retention times move steadily in one direction over a sequence, a day or several days instead of staying constant. Drift can push peaks out of their identification windows, change resolution between critical pairs and cause relative retention or resolution failures in system suitability.

**Also called:** retention time drift, RT drift, retention times creeping, retention increasing during the sequence, retention decreasing over time, unstable retention times

## First checks

1. Plot the retention time of one peak against injection number or clock time, and note the direction of the drift and whether it levels off.
2. Check whether the void time (unretained marker or first baseline disturbance) drifts too; a drifting void time points to the flow rate, a stable one to composition, temperature or the column.
3. Confirm that the column oven is switched on, set to the method temperature and showing a stable actual temperature.
4. Check how the mobile phase is mixed (premixed bottle or online), how old it is and whether the reservoirs are capped.
5. Review the column log for age, number of injections and any recent change in backpressure.

## Quick triage

**Does the void time (t0) drift together with the peaks?**

- *Yes, the void time drifts too (in isocratic runs all peaks by the same proportion)* → Slow leak between the pump and the column; Worn pump seals reducing the delivered flow
- *No, the void time is stable but the peaks move* → Column temperature not controlled, or following the room temperature; Mobile phase composition changing by evaporation of the organic solvent or volatile additives; Mobile phase pH changing over time; Column not fully equilibrated with the mobile phase; Ageing column (gradual loss or change of the stationary phase)

**When does the drift happen?**

- *Mainly during the first injections after start-up, then it levels off* → Column not fully equilibrated with the mobile phase; Column temperature not controlled, or following the room temperature
- *Continuously through the sequence, always in the same direction* → Mobile phase composition changing by evaporation of the organic solvent or volatile additives; Mobile phase pH changing over time; Slow leak between the pump and the column; Worn pump seals reducing the delivered flow
- *It follows the time of day or the room temperature* → Column temperature not controlled, or following the room temperature
- *Slowly over weeks with the same column* → Ageing column (gradual loss or change of the stationary phase); Strongly retained sample components accumulating on the column

## Likely causes

### 1. Column temperature not controlled, or following the room temperature

**Likelihood:** High

Retention in reversed-phase LC typically decreases by roughly 1–2% for every 1 °C rise in column temperature. Without a column oven, or with an oven that is off or not closed, retention follows the laboratory temperature, which changes with air conditioning cycles, sunlight and day and night. Ionizable compounds can also change selectivity with temperature, so critical pairs may move relative to each other.

**How to confirm**

- Compare the retention trend with the laboratory temperature record for the same period.
- Confirm that the oven is on, the door is closed, the column is inside the oven and the actual temperature matches the setpoint.

**How to fix**

- Run the column in an oven at the method temperature and let it stabilize before the first injection.
- If the method specifies ambient temperature, shield the column from drafts and record the laboratory temperature during the run.

**Prevention**

- Place the instrument away from air-conditioning outlets, windows, ovens and other heat sources.

> **GMP note:** Changing the column temperature beyond the allowed adjustments of USP &lt;621&gt; is a method change and needs change control.

### 2. Mobile phase composition changing by evaporation of the organic solvent or volatile additives

**Likelihood:** High

In a premixed mobile phase the more volatile component, usually the organic solvent, slowly evaporates from open or vented reservoirs, faster in a warm laboratory or with continuous helium sparging. The mobile phase becomes weaker and, in reversed-phase, retention increases steadily. Volatile additives such as trifluoroacetic acid, formic acid, ammonia or triethylamine can also be lost, which changes pH and selectivity.

**How to confirm**

- Check whether the reservoirs are capped and how long the current mobile phase has been in use.
- Prepare fresh mobile phase and re-inject the system suitability solution; if retention returns to normal, the old batch had changed.

**How to fix**

- Replace the mobile phase with a freshly prepared batch and re-equilibrate the column.
- Use reservoir caps that only allow a small vent opening, and avoid vigorous continuous helium sparging.

**Prevention**

- Define a use-by period for each mobile phase in the SOP and never top up an old batch with new mobile phase.
- Prepare only the volume needed for the sequence.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 3. Column not fully equilibrated with the mobile phase

**Likelihood:** High

After installation, storage in another solvent or a change of mobile phase, the column needs time to reach equilibrium. Typical reversed-phase columns equilibrate within about 10–20 column volumes, but ion-pair reagents, low-concentration amine additives, HILIC phases and normal-phase systems can need much more. Retention then drifts during the first part of the sequence and levels off once equilibrium is reached.

**How to confirm**

- Check whether the drift slows down and stops after a number of injections.
- Compare the equilibration time used with the column volume and with the time defined in the method or SOP.
- Check what solvent the column was stored in before this run.

**How to fix**

- Equilibrate longer before the system suitability injections, until consecutive injections give constant retention times.
- Dedicate columns to ion-pair methods so they do not need to re-equilibrate with the reagent each time.

**Prevention**

- Establish the required equilibration time during method development and write it into the method.

> **GMP note:** Conditioning injections before system suitability must be defined in the method or SOP and recorded; they must not be used to choose a passing result.

### 4. Mobile phase pH changing over time

**Likelihood:** Medium

Weakly buffered or unbuffered mobile phases absorb carbon dioxide from the air, which lowers the pH, and volatile acids or bases evaporate. A buffer used near the edge of its buffering range drifts more easily. For ionizable analytes with a pKa close to the mobile phase pH, small pH changes give large retention changes, while neutral compounds stay where they are.

**How to confirm**

- Check whether only ionizable analytes drift while neutral compounds keep their retention times.
- Measure the pH of the aqueous component of the reservoir and compare it with a freshly prepared batch.

**How to fix**

- Prepare a fresh buffer, keep the reservoir closed and re-equilibrate.
- Where the method permits, use the pH adjustment allowed by USP &lt;621&gt; (±0.2 units) to move away from an analyte pKa.

**Prevention**

- Choose a buffer whose pKa is within about one unit of the target pH, at the concentration specified in the method.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 5. Slow leak between the pump and the column

**Likelihood:** Medium

A fitting that weeps, a leaking purge valve or a worn injection valve seal diverts part of the flow before it reaches the column. As the leak grows, the delivered flow falls, so the void time and all retention times increase in proportion and the pressure is lower than usual.

**How to confirm**

- Compare the current pressure with the value recorded for this method and column.
- Inspect every connection from the pump to the column inlet for wetness or salt crystals, using a lint-free tissue.

**How to fix**

- Re-make or replace the leaking fitting or seal, then verify the flow rate.

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md), [Verify pump flow-rate accuracy](../procedures/flow-rate-verification.md)

### 6. Ageing column (gradual loss or change of the stationary phase)

**Likelihood:** Medium

Over many injections the bonded phase is slowly hydrolyzed at low pH, the silica dissolves at high pH, and both processes speed up at high temperature. Retention of most compounds slowly decreases, selectivity for some pairs changes and basic compounds often tail more.

**How to confirm**

- Compare the trend in the column log (retention, plate count, tailing) over weeks.
- Run the system suitability solution on a new column of the same type; if retention returns to the expected values, the old column has aged.

**How to fix**

- Replace the column with a new one of the type specified in the method.

**Prevention**

- Stay within the column's pH, temperature and pressure limits, and use a guard column.

### 7. Worn pump seals reducing the delivered flow

**Likelihood:** Low

Worn piston seals let some solvent slip back past the piston on each stroke, so the pump delivers less than the set flow. The loss usually grows slowly, often together with a larger pressure ripple and solvent or buffer crystals at the seal-wash outlet or behind the pump head.

**How to confirm**

- Measure the flow rate volumetrically or gravimetrically at the method flow.
- Check the pressure ripple and look for liquid at the seal-wash outlet or under the pump head.

**How to fix**

- Replace the piston seals, inspect the pistons for scratches, and verify the flow rate afterwards.

**Prevention**

- Use seal wash with buffered mobile phases and replace seals on a preventive maintenance schedule.

**Procedures:** [Verify pump flow-rate accuracy](../procedures/flow-rate-verification.md)

### 8. Strongly retained sample components accumulating on the column

**Likelihood:** Low

Matrix components or excipients that are not eluted by the method collect at the head of the column and occupy part of the stationary phase. Retention changes gradually, often together with rising pressure, peak tailing and ghost peaks.

**How to confirm**

- Clean the column with a strong-solvent sequence and re-test; recovery of the normal retention confirms contamination.

**How to fix**

- Clean the column following the manufacturer's procedure, and replace it if performance does not recover.

**Prevention**

- Use a guard column, suitable sample clean-up and a strong-solvent wash step in gradient methods.

**Procedures:** [Clean, regenerate and store reversed-phase columns](../procedures/column-cleaning-and-storage.md)

## Notes for regulated laboratories

- Peaks must still fall within the identification windows of the method; widening windows or reprocessing to follow drifting peaks needs a documented scientific justification visible in the audit trail.
- If drift causes a resolution or relative-retention system suitability failure, sample results from that run are not reported; investigate according to the site SOP.
- Record the mobile phase batch, its preparation date and the column serial number in the run documentation so that drift can be traced.

## Related symptoms

- [Retention times scattering from run to run](retention-time-variable.md)
- [Sudden shift in retention times (all peaks)](retention-time-shift.md)
- [Loss of resolution](loss-of-resolution.md)
- [SST failure: resolution](sst-resolution-failure.md)
- [Column performance degrades quickly](short-column-lifetime.md)

## References

- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- United States Pharmacopeia. General Chapter &lt;621&gt; Chromatography. USP–NF. Harmonized text (Pharmacopoeial Discussion Group) official 1 December 2022; S/N noise window revised 2023; internal-diameter wording clarified 1 December 2024; System Sensitivity and Peak Symmetry subsections postponed to 1 June 2026 with a revised text proposed in PF 51(2). <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
