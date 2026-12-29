# P39+ — PHỤ LỤC HỢP NHẤT QUY CHUẨN VẬN HÀNH v3.2

> **Loại tài liệu:** Phụ lục sửa lỗi nhất quán, hợp nhất schema và chuyển quy chuẩn thành giao thức có thể kiểm toán.
>
> **Tài liệu nền:** `P39_Phong_nghien_cuu_thuat_toan_moi_v3_1.md`, `PROMPT_DEVIN_VIET_BAI_P39_PLUS.md`, `CLAUDE_SONNET_5_6_CORE_BRIEF_P39_PLUS.md` và báo cáo đánh giá được cung cấp kèm yêu cầu này.
>
> **Trạng thái:** Bản vá đề xuất để Devin tích hợp thành bản đặc tả v3.2. Phụ lục này chưa tự động sửa hoặc thay thế ba tài liệu nền. Cho tới khi bản tích hợp được kiểm tra và chấp thuận, v3.1 vẫn là file nền hiện có; không được mô tả phụ lục này là đã được merge vào repository.
>
> **Nguyên tắc:** Một khái niệm chỉ có một trường chuẩn; một hệ Gate; một RACI; một quy tắc ưu tiên; mỗi claim phải truy ngược được tới bằng chứng ở một commit cụ thể.

---

## 0. Kết luận kiểm toán và phạm vi áp dụng

### 0.1. Những điểm đã đối chiếu trực tiếp

Đã kiểm tra ba tài liệu nền và báo cáo nhận xét được cung cấp. Báo cáo nhận xét ghi nguồn đánh giá là file `P39_Phong_nghien_cuu_thuat_toan_moi_v3.md` (v3.0), vì vậy không được mặc nhiên coi mọi số liệu của báo cáo đó là số liệu của v3.1. Các lỗi cấu trúc được kiểm tra lại trên v3.1 trước khi đưa vào phụ lục.

| Phát hiện trên v3.1 | Kết quả đối chiếu | Hành động trong phụ lục |
|---|---|---|
| Mục 6.4 còn dùng `review_status` và các mức maturity như trạng thái review | **Còn tồn tại**; xung đột với Mục 17.2 và Schema Mục 19 | Bỏ `review_status` khỏi metadata chuẩn; tách lifecycle, validation, verdict và venue decision |
| Mục 10.2 còn schema cũ; Mục 19 đưa schema mới nhưng không tuyên bố thay thế đầy đủ | **Còn tồn tại** | Một schema duy nhất v3.2 và bảng migration có điều kiện |
| `contribution_class` dùng hai hệ enum khác nghĩa | **Còn tồn tại** | Tách loại đóng góp khỏi mức trưởng thành bằng chứng |
| `novelty_status` dùng enum không đồng nhất giữa Mục 10.2, 12.5 và 19 | **Còn tồn tại** | Một enum duy nhất, không dùng `validated` chung chung |
| RACI Mục 5.2 chỉ có Gate 0–5, trong khi Mục 17.1 có G0–G7 | **Còn tồn tại** | RACI hợp nhất bao phủ G0–G7 |
| Mục 4 có 22 bước nhưng chưa có traceability thống nhất tới Gate/artifact/owner | **Còn tồn tại một phần**; văn bản đã nói các bước có điều kiện nhưng chưa có bảng ánh xạ thực thi | Giữ 22 bước như danh mục hoạt động; thêm ma trận traceability và các lộ trình tối thiểu |
| Quy ước phiên bản còn câu “từ v3.0 ... bổ sung cho v2.0” | **Còn tồn tại** ở phần giới hạn/phần cuối | Viết changelog rõ và loại bỏ mô tả khiến v2.0/v3.x có vẻ là hai chuẩn đồng thời |
| Tên agent/model được gắn cứng vào một số Gate | **Còn tồn tại** | Chuẩn hóa role; lưu provider/model/version theo từng lần chạy; có fallback |
| Quy trình Devin chưa có preflight repo/CI/PR/secrets thành yêu cầu kiểm tra được | **Còn thiếu** | Thêm preflight và quy tắc quyền ghi/branch/PR |
| Danh mục nguồn còn Google Search wrapper và URL HTTP | **Còn tồn tại** | Quản lý theo ledger cấp từng nguồn, xác minh canonical URL và ghi trạng thái |

### 0.2. Kiểm kê URL của đúng file v3.1

Kiểm kê tĩnh từ `P39_Phong_nghien_cuu_thuat_toan_moi_v3_1.md` cho kết quả:

| Chỉ số | Số lượng | Cách hiểu |
|---|---:|---|
| URL được nhận diện trong văn bản | **298** | Lượt xuất hiện URL, không phải số nguồn duy nhất |
| URL dạng `google.com/search?q=...` | **91** | Discovery wrapper; không phải URL trích dẫn cuối |
| URL dùng HTTP | **1** | Cần thay bằng nguồn chính thức/hợp pháp hoặc ghi nhận chưa xử lý |

Đây là phép đếm chuỗi trong file, **không** phải kiểm tra kết nối mạng. Không thể từ đó kết luận link sống/chết, metadata đúng/sai hoặc nội dung đích có hỗ trợ claim hay không. Devin phải chạy audit cấp từng reference và lưu ngày kiểm tra. Không được tuyên bố “đã xác minh 298 nguồn” dựa trên số đếm này.

### 0.3. Phạm vi sửa

Phụ lục này xử lý chuẩn vận hành P39+ và cách Devin/Claude/Gemini/Grok phối hợp. Nó không sửa nội dung thuật toán trong P00–P38, không thay đổi `vi/tool.py`, không tự xác nhận novelty của bất kỳ bài P39–P52 nào và không tuyên bố bài nào đạt chuẩn xuất bản.

---

## 1. Thứ tự ưu tiên và quy tắc nguồn sự thật

Khi các tài liệu hoặc prompt xung đột, áp dụng thứ tự:

