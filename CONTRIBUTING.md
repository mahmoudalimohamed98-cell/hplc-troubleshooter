# Contributing

Thank you for helping make HPLC troubleshooting easier for everyone. Most
contributions come from people who run chromatographs, not from programmers,
and the project is set up so that you can help either way.

## Ways to help

| You want to… | Do this |
|---|---|
| Report a technical error, a safety problem or an outdated regulatory statement | Open a **Correction** issue |
| Suggest a symptom, cause or check that is missing | Open a **New symptom** issue |
| Share a real case you solved | Open a **New symptom** issue and describe it (anonymized) |
| Report a problem with the web app or the CLI | Open a **Bug** issue |
| Edit content yourself | Edit the YAML and open a pull request (below) |

### Keep it confidential

Never post confidential information: product or project names, method details
that belong to your company, batch numbers, instrument serial numbers or
anything covered by your employer's confidentiality rules. Describe the
chemistry and the symptom in general terms instead ("a basic API on a C18
column at pH 6").

## Editing the knowledge base

Each symptom is one file, `kb/symptoms/<category>/<id>.yaml`; each procedure
is one file, `kb/procedures/<id>.yaml`. Before writing, read the
[style guide](docs/style-guide.md) and use
[`kb/symptoms/peak-shape/peak-tailing.yaml`](kb/symptoms/peak-shape/peak-tailing.yaml)
as the model.

Content rules in short:

1. **Your own words.** Never copy text from books, articles or vendor manuals;
   cite them in `references` instead (add new sources to `kb/references.yaml`).
2. **Accuracy over completeness.** If you are not sure of a number, leave it out
   or label it typical.
3. **Vendor-neutral**, American English, plain text, SI units.
4. **Regulatory numbers live in one place** ([docs/calculators.md](docs/calculators.md)
   and `hplc_troubleshooter/calculators.py`); symptom text refers to them.

### Small changes in the browser

Open the file on GitHub, click the pencil icon, edit, and propose the change.
The checks run automatically; a maintainer regenerates the derived files if
needed.

### Changes on your computer

```bash
git clone https://github.com/mahmoudalimohamed98-cell/hplc-troubleshooter
cd hplc-troubleshooter
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

hplc-ts validate        # schema and cross-reference checks
hplc-ts build           # regenerate web/data/kb.js, docs/kb/ and SKILL.md
pytest -q               # Python tests
node --test tests/js/*.test.cjs   # JavaScript calculator tests (Node 18+)
```

Commit the YAML **and** the regenerated files. CI fails when
`hplc-ts build --check` finds generated files that are out of date.

Open `web/index.html` in a browser to see your change in the web app.

## Review

Every content change is reviewed by at least one maintainer or reviewer with
hands-on chromatography experience. Reviewers check:

- Is it technically correct and safe? Does it apply broadly, not only to one instrument?
- Are causes ordered by likelihood and do the checks really confirm or rule them out?
- Would this fix be a method change in a GMP laboratory, and does the entry say so?
- Are sources cited and the text original?

## Code contributions

- Python 3.9+, PyYAML as the only runtime dependency.
- The web app stays framework-free with no build step; keep it working from `file://`.
- The JavaScript calculators (`web/calculators.js`) and Python calculators must
  both pass [`tests/vectors/calculators.json`](tests/vectors/calculators.json).
  Add a vector for every new calculation.
- Escape all knowledge-base text before inserting it into HTML.

## Releases

1. Update `__version__` in `hplc_troubleshooter/__init__.py` and `CITATION.cff`.
2. Add the changes to `CHANGELOG.md`.
3. Run `hplc-ts build`, commit, tag `vX.Y.Z` and create a GitHub release.

## License of contributions

By contributing you agree that your code is released under the MIT license and
your content under CC BY 4.0, the same licenses as the project. Please follow
the [Code of Conduct](CODE_OF_CONDUCT.md).
