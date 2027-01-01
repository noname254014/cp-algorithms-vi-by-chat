# Ngẫu nhiên hóa, kỳ vọng và đối kháng

**P39.04** · Bài tổng hợp kiến thức đã biết, không đề xuất thuật toán mới.
**Trạng thái:** bản nháp do AI (Claude) soạn; mã mẫu đã chạy kiểm thử; **chưa được người hay AI độc lập phản biện**.

## Tóm tắt

Thuật toán dùng đồng xu thường ngắn và nhanh. Đổi lại, bảo đảm của nó trở thành một phát biểu xác suất. Mỗi phát biểu như vậy cần trả lời hai câu hỏi: xác suất lấy trên cái gì, và bảo đảm đúng trước ai. Bài này phân biệt Las Vegas với Monte Carlo, kỳ vọng với xác suất cao. Sau đó là ba ví dụ có mã: kiểm tra tích ma trận, quicksort trước đối thủ thích nghi, và băm modulo $2^{64}$. Phần cuối dùng chiều dễ của nguyên lý Yao để chứng minh cận dưới cho thuật toán ngẫu nhiên. Giới hạn: không bàn xích Markov, thuật toán luồng dữ liệu hay cách xây bộ sinh số giả ngẫu nhiên.

## 1. Vấn đề

Cho ba ma trận $A, B, C$ cỡ $n \times n$. Cần biết $AB = C$ hay không. Cách tự nhiên là nhân $A$ với $B$ rồi so sánh. Nhân theo định nghĩa tốn $\Theta(n^3)$. Chỉ để *kiểm tra*, có cần tính cả tích không?

Nếu cho phép tung đồng xu và chấp nhận sai với xác suất nhỏ thì $O(n^2)$ là đủ (mục 4). Một câu trả lời như thế kéo theo ba câu hỏi của bài:

- **RQ1.** Xác suất trong một bảo đảm lấy trên cái gì, và nó bảo đảm tính đúng hay thời gian?
- **RQ2.** Bảo đảm đó đúng trước đối thủ nào?
- **RQ3.** Làm sao chứng minh rằng ngẫu nhiên không thể giúp quá một mức nào đó?

## 2. Mô hình và định nghĩa

Thuật toán ngẫu nhiên là thuật toán được đọc thêm một dãy bit ngẫu nhiên $r$. Khi đầu vào $x$ đã cố định, đáp án và thời gian chạy là hàm của $r$. Mọi xác suất và kỳ vọng trong bài lấy theo $r$, không theo $x$. Đây là chỗ khác với chi phí trung bình theo đầu vào (xem bảng ở [P39.03](../P39.03-amortized-analysis/article.md)). Giáo trình đầy đủ về chủ đề này là [motwani1995].

| Ký hiệu | Ý nghĩa |
|---|---|
| $n$ | kích thước đầu vào |
| $x$ | một đầu vào |
| $r$ | dãy bit ngẫu nhiên của thuật toán |
| $T(x, r)$ | thời gian, hoặc số phép so sánh, trên $x$ với bit $r$ |
| $H_n$ | số điều hòa $\sum_{i=1}^{n} 1/i$ |
| $\ln, \lg$ | logarit tự nhiên, logarit cơ số 2 |

Hai loại bảo đảm:

- **Las Vegas:** đáp án luôn đúng. Thời gian là biến ngẫu nhiên. Cận thường gặp là kỳ vọng trong trường hợp xấu nhất, $\max_x \mathbb E_r[T(x,r)] \le f(n)$.
- **Monte Carlo:** đáp án có thể sai, với xác suất không quá $\varepsilon$ cho **mọi** $x$. Thời gian thường bị chặn chắc chắn.

Với bài toán trả lời có/không, sai **một phía** nghĩa là một trong hai đáp án luôn đáng tin. Sai **hai phía** nghĩa là cả hai đáp án đều có thể sai.

**Xác suất cao.** Một cận đúng với xác suất cao nếu với mọi hằng số $c \ge 1$, nó đúng với xác suất ít nhất $1 - n^{-c}$. Hằng số trong cận được phép phụ thuộc $c$.

**Đối thủ** (đối kháng) là bên chọn đầu vào để làm thuật toán tệ nhất. Đối thủ **mù** chọn $x$ mà không biết $r$. Đối thủ **thích nghi** quan sát thuật toán đang chạy rồi mới quyết định phần còn lại của đầu vào. Phát biểu "$\max_x \mathbb E_r[T(x,r)] \le f(n)$" chỉ nói về đối thủ mù.

## 3. Đổi qua lại giữa các loại

