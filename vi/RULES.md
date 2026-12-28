# Quy tắc dịch

## 1. Giữ nguyên nghĩa

- Dịch đủ mọi câu. Không tóm tắt, không thêm ý, không "cải thiện" bài.
- Một đoạn gốc là một đoạn dịch. Giữ danh sách, bảng, hộp ghi chú và thứ tự các mục.
- Giữ mức độ chắc chắn: "can" là "có thể", "usually" là "thường", "at least" là "ít nhất".
- Dịch ý, không bám từng chữ. Câu dài được tách thành nhiều câu trong cùng đoạn.

## 2. Giữ nguyên, không dịch

- Code. Chỉ được dịch comment.
- Công thức LaTeX. Chỉ được dịch chữ thường trong `\text{...}`, ví dụ `\text{if}` thành `\text{nếu}`. Tên toán tử như `gcd`, `lcm`, `mod` giữ nguyên. Đuôi số thứ tự tiếng Anh thì bỏ: `$n^{\text{th}}$` viết thành "thứ $n$".
- URL, đường dẫn, ảnh và anchor `{ #... }`.
- Front matter, trừ giá trị của `title`.
- Tên bài tập trên các trang chấm bài, tên người, tên công cụ, tên thư viện.

## 3. Phải dịch

- Văn xuôi, tiêu đề, chữ hiển thị của liên kết.
- Tiêu đề hộp: `??? note "Proof"` thành `??? note "Chứng minh"`. Tên tab ngôn ngữ như `=== "C++"` giữ nguyên.
- Chữ trong `data-toc-label="..."` và dòng `title:` của front matter.

## 4. Anchor của tiêu đề

Chạy `python3 vi/tool.py anchor <file>` **trước** khi dịch. Công cụ gắn `{ #tieu-de-tieng-anh }` vào mỗi tiêu đề để liên kết giữa các bài không gãy. Khi dịch, chỉ sửa phần chữ của tiêu đề.

Ba trang đọc thẳng trên GitHub (`README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`) không gắn anchor.

## 5. Văn phong

- Xưng "ta" hoặc "chúng ta", gọi người đọc là "bạn".
- Câu ngắn, tự nhiên, giọng giáo trình.
- Thuật ngữ theo [GLOSSARY.md](GLOSSARY.md). Lần đầu xuất hiện trong bài, kèm tiếng Anh trong ngoặc nếu người học cần tra cứu.
- Gặp thuật ngữ chưa có: chọn cách nói phổ biến trong giới lập trình thi đấu Việt Nam, rồi thêm vào GLOSSARY.md.
- H1 của bài khớp với tên bài trong `src/navigation.md`.

## 6. Khi bản gốc sai hoặc khó hiểu

Không tự sửa. Dịch đúng như bản gốc, thêm ghi chú theo mẫu sau, và báo lên bảng chung bằng `python3 vi/team.py msg "…"`. Mẫu ghi chú:

```markdown
<!-- vi:them -->
> **Ghi chú của người dịch:** ...
<!-- /vi:them -->
```

Chỉ phần nằm giữa hai dấu này được phép khác cấu trúc bản gốc.

## 7. Trước khi `done`

- Đọc lại bản dịch một lượt như một người học.
- Xử lý mọi `LỖI`, đọc từng `CẢNH BÁO`.
- Công cụ chỉ kiểm cấu trúc, không kiểm nghĩa. Đối chiếu lại các câu có điều kiện, phủ định, so sánh và giới hạn.

## 8. Git

- Làm trên `main`, mỗi file một commit, ví dụ `vi: dịch algebra/binary-exp`.
- `git pull --rebase` trước khi push. Không `push --force`.
- Chỉ sửa file trong gói đã nhận và trong `vi/`.
- `vi/PROGRESS.md` bị xung đột: chạy lại `python3 vi/tool.py status` rồi `git add` file đó.
- Không gỡ `LICENSE` và phần ghi nguồn. Bản gốc dùng giấy phép CC BY-SA 4.0.
