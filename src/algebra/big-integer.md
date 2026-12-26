---
tags:
  - Translated
e_maxx_link: big_integer
---

# Số học độ chính xác tùy ý {#arbitrary-precision-arithmetic}

Số học độ chính xác tùy ý (*arbitrary-precision arithmetic*), còn gọi là **bignum** hoặc **số học số lớn**, là tập hợp các cấu trúc dữ liệu và thuật toán cho phép xử lý những số có độ lớn vượt quá giới hạn của các kiểu dữ liệu thông thường. Bài viết này giới thiệu một số cách biểu diễn và xử lý số nguyên, số hữu tỉ có độ chính xác tùy ý.

## Số học số nguyên lớn kiểu truyền thống {#classical-integer-long-arithmetic}

Ý tưởng chính là lưu số dưới dạng một mảng các "chữ số" theo một cơ số nhất định. Những cơ số thường dùng là 10, các lũy thừa của 10 (chẳng hạn $10^4$ hoặc $10^9$) và 2.

Các phép toán trên biểu diễn này được thực hiện bằng những thuật toán giống cách tính viết tay: cộng, trừ, nhân và chia theo từng cột. Ta cũng có thể sử dụng các thuật toán nhân nhanh như Fast Fourier Transform (FFT) và thuật toán Karatsuba.

Trong phần này, ta chỉ xét số nguyên không âm. Để mở rộng cho số âm, cần bổ sung và duy trì một cờ dấu, hoặc sử dụng biểu diễn số nguyên theo mã bù hai.

### Cấu trúc dữ liệu {#data-structure}

Ta lưu số dưới dạng `vector<int>`, trong đó mỗi phần tử là một "chữ số" của số lớn.

```cpp
typedef vector<int> lnum;
```

Để tăng hiệu năng, ta chọn cơ số $10^9$. Như vậy, mỗi "chữ số" trong số lớn thực chất chứa 9 chữ số thập phân.

```cpp
const int base = 1000*1000*1000;
```

Các chữ số được lưu theo thứ tự từ ít quan trọng nhất đến quan trọng nhất. Ta thiết kế mọi phép toán sao cho kết quả không có số 0 ở đầu, với điều kiện các toán hạng ban đầu cũng không có số 0 ở đầu. Sau phép toán nào có thể tạo ra số 0 ở đầu, ta cần loại bỏ chúng. Lưu ý rằng trong cách biểu diễn này, số 0 có hai dạng hợp lệ: vector rỗng hoặc vector chỉ chứa một chữ số 0.

### Xuất số {#output}

In số nguyên lớn là thao tác đơn giản nhất. Trước hết, ta in phần tử cuối cùng của vector (hoặc in 0 nếu vector rỗng). Sau đó, ta in các phần tử còn lại theo thứ tự ngược, thêm các chữ số 0 ở đầu mỗi khối nếu cần để mỗi khối có đúng 9 chữ số.

```cpp
printf ("%d", a.empty() ? 0 : a.back());
for (int i=(int)a.size()-2; i>=0; --i)
	printf ("%09d", a[i]);
```

Ta ép `a.size()` sang kiểu số nguyên để tránh hiện tượng tràn ngược của số nguyên không dấu khi vector có ít hơn hai phần tử.

### Nhập số {#input}

Để đọc một số nguyên lớn, trước tiên đọc biểu diễn của nó vào `string`, sau đó tách chuỗi thành các "chữ số" theo từng nhóm:

```cpp
for (int i=(int)s.length(); i>0; i-=9)
	if (i < 9)
		a.push_back (atoi (s.substr (0, i).c_str()));
	else
		a.push_back (atoi (s.substr (i-9, 9).c_str()));
```

Nếu dùng mảng `char` thay cho `string`, đoạn mã có thể ngắn hơn:

```cpp
for (int i=(int)strlen(s); i>0; i-=9) {
	s[i] = 0;
	a.push_back (atoi (i>=9 ? s+i-9 : s));
}
```

Nếu dữ liệu đầu vào có thể chứa các chữ số 0 ở đầu, ta loại bỏ chúng như sau:

```cpp
while (a.size() > 1 && a.back() == 0)
	a.pop_back();
```

### Phép cộng {#addition}

Cộng số nguyên lớn $b$ vào $a$ và lưu kết quả ngay trong $a$:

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

### Phép trừ {#subtraction}

Trừ số nguyên lớn $b$ khỏi $a$ (điều kiện $a \ge b$) và lưu kết quả trong $a$:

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

Sau phép trừ, ta loại bỏ các số 0 ở đầu để duy trì quy ước rằng biểu diễn số nguyên lớn không chứa số 0 thừa ở đầu.

### Nhân với số nguyên nhỏ {#multiplication-by-short-integer}

Nhân số nguyên lớn $a$ với số nguyên nhỏ $b$ ($b < base$) và lưu kết quả trong $a$:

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

Một tối ưu bổ sung: nếu thời gian chạy đặc biệt quan trọng, ta có thể thử thay hai phép chia bằng một phép chia. Cụ thể, chỉ tính thương nguyên (biến `carry`), rồi dùng thương đó kết hợp với phép nhân để suy ra phần dư. Cách này thường làm chương trình nhanh hơn, dù mức cải thiện không quá lớn.

### Nhân hai số nguyên lớn {#multiplication-by-long-integer}

Nhân hai số nguyên lớn $a$ và $b$, lưu kết quả vào $c$:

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