1. Liêm chính học thuật, sự thật của bằng chứng, quyền dữ liệu, bảo mật và các giới hạn an toàn.
2. Quyết định phạm vi mới nhất được Research Lead ghi trong issue/PR/task cụ thể.
3. **P39+ v3.2 tích hợp** sau khi được Research Lead chấp thuận; phụ lục này là bản vá hướng tới v3.2.
4. Danh mục bài và chuẩn nội dung Track A/B còn hiệu lực trong đặc tả P39+ đã hợp nhất.
5. Prompt theo vai trò (Devin authoring, Claude review, Gemini literature, Grok adversarial).
6. Tùy chọn tốc độ, công cụ hoặc phong cách của từng agent.

### 1.1. Một chuẩn sau khi tích hợp

Khi Devin hoàn tất việc tích hợp và Research Lead chấp thuận bản v3.2:

- Mục 10.2 cũ được đánh dấu `DEPRECATED — replaced by Metadata Schema v3.2`; không để hai schema chạy song song.
- Schema cũ tại Mục 19 được thay bằng hoặc trỏ duy nhất tới Schema v3.2.
- Bảng maturity Mục 6.4 được thay bằng quy tắc readiness dẫn xuất tại Mục 5 của phụ lục này.
- RACI Mục 5.2 cũ được thay bằng RACI G0–G7.
- Mục 17.1 là danh sách Gate chuẩn duy nhất; các tham chiếu Gate 0–5 cũ phải được migration hoặc ghi rõ là lịch sử.
- Enum cũ chỉ được giữ trong bảng migration, không được dùng trong metadata mới, prompt mới hoặc CI.

### 1.2. Changelog cần thể hiện

Không tự bịa ngày phát hành các phiên bản cũ. Devin phải tạo bảng lịch sử theo dữ liệu git/file thực tế:

| Phiên bản | Vai trò lịch sử | Yêu cầu ghi nhận |
|---|---|---|
| v1 | Khung nội dung ban đầu P39–P52 | Ghi phạm vi catalogue và các thiếu sót được xác định trong tài liệu |
| v2.0 | Bổ sung trục nghiên cứu, pipeline, vai trò và catalogue mở rộng | Trích đúng commit/ngày nếu tìm được; nếu không, ghi `date_unknown` |
| v3.0 | Bổ sung hiệu chỉnh học thuật và bằng chứng | Chỉ mô tả điều có trong diff/log, không suy diễn |
| v3.1 | Bổ sung giao thức Devin–Claude | Nêu thay đổi so với v3.0 theo diff thực tế |
| v3.2 | Hợp nhất schema, Gate/RACI, migration, validator, source ledger và repo preflight | Chỉ đánh dấu `approved` sau khi test và review hoàn tất |

---

## 2. Metadata Schema v3.2 — chuẩn duy nhất

### 2.1. Quy tắc thiết kế

- Tên trường và enum dùng `snake_case` chữ thường.
- `track` chỉ nhận `icpc | research | both`.
- `contribution_class` mô tả **loại đóng góp**, không mô tả mức trưởng thành.
- `contribution_maturity` mô tả **mức bằng chứng/kiểm tra**, không mô tả loại đóng góp.
- `novelty_status` chỉ mô tả tình trạng đánh giá tính mới; đánh giá độc lập được lưu riêng.
- `development_stage`, `validation_stage`, `review_verdict` và `venue_decision` là bốn chiều khác nhau.
- `rubric.score_0_100` không thể ghi đè Gate. Một Gate `fail` hoặc `blocked` ngăn release dù điểm cao.
- `not_applicable` luôn phải kèm lý do. `null` chỉ có nghĩa là chưa có giá trị; không dùng `null`, `false`, `pending` và `not_applicable` thay thế nhau.
- Không giữ song song các field cũ như `review_status`, `rubric_score` ở root, `hard_gate_status` ở root, `reproducibility_level` ở root hoặc `ai_roles_used` ở root.

### 2.2. Enum chuẩn

| Trường | Enum chuẩn | Ý nghĩa / giới hạn |
|---|---|---|
| `track` | `icpc`, `research`, `both` | `both` nghĩa là bài phải tách rõ phần giáo dục và phần nghiên cứu; không phải alias tùy ý |
| `study_type.primary` | `theory`, `algorithm_design`, `empirical`, `systems`, `learning_based`, `survey_synthesis`, `application` | Chọn một loại chính; `secondary` có thể chứa các loại phụ |
| `content_origin` | `established`, `synthesis`, `candidate`, `mixed` | Ở cấp article có thể dùng `mixed`; ở cấp claim chỉ dùng `established`, `synthesis` hoặc `candidate` |
| `contribution_class` | `not_applicable`, `theoretical_result`, `algorithmic_method`, `empirical_improvement`, `engineering_contribution`, `synthesis`, `replication`, `negative_result`, `educational_reference` | `not_applicable` cần `contribution_class_reason`; không dùng `none`, `new_idea`, `known_variant` làm enum mới |
| `contribution_maturity` | `not_applicable`, `idea`, `supported`, `technically_checked`, `independently_assessed` | `not_applicable` cần `contribution_maturity_reason`; `independently_assessed` phải nêu reviewer/đơn vị và scope; AI khác vai trò vẫn không tự động là độc lập học thuật |
| `novelty.status` | `not_applicable`, `unassessed`, `candidate`, `partially_supported`, `supported_within_scope`, `not_novel`, `contested` | `not_applicable` cần `not_applicable_reason`; `supported_within_scope` chỉ có nghĩa được hỗ trợ trong phạm vi search/protocol đã ghi, không phải chứng minh tuyệt đối chưa từng tồn tại |
| `novelty.review_level` | `not_started`, `ai_internal`, `human_independent` | Không gộp level review vào `novelty.status` |
| `development_stage` | `idea`, `draft`, `prototype`, `complete_draft`, `archived` | Tiến độ phát triển |
| `validation_stage` | `not_assessed`, `partially_checked`, `technically_checked`, `independently_checked`, `independently_reproduced` | Chất lượng kiểm tra; `reproduced` chỉ dùng khi thực sự có tái lập độc lập |
| `review_verdict` | `not_reviewed`, `major_revision`, `minor_revision`, `accepted_for_internal_release`, `rejected` | Verdict nội bộ, không phải quyết định của venue |
| `venue_decision` | `not_submitted`, `submitted`, `under_review`, `accepted`, `rejected`, `withdrawn` | Chỉ ghi khi có submission/decision thực tế và nêu venue |
| `claim.type` | `definitional`, `theoretical`, `empirical`, `interpretive`, `engineering` | Loại claim quyết định evidence cần có |
| `claim.status` | `unverified`, `supported`, `disputed`, `withdrawn` | Trạng thái claim, không phải verdict toàn bài |
| `gate.status` | `pending`, `pass`, `fail`, `blocked`, `not_applicable` | `not_applicable` bắt buộc có lý do |
| `reference.status` | `unverified`, `metadata_verified`, `content_verified`, `rejected` | `content_verified` yêu cầu đã kiểm tra nội dung nguồn đối với cách bài sử dụng nó |
| `reference.version_status` | `preprint_only`, `published_version`, `preprint_and_published_linked`, `official_current_version`, `not_applicable`, `unknown` | Không đếm preprint và published version là hai công trình độc lập |
| `reproducibility.level` | `not_applicable`, `not_assessed`, `partial`, `runnable`, `independently_reproduced` | Phải có lý do nếu `not_applicable` |

