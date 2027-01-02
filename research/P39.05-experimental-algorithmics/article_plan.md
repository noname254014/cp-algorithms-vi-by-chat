# P39.05 — Kế hoạch bài

## Phạm vi

Thiết kế khối ngẫu nhiên; trung vị và IQR; kiểm định dấu; bootstrap phân vị; Holm; bóc tách thành phần; ba mức tái lập theo ACM.

## Ngoài phạm vi

- Mô hình hồi quy hay ANOVA cho thiết kế nhiều nhân tố.
- Bộ đếm phần cứng, hồ sơ bộ nhớ đệm và năng lượng (xem P39.06).
- So sánh công cụ benchmark.

## Câu hỏi

- RQ1: Một chênh lệch đo được đến từ thay đổi trong mã hay từ nhiễu?
- RQ2: Mỗi thành phần của chương trình đóng góp bao nhiêu vào tốc độ?
- RQ3: Người khác lặp lại được gì từ thí nghiệm?

## Dàn ý

- Vấn đề và định nghĩa
- Đối tượng: merge sort lai
- Ba chỗ hỏng của cách đo tự nhiên
- Thiết kế, tóm tắt, đối chiếu theo cặp, Holm
- Kết quả bóc tách và lặp lại
- Tái lập, giới hạn, kiểm chứng

## Kế hoạch kiểm chứng

- Viết test trước cho sắp xếp, thống kê và phân tích, thấy thất bại với bản rỗng, rồi cài mã; test C++ chạy với ASan và UBSan.
- Bảng và số trong ví dụ được sinh từ số liệu thô; test so nguyên văn với bài.
- Chạy lại toàn bộ thí nghiệm bằng bench/run.sh; số phép so sánh trùng hoàn toàn, thời gian lệch như mục 10 mô tả.
- Claim trích dẫn: đối chiếu với nguồn, ghi mức xác minh.
