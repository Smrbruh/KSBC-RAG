# KSBC-RAG — research manuscript v0.1

**Status:** unreviewed research/design manuscript, with a mathematical proposition and retrospective reanalysis of the existing DärisAI retrieval benchmark. The full KSBC-RAG architecture is proposed, not experimentally validated. No real student outcomes or synthetic learning-gain claims are reported.

## Build

- Open `main.tex` in Overleaf (pdfLaTeX, TeX Live), or run `latexmk -pdf main.tex` locally.
- All figures and bibliography entries are embedded in the source. No external assets are required.
- `KSBC-RAG.pdf` is the compiled manuscript.

## Reproduce the reported calculations

Python 3.8+; standard library only:

```sh
python reanalyse.py
python worked_example.py
```

`retrieval_rows.csv` is a compact manually transcribed projection of the 30 stored relevance sets and top-four rankings from the existing project artifact. The computed aggregate values were cross-checked against a separate direct computation over the GitHub artifact. For an independent check, download the original JSON and run `python reanalyse.py retrieval-final.json`.

Pinned source: https://github.com/Nurzhigittt/project-darisai/blob/8d43dca01a0b0abcd626ea1b97f7a6eda30c29dc/artifacts/evals/hardening/retrieval-final.json

The archived metric `recall@4` is a binary hit measure; the paper reports it as Hit@4 and separately computes macro Recall@4. The worked example uses constructed values, not measurements. It checks the exact optimum and density-greedy solution for one instance.

## Before submission

Author: Bakdaulet Sotsial, Astana IT University, School of Cybersecurity, CS-2508. Confirm contribution statements, funding and conflicts of interest before submission. Review all mathematical assumptions and cited literature. Conduct the proposed independent benchmark and ethics-approved learner study before making empirical claims about KSBC-RAG. Follow the chosen venue's format and AI-assistance disclosure requirements. This package does not claim peer review, acceptance, publication or global priority.
