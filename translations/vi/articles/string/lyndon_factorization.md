---
tags:
  - Translated
e_maxx_link: duval_algorithm
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/lyndon_factorization.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Xây hệ số Lyndon
## Xây hệ số Lyndon
Đầu tiên chúng ta hãy định nghĩa khái niệm phân tích nhân tử Lyndon.
Một chuỗi được gọi là **simple** (hoặc một từ Lyndon), nếu nó hoàn toàn là **nhỏ hơn** bất kỳ **suffixes** nào của nó.
Ví dụ về các chuỗi đơn giản là: $a$, $b$, $ab$, $aab$, $abb$, $ababb$, $abcd$.
Có thể chứng minh rằng một chuỗi là đơn giản, nếu và chỉ nếu nó hoàn toàn là **nhỏ hơn** tất cả các dịch chuyển tuần hoàn **** không tầm thường của nó.
Tiếp theo, giả sử có một chuỗi cho trước $s$.
**Lyndon phân tích ** của chuỗi $s$ là phân tích nhân tử $s = w_1 w_2 \dots w_k$, trong đó tất cả các chuỗi $w_i$ đều đơn giản và chúng có thứ tự không tăng $w_1 \ge w_2 \ge \dots \ge w_k$.
Có thể chỉ ra rằng đối với bất kỳ chuỗi nào, hệ số như vậy tồn tại và nó là duy nhất.
Thuật toán ## Duval
Thuật toán Duval xây dựng hệ số Lyndon trong thời gian $O(n)$ bằng cách sử dụng bộ nhớ bổ sung $O(1)$.
Đầu tiên chúng ta hãy giới thiệu một khái niệm khác:
một chuỗi $t$ được gọi là **pre-simple**, nếu nó có dạng $t = w w \dots w \overline{w}$, trong đó $w$ là một chuỗi đơn giản và $\overline{w}$ là tiền tố của $w$ (có thể trống).
Một chuỗi đơn giản cũng là một chuỗi tiền đơn giản.
Thuật toán Duval là tham lam.
Tại bất kỳ thời điểm nào trong quá trình thực thi, chuỗi $s$ thực tế sẽ được chia thành ba chuỗi $s = s_1 s_2 s_3$, trong đó hệ số Lyndon cho $s_1$ đã được tìm thấy và hoàn thiện, chuỗi $s_2$ là tiền đơn giản (và chúng tôi biết độ dài của chuỗi đơn giản trong đó) và $s_3$ hoàn toàn không bị ảnh hưởng.
Trong mỗi lần lặp, thuật toán Duval lấy ký tự đầu tiên của chuỗi $s_3$ và cố gắng nối nó vào chuỗi $s_2$.
$s_2$ không còn đơn giản nữa, khi đó hệ số Lyndon cho một phần nào đó của $s_2$ sẽ được biết đến và phần này sẽ chuyển sang $s_1$.
Hãy mô tả thuật toán chi tiết hơn.
Con trỏ $i$ sẽ luôn trỏ đến đầu chuỗi $s_2$.
Vòng lặp bên ngoài sẽ được thực thi miễn là $i < n$.
Bên trong vòng lặp, chúng tôi sử dụng hai con trỏ bổ sung, $j$ trỏ đến phần đầu của $s_3$ và $k$ trỏ đến ký tự hiện tại mà chúng tôi hiện đang so sánh.
Chúng tôi muốn thêm ký tự $s[j]$ vào chuỗi $s_2$, chuỗi này yêu cầu so sánh với ký tự $s[k]$.
Có thể có ba trường hợp khác nhau:
- $s[j] = s[k]$: nếu đúng như vậy thì việc thêm ký hiệu $s[j]$ vào $s_2$ không vi phạm tính đơn giản ban đầu của nó.
  Vì vậy, chúng tôi chỉ cần tăng các con trỏ $j$ và $k$.
- $s[j] > s[k]$: ở đây, chuỗi $s_2 + s[j]$ trở nên đơn giản.
  Chúng ta có thể tăng $j$ và đặt lại $k$ về phần đầu của $s_2$, để ký tự tiếp theo có thể được so sánh với phần đầu của từ đơn giản.
- $s[j] < s[k]$: chuỗi $s_2 + s[j]$ không còn đơn giản nữa.
  Do đó, chúng tôi sẽ chia chuỗi tiền đơn giản $s_2$ thành các chuỗi đơn giản và phần còn lại, có thể trống.
  Chuỗi đơn giản sẽ có độ dài $j - k$.
  Trong lần lặp tiếp theo, chúng tôi bắt đầu lại với $s_2$ còn lại.
### Thực hiện
Ở đây chúng tôi trình bày cách triển khai thuật toán Duval, thuật toán này sẽ trả về hệ số Lyndon mong muốn của một chuỗi cho trước $s$.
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

### Độ phức tạp
Hãy ước tính thời gian chạy của thuật toán này.
**outer while loop** không vượt quá số lần lặp $n$, vì ở cuối mỗi lần lặp, $i$ sẽ tăng lên.
Ngoài ra, vòng lặp while bên trong thứ hai chạy trong $O(n)$, vì nó chỉ đưa ra hệ số cuối cùng.
Vì vậy chúng ta chỉ quan tâm đến **first bên trong loop**.
Nó thực hiện bao nhiêu lần lặp trong trường hợp xấu nhất?
Dễ dàng nhận thấy những từ đơn giản mà chúng ta xác định được trong mỗi lần lặp của vòng lặp bên ngoài đều dài hơn những từ còn lại mà chúng ta so sánh bổ sung.
Do đó, tổng số dư sẽ nhỏ hơn $n$, có nghĩa là chúng tôi chỉ thực hiện tối đa các lần lặp $O(n)$ của vòng lặp while bên trong đầu tiên.
Trên thực tế, tổng số lần so sánh ký tự sẽ không vượt quá $4n - 3$.
## Tìm độ dịch chu kỳ nhỏ nhất
Giả sử có một chuỗi $s$.
Chúng tôi xây dựng hệ số Lyndon cho chuỗi $s + s$ (trong thời gian $O(n)$).
Chúng ta sẽ tìm một chuỗi đơn giản trong quá trình phân tích nhân tử, bắt đầu ở vị trí nhỏ hơn $n$ (tức là nó bắt đầu ở phiên bản đầu tiên của $s$) và kết thúc ở vị trí lớn hơn hoặc bằng $n$ (tức là trong phiên bản thứ hai) của $s$).
Người ta tuyên bố rằng vị trí bắt đầu của chuỗi đơn giản này sẽ là điểm bắt đầu của sự dịch chuyển theo chu kỳ nhỏ nhất mong muốn.
Điều này có thể được xác minh dễ dàng bằng cách sử dụng định nghĩa phân rã Lyndon.
Có thể dễ dàng tìm thấy phần đầu của khối đơn giản - chỉ cần nhớ con trỏ $i$ ở đầu mỗi lần lặp của vòng lặp bên ngoài, con trỏ này cho biết điểm bắt đầu của chuỗi tiền đơn giản hiện tại.
Vì vậy, chúng tôi nhận được việc thực hiện sau đây:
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

## Sự cố
- [UVA #719 - Hạt thủy tinh](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=660)