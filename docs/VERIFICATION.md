# Release verification

Checked 2026-11-29 at the release commit tagged `v0.1.1`, and re-checked after
publishing the Zenodo preprint. This pass verifies the documentation,
reproducibility and publication metadata. It does not establish peer review, and
it introduces no scientific change.

| Check | Result |
|---|---|
| Supplied archive | All eight files still preserved byte-for-byte; SHA-256 manifest re-verified |
| Working projection | 30 rows × five methods match pinned JSON after one documented correction |
| Metrics | All archived stdout and manuscript aggregates reproduced |
| Constructed example | Exact optimum A+C (1.260 utility, 580/600 tokens) and greedy output agree; feasibility and diminishing-returns checks pass |
| Tests | Nine local tests pass, including licensing/declaration consistency, version consistency and a GitHub-safe math guard; CI runs the suite on Python 3.10, 3.12 and 3.14 |
| Manuscript | Rebuilt with Tectonic 0.17.0: seven pages, no undefined references or citations, no overfull horizontal boxes; extracted text is identical to the v0.1.0 PDF on every page |
| Markdown mathematics | All 20 inline and display expressions render on GitHub after the fix; zero broken elements; every expression inspected through GitHub's `/markdown` parser and MathJax 3 |
| Math regression guard | `experiments/verify.py` rejects GFM-escaped braces (`\{`, `\}`) and unbalanced `$$` delimiters in Markdown math; negative test confirms the guard fails on an injected defect |
| Version metadata | `CITATION.cff`, `.zenodo.json`, `README.md`, `CHANGELOG.md` and the release notes all report 0.1.1; `package_release.py` reads the version from `CITATION.cff` |
| Citation metadata | `CITATION.cff` validates against the official CFF 1.2.0 JSON schema |
| Release assets | `KSBC-RAG-v0.1.1.pdf`, `-latex.zip`, `-reproducibility.zip`, `social-preview.png` and `SHA256SUMS` rebuilt; downloaded assets re-hashed against the manifest |
| Reproducibility archive | ZIP CRC checks pass; tests pass after extraction to a separate directory |
| v0.1.0 preservation | Tag `v0.1.0` and its five release assets remain unchanged (asset IDs and sizes recorded before and after the v0.1.1 publication) |
| CI | Five jobs green at the release commit and at the `v0.1.1` tag |
| Zenodo preprint | Record `24648831` published 2026-11-29: version DOI `10.5281/zenodo.24648831`, concept DOI `10.5281/zenodo.24648830`, resource type Preprint, license CC BY 4.0, creator `Sotsial, Bakdaulet` with ORCID `0009-0007-1515-4773` |
| DOI resolution | Both DOI handles resolve through the DOI handle API (`responseCode` 1, target `zenodo.org/doi/…`); the identifiers were read from the published record, not assumed |
| Archived file | Zenodo archives `KSBC-RAG-v0.1.1.pdf` (111176 bytes, `md5:aaf9bde1c2eb878926a5f46528f55c1c`), byte-identical to the GitHub release asset |
| ORCID | Public ORCID record `0009-0007-1515-4773` resolves to Bakdaulet Sotsial; no works are yet linked on the ORCID profile |
| Identifier scope | The DOI identifies the manuscript preprint only; code, data and release assets are identified by the GitHub repository and `v0.1.1` release, with no software DOI claimed |

## Known technical and scientific limits

The TeX engine reports underfull boxes and font-selection warnings; rendered pages
are legible without observed clipping. Tectonic embeds a build timestamp, so PDF
bytes differ between builds even with identical input; page text is identical,
which is what the release verification compares. Plot dependency versions from
the local environment are recorded separately.

The full KSBC-RAG architecture, calibrated learner model, tokenizer-aware selector,
independent benchmark and learner study do not exist in this release. No fabricated
implementation or experimental outcome was introduced.