### 2.3. Metadata YAML mẫu chuẩn

Ví dụ sau là mẫu minh họa cấu trúc, không phải bài P41.03 đã được xác minh. Devin phải bổ sung schema validator và điều kiện chéo trước khi coi mẫu là hợp lệ trong repository.

```yaml
schema_version: "3.2"
article_id: "P41.03" # pattern hiện hành: ^P(3[9]|4[0-9]|5[0-2])\.[0-9]{2}$
chapter_id: "P41"   # pattern hiện hành: ^P(3[9]|4[0-9]|5[0-2])$
title:
  vi: "Đường đi ngắn nhất động và truy vấn khoảng cách"
  en: "Dynamic Shortest Paths and Distance Queries"
track: "research" # icpc | research | both
study_type:
  primary: "theory"
  secondary: []
content_origin: "established" # established | synthesis | candidate
contribution_class: "not_applicable"
contribution_class_reason: "Bài tham khảo tổng hợp, không tuyên bố đóng góp nghiên cứu nguyên bản."
contribution_maturity: "not_applicable"
contribution_maturity_reason: "Bài tham khảo, không có đóng góp nghiên cứu nguyên bản cần đánh giá maturity."
novelty:
  status: "not_applicable"
  not_applicable_reason: "Bài không đưa ra claim về tính mới."
  review_level: "not_started"
  assessment_scope: null
  protocol_path: null
  last_search_date: null
lifecycle:
  development_stage: "draft"
  validation_stage: "not_assessed"
  review_verdict: "not_reviewed"
  venue_decision: "not_submitted"
rubric:
  profile: "track_b"
  score_0_100: null
  applicable_weight_total: null
  hard_gate_rollup: "pending"
  gates:
    - gate_id: "G0"
      status: "pending"
      not_applicable_reason: null
      owner_role: "research_architect"
      approver_role: "research_lead"
      claim_ids: []
      evidence_paths: []
      reviewer: null
      reviewed_at: null
claims:
  - claim_id: "C1"
    type: "theoretical"
    content_origin: "established" # established | synthesis | candidate
    statement: "[Phát biểu claim chính xác]"
    assumptions: []
    evidence_paths: ["proof/main_theorem.md"]
    status: "unverified"
literature:
  method: "targeted_review"
  protocol_path: "literature/literature_protocol.md"
  matrix_path: "literature/literature_matrix.csv"
  last_search_date: null
  sources: []
problem:
  model: "Word-RAM"
  input_domain: "[Miền đầu vào]"
  objective: "[Mục tiêu]"
  assumptions: []
  adversary_model: "not_applicable"
proof:
  applicability: true
  status: "not_started" # not_started | draft | checked | formalized
  not_applicable_reason: null
  artifact_paths: ["proof/main_theorem.md"]
  checked_by: []
experiments:
  applicable: false
  not_applicable_reason: "Bài lý thuyết thuần túy; không đưa ra claim hiệu năng thực nghiệm."
  protocol_path: null
  dataset_manifest: null
  baseline_commit_ids: []
  raw_results_path: null
  analysis_script: null
reproducibility:
  level: "not_applicable"
  not_applicable_reason: "Không có claim thực nghiệm hoặc artifact tính toán cần tái lập."
  environment: null
  seed_policy: null
  artifact_doi: null
repo:
  repository: "noname254014/cp-algorithms-vi-by-chat"
  article_path: "research/P41.03-dynamic-shortest-paths/"
  branch: null
  commit_sha: null
ai_use:
  roles_used: []
  runs: []
  log_path: "ai_use_log.md"
review:
  reviewer_reports: []
  unresolved_objections: []
human_approver: null
audit:
  created_at: "YYYY-MM-DD"
  updated_at: "YYYY-MM-DD"
  schema_validated: false
```

### 2.4. Trường nguồn tham khảo phải có cấu trúc

Mỗi phần tử trong `literature.sources` phải giữ tối thiểu:

```yaml
- citation_key: "author_year_shorttitle"
  work_id: "stable-work-identifier"
  title: "Exact title"
  authors: ["Author One", "Author Two"]
  year: 2024
  source_type: "peer_reviewed_article" # peer_reviewed_article | preprint | book | official_docs | dataset | software | standard | other
  canonical_url: "https://doi.org/..."
  discovery_url: null
  doi: "10.xxxx/xxxxx"
  arxiv_id: null
  version_status: "published_version"
  status: "metadata_verified"
  verification_scope: "metadata" # metadata | content | metadata_and_content
  verified_by: "Gemini / human reviewer"
  checked_at: "YYYY-MM-DD"
  source_role: "foundational" # foundational | closest_prior_work | survey | implementation | dataset | other
  notes: null
```

Không được bịa `work_id`, DOI, tác giả, venue hoặc ngày. `canonical_url` phải là trang DOI/publisher/arXiv/official project phù hợp; `discovery_url` chỉ lưu truy vấn hỗ trợ tìm kiếm, không được xuất hiện như citation cuối. Một bài preprint và bài journal thuộc cùng `work_id` khi là cùng công trình; phải liên kết phiên bản.

### 2.5. Chuẩn JSON Schema và validator

