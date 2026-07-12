# Contributing to APQC PCF — Master Integration Map

Thanks for forking or starring this repo — this doc is for you.

## Ways to contribute

**Extend the framework coverage**
- Add or refine L4/L5 process detail in `skill/references/`
- Add new integration flows to `skill/references/integration-matrix.md`
- Add or update KPI benchmarks in `skill/references/kpis-master.md`

**Improve the interactive map**
- `index.html` is a single self-contained file — no build step required
- Open it directly in a browser to test changes
- Keep it dependency-free; this is a deliberate design constraint

**Improve the Claude skill package**
- `skill/SKILL.md` is the entry point Claude reads to decide when to trigger
- `skill/scripts/quick-reference.py` is a CLI helper — PRs welcome for new lookup modes
- If you extend the skill, update `skill/SKILL.md`'s description so triggering stays accurate

**Report gaps or errors**
- Open an issue if you spot an inaccuracy against the official APQC PCF (v7.3, cross-industry)
- Open an issue if a Figma diagram pattern in `skill/references/figma-integration.md` doesn't generate correctly

## Submitting changes

1. Fork the repo
2. Make your changes on a branch
3. Test `index.html` locally (`open index.html` or `python3 -m http.server`)
4. Open a PR with a short description of what changed and why

## Ground rules

- Keep `index.html` dependency-free and single-file
- Cite the official APQC PCF when adding new taxonomy content: https://www.apqc.org/process-classification-framework
- MIT licensed — your contributions will be too

## Questions

Open an issue. Response times may vary, but this repo is actively maintained.
