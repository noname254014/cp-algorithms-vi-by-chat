#pragma once
#include <algorithm>
#include <cassert>
#include <cstddef>
#include <cstdint>
#include <memory>
#include <vector>

// Mảng động: gấp đôi khi đầy, giảm một nửa khi chỉ còn đầy 1/4.
// cost() đếm số lần ghi hoặc xóa một phần tử, kể cả khi chép sang vùng nhớ mới.
class DynArray {
public:
    void push(int value) {
        if (size_ == capacity_) reallocate(2 * capacity_);
        data_[size_++] = value;
        ++cost_;
    }
    void pop() {
        assert(size_ > 0);
        --size_;
        ++cost_;
        if (capacity_ > 1 && size_ <= capacity_ / 4) reallocate(capacity_ / 2);
    }
    int operator[](std::size_t i) const {
        assert(i < size_);
        return data_[i];
    }
    std::size_t size() const { return size_; }
    std::size_t capacity() const { return capacity_; }
    std::uint64_t cost() const { return cost_; }

private:
    void reallocate(std::size_t new_capacity) {
        std::unique_ptr<int[]> next(new int[new_capacity]);
        std::copy(data_.get(), data_.get() + size_, next.get());
        cost_ += size_;
        data_ = std::move(next);
        capacity_ = new_capacity;
    }
    std::unique_ptr<int[]> data_{new int[1]};
    std::size_t size_ = 0, capacity_ = 1;
    std::uint64_t cost_ = 0;
};

// Bộ đếm nhị phân dài tùy ý. flips() đếm số bit đã bị lật.
class BinaryCounter {
public:
    void increment() {
        std::size_t i = 0;
        while (i < bits_.size() && bits_[i]) flip(i++);
        if (i == bits_.size()) bits_.push_back(false);
        flip(i);
    }
    void decrement() {
        assert(ones_ > 0);
        std::size_t i = 0;
        while (!bits_[i]) flip(i++);
        flip(i);
    }
    std::uint64_t value() const {  // chỉ đúng khi giá trị vừa 64 bit
        std::uint64_t v = 0;
        for (std::size_t i = 0; i < bits_.size() && i < 64; ++i)
            if (bits_[i]) v |= std::uint64_t{1} << i;
        return v;
    }
    std::size_t ones() const { return ones_; }
    std::uint64_t flips() const { return flips_; }

private:
    void flip(std::size_t i) {
        bits_[i] = !bits_[i];
        if (bits_[i]) ++ones_;
        else --ones_;
        ++flips_;
    }
    std::vector<bool> bits_;
    std::size_t ones_ = 0;
    std::uint64_t flips_ = 0;
};
