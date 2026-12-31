# P39.03 — Phân tích khấu hao và cấu trúc dữ liệu tự điều chỉnh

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
| `src/`, `tests/` | Mảng động, bộ đếm nhị phân, cây splay và kiểm thử |

## Chạy kiểm thử

Từ thư mục này:

```bash
g++ -std=c++17 -O2 -Wall -Wextra -fsanitize=address,undefined tests/test_amortized.cpp -o /tmp/a && /tmp/a
g++ -std=c++17 -O2 -Wall -Wextra -fsanitize=address,undefined tests/test_splay_tree.cpp -o /tmp/s && /tmp/s
```

## Không áp dụng

- `hypotheses.yaml`: bài tổng hợp, không nêu giả thuyết mới.
- `proof/`: các chứng minh ngắn nằm ngay trong `article.md`.
- `literature/closest_prior_work.md`: không tuyên bố tính mới.
- `reviews/`: chưa có phản biện.
- Mục Track B không áp dụng cho bài tổng hợp: Research Gap, Existing Baselines, Proposed Method, Algorithm Specification, Novelty Claim, Experimental Design, Dataset, Baseline Comparison, Ablation, Statistical Analysis.
- `bench/`: không có claim hiệu năng.
