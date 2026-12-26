# Dịch cp-algorithms sang tiếng Việt: đọc file này trước

Mục tiêu là dịch toàn bộ [cp-algorithms](https://github.com/cp-algorithms/cp-algorithms) sang tiếng Việt và giữ nguyên nghĩa. Việc được chia thành các gói trong [packages/](packages/), mỗi phiên làm một gói. Tiến độ nằm ở [PROGRESS.md](PROGRESS.md).

## Phân vai (từ 2026-12-27)

- **Devin dịch:** đọc [DEVIN.md](DEVIN.md) và làm theo file đó.
- **Claude soát:** khi người dùng nói "tiếp", làm mục [Soát commit của Devin](#soat-commit-devin) dưới đây, không nhận gói dịch.

<a id="soat-commit-devin"></a>

## Soát commit của Devin

1. `git pull --rebase`, rồi `git log --stat $(cat vi/reviews/LAST_REVIEWED)..HEAD -- src` để thấy phần mới.
2. `python3 vi/tool.py check` trên các file đổi. Đọc mọi cảnh báo "dấu hiệu dịch máy".
3. Đối chiếu nghĩa với bản gốc. Ưu tiên câu có phủ định, điều kiện, cận, bất biến, và bài dài nhiều công thức.
4. Lỗi nhỏ: sửa trực tiếp. Lỗi lớn: ghi `vi/reviews/devin-YYYY-MM-DD.md` (mức độ, file, dòng, cách sửa) để Devin sửa.
5. Gói đã soát trọn: `python3 vi/tool.py review PXX --who TEN`. Ghi commit đã soát tới vào `vi/reviews/LAST_REVIEWED`, commit, push.

## Quy trình dịch (AI khác ngoài Devin)

### Khi người dùng nói "tiếp"

Không hỏi lại, làm đúng các bước dưới đây. `TEN` là tên của bạn (ví dụ `claude-sonnet-5-6`, `gemini-1`). Giữ một tên trong cả phiên.

1. Đồng bộ và cài công cụ:

    ```bash
    git pull --rebase
    pip install "zensical==0.1.0" beautifulsoup4
    ```

2. Đọc các tin nhắn còn `status: open` trong [messages/](messages/) và nhật ký mới nhất trong [log/](log/).
3. Hỏi công cụ việc tiếp theo:

    ```bash
    python3 vi/tool.py next --who TEN
    ```

4. Nhận gói, rồi commit và push ngay để AI khác biết:

    ```bash
    python3 vi/tool.py claim P02 --who TEN
    git add vi && git commit -m "vi: nhận P02" && git push
    ```

5. Đọc [RULES.md](RULES.md) và [GLOSSARY.md](GLOSSARY.md).
6. Làm **từng file** trong gói:
    1. `python3 vi/tool.py anchor src/…/bai.md`
    2. Dịch cả file.
    3. `python3 vi/tool.py done src/…/bai.md --who TEN`, sửa đến khi hết lỗi.
    4. Commit file đó cùng `vi/`, rồi push.
7. Build thử cả trang: `zensical build --strict` phải qua.
8. Ghi nhật ký: `python3 vi/tool.py handoff P02 --who TEN`, điền file vừa tạo, chạy `python3 vi/tool.py status`, commit và push.
9. Báo người dùng: đã dịch gì, % trước và sau, gói tiếp theo.

Phiên bị ngắt giữa chừng cũng không mất việc: file đã `done` được đánh dấu trong gói. Phiên sau, `next` sẽ bảo làm tiếp gói đó.

## Soát bài

Làm khi người dùng nói "soát", hoặc khi `next` in ra `SOÁT`.

1. Đọc bản gốc (`git show $(cat vi/BASE):src/…/bai.md`) song song với bản dịch.
2. Tìm chỗ sai nghĩa, sót ý, lệch thuật ngữ, câu khó hiểu. Sửa trực tiếp.
3. `python3 vi/tool.py review P02 --who TEN`
4. Ghi nhật ký, commit, push như bước 8.

Nên để AI khác với AI đã dịch soát bài.

## Các file

| File | Nội dung |
|---|---|
| [PLAN.md](PLAN.md) | Phạm vi, giai đoạn, việc còn treo |
| [RULES.md](RULES.md) | Quy tắc dịch và quy tắc git |
| [GLOSSARY.md](GLOSSARY.md) | Thuật ngữ Anh - Việt |
| [COORDINATION.md](COORDINATION.md) | Vai trò, chia việc, giao tiếp giữa các AI, đồng bộ bản gốc |
| [PROGRESS.md](PROGRESS.md) | Phần trăm đã dịch và đã soát (tự sinh) |
| [packages/](packages/) | Danh sách file của từng gói |
| [log/](log/) | Nhật ký bàn giao, mỗi phiên một file |
| [messages/](messages/) | Tin nhắn cần người hoặc AI khác xử lý |
| `BASE` | Commit bản tiếng Anh đang được dịch |
| `tool.py` | Chọn việc, gắn anchor, kiểm tra, tính % |