**Las Vegas sang Monte Carlo.** Giả sử $\mathbb E[T] \le f(n)$. Chạy tối đa $k f(n)$ bước rồi bỏ cuộc. Theo bất đẳng thức Markov, $\Pr[T > k f(n)] \le 1/k$.

**Monte Carlo sang Las Vegas.** Cần thêm một bộ kiểm chứng đáp án. Giả sử mỗi lần chạy tốn thời gian $t$, sai với xác suất không quá $\varepsilon < 1$, và kiểm chứng tốn $v$. Lặp đến khi bộ kiểm chứng chấp nhận. Số vòng kỳ vọng không quá $1/(1-\varepsilon)$, nên thời gian kỳ vọng không quá $(t+v)/(1-\varepsilon)$. Không có bộ kiểm chứng thì cách này không dùng được.

**Khuếch đại một phía.** Chạy $k$ vòng độc lập. Một vòng đưa ra đáp án đáng tin là dừng. Nếu mỗi vòng sai với xác suất không quá $\varepsilon$ thì cả $k$ vòng sai với xác suất không quá $\varepsilon^k$.

**Khuếch đại hai phía.** Giả sử mỗi vòng đúng với xác suất ít nhất $2/3$. Chạy $k$ vòng độc lập và lấy đáp án đa số. Gọi $X$ là số vòng đúng, $\mathbb E[X] \ge 2k/3$. Đa số sai cần $X \le k/2$, tức là $X$ thấp hơn kỳ vọng ít nhất $k/6$. Bất đẳng thức Hoeffding [hoeffding1963] cho

$$\Pr[\text{đa số sai}] \le \exp\!\left(-\frac{2(k/6)^2}{k}\right) = e^{-k/18}.$$

Với $k = 100$, cận này khoảng $0{,}0039$.

## 4. Monte Carlo: kiểm tra tích ma trận

### 4.1. Cách tự nhiên và chỗ nó hỏng

Có thể chọn ngẫu nhiên vài ô $(i,j)$, tính $(AB)_{ij}$ trong $O(n)$ cho mỗi ô, rồi so với $C_{ij}$. Nhưng nếu $C$ chỉ sai đúng một ô thì $s$ lần chọn tìm ra nó với xác suất không quá $s/n^2$. Muốn bắt lỗi chắc tay phải xem phần lớn các ô, tức là lại tốn $\Theta(n^3)$.

Ý chính: thay vì xem từng ô, nhân cả hai vế với một vectơ ngẫu nhiên $r$. So $A(Br)$ với $Cr$ chỉ cần ba phép nhân ma trận với vectơ. Một ô sai bất kỳ có ít nhất một nửa cơ hội làm hai vectơ khác nhau.

### 4.2. Ví dụ nhỏ

$$A = \begin{pmatrix}1&2\\3&4\end{pmatrix},\quad B = \begin{pmatrix}5&6\\7&8\end{pmatrix},\quad C = \begin{pmatrix}19&22\\43&51\end{pmatrix}.$$

Tích đúng có ô cuối bằng $50$. Vậy $D = AB - C$ chỉ có một ô khác $0$ là $d_{22} = -1$.

| $r$ | $Dr$ | Kết quả |
|---|---|---|
| $(0,0)$ | $(0,0)$ | lọt |
| $(1,0)$ | $(0,0)$ | lọt |
| $(0,1)$ | $(0,-1)$ | phát hiện |
| $(1,1)$ | $(0,-1)$ | phát hiện |

Đúng một nửa số $r$ bỏ lọt lỗi.

### 4.3. Định lý

**Định lý 1** [freivalds1977]. Nếu $AB \ne C$ và $r$ lấy đều trong $\{0,1\}^n$ thì $\Pr[A(Br) = Cr] \le 1/2$.

**Chứng minh.** Đặt $D = AB - C \ne 0$ và chọn $i, j$ sao cho $d_{ij} \ne 0$. Cố định mọi $r_k$ với $k \ne j$. Khi đó $(Dr)_i = s + d_{ij} r_j$, trong đó $s$ đã cố định. Hai giá trị $r_j = 0$ và $r_j = 1$ cho $s$ và $s + d_{ij}$. Hai số này khác nhau vì $d_{ij} \ne 0$, nên nhiều nhất một số bằng $0$. Vậy với xác suất ít nhất $1/2$ ta có $(Dr)_i \ne 0$, tức là $Dr \ne 0$. $\blacksquare$

Chứng minh chỉ cộng và trừ, không chia. Vì vậy nó đúng trong mọi vành, kể cả số nguyên 64 bit không dấu (modulo $2^{64}$). Nếu tính modulo một số nguyên tố $p$ và lấy $r_j$ đều trong $[0,p)$ thì phương trình $s + d_{ij} r_j = 0$ có đúng một nghiệm, nên cận giảm còn $1/p$.

