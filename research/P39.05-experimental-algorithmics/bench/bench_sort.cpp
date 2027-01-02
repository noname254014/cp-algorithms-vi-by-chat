// Thí nghiệm bóc tách merge sort lai: khối ngẫu nhiên đầy đủ, thứ tự chạy xáo trong từng khối.
// Dùng: bench_sort time|count N SỐ_KHỐI   (kết quả CSV ra stdout)
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <random>
#include <string>
#include <utility>
#include <vector>

#include "../src/merge_sort.hpp"

// Fisher-Yates trên mt19937: chuẩn C++ không quy định thuật toán của std::shuffle.
template <class T>
void shuffle_with(std::vector<T>& a, std::mt19937& rng) {
    for (std::size_t i = a.size(); i > 1; --i) std::swap(a[i - 1], a[rng() % i]);
}

std::vector<int> make_input(const std::string& kind, int n, std::uint32_t seed) {
    std::vector<int> a(n);
    for (int i = 0; i < n; ++i) a[i] = i;
    std::mt19937 rng(seed);
    if (kind == "random") shuffle_with(a, rng);
    if (kind == "nearly")  // đổi chỗ ngẫu nhiên n/100 lần trên mảng đã sắp
        for (int s = 0; s < n / 100; ++s) {
            const int i = rng() % n, j = rng() % n;
            std::swap(a[i], a[j]);
        }
    return a;
}

struct Variant {
    const char* name;
    bool library;
    Options options;
};
const Variant kVariants[] = {
    {"full", false, {true, true}},       {"no_insertion", false, {false, true}},
    {"no_skip", false, {true, false}},   {"plain", false, {false, false}},
    {"full_again", false, {true, true}},  // A/A: giống hệt "full"
    {"std_stable", true, {}},
};
const char* const kInputs[] = {"random", "nearly", "sorted"};

template <class Less>
void run(const Variant& variant, std::vector<int>& a, Less less) {
    if (variant.library) std::stable_sort(a.begin(), a.end(), less);
    else merge_sort(a, variant.options, less);
}

double time_once(const Variant& variant, const std::vector<int>& input) {
    std::vector<int> work = input;  // chép ngoài vùng đo
    const auto start = std::chrono::steady_clock::now();
    run(variant, work, std::less<int>{});
    const auto stop = std::chrono::steady_clock::now();
    // Dùng kết quả: vừa kiểm đúng, vừa không cho trình biên dịch bỏ công việc.
    if (!std::is_sorted(work.begin(), work.end())) {
        std::cerr << "sai kết quả: " << variant.name << "\n";
        std::exit(1);
    }
    return std::chrono::duration<double, std::nano>(stop - start).count();
}

int main(int argc, char** argv) {
    if (argc != 4) {
        std::cerr << "dùng: bench_sort time|count N SO_KHOI\n";
        return 2;
    }
    const std::string mode = argv[1];
    const int n = std::stoi(argv[2]), blocks = std::stoi(argv[3]);

    if (mode == "count") {  // số phép so sánh của khối 1: xác định, không phụ thuộc máy
        std::cout << "input,variant,comparisons\n";
        for (const char* kind : kInputs) {
            const auto input = make_input(kind, n, 1);
            for (const auto& variant : kVariants) {
                long long count = 0;
                std::vector<int> work = input;
                run(variant, work, [&](int x, int y) { ++count; return x < y; });
                std::cout << kind << "," << variant.name << "," << count << "\n";
            }
        }
        return 0;
    }

    for (const char* kind : kInputs)  // chạy nóng, không ghi
        for (const auto& variant : kVariants) time_once(variant, make_input(kind, n, 0));
    std::cout << "block,input,variant,position,ns\n";
    for (int block = 1; block <= blocks; ++block) {
        int kind_index = 0;
        for (const char* kind : kInputs) {
            const auto input = make_input(kind, n, block);  // mọi biến thể dùng chung đầu vào
            std::vector<int> order{0, 1, 2, 3, 4, 5};
            std::mt19937 rng(1000 * block + kind_index++);
            shuffle_with(order, rng);
            for (int position = 0; position < 6; ++position) {
                const Variant& variant = kVariants[order[position]];
                const double ns = time_once(variant, input);
                std::cout << block << "," << kind << "," << variant.name << "," << position << ","
                          << static_cast<long long>(ns) << "\n";
            }
        }
    }
}
