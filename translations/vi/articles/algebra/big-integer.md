---
tags:
  - Translated
e_maxx_link: big_integer
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/big-integer.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Số học độ chính xác tùy ý

Số học độ chính xác tùy ý, còn gọi là “bignum” hoặc đơn giản là “số học dài”, là tập hợp các cấu trúc dữ liệu và thuật toán cho phép xử lý những số lớn hơn nhiều so với giới hạn của các kiểu dữ liệu chuẩn. Dưới đây là một số cách thực hiện số học độ chính xác tùy ý.

## Số học số nguyên dài kiểu cổ điển

Ý tưởng chính là lưu số dưới dạng mảng các “chữ số” trong một cơ số nào đó. Các cơ số thường dùng là hệ thập phân, các lũy thừa của 10 ($10^4$ hoặc $10^9$) và hệ nhị phân.

Ta thực hiện phép toán trên các số ở dạng này bằng các thuật toán “thủ công” theo cột để cộng, trừ, nhân và chia. Ngoài ra, cũng có thể dùng thuật toán nhân nhanh như biến đổi Fourier nhanh và thuật toán Karatsuba.

Ở đây, ta chỉ mô tả số học dài cho các số nguyên không âm. Để mở rộng thuật toán cho số âm, cần thêm và duy trì một cờ “số âm”, hoặc dùng biểu diễn số nguyên bù hai.

### Cấu trúc dữ liệu

Ta lưu số dưới dạng `vector<int>`, trong đó mỗi phần tử là một “chữ số” của số:

```cpp
typedef vector<int> lnum;
```

Để tăng hiệu năng, ta dùng $10^9$ làm cơ số, nhờ đó mỗi “chữ số” của số dài chứa 9 chữ số thập phân:

```cpp
const int base = 1000*1000*1000;
```

Các chữ số được lưu từ ít có nghĩa nhất đến nhiều có nghĩa nhất.
Ta cài đặt mọi phép toán sao cho kết quả không có các số 0 ở đầu, miễn là các toán hạng cũng không có số 0 ở đầu.
Sau những phép toán có thể tạo ra các số 0 ở đầu, cần có đoạn mã loại bỏ chúng.
Lưu ý rằng trong cách biểu diễn này, số 0 có hai dạng hợp lệ: vector rỗng và vector chỉ chứa một chữ số 0.

### Xuất số

In số nguyên dài là thao tác đơn giản nhất.
Trước tiên, in phần tử cuối của vector (hoặc in $0$ nếu vector rỗng), sau đó in các phần tử còn lại; nếu cần, thêm các số 0 ở đầu để mỗi phần tử có đúng 9 chữ số:

```cpp
printf ("%d", a.empty() ? 0 : a.back());
for (int i=(int)a.size()-2; i>=0; --i)
	printf ("%09d", a[i]);
```

Lưu ý rằng ta ép kiểu `a.size()` sang số nguyên để tránh underflow của số nguyên không dấu nếu vector có ít hơn 2 phần tử.

### Nhập số

Để đọc số nguyên dài, đọc biểu diễn của nó vào `string`, rồi chuyển thành các “chữ số”:

```cpp
for (int i=(int)s.length(); i>0; i-=9)
	if (i < 9)
		a.push_back (atoi (s.substr (0, i).c_str()));
	else
		a.push_back (atoi (s.substr (i-9, 9).c_str()));
```

Nếu dùng mảng `char` thay cho `string`, mã sẽ còn ngắn hơn:

```cpp
for (int i=(int)strlen(s); i>0; i-=9) {
	s[i] = 0;
	a.push_back (atoi (i>=9 ? s+i-9 : s));
}
```

Nếu dữ liệu vào có thể chứa các số 0 ở đầu, có thể loại bỏ chúng như sau:

```cpp
while (a.size() > 1 && a.back() == 0)
	a.pop_back();
```

### Cộng

Tăng số nguyên dài $a$ thêm $b$ và lưu kết quả vào $a$:

