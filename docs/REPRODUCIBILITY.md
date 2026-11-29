# Reproducibility

Run all commands from the repository root. Core verification uses only the
Python standard library (Python 3.10–3.14 in CI). No API key, GPU or model download
is required. These commands recalculate archived rankings, not retrieval inference.

```sh
python experiments/reanalyse.py
python experiments/reanalyse.py datasets/darisai/retrieval-final.json
python experiments/worked_example.py
python experiments/verify.py
python -m unittest discover -s tests -v
```

The scripts' expected stdout is in `results/reanalysis.txt` and
`results/worked_example.txt`. Verification checks every projected row against
upstream JSON, all original file hashes, numeric outputs, and local README links.
Tests independently cover metric edge cases, the exhaustive toy optimum,
monotonicity and diminishing returns over every subset of the constructed instance.
Finite tests supplement the analytical proof; they do not prove the general theorem.

## Figures

Plot regeneration requires Python 3.11+ (CI uses 3.12). The complete local
plotting environment is recorded in `research/figure-environment.txt`; direct
dependencies are pinned in the installation file. Transitive dependencies are
recorded rather than enforced across platforms, so image bytes are not guaranteed
identical on a different system even though numeric plot coordinates are.

```sh
python -m pip install -r experiments/requirements-figures.txt
python experiments/make_figures.py
```

Generates light/dark SVG and PNG figures plus PDF benchmark plots and
`results/metrics.json`. All benchmark coordinates derive from bundled rankings;
no uncertainty bars or significance markers are invented. The mathematical
coverage plot is explicitly illustrative. Fonts are embedded as vector paths
in Matplotlib outputs. Diagram SVGs are generated from documented architecture.

## LaTeX

The maintained source preserves the supplied content. Two documented changes are
applied: a layout-only edit replacing a forced page break before references to
avoid an orphan declarations page, and the author's confirmed declaration update
(funding, competing interests, licensing and AI assistance). Scientific content is
unchanged; `experiments/verify.py` enforces exactly these two edits and rejects any
other difference from the archived source. Bibliography and TikZ figures are
embedded; there is no external `.bib` file.

With Tectonic 0.17.0 on PATH:

```sh
python experiments/build_paper.py
```

The first build downloads TeX packages from the Tectonic bundle and needs network
access. The bundle is cached by Tectonic; this is not an air-gapped or bitwise
reproducible toolchain. Record compiler and bundle details for archival rebuilds.
The supplied archive also mentions TeX Live/Overleaf; those alternate build
environments were not exercised in this audit. The verified path uses Tectonic.

`build/main.pdf` is the rebuilt manuscript. `paper/KSBC-RAG.pdf` is the reviewed
repository PDF; the unmodified supplied PDF remains in `research/original/`.
PDF bytes can vary across engines; tests do not assert cross-engine hash equality.

## Archived publication

The manuscript is archived as a Zenodo preprint: version DOI
[`10.5281/zenodo.24648831`](https://doi.org/10.5281/zenodo.24648831), concept DOI
[`10.5281/zenodo.24648830`](https://doi.org/10.5281/zenodo.24648830), author ORCID
[`0009-0007-1515-4773`](https://orcid.org/0009-0007-1515-4773). The archived file
`KSBC-RAG-v0.1.1.pdf` is byte-identical to the release asset
(MD5 `aaf9bde1c2eb878926a5f46528f55c1c`), so a rebuild can be compared against the
deposit:

```sh
python - <<'PY'
import hashlib, urllib.request
url = 'https://zenodo.org/api/records/24648831/files/KSBC-RAG-v0.1.1.pdf/content'
data = urllib.request.urlopen(url, timeout=60).read()
print(len(data), hashlib.md5(data).hexdigest())
PY
```

The DOI covers the manuscript preprint only; it is not a software DOI, and no DOI
is assigned to the code, data or release assets.

## Release artifacts

```sh
python experiments/package_release.py
```

Requires a successful build. Creates `dist/KSBC-RAG-v0.1.1.pdf`, a LaTeX source
archive, a reproducibility archive, the 1280×640 `social-preview.png` and a
`SHA256SUMS` digest list covering all four. Packaging reads the release version
from `CITATION.cff` and never changes GitHub release state. The package retains
scoped licenses, provenance and original sources.

## Interpretation

Temporal versus non-temporal hybrid: Hit@4 ties at 26/30; MRR increases by
0.0778; macro Recall decreases by 0.0278 (rounded). This does not demonstrate
learning gains or KSBC-RAG performance. The toy optimum is A+C, utility 1.260,
580/600 tokens; the relevance-first A+B alternative scores 0.566.
