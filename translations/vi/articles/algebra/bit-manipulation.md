---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/bit-manipulation.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Thao tác bit

## Số nhị phân

**Số nhị phân** là số được biểu diễn trong hệ cơ số 2, hay hệ nhị phân; đây là cách biểu diễn toán học chỉ dùng hai ký hiệu, thường là “0” (không) và “1” (một).

Ta gọi một bit là **được bật** (*set*) nếu bit đó bằng 1, và **được xóa** (*cleared*) nếu bằng 0.

Số nhị phân $(a_k a_{k-1} \dots a_1 a_0)_2$ biểu diễn số:

$$(a_k a_{k-1} \dots a_1 a_0)_2 = a_k \cdot 2^k + a_{k-1} \cdot 2^{k-1} + \dots + a_1 \cdot 2^1 + a_0 \cdot 2^0.$$

Ví dụ, số nhị phân $1101_2$ biểu diễn số $13$:

$$\begin{align}
1101_2 &= 1 \cdot 2^3 + 1 \cdot 2^2 + 0 \cdot 2^1 + 1 \cdot 2^0 \\
       &= 1\cdot 8 + 1 \cdot 4 + 0 \cdot 2 + 1 \cdot 1 = 13
\end{align}$$

Máy tính biểu diễn số nguyên dưới dạng số nhị phân. Số nguyên dương (có dấu hoặc không dấu) được biểu diễn bằng các bit nhị phân; số nguyên âm có dấu thường được biểu diễn bằng [bù hai](https://en.wikipedia.org/wiki/Two%27s_complement).

```cpp
unsigned int unsigned_number = 13;
assert(unsigned_number == 0b1101);

int positive_signed_number = 13;
assert(positive_signed_number == 0b1101);

int negative_signed_number = -13;
assert(negative_signed_number == 0b1111'1111'1111'1111'1111'1111'1111'0011);
```

CPU thao tác trên các bit này rất nhanh bằng những phép toán chuyên biệt. Trong một số bài toán, ta có thể tận dụng biểu diễn nhị phân để tăng tốc. Trong các bài toán tổ hợp hoặc quy hoạch động, khi cần theo dõi những đối tượng đã chọn từ một tập cho trước, ta có thể dùng một số nguyên đủ lớn, trong đó mỗi bit biểu diễn một đối tượng; bật hoặc xóa bit tương ứng với việc chọn hoặc bỏ đối tượng đó.

## Các toán tử bit

Với số nguyên có độ dài cố định, CPU thực hiện các toán tử dưới đây tức thời (nhanh tương đương phép cộng).

### Toán tử theo bit

- $\&$: Toán tử AND theo bit so sánh từng bit của toán hạng thứ nhất với bit tương ứng của toán hạng thứ hai. Nếu cả hai bit đều bằng 1 thì bit kết quả bằng 1; nếu không, bit kết quả bằng 0.
- $|$: Toán tử OR bao hàm theo bit so sánh từng bit của hai toán hạng. Nếu ít nhất một bit bằng 1 thì bit kết quả bằng 1; nếu không, bit kết quả bằng 0.
- $\oplus$: Toán tử XOR theo bit so sánh từng bit của hai toán hạng. Nếu một bit bằng 0 và bit kia bằng 1 thì bit kết quả bằng 1; nếu không, bit kết quả bằng 0.
- $\sim$: Toán tử bù theo bit (NOT) đảo từng bit của số: bit đang bật sẽ bị xóa, còn bit đang xóa sẽ được bật.

Ví dụ:

```
n         = 01011000
n-1       = 01010111
--------------------
n & (n-1) = 01010000
```

```
n         = 01011000
n-1       = 01010111
--------------------
n | (n-1) = 01011111
```

```
n         = 01011000
n-1       = 01010111
--------------------
n ^ (n-1) = 00001111
```

```
n         = 01011000
--------------------
~n        = 10100111
```

### Toán tử dịch bit

Có hai toán tử dùng để dịch bit:

- $\gg$ dịch số sang phải bằng cách bỏ đi một số bit cuối trong biểu diễn nhị phân. Mỗi lần dịch phải một bit tương ứng với phép chia nguyên cho 2; vì vậy, dịch phải $k$ bit tương ứng với phép chia nguyên cho $2^k$.

  Ví dụ: $5 \gg 2 = 101_2 \gg 2 = 1_2 = 1$, tương đương với $\frac{5}{2^2} = \frac{5}{4} = 1$. Tuy nhiên, với máy tính, dịch bit nhanh hơn phép chia nhiều.

- $\ll$ dịch số sang trái bằng cách thêm các bit 0 ở cuối. Tương tự, dịch trái $k$ bit tương ứng với phép nhân với $2^k$.

  Ví dụ: $5 \ll 3 = 101_2 \ll 3 = 101000_2 = 40$, tương đương với $5 \cdot 2^3 = 5 \cdot 8 = 40$.

  Tuy nhiên, với số nguyên có độ dài cố định, dịch trái cũng làm mất các bit ở ngoài cùng bên trái; nếu dịch quá nhiều, kết quả có thể trở thành $0$.

## Thủ thuật hữu ích

### Bật, đảo hoặc xóa một bit

Có thể dễ dàng bật, đảo hoặc xóa một bit bằng phép dịch bit và một số toán tử cơ bản.
$1 \ll x$ là số chỉ có bit thứ $x$ được bật, còn $\sim(1 \ll x)$ là số có mọi bit bật ngoại trừ bit thứ $x$.

- $n ~|~ (1 \ll x)$ bật bit thứ $x$ của số $n$.
- $n ~\oplus~ (1 \ll x)$ đảo bit thứ $x$ của số $n$.
- $n ~\&~ \sim(1 \ll x)$ xóa bit thứ $x$ của số $n$.

### Kiểm tra một bit có được bật hay không

Có thể kiểm tra giá trị bit thứ $x$ bằng cách dịch số sang phải $x$ vị trí để đưa bit đó vào vị trí đơn vị, rồi lấy AND theo bit với 1 để trích xuất giá trị của nó:

```cpp
bool is_set(unsigned int number, int x) {
    return (number >> x) & 1;
}
```

### Kiểm tra một số có chia hết cho lũy thừa của 2 hay không

Dùng phép AND, ta có thể kiểm tra số $n$ chẵn hay không: nếu $n$ chẵn thì $n ~\&~ 1 = 0$, còn nếu lẻ thì $n ~\&~ 1 = 1$.
Tổng quát hơn, $n$ chia hết cho $2^{k}$ khi và chỉ khi $n ~\&~ (2^{k} − 1) = 0$.

```cpp
bool isDivisibleByPowerOf2(int n, int k) {
    int powerOf2 = 1 << k;
    return (n & (powerOf2 - 1)) == 0;
}
```

Có thể tính $2^{k}$ bằng cách dịch trái 1 vị trí $k$ lần.
Thủ thuật này hoạt động vì $2^k - 1$ là số gồm đúng $k$ bit 1.
Một số chia hết cho $2^k$ phải có các bit ở những vị trí đó bằng 0.

### Kiểm tra số nguyên có phải lũy thừa của 2 hay không

Một lũy thừa của 2 chỉ có duy nhất một bit được bật (ví dụ $32 = 0010~0000_2$), trong khi số đứng trước nó có bit đó bị xóa và mọi bit phía sau đều được bật ($31 = 0001~1111_2$).

Vì vậy, phép AND theo bit giữa một số và số đứng ngay trước nó luôn bằng 0, do chúng không có bit nào cùng được bật.
Có thể dễ dàng kiểm tra rằng điều này chỉ xảy ra với các lũy thừa của 2 và số $0$ (vốn không có bit nào được bật).

```cpp
bool isPowerOfTwo(unsigned int n) {
    return n && !(n & (n - 1));
}
```

### Xóa bit 1 ngoài cùng bên phải

Biểu thức $n ~\&~ (n-1)$ có thể dùng để tắt bit 1 ngoài cùng bên phải của số $n$.
Điều này đúng vì biểu thức $n-1$ đảo tất cả các bit sau bit 1 ngoài cùng bên phải của $n$, bao gồm cả bit đó.
Do đó, các bit này đều khác bit tương ứng trong số ban đầu; phép AND theo bit đặt tất cả chúng về 0, cho ta số $n$ ban đầu nhưng đã tắt bit 1 ngoài cùng bên phải.

Ví dụ, xét số $52 = 0011~0100_2$:

```
n         = 00110100
n-1       = 00110011
--------------------
n & (n-1) = 00110000
```

### Thuật toán Brian Kernighan

Có thể đếm số bit 1 bằng biểu thức trên.

Ý tưởng là chỉ xét các bit 1 của số nguyên: sau khi đếm một bit, ta tắt bit 1 ngoài cùng bên phải. Vì thế, vòng lặp tiếp theo sẽ xét bit 1 gần bên phải kế tiếp.

```cpp
int countSetBits(int n)
{
    int count = 0;
    while (n)
    {
        n = n & (n - 1);
        count++;
    }
    return count;
}
```

### Đếm tổng số bit 1 từ 0 đến $n$

Để đếm tổng số bit 1 của mọi số từ 0 đến $n$ (kể cả $n$), ta có thể chạy thuật toán Brian Kernighan cho tất cả các số trong đoạn đó.
Tuy nhiên, cách này sẽ bị “Time Limit Exceeded” khi nộp bài thi.

Ta có thể dùng nhận xét rằng trong các số từ $1$ đến $2^x - 1$ có tổng cộng $x \cdot 2^{x-1}$ bit 1. Có thể hình dung như sau:

```
0 ->   0 0 0 0
1 ->   0 0 0 1
2 ->   0 0 1 0
3 ->   0 0 1 1
4 ->   0 1 0 0
5 ->   0 1 0 1
6 ->   0 1 1 0
7 ->   0 1 1 1
8 ->   1 0 0 0
```

Ta thấy mọi cột ngoại trừ cột ngoài cùng bên trái đều có $4$ (tức $2^2$) bit 1.
Vì vậy, đến số $2^3 - 1$, tổng số bit 1 là $3 \cdot 2^{3-1}$.

Từ nhận xét này, ta có thể xây dựng thuật toán sau:

- Tìm số mũ lớn nhất $x$ sao cho $2^x$ nhỏ hơn hoặc bằng số đã cho.
- Dùng công thức $x \cdot 2^{x-1}$ để tính số bit 1 từ $1$ đến $2^x - 1$.
- Đếm các bit 1 ở bit có trọng số lớn nhất từ $2^x$ đến $n$ rồi cộng vào kết quả.
- Trừ $2^x$ khỏi $n$ và lặp lại các bước trên với giá trị $n$ mới.

```cpp
long long popcount_sum(unsigned n) {
    long long count = 0;
    while (n > 1) {
        int x = std::bit_width(n) - 1;
        count += (long long)x << (x - 1); // set bits below 2^x
        n -= 1u << x;
        count += n + 1;                   // leading bits of 2^x..n
    }
    return count + n;
}
```

### Một số thủ thuật khác

- $n ~\&~ (n + 1)$ xóa tất cả các bit 1 liên tiếp ở cuối: $0011~0111_2 \rightarrow 0011~0000_2$.
- $n ~|~ (n + 1)$ bật bit 0 ngoài cùng bên phải: $0011~0101_2 \rightarrow 0011~0111_2$.
- $n ~\&~ -n$ trích xuất bit 1 ngoài cùng bên phải: $0011~0100_2 \rightarrow 0000~0100_2$.

Có thể tìm thêm nhiều thủ thuật trong sách [Hacker's Delight](https://en.wikipedia.org/wiki/Hacker%27s_Delight).

### Hỗ trợ trong ngôn ngữ và trình biên dịch

Từ C++20, thư viện chuẩn [`bit`](https://en.cppreference.com/w/cpp/header/bit) hỗ trợ một số thao tác sau:

- `has_single_bit`: kiểm tra số có phải lũy thừa của 2 hay không.
- `bit_ceil` / `bit_floor`: làm tròn lên/xuống đến lũy thừa của 2 gần nhất.
- `rotl` / `rotr`: xoay các bit của số.
- `countl_zero` / `countr_zero` / `countl_one` / `countr_one`: đếm các bit 0/1 ở đầu/cuối.
- `popcount`: đếm số bit 1.

Ngoài ra, một số trình biên dịch còn có các hàm dựng sẵn hỗ trợ thao tác bit.
Ví dụ, GCC liệt kê các hàm trong tài liệu [Built-in Functions Provided by GCC](https://gcc.gnu.org/onlinedocs/gcc/Other-Builtins.html); các hàm này cũng dùng được ở những phiên bản C++ cũ hơn:

- `__builtin_popcount(unsigned int)` trả về số bit 1 (`__builtin_popcount(0b0001'0010'1100) == 4`).
- `__builtin_ffs(int)` tìm chỉ số của bit 1 đầu tiên (ngoài cùng bên phải) (`__builtin_ffs(0b0001'0010'1100) == 3`).
- `__builtin_clz(unsigned int)` đếm số bit 0 ở đầu (`__builtin_clz(0b0001'0010'1100) == 23`).
- `__builtin_ctz(unsigned int)` đếm số bit 0 ở cuối (`__builtin_ctz(0b0001'0010'1100) == 2`).
- `__builtin_parity(x)` cho biết tính chẵn lẻ của số lượng bit 1 trong biểu diễn nhị phân.

_Lưu ý rằng một số thao tác (cả hàm C++20 lẫn hàm dựng sẵn của trình biên dịch) có thể khá chậm trong GCC nếu không bật một đích trình biên dịch cụ thể bằng `#pragma GCC target("popcnt")`._

## Bài tập thực hành

* [Codeforces - Raising Bacteria](https://codeforces.com/problemset/problem/579/A)
* [Codeforces - Fedor and New Game](https://codeforces.com/problemset/problem/467/B)
* [Codeforces - And Then There Were K](https://codeforces.com/problemset/problem/1527/A)
