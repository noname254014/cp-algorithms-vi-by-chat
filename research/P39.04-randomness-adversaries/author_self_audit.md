# P39.04 — Tác giả tự kiểm

Đây là tự kiểm của chính tác giả (AI), **không** thay cho phản biện độc lập.

## Đã làm

- Test đạt với ASan, UBSan.
- Bốn khối mã trong bài trùng nguyên văn với `src/`.
- Kiểm lại ví dụ 2x2, trường hợp n = 3 và phép tổng của Định lý 2.
- `metadata.yaml` hợp lệ.

## Điểm yếu còn lại

- Chứng minh do chính tác giả kiểm.
- Bản RED chỉ dừng ở assert đầu tiên; độ nhạy của các kiểm còn lại được thử sau bằng bản cài đột biến.
- Chưa xem bản gốc của freivalds1977, motwani1995, yao1977, hoeffding1963, carter1979.
- Định lý 3 không có test cho phát biểu tổng quát.
- Định lý 5 chỉ kiểm gián tiếp: không đo được xác suất cỡ 10^-13.
- Số đếm phụ thuộc libstdc++.

## Lỗi phát hiện trong đặc tả nguồn (không chép vào bài)

- Đặc tả gán nguyên lý minimax của Yao cho 'The Power of Linear-Time Coin-Flipping, FOCS 1982' (link tìm kiếm). Nguồn đúng: Yao, FOCS 1977.
- URL https://www.cambridge.org/core/books/randomized-algorithms/ trong đặc tả trả về 404 khi kiểm.
