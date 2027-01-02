def S(key, bibtype, title, authors, year, type_, url, status, scope, notes, used, bib=None, doi=None, arxiv=None, role="foundational", version="published_version"):
    return dict(key=key, bibtype=bibtype, title=title, authors=authors, year=year, type=type_, url=url,
                status=status, scope=scope, notes=notes, used_for=used, bib=bib or {}, doi=doi, arxiv=arxiv,
                role=role, version=version)
def C(id, type, statement, evidence_text, status="supported", evidence=("references.bib",), assumptions=(), origin="established"):
    return dict(id=id, type=type, statement=statement, evidence_text=list(evidence_text), status=status,
                evidence=list(evidence), assumptions=list(assumptions), origin=origin)
NA_BASE = [
   "`hypotheses.yaml`: bài tổng hợp, không nêu giả thuyết mới.",
   "`proof/`: các chứng minh ngắn nằm ngay trong `article.md`.",
   "`literature/closest_prior_work.md`: không tuyên bố tính mới.",
   "`reviews/`: chưa có phản biện.",
   "Mục Track B không áp dụng cho bài tổng hợp: Research Gap, Existing Baselines, Proposed Method, Algorithm Specification, Novelty Claim, Experimental Design, Dataset, Baseline Comparison, Ablation, Statistical Analysis.",
]
CXX = "g++ -std=c++17 -O2 -Wall -Wextra -fsanitize=address,undefined"
ENV = "g++ 13.3.0, -std=c++17 -O2 -Wall -Wextra -fsanitize=address,undefined"
