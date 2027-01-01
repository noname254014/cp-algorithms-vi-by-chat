# Core Review Brief — P39.04

## 1. Định danh

- Bài: Ngẫu nhiên hóa, kỳ vọng và đối kháng
- Đường dẫn: `research/P39.04-randomness-adversaries/article.md`
- Branch: `research/p39` · Commit bài viết: `a43b434`
- article_version: 0.1 · brief_version: 1 · generated_at: 2026-12-31
- Trạng thái: bản nháp, chưa phản biện; loại `survey_synthesis`, không tuyên bố tính mới.

## 2. Vấn đề và mô hình

Bảo đảm của thuật toán ngẫu nhiên: xác suất lấy trên cái gì và đúng trước đối thủ nào. Đầu vào là ba ma trận n×n, dãy phần tử, hoặc cặp xâu; đầu ra là đáp án, số phép so sánh, hoặc xác suất va chạm.

## 3. Câu hỏi và claim

- RQ1: Xác suất trong một bảo đảm lấy trên cái gì, và bảo đảm tính đúng hay thời gian?
- RQ2: Bảo đảm đó đúng trước đối thủ nào?
- RQ3: Làm sao chứng minh ngẫu nhiên không giúp quá một mức?

| Claim | Phát biểu | Trạng thái |
|---|---|---|
| C1 | Las Vegas với E[T] <= f(n) đổi thành Monte Carlo sai <= 1/k sau k f(n) bước; Monte Carlo sai <= eps kèm bộ kiểm chứng đổi thành Las Vegas có thời gian kỳ vọng <= (t+v)/(1-eps). | supported |
| C2 | Đa số của k vòng độc lập, mỗi vòng đúng >= 2/3, sai với xác suất <= exp(-k/18). | supported |
| C3 | Freivalds: nếu AB != C và r đều trên {0,1}^n thì Pr[A(Br)=Cr] <= 1/2, trong mọi vành. | supported |
| C4 | Quicksort chốt ngẫu nhiên đều trên n phần tử khác nhau tốn kỳ vọng đúng 2(n+1)H_n - 4n phép so sánh. | supported |
| C5 | Phân hoạch hai phần trong bài tốn n(n-1)/2 phép so sánh khi mọi phần tử bằng nhau, với mọi hạt giống. | supported |
| C6 | Với mọi c >= 1, quicksort ngẫu nhiên tốn <= a n ln n phép so sánh với xác suất >= 1 - n^(-c). | supported |
| C7 | n = 1000, 4000 hạt giống: số phép so sánh nằm trong [9485, 14196] (đã sắp) và [9570, 13775] (đã xáo). | supported |
| C8 | Đối thủ McIlroy ép quicksort thành bậc hai; đo được > n^2/8 với n = 1000, 4000, 16000, và chạy lại cùng hạt giống trên mảng thu được cho đúng số phép so sánh. | supported |
| C9 | Trước đối thủ thích nghi ngoại tuyến, nếu có thuật toán trực tuyến ngẫu nhiên c-cạnh tranh thì có thuật toán tất định c-cạnh tranh. | supported |
| C10 | Modulo 2^64, T_10 và xâu đảo va chạm với mọi cơ số lẻ; T_9 không va chạm với B = 3; với B chẵn, ký tự từ vị trí 64 không ảnh hưởng. | supported |
| C11 | Modulo nguyên tố p với B đều trong [0,p), hai xâu khác nhau dài <= n, mã trong [1,p), va chạm với xác suất <= (n-1)/p. | supported |
| C12 | Crosby và Wallach trình diễn tấn công từ chối dịch vụ qua va chạm băm trên Perl, Squid và Bro, và khuyến nghị băm phổ dụng. | supported |
| C13 | Chiều dễ của nguyên lý Yao; tìm một số 1 trong n ô cần kỳ vọng đúng (n+1)/2 lần đọc ở trường hợp xấu nhất. | supported |
| C14 | Nếu E có bài toán cần mạch cỡ 2^Omega(n) thì P = BPP; bản thân P = BPP còn mở. | supported |

