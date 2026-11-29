# Zenodo preprint — publication record

Status 2026-11-29: **published**. The manuscript is archived as a Zenodo preprint
with a version DOI and a concept DOI. Nothing in this repository is reserved,
placeholder or fabricated.

| Identifier | Value | Identifies |
|---|---|---|
| Version DOI | [`10.5281/zenodo.24648831`](https://doi.org/10.5281/zenodo.24648831) | Preprint version 0.1.1 |
| Concept DOI | [`10.5281/zenodo.24648830`](https://doi.org/10.5281/zenodo.24648830) | The work across versions |
| ORCID | [`0009-0007-1515-4773`](https://orcid.org/0009-0007-1515-4773) | Author identity |
| Zenodo record | [zenodo.org/records/24648831](https://zenodo.org/records/24648831) | Preprint landing page |

Record metadata as verified: title "Beyond Relevance: Knowledge-State-Aware
Context Optimization for Signal-Driven Retrieval-Augmented Generation", creator
`Sotsial, Bakdaulet` (affiliation Astana IT University, ORCID recorded), resource
type **Preprint**, license **CC BY 4.0**, version **0.1.1**, publication date
**2026-11-29**, related identifier *isSupplementTo* the GitHub `v0.1.1` release.

## What the DOI does and does not cover

The DOI identifies the **manuscript preprint**. It is not a software DOI: the
code, data and release assets are identified by the GitHub repository and its
`v0.1.1` release. The archived file is `KSBC-RAG-v0.1.1.pdf`, byte-identical to
the GitHub release asset (MD5 `aaf9bde1c2eb878926a5f46528f55c1c`, 111176 bytes).

A DOI records archival and citability. It does **not** imply peer review,
acceptance or experimental validation; the manuscript remains preliminary and
non-peer-reviewed.

## Versioning

Only version 0.1.1 is deposited so far; the concept DOI tracks future versions.
To publish a later version, update the version in `CITATION.cff` and
`.zenodo.json`, publish the GitHub release, then use Zenodo's *New version*
action on the existing record rather than creating a parallel concept. The
concept DOI stays stable; each version receives its own version DOI.

## Re-verification

```sh
curl -s https://zenodo.org/api/records/24648831 | python -m json.tool | head -40
curl -s "https://doi.org/api/handles/10.5281/zenodo.24648831"
curl -s "https://doi.org/api/handles/10.5281/zenodo.24648830"
```

Compare the archived file checksum with the release asset:

```sh
curl -sL https://zenodo.org/api/records/24648831/files/KSBC-RAG-v0.1.1.pdf/content -o zenodo.pdf
python -c "import hashlib;print(hashlib.md5(open('zenodo.pdf','rb').read()).hexdigest())"
```

## Open follow-up

The ORCID profile itself does not yet list the preprint as a work; adding it
requires ORCID API credentials or the ORCID web interface. The Zenodo record's
creator metadata already carries ORCID `0009-0007-1515-4773`.
