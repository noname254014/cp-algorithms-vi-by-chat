# P39.04 — Ma trận claim và bằng chứng

`supported` nghĩa là có bằng chứng đi kèm, **không** nghĩa là đã được kiểm chứng độc lập.

| Claim | Loại | Phát biểu | Bằng chứng | Trạng thái |
|---|---|---|---|---|
| C1 | theoretical | Las Vegas với E[T] <= f(n) đổi thành Monte Carlo sai <= 1/k sau k f(n) bước; Monte Carlo sai <= eps kèm bộ kiểm chứng đổi thành Las Vegas có thời gian kỳ vọng <= (t+v)/(1-eps). | article.md §3 | supported |
| C2 | theoretical | Đa số của k vòng độc lập, mỗi vòng đúng >= 2/3, sai với xác suất <= exp(-k/18). | article.md §3<br>hoeffding1963 | supported |
| C3 | theoretical | Freivalds: nếu AB != C và r đều trên {0,1}^n thì Pr[A(Br)=Cr] <= 1/2, trong mọi vành. | article.md §4.3, Định lý 1<br>tests/test_randomized.cpp | supported |
| C4 | theoretical | Quicksort chốt ngẫu nhiên đều trên n phần tử khác nhau tốn kỳ vọng đúng 2(n+1)H_n - 4n phép so sánh. | article.md §5, Định lý 2<br>tests/test_randomized.cpp | supported |
| C5 | theoretical | Phân hoạch hai phần trong bài tốn n(n-1)/2 phép so sánh khi mọi phần tử bằng nhau, với mọi hạt giống. | article.md §5<br>tests/test_randomized.cpp | supported |
| C6 | theoretical | Với mọi c >= 1, quicksort ngẫu nhiên tốn <= a n ln n phép so sánh với xác suất >= 1 - n^(-c). | article.md §6, Định lý 3 | supported |
| C7 | empirical | n = 1000, 4000 hạt giống: số phép so sánh nằm trong [9485, 14196] (đã sắp) và [9570, 13775] (đã xáo). | đầu ra của test | supported |
| C8 | theoretical | Đối thủ McIlroy ép quicksort thành bậc hai; đo được > n^2/8 với n = 1000, 4000, 16000, và chạy lại cùng hạt giống trên mảng thu được cho đúng số phép so sánh. | mcilroy1999<br>tests/test_randomized.cpp | supported |
| C9 | theoretical | Trước đối thủ thích nghi ngoại tuyến, nếu có thuật toán trực tuyến ngẫu nhiên c-cạnh tranh thì có thuật toán tất định c-cạnh tranh. | bendavid1994, Định lý 2.1 | supported |
| C10 | theoretical | Modulo 2^64, T_10 và xâu đảo va chạm với mọi cơ số lẻ; T_9 không va chạm với B = 3; với B chẵn, ký tự từ vị trí 64 không ảnh hưởng. | article.md §8.1<br>tests/test_randomized.cpp | supported |
| C11 | theoretical | Modulo nguyên tố p với B đều trong [0,p), hai xâu khác nhau dài <= n, mã trong [1,p), va chạm với xác suất <= (n-1)/p. | article.md §8.2, Định lý 5 | supported |
| C12 | interpretive | Crosby và Wallach trình diễn tấn công từ chối dịch vụ qua va chạm băm trên Perl, Squid và Bro, và khuyến nghị băm phổ dụng. | crosby2003 (tóm tắt) | supported |
| C13 | theoretical | Chiều dễ của nguyên lý Yao; tìm một số 1 trong n ô cần kỳ vọng đúng (n+1)/2 lần đọc ở trường hợp xấu nhất. | article.md §9<br>yao1977 | supported |
| C14 | theoretical | Nếu E có bài toán cần mạch cỡ 2^Omega(n) thì P = BPP; bản thân P = BPP còn mở. | impagliazzo1997 (tóm tắt) | supported |
