# Zenodo deposition preparation

Status 2026-11-29: metadata prepared, integration **not** enabled, no DOI minted
or reserved. Nothing in this repository asserts a DOI.

`.zenodo.json` now describes the openly licensed release: open access, CC BY 4.0
for the manuscript record, creator Bakdaulet Sotsial (School of Cybersecurity,
Astana IT University, Kazakhstan), version 0.1.0, and a related identifier for the
pinned DärisAI source. The code is Apache-2.0 and is described in the record notes;
reused DärisAI material remains MIT.

## Remaining steps (require the owner's Zenodo account)

1. Sign in to Zenodo with the repository owner's account and enable the GitHub
   repository in the Zenodo GitHub integration. This cannot be established from a
   GitHub token alone; no Zenodo credential is available to this workflow.
2. Publish or refresh the deposition so that the existing `v0.1.0` release is
   archived. Because the release already exists, confirm whether Zenodo archived
   it automatically at publication; do not create a second, parallel record.
3. Verify the archived files and metadata on Zenodo: title, author, affiliation,
   keywords, license and version.
4. Record only the DOI actually returned by Zenodo. Distinguish the version DOI
   from the concept DOI, then update `CITATION.cff`, `.zenodo.json`, `README.md`
   and this file in a follow-up commit. Never insert a placeholder DOI.

See [Zenodo GitHub integration](https://help.zenodo.org/docs/github/).
No automation in this repository publishes to Zenodo.
