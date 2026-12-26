# Báo cáo chất lượng bản dịch

## Phạm vi và số liệu

Đối chiếu dấu nguồn và tiêu đề bài trong `translated_vi.md` với các tệp trong
`src/` cho thấy 44 bài đã có bản dịch: 30/30 bài đại số, 10/10 bài cấu trúc dữ
liệu và 4/7 bài quy hoạch động. Tổng số bài trong các nhóm là 164; 120 bài còn
lại chưa được dịch. Một số bài đại số trong tệp tổng hợp không có dấu nguồn riêng,
nên việc đếm chỉ theo dấu nguồn sẽ thiếu 13 bài. Các trang tiếng Anh được đưa vào
`src_vi/` để bảo đảm điều hướng và bản dựng đầy đủ, nhưng không được tính là bản dịch.

Các con số này thay thế những ghi chú cũ trong kho từng nhầm lẫn giữa số bài của
toàn nhóm và số bài đã dịch, đồng thời đếm thiếu các bài không có dấu nguồn riêng.

## Kiểm tra đã thực hiện

- Đối chiếu các dấu nguồn, tiêu đề bài không có dấu nguồn riêng và đường dẫn với
  tệp nguồn tương ứng.
- Tạo bộ đồng bộ `src_vi/` từ `src/` và chép đè nội dung các bài đã dịch bằng bản
  dịch tương ứng; các trang tiếng Việt hiện có được giữ lại.
- Chuyển các liên kết nội bộ dạng `../../src/...` trong bản tổng hợp thành liên
  kết tương đối phù hợp với cấu trúc trang sau khi tách.
- Thiết lập hai cấu hình build dùng chung giao diện, CSS và JavaScript, cùng nút
  chuyển ngôn ngữ giữ nguyên đường dẫn trang.
- Build nghiêm ngặt của cả tiếng Anh lẫn tiếng Việt thành công, không còn cảnh báo.
- Sửa hai liên kết neo bị hỏng trong bản dịch: đến mục “Cài đặt” của Euclid và
  mục “Chia thử” của kiểm tra tính nguyên tố.

## Giới hạn

- Bản dịch chưa bao phủ 120/164 bài thuật toán.
- Các trang chưa dịch hiển thị tiếng Anh; trang tiếng Việt có thông báo điều này.
- Báo cáo này không khẳng định mọi công thức và đoạn mã đã được rà soát lại độc
  lập trong lượt tích hợp website.
- Tham khảo chi tiết về nguồn, thuật ngữ và các điểm chưa chắc chắn trong
  `research_sources.md`, `glossary.md` và `translation_notes.md`.
