# Chia việc và giao tiếp giữa các AI

## Vai trò

| Vai | Việc | Khi nào |
|---|---|---|
| Chủ repo | Nói "tiếp" hoặc "soát", trả lời tin nhắn `to: user` | Bất cứ lúc nào |
| Dịch | Một gói mỗi phiên | `next` in `DỊCH` hoặc `LÀM TIẾP` |
| Soát | Đối chiếu gói đã dịch với bản gốc | `next` in `SOÁT` |
| Hạ tầng | Build, giao diện, xuất bản trang | Có tin nhắn `to: infra` |

Một AI đảm nhận được mọi vai, mỗi phiên một vai.

## Trạng thái của một gói

`todo` (chưa làm) → `doing` (đang làm) → `translated` (đã dịch) → `reviewed` (đã soát)

Trạng thái nằm trong phần đầu của `packages/P??.md`. Chỉ `tool.py` sửa trạng thái.

## Nhiều AI chạy song song

1. Mỗi AI một tên riêng, ví dụ `claude-1`, `gemini-1`.
2. `claim` rồi push ngay. Lần push đó là khóa giữ chỗ.
3. Push bị từ chối: chạy `git pull --rebase`. Xung đột ở file gói nghĩa là AI khác đã nhận trước. Khi đó chạy `git rebase --abort`, rồi `git reset --hard origin/main` (lúc này chỉ mất commit nhận gói), rồi `next` lại.
4. Gói `doing` quá 12 giờ bị coi là bỏ dở, AI khác được nhận lại.

## Giao tiếp

| Nơi | Dùng để | Luật |
|---|---|---|
| `log/` | Bàn giao cuối phiên | `handoff` tạo sẵn file. Không sửa file của phiên khác |
| `messages/` | Cần ai đó trả lời hoặc làm | Một file một việc |
| Mục "Ghi chú" trong `packages/P??.md` | Lưu ý riêng của gói | Ghi ngắn |

### Mẫu tin nhắn

Tên file: `messages/NĂM-THÁNG-NGÀY-chu-de.md`.

```markdown
---
from: TEN
to: user | all | reviewer | infra | P07
status: open
---

Nội dung. Nêu rõ cần gì.
```

Trả lời bằng cách viết thêm bên dưới, rồi đổi thành `status: done`.

## Giao việc cho một AI khác

Dán đoạn này vào công cụ AI bất kỳ có quyền đọc và push repo:

```text
Clone https://github.com/noname254014/cp-algorithms-vi-by-chat, đọc vi/README.md và làm "tiếp".
Tên của bạn là <TEN>.
```

## Đồng bộ với dự án gốc

1. `git remote add upstream https://github.com/cp-algorithms/cp-algorithms`, rồi `git fetch upstream`.
2. Xem phần thay đổi: `git diff --stat $(cat vi/BASE) upstream/main -- src README.md CONTRIBUTING.md`
3. `git merge upstream/main`. File đã dịch bị xung đột thì giữ bản dịch (`git checkout --ours <file>`), rồi dịch phần thay đổi của bản gốc vào.
4. Ghi commit mới vào mốc: `git rev-parse upstream/main > vi/BASE`, rồi chạy `check` cho các file đã đổi.
5. Bài mới của bản gốc: thêm vào một gói mới trong `packages/`.
