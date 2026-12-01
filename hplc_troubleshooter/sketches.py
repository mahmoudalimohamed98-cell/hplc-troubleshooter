"""Schematic illustrations of symptoms, rendered as small SVG images.

The sketches are deliberately stylised: they show the *shape* of a problem
(a tailing peak, a cycling pressure trace) rather than real data. Lines use
``currentColor`` so the images follow the light/dark theme of the page that
embeds them; a dashed line shows the normal ("good") reference where useful.
"""

from __future__ import annotations

import math
import random
from typing import Callable, Dict, List, Optional, Sequence, Tuple

W, H = 240, 96          # viewBox size
PAD = 8
Series = List[Tuple[float, float]]
# (series with their style "line", "ref" or "accent", y range or None for automatic, label)
Sketch = Tuple[List[Tuple[Series, str]], Optional[Tuple[float, float]], str]

# ------------------------------------------------------------------ primitives


def _gauss(x: float, mu: float, sigma: float, height: float = 1.0) -> float:
    return height * math.exp(-0.5 * ((x - mu) / sigma) ** 2)


def _tailed(x: float, mu: float, sigma: float, tau: float, height: float = 1.0) -> float:
    """Gaussian convolved with an exponential decay (exponentially modified Gaussian),
    normalised to the requested height. ``tau`` < 0 gives a fronting peak."""
    if tau == 0:
        return _gauss(x, mu, sigma, height)
    sign = 1 if tau > 0 else -1
    t = abs(tau)
    z = sign * (x - mu)

    def emg(u: float) -> float:
        arg = (sigma / t - u / sigma) / math.sqrt(2)
        return math.exp(0.5 * (sigma / t) ** 2 - u / t) * math.erfc(arg)

    peak = max(emg(u / 50.0) for u in range(-200, 400))
    return height * emg(z) / peak


def _sample(fn: Callable[[float], float], n: int = 160) -> Series:
    return [(i / (n - 1), fn(i / (n - 1))) for i in range(n)]


def _path(points: Series, y_min: float, y_max: float) -> str:
    span = (y_max - y_min) or 1.0
    coords = []
    for x, y in points:
        px = PAD + x * (W - 2 * PAD)
        py = H - PAD - (y - y_min) / span * (H - 2 * PAD)
        coords.append(f"{px:.1f},{py:.1f}")
    return "M" + " L".join(coords)


def _svg(
    series: Sequence[Tuple[Series, str]],
    y_range: Optional[Tuple[float, float]] = None,
    label: str = "",
    extras: str = "",
    stroke: str = "currentColor",
    accent: str = "var(--sketch-accent, #c2410c)",
) -> str:
    ys = [y for pts, _ in series for _, y in pts]
    y_min, y_max = y_range if y_range else (min(ys), max(ys))
    pad = (y_max - y_min) * 0.06
    y_min, y_max = y_min - pad, y_max + pad
    paths = []
    for pts, style in series:
        colour = accent if style == "accent" else stroke
        attrs = 'stroke-dasharray="4 3" opacity="0.45"' if style == "ref" else ""
        paths.append(
            f'<path d="{_path(pts, y_min, y_max)}" fill="none" stroke="{colour}" '
            f'stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" {attrs}/>'
        )
    axis = (
        f'<path d="M{PAD},{PAD} L{PAD},{H - PAD} L{W - PAD},{H - PAD}" fill="none" '
        f'stroke="{stroke}" stroke-width="1" opacity="0.25"/>'
    )
    title = f"<title>{label}</title>" if label else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="{label}" class="sketch">{title}{axis}{"".join(paths)}{extras}</svg>'
    )


def _baseline_noise(seed: int, amp: float) -> Callable[[float], float]:
    rng = random.Random(seed)
    values = [rng.uniform(-amp, amp) for _ in range(241)]
    return lambda x: values[min(int(x * 240), 240)]


# ------------------------------------------------------------------ sketches
# Each builder returns a Sketch: (series, y_range or None, label).


def _normal():
    return [(_sample(lambda x: _gauss(x, 0.5, 0.035)), "line")], None, "Normal symmetrical peak"


def _tailing():
    return (
        [
            (_sample(lambda x: _gauss(x, 0.42, 0.03)), "ref"),
            (_sample(lambda x: _tailed(x, 0.42, 0.028, 0.07)), "line"),
        ],
        None,
        "Tailing peak compared with a symmetrical peak",
    )


def _fronting():
    return (
        [
            (_sample(lambda x: _gauss(x, 0.58, 0.03)), "ref"),
            (_sample(lambda x: _tailed(x, 0.58, 0.028, -0.07)), "line"),
        ],
        None,
        "Fronting peak compared with a symmetrical peak",
    )


def _split():
    return (
        [(_sample(lambda x: _gauss(x, 0.46, 0.028) + _gauss(x, 0.54, 0.028, 0.75)), "line")],
        None,
        "Split or shouldered peak",
    )


def _broad():
    return (
        [
            (_sample(lambda x: _gauss(x, 0.5, 0.03)), "ref"),
            (_sample(lambda x: _gauss(x, 0.5, 0.075, 0.45)), "line"),
        ],
        (0, 1),
        "Broad peak compared with a sharp peak",
    )


