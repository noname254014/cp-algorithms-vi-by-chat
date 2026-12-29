# P39+ — Đặc tả học thuật và kỹ thuật cho hệ thống nghiên cứu và phát triển thuật toán mới

> **Loại tài liệu:** Tài liệu đặc tả học thuật và kỹ thuật (Academic & Engineering Specification) — nền móng cho toàn bộ chuỗi chương mở rộng `P39+`.  
> **Repository:** `noname254014/cp-algorithms-vi-by-chat`  
> **Phạm vi:** Tập mở rộng độc lập sau các gói dịch/biên tập `P00–P38` của dự án `cp-algorithms-vi-by-chat`.  
> **Phiên bản:** v3.2 (Hợp nhất metadata schema, hệ Gate G0–G7, RACI, migration, validator và source ledger; thay thế v3.1 sau khi được Research Lead chấp thuận).  
> **Trạng thái xác minh:** `internal_review` — bản hợp nhất chờ kiểm tra validator/test và phản biện. Không tuyên bố bất kỳ thuật toán mới, kết quả chưa công bố hoặc xếp hạng tạp chí Q1/Q2 nào khi chưa có bằng chứng kiểm chứng độc lập.
>
> **Changelog:**
>
> | Phiên bản | Vai trò | Ghi chú |
> |---|---|---|
> | v1 | Khung nội dung ban đầu P39–P52 | 85 đề mục, danh mục khung lý thuyết |
> | v2.0 | Bổ sung trục nghiên cứu, pipeline, vai trò, catalogue mở rộng (`P52.07`, `P52.08`) | Ngày phát hành: `date_unknown` (không có trong git log hiện có) |
> | v3.0 | Bổ sung hiệu chỉnh học thuật và bằng chứng (Track A/B, rubric, Hard Gates) | Ngày phát hành: `date_unknown` |
> | v3.1 | Bổ sung giao thức Devin authoring (§24–29) và Claude targeted review | `c52fc53` trên nhánh `devin/vi` là commit đưa file vào repo |
> | v3.2 | **Bản hợp nhất hiện hành (draft):** một metadata schema duy nhất, G0–G7 là hệ Gate duy nhất, RACI theo vai trò, tách `contribution_class`/`contribution_maturity`/`novelty`/`lifecycle`/`venue_decision`, rubric chuẩn hóa khi có N/A, pipeline 22 bước thành catalogue + minimum paths, source ledger và repo preflight | Thay thế các bảng/schema cũ; phần cũ chỉ còn trong bảng migration |

---

## Mục lục

