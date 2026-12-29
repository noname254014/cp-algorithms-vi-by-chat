# P39+ v3.2 Governance Implementation Report

## 1. Execution metadata
- repository: `noname254014/cp-algorithms-vi-by-chat` (local clone `cp-algorithms-vi-by-chat`)
- branch: `devin/p39-v3.2-governance` (tách từ `devin/vi` @ `c52fc53`)
- base_commit: `c52fc53511245e902a1eb7601d4e369b52a99331`
- result_commit: `5310c87580ca9534bfa469f4cfd963a35e033e1f` ("all" — commit do owner tạo giữa chừng, chứa phần lớn deliverables) + commit bổ sung chứa audit matrix/report và các vá cuối
- task_status: **partial** — toàn bộ P0/P1 deliverables đã tạo và validator/test pass; chưa có human/Research Lead approval nên không tuyên bố `release_ready`. Một số hạn chế nêu ở Mục 8.

## 2. Audit summary
- findings confirmed on v3.1: 10 (F-01…F-06, F-08…F-11, và F-12 một phần)
- partially resolved: 2 (F-07 pipeline traceability, F-12 doc sync — addendum giữ vai trò lịch sử)
- not present: 1 (F-11 repo preflight — đã bổ sung)
- not verifiable: 0
- Chi tiết: `P39_V3_2_AUDIT_MATRIX.md`

## 3. Files changed/created

| Path | Change | Reason |
|---|---|---|
| `P39_Phong_nghien_cuu_thuat_toan_moi_v3_2.md` | created | Spec tích hợp duy nhất: header v3.2 + changelog, §3.3 mapping, §4.2–4.3 traceability/minimum paths, §5.2 RACI G0–G7, §6.4 derived readiness, §9.3 source ledger, §10.2 DEPRECATED, §12.5/17/18/19 viết lại, §24–29 đồng bộ enum, 91 wrapper đánh `*(discovery)*` |
| `schemas/article.schema.json` | created | JSON Schema Draft 2020-12 cho metadata v3.2 |
| `scripts/validate_research_metadata.py` | created | Validator YAML→schema + cross-field rules |
| `tests/test_research_metadata_schema.py` + `tests/fixtures/*` | created | 10 unittest + 1 valid + 8 negative fixtures |
| `.github/workflows/research-metadata.yml` | created | CI validate metadata P39+; không đụng workflow P00–P38 |
| `P39_V3_2_PREFLIGHT.md` | created | Phase 0 repo state |
| `P39_V3_2_AUDIT_MATRIX.md` | created | Phase 1 cross-audit 12 findings |
| `P39_V3_2_REFERENCE_AUDIT.md` / `.csv` | created | Phase 5 source census: 298 instances / 136 unique / 91 wrappers / 1 HTTP, kèm HTTP status thật |
| `CLAUDE_SONNET_5_6_CORE_BRIEF_P39_PLUS.md` | modified | Trỏ v3.2, Gate G0–G7, enum mới, human expert tier |
| `PROMPT_DEVIN_VIET_BAI_P39_PLUS.md` (ngoài repo) | modified | Trỏ v3.2, schema/validator, preflight, run log, enum mới |

## 4. Canonical decisions
- schema_version: `"3.2"` (const)
- track enum: `icpc | research | both`
- contribution: `contribution_class` (9 giá trị, loại đóng góp) + `contribution_maturity` (5 giá trị, mức bằng chứng) — tách biệt
- novelty: `novelty.status` (7 giá trị) + `novelty.review_level` (3 giá trị)
- lifecycle fields: `development_stage`, `validation_stage`, `review_verdict`, `venue_decision` (4 chiều độc lập)
- gate system: G0–G7 duy nhất; status `pending|pass|fail|blocked|not_applicable` (N/A bắt buộc lý do); roll-up rule chuẩn
- RACI coverage: 8 vai trò × 8 Gate, mỗi Gate đúng 1 Accountable = `research_lead`

## 5. Validation

