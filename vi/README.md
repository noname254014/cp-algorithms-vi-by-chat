# Dịch cp-algorithms sang tiếng Việt: đọc file này trước

Mục tiêu là dịch toàn bộ [cp-algorithms](https://github.com/cp-algorithms/cp-algorithms) sang tiếng Việt và giữ nguyên nghĩa. Việc được chia thành các gói trong [packages/](packages/). Tiến độ nằm ở [PROGRESS.md](PROGRESS.md).

## Phân vai

- **Người dịch** (Devin, hoặc AI khác): đọc [DEVIN.md](DEVIN.md) và làm theo. Nhiều phiên chạy song song được. AI khác Devin tự đặt tên: `python3 vi/team.py start --name gemini-1`.
- **Claude soát:** khi người dùng nói "tiếp", làm mục [Soát](#soat-commit-devin) dưới đây, không nhận gói dịch.

## Nhánh

- `devin/vi` là nhánh làm việc chung. Mọi ghi vào nhánh này đi qua [team.py](team.py).
- `main` đi theo sau: người soát đẩy `devin/vi` lên `main` sau mỗi đợt soát.
- Các phiên nói chuyện qua một file: [BOARD.md](BOARD.md).

<a id="soat-commit-devin"></a>

## Soát

1. Cập nhật máy rồi vào làm:

    ```bash
    git fetch origin && git checkout devin/vi && git pull --ff-only
    pip install "zensical==0.1.0" beautifulsoup4
    python3 vi/team.py start --name claude
    ```

2. Đọc `python3 vi/team.py board`: câu hỏi `ASK`, `BLOCK`, thuật ngữ `TERM` mới. Trả lời bằng `msg "…" --loai ANSWER`.
3. Xem phần mới: `git log --stat $(cat vi/reviews/LAST_REVIEWED)..HEAD -- src`. Ghi lại mốc đang xem: `git rev-parse HEAD > /tmp/moc-soat` (nhánh còn chạy tiếp trong lúc soát).
4. Chạy `python3 vi/tool.py check` trên các file đổi, rồi đối chiếu nghĩa bằng `python3 vi/team.py side FILE`. Ưu tiên câu có phủ định, điều kiện, cận, bất biến.
5. Lỗi nhỏ: sửa rồi `python3 vi/team.py push -m "soát: …" FILE…`.
6. Lỗi lớn: ghi `vi/reviews/devin-YYYY-MM-DD.md` (mức độ, file, dòng, cách sửa), `push` file đó, rồi `msg "Sửa theo vi/reviews/devin-YYYY-MM-DD.md"`.
7. Gói đã soát trọn: `python3 vi/team.py review PXX`.
8. Chép thuật ngữ `TERM` đúng vào [GLOSSARY.md](GLOSSARY.md). Ghi mốc đã soát, rồi đẩy `main`:

    ```bash
    cp /tmp/moc-soat vi/reviews/LAST_REVIEWED
    python3 vi/team.py push -m "ghi mốc soát" vi/reviews/LAST_REVIEWED vi/GLOSSARY.md
    git push origin origin/devin/vi:main
    ```

9. Báo người dùng: đã soát gì, % đã dịch và đã soát (`python3 vi/team.py status`).

Sửa `team.py`, `side.py` hay `tool.py` thì chạy `python3 vi/test_team.py` trước khi push.

## Các file

| File | Nội dung |
|---|---|
| [DEVIN.md](DEVIN.md) | Quy trình và cách dịch cho người dịch |
| [BOARD.md](BOARD.md) | Bảng tin chung của các phiên |
| [PLAN.md](PLAN.md) | Phạm vi, giai đoạn, việc còn treo |
| [RULES.md](RULES.md) | Quy tắc dịch |
| [GLOSSARY.md](GLOSSARY.md) | Thuật ngữ Anh - Việt |
| [COORDINATION.md](COORDINATION.md) | Vai trò, chia việc, đồng bộ bản gốc |
| [PROGRESS.md](PROGRESS.md) | Phần trăm đã dịch và đã soát (tự sinh) |
| [packages/](packages/) | Danh sách file của từng gói |
| [DEVIN_QUEUE.md](DEVIN_QUEUE.md) | Cách làm cho từng file còn lại |
| [log/](log/) | Nhật ký các phiên trước |
| [messages/](messages/) | Tin nhắn cần người dùng xử lý |
| `BASE` | Commit bản tiếng Anh đang được dịch |
| `tool.py` | Gắn anchor, kiểm tra, tính % |
| `team.py`, `side.py` | Làm song song nhiều phiên, so song song Anh - Việt |
| `test_team.py` | Test giả lập nhiều phiên chạy cùng lúc |
