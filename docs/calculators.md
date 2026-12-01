# Calculators and the rules behind them

The calculators in the web app (`web/calculators.js`) and the CLI
(`hplc_troubleshooter/calculators.py`) implement the equations of the
harmonized chromatography chapters **USP <621>** and **Ph. Eur. 2.2.46**. Both
implementations are tested against the same hand-calculated values in
[`tests/vectors/calculators.json`](../tests/vectors/calculators.json).

> Use these tools for troubleshooting, training and quick checks. Results used
> for GMP decisions come from your validated chromatography data system and the
> requirements of the monograph or validated procedure, which take precedence
> over the general chapter.

## System suitability

| Quantity | Equation | CLI |
|---|---|---|
| Plate number | N = 5.54 × (tR / wh)², wh = width at half height | `hplc-ts calc plates --tr 6.52 --wh 0.11` |
| Symmetry (tailing) factor | As = W0.05 / 2d, both measured at 5% of the peak height | `hplc-ts calc tailing --w005 0.21 --d 0.09` |
| Resolution | Rs = 1.18 × (tR2 − tR1) / (wh1 + wh2) | `hplc-ts calc resolution --tr1 8.1 --tr2 8.62 --wh1 0.12 --wh2 0.13` |
| Retention factor | k = (tR − t0) / t0 | `hplc-ts calc k --tr 8.1 --t0 1.2` |
| Separation factor | α = k2 / k1 | `hplc-ts calc alpha --tr1 8.1 --tr2 8.62 --t0 1.2` |
| Signal-to-noise | S/N = 2H / h | `hplc-ts calc sn --height 0.85 --noise 0.12` |
| Peak-to-valley | p/v = Hp / Hv | `hplc-ts calc pv --hp 4.2 --hv 1.1` |
| %RSD | 100 × s / mean (s with n − 1) | `hplc-ts calc rsd 1002.4 998.7 1001.3` |

Notes:

- **Half-height only.** The harmonized text uses the half-height equations for
  N and Rs. Tangent-width versions (N = 16 (tR/W)², Rs = 2 Δt / (W1 + W2)) are
  offered by the CLI for comparison with older methods and data-system settings.
  A data system set to a different equation is a classic cause of
  "unexplained" system suitability failures.
- **Symmetry factor range.** When the monograph gives no limit, Ph. Eur. 2.2.46
  applies a default range of 0.8–1.8 to the peak used for quantification. USP
  postponed its corresponding *Peak Symmetry* and *System Sensitivity*
  subsections several times, most recently (Revision Bulletin official
  1 December 2024) to 1 June 2026, the targeted official date of a revised text
  proposed in Pharmacopeial Forum 51(2). That proposal limits Peak Symmetry to
  assays and organic-impurity tests and System Sensitivity to impurity tests
  with a reporting threshold. Check the current USP–NF for the official wording.
- **S/N noise window.** The noise h is the peak-to-peak range of the baseline
  in a blank injection, measured over at least 5 times the peak width at half
  height around the place where the peak elutes. The text that became official
  in December 2022 asked for 20 times; USP (2023) and Ph. Eur. Supplement 11.3
  (implemented 1 January 2024) returned to "at least 5 times".
- **System sensitivity** (where it applies): the limit of quantification
  (S/N = 10) must be equal to or lower than the reporting threshold.

### System repeatability (maximum permitted %RSD)

For the assay of an active substance or excipient whose pure form is 100%, when
the monograph gives no repeatability requirement:

%RSDmax = K × B × √n / t90%,n−1

- K = 0.349, from (0.6 / √2) × (t90%,5 / √6)
- B = upper content limit in the monograph definition minus 100 (98.0–102.0% → B = 2.0)
- n = number of replicate injections of the reference solution, 3–6
- t90%,n−1 = two-sided Student's t at 90% probability with n − 1 degrees of freedom

| B | n = 3 | n = 4 | n = 5 | n = 6 |
|---|---|---|---|---|
| 2.0 | 0.41 | 0.59 | 0.73 | 0.85 |
| 2.5 | 0.52 | 0.74 | 0.92 | 1.06 |
| 3.0 | 0.62 | 0.89 | 1.10 | 1.27 |

`hplc-ts calc rsd-limit --b 2.0 --n 6` → 0.85%. USP additionally specifies the
number of replicate injections when a monograph states an RSD limit
(5 injections for limits of 2.0% or less, 6 for limits above 2.0%).

## Changing the column: allowed adjustments

```
hplc-ts adjust --from 250x4.6x5 --to 150x4.6x3 --flow 1.0 --injection 20 --timetable 0,2,20,25
hplc-ts adjust --rules
```

| Quantity | Equation |
|---|---|
| L/dp change | (L2/dp2) / (L1/dp1) − 1, allowed −25% to +50% |
| Flow rate | F2 = F1 × (dc2² × dp1) / (dc1² × dp2) |
| Injection volume | Vinj2 = Vinj1 × (L2 × dc2²) / (L1 × dc1²) |
| Gradient segment time | tG2 = tG1 × (F1 / F2) × (L2 × dc2²) / (L1 × dc1²) |
| Dwell-volume correction | tc = t − (D − D0) / F, when the monograph states D0 |
| Dwell volume (measured) | D = (t0.5 − 0.5 tG) × F |
| Column void volume (approx.) | Vm ≈ ε × π × (dc/2)² × L, with ε ≈ 0.65 for fully porous particles |

Summary of the allowed adjustments, in our own words:

| Parameter | Isocratic | Gradient |
|---|---|---|
| Stationary phase | Same chemistry; totally porous → superficially porous allowed under conditions | Same |
| Length and particle size | L/dp −25% to +50%, or N −25% to +50% | L/dp −25% to +50%; for superficially porous particles (tR/wh)² −25% to +50% |
| Internal diameter | May be adjusted, also without a change of particle size or length | Same |
| Flow rate | Scale for column changes, then a further ±50%; ±50% without a column change | Scale for column changes only |
| Injection volume | Scale for column changes; may also be varied if system suitability is met | Same |
| Column temperature | ±10 °C | ±5 °C |
| pH of aqueous component | ±0.2 units | ±0.2 units |
| Buffer salt concentration | ±10% | ±10% |
| Mobile phase composition | Minor components ±30% relative, no component more than ±10% absolute | ±30%/±10% rule does not apply; conditions in the chapter |
| Detector wavelength | No change | No change |

All adjustments require system suitability to be met, and several adjustments
together can have a cumulative effect. The harmonized 2022 text read "in absence
of a change in particle size and/or length, the internal diameter may be
adjusted"; USP reworded it in a Revision Bulletin (official 1 December 2024) to
"may be adjusted even in the absence of a change in particle size and/or
length". When the internal diameter shrinks, check extra-column volume, detector
cell volume and data rate, which matter more on small columns.

## Sources

- USP <621> Chromatography, harmonized Stage 4 text:
  <https://www.usp.org/sites/default/files/usp/document/harmonization/gen-chapter/harmonization-november-2021-m99380.pdf>
- Ph. Eur. 2.2.46 Chromatographic separation techniques (EDQM).
- Always check the current official USP–NF and Ph. Eur. editions; the
  individual monograph takes precedence over the general chapter.
