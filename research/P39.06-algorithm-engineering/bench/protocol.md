# Giao thức đo P39.06 (viết trước khi chạy phép đo chính thức)

Câu hỏi: trên cùng một máy ảo, các cách tìm cận dưới khác nhau bao nhiêu, ở kích thước nào, và mô hình đếm dòng cache giải thích được bao nhiêu phần?

## Thiết kế

- Đơn vị đo: thời gian trung bình mỗi truy vấn của một lượt 65 536 truy vấn đều trên [0, 2n].
- Dữ liệu: n phần tử 0, 2, 4, …; n = 2^10, 2^14, 2^18, 2^22, 2^27.
- Biến thể: std, branchless, prefetch, eytzinger, eytzinger_prefetch, std_again (cùng mã với std, đối chứng A/A).
- Chế độ: thông lượng (các truy vấn độc lập) và độ trễ (truy vấn sau phụ thuộc kết quả truy vấn trước).
- Mỗi lần đo: chạy nóng một bộ truy vấn riêng, đo một bộ khác, rồi đối chiếu tổng kết quả với std::lower_bound ngoài vùng đo.
- Khối ngẫu nhiên: 30 khối, thứ tự kích thước và thứ tự (biến thể, chế độ) xáo trong từng khối.
- Thống kê: trung vị theo khối; tỉ số thời gian std/biến thể trong cùng khối, trung vị và khoảng tin cậy bootstrap phân vị 95% (cùng hàm với P39.05).
- Lặp lại: toàn bộ thí nghiệm chạy hai phiên cách nhau.
- Thí nghiệm phụ 1 (pages): cùng dữ liệu trên trang 4 KiB và trang 2 MiB (MADV_COLLAPSE), n = 2^22 và 2^27, 20 khối.
- Thí nghiệm phụ 2 (chase): độ trễ một lần đọc phụ thuộc theo kích thước vùng nhớ, để biết các tầng nhớ của máy.
- Thí nghiệm phụ 3 (lines): số phép so sánh và số dòng cache 64 byte khác nhau mỗi truy vấn (đếm bằng mã, xác định, không phụ thuộc máy ngoài cỡ dòng).

## Dự đoán trước khi đo

- H1. n = 2^10 và 2^14: branchless nhanh hơn std ở cả hai chế độ (không có dự đoán nhánh sai, dữ liệu nằm trong cache).
- H2. n = 2^27, chế độ độ trễ: std nhanh hơn branchless (bộ xử lý phỏng đoán theo nhánh và nạp sớm; bản không rẽ nhánh phải đợi từng lần đọc). Hiện tượng này được Khuong và Morin ghi nhận.
- H3. n = 2^27: số dòng cache khác nhau mỗi truy vấn gần bằng nhau giữa std, branchless và eytzinger, nên mô hình đếm dòng không giải thích được chênh lệch thời gian.
- H4. n = 2^27, chế độ độ trễ: eytzinger_prefetch nhanh nhất.
- H5. Trang 2 MiB giảm thời gian ở n = 2^27 rõ hơn ở n = 2^22 (ít lỗi TLB hơn).

Dự đoán sai được báo cáo là sai, không đổi thiết kế cho khớp.
