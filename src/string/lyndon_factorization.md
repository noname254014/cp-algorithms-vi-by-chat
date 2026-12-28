---
tags:
  - Translated
e_maxx_link: duval_algorithm
---

# Phân tích Lyndon { #lyndon-factorization }

## Phân tích Lyndon { #lyndon-factorization_1 }

Trước hết ta định nghĩa khái niệm phân tích Lyndon.

Một xâu được gọi là **đơn giản** (hay từ Lyndon) nếu nó **nhỏ hơn** hẳn mọi **hậu tố** không tầm thường của chính nó.
Ví dụ về các xâu đơn giản: $a$, $b$, $ab$, $aab$, $abb$, $ababb$, $abcd$.
Có thể chứng minh rằng một xâu là đơn giản khi và chỉ khi nó **nhỏ hơn** hẳn mọi **xâu dịch vòng** không tầm thường của nó.

Tiếp theo, cho một xâu $s$.
**Phân tích Lyndon** của xâu $s$ là một phép phân tích $s = w_1 w_2 \dots w_k$, trong đó mọi xâu $w_i$ đều đơn giản, và chúng được xếp theo thứ tự không tăng $w_1 \ge w_2 \ge \dots \ge w_k$.

Có thể chứng minh rằng với mọi xâu, phép phân tích như vậy tồn tại và duy nhất.

## Thuật toán Duval { #duval-algorithm }

Thuật toán Duval dựng phân tích Lyndon trong $O(n)$ thời gian và dùng $O(1)$ bộ nhớ phụ.

Trước hết ta đưa vào thêm một khái niệm:
xâu $t$ được gọi là **tiền đơn giản** (pre-simple) nếu nó có dạng $t = w w \dots w \overline{w}$, trong đó $w$ là một xâu đơn giản và $\overline{w}$ là một tiền tố của $w$ (có thể rỗng).
Một xâu đơn giản cũng là tiền đơn giản.

Thuật toán Duval là thuật toán tham lam.
Tại mọi thời điểm trong khi chạy, xâu $s$ thực chất được chia thành ba xâu $s = s_1 s_2 s_3$, trong đó phân tích Lyndon của $s_1$ đã được tìm và chốt xong, xâu $s_2$ là tiền đơn giản (và ta biết độ dài của xâu đơn giản trong nó), còn $s_3$ hoàn toàn chưa được đụng tới.
Ở mỗi lần lặp, thuật toán Duval lấy ký tự đầu tiên của xâu $s_3$ và thử nối nó vào xâu $s_2$.
Nếu $s_2$ không còn tiền đơn giản nữa thì phân tích Lyndon của một phần nào đó của $s_2$ đã được biết, và phần này được chuyển sang $s_1$.

Ta mô tả thuật toán chi tiết hơn.
Con trỏ $i$ luôn trỏ đến đầu xâu $s_2$.
Vòng lặp ngoài chạy chừng nào $i < n$.
Trong vòng lặp ta dùng thêm hai con trỏ: $j$ trỏ đến đầu $s_3$, và $k$ trỏ đến ký tự mà ta đang so sánh với.
Ta muốn thêm ký tự $s[j]$ vào xâu $s_2$, việc này cần so sánh với ký tự $s[k]$.
Có ba trường hợp:

- $s[j] = s[k]$: trong trường hợp này, thêm ký hiệu $s[j]$ vào $s_2$ không làm mất tính tiền đơn giản.
  Vì vậy ta chỉ việc tăng các con trỏ $j$ và $k$.
- $s[j] > s[k]$: khi đó xâu $s_2 + s[j]$ trở thành đơn giản.
  Ta có thể tăng $j$ và đặt lại $k$ về đầu $s_2$, để ký tự tiếp theo được so sánh với đầu của từ đơn giản.
- $s[j] < s[k]$: xâu $s_2 + s[j]$ không còn tiền đơn giản nữa.
  Do đó ta tách xâu tiền đơn giản $s_2$ thành các xâu đơn giản của nó và phần dư (có thể rỗng).
  Xâu đơn giản sẽ có độ dài $j - k$.
  Ở lần lặp tiếp theo, ta bắt đầu lại với phần $s_2$ còn lại.

