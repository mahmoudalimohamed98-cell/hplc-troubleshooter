"""Calculator tests. Values are checked against hand calculations and the
Ph. Eur. 2.2.46 / USP <621> repeatability table, via the shared test vectors
that the JavaScript calculators must also satisfy."""

import json
import math
from pathlib import Path

import pytest

from hplc_troubleshooter import calculators as calc

VECTORS = json.loads((Path(__file__).parent / "vectors" / "calculators.json").read_text(encoding="utf-8"))
COLUMN_ARGS = {"original", "new"}


def _call(fn_name, args):
    kwargs = {k: (calc.parse_column(v) if k in COLUMN_ARGS else v) for k, v in args.items()}
    fn = getattr(calc, fn_name)
    if fn_name == "lp_change_percent":
        return fn(kwargs["original"], kwargs["new"])
    if fn_name == "adjusted_flow_rate":
        return fn(kwargs["flow"], kwargs["original"], kwargs["new"])
    if fn_name == "adjusted_injection_volume":
        return fn(kwargs["volume"], kwargs["original"], kwargs["new"])
    if fn_name == "adjusted_gradient_time":
        return fn(kwargs["time"], kwargs["flow1"], kwargs["flow2"], kwargs["original"], kwargs["new"])
    return fn(**kwargs)


@pytest.mark.parametrize("case", VECTORS["cases"], ids=lambda c: f"{c['fn']}-{c['args']}")
def test_shared_vectors(case):
    assert _call(case["fn"], case["args"]) == pytest.approx(case["expected"], abs=case["tol"])


@pytest.mark.parametrize("case", VECTORS["errors"], ids=lambda c: f"{c['fn']}-{c['args']}")
def test_invalid_input_raises(case):
    with pytest.raises(ValueError):
        _call(case["fn"], case["args"])


def test_rsd_limit_table_matches_pharmacopoeia():
    table = {
        2.0: [0.41, 0.59, 0.73, 0.85],
        2.5: [0.52, 0.74, 0.92, 1.06],
        3.0: [0.62, 0.89, 1.10, 1.27],
    }
    for b, row in table.items():
        assert [round(calc.max_permitted_rsd(b, n), 2) for n in (3, 4, 5, 6)] == row


def test_rsd_constant_k_is_consistent_with_its_definition():
    k = (0.6 / math.sqrt(2)) * (calc.T90_TWO_SIDED[5] / math.sqrt(6))
    assert k == pytest.approx(calc.RSD_K, abs=5e-4)


@pytest.mark.parametrize("bad", [0, -1, float("nan"), float("inf"), None, "5"])
def test_positive_inputs_are_enforced(bad):
    with pytest.raises(ValueError):
        calc.plate_number(bad, 0.1)


@pytest.mark.parametrize(
    "text, expected",
    [
        ("250x4.6x5", (250, 4.6, 5)),
        ("150 × 3.0 mm, 2.7 µm", (150, 3.0, 2.7)),
        ("100*2.1*1.7", (100, 2.1, 1.7)),
        ("50 x 2.1 mm x 1.8 um", (50, 2.1, 1.8)),
    ],
)
def test_parse_column(text, expected):
    col = calc.parse_column(text)
    assert (col.length_mm, col.diameter_mm, col.particle_um) == expected


def test_parse_column_rejects_text():
    with pytest.raises(ValueError):
        calc.parse_column("C18 column")


def test_lp_limits_are_inclusive():
    original = calc.Column(250, 4.6, 5)  # L/dp 50 000
    assert calc.lp_within_limits(original, calc.Column(187.5, 4.6, 5))  # exactly -25%
    assert calc.lp_within_limits(original, calc.Column(375, 4.6, 5))  # exactly +50%
    assert not calc.lp_within_limits(original, calc.Column(150, 4.6, 5))  # -40%
    assert not calc.lp_within_limits(original, calc.Column(250, 4.6, 3))  # +66.7%


def test_scale_method_isocratic_example():
    r = calc.scale_method(calc.Column(250, 4.6, 5), calc.Column(150, 4.6, 3), flow=1.0, injection_volume=20)
    assert r["l_over_dp_within_limits"] is True
    assert r["flow_rate_calculated"] == pytest.approx(5 / 3)
    assert r["injection_volume"] == pytest.approx(12.0)
    assert r["notes"] == []


def test_diameter_and_particle_change_together_is_allowed():
    # USP <621> (Revision Bulletin official 1 Dec 2024): the internal diameter may be adjusted
    # even in the absence of a change in particle size and/or length.
    r = calc.scale_method(calc.Column(250, 4.6, 5), calc.Column(100, 2.1, 1.7), flow=1.0)
    assert r["l_over_dp_within_limits"] is True
    assert r["notes"] == []
    assert r["flow_rate_calculated"] == pytest.approx(1.0 * (2.1 ** 2 * 5) / (4.6 ** 2 * 1.7))


def test_lp_out_of_range_is_flagged():
    r = calc.scale_method(calc.Column(250, 4.6, 5), calc.Column(100, 4.6, 5), flow=1.0)
    assert r["l_over_dp_within_limits"] is False
    assert any("outside" in n for n in r["notes"])


@pytest.mark.parametrize("new_flow, ok", [(1.4, True), (1.5, True), (1.6, False), (0.5, True), (0.4, False)])
def test_isocratic_flow_override_within_50_percent(new_flow, ok):
    r = calc.scale_method(calc.Column(250, 4.6, 5), calc.Column(250, 4.6, 5), flow=1.0, new_flow=new_flow)
    assert r["flow_within_limits"] is ok
    assert r["flow_change_percent"] == pytest.approx((new_flow - 1.0) * 100)


def test_gradient_flow_override_is_never_allowed():
    original, new = calc.Column(250, 4.6, 5), calc.Column(150, 4.6, 3)
    r = calc.scale_method(original, new, flow=1.0, gradient_times=[2, 18, 5], new_flow=1.8)
    assert r["flow_within_limits"] is False
    assert any("Gradient method" in n for n in r["notes"])
    r2 = calc.scale_method(original, new, flow=1.0, gradient=True)
    assert r2["flow_within_limits"] is True and r2["notes"] == []


def test_gradient_timetable_scaling_round_trip():
    original, new = calc.Column(250, 4.6, 5), calc.Column(150, 4.6, 3)
    segments = calc.timetable_to_segments([0, 2, 20, 25])
    assert segments == [2, 18, 5]
    r = calc.scale_method(original, new, flow=1.0, gradient_times=segments)
    # each segment keeps the same number of column volumes: 0.6 (volume) / (5/3) (flow) = 0.36
    assert r["gradient_times"] == pytest.approx([0.72, 6.48, 1.8])
    assert calc.segments_to_timetable(r["gradient_times"]) == pytest.approx([0, 0.72, 7.2, 9.0])


def test_timetable_must_increase():
    with pytest.raises(ValueError):
        calc.timetable_to_segments([0, 10, 5])


def test_zero_length_gradient_segment_stays_zero():
    assert calc.adjusted_gradient_time(0, 1.0, 2.0, calc.Column(250, 4.6, 5), calc.Column(150, 4.6, 3)) == 0


def test_adjustment_rules_cover_key_parameters():
    params = {r["parameter"] for r in calc.ADJUSTMENT_RULES}
    for needed in ("Flow rate", "Column temperature", "pH of the aqueous component", "Detector wavelength"):
        assert needed in params
    for rule in calc.ADJUSTMENT_RULES:
        assert rule["isocratic"] and rule["gradient"]
