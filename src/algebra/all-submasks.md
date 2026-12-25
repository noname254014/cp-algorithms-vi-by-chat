---
tags:
  - Translated
e_maxx_link: all_submasks
---

# Liệt kê submask { #submask-enumeration }

## Liệt kê tất cả submask của một mask cho trước { #enumerating-all-submasks-of-a-given-mask }

Cho một bitmask $m$, bạn muốn duyệt hiệu quả qua tất cả các submask của nó, tức các mask $s$ trong đó chỉ các bit đã có trong mask $m$ được bật.

Xét cài đặt của thuật toán này, dựa trên các mẹo với phép toán bit:

```cpp
int s = m;
while (s > 0) {
 ... you can use s ...
 s = (s-1) & m;
}
```

hoặc, dùng câu lệnh `for` gọn hơn:

```cpp
for (int s=m; s; s=(s-1)&m)
 ... you can use s ...
```

Trong cả hai biến thể của mã, submask bằng không sẽ không được xử lý. Ta có thể xử lý nó bên ngoài vòng lặp, hoặc dùng thiết kế kém thanh lịch hơn, ví dụ:

```cpp
for (int s=m; ; s=(s-1)&m) {
 ... you can use s ...
 if (s==0)  break;
}
```

Hãy xét tại sao đoạn mã trên duyệt tất cả submask của $m$, không lặp lại, và theo thứ tự giảm dần.

Giả sử ta có bitmask hiện tại $s$, và muốn chuyển sang bitmask tiếp theo. Bằng cách trừ mask $s$ đi một đơn vị, ta sẽ loại bỏ bit được bật ngoài cùng bên phải và tất cả các bit bên phải nó sẽ trở thành 1. Sau đó ta loại bỏ tất cả các bit 1 "thừa" không có trong mask $m$ và do đó không thể là một phần của submask. Ta thực hiện việc loại bỏ này bằng phép toán bitwise `(s-1) & m`. Kết quả là, ta "cắt" mask $s-1$ để xác định giá trị cao nhất mà nó có thể nhận, tức submask tiếp theo sau $s$ theo thứ tự giảm dần.

Như vậy, thuật toán này sinh tất cả submask của mask này theo thứ tự giảm dần, chỉ thực hiện hai phép toán mỗi lần lặp.

Một trường hợp đặc biệt là khi $s = 0$. Sau khi thực hiện $s-1$ ta được mask trong đó tất cả các bit được bật (biểu diễn bit của -1), và sau `(s-1) & m` ta sẽ có $s$ bằng $m$. Do đó, với mask $s = 0$ hãy cẩn thận — nếu vòng lặp không kết thúc ở không, thuật toán có thể rơi vào vòng lặp vô hạn.

## Duyệt qua tất cả mask cùng với các submask của chúng. Độ phức tạp $O(3^n)$ { #iterating-through-all-masks-with-their-submasks-complexity-o3n }

Trong nhiều bài toán, đặc biệt những bài dùng quy hoạch động bitmask, bạn muốn duyệt qua tất cả bitmask và với mỗi mask, duyệt qua tất cả submask của nó:

```cpp
for (int m=0; m<(1<<n); ++m)
	for (int s=m; s; s=(s-1)&m)
 ... s and m ...
```

Hãy chứng minh rằng vòng lặp trong sẽ thực hiện tổng cộng $O(3^n)$ lần lặp.

**Chứng minh thứ nhất**: Xét bit thứ $i$. Có đúng ba lựa chọn cho nó:

1. nó không được đưa vào mask $m$ (và do đó không được đưa vào submask $s$),
2. nó được đưa vào $m$, nhưng không được đưa vào $s$, hoặc
3. nó được đưa vào cả $m$ và $s$.

Vì có tổng cộng $n$ bit, sẽ có $3^n$ tổ hợp khác nhau.

**Chứng minh thứ hai**: Chú ý rằng nếu mask $m$ có $k$ bit được bật, thì nó sẽ có $2^k$ submask. Vì ta có tổng cộng $\binom{n}{k}$ mask với $k$ bit được bật (xem [hệ số nhị thức](../combinatorics/binomial-coefficients.md)), thì tổng số tổ hợp cho tất cả mask sẽ là:

$$\sum_{k=0}^n \binom{n}{k} \cdot 2^k$$

Để tính số này, chú ý rằng tổng trên bằng khai triển của $(1+2)^n$ dùng định lý nhị thức. Do đó, ta có $3^n$ tổ hợp, như ta muốn chứng minh.

## Bài tập thực hành { #practice-problems }

* [Atcoder - Close Group](https://atcoder.jp/contests/abc187/tasks/abc187_f)
* [Codeforces - Nuclear Fusion](http://codeforces.com/problemset/problem/71/E)
* [Codeforces - Sandy and Nuts](http://codeforces.com/problemset/problem/599/E)
* [Uva 1439 - Exclusive Access 2](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4185)
* [UVa 11825 - Hackers' Crackdown](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2925)
