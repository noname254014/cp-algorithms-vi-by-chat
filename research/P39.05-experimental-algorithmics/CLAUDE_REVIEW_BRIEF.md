# Core Review Brief — P39.05

## 1. Định danh

- Bài: Thực nghiệm thuật toán và khả năng tái lập
- Đường dẫn: `research/P39.05-experimental-algorithmics/article.md`
- Branch: `research/p39` · Commit bài viết: `85340cc`
- article_version: 0.1 · brief_version: 1 · generated_at: 2026-12-31
- Trạng thái: bản nháp, chưa phản biện; loại `survey_synthesis`, không tuyên bố tính mới.

## 2. Vấn đề và mô hình

Trả lời 'phiên bản này có chậm hơn phiên bản kia không' từ số đo thời gian nhiễu, và nói rõ người khác lặp lại được gì. Đối tượng là merge sort lai với hai thành phần tắt được.

## 3. Câu hỏi và claim

- RQ1: Một chênh lệch đo được đến từ thay đổi trong mã hay từ nhiễu?
- RQ2: Mỗi thành phần của chương trình đóng góp bao nhiêu vào tốc độ?
- RQ3: Người khác lặp lại được gì từ thí nghiệm?

| Claim | Phát biểu | Trạng thái |
|---|---|---|
| C1 | Nếu trong mỗi khối Pr[r>1] = Pr[r<1] và các khối độc lập thì, với N khối không hòa đã biết, u ~ Bin(N,1/2); p hai phía thỏa Pr[p <= t] <= t. | supported |
| C2 | Thủ tục Holm giữ xác suất bác bỏ nhầm ít nhất một giả thuyết đúng không quá alpha, không cần độc lập. | supported |
| C3 | Đối chứng A/A, phiên 1: p thô của cả sáu đối chiếu lớn hơn 0,05, nhưng độ lệch theo khối có trung vị 1,1-6,8% và lớn nhất 30,6%. | supported |
| C4 | Bỏ sắp chèn làm chậm trên cả ba loại đầu vào ở cả bốn lượt: tỉ số 1,116-1,123 (ngẫu nhiên), 1,233-1,260 (gần sắp), 2,70-3,27 (đã sắp). | supported |
| C5 | Bỏ kiểm tra trước khi trộn: tỉ số 4,74-5,11 trên mảng đã sắp; không kết luận được trên mảng ngẫu nhiên; 3 trong 4 lượt thấy chậm hơn trên mảng gần sắp. | supported |
| C6 | std::stable_sort của libstdc++ nhanh hơn 6-7% trên mảng ngẫu nhiên và chậm hơn 4,3-5,1 lần trên mảng đã sắp; trên mảng gần sắp hai trong bốn lượt chưa kết luận được. | supported |
| C7 | Trên đầu vào khối 1: bỏ sắp chèn dùng ít hơn 8,8% phép so sánh trên mảng ngẫu nhiên; trên mảng đã sắp cả hai bản làm n-1 phép so sánh. | supported |
| C8 | Giữa hai phiên cách nhau năm giờ, tỉ số trên mảng đã sắp đổi tới 16%, ra ngoài khoảng bootstrap 95% của phiên đầu. | supported |
| C9 | Với g++ 13.3.0 -O2, vòng lặp có kết quả không dùng bị xóa khỏi vùng đo (khoảng 70 ns so với khoảng 32 ms). | supported |
| C10 | Mytkowicz và cộng sự báo cáo sai lệch đo lường do thiết lập thí nghiệm là đáng kể và phổ biến, và đề nghị ngẫu nhiên hóa thiết lập. | supported |
| C11 | ACM v1.1: lặp lại là cùng nhóm, cùng thiết lập; tái lập là nhóm khác, cùng thiết lập; kiểm chứng độc lập là nhóm khác, thiết lập khác. | supported |
| C12 | Mọi bảng số của bài tính lại được xác định từ số liệu thô; số phép so sánh xác định theo hạt giống (riêng std::stable_sort theo thư viện). | supported |

## 4. Phương pháp cốt lõi

- Khối ngẫu nhiên đầy đủ, xáo thứ tự trong khối, đối chứng A/A.
- Tỉ số theo khối, trung vị, bootstrap phân vị, kiểm định dấu, Holm.
- Bóc tách bốn tổ hợp; hai phiên, mỗi phiên hai lượt.

## 5. Phát biểu chính cần kiểm

- Holm giữ FWER <= alpha khi mỗi p hợp lệ, không cần độc lập.
- Kiểm định dấu cho p hợp lệ khi các khối độc lập.

## 6. Kiến trúc chứng minh

- Holm: giả thuyết đúng đứng đầu có vị trí <= m - m0 + 1, rồi cận hợp.
- Kiểm định dấu: u là nhị thức dưới H0.

## 7. Độ phức tạp

- Merge sort O(n log n) phép so sánh; n - 1 trên mảng đã sắp khi có bước kiểm tra.

## 8. Bản đồ tính mới

Không áp dụng: bài không tuyên bố tính mới. Nguồn gần nhất nằm ở `literature/literature_matrix.csv`.

## 9. Bản đồ bằng chứng

Xem `claim_evidence_matrix.md`. Claim chứng minh trong bài là do tác giả tự viết; claim trích dẫn dựa trên mức xác minh ghi trong ma trận nguồn.

## 10. Thực nghiệm

Không có claim thực nghiệm.

## 11. Rủi ro và câu hỏi mở

- Cách diễn đạt H0 của kiểm định dấu và điều kiện khi có khối hòa.
- Thiết kế: 40 khối có độc lập không khi đo tuần tự trên một máy ảo.
- Nhận định ở mục 10 dựa trên đúng hai phiên.
- Các câu diễn giải ở mục 9 có vượt quá số liệu không.

## 12. Nên mở

| Tệp | Phần | Vì sao |
|---|---|---|
| `article.md` | ## 4. Cách tự nhiên (dòng 102–171) | claim C3, C9 |
| `article.md` | ### 7.2. (dòng 262–271) | claim C1 |
| `article.md` | ## 8. Nhiều đối chiếu (dòng 284–304) | claim C2 và chứng minh |
| `article.md` | ## 9. Kết quả (dòng 305–345) | claim C4-C7 |
| `article.md` | ## 10. Lặp lại (dòng 346–377) | claim C8 |
| `article.md` | ## 11. Khả năng tái lập (dòng 378–402) | claim C11, C12 |
| `bench/bench_sort.cpp` | toàn bộ | thiết kế đo |
| `src/analyze.py` | toàn bộ | từ số liệu thô đến bảng |
| `src/stats.py` | toàn bộ | các phép thống kê |

## Yêu cầu với người phản biện

Kiểm lại chứng minh từ định nghĩa, thử tìm phản ví dụ, mở nguồn gốc cho các claim trích dẫn. Ghi `agent_role`, nhà cung cấp, mô hình, `input_commit`, ngày.
Người phản biện không được là phiên AI đã viết bài. Phản biện AI là tư vấn nội bộ, không phải peer review.
