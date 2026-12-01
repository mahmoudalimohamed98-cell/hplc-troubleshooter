# Sudden shift in retention times (all peaks)

**Category:** [Retention time](../README.md#retention)

<img src="../sketches/rt-shift.svg" alt="Schematic: Sudden shift in retention times (all peaks)" width="360">

> All peaks elute clearly earlier or later than usual, starting from the first injection of a run or from a specific point in a sequence, rather than drifting slowly. A step change almost always has a single cause, such as a different mobile phase batch, column, flow rate, temperature or solvent line, so finding out what changed is the fastest route to the answer.

**Also called:** retention time shift, peaks eluting earlier, peaks eluting later, retention times changed, retention time step change, all peaks shifted

## First checks

1. Find out what changed since the last good run, such as the mobile phase batch, column, instrument, method version, solvent bottles or recent maintenance.
2. Compare the void time (an unretained marker or the first baseline disturbance) with the last good run.
3. Compare the method parameters stored with the raw data (flow rate, temperature, composition or gradient table, column) with the approved method.
4. Check that each solvent inlet line is in the correct, labeled bottle and that no reservoir is running empty.
5. Check for leaks and compare the pump pressure with its usual value.

## Quick triage

**How has the void time (t0) changed compared with the last good run?**

- *Isocratic method - the void time and all retention times changed by the same factor* → Flow rate not as specified (wrong setting or not delivered); Leak between the pump and the column; Different, wrong or replaced column installed
- *Gradient method - the void time changed in proportion to the flow, but gradient peaks moved less* → Flow rate not as specified (wrong setting or not delivered); Leak between the pump and the column
- *The void time is unchanged, only the retention factors changed* → New mobile phase batch prepared incorrectly; Wrong composition or gradient program in the instrument method; Column oven off, failed, set wrongly or not at the setpoint; Solvent lines in the wrong bottles, or a reservoir running empty; Different, wrong or replaced column installed
- *The void time changed and the retention factors changed as well* → One pump channel not delivering its share; Leak between the pump and the column; Different, wrong or replaced column installed

**What changed most recently?**

- *A new batch of mobile phase* → New mobile phase batch prepared incorrectly
- *A different or newly installed column* → Different, wrong or replaced column installed
- *Maintenance, a new method version or a different instrument* → Wrong composition or gradient program in the instrument method; Flow rate not as specified (wrong setting or not delivered); Solvent lines in the wrong bottles, or a reservoir running empty; Column oven off, failed, set wrongly or not at the setpoint
- *Nothing obvious* → Leak between the pump and the column; One pump channel not delivering its share; Solvent lines in the wrong bottles, or a reservoir running empty; Column oven off, failed, set wrongly or not at the setpoint

## Likely causes

### 1. New mobile phase batch prepared incorrectly

**Likelihood:** High

A step change that starts with a new batch of mobile phase is most often a preparation error, such as the wrong ratio of organic solvent to buffer, the wrong buffer salt or concentration, a pH adjusted after the organic solvent was added, or a missing additive. In reversed-phase, a change of 1% (absolute) in the organic solvent typically changes retention factors by about 10% for small molecules. The void time does not change.

**How to confirm**

- Review the preparation record against the method, including weights, volumes, pH reading, reagent grades and expiry dates.
- Prepare a fresh batch, ideally by a second analyst, and re-inject the system suitability solution; if retention returns, the previous batch was wrong.

**How to fix**

- Discard the suspect batch and prepare fresh mobile phase exactly as written, measuring the organic and aqueous volumes separately before mixing.

**Prevention**

- Use a preparation worksheet that records every weight, volume and pH reading, and label each reservoir with its contents and expiry.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

> **GMP note:** A mobile phase preparation error found during an investigation is an assignable laboratory error; document it and handle affected results according to the laboratory investigation SOP.

### 2. Different, wrong or replaced column installed

**Likelihood:** High

A column of a different brand, chemistry, particle size or dimensions, or the right type that is much older or newer than usual, changes retention. Different column dimensions change the void time in proportion to the column volume, which looks like a flow change, while a different chemistry changes the retention factors and often the selectivity.

**How to confirm**

- Compare the column part number, dimensions and serial number in the run record with the method and the column log.
- Estimate the expected void time from the column dimensions and flow rate and compare it with the observed value.

**How to fix**

- Install the column specified in the method and equilibrate it before re-testing.

> **GMP note:** Use only columns that meet the method specification, and record the column serial number for every run so the column history can be traced.

### 3. Flow rate not as specified (wrong setting or not delivered)

**Likelihood:** Medium

If the flow rate in the instrument method was changed, an old method version was used, or the pump does not deliver the set flow, the void time changes in proportion. In isocratic runs every peak shifts by the same factor; in gradient runs the gradient-eluted peaks move less than the void time. A higher flow gives earlier peaks and higher pressure, a lower flow later peaks and lower pressure.

**How to confirm**

- Compare the ratio of the new to the old void time with the ratio of the new to the old retention times; in an isocratic method, equal ratios point to flow.
- Check the flow rate stored with the raw data and the audit trail for method edits.
- Measure the delivered flow volumetrically or gravimetrically.

**How to fix**

- Correct the instrument method through the data system's controlled process and repeat the run.
- If the pump does not deliver the set flow, purge it, service the check valves or seals, and verify the flow before use.

**Procedures:** [Verify pump flow-rate accuracy](../procedures/flow-rate-verification.md)

### 4. Wrong composition or gradient program in the instrument method

**Likelihood:** Medium

A wrong percentage of organic solvent typed into the method, a wrong gradient table, swapped channel assignments in the software or an outdated method version changes the composition reaching the column. Unlike a flow error, the void time stays the same while the retention factors change.

**How to confirm**

- Compare the instrument method stored with the raw data line by line with the approved method.
- Review the audit trail for changes to the method since the last good run.

**How to fix**

- Repeat the run with the correct, approved method version.

> **GMP note:** Instrument method edits must be controlled and visible in the audit trail; results acquired with unapproved parameters are invalid and need a documented deviation or investigation.

### 5. Solvent lines in the wrong bottles, or a reservoir running empty

**Likelihood:** Medium

After refilling or maintenance an inlet line can end up in the wrong bottle, with channels A and B swapped, in an old bottle, or above the liquid level of an almost empty reservoir. The pump then delivers a different composition from the one programmed, and retention changes abruptly, often from one particular injection onwards.

**How to confirm**

- Trace each inlet line from its bottle to the pump channel and compare with the channel assignment in the method and the bottle labels.
- Check the reservoir levels and the point in the sequence at which the shift started.

**How to fix**

- Place each line in the correct, labeled bottle, purge every channel and re-equilibrate before re-injecting.

**Prevention**

- Label both the inlet lines and the bottles with the channel letter, and check reservoir volumes before starting long sequences.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md)

