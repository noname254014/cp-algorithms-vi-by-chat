---
tags:
  - Translated
e_maxx_link: maximum_average_segment
---

# Tìm mảng con có tổng lớn nhất/nhỏ nhất { #search-the-subarray-with-the-maximumminimum-sum }

Ở đây, ta xét bài toán tìm một mảng con có tổng lớn nhất, cũng như một số biến thể của nó (bao gồm thuật toán giải bài toán này trực tuyến).

## Phát biểu bài toán { #problem-statement }

Cho một mảng các số $a[1 \ldots n]$. Yêu cầu tìm một mảng con $a[l \ldots r]$ có tổng lớn nhất:

$$ \max_{ 1 \le l \le r \le n } \sum_{i=l}^{r} a[i].$$

Ví dụ, nếu tất cả các số nguyên trong mảng $a[]$ đều không âm, thì đáp án sẽ là chính mảng đó.
Tuy nhiên, lời giải trở nên không tầm thường khi mảng có thể chứa cả số dương và số âm.

Rõ ràng bài toán tìm mảng con **nhỏ nhất** về bản chất là giống nhau, bạn chỉ cần đổi dấu của tất cả các số.

## Thuật toán 1 { #algorithm-1 }

Ở đây ta xét một thuật toán gần như hiển nhiên. (Tiếp theo, ta sẽ xem một thuật toán khác, hơi khó nghĩ ra hơn, nhưng cài đặt của nó còn ngắn hơn.)

### Mô tả thuật toán { #algorithm-description }

Thuật toán rất đơn giản.

Ta giới thiệu cho tiện **ký hiệu**: $s[i] = \sum_{j=1}^{i} a[j]$. Tức là, mảng $s[i]$ là mảng các tổng một phần của mảng $a[]$. Ngoài ra, đặt $s[0] = 0$.

Bây giờ ta lặp qua chỉ số $r = 1 \ldots n$, và học cách tìm nhanh chỉ số $l$ tối ưu cho mỗi giá trị $r$ hiện tại, mà tại đó tổng lớn nhất đạt được trên mảng con $[l, r]$.

Về mặt hình thức, điều này nghĩa là với $r$ hiện tại ta cần tìm một $l$ (không vượt quá $r$), sao cho giá trị của $s[r] - s[l-1]$ là lớn nhất. Sau một biến đổi đơn giản, ta có thể thấy rằng ta cần tìm trong mảng $s[]$ giá trị nhỏ nhất trên đoạn $[0, r-1]$.

Từ đây, ta thu ngay một lời giải: ta đơn giản lưu vị trí của giá trị nhỏ nhất hiện tại trong mảng $s[]$. Dùng giá trị nhỏ nhất này, ta tìm chỉ số tối ưu hiện tại $l$ trong $O(1)$, và khi di chuyển từ chỉ số $r$ hiện tại sang chỉ số tiếp theo, ta đơn giản cập nhật giá trị nhỏ nhất này.

Hiển nhiên, thuật toán này chạy trong $O(n)$ và là tối ưu tiệm cận.

### Cài đặt { #implementation }

Để cài đặt, ta thậm chí không cần lưu tường minh mảng các tổng một phần $s[]$ — ta chỉ cần phần tử hiện tại từ nó.

Cài đặt được đưa ra với mảng đánh chỉ số từ 0, không phải đánh số 1 như mô tả ở trên.

Trước tiên ta đưa ra lời giải tìm một đáp án số đơn giản mà không tìm chỉ số của đoạn mong muốn:

```cpp
int ans = a[0], sum = 0, min_sum = 0;

for (int r = 0; r < n; ++r) {
    sum += a[r];
    ans = max(ans, sum - min_sum);
    min_sum = min(min_sum, sum);
}
```

Bây giờ ta đưa ra phiên bản đầy đủ của lời giải, cũng tìm thêm các biên của đoạn mong muốn:

```cpp
int ans = a[0], ans_l = 0, ans_r = 0;
int sum = 0, min_sum = 0, min_pos = -1;

for (int r = 0; r < n; ++r) {
    sum += a[r];
    int cur = sum - min_sum;
    if (cur > ans) {
        ans = cur;
        ans_l = min_pos + 1;
        ans_r = r;
    }
    if (sum < min_sum) {
        min_sum = sum;
        min_pos = r;
    }
}
```

## Thuật toán 2 { #algorithm-2 }

