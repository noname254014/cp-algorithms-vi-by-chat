---
tags:
  - Translated
e_maxx_link: all_submasks
---

# Liệt kê submask {#submask-enumeration}

## Liệt kê tất cả submask của một mask {#enumerating-all-submasks-of-a-given-mask}

Cho trước một bitmask $m$, ta cần duyệt hiệu quả mọi **submask** của nó, tức các mask $s$ chỉ bật những bit cũng đang được bật trong mask $m$.

Ta có thể cài đặt thuật toán bằng một số thủ thuật thao tác bit:

```cpp
int s = m;
while (s > 0) {
 ... you can use s ...
 s = (s-1) & m;
}
```

Hoặc viết gọn hơn bằng vòng lặp `for`:

```cpp
for (int s=m; s; s=(s-1)&m)
 ... you can use s ...
```

Trong cả hai cách trên, submask có giá trị bằng 0 sẽ không được duyệt. Ta có thể xử lý riêng trường hợp này bên ngoài vòng lặp, hoặc dùng cách viết kém gọn hơn:

```cpp
for (int s=m; ; s=(s-1)&m) {
 ... you can use s ...
 if (s==0)  break;
}
```

Hãy xem vì sao đoạn mã trên duyệt được mọi submask của $m$, không lặp lại và theo thứ tự giảm dần.

Giả sử mask hiện tại là $s$ và ta muốn chuyển sang mask tiếp theo. Khi trừ $1$ khỏi $s$, bit 1 ngoài cùng bên phải sẽ bị xóa, còn tất cả các bit nằm bên phải nó sẽ trở thành 1. Tiếp theo, ta loại bỏ những bit 1 "thừa" không xuất hiện trong mask $m$, vì chúng không thể thuộc về một submask của $m$. Phép loại bỏ này chính là phép AND theo bit `(s-1) & m`. Kết quả thu được là mask lớn nhất không vượt quá $s-1$ mà vẫn là submask của $m$ — tức submask đứng ngay sau $s$ trong thứ tự giảm dần.

Như vậy, thuật toán sinh tất cả submask của mask theo thứ tự giảm dần và chỉ thực hiện hai phép toán ở mỗi vòng lặp.

Cần chú ý trường hợp đặc biệt $s=0$. Sau khi tính $s-1$, ta thu được một mask có toàn bộ bit bằng 1 (biểu diễn bit của $-1$). Khi đó `(s-1) & m` sẽ cho kết quả bằng $m$. Vì vậy, khi $s=0$, phải bảo đảm vòng lặp kết thúc; nếu không, thuật toán có thể lặp vô hạn.

## Duyệt mọi mask cùng các submask của nó — độ phức tạp $O(3^n)$ {#iterating-through-all-masks-with-their-submasks-complexity-3n}

Trong nhiều bài toán, đặc biệt là các bài sử dụng quy hoạch động trên bitmask (bitmask DP), ta cần duyệt tất cả bitmask và với mỗi mask lại duyệt toàn bộ submask của nó:

```cpp
for (int m=0; m<(1<<n); ++m)
	for (int s=m; s; s=(s-1)&m)
 ... s and m ...
```

Ta sẽ chứng minh rằng tổng số lần thực hiện vòng lặp bên trong là $O(3^n)$.

**Cách chứng minh thứ nhất:** Xét bit thứ $i$. Có đúng ba khả năng:

1. Bit đó không được bật trong mask $m$ (do đó cũng không được bật trong submask $s$).
2. Bit đó được bật trong $m$ nhưng không được bật trong $s$.
3. Bit đó được bật trong cả $m$ và $s$.

Vì có tổng cộng $n$ bit nên số tổ hợp có thể có là $3^n$.

**Cách chứng minh thứ hai:** Nếu mask $m$ có $k$ bit được bật thì nó có $2^k$ submask. Có tất cả $inom{n}{k}$ mask chứa đúng $k$ bit được bật (xem bài [Hệ số nhị thức](../combinatorics/binomial-coefficients.md)). Vì vậy, tổng số cặp mask–submask trên mọi mask là:

$$\sum_{k=0}^n \binom{n}{k} \cdot 2^k$$

Theo khai triển nhị thức Newton, tổng trên chính là khai triển của $(1+2)^n$. Do đó, tổng số cặp bằng $3^n$, đúng như cần chứng minh.

## Bài tập luyện tập {#practice-problems}

* [Atcoder - Close Group](https://atcoder.jp/contests/abc187/tasks/abc187_f)
* [Codeforces - Nuclear Fusion](http://codeforces.com/problemset/problem/71/E)
* [Codeforces - Sandy and Nuts](http://codeforces.com/problemset/problem/599/E)
* [Uva 1439 - Exclusive Access 2](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4185)
* [UVa 11825 - Hackers' Crackdown](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2925)
