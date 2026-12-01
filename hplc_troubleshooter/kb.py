"""Load and query the HPLC troubleshooting knowledge base (the YAML files in ``kb/``)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml

Entry = Dict[str, Any]


def default_kb_path() -> Path:
    """Return the knowledge-base folder: packaged copy first, then the source checkout."""
    here = Path(__file__).resolve().parent
    for candidate in (here / "kb", here.parent / "kb"):
        if (candidate / "categories.yaml").is_file():
            return candidate
    raise FileNotFoundError(
        "Knowledge base not found. Expected kb/categories.yaml next to the package "
        "or in the repository root."
    )


def _read_yaml(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def public_fields(entry: Entry) -> Entry:
    """Return a copy of ``entry`` without the loader's private keys (such as ``_file``)."""
    return {k: v for k, v in entry.items() if not k.startswith("_")}


_TOKEN = re.compile(r"[a-z0-9µ%<>]+")


def _tokens(text: str) -> List[str]:
    return _TOKEN.findall(text.lower())


@dataclass
class KnowledgeBase:
    """In-memory view of the knowledge base."""

    root: Path
    categories: List[Entry]
    symptoms: Dict[str, Entry]
    procedures: Dict[str, Entry]
    references: Dict[str, Entry]
    glossary: List[Entry]

    # ------------------------------------------------------------------ lookup
    def category(self, category_id: str) -> Optional[Entry]:
        return next((c for c in self.categories if c["id"] == category_id), None)

    def symptoms_in(self, category_id: str) -> List[Entry]:
        items = [s for s in self.symptoms.values() if s.get("category") == category_id]
        return sorted(items, key=lambda s: s["title"].lower())

    def get(self, entry_id: str) -> Optional[Entry]:
        """Return a symptom or procedure by id (symptoms take precedence)."""
        return self.symptoms.get(entry_id) or self.procedures.get(entry_id)

    # ------------------------------------------------------------------ search
    def search(self, query: str, limit: int = 10) -> List[Tuple[float, Entry]]:
        """Rank symptoms and procedures against a free-text query.

        Scoring is deliberately simple and transparent: query words found in the
        title or aliases count most, then the summary and cause names, then any
        other text. A full-phrase match in the title or an alias earns a bonus.
        """
        words = [w for w in _tokens(query) if len(w) > 1]
        if not words:
            return []
        phrase = " ".join(words)
        results: List[Tuple[float, Entry]] = []
        for entry in list(self.symptoms.values()) + list(self.procedures.values()):
            fields = _search_fields(entry)
            score = 0.0
            for word in words:
                for weight, field_tokens in fields:
                    if any(tok.startswith(word) for tok in field_tokens):
                        score += weight
            name_tokens = _tokens(" ".join([entry["title"]] + list(entry.get("aliases", []))))
            if phrase in " ".join(name_tokens):
                score += 6
            # bonus when every query word appears somewhere; halve multi-word matches that miss a word
            all_tokens = {tok for _, field_tokens in fields for tok in field_tokens}
            if all(any(tok.startswith(w) for tok in all_tokens) for w in words):
                score += 2 * len(words)
            elif len(words) > 1:
                score *= 0.5
            if score > 0:
                results.append((score, entry))
        results.sort(key=lambda pair: (-pair[0], pair[1]["title"].lower()))
        return results[:limit]


def _search_fields(entry: Entry) -> List[Tuple[float, List[str]]]:
    title = _tokens(entry.get("title", ""))
    aliases = _tokens(" ".join(entry.get("aliases", [])))
    summary = _tokens(entry.get("summary", entry.get("purpose", "")))
    cause_names = _tokens(" ".join(c.get("cause", "") for c in entry.get("causes", [])))
    other: List[str] = []
    for cause in entry.get("causes", []):
        other += _tokens(cause.get("explanation", ""))
        for key in ("checks", "fixes"):
            other += _tokens(" ".join(cause.get(key, [])))
    other += _tokens(" ".join(entry.get("first_checks", entry.get("steps", []))))
    return [(5.0, title), (4.0, aliases), (2.0, summary), (2.0, cause_names), (0.5, other)]


def _load_entries(root: Path, folder: str, pattern: str) -> Dict[str, Entry]:
    """Read every YAML file matching ``pattern`` in ``root/folder``, keyed by entry id.

    Each entry records its path relative to ``root`` under the private key ``_file``.
    """
    entries: Dict[str, Entry] = {}
    for file in sorted((root / folder).glob(pattern)):
        data = _read_yaml(file) or {}
        data["_file"] = file.relative_to(root).as_posix()
        entries[data.get("id", file.stem)] = data
    return entries


def load(path: Optional[Path] = None) -> KnowledgeBase:
    """Load the knowledge base from ``path`` (defaults to :func:`default_kb_path`)."""
    root = Path(path) if path else default_kb_path()
    categories = _read_yaml(root / "categories.yaml") or []
    references = {r["id"]: r for r in (_read_yaml(root / "references.yaml") or [])}
    glossary_file = root / "glossary.yaml"
    glossary = (_read_yaml(glossary_file) or []) if glossary_file.is_file() else []
    symptoms = _load_entries(root, "symptoms", "*/*.yaml")
    procedures = _load_entries(root, "procedures", "*.yaml")
    return KnowledgeBase(root, categories, symptoms, procedures, references, glossary)
