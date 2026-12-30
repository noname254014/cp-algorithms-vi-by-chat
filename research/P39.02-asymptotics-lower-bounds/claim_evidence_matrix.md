# P39.02 — Ma trận claim và bằng chứng

`supported` nghĩa là có bằng chứng đi kèm, **không** nghĩa là đã được kiểm chứng độc lập.

| Claim | Loại | Phát biểu | Bằng chứng | Trạng thái |
|---|---|---|---|---|
| C1 | theoretical | Công thức T(n)=aT(n/b)+n^c với n=b^k có ba trường hợp theo r=a/b^c. | article.md §3, Định lý 1 | supported |
| C2 | theoretical | Trộn hai dãy đã sắp n phần tử cần ít nhất 2n-1 phép so sánh trong trường hợp xấu nhất. | article.md §5.1 | supported |
| C3 | theoretical | Tìm đồng thời min và max cần đúng ceil(3n/2)-2 phép so sánh (n>=2). | article.md §5.2<br>pohl1972 | supported |
| C4 | engineering | Lớp Adversary luôn trả lời nhất quán và ép các chiến lược đã thử dùng ít nhất ceil(3n/2)-2 phép. | src/minmax_adversary.hpp<br>tests/test_minmax_adversary.cpp | supported |
| C5 | theoretical | Sắp xếp và bao lồi có thứ tự cần Omega(n log n) trong cây tính toán đại số. | article.md §6, Định lý 5<br>benor1983 | supported |
| C6 | theoretical | Thuật toán tất định một lượt nhận dạng chuỗi xx độ dài 2n cần ít nhất n bit nhớ. | article.md §7, Định lý 6 | supported |
| C7 | interpretive | Cận dưới cho nhiều bài hiện mới ở dạng có điều kiện dựa trên 3SUM, SETH, APSP. | vassilevska2018 (tóm tắt) | supported |
| C8 | theoretical | Băm đa thức tại điểm ngẫu nhiên modulo p nhận dạng xx với xác suất sai không quá (n-1)/p và O(log n) bit khi p đa thức theo n. | article.md §7 | supported |
