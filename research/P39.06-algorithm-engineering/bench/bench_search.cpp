// Đo bốn cách tìm cận dưới. Thiết kế ở bench/protocol.md. Dùng (CSV ra stdout):
//   bench_search time  SỐ_KHỐI   block,n,variant,mode,position,ns        (trang 4 KiB)
//   bench_search pages SỐ_KHỐI   block,n,variant,mode,pages,position,ns  (4 KiB và 2 MiB)
//   bench_search lines           n,variant,comparisons,lines
//   bench_search chase SỐ_KHỐI   block,bytes,ns                          (một lần đọc phụ thuộc)
#include <sys/mman.h>

#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <iostream>
#include <memory>
#include <random>
#include <string>
#include <utility>
#include <vector>

#include "../src/search.hpp"

constexpr std::size_t kQueries = std::size_t{1} << 16;

struct Data {
    explicit Data(const std::vector<int>& values) : n(values.size()), sorted(values), tree(values) {}
    std::size_t n;
    SortedArray sorted;
    Eytzinger tree;
};

std::unique_ptr<Data> make_data(int log_n) {
    std::vector<int> values(std::size_t{1} << log_n);
    for (std::size_t i = 0; i < values.size(); ++i) values[i] = static_cast<int>(2 * i);
    return std::make_unique<Data>(values);
}

struct Std {
    int operator()(const Data& d, int x) const { return search_std(d.sorted.data(), d.n, x); }
};
struct Branchless {
    int operator()(const Data& d, int x) const { return search_branchless(d.sorted.data(), d.n, x); }
};
struct Prefetch {
    int operator()(const Data& d, int x) const { return search_prefetch(d.sorted.data(), d.n, x); }
};
struct EytzingerPlain {
    int operator()(const Data& d, int x) const { return d.tree.search(x); }
};
struct EytzingerPrefetch {
    int operator()(const Data& d, int x) const { return d.tree.search_prefetch(x); }
};

// Vòng đo. Mỗi (cách tìm, chế độ) là một hàm riêng để đọc được mã máy của nó.
// Chế độ độ trễ: x phụ thuộc kết quả trước, nên truy vấn sau phải đợi truy vấn trước.
// Giá trị trong mảng đều chẵn nên prev & 1 gần như luôn bằng 0 (chỉ khác khi không có đáp án).
template <class Find, bool Latency>
__attribute__((noinline)) std::uint64_t run_queries(const Data& d, const std::vector<int>& q) {
    Find find;
    std::uint64_t sum = 0;
    int prev = 0;
    for (const int raw : q) {
        const int x = Latency ? raw + (prev & 1) : raw;
        prev = find(d, x);
        sum += static_cast<std::uint32_t>(prev);
    }
    return sum;
}

using Runner = std::uint64_t (*)(const Data&, const std::vector<int>&);
struct Variant {
    const char* name;
    Runner throughput, latency;
};
template <class Find>
constexpr Variant variant(const char* name) {
    return {name, run_queries<Find, false>, run_queries<Find, true>};
}
const Variant kVariants[] = {
    variant<Std>("std"),
    variant<Branchless>("branchless"),
    variant<Prefetch>("prefetch"),
    variant<EytzingerPlain>("eytzinger"),
    variant<EytzingerPrefetch>("eytzinger_prefetch"),
    variant<Std>("std_again"),  // A/A: đúng mã của "std"
};
const char* const kModes[] = {"throughput", "latency"};

std::vector<int> make_queries(std::size_t n, std::uint64_t seed, std::size_t count) {
    std::mt19937_64 rng(seed);
    std::vector<int> q(count);
    for (int& x : q) x = static_cast<int>(rng() % (2 * n + 1));
    return q;
}

// Đáp án đối chiếu, tính bằng std::lower_bound sau khi đã đo (a[n] = INT_MAX).
std::uint64_t reference(const Data& d, const std::vector<int>& q, bool latency) {
    const int* a = d.sorted.data();
    std::uint64_t sum = 0;
    int prev = 0;
    for (const int raw : q) {
        const int x = latency ? raw + (prev & 1) : raw;
        prev = *std::lower_bound(a, a + d.n, x);
        sum += static_cast<std::uint32_t>(prev);
    }
    return sum;
}

