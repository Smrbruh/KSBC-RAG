# KSBC-RAG v0.1.0 — Research Manuscript & Mathematical Foundations

**Prerelease. Preliminary research manuscript; not peer-reviewed.**

Bakdaulet Sotsial · School of Cybersecurity, Astana IT University, Kazakhstan · CS-2508.

This release packages the mathematical foundations of knowledge-state-aware,
budget-constrained retrieval for educational RAG. The research asks how uncertain
confusion signals can guide evidence selection under a finite context budget.
The full adaptive architecture is proposed, not implemented or evaluated here.

## Scientific contents

- A formal signal-conditioned retrieval problem and a relevance-plus-coverage
  objective, with normalization, monotonicity and submodularity established for
  fixed nonnegative weights and scores in [0,1].
- A practical density-greedy selection procedure with a best-singleton comparison.
  No classical 1−1/e guarantee is assigned to this specific heuristic.
- Reanalysis of 30 archived synthetic queries from the original DärisAI project,
  against one 40-segment Russian lecture, with corrected metric terminology.
- An exhaustive three-candidate worked example and a prospective evaluation,
  learner-study and privacy protocol.

## Reproduced evidence

| Method | Hit@4 | Macro Recall@4 | MRR@4 |
|---|---:|---:|---:|
| Dense | .7000 | .4222 | .5722 |
| BM25 + expansion | .8000 | .5078 | .7222 |
| Hybrid without expansion | .6667 | .4361 | .5250 |
| Hybrid | .8667 | .5217 | .6222 |
| Hybrid temporal | .8667 | .4939 | .7000 |

The original field `recall@4` is Hit@4. Temporal fusion improves first-hit rank
relative to hybrid, while reducing macro recall. No statistical significance or
general superiority is asserted. The toy optimum A+C has utility 1.260 and costs
580/600 constructed tokens; this is not a learner-outcome experiment.

## Provenance and corrections

Original archive files are retained byte-for-byte with SHA-256 hashes. The working
CSV corrects ret-03 lexical rank 4 from segment 11 to 15 to match the pinned JSON;
none of the aggregate metrics changes. The maintained LaTeX source differs from
the supplied archive only by one layout-only edit (removing an orphan declarations
page break) and the author's confirmed declaration update. No scientific content
or authorship is replaced.

DärisAI contributors retain credit for the prototype and benchmark. Pinned source:
`8d43dca01a0b0abcd626ea1b97f7a6eda30c29dc`; the original MIT notice is included.
The BKT bibliography date differs between Springer (1994) and Crossref (1995);
the manuscript's 1995 value is preserved and the discrepancy is documented.

## Declarations

Author: Bakdaulet Sotsial, sole author, School of Cybersecurity, Astana IT
University, Kazakhstan, group CS-2508.
Funding: no external funding.
Competing interests: the author declares none.
Licensing: independently owned code is Apache-2.0; independently owned manuscript
material is CC BY 4.0; reused DärisAI material remains MIT with attribution.
AI assistance: AI-assisted drafting, literature checking and reproducibility
tooling were used; the author is responsible for all scientific claims and for
independent verification of the mathematics, sources and results.

## Assets and reproduction

- `KSBC-RAG-v0.1.0.pdf`: rebuilt, visually reviewed seven-page manuscript.
- `KSBC-RAG-v0.1.0-latex.zip`: self-contained LaTeX source, build instructions,
  citation and scoped license notices.
- `KSBC-RAG-v0.1.0-reproducibility.zip`: manuscript, original files, attributed
  data, scripts, tests, figures, audit and CI workflow.
- `SHA256SUMS`: digests of all four release assets.
- `social-preview.png`: 1280×640 repository social-preview image.

Run `python experiments/verify.py` and
`python -m unittest discover -s tests -v` after extracting the reproducibility
package. Core calculations use the Python standard library. See the included
reproducibility guide for pinned plotting dependencies and Tectonic 0.17.0.

## Validation and limits

Eight local tests pass, including a licensing/declaration consistency check.
GitHub Actions verifies calculations on Python 3.10, 3.12 and 3.14, regenerates
figures and compiles the manuscript. No embedding model or LLM is rerun. Language
and evaluation split are confounded, labels are not independent, and temporal
offsets derive from relevant segments. Learning gains, scalability and calibrated
learner-state inference remain untested.

## Publication status

The repository is public and this is a prerelease, not a peer-reviewed
publication and not an acceptance. The repository social-preview setting is
web-UI only: GitHub exposes no API for it, so the image is committed and attached
here. Zenodo metadata is prepared; no DOI has been minted, reserved or implied.
