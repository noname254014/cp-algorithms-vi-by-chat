// Bốn cách tìm cận dưới (phần tử nhỏ nhất >= x) trên một tập số đã sắp.
// Khi không có phần tử nào >= x, mọi hàm trả INT_MAX.
#pragma once
#include <algorithm>
#include <climits>
#include <cstddef>
#include <cstdint>
#include <cstdlib>
#include <memory>
#include <new>
#include <type_traits>
#include <vector>

// Hàm ghi dấu truy cập. Bản mặc định không làm gì và bị trình biên dịch bỏ đi.
struct Ignore { void operator()(const int*) const {} };

// Mảng int căn theo dòng cache 64 byte.
struct Free { void operator()(int* p) const { std::free(p); } };
using AlignedInts = std::unique_ptr<int[], Free>;

inline AlignedInts allocate_aligned(std::size_t count) {
    const std::size_t bytes = (count * sizeof(int) + 63) / 64 * 64;
    void* p = std::aligned_alloc(64, bytes);
    if (p == nullptr) throw std::bad_alloc();
    return AlignedInts(static_cast<int*>(p));
}

// Mảng đã sắp kèm phần tử chốt a[n] = INT_MAX, nên không hàm nào phải kiểm "hết mảng".
class SortedArray {
public:
    explicit SortedArray(const std::vector<int>& sorted) : a_(allocate_aligned(sorted.size() + 1)) {
        std::copy(sorted.begin(), sorted.end(), a_.get());
        a_[sorted.size()] = INT_MAX;
    }
    const int* data() const { return a_.get(); }

private:
    AlignedInts a_;
};

// 1. Thư viện chuẩn.
template <class Touch = Ignore>
int search_std(const int* a, std::size_t n, int x, Touch touch = {}) {
    if constexpr (std::is_same_v<Touch, Ignore>) {
        return *std::lower_bound(a, a + n, x);
    } else {
        const int* it = std::lower_bound(a, a + n, x, [&](const int& e, int value) {
            touch(&e);
            return e < value;
        });
        touch(it);
        return *it;
    }
}

// 2. Tìm nhị phân không rẽ nhánh. Bất biến: chỉ số cận dưới nằm trong [base, base + len].
template <class Touch = Ignore>
int search_branchless(const int* a, std::size_t n, int x, Touch touch = {}) {
    const int* base = a;
    std::size_t len = n;
    while (len > 1) {
        const std::size_t half = len / 2;
        touch(base + half);
        base = base[half] < x ? base + half : base;
        len -= half;
    }
    touch(base);
    const std::size_t step = *base < x;
    touch(base + step);
    return base[step];
}

// 3. Như trên, và nạp trước cả hai vị trí có thể được đọc ở vòng sau.
inline int search_prefetch(const int* a, std::size_t n, int x) {
    const int* base = a;
    std::size_t len = n;
    while (len > 1) {
        const std::size_t half = len / 2;
        const std::size_t next_half = (len - half) / 2;
        __builtin_prefetch(base + next_half);
        __builtin_prefetch(base + half + next_half);
        base = base[half] < x ? base + half : base;
        len -= half;
    }
    return base[*base < x];
}

// 4. Bố cục Eytzinger: cây tìm kiếm nhị phân gần đầy đủ lưu theo tầng, gốc ở chỉ số 1,
// con của k là 2k và 2k + 1. Ô 0 giữ INT_MAX cho trường hợp không có đáp án.
class Eytzinger {
public:
    explicit Eytzinger(const std::vector<int>& sorted) : n_(sorted.size()), t_(allocate_aligned(n_ + 1)) {
        t_[0] = INT_MAX;
        std::size_t next = 0;
        fill(sorted, next, 1);
    }

    const int* data() const { return t_.get(); }

    template <class Touch = Ignore>
    int search(int x, Touch touch = {}) const {
        std::size_t k = 1;
        while (k <= n_) {
            touch(&t_[k]);
            k = 2 * k + (t_[k] < x);
        }
        k = last_left_turn(k);
        touch(&t_[k]);
        return t_[k];
    }

    // Nạp trước dòng chứa 16 hậu duệ cách 4 tầng: các ô 16k .. 16k + 15.
    int search_prefetch(int x) const {
        const auto start = reinterpret_cast<std::uintptr_t>(t_.get());
        std::size_t k = 1;
        while (k <= n_) {
            // Tính địa chỉ bằng số nguyên: dòng này có thể nằm ngoài mảng, và
            // prefetch không gây lỗi, nhưng con trỏ C++ ra ngoài mảng là không hợp lệ.
            __builtin_prefetch(reinterpret_cast<const void*>(start + 64 * k));
            k = 2 * k + (t_[k] < x);
        }
        return t_[last_left_turn(k)];
    }

private:
    // Bỏ các bit 1 ở cuối (những lần rẽ phải) và một bit 0 (lần rẽ trái cuối cùng).
    static std::size_t last_left_turn(std::size_t k) {
        return k >> __builtin_ffsll(~static_cast<long long>(k));
    }

    void fill(const std::vector<int>& sorted, std::size_t& next, std::size_t k) {
        if (k > n_) return;
        fill(sorted, next, 2 * k);
        t_[k] = sorted[next++];
        fill(sorted, next, 2 * k + 1);
    }

    std::size_t n_;
    AlignedInts t_;
};
