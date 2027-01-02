"""Kiểm thử các hàm thống kê bằng oracle độc lập (vét cạn, định nghĩa, mô phỏng)."""
import itertools
import math
import pathlib
import random
import statistics
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import stats  # noqa: E402


def lognormal(rng):  # trung vị đúng bằng 1; chỉ dùng random() để tái lập được
    u, v = rng.random(), rng.random()
    return math.exp(math.sqrt(-2 * math.log(1 - u)) * math.cos(2 * math.pi * v))


class Summaries(unittest.TestCase):
    def test_median_and_iqr_match_standard_library(self):
        rng = random.Random(1)
        for n in range(2, 40):
            xs = [rng.random() for _ in range(n)]
            q1, q2, q3 = statistics.quantiles(xs, n=4, method="inclusive")
            self.assertAlmostEqual(stats.median(xs), q2)
            self.assertAlmostEqual(stats.iqr(xs), q3 - q1)


class SignTest(unittest.TestCase):
    def test_matches_enumeration_of_all_sign_vectors(self):
        for n in range(1, 13):
            vectors = list(itertools.product((0, 1), repeat=n))
            for up in range(n + 1):
                extreme = min(up, n - up)
                brute = sum(min(sum(v), n - sum(v)) <= extreme for v in vectors) / 2 ** n
                self.assertAlmostEqual(stats.sign_test_p(up, n - up), brute)


class Holm(unittest.TestCase):
    def test_matches_step_down_definition(self):
        rng = random.Random(2)
        for trial in range(3000):
            m = 1 + int(rng.random() * 8)
            ps = [rng.random() ** 3 for _ in range(m)]
            adjusted = stats.holm(ps)
            for alpha in (0.01, 0.05, 0.2):
                rejected = set()
                for step, i in enumerate(sorted(range(m), key=ps.__getitem__)):
                    if ps[i] > alpha / (m - step):
                        break
                    rejected.add(i)
                self.assertEqual({i for i in range(m) if adjusted[i] <= alpha}, rejected)


class Bootstrap(unittest.TestCase):
    def test_interval_covers_the_true_median_about_95_percent_of_the_time(self):
        rng = random.Random(3)
        hits = 0
        for trial in range(400):
            low, high = stats.bootstrap_ci([lognormal(rng) for _ in range(40)], resamples=500, seed=trial)
            hits += low <= 1 <= high
        self.assertTrue(0.90 <= hits / 400 <= 0.99, hits / 400)

    def test_same_seed_gives_same_interval(self):
        xs = [float(i * i % 17) for i in range(30)]
        low, high = stats.bootstrap_ci(xs, seed=7)
        self.assertEqual((low, high), stats.bootstrap_ci(xs, seed=7))
        self.assertTrue(low <= stats.median(xs) <= high and low < high, (low, high))


class MultipleComparisons(unittest.TestCase):
    def test_holm_controls_false_alarms_that_raw_p_values_do_not(self):
        raw, corrected = stats.family_error_rates(families=500, comparisons=20, blocks=40, alpha=0.05, seed=4)
        self.assertGreater(raw, 0.45)
        self.assertLess(corrected, 0.07)


if __name__ == "__main__":
    unittest.main()
