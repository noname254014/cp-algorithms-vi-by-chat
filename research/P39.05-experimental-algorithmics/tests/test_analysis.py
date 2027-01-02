"""Số trong bài phải tính lại được từ dữ liệu thô; thiết kế thí nghiệm phải đầy đủ."""
import collections
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import analyze  # noqa: E402

RESULTS = ROOT / "bench" / "results"
INPUTS = ["random", "nearly", "sorted"]
VARIANTS = ["full", "no_insertion", "no_skip", "plain", "full_again", "std_stable"]


class Pairing(unittest.TestCase):
    def test_constant_ratio_data_gives_that_ratio_exactly(self):
        full = {block: 100.0 + block for block in range(12)}
        slower = {block: 1.5 * t for block, t in full.items()}
        result = analyze.compare(slower, full)
        self.assertEqual((result.up, result.down), (12, 0))
        self.assertAlmostEqual(result.ratio, 1.5)
        self.assertAlmostEqual(result.low, 1.5)
        self.assertAlmostEqual(result.high, 1.5)
        self.assertAlmostEqual(result.p, 2 / 2 ** 12)


class Design(unittest.TestCase):
    def test_four_runs_in_two_sessions(self):
        self.assertEqual(analyze.RUNS, ["run1.csv", "run2.csv", "session2/run1.csv", "session2/run2.csv"])

    def test_randomized_complete_blocks(self):
        for run in analyze.RUNS:
            rows = analyze.load_times(RESULTS / run)
            cells = collections.Counter((r.block, r.input, r.variant) for r in rows)
            self.assertEqual(len(rows), 40 * len(INPUTS) * len(VARIANTS))
            self.assertEqual(set(cells.values()), {1})
            orders = collections.defaultdict(list)
            for r in rows:
                orders[r.block, r.input].append(r.position)
            self.assertTrue(all(sorted(p) == list(range(6)) for p in orders.values()))
            # Thứ tự được xáo: bản "full" không đứng yên một chỗ.
            self.assertGreaterEqual(len({r.position for r in rows if r.variant == "full"}), 4)


class Article(unittest.TestCase):
    def test_every_generated_table_appears_verbatim(self):
        article = (ROOT / "article.md").read_text(encoding="utf-8")
        tables = analyze.tables(RESULTS)
        self.assertEqual(sorted(tables), ["comparisons", "noise", "ratios", "repeat", "simulation", "times"])
        for name, table in tables.items():
            self.assertIn(table, article, name)

    def test_numbers_quoted_in_prose_come_from_the_data(self):
        examples = analyze.examples(RESULTS)
        self.assertEqual(sorted(examples), ["additive", "baseline_sorted", "calls", "fewer_comparisons", "multiplicative", "six_median", "six_p",
                                            "six_ratios", "worst_control"])
        article = (ROOT / "article.md").read_text(encoding="utf-8")
        for name, text in examples.items():
            self.assertIn(text, article, name)


class Examples(unittest.TestCase):
    def test_verdicts_over_runs_are_counted_not_cherry_picked(self):
        self.assertEqual(analyze.tally(["chậm hơn"] * 4), "chậm hơn 4/4")
        self.assertEqual(analyze.tally(["chưa kết luận", "chậm hơn", "chậm hơn", "chậm hơn"]),
                         "chậm hơn 3/4, chưa kết luận 1/4")

    def test_recursive_call_count_matches_a_direct_count(self):
        # Không cắt: cây nhị phân có n lá, nên có 2n - 1 lời gọi.
        for n in (1, 2, 7, 100, 4097):
            self.assertEqual(analyze.recursive_calls(n, cutoff=1), 2 * n - 1)
        self.assertEqual(analyze.recursive_calls(24, cutoff=24), 1)
        self.assertEqual(analyze.recursive_calls(25, cutoff=24), 3)


if __name__ == "__main__":
    unittest.main()
