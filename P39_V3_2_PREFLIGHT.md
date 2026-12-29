# P39+ v3.2 — PREFLIGHT REPORT

> Giai đoạn 0 của `PROMPT_DEVIN_BO_SUNG_HOP_NHAT_P39_V3_2.md`. Ghi nhận trạng thái repository trước khi hợp nhất.

## 1. Repository state

| Mục | Giá trị |
|---|---|
| Repository | `noname254014/cp-algorithms-vi-by-chat` (local clone) |
| Working directory | `C:\Users\Legion\Downloads\cp-algorithms-main\cp-algorithms-vi-by-chat` |
| Branch làm việc | `devin/p39-v3.2-governance` (tách từ `devin/vi`) |
| Base commit | `c52fc53511245e902a1eb7601d4e369b52a99331` (`docs: thêm bộ tài liệu quy chuẩn P39+ ...`) |
| Trạng thái working tree | Sạch với tracked files; 2 file untracked không liên quan: `contrib_orig.tmp`, `hung_orig.tmp` (rác từ session dịch trước, không đụng tới, không commit) |
| `git diff --stat` / `--name-only` | Rỗng — không có thay đổi chưa commit của người khác |

## 2. Inputs đã kiểm tra tồn tại

| File | Trạng thái |
|---|---|
| `P39_Phong_nghien_cuu_thuat_toan_moi_v3_1.md` | Có — 2053 dòng, đọc các mục 1–7, 9–10, 12.5, 17–19, 24–29 |
| `P39_PLUS_GOVERNANCE_ADDENDUM_v3_2.md` | Có — 632 dòng, đọc toàn bộ |
| `CLAUDE_SONNET_5_6_CORE_BRIEF_P39_PLUS.md` | Có — 293 dòng, đọc toàn bộ |
| `PROMPT_DEVIN_VIET_BAI_P39_PLUS.md` | Có — 284 dòng, nằm NGOÀI repo tại `C:\Users\Legion\Downloads\cp-algorithms-main\` (bản trong repo không tồn tại; file gốc giữ ngoài repo theo chỉ đạo "không push prompt") |
| `PROMPT_DEVIN_BO_SUNG_HOP_NHAT_P39_V3_2.md` | Có — 334 dòng, đọc toàn bộ |
| Báo cáo đánh giá/audit của người giao | Không có file riêng trong workspace; các nhận xét được nhúng trong addendum v3.2 §0.1 (đối chiếu trên v3.1) — đã dùng làm nguồn finding |

## 3. Repo layout liên quan

- `research/` — chưa tồn tại; sẽ tạo khi có bài P39+ đầu tiên (task này không tạo bài).
- `schemas/` — chưa tồn tại; task này tạo `schemas/article.schema.json`.
- `scripts/` — tồn tại (chứa script build preview); task này thêm `scripts/validate_research_metadata.py`.
- `test/` — tồn tại (C++ test runner của cp-algorithms); Python tests của repo nằm trong `scripts/test_*.py`. Task này đặt validator tests tại `tests/` theo yêu cầu prompt, chạy bằng `unittest`/`pytest` không phụ thuộc C++.
- `.github/workflows/` — có `build.yml`, `test.yml`, `deploy-*.yml`; task này thêm `research-metadata.yml`, không sửa workflow hiện có.
- `vi/tool.py`, `P00–P38` (`src/**`) — vùng cấm, không đụng.

## 4. Môi trường & dependency

- Python: `py -3` (3.14), `yaml` (PyYAML) và `jsonschema` đã cài sẵn trong môi trường local.
- Internet: có sẵn (đã push/pull GitHub thành công); link audit sẽ thực hiện static extraction + HTTP HEAD/GET có kiểm soát.

## 5. Quyết định an toàn

- Không có thay đổi chưa commit của người khác trong tracked files → được phép tạo branch và ghi file mới.
- Branch `devin/p39-v3.2-governance` tách từ `devin/vi`; KHÔNG merge vào `main`, không push nếu chưa được duyệt (sẽ push branch để review).
- Hai file `*.tmp` rác giữ nguyên, không xóa, không commit.
