# Zenodo deposition preparation

No DOI has been minted, reserved or inserted into this repository.
The `.zenodo.json` file is draft metadata with restricted access and no license
assertion for the pending manuscript. Do not trigger deposition before clearing
[publication readiness](PUBLICATION_READINESS.md).

After author approval and public release readiness:

1. Confirm the effective per-material licenses and update `.zenodo.json` and
   `CITATION.cff`; use a manuscript record and a separate code record if a single
   license field cannot accurately describe the release.
2. Sign into Zenodo with the repository owner's account and enable the GitHub
   repository integration. This cannot be established from a GitHub token alone.
3. Publish the approved GitHub release; verify the archived files and metadata
   on Zenodo. Alternatively upload the prepared assets manually as a draft.
4. Record only the DOI actually returned by Zenodo. Distinguish the version DOI
   from the concept DOI and update citation links after verification.

See [Zenodo GitHub integration](https://help.zenodo.org/docs/github/).
No automation in this repository publishes to Zenodo.
