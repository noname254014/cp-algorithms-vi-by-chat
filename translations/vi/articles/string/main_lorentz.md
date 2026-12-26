---
tags:
  - Translated
e_maxx_link: string_tandems
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/main_lorentz.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tìm kiếm sự lặp lại
Cho một chuỗi $s$ có độ dài $n$.
**repetition** là hai lần xuất hiện của một chuỗi liên tiếp.
Nói cách khác, sự lặp lại có thể được mô tả bằng một cặp chỉ số $i < j$ sao cho chuỗi con $s[i \dots j]$ bao gồm hai chuỗi giống hệt nhau được viết nối tiếp nhau.
Thử thách là **tìm tất cả các lần lặp lại** trong một chuỗi nhất định $s$.
Hoặc một nhiệm vụ đơn giản hóa: tìm sự lặp lại **any** hoặc tìm sự lặp lại **longest**.
Thuật toán được mô tả ở đây được Main và Lorentz xuất bản năm 1982.
## Ví dụ
Hãy xem xét sự lặp lại trong chuỗi ví dụ sau:
$$acababaee$$

Chuỗi chứa ba lần lặp lại sau:
- $s[2 \dots 5] = abab$
- $s[3 \dots 6] = baba$
- $s[7 \dots 8] = ee$
Một ví dụ khác:
$$abaaba$$

Ở đây chỉ có hai lần lặp lại
- $s[0 \dots 5] = abaaba$
- $s[2 \dots 3] = aa$
## Số lần lặp lại
Nói chung, có thể có tới số lần lặp lại $O(n^2)$ trong một chuỗi có độ dài $n$.
Một ví dụ rõ ràng là một chuỗi bao gồm $n$ nhân cùng một chữ cái, trong trường hợp này, bất kỳ chuỗi con nào có độ dài chẵn đều là một sự lặp lại.
Nói chung, bất kỳ chuỗi tuần hoàn nào có chu kỳ ngắn sẽ chứa nhiều lần lặp lại.
Mặt khác, thực tế này không ngăn cản việc tính toán số lần lặp lại trong thời gian $O(n \log n)$, bởi vì thuật toán có thể đưa ra các lần lặp lại ở dạng nén, theo nhóm gồm nhiều phần cùng một lúc.
Thậm chí còn có khái niệm mô tả các nhóm chuỗi con định kỳ với các bộ có kích thước bốn.
Người ta đã chứng minh rằng số lượng các nhóm như vậy là tuyến tính nhất đối với độ dài chuỗi.
Ngoài ra, đây là một số kết quả thú vị hơn liên quan đến số lần lặp lại:
  - Số lần lặp lại nguyên thủy (những phần có hai nửa không phải là lần lặp lại) tối đa là $O(n \log n)$.
  - Nếu chúng ta mã hóa các lần lặp lại bằng các bộ số (được gọi là bộ ba Crochemore) $(i,~ p,~ r)$ (trong đó $i$ là vị trí bắt đầu, $p$ là độ dài của chuỗi con lặp lại và $r$ là số lần lặp lại), thì tất cả các lần lặp lại có thể được mô tả bằng $O(n \log n)$ bộ ba như vậy.
Chuỗi   - Fibonacci, được định nghĩa là    
    \[\begin{align}
    t_0 &= a, \\\\
    t_1 &= b, \\\\
    t_i &= t_{i-1} + t_{i-2},
    \end{align}\]
    
mang tính định kỳ "mạnh mẽ".
    Số lần lặp lại trong chuỗi Fibonacci $f_i$, ngay cả khi được nén bằng bộ ba Crochemore, là $O(f_n \log f_n)$.
    Số lần lặp lại nguyên thủy cũng là $O(f_n \log f_n)$.
