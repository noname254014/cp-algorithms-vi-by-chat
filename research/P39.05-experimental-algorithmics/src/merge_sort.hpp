#pragma once
#include <algorithm>
#include <cstddef>
#include <functional>
#include <utility>
#include <vector>

// Hai thành phần bật/tắt được của merge sort lai, dùng cho thí nghiệm bóc tách.
struct Options {
    bool insertion = true;     // đoạn dài không quá kCutoff thì sắp chèn
    bool skip_ordered = true;  // hai nửa đã đúng thứ tự thì khỏi trộn
};
inline constexpr std::size_t kCutoff = 24;

template <class T, class Less>
void merge_sort_range(T* a, T* buffer, std::size_t n, const Options& options, Less& less) {
    if (n < 2) return;
    if (options.insertion && n <= kCutoff) {
        for (std::size_t i = 1; i < n; ++i) {
            T value = std::move(a[i]);
            std::size_t j = i;
            for (; j > 0 && less(value, a[j - 1]); --j) a[j] = std::move(a[j - 1]);
            a[j] = std::move(value);
        }
        return;
    }
    const std::size_t half = n / 2;
    merge_sort_range(a, buffer, half, options, less);
    merge_sort_range(a + half, buffer, n - half, options, less);
    if (options.skip_ordered && !less(a[half], a[half - 1])) return;
    std::move(a, a + half, buffer);  // chỉ cần chép nửa trái
    std::size_t left = 0, right = half, out = 0;
    while (left < half && right < n)
        a[out++] = less(a[right], buffer[left]) ? std::move(a[right++]) : std::move(buffer[left++]);
    std::move(buffer + left, buffer + half, a + out);
}

// Sắp ổn định. Cấp phát thêm n/2 phần tử.
template <class T, class Less = std::less<T>>
void merge_sort(std::vector<T>& a, Options options, Less less = Less{}) {
    std::vector<T> buffer(a.size() / 2);
    merge_sort_range(a.data(), buffer.data(), a.size(), options, less);
}