1. [Kiểm toán toàn diện bản P39toP52.md v1](#1-kiểm-toán-toàn-diện-bản-p39top52md-v1)
2. [Kiến trúc hệ thống nghiên cứu hoàn chỉnh (5 trục A–E)](#2-kiến-trúc-hệ-thống-nghiên-cứu-hoàn-chỉnh-5-trục-ae)
3. [Chuẩn cấu trúc bài viết: Track A và Track B](#3-chuẩn-cấu-trúc-bài-viết-track-a-và-track-b)
4. [Quy trình phát hiện thuật toán mới (22 bước)](#4-quy-trình-phát-hiện-thuật-toán-mới-22-bước)
5. [Hệ thống điều phối Multi-Agent và cơ chế kiểm soát](#5-hệ-thống-điều-phối-multi-agent-và-cơ-chế-kiểm-soát)
6. [Hệ thống chấm điểm và kiểm định định lượng (Rubric & Hard Gates)](#6-hệ-thống-chấm-điểm-và-kiểm-định-định-lượng-rubric--hard-gates)
7. [Bản đồ và danh mục chi tiết các chương P39–P52](#7-bản-đồ-và-danh-mục-chi-tiết-các-chương-p39p52)
8. [Danh mục khung lý thuyết dùng xuyên chương](#8-danh-mục-khung-lý-thuyết-dùng-xuyên-chương)
9. [Tiêu chuẩn nguồn tham khảo và bảng nguồn nền tảng bổ sung](#9-tiêu-chuẩn-nguồn-tham-khảo-và-bảng-nguồn-nền-tảng-bổ-sung)
10. [Tính tương thích repository, Metadata Schema và bảng thuật ngữ](#10-tính-tương-thích-repository-metadata-schema-và-bảng-thuật-ngữ)
11. [Tự phản biện liên ngành và kiểm soát chất lượng](#11-tự-phản-biện-liên-ngành-và-kiểm-soát-chất-lượng)
12. [Hiệu chỉnh học thuật: loại hình nghiên cứu và nghĩa vụ chứng cứ](#12-hiệu-chỉnh-học-thuật-loại-hình-nghiên-cứu-và-nghĩa-vụ-chứng-cứ)
13. [Phương pháp tổng quan tài liệu và kiểm tra khoảng trống nghiên cứu](#13-phương-pháp-tổng-quan-tài-liệu-và-kiểm-tra-khoảng-trống-nghiên-cứu)
14. [Chuẩn thực nghiệm, thống kê và benchmark](#14-chuẩn-thực-nghiệm-thống-kê-và-benchmark)
15. [Kiểm chứng, kiểm thử và chứng nhận](#15-kiểm-chứng-kiểm-thử-và-chứng-nhận)
16. [Liêm chính học thuật, sử dụng AI và quản trị dữ liệu](#16-liêm-chính-học-thuật-sử-dụng-ai-và-quản-trị-dữ-liệu)
17. [Cổng kiểm định và quy trình ra quyết định](#17-cổng-kiểm-định-và-quy-trình-ra-quyết-định)
18. [Hiệu chỉnh rubric: điểm số chỉ là công cụ hỗ trợ quyết định](#18-hiệu-chỉnh-rubric-điểm-số-chỉ-là-công-cụ-hỗ-trợ-quyết-định)
19. [Metadata Schema học thuật v3](#19-metadata-schema-học-thuật-v3)
20. [Nguồn phương pháp luận bổ sung](#20-nguồn-phương-pháp-luận-bổ-sung)
21. [Checklist nghiệm thu học thuật trước khi giao Devin](#21-checklist-nghiệm-thu-học-thuật-trước-khi-giao-devin)
22. [Tuyên bố về phạm vi và giới hạn của P39+](#22-tuyên-bố-về-phạm-vi-và-giới-hạn-của-p39+)
23. [Chuẩn tham chiếu chất lượng học thuật cho P39+](#23-chuẩn-tham-chiếu-chất-lượng-học-thuật-cho-p39+)
24. [Giao thức sản xuất bài viết bằng Devin](#24-giao-thức-sản-xuất-bài-viết-bằng-devin-devin-authoring-protocol)
25. [Giao thức Claude đọc hiểu cốt lõi và phản biện theo mục tiêu](#25-giao-thức-claude-đọc-hiểu-cốt-lõi-và-phản-biện-theo-mục-tiêu)
26. [Cấu trúc hồ sơ một bài và giao thức phiên bản](#26-cấu-trúc-hồ-sơ-một-bài-và-giao-thức-phiên-bản)
27. [Handoff chuẩn: từ Devin sang Claude Sonnet 5.6](#27-handoff-chuẩn-từ-devin-sang-claude-sonnet-56)
28. [Nguyên tắc ưu tiên khi các quy tắc có vẻ xung đột](#28-nguyên-tắc-ưu-tiên-khi-các-quy-tắc-có-vẻ-xung-đột)
29. [Checklist nghiệm thu hệ thống vận hành Devin–Claude](#29-checklist-nghiệm-thu-hệ-thống-vận-hành-devinclaude)

---

## Quy ước và ranh giới cốt lõi

- Mã `P39`, `P40`, ..., `P52` là mã chương mở rộng; **không thay thế, không đánh số lại và không chỉnh sửa** các gói `P00–P38`.
- **Phân biệt ba loại nội dung trong toàn hệ thống `P39+`:**
  1. **Nguồn gốc kiến thức (Source-Backed Established Knowledge):** định lý, thuật toán, mô hình và kết quả đã công bố trong tài liệu học thuật có thể kiểm chứng.
  2. **Phần tổng hợp (Synthesis):** so sánh, taxonomy, sơ đồ quy giảm, phân tích kết nối giữa các công trình do dự án biên soạn (phải ghi nguồn thành phần).
  3. **Đề xuất mới (Candidate Proposal / Original Claim):** giả thuyết, biến thể, cải tiến hoặc thuật toán do dự án đề xuất — bắt buộc gắn `novelty.status: candidate` (và `novelty.review_level: not_started`) cho đến khi hoàn tất kiểm chứng độc lập.
- **Nguyên tắc chống ngộ nhận:** Không đồng nhất một ý tưởng mới với một đóng góp khoa học. Mọi nhãn “thuật toán mới”, “chưa từng công bố”, “đã xác minh” hay hạng tạp chí (`Q1/Q2`) chỉ được phép sử dụng khi có bằng chứng truy xuất được và xác nhận từ reviewer độc lập.
- Các liên kết dạng `google.com/search?q=...` / `scholar.google.com/scholar?q=...` được coi là **cổng tra cứu tạm thời (discovery link)**, đánh dấu `*(discovery)*`, **không** được dùng làm trích dẫn học thuật cuối cùng trong bài viết chính thức. Canonical replacement và trạng thái kiểm kê tại `P39_V3_2_REFERENCE_AUDIT.md`.

---

## 1. Kiểm toán bản khung P39toP52.md v1 và nguyên tắc hiệu chỉnh

Bản khung v1 dài 834 dòng (~7.000 từ), xây dựng tốt khung mục lục P39–P52 với 85 đề mục cơ bản, danh mục khung lý thuyết dùng xuyên chương và nguyên tắc tách biệt `P00–P38` khỏi `P39+`. Dưới đây là kết quả kiểm toán trước khi nâng cấp lên v2.0:

| Hạng mục kiểm toán | Đánh giá bản v1 | Hạn chế / Lỗ hổng chính | Hành động trong v2.0 |
|---|---|---|---|
| **Cấu trúc chương & mục** | Tốt, logic từ nền tảng (P39) → cận dưới (P40) → đồ thị/DS/DP/chuỗi/hình học (P41–P46) → ngẫu nhiên/online/song song/đại số/SAT (P47–P51) → AI (P52). | Thiếu toàn bộ lớp đặc tả vận hành: chuẩn bài viết Track A/B, pipeline nghiên cứu, hệ thống Multi-Agent, rubric chấm điểm, bảng thuật ngữ. | **Giữ nguyên** P39–P52, bổ sung đầy đủ các mục đặc tả 1–6 và 9–11. |
| **Phạm vi kiến thức (5 trục A–E)** | Phủ tốt nền tảng thuật toán cổ điển, đồ thị động, cấu trúc dữ liệu, DP, chuỗi, hình học, streaming, online, song song, đại số, SAT/SMT. | Thiếu hoặc quá mỏng ở: **Information Theory**, **Distributed Algorithms**, **Quantum Algorithms**, **Neural Algorithmic Reasoning**, **AI-guided Theorem Proving**, **Test-Time Search**, **Hybrid Symbolic-Neural**, và **toàn bộ trục nghiên cứu liên ngành (E)**. | Bổ sung kiến trúc 5 trục A–E, ánh xạ vào P39–P52 và định nghĩa nhánh mở rộng `P53–P56` (dự kiến, không ép gộp). Thêm `P52.07` và `P52.08`. |
| **Tính đầy đủ của hướng nghiên cứu** | Tập trung vào “cách tạo khung mục lục”. | Chưa chuyển hóa được các chủ đề thành nhiệm vụ nghiên cứu đo lường được (thiếu câu hỏi nghiên cứu, baseline, DoD, điều kiện dừng). | Bổ sung pipeline 22 bước có Input/Output/DoD/Abort cho từng bước. |
| **Chủ đề trùng lặp / giao thoa** | Mạch lạc nhưng có 4 cặp giao thoa chưa nêu ranh giới: `P39.05` vs `P39.06`; `P40.01` vs `P40.02`; `P43.04` vs `P46.04`; `P41.03` vs `P42.04`. | Dễ dẫn đến hai nhóm viết trùng nhau hoặc chia nhỏ không nhất quán. | Quy định rõ **ranh giới trách nhiệm** cho 4 cặp giao thoa này ngay trong Phần 1.1 bên dưới. |
| **Chất lượng nguồn học thuật** | Có nhiều DOI/arXiv/sách gốc rất chuẩn (CLRS, Tarjan, Sleator, Holm, Vassilevska Williams, AlphaTensor, AlphaDev, FunSearch, Frigo, Strassen, Z3, Lean...). | Tồn tại nhiều liên kết tìm kiếm `scholar.google.com/scholar?q=...` (không phải trích dẫn trực tiếp). Một vài mục thiếu năm xuất bản hoặc ISBN/DOI gốc (vd: McGeoch, Karger, Edmonds 1965, Dynamic Matching). | Nâng cấp các liên kết quan trọng sang DOI/arXiv/sách đã xác minh; giữ rõ nhãn *cổng tra cứu tạm thời* với các link Scholar chưa thay thế xong. |
| **Khả năng mở rộng & tương thích** | Đã có quy tắc tách biệt `P00–P38` và danh sách metadata ban đầu. | Metadata thiếu trường về `contribution_class`, `rubric_score`, `hard_gate_status`, `reproducibility_level`, `ai_roles_used`. Thiếu quy định rõ cấu trúc thư mục và cam kết không sửa `vi/tool.py`. | Chuẩn hóa YAML schema, cấu trúc thư mục nghiên cứu và quy tắc tương thích repo. |

### 1.1. Phân định ranh giới cho các cặp đề mục dễ trùng lặp

| Cặp đề mục | Phạm vi ưu tiên của mục 1 | Phạm vi ưu tiên của mục 2 |
|---|---|---|
| `P39.05` vs `P39.06` | **`P39.05` (Experimental Algorithmics):** Thiết kế thực nghiệm, kiểm định thống kê, benchmark, ablation và tái lập (reproducibility). | **`P39.06` (Algorithm Engineering):** Tối ưu hóa hằng số, cache locality, khoảng cách lý thuyết–thực tế và kỹ thuật triển khai thực dụng. |
| `P40.01` vs `P40.02` | **`P40.01` (Fine-Grained Complexity):** Các giả thuyết nền tảng (ETH, SETH, 3SUM, APSP) và cấu trúc bài toán tương đương. | **`P40.02` (Fine-Grained Reductions):** Kỹ thuật dựng phép quy giảm, gadget và cách chứng minh cận dưới có điều kiện. |
| `P43.04` vs `P46.04` | **`P43.04` (Range Searching Data Structures):** Góc nhìn cấu trúc dữ liệu (range tree, fractional cascading, priority search tree, động hóa truy vấn). | **`P46.04` (Geometric Range Searching):** Góc nhìn hình học nâng cao (partition trees, cuttings, shallow cuttings, $\varepsilon$-nets, simplex range searching). |
| `P41.03` vs `P42.04` | **`P41.03` (Dynamic Shortest Paths):** Cập nhật đồ thị (incremental/decremental/fully dynamic) và phân tích thời gian cập nhật vs truy vấn. | **`P42.04` (Spanners & Distance Oracles):** Xây dựng cấu trúc nén khoảng cách tĩnh/metric embedding và đánh đổi stretch–space–query. |
| `P48.04` vs `P52.01` | **`P48.04` (Online Bin Packing):** Lý thuyết cạnh tranh, thuật toán harmonic và cận dưới cho bin packing trực tuyến. | **`P52.01` (LLM-Guided Program Search):** Phương pháp khám phá chương trình (FunSearch chỉ là **case study** tại `P48.04`, còn cơ chế tìm kiếm nằm ở `P52.01`). |

---

## 2. Kiến trúc hệ thống nghiên cứu hoàn chỉnh (5 trục A–E)

Hệ thống tri thức `P39+` được tổ chức theo **5 trục nghiên cứu** để bảo đảm không chỉ có thuật toán cổ điển và thi đấu mà còn kết nối đầy đủ tới nghiên cứu hiện đại, AI khám phá thuật toán và ứng dụng liên ngành.

| Trục | Lĩnh vực bao phủ | Ánh xạ trong `P39–P52` hiện hành | Lỗ hổng bổ sung (Nhánh mở rộng `P53–P56` dự kiến) |
|---|---|---|---|
| **A. Nền tảng toán học & lý thuyết thuật toán** | Discrete Mathematics, Graph Theory, Combinatorics, Number Theory, Linear Algebra, Probability & Statistics, **Information Theory**, Optimization, Computational Geometry, Complexity Theory, Approximation, Randomized, Online, Parameterized, Fine-Grained Complexity. | `P39` (mô hình tính toán, tiệm cận, khấu hao, ngẫu nhiên), `P40` (SETH, 3SUM, APSP, FPT, kernelization, treewidth, exact exp), `P47` (xấp xỉ, ngẫu nhiên), `P48` (online), `P50` (đại số tuyến tính/đa thức). | **`P53` (Dự kiến):** Lý thuyết thông tin, độ phức tạp giao tiếp (Communication Complexity), lý thuyết xác suất rời rạc nâng cao, tổ hợp cực trị & cộng tính (Extremal/Additive Combinatorics). |
| **B. Phát triển thuật toán** | Graph Algorithms, Dynamic Programming, Data Structures, String Algorithms, Computational Geometry, Numerical Algorithms, **Distributed Algorithms**, Parallel Algorithms, Streaming Algorithms, **Quantum Algorithms**, Online & Incremental Algorithms, Approximation & Heuristic Methods. | `P41` (đồ thị động), `P42` (tối ưu đồ thị), `P43` (DS nâng cao), `P44` (DP nâng cao), `P45` (chuỗi & chỉ mục nén), `P46` (hình học nâng cao), `P47` (streaming/sublinear), `P48` (online), `P49` (song song/I/O/GPU), `P50` (số/đại số), `P51` (SAT/SMT/CP). | **`P54` (Dự kiến):** Thuật toán phân tán & đồng thuận (Distributed/Byzantine/LOCAL/CONGEST) và Thuật toán lượng tử (Quantum Algorithms: Grover, QFT, HHL, quantum walks). |
| **C. AI hỗ trợ phát hiện thuật toán** | Automated Algorithm Discovery, **Neural Algorithmic Reasoning**, Reinforcement Learning for Algorithms, Program Synthesis, Evolutionary Search, LLM-based Algorithm Design, **AI-guided Theorem Proving**, Formal Verification, Algorithm Configuration & Optimization, **Test-time Search & Compute**, **Hybrid Symbolic-Neural Methods**. | `P51.05` (portfolio/selection), `P51.06` (formal verification), `P52.01` (LLM program search), `P52.02` (RL/AlphaTensor), `P52.03` (machine-code/AlphaDev), `P52.04` (program synthesis), `P52.05` (config/SMAC), `P52.06` (verified AI algorithms). | **Bổ sung trực tiếp trong v2.0:** `P52.07` (Neural Algorithmic Reasoning & Hybrid Symbolic-Neural) và `P52.08` (AI-guided Theorem Proving & Test-Time Compute). |
| **D. Nghiên cứu cải tiến thuật toán** | Cải thiện thời gian, cải thiện bộ nhớ, giảm hằng số thực thi, tối ưu cache & phân cấp bộ nhớ, Parallelization, GPU Acceleration, Adaptive Algorithms, Dynamic & Self-adjusting Algorithms, Hybrid Algorithms, Robust Algorithms. | `P39.03` (self-adjusting), `P39.05` (benchmark/ablation), `P39.06` (algorithm engineering/constant factors), `P41` (dynamic), `P43.02–03` (succinct/memory), `P46.01` (robust exactness), `P49.02–06` (cache-oblivious, external memory, parallel, GPU). | Duy trì xuyên suốt như **chiều ngang đánh giá (horizontal optimization dimension)** trên mọi chương `P40–P56`. |
| **E. Hướng nghiên cứu liên ngành** | Algorithms for AI, Algorithms for Biology (Bioinformatics), Algorithms for Economics (Algorithmic Game Theory), Algorithms for Networks, Algorithms for Robotics (Motion Planning), Algorithms for Scientific Computing, Algorithms for Urban Systems (Routing/Scheduling), Algorithms for Cybersecurity (Post-quantum/MPC/Crypto), Algorithms for Large-scale Simulation. | Đã có điểm chạm gián tiếp tại `P45` (chuỗi sinh học), `P46` (hình học robot), `P48` (đấu giá/ad allocation), `P49` (simulation/GPU), `P50` (scientific computing). | **`P55` (Dự kiến):** Thuật toán liên ngành — Sinh học tính toán, Lý thuyết trò chơi thuật toán & Kinh tế học, Robot & định tuyến đô thị. **`P56` (Dự kiến):** Thuật toán cho AI quy mô lớn, Hệ thống mạng, An toàn thông tin & Mô phỏng khoa học. |

> **Lưu ý kiến trúc:** Việc đặt `P53–P56` ở trạng thái *dự kiến (reserved slots)* giúp không phá vỡ mã `P39–P52` hiện có, đồng thời cho phép mở rộng có kiểm soát mà không nhồi nhét sai lĩnh vực vào các chương cũ.

---

## 3. Chuẩn cấu trúc bài viết: Track A và Track B

Mỗi bài viết trong hệ thống `P39+` phải đăng ký `track` trong metadata với đúng một trong ba giá trị chuẩn: `icpc` (Track A), `research` (Track B), hoặc `both` (bài kết hợp — bắt buộc tách rõ phần giáo dục Track A và phần nghiên cứu Track B, tốt nhất là hai file riêng để không làm loãng chuẩn học thuật). Giá trị `ICPC + Research`/`Both`/`ICPC|Research` xuất hiện trong tài liệu cũ được ánh xạ sang `both` theo bảng migration tại Mục 19.3.

### 3.1. Track A — ICPC / Competitive Programming (21 mục)

| # | Mục bắt buộc / khuyến nghị | Mức yêu cầu | Điều kiện áp dụng & tiêu chí đạt |
|---|---|---|---|
| 1 | Problem Definition | **Bắt buộc** | Phát biểu chính xác input, output, ràng buộc, kích thước ($n, m, W, \dots$). |
| 2 | Motivation | **Bắt buộc** | Nêu rõ vì sao cách ngây thơ thất bại (TLE/MLE) và bài toán gốc thường gặp. |
| 3 | Mathematical Model | **Bắt buộc** | Biểu diễn hình thức bằng đồ thị, hàm mục tiêu, bất biến hoặc cấu trúc đại số. |
| 4 | Preconditions and Assumptions | **Bắt buộc** | Ghi rõ giả thiết (không trọng số âm, đồ thị đơn/có hướng, 0-index/1-index, giới hạn kiểu số nguyên). |
| 5 | Core Idea | **Bắt buộc** | Trực giác cốt lõi trong 1–2 đoạn ngắn trước khi đi vào công thức. |
| 6 | Algorithm Description | **Bắt buộc** | Trình bày từng bước hoặc pseudocode rõ ràng, không mơ hồ. |
| 7 | Correctness Proof | **Bắt buộc** | Chứng minh tính đúng đắn (invariant, induction, exchange argument, hoặc cut/cycle property); không chấp nhận chỉ “giải thích bằng trực giác”. |
| 8 | Time Complexity | **Bắt buộc** | Nêu rõ best/average/worst-case hoặc amortized; ghi cả hệ số log và hằng số ẩn quan trọng nếu ảnh hưởng AC/TLE. |
| 9 | Space Complexity | **Bắt buộc** | Tách biệt bộ nhớ phụ và bộ nhớ lưu input. |
| 10 | Implementation Details | **Bắt buộc** | Chi tiết tối ưu an toàn: tránh tràn số (`__int128`), tránh đệ quy sâu (stack overflow), IO nhanh, xử lý sai số số thực (`eps`). |
| 11 | C++17/C++20 Implementation | **Bắt buộc** | Mã nguồn hoàn chỉnh, biên dịch sạch với `-O2 -Wall -Wextra`, không dùng hành vi không xác định (UB). |
| 12 | Java Implementation | *Khuyến nghị* | Áp dụng khi bài toán là dạng nền tảng cần cho thí sinh dùng Java hoặc dễ lỗi `BigInteger`/IO; ghi rõ khác biệt hiệu năng/GC. |
| 13 | Edge Cases | **Bắt buộc** | Danh sách cụ thể: $n=0/1$, đồ thị rời rạc, khuyên/cạnh song song, giá trị âm/bằng nhau, cực biên $10^9/10^{18}$. |
| 14 | Brute-force Oracle / Independent Checker | *Bắt buộc khi khả thi; nếu không phải nêu phương án thay thế* | Oracle vét cạn cho input nhỏ hoặc checker/đối chứng độc lập phù hợp; không dùng cùng logic dễ mắc lỗi với thuật toán chính. |
| 15 | Randomized / Property-based Testing | *Khuyến nghị mạnh; áp dụng theo miền bài toán* | Sinh test có seed và mô tả phân phối; bổ sung property/metamorphic tests khi không có oracle. |
| 16 | Stress / Differential Testing | *Bắt buộc khi có đối chứng phù hợp; nếu không phải giải trình* | So sánh với oracle/checker hoặc kiểm tra invariant trên input biên; báo cáo số vòng lặp, seed và phân phối. |
| 17 | Benchmarking | *Áp dụng có điều kiện* | Cần khi claim có hiệu năng, kỹ thuật triển khai hoặc giới hạn tài nguyên; không bắt buộc với bài lý thuyết thuần túy. |
| 18 | Common Mistakes | **Bắt buộc** | Ít nhất 3 lỗi thực tế thí sinh hay mắc kèm cách phát hiện. |
| 19 | Variants and Extensions | *Khuyến nghị* | Chỉ nêu các mở rộng thực sự có thể giải hoặc có liên kết trực tiếp. |
| 20 | Related Problems | **Bắt buộc** | Tối thiểu 3 bài tập có thật (Codeforces, AtCoder, CSES, SPOJ, Library Checker, ICPC) gắn đúng URL/mã bài đã xác minh. |
| 21 | References | **Bắt buộc** | Nguồn gốc thuật toán, bài viết cp-algorithms liên quan hoặc editorial chính thức. |

### 3.2. Track B — Original Algorithm Research (28 mục)

| # | Mục | Mức yêu cầu | Nội dung chuẩn & điều kiện áp dụng |
|---|---|---|---|
| 1 | Abstract | **Bắt buộc** | Tóm tắt bài toán, khoảng trống, phương pháp, kết quả chính (có định lượng) và giới hạn trong 150–250 từ. |
| 2 | Research Problem | **Bắt buộc** | Phát biểu hình thức bài toán nghiên cứu và phạm vi (exact/approx/online/dynamic). |
| 3 | Motivation | **Bắt buộc** | Tầm quan trọng lý thuyết và/hoặc thực tiễn; chứng minh vì sao lời giải hiện có chưa đủ. |
| 4 | Research Questions | **Bắt buộc** | Các câu hỏi `RQ1, RQ2, ...` cụ thể, có thể kiểm chứng hoặc bác bỏ được. |
| 5 | Formal Mathematical Model | **Bắt buộc** | Chỉ rõ mô hình tính toán (Word-RAM, I/O, PRAM, Streaming, Cell-Probe, v.v.). |
| 6 | Definitions and Notation | **Bắt buộc** | Bảng ký hiệu nhất quán; không dùng chung một biến cho hai nghĩa. |
| 7 | Assumptions | **Bắt buộc** | Mọi giả thiết (phân phối input, đối kháng oblivious hay adaptive, độ chính xác số học). |
| 8 | Related Work | **Bắt buộc** | Nhóm hóa các công trình liên quan theo cơ chế, không liệt kê rời rạc. |
| 9 | Literature Review | **Bắt buộc** | Tổng quan hệ thống có tiêu chí tìm kiếm, cơ sở dữ liệu đã quét và mốc thời gian cập nhật. |
| 10 | Research Gap | **Bắt buộc** | Chỉ rõ khoảng trống chưa được giải quyết trong literature kèm trích dẫn đối chứng. |
| 11 | Existing Baselines | **Bắt buộc** | Chọn baseline phù hợp và có tính đại diện: gồm phương pháp chuẩn, phương pháp mạnh nhất có thể triển khai hợp lý và/hoặc SOTA liên quan. Nếu không thể chạy SOTA, giải thích lý do và tách so sánh trực tiếp khỏi so sánh từ tài liệu. |
| 12 | Proposed Method | **Bắt buộc** | Mô tả trực giác, kiến trúc và lý do kỹ thuật của phương pháp đề xuất. |
| 13 | Algorithm Specification | **Bắt buộc** | Pseudocode đầy đủ, tiền điều kiện, hậu điều kiện và cấu trúc dữ liệu nội bộ. |
| 14 | Theoretical Analysis | **Bắt buộc** | Các bổ đề, tính chất cấu trúc, giới hạn sai số hoặc cận trên/dưới. |
| 15 | Correctness Proof | **Bắt buộc** | Chứng minh đầy đủ, chặt chẽ (tính dừng, tính đúng đắn, bất biến, xác suất thành công nếu ngẫu nhiên hóa). |
| 16 | Complexity Analysis | **Bắt buộc** | Chứng minh cận thời gian/bộ nhớ/query/update/IO; chỉ rõ hệ số phụ thuộc tham số. |
| 17 | Novelty Claim | **Bắt buộc** | Tuyên bố tính mới có ranh giới hẹp, đối chiếu trực tiếp với baseline gần nhất theo bảng 5 cấp độ (Mục 3.3). |
| 18 | Experimental Design | *Bắt buộc nếu có claim thực nghiệm* | Biến độc lập/phụ thuộc, phần cứng, trình biên dịch, cờ tối ưu, số lần chạy lặp và cách kiểm soát nhiễu. |
| 19 | Dataset and Benchmark | *Bắt buộc nếu có claim thực nghiệm* | Nguồn dữ liệu thực + tổng hợp (synthetic), giấy phép, thống kê quy mô, instance đối kháng. |
| 20 | Baseline Comparison | *Bắt buộc nếu có claim thực nghiệm* | So sánh công bằng (cùng ngôn ngữ/tối ưu hóa hoặc ghi rõ giới hạn nếu khác biệt). |
| 21 | Ablation Study | *Bắt buộc nếu phương pháp gồm $\ge 2$ thành phần* | Tắt/thay từng thành phần để chứng minh đóng góp thực sự của từng kỹ thuật. |
| 22 | Statistical Analysis | *Bắt buộc nếu có claim thực nghiệm* | Mean/median, độ lệch chuẩn/IQR, khoảng tin cậy 95%, kiểm định phù hợp (vd: Wilcoxon/t-test/bootstrap) khi có nhiễu. |
| 23 | Reproducibility | **Bắt buộc** | Mã nguồn, script chạy thí nghiệm, random seed, phiên bản dependency và artifact checklist (theo định hướng ACM Artifact Badging). |
| 24 | Limitations | **Bắt buộc** | Nêu thẳng các trường hợp thuật toán chạy chậm hơn baseline, mất bảo đảm hoặc tốn bộ nhớ hơn. |
| 25 | Threats to Validity | **Bắt buộc** | Internal, external và construct validity. |
| 26 | Future Work | *Khuyến nghị* | Hướng mở rộng cụ thể gắn với giới hạn đã xác định. |
| 27 | Conclusion | **Bắt buộc** | Tóm tắt lại đóng góp **đã được chứng minh**, không đưa khẳng định mới. |
| 28 | References | **Bắt buộc** | Chỉ dùng nguồn gốc đã xác minh (DOI/arXiv/ISBN/proceedings), không dùng Google Scholar search link. |

### 3.3. Phân loại đóng góp — ánh xạ sang enum v3.2

> **v3.2:** Bảng 5 cấp độ cũ được giữ như *phân loại tổng quan lịch sử* để tham khảo. Trong metadata v3.2, khái niệm này được tách thành hai trường độc lập: `contribution_class` (loại đóng góp) và `contribution_maturity` (mức bằng chứng/kiểm tra). Một bài survey hoặc replication có thể có giá trị khoa học cao mà không phải thuật toán mới; một ý tưởng có vẻ mới không mặc nhiên là đóng góp có giá trị. Enum chuẩn xem Mục 2.2 của `P39_PLUS_GOVERNANCE_ADDENDUM_v3_2.md` (đã hợp nhất vào Mục 19 và Schema v3.2).

| Cấp độ cũ (tham khảo) | `contribution_class` tương ứng | `contribution_maturity` tương ứng |
|---|---|---|
| `new_idea` | `algorithmic_method` / `theoretical_result` (tùy claim) | `idea` |
| `known_variant` | `synthesis` hoặc `algorithmic_method` | `supported` |
| `empirical_improvement` | `empirical_improvement` | `technically_checked` trở lên |
| `theoretical_improvement` | `theoretical_result` | `technically_checked` trở lên |
| `defensible_scientific_contribution` | theo loại claim cụ thể | `independently_assessed` (yêu cầu human expert) |

Không dùng `new_idea`, `known_variant`, `none`, `validated` làm giá trị enum trong metadata v3.2; các giá trị cũ chỉ xuất hiện trong bảng migration.

---

## 4. Quy trình phát hiện thuật toán mới (22 bước)

Pipeline này được thiết kế để vận hành lặp lại (iterative) với nhiều AI Agent và Research Lead người thật. Đây là bản đồ hoạt động, không phải chuỗi bắt buộc tuyến tính: các bước oracle, benchmark, ablation, thống kê và formalization chỉ bắt buộc khi phù hợp với `study_type` và claim. Nếu không áp dụng, phải ghi `not_applicable` kèm lý do; không được tạo thí nghiệm hình thức chỉ để điền checklist.

| Bước | Tên bước | Đầu vào | Đầu ra | Tiêu chí hoàn thành (DoD) | Công cụ đề xuất | Vai trò AI Agent chính | Lỗi thường gặp | Điều kiện dừng / quay lại |
|---|---|---|---|---|---|---|---|---|
| 1 | Xác định bài toán | Mục tiêu nghiên cứu, miền ứng dụng | `problem_statement.md` (input/output/model/metrics) | Mô hình toán học rõ, không mơ hồ; xác định rõ Track A/B | Markdown, LaTeX | ChatGPT (Architect) + Research Lead | Phát biểu quá rộng hoặc sai mô hình tính toán | Dừng nếu bài toán đã có lời giải tối ưu khớp cận dưới không điều kiện |
| 2 | Tìm kiếm và phân tích literature | `problem_statement.md` | `literature_log.md` + BibTeX đã xác minh | Đã quét ACM/IEEE/SIAM/arXiv/DBLP/Semantic Scholar/Google Scholar; không có trích dẫn giả | Google Scholar, DBLP, Semantic Scholar, arXiv | Gemini (Literature) | Bỏ sót công trình cũ/tên gọi khác; trích dẫn bài chưa đọc | Quay lại Bước 1 nếu phát hiện bài toán đã có tên chuẩn khác |
| 3 | Xây dựng taxonomy các phương pháp hiện có | `literature_log.md` | `taxonomy.md` (bảng so sánh cơ chế & cận) | Phân nhóm rõ theo kỹ thuật, mô hình, cận thời gian/bộ nhớ/xấp xỉ | Bảng Markdown, Mermaid | Gemini + ChatGPT | So sánh khác mô hình tính toán (vd: RAM vs I/O) | Quay lại Bước 2 nếu còn nhánh kỹ thuật thiếu cận gốc |
| 4 | Xác định research gap | `taxonomy.md` | `research_gap.md` | Khoảng trống nêu rõ tham số/giả thiết nào còn mở, dẫn chứng từ paper | Tài liệu đối chiếu | ChatGPT + Research Lead | Nhầm “tôi chưa thấy” thành “chưa ai làm” | Dừng/đổi hướng nếu gap thực chất đã bị đóng bởi paper mới hơn |
| 5 | Đề xuất nhiều giả thuyết | `research_gap.md` | `hypotheses.md` ($\ge 3$ giả thuyết độc lập) | Mỗi giả thuyết có cơ chế dự kiến và điều kiện bác bỏ (falsification condition) | Markdown, brainstorm có cấu trúc | ChatGPT (đề xuất), Grok (góp ý phủ định) | Bám chặt 1 ý tưởng duy nhất (anchoring bias) | Quay lại Bước 4 nếu mọi giả thuyết đều chỉ là biến thể tầm thường |
| 6 | Phân tích tính khả thi toán học | `hypotheses.md` + cận dưới (`P40`) | `feasibility_note.md` | Đối chiếu với cận dưới vô điều kiện/có điều kiện trong đúng mô hình tính toán; ghi rõ giả thuyết nền (SETH/3SUM/APSP) và phạm vi áp dụng | LaTeX, lý thuyết độ phức tạp | Claude Sonnet 5.6 (Review) + ChatGPT | Đề xuất thuật toán vi phạm định lý bất khả thi / lower bound | Không kết luận bất khả thi chỉ từ một giả thuyết có điều kiện; kiểm tra phép quy giảm, mô hình và giả thiết. Nếu mâu thuẫn, xác định chính xác giả thiết nào bị vi phạm hoặc hạ phạm vi claim |
| 7 | Thiết kế thuật toán ứng viên | Giả thuyết qua Bước 6 | `candidate_algo.md` (pseudocode + bất biến) | Rõ mọi thao tác, cấu trúc dữ liệu và điều kiện dừng | LaTeX, pseudocode | ChatGPT | Bước “heuristic ngầm” không đặc tả rõ | Quay lại Bước 6 nếu xuất hiện phụ thuộc vòng hoặc chi phí ẩn lớn |
| 8 | Tìm phản ví dụ (Adversarial Hunt) | `candidate_algo.md` | `counterexamples.md` | Đã thử ít nhất 5 lớp cấu trúc xấu (biên, suy biến, trọng số âm, đối kháng) | Python script, SAT/SMT/Z3 (nếu phù hợp) | Grok (Adversarial) | Chỉ thử ví dụ nhỏ “đẹp”, bỏ qua case cực biên | **Quay lại Bước 7** (hoặc 5) ngay khi tìm ra 1 phản ví dụ hợp lệ |
| 9 | Xây dựng oracle hoặc checker độc lập | `problem_statement.md` | `oracle.cpp` / `oracle.py` / `checker` hoặc `validation_protocol.md` | Dùng brute-force khi miền nhỏ cho phép; nếu không, thiết kế checker/property/metamorphic test hoặc phương pháp xác minh phù hợp | C++20 / Python / SMT / proof assistant | Devin (Implementation) | Oracle chia sẻ cùng logic sai hoặc checker chỉ kiểm tra một phần điều kiện | Không dùng oracle chưa được kiểm tra; nếu không có oracle, ghi rõ giới hạn và bằng chứng thay thế |
| 10 | Kiểm chứng bằng formal reasoning | `candidate_algo.md` | `proof.md` (hoặc script Lean/Coq/Dafny nếu áp dụng) | Mọi bổ đề đều có chứng minh, không dùng “hiển nhiên” cho bước quyết định | LaTeX, Lean 4 / Isabelle / Dafny | Claude Sonnet 5.6 (Lead Reviewer) | Lỗ hổng induction base case, giả thiết ngầm chưa chứng minh | **Quay lại Bước 7/8** khi có bước chứng minh bị phản bác |
| 11 | Cài đặt prototype | `candidate_algo.md` + `proof.md` | `prototype.cpp` / `prototype.java` | Biên dịch không warning (`-O2 -Wall -Wextra -fsanitize=address,undefined`) | C++17/20, CMake, GCC/Clang | Devin | Lệch giữa pseudocode và code thực tế | Quay lại Bước 7 nếu phát hiện chi tiết không thể cài đặt đúng như mô tả |
| 12 | Differential / property-based validation | `prototype` + `oracle/checker` hoặc properties | Báo cáo validation (`diff_test.log` / `property_test.log`) | Khi có oracle: không sai lệch trên test chuẩn, biên và hồi quy; khi không có: kiểm tra properties/invariants độc lập đã nêu trước | CTest, Python runner, Hypothesis, SMT | Devin | Chỉ kiểm tra định dạng/output một phần, hoặc dùng properties không suy ra từ đặc tả | Quay lại Bước 11 (hoặc 7 nếu lỗi logic) khi xuất hiện mismatch/vi phạm property |
| 13 | Randomized testing | `prototype` + `oracle` + generator | Generator có seed cố định + log | Chạy đa dạng phân phối (thưa/dày/chuỗi/sao/cây sâu/random weights), lưu seed tái lập | Python Hypothesis / C++ `<random>` | Devin | Phân phối sinh quá đồng nhất, bỏ sót cấu trúc xấu | Mở rộng generator nếu bug chỉ lộ ở test thủ công |
| 14 | Stress testing | `prototype` + generator biên lớn | Báo cáo tài nguyên (`stress_report.md`) | Không crash, không OOM, không UB/tràn số ở giới hạn tối đa | Sanitizers, Valgrind, `ulimit` | Devin | Không kiểm tra worst-case input có chủ đích (hash collision, worst-case quicksort) | Quay lại Bước 11 nếu vượt bộ nhớ, tràn số hoặc stack overflow |
| 15 | Benchmark | `prototype` + bộ dataset | Dữ liệu raw CSV + script vẽ biểu đồ | Cố định CPU/OS/compiler flags, warmup, chạy lặp nhiều lần, ghi đơn vị thời gian & RAM | Google Benchmark, `perf`, Python | Devin | Đo dính IO, không tắt turbo/nhiễu nền, chỉ báo cáo 1 lần chạy đẹp nhất | Chạy lại nếu phương sai bất thường không giải thích được |
| 16 | So sánh với baseline | Dữ liệu Bước 15 + baseline SOTA | Bảng so sánh + phân tích thắng/thua | Baseline phù hợp, được tối ưu công bằng trong cùng điều kiện; nếu khác phần cứng/ngôn ngữ/phiên bản, phải công bố và không đưa ra kết luận nhân quả quá mức | Google Benchmark, scripts | Devin (chạy) + Claude (kiểm toán công bằng) | So sánh bản C++ tối ưu với bản Python baseline | Đánh giá lại claim nếu thua baseline trên lớp dữ liệu chính |
| 17 | Ablation study | Prototype với cờ bật/tắt thành phần | Bảng ablation (`ablation.md`) | Chứng minh vai trò từng thành phần (thêm vào có thực sự tốt hơn không) | Compile flags / config | Devin + ChatGPT | Giữ lại thành phần thừa làm phức tạp thuật toán | Báo cáo thành phần không tạo cải thiện; chỉ loại bỏ nếu việc loại bỏ không làm thay đổi claim hoặc bảo đảm cần thiết |
| 18 | Phân tích độ phức tạp | `proof.md` + dữ liệu Bước 15 | `complexity_analysis.md` | Khớp giữa đường cong lý thuyết và độ dốc thực nghiệm (empirical scaling) | Python curve fitting, LaTeX | Claude Sonnet 5.6 + ChatGPT | Scaling quan sát khác kỳ vọng (có thể do kích thước hữu hạn, hằng số, phân phối input, môi trường hoặc bug); điều tra trước khi kết luận | Quay lại Bước 10/11 nếu slope thực nghiệm mâu thuẫn chứng minh |
| 19 | Đánh giá novelty | Toàn bộ kết quả + literature mới nhất | `novelty_assessment.md` | Kiểm tra lại paper mới ra (arXiv/DBLP), gán đúng 1 trong 5 cấp độ Mục 3.3 | arXiv, Semantic Scholar, DBLP | Gemini + Grok + Research Lead | Tự khen thuật toán “mới” khi chưa kiểm tra bài trùng ý tưởng | Hạ cấp `contribution_class` nếu tìm thấy công trình trùng |
| 20 | Viết bài nghiên cứu | Toàn bộ artifact Bước 1–19 | Bản thảo Track A/B + claim-evidence matrix + Core Review Brief | Đúng scope; claim truy xuất được; nguồn và kết quả không bịa; có brief đồng bộ commit cho Claude | Markdown, LaTeX, BibTeX, Git | Devin (tác giả kỹ thuật) + ChatGPT (architect/editor) + Gemini (xác minh nguồn) | Tuyên bố vượt quá bằng chứng ở Abstract/Conclusion; brief không khớp bài | Quay lại bước thiếu bằng chứng trước khi chuyển phản biện |
| 21 | Phản biện độc lập | Bản thảo + repo code + dữ liệu | Báo cáo phản biện độc lập (có rubric) | Tách hoàn toàn khỏi agent tác giả; chạy lại test/proof và chấm theo Hard Gates | Checklist Rubric Phần 6 | Claude (Lead) + Grok (Adversarial) + Human Reviewer | AI tự khen bài do chính AI vừa viết | **Quay lại bước lỗi** nếu trượt bất kỳ Hard Gate nào |
| 22 | Sửa đổi và công bố | Báo cáo phản biện | Phiên bản chốt + response letter + artifact tái lập | Research Lead ký duyệt; gán đúng ngưỡng trưởng thành; đóng gói tái lập | Git tag, Release, Zenodo/DOI (nếu public) | Research Lead (quyết định cuối) | Phát hành khi còn điểm FAIL hoặc chưa xác minh nguồn | Chưa công bố nếu còn tranh chấp nghiêm trọng chưa giải quyết |

### 4.1. Cơ chế chống AI tự xác nhận giả thuyết (Anti-Self-Confirmation Protocol)

1. **Nguyên tắc phân tách vai trò (Separation of Duties):** Agent tạo ra giả thuyết/thuật toán (Author) **tuyệt đối không** được là Agent duy nhất ký duyệt chứng minh, độ phức tạp hay novelty.
2. **Bắt buộc đối chứng cơ học (Mechanical Grounding):** Mọi claim đúng đắn phải có bằng chứng phù hợp: chứng minh toán học là nền tảng cho claim phổ quát; kiểm thử, oracle, checker, sanitizer và formal verification là các lớp bổ trợ. Không lớp kiểm thử hữu hạn nào thay thế được chứng minh tổng quát. Chọn oracle/differential testing khi có thể; nếu không, ghi rõ phương pháp kiểm chứng thay thế và giới hạn.
3. **Tách tập instance (Instance Split):** Generator dùng để tinh chỉnh heuristic/tham số (`dev set`) phải tách khỏi tập instance dùng để báo cáo benchmark cuối (`eval set`), cố định random seed trước khi chạy.
4. **Kiểm tra đối kháng cưỡng bức (Mandatory Red-Teaming):** Trước khi qua Bước 10 và Bước 19, Grok (Adversarial Reviewer) phải nộp danh sách ít nhất **3 cố gắng tấn công** (cố tìm phản ví dụ, cố chỉ ra giả định ngầm, cố tìm bài báo trùng). Nếu chưa có biên bản red-team, cổng chuyển bước bị khóa.
4. **Con người chốt trạng thái cao nhất:** Không AI Agent nào được tự nâng `novelty.status` sang `supported_within_scope`/`contested` kết luận cuối, `contribution_maturity` sang `independently_assessed`, hay `lifecycle.review_verdict`/`venue_decision` mà không có bằng chứng và người có thẩm quyền theo Mục 17–18. `research_ready`/`submission_candidate` chỉ là nhãn dẫn xuất trong report (Mục 18.3), không phải field metadata.

### 4.2. Traceability: bước → gate → artifact (v3.2)

22 bước ở bảng trên là **catalogue hoạt động nghiên cứu**, không phải 22 output bắt buộc cho mọi bài. Mỗi task phải có `validation_plan.md` chọn các hoạt động áp dụng theo `study_type` (Mục 4.3). Bước không áp dụng ghi `not_applicable_reason`; không sinh file rỗng chỉ để đủ checklist.

| Nhóm bước | Gate | Artifact chuẩn | Điều kiện áp dụng |
|---|---|---|---|
| 1 — Problem definition | G0 | `problem_statement.md` | Mọi bài |
| 2–3 — Literature và taxonomy | G1 | `literature_protocol.md`, `literature_matrix.csv`, `references.bib` | Mọi bài có tuyên bố học thuật |
| 4–8 — Idea/hypothesis/model, red-team ban đầu | G2/G3 | `hypotheses.yaml`, `candidate_method.md`, `attack_cases.md` | Khi có phương pháp/giả thuyết đề xuất |
| 9 — Oracle/checker | G3 | `validation_plan.md`, checker hoặc giải trình N/A | Khi có implementation hoặc claim cần kiểm tra máy |
| 10 — Formal reasoning/proof | G3 | `proof/` hoặc `proof.md` | Khi có claim correctness/theoretical guarantee |
| 11–14 — Prototype và testing | G3/G5 | `src/`, `tests/`, `validation_report.md` | Khi có implementation |
| 15–17 — Benchmark/baseline/ablation | G4 | `bench/protocol.md`, raw data, analysis script, ablation | Chỉ khi có claim hiệu năng/thực nghiệm |
| 18 — Complexity analysis | G3/G4 | `complexity_analysis.md` | Khi claim có độ phức tạp |
| 19 — Novelty reassessment | G1/G2 | `novelty_assessment.md` | Bắt buộc nếu tuyên bố đóng góp mới |
| 20 — Writing | G5 | `article.md`, `metadata.yaml`, `claim_evidence_matrix.md`, `CLAUDE_REVIEW_BRIEF.md` | Mọi bài |
| 21 — Review | G6 | `reviews/`, `response_matrix.md` | Mọi bài trước release nội bộ |
| 22 — Revision/release | G7 | release checklist, tag, provenance, license | Chỉ khi Research Lead phê duyệt release |

Mỗi hoạt động trong `validation_plan.md` được mô tả bằng: `step_id → applies_when → input → output_artifact → gate_id → owner_role → DoD → abort_or_rework`. Mỗi artifact chỉ có một nguồn sự thật; testing log được gom trong `validation_report.md`, không nhân bản ở nhiều bước.

### 4.3. Lộ trình tối thiểu theo `study_type` (v3.2)

| Study type | Bắt buộc tối thiểu | Chỉ bắt buộc khi có claim tương ứng | Thường không áp dụng |
|---|---|---|---|
| `theory` | G0–G3, literature, formal proof/derivation, complexity model, limitations | Formal proof assistant, computational checker | Benchmark, dataset, ablation |
| `algorithm_design` | G0–G3, algorithm spec, proof obligations, complexity, implementation validation nếu có code | Oracle, differential tests, formal verification, benchmark | Benchmark/ablation nếu không có performance claim |
| `empirical` | G0–G2, protocol, dataset provenance, baseline, raw results, statistical analysis, limitations | Ablation, power analysis, robustness tests, independent rerun | Formal theorem proof nếu không có claim lý thuyết |
| `systems` | G0–G2, architecture, implementation, workload, baselines, environment, failure/operational analysis | Security/privacy review, load test, fault injection, energy/latency metrics | Proof hình thức nếu không có claim correctness hình thức |
| `learning_based` | G0–G2, dataset split, leakage controls, training/eval protocol, baselines, seeds/config, raw results | Ablation, uncertainty, OOD tests, compute budget, sensitivity | Theorem proof nếu không tuyên bố guarantee lý thuyết |
| `survey_synthesis` | G0–G2, search/screening protocol, inclusion/exclusion, literature matrix, synthesis method, limitations | PRISMA flow, quality appraisal, meta-analysis khi phù hợp | Oracle, implementation benchmark, algorithm proof mới |
| `application` | G0–G2, application context, stakeholder/data provenance, evaluation criteria, threats to external validity | Safety, privacy, deployment, cost, robustness, field evaluation | Benchmark algorithm tổng quát nếu không phải claim của bài |

Đây là lộ trình tối thiểu, không phải giấy phép bỏ bằng chứng cần thiết. Một claim cụ thể có thể làm phát sinh nghĩa vụ ngoài bảng.

---

## 5. Hệ thống điều phối Multi-Agent và cơ chế kiểm soát

> **Tuyên bố giới hạn:** Hệ thống Multi-Agent giúp tăng tốc tìm kiếm, kiểm chứng và phản biện nội bộ, **không thay thế** chuyên gia phản biện độc lập (human peer review) và **không bảo đảm** bài báo sẽ được chấp nhận xuất bản tại hội nghị hay tạp chí.

### 5.1. Ma trận vai trò và giới hạn quyền hạn

| Vai trò | Định danh | Nhiệm vụ chính | Không được phép làm |
|---|---|---|---|
| **Research Architect** | ChatGPT | Thiết kế nghiên cứu, mô hình hóa, phân rã bài toán, điều phối pipeline, soạn bản thảo hợp nhất. | Tự chấm điểm PASS cho giả thuyết của mình; tự bịa nguồn tham khảo hoặc DOI. |
| **Literature Researcher** | Gemini | Tìm kiếm, đối chiếu và xác minh paper/DOI/arXiv/sách; lập taxonomy và kiểm tra research gap, novelty check. | Tuyên bố “chưa từng ai làm” khi chưa kiểm tra đủ cơ sở dữ liệu; dùng link search thay trích dẫn gốc. |
| **Technical Author & Implementation Engineer** | Devin | Soạn bản thảo theo scope, tổ chức claim–evidence, triển khai oracle/prototype, generator, test, benchmark, artifact tái lập và Core Review Brief cho Claude. | Tự xác nhận novelty/correctness/SOTA; bịa nguồn hoặc kết quả; sửa đặc tả toán học để code pass test mà không báo lại Architect/Reviewer. |
| **Lead Reviewer** | Claude Sonnet 5.6 | Kiểm toán toán học, logic, chứng minh, độ phức tạp, code correctness, sự khớp nhau giữa pseudocode và mã nguồn, chấm rubric. | Duyệt bài bỏ qua Hard Gate; sửa giả thiết để hợp thức hóa chứng minh lỗi. |
| **Adversarial Reviewer** | Grok | Tìm phản ví dụ, bẻ gãy giả định ngầm, phát hiện edge case độc hại, tấn công tuyên bố novelty và diễn giải thiếu căn cứ. | Chỉ nhận xét chung chung (“cần làm rõ hơn”) mà không nêu giả định/ca tấn công cụ thể. |
| **Research Lead** | Người quản lý dự án | Quyết định hướng nghiên cứu, giải quyết bất đồng cuối cùng, cấp quyền thay đổi repo và duyệt ngưỡng readiness. | Không dùng tổng điểm để bỏ qua lỗi Hard Gate về tính đúng đắn. |

> **v3.2 — role-first:** Tên agent ở cột "Định danh" là cấu hình triển khai tại một thời điểm, không phải ontology cố định. Trong metadata và report, dùng `agent_role` chuẩn: `research_architect`, `literature_researcher`, `technical_author`, `proof_reviewer`, `adversarial_reviewer`, `human_expert_reviewer`, `research_lead`, `release_owner`. Mỗi agent run lưu `run_id`, `provider`, `model_name`, `model_id`/`model_version` (hoặc `unknown`/`not_exposed` nếu không được cung cấp), `run_date`, `input_commit`, `configuration` (không secrets), `output_artifact`. Khi model không sẵn có, thay bằng agent khác cùng role và ghi nhận; không mặc định thay thế là tương đương chất lượng.

### 5.2. Ma trận phân quyền (RACI) — hệ Gate G0–G7 duy nhất (v3.2)

`R` = Responsible · `A` = Accountable · `C` = Consulted · `I` = Informed. Mỗi Gate có đúng một `A` là **Research Lead**. Các cột là **vai trò**, không đóng đinh theo tên nhà cung cấp/model.

| Gate | Architect | Literature Researcher | Technical Author / Devin | Proof Reviewer / Claude | Adversarial Reviewer / Grok | Human Expert | Research Lead | Release Owner |
|---|---|---|---|---|---|---|---|---|
| G0 — Problem & Scope | R | C | I | C | C | C | **A** | I |
| G1 — Prior Work & Sources | C | R | C | C | C | C | **A** | I |
| G2 — Claims & Design | R | C | R | C | C | C | **A** | I |
| G3 — Correctness | C | I | R | R | C | C | **A** | I |
| G4 — Evidence | C | C | R | C | C | C | **A** | I |
| G5 — Reproducibility & Artifact | I | I | R | C | I | C | **A** | C |
| G6 — Independent Review | I | C | C | R (AI advisory) | R (AI advisory) | R (human khi yêu cầu) | **A** | I |
| G7 — Release & Provenance | I | I | C | C | I | C | **A** | R |

G6 có thể có nhiều `R` vì gồm các report riêng; AI reviewer không được coi là reviewer độc lập với tác giả theo nghĩa con người. `human_expert_reviewer` phải là người không tham gia trực tiếp tạo claim đang review và khai báo conflict of interest. Nếu không có human reviewer, ghi rõ giới hạn maturity và không tuyên bố `research_ready` theo chuẩn nội bộ.

> **Deprecated:** RACI Gate 0–5 của v3.1 đã được thay thế. Ánh xạ: Gate 0→G0; Gate 1→G1; Gate 2→G2; Gate 3→G3; Gate 4→G4+G5; Gate 5→G1+G2+G6+G7. Bảng cũ không còn hiệu lực.

### 5.3. Giao thức Handoff và định dạng báo cáo chuẩn

Mỗi lần chuyển giao công việc giữa hai Agent phải kèm một **Handoff Header** thống nhất (lưu trong thư mục task hoặc PR description):

```yaml
handoff_id: "P41-03-H07"
article_id: "P41.03"
from_agent: "Devin"
to_agent: "Claude Sonnet 5.6"
pipeline_step: 16
status: "ready_for_review"   # draft | blocked | ready_for_review | changes_requested | approved
artifact_paths:
  - "research/P41.03/src/algo.cpp"
  - "research/P41.03/bench/results_raw.csv"
claims_to_verify:
  - "Thời gian cập nhật trung bình O(sqrt(m)) trên đồ thị ngẫu nhiên và scale-free."
known_issues_or_risks:
  - "Chưa test trên đồ thị đối kháng adaptive."
repro_command: "python3 bench/run_all.py --seed 42 --runs 10"
```

### 5.4. Quản lý giả thuyết, trích dẫn, version control và chống trùng lặp

- **Hypothesis Registry (`hypotheses.yaml`):** Mỗi giả thuyết có ID duy nhất (`H-P41.03-01`), trạng thái (`proposed`, `testing`, `refuted`, `supported`, `merged`), lý do bị bác bỏ và commit/artifact gắn kèm. **Không xóa** giả thuyết bị bác bỏ để tránh Agent khác đề xuất lại.
- **Citation Ledger (`references.bib`):** Mọi nguồn đưa vào bài viết phải có `verified_by` (Agent + ngày kiểm tra) và `access_type` (`doi`, `arxiv`, `publisher`, `book`, `official_doc`). Cấm copy BibTeX chưa xác minh từ bộ nhớ mô hình.
- **Version Control:**
  - Nhánh chính (`main`) chỉ chứa tài liệu/code đã qua review gate.
  - Nhánh nghiên cứu đặt theo quy ước: `research/<article_id>-<short-slug>`.
  - Mỗi milestone đóng gói bằng tag (`p41.03-v0.1-oracle`, `p41.03-v0.2-validated`).
- **Chống trùng lặp công việc:** Mọi task phải có một bản ghi duy nhất trong issue/board với `owner_agent`, `input_commit`, `lock_until` để hai Agent không viết lại cùng một module hoặc benchmark song song sai phiên bản.

### 5.5. Quy trình xử lý bất đồng (Disagreement Resolution Protocol)

1. **Mức 1 — Bất đồng về sự kiện/kết quả (code, test, số đo, trích dẫn):** Giải quyết bằng **kiểm chứng cơ học** (chạy lại script có seed cố định, mở DOI/arXiv gốc, kiểm tra bằng oracle). Không biểu quyết bằng lời.
2. **Mức 2 — Bất đồng về chứng minh toán học:** Agent phản biện phải chỉ ra chính xác **dòng/bổ đề/bước suy luận** bị lỗi hoặc cung cấp phản ví dụ. Bên bảo vệ chỉ được phản bác bằng chứng minh sửa lỗi hoặc formal proof; nếu chưa ngã ngũ, đánh dấu `BLOCKED — Proof Disputed`.
3. **Mức 3 — Bất đồng về hướng nghiên cứu, phạm vi hoặc đánh giá giá trị novelty:** Trình hai phương án ngắn gọn (kèm bằng chứng và rủi ro) lên **Research Lead** quyết định và ghi lại vào `decision_log.md`.

---

## 6. Hệ thống chấm điểm và kiểm định định lượng (Rubric & Hard Gates)

### 6.1. Nguyên tắc chấm điểm không bù trừ (Non-Compensatory Hard Gates)

- **Thang điểm tiêu chí:** Mỗi tiêu chí được chấm từ `0` đến `4`:
  - `0` — Thiếu hoặc sai nghiêm trọng (FAIL).
  - `1` — Yếu, nhiều lỗ hổng chưa kiểm chứng.
  - `2` — Đạt mức tối thiểu để tiếp tục sửa (`Draft`/`Internal Review`).
  - `3` — Tốt, rõ ràng, có bằng chứng đầy đủ.
  - `4` — Xuất sắc, chặt chẽ, vượt chuẩn tham chiếu.
- Công thức quy đổi về thang 100: $\text{Tổng điểm} = \sum_{i} \left(\frac{s_i}{4} \times w_i\right)$, trong đó $s_i \in \{0,1,2,3,4\}$ và $\sum_i w_i = 100$.
- **Luật Hard Gate:** Nếu bất kỳ tiêu chí có đánh dấu **[HG]** rơi vào điều kiện **FAIL bắt buộc**, bài viết **tự động bị giữ ở trạng thái `Draft` hoặc `Rejected`** bất kể tổng điểm cao tới đâu. Không được dùng `Writing Quality` hay `Experimental Rigor` để bù cho lỗi `Mathematical Correctness`, `Algorithmic Correctness`, `Proof Quality` hay `Novelty` gian lận.

### 6.2. Rubric Track A — ICPC / Competitive Programming (100 điểm)

| Tiêu chí | Trọng số ($w_i$) | Mô tả mức đạt tốt (3–4/4) | Điều kiện trừ điểm | Điều kiện **FAIL bắt buộc [HG]** |
|---|---|---|---|---|
| **Mathematical Correctness [HG]** | 15 | Mô hình, công thức, biên và bất biến hoàn toàn chính xác. | Ký hiệu thiếu nhất quán hoặc thiếu điều kiện biên nhỏ (-1). | Sai định lý, sai mô hình hoặc áp dụng sai tiền điều kiện. |
| **Algorithmic Correctness [HG]** | 15 | Thuật toán cho kết quả đúng trên mọi input hợp lệ, kể cả edge cases. | Bỏ sót edge case phụ dễ vá (-1). | Có ít nhất 1 phản ví dụ hợp lệ chưa xử lý. |
| **Proof Quality [HG]** | 12 | Chứng minh súc tích, chặt chẽ, chỉ rõ invariant/quy nạp/exchange argument. | Lược bỏ bước trung gian không quá khó (-1). | Chỉ nêu trực giác, không chứng minh bước then chốt hoặc chứng minh vòng. |
| **Complexity Analysis [HG]** | 10 | Đúng cận time/space (bao gồm amortized, worst-case và log/constant cần thiết). | Thiếu phân tích bộ nhớ phụ (-1). | Sai bậc độ phức tạp dẫn đến đánh giá sai AC/TLE. |
| **Implementation Quality [HG]** | 15 | Code C++17/20 (và Java khi phù hợp) sạch, biên dịch `-O2 -Wall -Wextra` không UB. | Đặt tên khó đọc hoặc thiếu chú thích đoạn nhạy cảm (-1). | Không biên dịch được, có UB nghiêm trọng hoặc sai khác với thuật toán mô tả. |
| **Testing / Validation Rigor** | 12 | Có kiểm thử phù hợp; oracle/checker độc lập khi khả thi; property/randomized/stress tests có seed và phạm vi rõ. | Thiếu một lớp kiểm thử phù hợp (-1). | Không có bất kỳ kiểm tra phù hợp nào cho implementation hoặc không giải trình được phương án thay thế. |
| **Benchmark Quality** | 5 | Đo hiệu năng hợp lý khi bài có hằng số/bộ nhớ chặt. | Đo chưa tách IO (-1). | (Không Hard Gate; áp dụng theo điều kiện bài). |
| **Reproducibility** | 5 | Kèm seed, cờ biên dịch và lệnh chạy tái lập test. | Thiếu phiên bản compiler (-1). | Không thể chạy lại bằng hướng dẫn cung cấp. |
| **Literature / Reference Coverage** | 3 | Có nguồn gốc thuật toán và $\ge 3$ bài tập thật liên quan. | Thiếu 1 bài tập hoặc link editorial (-1). | Gắn URL/mã bài bịa đặt. |
| **Writing Quality** | 5 | Mạch lạc, đúng thuật ngữ tiếng Việt chuẩn, dễ học cho người đọc đại học/ICPC. | Câu dài dòng hoặc lặp ý (-1). | Mơ hồ khiến người đọc không cài đặt đúng được. |
| **Practical / Contest Significance** | 3 | Nêu rõ khi nào dùng, common mistakes và biến thể hữu ích. | Thiếu common mistakes (-1). | — |
| **Novelty** | 0 | *Không tính điểm trọng số cho Track A* (ưu tiên tính đúng, rõ và tốc độ cài đặt). | — | Tự nhận “thuật toán mới” mà không qua Track B. |

### 6.3. Rubric Track B — Original Algorithm Research (100 điểm)

| Tiêu chí | Trọng số ($w_i$) | Mô tả mức đạt tốt (3–4/4) | Điều kiện trừ điểm | Điều kiện **FAIL bắt buộc [HG]** |
|---|---|---|---|---|
| **Mathematical Correctness [HG]** | 12 | Hình thức hóa chuẩn, mọi giả thiết tường minh, nhất quán mô hình tính toán. | Thiếu định nghĩa ký hiệu phụ (-1). | Sai định lý, sai mô hình hoặc mâu thuẫn cận dưới đã biết. |
| **Algorithmic Correctness [HG]** | 12 | Đặc tả đầy đủ, khớp 1-1 với prototype, xử lý mọi ca suy biến. | Pseudocode thiếu chi tiết nhỏ (-1). | Có phản ví dụ hợp lệ hoặc hành vi không xác định. |
| **Proof Quality [HG]** | 14 | Chứng minh đầy đủ, kiểm toán độc lập không tìm thấy khe hở (khuyến nghị Lean/Coq cho bổ đề lõi). | Thiếu giải thích trực quan bổ trợ (-1). | Bước chứng minh lõi bị gãy, thiếu base case hoặc dựa vào “giả định ngầm”. |
| **Complexity Analysis [HG]** | 10 | Cận time/space/query/update chính xác, khớp với thực nghiệm scaling. | Không nêu rõ phụ thuộc tham số phụ (-1). | Sai cận tiệm cận hoặc giấu chi phí tiền xử lý/bộ nhớ. |
| **Novelty / Positioning [HG có điều kiện]** | 12 | Claim đóng góp được định vị rõ so với công trình gần nhất; chỉ áp Hard Gate khi bài tuyên bố đóng góp mới. | Diễn đạt novelty hơi rộng cần thu hẹp (-1). | Trùng lặp trực tiếp với paper đã có mà không trích dẫn, hoặc thổi phồng cấp độ đóng góp. |
| **Literature Coverage** | 8 | Bao quát paper gốc, SOTA gần nhất, survey và cận dưới liên quan. | Bỏ sót một vài paper thứ yếu (-1). | Chứa citation/DOI giả hoặc chỉ dùng link Google Scholar search. |
| **Experimental Rigor** | 10 | Thiết kế công bằng, tách dev/eval instances, có ablation và kiểm định thống kê. | Thiếu một kiểm định phụ (-1). | Cherry-picking kết quả hoặc dùng baseline yếu có chủ đích. |
| **Evidence / Reproducibility [HG có điều kiện]** | 6 | Với claim thực nghiệm/tính toán: mã, script, seed, dữ liệu hoặc quy trình truy cập và môi trường đủ để kiểm tra lại; bài lý thuyết thuần túy phải cung cấp chứng minh và nguồn thay vì bị buộc có benchmark. | Thiếu chi tiết cấu hình OS (-1). | Không có mã/dữ liệu/lệnh để kiểm chứng claim thực nghiệm. |
| **Implementation Quality** | 4 | Code rõ ràng, kiểm tra sanitizers sạch, có test suite. | Thiếu modularization (-1). | Prototype không chạy được hoặc không khớp thuật toán trong bài. |
| **Benchmark Quality** | 4 | Đa dạng dataset thực & synthetic, bao gồm cả ca thuật toán thua baseline. | Thiếu instance đối kháng (-1). | — |
| **Writing Quality** | 4 | Văn phong khoa học chặt chẽ, tách rõ `established` / `synthesis` / `candidate`. | Lỗi trình bày hoặc bảng khó đọc (-1). | — |
| **Practical Significance** | 4 | Nêu trung thực limitations, threats to validity và giá trị ứng dụng. | Đánh giá ứng dụng chưa cụ thể (-1). | — |

### 6.4. Ngưỡng readiness — dẫn xuất, không phải field (v3.2)

> **v3.2:** Bảng `review_status` cũ bị loại bỏ. Điểm rubric không quyết định verdict; readiness là nhãn dẫn xuất trong report, tính từ `lifecycle` + `rubric.hard_gate_rollup` + điều kiện reviewer. Công thức chuẩn hóa khi có tiêu chí N/A: $Score = 100 	imes rac{\sum_{i \in A} (s_i/4)w_i}{\sum_{i \in A} w_i}$ với $A$ là tập tiêu chí áp dụng; báo `applicable_weight_total`; nếu tổng = 0 thì `score_0_100: null`.

| Nhãn dẫn xuất (chỉ trong report) | Điều kiện tối thiểu |
|---|---|
| `draft` | Bản thảo chưa qua đầy đủ G0–G5 |
| `internal_review` | Đã sẵn sàng cho review nội bộ; chưa hàm ý các Gate đã pass |
| `technically_checked` | Các Gate áp dụng G0–G5 `pass`; evidence đã kiểm tra; không còn lỗi critical chưa giải quyết |
| `research_ready` | G0–G6 áp dụng `pass`; có human expert review phù hợp; tác giả xử lý objections; artifact/reproducibility đáp ứng claim |
| `submission_candidate` | Các yêu cầu trên đạt + G7 được Research Lead chấp thuận + venue fit/ethics/artifact requirements đã kiểm tra |

`submission_candidate` không có nghĩa venue đã nhận. `venue_decision: accepted` chỉ ghi sau thông báo chấp nhận thật. `fail`/`blocked` ở bất kỳ Gate nào ngăn G7 release nhưng không tự động đổi `review_verdict` thành `rejected`.

---

## 7. Bản đồ và danh mục chi tiết các chương P39–P52

Các chương `P39–P52` và toàn bộ 85 đề mục gốc được **giữ nguyên cấu trúc và mã số** để bảo đảm tính ổn định tham chiếu.

> **v3.2 — discovery wrappers:** Các liên kết `google.com/search?q=...` trong mục "Nguồn" của từng đề mục là **discovery wrapper**, đánh dấu `*(discovery)*`, **không phải trích dẫn cuối**. Chúng được kiểm kê trong `P39_V3_2_REFERENCE_AUDIT.md`/CSV; canonical replacement nằm trong discovery backlog (Mục 9.3) cho tới khi được xác minh. Một URL mở được không chứng minh nội dung hỗ trợ claim.

### Bản đồ tập mở rộng

| Mã | Chương | Trọng tâm | Trục chính |
|---|---|---|---|
| P39 | Nền tảng phương pháp nghiên cứu thuật toán | Mô hình tính toán, chứng minh, phân tích, thực nghiệm | A, D |
| P40 | Độ phức tạp tinh và giới hạn thuật toán | Lower bounds, SETH, 3SUM, APSP, FPT | A |
| P41 | Thuật toán đồ thị động | Connectivity, MST, shortest paths, dynamic graph | B, D |
| P42 | Tối ưu hóa trên đồ thị | Flow, matching, cuts, spanners, distance oracles | B, A |
| P43 | Cấu trúc dữ liệu nâng cao | Persistence, succinct structures, range searching, learned indexes | B, D |
| P44 | Quy hoạch động và tối ưu hóa cấu trúc | Monge, SMAWK, Knuth, min-plus, parametric optimization | B, A |
| P45 | Thuật toán chuỗi và chỉ mục nén | Suffix structures, FM-index, grammar compression, edit distance | B, D |
| P46 | Hình học tính toán nâng cao | Arrangements, Voronoi, range searching, kinetic geometry | B |
| P47 | Ngẫu nhiên, xấp xỉ và thuật toán dưới tuyến tính | Randomized, approximation, streaming, property testing | A, B |
| P48 | Thuật toán trực tuyến và lập lịch | Competitive analysis, paging, online matching, online optimization | A, B |
| P49 | Thuật toán song song và phân cấp bộ nhớ | PRAM, work-depth, cache-oblivious, external memory, GPU | B, D |
| P50 | Thuật toán đại số và tính toán số nhanh | Matrix multiplication, tensor rank, FFT, polynomial algorithms | A, B |
| P51 | SAT/SMT, ràng buộc và thuật toán có chứng nhận | CDCL, solver portfolios, proof logging, formal verification | B, C |
| P52 | AI hỗ trợ khám phá thuật toán | Program search, RL, synthesis, NAR, theorem proving, configuration | C |

---

# P39 — Nền tảng phương pháp nghiên cứu thuật toán

### P39.01 — Mô hình tính toán và cách đo chi phí thuật toán (Models of Computation and Cost Models)
- **Khung lý thuyết liên quan:** RAM Model; Word-RAM; Pointer Machine; Comparison Model; Cell-Probe Model; I/O Model; Parallel Computation Model.
- **Nguồn:**
  - [Introduction to Algorithms — MIT Press / CLRS](https://mitpress.mit.edu/9780262046305/introduction-to-algorithms/)
  - [MIT OCW — Introduction to Algorithms (6.006)](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
  - [The Cell-Probe Complexity of Dynamic Data Structures — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dcell-probe%2Bcomplexity%2Bdynamic%2Bdata%2Bstructures)

### P39.02 — Phân tích tiệm cận, cận dưới và chứng minh độ phức tạp (Asymptotic Analysis and Lower-Bound Methods)
- **Khung lý thuyết liên quan:** Big-O/Theta/Omega; Decision-Tree Lower Bounds; Adversary Argument; Information-Theoretic Lower Bounds; Communication-Complexity Lower Bounds; Reduction-Based Lower Bounds.
- **Nguồn:**
  - [CLRS — Introduction to Algorithms](https://mitpress.mit.edu/9780262046305/introduction-to-algorithms/)
  - [The Art of Computer Programming — Donald Knuth](https://www-cs-faculty.stanford.edu/~knuth/taocp.html)
  - [Fine-grained Algorithms and Complexity — Virginia Vassilevska Williams, ICDT 2018](https://doi.org/10.4230/LIPIcs.ICDT.2018.1)
  - [Computational Complexity: A Modern Approach — Arora and Barak (2009)](https://doi.org/10.1017/CBO9780511804090)

### P39.03 — Phân tích khấu hao và cấu trúc dữ liệu tự điều chỉnh (Amortized Analysis and Self-Adjusting Data Structures)
- **Khung lý thuyết liên quan:** Aggregate Method; Accounting Method; Potential Method; Banker’s Method; Physicist’s Method; Self-Adjusting Data Structures.
- **Nguồn:**
  - [Amortized Computational Complexity — Robert E. Tarjan](https://doi.org/10.1137/0606031)
  - [Self-Adjusting Binary Search Trees — Sleator and Tarjan](https://doi.org/10.1137/0214014)
  - [Fibonacci Heaps and Their Uses in Improved Network Optimization Algorithms — Fredman and Tarjan](https://doi.org/10.1145/28869.28874)
  - [CLRS — Amortized Analysis](https://mitpress.mit.edu/9780262046305/introduction-to-algorithms/)

### P39.04 — Ngẫu nhiên hóa, kỳ vọng và đối kháng (Randomization, Expectations and Adversaries)
- **Khung lý thuyết liên quan:** Las Vegas Algorithms; Monte Carlo Algorithms; Expected Analysis; High-Probability Bounds; Yao’s Minimax Principle; Adaptive Adversaries.
- **Nguồn:**
  - [Randomized Algorithms — Motwani and Raghavan](https://www.cambridge.org/core/books/randomized-algorithms/)
  - [Probabilistic Method — Noga Alon and Joel H. Spencer](https://onlinelibrary.wiley.com/doi/book/10.1002/9781119061953)
  - [The Power of Linear-Time Coin-Flipping — Yao, FOCS 1982 (cổng tra cứu tạm thời) — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DYao%2BThe%2BPower%2Bof%2BLinear-Time%2BCoin-Flipping%2B1982)
  - [Randomized Algorithms — Princeton course materials](https://www.cs.princeton.edu/courses/archive/spr06/cos423/)

### P39.05 — Thực nghiệm thuật toán và khả năng tái lập (Experimental Algorithmics and Reproducible Research)
- **Khung lý thuyết liên quan:** Algorithm Engineering; Experimental Design; Statistical Significance; Benchmark Methodology; Ablation Study; Reproducible Computational Science.
- **Nguồn:**
  - [A Guide to Experimental Algorithmics — Catherine C. McGeoch, Cambridge University Press (2012)](https://doi.org/10.1017/CBO9780511843747)
  - [Experimental Algorithmics — Catherine C. McGeoch](https://www.cs.amherst.edu/~ccm/)
  - [Google Benchmark — User Guide](https://github.com/google/benchmark)
  - [ACM Artifact Review and Badging](https://www.acm.org/publications/policies/artifact-review-and-badging-current)

### P39.06 — Từ thuật toán lý thuyết đến thuật toán thực dụng (Algorithm Engineering)
- **Khung lý thuyết liên quan:** Theory-Practice Gap; Cache Locality; Constant-Factor Analysis; Robust Algorithm Engineering; Benchmark-Driven Optimization.
- **Nguồn:**
  - [Algorithm Engineering — Dagstuhl Seminar materials and publications](https://www.dagstuhl.de/)
  - [Engineering External Memory Algorithms — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dengineering%2Bexternal%2Bmemory%2Balgorithms)
  - [Recent Advances in Fully Dynamic Graph Algorithms — Hanauer, Henzinger and Schulz](https://doi.org/10.4230/LIPIcs.SAND.2022.1)

---

# P40 — Độ phức tạp tinh và giới hạn thuật toán

### P40.01 — Độ phức tạp tinh: SETH, 3SUM và giả thuyết APSP (Fine-Grained Complexity)
- **Khung lý thuyết liên quan:** SETH; ETH; 3SUM Conjecture; APSP Conjecture; Fine-Grained Reductions; Subcubic Equivalences.
- **Nguồn:**
  - [Fine-grained Algorithms and Complexity — Vassilevska Williams](https://doi.org/10.4230/LIPIcs.ICDT.2018.1)
  - [On the All-Pairs-Shortest-Paths Problem — Williams and Williams](https://doi.org/10.1145/1806689.1806765)
  - [Edit Distance Cannot Be Computed in Strongly Subquadratic Time (unless SETH is false) — Backurs and Indyk](https://dspace.mit.edu/entities/publication/86183351-7134-4504-997f-cd592cac75a9)
  - [3SUM Is Harder Than Sorting — Grønlund and Pettie](https://doi.org/10.1145/2591796.2591818)

### P40.02 — Các phép quy giảm tinh và chứng minh cận dưới có điều kiện (Fine-Grained Reductions)
- **Khung lý thuyết liên quan:** Many-One Reductions; Fine-Grained Reductions; Subquadratic Reductions; Subcubic Reductions; Conditional Lower Bounds.
- **Nguồn:**
  - [Fine-grained Algorithms and Complexity — ICDT 2018](https://doi.org/10.4230/LIPIcs.ICDT.2018.1)
  - [SETH-based Lower Bounds for Edit Distance and Related Problems — Backurs and Indyk](https://dspace.mit.edu/entities/publication/86183351-7134-4504-997f-cd592cac75a9)
  - [The Complexity of 3SUM — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3D3SUM%2Bfine%2Bgrained%2Bcomplexity%2Bsurvey)

### P40.03 — Thuật toán tham số hóa và tính khả thi FPT (Parameterized Algorithms and FPT)
- **Khung lý thuyết liên quan:** Parameterized Complexity; FPT; W-Hierarchy; Kernelization; Bounded Search Trees; Measure and Conquer.
- **Nguồn:**
  - [Parameterized Algorithms — Cygan et al., Springer](https://doi.org/10.1007/978-3-319-21275-3)
  - [Fundamentals of Parameterized Complexity — Downey and Fellows](https://doi.org/10.1007/978-1-4471-5559-1)
  - [Parameterized Complexity — Downey and Fellows](https://doi.org/10.1007/978-1-4612-0515-9)

### P40.04 — Kernel hóa, kernel hóa đa thức và cận dưới kernel (Kernelization and Kernel Lower Bounds)
- **Khung lý thuyết liên quan:** Polynomial Kernelization; Turing Kernelization; Cross-Composition; OR-Composition; Kernel Lower Bounds; Parameterized Complexity.
- **Nguồn:**
  - [Parameterized Algorithms — Cygan et al.](https://doi.org/10.1007/978-3-319-21275-3)
  - [Fundamentals of Parameterized Complexity — Downey and Fellows](https://doi.org/10.1007/978-1-4471-5559-1)
  - [A Framework for Kernelization Lower Bounds — Bodlaender et al. (cổng tra cứu tạm thời) — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DA%2BFramework%2Bfor%2BKernelization%2BLower%2BBounds%2BBodlaender)

### P40.05 — Treewidth, pathwidth và thuật toán trên phân rã đồ thị (Treewidth-Based Algorithms)
- **Khung lý thuyết liên quan:** Tree Decomposition; Path Decomposition; Treewidth; Pathwidth; Tree Automata; Dynamic Programming on Tree Decompositions.
- **Nguồn:**
  - [A Linear-Time Algorithm for Finding Tree-Decompositions of Small Treewidth — Bodlaender](https://doi.org/10.1137/S0097539793251219)
  - [Efficient and Constructive Algorithms for the Pathwidth and Treewidth of Graphs](https://doi.org/10.1006/jagm.1996.0049)
  - [Parameterized Algorithms — Cygan et al.](https://doi.org/10.1007/978-3-319-21275-3)

### P40.06 — Thuật toán chính xác cho bài toán NP-khó (Exact Exponential-Time Algorithms)
- **Khung lý thuyết liên quan:** Branch and Bound; Measure and Conquer; Inclusion–Exclusion; Subset Convolution; Meet-in-the-Middle; Exponential-Time Hypothesis.
- **Nguồn:**
  - [Exact Exponential Algorithms — Fomin and Kratsch](https://doi.org/10.1007/978-3-642-16533-7)
  - [Parameterized Algorithms — Cygan et al.](https://doi.org/10.1007/978-3-319-21275-3)
  - [The Exponential Time Hypothesis — Impagliazzo and Paturi (cổng tra cứu tạm thời) — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DImpagliazzo%2BPaturi%2BExponential%2BTime%2BHypothesis)

---

# P41 — Thuật toán đồ thị động

### P41.01 — Liên thông động và cầu động (Dynamic Connectivity and Dynamic Bridges)
- **Khung lý thuyết liên quan:** Fully Dynamic Graphs; Euler Tour Trees; Link-Cut Trees; Top Trees; Sparsification; Amortized Analysis.
- **Nguồn:**
  - [Poly-Logarithmic Deterministic Fully-Dynamic Algorithms for Connectivity, MST, 2-Edge and Biconnectivity — Holm, de Lichtenberg and Thorup](https://doi.org/10.1145/502090.502095)
  - [Bản PDF bài Holm–de Lichtenberg–Thorup](https://u.cs.biu.ac.il/~rodittl/p723-holm.pdf)
  - [Recent Advances in Fully Dynamic Graph Algorithms — Hanauer, Henzinger and Schulz](https://doi.org/10.4230/LIPIcs.SAND.2022.1)

### P41.02 — Cây khung nhỏ nhất động (Fully Dynamic Minimum Spanning Forest)
- **Khung lý thuyết liên quan:** Dynamic MST; Replacement Edges; Cut and Cycle Properties; Euler Tour Trees; Sparsification; Randomized Sampling.
- **Nguồn:**
  - [Poly-Logarithmic Deterministic Fully-Dynamic Algorithms — Holm et al.](https://doi.org/10.1145/502090.502095)
  - [Recent Advances in Fully Dynamic Graph Algorithms — SAND 2022](https://doi.org/10.4230/LIPIcs.SAND.2022.1)
  - [Dynamic Graph Algorithms — survey and bibliography](https://arxiv.org/abs/2102.11169)

### P41.03 — Đường đi ngắn nhất động và truy vấn khoảng cách (Dynamic Shortest Paths and Distance Queries)
- **Khung lý thuyết liên quan:** Incremental Algorithms; Decremental Algorithms; Fully Dynamic Algorithms; Distance Oracles; Adaptive Adversary; Approximate Shortest Paths.
- **Nguồn:**
  - [Dynamic Shortest Path and Transitive Closure Algorithms: A Survey](https://arxiv.org/abs/1709.00553)
  - [Dynamic Shortest Paths and Transitive Closure: Algorithmic Techniques and Data Structures](https://doi.org/10.1016/j.jda.2005.12.003)
  - [Fully Dynamic Shortest Path Reporting Against an Adaptive Adversary — SODA 2024](https://doi.org/10.1137/1.9781611977912.108)
  - [Fully Dynamic All-Pairs Shortest Paths with Worst-Case Update-Time Revisited — SODA](https://doi.org/10.1137/1.9781611974782.28)

### P41.04 — Bao đóng bắc cầu và khả đạt động (Dynamic Transitive Closure and Reachability)
- **Khung lý thuyết liên quan:** Boolean Matrix Multiplication; Dynamic Matrix Inverse; Reachability; Algebraic Dynamic Algorithms; Conditional Lower Bounds.
- **Nguồn:**
  - [Dynamic Shortest Path and Transitive Closure Algorithms: A Survey](https://arxiv.org/abs/1709.00553)
  - [Dynamic Shortest Paths and Transitive Closure — Demetrescu and Italiano](https://doi.org/10.1016/j.jda.2005.12.003)
  - [Fine-grained Algorithms and Complexity — Vassilevska Williams](https://doi.org/10.4230/LIPIcs.ICDT.2018.1)

### P41.05 — Ghép cặp động và ghép cặp xấp xỉ (Dynamic Matching)
- **Khung lý thuyết liên quan:** Maximal Matching; Maximum Matching; Approximation Algorithms; Randomized Rounding; Dynamic Graph Data Structures; Recourse Bounds.
- **Nguồn:**
  - [New Deterministic Approximation Algorithms for Fully Dynamic Matching — Bhattacharya, Henzinger and Nanongkai (2016)](https://arxiv.org/abs/1604.05765)
  - [Dynamic Graph Algorithms — recent survey/bibliography](https://arxiv.org/abs/2102.11169)
  - [Online and Dynamic Matching — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Ddynamic%2Bmatching%2Balgorithms%2Bapproximation)

### P41.06 — Đồ thị phẳng động và cấu trúc địa phương (Dynamic Planar Graph Algorithms)
- **Khung lý thuyết liên quan:** Planar Separators; r-Divisions; Planar Duality; Dynamic Distance Oracles; Monge Matrices; Local Reoptimization.
- **Nguồn:**
  - [Single-Source Shortest Paths and Strong Connectivity in Dynamic Planar Graphs](https://doi.org/10.1016/j.jcss.2021.09.008)
  - [On Dynamic Approximate Shortest Paths for Planar Graphs with Worst-Case Costs](https://doi.org/10.1137/1.9781611974331.ch53)
  - [Dynamic Shortest Path and Transitive Closure Algorithms: A Survey](https://arxiv.org/abs/1709.00553)

---

# P42 — Tối ưu hóa trên đồ thị

### P42.01 — Luồng cực đại, lát cắt cực tiểu và thuật toán tiền dòng (Maximum Flow and Minimum Cut)
- **Khung lý thuyết liên quan:** Max-Flow Min-Cut Theorem; Residual Networks; Augmenting Paths; Push–Relabel; Dynamic Trees; Capacity Scaling.
- **Nguồn:**
  - [A New Approach to the Maximum-Flow Problem — Goldberg and Tarjan](https://doi.org/10.1145/48014.61051)
  - [Dinic’s Algorithm — original publication record (cổng tra cứu tạm thời) — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DDinic%2BAlgorithm%2Bfor%2BSolution%2Bof%2Ba%2BProblem%2Bof%2BMaximum%2BFlow%2Bin%2BNetworks%2B1970)
  - [Edmonds–Karp Algorithm — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DEdmonds%2BKarp%2BTheoretical%2BImprovements%2Bin%2BAlgorithmic%2BEfficiency%2Bfor%2BNetwork%2BFlow%2BProblems)
  - [Maximum Flow — MIT OpenCourseWare materials](https://ocw.mit.edu/search/?q=maximum%20flow)

### P42.02 — Ghép cặp cực đại và các biến thể (Maximum Matching and Its Variants)
- **Khung lý thuyết liên quan:** Hall’s Theorem; Augmenting Paths; Blossom Algorithm; Hopcroft–Karp; Primal–Dual Method; Matching Polytope.
- **Nguồn:**
  - [An n^(5/2) Algorithm for Maximum Matchings in Bipartite Graphs — Hopcroft and Karp](https://doi.org/10.1137/0202019)
  - [Paths, Trees, and Flowers — Jack Edmonds, Canadian Journal of Mathematics 17 (1965): 449–467](https://doi.org/10.4153/CJM-1965-045-4)
  - [Matching Theory — Lovász and Plummer](https://www.elsevier.com/books/matching-theory/lovasz/978-0-444-87916-9)

### P42.03 — Luồng chi phí nhỏ nhất và tối ưu hóa mạng (Minimum-Cost Flow and Network Optimization)
- **Khung lý thuyết liên quan:** Linear Programming; LP Duality; Reduced Costs; Potentials; Successive Shortest Augmenting Path; Cost Scaling; Network Simplex.
- **Nguồn:**
  - [Network Flows: Theory, Algorithms, and Applications — Ahuja, Magnanti and Orlin](https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003286)
  - [A Polynomial Time Primal Network Simplex Algorithm — Orlin (cổng tra cứu tạm thời) — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DOrlin%2Bprimal%2Bnetwork%2Bsimplex%2Balgorithm)
  - [Introduction to Linear Optimization — Bertsimas and Tsitsiklis](https://athenasc.com/linoptbook.html)

### P42.04 — Bộ co giãn đồ thị và bộ tiên tri khoảng cách (Graph Spanners and Distance Oracles)
- **Khung lý thuyết liên quan:** Metric Embeddings; Stretch; Sparse Spanners; Thorup–Zwick Oracles; Doubling Dimension; Separator-Based Oracles.
- **Nguồn:**
  - [Approximate Distance Oracles — Thorup and Zwick](https://doi.org/10.1145/1039488.1039493)
  - [Spanners and Sparse Graph Approximation — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dgraph%2Bspanners%2Bsurvey%2Bdistance%2Boracles)
  - [The Design of Approximation Algorithms — Williamson and Shmoys](https://www.cambridge.org/core/books/design-of-approximation-algorithms/)

### P42.05 — Bài toán lát cắt, phân hoạch và liên thông bền vững (Cuts, Sparsest Cut and Robust Connectivity)
- **Khung lý thuyết liên quan:** Edge Connectivity; Vertex Connectivity; Cut Sparsifiers; Spectral Graph Theory; Cheeger Inequality; Semidefinite Programming.
- **Nguồn:**
  - [Minimum Cuts in Near-Linear Time — David R. Karger (arXiv:cs/9812007; J. ACM 47(1), 2000)](https://arxiv.org/abs/cs/9812007)
  - [A Simple Algorithm for Minimum Cuts in Near-Linear Time — LIPIcs SWAT 2020](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SWAT.2020.12)
  - [Spectral Graph Theory — Fan Chung](https://www.ams.org/books/cbms/92/)
  - [Graph Sparsification — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dgraph%2Bsparsification%2Bsurvey)

### P42.06 — Đường đi nhiều tiêu chí và tối ưu hóa đa mục tiêu trên đồ thị (Multiobjective Graph Optimization)
- **Khung lý thuyết liên quan:** Pareto Optimality; Multiobjective Shortest Paths; Label-Setting; Approximate Pareto Sets; Multi-Criteria Optimization.
- **Nguồn:**
  - [Multiobjective Shortest Paths — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dmultiobjective%2Bshortest%2Bpath%2Bsurvey)
  - [Approximation Algorithms — Vazirani](https://doi.org/10.1007/978-3-662-04565-7)
  - [Multiobjective Optimization — Ehrgott](https://link.springer.com/book/10.1007/978-3-662-08994-8)

---

# P43 — Cấu trúc dữ liệu nâng cao

### P43.01 — Cấu trúc dữ liệu bền vững và cấu trúc dữ liệu phiên bản (Persistent Data Structures)
- **Khung lý thuyết liên quan:** Partial Persistence; Full Persistence; Confluent Persistence; Path Copying; Fat Nodes; Functional Data Structures.
- **Nguồn:**
  - [Making Data Structures Persistent — Driscoll, Sarnak, Sleator and Tarjan](https://doi.org/10.1016/0022-0000(89)90034-2)
  - [Purely Functional Data Structures — Chris Okasaki](https://www.cs.cmu.edu/~rwh/theses/okasaki.pdf)
  - [Persistent Data Structures — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dpersistent%2Bdata%2Bstructures%2Bsurvey)

### P43.02 — Cấu trúc dữ liệu ngắn gọn và phép rank/select (Succinct Data Structures)
- **Khung lý thuyết liên quan:** Succinct Data Structures; Rank/Select; Entropy Bounds; Elias–Fano Encoding; Compressed Indexes; Word-RAM.
- **Nguồn:**
  - [Succinct Data Structures — Navarro and Mäkinen](https://doi.org/10.1016/j.tcs.2007.06.002)
  - [Wavelet Trees for All — Navarro](https://doi.org/10.1016/j.jda.2013.07.004)
  - [Wavelet Trees: A Survey — Makris](https://doi.org/10.2298/CSIS110606004M)

### P43.03 — Wavelet tree, wavelet matrix và truy vấn đoạn (Wavelet Trees and Range Queries)
- **Khung lý thuyết liên quan:** Wavelet Tree; Wavelet Matrix; Range Quantile; Range Next-Value; Rank/Select; Succinct Indexing.
- **Nguồn:**
  - [New Algorithms on Wavelet Trees and Applications to Information Retrieval](https://doi.org/10.1016/j.tcs.2011.12.002)
  - [Wavelet Trees for All — Navarro](https://doi.org/10.1016/j.jda.2013.07.004)
  - [Improved Parallel Construction of Wavelet Trees and Rank/Select Structures](https://doi.org/10.1016/j.ic.2020.104516)

### P43.04 — Truy vấn hình học và truy vấn phạm vi động (Range Searching Data Structures)
- **Khung lý thuyết liên quan:** Range Trees; Orthogonal Range Searching; Fractional Cascading; Segment Trees; Priority Search Trees; Geometric Divide and Conquer.
- **Nguồn:**
  - [Computational Geometry: Algorithms and Applications — de Berg et al.](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [Data Structures for Range-Aggregate Extent Queries](https://doi.org/10.1016/j.comgeo.2009.08.001)
  - [Range Searching — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Drange%2Bsearching%2Bdata%2Bstructures%2Bsurvey)

### P43.05 — Cây tìm kiếm số nguyên và cấu trúc predecessor (Integer Searching and Predecessor Structures)
- **Khung lý thuyết liên quan:** Fusion Trees; Van Emde Boas Trees; Y-Fast Tries; X-Fast Tries; Cell-Probe Complexity; Word-RAM.
- **Nguồn:**
  - [The Complexity of Maintaining Information in Data Structures — Fredman and Saks](https://doi.org/10.1145/73007.73040)
  - *Surpassing the Information Theoretic Barrier with Fusion Trees* — Fredman and Willard, *J. Comput. System Sci.*, 47 (1993), pp. 424–436 (chưa gắn DOI; tra cứu tại [SIAM citation context](https://epubs.siam.org/doi/10.1137/S0097539797322425)).
  - [Integer Sorting and Information Theoretic Models — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dinteger%2Bpredecessor%2Bdata%2Bstructures%2Bsurvey)

### P43.06 — Chỉ mục học được và cấu trúc dữ liệu dựa trên mô hình (Learned Indexes)
- **Khung lý thuyết liên quan:** Learned Indexes; Data-Structure Learning; Piecewise Linear Models; Error-Bounded Search; Distribution-Aware Indexing; Model Robustness.
- **Nguồn:**
  - [The Case for Learned Index Structures — Kraska et al.](https://arxiv.org/abs/1712.01208)
  - [A Survey of Learned Indexes — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dsurvey%2Blearned%2Bindex%2Bstructures)
  - [The PGM-index: a fully-dynamic compressed learned index](https://pgm.di.unipi.it/)

---

# P44 — Quy hoạch động và tối ưu hóa cấu trúc

### P44.01 — Ma trận Monge và tính đơn điệu của nghiệm tối ưu (Monge Arrays and Monotone Minima)
- **Khung lý thuyết liên quan:** Monge Property; Total Monotonicity; Quadrangle Inequality; Matrix Searching; SMAWK.
- **Nguồn:**
  - [Geometric Applications of a Matrix-Searching Algorithm — Aggarwal et al.](https://doi.org/10.1007/BF01840359)
  - [SMAWK / Totally Monotone Matrix Searching — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DSMAWK%2Btotally%2Bmonotone%2Bmatrix%2Bsearching)
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)

### P44.02 — Tối ưu quy hoạch động bằng chia để trị (Divide-and-Conquer DP Optimization)
- **Khung lý thuyết liên quan:** Monotone Optima; Divide and Conquer Optimization; Monge Arrays; Matrix Search; Quadrangle Inequality.
- **Nguồn:**
  - [Geometric Applications of a Matrix-Searching Algorithm](https://doi.org/10.1007/BF01840359)
  - [CP-Algorithms — Divide and Conquer DP](https://cp-algorithms.com/dynamic_programming/divide-and-conquer-dp.html)
  - [Monge Arrays and Optimization — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DMonge%2Barrays%2Bdivide%2Band%2Bconquer%2Bdynamic%2Bprogramming)

### P44.03 — Tối ưu Knuth và bài toán quy hoạch động khoảng (Knuth Optimization and Interval DP)
- **Khung lý thuyết liên quan:** Optimal Binary Search Trees; Quadrangle Inequality; Monotone Roots; Interval Dynamic Programming; Optimal Alphabetic Trees.
- **Nguồn:**
  - [Optimum Binary Search Trees — Donald Knuth](https://doi.org/10.1007/BF00264289)
  - [CP-Algorithms — Knuth Optimization](https://cp-algorithms.com/dynamic_programming/knuth-optimization.html)
  - [Dynamic Programming and Optimal Control — Bertsekas](https://www.athenasc.com/dpbook.html)

### P44.04 — Bao lồi động, Li Chao tree và tối ưu chuyển trạng thái tuyến tính (Convex Hull Trick and Li Chao Trees)
- **Khung lý thuyết liên quan:** Convex Hull Trick; Li Chao Segment Tree; Lower Envelopes; Duality Transform; Monotone Queues; Dynamic Line Containers.
- **Nguồn:**
  - [CP-Algorithms — Convex Hull Trick](https://cp-algorithms.com/geometry/convex_hull_trick.html)
  - [USACO Guide — Convex Hull Trick](https://usaco.guide/plat/convex-hull-trick)
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)

### P44.05 — Đại số min-plus, tropical và quy hoạch động bằng phép nhân ma trận (Min-Plus and Tropical Algebra)
- **Khung lý thuyết liên quan:** Tropical Semiring; Min-Plus Convolution; Min-Plus Matrix Multiplication; Algebraic Path Problem; APSP; Distance Product.
- **Nguồn:**
  - [Fine-grained Algorithms and Complexity — Vassilevska Williams](https://doi.org/10.4230/LIPIcs.ICDT.2018.1)
  - [On the All-Pairs-Shortest-Paths Problem — Williams and Williams](https://doi.org/10.1145/1806689.1806765)
  - [Tropical Mathematics — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dtropical%2Balgebra%2Bmin-plus%2Balgorithms%2Bsurvey)

### P44.06 — Tối ưu tham số và tìm kiếm đáp án trong quy hoạch động (Parametric Search and Lagrangian DP)
- **Khung lý thuyết liên quan:** Parametric Search; Lagrangian Relaxation; Aliens Trick; Convex Optimization; Monotone Feasibility; Binary Search on the Answer.
- **Nguồn:**
  - [Parametric Search — Megiddo](https://doi.org/10.1016/0022-0000(83)90002-9)
  - [Dynamic Programming and Optimal Control — Bertsekas](https://www.athenasc.com/dpbook.html)
  - [Lagrangian Relaxation in Combinatorial Optimization — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DLagrangian%2Brelaxation%2Bdynamic%2Bprogramming%2Boptimization)

---

# P45 — Thuật toán chuỗi và chỉ mục nén

### P45.01 — Suffix array, LCP và cấu trúc truy vấn chuỗi (Suffix Arrays and LCP Structures)
- **Khung lý thuyết liên quan:** Suffix Array; LCP Array; Kasai Algorithm; RMQ; Longest Common Extension; Cartesian Tree.
- **Nguồn:**
  - [Suffix Arrays: A New Method for On-Line String Searches — Manber and Myers](https://doi.org/10.1137/0222058)
  - [Algorithms on Strings, Trees, and Sequences — Dan Gusfield (Cambridge, 2010)](https://doi.org/10.1017/CBO9780511574931)
  - [CP-Algorithms — Suffix Array](https://cp-algorithms.com/string/suffix-array.html)

### P45.02 — Suffix tree trực tuyến và chỉ mục đa văn bản (Online Suffix Trees and Generalized Indexes)
- **Khung lý thuyết liên quan:** Suffix Tree; Ukkonen’s Algorithm; Suffix Automaton; Generalized Suffix Tree; Lowest Common Ancestor; Online Algorithms.
- **Nguồn:**
  - [On-line Construction of Suffix Trees — Ukkonen](https://doi.org/10.1007/BF01206331)
  - [Algorithms on Strings, Trees, and Sequences — Dan Gusfield](https://doi.org/10.1017/CBO9780511574931)
  - [CP-Algorithms — Suffix Automaton](https://cp-algorithms.com/string/suffix-automaton.html)

### P45.03 — FM-index, BWT và tìm kiếm toàn văn nén (FM-Index and Compressed Full-Text Indexing)
- **Khung lý thuyết liên quan:** Burrows–Wheeler Transform; FM-Index; Rank/Select; Backward Search; Entropy Compression; Compressed Suffix Arrays.
- **Nguồn:**
  - [Opportunistic Data Structures with Applications — Ferragina and Manzini](https://doi.org/10.1109/SFCS.2000.892127)
  - [An Experimental Study of a Compressed Index](https://www.sciencedirect.com/science/article/abs/pii/S0020025501000986)
  - [Wavelet Trees for All — Navarro](https://doi.org/10.1016/j.jda.2013.07.004)
  - [FM-index — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DFM-index%2BFerragina%2BManzini%2Bsurvey)

### P45.04 — Nén văn phạm và chỉ mục cho chuỗi lặp (Grammar Compression and Indexing Repetitive Texts)
- **Khung lý thuyết liên quan:** Straight-Line Programs; Grammar-Based Compression; Lempel–Ziv Parsing; Recompression; String Attractors; Compressed Pattern Matching.
- **Nguồn:**
  - [Grammar-Based Compression — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dgrammar%2Bbased%2Bcompression%2Bstring%2Balgorithms%2Bsurvey)
  - [Lempel–Ziv Compression and Its Applications — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DLempel%2BZiv%2Bcompressed%2Btext%2Bindexing%2Bpaper)
  - [String Attractors — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dstring%2Battractors%2Bcompressed%2Btext%2Bindexing)

### P45.05 — Edit distance, LCS và giới hạn độ phức tạp (Edit Distance, LCS and Fine-Grained Barriers)
- **Khung lý thuyết liên quan:** Levenshtein Distance; Longest Common Subsequence; SETH; Fine-Grained Reductions; Banded DP; Bit-Parallel Algorithms.
- **Nguồn:**
  - [Edit Distance Cannot Be Computed in Strongly Subquadratic Time (unless SETH is false)](https://dspace.mit.edu/entities/publication/86183351-7134-4504-997f-cd592cac75a9)
  - [Fine-grained Algorithms and Complexity — Vassilevska Williams](https://doi.org/10.4230/LIPIcs.ICDT.2018.1)
  - [The Edit Distance — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dedit%2Bdistance%2Balgorithms%2Bsurvey%2Bfine%2Bgrained)

### P45.06 — Băm ngẫu nhiên và đối sánh mẫu xác suất (Randomized Fingerprinting and Pattern Matching)
- **Khung lý thuyết liên quan:** Polynomial Hashing; Fingerprinting; Universal Hashing; Monte Carlo Algorithms; Collision Probability; Rabin–Karp.
- **Nguồn:**
  - [Efficient Randomized Pattern-Matching Algorithms — Karp and Rabin](https://doi.org/10.1147/rd.312.0249)
  - [CP-Algorithms — String Hashing](https://cp-algorithms.com/string/string-hashing.html)
  - [Randomized Pattern Matching — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Drandomized%2Bpattern%2Bmatching%2BKarp%2BRabin%2Bfingerprints)

---

# P46 — Hình học tính toán nâng cao

### P46.01 — Tính toán hình học chính xác và số học robust (Exact Geometric Computation)
- **Khung lý thuyết liên quan:** Exact Predicates; Robust Predicates; Floating-Point Error Analysis; Adaptive Precision; Rational Arithmetic; Computational Geometry Kernels.
- **Nguồn:**
  - [Computational Geometry: Algorithms and Applications — de Berg et al.](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [CGAL — Manual and Robustness Documentation](https://doc.cgal.org/latest/Manual/devman_robustness.html)
  - [Exact Geometric Computation — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dexact%2Bgeometric%2Bcomputation%2Brobust%2Bpredicates%2Bsurvey)

### P46.02 — Sắp xếp đường thẳng, arrangement và bài toán định vị điểm (Arrangements and Point Location)
- **Khung lý thuyết liên quan:** Line Arrangements; Topological Sweep; Planar Subdivision; Point Location; Kirkpatrick Hierarchy; Trapezoidal Maps.
- **Nguồn:**
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [Optimal Search in a Simplex — Kirkpatrick](https://doi.org/10.1137/0212016)
  - [Arrangements of Lines and Point Location — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Darrangements%2Bof%2Blines%2Bpoint%2Blocation%2Bsurvey)

### P46.03 — Voronoi, Delaunay và cấu trúc lân cận hình học (Voronoi Diagrams and Delaunay Triangulations)
- **Khung lý thuyết liên quan:** Voronoi Diagram; Delaunay Triangulation; Empty-Circle Property; Lifted Paraboloid; Randomized Incremental Construction; Proximity Graphs.
- **Nguồn:**
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [CGAL — 2D and 3D Triangulations](https://doc.cgal.org/latest/Triangulation_2/index.html)
  - [Voronoi Diagrams and Delaunay Triangulations — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DVoronoi%2BDelaunay%2Btriangulation%2Bsurvey)

### P46.04 — Truy vấn phạm vi hình học và tìm kiếm không gian (Geometric Range Searching)
- **Khung lý thuyết liên quan:** Orthogonal Range Searching; Range Trees; kd-Trees; Partition Trees; Cuttings; Shallow-Cuttings; $\varepsilon$-Nets.
- **Nguồn:**
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [Data Structures for Range-Aggregate Extent Queries](https://doi.org/10.1016/j.comgeo.2009.08.001)
  - [Range Searching — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dgeometric%2Brange%2Bsearching%2Bsurvey%2Bpartition%2Btrees)

### P46.05 — Bao lồi động và hình học trực tuyến (Dynamic Convex Hulls)
- **Khung lý thuyết liên quan:** Convex Hull; Dynamic Geometric Data Structures; Overmars–van Leeuwen Structure; Divide and Conquer; Amortized Analysis; Point-Line Duality.
- **Nguồn:**
  - [Dynamic Algorithms in Computational Geometry — Chiang and Tamassia](https://doi.org/10.1109/5.163409)
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [Dynamic Convex Hull — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Ddynamic%2Bconvex%2Bhull%2BOvermars%2Bvan%2BLeeuwen)

### P46.06 — Cấu trúc dữ liệu động cho vật thể chuyển động (Kinetic Data Structures)
- **Khung lý thuyết liên quan:** Kinetic Data Structures; Certificates; Event Queues; Failure Events; Combinatorial Changes; Kinetic Graphs.
- **Nguồn:**
  - [Kinetic Data Structures — Basch, Guibas and Hershberger (cổng tra cứu tạm thời) — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DBasch%2BGuibas%2BHershberger%2BKinetic%2BData%2BStructures)
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [Kinetic Data Structures — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dkinetic%2Bdata%2Bstructures%2Bsurvey)

---

# P47 — Ngẫu nhiên, xấp xỉ và thuật toán dưới tuyến tính

### P47.01 — Thuật toán ngẫu nhiên cho lát cắt cực tiểu (Randomized Minimum-Cut Algorithms)
- **Khung lý thuyết liên quan:** Random Contraction; Karger’s Algorithm; Probability Amplification; Edge Sampling; Cut Counting; High-Probability Analysis.
- **Nguồn:**
  - [Global Minimum Cuts in RNC, and Other Ramifications of a Simple Min-Cut Algorithm — Karger](https://doi.org/10.1145/201019.201027)
  - [Minimum Cuts in Near-Linear Time — Karger (arXiv:cs/9812007)](https://arxiv.org/abs/cs/9812007)
  - [Randomized Algorithms — Motwani and Raghavan](https://www.cambridge.org/core/books/randomized-algorithms/)

### P47.02 — Khử ngẫu nhiên và phương pháp kỳ vọng có điều kiện (Derandomization)
- **Khung lý thuyết liên quan:** Method of Conditional Expectations; Limited Independence; Pairwise Independence; Pseudorandom Generators; Expander Walks; Randomized-to-Deterministic Transformations.
- **Nguồn:**
  - [The Probabilistic Method — Alon and Spencer](https://onlinelibrary.wiley.com/doi/book/10.1002/9781119061953)
  - [Pseudorandomness — Salil Vadhan](https://www.cambridge.org/core/books/pseudorandomness/)
  - [Randomized Algorithms — Motwani and Raghavan](https://www.cambridge.org/core/books/randomized-algorithms/)

### P47.03 — Xấp xỉ set cover và tối ưu hóa bằng LP (Approximation Algorithms and LP Rounding)
- **Khung lý thuyết liên quan:** Greedy Approximation; LP Relaxation; LP Rounding; Primal–Dual Schema; Dual Fitting; Integrality Gap; PCP Theorem.
- **Nguồn:**
  - [A Threshold of ln n for Approximating Set Cover — Feige](https://doi.org/10.1145/285055.285059)
  - [Approximation Algorithms — Vijay V. Vazirani](https://doi.org/10.1007/978-3-662-04565-7)
  - [The Design of Approximation Algorithms — Williamson and Shmoys](https://www.cambridge.org/core/books/design-of-approximation-algorithms/)

### P47.04 — PTAS, FPTAS và thuật toán xấp xỉ cho tối ưu tổ hợp (Approximation Schemes)
- **Khung lý thuyết liên quan:** PTAS; FPTAS; EPTAS; APX; Gap Reductions; Polynomial-Time Approximation; Approximation-Preserving Reductions.
- **Nguồn:**
  - [Approximation Algorithms — Vazirani](https://doi.org/10.1007/978-3-662-04565-7)
  - [The Design of Approximation Algorithms — Williamson and Shmoys](https://www.cambridge.org/core/books/design-of-approximation-algorithms/)
  - [Approximation Schemes — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DPTAS%2BFPTAS%2Bapproximation%2Bschemes%2Bsurvey)

### P47.05 — Thuật toán streaming và sketching (Data Stream Algorithms)
- **Khung lý thuyết liên quan:** Streaming Model; AMS Sketch; Count-Min Sketch; Frequency Moments; Heavy Hitters; Distinct Elements; Turnstile Streams.
- **Nguồn:**
  - [An Improved Data Stream Summary: The Count-Min Sketch and Its Applications](https://doi.org/10.1016/j.jalgor.2003.12.001)
  - [Probabilistic Counting Algorithms for Database Applications — Flajolet and Martin](https://doi.org/10.1016/0022-0000(85)90041-8)
  - [The Space Complexity of Approximating the Frequency Moments — Alon, Matias and Szegedy (Princeton record)](https://collaborate.princeton.edu/en/publications/the-space-complexity-of-approximating-the-frequency-moments-2/)
  - [Data Stream Algorithms — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Ddata%2Bstream%2Balgorithms%2Bsurvey%2Bsketching)

### P47.06 — Kiểm thử thuộc tính và thuật toán đồ thị dưới tuyến tính (Property Testing and Sublinear Graph Algorithms)
- **Khung lý thuyết liên quan:** Property Testing; Query Complexity; $\varepsilon$-Farness; Sublinear Algorithms; Random Sampling; Graph Property Testing.
- **Nguồn:**
  - [Combinatorial Property Testing — Oded Goldreich](https://eccc.weizmann.ac.il/report/1997/056/)
  - [Property Testing: A Learning Theory Perspective — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dproperty%2Btesting%2Bgraphs%2Bsublinear%2Balgorithms%2Bsurvey)
  - [Sublinear Algorithms — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dsublinear%2Balgorithms%2Bsurvey%2Bgraph%2Bproperties)

### P47.07 — Tối ưu hàm dưới mô-đun và tham lam liên tục (Submodular Optimization)
- **Khung lý thuyết liên quan:** Submodularity; Diminishing Returns; Greedy Approximation; Continuous Greedy; Multilinear Extension; Matroid Constraints.
- **Nguồn:**
  - [An Analysis of Approximations for Maximizing Submodular Set Functions — Nemhauser, Wolsey and Fisher](https://doi.org/10.1007/BF01588971)
  - [Submodular Function Maximization — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dsubmodular%2Bfunction%2Bmaximization%2Bsurvey)
  - [Approximation Algorithms — Vazirani](https://doi.org/10.1007/978-3-662-04565-7)

---

# P48 — Thuật toán trực tuyến và lập lịch

### P48.01 — Phân tích cạnh tranh và bài toán thuê hay mua (Competitive Analysis and Ski Rental)
- **Khung lý thuyết liên quan:** Competitive Ratio; Adversarial Model; Deterministic Online Algorithms; Randomized Online Algorithms; Yao’s Principle; Regret.
- **Nguồn:**
  - [Online Computation and Competitive Analysis — Borodin and El-Yaniv](https://doi.org/10.1017/CBO9780511546892)
  - [The Ski-Rental Problem — Cambridge University Press](https://doi.org/10.1017/9781009349178.003)
  - [Controlling Tail Risk in Online Ski-Rental — SODA 2024](https://doi.org/10.1137/1.9781611977912.147)

### P48.02 — Phân trang, bộ nhớ đệm và chính sách thay thế trực tuyến (Paging and Online Caching)
- **Khung lý thuyết liên quan:** Paging; LRU; FIFO; Marking Algorithms; Competitive Ratio; Resource Augmentation; Adversarial Sequences.
- **Nguồn:**
  - [Amortized Efficiency of List Update and Paging Rules — Sleator and Tarjan](https://doi.org/10.1137/0214032)
  - [Online Computation and Competitive Analysis — Borodin and El-Yaniv](https://doi.org/10.1017/CBO9780511546892)
  - [Competitive Analysis of Paging Algorithms — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dpaging%2Balgorithms%2Bcompetitive%2Banalysis%2Bsurvey)

### P48.03 — Ghép cặp trực tuyến và phân bổ quảng cáo (Online Bipartite Matching)
- **Khung lý thuyết liên quan:** Online Bipartite Matching; Ranking Algorithm; Primal–Dual; Randomized Rounding; Ad Allocation; Competitive Analysis.
- **Nguồn:**
  - [An Optimal Algorithm for On-line Bipartite Matching — Karp, Vazirani and Vazirani](https://doi.org/10.1145/100216.100262)
  - [Online Matching and Ad Allocation — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Donline%2Bbipartite%2Bmatching%2Bad%2Ballocation%2Bsurvey)
  - [Online Computation and Competitive Analysis — Borodin and El-Yaniv](https://doi.org/10.1017/CBO9780511546892)

### P48.04 — Đóng gói trực tuyến và phân hoạch tài nguyên (Online Bin Packing)
- **Khung lý thuyết liên quan:** Online Bin Packing; Harmonic Algorithms; Competitive Ratio; Resource Augmentation; Randomized Packing; Advice Complexity.
- **Nguồn:**
  - [Online Computation and Competitive Analysis — Borodin and El-Yaniv](https://doi.org/10.1017/CBO9780511546892)
  - [Mathematical Discoveries from Program Search with Large Language Models — FunSearch (case study AI khám phá heuristic bin packing)](https://www.nature.com/articles/s41586-023-06924-6)
  - [Online Bin Packing — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Donline%2Bbin%2Bpacking%2Bsurvey%2Bcompetitive%2Bratio)

### P48.05 — Tối ưu hóa trực tuyến và học tăng cường bằng regret (Online Convex Optimization)
- **Khung lý thuyết liên quan:** Online Convex Optimization; Regret Minimization; Follow-the-Regularized-Leader; Online Gradient Descent; Mirror Descent; Adversarial Learning.
- **Nguồn:**
  - [Online Convex Programming and Generalized Infinitesimal Gradient Ascent — Zinkevich](https://doi.org/10.1007/978-3-540-45167-9_3)
  - [Prediction, Learning, and Games — Cesa-Bianchi and Lugosi](https://doi.org/10.1017/CBO9780511546921)
  - [Online Convex Optimization — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Donline%2Bconvex%2Boptimization%2Bsurvey%2Bregret)

### P48.06 — Lập lịch trực tuyến trên máy đơn và máy song song (Online Scheduling)
- **Khung lý thuyết liên quan:** Competitive Scheduling; Preemptive Scheduling; Non-Clairvoyant Scheduling; List Scheduling; Speed Augmentation; Workload Models.
- **Nguồn:**
  - [Scheduling Algorithms — Peter Brucker](https://link.springer.com/book/10.1007/978-3-540-69516-5)
  - [Online Computation and Competitive Analysis — Borodin and El-Yaniv](https://doi.org/10.1017/CBO9780511546892)
  - [Online Scheduling — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Donline%2Bscheduling%2Bcompetitive%2Banalysis%2Bsurvey)

---

# P49 — Thuật toán song song và phân cấp bộ nhớ

### P49.01 — Mô hình PRAM, work-depth và định luật Brent (Parallel Algorithm Models)
- **Khung lý thuyết liên quan:** PRAM; CREW/EREW/CRCW; Work-Depth Model; Brent’s Theorem; Span; Parallel Time; Work Efficiency.
- **Nguồn:**
  - [The Parallel Evaluation of General Arithmetic Expressions — Brent](https://doi.org/10.1145/321812.321815)
  - [Introduction to Parallel Algorithms — Joseph JáJá](https://www.cs.umd.edu/~jaja/BOOK.pdf)
  - [Parallel Algorithms — CMU course materials](https://www.cs.cmu.edu/afs/cs/academic/class/15210-s17/www/)

### P49.02 — Thuật toán cache-oblivious và tối ưu phân cấp bộ nhớ (Cache-Oblivious Algorithms)
- **Khung lý thuyết liên quan:** Ideal-Cache Model; Cache Complexity; Tall-Cache Assumption; Recursive Divide and Conquer; Cache-Obliviousness.
- **Nguồn:**
  - [Cache-Oblivious Algorithms — Frigo, Leiserson, Prokop and Ramachandran](https://doi.org/10.1109/SFFCS.1999.814600)
  - [Bản PDF Cache-Oblivious Algorithms](https://www.fftw.org/~athena/abstracts/abstract12.html)
  - [IEEE Test of Time Award — Cache-Oblivious Algorithms](https://tc.computer.org/tcmf/test-time-1999-award/)

### P49.03 — Thuật toán bộ nhớ ngoài và mô hình I/O (External-Memory Algorithms)
- **Khung lý thuyết liên quan:** I/O Model; Block Transfer; Sorting Bound; B-Trees; Buffer Trees; External-Memory Graph Algorithms.
- **Nguồn:**
  - [The Input/Output Complexity of Sorting and Related Problems — Aggarwal and Vitter](https://doi.org/10.1145/48529.48535)
  - [External Memory Algorithms and Data Structures — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dexternal%2Bmemory%2Balgorithms%2Bsurvey)
  - [Cache-Oblivious Algorithms — Frigo et al.](https://doi.org/10.1109/SFFCS.1999.814600)

### P49.04 — Thuật toán song song cho đồ thị lớn (Parallel Graph Algorithms)
- **Khung lý thuyết liên quan:** Parallel BFS; Parallel Connectivity; Graph Partitioning; Work-Stealing; Bulk Synchronous Parallel; GPU Graph Processing.
- **Nguồn:**
  - [A Data-Driven Model for Comprehensive Modeling of Parallel Graph Algorithms — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dparallel%2Bgraph%2Balgorithms%2Bsurvey%2BGPU)
  - [A Comparison of Parallel Graph Algorithms — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dparallel%2Bgraph%2Balgorithms%2Bconnectivity%2BBFS%2Bpaper)
  - [Graph500 Benchmark](https://graph500.org/)

### P49.05 — Scan, prefix sum, sorting và các primitive song song (Parallel Primitives)
- **Khung lý thuyết liên quan:** Prefix Sum; Scan; Parallel Reduction; Work-Efficient Algorithms; Sorting Networks; Parallel Merge.
- **Nguồn:**
  - [Prefix Sums and Their Applications — Guy E. Blelloch](https://www.cs.cmu.edu/~guyb/papers/Ble93.pdf)
  - [Introduction to Parallel Algorithms — JáJá](https://www.cs.umd.edu/~jaja/BOOK.pdf)
  - [GPU Gems — Parallel Prefix Sum (Scan) with CUDA](https://developer.nvidia.com/gpugems/gpugems3/part-vi-gpu-computing/chapter-39-parallel-prefix-sum-scan-cuda)

### P49.06 — Thuật toán GPU và tối ưu theo kiến trúc phần cứng (GPU Algorithm Design)
- **Khung lý thuyết liên quan:** SIMT; Warp/Wavefront; Memory Coalescing; Occupancy; Roofline Model; Parallel Reduction; GPU Kernel Fusion.
- **Nguồn:**
  - [CUDA C++ Programming Guide](https://docs.nvidia.com/cuda/cuda-c-programming-guide/)
  - [Roofline: An Insightful Visual Performance Model for Multicore Architectures](https://doi.org/10.1145/1498765.1498785)
  - [GPU Gems — NVIDIA](https://developer.nvidia.com/gpugems/gpugems3)

---

# P50 — Thuật toán đại số và tính toán số nhanh

### P50.01 — Nhân ma trận nhanh và thuật toán Strassen (Fast Matrix Multiplication)
- **Khung lý thuyết liên quan:** Bilinear Algorithms; Tensor Rank; Strassen Algorithm; Arithmetic Complexity; Matrix Multiplication Exponent; Laser Method.
- **Nguồn:**
  - [Gaussian Elimination is Not Optimal — Strassen](https://doi.org/10.1007/BF02165411)
  - [Fast Matrix Multiplication: Limitations of the Coppersmith–Winograd Method](https://doi.org/10.1145/2746539.2746554)
  - [AlphaTensor — Discovering Faster Matrix Multiplication Algorithms with Reinforcement Learning](https://www.nature.com/articles/s41586-022-05172-4)
  - [AlphaTensor — official code and discovered algorithms — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fgoogle-deepmind%2Falphatensor)

### P50.02 — Hạng tensor và phép phân rã song tuyến tính (Tensor Rank and Bilinear Complexity)
- **Khung lý thuyết liên quan:** Tensor Rank; Tensor Decomposition; Bilinear Complexity; Algebraic Complexity Theory; Group-Theoretic Approach; Symmetry Reduction.
- **Nguồn:**
  - [Discovering Faster Matrix Multiplication Algorithms with Reinforcement Learning — Nature](https://www.nature.com/articles/s41586-022-05172-4)
  - [Fast Matrix Multiplication: Limitations of the Coppersmith–Winograd Method](https://doi.org/10.1145/2746539.2746554)
  - [Algebraic Complexity Theory — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dalgebraic%2Bcomplexity%2Btheory%2Btensor%2Brank%2Bsurvey)

### P50.03 — FFT, NTT và phép nhân đa thức nhanh (Fast Fourier and Number-Theoretic Transforms)
- **Khung lý thuyết liên quan:** Discrete Fourier Transform; Cooley–Tukey FFT; Number-Theoretic Transform; Chinese Remainder Theorem; Convolution Theorem; Polynomial Multiplication.
- **Nguồn:**
  - [An Algorithm for the Machine Calculation of Complex Fourier Series — Cooley and Tukey](https://doi.org/10.1090/S0025-5718-1965-0178586-1)
  - [The Fast Fourier Transform — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DCooley%2BTukey%2BFFT%2Bsurvey%2Bnumber%2Btheoretic%2Btransform)
  - [The Schönhage–Strassen Algorithm — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DSchonhage%2BStrassen%2Bfast%2Bmultiplication%2Balgorithm)
  - [CP-Algorithms — FFT — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fcp-algorithms.com%2Falgebra%2Ffft.html)

### P50.04 — Tính toán đa thức: nhân, chia, nội suy và đánh giá nhiều điểm (Fast Polynomial Algorithms)
- **Khung lý thuyết liên quan:** Product Tree; Remainder Tree; Multipoint Evaluation; Fast Interpolation; Polynomial Modular Arithmetic; Newton Iteration.
- **Nguồn:**
  - [Modern Computer Algebra — von zur Gathen and Gerhard — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fwww.cambridge.org%2Fcore%2Fbooks%2Fmodern-computer-algebra%2F)
  - [Fast Polynomial Arithmetic — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dfast%2Bpolynomial%2Barithmetic%2Bmultipoint%2Bevaluation%2Bsurvey)
  - [CP-Algorithms — Polynomial and FFT-related articles — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fcp-algorithms.com%2Falgebra%2Ffft.html)

### P50.05 — Đại số tuyến tính ngẫu nhiên và hệ tuyến tính thưa (Randomized and Sparse Linear Algebra)
- **Khung lý thuyết liên quan:** Wiedemann Algorithm; Black-Box Linear Algebra; Krylov Subspace; Sparse Matrix; Randomized Preconditioning; Minimal Polynomial.
- **Nguồn:**
  - [Solving Sparse Linear Equations over Finite Fields — Wiedemann](https://doi.org/10.1137/0907047)
  - [Randomized Algorithms for Matrix Computations — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Drandomized%2Balgorithms%2Bmatrix%2Bcomputations%2Bsurvey)
  - [Numerical Linear Algebra — Trefethen and Bau — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fwww.cs.ox.ac.uk%2Fpeople%2Fnick.trefethen%2Ftext.html)

### P50.06 — Thuật toán đại số cho đồ thị và bài toán tổ hợp (Algebraic Graph Algorithms)
- **Khung lý thuyết liên quan:** Matrix-Tree Theorem; Tutte Matrix; Determinant; Exterior Algebra; Algebraic Fingerprinting; Isolation Lemma.
- **Nguồn:**
  - [Algebraic Methods in Combinatorics — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dalgebraic%2Balgorithms%2Bgraph%2Bmatching%2BTutte%2Bmatrix%2Bsurvey)
  - [Randomized Algorithms — Motwani and Raghavan](https://www.cambridge.org/core/books/randomized-algorithms/)
  - [Algebraic Complexity Theory — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dalgebraic%2Bcomplexity%2Bcombinatorial%2Balgorithms)

---

# P51 — SAT/SMT, ràng buộc và thuật toán có chứng nhận

### P51.01 — DPLL, CDCL và bộ giải SAT hiện đại (Modern SAT Solvers)
- **Khung lý thuyết liên quan:** DPLL; Conflict-Driven Clause Learning; Boolean Constraint Propagation; VSIDS; Non-Chronological Backtracking; Restart Strategies.
- **Nguồn:**
  - [GRASP: A Search Algorithm for Propositional Satisfiability — Marques-Silva and Sakallah (cổng tra cứu tạm thời) — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DGRASP%2BA%2BSearch%2BAlgorithm%2Bfor%2BPropositional%2BSatisfiability)
  - [Chaff: Engineering an Efficient SAT Solver — Moskewicz et al.](https://doi.org/10.1145/378239.379017)
  - [MiniSat — source code and documentation — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fniklasso%2Fminisat)

### P51.02 — Bộ giải SMT và lý thuyết mô-đun (Satisfiability Modulo Theories)
- **Khung lý thuyết liên quan:** SMT; DPLL(T); Theory Solvers; EUF; Linear Arithmetic; Bit-Vectors; Arrays; Quantifier Handling.
- **Nguồn:**
  - [Satisfiability Modulo Theories: An Appetizer — Barrett and Tinelli — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fwww.cs.nyu.edu%2F%7Ebarrett%2Fpubs%2FBT18.pdf)
  - [SMT-LIB — Standard and Benchmarks — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fsmt-lib.org%2F)
  - [Z3 Theorem Prover — documentation and source — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FZ3Prover%2Fz3)

### P51.03 — Lập trình ràng buộc và tối ưu hóa tổ hợp (Constraint Programming)
- **Khung lý thuyết liên quan:** Constraint Satisfaction Problems; Arc Consistency; Global Constraints; Domain Filtering; Branch and Bound; CP-SAT.
- **Nguồn:**
  - [Handbook of Constraint Programming — Elsevier — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fwww.elsevier.com%2Fbooks%2Fhandbook-of-constraint-programming%2Frossi%2F978-0-444-52726-4)
  - [MiniZinc — Documentation and Challenge — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fwww.minizinc.org%2F)
  - [Google OR-Tools — CP-SAT — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fdevelopers.google.com%2Foptimization%2Fcp%2Fcp_solver)

### P51.04 — Chứng minh kết quả SAT và định dạng chứng chỉ (Proof-Producing SAT Solvers)
- **Khung lý thuyết liên quan:** Resolution Proofs; DRAT; LRAT; Extended Resolution; Proof Checking; Certified Unsatisfiability.
- **Nguồn:**
  - [DRAT-trim — proof checking tools — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fmarijnheule%2Fdrat-trim)
  - [The DRAT Format and Proof Checking — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3DDRAT%2Bproof%2Bformat%2BSAT%2Bsolvers)
  - [SAT Competition — benchmarks and solver evaluation — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fwww.satcompetition.org%2F)

### P51.05 — Danh mục bộ giải và lựa chọn thuật toán tự động (Solver Portfolios and Algorithm Selection)
- **Khung lý thuyết liên quan:** Algorithm Portfolios; Per-Instance Algorithm Selection; Empirical Hardness Models; Meta-Learning; Algorithm Configuration; Racing Procedures.
- **Nguồn:**
  - [SATzilla: Portfolio-Based Algorithm Selection for SAT — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Focs.aaai.org%2FLibrary%2FJAIR%2FVol32%2Fjair32-014.php)
  - [ParamILS: An Automatic Algorithm Configuration Framework](https://arxiv.org/abs/1401.3492)
  - [Simple Algorithm Portfolio for SAT](https://arxiv.org/abs/1107.0268)
  - [Automatic Construction of Parallel Portfolios via Algorithm Configuration](https://doi.org/10.1016/j.artint.2016.05.004)

### P51.06 — Xác minh hình thức thuật toán và chứng minh máy kiểm tra được (Formal Verification of Algorithms)
- **Khung lý thuyết liên quan:** Hoare Logic; Separation Logic; Refinement; Invariants; Proof Assistants; Isabelle/HOL; Lean; Coq; Dafny.
- **Nguồn:**
  - [Isabelle Archive of Formal Proofs — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fwww.isa-afp.org%2F)
  - [Software Foundations — Coq — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fsoftwarefoundations.cis.upenn.edu%2F)
  - [Lean Theorem Prover — documentation — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Flean-lang.org%2Fdocumentation%2F)
  - [Dafny — language and verifier — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fdafny.org%2F)

---

# P52 — AI hỗ trợ khám phá thuật toán

### P52.01 — Tìm kiếm chương trình và khám phá cấu trúc toán học bằng LLM (LLM-Guided Program Search)
- **Khung lý thuyết liên quan:** Program Search; Evolutionary Search; Large Language Models; Systematic Evaluation; Search in Program Space; Human-in-the-Loop Discovery.
- **Nguồn:**
  - [Mathematical Discoveries from Program Search with Large Language Models — FunSearch](https://www.nature.com/articles/s41586-023-06924-6)
  - [AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery — Novikov et al. / Google DeepMind (2025)](https://arxiv.org/abs/2506.13131)
  - [FunSearch — PubMed record — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fpubmed.ncbi.nlm.nih.gov%2F38096900%2F)
  - [Generative Modeling for Mathematical Discovery — IAIFI — discovery](https://www.google.com/search?q=https%3A%2F%2Fresearch.iaifi.org%2Fposts%2Fgenerative-modeling-for-mathematical-discovery%2F)

### P52.02 — Khám phá thuật toán bằng học tăng cường và tensor game (Reinforcement Learning for Algorithm Discovery)
- **Khung lý thuyết liên quan:** Deep Reinforcement Learning; AlphaZero; Monte Carlo Tree Search; Tensor Rank; Symmetry Reduction; Self-Play; Program Evaluation.
- **Nguồn:**
  - [Discovering Faster Matrix Multiplication Algorithms with Reinforcement Learning — AlphaTensor, Nature](https://www.nature.com/articles/s41586-022-05172-4)
  - [Discovering Novel Algorithms with AlphaTensor — DeepMind — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fdeepmind.google%2Fblog%2Fdiscovering-novel-algorithms-with-alphatensor%2F)
  - [AlphaTensor — Official Repository — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fgoogle-deepmind%2Falphatensor)

### P52.03 — Khám phá thuật toán cấp thấp và tối ưu hóa lệnh máy (Machine-Code-Level Algorithm Discovery)
- **Khung lý thuyết liên quan:** Reinforcement Learning; Instruction-Level Search; Compiler Optimization; Sorting Networks; Formal Equivalence; Microbenchmarking.
- **Nguồn:**
  - [Faster Sorting Algorithms Discovered Using Deep Reinforcement Learning — AlphaDev, Nature — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fwww.nature.com%2Farticles%2Fs41586-023-06004-9)
  - [AlphaDev Discovers Faster Sorting Algorithms — DeepMind — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fdeepmind.google%2Fblog%2Falphadev-discovers-faster-sorting-algorithms%2F)
  - [LLVM libc++ — Standard Library Source — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fllvm%2Fllvm-project%2Ftree%2Fmain%2Flibcxx)

### P52.04 — Tổng hợp chương trình, tìm kiếm tiến hóa và tổng hợp có ví dụ (Program Synthesis and Evolutionary Search)
- **Khung lý thuyết liên quan:** Inductive Program Synthesis; Enumerative Search; Genetic Programming; Combinatorial Search; Neural Program Synthesis; DreamCoder; Library Learning.
- **Nguồn:**
  - [DreamCoder: Growing Generalizable, Interpretable Knowledge with Wake–Sleep Bayesian Program Learning](https://arxiv.org/abs/2006.08381)
  - [Genetic Programming — John R. Koza — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fmitpress.mit.edu%2F9780262111706%2Fgenetic-programming%2F)
  - [Program Synthesis — cổng tra cứu tạm thời — discovery](https://www.google.com/search?q=https%3A%2F%2Fscholar.google.com%2Fscholar%3Fq%3Dprogram%2Bsynthesis%2Bsurvey%2Binductive%2Bprogram%2Bsynthesis)

### P52.05 — Tự động cấu hình, chọn thuật toán và tối ưu siêu tham số (Automated Algorithm Configuration)
- **Khung lý thuyết liên quan:** Algorithm Configuration; Bayesian Optimization; Sequential Model-Based Optimization; Racing; Algorithm Portfolios; Per-Instance Selection.
- **Nguồn:**
  - [ParamILS: An Automatic Algorithm Configuration Framework](https://arxiv.org/abs/1401.3492)
  - [SATzilla: Portfolio-Based Algorithm Selection for SAT — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Focs.aaai.org%2FLibrary%2FJAIR%2FVol32%2Fjair32-014.php)
  - [SMAC — Sequential Model-Based Algorithm Configuration — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fwww.cs.ubc.ca%2Flabs%2Falgorithms%2FProjects%2FSMAC%2F)

### P52.06 — Kiểm chứng thuật toán do AI đề xuất và vòng lặp khám phá có chứng nhận (Verified AI-Generated Algorithms)
- **Khung lý thuyết liên quan:** Formal Methods; Proof-Carrying Code; Theorem Proving; Property-Based Testing; Differential Testing; Translation Validation; Counterexample-Guided Inductive Synthesis.
- **Nguồn:**
  - [Isabelle Archive of Formal Proofs — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fwww.isa-afp.org%2F)
  - [Lean Theorem Prover — Documentation — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Flean-lang.org%2Fdocumentation%2F)
  - [Software Foundations — Coq — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fsoftwarefoundations.cis.upenn.edu%2F)
  - [Hypothesis — Property-Based Testing — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Fhypothesis.readthedocs.io%2F)
  - [AlphaTensor — provably correct algorithm discovery](https://www.nature.com/articles/s41586-022-05172-4)

### P52.07 *(Bổ sung v2.0)* — Suy luận thuật toán bằng mạng nơ-ron và phương pháp lai ký hiệu–nơ-ron (Neural Algorithmic Reasoning & Hybrid Symbolic-Neural)
- **Khung lý thuyết liên quan:** Neural Algorithmic Reasoning (NAR); Graph Neural Networks for Algorithms; Algorithmic Alignment; Out-of-Distribution Generalization; Hybrid Symbolic-Neural Solvers.
- **Nguồn:**
  - [Neural Algorithmic Reasoning — Petar Veličković and Charles Blundell (Patterns 2021; arXiv:2105.02761)](https://arxiv.org/abs/2105.02761)
  - [DOI: 10.1016/j.patter.2021.100273](https://doi.org/10.1016/j.patter.2021.100273)

### P52.08 *(Bổ sung v2.0)* — Chứng minh định lý có AI hỗ trợ và tìm kiếm tính toán tại thời điểm suy luận (AI-Guided Theorem Proving & Test-Time Compute)
- **Khung lý thuyết liên quan:** Formal Theorem Proving; Reinforcement Learning in Proof Assistants; Neuro-Symbolic Geometry; Test-Time Search and Compute; Proof Verification Loops.
- **Nguồn:**
  - [AI achieves silver-medal standard solving International Mathematical Olympiad problems — AlphaProof & AlphaGeometry teams, Google DeepMind](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/)
  - [AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery — Novikov et al. (2025)](https://arxiv.org/abs/2506.13131)
  - [Lean Theorem Prover — Documentation — discovery link, không phải trích dẫn cuối — discovery](https://www.google.com/search?q=https%3A%2F%2Flean-lang.org%2Fdocumentation%2F)

---

## 8. Danh mục khung lý thuyết dùng xuyên chương

Danh mục này dùng làm **taxonomy và hệ thống thẻ (`theory_tags`)** để gắn chéo giữa các bài `P39+`:

- **Toán rời rạc và cấu trúc:** Graph Theory; Extremal Combinatorics; Additive Combinatorics; Matroid Theory; Order Theory; Lattice Theory; Set Systems; Combinatorial Designs; Generating Functions; Discrete Probability.
- **Đại số và số học:** Linear Algebra; Abstract Algebra; Group Theory; Ring Theory; Field Theory; Polynomial Algebra; Tensor Algebra; Tropical Algebra; Number Theory; Finite Fields.
- **Thông tin và xác suất *(bổ sung v2.0)*:** Information Theory; Entropy & Coding; Kolmogorov Complexity; Concentration Inequalities; Probabilistic Method; Randomized Rounding.
- **Tối ưu hóa:** Linear Programming; Integer Programming; Convex Optimization; Combinatorial Optimization; Semidefinite Programming; Lagrangian Duality; Primal–Dual Theory; Submodular Optimization; Multiobjective Optimization.
- **Độ phức tạp và mô hình tính toán:** P versus NP; NP-Completeness; ETH / SETH; Fine-Grained Complexity; Parameterized Complexity; Communication Complexity; Decision-Tree Complexity; Cell-Probe Complexity; I/O Complexity; Circuit Complexity.
- **Thiết kế và phân tích thuật toán:** Divide and Conquer; Greedy Method; Dynamic Programming; Amortized Analysis; Randomized Algorithms; Approximation Algorithms; Online Algorithms; Streaming Algorithms; Parameterized Algorithms; Parallel Algorithms; Distributed Algorithms; Quantum Algorithms; Output-Sensitive Algorithms; Adaptive Algorithms.
- **Xác minh và độ tin cậy:** Loop Invariants; Hoare Logic; Separation Logic; Refinement Calculus; Formal Verification; Proof Assistants; Property-Based Testing; Differential Testing; Metamorphic Testing; Certified Computation.
- **AI và khám phá tự động:** Program Synthesis; Genetic Programming; Evolutionary Search; Reinforcement Learning; Monte Carlo Tree Search; Bayesian Optimization; Algorithm Configuration; Neural-Guided Search; Neural Algorithmic Reasoning; Automated Conjecturing; AI-Guided Theorem Proving; Test-Time Search; Counterexample-Guided Inductive Synthesis.
- **Liên ngành *(bổ sung v2.0)*:** Computational Biology & Sequence Alignment; Algorithmic Game Theory & Mechanism Design; Network Algorithms; Motion Planning & Robotics; Scientific Computing; Urban Routing & Scheduling; Cryptographic & Security Algorithms; Large-Scale Simulation.

---

## 9. Tiêu chuẩn nguồn tham khảo và bảng nguồn nền tảng bổ sung

### 9.1. Thứ tự ưu tiên nguồn

1. **Tầng 1 (Bắt buộc cho claim chính):** Bài báo gốc tại proceedings/tạp chí uy tín (ACM, IEEE, SIAM, Springer, Elsevier, Nature, LIPIcs), DOI xác minh được, arXiv bản đầy đủ đã đọc.
2. **Tầng 2 (Nền tảng lý thuyết & tổng quan):** Sách chuyên khảo chuẩn (CLRS, Arora–Barak, Cover–Thomas, Cygan et al., Lynch, Nielsen–Chuang, Gusfield, Nisan et al., McGeoch) và survey.
3. **Tầng 3 (Thực thi & benchmark):** Thư viện chính thức, tài liệu chính thức (CGAL, Z3, LLVM, CUDA, Lean, Dafny), benchmark công khai (Google Benchmark, Graph500, SMT-LIB, SAT Competition).
4. **Tầng 4 (Chỉ để tra cứu/học thêm):** DBLP, Semantic Scholar, Google Scholar, Papers with Code, `cp-algorithms`, USACO Guide. **Không** được dùng cổng tìm kiếm làm trích dẫn cuối cùng.

### 9.2. Bảng nguồn nền tảng bổ sung cần đối chiếu metadata trước khi trích dẫn (`P53–P56` & `P39–P52`)

| Nguồn (Tên chính xác) | Tác giả / Tổ chức | Năm | DOI / URL trực tiếp | Chủ đề liên quan | Lý do có giá trị |
|---|---|---|---|---|---|
| *A Guide to Experimental Algorithmics* | Catherine C. McGeoch (Cambridge University Press) | 2012 | https://doi.org/10.1017/CBO9780511843747 | Thực nghiệm thuật toán (`P39.05`) | Chuẩn mực phương pháp đo, thiết kế instance, kiểm soát nhiễu và phân tích dữ liệu thực nghiệm. |
| *Computational Complexity: A Modern Approach* | Sanjeev Arora, Boaz Barak (Cambridge University Press) | 2009 | https://doi.org/10.1017/CBO9780511804090 | Lý thuyết độ phức tạp (`P39.02`, `P40`) | Giáo trình nền tảng cho cận dưới, mạch, ngẫu nhiên hóa, PCP và độ phức tạp tính toán. |
| *Elements of Information Theory* (2nd ed.) | Thomas M. Cover, Joy A. Thomas (Wiley, ISBN 978-0-471-24195-9) | 2006 | [PDF học thuật (USTC)](http://staff.ustc.edu.cn/~cgong821/Wiley.Interscience.Elements.of.Information.Theory.Jul.2006.eBook-DDU.pdf) | Lý thuyết thông tin (Trục A, `P43`, `P47`, `P53`) | Căn cứ chuẩn về entropy, mã hóa và cận dưới thông tin; độ phức tạp Kolmogorov thuộc giao điểm với algorithmic information theory, không đồng nhất với Shannon information theory. |
| *Distributed Algorithms* | Nancy A. Lynch (Morgan Kaufmann) | 1996 | https://shop.elsevier.com/books/distributed-algorithms/lynch/978-1-55860-348-6 | Thuật toán phân tán (Trục B, `P54`) | Mô hình hình thức đồng bộ/bất đồng bộ, đồng thuận, lỗi dừng/Byzantine và phương pháp chứng minh I/O automata. |
| *Quantum Computation and Quantum Information* | Michael A. Nielsen, Isaac L. Chuang (Cambridge University Press) | 2010 (ed.) / 2012 (web) | https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE | Thuật toán lượng tử (Trục B, `P54`) | Giáo trình chuẩn cho mạch lượng tử, QFT, tìm kiếm và giới hạn thông tin lượng tử. |
| *Algorithms on Strings, Trees, and Sequences* | Dan Gusfield (Cambridge University Press) | 2010 (ed.) | https://doi.org/10.1017/CBO9780511574931 | Thuật toán chuỗi & Sinh học tính toán (`P45`, `P55`) | Kết nối chặt chẽ suffix trees/LCA với bài toán gióng hàng chuỗi (sequence alignment) trong bioinformatics. |
| *Algorithmic Game Theory* | N. Nisan, T. Roughgarden, É. Tardos, V. V. Vazirani (Cambridge University Press) | 2011 (ed.) | https://doi.org/10.1017/CBO9780511800481 | Kinh tế học thuật toán (Trục E, `P55`) | Cân bằng Nash, thiết kế cơ chế (mechanism design), đấu giá tổ hợp và cân bằng thị trường. |
| *Neural Algorithmic Reasoning* | Petar Veličković, Charles Blundell (*Patterns*) | 2021 | https://arxiv.org/abs/2105.02761 / https://doi.org/10.1016/j.patter.2021.100273 | AI for Algorithms (`P52.07`) | Định hình khung suy luận thuật toán bằng mạng nơ-ron và khả năng tổng quát hóa ngoài phân phối. |
| *AlphaEvolve: A coding agent for scientific and algorithmic discovery* | Alexander Novikov et al. (Google DeepMind) | 2025 | https://arxiv.org/abs/2506.13131 | LLM + Evolutionary Discovery (`P52.01`, `P52.08`) | Minh họa quy trình coding agent tiến hóa kết hợp bộ đánh giá tự động để cải tiến thuật toán và cấu trúc toán học. |
| *Paths, Trees, and Flowers* | Jack Edmonds (*Canadian J. Math.*) | 1965 | https://doi.org/10.4153/CJM-1965-045-4 | Ghép cặp tổng quát (`P42.02`) | Công trình gốc khai sinh thuật toán Blossom và khái niệm tính hiệu quả đa thức. |
| *Minimum Cuts in Near-Linear Time* | David R. Karger (*J. ACM* 47(1)) | 1998 (arXiv) / 2000 (J. ACM) | https://arxiv.org/abs/cs/9812007 | Lát cắt cực tiểu (`P42.05`, `P47.01`) | Công trình gốc cho min-cut gần tuyến tính dựa trên packing cây khung và lấy mẫu ngẫu nhiên. |
| *New Deterministic Approximation Algorithms for Fully Dynamic Matching* | S. Bhattacharya, M. Henzinger, D. Nanongkai | 2016 | https://arxiv.org/abs/1604.05765 | Ghép cặp động (`P41.05`) | Đại diện nhánh thuật toán tất định quan trọng cho fully dynamic matching. |

---

### 9.3. Source ledger và quy tắc xác minh (v3.2)

Mỗi reference được trích trong bài P39+ phải có một dòng trong `literature.sources` (metadata) hoặc `references_audit.csv` với tối thiểu: `citation_key`, `work_id`, `title`, `authors`, `year`, `source_type`, `canonical_url`, `discovery_url`, `doi`, `arxiv_id`, `version_status`, `status`, `verification_scope`, `verified_by`, `checked_at`, `source_role`, `notes`.

- **Canonical scholarly source:** DOI, publisher page, proceedings, journal page, arXiv landing page cho preprint, ISBN/publisher page cho sách.
- **Official project/documentation:** trang dự án/tài liệu chính thức cho software/tool/standard.
- **Discovery URL:** Google Scholar, Google Search, Semantic Scholar query, DBLP search — chỉ để tìm nguồn, không trích dẫn như bằng chứng.
- **Third-party copy:** không ưu tiên nếu publisher/author copy hợp pháp có sẵn.

Quy trình bắt buộc cho từng reference: (1) trích xuất URL + citation label; (2) giải mã wrapper để tìm canonical target nếu đích rõ, nếu không thực hiện tìm kiếm mới — không đoán canonical URL từ title; (3) với URL HTTP, tìm nguồn chính thức/hợp pháp, nếu không xác minh được đánh `unverified`/`rejected` và không dùng làm citation cuối; (4) phân biệt `metadata_verified` (title/DOI/metadata đúng) và `content_verified` (đã mở và xác nhận nội dung hỗ trợ cách bài sử dụng); (5) liên kết preprint/published theo `work_id`, không đếm là hai công trình; (6) ghi `checked_at` theo ngày thực hiện.

**Discovery backlog:** toàn bộ wrapper `google.com/search` trong catalogue §7 và các nguồn chưa tìm được canonical được liệt kê trong `P39_V3_2_REFERENCE_AUDIT.md` + `research/discovery_backlog.md` khi có bài cụ thể. Chúng không được xuất hiện như nguồn đã xác minh.

> **Ghi chú kiểm kê:** URL `http://staff.ustc.edu.cn/...` (Cover–Thomas PDF, Mục 9.2) là HTTP link chưa có canonical replacement đã xác minh → trạng thái `unverified`, không trích dẫn như verified cho tới khi thay bằng bản Wiley/publisher hợp pháp.

---

## 10. Tính tương thích repository, Metadata Schema và bảng thuật ngữ

### 10.1. Cam kết tương thích với `noname254014/cp-algorithms-vi-by-chat`

- **Không** sửa đổi, đổi tên hoặc di chuyển các file trong `P00–P38`.
- **Không** sửa `vi/tool.py` và **không** thay đổi quy tắc đánh dấu tiến độ dịch/biên tập hiện có.
- Mọi bài nghiên cứu mới từ `P39+` được đặt trong không gian riêng, ví dụ:
  ```text
  research/
  └── P41.03-dynamic-shortest-paths/
      ├── README.md              # Bản bài viết Track A hoặc Track B + YAML metadata
      ├── literature_log.md      # Lịch sử tìm kiếm & taxonomy
      ├── references.bib         # Chỉ chứa nguồn đã xác minh
      ├── hypotheses.yaml        # Sổ đăng ký giả thuyết (kể cả đã bác bỏ)
      ├── proof/                 # Chứng minh LaTeX / Lean / Dafny
      ├── src/                   # Prototype C++17/20, Java, oracle
      ├── tests/                 # Generator, differential & stress tests
      ├── bench/                 # Scripts, raw CSV, cấu hình phần cứng
      └── reviews/               # Báo cáo Lead Reviewer, Adversarial Reviewer, decision_log
  ```

### 10.2. Metadata YAML — DEPRECATED, thay bằng Schema v3.2 (Mục 19)

> **DEPRECATED — replaced by Metadata Schema v3.2.** Schema cũ dưới đây chỉ còn giá trị lịch sử; **không** dùng trong template, validator, prompt mới hay CI. Bảng migration đầy đủ tại Mục 19.3.

```yaml
# DEPRECATED — v3.1 schema, kept for migration reference only
article_id: "PXX.YY"
track: "ICPC | Research | Both"        # -> track: icpc | research | both
content_origin: "established | synthesis | candidate"
contribution_class: "none | new_idea | known_variant | empirical_improvement | theoretical_improvement | defensible_scientific_contribution"  # -> contribution_class + contribution_maturity
novelty_status: "unassessed | known | candidate | rejected | validated"   # -> novelty.status + novelty.review_level
review_status: "not_started | draft | in_review | technically_validated | research_ready | publication_candidate"  # REMOVED -> lifecycle.*
rubric_score: null                     # -> rubric.score_0_100
hard_gate_status: "pending | pass | fail"  # -> rubric.hard_gate_rollup + gates[]
reproducibility_level: "none | code_only | runnable_with_seed | artifact_verified"  # -> reproducibility.level
ai_roles_used: []                      # -> ai_use.roles_used + ai_use.runs
```

### 10.3. Bảng thuật ngữ Anh–Việt chuẩn hóa

| Thuật ngữ tiếng Anh | Thuật ngữ tiếng Việt chuẩn dùng trong `P39+` | Ghi chú tránh nhầm lẫn |
|---|---|---|
| Amortized analysis | Phân tích khấu hao | Không dịch là “phân tích trung bình” (average-case khác amortized). |
| Lower bound (conditional / unconditional) | Cận dưới (có điều kiện / không điều kiện) | Cận dưới dựa trên SETH/3SUM luôn là *có điều kiện*. |
| Fine-grained complexity | Độ phức tạp tinh | Khác với phân loại thô P vs NP; phân biệt $n^2$ vs $n^{2-\varepsilon}$. |
| Adaptive adversary | Đối kháng thích nghi | Đối kháng xem được kết quả/đầu ra trước khi chọn bước cập nhật tiếp. |
| Oblivious adversary | Đối kháng mù (không thích nghi) | Chuỗi cập nhật cố định trước khi thuật toán tung đồng xu. |
| Brute-force oracle | Bộ kiểm chứng vét cạn (oracle) | Dùng để kiểm thử sai lệch, không dùng trong benchmark chính. |
| Ablation study | Thực nghiệm bóc tách thành phần | Tắt/thay từng thành phần để đo đóng góp thực. |
| Constant-factor optimization | Tối ưu hằng số thực thi | Không đồng nhất với cải thiện độ phức tạp tiệm cận. |
| Hard gate | Cổng kiểm định bắt buộc | Trượt Hard Gate thì không xét tổng điểm để thông qua. |
| Research gap | Khoảng trống nghiên cứu | Phải có đối chứng literature, không chỉ dựa vào suy đoán chủ quan. |
| Reproducibility | Khả năng tái lập kết quả | Người khác chạy lại đúng lệnh/seed thu được kết luận tương đương. |
| Proof-carrying / certified algorithm | Thuật toán có chứng nhận | Trả kèm chứng chỉ (vd: DRAT/LRAT) cho phép trình kiểm tra độc lập xác minh. |

---

## 11. Tự kiểm tra nội bộ và kiểm soát chất lượng

Phần dưới đây là bản tự kiểm tra cấu trúc theo 5 góc nhìn chuyên môn, **không phải** biên bản phản biện độc lập của giáo sư, reviewer hội nghị hoặc chuyên gia bên ngoài:

1. **Giáo sư Khoa học máy tính (Algorithms & Data Structures):**
   - *Phát hiện:* Bản v1 chỉ dừng ở danh mục tiêu đề và thiếu định nghĩa tính đúng đắn hình thức (invariant/model). Có 4 cặp đề mục giao thoa.
   - *Đã sửa:* Thêm chuẩn Track B đầy đủ (28 mục), bảng phân định ranh giới 4 cặp giao thoa (Mục 1.1) và Hard Gate cho Mathematical Correctness, Algorithmic Correctness, Proof Quality, Complexity Analysis.
2. **Reviewer hội nghị khoa học:**
   - *Phát hiện:* Nhiều link `scholar.google.com/scholar?q=...` không đạt chuẩn trích dẫn học thuật; nguy cơ tổng điểm rubric cao che lấp lỗi chứng minh hoặc thổi phồng tính mới.
   - *Đã sửa:* Thay một số URL bọc Google Search bằng DOI/arXiv trực tiếp khi URL đích được mã hóa rõ; các truy vấn tra cứu còn lại phải được xác minh trước khi dùng làm citation, thiết lập quy tắc **Non-Compensatory Hard Gates** và bảng 5 cấp độ đóng góp.
3. **Chuyên gia thuật toán thi đấu ICPC:**
   - *Phát hiện:* Một cấu trúc quá nặng tính hàn lâm sẽ làm bài ICPC khó đọc và thiếu stress test/oracle/edge cases.
   - *Đã sửa:* Tách riêng **Track A (21 mục)** tối ưu cho học tập và thi đấu, bắt buộc có C++17/20 sạch, edge cases, brute-force oracle, randomized/stress testing và mã bài tập thực tế.
4. **Nhà nghiên cứu AI for Algorithms:**
   - *Phát hiện:* Bản v1 thiếu Neural Algorithmic Reasoning (NAR), AI-guided Theorem Proving, Test-time Search và Hybrid Symbolic-Neural; thiếu quy trình ngăn AI tự xác nhận giả thuyết.
   - *Đã sửa:* Bổ sung `P52.07`, `P52.08`, nguồn `AlphaEvolve (2025)`, `Veličković & Blundell (2021)`, `AlphaProof/AlphaGeometry` và **Cơ chế chống tự xác nhận 5 điểm (Mục 4.1)**.
5. **Người mới tiếp cận tài liệu:**
   - *Phát hiện:* Dễ bị ngợp trước 52 chương và thuật ngữ Anh–Việt pha trộn.
   - *Đã sửa:* Thêm Mục lục rõ ràng, bảng ánh xạ 5 trục A–E, bảng thuật ngữ Anh–Việt chuẩn hóa (Mục 10.3) và phân biệt rõ nội dung `established` / `synthesis` / `candidate`.

---

*Tài liệu này là nền móng quy chuẩn cho `P39+`. Các bản mở rộng tiếp theo (`P40–P56`) phải tuân thủ chuẩn cấu trúc, metadata, quy trình 22 bước, phân quyền Multi-Agent và Hard Gates được quy định tại đây.*

---

## 12. Hiệu chỉnh học thuật bắt buộc: loại hình nghiên cứu và nghĩa vụ chứng cứ

Phần này là quy tắc diễn giải có thẩm quyền đối với các mục trước. Nếu một yêu cầu ở Phần 3, 4 hoặc 6 mâu thuẫn với Phần 12, **áp dụng Phần 12**. Mục đích là tránh áp một khuôn kiểm chứng duy nhất lên các loại đóng góp khác nhau.

### 12.1. Phân loại loại hình nghiên cứu trước khi chọn phương pháp đánh giá

Mỗi bài Track B phải khai báo một `study_type` chính và có thể khai báo tối đa hai loại phụ:

| `study_type` | Đối tượng đóng góp | Nghĩa vụ chứng cứ chính | Không được bắt buộc máy móc |
|---|---|---|---|
| `theory` | Định lý, cận trên/dưới, độ phức tạp, tính xấp xỉ, tính cạnh tranh | Định nghĩa hình thức, giả thiết, phát biểu định lý, chứng minh, mô hình tính toán, quy giảm và đối chiếu literature | Benchmark thực nghiệm, ablation hoặc mã nguồn nếu không cần cho claim |
| `algorithm_design` | Thuật toán mới hoặc biến thể có bảo đảm | Đặc tả, chứng minh đúng, phân tích chi phí, kiểm thử triển khai | Benchmark nếu bài chỉ tuyên bố bảo đảm lý thuyết; tuy nhiên prototype cần thiết nếu claim có khía cạnh triển khai |
| `empirical` | Đánh giá thực nghiệm, so sánh, phân tích hành vi | Câu hỏi thực nghiệm, thiết kế, tập dữ liệu, baseline, protocol, phân tích thống kê, giới hạn suy luận | Chứng minh một định lý thuật toán nếu không có claim lý thuyết |
| `systems` | Hệ thống, thư viện, solver, runtime, kiến trúc phần mềm | Thiết kế hệ thống, workload, baseline, phép đo, tài liệu triển khai, độ tin cậy và artifact | Chứng minh toán học tổng quát cho mọi thành phần nếu không được tuyên bố |
| `learning_based` | Thuật toán có thành phần học, mô hình hoặc chính sách được học | Đặc tả dữ liệu/mô hình, train-validation-test split, leakage controls, seed, nhiều lần chạy, baseline, độ bất định, phân tích tổng quát hóa | Oracle vét cạn cho không gian đầu vào quá lớn; thay bằng checker, property tests, formal constraints hoặc đánh giá phù hợp |
| `survey_synthesis` | Tổng quan, phân loại và tổng hợp nghiên cứu | Chiến lược tìm kiếm, tiêu chí chọn/loại, sơ đồ sàng lọc, bảng trích xuất, đánh giá chất lượng và giới hạn bao phủ | Tuyên bố thuật toán mới hoặc thực nghiệm nguyên bản nếu không thực hiện |
| `application` | Áp dụng thuật toán vào miền thực tế | Mô hình miền, dữ liệu, giả định, baseline chuyên ngành, đánh giá tính phù hợp, tác động và giới hạn | Khái quát hóa kết quả vượt ngoài miền dữ liệu đã kiểm tra |

Một bài có thể là `theory + empirical`, nhưng phải tách rõ định lý được chứng minh và kết quả đo được. Kết quả thực nghiệm không chứng minh một cận tiệm cận; ngược lại, cận tiệm cận không tự động chứng minh hiệu năng thực tế.

### 12.2. Bốn lớp phát biểu và bằng chứng tương ứng

Mỗi claim quan trọng trong Abstract, Introduction, Contributions, Theorem, Experiment và Conclusion phải được phân loại:

1. **Claim định nghĩa (definitional):** đúng theo quy ước hoặc định nghĩa được nêu.
2. **Claim lý thuyết (theoretical):** cần chứng minh, quy giảm hoặc viện dẫn kết quả đã công bố trong đúng mô hình và giả thiết.
3. **Claim thực nghiệm (empirical):** cần dữ liệu, protocol, phép đo, baseline và phân tích phù hợp.
4. **Claim diễn giải/ứng dụng (interpretive):** cần lập luận và bằng chứng trong phạm vi khảo sát; phải nêu giới hạn ngoại suy.

Không được dùng một loại bằng chứng để thay thế loại khác. Ví dụ: 10 triệu test ngẫu nhiên không chứng minh thuật toán đúng với mọi input; một định lý \(O(n\log n)\) không chứng minh implementation nhanh hơn đối thủ trên CPU cụ thể.

### 12.3. Chuẩn phát biểu định lý và chứng minh

Mọi định lý/bổ đề then chốt phải có tối thiểu:

- **Tên và mã định danh:** `Theorem 1`, `Lemma 2`, ...
- **Ngữ cảnh:** mô hình tính toán, miền đầu vào và quy ước.
- **Giả thiết:** liệt kê tường minh, bao gồm giả thiết xác suất hoặc đối kháng nếu có.
- **Kết luận:** phát biểu định lượng chính xác, không dùng cụm từ mơ hồ như “nhanh”, “tối ưu” hoặc “gần tuyến tính” nếu chưa định nghĩa.
- **Chứng minh:** chỉ ra phụ thuộc vào bổ đề nào; mọi phép quy nạp phải có cơ sở và bước quy nạp; mọi phép quy giảm phải nêu ánh xạ, tính bảo toàn và chi phí.
- **Phạm vi:** ghi rõ kết quả là worst-case, expected, high-probability, amortized, average-case hay empirical.
- **Điều kiện áp dụng:** nêu trường hợp không được suy rộng.

Với thuật toán ngẫu nhiên, phải phân biệt:
- Las Vegas: kết quả luôn đúng, thời gian ngẫu nhiên.
- Monte Carlo: thời gian được chặn theo thiết kế, có xác suất sai khác 0.
- Expected time và high-probability bound không tương đương.
- Phải chỉ rõ adversary là oblivious hay adaptive và việc random bits được sinh/tiết lộ ở thời điểm nào.

Với thuật toán xấp xỉ, phải định nghĩa hàm mục tiêu, miền nghiệm khả thi, hướng tối ưu, approximation ratio, trường hợp ratio không xác định và giả thiết về dữ liệu.

Với thuật toán online, phải định nghĩa thứ tự thông tin, thời điểm ra quyết định, adversary model, benchmark offline và competitive ratio/additive constant.

Với thuật toán động, phải tách preprocessing, update, query, space, amortized/worst-case và tính đúng đắn sau từng cập nhật.

### 12.4. Phân biệt các loại cận và giả thuyết độ phức tạp

Mỗi lower-bound claim phải được gắn một trong các nhãn:

- `unconditional`: không dựa trên giả thuyết chưa chứng minh trong cộng đồng.
- `conditional`: dựa trên một giả thuyết được nêu rõ, ví dụ ETH, SETH, 3SUM hoặc APSP conjecture.
- `model-specific`: đúng trong một mô hình tính toán cụ thể (comparison, cell-probe, decision-tree, I/O, communication, ...).
- `parameterized`: phụ thuộc tham số như treewidth, solution size hoặc dimension.
- `empirical`: chỉ là quan sát thực nghiệm, tuyệt đối không gọi là lower bound lý thuyết.

Một conditional lower bound chỉ có giá trị trong phạm vi giả thiết và phép quy giảm đã chứng minh. Không được viết “bài toán không thể giải nhanh hơn” khi kết quả thực tế chỉ là “không thể có thuật toán \(O(n^{2-\varepsilon})\) nếu SETH đúng” trong một mô hình xác định.

Đặc biệt, Shannon information theory và algorithmic information theory/Kolmogorov complexity có liên hệ nhưng không đồng nhất. Không dùng “độ phức tạp Kolmogorov” như một chương con mặc định của entropy Shannon mà không giải thích nền tảng riêng.

### 12.5. Chuẩn hóa khái niệm tính mới (v3.2)

Ba khái niệm được tách biệt hoàn toàn trong metadata v3.2:

- `contribution_class`: **loại** đóng góp — `not_applicable | theoretical_result | algorithmic_method | empirical_improvement | engineering_contribution | synthesis | replication | negative_result | educational_reference` (`not_applicable` bắt buộc kèm `contribution_class_reason`).
- `contribution_maturity`: **mức bằng chứng/kiểm tra** — `not_applicable | idea | supported | technically_checked | independently_assessed` (`independently_assessed` phải nêu reviewer/đơn vị và scope; AI khác vai trò không tự động là độc lập học thuật).
- `novelty.status`: tình trạng đánh giá tính mới — `not_applicable | unassessed | candidate | partially_supported | supported_within_scope | not_novel | contested`; `novelty.review_level` tách riêng: `not_started | ai_internal | human_independent`.

`validated`, `known`, `rejected`, `new_idea`, `known_variant`, `none`, `research_ready`, `publication_candidate` **không còn là enum** trong metadata v3.2. `supported_within_scope` chỉ có nghĩa được hỗ trợ trong phạm vi search/protocol đã ghi, không phải chứng minh tuyệt đối chưa từng tồn tại.

Không có trạng thái nào cho phép tuyên bố “chắc chắn chưa từng tồn tại”. Cách viết học thuật thích hợp là: “Trong phạm vi cơ sở dữ liệu, từ khóa, thời gian và tiêu chí tìm kiếm được mô tả, chúng tôi chưa xác định được công trình trước đó có cùng ...”. Phải nêu giới hạn của kết luận này.

Năm cấp độ đóng góp ở Mục 3.3 được giữ như phân loại tổng quan lịch sử, ánh xạ sang cặp `contribution_class`/`contribution_maturity` ở Mục 3.3, không dùng làm thang đo tuyệt đối.

---

## 13. Phương pháp tổng quan tài liệu và kiểm tra khoảng trống nghiên cứu

### 13.1. Không đồng nhất tìm kiếm tài liệu với systematic review

Mỗi bài Track B phải có `literature_method`:

- `targeted_review`: tìm kiếm có chủ đích cho bài toán hẹp.
- `scoping_review`: lập bản đồ phạm vi và phân nhóm lĩnh vực.
- `systematic_review`: tổng quan có protocol, tiêu chí bao gồm/loại trừ, quy trình sàng lọc và báo cáo đầy đủ.
- `meta_analysis`: tổng hợp định lượng các kết quả tương thích; chỉ dùng khi dữ liệu và giả định cho phép.

Không gọi một danh sách paper tìm bằng Google Scholar là systematic review. Nếu dùng PRISMA 2020, chỉ áp dụng các hạng mục phù hợp với câu hỏi và loại tổng quan; PRISMA là hướng dẫn báo cáo systematic review, không phải bảo chứng tự động cho chất lượng nội dung thuật toán.

### 13.2. Protocol tìm kiếm tối thiểu

Lưu `literature_protocol.md` với các trường:

```yaml
review_id: "LR-P41.03-001"
research_question: "..."
search_date_start: "YYYY-MM-DD"
search_date_end: "YYYY-MM-DD"
databases:
  - "DBLP"
  - "ACM Digital Library"
  - "IEEE Xplore"
  - "Semantic Scholar"
  - "arXiv"
  - "Crossref"
query_strings: []
inclusion_criteria: []
exclusion_criteria: []
language_scope: ["English"]
year_range: "..."
screening_method: "title_abstract_then_full_text"
snowballing: ["backward", "forward"]
reviewers: []
```

Ghi lại chuỗi truy vấn chính xác, ngày tìm kiếm, bộ lọc, số kết quả, số bản trùng, số bài được sàng lọc, lý do loại và bài được giữ. Tìm kiếm phải bao gồm các tên gọi đồng nghĩa, thuật ngữ cũ, tên bài toán tương đương và các từ khóa theo kỹ thuật, không chỉ cụm từ do nhóm tự đặt.

### 13.3. Ma trận trích xuất công trình

Mỗi công trình liên quan phải được trích xuất vào `literature_matrix.csv` hoặc bảng tương đương:

| Trường | Nội dung |
|---|---|
| `citation_key` | Khóa BibTeX duy nhất |
| `title`, `authors`, `year`, `venue` | Metadata thư mục |
| `doi`, `arxiv_id`, `canonical_url` | Định danh và URL nguồn |
| `version_status` | Preprint, accepted, published, revised |
| `problem_model` | Bài toán và mô hình tính toán |
| `assumptions` | Giả thiết |
| `method` | Cơ chế thuật toán |
| `guarantees` | Cận, ratio, xác suất, điều kiện |
| `limitations` | Hạn chế được tác giả nêu hoặc nhóm phân tích |
| `relation_to_our_work` | Tương đồng/khác biệt cụ thể |
| `full_text_checked` | Có/không |
| `verified_by`, `verified_at` | Người/agent và ngày xác minh |

Không trích dẫn một bài chỉ từ tiêu đề hoặc abstract khi claim cần chi tiết kỹ thuật trong toàn văn. Nếu chỉ đọc abstract, phải đánh dấu rõ và không dùng bài đó làm căn cứ duy nhất cho novelty.

### 13.4. Kiểm tra novelty theo nhiều vòng

- **Vòng 1 — trước thiết kế:** tìm thuật ngữ chuẩn và các phương pháp gần nhất để tránh tái phát minh.
- **Vòng 2 — sau khi có thuật toán ứng viên:** tìm theo cơ chế, cấu trúc dữ liệu, invariant, dạng quy giảm và mô hình tương đương; không chỉ tìm theo tên đề xuất.
- **Vòng 3 — trước khi viết bản thảo:** cập nhật công trình mới, preprint và phiên bản hội nghị/tạp chí.
- **Vòng 4 — trước khi công bố:** rà soát cập nhật lần cuối, lưu ngày chốt literature.

Báo cáo novelty phải có bảng “closest prior work” nêu từng công trình gần nhất, điểm giống, điểm khác, claim nào đã có, claim nào còn lại và bằng chứng trang/mục/định lý liên quan. Mọi kết luận “khác biệt” phải chỉ rõ khác ở mô hình, giả thiết, bảo đảm, độ phức tạp, cơ chế hoặc phạm vi áp dụng.

---

## 14. Chuẩn thực nghiệm, thống kê và benchmark

### 14.1. Thiết kế thực nghiệm phải xuất phát từ câu hỏi nghiên cứu

Mỗi thí nghiệm phải ánh xạ đến ít nhất một `RQ` hoặc claim. Không thực hiện benchmark chỉ để có biểu đồ. Trước khi chạy, ghi:

- Giả thuyết hoặc câu hỏi cần kiểm tra.
- Biến độc lập, biến phụ thuộc và biến kiểm soát.
- Đơn vị quan sát và đơn vị đo.
- Tiêu chí loại bỏ lần chạy (nếu có), được định trước.
- Tập development và evaluation; tránh dùng evaluation để tinh chỉnh tham số.
- Cách xử lý dữ liệu thiếu, ngoại lệ và thất bại.
- Phân tích dự kiến và cách báo cáo kết quả âm tính.

### 14.2. Bộ dữ liệu và workload

Khi phù hợp, kết hợp:

1. **Real-world instances:** phản ánh workload thực, ghi nguồn, giấy phép và quy trình tiền xử lý.
2. **Synthetic instances:** kiểm soát kích thước/cấu trúc để khảo sát scaling.
3. **Adversarial/pathological instances:** nhắm vào trường hợp xấu, giới hạn hoặc giả định.
4. **Public benchmark suites:** dùng để so sánh với nghiên cứu trước.

Không coi dữ liệu tổng hợp là đại diện cho dữ liệu thực nếu chưa có lập luận. Không chỉ chọn instance mà phương pháp đề xuất có lợi. Công bố cả miền thắng, hòa, thua và các trường hợp thất bại.

### 14.3. Baseline và công bằng so sánh

Baseline phải được chọn theo câu hỏi nghiên cứu, không theo việc dễ đánh bại. Khi có thể, bao gồm:
- Baseline kinh điển/chuẩn ngành.
- Phương pháp mạnh gần nhất có thể triển khai.
- Phiên bản tối ưu hóa phù hợp với workload.
- Baseline ablation hoặc phương pháp đơn giản để kiểm tra giá trị phần đóng góp.

Ghi rõ phiên bản mã, commit, compiler/interpreter, thư viện, tham số, phần cứng và cách cấu hình. Không so sánh số đo từ hai máy khác nhau như một thí nghiệm đối chứng trực tiếp nếu không có hiệu chỉnh và giới hạn rõ ràng.

### 14.4. Đo lường hiệu năng

Tùy câu hỏi, báo cáo các đại lượng thích hợp: wall-clock time, CPU time, throughput, latency (p50/p95/p99), peak memory, allocation, I/O, energy hoặc communication rounds.

- Tách preprocessing, build/compile, warmup và thời gian thực thi chính.
- Ghi cấu hình CPU/GPU, RAM, storage, OS/kernel, compiler và flags.
- Ghi trạng thái power management, turbo/boost, affinity, concurrency và workload nền nếu có thể ảnh hưởng.
- Dùng nhiều lần chạy độc lập; báo cáo median và phân phối (IQR/percentiles) khi dữ liệu lệch.
- Không chỉ báo cáo lần chạy tốt nhất.
- Nếu có timeout, OOM hoặc crash, ghi lại như kết quả, không xóa âm thầm.
- Cân nhắc confidence interval hoặc bootstrap khi phù hợp; không dùng kiểm định thống kê máy móc nếu giả định của kiểm định không thỏa.

### 14.5. Thống kê và diễn giải

Không có một phép kiểm định duy nhất phù hợp mọi benchmark. Chọn phương pháp dựa trên thiết kế, phân phối, tính ghép cặp, số mẫu và giả định. Báo cáo:
- Kích thước mẫu và đơn vị độc lập.
- Ước lượng hiệu ứng (effect size), không chỉ p-value.
- Khoảng tin cậy và mức bất định.
- Phương pháp kiểm định, giả định và điều chỉnh multiple comparisons nếu có.
- Ý nghĩa thực tiễn ngoài ý nghĩa thống kê.

Tránh pseudo-replication: nhiều phép đo trên cùng một instance hoặc cùng một máy không mặc nhiên là nhiều mẫu độc lập. Không suy luận quan hệ nhân quả từ benchmark quan sát nếu thiết kế không hỗ trợ.

### 14.6. Ablation và sensitivity analysis

Ablation chỉ bắt buộc khi phương pháp có các thành phần có thể tách và claim phụ thuộc vào đóng góp của chúng. Nếu không thể tách thành phần, giải thích. Với thuật toán có tham số, khảo sát độ nhạy và công bố quy tắc chọn tham số. Không dùng tập test cuối để chọn hyperparameter.

### 14.7. Phân biệt kết quả đo và độ phức tạp

Đường cong thực nghiệm chỉ mô tả miền dữ liệu đã đo. Fitting \(n^2\), \(n\log n\) hoặc \(n^{1.5}\) không phải chứng minh độ phức tạp. Nếu dữ liệu quan sát trái với dự đoán lý thuyết, kiểm tra:
- Miền \(n\) chưa đủ lớn.
- Hằng số và chi phí preprocessing.
- Phân phối instance.
- Cache, memory hierarchy, parallelism.
- Độ phân giải đồng hồ và nhiễu.
- Bug hoặc khác biệt giữa implementation và pseudocode.

Không sửa cận lý thuyết chỉ để khớp một biểu đồ; cũng không bỏ qua thực nghiệm bất lợi chỉ vì phân tích lý thuyết đẹp.

---

## 15. Kiểm chứng, kiểm thử và chứng nhận

### 15.1. Hệ thống bằng chứng nhiều lớp

| Lớp | Phương pháp | Chứng minh được gì | Không chứng minh được gì |
|---|---|---|---|
| E0 | Review thủ công, trace ví dụ | Tính dễ hiểu, phát hiện lỗi hiển nhiên | Tính đúng tổng quát |
| E1 | Unit/property-based tests | Hành vi trên các trường hợp được sinh/kiểm tra | Mọi input hợp lệ |
| E2 | Differential testing với oracle/checker độc lập | Phát hiện sai khác so với đối chứng | Oracle không sai; tính đúng tổng quát |
| E3 | Fuzzing, stress, sanitizers | Lỗi triển khai, memory safety, UB trong phạm vi chạy | Đúng thuật toán với mọi input |
| E4 | Proof review độc lập | Tính đúng theo giả thiết nếu chứng minh hợp lệ | Không tự động chứng minh code khớp proof |
| E5 | Formal verification / proof assistant | Mệnh đề được formalize và chứng minh trong kernel/hệ thống tương ứng | Tính đúng của formalization so với ý định thực tế nếu mô hình hóa sai |
| E6 | Independent artifact evaluation | Khả năng chạy, kiểm tra hoặc tái lập kết quả theo protocol | Tính mới khoa học hoặc tính đúng mọi claim ngoài phạm vi artifact |

Không phải mọi bài phải đạt mọi lớp. Bài lý thuyết cần E4; E5 là khuyến nghị mạnh cho kết quả phức tạp hoặc có tác động lớn, không phải điều kiện phổ quát. Bài thực nghiệm cần artifact và protocol phù hợp. Bài triển khai cần kiểm thử và kiểm toán code.

### 15.2. Oracle và checker độc lập

Brute-force oracle chỉ phù hợp khi kích thước nhỏ có thể vét cạn. Khi không phù hợp, có thể dùng:
- Checker độc lập kiểm tra tính hợp lệ và giá trị nghiệm.
- Một thuật toán tham chiếu khác với cơ chế độc lập.
- Invariant hoặc conservation laws.
- Metamorphic testing.
- Property-based testing.
- SMT/SAT solver để tìm phản ví dụ.
- Proof assistant hoặc verified checker.

Oracle không được chia sẻ chính logic có nguy cơ sai với thuật toán đang kiểm tra. Mọi oracle cũng phải được kiểm tra trên ví dụ đã xác minh thủ công.

### 15.3. Phân tách chứng minh thuật toán và kiểm chứng chương trình

Nếu bài chứng minh thuật toán trừu tượng nhưng triển khai C++/Java, phải kiểm tra refinement gap:
- Biểu diễn dữ liệu có bảo toàn mô hình không?
- Tràn số, làm tròn, NaN, overflow/underflow có phá giả thiết không?
- Chỉ số mảng, sentinel, recursion depth và memory allocation có đúng không?
- Pseudocode và implementation có cùng invariant không?
- Các tối ưu hóa có làm thay đổi semantics không?

Nếu dùng số học dấu phẩy động, cần nêu sai số, điều kiện ổn định số, tolerance và cách kiểm tra kết quả. Không dùng một epsilon tùy tiện làm bảo đảm chính xác hình học.

---

## 16. Liêm chính học thuật, sử dụng AI và quản trị dữ liệu

### 16.1. Trách nhiệm tác giả

AI Agent là công cụ hỗ trợ, không phải chủ thể chịu trách nhiệm học thuật. Người quản lý/người đứng tên công trình chịu trách nhiệm về:
- Tính chính xác của mọi claim.
- Tính trung thực của dữ liệu và kết quả.
- Trích dẫn, quyền sử dụng và giấy phép.
- Khai báo đóng góp và xung đột lợi ích.
- Tuân thủ chính sách AI của venue khi gửi bài.

Không gán tư cách tác giả cho hệ thống AI. Khi venue yêu cầu, khai báo việc sử dụng AI trong soạn thảo, sinh mã, tìm tài liệu hoặc phân tích; mô tả công việc cụ thể, không dùng câu chung chung để che giấu phạm vi.

### 16.2. Cấm các hành vi sau

- Tạo paper, tác giả, DOI, kết quả, bảng số liệu hoặc quote không tồn tại.
- Ghi “đã đọc” khi chỉ xem tiêu đề/abstract.
- Chọn lọc kết quả có lợi, xóa run thất bại hoặc thay đổi protocol sau khi xem kết quả mà không công bố.
- Tái sử dụng văn bản, code, hình hoặc dataset trái giấy phép/không trích dẫn.
- Tuyên bố proof verified khi chỉ có LLM đọc proof.
- Tuyên bố independent review khi reviewer dùng cùng nội dung suy luận, cùng artifact hoặc phụ thuộc hoàn toàn vào báo cáo của tác giả.
- Đưa dữ liệu nhạy cảm, thông tin cá nhân hoặc tài liệu không được phép vào dịch vụ AI bên ngoài.

### 16.3. Sổ theo dõi AI

Mỗi bài cần `ai_use_log.md` ghi:
- Công cụ/model và thời điểm sử dụng.
- Mục đích: literature discovery, brainstorming, code generation, proof assistance, editing, testing...
- Artifact hoặc đoạn nội dung chịu ảnh hưởng.
- Người đã xác minh đầu ra.
- Lỗi AI phát hiện được hoặc lỗi do AI tạo ra.
- Những phần không thể xác minh.

Không cần lưu mọi prompt riêng tư hoặc dữ liệu nhạy cảm; cần lưu đủ provenance để người khác hiểu vai trò của AI trong quá trình nghiên cứu.

### 16.4. Quản trị dữ liệu và phần mềm

Với mỗi dataset/code dependency, ghi nguồn, phiên bản, license, checksum hoặc định danh bất biến khi phù hợp. Ưu tiên nguyên tắc FAIR (Findable, Accessible, Interoperable, Reusable) trong phạm vi pháp lý và quyền truy cập cho phép. Không mặc định mọi dữ liệu đều phải công khai: nếu bị hạn chế bởi quyền riêng tư, hợp đồng hoặc giấy phép, cung cấp metadata, quy trình xin quyền truy cập hoặc dữ liệu tổng hợp thay thế.

Artifact tối thiểu nên gồm:
- Source code và commit/tag.
- Build/run instructions.
- Dependency lockfile hoặc môi trường có thể tái tạo.
- Dataset manifest và checksum.
- Scripts tạo bảng/hình.
- Raw results và processed results.
- README về phần cứng/thời gian chạy.
- License và citation file.
- Expected outputs hoặc tolerance.

Phân biệt ba mục tiêu artifact: **được đánh giá (evaluated)**, **có sẵn để truy cập (available)** và **kết quả được xác nhận bởi nhóm khác (validated/reproduced/replicated)**. Đây là các chiều riêng biệt, không tự suy ra từ việc công khai GitHub repository.

---

## 17. Cổng kiểm định và quy trình ra quyết định

### 17.1. Cổng kiểm định G0–G7 (hệ duy nhất, v3.2)

| Gate | Câu hỏi phải trả lời | Điều kiện qua cổng | Khi không đạt |
|---|---|---|---|
| G0 — Problem & Scope | Bài toán, track, study type, model, scope, objective, constraints có được định nghĩa chính xác? | `problem_statement.md` + scope rõ | Thu hẹp hoặc viết lại problem statement |
| G1 — Prior Work & Sources | Đã hiểu các công trình gần nhất và kiểm soát nguồn chưa? | `literature_protocol.md`, `literature_matrix.csv`, closest prior work, reference ledger | Tiếp tục tìm kiếm; không tuyên bố novelty |
| G2 — Claims & Design | Đóng góp dự kiến là gì và có thể bác bỏ không? | `claim_evidence_matrix.md`, hypotheses, falsification/baseline plan | Hạ cấp contribution hoặc đổi hướng |
| G3 — Correctness | Phương pháp có đúng trong giả thiết không? | Proof/checker/test phù hợp; không còn phản ví dụ chưa xử lý | Block; sửa thuật toán hoặc proof |
| G4 — Evidence | Bằng chứng có hỗ trợ claim không? | Thí nghiệm/protocol/baseline hoặc proof tương ứng | Thu hẹp claim hoặc bổ sung evidence |
| G5 — Reproducibility & Artifact | Người khác có thể kiểm tra artifact không? | Hướng dẫn, dữ liệu, môi trường, kết quả đủ theo loại bài | Ghi rõ hạn chế; chưa gắn nhãn artifact validated |
| G6 — Independent Review | Reviewer có thể kiểm tra độc lập? | Báo cáo phản biện, response matrix, không còn lỗi nghiêm trọng; human expert khi readiness yêu cầu | Major revision/reject |
| G7 — Release & Provenance | Phiên bản công bố có provenance và trạng thái trung thực? | Commit/tag, license, citation, disclosure, final checklist, metadata validation | Chưa phát hành bản chính thức |

Mỗi Gate dùng trạng thái `pending | pass | fail | blocked | not_applicable`; `not_applicable` bắt buộc có `not_applicable_reason`. Roll-up: ≥1 `fail` → `fail`; không `fail` nhưng có `blocked` → `blocked`; còn `pending` → `pending`; mọi Gate áp dụng `pass` + còn lại `not_applicable` có lý do → `pass`. `fail`/`blocked` ngăn G7 nhưng không tự động đặt `review_verdict: rejected`. Gate có thể mở lại khi có evidence mới; phải lưu lịch sử.

Không nhất thiết các Gate chạy đúng một chiều. Phát hiện literature mới ở G6 có thể buộc quay lại G1/G2; phát hiện lỗi code có thể buộc quay lại G3/G4.

### 17.2. Trạng thái bài viết — bốn chiều tách biệt (v3.2)

Không dùng một trường `review_status` để biểu diễn cả tiến độ, chất lượng và quyết định. Metadata v3.2 có bốn trường độc lập trong `lifecycle`:

- `development_stage`: `idea | draft | prototype | complete_draft | archived`
- `validation_stage`: `not_assessed | partially_checked | technically_checked | independently_checked | independently_reproduced`
- `review_verdict`: `not_reviewed | major_revision | minor_revision | accepted_for_internal_release | rejected`
- `venue_decision`: `not_submitted | submitted | under_review | accepted | rejected | withdrawn` — chỉ ghi khi có submission/decision thực tế và nêu venue.

`research_ready` và `submission_candidate` là nhãn nội bộ dẫn xuất trong report (Mục 6.4/18.3), không phải enum metadata. Chúng mô tả mức chuẩn bị, không phải kết luận rằng một tạp chí/hội nghị sẽ chấp nhận.

### 17.3. Độc lập của reviewer

Claude Sonnet 5.6 và Grok là reviewer hỗ trợ phản biện nội bộ. Chúng không tạo ra peer review độc lập theo nghĩa học thuật. Để nâng mức tin cậy:
- Reviewer không được chỉ đọc bản tự đánh giá của Devin; phải đọc artifact và claim gốc.
- Cần ít nhất một reviewer con người có chuyên môn phù hợp cho kết quả có tuyên bố đóng góp khoa học đáng kể.
- Với claim lý thuyết quan trọng, yêu cầu người phản biện kiểm tra lại proof từ định nghĩa, không chỉ xác nhận phần giải thích.
- Với claim thực nghiệm quan trọng, reviewer phải chạy lại một tập con thí nghiệm hoặc kiểm tra artifact độc lập khi khả thi.
- Lưu ý kiến bất đồng và cách giải quyết; không xóa ý kiến thiểu số.
- **v3.2 — role-first:** Reviewer report phải ghi `agent_role`, `provider`, `model_name`/`model_version` (hoặc `unknown`), `input_commit`, `reviewed_at`. Claude (`proof_reviewer`) và Grok (`adversarial_reviewer`) là AI advisory; `human_expert_reviewer` là tầng riêng, bắt buộc cho nhãn `research_ready`. Một agent không xác nhận độc lập claim do chính nó tạo.

---

## 18. Hiệu chỉnh rubric: điểm số chỉ là công cụ hỗ trợ quyết định

### 18.1. Hạn chế của điểm tổng

Điểm 0–100 trong Phần 6 là rubric nội bộ để so sánh phiên bản và phân bổ công việc. Nó không phải thang đo khoa học đã được chuẩn hóa giữa các hội nghị/tạp chí. Không diễn giải chênh lệch 2–3 điểm như khác biệt khách quan về chất lượng nếu chưa có đánh giá độ nhất quán giữa reviewer.

Mỗi điểm số phải kèm:
- Bằng chứng hoặc vị trí cụ thể trong bài.
- Lý do chấm.
- Mức độ chắc chắn của reviewer.
- Việc cần sửa để đạt mức kế tiếp.

### 18.2. Sửa luật Hard Gate theo loại claim

Hard Gate chỉ áp dụng khi bài có claim tương ứng:

| Claim | Gate bắt buộc |
|---|---|
| Thuật toán luôn trả nghiệm đúng | Proof/verified checker hoặc bằng chứng đúng đắn tương đương theo loại bài |
| Cận độ phức tạp | Phân tích hình thức trong mô hình đã nêu |
| Cải thiện thực nghiệm | Protocol công bằng, dữ liệu, baseline, thống kê và artifact đủ để kiểm tra |
| Thuật toán mới | Literature/closest-prior-work review; không được claim novelty nếu chưa qua |
| Hệ thống phần mềm | Artifact chức năng, test và tài liệu triển khai |
| Survey | Search protocol, tiêu chí chọn/loại, nguồn truy xuất và giới hạn tổng quan |
| Tuyên bố ứng dụng | Bằng chứng phù hợp với miền ứng dụng, giới hạn ngoại suy và rủi ro |

Một bài survey tốt không bị đánh trượt vì không có oracle. Một bài lý thuyết không bị đánh trượt vì không có benchmark. Một bài benchmark không được qua chỉ nhờ proof đẹp nếu claim chính là hiệu năng thực tế.

### 18.3. Readiness label dẫn xuất (v3.2)

Các dải điểm tại Mục 6.4 chỉ là chỉ báo nội bộ. Trạng thái cuối cùng phụ thuộc Gate áp dụng và bốn trường `lifecycle`. Readiness label (`draft`, `internal_review`, `technically_checked`, `research_ready`, `submission_candidate`) chỉ xuất hiện trong report/báo cáo dẫn xuất, kèm lý do — không phải field metadata.

- `draft`: cấu trúc hoặc bằng chứng còn thiếu.
- `internal_review`: đã có bản thảo và reviewer nội bộ có thể đánh giá.
- `technically_checked`: các claim kỹ thuật cốt lõi đã qua kiểm tra phù hợp; chưa hàm ý novelty được xác nhận.
- `research_ready`: đủ chặt để gửi một chuyên gia bên ngoài phản biện; chưa đồng nghĩa được chấp nhận.
- `submission_candidate`: đã đáp ứng checklist của một venue cụ thể và sẵn sàng nộp.
- `Published/Accepted`: chỉ dùng khi có quyết định chính thức của venue (`venue_decision: accepted`).

Không gắn nhãn `Q1` cho bài viết. Q1 là phân vị xếp hạng của tạp chí trong một hệ thống phân loại, lĩnh vực và năm cụ thể; không phải cấp độ chất lượng nội tại của một bài báo. Khi cần ghi quartile, phải nêu hệ thống (JCR hoặc SJR/Scimago), category, năm và nguồn tra cứu.

---

## 19. Metadata Schema v3.2 — chuẩn duy nhất

Schema v3.2 (hợp nhất từ Mục 10.2 cũ và schema học thuật v3 trước đó) là **schema metadata duy nhất có hiệu lực** cho mọi bài P39+. File chuẩn máy: `schemas/article.schema.json` (JSON Schema Draft 2020-12); validator: `scripts/validate_research_metadata.py`; mẫu hợp lệ: `tests/fixtures/metadata_valid.yaml`.

### 19.1. Nguyên tắc schema

- Tên trường và enum dùng `snake_case` chữ thường.
- `track` chỉ nhận `icpc | research | both`.
- `contribution_class` mô tả **loại đóng góp**; `contribution_maturity` mô tả **mức bằng chứng/kiểm tra** — hai trường độc lập.
- `novelty.status` mô tả tình trạng đánh giá tính mới; `novelty.review_level` tách riêng mức review.
- `lifecycle.development_stage`, `validation_stage`, `review_verdict`, `venue_decision` là bốn chiều khác nhau.
- `rubric.score_0_100` không thể ghi đè Gate; `fail`/`blocked` ngăn release dù điểm cao.
- `not_applicable` luôn phải kèm lý do (`*_reason`); `null` = chưa có giá trị; không dùng `null`/`false`/`pending`/`not_applicable` thay thế nhau.
- Schema **từ chối** các field lỗi thời: `review_status`, `rubric_score` ở root, `hard_gate_status` ở root, `reproducibility_level` ở root, `ai_roles_used` ở root.

### 19.2. Enum chuẩn (tham chiếu)

| Trường | Enum |
|---|---|
| `track` | `icpc`, `research`, `both` |
| `study_type.primary` | `theory`, `algorithm_design`, `empirical`, `systems`, `learning_based`, `survey_synthesis`, `application` |
| `content_origin` | `established`, `synthesis`, `candidate` (`mixed` chỉ ở cấp article) |
| `contribution_class` | `not_applicable`, `theoretical_result`, `algorithmic_method`, `empirical_improvement`, `engineering_contribution`, `synthesis`, `replication`, `negative_result`, `educational_reference` |
| `contribution_maturity` | `not_applicable`, `idea`, `supported`, `technically_checked`, `independently_assessed` |
| `novelty.status` | `not_applicable`, `unassessed`, `candidate`, `partially_supported`, `supported_within_scope`, `not_novel`, `contested` |
| `novelty.review_level` | `not_started`, `ai_internal`, `human_independent` |
| `lifecycle.development_stage` | `idea`, `draft`, `prototype`, `complete_draft`, `archived` |
| `lifecycle.validation_stage` | `not_assessed`, `partially_checked`, `technically_checked`, `independently_checked`, `independently_reproduced` |
| `lifecycle.review_verdict` | `not_reviewed`, `major_revision`, `minor_revision`, `accepted_for_internal_release`, `rejected` |
| `lifecycle.venue_decision` | `not_submitted`, `submitted`, `under_review`, `accepted`, `rejected`, `withdrawn` |
| `claim.type` | `definitional`, `theoretical`, `empirical`, `interpretive`, `engineering` |
| `claim.status` | `unverified`, `supported`, `disputed`, `withdrawn` |
| `gate.status` | `pending`, `pass`, `fail`, `blocked`, `not_applicable` |
| `reference.status` | `unverified`, `metadata_verified`, `content_verified`, `rejected` |
| `reference.version_status` | `preprint_only`, `published_version`, `preprint_and_published_linked`, `official_current_version`, `not_applicable`, `unknown` |
| `reproducibility.level` | `not_applicable`, `not_assessed`, `partial`, `runnable`, `independently_reproduced` |

### 19.3. Migration từ schema cũ (chỉ thủ công, không tự động ánh xạ)

| Field cũ (v3.1) | Field mới (v3.2) | Quy tắc |
|---|---|---|
| `track: "ICPC"` / `"Research"` / `"Both"` / `"ICPC + Research"` | `track: icpc/research/both` | Chuẩn hóa chữ thường; `Both`, `ICPC + Research` → `both` |
| `contribution_class` (5 giá trị cũ) | `contribution_class` + `contribution_maturity` | Ánh xạ theo bảng Mục 3.3; `new_idea`/`known_variant`/`none` → `needs_review` thủ công, không đoán |
| `novelty_status` (enum cũ) | `novelty.status` + `novelty.review_level` | `unassessed`→`unassessed`; `candidate`→`candidate`; `known`→`needs_review`; `rejected`→`not_novel` (nếu có bằng chứng) hoặc `needs_review`; `validated`→`needs_review` (phải chứng minh bằng literature evidence) |
| `review_status` | `lifecycle.*` + derived readiness | `not_started`→`development_stage: draft`+`review_verdict: not_reviewed`; `draft`→`draft`; `in_review`→`review_verdict` theo report; `technically_validated`/`research_ready`/`publication_candidate`→`needs_review` (phải kiểm tra G0–G7 trước khi gán) |
| `rubric_score` | `rubric.score_0_100` | Chuyển nguyên giá trị nếu có; kiểm tra `applicable_weight_total` |
| `hard_gate_status` | `rubric.hard_gate_rollup` + `rubric.gates[]` | `pending/pass/fail` → roll-up tương ứng; chi tiết per-gate phải khai báo lại |
| `reproducibility_level` | `reproducibility.level` | `none`→`not_applicable` (kèm lý do) hoặc `not_assessed`; `code_only`→`partial`; `runnable_with_seed`→`runnable`; `artifact_verified`→`independently_reproduced` (chỉ khi thật sự tái lập độc lập) |
| `ai_roles_used` | `ai_use.roles_used` + `ai_use.runs` | Tách role và per-run provider/model |
| `reproducibility_level: none` | — | Không ánh xạ tự động; `needs_review` |
| `foundational_sources`, `follow_up_sources`, `survey_sources`, `implementation_sources`, `open_problems` | `literature.sources[].source_role`, `open_problems` | Mỗi nguồn phải có cấu trúc §2.4 của addendum (citation_key, canonical_url, status, checked_at...) |
| `hard_gate_status`, `review_status`, `rubric_score`, `reproducibility_level`, `ai_roles_used` ở root | — | **Bị cấm** trong metadata v3.2 (schema reject) |

Mọi giá trị không tương đương phải ghi `needs_review` và được Research Lead/Literature Researcher xử lý trước khi bài qua G1.

### 19.4. Cấu trúc `literature.sources[]` (bắt buộc tối thiểu)

Mỗi phần tử: `citation_key`, `work_id`, `title`, `authors[]`, `year`, `source_type` (`peer_reviewed_article|preprint|book|official_docs|dataset|software|standard|other`), `canonical_url`, `discovery_url`, `doi`, `arxiv_id`, `version_status`, `status` (`unverified|metadata_verified|content_verified|rejected`), `verification_scope` (`metadata|content|metadata_and_content`), `verified_by`, `checked_at`, `source_role` (`foundational|closest_prior_work|survey|implementation|dataset|other`), `notes`. Không bịa `work_id`, DOI, tác giả, venue, ngày. `canonical_url` là DOI/publisher/arXiv/official; `discovery_url` không được xuất hiện như citation cuối.

### 19.5. Repository preflight (bắt buộc trước mọi sửa đổi P39+)

```bash
git status --short --branch
git branch --show-current
git rev-parse HEAD
git diff --stat
git diff --name-only
```

Yêu cầu: branch task riêng (không làm trên `main` nếu không được chỉ định); không ghi đè/xóa/stash thay đổi chưa commit của người khác; không in/commit secrets (`.env`, tokens); không sửa/đổi tên/di chuyển `P00–P38` và `vi/tool.py`; sau khi sửa chạy `git diff --check` và xác nhận `git diff --name-only` không chứa vùng cấm. Không merge vào `main`; bàn giao branch/commit hoặc PR tùy quyền.

---

## 20. Nguồn phương pháp luận bổ sung

Các nguồn sau được dùng làm chuẩn tham khảo cho quy trình; chúng không thay thế quy định cụ thể của venue mà bài nghiên cứu dự định gửi:

1. **ACM, Artifact Review and Badging, Version 1.1 (2020).** Phân biệt artifact được đánh giá, artifact được cung cấp và kết quả được xác nhận; dùng để thiết kế checklist artifact, không dùng như bảo đảm chấp nhận bài.  
   https://www.acm.org/publications/policies/artifact-review-and-badging-current

2. **Page et al., “The PRISMA 2020 statement: an updated guideline for reporting systematic reviews,” BMJ 372:n71 (2021).** Tham khảo cho báo cáo tổng quan có hệ thống, đặc biệt chiến lược tìm kiếm, tiêu chí chọn/loại, quy trình sàng lọc và tính sẵn có của dữ liệu/mã. Chỉ áp dụng khi loại nghiên cứu phù hợp.  
   https://doi.org/10.1136/bmj.n71

3. **Wilkinson et al., “The FAIR Guiding Principles for scientific data management and stewardship,” Scientific Data 3, 160018 (2016).** Khung Findable, Accessible, Interoperable, Reusable cho quản trị dữ liệu.  
   https://doi.org/10.1038/sdata.2016.18

4. **The Turing Way — Guide for Reproducible Research.** Hướng dẫn cộng đồng về provenance, version control, dữ liệu, môi trường và khả năng tái lập.  
   https://book.the-turing-way.org/reproducible-research/reproducible-research/

5. **The Turing Way — Version Control.** Cơ sở thực hành quản lý phiên bản, thay đổi, provenance và cộng tác.  
   https://book.the-turing-way.org/reproducible-research/vcs/

6. **Fawzi et al., “Discovering faster matrix multiplication algorithms with reinforcement learning,” Nature 610, 47–53 (2022).** Ví dụ về AI hỗ trợ khám phá thuật toán có biểu diễn toán học và đánh giá hiệu quả.  
   https://doi.org/10.1038/s41586-022-05172-4

7. **Veličković and Blundell, “Neural Algorithmic Reasoning,” Patterns (2021).** Nền tảng khái niệm về học biểu diễn và suy luận theo cấu trúc thuật toán.  
   https://doi.org/10.1016/j.patter.2021.100273

8. **Novikov et al., “AlphaEvolve: A coding agent for scientific and algorithmic discovery” (2025).** Case study về vòng lặp LLM, tiến hóa và bộ đánh giá tự động; không phải bằng chứng rằng AI tự động xác nhận novelty hoặc correctness.  
   https://arxiv.org/abs/2506.13131

### 20.1. Quy tắc kiểm tra tài liệu tham khảo

- Ưu tiên DOI resolver, trang publisher/proceedings, arXiv abstract/PDF và trang chính thức của tác giả/tổ chức.
- Kiểm tra title, authors, year, venue, volume/pages và DOI đối chiếu với metadata của publisher/Crossref khi có.
- Preprint và bản xuất bản phải được liên kết với nhau; không tính là hai công trình độc lập nếu chỉ là hai phiên bản của cùng bài.
- Ghi ngày truy cập cho tài liệu web thay đổi thường xuyên.
- Nếu chưa xác minh, gắn `reference_status: unverified` và không dùng làm căn cứ duy nhất cho claim quan trọng.
- Không coi số trích dẫn, thứ hạng venue hoặc nhãn Q1 là thay thế cho việc đọc và đánh giá nội dung.

---

## 21. Checklist nghiệm thu học thuật trước khi giao Devin

Một bài chỉ được giao triển khai sâu khi Research Lead đã xác nhận các mục nền tảng sau:

- [ ] Bài đã khai báo Track và `study_type`.
- [ ] Problem statement có input, output, objective, constraints và model.
- [ ] Các giả thiết và phạm vi áp dụng được viết tường minh.
- [ ] Có ít nhất một câu hỏi nghiên cứu có thể bác bỏ/kiểm tra.
- [ ] Đã có literature protocol phù hợp với phạm vi bài.
- [ ] Đã lập closest-prior-work table.
- [ ] Claim dự kiến được viết hẹp và gắn loại bằng chứng.
- [ ] Baseline được chọn theo tiêu chí, không chọn theo sự thuận tiện.
- [ ] Phương pháp kiểm chứng được chọn phù hợp; không mặc định ép oracle/benchmark.
- [ ] Rủi ro, giới hạn và điều kiện dừng được ghi lại.
- [ ] Quyền sử dụng nguồn, dữ liệu, code và license đã được kiểm tra.
- [ ] Không có tuyên bố novelty hoặc hiệu năng vượt quá bằng chứng hiện có.

Nếu chưa qua checklist này, Devin chỉ được làm prototype thăm dò hoặc công cụ hỗ trợ; không được viết kết luận như thể đóng góp đã được xác nhận.

---

## 22. Tuyên bố về phạm vi và giới hạn của P39+

P39+ là chương trình biên soạn và nghiên cứu độc lập, không phải một hội nghị, tạp chí, phòng thí nghiệm được công nhận hoặc cơ chế peer review chính thức. Việc tuân thủ tài liệu này có thể cải thiện tính chặt chẽ, minh bạch và khả năng kiểm tra, nhưng không bảo đảm:
- Thuật toán là mới trên toàn bộ literature.
- Chứng minh không có lỗi mà reviewer chưa phát hiện.
- Kết quả thực nghiệm tổng quát ngoài benchmark.
- Bài báo được chấp nhận ở một venue cụ thể.
- Bài viết ngang hoặc cao hơn mọi bài trong cp-algorithms hoặc mọi công trình học thuật.

Mục tiêu so sánh hợp lý là: mỗi bài P39+ phải đạt hoặc vượt chuẩn tham chiếu đã xác định cho **đúng loại bài** về tính chính xác, độ sâu, khả năng giải thích, nguồn gốc tri thức, khả năng kiểm chứng và chất lượng trình bày. Với nghiên cứu nguyên bản, chuẩn cao hơn còn đòi hỏi đóng góp có ý nghĩa so với công trình gần nhất và đánh giá độc lập.

*Từ phiên bản v3.0, các quy tắc tại Phần 12–22 là lớp hiệu chỉnh học thuật bổ sung cho tài liệu v2.0. Khi chuẩn bị một bài cụ thể để nộp, luôn đối chiếu thêm author guidelines, scope, ethics policy, artifact policy và template mới nhất của venue được chọn.*

---

## 23. Chuẩn tham chiếu chất lượng học thuật cho P39+

### 23.1. Không dùng “đẳng cấp cp-algorithms” như một nhãn định tính

`cp-algorithms` là tài liệu tham khảo thuật toán có giá trị giáo dục và thực hành; các bài trong đó không đồng nhất về độ sâu, mục tiêu, thời điểm cập nhật hoặc hình thức chứng minh. Vì vậy, không thể kết luận toàn bộ P39+ “cao hơn cp-algorithms” bằng một điểm số tổng hợp.

P39+ dùng cp-algorithms làm **mốc tham chiếu về tính hữu dụng, tính chính xác, khả năng triển khai và cấu trúc giải thích**, đồng thời đặt thêm các nghĩa vụ nghiên cứu cho Track B. Với từng bài, phải xác định một nhóm bài tham chiếu tương đồng về chủ đề và loại hình trước khi so sánh.

### 23.2. Ma trận đối chiếu theo loại bài

| Chiều chất lượng | Chuẩn tối thiểu của bài P39+ | Mức nâng cao cần hướng tới |
|---|---|---|
| Độ chính xác | Không có lỗi khái niệm, điều kiện áp dụng và mã nguồn | Có proof audit, test đối kháng và kiểm tra chéo độc lập |
| Độ sâu lý thuyết | Định nghĩa, thuật toán, độ phức tạp và chứng minh phù hợp | Định lý/bổ đề được phát biểu chính xác; phân tích cận, mô hình, giới hạn và liên hệ với kết quả mới |
| Tính sư phạm | Có trực giác, ví dụ, pseudocode và lỗi thường gặp | Có lộ trình từ trực giác đến hình thức, ví dụ phản chứng, câu hỏi tự kiểm tra và quan hệ với chủ đề trước/sau |
| Tính triển khai | Code đúng, có edge cases và hướng dẫn | Có oracle/checker, property tests, stress tests, sanitizer và artifact tái lập phù hợp |
| Chất lượng nguồn | Trích dẫn nguồn gốc và tài liệu chuẩn | Literature matrix, closest-prior-work, lịch sử phiên bản và nguồn sơ cấp được xác minh |
| Giá trị thực nghiệm | Không đưa claim hiệu năng thiếu căn cứ | Protocol công bằng, baseline mạnh, dữ liệu thô, phân tích bất định, ablation khi phù hợp |
| Đóng góp nghiên cứu | Phân biệt rõ kiến thức đã biết và đề xuất | Claim mới hẹp, có thể bác bỏ, được đối chiếu với literature và reviewer độc lập đánh giá |
| Minh bạch | Nêu giả thiết, giới hạn và nguồn | Claim-evidence matrix, AI-use log, provenance và response-to-reviewers |

### 23.3. Chuẩn “đạt”, “vượt chuẩn tham chiếu” và “đóng góp nghiên cứu”

- **Đạt chuẩn tham chiếu:** bài có độ chính xác, giải thích, chứng minh và triển khai không thấp hơn tài liệu chuẩn phù hợp cùng chủ đề.
- **Vượt chuẩn tham chiếu về giáo dục/kỹ thuật:** bài cải thiện có căn cứ về độ sâu, ví dụ, chứng minh, kiểm thử, implementation hoặc khả năng tái lập.
- **Đóng góp nghiên cứu:** ngoài hai mức trên, bài có một đóng góp được định nghĩa rõ, đối chiếu với công trình gần nhất và được đánh giá bằng nghĩa vụ chứng cứ phù hợp.
- **Có tiềm năng xuất bản:** bản thảo phù hợp scope và yêu cầu của một venue xác định, nhưng quyết định chỉ thuộc hội đồng/chương trình phản biện của venue đó.

Không được nâng một bài từ “đạt chuẩn tham chiếu” lên “đóng góp nghiên cứu” chỉ bằng cách tăng độ dài, thêm thuật ngữ, thêm nhiều biểu đồ hoặc thêm danh sách citation.

### 23.4. Hồ sơ benchmark chất lượng cho mỗi bài

Mỗi bài quan trọng nên có `quality_assessment.md` gồm:

1. Nhóm bài tham chiếu (ít nhất 2–5 tài liệu cùng chủ đề, nếu tồn tại).
2. Tiêu chí so sánh đã định trước.
3. Bảng đối chiếu nội dung, proof, giả thiết, implementation, test và nguồn.
4. Các điểm P39+ làm tốt hơn và bằng chứng tương ứng.
5. Các điểm P39+ còn yếu hoặc chưa bao phủ.
6. Reviewer chịu trách nhiệm và ngày đánh giá.
7. Giới hạn của phép so sánh.

Đây là đánh giá nội bộ có thể kiểm toán, không phải tuyên bố khách quan rằng P39+ vượt qua toàn bộ dự án hoặc tài liệu khác.
---

## 24. Giao thức sản xuất bài viết bằng Devin (Devin Authoring Protocol)

### 24.1. Mục tiêu và nguyên tắc điều phối

Phần này chuyển các chuẩn ở Phần 3–23 thành quy trình thực thi cho một bài cụ thể. Devin là **Technical Author & Implementation Engineer**: chịu trách nhiệm soạn bản thảo, dựng cấu trúc chứng cứ, hiện thực hóa thuật toán khi cần, chạy các phép kiểm tra có thể tự động hóa và tạo hồ sơ bàn giao cho Claude Sonnet 5.6.

Devin không được tự quyết định rằng một ý tưởng là mới, một định lý đã được chứng minh đúng, một benchmark chứng minh ưu thế tổng quát hoặc một bài đã đủ chuẩn xuất bản. Devin có thể đề xuất trạng thái; trạng thái cuối phải dựa trên bằng chứng và người có thẩm quyền theo Phần 17–18.

Mỗi task phải giới hạn trong **một `article_id` chính**. Nếu một task đề cập nhiều bài, Devin phải chia thành các task độc lập hoặc xin Research Lead xác định thứ tự; không tự viết dàn trải tất cả P39–P52 trong một lần.

### 24.2. Ba chế độ viết bài

| `writing_mode` | Mục đích | Được phép kết luận | Không được phép |
|---|---|---|---|
| `reference_article` | Bài nền tảng/giải thích kiến thức đã được công bố | Trình bày định nghĩa, thuật toán, định lý và kết quả theo nguồn | Gọi kiến thức đã biết là đóng góp mới của dự án |
| `research_survey` | Tổng hợp và đánh giá một nhánh tài liệu | Đưa ra taxonomy, so sánh, synthesis có dẫn nguồn | Gọi khoảng trống chưa tìm thấy trong phạm vi tìm kiếm là “chưa từng tồn tại” |
| `original_research` | Đề xuất và kiểm định một phương pháp/thuật toán | Chỉ kết luận đúng mức `contribution_class`/`contribution_maturity` được bằng chứng hỗ trợ | Tự nâng `novelty.status`/`contribution_maturity` lên mức cao hơn bằng chứng, hoặc tuyên bố SOTA/Q1 khi chưa có thẩm định phù hợp |

`writing_mode` không đồng nhất với `track`. Ví dụ, một bài `track: research` có thể là survey; một bài `track: both` phải tách rõ phần tham khảo giáo dục và phần nghiên cứu nguyên bản.

### 24.3. Đầu vào bắt buộc của một task

Task giao Devin cần xác định hoặc để Devin trích xuất từ issue:

- `article_id`, tên bài và mục tương ứng trong danh mục P39–P52.
- `writing_mode`, `track`, `study_type` theo Phần 12.
- Mục tiêu, độc giả mục tiêu, ngôn ngữ, phạm vi bao gồm/loại trừ.
- Yêu cầu đầu ra: bài Markdown, mã nguồn, proof, thí nghiệm, hay chỉ tổng quan.
- Thư mục đích và nhánh làm việc được phép.
- Những claim đã được Research Lead chấp thuận, nếu đã có.

Nếu thiếu một trường không thể suy ra an toàn (đặc biệt là `article_id`, scope hoặc claim nghiên cứu), Devin phải ghi rõ giả định và dừng phần có nguy cơ vượt phạm vi. Devin vẫn có thể hoàn thành các phần nền tảng không phụ thuộc giả định đó.

### 24.4. Quy trình thực hiện bắt buộc

| Giai đoạn | Việc Devin phải làm | Artifact đầu ra / điều kiện hoàn tất |
|---|---|---|
| A. Repository reconnaissance | Kiểm tra trạng thái Git, cấu trúc thư mục và tài liệu điều phối liên quan. Đọc `AGENTS.md`, `RULES.md`, `PLAN.md`, `COORDINATION.md`, `GLOSSARY.md`, `PROGRESS.md` và `vi/README.md` nếu tồn tại; tìm đúng các mục P39+ liên quan, không cần nạp toàn bộ tài liệu không liên quan. | `task_scope.md` ghi phạm vi, branch, file được phép sửa và file bị cấm sửa. |
| B. Specification extraction | Đối chiếu bài với danh mục P39–P52, Track A/B, loại nghiên cứu, chuẩn nguồn, rubric và các hiệu chỉnh học thuật ở Phần 12–23. | `article_plan.md` gồm mục tiêu, câu hỏi, outline, claim dự kiến, bằng chứng cần có và điều kiện không áp dụng. |
| C. Literature verification | Tìm công trình gốc và closest prior work; lưu cơ sở dữ liệu, từ khóa, ngày tìm, bộ lọc, tiêu chí chọn/loại. Kiểm tra metadata nguồn; phân biệt DOI/preprint/phiên bản xuất bản; đánh dấu nguồn chưa xác minh. | `literature_log.md`, `references.bib`, `closest_prior_work.md` hoặc mục tương đương. |
| D. Claim registration | Chia các kết luận thành claim nhỏ, có thể kiểm tra; gắn mỗi claim với loại chứng cứ và trạng thái. | `claim_evidence_matrix.md` có `claim_id`, nội dung claim, trạng thái, evidence type, đường dẫn bằng chứng, giới hạn. |
| E. Drafting | Viết bài theo Track A/B và writing_mode; phân biệt rõ kiến thức đã biết, synthesis và proposal; phát biểu giả thiết trước khi dùng; giữ thuật ngữ nhất quán. | `article.md` hoặc `README.md` theo convention của repository. |
| F. Technical artifacts | Khi phù hợp, tạo pseudocode, proof, code, oracle/checker, generator, tests, benchmark và script tái lập. Không ép benchmark/oracle/formal proof vào loại nghiên cứu không cần chúng; phải nêu lý do `not_applicable`. | Các thư mục `proof/`, `src/`, `tests/`, `bench/` và protocol tương ứng. |
| G. Self-audit | Kiểm tra nhất quán claim–proof–complexity–code–experiment–citation; chạy các test có thể chạy; tìm placeholder, nguồn hỏng, công thức lỗi, ký hiệu chưa định nghĩa. | `author_self_audit.md`, trạng thái từng Hard Gate và danh sách issue còn mở. |
| H. Claude handoff | Tạo bản tóm tắt cốt lõi theo mẫu `CLAUDE_REVIEW_BRIEF.md`; cung cấp đường dẫn và line range tới bằng chứng. | Brief ngắn, đủ để Claude quyết định chính xác phần nào cần đọc sâu. |

### 24.5. Nguyên tắc viết và quản lý chứng cứ

1. **Không bịa nguồn:** Không tạo DOI, tên tác giả, venue, số trang, URL, kết quả hoặc trích dẫn. Nguồn chưa xác minh phải được gắn `unverified` và không được làm căn cứ duy nhất cho claim quan trọng.
2. **Không bịa kết quả:** Không điền số benchmark giả, không suy ra kết quả từ code chưa chạy, không viết “đã kiểm chứng” nếu chỉ đọc qua hoặc test thủ công.
3. **Không bịa chứng minh:** Không dùng các cụm “hiển nhiên”, “dễ thấy”, “tương tự” để che bước suy luận trọng yếu. Mỗi giả thiết phải được nêu rõ; mỗi định lý phải có điều kiện và kết luận chính xác.
4. **Không nhầm thử nghiệm với chứng minh:** Test hữu hạn hỗ trợ phát hiện lỗi, không chứng minh tính đúng đắn tổng quát. Đường cong scaling thực nghiệm không thay thế phân tích tiệm cận.
5. **Không nhầm novelty với khác biệt bề mặt:** Đổi tên, thay ngôn ngữ, đổi cấu trúc dữ liệu quen thuộc hoặc ghép kỹ thuật đã biết không tự động tạo đóng góp mới.
6. **Không phóng đại từ literature search:** Kết luận khoảng trống phải gắn với phạm vi, cơ sở dữ liệu, từ khóa và ngày tìm. Dùng “chưa tìm thấy trong phạm vi khảo sát” khi bằng chứng chưa đủ để kết luận mạnh hơn.
7. **Giữ nguyên lịch sử phủ định:** Giả thuyết bị bác bỏ, test thất bại và kết quả âm có ý nghĩa phải được lưu; không xóa để làm hồ sơ có vẻ thành công.
8. **Kiểm tra tính tương thích:** Không sửa `P00–P38`, không sửa `vi/tool.py`, không thay đổi cơ chế tiến độ dịch hiện có. Nếu task phát hiện lỗi ngoài scope, ghi issue riêng.

### 24.6. Definition of Done cho bản thảo do Devin tạo

Một bản thảo chỉ được đánh dấu `authoring_complete` khi:

- [ ] Đúng `article_id`, track, writing_mode và study_type.
- [ ] Phạm vi và giả thiết được nêu rõ; không trộn lẫn kiến thức đã biết với đề xuất.
- [ ] Các claim chính đều có `claim_id` và liên kết tới chứng cứ hoặc được đánh dấu `unsupported/open`.
- [ ] Related Work và closest prior work đủ cho phạm vi đã tuyên bố; nguồn chính đã xác minh hoặc đánh dấu chưa xác minh.
- [ ] Định nghĩa, ký hiệu, công thức, pseudocode và độ phức tạp nhất quán.
- [ ] Proof, test, checker, benchmark và reproducibility được áp dụng theo đúng loại nghiên cứu; mọi mục `not_applicable` có lý do.
- [ ] Có limitations, threats to validity và các vấn đề chưa giải quyết.
- [ ] `metadata.yaml` pass `scripts/validate_research_metadata.py` (schema v3.2).
- [ ] Bản `CLAUDE_REVIEW_BRIEF.md` khớp với phiên bản bài và commit hiện tại.
- [ ] Không có placeholder giả dạng kết quả cuối cùng, không còn claim vượt quá bằng chứng.

`authoring_complete` **không đồng nghĩa** `review_passed`, `research_ready` hoặc `publication_candidate`.

---

## 25. Giao thức Claude đọc hiểu cốt lõi và phản biện theo mục tiêu

### 25.1. Mục tiêu: đọc ít hơn nhưng không hạ chuẩn kiểm định

Claude Sonnet 5.6 nhận vai trò **Lead Reviewer**. Để tiết kiệm ngữ cảnh, Claude không cần nạp toàn bộ bài viết trong một lượt. Devin phải cung cấp `CLAUDE_REVIEW_BRIEF.md` có cấu trúc cố định, tóm lược chuỗi lập luận cốt lõi và chỉ dẫn tới bằng chứng gốc.

Brief là **bản đồ kiểm toán**, không phải bằng chứng thay thế. Claude có thể dùng brief để hiểu nhanh bài, xác định rủi ro và chọn vùng cần mở. Claude không được xác nhận một định lý, proof, novelty hoặc kết quả thực nghiệm chỉ dựa trên lời tóm tắt của tác giả.

### 25.2. Hai tầng kiểm duyệt

**Tầng 1 — Core Brief Review:** Claude đọc bản brief, kiểm tra cấu trúc vấn đề, mô hình, claim, thuật toán, proof outline, độ phức tạp, novelty, evidence map, giới hạn và các điểm chưa rõ. Mục tiêu là phát hiện mâu thuẫn lớn và lập danh sách kiểm tra có ưu tiên.

**Tầng 2 — Targeted Evidence Audit:** Claude chỉ mở đúng file/đoạn/artifact cần thiết để xác minh các claim trọng yếu. Ví dụ:

- Claim về đúng đắn → mở phát biểu định lý, giả thiết, proof đầy đủ và các lemma liên quan.
- Claim về độ phức tạp → mở pseudocode, phép đếm chi phí và proof độ phức tạp.
- Claim novelty → mở closest-prior-work table và các nguồn gốc liên quan; khi cần, yêu cầu Gemini cập nhật search log.
- Claim hiệu năng → mở protocol, baseline, raw data, script phân tích và môi trường.
- Claim về implementation → mở code, tests, checker và kết quả chạy.
- Claim về trích dẫn → mở metadata nguồn và đoạn tài liệu hỗ trợ.

Không yêu cầu Claude đọc hết toàn bộ bài nếu các phần không liên quan không ảnh hưởng đến claim đang kiểm tra. Tuy nhiên, nếu một claim phụ thuộc vào nhiều phần, Claude phải mở đủ tất cả các đoạn liên quan trước khi ra verdict.

### 25.3. Yêu cầu đối với Core Review Brief

Bản brief mỗi bài nên nằm trong khoảng **1.000–2.000 từ**, ngoại trừ bảng dữ liệu hoặc theorem statement cần thiết; nếu bài phức tạp hơn, ưu tiên phụ lục có cấu trúc thay vì viết một bản tóm tắt dài không kiểm soát. Brief phải có:

1. Định danh bài, branch/commit, trạng thái và phạm vi.
2. Vấn đề nghiên cứu trong 3–5 câu; model, input/output và giả thiết.
3. Tối đa 3–7 câu hỏi nghiên cứu và 1–5 claim chính có mã `C1...Cn`.
4. Phương pháp/thuật toán cốt lõi; pseudocode hoặc flow ngắn nếu cần.
5. Phát biểu chính xác của theorem/proposition/guarantee hoặc claim thực nghiệm trọng tâm.
6. Proof architecture: các lemma, invariant, bước khó, giả thiết được dùng; không thay proof đầy đủ.
7. Phân tích độ phức tạp với công thức và phép đếm chi phí then chốt.
8. Novelty map: 3–7 công trình gần nhất, điểm tương đồng/khác biệt, trạng thái xác minh và phạm vi tìm kiếm.
9. Evidence map: claim nào được chứng minh, thử nghiệm, kiểm tra code hoặc chỉ mới là giả thuyết.
10. Kết quả thực nghiệm chính, protocol, baseline và giới hạn — chỉ khi có thực nghiệm.
11. Các rủi ro, phản ví dụ đã thử, kết quả âm và câu hỏi chưa giải quyết.
12. Danh sách file/line range/URL/commit cụ thể Claude nên mở; nêu rõ lý do cho từng mục.

### 25.4. Giao thức phản biện

Claude cần phản biện theo thứ tự ưu tiên:

1. **Correctness:** phát biểu có đúng mô hình và giả thiết không; có phản ví dụ đơn giản không?
2. **Proof validity:** mọi trường hợp, điều kiện biên, tính dừng, bất biến và xác suất thành công có được xử lý không?
3. **Complexity:** phép đếm chi phí có đúng không; có bỏ sót chi phí khởi tạo, cập nhật, truy vấn, bộ nhớ hoặc tham số không?
4. **Novelty and positioning:** claim có bị công trình gần nhất bao phủ không; mức đóng góp có bị phóng đại không?
5. **Evidence quality:** protocol, baseline, dữ liệu, thống kê và phép kiểm tra có hỗ trợ đúng claim không?
6. **Implementation and reproducibility:** mô tả, pseudocode, code, test và artifact có khớp không?
7. **Presentation:** thuật ngữ, cấu trúc và giải thích có khiến người đọc hiểu sai không?

Mỗi nhận xét phải có `issue_id`, mức độ (`critical`, `major`, `minor`), claim bị ảnh hưởng, bằng chứng/đường dẫn, lý do, hướng sửa và điều kiện đóng issue. Tránh nhận xét chung chung không thể hành động.

### 25.5. Verdict và giới hạn thẩm quyền

Dùng một verdict tổng:

- `PASS`: các cổng áp dụng đã được kiểm tra bằng chứng đủ; không còn lỗi critical/major chưa xử lý.
- `CONDITIONAL_PASS`: nền tảng có thể chấp nhận được nhưng còn sửa đổi cụ thể; chưa phải Research Ready.
- `FAIL`: có lỗi cốt lõi về correctness, proof, complexity, novelty hoặc evidence.
- `INSUFFICIENT_EVIDENCE`: không thể kết luận do thiếu file, nguồn, dữ liệu, proof hoặc quyền truy cập.

Verdict phải kèm trạng thái từng Gate G0–G7 (`pending|pass|fail|blocked|not_applicable`, N/A kèm lý do). `PASS` của Claude là kết quả phản biện nội bộ bằng AI (`proof_reviewer`, advisory); không được trình bày như human peer review hoặc acceptance của venue. Claude không tự chuyển `contribution_maturity`/`novelty.status`/readiness label lên mức cao hơn nếu thiếu điều kiện độc lập ở Mục 3.3, 17 và 18; `human_expert_reviewer` là tầng riêng cho `research_ready`.

---

## 26. Cấu trúc hồ sơ một bài và giao thức phiên bản

### 26.1. Cấu trúc khuyến nghị (v3.2)

```text
research/
└── PXX.YY-short-topic/
    ├── README.md
    ├── article.md
    ├── metadata.yaml              # Schema v3.2 — validate bằng scripts/validate_research_metadata.py
    ├── CLAUDE_REVIEW_BRIEF.md
    ├── article_plan.md
    ├── task_scope.md
    ├── validation_plan.md         # Chọn bước pipeline áp dụng theo study_type (Mục 4.2–4.3)
    ├── literature/
    │   ├── literature_protocol.md
    │   ├── literature_matrix.csv
    │   ├── closest_prior_work.md
    │   └── discovery_backlog.md   # Wrapper/chưa canonical — không phải citation cuối
    ├── references.bib
    ├── claim_evidence_matrix.md
    ├── author_self_audit.md
    ├── ai_use_log.md
    ├── hypotheses.yaml            # Sổ đăng ký giả thuyết (kể cả đã bác bỏ)
    ├── proof/                     # khi claim cần proof
    ├── src/                       # khi có implementation
    ├── tests/                     # khi có implementation/testable properties
    ├── bench/                     # khi có claim thực nghiệm
    └── reviews/
        ├── claude_review_v1.md
        ├── adversarial_review_v1.md
        ├── response_matrix.md
        └── decision_log.md
```

Các file/thư mục không áp dụng có thể bỏ qua; không tạo file rỗng chỉ để lấp cấu trúc. `README.md` phải nói rõ artifact nào không áp dụng và lý do. Traceability bắt buộc: `claim_id → evidence_paths → reference/artifact version → gate_id → reviewer finding → response/closure → commit_sha`.

### 26.2. Đồng bộ brief với bài viết

- Brief phải ghi `commit`, `article_path`, `article_version`, `generated_at` và `brief_version`.
- Mỗi vùng bằng chứng phải có `path`, `heading` hoặc `line_range`; line range chỉ có giá trị đối với commit được ghi trong brief.
- Mỗi claim trong brief phải dùng cùng `claim_id` với `claim_evidence_matrix.md`.
- Khi sửa theorem, proof, thuật toán, complexity, novelty hoặc kết quả thực nghiệm, Devin phải cập nhật brief và ma trận claim-evidence.
- Claude phải đánh dấu `stale_brief` nếu commit hoặc nội dung nguồn khác với bản brief đang đọc. Không dùng brief cũ để duyệt bản mới.

### 26.3. Quy tắc thay đổi và bàn giao

- Mỗi bài làm việc trên branch riêng hoặc worktree riêng; không để nhiều agent ghi đè cùng file/branch.
- Devin ghi rõ file đã tạo/sửa/xóa và lý do; không âm thầm chỉnh phạm vi.
- Không squash, merge vào `main` hoặc thay đổi các tài liệu điều phối chung khi chưa được cấp quyền.
- Reviewer report là artifact độc lập; không sửa nội dung phản biện để làm cho verdict đẹp hơn. Phản hồi của tác giả phải nằm ở `response_to_reviewers.md` hoặc decision log.

---

## 27. Handoff chuẩn: từ Devin sang Claude Sonnet 5.6

Thông điệp bàn giao cần có dạng ngắn sau (điền giá trị thật, không dùng placeholder khi gửi thực tế):

```text
TASK: Review PXX.YY
ROLE: You are Lead Reviewer (Claude Sonnet 5.6), not co-author.
SOURCE OF TRUTH: research/PXX.YY-short-topic/CLAUDE_REVIEW_BRIEF.md
ARTICLE: research/PXX.YY-short-topic/article.md
COMMIT: <exact commit SHA>

Review protocol:
1. Read the Core Review Brief first.
2. Check that its commit matches the repository state.
3. Return the top critical risks and the exact evidence blocks you need.
4. Inspect only those source ranges/artifacts; do not load the whole article by default.
5. Never approve a theorem, novelty claim, benchmark or correctness claim from the brief alone.
6. Return a verdict, per-gate status, prioritized issues and exact closure criteria.
7. If evidence is missing, use INSUFFICIENT_EVIDENCE rather than guessing.

Do not rewrite the article. Do not invent references or results. Do not describe AI review as external peer review.
```

---

## 28. Nguyên tắc ưu tiên khi các quy tắc có vẻ xung đột

Khi hướng dẫn cũ, prompt của agent và task mới không thống nhất, áp dụng thứ tự sau:

1. An toàn, liêm chính học thuật và sự thật của bằng chứng.
2. Phạm vi/điều kiện được Research Lead phê duyệt cho task cụ thể.
3. **P39+ v3.2 đã hợp nhất** (schema, G0–G7, RACI, migration) sau khi Research Lead chấp thuận; phụ lục v3.2 chỉ còn giá trị lịch sử.
4. Các hiệu chỉnh học thuật tại Phần 12–23.
5. Giao thức tác giả và phản biện tại Phần 24–27.
6. Cấu trúc Track A/B tại Phần 3.
7. Quy ước trình bày hoặc tối ưu tốc độ của từng agent.

Không được dùng yêu cầu “viết nhanh”, “đọc ít”, “tối ưu token” để bỏ proof obligation, bỏ kiểm tra nguồn, che giấu dữ liệu thiếu hoặc hạ chuẩn Hard Gate. Tối ưu ở đây là **nén phần điều hướng và chỉ đọc sâu vùng có liên quan**, không phải giảm độ sâu kiểm chứng.

---

## 29. Checklist nghiệm thu hệ thống vận hành Devin–Claude

- [ ] Devin nhận đúng một `article_id` và đúng `writing_mode`.
- [ ] Devin tìm đúng mục trong catalogue P39–P52 và các ranh giới chủ đề gần kề.
- [ ] Brief có commit SHA và đồng bộ với bài viết.
- [ ] Các claim có ID và đường dẫn bằng chứng.
- [ ] Claude có thể định vị theorem/proof, complexity, sources, tests và raw results mà không cần đọc toàn bài.
- [ ] Claude được yêu cầu mở bằng chứng gốc trước khi xác nhận claim trọng yếu.
- [ ] Review report có verdict, per-gate status và issue cụ thể.
- [ ] Không nhầm AI review với peer review độc lập của con người.
- [ ] Không có thay đổi ngoài phạm vi, đặc biệt `P00–P38` và `vi/tool.py`.
- [ ] Lịch sử phiên bản, issue, kết quả âm và quyết định được lưu lại.

**Tiêu chí thành công của quy trình:** Devin có thể tạo bản thảo và hồ sơ chứng cứ có thể kiểm tra; Claude có thể hiểu cấu trúc lập luận từ brief ngắn và chỉ cần mở các vùng bằng chứng liên quan để phản biện; mọi kết luận vẫn truy ngược được tới bài viết, proof, nguồn, code hoặc dữ liệu ở commit cụ thể.

