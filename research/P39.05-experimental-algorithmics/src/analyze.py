"""Tính lại mọi bảng số của bài từ dữ liệu thô trong bench/results.

Dùng: python3 src/analyze.py bench/results
"""
import collections
import csv
import math
import pathlib
import sys
from typing import NamedTuple

import stats

INPUTS = {"random": "ngẫu nhiên", "nearly": "gần sắp", "sorted": "đã sắp"}
VARIANTS = {
    "full": "đầy đủ",
    "no_insertion": "bỏ sắp chèn",
    "no_skip": "bỏ kiểm tra trước khi trộn",
    "plain": "bỏ cả hai",
    "full_again": "đầy đủ, chạy thêm lần nữa (A/A)",
    "std_stable": "`std::stable_sort`",
}
CLAIMS = ["no_insertion", "no_skip", "plain", "std_stable"]  # so với "full": họ được hiệu chỉnh
ALPHA = 0.05
# Hai phiên đo cách nhau khoảng năm giờ, mỗi phiên hai lượt.
RUNS = ["run1.csv", "run2.csv", "session2/run1.csv", "session2/run2.csv"]
SIMULATION = dict(families=500, comparisons=20, blocks=40, alpha=ALPHA, seed=4)


class Row(NamedTuple):
    block: int
    input: str
    variant: str
    position: int
    ns: int


class Comparison(NamedTuple):
    up: int       # số khối có a > b
    down: int     # số khối có a < b
    ratio: float  # trung vị của a/b theo khối
    low: float
    high: float
    p: float      # kiểm định dấu, chưa hiệu chỉnh


def load_times(path):
    with open(path, newline="") as f:
        return [Row(int(r["block"]), r["input"], r["variant"], int(r["position"]), int(r["ns"]))
                for r in csv.DictReader(f)]


def compare(a, b):
    """So a với b theo tỉ số a/b trong từng khối; a và b là {khối: thời gian}."""
    ratios = [a[block] / b[block] for block in sorted(a)]
    up = sum(r > 1 for r in ratios)
    down = sum(r < 1 for r in ratios)
    low, high = stats.bootstrap_ci(ratios)
    return Comparison(up, down, stats.median(ratios), low, high, stats.sign_test_p(up, down))


def by_cell(rows):
    cells = collections.defaultdict(dict)
    for r in rows:
        cells[r.input, r.variant][r.block] = r.ns
    return cells


def claims(cells):
    """Mỗi biến thể so với bản đầy đủ: (kết quả, p sau Holm trên cả họ)."""
    keys = [(i, v) for i in INPUTS for v in CLAIMS]
    results = [compare(cells[i, v], cells[i, "full"]) for i, v in keys]
    adjusted = stats.holm([c.p for c in results])
    return {key: (c, p) for key, c, p in zip(keys, results, adjusted)}


def verdict(comparison, p_holm):
    if p_holm > ALPHA:
        return "chưa kết luận"
    return "chậm hơn" if comparison.up > comparison.down else "nhanh hơn"


def number(x, digits):
    return f"{x:.{digits}f}".replace(".", ",")


def percent(x):
    return number(100 * x, 1) + "%"


def p_text(p):
    return "<0,001" if p < 0.001 else number(p, 3)


def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines)


def times_table(cells):
    rows = []
    for v, label in VARIANTS.items():
        row = [label]
        for i in INPUTS:
            ms = [ns / 1e6 for ns in cells[i, v].values()]
            row.append(f"{number(stats.median(ms), 3)} ({number(stats.iqr(ms), 3)})")
        rows.append(row)
    return table(["Biến thể", *INPUTS.values()], rows)


def ratios_table(results):
    rows = [[INPUTS[i], VARIANTS[v], number(c.ratio, 3),
             f"[{number(c.low, 3)}; {number(c.high, 3)}]",
             f"{c.up}/{c.down}", p_text(p), verdict(c, p)]
            for (i, v), (c, p) in results.items()]
    header = ["Đầu vào", "Biến thể", "Tỉ số", "KTC 95%", "Khối chậm/nhanh", "p (Holm)", "Kết luận"]
    return table(header, rows)


def tally(verdicts):
    """Đếm kết luận qua các lượt, để không lượt nào bị bỏ qua."""
    counts = collections.Counter(verdicts).most_common()
    return ", ".join(f"{text} {n}/{len(verdicts)}" for text, n in counts)


def repeat_table(runs):
    results = [claims(by_cell(rows)) for rows in runs]
    rows, agree = [], 0
    for key in results[0]:
        verdicts = [verdict(*result[key]) for result in results]
        agree += len(set(verdicts)) == 1
        rows.append([INPUTS[key[0]], VARIANTS[key[1]],
                     *(number(result[key][0].ratio, 3) for result in results), tally(verdicts)])
    header = ["Đầu vào", "Biến thể", "1.1", "1.2", "2.1", "2.2", "Kết luận"]
    base = "; ".join(number(stats.median(list(by_cell(r)["sorted", "full"].values())) / 1e6, 3)
                     for r in runs)
    return (f"{table(header, rows)}\n\n"
            f"Số đối chiếu cho cùng kết luận ở cả bốn lượt: {agree}/{len(rows)}.\n"
            f"Thời gian trung vị của bản đầy đủ trên mảng đã sắp, theo bốn lượt: {base} ms.")