```cpp
int carry = 0;
for (size_t i=0; i<max(a.size(),b.size()) || carry; ++i) {
	if (i == a.size())
		a.push_back (0);
	a[i] += carry + (i < b.size() ? b[i] : 0);
	carry = a[i] >= base;
	if (carry)  a[i] -= base;
}
```

### Trừ

Giảm số nguyên dài $a$ đi $b$ ($a \ge b$) và lưu kết quả vào $a$:

```cpp
int carry = 0;
for (size_t i=0; i<b.size() || carry; ++i) {
	a[i] -= carry + (i < b.size() ? b[i] : 0);
	carry = a[i] < 0;
	if (carry)  a[i] += base;
}
while (a.size() > 1 && a.back() == 0)
	a.pop_back();
```

Lưu ý rằng sau phép trừ, ta loại bỏ các số 0 ở đầu để bảo đảm số nguyên dài không có số 0 ở đầu như đã giả định.

### Nhân với số nguyên ngắn

Nhân số nguyên dài $a$ với số nguyên ngắn $b$ ($b < base$), rồi lưu kết quả vào $a$:

```cpp
int carry = 0;
for (size_t i=0; i<a.size() || carry; ++i) {
	if (i == a.size())
		a.push_back (0);
	long long cur = carry + a[i] * 1ll * b;
	a[i] = int (cur % base);
	carry = int (cur / base);
}
while (a.size() > 1 && a.back() == 0)
	a.pop_back();
```

Một tối ưu bổ sung: nếu thời gian chạy đặc biệt quan trọng, có thể thử thay hai phép chia bằng một phép chia. Trước tiên, chỉ tính thương nguyên (biến `carry`), sau đó dùng thương này để tính modulo bằng phép nhân.
Cách này thường làm mã nhanh hơn, dù mức cải thiện không lớn.

### Nhân với số nguyên dài

Nhân hai số nguyên dài $a$ và $b$, rồi lưu kết quả vào $c$:

```cpp
lnum c (a.size()+b.size());
for (size_t i=0; i<a.size(); ++i)
	for (int j=0, carry=0; j<(int)b.size() || carry; ++j) {
		long long cur = c[i+j] + a[i] * 1ll * (j < (int)b.size() ? b[j] : 0) + carry;
		c[i+j] = int (cur % base);
		carry = int (cur / base);
	}
while (c.size() > 1 && c.back() == 0)
	c.pop_back();
```

### Chia cho số nguyên ngắn

Chia số nguyên dài $a$ cho số nguyên ngắn $b$ ($b < base$), lưu thương nguyên vào $a$ và phần dư vào `carry`:

```cpp
int carry = 0;
for (int i=(int)a.size()-1; i>=0; --i) {
	long long cur = a[i] + carry * 1ll * base;
	a[i] = int (cur / b);
	carry = int (cur % b);
}
while (a.size() > 1 && a.back() == 0)
	a.pop_back();
```

## Số học số nguyên dài bằng biểu diễn phân tích thừa số

Ý tưởng là lưu số nguyên dưới dạng phân tích thừa số của nó, tức là lưu số mũ của các ước nguyên tố của số đó.

Cách này rất dễ cài đặt và cho phép nhân, chia thuận tiện (có độ phức tạp tiệm cận thấp hơn phương pháp cổ điển), nhưng không hỗ trợ cộng hoặc trừ.
So với cách cổ điển, phương pháp này cũng tiết kiệm bộ nhớ hơn nhiều.

Phương pháp này thường được dùng để tính toán modulo một số không nguyên tố $M$; khi đó, một số được lưu dưới dạng các lũy thừa của những ước của $M$ mà cũng là ước của số đó, cùng với phần dư modulo $M$.

## Số học số nguyên dài theo modulo nguyên tố (thuật toán Garner)

Ý tưởng là chọn một tập số nguyên tố (thường đủ nhỏ để vừa với kiểu số nguyên chuẩn), rồi lưu một số nguyên dưới dạng vector các số dư khi chia số đó cho từng số nguyên tố.

