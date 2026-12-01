"""Validate the knowledge base: JSON Schema plus cross-reference and consistency checks.

Run ``hplc-ts validate`` (or ``python -m hplc_troubleshooter.validate``).
``--partial`` downgrades links to symptoms/procedures that do not exist yet to
warnings, which is handy while a batch of new entries is being written.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, List, Optional, Set, Tuple

from .kb import KnowledgeBase, load, public_fields
from .sketches import SKETCH_NAMES

SCHEMA_DIR = Path(__file__).resolve().parent.parent / "schema"
REFERENCE_TYPES = {"regulatory", "book", "article", "web"}
BANNED_PHRASES = ("TODO", "TBD", "lorem ipsum", "XXX")


def _schemas() -> Tuple[Any, Any]:
    """Return (symptom_validator, procedure_validator) or (None, None) without jsonschema."""
    try:
        from jsonschema import Draft202012Validator
    except ImportError:  # pragma: no cover - jsonschema is a dev/test dependency
        return None, None
    candidates = [SCHEMA_DIR, Path(__file__).resolve().parent / "schema"]
    folder = next((c for c in candidates if (c / "symptom.schema.json").is_file()), None)
    if folder is None:
        return None, None
    symptom = json.loads((folder / "symptom.schema.json").read_text(encoding="utf-8"))
    procedure = json.loads((folder / "procedure.schema.json").read_text(encoding="utf-8"))
    return Draft202012Validator(symptom), Draft202012Validator(procedure)


def _strings(value: Any) -> List[str]:
    """Every string nested anywhere in ``value``."""
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for v in value.values() for s in _strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in _strings(v)]
    return []


def _duplicates(items: List[Any]) -> Set[Any]:
    return {item for item in items if items.count(item) > 1}


def _schema_errors(validator: Any, entry: dict, where: str) -> List[str]:
    """JSON Schema errors of one entry, ordered by location (none when jsonschema is missing)."""
    if validator is None:
        return []
    messages = []
    for err in sorted(validator.iter_errors(public_fields(entry)), key=lambda e: list(e.path)):
        location = "/".join(str(part) for part in err.path) or "(root)"
        messages.append(f"{where}: {location}: {err.message}")
    return messages


def _unknown_references(kb: KnowledgeBase, entry: dict, where: str) -> List[str]:
    return [
        f"{where}: unknown reference '{ref}'"
        for ref in entry.get("references", []) or []
        if ref not in kb.references
    ]


def _placeholder_errors(entry: dict, where: str) -> List[str]:
    return [
        f"{where}: placeholder text '{banned}' found"
        for text in _strings(public_fields(entry))
        for banned in BANNED_PHRASES
        if banned.lower() in text.lower()
    ]


def check(kb: KnowledgeBase, partial: bool = False) -> Tuple[List[str], List[str]]:
    """Return (errors, warnings) as lists of strings."""
    errors: List[str] = []
    warnings: List[str] = []
    link_problem = warnings if partial else errors

    symptom_validator, procedure_validator = _schemas()
    if symptom_validator is None:
        warnings.append("jsonschema not installed - JSON Schema checks skipped (pip install jsonschema)")

    category_ids = [c.get("id") for c in kb.categories]
    if len(set(category_ids)) != len(category_ids):
        errors.append("categories.yaml: duplicate category ids")

    # ---------------------------------------------------------------- references
    for ref_id, ref in kb.references.items():
        if ref.get("type") not in REFERENCE_TYPES:
            errors.append(f"references.yaml: {ref_id}: type must be one of {sorted(REFERENCE_TYPES)}")
        if not ref.get("citation"):
            errors.append(f"references.yaml: {ref_id}: missing citation")
        url = ref.get("url")
        if url and not str(url).startswith("https://"):
            errors.append(f"references.yaml: {ref_id}: url must start with https://")

    symptom_ids = set(kb.symptoms)
    procedure_ids = set(kb.procedures)

    for clash in sorted(symptom_ids & procedure_ids):
        errors.append(f"id '{clash}' is used by both a symptom and a procedure")

    # ---------------------------------------------------------------- symptoms
    for sid, s in kb.symptoms.items():
        where = s.get("_file", sid)
        errors.extend(_schema_errors(symptom_validator, s, where))
        stem = Path(where).stem
        folder = Path(where).parent.name
        if s.get("id") != stem:
            errors.append(f"{where}: id '{s.get('id')}' must match file name '{stem}'")
        if s.get("category") != folder:
            errors.append(f"{where}: category '{s.get('category')}' must match folder '{folder}'")
        if s.get("category") not in category_ids:
            errors.append(f"{where}: unknown category '{s.get('category')}'")
        sketch = s.get("sketch")
        if sketch is not None and sketch not in SKETCH_NAMES:
            errors.append(f"{where}: unknown sketch '{sketch}' (choose from: {', '.join(SKETCH_NAMES)})")

        cause_ids = [c.get("id") for c in s.get("causes", []) if isinstance(c, dict)]
        dupes = _duplicates(cause_ids)
        if dupes:
            errors.append(f"{where}: duplicate cause ids {sorted(dupes)}")
        for q in s.get("triage", []) or []:
            for a in q.get("answers", []):
                for target in a.get("points_to", []):
                    if target not in cause_ids:
                        errors.append(f"{where}: triage answer '{a.get('answer')}' points to unknown cause '{target}'")
        for rel in s.get("related", []) or []:
            if rel == sid:
                errors.append(f"{where}: related lists itself")
            elif rel not in symptom_ids:
                link_problem.append(f"{where}: related symptom '{rel}' does not exist")
        for cause in s.get("causes", []) or []:
            for proc in cause.get("procedures", []) or []:
                if proc not in procedure_ids:
                    link_problem.append(f"{where}: cause '{cause.get('id')}' links unknown procedure '{proc}'")
        errors.extend(_unknown_references(kb, s, where))
        errors.extend(_placeholder_errors(s, where))
        for text in _strings(public_fields(s)):
            if text != text.strip() or "  " in text:
                warnings.append(f"{where}: extra whitespace in: {text[:50]!r}")

    # ---------------------------------------------------------------- procedures
    for pid, p in kb.procedures.items():
        where = p.get("_file", pid)
        errors.extend(_schema_errors(procedure_validator, p, where))
        if p.get("id") != Path(where).stem:
            errors.append(f"{where}: id '{p.get('id')}' must match file name")
        for rel in p.get("related_symptoms", []) or []:
            if rel not in symptom_ids:
                link_problem.append(f"{where}: related symptom '{rel}' does not exist")
        errors.extend(_unknown_references(kb, p, where))
        errors.extend(_placeholder_errors(p, where))

    # ---------------------------------------------------------------- glossary
    terms = []
    for item in kb.glossary:
        if not isinstance(item, dict) or not item.get("term") or not item.get("definition"):
            errors.append(f"glossary.yaml: every item needs 'term' and 'definition': {item!r}")
            continue
        unknown = set(item) - {"term", "definition", "aliases", "see"}
        if unknown:
            errors.append(f"glossary.yaml: {item['term']}: unknown keys {sorted(unknown)}")
        terms.append(item["term"].lower())
        for target in item.get("see", []) or []:
            if target not in symptom_ids and target not in procedure_ids:
                link_problem.append(f"glossary.yaml: {item['term']}: 'see' target '{target}' does not exist")
    dupes = _duplicates(terms)
    if dupes:
        errors.append(f"glossary.yaml: duplicate terms {sorted(dupes)}")

    entries = list(kb.symptoms.values()) + list(kb.procedures.values())
    cited = {ref for entry in entries for ref in entry.get("references", []) or []}
    for ref_id in sorted(set(kb.references) - cited):
        warnings.append(f"references.yaml: '{ref_id}' is not cited by any entry")

    return errors, warnings


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(prog="hplc-ts validate", description=__doc__.splitlines()[0])
    parser.add_argument("--kb", type=Path, help="path to the kb/ folder (default: auto-detect)")
    parser.add_argument("--partial", action="store_true", help="treat missing symptom/procedure links as warnings")
    parser.add_argument("--quiet", action="store_true", help="hide warnings")
    args = parser.parse_args(argv)
    kb = load(args.kb)
    errors, warnings = check(kb, partial=args.partial)
    if not args.quiet:
        for w in warnings:
            print(f"warning: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print(
        f"{len(kb.symptoms)} symptoms, {len(kb.procedures)} procedures, "
        f"{len(kb.glossary)} glossary terms, {len(kb.references)} references - "
        f"{len(errors)} error(s), {len(warnings)} warning(s)"
    )
    return 1 if errors else 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
