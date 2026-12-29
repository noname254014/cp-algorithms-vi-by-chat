# Nhật ký hợp nhất & lưu ý (2026-12-30)

File này ghi lại toàn bộ thay đổi khi hợp nhất các nhánh dịch thuật về `main`,
các xung đột đã xử lý, và những lỗi quy trình cần tránh trong các lần sau.

## 1. Trạng thái cuối

- `main` đã chứa **100% bản dịch**: 190.068 / 190.068 từ, 171 / 171 file.
- `vi/PROGRESS.md` trên `main` hiển thị **Đã dịch: 100,0%**.
- `zensical build --strict`: **No issues found** (22s).
- `py -3 -m unittest tests.test_research_metadata_schema`: **10 tests OK**.
- Đã soát (review): 14,9% — phần còn lại là việc của Claude, không phải Devin.

## 2. Các merge đã thực hiện

| Merge | Commit | Ghi chú |
|---|---|---|
| `origin/devin/vi` → `main` | `096361e` | Mang toàn bộ bản dịch P00–P38 + docs P39 (v3, v3.1, addendum v3.2, core brief) |
| `origin/devin/p39-v3.2-governance` → `main` | `36548b3` | Mang spec v3.2, JSON schema, validator, tests, CI workflow, audit reports |

Tổng cộng ~162 commit từ `devin/vi` và 2 commit từ nhánh governance.

## 3. Xung đột và cách xử lý

Merge `devin/vi` → `main` có **40 file conflict**, gồm:

- 28 file bài dịch trong `src/` (geometry, graph…)
- `vi/PROGRESS.md`
- `vi/packages/P23.md` → `P33.md` (11 file)

**Nguyên nhân:** nhiều phiên Devin chạy song song đã `save` (commit) lên
**hai nhánh khác nhau** — một số phiên đang ở `main`, số khác ở `devin/vi`.
Cùng một bài bị dịch hai lần với văn phong hơi khác nhau.

**Cách giải quyết:** lấy toàn bộ phía `devin/vi` (`git checkout --theirs`)
vì đó là nhánh chính thức của team.py, đã qua `vi/tool.py check` và
`zensical build --strict`, và là nơi `PROGRESS.md` được sinh ra.
8 file log `vi/log/2026-12-30-*-devin-1.md` chỉ có trên `main` → merge sạch,
giữ lại.

Merge nhánh governance: **không conflict** (tách từ `devin/vi`, chỉ thêm file mới
và sửa `CLAUDE_SONNET_5_6_CORE_BRIEF_P39_PLUS.md`).

## 4. File rác đã xóa

Các file scratch/backup lỡ commit lên repo (không được tham chiếu ở đâu):

```
ak.txt  ck.txt  ck15.txt  ckstern.txt  side15.txt
side_kuhn.txt  sidestern.txt  kuhn_orig.md  stern_orig.md
contrib_orig.tmp  hung_orig.tmp
```

Đã `git rm` trong commit dọn dẹp trên `main`. Nếu cần lại, xem lịch sử git.

## 5. Bài học — tránh lặp lại

1. **Luôn kiểm tra nhánh trước khi commit.**
   `git branch --show-current`. Phiên dịch phải chắc chắn đang ở `devin/vi`,
   không phải `main`. Đây là nguyên nhân gốc của 40 conflict.
   → Khuyến nghị: chỉ cho phiên dịch làm việc trên `devin/vi`; `main` chỉ
   nhận merge định kỳ.

2. **Không commit file tạm/scratch.**
   File `*_orig.md`, `*.tmp`, `ck*.txt`, `side*.txt` là bản backup/clipboard
   của phiên làm việc — phải xóa trước khi `save`, hoặc thêm vào `.gitignore`.

3. **Console Windows cp1252 không in được tiếng Việt.**
   `python`/`python3` bị alias hỏng → dùng `py -3`. Lệnh in Unicode
   (ví dụ `team.py status`) crash `UnicodeEncodeError` — chạy với
   `PYTHONIOENCODING=utf-8` hoặc pipe output.

4. **Phiên chết giữa chừng là bình thường trong chạy song song.**
   Gói bị giữ quá ~1–2 giờ không hoạt động nên được `release` thủ công
   (`py -3 vi/team.py release <PACKAGE>`) thay vì chờ hết 6 giờ.

5. **Build kiểm tra cuối:** luôn chạy `zensical build --strict` sau merge
   trước khi push `main`.

## 6. Việc còn lại (không thuộc phần dịch)

- Review P39+ spec v3.2: chờ Research Lead approve
  (`internal_review` → `release_ready`). Xem `P39_V3_2_IMPLEMENTATION_REPORT.md`.
- 91 Google Scholar wrapper links trong spec v3.1/v3.2 chưa canonicalize
  (xem `P39_V3_2_REFERENCE_AUDIT.md`).
- Nhánh `origin/vi-by-chat-translation` là snapshot cũ (1 commit lạc hậu),
  đã lỗi thời — có thể xóa.
- `PROMPT_DEVIN_VIET_BAI_P39_PLUS.md` cần `article_id` mới chạy được.
