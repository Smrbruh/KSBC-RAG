"""Scientific regression checks for the actual included calculations."""
from pathlib import Path
import itertools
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

class Integrity(unittest.TestCase):
    def test_archive_projection_outputs_and_links(self):
        verify()


if __name__ == '__main__':
    unittest.main()
