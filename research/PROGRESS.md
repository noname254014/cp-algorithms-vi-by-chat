# Tiến độ nghiên cứu P39–P52

**5/87 bài có bản nháp = 5,7%.** P39 5/6 · P40 0/6 · P41 0/6 · P42 0/6 · P43 0/6 · P44 0/6 · P45 0/6 · P46 0/6 · P47 0/7 · P48 0/6 · P49 0/6 · P50 0/6 · P51 0/6 · P52 0/8

Mọi bản nháp do AI soạn, chưa được phản biện độc lập; mọi Gate còn `pending`.

## Làm tiếp khi người dùng nói "tiếp"

1. Lấy bài đầu tiên còn "chưa làm" trong bảng dưới. Đọc mục của nó trong đặc tả `P39_Phong_nghien_cuu_thuat_toan_moi_v3_2.md`.
2. Viết kiểm thử trước, thấy nó thất bại, rồi cài mã. Số đo phải từ lần chạy thật, lưu số liệu thô.
3. Viết `article.md` theo `AGENTS.md`. Chỉ trích dẫn nguồn đã đối chiếu, ghi đúng mức xác minh.
4. Tạo tệp dữ liệu `research/tools/aNN.py` (xem `a05.py`), rồi chạy `gen.py` và `docs.py`.
5. Chạy `scripts/validate_research_metadata.py`, commit, chạy `gen.py` và `brief.py` với commit đó, commit lần nữa.
6. Chạy lại `progress.py`, push lên nhánh `research/p39`. Không merge vào `main` khi người dùng chưa đồng ý.
7. Báo cho người dùng tỉ lệ % ở dòng đầu tệp này.

## Danh mục

