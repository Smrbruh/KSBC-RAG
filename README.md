<div align="center">

# KSBC-RAG

### Beyond Relevance: Knowledge-State-Aware Context Optimization<br>for Signal-Driven Retrieval-Augmented Generation

**Bakdaulet Sotsial**  
[ORCID 0009-0007-1515-4773](https://orcid.org/0009-0007-1515-4773)  
School of Cybersecurity · Astana IT University · Kazakhstan  
CS-2508

**Preliminary research manuscript · November 2026 · Not peer-reviewed**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24648831.svg)](https://doi.org/10.5281/zenodo.24648831) [![ORCID](https://img.shields.io/badge/ORCID-0009--0007--1515--4773-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0007-1515-4773)

[Paper](paper/KSBC-RAG.pdf) · [Zenodo preprint](https://doi.org/10.5281/zenodo.24648831) · [LaTeX](paper/main.tex) · [Results](results/README.md) · [Reproduce](docs/REPRODUCIBILITY.md) · [Release v0.1.1](https://github.com/Smrbruh/KSBC-RAG/releases/tag/v0.1.1) · [Citation](#citation)

</div>

---

**Research question.** Which evidence should a tutor retrieve when a learner can signal confusion but cannot yet formulate a question—and the context must fit a fixed token budget?

KSBC-RAG studies **knowledge-state-aware, budget-constrained retrieval**. Its mathematical core combines relevance with diminishing-return coverage of likely knowledge gaps. This repository contains the manuscript, its mathematical worked example, and a reproducible audit of an existing retrieval benchmark.

> **Evidence boundary:** the full KSBC-RAG architecture is proposed. The executable artifacts recompute archived DärisAI rankings and verify a constructed three-chunk example. They do not run an adaptive tutor or measure learning gains. This is the `v0.1.1` prerelease of a preliminary manuscript archived as a Zenodo preprint (DOI [10.5281/zenodo.24648831](https://doi.org/10.5281/zenodo.24648831)). The DOI records the preprint; it is not peer review, acceptance or experimental validation.

## Abstract

Semantic relevance alone does not establish whether an explanation addresses a learner's difficulty. A timestamped confusion event is uncertain evidence about a latent knowledge gap, rather than an explicit query or a diagnosis. KSBC-RAG proposes using that evidence to infer concept priorities, retrieve authorized course material and prerequisites, and select context under a strict token budget. A nonnegative, saturating coverage objective is normalized, monotone and submodular when its scores remain fixed. A retrospective analysis of 30 synthetic queries from the original DärisAI benchmark exposes a trade-off between first-hit rank and relevance coverage. That evidence motivates the proposed design; it does not validate the adaptive system. Independent multilingual retrieval evaluation and a consented learning study remain future work.

## Method at a glance

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/architecture-dark.svg">
  <img alt="Proposed pipeline: question or timestamp, uncertain learner state, authorized hybrid and prerequisite retrieval, budgeted selection, and grounded tutoring with consented feedback." src="docs/assets/architecture-light.svg" width="1100">
</picture>

A confusion signal may reflect a prerequisite gap, unfamiliar notation, distraction, or another cause. The model retains uncertainty and an unknown class. Candidate retrieval respects source permissions before ranking and graph expansion. Selection uses fixed priorities within one pass; diagnostic feedback may trigger a new pass.

| Contribution | Established in this release | Still proposed |
|---|---|---|
| Signal-conditioned formulation | Explicit state, evidence and budget variables | Calibrated inference from real signals |
| Gap-weighted coverage objective | Analytical diminishing-returns proof | Instructional utility of the surrogate |
| Practical budgeted selection | Exact and greedy agreement on one constructed instance | General selector and tokenizer integration |
| Retrieval metric audit | Five archived baselines reproduced from 30 queries | Independent multi-lecture evaluation |
| Prospective evaluation protocol | Baselines, ablations and privacy constraints | Ethics approval and learner study |

## Mathematical formulation

Let $A$ be the authorized, deduplicated candidate pool; $S\subseteq A$ the selected context; $c_d>0$ the serialized token cost; $r_d,u_d,v_{id}\in[0,1]$ relevance, source quality and concept coverage; and $w_i,\alpha,\beta\ge0$ fixed weights.

**Objective and token constraint**

$$
F(S)=\alpha\sum_{d\in S}r_du_d
+\beta\sum_{i\in\mathcal C}w_i\left[1-\prod_{d\in S}(1-v_{id}u_d)\right]
$$

$$
S^*\in\underset{S\subseteq A}{\arg\max}\ F(S)
\qquad\text{subject to}\qquad\sum_{d\in S}c_d\le B_t
$$

$$
B_t=\max\left\lbrace 0,\ L-T_{\mathrm{sys}}-T_{\mathrm{hist}}-T_q-T_{\mathrm{out}}-T_{\mathrm{margin}}\right\rbrace
$$

The budget reserves output capacity and counts citation wrappers and separators. A final tokenizer check is required; the supplied example uses constructed costs. Coverage is a utility surrogate, **not a probability of learning**.

**Marginal gain**

$$
\Delta(e\mid S)=F(S\cup\lbrace e\rbrace)-F(S)
=\alpha r_eu_e+\beta\sum_i w_i v_{ie}u_e\prod_{d\in S}(1-v_{id}u_d)
$$

**Submodularity theorem (Proposition 1 in the manuscript).** Under the fixed-score assumptions above, $F(\varnothing)=0$, $F$ is monotone, and

$$
S\subseteq T,\quad e\notin T
\quad\Longrightarrow\quad
\Delta(e\mid S)\ge\Delta(e\mid T)\ge0.
$$

Every additional factor in the product lies in $[0,1]$, so adding evidence cannot increase the coverage marginal. The relevance term is modular. This is a property of the set function, not a guarantee about pedagogy, candidate recall, or a trained model. Updating weights during selection invalidates the fixed-objective premise.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/diminishing-returns-dark.svg">
  <img alt="Illustrative coverage with v=0.5 rises toward one while marginal gain halves with each additional chunk. Mathematical values, not experimental outcomes." src="docs/assets/diminishing-returns-light.svg" width="1100">
</picture>

### Selection procedure

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/algorithm-dark.svg">
  <img alt="Freeze candidates and scores; repeatedly add the feasible positive-gain item with highest marginal gain per token; compare the best singleton; serialize and verify the budget." src="docs/assets/algorithm-light.svg" width="1100">
</picture>

Ties use stable source IDs. With $m$ candidates, $n$ concepts and at most $K$ selected chunks, the proposed dense implementation costs $O(Kmn)$ time and $O(mn)$ coverage storage. The classical knapsack-constrained $1-1/e$ result requires a suitable algorithm; **that guarantee is not claimed for this density-greedy procedure**. See the [mathematical audit](research/AUDIT.md).

## Preliminary evidence: archived retrieval

The **original DärisAI team** produced the benchmark, rankings and baseline retriever. This repository preserves their [MIT notice](LICENSES/MIT-DarisAI.txt) and [pinned provenance](datasets/darisai/README.md). No embedding model, generator or retriever was rerun.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/benchmark-dark.svg">
  <img alt="Five archived baselines on Hit@4, macro Recall@4 and MRR@4. Hybrid and temporal hybrid tie on hit rate; hybrid has highest recall; BM25 has highest MRR." src="docs/assets/benchmark-light.svg" width="1100">
</picture>

| Archived approach | Hits / 30 | Hit@4 | Macro Recall@4 | MRR@4 |
|---|---:|---:|---:|---:|
| Dense only | 21 | 0.7000 | 0.4222 | 0.5722 |
| BM25 + query expansion | 24 | 0.8000 | 0.5078 | **0.7222** |
| Hybrid RRF, no expansion | 20 | 0.6667 | 0.4361 | 0.5250 |
| Hybrid RRF | 26 | **0.8667** | **0.5217** | 0.6222 |
| Hybrid temporal RRF | 26 | **0.8667** | 0.4939 | 0.7000 |

Bold denotes the largest observed value, not statistical significance. The upstream `recall@4` is a **binary hit indicator**. Macro Recall@4 here averages the fraction of relevant segments retrieved per query; MRR@4 averages reciprocal first-hit rank.

Temporal fusion ties hybrid in Hit@4, raises MRR@4 by **0.0778**, and reduces macro Recall@4 by **0.0278**. BM25 has the highest MRR@4. No approach dominates every metric.

**Scope:** one 40-segment Russian lecture; ten RU, ten EN and ten KK synthetic queries. All KK cases are holdout; RU/EN cases are tuning data. Signal offsets derive from relevant segments. These choices prevent claims about independent temporal signals, general multilingual robustness, or educational effectiveness.

[Machine-readable values](results/metrics.json) · [Archived stdout](results/reanalysis.txt) · [Publication-quality PDF plot](docs/assets/benchmark-light.pdf)

### Constructed example, not an experiment

With a 600-token budget and concept priorities $(0.2,0.8)$, the manuscript compares relevance-first evidence with complementary prerequisite coverage:

| Chunks | Tokens | Objective | Interpretation |
|---|---:|---:|---|
| A + B | 600 | 0.566 | Two overlapping Bayes explanations |
| A + C | 580 | 1.260 | Bayes + conditional-probability prerequisite |
| B + C | 580 | 1.230 | Alternative complementary pair |

Exhaustive enumeration finds A+C; the supplied density-greedy example selects C then A. These deliberately chosen values illustrate the objective and cannot establish learning benefit.

## Relationship to existing approaches

| Approach | Established focus | KSBC-RAG's proposed extension |
|---|---|---|
| [RAG](https://arxiv.org/abs/2005.11401), dense and [BM25](https://doi.org/10.1561/1500000019) | Query-relevant evidence | Partially observed learner information needs |
| [RAPTOR](https://arxiv.org/abs/2401.18059) | Hierarchical retrieval through recursive summaries | Uncertainty-weighted prerequisite priorities |
| [TutorLLM](https://arxiv.org/abs/2502.15709) | Knowledge tracing combined with retrieval | Sparse confusion signals and budgeted coverage |
| [AdaGReS](https://arxiv.org/abs/2512.25052) | Redundancy-aware token-budgeted selection | Fixed, nonnegative gap-weighted coverage surrogate |
| [DärisAI](https://github.com/Nurzhigittt/project-darisai/tree/8d43dca01a0b0abcd626ea1b97f7a6eda30c29dc) | Lecture-local lexical, dense and temporal fusion | Learner-state conditioning and token-aware packing |

These are conceptual comparisons, not head-to-head results. No priority claim is made for knowledge tracing with RAG, temporal retrieval, hierarchical indexing or budgeted selection. See the [15-reference audit](research/REFERENCES.md).

## Reproduce this release

Python 3.10+; standard library only for core calculations. From the repository root:

```sh
python experiments/reanalyse.py
python experiments/worked_example.py
python experiments/verify.py
python -m unittest discover -s tests -v
```

Recompute directly from the original JSON:

```sh
python experiments/reanalyse.py datasets/darisai/retrieval-final.json
```

Regenerate figures and build the paper (Tectonic 0.17.0 on PATH):

```sh
python -m pip install -r experiments/requirements-figures.txt
python experiments/make_figures.py
python experiments/build_paper.py
python experiments/package_release.py
```

The first LaTeX build needs network access for TeX packages. See [environment details and expected outputs](docs/REPRODUCIBILITY.md). CI runs verification across Python versions and compiles the manuscript; it does not simulate missing components.

```text
paper/         Manuscript, rebuilt PDF and build notes
research/      Original archive, checksums, proof and reference audits
experiments/   Metric reanalysis, toy example, plotting and packaging
datasets/      Attributed, pinned DärisAI rankings and data card
results/       Reproduced stdout and machine-readable metrics
docs/          Reproducibility, licenses, publication gate and SVG assets
tests/         Metric, integrity and mathematical regression checks
```

## Limitations and threats to validity

- **Evidence:** one small synthetic fixture with project-authored labels; no independent annotation, human participants, confidence intervals or learning outcomes.
- **Confounding and leakage:** language coincides with split; offsets are answer-derived; aliases were reviewed against the lecture corpus.
- **Model assumptions:** mastery estimates and prerequisite graphs can be wrong. Coverage is not mastery; confusion is not an incorrect answer.
- **Optimization:** fixed nonnegative scores are required. Costs need validation after serialization. The general selector is not implemented here.
- **Scope and safety:** no measured corpus-scale latency, cost savings, privacy guarantee or deployment readiness. Pseudonymity does not establish anonymity.
- **Publication:** unreviewed manuscript. Funding (none) and competing interests (none) are declared by the author. A bibliography year discrepancy is documented separately.

## Research roadmap

1. Implement a general selector with the target tokenizer, exact small-instance comparisons and serialization checks.
2. Establish corpus rights and independent multi-lecture annotations; split by lecture and stratify languages.
3. Run matched-budget comparisons and ablations of signals, graph expansion, gap weights and redundancy handling.
4. Measure calibration, abstention, citation correctness, tokens, latency and cost alongside retrieval metrics.
5. After ethics approval, preregister a learner study with independent post-tests, transfer and delayed retention endpoints.

Negative findings are valid outcomes. No target improvement is presented as achieved.

## Declarations

- **Author:** Bakdaulet Sotsial, School of Cybersecurity, Astana IT University, Kazakhstan, group CS-2508 — sole author.
- **Funding:** no external funding.
- **Competing interests:** the author declares none.
- **Code license:** Apache-2.0 for independently owned code.
- **Manuscript license:** CC BY 4.0 for independently owned manuscript material.
- **Third-party material:** the DärisAI prototype and benchmark remain MIT; attribution is preserved in [NOTICE](NOTICE).
- **Status:** preliminary, non-peer-reviewed research; the full system is proposed, not experimentally validated.
- **AI assistance:** AI-assisted drafting, literature checking and reproducibility tooling were used. The author is responsible for all scientific claims and for independent verification of the mathematics, sources and results.

## Publication and identifiers

The manuscript is archived as a Zenodo preprint. It remains preliminary and has
**not** been peer-reviewed.

| Identifier | Value | What it identifies |
|---|---|---|
| Version DOI | [10.5281/zenodo.24648831](https://doi.org/10.5281/zenodo.24648831) | The preprint at version 0.1.1 |
| Concept DOI | [10.5281/zenodo.24648830](https://doi.org/10.5281/zenodo.24648830) | The work across versions; resolves to the latest version |
| ORCID | [0009-0007-1515-4773](https://orcid.org/0009-0007-1515-4773) | Author identity |
| Software and data | [github.com/Smrbruh/KSBC-RAG](https://github.com/Smrbruh/KSBC-RAG) · [release v0.1.1](https://github.com/Smrbruh/KSBC-RAG/releases/tag/v0.1.1) | Code, attributed data, tests and release assets |

The DOI identifies the **manuscript preprint only**. It is not a software DOI:
no separate DOI is assigned to the code, data or release assets, which are
identified by the GitHub repository and its `v0.1.1` release. Cite the version
DOI for this exact version and the concept DOI when referring to the work across
versions. A DOI does not imply peer review, acceptance or validation.

## Citation

```bibtex
@misc{sotsial2026ksbcrag,
  author       = {Sotsial, Bakdaulet},
  title        = {Beyond Relevance: Knowledge-State-Aware Context Optimization
                  for Signal-Driven Retrieval-Augmented Generation},
  year         = {2026},
  publisher    = {Zenodo},
  version      = {0.1.1},
  doi          = {10.5281/zenodo.24648831},
  url          = {https://doi.org/10.5281/zenodo.24648831},
  note         = {Preprint; not peer-reviewed. ORCID 0009-0007-1515-4773}
}
```

Use [CITATION.cff](CITATION.cff) for citation metadata; it lists the Zenodo
preprint as the preferred citation with both the version and concept DOIs.
Credit DärisAI separately when using its benchmark. The [Zenodo record](docs/ZENODO.md)
and the [verification log](docs/VERIFICATION.md) document how the identifiers were
checked; none is fabricated or reserved.

**Licensing:** independently owned code is Apache-2.0; independently owned manuscript material is CC BY 4.0; reused DärisAI benchmark material retains its MIT license and attribution. See [LICENSE](LICENSE), [NOTICE](NOTICE) and the [rights audit](docs/LICENSING.md).
