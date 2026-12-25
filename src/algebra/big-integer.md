---
tags:
  - Translated
e_maxx_link: big_integer
---

# Số học độ chính xác tùy ý { #arbitrary-precision-arithmetic }

Số học độ chính xác tùy ý, còn được biết đến với tên "bignum" hoặc đơn giản là "số học dài" là tập hợp các cấu trúc dữ liệu và thuật toán cho phép xử lý các số lớn hơn nhiều so với những gì có thể chứa trong các kiểu dữ liệu chuẩn. Dưới đây là một số loại số học độ chính xác tùy ý.

## Số học dài số nguyên cổ điển { #classical-integer-long-arithmetic }

Ý tưởng chính là số được lưu dưới dạng mảng các "chữ số" của nó trong một cơ số nào đó. Một số cơ số được dùng thường xuyên nhất là thập phân, lũy thừa của thập phân ($10^4$ hoặc $10^9$) và nhị phân.

Các phép toán trên số ở dạng này được thực hiện bằng các thuật toán "nhà trường" của phép cộng cột, trừ, nhân và chia. Cũng có thể dùng các thuật toán nhân nhanh: biến đổi Fourier nhanh và thuật toán Karatsuba.

Ở đây ta mô tả số học dài chỉ cho số nguyên không âm. Để mở rộng các thuật toán xử lý số nguyên âm ta phải đưa vào và duy trì cờ "số âm" bổ sung hoặc dùng biểu diễn số nguyên bù hai.

### Cấu trúc dữ liệu { #data-structure }

Ta sẽ lưu số dưới dạng `vector<int>`, trong đó mỗi phần tử là một "chữ số" đơn của số.

```cpp
typedef vector<int> lnum;
```

Để cải thiện hiệu năng ta sẽ dùng $10^9$ làm cơ số, để mỗi "chữ số" của số dài chứa 9 chữ số thập phân cùng lúc.

```cpp
const int base = 1000*1000*1000;
```

Các chữ số sẽ được lưu theo thứ tự từ ít quan trọng đến quan trọng nhất. Tất cả các phép toán sẽ được cài đặt sao cho sau mỗi phép toán kết quả không có số 0 đứng đầu, miễn là các toán hạng cũng không có số 0 đứng đầu. Tất cả các phép toán có thể dẫn đến số có số 0 đứng đầu nên được theo sau bởi đoạn mã loại bỏ chúng. Lưu ý rằng trong biểu diễn này có hai ký hiệu hợp lệ cho số không: vector rỗng, và vector với một chữ số không duy nhất.

### Xuất { #output }

In số nguyên dài là phép toán dễ nhất. Trước hết ta in phần tử cuối của vector (hoặc 0 nếu vector rỗng), tiếp theo là các phần tử còn lại được đệm số 0 đứng đầu nếu cần để chúng đúng 9 chữ số.

```cpp
printf ("%d", a.empty() ? 0 : a.back());
for (int i=(int)a.size()-2; i>=0; --i)
	printf ("%09d", a[i]);
```

Lưu ý rằng ta ép `a.size()` sang số nguyên để tránh underflow số nguyên không dấu nếu vector chứa ít hơn 2 phần tử.

### Nhập { #input }

Để đọc một số nguyên dài, đọc ký hiệu của nó vào `string` rồi chuyển thành các "chữ số":

```cpp
for (int i=(int)s.length(); i>0; i-=9)
	if (i < 9)
		a.push_back (atoi (s.substr (0, i).c_str()));
	else
		a.push_back (atoi (s.substr (i-9, 9).c_str()));
```

Nếu ta dùng mảng `char` thay vì `string`, mã sẽ còn ngắn hơn:

```cpp
for (int i=(int)strlen(s); i>0; i-=9) {
	s[i] = 0;
	a.push_back (atoi (i>=9 ? s+i-9 : s));
}
```

Nếu đầu vào có thể chứa số 0 đứng đầu, chúng có thể được loại bỏ như sau:

```cpp
while (a.size() > 1 && a.back() == 0)
	a.pop_back();
```

### Cộng { #addition }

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

### Trừ { #subtraction }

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

Lưu ý rằng sau khi thực hiện phép trừ ta loại bỏ số 0 đứng đầu để giữ đúng tiền đề rằng các số nguyên dài của ta không có số 0 đứng đầu.

### Nhân với số nguyên ngắn { #multiplication-by-short-integer }

Nhân số nguyên dài $a$ với số nguyên ngắn $b$ ($b < base$) và lưu kết quả vào $a$:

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

Tối ưu bổ sung: Nếu thời gian chạy cực kỳ quan trọng, bạn có thể thử thay hai phép chia bằng một bằng cách chỉ tìm kết quả nguyên của phép chia (biến `carry`) rồi dùng nó để tìm modulo bằng phép nhân. Điều này thường làm mã nhanh hơn, dù không đáng kể.

### Nhân với số nguyên dài { #multiplication-by-long-integer }

