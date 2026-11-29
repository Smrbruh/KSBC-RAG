# Contributing

This repository accompanies preliminary research. Start with the
[research audit](research/AUDIT.md) and [reproducibility guide](docs/REPRODUCIBILITY.md).

Explain the scientific question and evidence behind each proposed change.
Keep proposed methods distinct from executable experiments. Do not edit the
original archive snapshot. Document manuscript revisions and preserve authorship.

Run `python -m unittest discover -s tests -v` and
`python experiments/verify.py` before opening a pull request. Regenerate plots
when data or plotting code change. Build the paper for LaTeX changes.

Data contributions need a source, version, license, annotation protocol and
privacy assessment. Never submit identifiable learner data or credentials.
Changes to claims require supporting results and a discussion of limitations.
Do not report a constructed example as an empirical experiment.

Contributors must have authority to contribute. Independently owned code is
licensed Apache-2.0 and independently owned manuscript material CC BY 4.0; reused
third-party material keeps its own license and attribution. See
[licensing](docs/LICENSING.md). Third-party notices must remain intact.
