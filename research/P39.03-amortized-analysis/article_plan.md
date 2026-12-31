# P39.03 — Kế hoạch bài

## Phạm vi

Định nghĩa chi phí khấu hao; ba phương pháp trên mảng động và bộ đếm; cây splay với chứng minh Bổ đề truy cập; tình trạng giả thuyết tối ưu động.

## Ngoài phạm vi

- Chứng minh cận alpha của DSU và cận của heap Fibonacci.
- Khấu hao cho cấu trúc bền (chỉ nêu ranh giới).
- Đo thời gian chạy.

## Câu hỏi

- RQ1: Chi phí khấu hao khác gì chi phí trung bình và kỳ vọng?
- RQ2: Ba phương pháp chứng minh liên hệ thế nào?
- RQ3: Vì sao splay đạt O(log n) khấu hao còn move-to-root thì không?

## Dàn ý

- Vấn đề, định nghĩa
- Gộp, kế toán, thế năng
- Thêm phép xóa
- Cây splay: move-to-root, ba bước, Bổ đề truy cập
- Tối ưu động
- Ứng dụng khác, giới hạn, lỗi thường gặp

## Kế hoạch kiểm chứng

- Viết test trước, thấy thất bại với bản rỗng, rồi cài mã; chạy ASan và UBSan.
- Bổ đề truy cập kiểm bằng cách tính lại thế năng sau mỗi truy cập.
- Claim trích dẫn: đối chiếu với nguồn, ghi mức xác minh.
