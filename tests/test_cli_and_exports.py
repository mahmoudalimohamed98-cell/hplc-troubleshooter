"""CLI and generated-output tests."""

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from hplc_troubleshooter import load
from hplc_troubleshooter.cli import cmd_triage, main
from hplc_troubleshooter.export import build_outputs, kb_payload, single_file_html, skill_md, web_data_js
from hplc_troubleshooter.sketches import SKETCH_NAMES, render

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def kb():
    return load()


# ----------------------------------------------------------------------------- CLI


@pytest.mark.parametrize(
    "argv, expect",
    [
        (["list"], "Peak tailing"),
        (["search", "tailing"], "peak-tailing"),
        (["show", "peak-tailing"], "LIKELY CAUSES"),
        (["show", "peak-tailing", "--format", "json"], '"id": "peak-tailing"'),
        (["calc", "plates", "--tr", "10", "--wh", "0.2"], "13,850"),
        (["calc", "tailing", "--w005", "0.3", "--d", "0.1"], "1.50"),
        (["calc", "resolution", "--tr1", "5", "--tr2", "6", "--wh1", "0.2", "--wh2", "0.25"], "2.62"),
        (["calc", "rsd", "100", "101", "99"], "1.000%"),
        (["calc", "rsd-limit", "--b", "2.0", "--n", "6"], "0.85%"),
        (["calc", "sn", "--height", "5", "--noise", "1"], "10.0"),
        (["adjust", "--rules"], "Detector wavelength"),
        (["adjust", "--from", "250x4.6x5", "--to", "150x4.6x3", "--flow", "1"], "1.667 mL/min"),
        (["adjust", "--from", "250x4.6x5", "--to", "250x4.6x5", "--flow", "1", "--new-flow", "1.3"], "+30.0% from scaled, allowed"),
        (["adjust", "--from", "250x4.6x5", "--to", "250x4.6x5", "--flow", "1", "--new-flow", "1.3", "--gradient"], "NOT an allowed adjustment"),
    ],
)
def test_cli_commands(argv, expect, capsys):
    assert main(argv) == 0
    out = capsys.readouterr().out
    assert expect.lower() in out.lower()


def test_cli_reports_bad_input(capsys):
    assert main(["calc", "tailing", "--w005", "0.1", "--d", "0.2"]) == 2
    assert "error" in capsys.readouterr().err


def test_cli_unknown_id_suggests(capsys):
    assert main(["show", "tailing-peaks"]) == 1
    assert "Did you mean" in capsys.readouterr().out


def test_triage_ranks_answers(kb, capsys):
    class Args:
        id = "peak-tailing"

    answers = iter(["2", ""])  # "mainly basic compounds", then skip
    assert cmd_triage(kb, Args(), ask=lambda _prompt: next(answers)) == 0
    out = capsys.readouterr().out
    ranked = out.split("Most likely causes for your answers")[1]
    # answers boost silanol, pH and buffer causes above the other medium-likelihood causes
    assert ranked.index("silanols") < ranked.index("Buffer too dilute") < ranked.index("Chelation")


def test_validate_command(capsys):
    assert main(["validate", "--quiet"]) == 0


# ----------------------------------------------------------------------------- exports


def test_payload_is_complete(kb):
    payload = kb_payload(kb)
    assert len(payload["symptoms"]) == len(kb.symptoms)
    assert len(payload["procedures"]) == len(kb.procedures)
    assert all(not k.startswith("_") for s in payload["symptoms"] for k in s)
    for s in payload["symptoms"]:
        if s.get("sketch"):
            assert s["sketch"] in payload["sketches"]


def test_web_data_is_valid_javascript_json(kb):
    js = web_data_js(kb)
    match = re.search(r"window\.HPLC_KB = (.*);\s*$", js, re.S)
    assert match
    data = json.loads(match.group(1))
    assert data["name"] == "hplc-troubleshooter"
    assert "</script" not in js


def test_build_outputs_are_deterministic(kb):
    assert build_outputs(kb) == build_outputs(load())


def test_markdown_links_resolve(kb):
    files = build_outputs(kb)
    for rel, content in files.items():
        if not rel.endswith(".md") or not rel.startswith("docs/kb/"):
            continue
        base = Path(rel).parent
        for target in re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)", content):
            resolved = (base / target).as_posix()
            norm = Path(resolved).resolve().relative_to(Path("/").resolve()) if False else None
            parts = []
            for part in resolved.split("/"):
                if part == "..":
                    parts.pop()
                elif part != ".":
                    parts.append(part)
            assert "/".join(parts) in files, f"{rel}: broken link {target}"


def test_skill_md_has_frontmatter_and_every_symptom(kb):
    text = skill_md(kb)
    assert text.startswith("---\nname: hplc-troubleshooting\ndescription: ")
    for s in kb.symptoms.values():
        assert f"`{s['id']}`" in text


@pytest.mark.parametrize("name", SKETCH_NAMES)
def test_sketches_are_valid_svg(name):
    root = ET.fromstring(render(name))
    assert root.tag.endswith("svg")
    assert root.get("aria-label")


def test_single_file_html_inlines_everything():
    if not (ROOT / "web" / "index.html").is_file():
        pytest.skip("web app not built")
    html = single_file_html(ROOT / "web")
    assert '<script src="' not in html
    assert '<link rel="stylesheet"' not in html
    assert "window.HPLC_KB" in html
