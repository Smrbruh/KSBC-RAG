# Scientific and reproducibility audit

Audit date: 2026-11-29. This is a repository preparation review, not peer review.
All eight archive members were inspected. The ZIP contains no external dataset,
model weights, full KSBC-RAG implementation, standalone bibliography or hidden
experimental pipeline beyond the two documented Python scripts.

## Preservation

`original/` retains every supplied file byte-for-byte. SHA-256 values, including
the ZIP digest, are recorded in [original-manifest.json](original-manifest.json).
The maintained manuscript has one layout-only edit: replace the forced page
break before references, preventing a nearly empty declarations page. Scientific
content, authorship, equations, citations and numerical claims are preserved.
The reanalysis script's default data path is adapted to the repository layout,
and UTF-8 reads are explicit for portable multilingual JSON handling.
The worked-example script is unchanged. The working CSV corrects ret-03 lexical
rank 4 from segment 11 to 15, matching upstream. Neither segment is relevant to
that query, so Hit@4, Recall@4 and MRR@4 remain unchanged. The supplied CSV is
preserved without modification in original/.

## Equation-by-equation review

| Manuscript expression | Assessment and required conditions |
|---|---|
| (1) Residual context budget | Correct capacity accounting; costs must include wrappers. If fixed overhead already exceeds L, a zero evidence budget alone cannot make the request feasible: an implementation must shorten overhead or reject it. |
| (2) BKT update | Bayes rule with slip/guess likelihoods; denominator must be positive. Learning transition assumes no forgetting in this simplified update. |
| (3) Signal posterior | Correct categorical Bayes normalization for positive total evidence likelihood. Background/unknown class is needed; likelihood calibration is not demonstrated. |
| (4) Gap priorities | Nonnegative for stated parameter ranges; heuristic weights, not independent posterior multiplication. Normalize only when their sum is positive. |
| (5) Weighted RRF | Valid rank fusion for nonnegative weights and positive rank denominators; the baseline uses k=60. |
| (6) Coverage objective | Empty product gives zero coverage; fixed nonnegative relevance and coverage terms. Product is a surrogate, not a causal learning model. |
| (7) Knapsack constraint | Correct finite-set optimization for positive costs and nonnegative budget. Empty set remains feasible. |
| Proposition / marginal | Algebraic subtraction yields the stated marginal. Factors in [0,1] establish nonnegativity and diminishing returns. Costs concern feasibility and are not needed for submodularity itself. |
| (8) Information gain | Conditional entropy reduction is appropriate only with a coherent response model; information gain is distinct from learning gain. |
| (9) Hit@4 | Binary intersection indicator; matches the upstream field mislabeled recall@4. |
| (10) Recall@4 | Fraction of the nonempty relevance set retrieved; macro average is not pooled recall. |
| (11) RR@4 | Reciprocal first relevant rank within four; zero on a miss. MRR averages this quantity. |
| (12) Proposed outcome model | A prospective model, not fitted evidence. Randomization, cluster count, baseline adjustment and design assumptions remain to be established. |

The normalization, monotonicity and submodularity proof is valid under the
stated fixed-score assumptions. Negative weights, coverage outside [0,1], or
selection-dependent scores are outside the claim. The manuscript correctly
does not give its simple greedy method the classical 1−1/e guarantee.
Exhaustive subset tests on the toy example are regression checks, not a general proof.
The O(Kmn) time claim assumes cached coverage products and a dense candidate-by-concept
matrix; it is a proposed implementation analysis, not a measured runtime.

## Numerical claims

- All 30 projected rows, five rankings per row, relevance sets, languages and splits
  match the pinned upstream JSON exactly; hashes are recorded in the data provenance.
- Five method triples reproduce the manuscript's table to four decimal places.
- Hit counts are 21, 24, 20, 26, 26 in manuscript table order.
- Temporal versus dense hit improvement: (26−21)/30 = 16.6667 percentage points.
- Temporal versus hybrid: equal hits; MRR difference +0.0777778; recall difference
  −0.0277778. Both hit 9/10 Kazakh holdout queries.
- Ten queries per language; RU and EN entirely tune, KK entirely holdout.
- Constructed utilities: A=.370, B=.340, C=.890, AB=.566, AC=1.260, BC=1.230.
  AC is the exact feasible optimum (580 tokens); the greedy example agrees.
- The 10,000 × 8,000 = 80 million token example is arithmetic under an assumed
  source length, not a measured corpus or scalability experiment.
- Proposed 1k/2k/4k/8k budgets and study conditions are plans, not achieved results.

The pinned upstream configuration confirms 384-dimensional multilingual E5,
16 dense/lexical candidates, top four, RRF constant 60, weights 1/1/.35,
−90/+10-second temporal window and 12,000-character runtime cap. The runtime
retriever and settings were inspected as source, not executed. The archived
evaluation's in-memory ranking is distinct from PostgreSQL retrieval and full
runtime context construction. No new embedding or language-model inference occurred.

## Limits of this audit

Bibliographic existence and metadata are checked in [REFERENCES.md](REFERENCES.md).
This is not a systematic review, replication of related papers, ethics approval,
copyright ownership certification or author sign-off. Two publication-date records
disagree for BKT. The author has since declared no external funding and no
competing interests; those declarations are recorded in the manuscript and
[publication readiness](../docs/PUBLICATION_READINESS.md), and they are not an
independent financial audit. Claims of learner benefit, privacy protection,
latency or broad multilingual generalization cannot be validated by the supplied
artifacts and are not asserted.
