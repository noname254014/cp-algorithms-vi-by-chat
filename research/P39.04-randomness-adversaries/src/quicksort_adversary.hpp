#pragma once
#include <random>
#include <utility>
#include <vector>

// Quicksort chọn chốt ngẫu nhiên đều, phân hoạch Lomuto. Các phần tử phải khác nhau đôi một.
template <class Less, class Rng>
void quick_sort(std::vector<int>& a, Less less, Rng& rng) {
    std::vector<std::pair<int, int>> todo{{0, static_cast<int>(a.size())}};  // các đoạn [lo, hi)
    while (!todo.empty()) {
        const auto [lo, hi] = todo.back();
        todo.pop_back();
        if (hi - lo < 2) continue;
        std::uniform_int_distribution<int> pick(lo, hi - 1);
        std::swap(a[pick(rng)], a[hi - 1]);
        int middle = lo;
        for (int i = lo; i < hi - 1; ++i)
            if (less(a[i], a[hi - 1])) std::swap(a[i], a[middle++]);
        std::swap(a[middle], a[hi - 1]);
        todo.push_back({lo, middle});
        todo.push_back({middle + 1, hi});
    }
}

// Đối thủ thích nghi theo McIlroy (1999): chỉ định giá trị khi bị so sánh.
// Phần tử chưa có giá trị là "khí", lớn hơn mọi giá trị đã cố định.
class KillerAdversary {
public:
    explicit KillerAdversary(int n) : value_(n, n) {}

    bool less(int x, int y) {
        ++comparisons_;
        if (is_gas(x) && is_gas(y)) freeze(x == candidate_ ? x : y);
        if (is_gas(x)) candidate_ = x;  // phần tử khí vừa sống sót: có thể là chốt
        else if (is_gas(y)) candidate_ = y;
        return value_[x] < value_[y];
    }
    // Một mảng cố định khớp với mọi câu đã trả lời.
    std::vector<int> values() const {
        std::vector<int> result = value_;
        int next = solid_;
        for (int& v : result)
            if (v == gas()) v = next++;
        return result;
    }
    long long comparisons() const { return comparisons_; }

private:
    int gas() const { return static_cast<int>(value_.size()); }
    bool is_gas(int i) const { return value_[i] == gas(); }
    void freeze(int i) { value_[i] = solid_++; }
    std::vector<int> value_;
    int solid_ = 0, candidate_ = 0;
    long long comparisons_ = 0;
};
