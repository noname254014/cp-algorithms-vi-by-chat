// Kiểm thử src/subset_sum.hpp: so với oracle vét cạn mọi tập con.
#include <cassert>
#include <cstdio>
#include <random>
#include <vector>

#include "../src/subset_sum.hpp"

static std::vector<bool> brute_force(const std::vector<int>& a, int cap) {
    std::vector<bool> can(cap + 1, false);
    for (unsigned mask = 0; mask < (1u << a.size()); ++mask) {
        long long s = 0;
        for (std::size_t i = 0; i < a.size(); ++i)
            if (mask >> i & 1u) s += a[i];
        if (s <= cap) can[s] = true;
    }
    return can;
}

template <std::size_t Cap>
static void expect_sums(const std::vector<int>& items, const std::vector<int>& sums) {
    std::vector<bool> want(Cap + 1, false);
    for (int s : sums) want[s] = true;
    auto got = reachable_sums<Cap>(items);
    for (std::size_t s = 0; s <= Cap; ++s) assert(got[s] == want[s]);
}

int main() {
    // Bảng vết trong article.md, mục "Ví dụ tính tay".
    expect_sums<15>({}, {0});
    expect_sums<15>({3}, {0, 3});
    expect_sums<15>({3, 5}, {0, 3, 5, 8});
    expect_sums<15>({3, 5, 7}, {0, 3, 5, 7, 8, 10, 12, 15});

    // Biên: phần tử bằng 0, bằng cap, lớn hơn cap.
    expect_sums<10>({0, 10, 11}, {0, 10});

    std::mt19937 rng(12345);
    for (int it = 0; it < 3000; ++it) {
        int n = static_cast<int>(rng() % 13);
        std::vector<int> a(n);
        for (int& x : a) x = static_cast<int>(rng() % (it % 2 ? 61 : 251));
        auto got = reachable_sums<200>(a);
        auto want = brute_force(a, 200);
        for (int s = 0; s <= 200; ++s) assert(got[s] == want[s]);
    }
    std::puts("OK");
}
