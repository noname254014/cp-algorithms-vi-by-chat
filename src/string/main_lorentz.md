---
tags:
  - Translated
e_maxx_link: string_tandems
---

# Tìm các đoạn lặp { #finding-repetitions }

Cho một xâu $s$ độ dài $n$.

Một **đoạn lặp** (repetition) là hai lần xuất hiện liên tiếp của một xâu.
Nói cách khác, một đoạn lặp được mô tả bằng một cặp chỉ số $i < j$ sao cho xâu con $s[i \dots j]$ gồm hai xâu giống hệt nhau viết liền nhau.

Bài toán đặt ra là **tìm mọi đoạn lặp** trong một xâu $s$ cho trước.
Hoặc bài toán đơn giản hơn: tìm **một** đoạn lặp **bất kỳ**, hay tìm đoạn lặp **dài nhất**.

Thuật toán mô tả ở đây được Main và Lorentz công bố năm 1982.

## Ví dụ { #example }

Xét các đoạn lặp trong xâu ví dụ sau:

$$acababaee$$

Xâu này chứa ba đoạn lặp sau:

- $s[2 \dots 5] = abab$
- $s[3 \dots 6] = baba$
- $s[7 \dots 8] = ee$

Một ví dụ khác:

$$abaaba$$

Ở đây chỉ có hai đoạn lặp

- $s[0 \dots 5] = abaaba$
- $s[2 \dots 3] = aa$

## Số lượng đoạn lặp { #number-of-repetitions }

Nói chung, một xâu độ dài $n$ có thể có đến $O(n^2)$ đoạn lặp.
Một ví dụ hiển nhiên là xâu gồm $n$ lần cùng một chữ cái, khi đó mọi xâu con độ dài chẵn đều là đoạn lặp.
Nói chung, mọi xâu tuần hoàn có chu kỳ ngắn đều chứa rất nhiều đoạn lặp.

Mặt khác, điều này không ngăn được việc tính số đoạn lặp trong $O(n \log n)$ thời gian, vì thuật toán có thể đưa ra các đoạn lặp ở dạng nén, mỗi lần một nhóm gồm nhiều đoạn.

Thậm chí có khái niệm mô tả các nhóm xâu con tuần hoàn bằng các bộ bốn.
Người ta đã chứng minh rằng số nhóm như vậy nhiều nhất là tuyến tính theo độ dài xâu.

Ngoài ra, đây là một số kết quả thú vị khác liên quan đến số đoạn lặp:

  - Số đoạn lặp nguyên thủy (những đoạn lặp mà mỗi nửa không phải là đoạn lặp) nhiều nhất là $O(n \log n)$.
  - Nếu mã hóa các đoạn lặp bằng các bộ số (gọi là bộ ba Crochemore) $(i,~ p,~ r)$ (trong đó $i$ là vị trí bắt đầu, $p$ là độ dài xâu con lặp lại, và $r$ là số lần lặp), thì mọi đoạn lặp có thể mô tả bằng $O(n \log n)$ bộ ba như vậy.
  - Các xâu Fibonacci, định nghĩa bởi
    
        \[\begin{align}
        t_0 &= a, \\\\
        t_1 &= b, \\\\
        t_i &= t_{i-1} + t_{i-2},
        \end{align}\]
    
    là các xâu tuần hoàn "mạnh".
    Số đoạn lặp trong xâu Fibonacci $f_i$, kể cả khi đã nén bằng bộ ba Crochemore, là $O(f_n \log f_n)$.
    Số đoạn lặp nguyên thủy cũng là $O(f_n \log f_n)$.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Ký hiệu trong bản gốc không thống nhất: ở đây $f_n$ nên hiểu là độ dài của xâu Fibonacci thứ $n$.
    <!-- /vi:them -->

## Thuật toán Main-Lorentz { #main-lorentz-algorithm }

Ý tưởng của thuật toán Main-Lorentz là **chia để trị**.