Đây là yêu cầu triển khai bắt buộc trong bản hợp nhất, không phải tuyên bố validator đã tồn tại:

- Tạo `schemas/article.schema.json` dùng **JSON Schema Draft 2020-12**. Trong phạm vi catalogue hiện tại, `article_id` phải khớp `^P(3[9]|4[0-9]|5[0-2])\.[0-9]{2}$`, `chapter_id` phải khớp `^P(3[9]|4[0-9]|5[0-2])$`; validator tùy chỉnh phải kiểm tra `chapter_id` là tiền tố chương của `article_id`. Khi mở rộng catalogue ra P53+, cập nhật pattern có kiểm soát bằng changelog/schema version.
- Tạo validator YAML→JSON Schema tại `scripts/validate_research_metadata.py` hoặc theo layout repo phù hợp.
- Khóa phiên bản dependency (ví dụ PyYAML và `jsonschema`) trong file dependency riêng hoặc manifest hiện dùng.
- Thêm positive/negative tests cho: required fields; enum; date format; `article_id`/`chapter_id`; duplicate IDs; `not_applicable` có lý do; trạng thái novelty; gate rollup; quan hệ phụ thuộc theo `study_type`; claim evidence paths; cấm field deprecated.
- Dùng custom validation bổ sung cho quy tắc liên trường JSON Schema khó diễn đạt, như `chapter_id` phải khớp tiền tố `article_id`, `claim_id` duy nhất trong bài, và `not_applicable` phải có lý do.
- CI phải validate metadata của mọi bài P39+ đã đưa vào phạm vi quản lý. Không thay đổi pipeline dịch P00–P38 nếu không được phép.
- Schema phải từ chối các field lỗi thời: `review_status`, `rubric_score` ở root, `hard_gate_status` ở root, `reproducibility_level` ở root và `ai_roles_used` ở root.

Mẫu YAML ở Mục 2.3 cần được kiểm tra thành positive fixture. Thêm ít nhất một negative fixture cho từng nhóm lỗi chính. Kết quả CI phải hiển thị đường dẫn file và field sai.

---

## 3. Một hệ Gate duy nhất: G0–G7

### 3.1. Danh sách Gate chuẩn

| Gate | Mục tiêu | Đầu ra/evidence bắt buộc | Responsible (R) | Accountable (A) | Điều kiện qua |
|---|---|---|---|---|---|
| **G0 — Problem & Scope** | Xác định bài toán, track, study type và biên phạm vi | `problem_statement.md`, scope, model, assumptions, RQ nếu có | Research Architect | Research Lead | Bài toán đủ rõ để biết claim nào được đánh giá |
| **G1 — Prior Work & Sources** | Định vị kết quả hiện có và kiểm soát nguồn | `literature_protocol.md`, `literature_matrix.csv`, closest-prior-work, reference ledger | Literature Researcher | Research Lead | Nguồn chủ chốt được kiểm tra ở mức phù hợp; phạm vi tìm kiếm minh bạch |
| **G2 — Claims & Design** | Xác định claim, contribution và phương pháp kiểm tra/bác bỏ | `claim_evidence_matrix.md`, hypotheses, baseline/falsification plan khi áp dụng | Research Architect + Technical Author | Research Lead | Mỗi claim quan trọng có evidence dự kiến và điều kiện có thể bác bỏ |
| **G3 — Correctness** | Kiểm tra tính đúng của định nghĩa, thuật toán, theorem và implementation | Proof/checker/test/formal artifact theo claim; objections log | Technical Author + Proof Reviewer | Research Lead | Không còn lỗi correctness nghiêm trọng chưa xử lý trong claim đang giữ |
| **G4 — Evidence** | Kiểm tra bằng chứng lý thuyết/thực nghiệm/hệ thống | Proof evidence hoặc protocol, raw data, analysis, baseline, limitations tương ứng | Technical Author / Analyst | Research Lead | Evidence đúng loại, không cherry-pick và không vượt quá claim |
| **G5 — Reproducibility & Artifact** | Đảm bảo người khác có thể kiểm tra artifact trong phạm vi được công bố | README, environment, lockfile, scripts, data manifest, checksums, license | Artifact Maintainer / Devin | Research Lead | Các lệnh và artifact được kiểm tra theo mức tuyên bố; N/A có lý do |
| **G6 — Independent Review** | Phản biện không do chính tác giả tự xác nhận | Claude/Grok internal reports, response matrix và human expert report khi cần mức readiness cao | Human Expert Reviewer (khi yêu cầu); AI reviewers là advisory | Research Lead | Không còn critical objection; nêu rõ reviewer nào là AI/human và mức độc lập |
| **G7 — Release & Provenance** | Phát hành đúng phiên bản, quyền và trạng thái | tag/commit, license, citation, AI disclosure, metadata validation, release checklist | Release Owner | Research Lead | G0–G6 áp dụng đã pass; mọi N/A có lý do; không ghi sai trạng thái venue |

### 3.2. Trạng thái Gate và phép tổng hợp

Mỗi Gate dùng duy nhất một trong các trạng thái:

- `pending`: chưa có đủ bằng chứng để đánh giá.
- `pass`: evidence được kiểm tra và điều kiện Gate thỏa mãn.
- `fail`: evidence hiện có cho thấy điều kiện không thỏa mãn hoặc claim bị bác bỏ.
- `blocked`: chưa thể đánh giá vì thiếu đầu vào/quyền truy cập/phụ thuộc bên ngoài; không đồng nghĩa đã chứng minh sai.
- `not_applicable`: Gate không áp dụng với bài/claim cụ thể; bắt buộc ghi `not_applicable_reason`.

Quy tắc roll-up:

1. Nếu có ít nhất một Gate `fail` → `hard_gate_rollup: fail`.
2. Nếu không có `fail` nhưng có ít nhất một `blocked` → `blocked`.
3. Nếu không có `fail/blocked` nhưng còn `pending` → `pending`.
4. Nếu mọi Gate áp dụng đều `pass`, các Gate còn lại đều `not_applicable` có lý do → `pass`.
5. `fail` hoặc `blocked` ngăn G7 release nhưng **không tự động** đặt `review_verdict: rejected`.
6. Gate có thể mở lại khi có literature, proof, code hoặc evidence mới. Phải lưu lịch sử thay đổi và lý do.

