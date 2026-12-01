"""The validator must catch broken entries. Each test copies the real kb/ into a
temporary folder, breaks one thing and checks that the right error appears."""

import shutil
from pathlib import Path

import pytest
import yaml

from hplc_troubleshooter import load
from hplc_troubleshooter.kb import default_kb_path
from hplc_troubleshooter.validate import check, main

EXEMPLAR = "symptoms/peak-shape/peak-tailing.yaml"


@pytest.fixture()
def kb_copy(tmp_path):
    target = tmp_path / "kb"
    shutil.copytree(default_kb_path(), target)
    return target


def _edit(kb_dir: Path, rel: str, change):
    path = kb_dir / rel
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")


def _errors(kb_dir: Path, partial: bool = False):
    errors, _ = check(load(kb_dir), partial=partial)
    return "\n".join(errors)


def test_clean_copy_has_no_errors(kb_copy):
    assert _errors(kb_copy) == ""


def test_id_must_match_file_name(kb_copy):
    _edit(kb_copy, EXEMPLAR, lambda d: d.update(id="tailing"))
    assert "must match file name" in _errors(kb_copy)


def test_unknown_reference(kb_copy):
    _edit(kb_copy, EXEMPLAR, lambda d: d["references"].append("no-such-book"))
    assert "unknown reference 'no-such-book'" in _errors(kb_copy)


def test_triage_must_point_to_existing_causes(kb_copy):
    _edit(kb_copy, EXEMPLAR, lambda d: d["triage"][0]["answers"][0]["points_to"].append("ghost-cause"))
    assert "unknown cause 'ghost-cause'" in _errors(kb_copy)


def test_unknown_sketch(kb_copy):
    _edit(kb_copy, EXEMPLAR, lambda d: d.update(sketch="banana"))
    assert "unknown sketch 'banana'" in _errors(kb_copy)


def test_schema_rejects_bad_likelihood(kb_copy):
    _edit(kb_copy, EXEMPLAR, lambda d: d["causes"][0].update(likelihood="often"))
    assert "likelihood" in _errors(kb_copy)


def test_schema_rejects_unknown_field(kb_copy):
    _edit(kb_copy, EXEMPLAR, lambda d: d.update(colour="blue"))
    assert "Additional properties" in _errors(kb_copy)


def test_missing_related_symptom_is_error_or_warning(kb_copy):
    _edit(kb_copy, EXEMPLAR, lambda d: d["related"].append("not-written-yet"))
    assert "not-written-yet" in _errors(kb_copy, partial=False)
    assert "not-written-yet" not in _errors(kb_copy, partial=True)


def test_placeholder_text_is_rejected(kb_copy):
    _edit(kb_copy, EXEMPLAR, lambda d: d.update(summary="TODO write a proper summary for this symptom later on."))
    assert "placeholder text" in _errors(kb_copy)


def test_duplicate_cause_ids(kb_copy):
    _edit(kb_copy, EXEMPLAR, lambda d: d["causes"][1].update(id=d["causes"][0]["id"]))
    assert "duplicate cause ids" in _errors(kb_copy)


def test_main_returns_nonzero_on_errors(kb_copy, capsys):
    _edit(kb_copy, EXEMPLAR, lambda d: d.update(category="pressure"))
    assert main(["--kb", str(kb_copy), "--quiet"]) == 1
    assert "must match folder" in capsys.readouterr().out
