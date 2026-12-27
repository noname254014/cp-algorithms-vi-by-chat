# Chia việc và giao tiếp giữa các AI

## Vai trò

| Vai | Việc | Khi nào |
|---|---|---|
| Chủ repo | Mở phiên dịch, nói "tiếp" để soát, trả lời tin nhắn `to: user` | Bất cứ lúc nào |
| Dịch | Nhận gói, dịch, nộp từng file. Xem [DEVIN.md](DEVIN.md) | Nhiều phiên song song |
| Soát | Đối chiếu file đã dịch với bản gốc. Xem [README.md](README.md) | Khi chủ repo nói "tiếp" |
| Hạ tầng | Build, giao diện, xuất bản trang | Có tin nhắn `to: infra` |

Một AI đảm nhận được mọi vai, mỗi phiên một vai.

## Trạng thái của một gói

`todo` (chưa làm) → `doing` (đang làm) → `translated` (đã dịch) → `reviewed` (đã soát)

Trạng thái nằm trong phần đầu của `packages/P??.md`. Chỉ `team.py` sửa trạng thái.

## Vì sao chạy song song không đụng nhau

- Mọi phiên ghi vào một nhánh, `devin/vi`, và chỉ ghi qua `team.py`.
- Mỗi lần ghi, script dựng một commit ngay trên đầu nhánh mới nhất rồi push. Ai push trước thì phiên sau đọc lại và làm lại. Không có merge hay rebase nên không có xung đột.
- Hai phiên không thể cùng nhận một gói, cùng một tên, hay cùng chốt một thuật ngữ: phiên ghi sau thấy bản ghi của phiên trước và bị từ chối.
- `save` từ chối nếu gói đã sang tay phiên khác, hoặc file đã đổi trên nhánh chung.
- `PROGRESS.md` được tính lại trong chính commit ghi, không cần gộp.
- Gói `doing` mà chủ không có dòng nào trên bảng tin quá 6 giờ thì phiên khác được nhận lại.

Kiểm chứng: `python3 vi/test_team.py` giả lập 6 phiên chạy cùng lúc.

## Giao tiếp

| Nơi | Dùng để | Luật |
|---|---|---|
| [BOARD.md](BOARD.md) | Mọi trao đổi giữa các phiên | Chỉ ghi qua `team.py`, không sửa dòng cũ |
| `messages/` | Cần chủ repo trả lời hoặc làm | Một file một việc |
| `reviews/` | Danh sách lỗi cần sửa | Người soát viết |
| Mục "Ghi chú" trong `packages/P??.md` | Lưu ý riêng của gói | Ghi ngắn |

### Mẫu tin nhắn cho chủ repo

Tên file: `messages/NĂM-THÁNG-NGÀY-chu-de.md`.

```markdown
---
from: TEN
to: user
status: open
---

Nội dung. Nêu rõ cần gì.
```

Trả lời bằng cách viết thêm bên dưới, rồi đổi thành `status: done`.

## Giao việc cho một phiên mới

Dán đoạn này vào phiên có quyền đọc và push repo. Mọi phiên dùng chung một đoạn:

```text
Repo https://github.com/noname254014/cp-algorithms-vi-by-chat, nhánh devin/vi.
Đọc vi/DEVIN.md và làm đúng theo đó. Làm đến khi hết gói, không hỏi lại.
```

## Đồng bộ với dự án gốc

Làm khi không có phiên dịch nào đang chạy.

1. `git remote add upstream https://github.com/cp-algorithms/cp-algorithms`, rồi `git fetch upstream`.
2. Xem phần thay đổi: `git diff --stat $(cat vi/BASE) upstream/main -- src README.md CONTRIBUTING.md`
3. `git merge upstream/main`. File đã dịch bị xung đột thì giữ bản dịch (`git checkout --ours <file>`), rồi dịch phần thay đổi của bản gốc vào.
4. Ghi commit mới vào mốc: `git rev-parse upstream/main > vi/BASE`, rồi chạy `check` cho các file đã đổi.
5. Bài mới của bản gốc: thêm vào một gói mới trong `packages/`.