// Nanô giây mỗi truy vấn. Chạy nóng một bộ truy vấn khác trước để cache ở trạng thái dừng.
double measure(const Data& d, const Variant& v, bool latency, std::uint64_t seed) {
    const Runner run = latency ? v.latency : v.throughput;
    const auto warm = make_queries(d.n, seed * 2 + 1, kQueries);
    const auto q = make_queries(d.n, seed * 2, kQueries);
    const std::uint64_t warmed = run(d, warm);
    const auto start = std::chrono::steady_clock::now();
    const std::uint64_t got = run(d, q);
    const auto stop = std::chrono::steady_clock::now();
    if (got != reference(d, q, latency) || warmed != reference(d, warm, latency)) {
        std::cerr << "sai kết quả: " << v.name << "\n";
        std::exit(1);
    }
    return std::chrono::duration<double, std::nano>(stop - start).count() / q.size();
}

// Fisher-Yates trên mt19937_64: chuẩn C++ không quy định thuật toán của std::shuffle.
template <class T>
void shuffle_with(std::vector<T>& a, std::mt19937_64& rng) {
    for (std::size_t i = a.size(); i > 1; --i) std::swap(a[i - 1], a[rng() % i]);
}

long anon_huge_kb() {
    std::FILE* f = std::fopen("/proc/self/smaps_rollup", "r");
    long kb = -1;
    char line[256];
    while (f != nullptr && std::fgets(line, sizeof line, f))
        if (std::sscanf(line, "AnonHugePages: %ld kB", &kb) == 1) break;
    if (f != nullptr) std::fclose(f);
    return kb;
}

// Gộp các trang 4 KiB nằm trọn trong mảng thành trang 2 MiB, ngay lập tức.
void collapse(const int* data, std::size_t count) {
    constexpr std::uintptr_t page = 4096;
    const auto first = reinterpret_cast<std::uintptr_t>(data);
    const std::uintptr_t begin = (first + page - 1) / page * page;
    const std::uintptr_t end = (first + count * sizeof(int)) / page * page;
    void* p = reinterpret_cast<void*>(begin);
    if (madvise(p, end - begin, MADV_HUGEPAGE) != 0 || madvise(p, end - begin, MADV_COLLAPSE) != 0) {
        std::perror("madvise");
        std::exit(1);
    }
}

void time_mode(int blocks) {
    const std::vector<int> logs{10, 14, 18, 22, 27};
    std::vector<std::unique_ptr<Data>> data;
    for (int log_n : logs) data.push_back(make_data(log_n));
    std::cerr << "time: AnonHugePages = " << anon_huge_kb() << " kB\n";
    std::cout << "block,n,variant,mode,position,ns\n";
    for (int block = 1; block <= blocks; ++block) {
        std::mt19937_64 rng(1000 + block);
        std::vector<int> sizes{0, 1, 2, 3, 4};
        shuffle_with(sizes, rng);
        for (int s : sizes) {
            std::vector<std::pair<int, int>> cells;
            for (int v = 0; v < 6; ++v)
                for (int mode = 0; mode < 2; ++mode) cells.emplace_back(v, mode);
            shuffle_with(cells, rng);
            for (std::size_t position = 0; position < cells.size(); ++position) {
                const auto [v, mode] = cells[position];
                const std::uint64_t seed = 1000000ull * block + 1000 * logs[s] + 10 * v + mode;
                const double ns = measure(*data[s], kVariants[v], mode == 1, seed);
                std::printf("%d,%zu,%s,%s,%zu,%.3f\n", block, data[s]->n, kVariants[v].name,
                            kModes[mode], position, ns);
            }
        }
    }
}

void pages_mode(int blocks) {
    const std::vector<int> logs{22, 27};
    const std::vector<int> chosen{0, 1, 3, 4};  // std, branchless, eytzinger, eytzinger_prefetch
    std::vector<std::unique_ptr<Data>> data[2];  // [0]: trang 4 KiB, [1]: trang 2 MiB
    for (int log_n : logs) data[0].push_back(make_data(log_n));
    std::cerr << "pages: AnonHugePages trước khi gộp = " << anon_huge_kb() << " kB\n";
    for (int log_n : logs) {
        data[1].push_back(make_data(log_n));
        const Data& d = *data[1].back();
        collapse(d.sorted.data(), d.n + 1);
        collapse(d.tree.data(), d.n + 1);
    }
    std::cerr << "pages: AnonHugePages sau khi gộp = " << anon_huge_kb() << " kB\n";
    const char* const pages_names[] = {"4k", "2m"};
    std::cout << "block,n,variant,mode,pages,position,ns\n";
    for (int block = 1; block <= blocks; ++block) {
        std::mt19937_64 rng(2000 + block);
        for (std::size_t s = 0; s < logs.size(); ++s) {
            std::vector<std::pair<int, std::pair<int, int>>> cells;  // (biến thể, (chế độ, trang))
            for (int v : chosen)
                for (int mode = 0; mode < 2; ++mode)
                    for (int pages = 0; pages < 2; ++pages) cells.push_back({v, {mode, pages}});
            shuffle_with(cells, rng);
            for (std::size_t position = 0; position < cells.size(); ++position) {
                const int v = cells[position].first;
                const int mode = cells[position].second.first, pages = cells[position].second.second;
                // cùng bộ truy vấn cho hai cỡ trang
                const std::uint64_t seed = 2000000ull * block + 1000 * logs[s] + 10 * v + mode;
                const Data& d = *data[pages][s];
                const double ns = measure(d, kVariants[v], mode == 1, seed);
                std::printf("%d,%zu,%s,%s,%s,%zu,%.3f\n", block, d.n, kVariants[v].name,
                            kModes[mode], pages_names[pages], position, ns);
            }
        }
    }
}

