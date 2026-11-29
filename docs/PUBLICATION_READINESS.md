# Publication readiness — v0.1.1 prerelease

Gate cleared for the v0.1.1 documentation and reproducibility maintenance release
on 2026-11-29; the verification record is in [VERIFICATION.md](VERIFICATION.md).
The repository is public, `v0.1.0` remains published and unchanged, `v0.1.1` is
published as a GitHub prerelease, and the manuscript is archived as a Zenodo
preprint with a version DOI and a concept DOI.

- [x] Preserve the supplied manuscript, scientific content and authorship.
- [x] Verify the source benchmark's pinned MIT notice and preserve attribution.
- [x] Reproduce archived metrics and the constructed example.
- [x] Distinguish proposed KSBC-RAG components from implemented verification.
- [x] Author or authorised representative confirms ownership and licensing
      authority for the supplied manuscript and the two original scripts.
- [x] Author approves the concrete repository, PDF and release notes for
      publication, including the declarations and the bibliography date note.
- [x] Pass the five-job CI workflow and inspect the PDF and scientific figures.
- [x] Check GitHub-rendered README HTML for native math and themed image elements.
- [x] Verify every Markdown math expression renders on GitHub and guard against
      GFM backslash escaping regressions.
- [ ] Set the repository social-preview image. GitHub exposes no REST or GraphQL
      endpoint for this setting and no authenticated browser session is available,
      so it remains a web-UI step: *Settings → Social preview → Upload an image*.
      The prepared 1280×640 PNG is attached to the releases and committed at
      `docs/assets/social-preview.png`.
- [x] Publish the manuscript as a Zenodo preprint and record its identifiers.
      Published 2026-11-29; version DOI `10.5281/zenodo.24648831`, concept DOI
      `10.5281/zenodo.24648830`, ORCID `0009-0007-1515-4773`.

## Publication identifiers

Verified against the Zenodo record and the ORCID public API on 2026-11-29:

| Identifier | Value | Identifies |
|---|---|---|
| Version DOI | `10.5281/zenodo.24648831` | Zenodo preprint, version 0.1.1 |
| Concept DOI | `10.5281/zenodo.24648830` | The work across versions |
| ORCID | `0009-0007-1515-4773` | Author identity |
| Software | GitHub repository and release `v0.1.1` | Code, data and release assets; no software DOI |

The DOI belongs to the manuscript preprint. It is not a software DOI, and no DOI
is assigned to the code, data or release assets. The Zenodo record archives
`KSBC-RAG-v0.1.1.pdf`, whose MD5 matches the release asset exactly. A DOI does
not imply peer review, acceptance or validation.

## Confirmed author declarations

Applied on 2026-11-29 and reflected consistently in `LICENSE`, `NOTICE`,
`CITATION.cff`, `.zenodo.json`, the manuscript declarations and `README.md`:

| Declaration | Value |
|---|---|
| Author | Bakdaulet Sotsial |
| ORCID | 0009-0007-1515-4773 |
| Affiliation | School of Cybersecurity, Astana IT University, Kazakhstan |
| Group | CS-2508 |
| Authorship | Sole author |
| Funding | No external funding |
| Conflicts of interest | Author declares none |
| Independently owned code licence | Apache-2.0 |
| Independently owned manuscript licence | CC BY 4.0 |
| Reused DärisAI material | MIT, attribution preserved |
| AI-assistance disclosure | Preserved in `NOTICE`, `README.md` and the manuscript |

## What this gate does and does not establish

Authorisation covers publication of this release; it does not convert the work
into peer-reviewed evidence. The manuscript remains preliminary, the full
KSBC-RAG system remains proposed, and no adaptive tutor, learning gain,
calibrated learner model or independent multilingual benchmark is claimed.

Version 0.1.1 changes documentation, packaging and metadata only. It does not
alter the scientific methodology, results, authorship, licensing or the
preliminary research status.