### 3.3. RACI mở rộng theo G0–G7

Các cột biểu diễn **vai trò**, không đóng đinh theo tên nhà cung cấp/model. Mỗi hàng có đúng một `A`.

| Gate | Architect | Literature Researcher | Technical Author / Devin | Proof Reviewer / Claude | Adversarial Reviewer / Grok | Human Expert | Research Lead | Release Owner |
|---|---|---|---|---|---|---|---|---|
| G0 | R | C | I | C | C | C | **A** | I |
| G1 | C | R | C | C | C | C | **A** | I |
| G2 | R | C | R | C | C | C | **A** | I |
| G3 | C | I | R | R | C | C | **A** | I |
| G4 | C | C | R | C | C | C | **A** | I |
| G5 | I | I | R | C | I | C | **A** | C |
| G6 | I | C | C | R (AI advisory) | R (AI advisory) | R (human review when required) | **A** | I |
| G7 | I | I | C | C | I | C | **A** | R |

G6 có thể có nhiều `R` vì đây là hoạt động gồm các report riêng; AI không được coi là reviewer độc lập với tác giả theo nghĩa con người. `Human Expert` phải là người không tham gia trực tiếp tạo claim đang review và phải khai báo xung đột lợi ích. Nếu không có human reviewer, ghi rõ giới hạn maturity và không tuyên bố `research_ready` theo chuẩn nội bộ tại phụ lục này.

### 3.4. Ánh xạ Gate 0–5 cũ sang G0–G7

| Tên cũ trong RACI v3.1 | Gate chuẩn v3.2 | Ghi chú migration |
|---|---|---|
| Gate 0 — Problem | G0 | Giữ nguyên mục tiêu, đổi mã |
| Gate 1 — Literature | G1 | Giữ nguyên, mở rộng kiểm tra version/canonical source |
| Gate 2 — Hypothesis / lower bound | G2 | Mở rộng thành claim & design; phần prior work vẫn ở G1 |
| Gate 3 — Correctness / proof / oracle | G3 | Tách rõ proof/test theo claim |
| Gate 4 — Benchmark / reproducibility | G4 + G5 | Tách chất lượng evidence khỏi đóng gói/tái lập artifact |
| Gate 5 — Novelty / publication decision | G1 + G2 + G6 + G7 | Novelty là G1/G2; independent review là G6; release là G7; không để một Gate gộp mọi quyết định |

Không giữ một bảng Gate 0–5 như hệ chạy song song sau khi migration hoàn tất.

---

## 4. Pipeline 22 bước: giữ nội dung, loại bỏ tính bắt buộc máy móc

### 4.1. Nguyên tắc

22 bước tại Mục 4 v3.1 là **catalogue hoạt động nghiên cứu**, không phải 22 output bắt buộc cho mọi bài. Một bài theory-only không cần dựng benchmark giả; một survey không cần oracle; một bài empirical không được thay protocol bằng một proof không liên quan. Mỗi task phải có một `validation_plan.md` chọn các hoạt động áp dụng.

Mỗi hoạt động được mô tả bằng cấu trúc:

`step_id → applies_when → input → output_artifact → gate_id → owner_role → DoD → abort_or_rework`

Nếu không áp dụng, ghi `not_applicable_reason`; không sinh file rỗng chỉ để đủ checklist. Mỗi artifact chỉ có một nguồn sự thật; không tạo ba test log trùng nội dung ở các bước 12–14.

### 4.2. Ma trận traceability tổng quát

| Nhóm bước v3.1 | Gate | Artifact chuẩn | Điều kiện áp dụng |
|---|---|---|---|
| 1 — Problem definition | G0 | `problem_statement.md` | Mọi bài |
| 2–3 — Literature và taxonomy | G1 | `literature_protocol.md`, `literature_matrix.csv`, `references.bib` | Mọi bài có tuyên bố học thuật; mức độ review theo scope |
| 4–8 — Idea/hypothesis/model và red-team ban đầu | G2/G3 | `hypotheses.yaml`, `candidate_method.md`, `attack_cases.md` | Khi có phương pháp/giả thuyết được đề xuất |
| 9 — Oracle/checker | G3 | `validation_plan.md`, checker hoặc giải trình N/A | Khi có implementation hoặc claim cần kiểm tra máy |
| 10 — Formal reasoning/proof | G3 | `proof/` hoặc `proof.md` | Khi có claim correctness/theoretical guarantee; survey không tuyên bố định lý mới có thể N/A |
| 11–14 — Prototype và testing | G3/G5 | `src/`, `tests/`, `validation_report.md` | Khi có implementation; test layers được chọn theo rủi ro |
| 15–17 — Benchmark/baseline/ablation | G4 | `bench/protocol.md`, raw data, analysis script, ablation | Chỉ khi có claim hiệu năng hoặc so sánh thực nghiệm thích hợp |
| 18 — Complexity analysis | G3/G4 | `complexity_analysis.md` | Khi claim có độ phức tạp; scaling chỉ bổ trợ, không thay proof |
| 19 — Novelty reassessment | G1/G2 | `novelty_assessment.md` | Bắt buộc nếu bài tuyên bố đóng góp mới; nếu không, ghi N/A |
| 20 — Writing | G5 | `article.md`, `metadata.yaml`, `claim_evidence_matrix.md`, `CLAUDE_REVIEW_BRIEF.md` | Mọi bài |
| 21 — Review | G6 | `reviews/`, `response_matrix.md` | Mọi bài trước release nội bộ; mức human review tùy readiness claim |
| 22 — Revision/release | G7 | release checklist, tag, provenance, license | Chỉ khi Research Lead phê duyệt release |

### 4.3. Lộ trình tối thiểu theo study type

