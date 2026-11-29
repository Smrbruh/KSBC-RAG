"""Compile the supplied manuscript with Tectonic, without shell escape."""
from pathlib import Path
import os
import subprocess

root = Path(__file__).resolve().parents[1]
out = root / 'build'
out.mkdir(exist_ok=True)
compiler = os.environ.get('TECTONIC', 'tectonic')
subprocess.run([compiler, '--version'], check=True)
subprocess.run([compiler, '--keep-logs', '--outdir', str(out), str(root / 'paper/main.tex')], check=True)
log = (out / 'main.log').read_text(errors='replace')
for error in ('There were undefined references', 'There were undefined citations', 'Overfull \\hbox'):
    if error in log:
        raise SystemExit('Build requires review: ' + error)
print('Built build/main.pdf; no undefined references/citations or overfull horizontal boxes.')
