# Changelog

## Unreleased

- Record the published Zenodo preprint and the author's ORCID in `README.md`,
  `CITATION.cff`, `.zenodo.json` and the publication documentation.
- Distinguish the manuscript DOI (version `10.5281/zenodo.24648831`, concept
  `10.5281/zenodo.24648830`) from software release identifiers; no software DOI
  is claimed.
- No version bump, tag or release is created for this metadata integration, and
  no scientific content changes.

## 0.1.1 — documentation and reproducibility maintenance, 2026-11-29

- Fix GitHub Markdown math rendering. GitHub's parser unescapes `\{`/`\}` before
  MathJax sees the expression, so `\left\{...\right\}` failed with "Missing or
  unrecognized delimiter for \left" in the budget equation, and `\{e\}` silently
  rendered as `e`, dropping the set braces from the marginal-gain equation. Both
  now use `\lbrace`/`\rbrace`, which preserve the same notation.
- Add a regression guard in `experiments/verify.py` that rejects GFM-escaped
  braces and unbalanced `$$` delimiters in Markdown math.
- Read the release version from `CITATION.cff` when packaging, so asset names and
  archive READMEs can no longer drift from the citation metadata.
- Add a version-consistency test covering `CITATION.cff`, `.zenodo.json`,
  `README.md`, this changelog and the release notes (nine local tests).
- Rebuild the manuscript PDF and all release assets as `KSBC-RAG-v0.1.1.*` with
  regenerated `SHA256SUMS`.
- The manuscript is unchanged: seven pages and identical extracted text to
  v0.1.0. No methodology, result, authorship, licence or preliminary-status
  change.
- The `v0.1.0` tag and its five release assets are preserved unchanged.

## 0.1.0 — prerelease, 2026-11-29

- Preserve all eight supplied files byte-for-byte with a SHA-256 manifest.
- Organize manuscript, data, experiments, results, research audit and documentation.
- Correct ret-03 lexical rank 4 from 11 to 15; reported metrics are unchanged.
- Verify the 30-row projection against the pinned DärisAI ranking artifact.
- Reproduce five retrieval baselines and the three-candidate constructed example.
- Add explicit mathematical assumptions, evidence boundaries and bibliography audit.
- Add themed scientific diagrams, data-derived figures, tests and CI builds.
- Apply the author's confirmed declarations: Bakdaulet Sotsial, School of
  Cybersecurity, Astana IT University, group CS-2508; no external funding; no
  competing interests; Apache-2.0 for independently owned code; CC BY 4.0 for
  independently owned manuscript material; DärisAI MIT attribution preserved.
- Replace the pending licensing scopes with effective grants in `LICENSE`,
  `CITATION.cff`, `.zenodo.json`, `NOTICE` and the manuscript declarations.
- Recompile the manuscript, rebuild the release archives and regenerate
  `SHA256SUMS`; add the social-preview image to the release assets.
- Fix cp1251/UTF-8 mojibake in `NOTICE`, `research/AUDIT.md`,
  `datasets/darisai/README.md` and this changelog, and repair one non-UTF-8 byte
  in `research/reference-metadata.json`.
- Record eight local tests, including a licensing/declaration consistency check.
- Publish the repository and the `v0.1.0` GitHub prerelease.

No full KSBC-RAG implementation, trained model, learner study or new retrieval
experiment is introduced in this release. No DOI has been minted.