Thuật toán sai một phía: trả lời "khác" thì chắc chắn đúng. Chạy $k$ vòng độc lập thì xác suất bỏ lọt không quá $2^{-k}$, với thời gian $O(kn^2)$.

```cpp
#pragma once
#include <cstddef>
#include <cstdint>
#include <vector>

// Số học modulo 2^64: kiểu không dấu tự tràn.
using Matrix = std::vector<std::vector<std::uint64_t>>;

inline std::vector<std::uint64_t> times(const Matrix& m, const std::vector<std::uint64_t>& x) {
    std::vector<std::uint64_t> y(m.size(), 0);
    for (std::size_t i = 0; i < m.size(); ++i)
        for (std::size_t j = 0; j < x.size(); ++j) y[i] += m[i][j] * x[j];
    return y;
}

// Một vòng Freivalds cho ma trận vuông. false: chắc chắn A*B != C.
// true: có thể sai, với xác suất không quá 1/2.
template <class Rng>
bool freivalds_round(const Matrix& a, const Matrix& b, const Matrix& c, Rng& rng) {
    std::vector<std::uint64_t> r(c.size());
    for (auto& x : r) x = rng() & 1;
    return times(a, times(b, r)) == times(c, r);
}
```

## 5. Las Vegas: quicksort ngẫu nhiên

Quicksort luôn lấy phần tử cuối làm chốt tốn $\Theta(n^2)$ trên mảng đã sắp. Đầu vào đó rất hay gặp. Cách chữa: chọn chốt đều ngẫu nhiên trong đoạn đang xét. Đáp án vẫn luôn đúng, chỉ số phép so sánh là ngẫu nhiên.

```cpp
// Quicksort chọn chốt ngẫu nhiên đều, phân hoạch Lomuto. Các phần tử phải khác nhau đôi một.
template <class Less, class Rng>
void quick_sort(std::vector<int>& a, Less less, Rng& rng) {
    std::vector<std::pair<int, int>> todo{{0, static_cast<int>(a.size())}};  // các đoạn [lo, hi)
    while (!todo.empty()) {
        const auto [lo, hi] = todo.back();
        todo.pop_back();
        if (hi - lo < 2) continue;
        std::uniform_int_distribution<int> pick(lo, hi - 1);
        std::swap(a[pick(rng)], a[hi - 1]);
        int middle = lo;
        for (int i = lo; i < hi - 1; ++i)
            if (less(a[i], a[hi - 1])) std::swap(a[i], a[middle++]);
        std::swap(a[middle], a[hi - 1]);
        todo.push_back({lo, middle});
        todo.push_back({middle + 1, hi});
    }
}
```

**Định lý 2.** Với mọi đầu vào gồm $n$ phần tử khác nhau đôi một, số phép so sánh kỳ vọng đúng bằng $2(n+1)H_n - 4n$.

**Chứng minh.** Gọi $z_1 < z_2 < \dots < z_n$ là các phần tử theo thứ tự. Hai phần tử được so sánh nhiều nhất một lần, vì một bên phải là chốt và chốt bị loại sau lượt phân hoạch đó. Xét tập $Z_{ij} = \{z_i, \dots, z_j\}$. Chừng nào chưa phần tử nào của $Z_{ij}$ làm chốt, cả tập vẫn nằm chung một đoạn. Chốt đầu tiên rơi vào $Z_{ij}$ phân bố đều trên $Z_{ij}$, vì nó được chọn đều trên đoạn chứa cả tập. Hai phần tử $z_i$ và $z_j$ được so sánh khi và chỉ khi chốt đó là $z_i$ hoặc $z_j$. Vậy xác suất là $2/(j-i+1)$. Cộng theo mọi cặp, đặt $k = j - i + 1$:

$$\mathbb E[\text{số so sánh}] = \sum_{k=2}^{n} (n-k+1)\frac{2}{k} = 2(n+1)(H_n - 1) - 2(n-1) = 2(n+1)H_n - 4n. \qquad\blacksquare$$

Kiểm với $n = 3$: hai cặp kề nhau luôn được so sánh, cặp ngoài cùng được so sánh với xác suất $2/3$, tổng là $8/3$. Công thức cho $8 \cdot 11/6 - 12 = 8/3$.

Vì $H_n \le \ln n + 1$, kỳ vọng là $O(n \log n)$ cho mọi đầu vào, kể cả mảng đã sắp.

