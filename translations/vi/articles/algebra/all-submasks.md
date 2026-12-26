---
tags:
  - Translated
e_maxx_link: all_submasks
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/all-submasks.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Liệt kê các submask

## Liệt kê mọi submask của một mask cho trước

Cho một bitmask $m$. Ta muốn duyệt hiệu quả mọi submask của nó, tức các mask $s$ chỉ bật những bit vốn đã được bật trong mask $m$.

Có thể cài đặt thuật toán này bằng một số thủ thuật thao tác bit:

```cpp
int s = m;
while (s > 0) {
 ... you can use s ...
 s = (s-1) & m;
}
```

Hoặc dùng câu lệnh `for` gọn hơn:

```cpp
for (int s=m; s; s=(s-1)&m)
 ... you can use s ...
```

Trong cả hai phiên bản, submask bằng 0 không được xử lý. Ta có thể xử lý nó bên ngoài vòng lặp hoặc dùng cách viết kém gọn hơn, chẳng hạn:

```cpp
for (int s=m; ; s=(s-1)&m) {
 ... you can use s ...
 if (s==0)  break;
}
```

Hãy xem vì sao đoạn mã trên duyệt mọi submask của $m$ đúng một lần và theo thứ tự giảm dần.

Giả sử mask hiện tại là $s$ và ta muốn chuyển sang mask tiếp theo. Trừ mask $s$ đi một đơn vị sẽ xóa bit 1 ngoài cùng bên phải; mọi bit ở bên phải bit đó sẽ trở thành 1. Tiếp theo, ta xóa những bit 1 “thừa” không có trong mask $m$, vì chúng không thể thuộc một submask. Phép toán bitwise `(s-1) & m` thực hiện thao tác này. Nói cách khác, nó giới hạn mask $s-1$ để tìm giá trị lớn nhất mà mask tiếp theo có thể nhận — chính là submask đứng ngay sau $s$ theo thứ tự giảm dần.

Vì vậy, thuật toán sinh mọi submask theo thứ tự giảm dần và chỉ thực hiện hai phép toán ở mỗi vòng lặp.

Trường hợp đặc biệt là khi $s = 0$. Sau khi tính $s-1$, ta thu được mask có mọi bit đều bằng 1 (biểu diễn bit của `-1`); sau phép `(s-1) & m`, giá trị $s$ sẽ trở lại bằng $m$. Vì thế, khi mask $s = 0$, cần cẩn thận: nếu vòng lặp không dừng tại đó, thuật toán có thể lặp vô hạn.

## Duyệt mọi mask cùng các submask của chúng. Độ phức tạp $O(3^n)$

Trong nhiều bài toán, đặc biệt là quy hoạch động bằng bitmask, ta cần duyệt mọi bitmask và với mỗi mask lại duyệt mọi submask của nó:

```cpp
for (int m=0; m<(1<<n); ++m)
	for (int s=m; s; s=(s-1)&m)
 ... s and m ...
```

Ta chứng minh tổng số lần lặp của vòng lặp bên trong là $O(3^n)$.

**Chứng minh thứ nhất:** Xét bit thứ $i$. Có đúng ba khả năng:

1. Bit đó không thuộc mask $m$ (nên cũng không thuộc submask $s$).
2. Bit đó thuộc $m$, nhưng không thuộc $s$.
3. Bit đó thuộc cả $m$ và $s$.

Vì có tổng cộng $n$ bit nên có $3^n$ tổ hợp khác nhau.

**Chứng minh thứ hai:** Nếu mask $m$ có $k$ bit được bật thì nó có $2^k$ submask. Có tổng cộng $\binom{n}{k}$ mask có $k$ bit được bật (xem [hệ số nhị thức](../combinatorics/binomial-coefficients.md)); do đó, tổng số tổ hợp trên mọi mask là:

$$\sum_{k=0}^n \binom{n}{k} \cdot 2^k$$

Tổng trên chính là khai triển của $(1+2)^n$ theo nhị thức Newton. Vì vậy, số tổ hợp bằng $3^n$, đúng như cần chứng minh.

## Bài tập thực hành

* [Atcoder - Close Group](https://atcoder.jp/contests/abc187/tasks/abc187_f)
* [Codeforces - Nuclear Fusion](http://codeforces.com/problemset/problem/71/E)
* [Codeforces - Sandy and Nuts](http://codeforces.com/problemset/problem/599/E)
* [Uva 1439 - Exclusive Access 2](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4185)
* [UVa 11825 - Hackers' Crackdown](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2925)
