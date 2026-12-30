# P39.01 — Kế hoạch bài

## Phạm vi

Giới thiệu và so sánh các mô hình tính toán hay gặp; nêu rõ cái gì bị tính phí và khi nào một cận chuyển được sang mô hình khác.

## Ngoài phạm vi

- Mô hình lượng tử, luồng, trực tuyến, phân tán, giao tiếp.
- Chứng minh lại các cận dưới khó (cell-probe, pointer machine).

## Câu hỏi

- RQ1: Mỗi mô hình cho phép thao tác gì, tính phí gì?
- RQ2: Khi nào cận dưới chuyển giữa các mô hình?
- RQ3: Chọn mô hình nào cho bài toán cụ thể?

## Dàn ý

- Động cơ: hai phát biểu đúng về sắp xếp.
- Định nghĩa mô hình.
- RAM, word-RAM (ví dụ bitset).
- So sánh, pointer, cell-probe, I/O, work–span.
- Bảng so sánh, lỗi thường gặp, giới hạn.

## Kế hoạch kiểm chứng

- Định lý 1-4: tự kiểm từng bước chứng minh; chờ phản biện.
- Mã tổng tập con: viết test trước (đã thấy test thất bại với bản rỗng), so với vét cạn, chạy với ASan và UBSan.
- Claim trích dẫn: đối chiếu với nguồn, ghi mức xác minh.
