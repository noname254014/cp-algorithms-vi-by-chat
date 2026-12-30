# Phân tích tiệm cận, cận dưới và chứng minh độ phức tạp

**P39.02** · Bài tổng hợp kiến thức đã biết, không đề xuất thuật toán mới.
**Trạng thái:** bản nháp do AI (Claude) soạn; mã mẫu đã chạy kiểm thử; **chưa được người hay AI độc lập phản biện**.

## Tóm tắt

Một thuật toán cho biết bài toán giải được nhanh đến đâu; một cận dưới cho biết không thể nhanh hơn đến đâu. Bài này định nghĩa các ký hiệu tiệm cận, giải một họ công thức truy hồi chia để trị, rồi trình bày bốn cách chứng minh cận dưới: đếm số kết quả, đối thủ thích nghi, quy giảm giữa các bài toán và lập luận giao tiếp. Mỗi cách có một ví dụ chứng minh đầy đủ: cân đồng xu, trộn hai dãy cần $2n-1$ phép so sánh, tìm đồng thời min và max cần $\lceil 3n/2\rceil - 2$ phép so sánh, sắp xếp quy về bao lồi, và kiểm tra chuỗi lặp một lượt cần $n$ bit nhớ. Đối thủ cho bài min–max được cài đặt thành chương trình chạy được. Điểm chính: cận đếm thường không chặt, quy giảm phải đi từ bài khó đã biết sang bài cần chứng minh, và mọi cận dưới gắn với một mô hình. Giới hạn: không bàn cận dưới mạch, cell-probe và độ phức tạp tinh; phần sau thuộc chương P40.

## 1. Vấn đề

Với một bài toán, có hai câu hỏi khác nhau:

1. **Cận trên:** có thuật toán nào chạy trong $U(n)$ không? Chỉ cần đưa ra một thuật toán.
2. **Cận dưới:** có phải **mọi** thuật toán đều cần ít nhất $L(n)$ không? Phải lập luận về cả những thuật toán chưa ai viết ra.

Khi $U(n) = \Theta(L(n))$, thuật toán là tối ưu trong mô hình đang xét. Cấu trúc logic của cận dưới là: với mọi thuật toán $A$, tồn tại đầu vào $x$ cỡ $n$ sao cho $\mathrm{cost}_A(x) \ge L(n)$. Đầu vào được chọn **sau khi** biết $A$.

Câu hỏi của bài:

- **RQ1.** Các ký hiệu tiệm cận nói chính xác điều gì?
- **RQ2.** Có những kỹ thuật cận dưới cơ bản nào, khi nào chúng chặt?
- **RQ3.** Cận dưới chuyển từ bài toán này sang bài toán khác thế nào?

## 2. Ký hiệu tiệm cận

Cho $f, g: \mathbb{N} \to \mathbb{R}_{\ge 0}$. Theo quy ước của CLRS [clrs2022]:

- $f = O(g)$: có $c > 0$ và $n_0$ sao cho $f(n) \le c\,g(n)$ với mọi $n \ge n_0$.
- $f = \Omega(g)$: có $c > 0$ và $n_0$ sao cho $f(n) \ge c\,g(n)$ với mọi $n \ge n_0$.
- $f = \Theta(g)$: cả $O(g)$ và $\Omega(g)$.
- $f = o(g)$: với **mọi** $c > 0$, $f(n) < c\,g(n)$ khi $n$ đủ lớn. $f = \omega(g)$ là chiều ngược lại.

**Ví dụ.** $3n^2 + 5n = \Theta(n^2)$: vế dưới $\ge 3n^2$; khi $n \ge 5$ thì $5n \le n^2$ nên vế trên $\le 4n^2$. Chọn $c_1 = 3$, $c_2 = 4$, $n_0 = 5$.

$O$, $\Omega$, $\Theta$ chặn **một hàm**; chúng không có nghĩa là "xấu nhất" hay "tốt nhất". Thời gian xấu nhất $T_{\max}(n)$ và tốt nhất $T_{\min}(n)$ là hai hàm khác nhau, mỗi hàm có thể được chặn bằng cả ba ký hiệu. Với sắp xếp chèn, $T_{\max}(n) = \Theta(n^2)$ và $T_{\min}(n) = \Theta(n)$. Câu "sắp xếp chèn chạy trong $\Theta(n^2)$" mà không nói "trường hợp xấu nhất" là sai với dãy đã sắp.

## 3. Công cụ cho cận trên: công thức truy hồi

**Định lý 1.** Cho $a \ge 1$, $b \ge 2$ nguyên, $c \ge 0$, $n = b^k$, $T(1) = 1$ và $T(n) = a\,T(n/b) + n^c$. Đặt $r = a/b^c$. Khi đó

