# Publication readiness — v0.1.0 prerelease

Gate cleared 2026-11-29 after the final verification pass described in
[VERIFICATION.md](VERIFICATION.md). The repository is public and `v0.1.0` is
published as a GitHub prerelease.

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
- [ ] Set the repository social-preview image. GitHub exposes no REST or GraphQL
      endpoint for this setting and no authenticated browser session is available,
      so it remains a web-UI step: *Settings → Social preview → Upload an image*.
      The prepared 1280×640 PNG is attached to the release and committed at
      `docs/assets/social-preview.png`.
- [ ] Enable Zenodo integration. This requires the repository owner's Zenodo
      account; no DOI has been minted, reserved or fabricated.

## Confirmed author declarations

Applied on 2026-11-29 and reflected consistently in `LICENSE`, `NOTICE`,
`CITATION.cff`, `.zenodo.json`, the manuscript declarations and `README.md`:

| Declaration | Value |
|---|---|
| Author | Bakdaulet Sotsial |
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