Thuật toán ## Main-Lorentz
Ý tưởng đằng sau thuật toán Main-Lorentz là **phân chia và chinh phục**.
Nó chia chuỗi ban đầu thành hai nửa và tính số lần lặp lại nằm hoàn toàn trong mỗi nửa bằng hai lệnh gọi đệ quy.
Sau đó đến phần khó khăn.
Thuật toán tìm tất cả các lần lặp lại bắt đầu ở nửa đầu và kết thúc ở nửa sau (mà chúng ta sẽ gọi là ** lặp lại chéo**).
Đây là phần thiết yếu của thuật toán Main-Lorentz và chúng ta sẽ thảo luận chi tiết về nó ở đây.
Sự phức tạp của thuật toán chia để trị đã được nghiên cứu kỹ lưỡng.
[Định lý chính](https://en.wikipedia.org/wiki/Master_theorem_(analysis_of_algorithms)) nói rằng chúng ta sẽ thu được thuật toán $O(n \log n)$, nếu chúng ta có thể tính toán số lần lặp chéo trong thời gian $O(n)$.
### Tìm kiếm lặp lại chéo
Vì vậy, chúng tôi muốn tìm tất cả các lần lặp lại bắt đầu ở nửa đầu của chuỗi, hãy gọi nó là $u$ và kết thúc ở nửa sau, hãy gọi nó là $v$:
$$s = u + v$$

Độ dài của chúng xấp xỉ bằng chiều dài của $s$ chia cho hai.
Hãy xem xét một sự lặp lại tùy ý và nhìn vào ký tự ở giữa (chính xác hơn là ký tự đầu tiên của nửa sau của sự lặp lại).
tức là nếu sự lặp lại là chuỗi con $s[i \dots j]$ thì ký tự ở giữa là $(i + j + 1) / 2$.
Chúng tôi gọi sự lặp lại là **left** hoặc **right** tùy thuộc vào chuỗi ký tự này nằm trong chuỗi nào - trong chuỗi $u$ hoặc trong chuỗi $v$.
Nói cách khác, một chuỗi được gọi là bên trái nếu phần lớn của nó nằm trong $u$, nếu không thì chúng ta gọi nó là bên phải.
Bây giờ chúng ta sẽ thảo luận cách tìm **tất cả các lần lặp lại còn lại**.
Việc tìm tất cả các lần lặp lại đúng có thể được thực hiện theo cách tương tự.
Chúng ta hãy biểu thị độ dài của lần lặp lại bên trái bằng $2l$ (tức là mỗi nửa lần lặp lại có độ dài $l$).
Xét ký tự đầu tiên của sự lặp lại rơi vào chuỗi $v$ (nó nằm ở vị trí $|u|$ trong chuỗi $s$).
Nó trùng với ký tự vị trí $l$ trước nó, hãy ký hiệu vị trí này là $cntr$.
Chúng tôi sẽ cố định vị trí này $cntr$ và **tìm kiếm tất cả các lần lặp lại ở vị trí này** $cntr$.
Ví dụ:
$$c ~ \underset{cntr}{a} ~ c ~ | ~ a ~ d ~ a$$

Các đường thẳng đứng chia hai nửa.
Ở đây chúng tôi đã cố định vị trí $cntr = 1$ và tại vị trí này, chúng tôi tìm thấy sự lặp lại $caca$.
Rõ ràng là nếu chúng ta cố định vị trí $cntr$, chúng ta sẽ đồng thời cố định độ dài của các lần lặp lại có thể có: $l = |u| - cntr$.
Khi chúng tôi biết cách tìm các phần lặp lại này, chúng tôi sẽ lặp lại tất cả các giá trị có thể có cho $cntr$ từ $0$ đến $|u|-1$ và tìm tất cả các phần lặp lại chéo bên trái có độ dài $l = |u|,~ |u|-1,~ \dots, 1$.
### Tiêu chí cho số lần lặp lại qua trái
Bây giờ, làm thế nào chúng ta có thể tìm thấy tất cả các lần lặp lại như vậy cho $cntr$ cố định?
Hãy nhớ rằng vẫn có thể có nhiều lần lặp lại như vậy.
Chúng ta hãy xem lại hình ảnh trực quan, lần này là sự lặp lại $abcabc$:
$$\overbrace{a}^{l_1} ~ \overbrace{\underset{cntr}{b} ~ c}^{l_2} ~ \overbrace{a}^{l_1} ~ | ~ \overbrace{b ~ c}^{l_2}$$

Ở đây chúng tôi biểu thị độ dài của hai phần lặp lại bằng $l_1$ và $l_2$:
$l_1$ là độ dài lặp lại đến vị trí $cntr-1$, và $l_2$ là độ dài lặp lại từ $cntr$ đến hết một nửa lần lặp.
Chúng ta có $2l = l_1 + l_2 + l_1 + l_2$ là tổng độ dài của lần lặp lại.
Chúng ta hãy tạo **các điều kiện cần và đủ** cho sự lặp lại như vậy tại vị trí $cntr$ có độ dài $2l = 2(l_1 + l_2) = 2(|u| - cntr)$:
- Cho $k_1$ là số lớn nhất sao cho các ký tự $k_1$ đầu tiên trước vị trí $cntr$ trùng với các ký tự $k_1$ cuối cùng trong chuỗi $u$:  
$$
u[cntr - k_1 \dots cntr - 1] = u[|u| - k_1 \dots |u| - 1]$$
  
- Cho $k_2$ là số lớn nhất sao cho các ký tự $k_2$ bắt đầu tại vị trí $cntr$ trùng với các ký tự $k_2$ đầu tiên trong chuỗi $v$:
$$  
u[cntr \dots cntr + k_2 - 1] = v[0 \dots k_2 - 1]$$
  
- Sau đó, chúng tôi có sự lặp lại chính xác cho bất kỳ cặp $(l_1,~ l_2)$ nào với
$$
  \begin{align}
  l_1 &\le k_1, \\\\
  l_2 &\le k_2. \\\\
  \end{align}
$$

Để tóm tắt:
- Chúng tôi cố định một vị trí cụ thể $cntr$.
- Tất cả sự lặp lại mà chúng ta tìm thấy bây giờ đều có độ dài $2l = 2(|u| - cntr)$.
  Có thể có nhiều lần lặp lại như vậy, chúng phụ thuộc vào độ dài $l_1$ và $l_2 = l - l_1$.
- Chúng tôi tìm thấy $k_1$ và $k_2$ như mô tả ở trên.
- Sau đó, tất cả các lần lặp lại phù hợp là những lần lặp lại mà độ dài của các phần $l_1$ và $l_2$ thỏa mãn các điều kiện:
$$
  \begin{align}
  l_1 + l_2 &= l = |u| - cntr \\\\
  l_1 &\le k_1, \\\\
  l_2 &\le k_2. \\\\
  \end{align}
$$

Do đó, phần duy nhất còn lại là cách chúng ta có thể tính toán các giá trị $k_1$ và $k_2$ một cách nhanh chóng cho mọi vị trí $cntr$.
May mắn thay, chúng ta có thể tính toán chúng trong $O(1)$ bằng cách sử dụng [Z-function](../string/z-function.md):
- To có thể tìm giá trị $k_1$ cho từng vị trí bằng cách tính hàm Z cho chuỗi $\overline{u}$ (tức là chuỗi đảo ngược $u$).
  Khi đó giá trị $k_1$ cho một $cntr$ cụ thể sẽ bằng giá trị tương ứng của mảng hàm Z.
- Để tính toán trước tất cả các giá trị $k_2$, chúng tôi tính toán hàm Z cho chuỗi $v + \# + u$ (tức là chuỗi $u$ được nối với ký tự phân tách $\#$ và chuỗi $v$).
  Một lần nữa chúng ta chỉ cần tra giá trị tương ứng trong hàm Z để lấy giá trị $k_2$.
Vì vậy, điều này là đủ để tìm tất cả các lần lặp lại qua trái.
### Lặp đi lặp lại qua bên phải
Để tính toán các lần lặp chéo phù hợp, chúng tôi thực hiện tương tự:
chúng ta xác định trung tâm $cntr$ là ký tự tương ứng với ký tự cuối cùng trong chuỗi $u$.
Khi đó độ dài $k_1$ sẽ được xác định là số lượng ký tự lớn nhất trước vị trí $cntr$ (đã bao gồm) trùng với các ký tự cuối cùng của chuỗi $u$.
Và độ dài $k_2$ sẽ được xác định là số lượng ký tự lớn nhất bắt đầu từ $cntr + 1$ trùng với các ký tự của chuỗi $v$.
Vì vậy, chúng ta có thể tìm các giá trị $k_1$ và $k_2$ bằng cách tính hàm Z cho chuỗi $\overline{u} + \# + \overline{v}$ và $v$.
Sau đó, chúng ta có thể tìm thấy các lần lặp lại bằng cách xem xét tất cả các vị trí $cntr$ và sử dụng tiêu chí tương tự như chúng ta đã có cho các lần lặp lại vượt qua bên trái.
### Thực hiện
Việc triển khai thuật toán Main-Lorentz tìm thấy tất cả các lần lặp lại dưới dạng các bộ dữ liệu đặc biệt có kích thước 4: $(cntr,~ l,~ k_1,~ k_2)$ trong thời gian $O(n \log n)$.
Nếu bạn chỉ muốn tìm số lần lặp lại trong một chuỗi hoặc chỉ muốn tìm lần lặp lại dài nhất trong một chuỗi thì thông tin này là đủ và thời gian chạy vẫn sẽ là $O(n \log n)$.
Lưu ý rằng nếu bạn muốn mở rộng các bộ dữ liệu này để lấy vị trí bắt đầu và kết thúc của mỗi lần lặp lại thì thời gian chạy sẽ là $O(n^2)$ (hãy nhớ rằng có thể có các lần lặp lại $O(n^2)$).
Trong quá trình triển khai này, chúng tôi sẽ thực hiện như vậy và lưu trữ tất cả sự lặp lại tìm thấy trong một vectơ gồm các cặp chỉ số bắt đầu và kết thúc.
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
