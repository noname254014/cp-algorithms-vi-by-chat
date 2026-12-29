# P39_Phong_nghien_cuu_thuat_toan_moi_v3.md

# P39+ — Đặc tả học thuật và kỹ thuật cho hệ thống nghiên cứu và phát triển thuật toán mới

> **Loại tài liệu:** Tài liệu đặc tả học thuật và kỹ thuật (Academic & Engineering Specification) — nền móng cho toàn bộ chuỗi chương mở rộng `P39+`.  
> **Repository:** `noname254014/cp-algorithms-vi-by-chat`  
> **Phạm vi:** Tập mở rộng độc lập sau các gói dịch/biên tập `P00–P38` của dự án `cp-algorithms-vi-by-chat`.  
> **Phiên bản:** v3.1 (Hợp nhất schema, Gate và quy tắc phát hành).
> **Changelog v3.1:** Hợp nhất metadata tại Mục 10.2/19; chuẩn hóa Gate G0–G7 và RACI; tách maturity, validation và review verdict; thay các URL Google-search-wrapper bằng URL đích được mã hóa (chưa đồng nghĩa đã kiểm tra sống). Mục 19 là schema chuẩn duy nhất; Mục 10.2 chỉ dẫn chiếu. Không thay đổi nội dung P00–P38.  
> **Trạng thái xác minh:** Tài liệu quy chuẩn vận hành và khung tham khảo. Không tuyên bố bất kỳ thuật toán mới, kết quả chưa công bố hoặc xếp hạng tạp chí Q1/Q2 nào khi chưa có bằng chứng kiểm chứng độc lập.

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
19. [Metadata Schema học thuật v3.1 (chuẩn duy nhất)](#19-metadata-schema-học-thuật-v31-chuẩn-duy-nhất)
20. [Nguồn phương pháp luận bổ sung](#20-nguồn-phương-pháp-luận-bổ-sung)
21. [Checklist nghiệm thu học thuật trước khi giao Devin](#21-checklist-nghiệm-thu-học-thuật-trước-khi-giao-devin)
22. [Tuyên bố về phạm vi và giới hạn của P39+](#22-tuyên-bố-về-phạm-vi-và-giới-hạn-của-p39+)
23. [Chuẩn tham chiếu chất lượng học thuật cho P39+](#23-chuẩn-tham-chiếu-chất-lượng-học-thuật-cho-p39+)

---

## Quy ước và ranh giới cốt lõi

- Mã `P39`, `P40`, ..., `P52` là mã chương mở rộng; **không thay thế, không đánh số lại và không chỉnh sửa** các gói `P00–P38`.
- **Phân biệt ba loại nội dung trong toàn hệ thống `P39+`:**
  1. **Nguồn gốc kiến thức (Source-Backed Established Knowledge):** định lý, thuật toán, mô hình và kết quả đã công bố trong tài liệu học thuật có thể kiểm chứng.
  2. **Phần tổng hợp (Synthesis):** so sánh, taxonomy, sơ đồ quy giảm, phân tích kết nối giữa các công trình do dự án biên soạn (phải ghi nguồn thành phần).
  3. **Đề xuất mới (Candidate Proposal / Original Claim):** giả thuyết, biến thể, cải tiến hoặc thuật toán do dự án đề xuất — bắt buộc gắn trạng thái `novelty_status: candidate` cho đến khi hoàn tất kiểm chứng độc lập.
- **Nguyên tắc chống ngộ nhận:** Không đồng nhất một ý tưởng mới với một đóng góp khoa học. Mọi nhãn “thuật toán mới”, “chưa từng công bố”, “đã xác minh” hay hạng tạp chí (`Q1/Q2`) chỉ được phép sử dụng khi có bằng chứng truy xuất được và xác nhận từ reviewer độc lập.
- Các liên kết dạng `scholar.google.com/scholar?q=...` được coi là **cổng tra cứu tạm thời (discovery link)**, **không** được dùng làm trích dẫn học thuật cuối cùng trong bài viết chính thức.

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

Mỗi bài viết trong hệ thống `P39+` phải đăng ký rõ một trong ba nhãn: `ICPC` (Track A), `Research` (Track B), hoặc `ICPC + Research` (viết bản Track A riêng hoặc tách hai file để không làm loãng chuẩn học thuật của Track B).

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

### 3.3. Phân định 5 cấp độ đóng góp (Anti-Overclaiming Classification)

Mọi bài Track B bắt buộc phải tự phân loại vào **đúng một** cấp độ cao nhất mà bằng chứng hiện tại thực sự hỗ trợ:

| Cấp độ đóng góp (phân loại lịch sử; không phải enum `contribution_class` của schema v3.1) | Định nghĩa chính xác | Yêu cầu bằng chứng tối thiểu | Điều KHÔNG được tuyên bố |
|---|---|---|---|
| **1. `new_idea`** | Ý tưởng/giả thuyết ban đầu chưa có chứng minh hoặc thực nghiệm đầy đủ. | Phác thảo toán học rõ ràng, phân tích sơ bộ, chưa có phản ví dụ ngay lập tức. | Không được gọi là “thuật toán đúng”, “nhanh hơn” hay “đóng góp khoa học”. |
| **2. `known_variant`** | Biến thể kỹ thuật, tái cấu trúc hoặc áp dụng lại thuật toán đã biết cho bối cảnh hẹp. | Chỉ rõ bài gốc, chỉ rõ điểm khác biệt, kiểm chứng đúng đắn và test. | Không được gọi là “thuật toán mới” nếu chỉ đổi cấu trúc dữ liệu quen thuộc hoặc ghép nối đơn giản. |
| **3. `empirical_improvement`** | Cải tiến thực nghiệm rõ rệt (thời gian thực thi, cache, bộ nhớ, hằng số) trên bộ benchmark công bằng. | Benchmark lặp lại được, baseline SOTA mạnh, kiểm định thống kê, ablation và phân tích giới hạn. | Không được khẳng định cải tiến tiệm cận (asymptotic) nếu chỉ cải thiện hằng số. |
| **4. `theoretical_improvement`** | Cải thiện cận độ phức tạp, tỉ lệ xấp xỉ, hệ số cạnh tranh hoặc nới lỏng giả thiết toán học. | Chứng minh hoàn chỉnh được kiểm tra chéo (và formal verification nếu có), đối chiếu cận dưới/công trình gần nhất. | Không được khẳng định thực thi nhanh hơn trong thực tế nếu hằng số chưa được benchmark. |
| **5. `defensible_scientific_contribution`** | Đóng góp khoa học hoàn chỉnh có khả năng đứng vững trước phản biện độc lập. | Đáp ứng đồng thời: Novelty đã rà soát kỹ literature + Chứng minh/Thực nghiệm đạt ngưỡng `Research Ready` trở lên + Tái lập đầy đủ + Đánh giá độc lập (không chỉ AI). | Không được tự gắn nhãn “chấp nhận hội nghị/Q1” trước khi qua peer review thật bên ngoài. |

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
| 20 | Viết bài nghiên cứu | Toàn bộ artifact Bước 1–19 | Bản thảo theo Track A/B | Đủ mục bắt buộc, trích dẫn thật 100%, không còn placeholder | Markdown, LaTeX, BibTeX | ChatGPT (biên tập) + Gemini (soát nguồn) | Tuyên bố vượt quá bằng chứng ở Abstract/Conclusion | Quay lại bước thiếu bằng chứng trước khi chuyển phản biện |
| 21 | Phản biện độc lập | Bản thảo + repo code + dữ liệu | Báo cáo phản biện độc lập (có rubric) | Tách hoàn toàn khỏi agent tác giả; chạy lại test/proof và chấm theo Hard Gates | Checklist Rubric Phần 6 | Claude (Lead) + Grok (Adversarial) + Human Reviewer | AI tự khen bài do chính AI vừa viết | **Quay lại bước lỗi** nếu trượt bất kỳ Hard Gate nào |
| 22 | Sửa đổi và công bố | Báo cáo phản biện | Phiên bản chốt + response letter + artifact tái lập | Research Lead ký duyệt; gán đúng ngưỡng trưởng thành; đóng gói tái lập | Git tag, Release, Zenodo/DOI (nếu public) | Research Lead (quyết định cuối) | Phát hành khi còn điểm FAIL hoặc chưa xác minh nguồn | Chưa công bố nếu còn tranh chấp nghiêm trọng chưa giải quyết |

### 4.1. Cơ chế chống AI tự xác nhận giả thuyết (Anti-Self-Confirmation Protocol)

1. **Nguyên tắc phân tách vai trò (Separation of Duties):** Agent tạo ra giả thuyết/thuật toán (Author) **tuyệt đối không** được là Agent duy nhất ký duyệt chứng minh, độ phức tạp hay novelty.
2. **Bắt buộc đối chứng cơ học (Mechanical Grounding):** Mọi claim đúng đắn phải có bằng chứng phù hợp: chứng minh toán học là nền tảng cho claim phổ quát; kiểm thử, oracle, checker, sanitizer và formal verification là các lớp bổ trợ. Không lớp kiểm thử hữu hạn nào thay thế được chứng minh tổng quát. Chọn oracle/differential testing khi có thể; nếu không, ghi rõ phương pháp kiểm chứng thay thế và giới hạn.
3. **Tách tập instance (Instance Split):** Generator dùng để tinh chỉnh heuristic/tham số (`dev set`) phải tách khỏi tập instance dùng để báo cáo benchmark cuối (`eval set`), cố định random seed trước khi chạy.
4. **Kiểm tra đối kháng cưỡng bức (Mandatory Red-Teaming):** Trước khi qua Bước 10 và Bước 19, Grok (Adversarial Reviewer) phải nộp danh sách ít nhất **3 cố gắng tấn công** (cố tìm phản ví dụ, cố chỉ ra giả định ngầm, cố tìm bài báo trùng). Nếu chưa có biên bản red-team, cổng chuyển bước bị khóa.
5. **Con người chốt trạng thái cao nhất:** Không AI Agent nào được tự chuyển `novelty_status` sang `independently_assessed` hoặc `lifecycle.review_verdict` sang `accepted_for_internal_release`; mức `Research Ready` / `Submission Candidate` cần Research Lead và reviewer con người theo điều kiện Gate G6.

---

## 5. Hệ thống điều phối Multi-Agent và cơ chế kiểm soát

> **Tuyên bố giới hạn:** Hệ thống Multi-Agent giúp tăng tốc tìm kiếm, kiểm chứng và phản biện nội bộ, **không thay thế** chuyên gia phản biện độc lập (human peer review) và **không bảo đảm** bài báo sẽ được chấp nhận xuất bản tại hội nghị hay tạp chí.

### 5.1. Ma trận vai trò và giới hạn quyền hạn

| Vai trò | Định danh | Nhiệm vụ chính | Không được phép làm |
|---|---|---|---|
| **Research Architect** | ChatGPT | Thiết kế nghiên cứu, mô hình hóa, phân rã bài toán, điều phối pipeline, soạn bản thảo hợp nhất. | Tự chấm điểm PASS cho giả thuyết của mình; tự bịa nguồn tham khảo hoặc DOI. |
| **Literature Researcher** | Gemini | Tìm kiếm, đối chiếu và xác minh paper/DOI/arXiv/sách; lập taxonomy và kiểm tra research gap, novelty check. | Tuyên bố “chưa từng ai làm” khi chưa kiểm tra đủ cơ sở dữ liệu; dùng link search thay trích dẫn gốc. |
| **Implementation Engineer** | Devin | Triển khai oracle, prototype C++17/20/Java, generator, differential/stress test, benchmark, ablation và tài liệu tái lập. | Sửa đặc tả toán học ngầm để code pass test mà không báo lại Architect/Reviewer. |
| **Lead Reviewer** | Claude Sonnet 5.6 | Kiểm toán toán học, logic, chứng minh, độ phức tạp, code correctness, sự khớp nhau giữa pseudocode và mã nguồn, chấm rubric. | Duyệt bài bỏ qua Hard Gate; sửa giả thiết để hợp thức hóa chứng minh lỗi. |
| **Adversarial Reviewer** | Grok | Tìm phản ví dụ, bẻ gãy giả định ngầm, phát hiện edge case độc hại, tấn công tuyên bố novelty và diễn giải thiếu căn cứ. | Chỉ nhận xét chung chung (“cần làm rõ hơn”) mà không nêu giả định/ca tấn công cụ thể. |
| **Research Lead** | Người quản lý dự án | Quyết định hướng nghiên cứu, giải quyết bất đồng cuối cùng, cấp quyền thay đổi repo và duyệt ngưỡng `Research Ready` / `Publication Candidate`. | Không dùng tổng điểm để bỏ qua lỗi Hard Gate về tính đúng đắn. |

### 5.2. Ma trận phân quyền (RACI) tại các cổng quan trọng

`R` = Responsible (Thực hiện) · `A` = Accountable (Chịu trách nhiệm chốt) · `C` = Consulted (Tham vấn) · `I` = Informed (Nhận thông tin)

| Hoạt động / Gate | ChatGPT | Gemini | Devin | Claude Sonnet 5.6 | Grok | Research Lead |
|---|---|---|---|---|---|---|
| G0 — Problem & scope | R | C | I | C | C | **A** |
| G1 — Prior work | C | R | I | C | C | **A** |
| G2 — Claim & design | R | C | C | C | C | **A** |
| G3 — Correctness | C | I | R (implementation/tests) | R (proof review) | R (adversarial) | **A** |
| G4 — Evidence | C | C | R (runs/artifact) | R (audit) | C | **A** |
| G5 — Reproducibility & artifact | I | I | R | C | I | **A** |
| G6 — Independent review | I | C | I | C (internal review only) | C (internal review only) | **A** |
| G7 — Release | I | I | C | C | C | **A** |

RACI này mô tả phân công nội bộ; `Claude` và `Grok` không được xem là reviewer độc lập bên ngoài. Gate G6 yêu cầu reviewer con người phù hợp khi claim và maturity yêu cầu phản biện độc lập.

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

### 6.4. Diễn giải điểm và mức trưởng thành

Điểm rubric 0–100 chỉ là chỉ báo nội bộ, không tự động quyết định lifecycle hoặc verdict. Trạng thái được lưu riêng theo `development_stage`, `validation_stage` và `review_verdict` trong Mục 19. Điểm cao không thể vượt qua Gate FAIL/BLOCKED; Gate `not_applicable` chỉ hợp lệ khi có lý do. Mức `Research Ready` và `Submission Candidate` là nhãn chuẩn bị nội bộ, không phải verdict của venue. `Published/Accepted` chỉ được ghi sau quyết định chính thức của venue.
---

## 7. Bản đồ và danh mục chi tiết các chương P39–P52

Các chương `P39–P52` và toàn bộ 85 đề mục gốc được **giữ nguyên cấu trúc và mã số** để bảo đảm tính ổn định tham chiếu. Các đề mục P52.07 và P52.08 được bổ sung trong giai đoạn v2.0; v3.1 giữ lại nội dung lịch sử đó và không hàm ý rằng toàn bộ URL trong danh mục đã được kiểm chứng.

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
  - [The Cell-Probe Complexity of Dynamic Data Structures — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=cell-probe+complexity+dynamic+data+structures)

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
  - [The Power of Linear-Time Coin-Flipping — Yao, FOCS 1982 (cổng tra cứu tạm thời)](https://scholar.google.com/scholar?q=Yao+The+Power+of+Linear-Time+Coin-Flipping+1982)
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
  - [Engineering External Memory Algorithms — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=engineering+external+memory+algorithms)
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
  - [The Complexity of 3SUM — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=3SUM+fine+grained+complexity+survey)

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
  - [A Framework for Kernelization Lower Bounds — Bodlaender et al. (cổng tra cứu tạm thời)](https://scholar.google.com/scholar?q=A+Framework+for+Kernelization+Lower+Bounds+Bodlaender)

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
  - [The Exponential Time Hypothesis — Impagliazzo and Paturi (cổng tra cứu tạm thời)](https://scholar.google.com/scholar?q=Impagliazzo+Paturi+Exponential+Time+Hypothesis)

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
  - [Online and Dynamic Matching — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=dynamic+matching+algorithms+approximation)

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
  - [Dinic’s Algorithm — original publication record (cổng tra cứu tạm thời)](https://scholar.google.com/scholar?q=Dinic+Algorithm+for+Solution+of+a+Problem+of+Maximum+Flow+in+Networks+1970)
  - [Edmonds–Karp Algorithm — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=Edmonds+Karp+Theoretical+Improvements+in+Algorithmic+Efficiency+for+Network+Flow+Problems)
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
  - [A Polynomial Time Primal Network Simplex Algorithm — Orlin (cổng tra cứu tạm thời)](https://scholar.google.com/scholar?q=Orlin+primal+network+simplex+algorithm)
  - [Introduction to Linear Optimization — Bertsimas and Tsitsiklis](https://athenasc.com/linoptbook.html)

### P42.04 — Bộ co giãn đồ thị và bộ tiên tri khoảng cách (Graph Spanners and Distance Oracles)
- **Khung lý thuyết liên quan:** Metric Embeddings; Stretch; Sparse Spanners; Thorup–Zwick Oracles; Doubling Dimension; Separator-Based Oracles.
- **Nguồn:**
  - [Approximate Distance Oracles — Thorup and Zwick](https://doi.org/10.1145/1039488.1039493)
  - [Spanners and Sparse Graph Approximation — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=graph+spanners+survey+distance+oracles)
  - [The Design of Approximation Algorithms — Williamson and Shmoys](https://www.cambridge.org/core/books/design-of-approximation-algorithms/)

### P42.05 — Bài toán lát cắt, phân hoạch và liên thông bền vững (Cuts, Sparsest Cut and Robust Connectivity)
- **Khung lý thuyết liên quan:** Edge Connectivity; Vertex Connectivity; Cut Sparsifiers; Spectral Graph Theory; Cheeger Inequality; Semidefinite Programming.
- **Nguồn:**
  - [Minimum Cuts in Near-Linear Time — David R. Karger (arXiv:cs/9812007; J. ACM 47(1), 2000)](https://arxiv.org/abs/cs/9812007)
  - [A Simple Algorithm for Minimum Cuts in Near-Linear Time — LIPIcs SWAT 2020](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SWAT.2020.12)
  - [Spectral Graph Theory — Fan Chung](https://www.ams.org/books/cbms/92/)
  - [Graph Sparsification — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=graph+sparsification+survey)

### P42.06 — Đường đi nhiều tiêu chí và tối ưu hóa đa mục tiêu trên đồ thị (Multiobjective Graph Optimization)
- **Khung lý thuyết liên quan:** Pareto Optimality; Multiobjective Shortest Paths; Label-Setting; Approximate Pareto Sets; Multi-Criteria Optimization.
- **Nguồn:**
  - [Multiobjective Shortest Paths — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=multiobjective+shortest+path+survey)
  - [Approximation Algorithms — Vazirani](https://doi.org/10.1007/978-3-662-04565-7)
  - [Multiobjective Optimization — Ehrgott](https://link.springer.com/book/10.1007/978-3-662-08994-8)

---

# P43 — Cấu trúc dữ liệu nâng cao

### P43.01 — Cấu trúc dữ liệu bền vững và cấu trúc dữ liệu phiên bản (Persistent Data Structures)
- **Khung lý thuyết liên quan:** Partial Persistence; Full Persistence; Confluent Persistence; Path Copying; Fat Nodes; Functional Data Structures.
- **Nguồn:**
  - [Making Data Structures Persistent — Driscoll, Sarnak, Sleator and Tarjan](https://doi.org/10.1016/0022-0000(89)90034-2)
  - [Purely Functional Data Structures — Chris Okasaki](https://www.cs.cmu.edu/~rwh/theses/okasaki.pdf)
  - [Persistent Data Structures — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=persistent+data+structures+survey)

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
  - [Range Searching — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=range+searching+data+structures+survey)

### P43.05 — Cây tìm kiếm số nguyên và cấu trúc predecessor (Integer Searching and Predecessor Structures)
- **Khung lý thuyết liên quan:** Fusion Trees; Van Emde Boas Trees; Y-Fast Tries; X-Fast Tries; Cell-Probe Complexity; Word-RAM.
- **Nguồn:**
  - [The Complexity of Maintaining Information in Data Structures — Fredman and Saks](https://doi.org/10.1145/73007.73040)
  - *Surpassing the Information Theoretic Barrier with Fusion Trees* — Fredman and Willard, *J. Comput. System Sci.*, 47 (1993), pp. 424–436 (chưa gắn DOI; tra cứu tại [SIAM citation context](https://epubs.siam.org/doi/10.1137/S0097539797322425)).
  - [Integer Sorting and Information Theoretic Models — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=integer+predecessor+data+structures+survey)

### P43.06 — Chỉ mục học được và cấu trúc dữ liệu dựa trên mô hình (Learned Indexes)
- **Khung lý thuyết liên quan:** Learned Indexes; Data-Structure Learning; Piecewise Linear Models; Error-Bounded Search; Distribution-Aware Indexing; Model Robustness.
- **Nguồn:**
  - [The Case for Learned Index Structures — Kraska et al.](https://arxiv.org/abs/1712.01208)
  - [A Survey of Learned Indexes — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=survey+learned+index+structures)
  - [The PGM-index: a fully-dynamic compressed learned index](https://pgm.di.unipi.it/)

---

# P44 — Quy hoạch động và tối ưu hóa cấu trúc

### P44.01 — Ma trận Monge và tính đơn điệu của nghiệm tối ưu (Monge Arrays and Monotone Minima)
- **Khung lý thuyết liên quan:** Monge Property; Total Monotonicity; Quadrangle Inequality; Matrix Searching; SMAWK.
- **Nguồn:**
  - [Geometric Applications of a Matrix-Searching Algorithm — Aggarwal et al.](https://doi.org/10.1007/BF01840359)
  - [SMAWK / Totally Monotone Matrix Searching — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=SMAWK+totally+monotone+matrix+searching)
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)

### P44.02 — Tối ưu quy hoạch động bằng chia để trị (Divide-and-Conquer DP Optimization)
- **Khung lý thuyết liên quan:** Monotone Optima; Divide and Conquer Optimization; Monge Arrays; Matrix Search; Quadrangle Inequality.
- **Nguồn:**
  - [Geometric Applications of a Matrix-Searching Algorithm](https://doi.org/10.1007/BF01840359)
  - [CP-Algorithms — Divide and Conquer DP](https://cp-algorithms.com/dynamic_programming/divide-and-conquer-dp.html)
  - [Monge Arrays and Optimization — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=Monge+arrays+divide+and+conquer+dynamic+programming)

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
  - [Tropical Mathematics — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=tropical+algebra+min-plus+algorithms+survey)

### P44.06 — Tối ưu tham số và tìm kiếm đáp án trong quy hoạch động (Parametric Search and Lagrangian DP)
- **Khung lý thuyết liên quan:** Parametric Search; Lagrangian Relaxation; Aliens Trick; Convex Optimization; Monotone Feasibility; Binary Search on the Answer.
- **Nguồn:**
  - [Parametric Search — Megiddo](https://doi.org/10.1016/0022-0000(83)90002-9)
  - [Dynamic Programming and Optimal Control — Bertsekas](https://www.athenasc.com/dpbook.html)
  - [Lagrangian Relaxation in Combinatorial Optimization — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=Lagrangian+relaxation+dynamic+programming+optimization)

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
  - [FM-index — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=FM-index+Ferragina+Manzini+survey)

### P45.04 — Nén văn phạm và chỉ mục cho chuỗi lặp (Grammar Compression and Indexing Repetitive Texts)
- **Khung lý thuyết liên quan:** Straight-Line Programs; Grammar-Based Compression; Lempel–Ziv Parsing; Recompression; String Attractors; Compressed Pattern Matching.
- **Nguồn:**
  - [Grammar-Based Compression — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=grammar+based+compression+string+algorithms+survey)
  - [Lempel–Ziv Compression and Its Applications — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=Lempel+Ziv+compressed+text+indexing+paper)
  - [String Attractors — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=string+attractors+compressed+text+indexing)

### P45.05 — Edit distance, LCS và giới hạn độ phức tạp (Edit Distance, LCS and Fine-Grained Barriers)
- **Khung lý thuyết liên quan:** Levenshtein Distance; Longest Common Subsequence; SETH; Fine-Grained Reductions; Banded DP; Bit-Parallel Algorithms.
- **Nguồn:**
  - [Edit Distance Cannot Be Computed in Strongly Subquadratic Time (unless SETH is false)](https://dspace.mit.edu/entities/publication/86183351-7134-4504-997f-cd592cac75a9)
  - [Fine-grained Algorithms and Complexity — Vassilevska Williams](https://doi.org/10.4230/LIPIcs.ICDT.2018.1)
  - [The Edit Distance — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=edit+distance+algorithms+survey+fine+grained)

### P45.06 — Băm ngẫu nhiên và đối sánh mẫu xác suất (Randomized Fingerprinting and Pattern Matching)
- **Khung lý thuyết liên quan:** Polynomial Hashing; Fingerprinting; Universal Hashing; Monte Carlo Algorithms; Collision Probability; Rabin–Karp.
- **Nguồn:**
  - [Efficient Randomized Pattern-Matching Algorithms — Karp and Rabin](https://doi.org/10.1147/rd.312.0249)
  - [CP-Algorithms — String Hashing](https://cp-algorithms.com/string/string-hashing.html)
  - [Randomized Pattern Matching — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=randomized+pattern+matching+Karp+Rabin+fingerprints)

---

# P46 — Hình học tính toán nâng cao

### P46.01 — Tính toán hình học chính xác và số học robust (Exact Geometric Computation)
- **Khung lý thuyết liên quan:** Exact Predicates; Robust Predicates; Floating-Point Error Analysis; Adaptive Precision; Rational Arithmetic; Computational Geometry Kernels.
- **Nguồn:**
  - [Computational Geometry: Algorithms and Applications — de Berg et al.](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [CGAL — Manual and Robustness Documentation](https://doc.cgal.org/latest/Manual/devman_robustness.html)
  - [Exact Geometric Computation — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=exact+geometric+computation+robust+predicates+survey)

### P46.02 — Sắp xếp đường thẳng, arrangement và bài toán định vị điểm (Arrangements and Point Location)
- **Khung lý thuyết liên quan:** Line Arrangements; Topological Sweep; Planar Subdivision; Point Location; Kirkpatrick Hierarchy; Trapezoidal Maps.
- **Nguồn:**
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [Optimal Search in a Simplex — Kirkpatrick](https://doi.org/10.1137/0212016)
  - [Arrangements of Lines and Point Location — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=arrangements+of+lines+point+location+survey)

### P46.03 — Voronoi, Delaunay và cấu trúc lân cận hình học (Voronoi Diagrams and Delaunay Triangulations)
- **Khung lý thuyết liên quan:** Voronoi Diagram; Delaunay Triangulation; Empty-Circle Property; Lifted Paraboloid; Randomized Incremental Construction; Proximity Graphs.
- **Nguồn:**
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [CGAL — 2D and 3D Triangulations](https://doc.cgal.org/latest/Triangulation_2/index.html)
  - [Voronoi Diagrams and Delaunay Triangulations — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=Voronoi+Delaunay+triangulation+survey)

### P46.04 — Truy vấn phạm vi hình học và tìm kiếm không gian (Geometric Range Searching)
- **Khung lý thuyết liên quan:** Orthogonal Range Searching; Range Trees; kd-Trees; Partition Trees; Cuttings; Shallow-Cuttings; $\varepsilon$-Nets.
- **Nguồn:**
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [Data Structures for Range-Aggregate Extent Queries](https://doi.org/10.1016/j.comgeo.2009.08.001)
  - [Range Searching — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=geometric+range+searching+survey+partition+trees)

### P46.05 — Bao lồi động và hình học trực tuyến (Dynamic Convex Hulls)
- **Khung lý thuyết liên quan:** Convex Hull; Dynamic Geometric Data Structures; Overmars–van Leeuwen Structure; Divide and Conquer; Amortized Analysis; Point-Line Duality.
- **Nguồn:**
  - [Dynamic Algorithms in Computational Geometry — Chiang and Tamassia](https://doi.org/10.1109/5.163409)
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [Dynamic Convex Hull — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=dynamic+convex+hull+Overmars+van+Leeuwen)

### P46.06 — Cấu trúc dữ liệu động cho vật thể chuyển động (Kinetic Data Structures)
- **Khung lý thuyết liên quan:** Kinetic Data Structures; Certificates; Event Queues; Failure Events; Combinatorial Changes; Kinetic Graphs.
- **Nguồn:**
  - [Kinetic Data Structures — Basch, Guibas and Hershberger (cổng tra cứu tạm thời)](https://scholar.google.com/scholar?q=Basch+Guibas+Hershberger+Kinetic+Data+Structures)
  - [Computational Geometry: Algorithms and Applications](https://link.springer.com/book/10.1007/978-3-540-77974-2)
  - [Kinetic Data Structures — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=kinetic+data+structures+survey)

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
  - [Approximation Schemes — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=PTAS+FPTAS+approximation+schemes+survey)

### P47.05 — Thuật toán streaming và sketching (Data Stream Algorithms)
- **Khung lý thuyết liên quan:** Streaming Model; AMS Sketch; Count-Min Sketch; Frequency Moments; Heavy Hitters; Distinct Elements; Turnstile Streams.
- **Nguồn:**
  - [An Improved Data Stream Summary: The Count-Min Sketch and Its Applications](https://doi.org/10.1016/j.jalgor.2003.12.001)
  - [Probabilistic Counting Algorithms for Database Applications — Flajolet and Martin](https://doi.org/10.1016/0022-0000(85)90041-8)
  - [The Space Complexity of Approximating the Frequency Moments — Alon, Matias and Szegedy (Princeton record)](https://collaborate.princeton.edu/en/publications/the-space-complexity-of-approximating-the-frequency-moments-2/)
  - [Data Stream Algorithms — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=data+stream+algorithms+survey+sketching)

### P47.06 — Kiểm thử thuộc tính và thuật toán đồ thị dưới tuyến tính (Property Testing and Sublinear Graph Algorithms)
- **Khung lý thuyết liên quan:** Property Testing; Query Complexity; $\varepsilon$-Farness; Sublinear Algorithms; Random Sampling; Graph Property Testing.
- **Nguồn:**
  - [Combinatorial Property Testing — Oded Goldreich](https://eccc.weizmann.ac.il/report/1997/056/)
  - [Property Testing: A Learning Theory Perspective — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=property+testing+graphs+sublinear+algorithms+survey)
  - [Sublinear Algorithms — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=sublinear+algorithms+survey+graph+properties)

### P47.07 — Tối ưu hàm dưới mô-đun và tham lam liên tục (Submodular Optimization)
- **Khung lý thuyết liên quan:** Submodularity; Diminishing Returns; Greedy Approximation; Continuous Greedy; Multilinear Extension; Matroid Constraints.
- **Nguồn:**
  - [An Analysis of Approximations for Maximizing Submodular Set Functions — Nemhauser, Wolsey and Fisher](https://doi.org/10.1007/BF01588971)
  - [Submodular Function Maximization — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=submodular+function+maximization+survey)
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
  - [Competitive Analysis of Paging Algorithms — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=paging+algorithms+competitive+analysis+survey)

### P48.03 — Ghép cặp trực tuyến và phân bổ quảng cáo (Online Bipartite Matching)
- **Khung lý thuyết liên quan:** Online Bipartite Matching; Ranking Algorithm; Primal–Dual; Randomized Rounding; Ad Allocation; Competitive Analysis.
- **Nguồn:**
  - [An Optimal Algorithm for On-line Bipartite Matching — Karp, Vazirani and Vazirani](https://doi.org/10.1145/100216.100262)
  - [Online Matching and Ad Allocation — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=online+bipartite+matching+ad+allocation+survey)
  - [Online Computation and Competitive Analysis — Borodin and El-Yaniv](https://doi.org/10.1017/CBO9780511546892)

### P48.04 — Đóng gói trực tuyến và phân hoạch tài nguyên (Online Bin Packing)
- **Khung lý thuyết liên quan:** Online Bin Packing; Harmonic Algorithms; Competitive Ratio; Resource Augmentation; Randomized Packing; Advice Complexity.
- **Nguồn:**
  - [Online Computation and Competitive Analysis — Borodin and El-Yaniv](https://doi.org/10.1017/CBO9780511546892)
  - [Mathematical Discoveries from Program Search with Large Language Models — FunSearch (case study AI khám phá heuristic bin packing)](https://www.nature.com/articles/s41586-023-06924-6)
  - [Online Bin Packing — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=online+bin+packing+survey+competitive+ratio)

### P48.05 — Tối ưu hóa trực tuyến và học tăng cường bằng regret (Online Convex Optimization)
- **Khung lý thuyết liên quan:** Online Convex Optimization; Regret Minimization; Follow-the-Regularized-Leader; Online Gradient Descent; Mirror Descent; Adversarial Learning.
- **Nguồn:**
  - [Online Convex Programming and Generalized Infinitesimal Gradient Ascent — Zinkevich](https://doi.org/10.1007/978-3-540-45167-9_3)
  - [Prediction, Learning, and Games — Cesa-Bianchi and Lugosi](https://doi.org/10.1017/CBO9780511546921)
  - [Online Convex Optimization — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=online+convex+optimization+survey+regret)

### P48.06 — Lập lịch trực tuyến trên máy đơn và máy song song (Online Scheduling)
- **Khung lý thuyết liên quan:** Competitive Scheduling; Preemptive Scheduling; Non-Clairvoyant Scheduling; List Scheduling; Speed Augmentation; Workload Models.
- **Nguồn:**
  - [Scheduling Algorithms — Peter Brucker](https://link.springer.com/book/10.1007/978-3-540-69516-5)
  - [Online Computation and Competitive Analysis — Borodin and El-Yaniv](https://doi.org/10.1017/CBO9780511546892)
  - [Online Scheduling — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=online+scheduling+competitive+analysis+survey)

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
  - [External Memory Algorithms and Data Structures — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=external+memory+algorithms+survey)
  - [Cache-Oblivious Algorithms — Frigo et al.](https://doi.org/10.1109/SFFCS.1999.814600)

### P49.04 — Thuật toán song song cho đồ thị lớn (Parallel Graph Algorithms)
- **Khung lý thuyết liên quan:** Parallel BFS; Parallel Connectivity; Graph Partitioning; Work-Stealing; Bulk Synchronous Parallel; GPU Graph Processing.
- **Nguồn:**
  - [A Data-Driven Model for Comprehensive Modeling of Parallel Graph Algorithms — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=parallel+graph+algorithms+survey+GPU)
  - [A Comparison of Parallel Graph Algorithms — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=parallel+graph+algorithms+connectivity+BFS+paper)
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
  - [AlphaTensor — official code and discovered algorithms — discovery link, không phải trích dẫn cuối](https://github.com/google-deepmind/alphatensor)

### P50.02 — Hạng tensor và phép phân rã song tuyến tính (Tensor Rank and Bilinear Complexity)
- **Khung lý thuyết liên quan:** Tensor Rank; Tensor Decomposition; Bilinear Complexity; Algebraic Complexity Theory; Group-Theoretic Approach; Symmetry Reduction.
- **Nguồn:**
  - [Discovering Faster Matrix Multiplication Algorithms with Reinforcement Learning — Nature](https://www.nature.com/articles/s41586-022-05172-4)
  - [Fast Matrix Multiplication: Limitations of the Coppersmith–Winograd Method](https://doi.org/10.1145/2746539.2746554)
  - [Algebraic Complexity Theory — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=algebraic+complexity+theory+tensor+rank+survey)

### P50.03 — FFT, NTT và phép nhân đa thức nhanh (Fast Fourier and Number-Theoretic Transforms)
- **Khung lý thuyết liên quan:** Discrete Fourier Transform; Cooley–Tukey FFT; Number-Theoretic Transform; Chinese Remainder Theorem; Convolution Theorem; Polynomial Multiplication.
- **Nguồn:**
  - [An Algorithm for the Machine Calculation of Complex Fourier Series — Cooley and Tukey](https://doi.org/10.1090/S0025-5718-1965-0178586-1)
  - [The Fast Fourier Transform — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=Cooley+Tukey+FFT+survey+number+theoretic+transform)
  - [The Schönhage–Strassen Algorithm — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=Schonhage+Strassen+fast+multiplication+algorithm)
  - [CP-Algorithms — FFT — discovery link, không phải trích dẫn cuối](https://cp-algorithms.com/algebra/fft.html)

### P50.04 — Tính toán đa thức: nhân, chia, nội suy và đánh giá nhiều điểm (Fast Polynomial Algorithms)
- **Khung lý thuyết liên quan:** Product Tree; Remainder Tree; Multipoint Evaluation; Fast Interpolation; Polynomial Modular Arithmetic; Newton Iteration.
- **Nguồn:**
  - [Modern Computer Algebra — von zur Gathen and Gerhard — discovery link, không phải trích dẫn cuối](https://www.cambridge.org/core/books/modern-computer-algebra/)
  - [Fast Polynomial Arithmetic — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=fast+polynomial+arithmetic+multipoint+evaluation+survey)
  - [CP-Algorithms — Polynomial and FFT-related articles — discovery link, không phải trích dẫn cuối](https://cp-algorithms.com/algebra/fft.html)

### P50.05 — Đại số tuyến tính ngẫu nhiên và hệ tuyến tính thưa (Randomized and Sparse Linear Algebra)
- **Khung lý thuyết liên quan:** Wiedemann Algorithm; Black-Box Linear Algebra; Krylov Subspace; Sparse Matrix; Randomized Preconditioning; Minimal Polynomial.
- **Nguồn:**
  - [Solving Sparse Linear Equations over Finite Fields — Wiedemann](https://doi.org/10.1137/0907047)
  - [Randomized Algorithms for Matrix Computations — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=randomized+algorithms+matrix+computations+survey)
  - [Numerical Linear Algebra — Trefethen and Bau — discovery link, không phải trích dẫn cuối](https://www.cs.ox.ac.uk/people/nick.trefethen/text.html)

### P50.06 — Thuật toán đại số cho đồ thị và bài toán tổ hợp (Algebraic Graph Algorithms)
- **Khung lý thuyết liên quan:** Matrix-Tree Theorem; Tutte Matrix; Determinant; Exterior Algebra; Algebraic Fingerprinting; Isolation Lemma.
- **Nguồn:**
  - [Algebraic Methods in Combinatorics — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=algebraic+algorithms+graph+matching+Tutte+matrix+survey)
  - [Randomized Algorithms — Motwani and Raghavan](https://www.cambridge.org/core/books/randomized-algorithms/)
  - [Algebraic Complexity Theory — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=algebraic+complexity+combinatorial+algorithms)

---

# P51 — SAT/SMT, ràng buộc và thuật toán có chứng nhận

### P51.01 — DPLL, CDCL và bộ giải SAT hiện đại (Modern SAT Solvers)
- **Khung lý thuyết liên quan:** DPLL; Conflict-Driven Clause Learning; Boolean Constraint Propagation; VSIDS; Non-Chronological Backtracking; Restart Strategies.
- **Nguồn:**
  - [GRASP: A Search Algorithm for Propositional Satisfiability — Marques-Silva and Sakallah (cổng tra cứu tạm thời)](https://scholar.google.com/scholar?q=GRASP+A+Search+Algorithm+for+Propositional+Satisfiability)
  - [Chaff: Engineering an Efficient SAT Solver — Moskewicz et al.](https://doi.org/10.1145/378239.379017)
  - [MiniSat — source code and documentation — discovery link, không phải trích dẫn cuối](https://github.com/niklasso/minisat)

### P51.02 — Bộ giải SMT và lý thuyết mô-đun (Satisfiability Modulo Theories)
- **Khung lý thuyết liên quan:** SMT; DPLL(T); Theory Solvers; EUF; Linear Arithmetic; Bit-Vectors; Arrays; Quantifier Handling.
- **Nguồn:**
  - [Satisfiability Modulo Theories: An Appetizer — Barrett and Tinelli — discovery link, không phải trích dẫn cuối](https://www.cs.nyu.edu/~barrett/pubs/BT18.pdf)
  - [SMT-LIB — Standard and Benchmarks — discovery link, không phải trích dẫn cuối](https://smt-lib.org/)
  - [Z3 Theorem Prover — documentation and source — discovery link, không phải trích dẫn cuối](https://github.com/Z3Prover/z3)

### P51.03 — Lập trình ràng buộc và tối ưu hóa tổ hợp (Constraint Programming)
- **Khung lý thuyết liên quan:** Constraint Satisfaction Problems; Arc Consistency; Global Constraints; Domain Filtering; Branch and Bound; CP-SAT.
- **Nguồn:**
  - [Handbook of Constraint Programming — Elsevier — discovery link, không phải trích dẫn cuối](https://www.elsevier.com/books/handbook-of-constraint-programming/rossi/978-0-444-52726-4)
  - [MiniZinc — Documentation and Challenge — discovery link, không phải trích dẫn cuối](https://www.minizinc.org/)
  - [Google OR-Tools — CP-SAT — discovery link, không phải trích dẫn cuối](https://developers.google.com/optimization/cp/cp_solver)

### P51.04 — Chứng minh kết quả SAT và định dạng chứng chỉ (Proof-Producing SAT Solvers)
- **Khung lý thuyết liên quan:** Resolution Proofs; DRAT; LRAT; Extended Resolution; Proof Checking; Certified Unsatisfiability.
- **Nguồn:**
  - [DRAT-trim — proof checking tools — discovery link, không phải trích dẫn cuối](https://github.com/marijnheule/drat-trim)
  - [The DRAT Format and Proof Checking — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=DRAT+proof+format+SAT+solvers)
  - [SAT Competition — benchmarks and solver evaluation — discovery link, không phải trích dẫn cuối](https://www.satcompetition.org/)

### P51.05 — Danh mục bộ giải và lựa chọn thuật toán tự động (Solver Portfolios and Algorithm Selection)
- **Khung lý thuyết liên quan:** Algorithm Portfolios; Per-Instance Algorithm Selection; Empirical Hardness Models; Meta-Learning; Algorithm Configuration; Racing Procedures.
- **Nguồn:**
  - [SATzilla: Portfolio-Based Algorithm Selection for SAT — discovery link, không phải trích dẫn cuối](https://ocs.aaai.org/Library/JAIR/Vol32/jair32-014.php)
  - [ParamILS: An Automatic Algorithm Configuration Framework](https://arxiv.org/abs/1401.3492)
  - [Simple Algorithm Portfolio for SAT](https://arxiv.org/abs/1107.0268)
  - [Automatic Construction of Parallel Portfolios via Algorithm Configuration](https://doi.org/10.1016/j.artint.2016.05.004)

### P51.06 — Xác minh hình thức thuật toán và chứng minh máy kiểm tra được (Formal Verification of Algorithms)
- **Khung lý thuyết liên quan:** Hoare Logic; Separation Logic; Refinement; Invariants; Proof Assistants; Isabelle/HOL; Lean; Coq; Dafny.
- **Nguồn:**
  - [Isabelle Archive of Formal Proofs — discovery link, không phải trích dẫn cuối](https://www.isa-afp.org/)
  - [Software Foundations — Coq — discovery link, không phải trích dẫn cuối](https://softwarefoundations.cis.upenn.edu/)
  - [Lean Theorem Prover — documentation — discovery link, không phải trích dẫn cuối](https://lean-lang.org/documentation/)
  - [Dafny — language and verifier — discovery link, không phải trích dẫn cuối](https://dafny.org/)

---

# P52 — AI hỗ trợ khám phá thuật toán

### P52.01 — Tìm kiếm chương trình và khám phá cấu trúc toán học bằng LLM (LLM-Guided Program Search)
- **Khung lý thuyết liên quan:** Program Search; Evolutionary Search; Large Language Models; Systematic Evaluation; Search in Program Space; Human-in-the-Loop Discovery.
- **Nguồn:**
  - [Mathematical Discoveries from Program Search with Large Language Models — FunSearch](https://www.nature.com/articles/s41586-023-06924-6)
  - [AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery — Novikov et al. / Google DeepMind (2025)](https://arxiv.org/abs/2506.13131)
  - [FunSearch — PubMed record — discovery link, không phải trích dẫn cuối](https://pubmed.ncbi.nlm.nih.gov/38096900/)
  - [Generative Modeling for Mathematical Discovery — IAIFI](https://research.iaifi.org/posts/generative-modeling-for-mathematical-discovery/)

### P52.02 — Khám phá thuật toán bằng học tăng cường và tensor game (Reinforcement Learning for Algorithm Discovery)
- **Khung lý thuyết liên quan:** Deep Reinforcement Learning; AlphaZero; Monte Carlo Tree Search; Tensor Rank; Symmetry Reduction; Self-Play; Program Evaluation.
- **Nguồn:**
  - [Discovering Faster Matrix Multiplication Algorithms with Reinforcement Learning — AlphaTensor, Nature](https://www.nature.com/articles/s41586-022-05172-4)
  - [Discovering Novel Algorithms with AlphaTensor — DeepMind — discovery link, không phải trích dẫn cuối](https://deepmind.google/blog/discovering-novel-algorithms-with-alphatensor/)
  - [AlphaTensor — Official Repository — discovery link, không phải trích dẫn cuối](https://github.com/google-deepmind/alphatensor)

### P52.03 — Khám phá thuật toán cấp thấp và tối ưu hóa lệnh máy (Machine-Code-Level Algorithm Discovery)
- **Khung lý thuyết liên quan:** Reinforcement Learning; Instruction-Level Search; Compiler Optimization; Sorting Networks; Formal Equivalence; Microbenchmarking.
- **Nguồn:**
  - [Faster Sorting Algorithms Discovered Using Deep Reinforcement Learning — AlphaDev, Nature — discovery link, không phải trích dẫn cuối](https://www.nature.com/articles/s41586-023-06004-9)
  - [AlphaDev Discovers Faster Sorting Algorithms — DeepMind — discovery link, không phải trích dẫn cuối](https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms/)
  - [LLVM libc++ — Standard Library Source — discovery link, không phải trích dẫn cuối](https://github.com/llvm/llvm-project/tree/main/libcxx)

### P52.04 — Tổng hợp chương trình, tìm kiếm tiến hóa và tổng hợp có ví dụ (Program Synthesis and Evolutionary Search)
- **Khung lý thuyết liên quan:** Inductive Program Synthesis; Enumerative Search; Genetic Programming; Combinatorial Search; Neural Program Synthesis; DreamCoder; Library Learning.
- **Nguồn:**
  - [DreamCoder: Growing Generalizable, Interpretable Knowledge with Wake–Sleep Bayesian Program Learning](https://arxiv.org/abs/2006.08381)
  - [Genetic Programming — John R. Koza — discovery link, không phải trích dẫn cuối](https://mitpress.mit.edu/9780262111706/genetic-programming/)
  - [Program Synthesis — cổng tra cứu tạm thời](https://scholar.google.com/scholar?q=program+synthesis+survey+inductive+program+synthesis)

### P52.05 — Tự động cấu hình, chọn thuật toán và tối ưu siêu tham số (Automated Algorithm Configuration)
- **Khung lý thuyết liên quan:** Algorithm Configuration; Bayesian Optimization; Sequential Model-Based Optimization; Racing; Algorithm Portfolios; Per-Instance Selection.
- **Nguồn:**
  - [ParamILS: An Automatic Algorithm Configuration Framework](https://arxiv.org/abs/1401.3492)
  - [SATzilla: Portfolio-Based Algorithm Selection for SAT — discovery link, không phải trích dẫn cuối](https://ocs.aaai.org/Library/JAIR/Vol32/jair32-014.php)
  - [SMAC — Sequential Model-Based Algorithm Configuration — discovery link, không phải trích dẫn cuối](https://www.cs.ubc.ca/labs/algorithms/Projects/SMAC/)

### P52.06 — Kiểm chứng thuật toán do AI đề xuất và vòng lặp khám phá có chứng nhận (Verified AI-Generated Algorithms)
- **Khung lý thuyết liên quan:** Formal Methods; Proof-Carrying Code; Theorem Proving; Property-Based Testing; Differential Testing; Translation Validation; Counterexample-Guided Inductive Synthesis.
- **Nguồn:**
  - [Isabelle Archive of Formal Proofs — discovery link, không phải trích dẫn cuối](https://www.isa-afp.org/)
  - [Lean Theorem Prover — Documentation — discovery link, không phải trích dẫn cuối](https://lean-lang.org/documentation/)
  - [Software Foundations — Coq — discovery link, không phải trích dẫn cuối](https://softwarefoundations.cis.upenn.edu/)
  - [Hypothesis — Property-Based Testing — discovery link, không phải trích dẫn cuối](https://hypothesis.readthedocs.io/)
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
  - [Lean Theorem Prover — Documentation — discovery link, không phải trích dẫn cuối](https://lean-lang.org/documentation/)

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

### 10.2. Metadata YAML chuẩn hóa cho mỗi bài `P39+`

Mục này không định nghĩa schema riêng. **Schema chuẩn duy nhất là Mục 19 (v3.1)**; mọi metadata mới phải validate theo schema đó. Các bản cũ theo Mục 10.2 trước v3.1 phải được chuyển đổi theo quy tắc migration tại Mục 19.1.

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

### 12.5. Chuẩn hóa khái niệm tính mới

`contribution_class` mô tả loại đóng góp; `novelty_status` mô tả trạng thái xác minh. Hai trường này không được nhập làm một.

| Trường | Giá trị đề xuất | Ý nghĩa |
|---|---|---|
| `contribution_class` | `theoretical_result` | Định lý/cận/độ phức tạp mới hoặc cải thiện có chứng minh |
|  | `algorithmic_method` | Phương pháp hoặc cấu trúc thuật toán mới |
|  | `empirical_improvement` | Cải tiến đo được trong điều kiện xác định |
|  | `engineering_contribution` | Kỹ thuật triển khai/hệ thống có giá trị |
|  | `synthesis` | Tổng hợp, phân loại hoặc hệ thống hóa tri thức |
|  | `replication` | Tái lập hoặc kiểm tra độc lập kết quả đã công bố |
|  | `negative_result` | Chứng minh bất khả thi, phản ví dụ hoặc kết quả phủ định có giá trị |
| `novelty_status` | `unassessed` | Chưa rà soát đủ |
|  | `candidate` | Có giả thuyết mới, chưa được xác nhận |
|  | `partially_supported` | Một phần claim được hỗ trợ, phần còn lại chưa rõ |
|  | `not_novel` | Đã tìm thấy kết quả tương đương hoặc đóng góp không mới |
|  | `independently_assessed` | Đã có đánh giá độc lập với phạm vi tìm kiếm được ghi nhận |
|  | `contested` | Có tranh chấp hoặc bằng chứng trái chiều |

Không có trạng thái nào cho phép tuyên bố “chắc chắn chưa từng tồn tại”. Cách viết học thuật thích hợp là: “Trong phạm vi cơ sở dữ liệu, từ khóa, thời gian và tiêu chí tìm kiếm được mô tả, chúng tôi chưa xác định được công trình trước đó có cùng ...”. Phải nêu giới hạn của kết luận này.

Năm cấp độ đóng góp ở Mục 3.3 được giữ như phân loại tổng quan, nhưng không dùng làm thang đo tuyệt đối. Một bài survey hoặc replication có thể có giá trị khoa học cao mà không phải thuật toán mới; một ý tưởng có vẻ mới không mặc nhiên là đóng góp có giá trị.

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

### 17.1. Cổng kiểm định theo bằng chứng

| Gate | Câu hỏi phải trả lời | Điều kiện qua cổng | Khi không đạt |
|---|---|---|---|
| G0 — Problem | Bài toán có được định nghĩa chính xác và có ý nghĩa? | Model, scope, objective, constraints và study type rõ | Thu hẹp hoặc viết lại problem statement |
| G1 — Prior Work | Đã hiểu các công trình gần nhất chưa? | Literature protocol, matrix và closest prior work đủ cho claim | Tiếp tục tìm kiếm; không tuyên bố novelty |
| G2 — Contribution | Đóng góp dự kiến là gì và có thể bác bỏ không? | Claim hẹp, có falsification conditions và baseline | Hạ cấp contribution hoặc đổi hướng |
| G3 — Correctness | Phương pháp có đúng trong giả thiết không? | Proof/checker/test phù hợp; không còn phản ví dụ chưa xử lý | Block; sửa thuật toán hoặc proof |
| G4 — Evidence | Bằng chứng có hỗ trợ claim không? | Thí nghiệm/protocol/baseline hoặc proof tương ứng | Thu hẹp claim hoặc bổ sung evidence |
| G5 — Reproducibility | Người khác có thể kiểm tra artifact không? | Hướng dẫn, dữ liệu, môi trường và kết quả đủ theo loại bài | Ghi rõ hạn chế; chưa gắn nhãn artifact validated |
| G6 — Independent Review | Reviewer có thể kiểm tra độc lập? | Báo cáo phản biện, response matrix và không còn lỗi nghiêm trọng | Major revision/reject |
| G7 — Release | Phiên bản công bố có provenance và trạng thái trung thực? | Commit/tag, license, citation, disclosure, final checklist | Chưa phát hành bản chính thức |

Không nhất thiết các Gate chạy đúng một chiều. Phát hiện literature mới ở G6 có thể buộc quay lại G1/G2; phát hiện lỗi code có thể buộc quay lại G3/G4.

Mọi Gate dùng trạng thái `pending | pass | fail | blocked | not_applicable`. `not_applicable` phải kèm lý do; `fail` hoặc `blocked` ngăn phát hành nhưng không tự động đặt `review_verdict: rejected`. RACI thống nhất nằm tại Mục 5.2; không còn hệ Gate 0–5 song song.

### 17.2. Trạng thái bài viết — tách maturity khỏi review verdict

Không dùng một trường `review_status` để biểu diễn cả tiến độ, chất lượng và quyết định. Đề xuất ba trường độc lập:

- `development_stage`: `idea | draft | prototype | complete_draft | archived`
- `validation_stage`: `not_assessed | partially_checked | technically_checked | independently_reproduced`
- `review_verdict`: `not_reviewed | major_revision | minor_revision | accepted_for_internal_release | rejected`

`research_ready` và `publication_candidate` là nhãn nội bộ mô tả mức chuẩn bị, không phải kết luận rằng một tạp chí/hội nghị sẽ chấp nhận.

### 17.3. Độc lập của reviewer

Claude Sonnet 5.6 và Grok là reviewer hỗ trợ phản biện nội bộ. Chúng không tạo ra peer review độc lập theo nghĩa học thuật. Để nâng mức tin cậy:
- Reviewer không được chỉ đọc bản tự đánh giá của Devin; phải đọc artifact và claim gốc.
- Cần ít nhất một reviewer con người có chuyên môn phù hợp cho kết quả có tuyên bố đóng góp khoa học đáng kể.
- Với claim lý thuyết quan trọng, yêu cầu người phản biện kiểm tra lại proof từ định nghĩa, không chỉ xác nhận phần giải thích.
- Với claim thực nghiệm quan trọng, reviewer phải chạy lại một tập con thí nghiệm hoặc kiểm tra artifact độc lập khi khả thi.
- Lưu ý kiến bất đồng và cách giải quyết; không xóa ý kiến thiểu số.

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

### 18.3. Ngưỡng trưởng thành được diễn giải lại

Các dải điểm tại Mục 6.4 chỉ là chỉ báo nội bộ. Trạng thái cuối cùng phải phụ thuộc vào Gate áp dụng:

- `Draft`: cấu trúc hoặc bằng chứng còn thiếu.
- `Internal Review`: đã có bản thảo và reviewer nội bộ có thể đánh giá.
- `Technically Checked`: các claim kỹ thuật cốt lõi đã qua kiểm tra phù hợp; chưa hàm ý novelty được xác nhận.
- `Research Ready`: đủ chặt để gửi một chuyên gia bên ngoài phản biện; chưa đồng nghĩa được chấp nhận.
- `Submission Candidate`: đã đáp ứng checklist của một venue cụ thể và sẵn sàng nộp.
- `Published/Accepted`: chỉ dùng khi có quyết định chính thức của venue.

Không gắn nhãn `Q1` cho bài viết. Q1 là phân vị xếp hạng của tạp chí trong một hệ thống phân loại, lĩnh vực và năm cụ thể; không phải cấp độ chất lượng nội tại của một bài báo. Khi cần ghi quartile, phải nêu hệ thống (JCR hoặc SJR/Scimago), category, năm và nguồn tra cứu.

---

## 19. Metadata Schema học thuật v3.1 (chuẩn duy nhất)

Đây là định nghĩa metadata chuẩn cho mọi bài P39+. Mục 10.2 chỉ dẫn chiếu về đây. Schema YAML mẫu dưới đây cần được kiểm tra bằng JSON Schema/validator; comment không thay thế validation.

```yaml
schema_version: "3.1"
article_id: "P41.03"
chapter_id: "P41"
title:
  vi: "Đường đi ngắn nhất động và truy vấn khoảng cách"
  en: "Dynamic Shortest Paths and Distance Queries"
track: "research" # icpc | research | both
study_type:
  primary: "theory" # theory | algorithm_design | empirical | systems | learning_based | survey_synthesis | application
  secondary: []
content_origin: "candidate" # established | synthesis | candidate
contribution_class: "theoretical_result"
# theoretical_result | algorithmic_method | empirical_improvement | engineering_contribution | synthesis | replication | negative_result
contribution_maturity: "idea" # idea | supported | technically_checked | independently_assessed
novelty_status: "unassessed"
# unassessed | candidate | partially_supported | not_novel | independently_assessed | contested

lifecycle:
  development_stage: "draft" # idea | draft | prototype | complete_draft | archived
  validation_stage: "not_assessed" # not_assessed | partially_checked | technically_checked | independently_reproduced
  review_verdict: "not_reviewed"
  # not_reviewed | major_revision | minor_revision | accepted_for_internal_release | rejected

rubric:
  score_0_100: null
  profile: "track_b" # track_a | track_b
  hard_gate_status: "pending" # pending | pass | fail | blocked
  gates: [] # per-gate records; not_applicable requires a reason

theory_tags: []
open_problems: []
problem:
  model: "Word-RAM"
  input_domain: "..."
  objective: "..."
  assumptions: []
  adversary_model: "not_applicable"

claims:
  - claim_id: "C1"
    type: "theoretical" # definitional | theoretical | empirical | interpretive
    statement: "..."
    evidence_paths: []
    status: "unverified" # unverified | supported | disputed | withdrawn

literature:
  method: "targeted_review" # targeted_review | scoping_review | systematic_review | meta_analysis
  protocol_path: "literature/literature_protocol.md"
  matrix_path: "literature/literature_matrix.csv"
  last_search_date: "YYYY-MM-DD"
  sources: [] # citation_key, version_status, canonical_url, verified_by, verified_at

proof:
  applicability: "applicable" # applicable | not_applicable
  not_applicable_reason: null
  status: "not_started" # not_started | draft | checked | formalized
  artifact_paths: []
  checked_by: []

experiments:
  applicable: false
  not_applicable_reason: "Bài lý thuyết thuần túy; không có claim thực nghiệm."
  protocol_path: null
  dataset_manifest: null
  baseline_commit_ids: []
  raw_results_path: null
  analysis_script: null

reproducibility:
  level: "not_applicable" # not_applicable | partial | runnable | independently_reproduced
  environment: null
  seed_policy: null
  artifact_doi: null

ai_use:
  roles_used: []
  log_path: "ai_use_log.md"
human_approver: null
last_verified: "YYYY-MM-DD"
```

### 19.1. Quy tắc enum, nullability và migration

- `contribution_class` mô tả **loại** đóng góp; `contribution_maturity` mô tả mức bằng chứng; `novelty_status` mô tả trạng thái rà soát tính mới. Không dùng các trường này thay thế nhau.
- `review_status` bị loại bỏ; thay bằng `lifecycle.development_stage`, `lifecycle.validation_stage` và `lifecycle.review_verdict`. `research_ready`/`submission_candidate` không phải verdict.
- `track` chỉ nhận `icpc`, `research`, `both`; `study_type.primary` bắt buộc và `secondary` tối đa hai giá trị hợp lệ.
- `null` nghĩa là chưa có giá trị; `false` là giá trị boolean âm; `not_applicable` chỉ dùng khi trường cho phép và phải có `not_applicable_reason`; `pending` là trạng thái đang chờ. Không hoán đổi các khái niệm.
- Mọi `claim_id` là duy nhất trong bài; mọi claim chính phải liên kết tới evidence/proof/experiment hoặc ghi rõ `unverified`, `disputed`, `withdrawn`. `verified` chỉ được dùng khi có provenance người xác minh và ngày.
- Migration từ metadata cũ: `track: Both` → `both`; `rubric_score` → `rubric.score_0_100`; `hard_gate_status` → `rubric.hard_gate_status`; `reproducibility_level` → `reproducibility.level`; `ai_roles_used` → `ai_use.roles_used`. `contribution_class` cũ phải được ánh xạ thủ công: các cấp độ cũ không đồng nhất với loại đóng góp, nên không tự động suy ra `novelty_status` hay `contribution_maturity`. `review_status` cũ được chuyển theo ý nghĩa và bằng chứng sang ba trường `lifecycle`; trường hợp mơ hồ phải gắn `needs_migration_review`, không đoán.
- Các trường `foundational_sources`, `follow_up_sources`, `survey_sources`, `implementation_sources` của Mục 10.2 được thay bằng danh sách `literature.sources` có `source_type`; không lưu song song hai biểu diễn.
- Bản schema thực thi phải có JSON Schema và CI validator; Mục 19.1 định nghĩa semantics nhưng không tự nhận là validator chạy được.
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

Nếu chưa qua checklist này, implementation owner chỉ được làm prototype thăm dò hoặc công cụ hỗ trợ; không được viết kết luận như thể đóng góp đã được xác nhận. Tên model/agent là cấu hình triển khai có thể thay đổi; vai trò, trách nhiệm và artifact bàn giao mới là chuẩn bắt buộc.

---

## 22. Tuyên bố về phạm vi và giới hạn của P39+

P39+ là chương trình biên soạn và nghiên cứu độc lập, không phải một hội nghị, tạp chí, phòng thí nghiệm được công nhận hoặc cơ chế peer review chính thức. Việc tuân thủ tài liệu này có thể cải thiện tính chặt chẽ, minh bạch và khả năng kiểm tra, nhưng không bảo đảm:
- Thuật toán là mới trên toàn bộ literature.
- Chứng minh không có lỗi mà reviewer chưa phát hiện.
- Kết quả thực nghiệm tổng quát ngoài benchmark.
- Bài báo được chấp nhận ở một venue cụ thể.
- Bài viết ngang hoặc cao hơn mọi bài trong cp-algorithms hoặc mọi công trình học thuật.

Mục tiêu so sánh hợp lý là: mỗi bài P39+ phải đạt hoặc vượt chuẩn tham chiếu đã xác định cho **đúng loại bài** về tính chính xác, độ sâu, khả năng giải thích, nguồn gốc tri thức, khả năng kiểm chứng và chất lượng trình bày. Với nghiên cứu nguyên bản, chuẩn cao hơn còn đòi hỏi đóng góp có ý nghĩa so với công trình gần nhất và đánh giá độc lập.

*Từ phiên bản v3.0, các quy tắc tại Phần 12–22 là lớp hiệu chỉnh học thuật được kế thừa từ giai đoạn v2.0; trong v3.1, các quy tắc schema tại Mục 19 và Gate tại Mục 17 là chuẩn vận hành duy nhất. Khi chuẩn bị bài để nộp, đối chiếu thêm author guidelines, scope, ethics policy, artifact policy và template mới nhất của venue được chọn.*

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
