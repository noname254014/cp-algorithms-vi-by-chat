// Kiểm thử mảng động và bộ đếm nhị phân: đối chiếu với std::vector, số nguyên
// và với chính các bất đẳng thức được chứng minh trong bài.
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <random>
#include <vector>

#include "../src/amortized.hpp"

long long potential(const DynArray& a) {
    return std::llabs(2LL * static_cast<long long>(a.size()) - static_cast<long long>(a.capacity()));
}

// Thực hiện một phép toán rồi trả về chi phí khấu hao = chi phí thật + độ tăng thế năng.
template <class Op>
long long amortized_cost(DynArray& a, Op op) {
    const long long before = potential(a);
    const std::uint64_t cost = a.cost();
    op();
    return static_cast<long long>(a.cost() - cost) + potential(a) - before;
}

void check_against_vector() {
    std::mt19937 rng(2025);
    for (int trial = 0; trial < 200; ++trial) {
        DynArray a;
        std::vector<int> oracle;
        unsigned push_percent = 50;
        std::uint64_t operations = 0;
        for (int step = 0; step < 2000; ++step) {
            if (step % 100 == 0) push_percent = 10 + rng() % 81;
            if (oracle.empty() || rng() % 100 < push_percent) {
                const int v = static_cast<int>(rng() % 1000);
                assert(amortized_cost(a, [&] { a.push(v); }) <= 3);
                oracle.push_back(v);
            } else {
                assert(amortized_cost(a, [&] { a.pop(); }) <= 3);
                oracle.pop_back();
            }
            ++operations;
            assert(a.size() == oracle.size());
            assert(a.size() <= a.capacity());
            assert(a.capacity() == 1 || 4 * a.size() > a.capacity());
            assert(a.cost() <= 3 * operations + 1);
            if (step % 97 == 0)
                for (std::size_t i = 0; i < oracle.size(); ++i) assert(a[i] == oracle[i]);
        }
    }
}

// Đẩy rồi lấy liên tục ngay tại mọi mốc kích thước, kể cả các mốc đổi dung lượng.
void check_boundaries() {
    for (int size = 0; size <= 300; ++size) {
        DynArray a;
        for (int i = 0; i < size; ++i) a.push(i);
        for (int round = 0; round < 10; ++round) {
            assert(amortized_cost(a, [&] { a.push(1); }) <= 3);
            assert(amortized_cost(a, [&] { a.pop(); }) <= 3);
        }
        while (a.size() > 0) {
            assert(amortized_cost(a, [&] { a.pop(); }) <= 3);
            if (a.size() > 0) {
                assert(amortized_cost(a, [&] { a.push(2); }) <= 3);
                assert(amortized_cost(a, [&] { a.pop(); }) <= 3);
            }
        }
        assert(a.capacity() <= 2);
    }
}

// Khi chỉ đẩy: tổng chi phí đúng bằng m + capacity - 1.
void check_push_only_identity() {
    DynArray a;
    for (std::uint64_t m = 1; m <= 5000; ++m) {
        a.push(0);
        assert(a.cost() == m + a.capacity() - 1);
        assert(a.cost() < 3 * m);
    }
}

void check_counter_increments() {
    BinaryCounter c;
    for (std::uint64_t m = 1; m <= 100000; ++m) {
        c.increment();
        const auto ones = static_cast<std::uint64_t>(__builtin_popcountll(m));
        assert(c.value() == m);
        assert(c.ones() == ones);
        assert(c.flips() == 2 * m - ones);
    }
}

void check_counter_mixed() {
    std::mt19937 rng(11);
    BinaryCounter c;
    std::uint64_t oracle = 0;
    for (int step = 0; step < 100000; ++step) {
        if (oracle == 0 || rng() % 2) {
            c.increment();
            ++oracle;
        } else {
            c.decrement();
            --oracle;
        }
        assert(c.value() == oracle);
    }
}

// Có cả phép giảm thì mỗi phép toán có thể tốn k+1 lần lật, lặp mãi.
void check_counter_alternation_is_expensive() {
    for (int k = 1; k <= 20; ++k) {
        BinaryCounter c;
        for (std::uint64_t i = 1; i < (1ULL << k); ++i) c.increment();
        const std::uint64_t before = c.flips();
        for (int round = 0; round < 5; ++round) {
            c.increment();
            c.decrement();
        }
        assert(c.flips() - before == 10ULL * (k + 1));
    }
}

int main() {
    check_against_vector();
    check_boundaries();
    check_push_only_identity();
    check_counter_increments();
    check_counter_mixed();
    check_counter_alternation_is_expensive();
    std::cout << "OK\n";
}
