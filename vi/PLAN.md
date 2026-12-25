# Kế hoạch

## Phạm vi

- 171 file, khoảng 190.000 từ văn xuôi (không tính code và công thức).
- Dịch tại chỗ: `src/` chứa tiếng Việt. Bản tiếng Anh được đọc từ git tại commit ghi trong `vi/BASE`.
- Không dịch: code, công thức, URL, tên bài tập, workflow.

## Các giai đoạn

| Giai đoạn | Gói | Nội dung |
|---|---|---|
| 0. Khung | P00 | Trang chủ, mục lục |
| 1. Nền tảng | P01 - P12 | Đại số, cấu trúc dữ liệu, quy hoạch động |
| 2. Chuyên đề | P13 - P21 | Xâu, đại số tuyến tính, tổ hợp, phương pháp số |
| 3. Hình học và đồ thị | P22 - P37 | Hình học, đồ thị, chủ đề khác |
| 4. Hoàn thiện | P38 và việc hạ tầng | Hướng dẫn đóng góp, giao diện, xuất bản |

Thứ tự mặc định là theo số gói. Cần phần nào trước thì nói thẳng, ví dụ "dịch P26".

## Nhịp làm việc

- Một phiên dịch một gói, khoảng 5.000 từ.
- Dồn đủ 6 gói chưa soát thì phiên kế tiếp soát 3 gói.
- Tổng cộng khoảng 50 phiên: 39 phiên dịch và 13 phiên soát.
- Muốn nhanh hơn: chạy nhiều AI song song, hoặc nói "tiếp 3 gói".

## Tiêu chí hoàn thành

- Mọi gói ở trạng thái `reviewed`.
- `zensical build --strict` và `test/check_rendered_snippets.py` qua.

## Việc hạ tầng còn treo

- `repo_url`, `edit_uri`, `site_url` trong `mkdocs.yml` đang trỏ về dự án gốc.
- Google Analytics và banner quyên góp là của dự án gốc, cần gỡ trước khi xuất bản.
- Chuỗi tiếng Anh trong `src/overrides/` và `src/javascript/`.
- Workflow trong `.github/workflows/` viết cho dự án gốc. Bật GitHub Actions trên fork thì các bước deploy sẽ báo lỗi vì thiếu secret.

## Quyết định đã chốt

- Dịch tại chỗ, không tạo thư mục song song, để liên kết, ảnh và mục lục giữ nguyên.
- Anchor tiếng Anh được giữ cho mọi tiêu đề trên trang web.
- Thuật ngữ theo [GLOSSARY.md](GLOSSARY.md).