- $r < 1$: $T(n) = \Theta(n^c)$;
- $r = 1$: $T(n) = \Theta(n^c \log n)$;
- $r > 1$: $T(n) = \Theta(n^{\log_b a})$.

**Chứng minh.** Khai triển $k = \log_b n$ tầng:
$$T(n) = \sum_{i=0}^{k-1} a^i \left(\frac{n}{b^i}\right)^c + a^k = n^c \sum_{i=0}^{k-1} r^i + n^{\log_b a}.$$
Nếu $r < 1$, tổng nằm giữa $1$ và $1/(1-r)$ khi $k \ge 1$, còn $n^{\log_b a} < n^c$. Nếu $r = 1$, tổng bằng $k$ và $n^{\log_b a} = n^c$. Nếu $r > 1$, tổng là $\Theta(r^k)$, mà $n^c r^k = a^k = n^{\log_b a}$. $\square$

| Thuật toán | $a, b, c$ | $r$ | Kết quả |
|---|---|---|---|
| Tìm kiếm nhị phân | 1, 2, 0 | 1 | $\Theta(\log n)$ |
| Merge sort | 2, 2, 1 | 1 | $\Theta(n \log n)$ |
| Nhân Karatsuba | 3, 2, 1 | 1,5 | $\Theta(n^{\log_2 3})$ |

Khi $n$ không là lũy thừa của $b$, công thức có thêm phần nguyên; xem phần định lý thợ trong CLRS [clrs2022].

## 4. Cận dưới bằng đếm kết quả

**Định lý 2.** Nếu thuật toán phải phân biệt $N$ kết quả khác nhau và mỗi phép thử cho tối đa $k$ câu trả lời, thì trường hợp xấu nhất cần ít nhất $\lceil \log_k N \rceil$ phép thử.

**Chứng minh.** Một thuật toán tất định là cây, mỗi nút có tối đa $k$ con. Cây độ cao $h$ có nhiều nhất $k^h$ lá, và cần ít nhất $N$ lá. $\square$

**Ví dụ.** Có 12 đồng xu, đúng một đồng giả, nặng hơn hoặc nhẹ hơn; cân đĩa cho 3 kết quả. Có $N = 24$ khả năng, nên cần $\lceil \log_3 24 \rceil = 3$ lần cân.

Cận sắp xếp $\lceil \lg n! \rceil$ ở bài P39.01 là một trường hợp của định lý này.

## 5. Cận dưới bằng đối thủ

Đối thủ không chọn đầu vào trước. Nó trả lời từng câu hỏi của thuật toán sao cho vẫn tồn tại đầu vào khớp mọi câu trả lời, và cố tiết lộ ít nhất có thể.

### 5.1. Trộn hai dãy đã sắp

**Định lý 3.** Trộn hai dãy đã sắp, mỗi dãy $n$ phần tử phân biệt, cần ít nhất $2n - 1$ phép so sánh trong trường hợp xấu nhất.

**Chứng minh.** Đối thủ trả lời theo thứ tự $a_1 < b_1 < a_2 < b_2 < \dots < a_n < b_n$. Giả sử thuật toán không so sánh một cặp kề nhau nào đó, ví dụ $a_i$ và $b_i$. Đổi giá trị hai phần tử này: mỗi dãy vẫn được sắp vì hai phần tử thuộc hai dãy khác nhau, và mọi phép so sánh khác cho cùng kết quả. Nhưng kết quả trộn đúng đã khác, nên thuật toán sai trên một trong hai đầu vào. Cặp $b_i, a_{i+1}$ làm tương tự. Vậy cả $2n-1$ cặp kề đều phải được so sánh. $\square$

Phép trộn thông thường dùng nhiều nhất $2n - 1$ phép so sánh, nên cận chặt. So với cận đếm $\lceil \lg \binom{2n}{n} \rceil$: với $n = 8$, $\binom{16}{8} = 12870$ cho cận $14$, trong khi đối thủ cho $15$. **Cận đếm có thể không chặt.**

### 5.2. Tìm đồng thời min và max

**Định lý 4** (Pohl 1972 [pohl1972]). Cần đúng $\lceil 3n/2 \rceil - 2$ phép so sánh trong trường hợp xấu nhất để tìm cả min và max của $n \ge 2$ phần tử phân biệt.