Nhân các số nguyên dài $a$ và $b$ và lưu kết quả vào $c$:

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

### Chia cho số nguyên ngắn { #division-by-short-integer }

Chia số nguyên dài $a$ cho số nguyên ngắn $b$ ($b < base$), lưu kết quả nguyên vào $a$ và số dư vào `carry`:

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

## Số học dài số nguyên cho biểu diễn phân tích thừa số { #long-integer-arithmetic-for-factorization-representation }

Ý tưởng là lưu số nguyên dưới dạng phân tích thừa số của nó, tức các lũy thừa của các số nguyên tố chia hết nó.

Cách tiếp cận này rất dễ cài đặt, và cho phép thực hiện phép nhân và chia dễ dàng (nhanh tiệm cận hơn phương pháp cổ điển), nhưng không phải cộng hoặc trừ. Nó cũng rất hiệu quả bộ nhớ so với cách tiếp cận cổ điển.

Phương pháp này thường được dùng cho các tính toán modulo số không nguyên tố M; trong trường hợp này một số được lưu dưới dạng các lũy thừa của các ước của M chia hết số đó, cộng với số dư modulo M.

## Số học dài số nguyên trong các modulo nguyên tố (Thuật toán Garner) { #long-integer-arithmetic-in-prime-modulos-garner-algorithm }

Ý tưởng là chọn một tập các số nguyên tố (thường chúng đủ nhỏ để vừa với kiểu dữ liệu số nguyên chuẩn) và lưu một số nguyên dưới dạng vector các số dư từ phép chia số nguyên cho mỗi số nguyên tố đó.

Định lý thặng dư Trung Hoa khẳng định rằng biểu diễn này đủ để khôi phục duy nhất bất kỳ số nào từ 0 đến tích của các số nguyên tố này trừ một. [Thuật toán Garner](garners-algorithm.md) cho phép khôi phục số từ biểu diễn như vậy về số nguyên thông thường.

Phương pháp này cho phép tiết kiệm bộ nhớ so với cách tiếp cận cổ điển (dù mức tiết kiệm không ấn tượng như trong biểu diễn phân tích thừa số). Ngoài ra, nó cho phép thực hiện cộng, trừ và nhân nhanh trong thời gian tỷ lệ với số lượng số nguyên tố dùng làm modulo (xem bài [định lý thặng dư Trung Hoa](chinese-remainder-theorem.md) để biết cài đặt).

Đánh đổi là việc chuyển số nguyên trở lại dạng thông thường khá công phu và đòi hỏi cài đặt số học độ chính xác tùy ý cổ điển với phép nhân. Ngoài ra, phương pháp này không hỗ trợ phép chia.

## Số học độ chính xác tùy ý phân số { #fractional-arbitrary-precision-arithmetic }

Phân số xuất hiện trong các kỳ thi lập trình ít thường xuyên hơn số nguyên, và số học dài khó cài đặt hơn nhiều với phân số, nên các kỳ thi lập trình chỉ có một tập con nhỏ của số học dài phân số.

### Số học trong phân số tối giản { #arithmetic-in-irreducible-fractions }

Một số được biểu diễn dưới dạng phân số tối giản $\frac{a}{b}$, trong đó $a$ và $b$ là số nguyên. Tất cả các phép toán trên phân số có thể được biểu diễn dưới dạng các phép toán trên tử số và mẫu số nguyên của các phân số này. Thường điều này đòi hỏi dùng số học độ chính xác tùy ý cổ điển để lưu tử số và mẫu số, nhưng một số kiểu dữ liệu số nguyên lớn hơn có thể đủ.

### Lưu vị trí dấu chấm động dưới dạng kiểu riêng { #storing-floating-point-position-as-separate-type }

Đôi khi một bài toán đòi hỏi xử lý các số rất nhỏ hoặc rất lớn mà không cho phép tràn hoặc dưới tràn. Kiểu dữ liệu double tích hợp dùng 8-10 byte và cho phép giá trị số mũ trong khoảng $[-308; 308]$, đôi khi có thể không đủ.

Cách tiếp cận rất đơn giản: một biến số nguyên riêng được dùng để lưu giá trị của số mũ, và sau mỗi phép toán số dấu chấm động được chuẩn hóa, tức được đưa trở lại khoảng $[0.1; 1)$ bằng cách điều chỉnh số mũ tương ứng. 

Khi hai số như vậy được nhân hoặc chia, số mũ của chúng phải được cộng hoặc trừ, tương ứng. Khi các số được cộng hoặc trừ, chúng phải được đưa về số mũ chung trước bằng cách nhân một trong chúng với 10 lũy thừa bằng hiệu các giá trị số mũ.

Ghi chú cuối, cơ số của số mũ không nhất thiết phải bằng 10. Dựa trên biểu diễn nội bộ của số dấu chấm động, hợp lý nhất là dùng 2 làm cơ số số mũ.

## Bài tập thực hành { #practice-problems }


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