**Giả thiết "khác nhau đôi một" không bỏ được.** Nếu mọi phần tử bằng nhau, phân hoạch trên đặt tất cả về một phía. Khi đó mọi hạt giống đều tốn đúng $n(n-1)/2$ phép so sánh. Cách chữa là phân hoạch ba phần: nhỏ hơn, bằng và lớn hơn chốt.

## 6. Từ kỳ vọng đến xác suất cao

Kỳ vọng là trung bình trên các lần tung. Nó không hứa nhiều cho một lần chạy: bất đẳng thức Markov chỉ cho $\Pr[T > k\,\mathbb E T] \le 1/k$. Với quicksort có thể chứng minh mạnh hơn nhiều.

**Định lý 3.** Với mọi $c \ge 1$ có hằng số $a$ sao cho, với xác suất ít nhất $1 - n^{-c}$, quicksort ngẫu nhiên tốn không quá $a\,n \ln n$ phép so sánh ($n \ge 2$, các phần tử khác nhau đôi một).

**Chứng minh.** Tính mỗi phép so sánh cho phần tử không phải chốt. Gọi $d(x)$ là số lần đoạn chứa $x$ bị phân hoạch. Tổng số phép so sánh không quá $\sum_x d(x)$.

Cố định $x$ và xét một lượt phân hoạch đoạn dài $m \ge 2$ chứa $x$. Gọi lượt đó là **tốt** nếu sau đó đoạn chứa $x$ dài không quá $3m/4$, hoặc $x$ làm chốt. Gọi $\rho$ là hạng của chốt trong đoạn. Nếu $m/4 \le \rho \le 3m/4 + 1$ thì cả hai phía đều dài không quá $3m/4$. Trong $\{1, \dots, m\}$ có ít nhất $m/2$ hạng như vậy. Vậy xác suất tốt ít nhất $1/2$, bất kể các lượt trước ra sao.

Sau $L = \lceil \log_{4/3} n \rceil$ lượt tốt, đoạn chứa $x$ dài không quá $1$ và không bị phân hoạch nữa. Do đó $d(x) > t$ buộc $t$ lượt đầu có ít hơn $L$ lượt tốt. Số lượt tốt trong $t$ lượt đó không nhỏ hơn, theo phân phối, số mặt ngửa trong $t$ lần tung đồng xu cân. Bất đẳng thức Hoeffding [hoeffding1963] cho, khi $t \ge 2L$:

$$\Pr[d(x) > t] \le \exp\!\left(-\frac{2(t/2 - L)^2}{t}\right).$$

Lấy $t = \lceil a' \ln n \rceil$. Vì $L$ chỉ cỡ $\ln n / \ln(4/3)$, số mũ xấp xỉ $a' \ln n / 2$ khi $a'$ lớn. Chọn $a'$ đủ lớn theo $c$ để vế phải không quá $n^{-(c+1)}$. Lấy cận hợp trên $n$ phần tử: xác suất có phần tử nào đó với $d(x) > t$ không quá $n^{-c}$. Ngoài biến cố đó, tổng số phép so sánh không quá $nt$. $\blacksquare$

Hằng số suy từ chứng minh này rất lỏng. Test đo số phép so sánh với $n = 1000$ và 4000 hạt giống:

| Đầu vào | Ít nhất | Trung bình | Nhiều nhất | Công thức kỳ vọng |
|---|---|---|---|---|
| đã sắp | 9 485 | 10 994 | 14 196 | 10 986 |
| đã xáo | 9 570 | 10 977 | 13 775 | 10 986 |

Lần xấu nhất quan sát được chỉ hơn trung bình khoảng $30\%$. Đây là số đo minh họa, không phải một cận.

## 7. Đối thủ thích nghi

Định lý 2 và 3 cố định đầu vào **trước** khi tung đồng xu. Nếu giá trị của các phần tử được quyết định **trong lúc** thuật toán chạy thì sao? McIlroy đưa ra một đối thủ như thế, viết dưới dạng hàm so sánh [mcilroy1999].

Đối thủ không gán giá trị trước. Phần tử chưa có giá trị gọi là "khí", và khí lớn hơn mọi giá trị đã cố định. Khi hai phần tử khí bị so sánh, đối thủ cố định một trong hai bằng giá trị nhỏ nhất còn lại. Để chọn bên nào, nó nhớ một **ứng viên chốt**: phần tử khí còn lại sau phép so sánh gần nhất có dính đến khí. Nếu vế trái là ứng viên thì cố định vế trái, nếu không thì cố định vế phải. Chốt tham gia mọi phép so sánh của lượt phân hoạch, nên nó sớm bị cố định ở giá trị nhỏ. Mọi phần tử khí còn lại lớn hơn nó, và lượt phân hoạch chỉ tách được rất ít phần tử.