| Study type | Bắt buộc tối thiểu | Chỉ bắt buộc khi có claim tương ứng | Thường không áp dụng nếu không có claim liên quan |
|---|---|---|---|
| `theory` | G0–G3, literature, formal proof/derivation, complexity model, limitations | Formal proof assistant, computational checker | Benchmark, dataset, ablation |
| `algorithm_design` | G0–G3, algorithm specification, proof obligations, complexity, implementation validation nếu có code | Oracle, differential tests, formal verification, benchmark | Benchmark/ablation nếu không có performance claim |
| `empirical` | G0–G2, protocol, dataset provenance, baseline, raw results, statistical analysis, limitations | Ablation, power analysis, robustness tests, independent rerun | Formal theorem proof nếu không có claim lý thuyết |
| `systems` | G0–G2, architecture, implementation, workload, baselines, environment, failure/operational analysis | Security/privacy review, load test, fault injection, energy/latency metrics | Proof hình thức nếu không có claim correctness hình thức |
| `learning_based` | G0–G2, dataset split, leakage controls, training/evaluation protocol, baselines, seeds/config, raw results | Ablation, uncertainty, OOD tests, compute budget, sensitivity | Theorem proof nếu không tuyên bố guarantee lý thuyết |
| `survey_synthesis` | G0–G2, search/screening protocol, inclusion/exclusion, literature matrix, synthesis method, limitations | PRISMA flow, quality appraisal, meta-analysis khi phù hợp | Oracle, implementation benchmark, algorithm proof mới |
| `application` | G0–G2, application context, stakeholder/data provenance, evaluation criteria, threats to external validity | Safety, privacy, deployment, cost, robustness, field evaluation | Benchmark algorithm tổng quát nếu không phải claim của bài |

Đây là lộ trình tối thiểu, không phải giấy phép bỏ bằng chứng cần thiết. Một claim cụ thể có thể làm phát sinh nghĩa vụ ngoài bảng.

---

## 5. Score, Gate, readiness và venue decision phải tách biệt

### 5.1. Công thức rubric khi có tiêu chí N/A

- Điểm từng tiêu chí: `0..4`.
- Trọng số lấy từ profile Track A hoặc Track B trong đặc tả chính.
- Tiêu chí N/A chỉ được loại khỏi mẫu số khi có `not_applicable_reason` và người duyệt chấp thuận.
- Công thức chuẩn hóa:

\[
Score = 100 \times \frac{\sum_{i \in A} (s_i/4)w_i}{\sum_{i \in A} w_i}
\]

Trong đó `A` là tập tiêu chí áp dụng, `s_i` là điểm 0–4, `w_i` là trọng số gốc. Phải báo `applicable_weight_total = Σw_i`; nếu tổng trọng số áp dụng bằng 0 thì không tính score (`null`). Không so sánh score giữa hai profile khác nhau nếu không kèm profile và trọng số áp dụng.

### 5.2. Không dùng điểm tổng để quyết định verdict

- `rubric.score_0_100` là công cụ sắp thứ tự cải thiện, không phải xác suất được xuất bản.
- `rubric.hard_gate_rollup` điều khiển việc có được đi tiếp tới G7 hay không.
- `lifecycle.review_verdict` là kết luận review nội bộ.
- `lifecycle.venue_decision` chỉ ghi nhận quyết định thực tế của venue.
- Không chuyển trạng thái chỉ dựa vào ngưỡng điểm; không tự động chuyển `fail` thành `rejected`.

### 5.3. Readiness label là kết quả dẫn xuất, không phải field thay thế

Sau khi hợp nhất, không lưu `review_status`, `research_ready` hoặc `publication_candidate` như enum cạnh các lifecycle field. Nếu cần nhãn dễ đọc, tạo `derived_readiness` trong báo cáo, kèm lý do:

| Nhãn nội bộ có thể báo cáo | Điều kiện tối thiểu |
|---|---|
| `draft` | Bản thảo chưa qua đầy đủ G0–G5 |
| `internal_review` | Đã sẵn sàng cho review nội bộ; chưa hàm ý các Gate đã pass |
| `technically_checked` | Các Gate áp dụng G0–G5 pass; evidence tương ứng đã được kiểm tra; không còn lỗi critical chưa giải quyết |
| `research_ready` | G0–G6 áp dụng pass; có human expert review phù hợp; tác giả xử lý objections; artifact/reproducibility đáp ứng claim |
| `submission_candidate` | Các yêu cầu nội bộ trên đã đạt, G7 được Research Lead chấp thuận và venue fit/ethics/artifact requirements đã được kiểm tra |

`submission_candidate` **không** có nghĩa venue đã nhận bài. `venue_decision: accepted` chỉ ghi sau thông báo chấp nhận thật.

---

## 6. Quản lý nguồn và xử lý 91 discovery wrapper

### 6.1. Phân biệt loại URL

- **Canonical scholarly source:** DOI, publisher page, proceedings, journal page, arXiv landing page cho preprint, ISBN/publisher page cho sách.
- **Official project/documentation:** trang dự án/tài liệu chính thức; phù hợp cho software/tool/standard.
- **Discovery URL:** Google Scholar, Google Search, Semantic Scholar search query hoặc truy vấn database; chỉ dùng để tìm nguồn, không trích dẫn như bằng chứng.
- **Third-party copy:** bản sao PDF không rõ quyền; không ưu tiên nếu publisher/author copy hợp pháp có sẵn.

### 6.2. Quy trình bắt buộc cho từng reference

1. Trích xuất URL và citation label; tạo một dòng trong `references_audit.csv` hoặc ledger tương đương.
2. Ghi `canonical_url`, `discovery_url`, `source_type`, `work_id`, `version_status`, `status`, `verified_by`, `checked_at`.
3. Với Google wrapper: giải mã URL đích nếu đích rõ và kiểm tra đúng nội dung; nếu không rõ, thực hiện tìm kiếm mới. Không tự đoán canonical URL từ title.
4. Với URL HTTP: tìm publisher/official/legal alternative. Nếu không xác minh được, đánh dấu `unverified`/`rejected` và không dùng làm citation cuối.
5. Mở nguồn và xác nhận nội dung thực sự hỗ trợ mệnh đề; metadata đúng không đồng nghĩa content đã kiểm tra.
6. Liên kết preprint và published version theo `work_id`; không tính là hai công trình độc lập.
7. Ghi `checked_at` theo ngày thực hiện. Không ghi trạng thái `content_verified` nếu chỉ kiểm tra tiêu đề/DOI.

### 6.3. DoD vệ sinh nguồn