### 6. One pump channel not delivering its share

**Likelihood:** Medium

In a gradient or online-mixing system, a channel that stops delivering because of air in its pump head or inlet line, a blocked solvent inlet filter, a stuck check valve or a failed proportioning valve changes the composition. In a binary high-pressure mixing pump it also reduces the total flow. In reversed-phase, peaks usually elute much later when the organic channel fails.

**How to confirm**

- Check the pressure trace and any per-channel pump diagnostics for the affected channel.
- Deliver each channel alone at the method flow rate and confirm a stable pressure and flow at the column outlet.

**How to fix**

- Purge the affected channel, replace a blocked solvent inlet filter and clean or replace sticking check valves.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md), [Clean or replace check valves](../procedures/check-valve-service.md)

### 7. Leak between the pump and the column

**Likelihood:** Medium

A leak at a fitting, the purge valve, the injection valve or a pump head diverts part of the flow, so the void time and the peaks elute later and the pressure is lower than usual. In an online-mixing system a leak on one channel can also change the composition.

**How to confirm**

- Compare the operating pressure with the usual value, and check leak sensors and drip trays.
- Inspect every connection between the pump and the column inlet for wetness or salt crystals.

**How to fix**

- Re-make or replace the leaking fitting or seal, then verify the flow rate.

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md), [Verify pump flow-rate accuracy](../procedures/flow-rate-verification.md)

### 8. Column oven off, failed, set wrongly or not at the setpoint

**Likelihood:** Low

If the oven was switched off, failed, was set to the wrong temperature, or the column was installed outside the heated compartment or without its pre-heater, retention differs from usual. In reversed-phase, a higher temperature normally shortens retention and a lower temperature lengthens it.

**How to confirm**

- Compare the actual temperature logged with the raw data against the method setpoint.
- Confirm that the column sits inside the oven with the door closed and is connected through the pre-heater if the method uses one.

**How to fix**

- Set the method temperature, allow the column to stabilize and re-test.
- If the oven cannot reach or hold its setpoint, take the instrument out of use and report it for service.

**Prevention**

- Verify column oven temperature accuracy with a calibrated probe as part of instrument qualification.

## Notes for regulated laboratories

- A sudden retention shift that fails system suitability or identification criteria invalidates the run; find and document the root cause before re-testing.
- Do not move integration or identification windows to follow shifted peaks without a documented, scientifically justified reason.

## Related symptoms

- [Retention times drifting gradually](retention-time-drift.md)
- [Retention times scattering from run to run](retention-time-variable.md)
- [Changed selectivity or elution order](selectivity-change.md)
- [New column of the same type separates differently](new-column-different-separation.md)
- [System pressure lower than normal or zero](low-pressure.md)

## References

- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