Các câu trả lời luôn nhất quán. Giá trị đã cố định không đổi, và phần tử cố định sau luôn lớn hơn phần tử cố định trước. Khi thuật toán kết thúc, gán cho các phần tử khí còn lại những giá trị lớn hơn nữa. Ta được một mảng cố định khớp với mọi câu đã trả lời. McIlroy nêu rằng kỹ thuật này dùng được cho mọi cài đặt quicksort thỏa vài giả thiết nhẹ, kể cả cài đặt chọn chốt ngẫu nhiên [mcilroy1999].

```cpp
// Đối thủ thích nghi theo McIlroy (1999): chỉ định giá trị khi bị so sánh.
// Phần tử chưa có giá trị là "khí", lớn hơn mọi giá trị đã cố định.
class KillerAdversary {
public:
    explicit KillerAdversary(int n) : value_(n, n) {}

    bool less(int x, int y) {
        ++comparisons_;
        if (is_gas(x) && is_gas(y)) freeze(x == candidate_ ? x : y);
        if (is_gas(x)) candidate_ = x;  // phần tử khí vừa sống sót: có thể là chốt
        else if (is_gas(y)) candidate_ = y;
        return value_[x] < value_[y];
    }
    // Một mảng cố định khớp với mọi câu đã trả lời.
    std::vector<int> values() const {
        std::vector<int> result = value_;
        int next = solid_;
        for (int& v : result)
            if (v == gas()) v = next++;
        return result;
    }
    long long comparisons() const { return comparisons_; }

private:
    int gas() const { return static_cast<int>(value_.size()); }
    bool is_gas(int i) const { return value_[i] == gas(); }
    void freeze(int i) { value_[i] = solid_++; }
    std::vector<int> value_;
    int solid_ = 0, candidate_ = 0;
    long long comparisons_ = 0;
};
```

Test cho `quick_sort` với hạt giống 1 chạy trước đối thủ, lấy mảng thu được, rồi sắp lại mảng đó:

| $n$ | Trước đối thủ | Chạy lại, cùng hạt giống | Hạt giống khác, trung bình 20 lần | $2(n+1)H_n - 4n$ |
|---|---|---|---|---|
| 1 000 | 498 502 | 498 502 | 10 989 | 10 986 |
| 4 000 | 7 994 002 | 7 994 002 | 54 503 | 54 989 |
| 16 000 | 127 976 002 | 127 976 002 | 273 173 | 264 263 |

Bảng cho thấy hai điều:

- Định lý 2 không bị vi phạm. Mảng thu được được dựng để xấu cho hạt giống 1. Với hạt giống chọn độc lập, số phép so sánh quay về gần kỳ vọng.
- Hạt giống cố định hoặc đoán được thì không còn bảo vệ. Kẻ tấn công có thể chạy đối thủ trên máy của họ với đúng chương trình và hạt giống đó, rồi gửi mảng thu được.

Trong thuật toán trực tuyến, dữ liệu đến dần và phải quyết định ngay. Ở đó Ben-David và cộng sự phân ba loại đối thủ: mù, thích nghi trực tuyến và thích nghi ngoại tuyến [bendavid1994]. Trước loại mạnh nhất, là loại ngoại tuyến, ngẫu nhiên không giúp gì. Nếu có thuật toán ngẫu nhiên $c$-cạnh tranh trước nó thì cũng có thuật toán tất định $c$-cạnh tranh. Ở đây $c$-cạnh tranh nghĩa là chi phí không quá $c$ lần lời giải tối ưu biết trước toàn bộ dữ liệu, sai khác một hằng số cộng.

## 8. Băm đa thức trước đối thủ

Băm một xâu $s$ độ dài $n$ bằng $h_B(s) = \sum_{i=0}^{n-1} s_i B^i \bmod M$ (xem [băm xâu](../../src/string/string-hashing.md)). Chọn $M = 2^{64}$ rất tiện vì số không dấu 64 bit tự tràn. Bài băm xâu khuyên đừng làm vậy. Phần này chứng minh vì sao.

### 8.1. Xâu Thue-Morse

Đặt $T_0 = \texttt{a}$ và $T_{k+1} = T_k\,\overline{T_k}$, trong đó $\overline{T_k}$ đổi `a` thành `b` và ngược lại. Bốn xâu đầu là `a`, `ab`, `abba`, `abbabaab`. Gọi $D_k = h_B(T_k) - h_B(\overline{T_k})$. Với $k = 1$ và $k = 2$:

$$D_1 = (\texttt a - \texttt b)(1 - B),\qquad D_2 = (\texttt a - \texttt b)(1 - B)(1 - B^2).$$

