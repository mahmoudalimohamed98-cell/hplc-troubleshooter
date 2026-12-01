"""System-suitability and method-adjustment calculations.

Equations follow the harmonized chromatography chapters USP <621> and
Ph. Eur. 2.2.46. All functions are pure: they take plain numbers and raise
``ValueError`` for impossible input. Times and peak widths only need to be in
the same unit (for example all in minutes).

These calculators support troubleshooting and training. For GMP decisions use
your validated chromatography data system and the procedure's own requirements.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass
from statistics import mean, stdev
from typing import Dict, List, Optional, Sequence

# --------------------------------------------------------------------------- helpers


def _check_positive(**values: float) -> None:
    for name, value in values.items():
        if not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
            raise ValueError(f"{name} must be a positive number, got {value!r}")


def _check_peak_order(tr1: float, tr2: float) -> None:
    if tr2 <= tr1:
        raise ValueError("tr2 must be greater than tr1 (enter the later peak as peak 2)")


# --------------------------------------------------------------------------- system suitability


def plate_number(retention_time: float, width_half_height: float) -> float:
    """Plate number from the peak width at half height: N = 5.54 × (tR / wh)²."""
    _check_positive(retention_time=retention_time, width_half_height=width_half_height)
    return 5.54 * (retention_time / width_half_height) ** 2


def plate_number_tangent(retention_time: float, base_width: float) -> float:
    """Plate number from the tangent (baseline) width: N = 16 × (tR / W)².

    Not part of the harmonized USP <621> / Ph. Eur. 2.2.46 text (which uses the
    half-height equation); useful when comparing with older methods or data
    system settings.
    """
    _check_positive(retention_time=retention_time, base_width=base_width)
    return 16.0 * (retention_time / base_width) ** 2


def symmetry_factor(width_5_percent: float, front_half_width: float) -> float:
    """Symmetry factor (USP tailing factor): As = W0.05 / (2 × d).

    ``width_5_percent`` is the peak width at 5% of the peak height and
    ``front_half_width`` (d, called f in older USP text) is the distance from the
    leading edge to the perpendicular dropped from the peak maximum, also at 5%
    of the height. As = 1 for a symmetrical peak, > 1 tailing, < 1 fronting.
    """
    _check_positive(width_5_percent=width_5_percent, front_half_width=front_half_width)
    if front_half_width >= width_5_percent:
        raise ValueError("front_half_width (d) must be smaller than the total width at 5% height")
    return width_5_percent / (2.0 * front_half_width)


def resolution(tr1: float, tr2: float, wh1: float, wh2: float) -> float:
    """Resolution from widths at half height: Rs = 1.18 × (tR2 − tR1) / (wh1 + wh2)."""
    _check_positive(tr1=tr1, tr2=tr2, wh1=wh1, wh2=wh2)
    _check_peak_order(tr1, tr2)
    return 1.18 * (tr2 - tr1) / (wh1 + wh2)


def resolution_tangent(tr1: float, tr2: float, w1: float, w2: float) -> float:
    """Resolution from tangent (baseline) widths: Rs = 2 × (tR2 − tR1) / (W1 + W2).

    Not part of the harmonized USP <621> / Ph. Eur. 2.2.46 text (half-height
    equation only); provided for comparison with older methods.
    """
    _check_positive(tr1=tr1, tr2=tr2, w1=w1, w2=w2)
    _check_peak_order(tr1, tr2)
    return 2.0 * (tr2 - tr1) / (w1 + w2)


def retention_factor(retention_time: float, dead_time: float) -> float:
    """Retention factor (capacity factor): k = (tR − tM) / tM."""
    _check_positive(retention_time=retention_time, dead_time=dead_time)
    if retention_time < dead_time:
        raise ValueError("retention time cannot be shorter than the dead time")
    return (retention_time - dead_time) / dead_time


def separation_factor(tr1: float, tr2: float, dead_time: float) -> float:
    """Separation factor (selectivity): α = k2 / k1, with peak 2 eluting later."""
    k1 = retention_factor(tr1, dead_time)
    k2 = retention_factor(tr2, dead_time)
    if k1 <= 0:
        raise ValueError("peak 1 must be retained (tr1 greater than the dead time)")
    if k2 < k1:
        raise ValueError("tr2 must be greater than or equal to tr1")
    return k2 / k1


def signal_to_noise(peak_height: float, noise_range: float) -> float:
    """Signal-to-noise ratio: S/N = 2H / h.

    H is the peak height measured from the extrapolated baseline; h is the
    peak-to-peak range of the background noise in a blank injection, measured
    over the window the pharmacopoeia prescribes around the peak's position.
    """
    _check_positive(peak_height=peak_height, noise_range=noise_range)
    return 2.0 * peak_height / noise_range


def peak_to_valley(peak_height: float, valley_height: float) -> float:
    """Peak-to-valley ratio: p/v = Hp / Hv (minor peak height over valley height)."""
    _check_positive(peak_height=peak_height, valley_height=valley_height)
    return peak_height / valley_height


def rsd_percent(values: Sequence[float]) -> float:
    """Relative standard deviation in percent (sample standard deviation, n − 1)."""
    data = [float(v) for v in values]
    if len(data) < 2:
        raise ValueError("at least two values are needed")
    if not all(math.isfinite(v) for v in data):
        raise ValueError("values must be finite numbers")
    average = mean(data)
    if average == 0:
        raise ValueError("the mean is zero, %RSD is undefined")
    return 100.0 * stdev(data) / abs(average)


# Two-sided 90% Student t values for n - 1 degrees of freedom (n = 3 to 6).
T90_TWO_SIDED: Dict[int, float] = {2: 2.9200, 3: 2.3534, 4: 2.1318, 5: 2.0150}
RSD_K = 0.349  # K = (0.6 / sqrt(2)) × (t90%,5 / sqrt(6))


def max_permitted_rsd(b: float, n: int) -> float:
    """Maximum permitted %RSD for replicate injections (system repeatability).

    %RSDmax = K × B × √n / t90%,n−1 with K = 0.349, where B is the upper limit of
    the content in the monograph definition minus 100 (e.g., 102.0% gives B = 2.0)
    and n is the number of replicate injections of the reference solution (3–6).
    """
    _check_positive(b=b)
    if int(n) != n or n not in (3, 4, 5, 6):
        raise ValueError("n (number of replicate injections) must be 3, 4, 5 or 6")
    n = int(n)
    return RSD_K * b * math.sqrt(n) / T90_TWO_SIDED[n - 1]


# --------------------------------------------------------------------------- column geometry


@dataclass(frozen=True)
class Column:
    """Column dimensions: length and internal diameter in mm, particle size in µm."""

    length_mm: float
    diameter_mm: float
    particle_um: float

    def __post_init__(self) -> None:
        _check_positive(length_mm=self.length_mm, diameter_mm=self.diameter_mm, particle_um=self.particle_um)

    @property
    def l_over_dp(self) -> float:
        """L/dp with L in µm, i.e. the length expressed in particle diameters."""
        return self.length_mm * 1000.0 / self.particle_um

    def __str__(self) -> str:
        return f"{self.length_mm:g} × {self.diameter_mm:g} mm, {self.particle_um:g} µm"


_COLUMN_RE = re.compile(r"^\s*([\d.]+)\s*[x×*]\s*([\d.]+)\s*(?:mm)?\s*[x×*,]?\s*([\d.]+)\s*(?:µm|um)?\s*$", re.I)


def parse_column(text: str) -> Column:
    """Parse '250x4.6x5' or '250 × 4.6 mm, 5 µm' into a :class:`Column`."""
    match = _COLUMN_RE.match(text)
    if not match:
        raise ValueError(f"cannot read column '{text}' - use LENGTHxDIAMETERxPARTICLE, e.g. 250x4.6x5")
    length, diameter, particle = (float(g) for g in match.groups())
    return Column(length, diameter, particle)


def column_void_volume(length_mm: float, diameter_mm: float, total_porosity: float = 0.65) -> float:
    """Approximate column void (dead) volume in mL: Vm ≈ ε × π × (dc/2)² × L.

    A total porosity of about 0.65 is typical for fully porous particles.
    """
    _check_positive(length_mm=length_mm, diameter_mm=diameter_mm, total_porosity=total_porosity)
    if total_porosity >= 1:
        raise ValueError("total_porosity must be below 1")
    return total_porosity * math.pi * (diameter_mm / 2.0) ** 2 * length_mm / 1000.0


# --------------------------------------------------------------------------- allowed adjustments
# Limits of the harmonized USP <621> / Ph. Eur. 2.2.46 (see docs/calculators.md).

LP_LOWER_PERCENT = -25.0
LP_UPPER_PERCENT = 50.0


def lp_change_percent(original: Column, new: Column) -> float:
    """Percentage change of L/dp between two columns."""
    return (new.l_over_dp / original.l_over_dp - 1.0) * 100.0


def lp_within_limits(original: Column, new: Column) -> bool:
    """Whether the L/dp change is within the allowed -25% to +50%."""
    change = lp_change_percent(original, new)
    # small tolerance so that exactly -25% / +50% count as within limits
    return LP_LOWER_PERCENT - 1e-9 <= change <= LP_UPPER_PERCENT + 1e-9


def adjusted_flow_rate(flow: float, original: Column, new: Column) -> float:
    """Flow rate for a new column: F2 = F1 × (dc2² × dp1) / (dc1² × dp2)."""
    _check_positive(flow=flow)
    return flow * (new.diameter_mm ** 2 * original.particle_um) / (original.diameter_mm ** 2 * new.particle_um)


def _volume_factor(column: Column) -> float:
    """L × dc², proportional to the column volume."""
    return column.length_mm * column.diameter_mm ** 2


def adjusted_injection_volume(volume: float, original: Column, new: Column) -> float:
    """Injection volume for a new column: Vinj2 = Vinj1 × (L2 × dc2²) / (L1 × dc1²)."""
    _check_positive(volume=volume)
    return volume * _volume_factor(new) / _volume_factor(original)


def adjusted_gradient_time(time: float, flow1: float, flow2: float, original: Column, new: Column) -> float:
    """Duration of a gradient segment: tG2 = tG1 × (F1 / F2) × (L2 × dc2²) / (L1 × dc1²).

    Zero-length segments stay zero.
    """
    if time == 0:
        return 0.0
    _check_positive(time=time, flow1=flow1, flow2=flow2)
    return time * (flow1 / flow2) * _volume_factor(new) / _volume_factor(original)


def scale_method(
    original: Column,
    new: Column,
    flow: float,
    injection_volume: Optional[float] = None,
    gradient_times: Optional[Sequence[float]] = None,
    new_flow: Optional[float] = None,
    gradient: bool = False,
) -> Dict[str, object]:
    """Translate a method to new column dimensions.

    ``gradient_times`` are the durations of each gradient segment (not the
    timetable times). ``new_flow`` overrides the calculated flow rate, e.g. when
    a further permitted flow adjustment is applied; gradient times then follow
    the flow actually used. A further change of up to ±50% of the scaled flow is
    allowed for isocratic methods only, so ``gradient=True`` (also implied by
    ``gradient_times``) marks any override as outside the allowed adjustments.
    """
    scaled_flow = adjusted_flow_rate(flow, original, new)
    used_flow = new_flow if new_flow is not None else scaled_flow
    within_limits = lp_within_limits(original, new)
    gradient = gradient or gradient_times is not None
    notes: List[str] = []
    if not within_limits:
        notes.append("L/dp change is outside -25% to +50%; this is not an allowed adjustment.")
    flow_change = (used_flow / scaled_flow - 1.0) * 100.0
    overridden = new_flow is not None and not math.isclose(new_flow, scaled_flow)
    if overridden and gradient:
        flow_ok = False
        notes.append(
            "Gradient method: a flow different from the scaled value is not an allowed adjustment, "
            "and gradient times were rescaled to the flow you entered."
        )
    elif overridden:
        flow_ok = abs(flow_change) <= 50.0 + 1e-9
        notes.append(
            f"Flow is {flow_change:+.1f}% from the scaled value; "
            + ("within the further ±50% allowed for isocratic methods." if flow_ok
               else "outside the further ±50% allowed for isocratic methods.")
        )
    else:
        flow_ok = True
    result: Dict[str, object] = {
        "original_column": str(original),
        "new_column": str(new),
        "l_over_dp_original": original.l_over_dp,
        "l_over_dp_new": new.l_over_dp,
        "l_over_dp_change_percent": lp_change_percent(original, new),
        "l_over_dp_within_limits": within_limits,
        "flow_rate_calculated": scaled_flow,
        "flow_rate_used": used_flow,
        "flow_change_percent": flow_change,
        "flow_within_limits": flow_ok,
        "notes": notes,
    }
    if injection_volume is not None:
        result["injection_volume"] = adjusted_injection_volume(injection_volume, original, new)
    if gradient_times is not None:
        result["gradient_times"] = [adjusted_gradient_time(t, flow, used_flow, original, new) for t in gradient_times]
    return result


def timetable_to_segments(times: Sequence[float]) -> List[float]:
    """Convert timetable times (0, 2, 20, 25) into segment durations (2, 18, 5)."""
    values = [float(t) for t in times]
    if any(b < a for a, b in zip(values, values[1:])):
        raise ValueError("timetable times must increase")
    return [b - a for a, b in zip(values, values[1:])]


def segments_to_timetable(segments: Sequence[float], start: float = 0.0) -> List[float]:
    """Inverse of :func:`timetable_to_segments`: segment durations back to timetable times."""
    times = [start]
    for duration in segments:
        times.append(times[-1] + duration)
    return times


# --------------------------------------------------------------------------- reference table
# Allowed adjustments of chromatographic conditions for liquid chromatography,
# summarized in our own words from the harmonized USP <621> / Ph. Eur. 2.2.46
# text. Always check the current official chapter and the individual monograph,
# which can override these defaults. All adjustments require system suitability
# to be met; several adjustments together can have a cumulative effect.

ADJUSTMENT_RULES: List[Dict[str, str]] = [
    {
        "parameter": "Stationary phase",
        "isocratic": "No change of the chemistry (e.g., C18 stays C18). A change from totally porous to superficially porous particles is allowed if the conditions below are met.",
        "gradient": "Same as isocratic.",
    },
    {
        "parameter": "Column length (L) and particle size (dp)",
        "isocratic": "L/dp within −25% to +50% of the prescribed ratio; alternatively (e.g., for superficially porous particles) plate number N within −25% to +50% of the prescribed column.",
        "gradient": "L/dp within −25% to +50%; for superficially porous particles, (tR/wh)² within −25% to +50%.",
    },
    {
        "parameter": "Column internal diameter",
        "isocratic": "May be adjusted, also without a change of particle size or length (USP wording revised 1 December 2024); scale the flow rate and injection volume.",
        "gradient": "Same as isocratic.",
    },
    {
        "parameter": "Flow rate",
        "isocratic": "Scale for column changes with F2 = F1 × (dc2² × dp1)/(dc1² × dp2); a further ±50% is then permitted. Without a column change, ±50%.",
        "gradient": "Scale with the same equation only; no additional change.",
    },
    {
        "parameter": "Injection volume",
        "isocratic": "Scale for column changes with Vinj2 = Vinj1 × (L2 × dc2²)/(L1 × dc1²); may also be varied without a column change if system suitability is met.",
        "gradient": "Same as isocratic.",
    },
    {
        "parameter": "Column temperature",
        "isocratic": "±10 °C where the operating temperature is specified.",
        "gradient": "±5 °C where the operating temperature is specified.",
    },
    {
        "parameter": "pH of the aqueous component",
        "isocratic": "±0.2 pH units.",
        "gradient": "±0.2 pH units.",
    },
    {
        "parameter": "Buffer salt concentration",
        "isocratic": "±10%.",
        "gradient": "±10%.",
    },
    {
        "parameter": "Mobile phase composition",
        "isocratic": "Minor components may change by ±30% relative, but no component by more than ±10% absolute.",
        "gradient": "The ±30%/±10% rule does not apply; minor changes are acceptable only if system suitability is met and the conditions in the chapter (e.g., principal peaks within ±15% of their retention times) are fulfilled.",
    },
    {
        "parameter": "Gradient program",
        "isocratic": "Not applicable.",
        "gradient": "Scale each segment with tG2 = tG1 × (F1/F2) × (L2 × dc2²)/(L1 × dc1²); correct timetable times for a different dwell volume with tc = t − (D − D0)/F when the monograph states D0.",
    },
    {
        "parameter": "Detector wavelength",
        "isocratic": "No change permitted.",
        "gradient": "No change permitted.",
    },
]
