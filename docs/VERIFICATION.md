# Release-candidate verification

Checked 2026-11-29 at the release commit tagged `v0.1.0`. This audit establishes
technical, scientific and licensing consistency. It does not establish peer
review, and it does not convert any proposed component into a validated result.

| Check | Result |
|---|---|
| Supplied archive | All eight files inspected and preserved byte-for-byte; SHA-256 manifest re-verified |
| Working projection | 30 rows × five methods match pinned JSON after one documented correction |
| Metrics | All archived stdout and manuscript aggregates reproduced |
| Constructed example | Exact optimum A+C (1.260 utility, 580/600 tokens) and greedy output agree; feasibility and diminishing-returns checks pass |
| Tests | Eight local tests pass on Python 3.14.4, including a new licensing/declaration consistency test; CI runs the suite on Python 3.10, 3.12 and 3.14 |
| Plot pipeline | Regenerated in CI from pinned direct dependencies; numeric coordinates checked against committed JSON |
| Manuscript | Tectonic 0.17.0 builds seven pages; no undefined references, undefined citations or overfull horizontal boxes |
| PDF review | Pages rendered and inspected: title page, TikZ architecture, equations (1)–(12), Proposition 1 proof, tables, declarations and bibliography are legible and unclipped |
| Mathematical statements | Equations, the marginal-gain derivation and the submodularity proof re-checked against the audit; the 1−1/e knapsack guarantee remains explicitly not claimed for the density-greedy procedure |
| SVG and plot review | Light/dark assets regenerated previously and re-inspected; inline presentation attributes preserved |
| Citation metadata | `CITATION.cff` validates against the official CFF 1.2.0 JSON schema; `license: Apache-2.0` with CC BY 4.0 for the manuscript stated in the abstract and preferred citation |
| Deposit metadata | `.zenodo.json` is valid JSON with open access, CC BY 4.0, and no fabricated identifier |
| Bibliography | Fifteen identifiable sources; BKT publication-year discrepancy recorded |
| GitHub README | Server-rendered GFM HTML contains four `<picture>` groups, four images and 40 math-renderer spans; local file links verified |
| Licensing | Apache-2.0 code scope, CC BY 4.0 manuscript scope and MIT third-party scope agree across `LICENSE`, `NOTICE`, `CITATION.cff`, `.zenodo.json`, `README.md` and the manuscript declarations |
| Release assets | PDF, LaTeX source archive and reproducibility archive rebuilt; `SHA256SUMS` regenerated from the new bytes |
| Reproducibility archive | ZIP CRC checks pass; tests pass after extraction to a separate directory |
| Social preview | 1280×640 PNG verified (under 1 MB), committed and attached to the release; the repository setting itself is web-UI only |
| Publication | Repository public; `v0.1.0` published as a prerelease; no acceptance claim |
| DOI | None assigned or reserved; Zenodo metadata prepared, integration not enabled |

## Social preview and DOI

GitHub exposes no REST or GraphQL endpoint for the repository social-preview
setting; it is reachable only through *Settings → Social preview* in the web UI.
No authenticated browser session was available to this automated run, so the
image is committed and attached to the release but the repository setting remains
manual. This is documented rather than worked around.

Zenodo integration requires the repository owner's Zenodo account. No Zenodo
credential was available, so no deposit was attempted and no DOI was minted or
reserved. A DOI may only be reported if Zenodo returns one.

## Known technical and scientific limits

The TeX engine reports underfull boxes and font-selection warnings; rendered pages
are legible without observed clipping. TeX bundle downloads and cross-platform
font differences prevent a claim of bitwise PDF reproducibility. Core calculation
outputs are deterministic. Plot dependency versions from the local environment
are recorded separately.

The full KSBC-RAG architecture, calibrated learner model, tokenizer-aware selector,
independent benchmark and learner study do not exist in this release. No fabricated
implementation or experimental outcome was introduced.
