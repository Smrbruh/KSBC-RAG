# Release-candidate verification

Checked 2026-11-29. This audit does not establish author approval or peer review.

| Check | Result |
|---|---|
| Supplied archive | All eight files inspected and preserved byte-for-byte; SHA-256 manifest retained |
| Working projection | 30 rows × five methods match pinned JSON after one documented correction |
| Metrics | All archived stdout and manuscript aggregates reproduced |
| Constructed example | Exact optimum and greedy output agree; feasible subset and diminishing-returns checks pass |
| Tests | Six tests pass locally and across Python 3.10/3.12/3.14 in CI |
| Plot pipeline | Runs from pinned direct dependencies; numeric coordinates match committed JSON |
| Manuscript | Tectonic 0.17.0 builds seven pages; no undefined references/citations or overfull horizontal boxes |
| PDF review | All pages rendered; architecture, equations, tables and bibliography inspected locally |
| SVG and plot review | Light/dark assets generated; local raster inspection; inline presentation attributes support scientific importers |
| Citation metadata | CITATION.cff validates against the official 1.2.0 JSON schema |
| Bibliography | Fifteen identifiable sources; BKT publication-year conflict recorded |
| GitHub README | Server-rendered HTML includes 20 math-renderer elements and four picture groups; local file links verified |
| Reproducibility archive | ZIP CRC checks and tests pass after extraction to a separate directory |
| Social preview | 1280×640 PNG generated and visually inspected; not uploaded to repository settings |
| Publication | Private preparation; release must remain draft pending the documented gate |
| DOI | None assigned or reserved; Zenodo metadata prepared, integration not enabled |

The first complete successful workflow is
[Research verification](https://github.com/Smrbruh/KSBC-RAG/actions/runs/46244448544).
Subsequent commits receive the same workflow; inspect the latest run associated
with the release target before publication.

## Concrete remaining blockers

1. Confirm author ownership/authority for the supplied manuscript and two scripts;
   then apply the requested licenses only to independently owned materials.
2. Obtain author approval of the prepared PDF, repository and release notes,
   including the preliminary funding/conflict declarations and BKT date discrepancy.
3. Complete GitHub browser visual review and configure the supplied social-preview
   image. Computer Use stopped because it could not confidently identify the
   current Edge URL; no alternate UI automation was used to bypass that stop.
4. Connect the repository owner's Zenodo account if DOI deposition is desired.

GitHub HTML inspection is structural, not a screenshot-level browser review.
The presence of math-renderer elements does not prove client-side math layout.
Local PDF/figure reviews do not establish the live GitHub page's exact rendering.

## Known technical and scientific limits

The TeX engine reports underfull boxes and font-selection warnings; rendered pages
are legible without observed clipping. TeX bundle downloads and cross-platform
font differences prevent a claim of bitwise PDF reproducibility. Core calculation
outputs are deterministic. Plot dependency versions from the local environment
are recorded separately.

The full KSBC-RAG architecture, calibrated learner model, tokenizer-aware selector,
independent benchmark and learner study do not exist in this release. No fabricated
implementation or experimental outcome was introduced.
