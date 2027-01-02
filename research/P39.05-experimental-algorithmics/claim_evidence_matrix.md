# P39.05 — Ma trận claim và bằng chứng

`supported` nghĩa là có bằng chứng đi kèm, **không** nghĩa là đã được kiểm chứng độc lập.

| Claim | Loại | Phát biểu | Bằng chứng | Trạng thái |
|---|---|---|---|---|
| C1 | theoretical | Nếu trong mỗi khối Pr[r>1] = Pr[r<1] và các khối độc lập thì, với N khối không hòa đã biết, u ~ Bin(N,1/2); p hai phía thỏa Pr[p <= t] <= t. | article.md §7.2<br>tests/test_stats.py | supported |
| C2 | theoretical | Thủ tục Holm giữ xác suất bác bỏ nhầm ít nhất một giả thuyết đúng không quá alpha, không cần độc lập. | article.md §8<br>holm1979 | supported |
| C3 | empirical | Đối chứng A/A, phiên 1: p thô của cả sáu đối chiếu lớn hơn 0,05, nhưng độ lệch theo khối có trung vị 1,1-6,8% và lớn nhất 30,6%. | article.md §4.1 | supported |
| C4 | empirical | Bỏ sắp chèn làm chậm trên cả ba loại đầu vào ở cả bốn lượt: tỉ số 1,116-1,123 (ngẫu nhiên), 1,233-1,260 (gần sắp), 2,70-3,27 (đã sắp). | article.md §9-10 | supported |
| C5 | empirical | Bỏ kiểm tra trước khi trộn: tỉ số 4,74-5,11 trên mảng đã sắp; không kết luận được trên mảng ngẫu nhiên; 3 trong 4 lượt thấy chậm hơn trên mảng gần sắp. | article.md §9-10 | supported |
| C6 | empirical | std::stable_sort của libstdc++ nhanh hơn 6-7% trên mảng ngẫu nhiên và chậm hơn 4,3-5,1 lần trên mảng đã sắp; trên mảng gần sắp hai trong bốn lượt chưa kết luận được. | article.md §9-10 | supported |
| C7 | empirical | Trên đầu vào khối 1: bỏ sắp chèn dùng ít hơn 8,8% phép so sánh trên mảng ngẫu nhiên; trên mảng đã sắp cả hai bản làm n-1 phép so sánh. | article.md §9 | supported |
| C8 | empirical | Giữa hai phiên cách nhau năm giờ, tỉ số trên mảng đã sắp đổi tới 16%, ra ngoài khoảng bootstrap 95% của phiên đầu. | article.md §10 | supported |
| C9 | empirical | Với g++ 13.3.0 -O2, vòng lặp có kết quả không dùng bị xóa khỏi vùng đo (khoảng 70 ns so với khoảng 32 ms). | article.md §4.3 | supported |
| C10 | interpretive | Mytkowicz và cộng sự báo cáo sai lệch đo lường do thiết lập thí nghiệm là đáng kể và phổ biến, và đề nghị ngẫu nhiên hóa thiết lập. | mytkowicz2009 (tóm tắt) | supported |
| C11 | definitional | ACM v1.1: lặp lại là cùng nhóm, cùng thiết lập; tái lập là nhóm khác, cùng thiết lập; kiểm chứng độc lập là nhóm khác, thiết lập khác. | acm-badging | supported |
| C12 | engineering | Mọi bảng số của bài tính lại được xác định từ số liệu thô; số phép so sánh xác định theo hạt giống (riêng std::stable_sort theo thư viện). | article.md §11<br>tests/test_analysis.py<br>pythonrandom<br>cppstd | supported |