def _flat_top():
    return (
        [
            (_sample(lambda x: _gauss(x, 0.5, 0.06, 1.6)), "ref"),
            (_sample(lambda x: min(_gauss(x, 0.5, 0.06, 1.6), 1.0)), "line"),
        ],
        (0, 1.6),
        "Flat-topped (clipped) peak",
    )


def _noise_regular():
    return (
        [(_sample(lambda x: 0.12 * math.sin(x * 2 * math.pi * 14) + _gauss(x, 0.6, 0.03, 0.9)), "line")],
        (-0.3, 1),
        "Regular, periodic baseline noise",
    )


def _noise_irregular():
    noise = _baseline_noise(7, 0.16)
    return (
        [(_sample(lambda x: noise(x) + _gauss(x, 0.6, 0.03, 0.9)), "line")],
        (-0.3, 1),
        "Irregular, random baseline noise",
    )


def _drift():
    return (
        [
            (_sample(lambda x: 0.0), "ref"),
            (_sample(lambda x: 0.45 * x + _gauss(x, 0.3, 0.025, 0.5) + _gauss(x, 0.7, 0.025, 0.5)), "line"),
        ],
        (-0.1, 1),
        "Drifting baseline",
    )


def _gradient_drift():
    return (
        [
            (
                _sample(
                    lambda x: 0.35 / (1 + math.exp(-(x - 0.55) * 12))
                    + _gauss(x, 0.72, 0.08, 0.12)
                    + _gauss(x, 0.25, 0.02, 0.6)
                    + _gauss(x, 0.45, 0.02, 0.5)
                ),
                "line",
            )
        ],
        (-0.1, 1),
        "Baseline rise and hump during a gradient",
    )


def _spikes():
    def fn(x: float) -> float:
        y = _gauss(x, 0.5, 0.03, 0.6)
        for pos, h in ((0.18, 0.8), (0.36, -0.5), (0.78, 0.9)):
            if abs(x - pos) < 0.003:
                y += h
        return y

    return [(_sample(fn, 600), "line")], (-0.6, 1), "Sharp spikes on the baseline"


def _negative():
    return (
        [(_sample(lambda x: _gauss(x, 0.3, 0.03, 0.8) - _gauss(x, 0.62, 0.03, 0.5)), "line")],
        (-0.6, 1),
        "Negative peak (dip below the baseline)",
    )


def _ghost():
    return (
        [
            (_sample(lambda x: 0.0), "ref"),
            (_sample(lambda x: _gauss(x, 0.35, 0.02, 0.35) + _gauss(x, 0.66, 0.025, 0.5)), "accent"),
        ],
        (-0.1, 1),
        "Unexpected peaks in a blank injection",
    )


def _carryover():
    return (
        [
            (_sample(lambda x: _gauss(x, 0.5, 0.03, 1.0)), "ref"),
            (_sample(lambda x: _gauss(x, 0.5, 0.03, 0.12)), "accent"),
        ],
        (-0.05, 1),
        "Small analyte peak in a blank injected after a high standard",
    )


def _late_eluter():
    return (
        [
            (
                _sample(lambda x: _gauss(x, 0.3, 0.02, 0.8) + _gauss(x, 0.55, 0.02, 0.7) + _gauss(x, 0.8, 0.09, 0.18)),
                "line",
            )
        ],
        (-0.05, 1),
        "Broad hump from an earlier injection",
    )


def _rt_shift():
    return (
        [
            (_sample(lambda x: _gauss(x, 0.35, 0.025) + _gauss(x, 0.6, 0.025, 0.7)), "ref"),
            (_sample(lambda x: _gauss(x, 0.43, 0.025) + _gauss(x, 0.72, 0.025, 0.7)), "line"),
        ],
        None,
        "Peaks shifted in retention time",
    )


def _rt_scatter():
    series = [
        (_sample(lambda x, m=m: _gauss(x, m, 0.03, 1.0)), "line")
        for m in (0.44, 0.5, 0.55)
    ]
    return series, None, "Retention times scattering between runs"


def _resolution_loss():
    return (
        [
            (_sample(lambda x: _gauss(x, 0.4, 0.025) + _gauss(x, 0.6, 0.025, 0.8)), "ref"),
            (_sample(lambda x: _gauss(x, 0.46, 0.04) + _gauss(x, 0.56, 0.04, 0.8)), "line"),
        ],
        None,
        "Two peaks merging (loss of resolution)",
    )


def _selectivity_change():
    return (
        [
            (_sample(lambda x: _gauss(x, 0.4, 0.025) + _gauss(x, 0.6, 0.025, 0.6)), "ref"),
            (_sample(lambda x: _gauss(x, 0.62, 0.025) + _gauss(x, 0.38, 0.025, 0.6)), "line"),
        ],
        None,
        "Elution order reversed (selectivity change)",
    )


def _no_peaks():
    noise = _baseline_noise(3, 0.02)
    return (
        [(_sample(lambda x: _gauss(x, 0.5, 0.03)), "ref"), (_sample(noise), "line")],
        (-0.1, 1),
        "Flat baseline where peaks are expected",
    )


