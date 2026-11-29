# Reproduced results

The tables and figures describe the original DärisAI baseline. There are no
measured KSBC-RAG results in this release.

| Artifact | Origin |
|---|---|
| [reanalysis.txt](reanalysis.txt) | Supplied stdout, reproduced exactly |
| [worked_example.txt](worked_example.txt) | Supplied constructed example, reproduced exactly |
| [metrics.json](metrics.json) | Full-precision macro averages computed from archived rankings |
| [benchmark SVG](../docs/assets/benchmark-light.svg) | Deterministically plotted metric coordinates |
| [benchmark PDF](../docs/assets/benchmark-light.pdf) | Vector export for scientific use |

All original outputs are also preserved in `research/original/`. Figures are
descriptive; no statistical uncertainty or significance is estimated. The example
uses invented inputs deliberately specified in the manuscript, not observations.

Reproduction: `python experiments/verify.py` from the repository root.

Source credit: original DärisAI contributors, MIT; see [NOTICE](../NOTICE).
