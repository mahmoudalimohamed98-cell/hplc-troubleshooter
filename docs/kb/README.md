# HPLC troubleshooting knowledge base

41 symptoms, 12 procedures and 40 glossary terms. Start with the symptom that best describes what you see, work through the first checks, then the causes in order.

Prefer an interactive version? Open the web troubleshooter (`web/index.html`) or use the `hplc-ts` command-line tool.

<a id="pressure"></a>

## Pressure, flow & leaks

High, low or unstable system pressure, leaks and pumps that will not deliver solvent.

| Symptom | Most likely causes |
|---|---|
| [Leaks or leak-sensor alarm](symptoms/leaks.md) | Loose, overtightened or mismatched fitting; Worn piston seals or a seal-wash problem |
| [Pressure fluctuating or cycling](symptoms/pressure-fluctuation.md) | Air bubble in a pump head; Dirty or sticking check valve |
| [Pressure gradually increasing over injections or days](symptoms/pressure-rising-over-time.md) | Particles collecting on the in-line filter, guard column or column inlet frit; Sample matrix accumulating in the column |
| [Pump will not prime or deliver solvent](symptoms/pump-not-priming.md) | Air trapped in the pump head (air lock); Empty reservoir or inlet tube out of the solvent |
| [System pressure higher than normal](symptoms/high-pressure.md) | Blocked in-line filter, guard column or column inlet frit |
| [System pressure lower than normal or zero](symptoms/low-pressure.md) | Leak in the high-pressure flow path; Air bubble trapped in a pump head |

<a id="baseline"></a>

## Baseline & detector

Noise, drift, spikes, negative peaks and UV/DAD detector performance problems.

| Symptom | Most likely causes |
|---|---|
| [Baseline drift in isocratic runs](symptoms/baseline-drift.md) | Changes in column, mobile-phase or flow-cell temperature; Column not fully equilibrated with the mobile phase |
| [Baseline rise, drift or humps during gradient runs](symptoms/gradient-baseline-drift.md) | Solvents A and B absorb differently at the detection wavelength; Impurities in the mobile phase concentrated on the column at low %B |
| [Irregular (random) baseline noise](symptoms/baseline-noise-irregular.md) | Air bubbles in the detector flow cell; Ageing lamp with low energy |
| [Low lamp energy or failed intensity test (UV/DAD)](symptoms/lamp-energy-low.md) | Lamp at or near the end of its life; Dirty or damaged flow-cell windows |
| [Negative peaks or baseline dips](symptoms/negative-peaks.md) | Sample diluent absorbs less than the mobile phase |
| [Regular (periodic) baseline noise](symptoms/baseline-noise-regular.md) | Air bubble trapped in a pump head; Sticking or leaking check valve; Incomplete mixing of online-blended solvents |
| [Spikes on the baseline](symptoms/baseline-spikes.md) | Gas bubbles passing through the flow cell |
| [Wavelength accuracy check fails (UV/DAD)](symptoms/wavelength-accuracy-failure.md) | Lamp and optics not stable at the time of the test |

<a id="peak-shape"></a>

## Peak shape

Tailing, fronting, split, broad and flat-topped peaks.

| Symptom | Most likely causes |
|---|---|
| [Broad peaks or low efficiency](symptoms/broad-peaks.md) | Extra-column volume from tubing, fittings or flow cell; Column has lost efficiency through use |
| [Flat-topped (clipped) peaks](symptoms/flat-topped-peaks.md) | Signal above the detector's linear range; Sample or standard more concentrated than intended |
| [Peak fronting](symptoms/peak-fronting.md) | Sample dissolved in a solvent stronger than the mobile phase; Injection volume too large for the column |
| [Peak tailing](symptoms/peak-tailing.md) | Secondary interactions between basic analytes and residual silanols; Mobile phase pH close to the analyte pKa, or prepared incorrectly |
| [Split, doubled or shouldered peaks](symptoms/split-peaks.md) | Partially blocked column inlet frit, guard column or in-line filter; Void or channel at the column inlet; Sample solvent much stronger than, or immiscible with, the mobile phase |

<a id="retention"></a>

## Retention time

Drifting, scattering or shifted retention times, including gradient method transfer.

| Symptom | Most likely causes |
|---|---|
| [Gradient method behaves differently on another instrument](symptoms/method-transfer-retention-change.md) | Different dwell (gradient delay) volume |
| [Retention times drifting gradually](symptoms/retention-time-drift.md) | Column temperature not controlled, or following the room temperature; Mobile phase composition changing by evaporation of the organic solvent or volatile additives; Column not fully equilibrated with the mobile phase |
| [Retention times scattering from run to run](symptoms/retention-time-variable.md) | Air bubbles in a pump head; Sticking or dirty check valve; Insufficient or inconsistent re-equilibration between gradient runs |
| [Sudden shift in retention times (all peaks)](symptoms/retention-time-shift.md) | New mobile phase batch prepared incorrectly; Different, wrong or replaced column installed |

<a id="separation"></a>

