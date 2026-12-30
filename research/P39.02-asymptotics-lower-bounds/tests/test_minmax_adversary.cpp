// Kiểm thử src/minmax_adversary.hpp.
// Mọi chiến lược so sánh, kể cả chiến lược dừng ngay khi đã biết đáp án,
// phải tốn ít nhất ceil(3n/2) - 2 phép so sánh trước đối thủ này.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <random>
#include <utility>
#include <vector>

#include "../src/minmax_adversary.hpp"

static std::size_t bound(int n) { return n < 2 ? 0 : (3 * n + 1) / 2 - 2; }

// Những gì một thuật toán suy ra được từ câu trả lời (độc lập với trạng thái của đối thủ).
struct Run {
    Adversary& adv;
    std::vector<bool> lost, won;
    std::vector<std::pair<int, int>> answers;  // (bé hơn, lớn hơn)
    Run(Adversary& a, int n) : adv(a), lost(n), won(n) {}
    bool less(int i, int j) {
        bool r = adv.less(i, j);
        int small = r ? i : j, big = r ? j : i;
        lost[small] = true;
        won[big] = true;
        answers.push_back({small, big});
        return r;
    }
    static std::vector<int> unmarked(const std::vector<bool>& m) {
        std::vector<int> out;
        for (std::size_t i = 0; i < m.size(); ++i)
            if (!m[i]) out.push_back(static_cast<int>(i));
        return out;
    }
    // So sánh thêm cho đến khi chỉ còn một ứng viên max và một ứng viên min.
    void finish() {
        for (;;) {
            auto mx = unmarked(lost), mn = unmarked(won);
            if (mx.size() > 1) less(mx[0], mx[1]);
            else if (mn.size() > 1) less(mn[0], mn[1]);
            else return;
        }
    }
    void check(int n) {
        const auto& v = adv.values();
        for (auto [s, b] : answers) assert(v[s] < v[b]);  // mọi câu trả lời vẫn đúng
        std::vector<long long> sorted(v);
        std::sort(sorted.begin(), sorted.end());
        assert(std::adjacent_find(sorted.begin(), sorted.end()) == sorted.end());
        if (n >= 1) {
            int mx = unmarked(lost).at(0), mn = unmarked(won).at(0);
            assert(v[mx] == sorted.back() && v[mn] == sorted.front());
        }
        assert(adv.comparisons() == answers.size());
        assert(answers.size() >= bound(n));
    }
};

static void chain_strategy(Run& r, int n) {
    for (int i = 0; i + 1 < n; ++i) r.less(i, i + 1);
    r.finish();
}

static void random_strategy(Run& r, int n, std::mt19937& rng) {
    int warmup = static_cast<int>(rng() % (2 * n + 1));
    for (int k = 0; k < warmup && n >= 2; ++k) {
        int i = static_cast<int>(rng() % n), j = static_cast<int>(rng() % (n - 1));
        if (j >= i) ++j;
        r.less(i, j);
    }
    r.finish();
}

int main() {
    for (int n = 1; n <= 40; ++n) {
        Adversary adv(n);
        Run r(adv, n);
        chain_strategy(r, n);
        r.check(n);
    }
    for (int n = 1; n <= 40; ++n) {
        Adversary adv(n);
        Run r(adv, n);
        auto cmp = [&](int i, int j) { return r.less(i, j); };
        auto [mn, mx] = min_max_pairs(n, cmp);
        r.check(n);
        assert(r.answers.size() == bound(n));  // thuật toán theo cặp đạt đúng cận
        for (long long x : adv.values()) assert(adv.values()[mn] <= x && x <= adv.values()[mx]);
    }
    std::mt19937 rng(2024);
    for (int it = 0; it < 20000; ++it) {
        int n = 1 + static_cast<int>(rng() % 30);
        Adversary adv(n);
        Run r(adv, n);
        random_strategy(r, n, rng);
        r.check(n);
    }
    // Thuật toán theo cặp trên hoán vị ngẫu nhiên (đầu vào không đối kháng).
    for (int it = 0; it < 5000; ++it) {
        int n = 1 + static_cast<int>(rng() % 50);
        std::vector<int> a(n);
        for (int i = 0; i < n; ++i) a[i] = i;
        std::shuffle(a.begin(), a.end(), rng);
        std::size_t used = 0;
        auto cmp = [&](int i, int j) { ++used; return a[i] < a[j]; };
        auto [mn, mx] = min_max_pairs(n, cmp);
        assert(a[mn] == 0 && a[mx] == n - 1 && used == bound(n));
    }
    std::puts("OK");
}
