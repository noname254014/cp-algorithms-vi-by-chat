---
tags:
  - Original
---
# Thao tác trên bit {#bit-manipulation}

## Số nhị phân {#binary-number}

**Số nhị phân** là số được biểu diễn trong hệ cơ số 2. Đây là hệ thống biểu diễn số chỉ sử dụng hai ký hiệu, thường là `0` và `1`.

Ta gọi một bit là **được bật** (*set*) khi giá trị của nó bằng 1, và **được tắt** (*cleared*) khi giá trị của nó bằng 0.

Số nhị phân $(a_k a_{k-1} \dots a_1 a_0)_2$ biểu diễn giá trị:

$$(a_k a_{k-1} \dots a_1 a_0)_2 = a_k \cdot 2^k + a_{k-1} \cdot 2^{k-1} + \dots + a_1 \cdot 2^1 + a_0 \cdot 2^0.$$

Ví dụ, số nhị phân $1101_2$ biểu diễn số 13:

$$\begin{align}
1101_2 &= 1 \cdot 2^3 + 1 \cdot 2^2 + 0 \cdot 2^1 + 1 \cdot 2^0 \\
       &= 1\cdot 8 + 1 \cdot 4 + 0 \cdot 2 + 1 \cdot 1 = 13
\end{align}$$