### Cài đặt { #implementation }

Dưới đây là cài đặt của thuật toán Duval, trả về phân tích Lyndon cần tìm của một xâu $s$ cho trước.

```{.cpp file=duval_algorithm}
vector<string> duval(string const& s) {
    int n = s.size();
    int i = 0;
    vector<string> factorization;
    while (i < n) {
        int j = i + 1, k = i;
        while (j < n && s[k] <= s[j]) {
            if (s[k] < s[j])
                k = i;
            else
                k++;
            j++;
        }
        while (i <= k) {
            factorization.push_back(s.substr(i, j - k));
            i += j - k;
        }
    }
    return factorization;
}
```

### Độ phức tạp { #complexity }

Ta ước lượng thời gian chạy của thuật toán này.

**Vòng while ngoài** không quá $n$ lần lặp, vì cuối mỗi lần lặp $i$ đều tăng.
Vòng while trong thứ hai cũng chạy trong $O(n)$, vì nó chỉ xuất ra phép phân tích cuối cùng.

Vì vậy ta chỉ quan tâm đến **vòng while trong thứ nhất**.
Trong trường hợp xấu nhất nó thực hiện bao nhiêu lần lặp?
Dễ thấy các từ đơn giản mà ta xác định được ở mỗi lần lặp của vòng ngoài dài hơn phần dư mà ta đã so sánh thêm.
Do đó tổng các phần dư cũng nhỏ hơn $n$, nghĩa là ta chỉ thực hiện nhiều nhất $O(n)$ lần lặp của vòng while trong thứ nhất.
Thực tế, tổng số lần so sánh ký tự không vượt quá $4n - 3$.

## Tìm phép dịch vòng nhỏ nhất { #finding-the-smallest-cyclic-shift }

Cho một xâu $s$.
Ta dựng phân tích Lyndon cho xâu $s + s$ (trong $O(n)$ thời gian).
Ta sẽ tìm trong phép phân tích một xâu đơn giản bắt đầu tại vị trí nhỏ hơn $n$ (tức là bắt đầu trong bản $s$ thứ nhất) và kết thúc tại vị trí lớn hơn hoặc bằng $n$ (tức là trong bản $s$ thứ hai).
Người ta khẳng định rằng vị trí bắt đầu của xâu đơn giản này chính là điểm bắt đầu của xâu dịch vòng nhỏ nhất cần tìm.
Có thể dễ dàng kiểm chứng điều này bằng định nghĩa của phân tích Lyndon.

<!-- vi:them -->
> **Ghi chú của người dịch:** Nếu $s$ có chu kỳ (ví dụ $s = abab$) thì không có xâu đơn giản nào vắt qua vị trí $n$; khi đó lấy điểm bắt đầu của khối tiền đơn giản (các xâu đơn giản bằng nhau liên tiếp) vắt qua vị trí đó, đúng như cài đặt bên dưới làm.
<!-- /vi:them -->

Điểm bắt đầu của khối đơn giản tìm được dễ dàng - chỉ cần ghi nhớ con trỏ $i$ ở đầu mỗi lần lặp của vòng ngoài, con trỏ này chỉ đầu của xâu tiền đơn giản hiện tại.

Vậy ta được cài đặt sau:

```{.cpp file=smallest_cyclic_string}
string min_cyclic_string(string s) {
    s += s;
    int n = s.size();
    int i = 0, ans = 0;
    while (i < n / 2) {
        ans = i;
        int j = i + 1, k = i;
        while (j < n && s[k] <= s[j]) {
            if (s[k] < s[j])
                k = i;
            else
                k++;
            j++;
        }
        while (i <= k)
            i += j - k;
    }
    return s.substr(ans, n / 2);
}
```

## Bài tập { #problems }

- [UVA #719 - Glass Beads](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=660)