| Bài | Tên | Trạng thái |
|---|---|---|
| P39.01 | Mô hình tính toán và cách đo chi phí thuật toán | [bản nháp](P39.01-models-of-computation/article.md) |
| P39.02 | Phân tích tiệm cận, cận dưới và chứng minh độ phức tạp | [bản nháp](P39.02-asymptotics-lower-bounds/article.md) |
| P39.03 | Phân tích khấu hao và cấu trúc dữ liệu tự điều chỉnh | [bản nháp](P39.03-amortized-analysis/article.md) |
| P39.04 | Ngẫu nhiên hóa, kỳ vọng và đối kháng | [bản nháp](P39.04-randomness-adversaries/article.md) |
| P39.05 | Thực nghiệm thuật toán và khả năng tái lập | [bản nháp](P39.05-experimental-algorithmics/article.md) |
| P39.06 | Từ thuật toán lý thuyết đến thuật toán thực dụng | chưa làm |
| P40.01 | Độ phức tạp tinh: SETH, 3SUM và giả thuyết APSP | chưa làm |
| P40.02 | Các phép quy giảm tinh và chứng minh cận dưới có điều kiện | chưa làm |
| P40.03 | Thuật toán tham số hóa và tính khả thi FPT | chưa làm |
| P40.04 | Kernel hóa, kernel hóa đa thức và cận dưới kernel | chưa làm |
| P40.05 | Treewidth, pathwidth và thuật toán trên phân rã đồ thị | chưa làm |
| P40.06 | Thuật toán chính xác cho bài toán NP-khó | chưa làm |
| P41.01 | Liên thông động và cầu động | chưa làm |
| P41.02 | Cây khung nhỏ nhất động | chưa làm |
| P41.03 | Đường đi ngắn nhất động và truy vấn khoảng cách | chưa làm |
| P41.04 | Bao đóng bắc cầu và khả đạt động | chưa làm |
| P41.05 | Ghép cặp động và ghép cặp xấp xỉ | chưa làm |
| P41.06 | Đồ thị phẳng động và cấu trúc địa phương | chưa làm |
| P42.01 | Luồng cực đại, lát cắt cực tiểu và thuật toán tiền dòng | chưa làm |
| P42.02 | Ghép cặp cực đại và các biến thể | chưa làm |
| P42.03 | Luồng chi phí nhỏ nhất và tối ưu hóa mạng | chưa làm |
| P42.04 | Bộ co giãn đồ thị và bộ tiên tri khoảng cách | chưa làm |
| P42.05 | Bài toán lát cắt, phân hoạch và liên thông bền vững | chưa làm |
| P42.06 | Đường đi nhiều tiêu chí và tối ưu hóa đa mục tiêu trên đồ thị | chưa làm |
| P43.01 | Cấu trúc dữ liệu bền vững và cấu trúc dữ liệu phiên bản | chưa làm |
| P43.02 | Cấu trúc dữ liệu ngắn gọn và phép rank/select | chưa làm |
| P43.03 | Wavelet tree, wavelet matrix và truy vấn đoạn | chưa làm |
| P43.04 | Truy vấn hình học và truy vấn phạm vi động | chưa làm |
| P43.05 | Cây tìm kiếm số nguyên và cấu trúc predecessor | chưa làm |
| P43.06 | Chỉ mục học được và cấu trúc dữ liệu dựa trên mô hình | chưa làm |
| P44.01 | Ma trận Monge và tính đơn điệu của nghiệm tối ưu | chưa làm |
| P44.02 | Tối ưu quy hoạch động bằng chia để trị | chưa làm |
| P44.03 | Tối ưu Knuth và bài toán quy hoạch động khoảng | chưa làm |
| P44.04 | Bao lồi động, Li Chao tree và tối ưu chuyển trạng thái tuyến tính | chưa làm |
| P44.05 | Đại số min-plus, tropical và quy hoạch động bằng phép nhân ma trận | chưa làm |
| P44.06 | Tối ưu tham số và tìm kiếm đáp án trong quy hoạch động | chưa làm |
| P45.01 | Suffix array, LCP và cấu trúc truy vấn chuỗi | chưa làm |
| P45.02 | Suffix tree trực tuyến và chỉ mục đa văn bản | chưa làm |
| P45.03 | FM-index, BWT và tìm kiếm toàn văn nén | chưa làm |
| P45.04 | Nén văn phạm và chỉ mục cho chuỗi lặp | chưa làm |
| P45.05 | Edit distance, LCS và giới hạn độ phức tạp | chưa làm |
| P45.06 | Băm ngẫu nhiên và đối sánh mẫu xác suất | chưa làm |
| P46.01 | Tính toán hình học chính xác và số học robust | chưa làm |
| P46.02 | Sắp xếp đường thẳng, arrangement và bài toán định vị điểm | chưa làm |
| P46.03 | Voronoi, Delaunay và cấu trúc lân cận hình học | chưa làm |
| P46.04 | Truy vấn phạm vi hình học và tìm kiếm không gian | chưa làm |
| P46.05 | Bao lồi động và hình học trực tuyến | chưa làm |
| P46.06 | Cấu trúc dữ liệu động cho vật thể chuyển động | chưa làm |
| P47.01 | Thuật toán ngẫu nhiên cho lát cắt cực tiểu | chưa làm |
| P47.02 | Khử ngẫu nhiên và phương pháp kỳ vọng có điều kiện | chưa làm |
| P47.03 | Xấp xỉ set cover và tối ưu hóa bằng LP | chưa làm |
| P47.04 | PTAS, FPTAS và thuật toán xấp xỉ cho tối ưu tổ hợp | chưa làm |
| P47.05 | Thuật toán streaming và sketching | chưa làm |
| P47.06 | Kiểm thử thuộc tính và thuật toán đồ thị dưới tuyến tính | chưa làm |
| P47.07 | Tối ưu hàm dưới mô-đun và tham lam liên tục | chưa làm |
| P48.01 | Phân tích cạnh tranh và bài toán thuê hay mua | chưa làm |
| P48.02 | Phân trang, bộ nhớ đệm và chính sách thay thế trực tuyến | chưa làm |
| P48.03 | Ghép cặp trực tuyến và phân bổ quảng cáo | chưa làm |
| P48.04 | Đóng gói trực tuyến và phân hoạch tài nguyên | chưa làm |
| P48.05 | Tối ưu hóa trực tuyến và học tăng cường bằng regret | chưa làm |
| P48.06 | Lập lịch trực tuyến trên máy đơn và máy song song | chưa làm |
| P49.01 | Mô hình PRAM, work-depth và định luật Brent | chưa làm |
| P49.02 | Thuật toán cache-oblivious và tối ưu phân cấp bộ nhớ | chưa làm |
| P49.03 | Thuật toán bộ nhớ ngoài và mô hình I/O | chưa làm |
| P49.04 | Thuật toán song song cho đồ thị lớn | chưa làm |
| P49.05 | Scan, prefix sum, sorting và các primitive song song | chưa làm |
| P49.06 | Thuật toán GPU và tối ưu theo kiến trúc phần cứng | chưa làm |
| P50.01 | Nhân ma trận nhanh và thuật toán Strassen | chưa làm |
| P50.02 | Hạng tensor và phép phân rã song tuyến tính | chưa làm |
| P50.03 | FFT, NTT và phép nhân đa thức nhanh | chưa làm |
| P50.04 | Tính toán đa thức: nhân, chia, nội suy và đánh giá nhiều điểm | chưa làm |
| P50.05 | Đại số tuyến tính ngẫu nhiên và hệ tuyến tính thưa | chưa làm |
| P50.06 | Thuật toán đại số cho đồ thị và bài toán tổ hợp | chưa làm |
| P51.01 | DPLL, CDCL và bộ giải SAT hiện đại | chưa làm |
| P51.02 | Bộ giải SMT và lý thuyết mô-đun | chưa làm |
| P51.03 | Lập trình ràng buộc và tối ưu hóa tổ hợp | chưa làm |
| P51.04 | Chứng minh kết quả SAT và định dạng chứng chỉ | chưa làm |
| P51.05 | Danh mục bộ giải và lựa chọn thuật toán tự động | chưa làm |
| P51.06 | Xác minh hình thức thuật toán và chứng minh máy kiểm tra được | chưa làm |
| P52.01 | Tìm kiếm chương trình và khám phá cấu trúc toán học bằng LLM | chưa làm |
| P52.02 | Khám phá thuật toán bằng học tăng cường và tensor game | chưa làm |
| P52.03 | Khám phá thuật toán cấp thấp và tối ưu hóa lệnh máy | chưa làm |
| P52.04 | Tổng hợp chương trình, tìm kiếm tiến hóa và tổng hợp có ví dụ | chưa làm |
| P52.05 | Tự động cấu hình, chọn thuật toán và tối ưu siêu tham số | chưa làm |
| P52.06 | Kiểm chứng thuật toán do AI đề xuất và vòng lặp khám phá có chứng nhận | chưa làm |
| P52.07 | Suy luận thuật toán bằng mạng nơ-ron và phương pháp lai ký hiệu–nơ-ron | chưa làm |
| P52.08 | Chứng minh định lý có AI hỗ trợ và tìm kiếm tính toán tại thời điểm suy luận | chưa làm |