## 4. Phương pháp cốt lõi

- Freivalds với vectơ 0/1 modulo 2^64.
- Quicksort chốt ngẫu nhiên; đối thủ McIlroy đóng vai hàm so sánh.
- Xâu Thue-Morse so với băm modulo 2^61-1.
- Nguyên lý Yao cho bài tìm một số 1.

## 5. Phát biểu chính cần kiểm

- ĐL1: Freivalds lọt <= 1/2.
- ĐL2: kỳ vọng 2(n+1)H_n - 4n.
- ĐL3: O(n log n) với xác suất cao.
- ĐL4: D_k = (a-b) ∏ (1 - B^(2^i)).
- ĐL5: va chạm <= (n-1)/p.
- ĐL6: chiều dễ của Yao.

## 6. Kiến trúc chứng minh

- ĐL1: cố định mọi bit trừ r_j.
- ĐL2: biến chỉ báo cho từng cặp.
- ĐL3: lượt phân hoạch tốt, so với tung đồng xu, Hoeffding, cận hợp.
- ĐL4 và hệ quả: đệ quy D_(k+1) rồi đếm số mũ của 2.
- ĐL5: số nghiệm của đa thức trên F_p.
- ĐL6: đổi thứ tự hai kỳ vọng.

## 7. Độ phức tạp

- Freivalds O(n^2) mỗi vòng.
- Quicksort O(n log n) kỳ vọng, Theta(n^2) xấu nhất.
- Băm O(độ dài xâu).

## 8. Bản đồ tính mới

Không áp dụng: bài không tuyên bố tính mới. Nguồn gần nhất nằm ở `literature/literature_matrix.csv`.

## 9. Bản đồ bằng chứng

Xem `claim_evidence_matrix.md`. Claim chứng minh trong bài là do tác giả tự viết; claim trích dẫn dựa trên mức xác minh ghi trong ma trận nguồn.

## 10. Thực nghiệm

Không có claim thực nghiệm.

## 11. Rủi ro và câu hỏi mở

- ĐL3: bước so sánh theo phân phối và trường hợp đoạn ngừng phân hoạch sớm.
- Đoạn tả ứng viên chốt có khớp mã không.
- Phát biểu của bendavid1994 so với bản gốc.
- Giả thiết p nguyên tố và mã ký tự khác 0 ở ĐL5.

## 12. Nên mở

| Tệp | Phần | Vì sao |
|---|---|---|
| `article.md` | ## 3. Đổi qua lại (dòng 44–57) | claim C1, C2 |
| `article.md` | ### 4.3. (dòng 81–116) | ĐL1 |
| `article.md` | ## 5. Las Vegas (dòng 117–153) | ĐL2 |
| `article.md` | ## 6. Từ kỳ vọng (dòng 154–178) | ĐL3 |
| `article.md` | ## 7. Đối thủ thích nghi (dòng 179–235) | claim C8, C9 |
| `article.md` | ### 8.1. (dòng 240–261) | ĐL4 và hệ quả |
| `article.md` | ### 8.2. (dòng 262–310) | ĐL5 |
| `article.md` | ## 9. Cận dưới (dòng 311–333) | ĐL6 và ví dụ |
| `src/quicksort_adversary.hpp` | toàn bộ | quicksort và đối thủ McIlroy |
| `tests/test_randomized.cpp` | toàn bộ | cách kiểm từng phát biểu |

## Yêu cầu với người phản biện

Kiểm lại chứng minh từ định nghĩa, thử tìm phản ví dụ, mở nguồn gốc cho các claim trích dẫn. Ghi `agent_role`, nhà cung cấp, mô hình, `input_commit`, ngày.
Người phản biện không được là phiên AI đã viết bài. Phản biện AI là tư vấn nội bộ, không phải peer review.