def noise_table(runs):
    """Nhiễu của phép đo: A/A trong từng khối, và ảnh hưởng của vị trí chạy."""
    controls, positions = [], []
    for run, rows in enumerate(runs, 1):
        cells = by_cell(rows)
        for i in INPUTS:
            a, b = cells[i, "full_again"], cells[i, "full"]
            off = [abs(a[block] / b[block] - 1) for block in b]
            controls.append([str(run), INPUTS[i], percent(stats.median(off)), percent(max(off)),
                             f"{sum(x > 0.05 for x in off)}/{len(off)}", p_text(compare(a, b).p)])
        typical = {key: stats.median(list(times.values())) for key, times in cells.items()}
        positions.append([str(run), *(
            number(stats.median([r.ns / typical[r.input, r.variant] for r in rows if r.position == k]), 3)
            for k in range(6))])
    first = table(["Lượt", "Đầu vào", "Độ lệch trung vị", "Độ lệch lớn nhất",
                   "Khối lệch quá 5%", "p thô"], controls)
    second = table(["Lượt", *(f"vị trí {k}" for k in range(1, 7))], positions)
    return f"{first}\n\nThời gian tương đối theo vị trí chạy trong khối (1 là mức điển hình):\n\n{second}"


def comparisons_table(path):
    with open(path, newline="") as f:
        counts = {(r["input"], r["variant"]): int(r["comparisons"]) for r in csv.DictReader(f)}
    rows = [[label, *(f"{counts[i, v]:,}".replace(",", " ") for i in INPUTS)]
            for v, label in VARIANTS.items() if v != "full_again"]
    return table(["Biến thể", *INPUTS.values()], rows)


def sign_test_rejects(blocks, threshold):
    """Xác suất chính xác để kiểm định dấu cho p <= threshold khi không có khác biệt."""
    return sum(math.comb(blocks, k) for k in range(blocks + 1)
               if stats.sign_test_p(k, blocks - k) <= threshold) / 2 ** blocks


def simulation_table():
    raw, corrected = stats.family_error_rates(**SIMULATION)
    m, n = SIMULATION["comparisons"], SIMULATION["blocks"]
    exact_raw = 1 - (1 - sign_test_rejects(n, ALPHA)) ** m
    exact_corrected = 1 - (1 - sign_test_rejects(n, ALPHA / m)) ** m
    return table(["Cách đọc", "Mô phỏng", "Tính chính xác"], [
        ["p thô ≤ 0,05", percent(raw), percent(exact_raw)],
        ["p sau Holm ≤ 0,05", percent(corrected), percent(exact_corrected)],
    ])


def recursive_calls(n, cutoff):
    """Số lời gọi merge_sort_range khi đoạn dài không quá cutoff không chia tiếp."""
    if n < 2 or n <= cutoff:
        return 1
    return 1 + recursive_calls(n // 2, cutoff) + recursive_calls(n - n // 2, cutoff)


def examples(results):
    """Các con số được nhắc trong phần chữ của bài."""
    results = pathlib.Path(results)
    cells = by_cell(load_times(results / "run1.csv"))
    ratio = {v: compare(cells["sorted", v], cells["sorted", "full"]).ratio
             for v in ("no_insertion", "no_skip")}
    with open(results / "counts.csv", newline="") as f:
        counts = {(r["input"], r["variant"]): int(r["comparisons"]) for r in csv.DictReader(f)}
    six = [cells["nearly", "no_insertion"][b] / cells["nearly", "full"][b] for b in range(1, 7)]
    up = sum(r > 1 for r in six)
    _, kind, block = max((abs(cells[i, "full_again"][b] / cells[i, "full"][b] - 1), i, b)
                         for i in INPUTS for b in cells[i, "full"])
    first, again = (cells[kind, v][block] / 1e6 for v in ("full", "full_again"))
    later = by_cell(load_times(results / "session2" / "run1.csv"))
    base = [number(stats.median(list(c["sorted", "full"].values())) / 1e6, 3) for c in (cells, later)]
    return {
        "baseline_sorted": f"{base[0]} ms ở phiên 1 và {base[1]} ms ở phiên 2",
        "six_ratios": "; ".join(number(r, 3) for r in six),
        "six_p": number(stats.sign_test_p(up, len(six) - up), 3),
        "six_median": number(stats.median(six), 3),
        "worst_control": f"{number(first, 3)} ms và {number(again, 3)} ms",
        # Đoán tỉ số khi bỏ cả hai từ hai tỉ số khi bỏ riêng từng thành phần.
        "additive": number(ratio["no_insertion"] + ratio["no_skip"] - 1, 1),
        "multiplicative": number(ratio["no_insertion"] * ratio["no_skip"], 1),
        "fewer_comparisons": percent(1 - counts["random", "no_insertion"] / counts["random", "full"]),
        "calls": " so với ".join(f"{recursive_calls(200000, c):,}".replace(",", " ") for c in (1, 24)),
    }


def tables(results):
    results = pathlib.Path(results)
    runs = [load_times(results / name) for name in RUNS]
    first = claims(by_cell(runs[0]))
    return {
        "times": times_table(by_cell(runs[0])),
        "ratios": ratios_table(first),
        "repeat": repeat_table(runs),
        "noise": noise_table(runs[:2]),
        "comparisons": comparisons_table(results / "counts.csv"),
        "simulation": simulation_table(),
    }


if __name__ == "__main__":
    for name, text in tables(sys.argv[1]).items():
        print(f"<!-- {name} -->\n{text}\n")
