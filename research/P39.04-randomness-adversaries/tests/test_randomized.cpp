// Kiểm thử ba ví dụ của bài: Freivalds, đối thủ thích nghi chống quicksort
// và đầu vào chống băm modulo 2^64.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>

#include "../src/anti_hash.hpp"
#include "../src/freivalds.hpp"
#include "../src/quicksort_adversary.hpp"

// Oracle: nhân ma trận theo định nghĩa trong Z/2^64.
Matrix multiply(const Matrix& a, const Matrix& b) {
    const std::size_t n = a.size();
    Matrix c(n, std::vector<std::uint64_t>(n, 0));
    for (std::size_t i = 0; i < n; ++i)
        for (std::size_t k = 0; k < n; ++k)
            for (std::size_t j = 0; j < n; ++j) c[i][j] += a[i][k] * b[k][j];
    return c;
}

void check_freivalds() {
    std::mt19937_64 rng(3);
    for (std::size_t n : {1, 2, 5, 16}) {
        Matrix a(n, std::vector<std::uint64_t>(n)), b = a;
        for (auto* m : {&a, &b})
            for (auto& row : *m)
                for (auto& x : row) x = rng();
        const Matrix c = multiply(a, b);
        for (int round = 0; round < 200; ++round) assert(freivalds_round(a, b, c, rng));

        // Một ô sai, kể cả sai đúng bằng 2^63: xác suất lọt đúng bằng 1/2.
        for (std::uint64_t delta : {std::uint64_t{1}, std::uint64_t{1} << 63}) {
            Matrix wrong = c;
            wrong[rng() % n][rng() % n] += delta;
            int passed = 0;
            for (int round = 0; round < 20000; ++round) passed += freivalds_round(a, b, wrong, rng);
            assert(passed > 9400 && passed < 10600);
        }
        // Sai nhiều ô: xác suất lọt vẫn không quá 1/2.
        Matrix wrong = c;
        for (auto& row : wrong)
            for (auto& x : row) x += rng() % 3;
        if (wrong != c) {
            int passed = 0;
            for (int round = 0; round < 20000; ++round) passed += freivalds_round(a, b, wrong, rng);
            assert(passed < 10600);
        }
    }
}

// Sắp các chỉ số theo values, trả về số phép so sánh.
long long count_on_fixed_input(const std::vector<int>& values, std::uint32_t seed) {
    std::vector<int> ids(values.size());
    std::iota(ids.begin(), ids.end(), 0);
    long long comparisons = 0;
    std::mt19937 rng(seed);
    quick_sort(ids, [&](int x, int y) { ++comparisons; return values[x] < values[y]; }, rng);
    for (std::size_t i = 1; i < ids.size(); ++i) assert(values[ids[i - 1]] < values[ids[i]]);
    return comparisons;
}

double expected_comparisons(int n) {  // 2(n+1)H_n - 4n
    double h = 0;
    for (int i = 1; i <= n; ++i) h += 1.0 / i;
    return 2.0 * (n + 1) * h - 4.0 * n;
}

// Đầu vào cố định, bit ngẫu nhiên độc lập với đầu vào: kỳ vọng đúng công thức.
void check_expected_comparisons() {
    std::mt19937 rng(8);
    for (int n : {2, 3, 10, 1000}) {
        std::vector<int> sorted(n), shuffled(n);
        std::iota(sorted.begin(), sorted.end(), 0);
        shuffled = sorted;
        std::shuffle(shuffled.begin(), shuffled.end(), rng);
        for (const auto& input : {sorted, shuffled}) {
            double total = 0;
            long long least = -1, most = 0;
            const int runs = 4000;
            for (int seed = 0; seed < runs; ++seed) {
                const long long count = count_on_fixed_input(input, seed);
                total += count;
                most = std::max(most, count);
                least = least < 0 ? count : std::min(least, count);
            }
            assert(std::abs(total / runs - expected_comparisons(n)) <= 0.02 * expected_comparisons(n) + 0.05);
            if (n == 1000)
                std::cout << "n=1000, 4000 seeds, " << (std::is_sorted(input.begin(), input.end()) ? "sorted" : "shuffled")
                          << " input: min " << least << " mean " << std::llround(total / runs)
                          << " max " << most << "\n";
        }
    }
}

