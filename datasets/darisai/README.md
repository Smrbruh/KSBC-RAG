# DГ¤risAI ranking artifact

**Credit:** original DГ¤risAI contributors. **License:**
[MIT](../../LICENSES/MIT-DarisAI.txt). **Revision:**
[`8d43dca01a0b0abcd626ea1b97f7a6eda30c29dc`](https://github.com/Nurzhigittt/project-darisai/tree/8d43dca01a0b0abcd626ea1b97f7a6eda30c29dc).

- `retrieval-final.json`: unmodified [upstream artifact](https://github.com/Nurzhigittt/project-darisai/blob/8d43dca01a0b0abcd626ea1b97f7a6eda30c29dc/artifacts/evals/hardening/retrieval-final.json).
- `retrieval_rows.csv`: manually transcribed projection supplied with the paper;
  one transcription correction was made: ret-03 lexical rank 4 is segment 15,
  not 11. The original CSV is retained in research/original/. All metrics remain
  unchanged; every working row is checked against JSON.

30 synthetic queries retrieve from one 40-segment Russian lecture about
Bernoulli's principle. Query languages: RU/EN/KK, ten each. All RU/EN queries
are tuning cases; all KK queries are holdout cases. Split and language are confounded.
The temporal focus uses the first relevant segment, providing privileged information.
Labels and aliases were reviewed by the source project; they are not independent judgments.

The semicolon-separated CSV stores comma-separated integer IDs. Empty ranking
cells are legitimate empty lists; do not impute them. Relevant sets are nonempty.
There are five method columns, each with at most four unique segment IDs (0вЂ“39).
The archived `recall@4` fields are binary hits, not fractional recall.

The original retrieval engines and embedding model are not rerun here. These
records contain synthetic queries, not human-participant outcomes. Provenance
and license notices establish the recorded permission basis; no endorsement by
DГ¤risAI or institutional rights certification is implied.
