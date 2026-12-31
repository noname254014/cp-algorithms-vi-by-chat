# P39.03 — Ma trận claim và bằng chứng

`supported` nghĩa là có bằng chứng đi kèm, **không** nghĩa là đã được kiểm chứng độc lập.

| Claim | Loại | Phát biểu | Bằng chứng | Trạng thái |
|---|---|---|---|---|
| C1 | theoretical | Gấp đôi khi đầy: m lần đẩy tốn đúng m + C - 1 < 3m đơn vị, C là dung lượng cuối. | article.md §3<br>tests/test_amortized.cpp | supported |
| C2 | theoretical | Gấp đôi khi đầy và co khi còn 1/4: với thế năng |2s - C| mỗi phép đẩy, lấy có chi phí khấu hao <= 3; m thao tác tốn <= 3m+1. | article.md §6, Định lý 2<br>src/amortized.hpp<br>tests/test_amortized.cpp | supported |
| C3 | theoretical | Bộ đếm nhị phân: m phép tăng từ 0 lật đúng 2m - b(m) bit; nếu có phép giảm thì có dãy mà mỗi phép lật k+1 bit. | article.md §5<br>tests/test_amortized.cpp | supported |
| C4 | theoretical | Move-to-root trên đường thẳng tạo bởi chèn 1..n: truy cập 1..n tốn đúng n(n-1)/2 + n - 1 phép quay. | article.md §7.1, Định lý 3<br>tests/test_splay_tree.cpp | supported |
| C5 | theoretical | Bổ đề truy cập: splay x trong cây gốc t có chi phí khấu hao <= 3(r(t) - r(x)) + 1. | article.md §7.3<br>sleator1985<br>tests/test_splay_tree.cpp | supported |
| C6 | theoretical | m truy cập trên cây splay n khóa tốn <= m(3 lg n + 1) + n lg n phép quay (mỗi truy cập tính ít nhất 1). | article.md §7.4 | supported |
| C7 | theoretical | Cây splay thỏa các cận tối ưu tĩnh, ngón tay tĩnh, tập làm việc và truy cập tuần tự. | sleator1985<br>tarjan1985seq (không chứng minh lại) | supported |
| C8 | interpretive | Giả thuyết tối ưu động chưa được chứng minh; Tango tree là O(log log n)-cạnh tranh. | sleator1985<br>demaine2007 | supported |
| C9 | theoretical | Splay tree O(log log n * log^2 log log n)-cạnh tranh (tuyên bố của bản thảo). | chmel2026: chỉ đọc tóm tắt | unverified |
| C10 | theoretical | DSU tốn Theta(m alpha(m,n)) trong trường hợp xấu nhất; heap Fibonacci: chèn, giảm khóa O(1), xóa min O(log n) khấu hao. | tarjan1975<br>fredman1987 | supported |
| C11 | interpretive | Cận khấu hao kiểu thế năng không tự động giữ khi cấu trúc được dùng bền. | article.md §10<br>okasaki1998 | supported |