void lines_mode() {
    std::cout << "n,variant,comparisons,lines\n";
    for (int log_n : {10, 14, 18, 22, 27}) {
        const auto d = make_data(log_n);
        const auto q = make_queries(d->n, 7, 4096);
        for (const std::string name : {"std", "branchless", "eytzinger"}) {
            std::vector<std::uintptr_t> lines;
            const auto touch = [&](const int* p) {
                lines.push_back(reinterpret_cast<std::uintptr_t>(p) / 64);
            };
            double comparisons = 0, distinct = 0;
            for (const int x : q) {
                lines.clear();
                if (name == "std") search_std(d->sorted.data(), d->n, x, touch);
                else if (name == "branchless") search_branchless(d->sorted.data(), d->n, x, touch);
                else d->tree.search(x, touch);
                comparisons += lines.size() - 1;  // lần đọc cuối lấy kết quả, không so sánh
                std::sort(lines.begin(), lines.end());
                distinct += std::unique(lines.begin(), lines.end()) - lines.begin();
            }
            std::printf("%zu,%s,%.3f,%.3f\n", d->n, name.c_str(), comparisons / q.size(),
                        distinct / q.size());
        }
    }
}

// Độ trễ một lần đọc: đi theo một chu trình ngẫu nhiên qua mọi dòng cache của vùng nhớ.
struct alignas(64) Node {
    std::uint32_t next;
};

void chase_mode(int blocks) {
    const std::size_t bytes[] = {32u << 10, 256u << 10, 1u << 20, 16u << 20, 64u << 20, 512u << 20};
    constexpr std::size_t kSteps = std::size_t{1} << 21;
    std::vector<std::vector<Node>> rings;
    std::mt19937_64 rng(3);
    for (std::size_t size : bytes) {
        std::vector<std::uint32_t> next(size / sizeof(Node));
        for (std::size_t i = 0; i < next.size(); ++i) next[i] = static_cast<std::uint32_t>(i);
        for (std::size_t i = next.size() - 1; i > 0; --i)  // Sattolo: đúng một chu trình
            std::swap(next[i], next[rng() % i]);
        std::vector<Node> ring(next.size());
        for (std::size_t i = 0; i < next.size(); ++i) ring[i].next = next[i];
        rings.push_back(std::move(ring));
    }
    std::cerr << "chase: AnonHugePages = " << anon_huge_kb() << " kB\n";
    std::cout << "block,bytes,ns\n";
    std::uint32_t at = 0;
    for (int block = 1; block <= blocks; ++block) {
        std::vector<int> order{0, 1, 2, 3, 4, 5};
        shuffle_with(order, rng);
        for (int r : order) {
            const auto& ring = rings[r];
            at %= ring.size();
            for (std::size_t i = std::min(ring.size(), kSteps); i > 0; --i) at = ring[at].next;
            const auto start = std::chrono::steady_clock::now();
            for (std::size_t i = kSteps; i > 0; --i) at = ring[at].next;
            const auto stop = std::chrono::steady_clock::now();
            std::printf("%d,%zu,%.3f\n", block, bytes[r],
                        std::chrono::duration<double, std::nano>(stop - start).count() / kSteps);
        }
    }
    std::cerr << "chase: vị trí cuối " << at << "\n";  // dùng kết quả để vòng lặp không bị bỏ
}

int main(int argc, char** argv) {
    const std::string mode = argc > 1 ? argv[1] : "";
    const int blocks = argc > 2 ? std::stoi(argv[2]) : 0;
    if (mode == "lines") lines_mode();
    else if (mode == "time" && blocks > 0) time_mode(blocks);
    else if (mode == "pages" && blocks > 0) pages_mode(blocks);
    else if (mode == "chase" && blocks > 0) chase_mode(blocks);
    else {
        std::cerr << "dùng: bench_search time|pages|chase SỐ_KHỐI, hoặc bench_search lines\n";
        return 2;
    }
}
