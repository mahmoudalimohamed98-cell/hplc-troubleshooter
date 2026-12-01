"""Knowledge-base integrity and search tests (run against the real kb/ folder)."""

import pytest

from hplc_troubleshooter import load
from hplc_troubleshooter.validate import check


@pytest.fixture(scope="module")
def kb():
    return load()


def test_knowledge_base_is_valid(kb):
    errors, _ = check(kb, partial=False)
    assert errors == [], "\n".join(errors)


def test_every_category_has_symptoms(kb):
    for cat in kb.categories:
        assert kb.symptoms_in(cat["id"]), f"category {cat['id']} is empty"


def test_causes_are_ordered_by_likelihood(kb):
    rank = {"high": 0, "medium": 1, "low": 2}
    for s in kb.symptoms.values():
        order = [rank[c["likelihood"]] for c in s["causes"]]
        assert order == sorted(order), f"{s['id']}: causes are not ordered high -> medium -> low"


def test_related_links_are_not_one_way_only(kb):
    """Most related links should be reciprocal; report the share, fail only if very low."""
    pairs = [(s["id"], r) for s in kb.symptoms.values() for r in s.get("related", [])]
    reciprocal = sum(1 for a, b in pairs if a in kb.symptoms.get(b, {}).get("related", []))
    assert not pairs or reciprocal / len(pairs) > 0.3


@pytest.mark.parametrize(
    "query, expected",
    [
        ("peak tailing", "peak-tailing"),
        ("tailing factor", "peak-tailing"),
        ("high pressure", "high-pressure"),
        ("ghost peaks", "ghost-peaks"),
        ("carryover", "carryover"),
        ("retention time drift", "retention-time-drift"),
        ("dwell volume", "dwell-volume-measurement"),
    ],
)
def test_search_finds_the_obvious_entry(kb, query, expected):
    if kb.get(expected) is None:
        pytest.skip(f"{expected} not present")
    ids = [e["id"] for _, e in kb.search(query, limit=3)]
    assert expected in ids, f"'{query}' -> {ids}"


def test_search_handles_empty_and_unknown_queries(kb):
    assert kb.search("") == []
    assert kb.search("zzzz qqqq") == []


def test_get_returns_symptoms_and_procedures(kb):
    assert kb.get("peak-tailing")["title"] == "Peak tailing"
    assert kb.get("does-not-exist") is None