Nó chia xâu ban đầu thành hai nửa, rồi bằng hai lời gọi đệ quy tính số đoạn lặp nằm trọn trong mỗi nửa.
Sau đó đến phần khó.
Thuật toán tìm mọi đoạn lặp bắt đầu ở nửa đầu và kết thúc ở nửa sau (ta gọi chúng là các **đoạn lặp vắt ngang**, crossing repetitions).
Đây là phần cốt lõi của thuật toán Main-Lorentz, và ta sẽ bàn chi tiết ở đây.

Độ phức tạp của các thuật toán chia để trị đã được nghiên cứu kỹ.
[Định lý thợ](https://en.wikipedia.org/wiki/Master_theorem_(analysis_of_algorithms)) (master theorem) cho biết ta sẽ được thuật toán $O(n \log n)$ nếu tính được các đoạn lặp vắt ngang trong $O(n)$ thời gian.

### Tìm các đoạn lặp vắt ngang { #search-for-crossing-repetitions }

Vậy ta muốn tìm mọi đoạn lặp bắt đầu ở nửa đầu của xâu, gọi nửa này là $u$, và kết thúc ở nửa sau, gọi là $v$:

$$s = u + v$$

Độ dài của chúng xấp xỉ bằng độ dài của $s$ chia đôi.

Xét một đoạn lặp bất kỳ và nhìn vào ký tự ở giữa (chính xác hơn là ký tự đầu tiên của nửa thứ hai của đoạn lặp).
Tức là nếu đoạn lặp là xâu con $s[i \dots j]$ thì ký tự giữa là $(i + j + 1) / 2$.

Ta gọi một đoạn lặp là **trái** hay **phải** tùy theo ký tự này nằm trong xâu nào - trong xâu $u$ hay trong xâu $v$.
Nói cách khác, một đoạn lặp được gọi là trái nếu phần lớn của nó nằm trong $u$, ngược lại ta gọi nó là phải.

Bây giờ ta bàn cách tìm **mọi đoạn lặp trái**.
Việc tìm mọi đoạn lặp phải làm tương tự.

Ta ký hiệu độ dài của đoạn lặp trái là $2l$ (tức là mỗi nửa của đoạn lặp có độ dài $l$).
Xét ký tự đầu tiên của đoạn lặp rơi vào xâu $v$ (nó ở vị trí $|u|$ trong xâu $s$).
Ký tự này trùng với ký tự đứng trước nó $l$ vị trí, ta ký hiệu vị trí đó là $cntr$.

Ta sẽ cố định vị trí $cntr$ này, và **tìm mọi đoạn lặp tại vị trí** $cntr$ này.

Ví dụ:

$$c ~ \underset{cntr}{a} ~ c ~ | ~ a ~ d ~ a$$

Vạch thẳng đứng chia hai nửa.
Ở đây ta cố định vị trí $cntr = 1$, và tại vị trí này ta tìm được đoạn lặp $caca$.

Rõ ràng nếu cố định vị trí $cntr$ thì ta đồng thời cố định độ dài của các đoạn lặp có thể: $l = |u| - cntr$.
Một khi biết cách tìm các đoạn lặp này, ta sẽ duyệt mọi giá trị có thể của $cntr$ từ $0$ đến $|u|-1$, và tìm mọi đoạn lặp vắt ngang trái có độ dài $l = |u|,~ |u|-1,~ \dots, 1$.

### Tiêu chuẩn cho các đoạn lặp vắt ngang trái { #criterion-for-left-crossing-repetitions }

Bây giờ, làm sao tìm được mọi đoạn lặp như vậy với một $cntr$ đã cố định?
Lưu ý rằng vẫn có thể có nhiều đoạn lặp như thế.

Ta lại xem một hình minh họa, lần này cho đoạn lặp $abcabc$:

$$\overbrace{a}^{l_1} ~ \overbrace{\underset{cntr}{b} ~ c}^{l_2} ~ \overbrace{a}^{l_1} ~ | ~ \overbrace{b ~ c}^{l_2}$$

Ở đây ta ký hiệu độ dài hai phần của đoạn lặp là $l_1$ và $l_2$:
$l_1$ là độ dài của đoạn lặp tính đến vị trí $cntr-1$, còn $l_2$ là độ dài của đoạn lặp từ $cntr$ đến hết nửa của đoạn lặp.
Ta có $2l = l_1 + l_2 + l_1 + l_2$ là tổng độ dài của đoạn lặp.

Ta thiết lập các điều kiện **cần và đủ** cho một đoạn lặp như vậy tại vị trí $cntr$ có độ dài $2l = 2(l_1 + l_2) = 2(|u| - cntr)$:

- Gọi $k_1$ là số lớn nhất sao cho $k_1$ ký tự đầu tiên trước vị trí $cntr$ trùng với $k_1$ ký tự cuối của xâu $u$:
  
$$
u[cntr - k_1 \dots cntr - 1] = u[|u| - k_1 \dots |u| - 1]
$$
  
- Gọi $k_2$ là số lớn nhất sao cho $k_2$ ký tự bắt đầu tại vị trí $cntr$ trùng với $k_2$ ký tự đầu của xâu $v$:

$$  
  u[cntr \dots cntr + k_2 - 1] = v[0 \dots k_2 - 1]
$$
  
- Khi đó ta có một đoạn lặp đúng với mọi cặp $(l_1,~ l_2)$ thỏa

$$
  \begin{align}
  l_1 &\le k_1, \\\\
  l_2 &\le k_2. \\\\
  \end{align}
$$

Tóm lại:

- Ta cố định một vị trí $cntr$ cụ thể.
- Mọi đoạn lặp mà ta sẽ tìm bây giờ đều có độ dài $2l = 2(|u| - cntr)$.
  Có thể có nhiều đoạn lặp như vậy, chúng phụ thuộc vào các độ dài $l_1$ và $l_2 = l - l_1$.
- Ta tìm $k_1$ và $k_2$ như mô tả ở trên.
- Khi đó các đoạn lặp phù hợp là những đoạn mà độ dài hai phần $l_1$ và $l_2$ thỏa các điều kiện:

$$
  \begin{align}
  l_1 + l_2 &= l = |u| - cntr \\\\
  l_1 &\le k_1, \\\\
  l_2 &\le k_2. \\\\
  \end{align}
$$

Vì vậy phần còn lại duy nhất là làm sao tính nhanh các giá trị $k_1$ và $k_2$ cho mọi vị trí $cntr$.
May mắn là ta tính được chúng trong $O(1)$ bằng [hàm Z](../string/z-function.md):

- Ta có thể tìm giá trị $k_1$ cho mỗi vị trí bằng cách tính hàm Z của xâu $\overline{u}$ (tức là xâu $u$ đảo ngược).
  Khi đó giá trị $k_1$ ứng với một $cntr$ cụ thể bằng giá trị tương ứng trong mảng hàm Z.
- Để tính trước mọi giá trị $k_2$, ta tính hàm Z của xâu $v + \# + u$ (tức là xâu $u$ được nối với ký tự phân cách $\#$ và xâu $v$).
  Một lần nữa ta chỉ cần tra giá trị tương ứng trong hàm Z để được giá trị $k_2$.

  <!-- vi:them -->
  > **Ghi chú của người dịch:** Phần trong ngoặc ghi ngược thứ tự: đúng là ghép xâu $v$, ký tự $\#$, rồi đến xâu $u$.
  <!-- /vi:them -->

Như vậy là đủ để tìm mọi đoạn lặp vắt ngang trái.

### Các đoạn lặp vắt ngang phải { #right-crossing-repetitions }

Để tính các đoạn lặp vắt ngang phải ta làm tương tự:
ta định nghĩa tâm $cntr$ là ký tự tương ứng với ký tự cuối cùng của xâu $u$.

Khi đó độ dài $k_1$ được định nghĩa là số ký tự nhiều nhất trước vị trí $cntr$ (tính cả nó) trùng với các ký tự cuối của xâu $u$.
Và độ dài $k_2$ được định nghĩa là số ký tự nhiều nhất bắt đầu từ $cntr + 1$ trùng với các ký tự của xâu $v$.

Như vậy ta tìm được các giá trị $k_1$ và $k_2$ bằng cách tính hàm Z của các xâu $\overline{u} + \# + \overline{v}$ và $v$.

Sau đó ta tìm các đoạn lặp bằng cách xét mọi vị trí $cntr$, dùng cùng tiêu chuẩn như với các đoạn lặp vắt ngang trái.

### Cài đặt { #implementation }

Cài đặt thuật toán Main-Lorentz tìm mọi đoạn lặp dưới dạng các bộ bốn đặc biệt: $(cntr,~ l,~ k_1,~ k_2)$ trong $O(n \log n)$ thời gian.
Nếu chỉ muốn tìm số đoạn lặp trong một xâu, hoặc chỉ muốn tìm đoạn lặp dài nhất trong xâu, thì thông tin này là đủ và thời gian chạy vẫn là $O(n \log n)$.

Lưu ý rằng nếu muốn khai triển các bộ này để lấy vị trí bắt đầu và kết thúc của từng đoạn lặp thì thời gian chạy sẽ là $O(n^2)$ (hãy nhớ rằng có thể có $O(n^2)$ đoạn lặp).
Trong cài đặt này ta sẽ làm như vậy, và lưu mọi đoạn lặp tìm được vào một vector các cặp chỉ số đầu và cuối.

```{.cpp file=main_lorentz}
vector<int> z_function(string const& s) {
    int n = s.size();
    vector<int> z(n);
    for (int i = 1, l = 0, r = 0; i < n; i++) {
        if (i <= r)
            z[i] = min(r-i+1, z[i-l]);
        while (i + z[i] < n && s[z[i]] == s[i+z[i]])
            z[i]++;
        if (i + z[i] - 1 > r) {
            l = i;
            r = i + z[i] - 1;
        }
    }
    return z;
}

int get_z(vector<int> const& z, int i) {
    if (0 <= i && i < (int)z.size())
        return z[i];
    else
        return 0;
}

vector<pair<int, int>> repetitions;

void convert_to_repetitions(int shift, bool left, int cntr, int l, int k1, int k2) {
    for (int l1 = max(1, l - k2); l1 <= min(l, k1); l1++) {
        if (left && l1 == l) break;
        int l2 = l - l1;
        int pos = shift + (left ? cntr - l1 : cntr - l - l1 + 1);
        repetitions.emplace_back(pos, pos + 2*l - 1);
    }
}

void find_repetitions(string s, int shift = 0) {
    int n = s.size();
    if (n == 1)
        return;

    int nu = n / 2;
    int nv = n - nu;
    string u = s.substr(0, nu);
    string v = s.substr(nu);
    string ru(u.rbegin(), u.rend());
    string rv(v.rbegin(), v.rend());

    find_repetitions(u, shift);
    find_repetitions(v, shift + nu);

    vector<int> z1 = z_function(ru);
    vector<int> z2 = z_function(v + '#' + u);
    vector<int> z3 = z_function(ru + '#' + rv);
    vector<int> z4 = z_function(v);

    for (int cntr = 0; cntr < n; cntr++) {
        int l, k1, k2;
        if (cntr < nu) {
            l = nu - cntr;
            k1 = get_z(z1, nu - cntr);
            k2 = get_z(z2, nv + 1 + cntr);
        } else {
            l = cntr - nu + 1;
            k1 = get_z(z3, nu + 1 + nv - 1 - (cntr - nu));
            k2 = get_z(z4, (cntr - nu) + 1);
        }
        if (k1 + k2 >= l)
            convert_to_repetitions(shift, cntr < nu, cntr, l, k1, k2);
    }
}
```
