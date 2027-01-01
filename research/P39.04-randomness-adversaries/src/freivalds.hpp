#pragma once
#include <cstddef>
#include <cstdint>
#include <vector>

// Số học modulo 2^64: kiểu không dấu tự tràn.
using Matrix = std::vector<std::vector<std::uint64_t>>;

inline std::vector<std::uint64_t> times(const Matrix& m, const std::vector<std::uint64_t>& x) {
    std::vector<std::uint64_t> y(m.size(), 0);
    for (std::size_t i = 0; i < m.size(); ++i)
        for (std::size_t j = 0; j < x.size(); ++j) y[i] += m[i][j] * x[j];
    return y;
}

// Một vòng Freivalds cho ma trận vuông. false: chắc chắn A*B != C.
// true: có thể sai, với xác suất không quá 1/2.
template <class Rng>
bool freivalds_round(const Matrix& a, const Matrix& b, const Matrix& c, Rng& rng) {
    std::vector<std::uint64_t> r(c.size());
    for (auto& x : r) x = rng() & 1;
    return times(a, times(b, r)) == times(c, r);
}
