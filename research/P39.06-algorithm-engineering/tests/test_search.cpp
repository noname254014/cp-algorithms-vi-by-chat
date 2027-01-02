// Kiểm bốn cách tìm cận dưới so với std::lower_bound, và mô hình đếm dòng cache.
#include <algorithm>
#include <cassert>
#include <climits>
#include <cstdint>
#include <iostream>
#include <random>
#include <set>
#include <vector>

#include "../src/search.hpp"

struct Lines {
    std::set<std::uintptr_t>* seen;
    void operator()(const int* p) const { seen->insert(reinterpret_cast<std::uintptr_t>(p) / 64); }
};

void check(const std::vector<int>& sorted, const std::vector<int>& queries) {
    const SortedArray array(sorted);
    const Eytzinger tree(sorted);
    const int* a = array.data();
    const std::size_t n = sorted.size();
    assert(reinterpret_cast<std::uintptr_t>(a) % 64 == 0);
    assert(reinterpret_cast<std::uintptr_t>(tree.data()) % 64 == 0);
    for (int x : queries) {
        const auto it = std::lower_bound(sorted.begin(), sorted.end(), x);
        const int want = it == sorted.end() ? INT_MAX : *it;
        assert(search_std(a, n, x) == want);
        assert(search_branchless(a, n, x) == want);
        assert(search_prefetch(a, n, x) == want);
        assert(tree.search(x) == want);
        assert(tree.search_prefetch(x) == want);
        // Bản có ghi dấu truy cập phải trả cùng đáp án.
        std::set<std::uintptr_t> seen;
        assert(search_std(a, n, x, Lines{&seen}) == want);
        assert(search_branchless(a, n, x, Lines{&seen}) == want);
        assert(tree.search(x, Lines{&seen}) == want);
    }
}

int main() {
    std::mt19937 rng(1);
    for (std::size_t n = 0; n <= 200; ++n) {
        for (unsigned spread : {1u, 3u, 1000u}) {  // nhiều trùng lặp đến gần như không trùng
            std::vector<int> v(n);
            const unsigned range = spread * (static_cast<unsigned>(n) + 1) / 2 + 1;
            for (int& e : v) e = static_cast<int>(rng() % range);
            std::sort(v.begin(), v.end());
            std::vector<int> q = {INT_MIN, -1, 0, INT_MAX - 1, INT_MAX};
            for (int e : v) q.insert(q.end(), {e - 1, e, e + 1});
            for (int i = 0; i < 50; ++i) q.push_back(static_cast<int>(rng() % (range + 2)));
            check(v, q);
        }
    }
    check({INT_MIN, INT_MIN, 0, INT_MAX}, {INT_MIN, INT_MIN + 1, 0, 1, INT_MAX});

    std::vector<int> big(100000);
    for (std::size_t i = 0; i < big.size(); ++i) big[i] = static_cast<int>(2 * i);
    std::vector<int> q;
    for (int i = 0; i < 20000; ++i) q.push_back(static_cast<int>(rng() % 200002) - 1);
    check(big, q);

    // Cây đầy đủ cao 10: đường đi qua 10 nút, 4 nút đầu chung một dòng, mỗi nút sau một dòng riêng.
    std::vector<int> full(1023);
    for (std::size_t i = 0; i < full.size(); ++i) full[i] = static_cast<int>(2 * i);
    const SortedArray array(full);
    const Eytzinger tree(full);
    for (int x = -1; x <= 2047; ++x) {
        std::set<std::uintptr_t> in_tree, in_array;
        tree.search(x, Lines{&in_tree});
        assert(in_tree.size() == 7);
        search_branchless(array.data(), full.size(), x, Lines{&in_array});
        assert(in_array.size() >= 1 && in_array.size() <= 8);
    }
    std::cout << "OK\n";
}
