# P39.05 — Giao thức tìm tài liệu

- **Kiểu:** tổng quan có mục tiêu (targeted review), không phải tổng quan hệ thống.
- **Ngày tìm:** 2027-01-01. **Công cụ:** tìm kiếm web và đọc trang công khai. **Ngôn ngữ truy vấn:** tiếng Anh.
- **Chọn:** công trình gốc, trang xuất bản hoặc trang tác giả, tài liệu chính thức cho từng khái niệm của bài.
- **Loại:** liên kết tìm kiếm Google Scholar. Wikipedia, blog và slide chỉ dùng để định hướng, đối chiếu chéo hoặc ghi công.

## Truy vấn

- Efron 1979 Bootstrap methods: another look at the jackknife Annals of Statistics 7(1)
- Holm 1979 A simple sequentially rejective multiple test procedure Scand J Statist 6(2) 65-70
- C++ standard mt19937 10000th invocation 4123659995; uniform_int_distribution and shuffle algorithm implementation-defined
- Đọc trực tiếp: trang ACM badging, hướng dẫn Google Benchmark và tài liệu random của Python (Context7), tóm tắt mytkowicz2009, PDF hoefler2015.
- Tra thư mục McGeoch 2012 và Johnson 2002 (không lưu nguyên văn truy vấn).

## Sàng lọc

Giữ 10 nguồn trong `references.bib`. Không đếm và không ghi từng kết quả bị loại nên không có sơ đồ sàng lọc đầy đủ.

## Giới hạn bao phủ

- Một lượt tìm, chỉ tiếng Anh.
- Không khảo sát có hệ thống phương pháp thống kê cho đo hiệu năng.
- Kết quả sau 2027-01-01 không được tính.

## Đánh giá chất lượng nguồn

Mức xác minh từng nguồn ghi trong `literature_matrix.csv`: `metadata_verified` (tên, tác giả, nơi đăng, đôi khi cả tóm tắt)
hoặc `content_verified` (đã đối chiếu đúng phát biểu được dùng). Không nguồn nào được đọc toàn văn từ đầu đến cuối.
