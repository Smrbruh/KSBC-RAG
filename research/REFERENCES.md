# Reference validation

Checked 2026-11-29. All 15 bibliography keys resolve to identifiable records or the
pinned source repository. Citations and LaTeX reference labels are checked offline.
DOI metadata was retrieved from the Crossref works API and preserved in
[reference-metadata.json](reference-metadata.json); arXiv titles and authors were
checked on their primary abstract pages. Publisher access failures do not become
claims of full-text verification.

| Key | Primary record | Result |
|---|---|---|
| lewis | [arXiv:2005.11401](https://arxiv.org/abs/2005.11401) | Title, lead author and 2020 preprint verified; RAG foundation |
| bm25 | [10.1561/1500000019](https://doi.org/10.1561/1500000019) | Robertson/Zaragoza, 2009; title verified |
| e5 | [arXiv:2402.05672](https://arxiv.org/abs/2402.05672) | Wang et al., 2024; multilingual E5 report |
| rrf | [10.1145/1571941.1572114](https://doi.org/10.1145/1571941.1572114) | Cormack/Clarke/Büttcher, SIGIR 2009, 758–759; publisher blocks automated full-text access |
| raptor | [arXiv:2401.18059](https://arxiv.org/abs/2401.18059) | Sarthi et al., 2024; hierarchical recursive retrieval |
| hnsw | [10.1109/TPAMI.2018.2889473](https://doi.org/10.1109/TPAMI.2018.2889473) | Malkov/Yashunin; journal issue 2020, early identifier 2018; no contradiction |
| adagres | [arXiv:2512.25052](https://arxiv.org/abs/2512.25052) | Peng/Wang/Long/Sheng; submitted 31 December 2025; preprint status retained |
| sviridenko | [10.1016/S0167-6377(03)00062-2](https://doi.org/10.1016/S0167-6377%2803%2900062-2) | 2004, volume 32, 41–43; title and author verified; not a guarantee for the supplied greedy variant |
| temporal | [10.32604/cmc.2026.081534](https://doi.org/10.32604/cmc.2026.081534) | Shafiq et al.; CMC 88(2), 2026; title verified |
| tutorllm | [arXiv:2502.15709](https://arxiv.org/abs/2502.15709) | Li et al., 2025; knowledge tracing plus RAG |
| edumsra | [10.3390/app16094400](https://doi.org/10.3390/app16094400) | Ho/Lam, Applied Sciences 16(9), 4400, 2026; publisher describes the proposed architecture and a toy proof of concept |
| adenuga | [10.3389/feduc.2026.1896839](https://doi.org/10.3389/feduc.2026.1896839) | Adenuga, Frontiers in Education 11, 2026; expert-rated comparison, not KSBC-RAG evidence |
| bkt | [10.1007/BF01099821](https://doi.org/10.1007/BF01099821) | Author/title/volume/pages match; **year discrepancy**, see below |
| kestin | [10.1038/s41598-025-97652-6](https://doi.org/10.1038/s41598-025-97652-6) | Five named authors, Scientific Reports 15, 2025; study is methodological precedent, not evidence for this system |
| repo | [DärisAI revision](https://github.com/Nurzhigittt/project-darisai/tree/8d43dca01a0b0abcd626ea1b97f7a6eda30c29dc) | Benchmark report, JSON, retrieval implementation, settings and root MIT license retrieved at pinned commit |

## BKT year discrepancy

The manuscript says 1995 and Crossref's `published` field also says 1995.
The [Springer landing page](https://link.springer.com/article/10.1007/BF01099821)
says December 1994, volume 4, pages 253–278 (1994). This is a metadata conflict,
not evidence of a nonexistent reference. Preserve the supplied manuscript and
ask the author to adopt the publisher's preferred year during a documented
bibliography revision. No silent scientific-content correction is made here.

## Interpretation boundary

Abstracts and metadata support topical positioning. They do not independently
establish every claim made in a related paper. No related-work performance
numbers are imported into the README. Novelty and completeness of the original
November 2026 literature search cannot be certified by this audit.
