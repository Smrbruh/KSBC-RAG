"""Scientific regression checks for the actual included calculations."""
from pathlib import Path
import itertools
import json
import re
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'experiments'))
from reanalyse import measures
import worked_example as toy
from verify import verify


class Metrics(unittest.TestCase):
    def row(self, gold, pred):
        return {'relevant': gold, 'top4': {'x': pred}}

    def test_empty_ranking(self):
        self.assertEqual(measures(self.row([1], []), 'x'), (0, 0, 0))

    def test_hit_is_not_recall(self):
        self.assertEqual(measures(self.row([1, 2, 3, 4], [9, 1, 8, 7]), 'x'), (1, .25, .5))

    def test_cutoff_and_first_hit(self):
        self.assertEqual(measures(self.row([1, 2], [9, 8, 1, 2, 1]), 'x'), (1, 1, 1/3))
        self.assertEqual(measures(self.row([1], [9, 8, 7, 6, 1]), 'x'), (0, 0, 0))


class ConstructedExample(unittest.TestCase):
    def subsets(self):
        return [set(s) for k in range(4) for s in itertools.combinations(toy.D, k)]

    def test_exact_optimum_and_budget(self):
        feasible = [s for s in self.subsets() if toy.cost(s) <= toy.B]
        optimum = max(feasible, key=toy.utility)
        self.assertEqual(optimum, {'A', 'C'})
        self.assertAlmostEqual(toy.utility(optimum), 1.260)
        self.assertAlmostEqual(toy.utility({'A', 'B'}), .566)
        self.assertEqual(toy.cost(optimum), 580)
        self.assertEqual(set(toy.greedy()), optimum)

    def test_normalization_monotonicity_submodularity_on_toy(self):
        self.assertEqual(toy.utility(set()), 0)
        for s in self.subsets():
            for t in self.subsets():
                if s <= t:
                    self.assertLessEqual(toy.utility(s), toy.utility(t) + 1e-12)
                    for e in set(toy.D) - t:
                        ds = toy.utility(s | {e}) - toy.utility(s)
                        dt = toy.utility(t | {e}) - toy.utility(t)
                        self.assertGreaterEqual(ds + 1e-12, dt)

class Declarations(unittest.TestCase):
    """The author's confirmed declarations must agree across every metadata file."""

    def setUp(self):
        self.root = Path(__file__).resolve().parents[1]

    def test_licenses_and_declarations_are_consistent(self):
        licence = (self.root / 'LICENSE').read_text(encoding='utf-8')
        for phrase in ('Apache-2.0', 'CC BY 4.0', 'MIT', 'Bakdaulet Sotsial'):
            self.assertIn(phrase, licence)
        self.assertNotIn('not yet been confirmed', licence)
        self.assertNotIn('Pending author confirmation', licence)

        notice = (self.root / 'NOTICE').read_text(encoding='utf-8')
        for phrase in ('MIT License', 'DärisAI contributors', 'no external funding',
                       'declares no competing interests', 'AI-assisted'):
            self.assertIn(phrase, notice)

        citation = (self.root / 'CITATION.cff').read_text(encoding='utf-8')
        self.assertIn('license: "Apache-2.0"', citation)
        self.assertIn('CC BY 4.0', citation)
        self.assertIn('Sotsial', citation)

        zenodo = json.loads((self.root / '.zenodo.json').read_text(encoding='utf-8'))
        self.assertEqual(zenodo['access_right'], 'open')
        self.assertEqual(zenodo['license'], 'cc-by-4.0')
        self.assertEqual(zenodo['creators'][0]['name'], 'Sotsial, Bakdaulet')
        self.assertNotIn('access_conditions', zenodo)

        tex = (self.root / 'paper/main.tex').read_text(encoding='utf-8')
        for phrase in ('No external funding', 'declares no competing interests',
                       'Apache-2.0', 'CC BY 4.0', 'AI-assisted drafting'):
            self.assertIn(phrase, tex)
        self.assertNotIn('Not yet verified', tex)

        readme = (self.root / 'README.md').read_text(encoding='utf-8')
        self.assertNotIn('pending author', readme.lower())
        self.assertIn('Declarations', readme)

    def test_version_metadata_is_consistent(self):
        citation = (self.root / 'CITATION.cff').read_text(encoding='utf-8')
        match = re.search(r'^version:\s*"?(\d+\.\d+\.\d+)"?\s*$', citation, re.M)
        self.assertIsNotNone(match, 'CITATION.cff has no semantic version')
        version = match.group(1)

        notes = self.root / 'docs' / f'RELEASE_NOTES_v{version}.md'
        self.assertTrue(notes.is_file(), f'missing {notes.name}')

        zenodo = json.loads((self.root / '.zenodo.json').read_text(encoding='utf-8'))
        self.assertEqual(zenodo['version'], version)
        relations = {r['relation'] for r in zenodo['related_identifiers']}
        self.assertIn('isVersionOf', relations)

        readme = (self.root / 'README.md').read_text(encoding='utf-8')
        self.assertIn(f'releases/tag/v{version}', readme)

        changelog = (self.root / 'CHANGELOG.md').read_text(encoding='utf-8')
        self.assertIn(f'## {version}', changelog)

        packaging = (self.root / 'experiments/package_release.py').read_text(encoding='utf-8')
        self.assertIn('CITATION.cff', packaging)
        self.assertNotRegex(packaging, r'KSBC-RAG-v\d+\.\d+\.\d+')

        # Publication identifiers must agree across citation, deposit metadata,
        # README and release notes, and must remain manuscript DOIs only.
        self.assertIn('doi: "10.5281/zenodo.24648831"', citation)
        self.assertIn('10.5281/zenodo.24648830', citation)
        self.assertIn('https://orcid.org/0009-0007-1515-4773', citation)
        self.assertIn('license: "CC-BY-4.0"', citation)
        self.assertEqual(zenodo['creators'][0].get('orcid'), '0009-0007-1515-4773')
        doi_relations = {r['identifier'] for r in zenodo['related_identifiers'] if r['scheme'] == 'doi'}
        self.assertIn('10.5281/zenodo.24648830', doi_relations)
        self.assertIn('10.5281/zenodo.24648831', readme)
        self.assertIn('10.5281/zenodo.24648830', readme)
        self.assertIn('https://orcid.org/0009-0007-1515-4773', readme)
        self.assertNotIn('No DOI is assigned', readme)
        self.assertIn('10.5281/zenodo.24648831', notes.read_text(encoding='utf-8'))

    def test_social_preview_is_a_1280_by_640_png(self):
        data = (self.root / 'docs/assets/social-preview.png').read_bytes()[:33]
        self.assertEqual(data[:8], b'\x89PNG\r\n\x1a\n')
        self.assertEqual(struct.unpack('>II', data[16:24]), (1280, 640))
        self.assertLess((self.root / 'docs/assets/social-preview.png').stat().st_size, 1_000_000)


class Integrity(unittest.TestCase):
    def test_archive_projection_outputs_and_links(self):
        verify()


if __name__ == '__main__':
    unittest.main()