Máy tính biểu diễn số nguyên dưới dạng nhị phân. Số nguyên dương (có dấu hoặc không dấu) được biểu diễn trực tiếp bằng các bit nhị phân. Số nguyên âm có dấu thường được biểu diễn bằng [mã bù hai](https://en.wikipedia.org/wiki/Two%27s_complement).

```cpp
unsigned int unsigned_number = 13;
assert(unsigned_number == 0b1101);

int positive_signed_number = 13;
assert(positive_signed_number == 0b1101);

int negative_signed_number = -13;
assert(negative_signed_number == 0b1111'1111'1111'1111'1111'1111'1111'0011);
```

CPU có thể thao tác với các bit rất nhanh bằng những phép toán chuyên dụng. Trong nhiều bài toán, ta tận dụng biểu diễn nhị phân để tăng tốc chương trình. Một ứng dụng phổ biến khác (đặc biệt trong tổ hợp và quy hoạch động) là dùng một số nguyên đủ lớn để biểu diễn tập hợp: mỗi bit tương ứng với một đối tượng; bật hoặc tắt bit đó để đánh dấu đối tượng đã được chọn hay chưa.

## Các phép toán trên bit {#bit-operators}

Đối với số nguyên có độ dài cố định, các phép toán dưới đây thường được CPU thực hiện rất nhanh, với chi phí tương đương một phép cộng.

### Các phép toán bitwise {#bitwise-operators}

- `$\&$`: Phép AND theo bit so sánh từng bit của toán hạng thứ nhất với bit tương ứng của toán hạng thứ hai. Bit kết quả bằng 1 khi **cả hai** bit đầu vào đều bằng 1; trong các trường hợp còn lại, bit kết quả bằng 0.
- `$|$`: Phép OR theo bit so sánh từng cặp bit tương ứng. Bit kết quả bằng 1 nếu **ít nhất một** trong hai bit đầu vào bằng 1; ngược lại, bit kết quả bằng 0.
- `$\oplus$`: Phép XOR theo bit so sánh từng cặp bit. Bit kết quả bằng 1 khi hai bit đầu vào khác nhau; nếu chúng giống nhau thì bit kết quả bằng 0.
- `$\sim$`: Phép NOT theo bit đảo ngược từng bit của số: bit 1 thành 0 và bit 0 thành 1.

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

### Các phép dịch bit {#shift-operators}

Có hai phép toán cơ bản để dịch bit:

- `$\gg$`: Dịch phải, tức loại bỏ một số bit ở cuối biểu diễn nhị phân. Với số nguyên không âm, mỗi lần dịch phải một vị trí tương đương phép chia nguyên cho 2; dịch phải $k$ vị trí tương đương chia nguyên cho $2^k$.

  Ví dụ: $5 \gg 2 = 101_2 \gg 2 = 1_2 = 1$, tương ứng với $\lfloor 5/2^2 \rfloor = \lfloor 5/4 \rfloor = 1$. Trên máy tính, dịch bit thường nhanh hơn thực hiện phép chia.

- `$\ll$`: Dịch trái, tức thêm các bit 0 vào phía bên phải của biểu diễn nhị phân. Dịch trái $k$ vị trí tương đương nhân với $2^k$.

  Ví dụ: $5 \ll 3 = 101_2 \ll 3 = 101000_2 = 40$, tương ứng với $5 \cdot 2^3 = 5 \cdot 8 = 40$.

  Tuy nhiên, với số nguyên có độ dài cố định, các bit vượt quá giới hạn biểu diễn có thể bị loại bỏ. Vì vậy, dịch trái quá nhiều vị trí có thể làm kết quả trở thành 0 hoặc gây hành vi không xác định tùy kiểu dữ liệu và ngôn ngữ.

## Các thủ thuật hữu ích {#useful-tricks}

### Bật, đảo hoặc tắt một bit {#set-flip-clear-a-bit}

Ta có thể bật, đảo hoặc tắt một bit bằng phép dịch bit kết hợp với một số phép toán bitwise cơ bản. Giá trị $1 \ll x$ chỉ có bit thứ $x$ được bật; còn $\sim(1 \ll x)$ có mọi bit được bật ngoại trừ bit thứ $x$.

- $n ~|~ (1 \ll x)$ bật bit thứ $x$ của số $n$.
- $n ~\oplus~ (1 \ll x)$ đảo bit thứ $x$ của số $n$.
- $n ~\&~ \sim(1 \ll x)$ tắt bit thứ $x$ của số $n$.

### Kiểm tra một bit có đang được bật hay không {#check-if-a-bit-is-set}

Ta có thể dịch số sang phải $x$ vị trí để đưa bit thứ $x$ về vị trí thấp nhất, sau đó dùng phép AND với 1 để lấy giá trị của bit đó.

``` cpp
bool is_set(unsigned int number, int x) {
    return (number >> x) & 1;
}
```

### Kiểm tra một số có chia hết cho lũy thừa của 2 hay không {#check-if-the-number-is-divisible-by-a-power-of-2}

Ta có thể dùng phép AND để kiểm tra tính chẵn lẻ: nếu $n$ chẵn thì $n ~\&~ 1 = 0$; nếu $n$ lẻ thì $n ~\&~ 1 = 1$. Tổng quát hơn, $n$ chia hết cho $2^k$ khi và chỉ khi:

$$n ~\&~ (2^k - 1) = 0.$$

``` cpp
bool isDivisibleByPowerOf2(int n, int k) {
    int powerOf2 = 1 << k;
    return (n & (powerOf2 - 1)) == 0;
}
```

Ta tính $2^k$ bằng cách dịch trái số 1 đi $k$ vị trí. Thủ thuật này hoạt động vì $2^k-1$ có đúng $k$ bit 1 ở các vị trí thấp nhất. Một số chia hết cho $2^k$ phải có toàn bộ $k$ bit tương ứng bằng 0.

### Kiểm tra một số nguyên có phải lũy thừa của 2 hay không {#check-if-an-integer-is-a-power-of-2}

Một lũy thừa của 2 chỉ có đúng một bit được bật (ví dụ $32 = 0010~0000_2$). Số đứng ngay trước nó có bit đó bằng 0 và tất cả các bit thấp hơn bằng 1 ($31 = 0001~1111_2$). Do đó, phép AND giữa một số và số liền trước nó luôn cho kết quả 0 nếu số đó là lũy thừa của 2. Tính chất này cũng đúng với số 0, vì 0 không có bit nào được bật.

``` cpp
bool isPowerOfTwo(unsigned int n) {
    return n && !(n & (n - 1));
}
```

### Tắt bit 1 ngoài cùng bên phải {#clear-the-right-most-set-bit}

Biểu thức $n ~\&~ (n-1)$ có thể dùng để tắt bit 1 ngoài cùng bên phải của số $n$. Khi trừ 1 khỏi $n$, bit 1 ngoài cùng bên phải bị đảo thành 0, còn tất cả các bit phía sau nó bị đảo từ 0 thành 1. Phép AND giữa $n$ và $n-1$ sẽ đưa các bit vừa thay đổi về 0, giữ nguyên các bit phía trước. Kết quả là số ban đầu nhưng đã tắt bit 1 ngoài cùng bên phải.

Ví dụ với số $52 = 0011~0100_2$:

```
n         = 00110100
n-1       = 00110011
--------------------
n & (n-1) = 00110000
```

### Thuật toán Brian Kernighan {#brian-kernighans-algorithm}

Ta có thể dùng biểu thức trên để đếm số bit 1 trong biểu diễn nhị phân của một số nguyên.

Ý tưởng là mỗi lần tắt bit 1 ngoài cùng bên phải, ta tăng bộ đếm lên 1. Vòng lặp tiếp theo sẽ xử lý bit 1 gần nhất còn lại ở bên trái. Quá trình kết thúc khi không còn bit 1 nào.

``` cpp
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

### Đếm tổng số bit 1 trong các số từ 0 đến $n$ {#count-set-bits-up-to-n}

Để đếm tổng số bit 1 trong biểu diễn nhị phân của tất cả các số từ 0 đến $n$ (bao gồm cả $n$), ta có thể chạy thuật toán Brian Kernighan cho từng số. Tuy nhiên, cách làm này thường quá chậm và dễ dẫn đến lỗi *Time Limit Exceeded* khi nộp bài thi.

Ta có tính chất: trong các số từ $0$ đến $2^x-1$, tổng số bit 1 là $x \cdot 2^{x-1}$. Có thể quan sát điều này qua bảng sau:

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

Ta thấy mỗi cột, ngoại trừ cột ngoài cùng bên trái, đều có 4 bit 1. Nói cách khác, trong các số từ 0 đến $2^3-1$, tổng số bit 1 là $3 \cdot 2^{3-1}$.

Từ đó, ta xây dựng thuật toán như sau:

1. Tìm số mũ lớn nhất $x$ sao cho $2^x \le n$.
2. Tính tổng số bit 1 trong các số từ $0$ đến $2^x-1$ bằng công thức $x \cdot 2^{x-1}$.
3. Cộng thêm số bit 1 ở vị trí cao nhất trong đoạn từ $2^x$ đến $n$.
4. Trừ $2^x$ khỏi $n$ rồi tiếp tục xử lý với giá trị mới.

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

### Một số thủ thuật khác {#additional-tricks}

- $n ~\&~ (n + 1)$ tắt toàn bộ các bit 1 liên tiếp ở cuối: $0011~0111_2 \rightarrow 0011~0000_2$.
- $n ~|~ (n + 1)$ bật bit 0 đầu tiên tính từ bên phải: $0011~0101_2 \rightarrow 0011~0111_2$.
- $n ~\&~ -n$ trích xuất bit 1 ngoài cùng bên phải: $0011~0100_2 \rightarrow 0000~0100_2$.

Bạn có thể tìm thêm nhiều thủ thuật trong sách [Hacker's Delight](https://en.wikipedia.org/wiki/Hacker%27s_Delight).

### Hỗ trợ từ ngôn ngữ lập trình và trình biên dịch {#language-and-compiler-support}

Từ C++20, thư viện chuẩn [`<bit>`](https://en.cppreference.com/w/cpp/header/bit) cung cấp một số hàm hỗ trợ thao tác bit:

- `has_single_bit`: kiểm tra một số có phải lũy thừa của 2 hay không.
- `bit_ceil` / `bit_floor`: làm tròn lên hoặc xuống đến lũy thừa của 2 gần nhất.
- `rotl` / `rotr`: xoay vòng các bit sang trái hoặc phải.
- `countl_zero` / `countr_zero` / `countl_one` / `countr_one`: đếm số bit 0 hoặc bit 1 liên tiếp ở đầu/cuối biểu diễn.
- `popcount`: đếm số bit 1.

Ngoài ra, một số trình biên dịch cung cấp các hàm dựng sẵn để thao tác với bit. Ví dụ, GCC có danh sách [Built-in Functions Provided by GCC](https://gcc.gnu.org/onlinedocs/gcc/Other-Builtins.html), trong đó có các hàm dùng được cả ở những phiên bản C++ cũ hơn:

- `__builtin_popcount(unsigned int)` trả về số bit 1 (`__builtin_popcount(0b0001'0010'1100) == 4`).
- `__builtin_ffs(int)` trả về vị trí của bit 1 đầu tiên tính từ bên phải (`__builtin_ffs(0b0001'0010'1100) == 3`).
- `__builtin_clz(unsigned int)` đếm số bit 0 ở đầu (`__builtin_clz(0b0001'0010'1100) == 23`).
- `__builtin_ctz(unsigned int)` đếm số bit 0 ở cuối (`__builtin_ctz(0b0001'0010'1100) == 2`).
- `__builtin_parity(x)` trả về tính chẵn/lẻ của số lượng bit 1 trong biểu diễn của $x$.

_Lưu ý: Một số phép toán (cả hàm trong C++20 lẫn hàm dựng sẵn của trình biên dịch) có thể chạy khá chậm trong GCC nếu không bật mục tiêu biên dịch phù hợp, chẳng hạn `#pragma GCC target("popcnt")`._

## Bài tập luyện tập {#practice-problems}

* [Codeforces - Raising Bacteria](https://codeforces.com/problemset/problem/579/A)
* [Codeforces - Fedor and New Game](https://codeforces.com/problemset/problem/467/B)
* [Codeforces - And Then There Were K](https://codeforces.com/problemset/problem/1527/A)
