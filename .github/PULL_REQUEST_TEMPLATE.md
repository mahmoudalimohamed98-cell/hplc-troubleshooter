## What this changes

<!-- One or two sentences. Link the issue if there is one. -->

## Checklist

- [ ] I followed the [style guide](../docs/style-guide.md) and wrote the text in my own words
- [ ] Sources are cited in `references` (new sources added to `kb/references.yaml`)
- [ ] `hplc-ts validate` passes
- [ ] I ran `hplc-ts build` and committed the regenerated files
- [ ] `pytest -q` passes (and `node --test tests/js/*.test.cjs` for calculator changes)
- [ ] No confidential product, method, batch or company information

## For reviewers

- [ ] Technically correct and safe, and not specific to one instrument model
- [ ] Causes ordered by likelihood; checks really confirm or rule them out
- [ ] Method changes and GMP implications are flagged where relevant