**Định lý 4.** $D_k = (\texttt a - \texttt b)\prod_{i=0}^{k-1}\left(1 - B^{2^i}\right)$.

**Chứng minh.** Trong $T_{k+1}$, xâu $\overline{T_k}$ đứng sau $T_k$, lệch $2^k$ vị trí. Xâu đảo của $T_{k+1}$ đặt hai nửa theo thứ tự ngược lại. Vậy $D_{k+1} = D_k - B^{2^k} D_k = (1 - B^{2^k}) D_k$. $\blacksquare$

**Hệ quả.** Với $M = 2^{64}$ và mọi $B$ lẻ, hai xâu $T_{10}$ và $\overline{T_{10}}$, dài $1024$, có cùng giá trị băm.

**Chứng minh.** Ký hiệu $v_2(m)$ là số mũ lớn nhất của $2$ chia hết $m$. Vì $B$ lẻ nên $v_2(1 - B) \ge 1$. Với $i \ge 1$ ta có $v_2(B^{2^i} - 1) \ge i + 2$. Trường hợp $i=1$: $B^2 - 1 = (B-1)(B+1)$ là tích hai số chẵn liên tiếp nên chia hết cho $8$. Bước quy nạp: $B^{2^{i+1}} - 1 = (B^{2^i}-1)(B^{2^i}+1)$ và thừa số sau chẵn. Cộng các số mũ:

$$v_2(D_{10}) \ge 1 + \sum_{i=1}^{9} (i+2) = 64. \qquad\blacksquare$$

Độ dài $512$ chưa đủ. Với $B = 3$, mỗi bất đẳng thức trên là đẳng thức và $v_2(D_9) = 53$, nên $T_9$ và $\overline{T_9}$ không va chạm.

Với $B$ chẵn thì còn dễ hơn. Khi đó $B^{64} \equiv 0 \pmod{2^{64}}$, nên mọi ký tự từ vị trí $64$ trở đi không ảnh hưởng đến giá trị băm.

Vậy cơ số nào cũng hỏng, và một cặp xâu phá được mọi cơ số lẻ cùng lúc. Chọn $B$ ngẫu nhiên không cứu được $M = 2^{64}$. Cách dựng này đã được biết trong cộng đồng lập trình thi đấu [zlobober].

### 8.2. Modulo nguyên tố với cơ số ngẫu nhiên

**Định lý 5.** Cho $p$ nguyên tố, $B$ lấy đều trong $[0,p)$, và hai xâu khác nhau $s, u$ dài không quá $n$, mã mỗi ký tự nằm trong $[1,p)$. Khi đó $\Pr[h_B(s) = h_B(u)] \le (n-1)/p$.

**Chứng minh.** Hiệu $h_B(s) - h_B(u)$ là một đa thức theo $B$ bậc không quá $n-1$. Đa thức này khác $0$ vì hai xâu khác nhau và không ký tự nào có mã $0$. Trên trường $\mathbb F_p$, đa thức khác $0$ bậc $d$ có nhiều nhất $d$ nghiệm. $\blacksquare$

Với $p = 2^{61} - 1$ và $n = 10^6$, cận này khoảng $4{,}3 \cdot 10^{-13}$ cho một cặp xâu. Nếu so sánh $q$ xâu đôi một thì nhân thêm số cặp $q(q-1)/2$. Bảo đảm chỉ đúng khi hai xâu được chọn mà không biết $B$.

```cpp
#pragma once
#include <cstdint>
#include <string>

// Chuỗi Thue-Morse độ dài 2^k trên hai ký tự.
inline std::string thue_morse(int k, char zero, char one) {
    std::string s(1, zero);
    for (int i = 0; i < k; ++i) {
        std::string flipped = s;
        for (char& c : flipped) c = c == zero ? one : zero;
        s += flipped;
    }
    return s;
}

// sum s[i] * base^i modulo 2^64 (tràn số không dấu).
inline std::uint64_t hash64(const std::string& s, std::uint64_t base) {
    std::uint64_t h = 0, power = 1;
    for (unsigned char c : s) {
        h += c * power;
        power *= base;
    }
    return h;
}

inline constexpr std::uint64_t kMersenne61 = (std::uint64_t{1} << 61) - 1;

// Cùng đa thức nhưng modulo số nguyên tố 2^61 - 1. Cần __int128 của GCC/Clang.
inline std::uint64_t hash61(const std::string& s, std::uint64_t base) {
    std::uint64_t h = 0, power = 1;
    for (unsigned char c : s) {
        h = static_cast<std::uint64_t>((h + static_cast<unsigned __int128>(c) * power) % kMersenne61);
        power = static_cast<std::uint64_t>(static_cast<unsigned __int128>(power) * base % kMersenne61);
    }
    return h;
}
```

