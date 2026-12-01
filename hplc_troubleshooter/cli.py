"""Command-line interface: ``hplc-ts``.

Examples::

    hplc-ts search "peak tailing basic compound"
    hplc-ts show peak-tailing
    hplc-ts triage high-pressure
    hplc-ts calc plates --tr 6.52 --wh 0.11
    hplc-ts calc rsd-limit --b 2.0 --n 6
    hplc-ts adjust --from 250x4.6x5 --to 150x4.6x3 --flow 1.0 --injection 20 --timetable 0,2,20,25
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import textwrap
from pathlib import Path
from typing import Callable, List, Optional, Sequence

import yaml

from . import __version__
from . import calculators as calc
from .export import build_outputs, single_file_html, stale_outputs, write_outputs
from .kb import Entry, KnowledgeBase, load, public_fields
from .validate import main as validate_main

LIKELIHOOD = {"high": "HIGH", "medium": "MED ", "low": "LOW "}
LIKELIHOOD_WEIGHT = {"high": 3, "medium": 2, "low": 1}  # starting score of a cause in triage
ANSWER_BOOST = 5  # added to every cause a triage answer points to


def _width() -> int:
    return max(60, min(100, shutil.get_terminal_size((88, 20)).columns))


def _wrap(text: str, indent: str = "", first: Optional[str] = None) -> str:
    return textwrap.fill(
        text, width=_width(), initial_indent=first if first is not None else indent, subsequent_indent=indent
    )


def _heading(text: str) -> str:
    return f"\n{text}\n{'-' * len(text)}"


# --------------------------------------------------------------------------- knowledge-base commands


def cmd_list(kb: KnowledgeBase, args: argparse.Namespace) -> int:
    for cat in kb.categories:
        if args.category and cat["id"] != args.category:
            continue
        items = kb.symptoms_in(cat["id"])
        print(_heading(f"{cat['title']} ({len(items)})"))
        for s in items:
            print(f"  {s['id']:<36} {s['title']}")
    if not args.category:
        print(_heading(f"Procedures ({len(kb.procedures)})"))
        for p in sorted(kb.procedures.values(), key=lambda p: p["title"]):
            print(f"  {p['id']:<36} {p['title']}")
    return 0


def cmd_search(kb: KnowledgeBase, args: argparse.Namespace) -> int:
    query = " ".join(args.query)
    hits = kb.search(query, limit=args.limit)
    if not hits:
        print(f"No matches for '{query}'. Try fewer or different words, or run 'hplc-ts list'.")
        return 1
    for _score, entry in hits:
        kind = "procedure" if entry["id"] in kb.procedures else entry.get("category", "")
        print(f"  {entry['id']:<36} {entry['title']}  [{kind}]")
    print("\nShow details with: hplc-ts show <id>")
    return 0


def _print_symptom(kb: KnowledgeBase, s: Entry) -> None:
    cat = kb.category(s["category"]) or {"title": s["category"]}
    print(f"\n{s['title'].upper()}   ({cat['title']})")
    print(_wrap(s["summary"], "  "))
    print(_heading("First checks"))
    for i, item in enumerate(s["first_checks"], 1):
        print(_wrap(item, "     ", f"  {i}. "))
    if s.get("triage"):
        causes = {c["id"]: c["cause"] for c in s["causes"]}
        print(_heading("Quick triage"))
        for q in s["triage"]:
            print(_wrap(q["question"], "  "))
            for a in q["answers"]:
                print(_wrap(f"{a['answer']} -> " + "; ".join(causes.get(t, t) for t in a["points_to"]), "      ", "    - "))
    print(_heading("Likely causes"))
    for i, c in enumerate(s["causes"], 1):
        print(f"\n  {i}. [{LIKELIHOOD[c['likelihood']]}] {c['cause']}")
        print(_wrap(c["explanation"], "     "))
        for label, key in (("Confirm", "checks"), ("Fix", "fixes"), ("Prevent", "prevention")):
            for item in c.get(key, []):
                print(_wrap(item, "        ", f"     {label + ':':<9}"))
        for proc in c.get("procedures", []):
            title = kb.procedures.get(proc, {}).get("title", proc)
            print(f"     Procedure: {title}  (hplc-ts show {proc})")
        if c.get("gmp_note"):
            print(_wrap(c["gmp_note"], "        ", "     GMP:     "))
    if s.get("gmp_notes"):
        print(_heading("Regulated laboratories"))
        for note in s["gmp_notes"]:
            print(_wrap(note, "    ", "  - "))
    if s.get("related"):
        print(_heading("Related"))
        print("  " + ", ".join(s["related"]))
    print(_heading("References"))
    for ref in s["references"]:
        if ref in kb.references:
            print(_wrap(kb.references[ref]["citation"], "    ", "  - "))


def _print_procedure(kb: KnowledgeBase, p: Entry) -> None:
    print(f"\n{p['title'].upper()}   (procedure)")
    print(_wrap(p["purpose"], "  "))
    for title, key, numbered in (
        ("When to use", "when_to_use", False),
        ("Safety", "safety", False),
        ("Materials", "materials", False),
        ("Steps", "steps", True),
        ("Typical acceptance (your SOP takes precedence)", "acceptance", False),
        ("Notes", "notes", False),
    ):
        if p.get(key):
            print(_heading(title))
            for i, item in enumerate(p[key], 1):
                print(_wrap(item, "      ", f"  {i:>2}. " if numbered else "  - "))
    if p.get("related_symptoms"):
        print(_heading("Related symptoms"))
        print("  " + ", ".join(p["related_symptoms"]))


def cmd_show(kb: KnowledgeBase, args: argparse.Namespace) -> int:
    entry = kb.get(args.id)
    if entry is None:
        hits = kb.search(args.id.replace("-", " "), limit=5)
        print(f"No entry with id '{args.id}'.")
        if hits:
            print("Did you mean: " + ", ".join(e["id"] for _, e in hits))
        return 1
    fields = public_fields(entry)
    if args.format == "json":
        print(json.dumps(fields, indent=2, ensure_ascii=False))
    elif args.format == "yaml":
        print(yaml.safe_dump(fields, sort_keys=False, allow_unicode=True, width=100))
    elif args.id in kb.symptoms:
        _print_symptom(kb, entry)
    else:
        _print_procedure(kb, entry)
    return 0


def cmd_triage(kb: KnowledgeBase, args: argparse.Namespace, ask: Callable[[str], str] = input) -> int:
    s = kb.symptoms.get(args.id)
    if s is None:
        print(f"No symptom with id '{args.id}'. Run 'hplc-ts list'.")
        return 1
    weights = {c["id"]: LIKELIHOOD_WEIGHT[c["likelihood"]] for c in s["causes"]}
    print(f"\n{s['title']} - answer each question with its number (Enter skips).")
    for q in s.get("triage", []):
        print("\n" + _wrap(q["question"], "  ", "? "))
        for i, a in enumerate(q["answers"], 1):
            print(_wrap(a["answer"], "      ", f"  {i}) "))
        reply = ask("> ").strip()
        if reply.isdigit() and 1 <= int(reply) <= len(q["answers"]):
            for target in q["answers"][int(reply) - 1]["points_to"]:
                weights[target] = weights.get(target, 0) + ANSWER_BOOST
    ranked = sorted(s["causes"], key=lambda c: -weights[c["id"]])
    print(_heading("Most likely causes for your answers"))
    for i, c in enumerate(ranked[:5], 1):
        print(_wrap(c["cause"], "     ", f"  {i}. "))
        if c["checks"]:
            print(_wrap(c["checks"][0], "        ", "     Check: "))
    print(f"\nFull details: hplc-ts show {s['id']}")
    return 0


# --------------------------------------------------------------------------- calculators


def _fmt(value: float, digits: int = 2) -> str:
    return f"{value:,.{digits}f}"


def cmd_calc(kb: Optional[KnowledgeBase], args: argparse.Namespace) -> int:
    kind = args.kind
    if kind == "plates":
        if args.wh:
            print(f"N = 5.54 × (tR/wh)² = {_fmt(calc.plate_number(args.tr, args.wh), 0)}")
        if args.w:
            print(f"N = 16 × (tR/W)² (tangent, non-harmonized) = {_fmt(calc.plate_number_tangent(args.tr, args.w), 0)}")
        if not (args.wh or args.w):
            raise ValueError("give --wh (width at half height) and/or --w (tangent width)")
    elif kind == "tailing":
        print(f"Symmetry (tailing) factor As = W0.05 / 2d = {_fmt(calc.symmetry_factor(args.w005, args.d), 2)}")
    elif kind == "resolution":
        if args.wh1 and args.wh2:
            print(f"Rs = 1.18 × (tR2 − tR1)/(wh1 + wh2) = {_fmt(calc.resolution(args.tr1, args.tr2, args.wh1, args.wh2))}")
        if args.w1 and args.w2:
            print(f"Rs (tangent, non-harmonized) = {_fmt(calc.resolution_tangent(args.tr1, args.tr2, args.w1, args.w2))}")
        if not ((args.wh1 and args.wh2) or (args.w1 and args.w2)):
            raise ValueError("give --wh1 and --wh2 (half-height widths) and/or --w1 and --w2 (tangent widths)")
    elif kind == "k":
        print(f"Retention factor k = (tR − t0)/t0 = {_fmt(calc.retention_factor(args.tr, args.t0))}")
    elif kind == "alpha":
        print(f"Separation factor α = k2/k1 = {_fmt(calc.separation_factor(args.tr1, args.tr2, args.t0), 3)}")
    elif kind == "sn":
        print(f"S/N = 2H/h = {_fmt(calc.signal_to_noise(args.height, args.noise), 1)}")
    elif kind == "pv":
        print(f"Peak-to-valley ratio p/v = Hp/Hv = {_fmt(calc.peak_to_valley(args.hp, args.hv))}")
    elif kind == "rsd":
        values = [float(v) for v in args.values]
        print(f"n = {len(values)}, mean = {sum(values) / len(values):.4g}, %RSD = {calc.rsd_percent(values):.3f}%")
    elif kind == "rsd-limit":
        limit = calc.max_permitted_rsd(args.b, args.n)
        print(f"Maximum permitted %RSD (B = {args.b:g}, n = {args.n}) = {limit:.2f}%")
        print("Applies to assays where the monograph gives no repeatability requirement (Ph. Eur. 2.2.46 / USP <621>).")
    elif kind == "column-volume":
        vm = calc.column_void_volume(args.length, args.diameter, args.porosity)
        print(f"Approximate void volume Vm = {vm:.2f} mL (porosity {args.porosity:g})")
    return 0


def cmd_adjust(kb: Optional[KnowledgeBase], args: argparse.Namespace) -> int:
    if args.rules:
        for rule in calc.ADJUSTMENT_RULES:
            print(_heading(rule["parameter"]))
            print(_wrap(rule["isocratic"], "              ", "  Isocratic:  "))
            print(_wrap(rule["gradient"], "              ", "  Gradient:   "))
        print("\nSummary in our own words of the harmonized USP <621> / Ph. Eur. 2.2.46 text; the current")
        print("official chapter and the monograph take precedence. System suitability must always be met.")
        return 0
    if not (args.original and args.new and args.flow):
        raise ValueError("give --from, --to and --flow (or --rules to list the allowed adjustments)")
    original, new = calc.parse_column(args.original), calc.parse_column(args.new)
    segments = calc.timetable_to_segments(args.timetable) if args.timetable else None
    r = calc.scale_method(original, new, args.flow, args.injection, segments, args.new_flow, gradient=args.gradient)
    status = "within" if r["l_over_dp_within_limits"] else "OUTSIDE"
    print(f"Column: {r['original_column']}  ->  {r['new_column']}")
    print(f"L/dp:   {r['l_over_dp_original']:,.0f} -> {r['l_over_dp_new']:,.0f} "
          f"({r['l_over_dp_change_percent']:+.1f}%, {status} −25% to +50%)")
    print(f"Flow:   {args.flow:g} -> {r['flow_rate_calculated']:.3f} mL/min (scaled)")
    if args.new_flow is not None:
        verdict = "allowed" if r["flow_within_limits"] else "NOT an allowed adjustment"
        print(f"Flow used: {r['flow_rate_used']:.3f} mL/min ({r['flow_change_percent']:+.1f}% from scaled, {verdict})")
    if "injection_volume" in r:
        print(f"Injection volume: {args.injection:g} -> {r['injection_volume']:.1f} µL")
    if segments is not None:
        new_times = calc.segments_to_timetable(r["gradient_times"], start=float(args.timetable[0]))
        print("Gradient timetable (min): " + ", ".join(f"{t:g}" for t in args.timetable)
              + "  ->  " + ", ".join(f"{t:.2f}" for t in new_times))
    for note in r["notes"]:
        print(_wrap(note, "        ", "NOTE:   "))
    print("Check system suitability after any adjustment; see 'hplc-ts adjust --rules'.")
    return 0


# --------------------------------------------------------------------------- build


def cmd_build(kb: KnowledgeBase, args: argparse.Namespace) -> int:
    root = Path(args.root) if args.root else kb.root.parent
    files = build_outputs(kb)
    if args.check:
        stale = stale_outputs(root, files)
        if stale:
            print("Generated files are out of date. Run 'hplc-ts build' and commit the result:")
            for rel in stale:
                print(f"  {rel}")
            return 1
        print(f"All {len(files)} generated files are up to date.")
        return 0
    changed = write_outputs(root, files)
    print(f"{len(files)} generated files, {len(changed)} written or removed.")
    if args.html:
        Path(args.html).write_text(single_file_html(root / "web"), encoding="utf-8")
        print(f"Single-file web app written to {args.html}")
    return 0


# --------------------------------------------------------------------------- parser


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="hplc-ts", description="HPLC troubleshooting knowledge base and calculators.")
    p.add_argument("--version", action="version", version=f"hplc-troubleshooter {__version__}")
    p.add_argument("--kb", help="path to a kb/ folder (default: bundled knowledge base)")
    sub = p.add_subparsers(dest="command", required=True)

    s = sub.add_parser("list", help="list symptoms by category, and procedures")
    s.add_argument("--category", help="only this category id")
    s.set_defaults(func=cmd_list)

    s = sub.add_parser("search", help="search symptoms and procedures")
    s.add_argument("query", nargs="+")
    s.add_argument("--limit", type=int, default=8)
    s.set_defaults(func=cmd_search)

    s = sub.add_parser("show", help="show a symptom or procedure")
    s.add_argument("id")
    s.add_argument("--format", choices=["text", "json", "yaml"], default="text")
    s.set_defaults(func=cmd_show)

    s = sub.add_parser("triage", help="answer questions to rank the causes of a symptom")
    s.add_argument("id")
    s.set_defaults(func=cmd_triage)

    c = sub.add_parser("calc", help="system-suitability calculators")
    csub = c.add_subparsers(dest="kind", required=True)
    x = csub.add_parser("plates", help="plate number N")
    x.add_argument("--tr", type=float, required=True, help="retention time")
    x.add_argument("--wh", type=float, help="peak width at half height")
    x.add_argument("--w", type=float, help="tangent (baseline) width")
    x = csub.add_parser("tailing", help="symmetry (tailing) factor")
    x.add_argument("--w005", type=float, required=True, help="peak width at 5%% height")
    x.add_argument("--d", type=float, required=True, help="front half-width at 5%% height")
    x = csub.add_parser("resolution", help="resolution between two peaks")
    for name in ("tr1", "tr2"):
        x.add_argument(f"--{name}", type=float, required=True)
    for name in ("wh1", "wh2", "w1", "w2"):
        x.add_argument(f"--{name}", type=float)
    x = csub.add_parser("k", help="retention factor")
    x.add_argument("--tr", type=float, required=True)
    x.add_argument("--t0", type=float, required=True, help="dead (void) time")
    x = csub.add_parser("alpha", help="separation factor")
    x.add_argument("--tr1", type=float, required=True)
    x.add_argument("--tr2", type=float, required=True)
    x.add_argument("--t0", type=float, required=True)
    x = csub.add_parser("sn", help="signal-to-noise ratio")
    x.add_argument("--height", type=float, required=True, help="peak height H")
    x.add_argument("--noise", type=float, required=True, help="peak-to-peak noise h of a blank")
    x = csub.add_parser("pv", help="peak-to-valley ratio")
    x.add_argument("--hp", type=float, required=True)
    x.add_argument("--hv", type=float, required=True)
    x = csub.add_parser("rsd", help="%%RSD of replicate values")
    x.add_argument("values", nargs="+")
    x = csub.add_parser("rsd-limit", help="maximum permitted %%RSD (system repeatability)")
    x.add_argument("--b", type=float, required=True, help="upper content limit minus 100 (e.g. 2.0)")
    x.add_argument("--n", type=int, required=True, choices=[3, 4, 5, 6])
    x = csub.add_parser("column-volume", help="approximate column void volume")
    x.add_argument("--length", type=float, required=True, help="mm")
    x.add_argument("--diameter", type=float, required=True, help="mm")
    x.add_argument("--porosity", type=float, default=0.65)
    c.set_defaults(func=cmd_calc, needs_kb=False)

    a = sub.add_parser("adjust", help="scale a method to new column dimensions (USP <621> allowed adjustments)")
    a.add_argument("--from", dest="original", help="original column, e.g. 250x4.6x5 (mm x mm x µm)")
    a.add_argument("--to", dest="new", help="new column, e.g. 150x4.6x3")
    a.add_argument("--flow", type=float, help="original flow rate, mL/min")
    a.add_argument("--new-flow", type=float, help="flow actually used on the new column (default: scaled)")
    a.add_argument("--injection", type=float, help="original injection volume, µL")
    a.add_argument("--timetable", type=lambda s: [float(v) for v in s.split(",")],
                   help="gradient timetable times, e.g. 0,2,20,25")
    a.add_argument("--gradient", action="store_true", help="gradient method (implied by --timetable)")
    a.add_argument("--rules", action="store_true", help="list the allowed adjustments")
    a.set_defaults(func=cmd_adjust, needs_kb=False)

    v = sub.add_parser("validate", help="validate the knowledge base")
    v.add_argument("--partial", action="store_true")
    v.add_argument("--quiet", action="store_true")

    b = sub.add_parser("build", help="regenerate web data, Markdown docs and SKILL.md")
    b.add_argument("--check", action="store_true", help="fail if generated files are out of date")
    b.add_argument("--root", help="repository root (default: parent of the kb folder)")
    b.add_argument("--html", help="also write a single-file web app to this path")
    b.set_defaults(func=cmd_build)
    return p


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "validate":
        forwarded: List[str] = []
        if args.kb:
            forwarded += ["--kb", args.kb]
        if args.partial:
            forwarded.append("--partial")
        if args.quiet:
            forwarded.append("--quiet")
        return validate_main(forwarded)
    try:
        kb = None
        if getattr(args, "needs_kb", True):
            kb = load(Path(args.kb) if args.kb else None)
        return args.func(kb, args)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
