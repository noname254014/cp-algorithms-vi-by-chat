# P39.05 — Thực nghiệm thuật toán và khả năng tái lập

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
| `src/`, `tests/` | merge sort lai, phép thống kê, phân tích và kiểm thử |
| `bench/` | chương trình đo, script chạy lại, số liệu thô hai phiên |

## Chạy kiểm thử

Từ thư mục này:

```bash
g++ -std=c++17 -O1 -fsanitize=address,undefined tests/test_sorts.cpp -o /tmp/t && /tmp/t && python3 tests/test_stats.py && python3 tests/test_analysis.py
```

## Không áp dụng

- `hypotheses.yaml`: bài tổng hợp, không nêu giả thuyết mới; thí nghiệm minh họa không đăng ký trước.
- `proof/`: chứng minh định lý Holm nằm ngay trong `article.md`.
- `literature/closest_prior_work.md`: không tuyên bố tính mới.
- `reviews/`: chưa có phản biện.
- Mục Track B không áp dụng cho bài tổng hợp: Research Gap, Proposed Method, Algorithm Specification, Novelty Claim. Experimental Design, Ablation và Statistical Analysis nằm ở mục 5-10 của bài.
