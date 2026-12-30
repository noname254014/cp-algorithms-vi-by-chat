#pragma once
#include <bitset>
#include <cassert>
#include <cstddef>
#include <vector>

// Trả về bitset B với B[s] = 1 khi và chỉ khi có một tập con của items có tổng s,
// với mọi 0 <= s <= MaxSum. Điều kiện trước: mọi phần tử không âm.
// Chi phí trong mô hình word-RAM (từ w bit): mỗi phần tử tốn O(MaxSum / w + 1)
// phép toán trên từ, tổng O(n * (MaxSum / w + 1)).
template <std::size_t MaxSum>
std::bitset<MaxSum + 1> reachable_sums(const std::vector<int>& items) {
    std::bitset<MaxSum + 1> can;
    can[0] = true;
    for (int a : items) {
        assert(a >= 0);
        if (static_cast<std::size_t>(a) <= MaxSum) can |= can << a;
    }
    return can;
}