| Command | Exit code | Result | Scope |
|---|---|---|---|
| `py -3 -m unittest tests.test_research_metadata_schema` | 0 | 10 tests OK | schema + cross-field rules, 9 fixtures |
| `py -3 scripts/validate_research_metadata.py tests/fixtures/metadata_valid.yaml` | 0 | `OK: 1 file(s) valid` | positive fixture |
| `py -3 scripts/validate_research_metadata.py tests/fixtures/neg_gate_rollup.yaml` | 1 | FAIL đúng lỗi roll-up | negative path end-to-end |
| `py -3 -c "json.load(...)"` trên schema | 0 | parse OK | Draft 2020-12 |
| `git diff --check` | 0 | chỉ 1 trailing-whitespace có chủ đích (markdown hard break, theo style file) | whitespace |
| `_audit_refs.py` (URL extraction + live check) | 0 | 298 instances audited | source census |
| `zensical build --strict` | — | not run | file md root không nằm trong nav site; không ảnh hưởng P00–P38 |

## 6. Source audit
- URL instances: 298
- unique targets (canonical candidates): 136 (+91 wrappers, 1 HTTP)
- discovery wrappers remaining: 91 — đã đánh `*(discovery)*` trong spec, ledger rules §9.3, backlog chưa canonicalize từng cái
- HTTP links remaining: 1 (`staff.ustc.edu.cn` Cover–Thomas PDF — live 200 nhưng third-party copy → `unverified`, cần publisher canonical)
- content_verified count: 0 (chỉ metadata/reachability check)
- unresolved count: 11 unique URL trả 404, 3 URLError, 1 RemoteDisconnected, 36 trả 403 (bot-blocking — không kết luận chết)
- network limitations: không fetch nội dung bài báo; 403 có thể do anti-bot, không phải link chết

## 7. Protected scope verification
- P00–P38 changed: **no**
- vi/tool.py changed: **no**
- secrets detected in diff: **no**

## 8. Remaining issues

| ID | Severity | Evidence | Owner | Next action |
|---|---|---|---|---|
| R-01 | major | 91 discovery wrappers chưa có canonical replacement; 0 content_verified | Literature Researcher / Gemini | Xử lý từng wrapper theo §9.3 khi viết bài cụ thể; backlog trong `discovery_backlog.md` |
| R-02 | major | 36 canonical URL trả 403 — chưa phân biệt bot-block vs dead | Devin/Gemini | Retry với browser-like UA hoặc manual check trước khi đánh `unverified` |
| R-03 | minor | `contrib_orig.tmp`, `hung_orig.tmp` đã bị commit trong `5310c87` ("all") | Owner | Xóa ở commit dọn dẹp nếu muốn |
| R-04 | minor | Working tree dùng chung nhiều session; có thời điểm bị checkout `main` giữa chừng | Owner | Cân nhắc worktree riêng cho governance work |
| R-05 | major | Spec v3.2 status `internal_review` — chờ Research Lead approve mới `release_ready` | Research Lead | Review diff + chạy lại validator/test |

## 9. Claude handoff
- exact commit SHA: `5310c87580ca9534bfa469f4cfd963a35e033e1f` (+ commit vá cuối chứa AUDIT_MATRIX/report)
- v3.2 spec path: `P39_Phong_nghien_cuu_thuat_toan_moi_v3_2.md`
- schema/validator paths: `schemas/article.schema.json`, `scripts/validate_research_metadata.py`, `tests/test_research_metadata_schema.py`, `tests/fixtures/`
- docs updated: `CLAUDE_SONNET_5_6_CORE_BRIEF_P39_PLUS.md` (repo), `PROMPT_DEVIN_VIET_BAI_P39_PLUS.md` (ngoài repo, `Downloads\cp-algorithms-main\`)
- files Claude should inspect first: `P39_V3_2_AUDIT_MATRIX.md` → `P39_Phong_nghien_cuu_thuat_toan_moi_v3_2.md` §19 (schema+migration) → `schemas/article.schema.json` → validator/tests → `P39_V3_2_REFERENCE_AUDIT.md`
- questions requiring Research Lead decision:
  1. Approve spec v3.2 → đổi status `internal_review` → `approved`/`release_ready`?
  2. `track: both` có bắt buộc tách hai file (Track A + Track B) hay một file có section rõ?
  3. Giữ `P39_..._v3.md`/`v3_1.md` và addendum trong repo làm lịch sử, hay chuyển sang `docs/archive/`?
  4. `.tmp` files đã commit trong `5310c87` — xóa hay giữ?
