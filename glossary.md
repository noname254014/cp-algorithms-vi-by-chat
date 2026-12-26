# Bảng thuật ngữ Anh–Việt — CP-Algorithms

Bảng thuật ngữ chuẩn dùng thống nhất cho toàn bộ bản dịch tiếng Việt của repo
cp-algorithms. Nguồn tham khảo chính: Hello Algo tiếng Việt, VNOI Wiki, cộng
đồng competitive programming Việt Nam (xem `research_sources.md`).

Quy ước: "Giữ EN" = giữ nguyên tiếng Anh (tên riêng, tên thuật toán phổ biến,
thư viện). "EN (VI)" = lần đầu xuất hiện ghi cả hai, sau đó dùng VI.

## 1. Thuật ngữ chung

| English | Tiếng Việt | Ghi chú |
|---|---|---|
| algorithm | thuật toán | |
| competitive programming | lập trình thi đấu | |
| data structure | cấu trúc dữ liệu | |
| time complexity | độ phức tạp thời gian | |
| space complexity | độ phức tạp bộ nhớ | |
| worst case / average case / expected | trường hợp xấu nhất / trung bình / kỳ vọng | |
| amortized | phân bổ (amortized) | "phân bổ" là cách dịch phổ biến; giữ EN trong ngoặc lần đầu |
| asymptotic | tiệm cận | |
| big-O notation | ký hiệu O lớn | giữ ký hiệu O, Ω, Θ nguyên bản |
| upper bound / lower bound | cận trên / cận dưới | |
| invariant | bất biến | |
| naive approach | cách tiếp cận ngây thơ | |
| brute force | vét cạn | |
| online / offline | trực tuyến / ngoại tuyến | trong ngữ cảnh thuật toán: online = xử lý từng phần tử khi đọc |
| precomputation | tiền tính | |
| lazy propagation | lan truyền lười (lazy) | segment tree |
| sentinel | giá trị sentinel / phần tử chốt | |
| overflow | tràn (số) | |
| tight bound | cận chặt | |
| randomized | ngẫu nhiên hóa | |
| deterministic | tất định | |
| heuristic | heuristic (phép thử) | giữ EN khi là tên kỹ thuật |

## 2. Cấu trúc dữ liệu & container

| English | Tiếng Việt | Ghi chú |
|---|---|---|
| array | mảng | |
| linked list | danh sách liên kết | |
| stack | ngăn xếp | |
| queue | hàng đợi | |
| deque | hàng đợi hai đầu (deque) | |
| priority queue | hàng đợi ưu tiên | |
| heap | đống (heap) | min-heap = đống min |
| hash table / hash map | bảng băm / map băm | |
| hash function | hàm băm | |
| hash collision | xung đột băm | |
| binary search tree | cây tìm kiếm nhị phân | |
| balanced tree | cây cân bằng | |
| AVL tree | cây AVL | giữ EN |
| treap | treap | giữ EN |
| splay tree | cây splay | |
| segment tree | cây phân đoạn | "segment tree" cũng phổ biến; dùng "cây phân đoạn (segment tree)" lần đầu |
| Fenwick tree / Binary Indexed Tree | cây Fenwick / cây chỉ số nhị phân | giữ EN "Fenwick" |
| sparse table | bảng thưa (sparse table) | |
| disjoint set union (DSU) | hợp tập rời rạc (DSU) | còn gọi "union-find" |
| union-find | union-find | giữ EN |
| trie | cây trie | giữ EN |
| suffix array | mảng hậu tố (suffix array) | |
| suffix automaton | automaton hậu tố | |
| suffix tree | cây hậu tố | |
| rope | rope | giữ EN |
| persistent data structure | cấu trúc dữ liệu bền vững | |
| self-balancing | tự cân bằng | |
| rotation (tree) | phép xoay (cây) | |
| inorder / preorder / postorder | duyệt trung / tiên / hậu tự | |
| level-order | duyệt theo tầng | BFS trên cây |

## 3. Đồ thị

