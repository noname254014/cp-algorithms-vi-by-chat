// Kiểm thử bốn biến thể merge sort dùng trong thí nghiệm bóc tách thành phần.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <random>
#include <utility>
#include <vector>

#include "../src/merge_sort.hpp"

using Item = std::pair<int, int>;  // (khóa, vị trí gốc)

int main() {
    const auto by_key = [](const Item& a, const Item& b) { return a.first < b.first; };
    std::mt19937 rng(5);
    for (int n : {0, 1, 2, 3, 23, 24, 25, 48, 49, 200, 1000, 4097}) {
        for (int distinct : {1, 4, 1000000}) {
            std::vector<Item> input(n);
            for (int i = 0; i < n; ++i) input[i] = {static_cast<int>(rng() % distinct), i};
            std::vector<Item> expected = input;
            std::stable_sort(expected.begin(), expected.end(), by_key);
            for (bool insertion : {false, true})
                for (bool skip : {false, true}) {
                    std::vector<Item> actual = input;
                    merge_sort(actual, Options{insertion, skip}, by_key);
                    assert(actual == expected);  // đúng thứ tự và ổn định
                }
        }
    }
    // Trên mảng đã sắp, bỏ qua bước trộn làm số so sánh đúng bằng n - 1, có hay không có chèn.
    for (int n : {2, 100, 4097}) {
        std::vector<int> sorted(n);
        for (int i = 0; i < n; ++i) sorted[i] = i;
        for (bool insertion : {false, true}) {
            long long count = 0;
            std::vector<int> a = sorted;
            merge_sort(a, Options{insertion, true}, [&](int x, int y) { ++count; return x < y; });
            assert(count == n - 1 && a == sorted);
        }
    }
    std::cout << "OK\n";
}