def _small_peaks():
    return (
        [(_sample(lambda x: _gauss(x, 0.5, 0.03)), "ref"), (_sample(lambda x: _gauss(x, 0.5, 0.03, 0.45)), "line")],
        (0, 1),
        "Peak smaller than expected",
    )


def _large_peaks():
    return (
        [(_sample(lambda x: _gauss(x, 0.5, 0.03, 0.6)), "ref"), (_sample(lambda x: _gauss(x, 0.5, 0.03, 1.0)), "line")],
        (0, 1),
        "Peak larger than expected",
    )


def _precision_scatter():
    series = [(_sample(lambda x, h=h: _gauss(x, 0.5, 0.03, h)), "line") for h in (1.0, 0.86, 0.74)]
    return series, (0, 1), "Overlaid replicate injections with different peak heights"


def _pressure_trend(fn: Callable[[float], float], ref: float, label: str):
    return [(_sample(lambda x: ref), "ref"), (_sample(fn), "line")], (0, 1), label


def _pressure_high():
    return _pressure_trend(lambda x: 0.85 if x > 0.25 else 0.45 + x * 1.6, 0.45, "Pressure above the normal level")


def _pressure_low():
    return _pressure_trend(lambda x: 0.15 if x > 0.3 else 0.55 - x * 1.33, 0.55, "Pressure below the normal level")


def _pressure_ripple():
    return _pressure_trend(lambda x: 0.55 + 0.18 * math.sin(x * 2 * math.pi * 9), 0.55, "Pressure cycling up and down")


def _pressure_rising():
    return _pressure_trend(lambda x: 0.35 + 0.5 * x + 0.02 * math.sin(x * 60), 0.35, "Pressure rising over time")


def _pressure_sag():
    noise = _baseline_noise(11, 0.02)
    return _pressure_trend(lambda x: 0.62 - 0.3 * x + noise(x), 0.62, "Pressure sagging as solvent escapes from a leak")


def _wavelength_shift():
    return (
        [(_sample(lambda x: _gauss(x, 0.5, 0.03)), "ref"), (_sample(lambda x: _gauss(x, 0.57, 0.03)), "line")],
        None,
        "Measured line shifted from its certified wavelength",
    )


def _response_drift():
    pts = [(i / 11, 0.75 - 0.03 * i) for i in range(12)]
    ref = [(0.0, 0.75), (1.0, 0.75)]
    return [(ref, "ref"), (pts, "line")], (0, 1), "Response drifting down through a sequence"


def _calibration_nonlinear():
    return (
        [
            (_sample(lambda x: x * 0.95), "ref"),
            (_sample(lambda x: 0.95 * (1 - math.exp(-2.2 * x)) / (1 - math.exp(-2.2))), "line"),
        ],
        (0, 1),
        "Calibration curve bending away from a straight line",
    )


def _lamp_energy():
    return (
        [(_sample(lambda x: 0.85), "ref"), (_sample(lambda x: 0.85 * math.exp(-1.4 * x) + 0.05), "accent")],
        (0, 1),
        "Lamp energy falling over the lamp's life",
    )


_BUILDERS: Dict[str, Callable[[], Sketch]] = {
    "normal": _normal,
    "tailing": _tailing,
    "fronting": _fronting,
    "split": _split,
    "broad": _broad,
    "flat-top": _flat_top,
    "noise-regular": _noise_regular,
    "noise-irregular": _noise_irregular,
    "drift": _drift,
    "gradient-drift": _gradient_drift,
    "spikes": _spikes,
    "negative": _negative,
    "ghost": _ghost,
    "carryover": _carryover,
    "late-eluter": _late_eluter,
    "rt-shift": _rt_shift,
    "rt-scatter": _rt_scatter,
    "resolution-loss": _resolution_loss,
    "selectivity-change": _selectivity_change,
    "no-peaks": _no_peaks,
    "small-peaks": _small_peaks,
    "large-peaks": _large_peaks,
    "precision-scatter": _precision_scatter,
    "pressure-high": _pressure_high,
    "pressure-low": _pressure_low,
    "pressure-ripple": _pressure_ripple,
    "pressure-rising": _pressure_rising,
    "pressure-sag": _pressure_sag,
    "wavelength-shift": _wavelength_shift,
    "response-drift": _response_drift,
    "calibration-nonlinear": _calibration_nonlinear,
    "lamp-energy": _lamp_energy,
}

SKETCH_NAMES: Tuple[str, ...] = tuple(_BUILDERS)


def render(name: str, stroke: str = "currentColor", accent: str = "var(--sketch-accent, #c2410c)") -> str:
    """Return the SVG markup for a sketch name. Raises KeyError for unknown names.

    The default colours follow the embedding page (``currentColor``); pass fixed
    colours for stand-alone files, e.g. images shown on GitHub in light and dark mode.
    """
    series, y_range, label = _BUILDERS[name]()
    return _svg(series, y_range, label, stroke=stroke, accent=accent)


def render_all() -> Dict[str, str]:
    return {name: render(name) for name in SKETCH_NAMES}