Ý tưởng chọn hàm băm ngẫu nhiên được tổng quát thành **băm phổ dụng**. Lấy một họ hàm băm vào $b$ ô sao cho hai khóa khác nhau bất kỳ va chạm với xác suất không quá $1/b$ [carter1979]. Nếu hàm băm tất định và công khai, người gửi dữ liệu có thể chọn các khóa cùng rơi vào một ô. Bảng băm khi đó chạy như danh sách liên kết. Crosby và Wallach đã trình diễn tấn công từ chối dịch vụ kiểu này trên Perl, proxy Squid và hệ phát hiện xâm nhập Bro, và khuyến nghị dùng băm phổ dụng [crosby2003].

## 9. Cận dưới: nguyên lý Yao

Muốn chứng minh *không* thuật toán ngẫu nhiên nào nhanh hơn $f(n)$, ta không thể phân tích đồng xu của từng thuật toán. Nguyên lý Yao [yao1977] đổi vai: chọn một phân phối **đầu vào** khó, rồi chỉ phân tích thuật toán tất định.

Cho tập hữu hạn đầu vào $\mathcal X$ và tập hữu hạn $\mathcal A$ các thuật toán tất định luôn đúng, với chi phí $c(A,x) \ge 0$. Một thuật toán Las Vegas là một phân phối $P$ trên $\mathcal A$.

**Định lý 6** (chiều dễ). Với mọi $P$ và mọi phân phối $Q$ trên $\mathcal X$:

$$\max_{x \in \mathcal X} \mathbb E_{A \sim P}\, c(A,x) \;\ge\; \min_{A \in \mathcal A} \mathbb E_{x \sim Q}\, c(A,x).$$

**Chứng minh.** Giá trị lớn nhất không nhỏ hơn trung bình theo $Q$. Đổi thứ tự hai kỳ vọng. Trung bình theo $P$ không nhỏ hơn giá trị nhỏ nhất.

$$\max_x \mathbb E_A\, c \;\ge\; \mathbb E_x \mathbb E_A\, c \;=\; \mathbb E_A \mathbb E_x\, c \;\ge\; \min_A \mathbb E_x\, c. \qquad\blacksquare$$

**Ví dụ.** Một mảng $n$ ô có đúng một ô chứa $1$. Cần tìm ô đó. Chi phí là số ô phải đọc cho đến khi đọc được số $1$.

- **Cận trên.** Đọc theo một thứ tự ngẫu nhiên đều. Với mọi đầu vào, vị trí của ô chứa $1$ trong thứ tự đó đều trên $\{1,\dots,n\}$, nên kỳ vọng là $(n+1)/2$.
- **Cận dưới.** Lấy $Q$ đều trên $n$ vị trí. Một thuật toán tất định đọc theo một thứ tự cố định, vì trước khi gặp số $1$ mọi câu trả lời đều là $0$. Chi phí trung bình ít nhất là $(1 + 2 + \dots + n)/n = (n+1)/2$.

Hai cận khớp nhau. Thuật toán tất định cần $n$ lần đọc trong trường hợp xấu nhất. Vậy ở bài này ngẫu nhiên tiết kiệm được gần một nửa, và không hơn.

Với tập hữu hạn, định lý minimax của von Neumann còn cho hai vế bằng nhau khi tối ưu cả $P$ lẫn $Q$ [yao1977]. Bài này chỉ chứng minh và dùng chiều dễ.

## 10. Giới hạn và câu hỏi mở

- Mọi chứng minh giả sử bit ngẫu nhiên độc lập và đều. `std::mt19937` là bộ sinh giả ngẫu nhiên: cùng hạt giống cho cùng dãy, và nó không được thiết kế để chống kẻ quan sát đầu ra.
- Bảo đảm kỳ vọng không phải bảo đảm cho từng lần chạy.
- Mọi bài toán quyết định giải được bằng thuật toán ngẫu nhiên đa thức sai hai phía có giải được tất định trong thời gian đa thức không, tức là P = BPP? Câu hỏi này còn mở. Impagliazzo và Wigderson chứng minh P = BPP **nếu** trong E = DTIME$(2^{O(n)})$ có bài toán cần mạch cỡ $2^{\Omega(n)}$ [impagliazzo1997].

## 11. Kiểm chứng bằng chương trình

Tệp `tests/test_randomized.cpp` chạy với AddressSanitizer và UBSan:

