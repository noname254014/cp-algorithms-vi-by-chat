---
tags:
  - Original
---
# Thao tác bit { #bit-manipulation }

## Số nhị phân { #binary-number }

Một **số nhị phân** là số được biểu diễn trong hệ đếm cơ số 2 hay hệ đếm nhị phân, là phương pháp biểu diễn toán học chỉ dùng hai ký hiệu: thường là "0" (không) và "1" (một).

Ta nói một bit nào đó được **bật** (set) nếu nó bằng một, và **tắt** (cleared) nếu nó bằng không.

Số nhị phân $(a_k a_{k-1} \dots a_1 a_0)_2$ biểu diễn số:

$$(a_k a_{k-1} \dots a_1 a_0)_2 = a_k \cdot 2^k + a_{k-1} \cdot 2^{k-1} + \dots + a_1 \cdot 2^1 + a_0 \cdot 2^0.$$

Ví dụ số nhị phân $1101_2$ biểu diễn số $13$:

$$\begin{align}
1101_2 &= 1 \cdot 2^3 + 1 \cdot 2^2 + 0 \cdot 2^1 + 1 \cdot 2^0 \\
       &= 1\cdot 8 + 1 \cdot 4 + 0 \cdot 2 + 1 \cdot 1 = 13
\end{align}$$