| English | Tiếng Việt | Ghi chú |
|---|---|---|
| graph | đồ thị | |
| vertex / vertices | đỉnh | |
| edge | cạnh | |
| directed graph / undirected graph | đồ thị có hướng / vô hướng | |
| weighted graph | đồ thị có trọng số | |
| adjacency list / matrix | danh sách kề / ma trận kề | |
| BFS | duyệt BFS / BFS | lần đầu "duyệt theo chiều rộng (BFS)" |
| DFS | duyệt DFS / DFS | lần đầu "duyệt theo chiều sâu (DFS)" |
| connected component | thành phần liên thông | |
| strongly connected component | thành phần liên thông mạnh | |
| condensation graph | đồ thị ngưng tụ | |
| bridge (edge) | cạnh cầu | |
| articulation point | điểm cắt | |
| cycle | chu trình (đồ thị có hướng) / vòng (vô hướng) | phân biệt: directed cycle = chu trình |
| acyclic | không có chu trình | DAG = đồ thị có hướng không chu trình |
| topological sort | sắp xếp topo / topo sort | |
| shortest path | đường đi ngắn nhất | |
| single-source shortest path | đường đi ngắn nhất từ một đỉnh nguồn | |
| all-pairs shortest path | đường đi ngắn nhất giữa mọi cặp đỉnh | |
| negative cycle | chu trình âm | |
| spanning tree | cây khung | |
| minimum spanning tree (MST) | cây khung nhỏ nhất (MST) | |
| minimum cut | cắt nhỏ nhất | |
| maximum flow | luồng cực đại | |
| residual network | mạng dư | |
| augmenting path | đường tăng luồng | |
| min-cost flow | luồng chi phí nhỏ nhất | |
| bipartite graph | đồ thị hai phía | |
| matching | phép ghép cặp | perfect matching = ghép cặp hoàn hảo |
| Eulerian path/circuit | đường đi / mạch Euler | |
| lowest common ancestor (LCA) | tổ tiên chung gần nhất (LCA) | |
| heavy-light decomposition | phân rã heavy-light | giữ EN |
| centroid decomposition | phân rã centroid | |
| Euler tour | duyệt Euler | |

## 4. Quy hoạch động & tham lam

| English | Tiếng Việt | Ghi chú |
|---|---|---|
| dynamic programming (DP) | quy hoạch động (DP) | |
| greedy | tham lam | |
| optimal substructure | cấu trúc con tối ưu | |
| overlapping subproblems | bài toán con chồng lấp | |
| state | trạng thái | |
| transition | bước chuyển (trạng thái) | |
| knapsack | bài toán ba lô | 0-1 knapsack = ba lô 0-1 |
| longest increasing subsequence | dãy con tăng dài nhất | |
| longest common subsequence | dãy con chung dài nhất | |
| edit distance | khoảng cách chỉnh sửa | |
| bitmask DP | DP bitmask | |
| divide and conquer DP | DP chia để trị | |
| profile DP / broken profile | DP hình dạng vỡ (profile) | giữ EN "profile" |
| convex hull trick | mẹo bao lồi | |

## 5. Lý thuyết số & đại số

| English | Tiếng Việt | Ghi chú |
|---|---|---|
| number theory | lý thuyết số | |
| prime number | số nguyên tố | |
| sieve | sàng (số nguyên tố) | sieve of Eratosthenes = sàng Eratosthenes |
| primality test | phép kiểm tra nguyên tố | |
| factorization | phân tích thừa số | |
| greatest common divisor (GCD) | ước chung lớn nhất (UCLN) | gcd(a,b) giữ ký hiệu |
| least common multiple (LCM) | bội chung nhỏ nhất (BCNN) | |
| Euclidean algorithm | thuật toán Euclid | |
| extended Euclidean | Euclid mở rộng | |
| modular arithmetic | số học modulo / đồng dư | "modular inverse" = nghịch đảo modulo |
| modular inverse | nghịch đảo modulo | |
| congruence | đồng dư | |
| Chinese remainder theorem | định lý số dư Trung Quốc | |
| Euler's totient | hàm phi Euler / hàm totient | |
| divisor / multiple | ước số / bội số | |
| factorial | giai thừa | |
| Fibonacci | Fibonacci | giữ EN |
| Diophantine equation | phương trình Diophantine | |
| primitive root | căn nguyên thủy | |
| discrete logarithm | logarit rời rạc | |
| discrete exponentiation | lũy thừa rời rạc | |
| Montgomery multiplication | phép nhân Montgomery | |
| number system | hệ cơ số | balanced ternary = hệ ba cân bằng |
| Gray code | mã Gray | |
| bit manipulation | thao tác bit | |
| bitmask | bitmask / mặt nạ bit | |
| submask | submask / mặt nạ con | giữ EN "submask" |
| big integer | số nguyên lớn | arbitrary-precision = độ chính xác tùy ý |
| fast Fourier transform (FFT) | biến đổi Fourier nhanh (FFT) | |
| polynomial | đa thức | |
| generating function | hàm sinh | |
| continued fraction | phân số liên tục | |
| Legendre's formula | công thức Legendre | |

