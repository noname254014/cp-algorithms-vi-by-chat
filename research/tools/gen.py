"""Sinh metadata.yaml, references.bib, literature_matrix.csv, claim_evidence_matrix.md
từ một nguồn dữ liệu duy nhất cho mỗi bài. Dùng: python3 gen.py <article_data.py> <repo_root> [commit_sha]"""
import csv, pathlib, runpy, sys, yaml

DATE = "2026-12-30"
data = runpy.run_path(sys.argv[1])["A"]
DATE = data.get("date", DATE)
root = pathlib.Path(sys.argv[2])
sha = sys.argv[3] if len(sys.argv) > 3 else None
d = root / "research" / data["dir"]
(d / "literature").mkdir(parents=True, exist_ok=True)

sources = []
for s in data["sources"]:
    sources.append({
        "citation_key": s["key"], "title": s["title"], "authors": s["authors"], "year": s["year"],
        "source_type": s["type"], "canonical_url": s["url"], "doi": s.get("doi"),
        "arxiv_id": s.get("arxiv"), "version_status": s.get("version", "published_version"),
        "status": s["status"], "verification_scope": s["scope"],
        "verified_by": "Claude (AI, tác giả bản nháp)", "checked_at": DATE,
        "source_role": s.get("role", "foundational"), "notes": s["notes"],
    })

claims = [{"claim_id": c["id"], "type": c["type"], "content_origin": c.get("origin", "established"),
           "statement": c["statement"], "assumptions": c.get("assumptions", []),
           "evidence_paths": c["evidence"], "status": c["status"]} for c in data["claims"]]
ids = [c["claim_id"] for c in claims]

def gate(gid, owner, paths):
    return {"gate_id": gid, "status": "pending", "owner_role": owner, "approver_role": "research_lead",
            "claim_ids": ids, "evidence_paths": paths, "reviewer": None, "reviewed_at": None}

code = data.get("code_paths", [])
gates = [
    gate("G0", "research_architect", ["article_plan.md"]),
    gate("G1", "literature_researcher", ["literature/literature_protocol.md", "literature/literature_matrix.csv", "references.bib"]),
    gate("G2", "research_architect", ["claim_evidence_matrix.md"]),
    gate("G3", "technical_author", ["article.md"] + code),
    gate("G4", "technical_author", ["claim_evidence_matrix.md"]),
    gate("G5", "technical_author", ["README.md"] + code),
    gate("G6", "proof_reviewer", ["CLAUDE_REVIEW_BRIEF.md"]),
    gate("G7", "release_owner", ["metadata.yaml"]),
]

meta = {
    "schema_version": "3.2",
    "article_id": data["id"], "chapter_id": data["id"].split(".")[0],
    "title": {"vi": data["title_vi"], "en": data["title_en"]},
    "track": "research",
    "study_type": {"primary": "survey_synthesis", "secondary": data.get("secondary", [])},
    "content_origin": "synthesis",
    "contribution_class": "educational_reference",
    "contribution_maturity": "not_applicable",
    "contribution_maturity_reason": "Bài tổng hợp giáo dục; không đề xuất kết quả hay phương pháp mới.",
    "novelty": {"status": "not_applicable",
                "not_applicable_reason": "Không tuyên bố tính mới.",
                "review_level": "not_started"},
    "lifecycle": {"development_stage": "complete_draft", "validation_stage": "partially_checked",
                  "review_verdict": "not_reviewed", "venue_decision": "not_submitted"},
    "rubric": {"profile": "track_b", "score_0_100": None, "applicable_weight_total": None,
               "hard_gate_rollup": "pending", "gates": gates},
    "claims": claims,
    "literature": {"method": "targeted_review", "protocol_path": "literature/literature_protocol.md",
                   "matrix_path": "literature/literature_matrix.csv", "last_search_date": DATE, "sources": sources},
    "problem": data["problem"],
    "proof": data["proof"],
    "experiments": data["experiments"],
    "reproducibility": data["reproducibility"],
    "repo": {"repository": "noname254014/cp-algorithms-vi-by-chat",
             "article_path": f"research/{data['dir']}/article.md", "branch": "research/p39",
             "commit_sha": sha},
    "ai_use": {"roles_used": ["technical_author", "literature_researcher"],
               "runs": [{"run_id": f"claude-{DATE}-{data['id']}", "agent_role": "technical_author",
                         "provider": "Anthropic", "model_name": "Claude Sonnet 5.6",
                         "model_id": "claude-sonnet-5-6", "model_version": "unknown", "run_date": DATE,
                         "input_commit": data.get("input_commit", "66542d0"), "configuration": "phiên Claude trên web, có tìm kiếm web và chạy mã",
                         "output_artifact": "article.md"}],
               "log_path": "ai_use_log.md"},
    "review": {"reviewer_reports": [], "unresolved_objections": []},
    "audit": {"created_at": DATE, "updated_at": DATE, "schema_validated": True},
    "human_approver": None, "last_verified": DATE,
    "open_problems": data.get("open", []),
}
(d / "metadata.yaml").write_text(yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=100))

with open(d / "references.bib", "w") as f:
    for s in data["sources"]:
        f.write("@%s{%s,\n" % (s["bibtype"], s["key"]))
        f.write("  author = {%s},\n" % " and ".join(s["authors"]))
        f.write("  title = {%s},\n" % s["title"])
        for k, v in s.get("bib", {}).items():
            f.write("  %s = {%s},\n" % (k, v))
        if s["year"]: f.write("  year = {%s},\n" % s["year"])
        if s.get("doi"):
            f.write("  doi = {%s},\n" % s["doi"])
        f.write(("  url = {%s}\n" % s["url"] if s["url"] else "") + "}\n\n")

with open(d / "literature" / "literature_matrix.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["citation_key", "year", "title", "used_for", "status", "verification_scope", "url", "notes"])
    for s in data["sources"]:
        w.writerow([s["key"], s["year"], s["title"], s["used_for"], s["status"], s["scope"], s["url"], s["notes"]])

with open(d / "claim_evidence_matrix.md", "w") as f:
    f.write(f"# {data['id']} — Ma trận claim và bằng chứng\n\n")
    f.write("`supported` nghĩa là có bằng chứng đi kèm, **không** nghĩa là đã được kiểm chứng độc lập.\n\n")
    f.write("| Claim | Loại | Phát biểu | Bằng chứng | Trạng thái |\n|---|---|---|---|---|\n")
    for c in data["claims"]:
        ev = "<br>".join(c.get("evidence_text", c["evidence"]))
        f.write(f"| {c['id']} | {c['type']} | {c['statement']} | {ev} | {c['status']} |\n")

print("generated", d)
