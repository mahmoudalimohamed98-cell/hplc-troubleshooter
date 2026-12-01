# Spikes on the baseline

**Category:** [Baseline & detector](../README.md#baseline)

<img src="../sketches/spikes.svg" alt="Schematic: Spikes on the baseline" width="360">

> Sharp, very narrow spikes appear on the baseline, often only one or two data points wide, either at random or at regular intervals. Spikes can be integrated as false peaks and disturb neighboring peaks; they are usually caused by bubbles, particles or electrical events rather than by the chemistry.

**Also called:** sharp spikes, random spikes, signal spikes, noise spikes, needle peaks

## First checks

1. Zoom in on a spike; a spike only one or two data points wide is almost always a bubble, a particle or an electrical event, not a compound.
2. Stop the flow; spikes that continue point to electrical causes or the lamp, while spikes that stop point to bubbles, particles or the pump.
3. Check whether the spikes coincide with other equipment switching on, with the pump stroke or with jumps in the pressure trace.
4. Confirm that the degasser is working and that the mobile phase was filtered.

## Quick triage

**Do the spikes continue when the flow is stopped?**

- *They continue with no flow* → Electrical interference or loose connections; Ageing or failing lamp
- *They stop when the flow stops* → Gas bubbles passing through the flow cell; Particles passing through the flow cell; Pressure spikes from a pump or injection-valve event

**Are the spikes regular in time?**

- *They occur at a fixed interval or at the same time in every run* → Pressure spikes from a pump or injection-valve event; Electrical interference or loose connections
- *They occur at random* → Gas bubbles passing through the flow cell; Particles passing through the flow cell; Ageing or failing lamp

## Likely causes

### 1. Gas bubbles passing through the flow cell

**Likelihood:** High

When the pressure drops after the column, dissolved gas can form tiny bubbles that cross the light path, each one giving a sharp spike. This is common with poorly degassed mobile phases, warm flow cells and detector outlets that are open to the atmosphere with no back pressure.

**How to confirm**

- Confirm that the degasser works; spikes that disappear after better degassing point to bubbles.
- Check whether the spikes become less frequent after the flow cell is flushed with degassed methanol or isopropanol (after a water flush if the mobile phase contains buffer).

**How to fix**

- Degas the mobile phase; flush the flow cell with water if buffer was used, then with degassed methanol or isopropanol at a flow within the cell's pressure rating, and with water again before returning to the buffer.
- If the manufacturer recommends it, fit a back-pressure restrictor to the detector outlet; never block the outlet completely, as excess pressure can crack the cell windows.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md), [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 2. Electrical interference or loose connections

**Likelihood:** Medium

Nearby equipment switching on and off, such as motors, compressors and heaters, static discharge, loose signal or power connectors and poor earthing produce sharp spikes. They continue with the flow stopped and may coincide with the other equipment's operating cycle.

**How to confirm**

- Stop the flow and log the time of each spike against the operation of nearby equipment.
- With the instrument switched off, check that signal, communication and power cables are firmly connected.

**How to fix**

- Connect the instrument to a dedicated, properly grounded supply or a line conditioner, and route signal cables away from power cables.
- Leave electrical faults inside the instrument to a qualified service engineer.

### 3. Particles passing through the flow cell

**Likelihood:** Medium

Particles shed by worn pump or injector seals, fragments from column frits, or precipitated buffer and sample can pass through the cell and cause random spikes, often together with rising pressure. Spikes from particles stop when the flow stops, which separates them from electrical causes.

**How to confirm**

- Check for recent seal wear, rising backpressure or conditions that can precipitate buffer, such as phosphate buffer with a high organic content.
- Inspect the solvent inlet filters and any in-line filter for debris.

**How to fix**

- Flush the system with water to dissolve precipitated salts, then replace the in-line filter and any worn seals.
- Filter mobile phases and samples as the method specifies.

**Procedures:** [Prepare mobile phases and buffers](../procedures/mobile-phase-preparation.md)

### 4. Ageing or failing lamp

**Likelihood:** Medium

An old deuterium lamp can flicker or arc unstably, producing random spikes and noise even with the flow stopped, and the detector may report ignition or low-intensity errors. Spikes from the lamp usually become more frequent as the lamp ages and appear whatever the mobile phase.

**How to confirm**

- Compare the lamp hours with the expected lifetime and run the lamp intensity test.

**How to fix**

- Replace the lamp, allow the warm-up time, and repeat the intensity and wavelength accuracy checks before use.

**Procedures:** [Check UV/DAD detector performance](../procedures/detector-performance-checks.md)

### 5. Pressure spikes from a pump or injection-valve event

**Likelihood:** Low

A sticking check valve, air in a pump head or the switching of the injection valve can cause a sudden pressure or flow change, and the detector responds with a spike, especially at low UV wavelengths or with refractive-index detection. A spike at the same time after every injection usually comes from the injection valve.

**How to confirm**

- Overlay the pressure trace on the chromatogram and check whether the spikes coincide with pressure jumps.
- Check whether a disturbance appears at the same time after every injection, including blanks.

**How to fix**

- Purge the pump and service the check valves.
- Treat a small, reproducible disturbance at the time of injection as normal, and handle it the same way in every run.

**Procedures:** [Purge and prime the pump](../procedures/pump-purge-and-prime.md), [Clean or replace check valves](../procedures/check-valve-service.md)

## Notes for regulated laboratories

- A spike integrated as a peak can create a false impurity result; review chromatograms visually and handle spikes as the integration SOP describes, documenting any manual intervention.
- Do not disregard a peak only because it looks like a spike; confirm it from the number of data points across it and from blank and replicate injections.

## Related symptoms

- [Irregular (random) baseline noise](baseline-noise-irregular.md)
- [Ghost or unexpected peaks](ghost-peaks.md)
- [Pressure fluctuating or cycling](pressure-fluctuation.md)
- [Low lamp energy or failed intensity test (UV/DAD)](lamp-energy-low.md)

## References

- Snyder L.R., Kirkland J.J., Dolan J.W. Introduction to Modern Liquid Chromatography, 3rd ed. Wiley, 2010.
- Dolan J.W., Snyder L.R. Troubleshooting LC Systems: A Comprehensive Approach to Troubleshooting LC Equipment and Separations. Humana Press, 1989.
- Dolan J.W.; later Stoll D.R. "LC Troubleshooting" column series. LCGC North America / LCGC International.
- U.S. FDA. Data Integrity and Compliance With Drug CGMP: Questions and Answers. Guidance for Industry, December 2018. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/data-integrity-and-compliance-drug-cgmp-questions-and-answers>

---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