- Không còn Google Search/Scholar wrapper ở vị trí bibliography/citation cuối.
- Các discovery link chưa xử lý được tách sang `discovery_backlog.md`/CSV và được gắn nhãn rõ; không xuất hiện như nguồn đã xác minh.
- Không còn URL HTTP làm nguồn cuối nếu chưa có phê duyệt ngoại lệ có lý do.
- 100% nguồn được trích trong bài có citation key và metadata tối thiểu; mức xác minh được khai báo đúng.
- Mọi claim trọng yếu có ít nhất một evidence reference cụ thể hoặc ghi rõ chưa được hỗ trợ.

Không yêu cầu phải xác minh cả 298 lượt URL bằng tay nếu có duplicates: phải deduplicate theo công trình/URL canonical, nhưng lưu đủ ánh xạ để không làm mất provenance.

---

## 7. Multi-Agent: role-first, model-second

### 7.1. Vai trò chuẩn

| `agent_role` | Vai trò chính | Quyền hạn / giới hạn |
|---|---|---|
| `research_architect` | Xác định mô hình, scope, claim và cấu trúc bài | Không tự duyệt claim do chính mình tạo |
| `literature_researcher` | Tìm kiếm, xác minh nguồn và closest prior work | Không tuyên bố tuyệt đối về novelty |
| `technical_author` | Viết bài, code, test, artifacts; thường do Devin thực hiện | Không tự cấp PASS hoặc tự nâng novelty |
| `proof_reviewer` | Kiểm tra theorem/proof/complexity; thường do Claude đảm nhiệm | Phải mở proof gốc; không duyệt chỉ từ brief |
| `adversarial_reviewer` | Tìm phản ví dụ và phá giả định | Mọi objection phải gắn claim và cách tái tạo |
| `human_expert_reviewer` | Review chuyên môn độc lập | Khai báo chuyên môn và conflict of interest |
| `research_lead` | Quyết định phạm vi, gate, readiness và release | Chịu trách nhiệm cuối, không dùng điểm để bỏ Gate |
| `release_owner` | Quản lý tag, metadata, provenance và release | Không tự thay đổi trạng thái học thuật |

### 7.2. Lưu thông tin model theo lần chạy

Tên như Devin, Claude Sonnet 5.6, Gemini hay Grok là cấu hình triển khai tại một thời điểm, không phải ontology cố định của hệ thống. Mỗi agent run nên lưu:

```yaml
run_id: "P41.03-run-2026-01"
agent_role: "proof_reviewer"
provider: "Anthropic"
model_name: "Claude Sonnet 5.6"
model_id: "exact-id-if-exposed"
model_version: "provider-reported-version-or-unknown"
run_date: "YYYY-MM-DD"
input_commit: "<exact-git-sha>"
configuration: "<relevant settings; omit secrets>"
output_artifact: "reviews/claude_review_v1.md"
```

Không bịa model ID/version nếu giao diện không cung cấp; dùng `unknown`/`not_exposed`. Không ghi API keys, tokens, secrets, hoặc dữ liệu nhạy cảm. Khi model không sẵn có, thay bằng agent khác cùng role và ghi nhận; không mặc định thay thế là tương đương chất lượng.

### 7.3. Độc lập và conflict of interest

- Một agent không thể xác nhận độc lập claim mà chính nó là tác giả duy nhất.
- Hai agent AI khác nhà cung cấp vẫn là phản biện nội bộ, không tương đương peer review của con người.
- Human reviewer phải khai báo quan hệ tác giả, lợi ích tài chính, đồng tác giả, cùng dự án hoặc xung đột chuyên môn đáng kể.
- Reviewer human cần đủ chuyên môn với claim trọng yếu; nếu không có, trạng thái phải `blocked` cho readiness tier yêu cầu review chuyên gia.
- Lưu reviewer report, response matrix, issue đóng/mở và bất đồng thiểu số.

---

## 8. Repository preflight và cơ chế không phá vỡ P00–P38

Trước mọi sửa đổi, Devin phải kiểm tra và ghi lại:

```bash
git status --short --branch
git branch --show-current
git rev-parse HEAD
git diff --stat
git diff --name-only
```

Yêu cầu vận hành:

1. Xác định repo root thật và trạng thái working tree; không giả định thư mục ví dụ trong tài liệu đang tồn tại.
2. Tạo branch task riêng theo quy ước dự án; không làm việc trực tiếp trên `main` nếu không được chỉ định.
3. Kiểm tra quyền đọc/ghi, quy tắc PR và các CI workflow hiện hữu trước khi thay đổi.
4. Không in hoặc commit secrets; kiểm tra `.env`, tokens, credentials và logs trước khi đóng gói.
5. Không chỉnh sửa, đổi tên, di chuyển hoặc xóa `P00–P38`; **không sửa `vi/tool.py`**.
6. Chỉ tạo thư mục mới trong `research/`, `schemas/`, `scripts/`, `.github/workflows/` sau khi kiểm tra không xung đột cấu trúc hiện có.
7. Sau khi sửa, chạy `git diff --check`, kiểm tra danh sách file thay đổi và chứng minh phạm vi không chứa vùng cấm.
8. Không merge vào main. Tạo PR hoặc bàn giao branch/commit tùy quyền; không push nếu environment/task không cấp quyền.

Nếu preflight phát hiện thay đổi người dùng chưa commit, không xóa/stash/reset chúng. Dừng thao tác ghi đè và chọn branch/working tree an toàn hoặc báo blocker.

---

## 9. Traceability và cấu trúc hồ sơ chuẩn

Mọi bài P39+ cần tối thiểu các file áp dụng:

```text
research/PXX.YY-short-topic/
├── README.md
├── article.md
├── metadata.yaml
├── CLAUDE_REVIEW_BRIEF.md
├── article_plan.md
├── validation_plan.md
├── literature/
│   ├── literature_protocol.md
│   ├── literature_matrix.csv
│   ├── closest_prior_work.md
│   └── discovery_backlog.md
├── references.bib
├── claim_evidence_matrix.md
├── author_self_audit.md
├── ai_use_log.md
├── proof/                 # khi claim cần proof
├── src/                   # khi có implementation
├── tests/                 # khi có implementation/testable properties
├── bench/                 # khi có claim thực nghiệm
└── reviews/
    ├── claude_review_v1.md
    ├── adversarial_review_v1.md
    ├── response_matrix.md
    └── decision_log.md
```

