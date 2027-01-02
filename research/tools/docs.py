"""Sinh README.md, article_plan.md, literature_protocol.md, discovery_backlog.md,
author_self_audit.md, ai_use_log.md. Dùng: python3 docs.py <article_data.py> <repo_root>"""
import pathlib, runpy, sys

ns = runpy.run_path(sys.argv[1])
A, D = ns["A"], ns["DOCS"]
d = pathlib.Path(sys.argv[2]) / "research" / A["dir"]
(d / "literature").mkdir(parents=True, exist_ok=True)
AID = A["id"]
DATE = A.get("date", "2026-12-30")
SPAN = DATE if DATE != "2026-12-30" else "2026-12-30 đến 2026-12-31"
INPUT = A.get("input_commit", "66542d0")

def bullets(xs):
    return "\n".join(f"- {x}" for x in xs)

tests = D.get("run_tests")
readme = f"""# {AID} — {A['title_vi']}

**Trạng thái:** bản nháp do AI (Claude) soạn. Chưa được phản biện độc lập; mọi Gate còn `pending`.

## Trong thư mục này

| Tệp | Nội dung |
|---|---|
| `article.md` | Bài viết |
| `metadata.yaml` | Metadata schema v3.2 |
| `article_plan.md` | Phạm vi, câu hỏi, dàn ý, kế hoạch kiểm chứng (gộp `task_scope.md` và `validation_plan.md`) |
| `references.bib`, `literature/` | Nguồn, giao thức tìm kiếm, ma trận tài liệu, nguồn chưa dùng |
| `claim_evidence_matrix.md` | Claim và bằng chứng |
| `author_self_audit.md`, `ai_use_log.md` | Tự kiểm và khai báo dùng AI |
| `CLAUDE_REVIEW_BRIEF.md` | Tóm tắt cho người phản biện |
{D.get('extra_files', '')}
"""
if tests:
    readme += f"\n## Chạy kiểm thử\n\nTừ thư mục này:\n\n```bash\n{tests}\n```\n"
readme += f"""
## Không áp dụng

{bullets(D['not_applicable'])}
"""
(d / "README.md").write_text(readme)

plan = f"""# {AID} — Kế hoạch bài

## Phạm vi

{D['scope']}

## Ngoài phạm vi

{bullets(D['out_of_scope'])}

## Câu hỏi

{bullets(D['questions'])}

## Dàn ý

{bullets(D['outline'])}

## Kế hoạch kiểm chứng

{bullets(D['validation'])}
"""
(d / "article_plan.md").write_text(plan)

protocol = f"""# {AID} — Giao thức tìm tài liệu

- **Kiểu:** tổng quan có mục tiêu (targeted review), không phải tổng quan hệ thống.
- **Ngày tìm:** {DATE}. **Công cụ:** tìm kiếm web và đọc trang công khai. **Ngôn ngữ truy vấn:** tiếng Anh.
- **Chọn:** công trình gốc, trang xuất bản hoặc trang tác giả, tài liệu chính thức cho từng khái niệm của bài.
- **Loại:** liên kết tìm kiếm Google Scholar. Wikipedia, blog và slide chỉ dùng để định hướng, đối chiếu chéo hoặc ghi công.

## Truy vấn

{bullets(D['queries'])}

## Sàng lọc

{D['screening']}

## Giới hạn bao phủ

{bullets(D['coverage_limits'])}

## Đánh giá chất lượng nguồn

Mức xác minh từng nguồn ghi trong `literature_matrix.csv`: `metadata_verified` (tên, tác giả, nơi đăng, đôi khi cả tóm tắt)
hoặc `content_verified` (đã đối chiếu đúng phát biểu được dùng). Không nguồn nào được đọc toàn văn từ đầu đến cuối.
"""
(d / "literature" / "literature_protocol.md").write_text(protocol)

(d / "literature" / "discovery_backlog.md").write_text(
    f"# {AID} — Nguồn chưa dùng làm bằng chứng\n\nDanh sách để tra tiếp; **không** được trích dẫn khi chưa xác minh.\n\n{bullets(D['backlog'])}\n")

audit = f"""# {AID} — Tác giả tự kiểm

Đây là tự kiểm của chính tác giả (AI), **không** thay cho phản biện độc lập.

## Đã làm

{bullets(D['audit_done'])}

## Điểm yếu còn lại

{bullets(D['audit_weak'])}

## Lỗi phát hiện trong đặc tả nguồn (không chép vào bài)

{bullets(D.get('spec_errors') or ['Không ghi nhận.'])}
"""
(d / "author_self_audit.md").write_text(audit)

(d / "ai_use_log.md").write_text(f"""# {AID} — Khai báo sử dụng AI

| Trường | Giá trị |
|---|---|
| run_id | claude-{DATE}-{AID} |
| Vai trò | technical_author, literature_researcher |
| Nhà cung cấp / mô hình | Anthropic / Claude Sonnet 5.6 (`claude-sonnet-5-6`), phiên bản: unknown |
| Ngày | {SPAN} |
| Commit đầu vào | {INPUT} |
| AI làm gì | tìm nguồn, viết bài, viết và chạy mã/kiểm thử, soạn hồ sơ |
| Con người kiểm tra | chưa |
""")
print("docs written", d)