Ở đây ta xét một thuật toán khác. Nó hơi khó hiểu hơn, nhưng thanh lịch hơn cái ở trên, và cài đặt của nó ngắn hơn một chút. Thuật toán này được Jay Kadane đề xuất vào năm 1984.

### Mô tả thuật toán { #algorithm-description_1 }

Bản thân thuật toán như sau. Ta duyệt qua mảng và tích lũy tổng một phần hiện tại vào một biến nào đó $s$. Nếu ở một điểm nào đó $s$ âm, ta chỉ đặt $s=0$. Người ta lập luận rằng giá trị lớn nhất trong số tất cả các giá trị mà biến $s$ được gán trong thuật toán sẽ là đáp án của bài toán.

**Chứng minh:**

Xét chỉ số đầu tiên khi tổng của $s$ trở nên âm. Điều này nghĩa là bắt đầu với một tổng một phần bằng 0, cuối cùng ta thu được một tổng một phần âm — vậy toàn bộ tiền tố của mảng này, cũng như bất kỳ hậu tố nào, đều có tổng âm. Vì vậy, mảng con này không bao giờ đóng góp vào tổng một phần của bất kỳ mảng con nào mà nó là tiền tố, và có thể đơn giản bị bỏ qua.

Tuy nhiên, điều này chưa đủ để chứng minh thuật toán. Trong thuật toán, ta thực sự bị giới hạn trong việc tìm đáp án chỉ trong các đoạn bắt đầu ngay sau những vị trí mà $s<0$ xảy ra.

Nhưng, thực tế, xét một đoạn $[l, r]$ tùy ý, và $l$ không ở một vị trí “tới hạn” như vậy (tức là $l > p+1$, trong đó $p$ là vị trí cuối cùng như vậy, mà $s<0$). Vì vị trí tới hạn cuối cùng nằm sớm hơn nghiêm ngặt so với $l-1$, hóa ra tổng của $a[p+1 \ldots l-1]$ là không âm. Điều này nghĩa là bằng cách di chuyển $l$ đến vị trí $p+1$, ta sẽ tăng đáp án hoặc, trong các trường hợp cực đoan, ta sẽ không thay đổi nó.

Một cách hay cách khác, hóa ra rằng khi tìm đáp án, bạn có thể giới hạn mình chỉ trong các đoạn bắt đầu ngay sau các vị trí mà $s<0$ xuất hiện. Điều này chứng minh rằng thuật toán là đúng.

### Cài đặt { #implementation_1 }

Như thuật toán 1, trước tiên ta đưa cài đặt đơn giản hóa chỉ tìm đáp án số mà không tìm các biên của đoạn mong muốn:

```cpp
int ans = a[0], sum = 0;

for (int r = 0; r < n; ++r) {
    sum += a[r];
    ans = max(ans, sum);
    sum = max(sum, 0);
}
```

Một lời giải đầy đủ, duy trì các chỉ số của các biên của đoạn tương ứng:

```cpp
int ans = a[0], ans_l = 0, ans_r = 0;
int sum = 0, minus_pos = -1;

for (int r = 0; r < n; ++r) {
    sum += a[r];
    if (sum > ans) {
        ans = sum;
        ans_l = minus_pos + 1;
        ans_r = r;
    }
    if (sum < 0) {
        sum = 0;
        minus_pos = r;
    }
}
```

## Các bài toán liên quan { #related-tasks }

### Tìm mảng con cực đại/cực tiểu có ràng buộc { #finding-the-maximumminimum-subarray-with-constraints }

Nếu điều kiện bài toán áp đặt các ràng buộc bổ sung lên đoạn $[l, r]$ mong muốn (ví dụ, rằng độ dài $r-l+1$ của đoạn phải nằm trong các giới hạn chỉ định), thì thuật toán đã mô tả có khả năng dễ dàng tổng quát hóa cho các trường hợp này — dù sao thì bài toán vẫn sẽ là tìm giá trị nhỏ nhất trong mảng $s[]$ với các ràng buộc bổ sung chỉ định.

### Trường hợp hai chiều của bài toán: tìm ma trận con lớn nhất/nhỏ nhất { #two-dimensional-case-of-the-problem-search-for-maximumminimum-submatrix }

Bài toán được mô tả trong bài viết này được tổng quát hóa tự nhiên sang các chiều lớn hơn. Ví dụ, trong trường hợp hai chiều, nó trở thành bài toán tìm một ma trận con $[l_1 \ldots r_1, l_2 \ldots r_2]$ của một ma trận cho trước, có tổng các số trong nó là lớn nhất.

