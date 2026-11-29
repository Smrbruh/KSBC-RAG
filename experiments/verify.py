"""Offline integrity and result verification; does not rerun a retriever."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
from reanalyse import load, METHODS, measures

ROOT = Path(__file__).resolve().parents[1]


def verify():
    manifest = json.loads((ROOT / 'research/original-manifest.json').read_text())
    for name, expected in manifest.items():
        if name == 'SOURCE_ARCHIVE_SHA256':
            continue
        assert hashlib.sha256((ROOT / 'research/original' / name).read_bytes()).hexdigest() == expected, name
    original = (ROOT / 'research/original/main.tex').read_text(encoding='utf-8')
    maintained = (ROOT / 'paper/main.tex').read_text(encoding='utf-8')

    # The maintained manuscript may differ from the supplied archive only by the
    # documented layout fix and the author's confirmed declaration update. Every
    # other character of scientific content must be identical.
    authorised_edits = [
        (
            r'\clearpage',
            '% Layout-only revision: avoid an orphan declarations page before references.\n\\par\\bigskip',
        ),
        (
            r'\textbf{Authorship:} Bakdaulet Sotsial is the sole author of this manuscript.',
            r'\textbf{Authorship:} Bakdaulet Sotsial (School of Cybersecurity, Astana IT University, '
            r'Kazakhstan; group CS-2508) is the sole author of this manuscript.',
        ),
        (
            r"\textbf{Funding and competing interests:} Not yet verified; the author must complete "
            r"these declarations before submission. \textbf{Manuscript status:} Unreviewed "
            r"research/design manuscript; not accepted or published. AI-assisted drafting and source "
            r"verification were used; the author must independently review the mathematics, sources "
            r"and results and follow the target venue's disclosure policy.",
            r"\textbf{Funding:} No external funding was received. \textbf{Competing interests:} The "
            r"author declares no competing interests. \textbf{Licensing:} Independently owned code is "
            r"licensed under Apache-2.0 and independently owned manuscript material under CC BY 4.0; "
            r"reused D\"arisAI material remains under its MIT licence with attribution preserved. "
            r"\textbf{Manuscript status:} Preliminary, non-peer-reviewed research/design manuscript; "
            r"not accepted or published. AI-assisted drafting, literature checking and reproducibility "
            r"tooling were used; the author is responsible for all scientific claims, for independent "
            r"verification of the mathematics, sources and results, and will follow the disclosure "
            r"policy of any target venue.",
        ),
    ]
    expected = original
    for before, after in authorised_edits:
        assert expected.count(before) == 1, 'authorised edit not applicable: ' + before[:60]
        expected = expected.replace(before, after)
    assert maintained == expected
    csv_rows = load(ROOT / 'datasets/darisai/retrieval_rows.csv')
    provenance = json.loads((ROOT / 'datasets/darisai/provenance.json').read_text(encoding='utf-8'))
    for filename, digest in provenance['files'].items():
        assert hashlib.sha256((ROOT / 'datasets/darisai' / filename).read_bytes()).hexdigest() == digest, filename
    json_rows = load(ROOT / 'datasets/darisai/retrieval-final.json')
    assert len(csv_rows) == len(json_rows) == 30
    assert len({r['id'] for r in csv_rows}) == 30
    upstream = {r['id']: r for r in json_rows}
    for row in csv_rows:
        for field in ('id', 'language', 'split', 'relevant', 'top4'):
            assert row[field] == upstream[row['id']][field], (row['id'], field)
        assert row['relevant'] and len(set(row['relevant'])) == len(row['relevant'])
        for method in METHODS:
            pred = row['top4'][method]
            assert len(pred) <= 4 and len(pred) == len(set(pred))
            assert all(0 <= x < 40 for x in row['relevant'] + pred)
            assert measures(row, method)[0] == upstream[row['id']][method + '_recall@4']
    for script, expected in [('reanalyse.py', 'reanalysis.txt'), ('worked_example.py', 'worked_example.txt')]:
        output = subprocess.check_output([sys.executable, str(ROOT / 'experiments' / script)], text=True)
        assert output.strip() == (ROOT / 'results' / expected).read_text().strip(), script
    # README and maintained Markdown local links; original package links use its old layout.
    for path in ROOT.rglob('*.md'):
        if '.git' in path.parts or 'original' in path.parts or 'dist' in path.parts:
            continue
        content = path.read_text(encoding='utf-8')
        links = re.findall(r'\]\(([^\s)]+)', content) + re.findall(r'(?:src|srcset)="([^"]+)"', content)
        for target in links:
            if target.startswith(('http:', 'https:', '#', 'mailto:')):
                continue
            target = target.split('#')[0]
            assert (path.parent / target).exists(), (str(path), target)
    # GitHub Markdown unescapes backslash + ASCII punctuation inside math, so
    # "\{" arrives at the renderer as "{". Require GitHub-safe math: no escaped
    # braces (use \lbrace/\rbrace) and an even number of $$ delimiters.
    for path in ROOT.rglob('*.md'):
        if '.git' in path.parts or 'dist' in path.parts:
            continue
        content = path.read_text(encoding='utf-8')
        without_fences = re.sub(r'^```.*?^```', '', content, flags=re.S | re.M)
        # Inline code spans are literal text, not math, even when they mention $$,
        # \{ or \}; strip them before counting delimiters.
        math_text = re.sub(r'`[^`\n]*`', '', without_fences)
        assert math_text.count('$$') % 2 == 0, (path.name, 'unbalanced $$ delimiters')
        for body in re.findall(r'\$\$(.+?)\$\$', math_text, flags=re.S):
            assert not re.search(r'\\[{}]', body), (path.name, 'GFM-escaped brace in display math')
        for body in re.findall(r'(?<!\$)\$([^$\n]+)\$(?!\$)', math_text):
            assert not re.search(r'\\[{}]', body), (path.name, 'GFM-escaped brace in inline math')
    tex = (ROOT / 'paper/main.tex').read_text(encoding='utf-8')
    cited = {key for group in re.findall(r'\\cite\{([^}]+)\}', tex) for key in group.split(',')}
    bib = set(re.findall(r'\\bibitem\{([^}]+)\}', tex))
    assert cited <= bib and len(bib) == 15
    labels = set(re.findall(r'\\label\{([^}]+)\}', tex))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', tex)) <= labels
    print('PASS: 8 original files; manuscript content preserved (one layout fix plus the confirmed declaration update); 30 upstream rows; 5 methods; 2 archived outputs; local links; GitHub-safe Markdown math; 15 bibliography entries; LaTeX references.')


if __name__ == '__main__':
    verify()