**Cận trên.** Khởi tạo min và max bằng phần tử đầu (khi $n$ lẻ) hoặc bằng một phép so sánh hai phần tử đầu (khi $n$ chẵn). Sau đó xử lý theo cặp: so hai phần tử trong cặp, phần tử lớn chỉ tranh max, phần tử bé chỉ tranh min, tốn 3 phép mỗi cặp. Tổng đúng $\lceil 3n/2 \rceil - 2$.

**Cận dưới.** Gọi trạng thái của một phần tử là: *mới* (chưa so sánh), *thắng* (chỉ thắng), *thua* (chỉ thua), *cả hai*. Thuật toán chỉ được dừng khi còn đúng một phần tử chưa thua và đúng một phần tử chưa thắng: nếu còn hai phần tử chưa thua, đối thủ có thể nâng một trong hai lên lớn nhất mà không mâu thuẫn, nên max chưa xác định (min tương tự). Muốn vậy, phải thu đủ $2n - 2$ "sự kiện": $n-1$ phần tử đã thua và $n-1$ phần tử đã thắng.

Đối thủ luôn chọn câu trả lời tạo ít sự kiện mới nhất:

| Cặp được so sánh | Đối thủ cho ai thắng | Sự kiện mới |
|---|---|---|
| mới – mới | tùy ý | 2 |
| mới – thắng | bên *thắng* | 1 |
| mới – thua | bên *mới* | 1 |
| mới – cả hai | tùy ý (theo giá trị) | 1 |
| thắng – thắng, thua – thua | tùy ý (theo giá trị) | 1 |
| thắng – thua, thắng – cả hai | bên *thắng* | 0 |
| cả hai – thua | bên *cả hai* | 0 |
| cả hai – cả hai | theo giá trị đã có | 0 |

Câu trả lời luôn nhất quán vì đối thủ chỉ **nâng** giá trị phần tử chưa thua lần nào, hoặc **hạ** phần tử chưa thắng lần nào; hai thao tác này không làm sai câu trả lời cũ.

Mỗi phần tử rời trạng thái *mới* đúng một lần, nên có nhiều nhất $\lfloor n/2 \rfloor$ phép so sánh được 2 sự kiện; các phép khác được tối đa 1. Số phép so sánh $C$ thỏa
$$C \ge \left\lfloor \frac n2 \right\rfloor + \left(2n - 2 - 2\left\lfloor \frac n2 \right\rfloor\right) = 2n - 2 - \left\lfloor \frac n2 \right\rfloor = \left\lceil \frac{3n}{2} \right\rceil - 2. \qquad \square$$

**Đối thủ chạy được** (`src/minmax_adversary.hpp`). Chương trình kiểm thử cho nhiều chiến lược so sánh đấu với nó. Một chiến lược như so sánh dây chuyền $a_0, a_1, a_2, \dots$ chỉ cần $n - 1$ phép trên dãy đã sắp, nhưng trước đối thủ vẫn phải trả đủ cận.

```cpp
#pragma once
#include <cstddef>
#include <utility>
#include <vector>

// Đối thủ thích nghi cho bài tìm đồng thời phần tử nhỏ nhất và lớn nhất bằng so sánh.
// Giá trị chưa được cố định trước: đối thủ chỉ sửa giá trị theo hướng không làm sai
// các câu trả lời đã đưa ra, và chọn câu trả lời tiết lộ ít thông tin nhất.
class Adversary {
  public:
    explicit Adversary(int n) : value_(n), lost_(n), won_(n), hi_(n - 1), lo_(0) {
        for (int i = 0; i < n; ++i) value_[i] = i;
    }

    // Trả lời a[i] < a[j]? Điều kiện trước: i != j.
    bool less(int i, int j) {
        ++comparisons_;
        bool i_wins = choose_winner(i, j);
        int big = i_wins ? i : j, small = i_wins ? j : i;
        // Nâng phần tử chưa thua lần nào, hoặc hạ phần tử chưa thắng lần nào,
        // đều giữ nguyên mọi câu trả lời cũ.
        if (value_[big] < value_[small]) {
            if (!lost_[big]) value_[big] = ++hi_;
            else value_[small] = --lo_;
        }
        won_[big] = true;
        lost_[small] = true;
        return !i_wins;
    }

    const std::vector<long long>& values() const { return value_; }
    std::size_t comparisons() const { return comparisons_; }

  private:
    // Chọn bên thắng sao cho số sự kiện mới ("đã thắng", "đã thua") là ít nhất;
    // khi bằng nhau thì trả lời theo giá trị hiện tại.
    // Khi một hướng ít sự kiện hơn hẳn thì luôn thực hiện được: nếu "big đã thua"
    // và "small đã thắng" cùng đúng thì hướng ngược lại tốn 0 sự kiện.
    bool choose_winner(int i, int j) const {
        int new_if_i_wins = !won_[i] + !lost_[j];
        int new_if_j_wins = !won_[j] + !lost_[i];
        if (new_if_i_wins != new_if_j_wins) return new_if_i_wins < new_if_j_wins;
        return value_[i] > value_[j];
    }

    std::vector<long long> value_;
    std::vector<bool> lost_, won_;
    long long hi_, lo_;
    std::size_t comparisons_ = 0;
};

// Tìm (chỉ số min, chỉ số max) của n >= 1 phần tử phân biệt bằng nhiều nhất
// ceil(3n/2) - 2 phép so sánh: ghép cặp, người thắng tranh max, người thua tranh min.
template <class Less>
std::pair<int, int> min_max_pairs(int n, Less less) {
    int mn = 0, mx = 0, start = 1;
    if (n % 2 == 0) {
        if (less(0, 1)) mx = 1;
        else mn = 1;
        start = 2;
    }
    for (int i = start; i + 1 < n; i += 2) {
        int lo = i, hi = i + 1;
        if (less(hi, lo)) std::swap(lo, hi);
        if (less(lo, mn)) mn = lo;
        if (less(mx, hi)) mx = hi;
    }
    return {mn, mx};
}
```