Máy tính biểu diễn số nguyên dưới dạng số nhị phân.
Số nguyên dương (cả có dấu và không dấu) được biểu diễn chỉ bằng các chữ số nhị phân của chúng, còn số nguyên có dấu âm (có thể dương hoặc âm) thường được biểu diễn bằng [bù hai](https://en.wikipedia.org/wiki/Two%27s_complement).

```cpp
unsigned int unsigned_number = 13;
assert(unsigned_number == 0b1101);

int positive_signed_number = 13;
assert(positive_signed_number == 0b1101);

int negative_signed_number = -13;
assert(negative_signed_number == 0b1111'1111'1111'1111'1111'1111'1111'0011);
```

CPU thao tác các bit này rất nhanh với các phép toán chuyên biệt.
Với một số bài toán ta có thể tận dụng biểu diễn số nhị phân này để tăng tốc thời gian chạy.
Và với một số bài toán (thường trong tổ hợp hoặc quy hoạch động) khi ta muốn theo dõi những đối tượng nào đã được chọn từ một tập cho trước, ta chỉ cần dùng một số nguyên đủ lớn trong đó mỗi chữ số đại diện cho một đối tượng và tùy theo việc chọn hay bỏ đối tượng ta bật hoặc tắt chữ số đó.

## Các toán tử bit { #bit-operators }

Tất cả các toán tử được giới thiệu dưới đây đều tức thời (cùng tốc độ với phép cộng) trên CPU với số nguyên độ dài cố định.

### Các toán tử bitwise { #bitwise-operators }

-   $\&$ : Toán tử AND bitwise so sánh từng bit của toán hạng thứ nhất với bit tương ứng của toán hạng thứ hai. 
    Nếu cả hai bit đều là 1, bit kết quả tương ứng được bật thành 1. Ngược lại, bit kết quả tương ứng được đặt thành 0.
 	
-   $|$ : Toán tử OR inclusive bitwise so sánh từng bit của toán hạng thứ nhất với bit tương ứng của toán hạng thứ hai.
    Nếu một trong hai bit là 1, bit kết quả tương ứng được bật thành 1. Ngược lại, bit kết quả tương ứng được đặt thành 0.

-   $\oplus$ : Toán tử exclusive OR (XOR) bitwise so sánh từng bit của toán hạng thứ nhất với bit tương ứng của toán hạng thứ hai.
    Nếu một bit là 0 và bit kia là 1, bit kết quả tương ứng được bật thành 1. Ngược lại, bit kết quả tương ứng được đặt thành 0.

-   $\sim$ : Toán tử bù bitwise (NOT) đảo từng bit của một số, nếu bit được bật thì toán tử sẽ tắt nó, nếu bị tắt thì toán tử sẽ bật nó.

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

### Các toán tử dịch { #shift-operators }

Có hai toán tử để dịch bit.

-   $\gg$ Dịch một số sang phải bằng cách loại bỏ vài chữ số nhị phân cuối của số.
    Mỗi lần dịch một vị trí tương đương với phép chia nguyên cho 2, nên dịch phải $k$ vị trí tương đương với phép chia nguyên cho $2^k$.

    Ví dụ $5 \gg 2 = 101_2 \gg 2 = 1_2 = 1$ giống với $\frac{5}{2^2} = \frac{5}{4} = 1$.
    Tuy nhiên với máy tính thì dịch bit nhanh hơn rất nhiều so với thực hiện phép chia.

-   $\ll$ Dịch một số sang trái bằng cách thêm các chữ số không.
    Tương tự với dịch phải $k$ vị trí, dịch trái $k$ vị trí tương đương với phép nhân với $2^k$.

    Ví dụ $5 \ll 3 = 101_2 \ll 3 = 101000_2 = 40$ giống với $5 \cdot 2^3 = 5 \cdot 8 = 40$.

    Lưu ý rằng với số nguyên độ dài cố định điều này có nghĩa là loại bỏ các chữ số ngoài cùng bên trái, và nếu dịch quá nhiều bạn sẽ được số $0$.


## Các mẹo hữu ích { #useful-tricks }

### Bật/đảo/tắt một bit { #setflipclear-a-bit }

Dùng dịch bit và một số phép toán bitwise cơ bản ta có thể dễ dàng bật, đảo hoặc tắt một bit.
$1 \ll x$ là số chỉ có bit thứ $x$ được bật, trong khi $\sim(1 \ll x)$ là số có tất cả các bit được bật trừ bit thứ $x$.

- $n ~|~ (1 \ll x)$ bật bit thứ $x$ trong số $n$
- $n ~\oplus~ (1 \ll x)$ đảo bit thứ $x$ trong số $n$
- $n ~\&~ \sim(1 \ll x)$ tắt bit thứ $x$ trong số $n$

### Kiểm tra một bit có được bật không { #check-if-a-bit-is-set }

Giá trị của bit thứ $x$ có thể được kiểm tra bằng cách dịch số $x$ vị trí sang phải, để bit thứ $x$ nằm ở vị trí đơn vị, sau đó ta có thể trích xuất nó bằng phép AND bitwise với 1.

``` cpp
bool is_set(unsigned int number, int x) {
    return (number >> x) & 1;
}
```

### Kiểm tra số có chia hết cho lũy thừa của 2 không { #check-if-the-number-is-divisible-by-a-power-of-2 }

Dùng phép AND, ta có thể kiểm tra số $n$ có chẵn không vì $n ~\&~ 1 = 0$ nếu $n$ chẵn, và $n ~\&~ 1 = 1$ nếu $n$ lẻ.
Tổng quát hơn, $n$ chia hết cho $2^{k}$ đúng khi $n ~\&~ (2^{k} − 1) = 0$.

``` cpp
bool isDivisibleByPowerOf2(int n, int k) {
    int powerOf2 = 1 << k;
    return (n & (powerOf2 - 1)) == 0;
}
```

Ta có thể tính $2^{k}$ bằng cách dịch trái 1 đi $k$ vị trí.
Mẹo hoạt động vì $2^k - 1$ là số gồm đúng $k$ chữ số 1.
Và một số chia hết cho $2^k$ phải có các chữ số không ở những vị trí đó.

### Kiểm tra số nguyên có phải lũy thừa của 2 không { #check-if-an-integer-is-a-power-of-2 }

Một lũy thừa của hai là số chỉ có đúng một bit được bật (ví dụ $32 = 0010~0000_2$), trong khi số đứng trước nó có bit đó tắt và tất cả các bit sau nó được bật ($31 = 0001~1111_2$).
Vì vậy phép AND bitwise của một số với số đứng trước nó luôn bằng 0, vì chúng không có chữ số nào chung được bật.
Bạn có thể dễ dàng kiểm tra rằng điều này chỉ xảy ra với các lũy thừa của hai và với số $0$ vốn đã không có chữ số nào được bật.

``` cpp
bool isPowerOfTwo(unsigned int n) {
    return n && !(n & (n - 1));
}
```

### Tắt bit được bật ngoài cùng bên phải { #clear-the-right-most-set-bit }

Biểu thức $n ~\&~ (n-1)$ có thể được dùng để tắt bit được bật ngoài cùng bên phải của số $n$.
Điều này hoạt động vì biểu thức $n-1$ đảo tất cả các bit sau bit được bật ngoài cùng bên phải của $n$, bao gồm cả bit được bật ngoài cùng bên phải đó.
Vì vậy tất cả các chữ số đó khác với số gốc, và khi thực hiện AND bitwise chúng đều được đặt thành 0, cho ta số gốc $n$ với bit được bật ngoài cùng bên phải bị đảo.

Ví dụ, xét số $52 = 0011~0100_2$:

```
n         = 00110100
n-1       = 00110011
--------------------
n & (n-1) = 00110000
```

### Thuật toán Brian Kernighan { #brian-kernighans-algorithm }

Ta có thể đếm số bit được bật bằng biểu thức trên.

Ý tưởng là chỉ xét các bit được bật của một số nguyên bằng cách tắt bit được bật ngoài cùng bên phải của nó (sau khi đếm), để lần lặp tiếp theo của vòng lặp xét bit được bật ngoài cùng bên phải tiếp theo.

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

### Đếm số bit được bật đến $n$ { #count-set-bits-upto-n }
Để đếm số bit được bật của tất cả các số đến số $n$ (bao gồm), ta có thể chạy thuật toán Brian Kernighan trên tất cả các số đến $n$. Nhưng điều này sẽ dẫn đến "Time Limit Exceeded" trong các bài nộp contest. 

Ta có thể dùng thực tế rằng với các số đến $2^x$ (tức từ $1$ đến $2^x - 1$) có $x \cdot 2^{x-1}$ bit được bật. Điều này có thể hình dung như sau.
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

Ta thấy rằng tất cả các cột trừ cột ngoài cùng bên trái đều có $4$ (tức $2^2$) bit được bật mỗi cột, tức đến số $2^3 - 1$, số bit được bật là $3 \cdot 2^{3-1}$.

Với kiến thức mới này ta có thể đưa ra thuật toán sau:

- Tìm số mũ lớn nhất $x$ sao cho $2^x$ nhỏ hơn hoặc bằng số đã cho.
- Tính số bit được bật từ $1$ đến $2^x - 1$ bằng công thức $x \cdot 2^{x-1}$.
- Đếm số bit được bật ở bit quan trọng nhất từ $2^x$ đến $n$ và cộng vào.
- Trừ $2^x$ khỏi $n$ và lặp lại các bước trên với $n$ mới.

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

### Các mẹo bổ sung { #additional-tricks }

- $n ~\&~ (n + 1)$ tắt tất cả các bit 1 đuôi: $0011~0111_2 \rightarrow 0011~0000_2$.
- $n ~|~ (n + 1)$ bật bit bị tắt cuối cùng: $0011~0101_2 \rightarrow 0011~0111_2$.
- $n ~\&~ -n$ trích xuất bit được bật cuối cùng: $0011~0100_2 \rightarrow 0000~0100_2$.

Nhiều mẹo khác có thể tìm thấy trong cuốn sách [Hacker's Delight](https://en.wikipedia.org/wiki/Hacker%27s_Delight).

### Hỗ trợ ngôn ngữ và trình biên dịch { #language-and-compiler-support }

C++ hỗ trợ một số phép toán đó từ C++20 thông qua thư viện chuẩn [bit](https://en.cppreference.com/w/cpp/header/bit):

- `has_single_bit`: kiểm tra số có phải lũy thừa của hai không
- `bit_ceil` / `bit_floor`: làm tròn lên/xuống lũy thừa của hai gần nhất
- `rotl` / `rotr`: xoay các bit trong số
- `countl_zero` / `countr_zero` / `countl_one` / `countr_one`: đếm số không/một đứng đầu/đuôi
- `popcount`: đếm số bit được bật

Ngoài ra, một số trình biên dịch cũng có các hàm định sẵn hỗ trợ làm việc với bit.
Ví dụ GCC định nghĩa danh sách tại [Built-in Functions Provided by GCC](https://gcc.gnu.org/onlinedocs/gcc/Other-Builtins.html) cũng hoạt động với các phiên bản C++ cũ hơn:

- `__builtin_popcount(unsigned int)` trả về số bit được bật (`__builtin_popcount(0b0001'0010'1100) == 4`)
- `__builtin_ffs(int)` tìm chỉ số của bit được bật đầu tiên (ngoài cùng bên phải) (`__builtin_ffs(0b0001'0010'1100) == 3`)
- `__builtin_clz(unsigned int)` đếm số không đứng đầu (`__builtin_clz(0b0001'0010'1100) == 23`)
- `__builtin_ctz(unsigned int)` đếm số không đứng đuôi (`__builtin_ctz(0b0001'0010'1100) == 2`)
- ` __builtin_parity(x)` tính parity (chẵn hoặc lẻ) của số lượng bit 1 trong biểu diễn bit

_Lưu ý rằng một số phép toán (cả các hàm C++20 và các Built-in của trình biên dịch) có thể khá chậm trong GCC nếu bạn không bật target trình biên dịch cụ thể bằng `#pragma GCC target("popcnt")`._

## Bài tập thực hành { #practice-problems }

* [Codeforces - Raising Bacteria](https://codeforces.com/problemset/problem/579/A)
* [Codeforces - Fedor and New Game](https://codeforces.com/problemset/problem/467/B)
* [Codeforces - And Then There Were K](https://codeforces.com/problemset/problem/1527/A)
