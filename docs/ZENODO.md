# Zenodo deposition preparation

Status 2026-11-29: metadata prepared for version 0.1.1, integration **not**
enabled, no DOI minted or reserved. Nothing in this repository asserts a DOI.

`.zenodo.json` describes the openly licensed release: open access, CC BY 4.0 for
the manuscript record, creator Bakdaulet Sotsial (School of Cybersecurity, Astana
IT University, Kazakhstan), version 0.1.1, and related identifiers for the pinned
DärisAI source and the v0.1.0 release. The code is Apache-2.0 and is described in
the record notes; reused DärisAI material remains MIT.

## Archival path

With the Zenodo GitHub integration enabled, publishing the `v0.1.1` GitHub
release archives that release automatically: Zenodo reads `.zenodo.json`, assigns
a version DOI and a concept DOI, and links the new record to 0.1.0 as a previous
version. Version 0.1.0 stays archived and unchanged.

## Remaining steps (require the owner's Zenodo account)

1. Sign in to Zenodo with the repository owner's account and enable the GitHub
   repository in the Zenodo GitHub integration. This cannot be established from a
   GitHub token alone; no Zenodo credential is available to this workflow.
2. Publish or refresh the deposition so the `v0.1.1` release is archived. Do not
   create a second, parallel record or re-deposit 0.1.0 as a new concept.
3. Verify the archived files and metadata on Zenodo: title, author, affiliation,
   keywords, license, version and the `isNewVersionOf` relation to 0.1.0.
4. Record only the DOI actually returned by Zenodo. Distinguish the version DOI
   from the concept DOI, then update `CITATION.cff`, `.zenodo.json`, `README.md`
   and this file in a follow-up commit. Never insert a placeholder DOI.

See [Zenodo GitHub integration](https://help.zenodo.org/docs/github/).
No automation in this repository publishes to Zenodo.
