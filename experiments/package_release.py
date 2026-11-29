"""Build deterministic ZIP assets locally. Never changes GitHub release state."""
from pathlib import Path
import hashlib
import re
import shutil
import zipfile

root = Path(__file__).resolve().parents[1]
out = root / 'dist'
out.mkdir(exist_ok=True)
pdf = root / 'build/main.pdf'
if not pdf.exists():
    raise SystemExit('First run python experiments/build_paper.py')

# The release version has a single source of truth: CITATION.cff.
citation = (root / 'CITATION.cff').read_text(encoding='utf-8')
match = re.search(r'^version:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?\s*$', citation, re.M)
if not match:
    raise SystemExit('CITATION.cff is missing a semantic version')
version = match.group(1)
name = f'KSBC-RAG-v{version}'
print('packaging', name)

# Remove assets from earlier versions so dist/ only holds the current release.
for stale in out.glob('KSBC-RAG-v*'):
    stale.unlink()
shutil.copyfile(pdf, out / f'{name}.pdf')


def archive(filename, paths, readme=None):
    with zipfile.ZipFile(out / filename, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in sorted(set(paths)):
            if not p.is_file() or '__pycache__' in p.parts or p.suffix == '.pyc':
                continue
            info = zipfile.ZipInfo(p.relative_to(root).as_posix(), (2026, 11, 29, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, p.read_bytes())
        if readme is not None:
            info = zipfile.ZipInfo('README.md', (2026, 11, 29, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, readme.encode('utf-8'))


common = [root / x for x in ('LICENSE', 'NOTICE', 'CITATION.cff', 'README.md',
                             'CHANGELOG.md', 'CONTRIBUTING.md')]
common += list((root / 'LICENSES').rglob('*'))
archive(f'{name}-latex.zip', [p for p in common if p.name != 'README.md'] + [root / 'paper/main.tex', root / 'docs/LICENSING.md'],
        f'# KSBC-RAG — LaTeX source\n\nBakdaulet Sotsial, School of Cybersecurity, Astana IT University, Kazakhstan; CS-2508.\n\nPreliminary research manuscript; not peer-reviewed, version {version} prerelease.\n\nAll figures and bibliography entries are embedded in [paper/main.tex](paper/main.tex).\nWith Tectonic 0.17.0 installed, run `tectonic paper/main.tex` from this directory.\nThe first build requires network access for TeX packages. Output: paper/main.pdf.\n\nThe source has one layout-only revision from the supplied archive: remove the forced\npage break before references, plus the author\'s confirmed declaration update\n(funding, competing interests, licensing and AI assistance). Scientific content is unchanged.\n\nIndependently owned code is Apache-2.0 and independently owned manuscript material is\nCC BY 4.0; reused benchmark material remains MIT. Read [LICENSE](LICENSE), [NOTICE](NOTICE),\nand the [rights audit](docs/LICENSING.md).\n\nFor experiments and the complete provenance audit, use the accompanying reproducibility\narchive or [repository](https://github.com/Smrbruh/KSBC-RAG).\n')
paths = common + [root / '.zenodo.json']
for folder in ('paper', 'research', 'experiments', 'datasets', 'results', 'docs', 'tests', '.github'):
    paths += list((root / folder).rglob('*'))
archive(f'{name}-reproducibility.zip', paths)
assets = [out / f'{name}.pdf', out / f'{name}-latex.zip', out / f'{name}-reproducibility.zip']
shutil.copyfile(root / 'docs/assets/social-preview.png', out / 'social-preview.png')
assets.append(out / 'social-preview.png')
(out / 'SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.name + '\n' for p in assets))
print('\n'.join(str(p) for p in assets + [out / 'SHA256SUMS']))