Dùng lời giải cho trường hợp một chiều, dễ dàng thu được lời giải trong $O(n^3)$ cho trường hợp hai chiều:
ta lặp qua tất cả các giá trị có thể của $l_1$ và $r_1$, và tính các tổng từ $l_1$ đến $r_1$ trong mỗi hàng của ma trận. Bây giờ ta có bài toán một chiều tìm các chỉ số $l_2$ và $r_2$ trong mảng này, đã có thể được giải trong thời gian tuyến tính.

Các thuật toán **nhanh hơn** cho bài toán này đã được biết, nhưng chúng không nhanh hơn nhiều so với $O(n^3)$, và rất phức tạp (phức tạp đến mức, do hằng số ẩn, nhiều thuật toán trong số đó còn thua thuật toán đơn giản với mọi ràng buộc hợp lý). Hiện tại, thuật toán nhanh nhất đã biết chạy trong thời gian $O\left(n^3 \frac{ \log^3 \log n }{ \log^2 n} \right)$ (T. Chan 2007 "More algorithms for all-pairs shortest paths in weighted graphs")

Thuật toán của Chan này, cũng như nhiều kết quả khác trong lĩnh vực này, thực chất mô tả **phép nhân ma trận nhanh** (trong đó phép nhân ma trận nghĩa là phép nhân đã sửa đổi: dùng giá trị nhỏ nhất thay cho phép cộng, và dùng phép cộng thay cho phép nhân). Bài toán tìm ma trận con có tổng lớn nhất có thể được quy về bài toán tìm các đường đi ngắn nhất giữa tất cả các cặp đỉnh, và bài toán này, lần lượt, có thể được quy về phép nhân các ma trận như vậy.

### Tìm mảng con có trung bình lớn nhất/nhỏ nhất { #search-for-a-subarray-with-a-maximumminimum-average }

Bài toán này nằm trong việc tìm một đoạn $a[l, r]$ sao cho giá trị trung bình là lớn nhất:

$$ \max_{l \le r} \frac{ 1 }{ r-l+1 } \sum_{i=l}^{r} a[i].$$

Tất nhiên, nếu không có điều kiện nào khác áp đặt lên đoạn $[l, r]$ mong muốn, thì lời giải sẽ luôn là một đoạn có độ dài $1$ tại phần tử lớn nhất của mảng.
Bài toán chỉ có ý nghĩa, nếu có các ràng buộc bổ sung (ví dụ, độ dài của đoạn mong muốn bị chặn dưới).

Trong trường hợp này, ta áp dụng **kỹ thuật chuẩn** khi làm việc với các bài toán về giá trị trung bình: ta sẽ chọn giá trị trung bình lớn nhất mong muốn bằng **tìm kiếm nhị phân**.

Để làm điều này, ta cần học cách giải bài toán con sau: cho số $x$, và ta cần kiểm tra xem có mảng con nào của mảng $a[]$ (tất nhiên, thỏa mãn tất cả các ràng buộc bổ sung của bài toán), mà giá trị trung bình lớn hơn $x$.

Để giải bài toán con này, trừ $x$ khỏi mỗi phần tử của mảng $a[]$. Khi đó bài toán con của chúng ta thực chất trở thành bài toán này: có hay không các mảng con có tổng dương trong mảng này. Và ta đã biết cách giải bài toán này.

Vậy, ta thu được lời giải với tiệm cận $O(T(n) \log W)$, trong đó $W$ là độ chính xác yêu cầu, $T(n)$ là thời gian giải bài toán con cho mảng có độ dài $n$ (có thể thay đổi tùy theo các ràng buộc bổ sung cụ thể được áp đặt).

### Giải bài toán trực tuyến { #solving-the-online-problem }

Điều kiện bài toán như sau: cho một mảng $n$ số, và một số $L$. Có các truy vấn có dạng $(l,r)$, và để trả lời mỗi truy vấn, yêu cầu tìm một mảng con của đoạn $[l, r]$ có độ dài không nhỏ hơn $L$ với trung bình cộng tối đa có thể.

Thuật toán giải bài toán này khá phức tạp. KADR (Yaroslav Tverdokhleb) đã mô tả thuật toán của mình trên [diễn đàn Nga](http://e-maxx.ru/forum/viewtopic.php?id=410).