## 6. Cận dưới bằng quy giảm

Để chứng minh bài $B$ cần $L(n)$: lấy bài $A$ **đã biết** cần $L(n)$, giải $A$ bằng một lần gọi $B$ cộng thêm $o(L(n))$ công việc. Nếu $B$ giải được trong $o(L(n))$ thì $A$ cũng vậy, mâu thuẫn.

**Chiều quy giảm: từ bài khó đã biết sang bài cần chứng minh.** Quy giảm $B$ về $A$ chỉ cho thấy $B$ không khó hơn $A$.

Điểm xuất phát: trong mô hình cây tính toán đại số, bài *phần tử phân biệt* cần $\Omega(n \log n)$ [benor1983].

**Định lý 5.** Trong cùng mô hình, sắp xếp cần $\Omega(n \log n)$, và tính bao lồi **trả về các đỉnh theo thứ tự** cũng cần $\Omega(n \log n)$.

**Chứng minh.** (a) Nếu sắp được trong $o(n\log n)$ thì sắp rồi so sánh $n-1$ cặp kề để giải phần tử phân biệt trong $o(n \log n)$, mâu thuẫn.
(b) Cho các số phân biệt $x_1, \dots, x_n$, dựng điểm $(x_i, x_i^2)$ trong $O(n)$. Các điểm nằm trên parabol lồi chặt nên đều là đỉnh bao lồi. Đi ngược chiều kim đồng hồ từ điểm trái nhất sẽ gặp các $x_i$ theo thứ tự tăng. Vậy bao lồi giải được sắp xếp với $O(n)$ công việc thêm, và kết hợp (a) cho kết luận. $\square$

Định lý không nói gì về bài chỉ cần **đếm** hay liệt kê không thứ tự các đỉnh bao lồi; đó là bài toán khác.

## 7. Lập luận giao tiếp

Trong mô hình giao tiếp hai người [yao1979], Alice giữ $x$, Bob giữ $y$, cả hai tính $f(x, y)$ và chi phí là số bit trao đổi [kushilevitz1997]. Ý tưởng này cho cận dưới bộ nhớ của thuật toán đọc luồng.

**Định lý 6.** Thuật toán **tất định**, đọc một lượt một chuỗi $2n$ bit và trả lời nó có dạng $xx$ hay không, cần ít nhất $n$ bit nhớ (biết trước $n$).

**Chứng minh.** Sau khi đọc nửa đầu $x$, thuật toán ở một trạng thái nhớ $m(x)$. Nếu có ít hơn $n$ bit nhớ thì có ít hơn $2^n$ trạng thái, nên tồn tại $x \ne x'$ với $m(x) = m(x')$. Hai luồng $x x'$ và $x' x'$ khi đó đi qua cùng trạng thái, đọc cùng nửa sau, nên cho cùng câu trả lời. Nhưng $x'x'$ có dạng lặp còn $xx'$ thì không. $\square$

Về bản chất đây là cận $n$ bit cho bài so sánh bằng nhau trong giao tiếp tất định: Alice gửi trạng thái nhớ cho Bob.

