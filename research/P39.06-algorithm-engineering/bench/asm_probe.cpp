// Biên dịch riêng từng cách tìm để đọc mã máy: g++ -std=c++17 -O2 -S bench/asm_probe.cpp
#include "../src/search.hpp"

int probe_std(const int* a, std::size_t n, int x) { return search_std(a, n, x); }
int probe_branchless(const int* a, std::size_t n, int x) { return search_branchless(a, n, x); }
int probe_eytzinger(const Eytzinger& tree, int x) { return tree.search(x); }
