# P39.05 — Tác giả tự kiểm

Đây là tự kiểm của chính tác giả (AI), **không** thay cho phản biện độc lập.

## Đã làm

- Ba tệp test đạt; test C++ đạt với ASan, UBSan.
- Bốn khối mã trong bài trùng nguyên văn với tệp trong `src/` và `bench/`.
- Đưa cả phiên đo thứ hai vào bài dù nó làm yếu một nhận định của bản nháp đầu.
- `metadata.yaml` hợp lệ.

## Điểm yếu còn lại

- Chứng minh Holm do chính tác giả kiểm.
- Một máy ảo; không biết nguyên nhân chênh lệch giữa hai phiên.
- Phiên 2 vốn là lần chạy thử script, không được lên kế hoạch trước.
- Không đăng ký giả thuyết trước khi đo.
- Giải thích chi phí gọi hàm trên mảng đã sắp chưa kiểm bằng profile.
- Chưa đọc mcgeoch2012, johnson2002 và toàn văn efron1979, holm1979.

## Lỗi phát hiện trong đặc tả nguồn (không chép vào bài)

- Không ghi nhận.