**Ngẫu nhiên phá được cận này.** Coi chuỗi là hệ số một đa thức, chọn điểm ngẫu nhiên $z$ modulo số nguyên tố $p$ và so hai giá trị băm. Hai chuỗi $n$ bit khác nhau cho đa thức khác nhau bậc dưới $n$, có nhiều nhất $n-1$ nghiệm, nên xác suất nhầm không quá $(n-1)/p$. Với $p$ cỡ $n^2$ đến $n^3$, chỉ cần $O(\log n)$ bit nhớ. Xem P39.04.

## 8. Cận có điều kiện và nhãn của một cận dưới

Nhiều bài không có cận dưới vô điều kiện đủ mạnh. Hướng *độ phức tạp tinh* chứng minh cận **có điều kiện**, dựa trên giả thuyết như 3SUM, SETH hay APSP [vassilevska2018]; chương P40 bàn kỹ. Khi viết một cận dưới, hãy gắn nhãn:

| Nhãn | Nghĩa |
|---|---|
| vô điều kiện | không dựa giả thuyết chưa chứng minh |
| có điều kiện | đúng nếu giả thuyết nêu tên đúng |
| theo mô hình | đúng trong so sánh, cell-probe, I/O, … |
| theo tham số | phụ thuộc treewidth, kích thước lời giải, … |
| thực nghiệm | quan sát, **không** phải cận dưới lý thuyết |

## 9. Tổng hợp

| Kỹ thuật | Ý chính | Ví dụ trong bài | Chặt? |
|---|---|---|---|
| Đếm kết quả | cây phải đủ lá | 12 đồng xu | không luôn |
| Đối thủ | trả lời để giữ nhiều khả năng | trộn, min–max | có, ở hai ví dụ |
| Quy giảm | mượn độ khó bài khác | sắp xếp, bao lồi | tùy bài gốc |
| Giao tiếp | đếm trạng thái nhớ | chuỗi $xx$ | có: lưu $x$ tốn $n$ bit cộng $O(\log n)$ bit đếm |

## 10. Lỗi thường gặp

- Hiểu $O$ là "trường hợp xấu nhất", $\Omega$ là "trường hợp tốt nhất".
- Quy giảm ngược chiều.
- Chứng minh một thuật toán cụ thể chậm rồi kết luận bài toán khó.
- Bỏ mô hình: cận $2n-1$ cho phép trộn là cận số phép so sánh.
- Quên chữ "tất định": Định lý 6 sai với thuật toán ngẫu nhiên có lỗi.
- Dùng 10 triệu test thay cho chứng minh, hoặc dùng cận tiệm cận thay cho đo đạc.

## 11. Giới hạn và đe dọa đến độ tin cậy

- **Phạm vi:** không bàn cận dưới mạch, cell-probe (xem P39.01), giao tiếp ngẫu nhiên và độ phức tạp tinh (P40).
- **Nguồn:** tìm một lượt bằng tiếng Anh; sách giáo trình mới được xác minh ở mức thư mục, chưa đọc chương liên quan.
- **Chứng minh:** các chứng minh do tác giả viết lại và tự kiểm; chưa có người phản biện.

## 12. Kết luận

Cận dưới là phát biểu về **mọi** thuật toán trong một mô hình. Chọn kỹ thuật theo cấu trúc bài toán: đếm kết quả khi đầu ra phong phú, đối thủ khi cần từng cặp thông tin cụ thể, quy giảm khi đã có bài khó, giao tiếp khi nút thắt là bộ nhớ.

## Tài liệu tham khảo

- [arora2009] S. Arora, B. Barak. *Computational Complexity: A Modern Approach*. Cambridge University Press, 2009. <https://doi.org/10.1017/CBO9780511804090>
- [benor1983] M. Ben-Or. Lower bounds for algebraic computation trees. *STOC 1983*, 80–86. <https://doi.org/10.1145/800061.808735>
- [clrs2022] T. H. Cormen, C. E. Leiserson, R. L. Rivest, C. Stein. *Introduction to Algorithms*, 4th ed. MIT Press, 2022. ISBN 9780262046305.
- [kushilevitz1997] E. Kushilevitz, N. Nisan. *Communication Complexity*. Cambridge University Press, 1997. ISBN 9780521560672.
- [pohl1972] I. Pohl. A sorting problem and its complexity. *Communications of the ACM* 15(6), 462–464, 1972. <https://doi.org/10.1145/361405.361423>
- [vassilevska2018] V. Vassilevska Williams. Fine-grained algorithms and complexity. *ICDT 2018*. <https://doi.org/10.4230/LIPIcs.ICDT.2018.1>
- [yao1979] A. C. Yao. Some complexity questions related to distributive computing. *STOC 1979*, 209–213.

Đọc thêm: giáo trình Arora–Barak [arora2009] có các chương về cây quyết định và độ phức tạp giao tiếp.