### Chia cho số nguyên nhỏ {#division-by-short-integer}

Chia số nguyên lớn $a$ cho số nguyên nhỏ $b$ ($b < base$), lưu thương nguyên trong $a$ và phần dư trong biến `carry`:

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

## Số học số nguyên lớn bằng biểu diễn phân tích thừa số {#long-integer-arithmetic-for-factorization-representation}

Ý tưởng là lưu một số dưới dạng phân tích thừa số của nó, tức là lưu số mũ của từng số nguyên tố chia hết số đó.

Cách biểu diễn này khá dễ cài đặt và cho phép thực hiện phép nhân, phép chia đơn giản (và có độ phức tạp tiệm cận tốt hơn phương pháp truyền thống). Tuy nhiên, nó không hỗ trợ trực tiếp phép cộng hoặc phép trừ. So với cách biểu diễn truyền thống, phương pháp này cũng tiết kiệm bộ nhớ đáng kể.

Phương pháp thường được sử dụng khi tính toán theo modulo của một số hợp $M$. Khi đó, ta có thể lưu số dưới dạng lũy thừa của các ước của $M$ có liên quan đến số cần biểu diễn, kết hợp với phần dư modulo $M$.

## Số học số nguyên lớn theo các modulo nguyên tố (thuật toán Garner) {#long-integer-arithmetic-in-prime-modulos-garner-algorithm}

Ý tưởng là chọn một tập hợp các số nguyên tố (thường đủ nhỏ để nằm trong kiểu số nguyên thông thường), rồi lưu một số nguyên dưới dạng vector các phần dư của nó khi chia cho từng số nguyên tố đó.

Định lý số dư Trung Hoa cho biết biểu diễn này đủ để khôi phục duy nhất một số trong đoạn từ 0 đến tích của các số nguyên tố trừ 1. [Thuật toán Garner](garners-algorithm.md) cho phép khôi phục số nguyên ban đầu từ biểu diễn phần dư này về dạng số nguyên thông thường.

Phương pháp này tiết kiệm bộ nhớ hơn cách biểu diễn truyền thống (dù mức tiết kiệm không lớn bằng cách biểu diễn theo phân tích thừa số). Ngoài ra, nó cho phép thực hiện nhanh phép cộng, trừ và nhân, với thời gian tỉ lệ thuận với số lượng modulo nguyên tố được sử dụng (xem bài [Định lý số dư Trung Hoa](chinese-remainder-theorem.md) để biết cách cài đặt).

Đổi lại, việc chuyển số trở lại dạng thông thường khá phức tạp và cần cài đặt phép toán số học độ chính xác tùy ý truyền thống, trong đó có phép nhân. Ngoài ra, phương pháp này không hỗ trợ phép chia.

## Số học độ chính xác tùy ý với số thập phân {#fractional-arbitrary-precision-arithmetic}

Trong lập trình thi đấu, số hữu tỉ xuất hiện ít thường xuyên hơn số nguyên. Việc cài đặt số học độ chính xác tùy ý cho phân số cũng phức tạp hơn, vì vậy các bài thi thường chỉ sử dụng một số dạng xử lý phân số nhất định.

### Tính toán với phân số tối giản {#arithmetic-in-irreducible-fractions}

Một số được biểu diễn dưới dạng phân số tối giản $\frac{a}{b}$, trong đó $a$ và $b$ là các số nguyên. Mọi phép toán trên phân số đều có thể quy về phép toán trên tử số và mẫu số nguyên. Thông thường, ta cần dùng số học độ chính xác tùy ý truyền thống để lưu tử và mẫu, nhưng trong một số bài toán, kiểu số nguyên 64 bit có sẵn cũng đủ dùng.

### Lưu riêng phần số mũ của số dấu phẩy động {#storing-floating-point-position-as-separate-type}

Đôi khi bài toán yêu cầu xử lý các số rất nhỏ hoặc rất lớn mà không để xảy ra tràn số (*overflow*) hay hụt số (*underflow*). Kiểu `double` dựng sẵn thường dùng 8 byte và biểu diễn được số mũ trong khoảng xấp xỉ $[-308, 308]$, nhưng giới hạn này đôi khi vẫn chưa đủ.

Ý tưởng rất đơn giản: dùng một biến số nguyên riêng để lưu phần số mũ. Sau mỗi phép toán, ta chuẩn hóa phần định trị, đưa nó về khoảng $[0.1; 1)$ bằng cách điều chỉnh phần số mũ tương ứng.

Khi nhân hoặc chia hai số theo cách biểu diễn này, ta lần lượt cộng hoặc trừ các phần số mũ. Khi cộng hoặc trừ hai số, trước tiên phải đưa chúng về cùng số mũ bằng cách nhân một trong hai phần định trị với 10 lũy thừa hiệu giữa hai số mũ.

Cuối cùng, cơ số của phần số mũ không nhất thiết phải là 10. Dựa trên cách biểu diễn số dấu phẩy động bên trong máy tính, sử dụng cơ số 2 thường hợp lý hơn.

## Bài tập luyện tập {#practice-problems}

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
* [HackerRank - Factorial Digit Sum](https://www.hackerrank.com/contests/projecteuler/challenges/euler020/problem)
* [UVA - Immortal Rabbits](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4803)
* [SPOJ - 0110SS](http://www.spoj.com/problems/IWGBS/)
* [Codeforces - Notepad](http://codeforces.com/contest/17/problem/D)