## Resolution, selectivity & column life

Loss of resolution, changes in elution order, column-to-column differences and short column lifetime.

| Symptom | Most likely causes |
|---|---|
| [Changed selectivity or elution order](symptoms/selectivity-change.md) | Mobile phase pH different from the method; Organic solvent type or ratio wrong |
| [Column performance degrades quickly](symptoms/short-column-lifetime.md) | Silica dissolving in an alkaline mobile phase; Contamination from samples without enough clean-up or a guard column |
| [Loss of resolution](symptoms/loss-of-resolution.md) | Column performance has deteriorated with use; Mobile phase composition or buffer prepared incorrectly; Mobile phase pH different from the method |
| [New column of the same type separates differently](symptoms/new-column-different-separation.md) | Normal lot-to-lot variability of the stationary phase; A different brand within the same USP L-category |

<a id="response"></a>

## Response, precision & calibration

Missing, small or large peaks, poor injection precision, response drift and non-linear calibration.

| Symptom | Most likely causes |
|---|---|
| [No peaks detected](symptoms/no-peaks.md) | Nothing injected (empty or wrong vial, needle not reaching the liquid, blocked needle, air drawn); Detector lamp off, failed or not ready |
| [Non-linear calibration or poor linearity](symptoms/nonlinear-calibration.md) | Detector response outside its linear range at the top standards |
| [Peak areas higher than expected](symptoms/high-response.md) | Diluent evaporating from vials, concentrating the solution |
| [Peak areas or heights lower than expected](symptoms/low-response.md) | Less sample injected than set (partial or short injection); Weighing, dilution or dissolution error in the sample preparation |
| [Poor injection precision (high area %RSD)](symptoms/poor-area-precision.md) | Air in the metering syringe, sample loop or autosampler flush lines |
| [Response drifting through a sequence (bracketing standards fail)](symptoms/response-drift-in-sequence.md) | Diluent evaporating from vials during the sequence; Analyte degrading, adsorbing or precipitating in solution |

<a id="contamination"></a>

## Ghost peaks & carryover

Unexpected peaks in blanks or samples, carryover and late eluters from previous injections.

| Symptom | Most likely causes |
|---|---|
| [Carryover](symptoms/carryover.md) | Inadequate needle wash |
| [Ghost or unexpected peaks](symptoms/ghost-peaks.md) | Contaminants in the mobile phase concentrated on the column; Extractables from the diluent, glassware, vials, septa or syringe filters; Carryover or late eluters from earlier injections |
| [Late-eluting peaks from previous injections](symptoms/late-eluting-peaks.md) | Run time too short to elute every compound in an isocratic method; Gradient ends before strongly retained compounds are eluted |

<a id="sst"></a>

## System suitability failures (GMP)

What to do when a system suitability criterion fails in a regulated QC laboratory.

| Symptom | Most likely causes |
|---|---|
| [SST failure: plate count](symptoms/sst-plate-count-failure.md) | Column aging or contamination |
| [SST failure: replicate-injection %RSD](symptoms/sst-rsd-failure.md) | Air in the syringe, sample loop or needle line |
| [SST failure: resolution](symptoms/sst-resolution-failure.md) | Column aging with loss of efficiency or bonded phase; Mobile phase composition, pH or additive prepared incorrectly |
| [SST failure: signal-to-noise (sensitivity)](symptoms/sst-sn-failure.md) | Sensitivity solution diluted, stored or prepared incorrectly; Aging UV lamp with low light energy |
| [SST failure: tailing (symmetry) factor](symptoms/sst-tailing-failure.md) | Column aging, contamination or loss of end-capping; Mobile phase pH or buffer concentration prepared incorrectly |

## Procedures

- [Check UV/DAD detector performance](procedures/detector-performance-checks.md)
- [Clean or replace check valves](procedures/check-valve-service.md)
- [Clean, regenerate and store reversed-phase columns](procedures/column-cleaning-and-storage.md)
- [Laboratory investigation checklist for SST failures and OOS results](procedures/lab-investigation-checklist.md)
- [Locate a pressure restriction](procedures/isolate-blockage.md)
- [Make and check fittings and connection tubing](procedures/fittings-and-tubing.md)
- [Measure gradient dwell volume](procedures/dwell-volume-measurement.md)
- [Prepare mobile phases and buffers](procedures/mobile-phase-preparation.md)
- [Purge and prime the pump](procedures/pump-purge-and-prime.md)
- [Systematic troubleshooting approach](procedures/systematic-approach.md)
- [Test autosampler precision and carryover](procedures/injector-precision-and-carryover-test.md)
- [Verify pump flow-rate accuracy](procedures/flow-rate-verification.md)

## More

- [Glossary](glossary.md)
- [References](references.md)


---

<sub>Generated from the YAML knowledge base by `hplc-ts build` - edit the YAML in `kb/`, not this file. Content licensed under CC BY 4.0. Not a substitute for your SOPs, validated methods or the instrument manufacturer's instructions.</sub>