Không bắt buộc tạo file/thư mục rỗng. `README.md` phải nói rõ artifact nào không áp dụng và lý do.

Traceability bắt buộc:

`claim_id → evidence_paths → reference/artifact version → gate_id → reviewer finding → response/closure → commit_sha`.

Một claim `supported` phải có bằng chứng thật ở đường dẫn tồn tại. Một đường dẫn chưa tồn tại hoặc commit không khớp không được coi là evidence.

---

## 10. Chương trình migration P0/P1/P2

### P0 — Chặn mâu thuẫn trước khi tiếp tục dùng chuẩn

| ID | Công việc | DoD |
|---|---|---|
| P0-01 | Chốt v3.2 và changelog | Một header/version/status; các câu tham chiếu v2.0 được phân loại historical hoặc sửa; không còn hai chuẩn ngang hàng |
| P0-02 | Hợp nhất metadata | Chỉ một Schema v3.2; enum/required/nullability rõ; field cũ bị đánh dấu deprecated và không dùng trong prompt mới |
| P0-03 | Hợp nhất Gate/RACI | Chỉ G0–G7; mỗi Gate có owner/approver/evidence/DoD/state/rework; RACI bao phủ đủ G0–G7 |
| P0-04 | Sửa maturity và verdict | Tách development/validation/review/venue; điểm không ghi đè Gate; fail không tự biến thành rejected |
| P0-05 | Migration nguồn | Từng reference có status và canonical URL hoặc discovery backlog; không tuyên bố xác minh nếu chưa kiểm tra |
| P0-06 | Repo preflight | Branch, working tree, protected paths, permissions, CI và secrets đã được kiểm tra |

### P1 — Biến quy tắc thành cơ chế kiểm toán

| ID | Công việc | DoD |
|---|---|---|
| P1-01 | JSON Schema Draft 2020-12 | Schema parse hợp lệ; `metadata.yaml` mẫu pass |
| P1-02 | Validator + tests | Positive/negative tests pass; lỗi chỉ rõ field/path |
| P1-03 | CI | Mọi metadata P39+ trong scope được validate khi PR; không ảnh hưởng pipeline P00–P38 |
| P1-04 | Gate traceability | `gate_id`, artifact, owner, reviewer, decision được liên kết |
| P1-05 | Minimum paths | Có template `validation_plan.md` theo study type; N/A có lý do |
| P1-06 | Model/run log | Có role-first log, không lộ secrets; có fallback policy |

### P2 — Chất lượng nguồn và tự động hóa nâng cao

| ID | Công việc | DoD |
|---|---|---|
| P2-01 | Link audit | Deduplicate, canonicalize, ghi status và checked_at; có exceptions |
| P2-02 | Citation checker | Phát hiện key thiếu, DOI/metadata lệch, wrapper còn trong bibliography |
| P2-03 | Work-version deduplication | Preprint/published versions được liên kết theo `work_id` |
| P2-04 | Reproducibility manifest | Environment, commands, data provenance, license, seeds và checksums có cấu trúc |

P0 phải được hoàn tất trước khi tuyên bố P39+ specification `release_ready`. P1 là điều kiện để metadata được coi là machine-validated. P2 có thể có backlog rõ ràng, nhưng nguồn chưa xác minh không được dùng như verified citation.

---

## 11. Tiêu chí nghiệm thu bản P39+ v3.2 hợp nhất

- [ ] Header chỉ có một version và trạng thái.
- [ ] Có changelog v2.0 → v3.0 → v3.1 → v3.2 dựa trên lịch sử thực.
- [ ] Không còn schema metadata cũ chạy song song.
- [ ] Không còn `review_status` làm trường chuẩn.
- [ ] `contribution_class` và `contribution_maturity` được tách biệt.
- [ ] `novelty_status` dùng một enum duy nhất và không có `validated` mơ hồ.
- [ ] `track` dùng `icpc | research | both`.
- [ ] G0–G7 là hệ Gate duy nhất; RACI bao phủ tất cả.
- [ ] `fail`, `blocked`, `pending`, `not_applicable` có nghĩa riêng và được áp dụng nhất quán.
- [ ] Score, Gate, internal verdict, readiness và venue decision tách riêng.
- [ ] Có minimum paths theo `study_type` và traceability 22 bước.
- [ ] Có preflight repo và kiểm tra protected paths.
- [ ] Reference ledger phân biệt metadata/content verification; search wrappers không xuất hiện như citation cuối.
- [ ] JSON Schema Draft 2020-12 hợp lệ; validator và positive/negative tests chạy được.
- [ ] CI kiểm tra metadata mà không ảnh hưởng P00–P38.
- [ ] Devin writing prompt và Claude Core Brief trỏ tới cùng bản v3.2 và không dùng enum cũ.
- [ ] Tất cả kết luận test/URL/review phản ánh đúng thao tác đã chạy; không khai báo giả.

**Trạng thái chỉ được nâng lên `release_ready` khi Research Lead chấp thuận và toàn bộ P0 cùng các điều kiện machine validation bắt buộc đã pass.** Nếu còn việc P2, phải công bố backlog và không được quảng bá những nguồn chưa xác minh là nguồn đã kiểm chứng.

---

## 12. Chỉ dẫn sử dụng phụ lục

1. Đưa phụ lục này cùng ba tài liệu nền và file nhận xét cho Devin.
2. Chạy `PROMPT_DEVIN_BO_SUNG_HOP_NHAT_P39_V3_2.md` để Devin tích hợp sửa đổi thành bản P39+ v3.2, đồng bộ prompt Devin và Claude, đồng thời tạo validator/test/CI phù hợp.
3. Không yêu cầu Devin vừa migration chuẩn vừa viết một bài P39+ trong cùng task. Hoàn tất governance patch trước.
4. Gửi diff, changelog, schema, test logs và brief cập nhật cho Claude Sonnet 5.6 để review đúng các vùng thay đổi.
5. Chỉ sau khi Claude và Research Lead xử lý các issue P0 mới sử dụng prompt viết bài P39+ hiện hành.

