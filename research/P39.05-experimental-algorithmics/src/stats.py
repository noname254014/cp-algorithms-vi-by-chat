"""Các phép thống kê của bài. Số ngẫu nhiên chỉ lấy từ random(), nên tái lập được."""
import math
import random


def quantile(xs, q):
    """Nội suy tuyến tính giữa hai phần tử kề nhau sau khi sắp."""
    s = sorted(xs)
    position = (len(s) - 1) * q
    low = int(position)
    high = min(low + 1, len(s) - 1)
    return s[low] + (s[high] - s[low]) * (position - low)


def median(xs):
    return quantile(xs, 0.5)


def iqr(xs):
    return quantile(xs, 0.75) - quantile(xs, 0.25)


def sign_test_p(up, down):
    """Kiểm định dấu hai phía, tính chính xác. Các khối bằng nhau đã bị bỏ."""
    n = up + down
    tail = sum(math.comb(n, i) for i in range(min(up, down) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def holm(ps):
    """p đã hiệu chỉnh theo Holm, giữ thứ tự đầu vào."""
    order = sorted(range(len(ps)), key=ps.__getitem__)
    adjusted, running = [0.0] * len(ps), 0.0
    for step, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - step) * ps[i]))
        adjusted[i] = running
    return adjusted


def bootstrap_ci(xs, resamples=10000, level=0.95, seed=1):
    """Khoảng tin cậy phân vị (percentile bootstrap) cho trung vị."""
    rng = random.Random(seed)
    n = len(xs)
    medians = [median([xs[int(rng.random() * n)] for _ in range(n)]) for _ in range(resamples)]
    tail = (1 - level) / 2
    return quantile(medians, tail), quantile(medians, 1 - tail)


def family_error_rates(families, comparisons, blocks, alpha, seed):
    """Mô phỏng A/A: mọi giả thuyết không đều đúng.

    Trả về tỉ lệ họ có ít nhất một báo động giả, với p thô và p hiệu chỉnh Holm.
    """
    rng = random.Random(seed)
    raw = corrected = 0
    for _ in range(families):
        ps = []
        for _ in range(comparisons):
            up = sum(rng.random() < 0.5 for _ in range(blocks))
            ps.append(sign_test_p(up, blocks - up))
        raw += min(ps) <= alpha
        corrected += min(holm(ps)) <= alpha
    return raw / families, corrected / families