Định lý phần dư Trung Hoa khẳng định biểu diễn này đủ để khôi phục duy nhất mọi số từ $0$ đến tích các số nguyên tố đã chọn trừ đi $1$.
[Thuật toán Garner](garners-algorithm.md) cho phép khôi phục số từ biểu diễn đó về dạng số nguyên thông thường.

Phương pháp này tiết kiệm bộ nhớ so với cách cổ điển (dù không tiết kiệm nhiều bằng biểu diễn phân tích thừa số).
Ngoài ra, phương pháp cho phép cộng, trừ và nhân nhanh với thời gian tỉ lệ thuận với số lượng số nguyên tố được dùng làm modulo (xem bài [Định lý phần dư Trung Hoa](chinese-remainder-theorem.md) để biết cách cài đặt).

Đổi số nguyên trở lại dạng thông thường đòi hỏi nhiều công sức và cần cài đặt số học độ chính xác tùy ý kiểu cổ điển có phép nhân.
Ngoài ra, phương pháp này không hỗ trợ phép chia.

## Số học phân số độ chính xác tùy ý

Phân số ít xuất hiện trong các cuộc thi lập trình hơn số nguyên, và số học dài cho phân số cũng khó cài đặt hơn nhiều.
Vì vậy, các cuộc thi lập trình chỉ yêu cầu một phần nhỏ của số học dài trên phân số.

### Phép toán trên phân số tối giản

Một số được biểu diễn dưới dạng phân số tối giản $\frac{a}{b}$, trong đó $a$ và $b$ là các số nguyên.
Mọi phép toán trên phân số có thể biểu diễn thành các phép toán trên tử số và mẫu số nguyên tương ứng.
Thông thường, cần dùng số học độ chính xác tùy ý kiểu cổ điển để lưu tử và mẫu, nhưng đôi khi kiểu số nguyên 64 bit dựng sẵn là đủ.

### Lưu số mũ của số dấu phẩy động bằng một kiểu riêng

Đôi khi bài toán yêu cầu xử lý các số rất nhỏ hoặc rất lớn mà không để xảy ra tràn hoặc hụt số.
Kiểu dữ liệu `double` dựng sẵn chiếm 8–10 byte và cho phép giá trị số mũ trong đoạn $[-308; 308]$, nhưng đôi khi giới hạn này vẫn chưa đủ.

Ý tưởng rất đơn giản: dùng một biến số nguyên riêng để lưu giá trị số mũ.
Sau mỗi phép toán, chuẩn hóa số dấu phẩy động, tức đưa giá trị về đoạn $[0.1; 1)$ bằng cách điều chỉnh số mũ tương ứng.

Khi nhân hoặc chia hai số như vậy, lần lượt cộng hoặc trừ các số mũ của chúng.
Khi cộng hoặc trừ, trước tiên phải đưa chúng về cùng số mũ bằng cách nhân một số với $10$ lũy thừa bằng độ chênh lệch giữa hai số mũ.

Cuối cùng, cơ số của số mũ không nhất thiết phải là $10$.
Dựa trên cách biểu diễn nội bộ của số dấu phẩy động, hợp lý nhất là dùng $2$ làm cơ số.

## Bài tập thực hành

* [UVA - How Many Fibs?](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1124)
* [UVA - Product](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1047)
* [UVA - Maximum Sub-sequence Product](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=728)
* [SPOJ - Fast Multiplication](http://www.spoj.com/problems/MUL/en/)
* [SPOJ - GCD2](http://www.spoj.com/problems/GCD2/)
* [UVA - Division](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1024)
* [UVA - Fibonacci Freeze](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=436)
* [UVA - Krakovia](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1866)
* [UVA - Simplifying Fractions](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1755)
* [UVA - 500!](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=564)
* [Hackerrank - Factorial digit sum](https://www.hackerrank.com/contests/projecteuler/challenges/euler020/problem)
* [UVA - Immortal Rabbits](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4803)
* [SPOJ - 0110SS](http://www.spoj.com/problems/IWGBS/)
* [Codeforces - Notepad](http://codeforces.com/contest/17/problem/D)
