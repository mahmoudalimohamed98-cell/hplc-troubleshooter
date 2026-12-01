# Pressure fluctuating or cycling

**Category:** [Pressure, flow & leaks](../README.md#pressure)

<img src="../sketches/pressure-ripple.svg" alt="Schematic: Pressure fluctuating or cycling" width="360">

> The pressure swings up and down, either regularly in time with the pump strokes or irregularly. Unstable pressure means unstable flow and mixing, which shows up as baseline noise, scattered retention times and poor area precision.

**Also called:** pressure ripple, pressure pulsation, unstable pressure, pressure cycling, pressure oscillation, noisy pressure trace

## First checks

1. Look at the pressure trace, or the ripple value if the software reports one, and note whether the variation is regular, in step with the pump stroke, or random.
2. Check the degasser status and look for bubbles in the solvent inlet lines.
3. Purge each channel and see whether the fluctuation disappears afterwards.
4. On a gradient pump, run each channel alone at 100% in turn to see whether the problem follows one channel or one pump head.

## Quick triage

**Is the fluctuation regular, repeating with every pump stroke, or random?**

- *Regular, repeating with every stroke* → Air bubble in a pump head; Dirty or sticking check valve; Worn piston seal leaking on the compression stroke; Failed pulse damper
- *Random or irregular* → Inadequate degassing or a failed online degasser; Partly blocked solvent inlet filter starving the pump; Faulty proportioning valve or poor mixing in a low-pressure-mixing pump

**Does the problem depend on the solvent channel or on mixing?**

- *Only with one channel, or only when channels are mixed* → Faulty proportioning valve or poor mixing in a low-pressure-mixing pump; Partly blocked solvent inlet filter starving the pump; Inadequate degassing or a failed online degasser; Air bubble in a pump head
- *The same on every channel and with a premixed mobile phase* → Dirty or sticking check valve; Worn piston seal leaking on the compression stroke; Failed pulse damper

## Likely causes

### 1. Air bubble in a pump head

**Likelihood:** High

A bubble in a pump chamber compresses on every stroke, so that stroke delivers less solvent and the pressure dips in a regular pattern. Air enters after bottle changes, from empty reservoirs, through loose fittings on the suction side, or from solvent that releases dissolved gas inside the pump.

**How to confirm**

- Purge each channel at high flow and watch for bubbles at the purge outlet.
- Check the low-pressure connections between the bottles, the degasser and the pump inlet for looseness that could draw in air.

**How to fix**

- Purge and prime the affected channel, and tighten or replace loose inlet fittings.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md)

### 2. Dirty or sticking check valve

**Likelihood:** High

A dirty or sticking inlet or outlet check valve does not close properly at the right moment in the stroke, so one stroke delivers less solvent than the other. The pressure trace then shows a regular dip with every cycle of the affected pump head.

**How to confirm**

- Identify the pump head with the regular pressure dips, for example from the ripple pattern or by running each pump or channel alone.
- Flush the pump with water and then isopropanol or methanol and check whether the ripple improves.

**How to fix**

- Clean the check valve, by flushing or by sonication in a suitable solvent, or replace the cartridge following the manufacturer's procedure; note the flow direction when reinstalling it.

**Procedures:** [Clean or replace check valves](../procedures/check-valve-service.md)

### 3. Inadequate degassing or a failed online degasser

**Likelihood:** Medium

Dissolved air comes out of solution when solvents are mixed, especially water with methanol, or when the solvent warms up in the pump. If the online degasser has failed or the solvents are not degassed, small bubbles form at random in the pump and check valves, and the pressure becomes noisy.

**How to confirm**

- Check the degasser vacuum reading or status and any error messages.
- Compare with a freshly degassed mobile phase, for example degassed offline by vacuum with sonication or by helium sparging.

**How to fix**

- Repair or replace the degasser or its vacuum pump; degas solvents offline in the meantime.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 4. Worn piston seal leaking on the compression stroke

**Likelihood:** Medium

A worn piston seal leaks while the piston compresses the solvent, so that head delivers less and the pressure dips each cycle; the leak gets worse as the pressure rises. Seal wear is accelerated by buffer crystals and by running the pump dry.

**How to confirm**

- Look for liquid or crystals behind the pump heads and in the seal-wash solution.
- Check the date of the last seal replacement against the preventive maintenance schedule.

**How to fix**

- Replace the piston seals and inspect the pistons; replace scratched pistons, which destroy new seals quickly.

**Prevention**

- Use the seal-wash function with buffered mobile phases and flush buffers out of the pump at the end of the day.

### 5. Faulty proportioning valve or poor mixing in a low-pressure-mixing pump

**Likelihood:** Medium

In low-pressure-mixing pumps a proportioning valve meters each solvent into a single pump. A sticking valve, a channel that cannot draw freely, or poorly mixed solvents give small, rapid composition errors. Because viscosity changes with composition, these errors appear as pressure waves, and also as baseline noise and retention variation.

**How to confirm**

- Run the same composition premixed from one bottle; if the pressure becomes stable, the problem lies in proportioning or mixing.
- Run each channel alone at 100% to find a channel that behaves differently.

**How to fix**

- Clean or replace the proportioning valve following the manufacturer's procedure.
- Check that the specified mixer is installed and not blocked.

> **GMP note:** Changing the mixer volume changes the dwell volume and can change gradient separations; treat it as a change to the system configuration and confirm system suitability afterwards.

### 6. Partly blocked solvent inlet filter starving the pump

**Likelihood:** Medium

A clogged inlet filter (sinker), or a kinked or narrow suction line, restricts the flow into the pump. On the intake stroke the pressure inside the pump chamber falls, dissolved gas forms bubbles (cavitation) and delivery becomes irregular, especially at high flow rates or with viscous solvents.

**How to confirm**

- Disconnect the suction line at the pump inlet and check that solvent flows freely by siphon.
- Inspect the inlet filter for discoloration, deposits or microbial growth.

**How to fix**

- Clean the inlet filter (for example by sonication) or replace it, and replace kinked suction tubing.

**Prevention**

- Replace aqueous mobile phases regularly and never top up old bottles.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 7. Failed pulse damper

**Likelihood:** Low

Many pumps contain a pulse damper that smooths the residual pulsation of the pistons. If the damper fails, the normal small ripple becomes larger and appears as regular noise on the pressure trace and on the baseline.

**How to confirm**

- Compare the ripple with the instrument specification or with the values recorded at qualification or in earlier performance checks; suspect the damper when check valves, seals and degassing are all good.

**How to fix**

- Have the pulse damper replaced following the manufacturer's procedure or by a trained service engineer.

## Notes for regulated laboratories

- Where pressure ripple is part of instrument qualification or routine performance checks, record the value and compare it with its acceptance limit before the instrument is used.
- Runs acquired while the pressure was unstable should be assessed before results are reported; if system suitability or bracketing criteria failed, follow the site SOP.

## Related symptoms

- [System pressure lower than normal or zero](low-pressure.md)
- [Pump will not prime or deliver solvent](pump-not-priming.md)
- [Regular (periodic) baseline noise](baseline-noise-regular.md)
- [Retention times scattering from run to run](retention-time-variable.md)
- [Poor injection precision (high area %RSD)](poor-area-precision.md)

## References

- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- United States Pharmacopeia. General Chapter &lt;1058&gt; Analytical Instrument Qualification. USP–NF.

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
