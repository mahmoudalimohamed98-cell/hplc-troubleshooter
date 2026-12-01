# Leaks or leak-sensor alarm

**Category:** [Pressure, flow & leaks](../README.md#pressure)

<img src="../sketches/pressure-sag.svg" alt="Schematic: Leaks or leak-sensor alarm" width="360">

> Liquid or dried salt appears at a fitting, the pump, the injector, the column or the detector, or the instrument stops with a leak alarm. Leaks reduce the delivered flow, change results, and can be a fire, chemical or slip hazard; buffer leaks also leave crystals that damage seals and valves.

**Also called:** leaking fitting, leak alarm, leak sensor error, dripping, solvent leak, buffer crystals, salt deposits, wet leak tray

## First checks

1. If the leak is large or close to electrical parts, stop the flow first, and clean up spilled solvent wearing suitable gloves and eye protection.
2. Dry the area, restart the flow at a low rate and touch each connection with a folded tissue, working from the pump towards the detector.
3. Check which module's leak tray or sensor is wet; it narrows down the source area.
4. Note whether the leak started after maintenance, a column change or a change to a different solvent.

## Quick triage

**Where is the liquid or the deposit?**

- *At a tubing connection or a column end fitting* → Loose, overtightened or mismatched fitting; PEEK tubing or fittings attacked by an incompatible solvent
- *Behind or under a pump head, or in the seal-wash solution* → Worn piston seals or a seal-wash problem
- *At the injection valve or in the autosampler* → Worn injection-valve rotor seal or stator; Leaking needle seat or sample-loop connection
- *At the detector or its flow cell* → Leaking or over-pressurized detector flow cell
- *Alarm, but no liquid can be found* → Leak sensor triggered by residue or condensation

**When did the leak start?**

- *Right after fitting a new column, capillary or ferrule* → Loose, overtightened or mismatched fitting
- *After switching to a different solvent (for example tetrahydrofuran or a strong acid)* → PEEK tubing or fittings attacked by an incompatible solvent
- *Gradually, with no recent change* → Worn piston seals or a seal-wash problem; Worn injection-valve rotor seal or stator; Leaking needle seat or sample-loop connection; Leaking or over-pressurized detector flow cell

## Likely causes

### 1. Loose, overtightened or mismatched fitting

**Likelihood:** High

Fittings leak when they are not tight enough, when overtightening has deformed the ferrule or the tubing, or when a stainless-steel ferrule swaged for one port depth is used in a port of a different depth. Once swaged, a stainless-steel ferrule cannot be moved along the tubing. A wrongly set ferrule can also leave a void that adds extra-column volume.

**How to confirm**

- Identify the leaking connection with a tissue and check whether the tubing bottoms out in the port.
- Check that the fitting type (stainless steel or finger-tight polymer) and ferrule profile match the port.

**How to fix**

- With the pressure released, tighten the fitting slightly; if it still leaks, cut the tubing square and remake the connection with a new ferrule and nut.
- Do not keep tightening a fitting that still leaks; overtightening crushes tubing and damages ports.

**Prevention**

- Use one fitting system consistently, label pre-swaged tubing for the port it fits, and use adjustable finger-tight fittings for column connections that are changed often.

**Procedures:** [Make and check fittings and connection tubing](../procedures/fittings-and-tubing.md)

### 2. Worn piston seals or a seal-wash problem

**Likelihood:** High

Liquid behind or under a pump head, or a rising level in the seal-wash reservoir, comes from a worn piston seal. Running the pump dry, abrasive buffer crystals and scratched pistons shorten seal life, and an empty or blocked seal-wash line lets buffer crystallize behind the seal.

**How to confirm**

- Look for liquid or crystals at the back of the pump heads and check whether the seal-wash reservoir level rises or the wash solution becomes cloudy.
- Confirm that the seal-wash solution is actually flowing, where the pump has a seal wash.

**How to fix**

- Replace the piston seals and inspect the pistons; replace scratched pistons.
- Refill or clear the seal-wash lines with the wash solution the manufacturer recommends (typically a dilute alcohol–water mixture).

### 3. Worn injection-valve rotor seal or stator

**Likelihood:** Medium

Scratches on the rotor seal let liquid escape between ports or out of the valve body. Leaks appear at the valve or the autosampler drain; internal leaks between ports may cause carryover and poor precision without any visible liquid.

**How to confirm**

- Look for liquid at the valve drain or under the valve, and check the injection count against the service interval.

**How to fix**

- Replace the rotor seal, and the stator if its face is scored.

### 4. Leaking needle seat or sample-loop connection

**Likelihood:** Medium

In flow-through-needle autosamplers the needle seals against the seat under full system pressure. A worn or dirty seat, a bent needle or a loose seat capillary leaks at every injection, and can also cause poor injection precision and carryover.

**How to confirm**

- Watch the needle and seat area during an injection cycle and check the autosampler leak tray.
- Compare injection precision with recent results; a leaking seat often makes it worse.

**How to fix**

- Clean or replace the needle seat, and the needle if it is bent or burred, following the manufacturer's procedure.

### 5. Leaking or over-pressurized detector flow cell

**Likelihood:** Low

Flow cells are rated for much lower pressure than the rest of the system. A blocked outlet line, a restrictor that is too tight, or ageing gaskets can make the window seals leak or crack a window. Liquid inside the detector can damage the optics and electronics.

**How to confirm**

- Check the detector outlet tubing and waste line for blockage, kinks or dried salt.
- Look for liquid at the cell connections and in the detector leak drain.

**How to fix**

- Clear the outlet restriction, then replace the cell gaskets or windows following the manufacturer's procedure, or have the cell serviced.
- If liquid has reached the detector electronics, switch the detector off and contact a service engineer.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

### 6. PEEK tubing or fittings attacked by an incompatible solvent

**Likelihood:** Low

PEEK resists most HPLC solvents, but concentrated nitric and sulfuric acids attack it, and solvents such as tetrahydrofuran, dimethyl sulfoxide and methylene chloride can make it swell. Swollen tubing and fittings lose their grip and leak, and weakened tubing can burst under pressure.

**How to confirm**

- Compare the solvents used, including wash and storage solvents, with the chemical compatibility data for the tubing and fittings.

**How to fix**

- Flush the incompatible solvent out and replace affected PEEK parts with stainless-steel or other compatible parts.

### 7. Leak sensor triggered by residue or condensation

**Likelihood:** Low

Leak sensors detect liquid in the drip trays. Leftover liquid from an earlier spill, solvent soaked into the tray, or condensation from a cooled autosampler or a column below room temperature can trigger an alarm after the original leak has been fixed.

**How to confirm**

- Inspect and dry the tray and sensor, and check that the drain tubing runs freely to waste.
- In humid laboratories, check whether autosampler cooling produces condensation.

**How to fix**

- Clean and dry the leak tray and sensor; clear the condensate drain of the cooler.

## Notes for regulated laboratories

- Record leaks and repairs in the instrument logbook; after repairing a pump, injector or detector leak, perform the post-maintenance checks required by the qualification program before using the instrument for GMP work.
- A leak between the pump and the detector changes the delivered flow and can change retention times and peak areas; assess the runs made while the leak was present according to the site SOP.

## Related symptoms

- [System pressure lower than normal or zero](low-pressure.md)
- [System pressure higher than normal](high-pressure.md)
- [Pressure fluctuating or cycling](pressure-fluctuation.md)
- [Poor injection precision (high area %RSD)](poor-area-precision.md)
- [Carryover](carryover.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- United States Pharmacopeia. General Chapter &lt;1058&gt; Analytical Instrument Qualification. USP–NF.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
