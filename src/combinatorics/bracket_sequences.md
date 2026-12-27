---
tags:
  - Translated
e_maxx_link: bracket_sequences
---

# Dãy ngoặc cân bằng { #balanced-bracket-sequences }

**Dãy ngoặc cân bằng** là một chuỗi chỉ gồm các dấu ngoặc, sao cho dãy này, khi chèn một số số và các phép toán, tạo thành một biểu thức toán hợp lệ.
Về hình thức, ta có thể định nghĩa dãy ngoặc cân bằng như sau:

- $e$ (chuỗi rỗng) là một dãy ngoặc cân bằng.
- nếu $s$ là dãy ngoặc cân bằng, thì $(s)$ cũng là.
- nếu $s$ và $t$ là dãy ngoặc cân bằng, thì $s t$ cũng là.

Ví dụ $(())()$ là dãy ngoặc cân bằng, nhưng $())($ thì không.

Đương nhiên ta có thể định nghĩa các dãy ngoặc khác với nhiều loại ngoặc một cách tương tự.

Trong bài viết này ta bàn một số bài toán kinh điển liên quan đến dãy ngoặc cân bằng (để đơn giản ta sẽ chỉ gọi chúng là dãy): kiểm tra tính cân bằng, số lượng dãy, tìm dãy kế tiếp theo thứ tự từ điển, sinh tất cả các dãy có kích thước nhất định, tìm chỉ số của dãy, và sinh dãy thứ $k$.
Ta cũng sẽ bàn hai biến thể của các bài toán, phiên bản đơn giản hơn khi chỉ cho phép một loại ngoặc, và trường hợp khó hơn khi có nhiều loại.

## Kiểm tra tính cân bằng { #balance-validation }

Ta muốn kiểm tra một chuỗi cho trước có cân bằng hay không.

Trước tiên giả sử chỉ có một loại ngoặc.
Với trường hợp này tồn tại một thuật toán rất đơn giản.
Gọi $\text{depth}$ là số ngoặc mở hiện tại.
Ban đầu $\text{depth} = 0$.
Ta duyệt qua tất cả các ký tự của chuỗi; nếu ký tự ngoặc hiện tại là ngoặc mở, ta tăng $\text{depth}$, ngược lại ta giảm nó.
Nếu tại bất kỳ thời điểm nào biến $\text{depth}$ trở nên âm, hoặc ở cuối nó khác $0$, thì chuỗi không phải dãy cân bằng.
Ngược lại, chuỗi cân bằng.

Nếu có nhiều loại ngoặc, thuật toán cần thay đổi.
Thay vì bộ đếm $\text{depth}$, ta tạo một ngăn xếp, trong đó lưu tất cả các ngoặc mở mà ta gặp.
Nếu ký tự ngoặc hiện tại là ngoặc mở, ta đẩy nó lên ngăn xếp.
Nếu nó là ngoặc đóng, ta kiểm tra xem ngăn xếp có khác rỗng không, và phần tử đỉnh của ngăn xếp có cùng loại với ngoặc đóng hiện tại hay không.
Nếu cả hai điều kiện thỏa mãn, ta xóa ngoặc mở khỏi ngăn xếp.
Nếu tại bất kỳ thời điểm nào một trong hai điều kiện không thỏa mãn, hoặc ở cuối ngăn xếp không rỗng, thì chuỗi không cân bằng.
Ngược lại, chuỗi cân bằng.

## Số lượng dãy cân bằng { #number-of-balanced-sequences }

### Công thức { #formula }

Số dãy ngoặc cân bằng chỉ với một loại ngoặc có thể tính bằng [số Catalan](catalan-numbers.md).
Số dãy ngoặc cân bằng có độ dài $2n$ ($n$ cặp ngoặc) là:

$$\frac{1}{n+1} \binom{2n}{n}$$

Nếu ta cho phép $k$ loại ngoặc, thì mỗi cặp có thể thuộc bất kỳ loại nào trong $k$ loại (độc lập với các loại khác), do đó số dãy ngoặc cân bằng là:

$$\frac{1}{n+1} \binom{2n}{n} k^n$$

### Quy hoạch động { #dynamic-programming }

Mặt khác, các số này có thể tính bằng **quy hoạch động**.
Gọi $d[n]$ là số dãy ngoặc đúng có $n$ cặp ngoặc.
Lưu ý rằng ở vị trí đầu tiên luôn là ngoặc mở.
Và ở một chỗ nào đó phía sau là ngoặc đóng tương ứng của cặp đó.
Rõ ràng rằng bên trong cặp này là một dãy ngoặc cân bằng, và tương tự sau cặp này cũng là một dãy ngoặc cân bằng.
Vậy để tính $d[n]$, ta xem có bao nhiêu dãy ngoặc cân bằng gồm $i$ cặp ngoặc nằm bên trong cặp ngoặc đầu tiên này, và có bao nhiêu dãy cân bằng với $n-1-i$ cặp nằm sau cặp này.
Do đó công thức có dạng:

$$d[n] = \sum_{i=0}^{n-1} d[i] \cdot d[n-1-i]$$

Giá trị khởi đầu của công thức truy hồi này là $d[0] = 1$.

## Tìm dãy cân bằng kế tiếp theo thứ tự từ điển { #finding-the-lexicographical-next-balanced-sequence }

Ở đây ta chỉ xét trường hợp có một loại ngoặc hợp lệ.

Cho một dãy cân bằng, ta phải tìm dãy cân bằng kế tiếp (theo thứ tự từ điển).

Rõ ràng là ta phải tìm ngoặc mở ngoài cùng bên phải, mà ta có thể thay bằng ngoặc đóng mà không vi phạm điều kiện: số ngoặc đóng không vượt quá số ngoặc mở cho đến vị trí này.
Sau khi thay vị trí này, ta có thể điền phần còn lại của chuỗi bằng đoạn nhỏ nhất theo thứ tự từ điển: tức là trước hết càng nhiều ngoặc mở càng tốt, rồi điền các vị trí còn lại bằng ngoặc đóng.
Nói cách khác, ta cố gắng giữ nguyên tiền tố dài nhất có thể, và hậu tố được thay bằng hậu tố nhỏ nhất theo thứ tự từ điển.

Để tìm vị trí này, ta có thể duyệt các ký tự từ phải sang trái, và duy trì độ cân bằng $\text{depth}$ của ngoặc mở và đóng.
Khi gặp ngoặc mở, ta giảm $\text{depth}$, và khi gặp ngoặc đóng, ta tăng nó.
Nếu tại một điểm nào đó ta gặp ngoặc mở, và độ cân bằng sau khi xử lý ký hiệu này là dương, thì ta đã tìm được vị trí ngoài cùng bên phải có thể thay đổi.
Ta đổi ký hiệu, tính số ngoặc mở và đóng phải thêm vào phía bên phải, và sắp xếp chúng theo cách nhỏ nhất theo thứ tự từ điển.

Nếu không tìm được vị trí phù hợp, thì dãy này đã là lớn nhất có thể, và không có đáp án.

```{.cpp file=next_balanced_brackets_sequence}
bool next_balanced_sequence(string & s) {
    int n = s.size();
    int depth = 0;
    for (int i = n - 1; i >= 0; i--) {
        if (s[i] == '(')
            depth--;
        else
            depth++;

        if (s[i] == '(' && depth > 0) {
            depth--;
            int open = (n - i - 1 - depth) / 2;
            int close = n - i - 1 - open;
            string next = s.substr(0, i) + ')' + string(open, '(') + string(close, ')');
            s.swap(next);
            return true;
        }
    }
    return false;
}
```

Hàm này tính dãy ngoặc cân bằng kế tiếp trong thời gian $O(n)$, và trả về false nếu không có dãy kế tiếp.

## Tìm tất cả các dãy cân bằng { #finding-all-balanced-sequences }

Đôi khi cần tìm và xuất ra tất cả các dãy ngoặc cân bằng có độ dài $n$ cụ thể.

Để sinh chúng, ta có thể bắt đầu với dãy nhỏ nhất theo thứ tự từ điển $((\dots(())\dots))$, rồi tiếp tục tìm các dãy kế tiếp theo thứ tự từ điển bằng thuật toán mô tả ở phần trước.

Tuy nhiên, nếu độ dài dãy không quá lớn (ví dụ $n$ nhỏ hơn $12$), ta cũng có thể sinh tất cả các hoán vị một cách tiện lợi bằng hàm STL của C++ `next_permutation`, và kiểm tra từng cái xem có cân bằng không.

Chúng cũng có thể được sinh bằng các ý tưởng đã dùng để đếm tất cả các dãy bằng quy hoạch động.
Ta sẽ bàn các ý tưởng này trong hai mục tiếp theo.

## Chỉ số của dãy { #sequence-index }

Cho một dãy ngoặc cân bằng có $n$ cặp ngoặc.
Ta phải tìm chỉ số của nó trong danh sách sắp xếp theo thứ tự từ điển tất cả các dãy cân bằng có $n$ cặp ngoặc.

Hãy định nghĩa một mảng phụ $d[i][j]$, trong đó $i$ là độ dài của dãy ngoặc (bán cân bằng: mỗi ngoặc đóng có một ngoặc mở tương ứng, nhưng không phải mọi ngoặc mở đều nhất thiết có ngoặc đóng tương ứng), và $j$ là độ cân bằng hiện tại (hiệu giữa ngoặc mở và đóng).
$d[i][j]$ là số các dãy như vậy thỏa các tham số.
Ta sẽ tính các số này với chỉ một loại ngoặc.

Với giá trị khởi đầu $i = 0$, đáp án rõ ràng: $d[0][0] = 1$, và $d[0][j] = 0$ với $j > 0$.
Bây giờ xét $i > 0$, và ta nhìn ký tự cuối cùng trong dãy.
Nếu ký tự cuối là ngoặc mở $($, thì trạng thái trước đó là $(i-1, j-1)$; nếu nó là ngoặc đóng $)$, thì trạng thái trước là $(i-1, j+1)$.
Vậy ta có công thức đệ quy:

$$d[i][j] = d[i-1][j-1] + d[i-1][j+1]$$

Rõ ràng $d[i][j] = 0$ với $j$ âm.
Vậy ta có thể tính mảng này trong $O(n^2)$.

Bây giờ hãy sinh chỉ số cho một dãy cho trước.

Trước tiên giả sử chỉ có một loại ngoặc.
Ta sẽ dùng bộ đếm $\text{depth}$ cho biết hiện tại ta đang lồng nhau ở độ sâu nào, và duyệt qua các ký tự của dãy.
Nếu ký tự hiện tại $s[i]$ bằng $($, ta tăng $\text{depth}$.
Nếu ký tự hiện tại $s[i]$ bằng $)$, thì ta phải cộng $d[2n-i-1][\text{depth}+1]$ vào đáp án, tính đến tất cả các phần kết thúc khả dĩ bắt đầu bằng $($ (là các dãy nhỏ hơn theo thứ tự từ điển), rồi giảm $\text{depth}$.

Bây giờ giả sử có $k$ loại ngoặc khác nhau.

Như vậy, khi ta nhìn ký tự hiện tại $s[i]$ trước khi tính lại $\text{depth}$, ta phải duyệt qua tất cả các loại ngoặc nhỏ hơn ký tự hiện tại, và thử đặt loại ngoặc này vào vị trí hiện tại (nhận được độ cân bằng mới $\text{ndepth} = \text{depth} \pm 1$), rồi cộng số cách hoàn thành dãy (độ dài $2n-i-1$, độ cân bằng $ndepth$) vào đáp án:

$$d[2n - i - 1][\text{ndepth}] \cdot k^{\frac{2n - i - 1 - ndepth}{2}}$$

Công thức này có thể suy ra như sau:
Trước hết ta "quên" rằng có nhiều loại ngoặc, và chỉ lấy đáp án $d[2n - i - 1][\text{ndepth}]$.
Bây giờ ta xét đáp án sẽ thay đổi thế nào nếu ta có $k$ loại ngoặc.
Ta có $2n - i - 1$ vị trí chưa xác định, trong đó $\text{ndepth}$ đã được xác định trước do các ngoặc mở.
Nhưng tất cả các ngoặc khác ($(2n - i - 1 - \text{ndepth})/2$ cặp) có thể thuộc loại bất kỳ, do đó ta nhân số đó với lũy thừa $k$ tương ứng.

## Tìm dãy thứ $k$ { #finding-the-k-th-sequence data-toc-label="Tìm dãy thứ k" }

Gọi $n$ là số cặp ngoặc trong dãy.
Ta phải tìm dãy cân bằng thứ $k$ trong danh sách sắp xếp theo thứ tự từ điển tất cả các dãy cân bằng cho một $k$ cho trước.

Như ở phần trước, ta tính mảng phụ $d[i][j]$, số các dãy ngoặc bán cân bằng có độ dài $i$ với độ cân bằng $j$.

Trước tiên, ta bắt đầu với chỉ một loại ngoặc.

Ta sẽ duyệt qua các ký tự trong chuỗi muốn sinh.
Như ở bài toán trước, ta lưu bộ đếm $\text{depth}$, độ sâu lồng hiện tại.
Ở mỗi vị trí, ta phải quyết định đặt ngoặc mở hay ngoặc đóng. Để đặt ngoặc mở, $d[2n - i - 1][\text{depth}+1] \ge k$ phải đúng.
Nếu vậy, ta tăng bộ đếm $\text{depth}$, và chuyển sang ký tự tiếp theo.
Ngược lại, ta giảm $k$ đi $d[2n - i - 1][\text{depth}+1]$, đặt ngoặc đóng, và chuyển tiếp.

```{.cpp file=kth_balances_bracket}
string kth_balanced(int n, int k) {
    vector<vector<int>> d(2*n+1, vector<int>(n+1, 0));
    d[0][0] = 1;
    for (int i = 1; i <= 2*n; i++) {
        d[i][0] = d[i-1][1];
        for (int j = 1; j < n; j++)
            d[i][j] = d[i-1][j-1] + d[i-1][j+1];
        d[i][n] = d[i-1][n-1];
    }

    string ans;
    int depth = 0;
    for (int i = 0; i < 2*n; i++) {
        if (depth + 1 <= n && d[2*n-i-1][depth+1] >= k) {
            ans += '(';
            depth++;
        } else {
            ans += ')';
            if (depth + 1 <= n)
                k -= d[2*n-i-1][depth+1];
            depth--;
        }
    }
    return ans;
}
```

Bây giờ giả sử có $k$ loại ngoặc.
Lời giải sẽ chỉ khác một chút ở chỗ ta phải nhân giá trị $d[2n-i-1][\text{ndepth}]$ với $k^{(2n-i-1-\text{ndepth})/2}$ và tính đến việc có thể có các loại ngoặc khác nhau cho ký tự tiếp theo.

Dưới đây là một cài đặt dùng hai loại ngoặc: tròn và vuông:

```{.cpp file=kth_balances_bracket_multiple}
string kth_balanced2(int n, int k) {
    vector<vector<int>> d(2*n+1, vector<int>(n+1, 0));
    d[0][0] = 1;
    for (int i = 1; i <= 2*n; i++) {
        d[i][0] = d[i-1][1];
        for (int j = 1; j < n; j++)
            d[i][j] = d[i-1][j-1] + d[i-1][j+1];
        d[i][n] = d[i-1][n-1];
    }

    string ans;
    int shift, depth = 0;

    stack<char> st;
    for (int i = 0; i < 2*n; i++) {

        // '('
        shift = ((2*n-i-1-depth-1) / 2);
        if (shift >= 0 && depth + 1 <= n) {
            int cnt = d[2*n-i-1][depth+1] << shift;
            if (cnt >= k) {
                ans += '(';
                st.push('(');
                depth++;
                continue;
            }
            k -= cnt;
        }

        // ')'
        shift = ((2*n-i-1-depth+1) / 2);
        if (shift >= 0 && depth && st.top() == '(') {
            int cnt = d[2*n-i-1][depth-1] << shift;
            if (cnt >= k) {
                ans += ')';
                st.pop();
                depth--;
                continue;
            }
            k -= cnt;
        }
            
        // '['
        shift = ((2*n-i-1-depth-1) / 2);
        if (shift >= 0 && depth + 1 <= n) {
            int cnt = d[2*n-i-1][depth+1] << shift;
            if (cnt >= k) {
                ans += '[';
                st.push('[');
                depth++;
                continue;
            }
            k -= cnt;
        }

        // ']'
        ans += ']';
        st.pop();
        depth--;
    }
    return ans;
}
```