| Phát biểu | Cách kiểm |
|---|---|
| Định lý 1 | $C = AB$ luôn được chấp nhận; với một ô sai, số vòng lọt nằm trong 9 400 – 10 600 trên 20 000 |
| Định lý 2 | trung bình 4000 hạt giống lệch công thức không quá $2\% + 0{,}05$, với $n = 2, 3, 10, 1000$ |
| Đối thủ | mảng thu được là hoán vị; chạy lại cho đúng số phép so sánh; số đó lớn hơn $n^2/8$ |
| Khóa trùng | đúng $n(n-1)/2$ với $n = 1000$ |
| Hệ quả Thue-Morse | mọi $B$ lẻ dưới 20 000 và 20 000 giá trị $B$ lẻ ngẫu nhiên; $T_9$ với $B=3$ không va chạm |
| Định lý 4 | đẳng thức modulo $2^{64}$ với $k \le 12$ |
| $B$ chẵn | hai xâu khác nhau ở ký tự thứ 65 cho cùng giá trị băm |
| Modulo $2^{61}-1$ | cặp $T_{10}$ không va chạm với 1000 cơ số ngẫu nhiên |

Số đếm ở mục 6 và 7 phụ thuộc cách thư viện chuẩn cài `std::uniform_int_distribution`. Chúng được đo với libstdc++ của g++ 13.3.0, và thư viện khác có thể cho số khác dù cùng hạt giống.

Test chỉ thử hữu hạn trường hợp. Định lý 3, 5 và 6 được chứng minh trong bài, không có test riêng cho phát biểu tổng quát.

## 12. Lỗi thường gặp

- Nói "trung bình" mà không nói trung bình theo đầu vào hay theo đồng xu.
- Để hạt giống cố định, hoặc khai báo `std::mt19937 rng;` không truyền hạt giống. Khi đó hạt giống luôn là 5489.
- "Khuếch đại" bằng cách chạy lại với cùng hạt giống. Các vòng khi đó không độc lập.
- Phân hoạch hai phần trên dữ liệu có nhiều khóa trùng.
- Dùng $M = 2^{64}$ cho băm đa thức.
- Cố định cơ số trong mã nguồn rồi vẫn coi $(n-1)/p$ là xác suất va chạm. Xác suất đó lấy theo $B$ ngẫu nhiên.

## 13. Kết luận

Một phát biểu xác suất chỉ có nghĩa khi nói rõ cái gì ngẫu nhiên và đối thủ biết gì. Freivalds và quicksort bảo đảm cho mọi đầu vào, miễn đầu vào không phụ thuộc đồng xu. Khi đầu vào phụ thuộc được, như với đối thủ của McIlroy, bảo đảm đó không áp dụng. Nguyên lý Yao là công cụ để chứng minh khi nào không thể làm tốt hơn.

## Tài liệu tham khảo

- [bendavid1994] S. Ben-David, A. Borodin, R. Karp, G. Tardos, A. Wigderson. On the power of randomization in on-line algorithms. *Algorithmica* 11(1), 2–14, 1994. <https://doi.org/10.1007/BF01294260>
- [carter1979] J. L. Carter, M. N. Wegman. Universal classes of hash functions. *Journal of Computer and System Sciences* 18(2), 143–154, 1979. <https://doi.org/10.1016/0022-0000(79)90044-8>
- [crosby2003] S. A. Crosby, D. S. Wallach. Denial of service via algorithmic complexity attacks. *12th USENIX Security Symposium*, 29–44, 2003. <https://www.usenix.org/conference/12th-usenix-security-symposium/denial-service-algorithmic-complexity-attacks>
- [freivalds1977] R. Freivalds. Probabilistic machines can use less running time. *IFIP Congress*, 1977.
- [hoeffding1963] W. Hoeffding. Probability inequalities for sums of bounded random variables. *Journal of the American Statistical Association* 58(301), 13–30, 1963. <https://doi.org/10.1080/01621459.1963.10500830>
- [impagliazzo1997] R. Impagliazzo, A. Wigderson. P = BPP if E requires exponential circuits: derandomizing the XOR lemma. *STOC*, 220–229, 1997. <https://doi.org/10.1145/258533.258590>
- [mcilroy1999] M. D. McIlroy. A killer adversary for quicksort. *Software: Practice and Experience* 29(4), 341–344, 1999. <https://www.cs.dartmouth.edu/~doug/mdmspe.pdf>
- [motwani1995] R. Motwani, P. Raghavan. *Randomized Algorithms*. Cambridge University Press, 1995. ISBN 9780521474658.
- [yao1977] A. C.-C. Yao. Probabilistic computations: toward a unified measure of complexity. *FOCS*, 222–227, 1977. <https://doi.org/10.1109/SFCS.1977.24>
- [zlobober] Zlobober. Anti-hash test. Bài blog trên Codeforces. <https://codeforces.com/blog/entry/4898>
