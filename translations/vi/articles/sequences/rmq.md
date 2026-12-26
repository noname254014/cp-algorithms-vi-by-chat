---
tags:
  - Translated
e_maxx_link: rmq
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/sequences/rmq.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Truy vấn cực tiểu trên đoạn (Range Minimum Query)

Cho một mảng $A[1..N]$.
Bạn phải trả lời các truy vấn có dạng $(L, R)$, yêu cầu tìm phần tử nhỏ nhất trong mảng $A$ trên đoạn từ vị trí $L$ đến $R$ (tính cả hai đầu).

RMQ có thể xuất hiện trực tiếp trong bài toán hoặc được áp dụng trong một số tác vụ khác, ví dụ bài toán [tổ tiên chung gần nhất](../graph/lca.md).

## Các cách giải

Có rất nhiều cách tiếp cận và cấu trúc dữ liệu khác nhau mà bạn có thể dùng để giải bài toán RMQ.

Các phương pháp được trình bày trên trang này được liệt kê dưới đây.

Trước tiên là các cách tiếp cận cho phép thay đổi phần tử của mảng giữa các lần trả lời truy vấn.

- [Phân rã căn bậc hai](../data_structures/sqrt_decomposition.md) — trả lời mỗi truy vấn trong $O(\sqrt{N})$, tiền xử lý trong $O(N)$.
  Ưu điểm: cấu trúc dữ liệu rất đơn giản. Nhược điểm: độ phức tạp kém hơn.
- [Cây đoạn (segment tree)](../data_structures/segment_tree.md) — trả lời mỗi truy vấn trong $O(\log N)$, tiền xử lý trong $O(N)$.
  Ưu điểm: độ phức tạp thời gian tốt. Nhược điểm: lượng mã lớn hơn so với các cấu trúc dữ liệu khác.
- [Cây Fenwick](../data_structures/fenwick.md) — trả lời mỗi truy vấn trong $O(\log N)$, tiền xử lý trong $O(N \log N)$.
  Ưu điểm: mã ngắn nhất, độ phức tạp thời gian tốt. Nhược điểm: cây Fenwick chuẩn cho RMQ chỉ hỗ trợ truy vấn tiền tố ($L = 1$).

Và đây là các cách tiếp cận chỉ hoạt động trên mảng tĩnh, tức là không thể thay đổi giá trị trong mảng mà không tính lại toàn bộ cấu trúc dữ liệu.

- [Bảng thưa (Sparse Table)](../data_structures/sparse-table.md) — trả lời mỗi truy vấn trong $O(1)$, tiền xử lý trong $O(N \log N)$.
  Ưu điểm: cấu trúc dữ liệu đơn giản, độ phức tạp thời gian xuất sắc.
- [Cây căn bậc hai (Sqrt Tree)](../data_structures/sqrt-tree.md) — trả lời truy vấn trong $O(1)$, tiền xử lý trong $O(N \log \log N)$. Ưu điểm: nhanh. Nhược điểm: phức tạp khi cài đặt.
- [Disjoint Set Union / Mẹo của Arpa](../data_structures/disjoint_set_union.md#arpa) — trả lời truy vấn trong $O(1)$, tiền xử lý trong $O(n)$. Ưu điểm: ngắn, nhanh. Nhược điểm: chỉ hoạt động nếu mọi truy vấn được biết trước, tức là chỉ hỗ trợ xử lý ngoại tuyến (offline) các truy vấn.
- [Cây Cartesian](../graph/rmq_linear.md) và [thuật toán Farach-Colton và Bender](../graph/lca_farachcoltonbender.md) — trả lời truy vấn trong $O(1)$, tiền xử lý trong $O(n)$. Ưu điểm: độ phức tạp tối ưu. Nhược điểm: lượng mã lớn.

Lưu ý: Tiền xử lý là bước xử lý sơ bộ mảng đã cho bằng cách xây dựng cấu trúc dữ liệu tương ứng cho nó.

## Bài tập
- [SPOJ: Range Minimum Query](http://www.spoj.com/problems/RMQSQ/)
- [CODECHEF: Chef And Array](https://www.codechef.com/problems/FRMQ)
- [Codeforces: Array Partition](https://codeforces.com/contest/1454/problem/F)
