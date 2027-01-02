"""Sinh CLAUDE_REVIEW_BRIEF.md (đặc tả §25.3, §26.2). Dùng: python3 brief.py <article_data.py> <repo_root> <commit_sha>"""
import pathlib, runpy, sys
ns = runpy.run_path(sys.argv[1])
A, D, B = ns["A"], ns["DOCS"], ns["BRIEF"]
sha = sys.argv[3]
d = pathlib.Path(sys.argv[2]) / "research" / A["dir"]
art, fenced = [], False
for line in (d / "article.md").read_text().splitlines():
    if line.startswith("```"):
        fenced = not fenced
    art.append(" " + line if fenced and line.startswith("#") else line)  # bỏ qua "#include" trong khối mã

def lines_of(heading):
    start = next(i for i, l in enumerate(art) if l.startswith("#") and heading in l)
    level = len(art[start]) - len(art[start].lstrip("#"))
    end = next((i for i in range(start + 1, len(art))
                if art[i].startswith("#") and len(art[i]) - len(art[i].lstrip("#")) <= level), len(art))
    return f"dòng {start + 1}–{end}"

def bullets(xs):
    return "\n".join(f"- {x}" for x in xs)

claims = "\n".join(f"| {c['id']} | {c['statement']} | {c['status']} |" for c in A["claims"])
files = "\n".join(f"| `article.md` | {h} ({lines_of(h)}) | {why} |" for h, why in B["sections"])
files += "".join(f"\n| `{p}` | toàn bộ | {why} |" for p, why in B.get("files", []))
text = f"""# Core Review Brief — {A['id']}

## 1. Định danh

- Bài: {A['title_vi']}
- Đường dẫn: `research/{A['dir']}/article.md`
- Branch: `research/p39` · Commit bài viết: `{sha}`
- article_version: 0.1 · brief_version: 1 · generated_at: 2026-12-31
- Trạng thái: bản nháp, chưa phản biện; loại `survey_synthesis`, không tuyên bố tính mới.

## 2. Vấn đề và mô hình

{B['problem']}

## 3. Câu hỏi và claim

{bullets(D['questions'])}

| Claim | Phát biểu | Trạng thái |
|---|---|---|
{claims}

## 4. Phương pháp cốt lõi

{bullets(B['method'])}

## 5. Phát biểu chính cần kiểm

{bullets(B['theorems'])}

## 6. Kiến trúc chứng minh

{bullets(B['proof_arch'])}

## 7. Độ phức tạp

{bullets(B['complexity'])}

## 8. Bản đồ tính mới

Không áp dụng: bài không tuyên bố tính mới. Nguồn gần nhất nằm ở `literature/literature_matrix.csv`.

## 9. Bản đồ bằng chứng

Xem `claim_evidence_matrix.md`. Claim chứng minh trong bài là do tác giả tự viết; claim trích dẫn dựa trên mức xác minh ghi trong ma trận nguồn.

## 10. Thực nghiệm

{B.get('experiments', 'Không có claim thực nghiệm.')}

## 11. Rủi ro và câu hỏi mở

{bullets(B['risks'])}

## 12. Nên mở

| Tệp | Phần | Vì sao |
|---|---|---|
{files}

## Yêu cầu với người phản biện

Kiểm lại chứng minh từ định nghĩa, thử tìm phản ví dụ, mở nguồn gốc cho các claim trích dẫn. Ghi `agent_role`, nhà cung cấp, mô hình, `input_commit`, ngày.
Người phản biện không được là phiên AI đã viết bài. Phản biện AI là tư vấn nội bộ, không phải peer review.
"""
(d / "CLAUDE_REVIEW_BRIEF.md").write_text(text)
print("brief written", len(text.split()), "tokens")
