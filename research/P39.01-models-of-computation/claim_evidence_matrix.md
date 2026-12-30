# P39.01 — Ma trận claim và bằng chứng

`supported` nghĩa là có bằng chứng đi kèm, **không** nghĩa là đã được kiểm chứng độc lập.

| Claim | Loại | Phát biểu | Bằng chứng | Trạng thái |
|---|---|---|---|---|
| C1 | theoretical | Tìm khóa trong mảng đã sắp n khóa phân biệt bằng so sánh ba kết quả cần ít nhất ceil(lg(n+1)) phép so sánh. | article.md §6.1 (chứng minh) | supported |
| C2 | theoretical | Sắp n khóa phân biệt bằng so sánh cần ít nhất ceil(lg n!) phép so sánh. | article.md §6.2 | supported |
| C3 | theoretical | Cận dưới số ô truy cập trong cell-probe là cận dưới thời gian trên word-RAM cùng w. | article.md §8, Định lý 3 | supported |
| C4 | theoretical | Lịch tham lam có T_p <= (T_1 - T_inf)/p + T_inf. | article.md §10, Định lý 4<br>brent1974 | supported |
| C5 | engineering | reachable_sums trả đúng tập tổng con bị chặn bởi MaxSum với phần tử không âm. | article.md §5.1 (bất biến)<br>tests/test_subset_sum.cpp (3000 ca ngẫu nhiên, n<=12, so với vét cạn) | supported |
| C6 | theoretical | Word-RAM sắp n số nguyên w bit trong O(n log log n); thời gian kỳ vọng tuyến tính khi w >= (lg n)^(2+eps). | andersson1998 (tóm tắt) | supported |
| C7 | theoretical | Tổng tiền tố động với b = Omega(lg n), delta = Theta(b): max(t_u, t_q) = Omega(lg n) trong cell-probe. | patrascu2006, Định lý 2.1 | supported |
| C8 | theoretical | Một dãy m find xen kẽ unite cần Omega(m alpha(m,n)) trong cell-probe. | fredman1989 (qua trích dẫn lại) | supported |
| C9 | theoretical | Sắp xếp ngoài cần Theta((n/B) log_{M/B}(n/B)) lần chuyển khối (một đĩa). | aggarwal1988 (tóm tắt) | unverified |
| C10 | theoretical | Một lớp thuật toán con trỏ duy trì tập rời nhau cần thời gian phi tuyến trong trường hợp xấu nhất. | tarjan1979 (tóm tắt) | supported |
| C11 | theoretical | Phần tử phân biệt cần Omega(n log n) trong cây tính toán đại số. | benor1983 (tóm tắt) | supported |
| C12 | definitional | Cook-Reckhow tính giá lệnh RAM qua hàm l(n); hai lựa chọn tự nhiên là hằng số và logarit. | cook1973 | supported |
