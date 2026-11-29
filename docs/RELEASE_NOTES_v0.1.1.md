# KSBC-RAG v0.1.1 — Documentation and Reproducibility Maintenance

**Prerelease. Preliminary research manuscript; not peer-reviewed.**

Bakdaulet Sotsial · School of Cybersecurity, Astana IT University, Kazakhstan · CS-2508.

This maintenance release fixes how the repository documentation renders and how it
is packaged. It does not change the research: the manuscript, methodology, results,
authorship, licensing and preliminary status are exactly as in v0.1.0.

## What changed

- **GitHub math rendering.** GitHub's Markdown parser unescapes `\{` and `\}` before
  MathJax receives the expression. As a result, the budget equation failed with
  *"Missing or unrecognized delimiter for \left"*, and the marginal-gain equation
  silently lost its set braces, rendering `F(S ∪ e)` instead of `F(S ∪ {e})`.
  Both now use `\lbrace`/`\rbrace`, which carry the same mathematical notation.
- **Regression guard.** `experiments/verify.py` now rejects GFM-escaped braces and
  unbalanced `$$` delimiters in Markdown math, so the defect cannot return silently.
- **Single-source versioning.** `experiments/package_release.py` reads the release
  version from `CITATION.cff`, so asset names and archive READMEs cannot drift from
  the citation metadata.
- **Version metadata.** `CITATION.cff`, `.zenodo.json`, `README.md`, `CHANGELOG.md`
  and these notes all report 0.1.1, and a local test enforces that consistency.
- **Rebuilt assets.** The PDF, LaTeX source archive, reproducibility archive,
  social-preview image and `SHA256SUMS` are rebuilt as `KSBC-RAG-v0.1.1.*`.

## What did not change

- The manuscript source is untouched: seven pages, and the extracted text of every
  page is identical to the v0.1.0 PDF. Tectonic embeds a build timestamp, so PDF
  bytes differ between builds; the content does not.
- No scientific claim, number, table, figure, reference, equation or limitation was
  altered.
- Authorship, declarations (no external funding, no competing interests), the
  Apache-2.0 / CC BY 4.0 / MIT scoping and the AI-assistance disclosure are
  unchanged.
- The `v0.1.0` tag and its five release assets remain published and unchanged.

## Assets

- `KSBC-RAG-v0.1.1.pdf` — rebuilt seven-page manuscript, content identical to v0.1.0.
- `KSBC-RAG-v0.1.1-latex.zip` — self-contained LaTeX source, build notes, citation
  and scoped licence notices.
- `KSBC-RAG-v0.1.1-reproducibility.zip` — manuscript, original archive, attributed
  data, scripts, tests, figures, audits and CI workflow.
- `social-preview.png` — 1280×640 repository social-preview image.
- `SHA256SUMS` — digests of all four assets.

## Verification

- Nine local tests pass, including licensing/declaration consistency, version
  consistency and the Markdown math guard.
- `python experiments/verify.py` passes: original archive hashes, 30-row projection,
  reproduced metrics, constructed example, local links, GitHub-safe math, fifteen
  bibliography entries and LaTeX references.
- All 20 Markdown expressions were checked through GitHub's `/markdown` parser and
  rendered with MathJax 3; the live page reports zero broken math elements.
- CI `Research verification` passes all five jobs (calculations on Python 3.10,
  3.12 and 3.14, figures, manuscript) at the release commit and at the tag.

## Publication

The manuscript is archived as a Zenodo preprint, published 2026-11-29:

- Version DOI: [`10.5281/zenodo.24648831`](https://doi.org/10.5281/zenodo.24648831)
- Concept DOI: [`10.5281/zenodo.24648830`](https://doi.org/10.5281/zenodo.24648830)
- ORCID: [`0009-0007-1515-4773`](https://orcid.org/0009-0007-1515-4773)

The archived PDF is byte-identical to this release's `KSBC-RAG-v0.1.1.pdf`
(MD5 `aaf9bde1c2eb878926a5f46528f55c1c`). The DOI identifies the manuscript
preprint, not the software: the code, data and assets are identified by the GitHub
repository and this release. No software DOI is assigned, and the DOI does not
imply peer review, acceptance or validation.
