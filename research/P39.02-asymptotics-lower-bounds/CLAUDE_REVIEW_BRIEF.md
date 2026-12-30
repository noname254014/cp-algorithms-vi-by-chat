# Core Review Brief — P39.02

## 1. Định danh

- Bài: Phân tích tiệm cận, cận dưới và chứng minh độ phức tạp
- Đường dẫn: `research/P39.02-asymptotics-lower-bounds/article.md`
- Branch: `research/p39` · Commit bài viết: `0cb0014`
- article_version: 0.1 · brief_version: 1 · generated_at: 2026-12-31
- Trạng thái: bản nháp, chưa phản biện; loại `survey_synthesis`, không tuyên bố tính mới.

## 2. Vấn đề và mô hình

Phân biệt cận trên của thuật toán với cận dưới của bài toán; định nghĩa ký hiệu tiệm cận; bốn kỹ thuật cận dưới với ví dụ. Đầu vào là khóa phân biệt, số thực hoặc chuỗi bit tùy ví dụ.

## 3. Câu hỏi và claim

- RQ1: Các ký hiệu tiệm cận nói chính xác điều gì?
- RQ2: Kỹ thuật cận dưới cơ bản và khi nào chúng chặt?
- RQ3: Cận dưới chuyển giữa bài toán thế nào?

| Claim | Phát biểu | Trạng thái |
|---|---|---|
| C1 | Công thức T(n)=aT(n/b)+n^c với n=b^k có ba trường hợp theo r=a/b^c. | supported |
| C2 | Trộn hai dãy đã sắp n phần tử cần ít nhất 2n-1 phép so sánh trong trường hợp xấu nhất. | supported |
| C3 | Tìm đồng thời min và max cần đúng ceil(3n/2)-2 phép so sánh (n>=2). | supported |
| C4 | Lớp Adversary luôn trả lời nhất quán và ép các chiến lược đã thử dùng ít nhất ceil(3n/2)-2 phép. | supported |
| C5 | Sắp xếp và bao lồi có thứ tự cần Omega(n log n) trong cây tính toán đại số. | supported |
| C6 | Thuật toán tất định một lượt nhận dạng chuỗi xx độ dài 2n cần ít nhất n bit nhớ. | supported |
| C7 | Cận dưới cho nhiều bài hiện mới ở dạng có điều kiện dựa trên 3SUM, SETH, APSP. | supported |
| C8 | Băm đa thức tại điểm ngẫu nhiên modulo p nhận dạng xx với xác suất sai không quá (n-1)/p và O(log n) bit khi p đa thức theo n. | supported |

## 4. Phương pháp cốt lõi

- Đếm kết quả, đối thủ thích nghi (kèm cài đặt), quy giảm, đếm trạng thái nhớ.

## 5. Phát biểu chính cần kiểm

- ĐL1: truy hồi aT(n/b)+n^c, n=b^k.
- ĐL2: >= ceil(log_k N) phép thử.
- ĐL3: trộn cần >= 2n-1.
- ĐL4: min–max cần đúng ceil(3n/2)-2.
- ĐL5: sắp xếp và bao lồi có thứ tự cần Omega(n log n) trong cây đại số.
- ĐL6: nhận dạng xx tất định một lượt cần >= n bit.

## 6. Kiến trúc chứng minh

- ĐL3: đổi một cặp kề chưa so sánh.
- ĐL4: đếm 2n-2 sự kiện; chỉ cặp mới–mới cho 2 sự kiện; đối thủ chỉ nâng phần tử chưa thua hoặc hạ phần tử chưa thắng.
- ĐL6: nguyên lý chuồng bồ câu trên trạng thái nhớ.

## 7. Độ phức tạp

- Đối thủ: O(1) mỗi phép so sánh.

## 8. Bản đồ tính mới

Không áp dụng: bài không tuyên bố tính mới. Nguồn gần nhất nằm ở `literature/literature_matrix.csv`.

## 9. Bản đồ bằng chứng

Xem `claim_evidence_matrix.md`. Claim chứng minh trong bài là do tác giả tự viết; claim trích dẫn dựa trên mức xác minh ghi trong ma trận nguồn.

## 10. Thực nghiệm

Không có claim thực nghiệm.

## 11. Rủi ro và câu hỏi mở

- Kiểm bảng trạng thái của đối thủ ở mọi cặp.
- ĐL5 phụ thuộc đúng phát biểu của Ben-Or cho phần tử phân biệt.
- Định nghĩa Omega theo CLRS; tài liệu số học dùng nghĩa khác.

## 12. Nên mở

| Tệp | Phần | Vì sao |
|---|---|---|
| `article.md` | ## 3. Công cụ (dòng 38–57) | ĐL1 |
| `article.md` | ### 5.1. (dòng 72–79) | ĐL3 |
| `article.md` | ### 5.2. (dòng 80–179) | ĐL4 và đối thủ |
| `article.md` | ## 6. Cận dưới bằng quy giảm (dòng 180–194) | ĐL5 |
| `article.md` | ## 7. Lập luận giao tiếp (dòng 195–206) | ĐL6 và phần ngẫu nhiên |
| `src/minmax_adversary.hpp` | toàn bộ | cài đặt đối thủ |
| `tests/test_minmax_adversary.cpp` | toàn bộ | cách kiểm nhất quán |

## Yêu cầu với người phản biện

Kiểm lại chứng minh từ định nghĩa, thử tìm phản ví dụ, mở nguồn gốc cho các claim trích dẫn. Ghi `agent_role`, nhà cung cấp, mô hình, `input_commit`, ngày.
Người phản biện không được là phiên AI đã viết bài. Phản biện AI là tư vấn nội bộ, không phải peer review.
