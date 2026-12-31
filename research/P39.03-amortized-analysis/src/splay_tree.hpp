#pragma once
#include <cstddef>
#include <cstdint>
#include <vector>

// Cây splay lưu một tập số nguyên. Chỉ số 0 nghĩa là "không có nút".
// ZigZig = false biến splay thành "move-to-root" (chỉ để so sánh).
template <bool ZigZig = true>
class SplayTree {
public:
    struct Node { int key = 0, left = 0, right = 0, parent = 0; };

    // Tìm khóa. Nút cuối cùng đi qua luôn được splay, kể cả khi không tìm thấy.
    bool contains(int key) {
        int v = root_, last = 0;
        while (v) {
            last = v;
            if (key == nodes_[v].key) break;
            v = key < nodes_[v].key ? nodes_[v].left : nodes_[v].right;
        }
        if (last) splay(last);
        return v != 0;
    }

    // Chèn bằng cách splay rồi tách cây tại gốc; khóa mới trở thành gốc.
    void insert(int key) {
        if (contains(key)) return;
        const int v = static_cast<int>(nodes_.size());
        nodes_.push_back({key, 0, 0, 0});
        const int r = root_;
        root_ = v;
        if (!r) return;
        const bool below = key < nodes_[r].key;  // khóa mới đứng ngay trước r
        const int moved = below ? nodes_[r].left : nodes_[r].right;
        (below ? nodes_[v].right : nodes_[v].left) = r;
        (below ? nodes_[v].left : nodes_[v].right) = moved;
        (below ? nodes_[r].left : nodes_[r].right) = 0;
        nodes_[r].parent = v;
        if (moved) nodes_[moved].parent = v;
    }

    int root() const { return root_; }
    const Node& node(int v) const { return nodes_[v]; }
    std::size_t node_count() const { return nodes_.size() - 1; }
    std::uint64_t rotations() const { return rotations_; }

private:
    // Đưa x lên trên cha của nó, giữ nguyên thứ tự giữa.
    void rotate(int x) {
        const int p = nodes_[x].parent, g = nodes_[p].parent;
        const bool left = nodes_[p].left == x;
        const int middle = left ? nodes_[x].right : nodes_[x].left;
        (left ? nodes_[p].left : nodes_[p].right) = middle;
        if (middle) nodes_[middle].parent = p;
        (left ? nodes_[x].right : nodes_[x].left) = p;
        nodes_[p].parent = x;
        nodes_[x].parent = g;
        if (g) (nodes_[g].left == p ? nodes_[g].left : nodes_[g].right) = x;
        ++rotations_;
    }

    void splay(int x) {
        while (nodes_[x].parent) {
            const int p = nodes_[x].parent, g = nodes_[p].parent;
            if (g) {
                const bool zig_zig = (nodes_[g].left == p) == (nodes_[p].left == x);
                rotate(ZigZig && zig_zig ? p : x);  // zig-zig: quay cha trước
            }
            rotate(x);
        }
        root_ = x;
    }

    std::vector<Node> nodes_ = std::vector<Node>(1);
    int root_ = 0;
    std::uint64_t rotations_ = 0;
};
