// Kiểm thử cây splay. Oracle về nội dung là std::set; oracle về chi phí là
// chính Bổ đề truy cập, với thế năng được tính lại từ cấu trúc cây.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <vector>

#include "../src/splay_tree.hpp"

// size[v] = số nút trong cây con gốc v; size[0] = 0.
template <class Tree>
std::vector<int> subtree_sizes(const Tree& t) {
    std::vector<int> order, size(t.node_count() + 1, 0);
    if (t.root()) order.push_back(t.root());
    for (std::size_t i = 0; i < order.size(); ++i) {
        const auto& n = t.node(order[i]);
        if (n.left) order.push_back(n.left);
        if (n.right) order.push_back(n.right);
    }
    for (auto it = order.rbegin(); it != order.rend(); ++it)
        size[*it] = 1 + size[t.node(*it).left] + size[t.node(*it).right];
    return size;
}

template <class Tree>
double potential(const Tree& t) {
    const std::vector<int> size = subtree_sizes(t);
    double phi = 0;
    for (std::size_t v = 1; v < size.size(); ++v) phi += std::log2(size[v]);
    return phi;
}

// Nút cuối cùng trên đường tìm khóa key, không làm thay đổi cây.
template <class Tree>
int last_on_path(const Tree& t, int key) {
    int v = t.root(), last = 0;
    while (v) {
        last = v;
        if (t.node(v).key == key) break;
        v = key < t.node(v).key ? t.node(v).left : t.node(v).right;
    }
    return last;
}

template <class Tree>
void check_structure(const Tree& t, const std::set<int>& oracle) {
    std::vector<int> keys, stack;
    int v = t.root();
    if (v) assert(t.node(v).parent == 0);
    while (v || !stack.empty()) {
        while (v) {
            stack.push_back(v);
            const int left = t.node(v).left;
            if (left) assert(t.node(left).parent == v);
            v = left;
        }
        v = stack.back();
        stack.pop_back();
        keys.push_back(t.node(v).key);
        const int right = t.node(v).right;
        if (right) assert(t.node(right).parent == v);
        v = right;
    }
    assert(keys == std::vector<int>(oracle.begin(), oracle.end()));
}

void check_against_set() {
    std::mt19937 rng(5);
    for (int trial = 0; trial < 100; ++trial) {
        SplayTree<> t;
        std::set<int> oracle;
        for (int step = 0; step < 300; ++step) {
            const int key = static_cast<int>(rng() % 50);
            if (rng() % 3 == 0) {
                t.insert(key);
                oracle.insert(key);
                assert(t.node(t.root()).key == key);
            } else {
                assert(t.contains(key) == (oracle.count(key) != 0));
            }
            check_structure(t, oracle);
        }
    }
}

// Mỗi lần truy cập: số phép quay (tối thiểu 1) + độ tăng thế năng <= 3(lg n - r(x)) + 1,
// với x là nút được splay. Mỗi lần chèn khóa mới được cộng thêm lg(n+1).
void check_access_lemma() {
    std::mt19937 rng(7);
    for (int n : {1, 2, 3, 5, 8, 13, 50, 200}) {
        std::vector<int> keys(n);
        for (int i = 0; i < n; ++i) keys[i] = 2 * i;  // khóa lẻ luôn vắng mặt
        std::shuffle(keys.begin(), keys.end(), rng);
        SplayTree<> t;
        int inserted = 0;
        for (int key : keys) {
            const double before = potential(t);
            const std::uint64_t rotations = t.rotations();
            t.insert(key);
            const double charged = static_cast<double>(std::max<std::uint64_t>(1, t.rotations() - rotations));
            if (inserted > 0) {
                const double bound = 3 * std::log2(inserted) + 1 + std::log2(inserted + 1);
                assert(charged + potential(t) - before <= bound + 1e-9);
            }
            ++inserted;
        }
        for (int step = 0; step < 1000; ++step) {
            // xen kẽ: khóa ngẫu nhiên (có cả khóa vắng) và truy cập tuần tự
            const int key = step % 500 < 250 ? static_cast<int>(rng() % (2 * n + 1)) - 1 : 2 * (step % n);
            const int x = last_on_path(t, key);
            const double rank_x = std::log2(subtree_sizes(t)[x]);
            const double before = potential(t);
            const std::uint64_t rotations = t.rotations();
            const bool found = t.contains(key);
            assert(found == (key >= 0 && key % 2 == 0 && key < 2 * n));
            assert(t.root() == x);
            const double charged = static_cast<double>(std::max<std::uint64_t>(1, t.rotations() - rotations));
            assert(charged + potential(t) - before <= 3 * (std::log2(n) - rank_x) + 1 + 1e-9);
        }
    }
}

// Chèn 1..n tăng dần tạo thành đường thẳng; trả về số phép quay khi truy cập 1..n.
template <class Tree>
std::uint64_t sequential_access_rotations(int n, std::uint64_t* first_access) {
    Tree t;
    for (int key = 1; key <= n; ++key) t.insert(key);
    const std::uint64_t start = t.rotations();
    for (int key = 1; key <= n; ++key) {
        assert(t.contains(key));
        if (key == 1 && first_access) *first_access = t.rotations() - start;
    }
    return t.rotations() - start;
}

void check_sequential_access() {
    for (int n = 1; n <= 60; ++n) {
        std::uint64_t first = 0;
        const std::uint64_t mtr = sequential_access_rotations<SplayTree<false>>(n, &first);
        assert(first == static_cast<std::uint64_t>(n - 1));
        assert(mtr == static_cast<std::uint64_t>(n) * (n - 1) / 2 + n - 1);
        sequential_access_rotations<SplayTree<>>(n, &first);
        assert(first == static_cast<std::uint64_t>(n - 1));  // một phép toán đơn lẻ vẫn tốn Theta(n)
    }
    std::cout << "n  splay  move-to-root\n";
    for (int n : {1000, 4000, 16000}) {
        const std::uint64_t splay = sequential_access_rotations<SplayTree<>>(n, nullptr);
        const std::uint64_t mtr = sequential_access_rotations<SplayTree<false>>(n, nullptr);
        std::cout << n << "  " << splay << "  " << mtr << "\n";
        assert(splay <= 5ULL * n);  // kiểm tra thực nghiệm, không phải cận đã chứng minh ở đây
        assert(mtr == static_cast<std::uint64_t>(n) * (n - 1) / 2 + n - 1);
    }
}

int main() {
    check_against_set();
    check_access_lemma();
    check_sequential_access();
    std::cout << "OK\n";
}
