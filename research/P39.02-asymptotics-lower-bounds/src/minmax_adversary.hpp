#pragma once
#include <cstddef>
#include <utility>
#include <vector>

// Đối thủ thích nghi cho bài tìm đồng thời phần tử nhỏ nhất và lớn nhất bằng so sánh.
// Giá trị chưa được cố định trước: đối thủ chỉ sửa giá trị theo hướng không làm sai
// các câu trả lời đã đưa ra, và chọn câu trả lời tiết lộ ít thông tin nhất.
class Adversary {
  public:
    explicit Adversary(int n) : value_(n), lost_(n), won_(n), hi_(n - 1), lo_(0) {
        for (int i = 0; i < n; ++i) value_[i] = i;
    }

    // Trả lời a[i] < a[j]? Điều kiện trước: i != j.
    bool less(int i, int j) {
        ++comparisons_;
        bool i_wins = choose_winner(i, j);
        int big = i_wins ? i : j, small = i_wins ? j : i;
        // Nâng phần tử chưa thua lần nào, hoặc hạ phần tử chưa thắng lần nào,
        // đều giữ nguyên mọi câu trả lời cũ.
        if (value_[big] < value_[small]) {
            if (!lost_[big]) value_[big] = ++hi_;
            else value_[small] = --lo_;
        }
        won_[big] = true;
        lost_[small] = true;
        return !i_wins;
    }

    const std::vector<long long>& values() const { return value_; }
    std::size_t comparisons() const { return comparisons_; }

  private:
    // Chọn bên thắng sao cho số sự kiện mới ("đã thắng", "đã thua") là ít nhất;
    // khi bằng nhau thì trả lời theo giá trị hiện tại.
    // Khi một hướng ít sự kiện hơn hẳn thì luôn thực hiện được: nếu "big đã thua"
    // và "small đã thắng" cùng đúng thì hướng ngược lại tốn 0 sự kiện.
    bool choose_winner(int i, int j) const {
        int new_if_i_wins = !won_[i] + !lost_[j];
        int new_if_j_wins = !won_[j] + !lost_[i];
        if (new_if_i_wins != new_if_j_wins) return new_if_i_wins < new_if_j_wins;
        return value_[i] > value_[j];
    }

    std::vector<long long> value_;
    std::vector<bool> lost_, won_;
    long long hi_, lo_;
    std::size_t comparisons_ = 0;
};

// Tìm (chỉ số min, chỉ số max) của n >= 1 phần tử phân biệt bằng nhiều nhất
// ceil(3n/2) - 2 phép so sánh: ghép cặp, người thắng tranh max, người thua tranh min.
template <class Less>
std::pair<int, int> min_max_pairs(int n, Less less) {
    int mn = 0, mx = 0, start = 1;
    if (n % 2 == 0) {
        if (less(0, 1)) mx = 1;
        else mn = 1;
        start = 2;
    }
    for (int i = start; i + 1 < n; i += 2) {
        int lo = i, hi = i + 1;
        if (less(hi, lo)) std::swap(lo, hi);
        if (less(lo, mn)) mn = lo;
        if (less(mx, hi)) mx = hi;
    }
    return {mn, mx};
}