void check_adaptive_adversary() {
    std::cout << "n  adaptive  replay  other_seeds_mean  expected\n";
    for (int n : {1000, 4000, 16000}) {
        KillerAdversary adversary(n);
        std::vector<int> ids(n);
        std::iota(ids.begin(), ids.end(), 0);
        std::mt19937 rng(1);
        quick_sort(ids, [&](int x, int y) { return adversary.less(x, y); }, rng);
        const long long adaptive = adversary.comparisons();
        const std::vector<int> values = adversary.values();

        std::vector<int> check = values;
        std::sort(check.begin(), check.end());
        for (int i = 0; i < n; ++i) assert(check[i] == i);  // là một hoán vị thật
        for (int i = 1; i < n; ++i) assert(values[ids[i - 1]] < values[ids[i]]);

        const long long replay = count_on_fixed_input(values, 1);
        assert(replay == adaptive);  // cùng hạt giống: mọi câu trả lời lặp lại y hệt
        double mean = 0;
        for (std::uint32_t seed = 100; seed < 120; ++seed) mean += count_on_fixed_input(values, seed) / 20.0;
        std::cout << n << "  " << adaptive << "  " << replay << "  " << std::llround(mean) << "  "
                  << std::llround(expected_comparisons(n)) << "\n";
        assert(adaptive > static_cast<long long>(n) * n / 8);
        assert(std::abs(mean - expected_comparisons(n)) <= 0.1 * expected_comparisons(n));
    }
}

void check_thue_morse() {
    const std::string s = thue_morse(10, 'a', 'b'), t = thue_morse(10, 'b', 'a');
    assert(s.size() == 1024 && s != t);
    for (std::uint64_t base = 1; base < 20000; base += 2) assert(hash64(s, base) == hash64(t, base));
    std::mt19937_64 rng(4);
    for (int trial = 0; trial < 20000; ++trial) {
        const std::uint64_t base = rng() | 1;
        assert(hash64(s, base) == hash64(t, base));
    }
    // Độ dài 512 chưa đủ cho mọi cơ số lẻ.
    assert(hash64(thue_morse(9, 'a', 'b'), 3) != hash64(thue_morse(9, 'b', 'a'), 3));
    // Đẳng thức H(T_k) - H(đảo) = ('a' - 'b') * tích (1 - B^(2^i)).
    for (int k = 0; k <= 12; ++k) {
        const std::uint64_t base = rng();
        std::uint64_t product = static_cast<std::uint64_t>('a') - static_cast<std::uint64_t>('b'), power = base;
        for (int i = 0; i < k; ++i) {
            product *= 1 - power;
            power *= power;
        }
        assert(hash64(thue_morse(k, 'a', 'b'), base) - hash64(thue_morse(k, 'b', 'a'), base) == product);
    }
    // Modulo nguyên tố với cơ số ngẫu nhiên thì cặp này không còn va chạm.
    for (int trial = 0; trial < 1000; ++trial) {
        const std::uint64_t base = 256 + rng() % (kMersenne61 - 512);
        assert(hash61(s, base) != hash61(t, base));
    }
    assert(hash61("ab", 1000) == 'a' + 1000ULL * 'b');
    assert(hash61("aa", kMersenne61 - 1) == 0);  // 97 + 97·(-1)
}

// Hai trường hợp suy biến được nêu trong bài.
void check_degenerate_cases() {
    // Mọi phần tử bằng nhau: phân hoạch Lomuto tốn đúng n(n-1)/2 với mọi hạt giống.
    const std::vector<int> equal(1000, 7);
    for (std::uint32_t seed = 0; seed < 5; ++seed) {
        std::vector<int> ids(equal.size());
        std::iota(ids.begin(), ids.end(), 0);
        long long comparisons = 0;
        std::mt19937 rng(seed);
        quick_sort(ids, [&](int x, int y) { ++comparisons; return equal[x] < equal[y]; }, rng);
        assert(comparisons == 1000LL * 999 / 2);
    }
    // Cơ số chẵn modulo 2^64: ký tự từ vị trí 64 trở đi không còn ảnh hưởng.
    const std::string head(64, 'a');
    for (std::uint64_t base : {2, 6, 1000}) assert(hash64(head + "x", base) == hash64(head + "y", base));
    assert(hash64(head + "x", 3) != hash64(head + "y", 3));
}

int main() {
    check_freivalds();
    check_expected_comparisons();
    check_adaptive_adversary();
    check_thue_morse();
    check_degenerate_cases();
    std::cout << "OK\n";
}
