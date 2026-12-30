# Core Review Brief — P39.01

## 1. Định danh

- Bài: Mô hình tính toán và cách đo chi phí thuật toán
- Đường dẫn: `research/P39.01-models-of-computation/article.md`
- Branch: `research/p39` · Commit bài viết: `26e0764`
- article_version: 0.1 · brief_version: 1 · generated_at: 2026-12-31
- Trạng thái: bản nháp, chưa phản biện; loại `survey_synthesis`, không tuyên bố tính mới.

## 2. Vấn đề và mô hình

Một cận độ phức tạp chỉ có nghĩa trong một mô hình tính toán. Bài định nghĩa RAM, word-RAM, so sánh, pointer machine, cell-probe, I/O và công việc–độ sâu; với mỗi mô hình nêu chi phí được tính và một kết quả tiêu biểu. Đầu vào tùy bài toán minh họa; đầu ra của bài là bảng so sánh và quy tắc chuyển cận giữa mô hình.

## 3. Câu hỏi và claim

- RQ1: Mỗi mô hình cho phép thao tác gì, tính phí gì?
- RQ2: Khi nào cận dưới chuyển giữa các mô hình?
- RQ3: Chọn mô hình nào cho bài toán cụ thể?

| Claim | Phát biểu | Trạng thái |
|---|---|---|
| C1 | Tìm khóa trong mảng đã sắp n khóa phân biệt bằng so sánh ba kết quả cần ít nhất ceil(lg(n+1)) phép so sánh. | supported |
| C2 | Sắp n khóa phân biệt bằng so sánh cần ít nhất ceil(lg n!) phép so sánh. | supported |
| C3 | Cận dưới số ô truy cập trong cell-probe là cận dưới thời gian trên word-RAM cùng w. | supported |
| C4 | Lịch tham lam có T_p <= (T_1 - T_inf)/p + T_inf. | supported |
| C5 | reachable_sums trả đúng tập tổng con bị chặn bởi MaxSum với phần tử không âm. | supported |
| C6 | Word-RAM sắp n số nguyên w bit trong O(n log log n); thời gian kỳ vọng tuyến tính khi w >= (lg n)^(2+eps). | supported |
| C7 | Tổng tiền tố động với b = Omega(lg n), delta = Theta(b): max(t_u, t_q) = Omega(lg n) trong cell-probe. | supported |
| C8 | Một dãy m find xen kẽ unite cần Omega(m alpha(m,n)) trong cell-probe. | supported |
| C9 | Sắp xếp ngoài cần Theta((n/B) log_{M/B}(n/B)) lần chuyển khối (một đĩa). | unverified |
| C10 | Một lớp thuật toán con trỏ duy trì tập rời nhau cần thời gian phi tuyến trong trường hợp xấu nhất. | supported |
| C11 | Phần tử phân biệt cần Omega(n log n) trong cây tính toán đại số. | supported |
| C12 | Cook-Reckhow tính giá lệnh RAM qua hàm l(n); hai lựa chọn tự nhiên là hằng số và logarit. | supported |

## 4. Phương pháp cốt lõi

- Tổng hợp từ nguồn gốc; chứng minh ngắn bốn phát biểu; một ví dụ cài đặt word-RAM (bitset) có kiểm thử.

## 5. Phát biểu chính cần kiểm

- Định lý 1: >= ceil(lg(n+1)) so sánh ba kết quả để tìm trong mảng n khóa phân biệt trên miền trù mật.
- Định lý 2: >= ceil(lg n!) so sánh để sắp n khóa phân biệt.
- Định lý 3: cận dưới cell-probe suy ra cận dưới word-RAM cùng w.
- Định lý 4: lịch tham lam có T_p <= (T_1 - T_inf)/p + T_inf.

## 6. Kiến trúc chứng minh

- ĐL1: đối thủ đổi q khi a_i chưa được so sánh; n nút '=' khác nhau trong cây nhị phân theo nhánh '<' và '>'.
- ĐL2: hai hoán vị phải đến hai lá khác nhau.
- ĐL3: mỗi lệnh RAM chạm O(1) ô.
- ĐL4: đếm bước đủ và không đủ; bước không đủ giảm đường dài nhất đúng 1.

## 7. Độ phức tạp

- Tổng tập con bitset: O(n(C/w+1)) phép toán trên từ, O(C/w+1) từ, giả sử std::bitset lưu theo từ.

## 8. Bản đồ tính mới

Không áp dụng: bài không tuyên bố tính mới. Nguồn gần nhất nằm ở `literature/literature_matrix.csv`.

## 9. Bản đồ bằng chứng

Xem `claim_evidence_matrix.md`. Claim chứng minh trong bài là do tác giả tự viết; claim trích dẫn dựa trên mức xác minh ghi trong ma trận nguồn.

## 10. Thực nghiệm

Không có claim thực nghiệm.

## 11. Rủi ro và câu hỏi mở

- Giả thiết của cận dưới sắp xếp ngoài chưa đối chiếu toàn văn (C9).
- Cận DSU Omega(m alpha(m,n)) dựa trên trích dẫn lại (C8): kiểm điều kiện về m, n và kích thước ô.
- Phát biểu về Tarjan 1979 rút gọn điều kiện tách biệt của lớp thuật toán.

## 12. Nên mở

| Tệp | Phần | Vì sao |
|---|---|---|
| `article.md` | ## 4. RAM (dòng 46–58) | ví dụ chi phí đơn vị |
| `article.md` | ## 6. Mô hình so sánh (dòng 121–148) | Định lý 1, 2 |
| `article.md` | ## 8. Cell-probe (dòng 155–169) | Định lý 3 và cận tổng tiền tố |
| `article.md` | ## 10. Song song (dòng 179–191) | Định lý 4 |
| `article.md` | ## 9. Bộ nhớ ngoài (dòng 170–178) | công thức và giả thiết C9 |
| `src/subset_sum.hpp` | toàn bộ | mã được trích trong bài |
| `tests/test_subset_sum.cpp` | toàn bộ | oracle vét cạn |

## Yêu cầu với người phản biện

Kiểm lại chứng minh từ định nghĩa, thử tìm phản ví dụ, mở nguồn gốc cho các claim trích dẫn. Ghi `agent_role`, nhà cung cấp, mô hình, `input_commit`, ngày.
Người phản biện không được là phiên AI đã viết bài. Phản biện AI là tư vấn nội bộ, không phải peer review.
