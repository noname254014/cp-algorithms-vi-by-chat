# P39+ v3.2 — Audit Matrix (cross-audit v3.1 vs addendum v3.2)

> Phase 1 của `PROMPT_DEVIN_BO_SUNG_HOP_NHAT_P39_V3_2.md`. Mỗi finding được phân loại trên đúng file `P39_Phong_nghien_cuu_thuat_toan_moi_v3_1.md` (2053 dòng), không lấy số liệu của báo cáo v3.0.

| finding_id | source_section | status_on_v3_1 | evidence/location | patch_action | verification_method | result |
|---|---|---|---|---|---|---|
| F-01 | Header/changelog/version | confirmed_on_v3_1 | Header ghi "v3.1"; không có changelog gộp v1→v3.1; câu "bổ sung cho v2.0" khiến nhiều chuẩn ngang hàng | Đổi header → v3.2 `internal_review`; thêm changelog bảng; phân loại v2.0/v3.x là lịch sử | Đọc header + changelog mới | done |
| F-02 | Maturity thresholds §6.4 vs lifecycle §17.2 vs schema §19 | confirmed_on_v3_1 | §6.4 dùng `review_status` + ngưỡng điểm; §17.2 đề xuất 3 trường khác; §19 schema thứ ba | §6.4 viết lại thành derived readiness labels; §17.2 → 4 trường `lifecycle.*`; §19 → schema v3.2 duy nhất | Grep `review_status`, đọc §6.4/§17.2/§19 mới | done |
| F-03 | Contribution enums (§3.3, 10.2, 12.5, 19) | confirmed_on_v3_1 | 3 hệ enum khác nghĩa: 5-level `contribution_class`, `none|new_idea|...`, `theoretical_result|...` | §3.3 → bảng ánh xạ; §12.5 → định nghĩa `contribution_class` vs `contribution_maturity`; enum chuẩn ở §19.2 | Grep enum cũ; chỉ còn trong migration/deprecated | done |
| F-04 | `novelty_status` + `review_status`/`review_verdict` | confirmed_on_v3_1 | §10.2 `novelty_status` enum khác §12.5 (`validated`, `known`...); `review_status` lẫn maturity+verdict | `novelty.status` + `novelty.review_level`; xóa `review_status`; `review_verdict` riêng | Schema reject field cũ; validator test | done |
| F-05 | Metadata fields §10.2 vs §19 | confirmed_on_v3_1 | Hai schema song song, không cái nào tuyên bố thay thế | §10.2 đánh `DEPRECATED`; §19 chứa schema v3.2 duy nhất + migration table | Đọc §10.2/§19 | done |
| F-06 | RACI Gate 0–5 (§5.2) vs G0–G7 (§17.1) | confirmed_on_v3_1 | §5.2 chỉ 6 cổng Gate 0–5; §17.1 có G0–G7 | §5.2 thay bằng RACI G0–G7 (mỗi Gate đúng 1 A = Research Lead); bảng cũ đánh deprecated + ánh xạ | Đọc §5.2 mới | done |
| F-07 | Pipeline 22 bước ↔ checklist/Gate/artifacts | partially_resolved | §4 có DoD/abort từng bước nhưng chưa có traceability thống nhất step→gate→artifact→owner; thiếu minimum paths | Thêm §4.2 traceability matrix + §4.3 minimum paths theo study_type; `validation_plan.md` gom testing | Đọc §4.2/§4.3 | done |
| F-08 | Track enum `ICPC/Research/Both/ICPC + Research` | confirmed_on_v3_1 | §3 dùng `ICPC + Research`; §10.2 `"Both"` | Chuẩn `icpc|research|both`; `ICPC + Research` chỉ trong migration | Grep; sửa §3 intro + §24.2 | done |
| F-09 | Tên model/provider đóng cứng, thiếu run log | confirmed_on_v3_1 | §5.1 gắn "ChatGPT/Gemini/Devin/Claude/Grok" vào vai trò; §24–29 lặp tên model | §5.1 thêm role-first mapping + run log schema; §17.3 ghi agent_role/provider/model per-run | Grep `agent_role` trong spec mới | done |
| F-10 | Source wrappers/HTTP URL | confirmed_on_v3_1 | Đếm lại trên v3.1: **298 URL instances, 136 unique canonical, 91 google wrappers, 1 HTTP link** (khớp addendum §0.2) | 91 wrapper đánh `*(discovery)*` trong spec; ledger rules §9.3; audit CSV/MD với HTTP status thật | `P39_V3_2_REFERENCE_AUDIT.{md,csv}` | done (metadata-only check; content_verified = 0) |
| F-11 | Devin repo preflight/branch/PR/secrets/protected paths | not_present_on_v3_1 | Không có yêu cầu preflight trong v3.1 | Thêm §19.5 repo preflight; cập nhật PROMPT viết bài §2.2 | Đọc §19.5 + prompt | done |
| F-12 | Đồng bộ 3 companion docs | partially_resolved | PROMPT viết bài + CLAUDE brief còn enum/schema cũ | Cập nhật cả hai sang v3.2; addendum giữ vai trò lịch sử (không xóa) | Grep enum cũ trong 2 file | done |

## Ghi chú

- `not_verifiable`: không có — mọi input cần thiết đều có trong workspace.
- Link `http://staff.ustc.edu.cn/...` (Cover–Thomas PDF) live-check 200 nhưng là third-party copy → giữ `unverified`, cần canonical publisher thay thế.
- 36/136 canonical URL trả 403 (bot-blocking phổ biến ở ACM/IEEE/Springer) — ghi `metadata_verified` mức tồn tại là chưa đủ; không kết luận link chết, chỉ ghi status thật trong CSV.
