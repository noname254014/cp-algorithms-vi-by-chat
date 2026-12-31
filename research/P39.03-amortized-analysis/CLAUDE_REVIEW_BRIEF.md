# Core Review Brief — P39.03

## 1. Định danh

- Bài: Phân tích khấu hao và cấu trúc dữ liệu tự điều chỉnh
- Đường dẫn: `research/P39.03-amortized-analysis/article.md`
- Branch: `research/p39` · Commit bài viết: `a364823`
- article_version: 0.1 · brief_version: 1 · generated_at: 2026-12-31
- Trạng thái: bản nháp, chưa phản biện; loại `survey_synthesis`, không tuyên bố tính mới.

## 2. Vấn đề và mô hình

Bảo đảm cho tổng chi phí của một dãy thao tác khi từng thao tác có thể đắt. Đầu vào là dãy đẩy/lấy, tăng/giảm, hoặc truy cập khóa; đầu ra là cận trên của tổng số phần tử ghi, bit lật hoặc phép quay.

## 3. Câu hỏi và claim

- RQ1: Chi phí khấu hao khác gì chi phí trung bình và kỳ vọng?
- RQ2: Ba phương pháp chứng minh liên hệ thế nào?
- RQ3: Vì sao splay đạt O(log n) khấu hao còn move-to-root thì không?

| Claim | Phát biểu | Trạng thái |
|---|---|---|
| C1 | Gấp đôi khi đầy: m lần đẩy tốn đúng m + C - 1 < 3m đơn vị, C là dung lượng cuối. | supported |
| C2 | Gấp đôi khi đầy và co khi còn 1/4: với thế năng |2s - C| mỗi phép đẩy, lấy có chi phí khấu hao <= 3; m thao tác tốn <= 3m+1. | supported |
| C3 | Bộ đếm nhị phân: m phép tăng từ 0 lật đúng 2m - b(m) bit; nếu có phép giảm thì có dãy mà mỗi phép lật k+1 bit. | supported |
| C4 | Move-to-root trên đường thẳng tạo bởi chèn 1..n: truy cập 1..n tốn đúng n(n-1)/2 + n - 1 phép quay. | supported |
| C5 | Bổ đề truy cập: splay x trong cây gốc t có chi phí khấu hao <= 3(r(t) - r(x)) + 1. | supported |
| C6 | m truy cập trên cây splay n khóa tốn <= m(3 lg n + 1) + n lg n phép quay (mỗi truy cập tính ít nhất 1). | supported |
| C7 | Cây splay thỏa các cận tối ưu tĩnh, ngón tay tĩnh, tập làm việc và truy cập tuần tự. | supported |
| C8 | Giả thuyết tối ưu động chưa được chứng minh; Tango tree là O(log log n)-cạnh tranh. | supported |
| C9 | Splay tree O(log log n * log^2 log log n)-cạnh tranh (tuyên bố của bản thảo). | unverified |
| C10 | DSU tốn Theta(m alpha(m,n)) trong trường hợp xấu nhất; heap Fibonacci: chèn, giảm khóa O(1), xóa min O(log n) khấu hao. | supported |
| C11 | Cận khấu hao kiểu thế năng không tự động giữ khi cấu trúc được dùng bền. | supported |

## 4. Phương pháp cốt lõi

- Phương pháp gộp, kế toán, thế năng.
- Splay với thế năng tổng hạng; so với move-to-root bằng một tham số template.

## 5. Phát biểu chính cần kiểm

- ĐL1: tổng thật = tổng khấu hao + Phi_đầu - Phi_cuối.
- ĐL2: đẩy, lấy <= 3 khấu hao với Phi = |2s - C|.
- ĐL3: move-to-root tuần tự tốn n(n-1)/2 + n - 1 phép quay.
- Bổ đề truy cập: <= 3(r(t) - r(x)) + 1.
- Hệ quả: m(3 lg n + 1) + n lg n.

## 6. Kiến trúc chứng minh

- ĐL2: phân trường hợp, dựa vào bất biến C = 1 hoặc C/4 < s <= C.
- ĐL3: quy nạp theo hình dạng cây sau k truy cập.
- Bổ đề truy cập: ba trường hợp, bất đẳng thức lg a + lg b <= 2 lg c - 2, cộng dồn.

## 7. Độ phức tạp

- DynArray: O(1) khấu hao; BinaryCounter: O(1) khấu hao khi chỉ tăng.
- SplayTree: O(log n) khấu hao cho contains và insert; một thao tác có thể Theta(n).

## 8. Bản đồ tính mới

Không áp dụng: bài không tuyên bố tính mới. Nguồn gần nhất nằm ở `literature/literature_matrix.csv`.

## 9. Bản đồ bằng chứng

Xem `claim_evidence_matrix.md`. Claim chứng minh trong bài là do tác giả tự viết; claim trích dẫn dựa trên mức xác minh ghi trong ma trận nguồn.

## 10. Thực nghiệm

Không có claim thực nghiệm.

## 11. Rủi ro và câu hỏi mở

- Kiểm trường hợp zig-zig: hai cây con nêu ra có thật sự rời nhau.
- Đoạn giải thích vì sao move-to-root hỏng bước chứng minh.
- Phát biểu các định lý ở §7.5 so với bản gốc (đặc biệt điều kiện q(i) >= 1).
- Định lý của tarjan1975 áp dụng đúng phép hợp và nén đường.

## 12. Nên mở

| Tệp | Phần | Vì sao |
|---|---|---|
| `article.md` | ## 2. Chi phí khấu hao (dòng 18–41) | định nghĩa |
| `article.md` | ## 6. Thêm phép xóa (dòng 100–205) | ĐL2 |
| `article.md` | ### 7.1. (dòng 220–229) | ĐL3 |
| `article.md` | ### 7.3. (dòng 346–361) | Bổ đề truy cập |
| `article.md` | ### 7.4. (dòng 362–370) | Hệ quả và phép chèn |
| `article.md` | ## 8. Tối ưu động (dòng 392–403) | claim C8, C9 |
| `src/splay_tree.hpp` | toàn bộ | splay, chèn bằng tách tại gốc |
| `tests/test_splay_tree.cpp` | toàn bộ | cách kiểm Bổ đề truy cập bằng thế năng |

## Yêu cầu với người phản biện

Kiểm lại chứng minh từ định nghĩa, thử tìm phản ví dụ, mở nguồn gốc cho các claim trích dẫn. Ghi `agent_role`, nhà cung cấp, mô hình, `input_commit`, ngày.
Người phản biện không được là phiên AI đã viết bài. Phản biện AI là tư vấn nội bộ, không phải peer review.