## 6. Xử lý chuỗi

| English | Tiếng Việt | Ghi chú |
|---|---|---|
| string | chuỗi | |
| substring | chuỗi con | |
| string matching | khớp chuỗi / tìm chuỗi con | |
| pattern | mẫu (chuỗi) | text = văn bản |
| prefix function | hàm tiền tố | KMP |
| Z-function | hàm Z | |
| suffix | hậu tố | prefix = tiền tố |
| palindrome | chuỗi đối xứng | |
| hashing (string) | băm chuỗi | polynomial rolling hash = băm cuộn đa thức |
| Rabin-Karp | Rabin-Karp | giữ EN |
| Aho-Corasick | Aho-Corasick | giữ EN |
| suffix array / automaton / tree | mảng hậu tố / automaton hậu tố / cây hậu tố | xem mục 2 |
| Manacher's algorithm | thuật toán Manacher | |
| Lyndon factorization | phân tích Lyndon | |

## 7. Tổ hợp & xác suất

| English | Tiếng Việt | Ghi chú |
|---|---|---|
| combinatorics | tổ hợp học | |
| permutation | hoán vị | |
| combination | tổ hợp | |
| binomial coefficient | hệ số nhị thức | `\binom{n}{k}` giữ nguyên |
| Catalan number | số Catalan | |
| inclusion-exclusion | nguyên lý bù trừ | |
| Burnside's lemma / Pólya | bổ đề Burnside / định lý Pólya | |
| stars and bars | sao và vạch | |
| derangement | hoán vị không điểm cố định | |
| pigeonhole principle | nguyên lý Dirichlet (nguyên lý chuồng bồ câu) | |
| expected value | giá trị kỳ vọng | |
| probability | xác suất | |

## 8. Hình học

| English | Tiếng Việt | Ghi chú |
|---|---|---|
| geometry | hình học | |
| point | điểm | |
| line | đường thẳng | segment = đoạn thẳng |
| ray | tia | |
| polygon | đa giác | |
| convex polygon | đa giác lồi | |
| convex hull | bao lồi | |
| triangulation | tam giác hóa | Delaunay = Delaunay |
| Voronoi diagram | sơ đồ Voronoi | |
| sweep line | đường quét | |
| orientation (of points) | định hướng | cross product = tích có hướng |
| area | diện tích | |
| lattice | lưới điểm nguyên | lattice point = điểm nguyên |
| Minkowski sum | tổng Minkowski | |
| half-plane | nửa mặt phẳng | |
| enclosing circle | đường tròn bao | minimum enclosing circle = đường tròn bao nhỏ nhất |
| Manhattan distance | khoảng cách Manhattan | |
| Pick's theorem | định lý Pick | |

## 9. Đại số tuyến tính & phương pháp số

| English | Tiếng Việt | Ghi chú |
|---|---|---|
| matrix | ma trận | |
| vector | vectơ | |
| determinant | định thức | |
| rank | hạng | |
| system of linear equations | hệ phương trình tuyến tính | |
| Gaussian elimination | khử Gauss | |
| determinant lemma / matrix determinant lemma | bổ đề định thức | |
| binary search | tìm kiếm nhị phân | |
| ternary search | tìm kiếm tam phân | |
| Newton's method | phương pháp Newton | |
| simulated annealing | mô phỏng luyện kim (simulated annealing) | giữ EN |
| numerical integration | tích phân số | Simpson's formula = công thức Simpson |

## 10. Lý thuyết trò chơi & khác

| English | Tiếng Việt | Ghi chú |
|---|---|---|
| game theory | lý thuyết trò chơi | |
| impartial game | trò chơi công bằng | |
| Sprague-Grundy theorem | định lý Sprague-Grundy | |
| nim | Nim | giữ EN |
| Grundy number | số Grundy | |
| mex (minimum excludant) | mex (phần tử nhỏ nhất không thuộc tập) | giữ EN "mex" |
| RMQ (range minimum query) | truy vấn min trên đoạn (RMQ) | |
| k-th order statistic | phần tử thứ k | |
| Josephus problem | bài toán Josephus | |
| tortoise and hare | rùa và thỏ (Floyd) | |
| scheduling | lập lịch | |
| deadline | hạn chót | |
| Stern-Brocot / Farey | cây Stern-Brocot / dãy Farey | giữ EN |
