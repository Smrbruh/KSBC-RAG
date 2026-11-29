"""Build deterministic ZIP assets locally. Never changes GitHub release state."""
from pathlib import Path
import hashlib
import shutil
import zipfile

root = Path(__file__).resolve().parents[1]
out = root / 'dist'
out.mkdir(exist_ok=True)
pdf = root / 'build/main.pdf'
if not pdf.exists():
    raise SystemExit('First run python experiments/build_paper.py')
shutil.copyfile(pdf, out / 'KSBC-RAG-v0.1.0.pdf')


def archive(name, paths):
    with zipfile.ZipFile(out / name, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in sorted(set(paths)):
            if not p.is_file() or '__pycache__' in p.parts or p.suffix == '.pyc':
                continue
            info = zipfile.ZipInfo(p.relative_to(root).as_posix(), (2026, 11, 29, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, p.read_bytes())


common = [root / x for x in ('LICENSE', 'NOTICE', 'CITATION.cff', 'README.md')]
common += list((root / 'LICENSES').rglob('*'))
archive('KSBC-RAG-v0.1.0-latex.zip', common + list((root / 'paper').rglob('*')) + list((root / 'docs').rglob('*')))
paths = common + [root / '.zenodo.json']
for folder in ('paper', 'research', 'experiments', 'datasets', 'results', 'docs', 'tests', '.github'):
    paths += list((root / folder).rglob('*'))
archive('KSBC-RAG-v0.1.0-reproducibility.zip', paths)
assets = [out / n for n in ('KSBC-RAG-v0.1.0.pdf', 'KSBC-RAG-v0.1.0-latex.zip', 'KSBC-RAG-v0.1.0-reproducibility.zip')]
(out / 'SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.name + '\n' for p in assets))
print('\n'.join(str(p) for p in assets + [out / 'SHA256SUMS']))
