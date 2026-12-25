---
tags:
  - Translated
e_maxx_link: balanced_ternary
---

# Hệ tam phân cân bằng { #balanced-ternary }

!["Setun computer using Balanced Ternary system"](https://earltcampbell.files.wordpress.com/2014/12/setun.jpeg?w=300)

Đây là một **hệ đếm** vị trí không chuẩn nhưng vẫn là hệ vị trí. Đặc điểm của nó là các chữ số có thể nhận một trong các giá trị `-1`, `0` và `1`.
Tuy nhiên, cơ số vẫn là `3` (vì có ba giá trị có thể). Vì không tiện để viết `-1` như một chữ số,
ta sẽ dùng chữ cái `Z` cho mục đích này. Nếu bạn nghĩ đây là một hệ khá kỳ lạ - hãy nhìn vào bức ảnh - đây là một trong những
máy tính sử dụng nó.

Dưới đây là một vài số đầu tiên viết trong hệ tam phân cân bằng:

```nohighlight
    0    0
    1    1
    2    1Z
    3    10
    4    11
    5    1ZZ
    6    1Z0
    7    1Z1
    8    10Z
    9    100
```

Hệ này cho phép bạn viết các giá trị âm mà không cần dấu trừ đứng đầu: bạn chỉ cần đảo các chữ số trong bất kỳ số dương nào.

```nohighlight
    -1   Z
    -2   Z1
    -3   Z0
    -4   ZZ
    -5   Z11
```

Lưu ý rằng số âm bắt đầu bằng `Z` và số dương bắt đầu bằng `1`.

## Thuật toán chuyển đổi { #conversion-algorithm }

Dễ dàng biểu diễn một số cho trước trong **hệ tam phân cân bằng** bằng cách tạm thời biểu diễn nó trong hệ tam phân thông thường. Khi giá trị
ở hệ tam phân chuẩn, các chữ số của nó là `0` hoặc `1` hoặc `2`. Duyệt từ chữ số thấp nhất ta có thể an toàn bỏ qua bất kỳ `0` và `1` nào,
tuy nhiên `2` phải được chuyển thành `Z` với việc cộng `1` vào chữ số tiếp theo. Các chữ số `3` phải được chuyển thành `0` theo cùng điều kiện -
các chữ số như vậy không có trong số ban đầu nhưng chúng có thể xuất hiện sau khi tăng một số `2`.

**Ví dụ 1:** Hãy chuyển `64` sang hệ tam phân cân bằng. Trước hết ta dùng hệ tam phân thông thường để viết lại số:

$$ 64_{10} = 02101_{3} $$

Hãy xử lý nó từ chữ số ít quan trọng nhất (bên phải nhất):

- `1`, `0` và `1` được bỏ qua như cũ. (Vì `0` và `1` được phép trong hệ tam phân cân bằng)
- `2` được chuyển thành `Z` tăng chữ số bên trái của nó, nên ta được `1Z101`.

Kết quả cuối cùng là `1Z101`.

Hãy chuyển nó trở lại hệ thập phân bằng cách cộng các giá trị vị trí có trọng số:

$$ 1Z101 = 81 \cdot 1 + 27 \cdot (-1) + 9 \cdot 1 + 3 \cdot 0 + 1 \cdot 1 = 64_{10} $$

**Ví dụ 2:** Hãy chuyển `237` sang hệ tam phân cân bằng. Trước hết ta dùng hệ tam phân thông thường để viết lại số:

$$ 237_{10} = 22210_{3} $$

Hãy xử lý nó từ chữ số ít quan trọng nhất (bên phải nhất):

- `0` và `1` được bỏ qua như cũ. (Vì `0` và `1` được phép trong hệ tam phân cân bằng)
- `2` được chuyển thành `Z` tăng chữ số bên trái của nó, nên ta được `23Z10`.
- `3` được chuyển thành `0` tăng chữ số bên trái của nó, nên ta được `30Z10`.
- `3` được chuyển thành `0` tăng chữ số bên trái (mặc định là `0`), và vì vậy ta được `100Z10`.

Kết quả cuối cùng là `100Z10`.

Hãy chuyển nó trở lại hệ thập phân bằng cách cộng các giá trị vị trí có trọng số:

$$ 100Z10 = 243 \cdot 1 + 81 \cdot 0 + 27 \cdot 0 + 9 \cdot (-1) + 3 \cdot 1 + 1 \cdot 0 = 237_{10} $$

## Bài tập thực hành { #practice-problems }

* [Topcoder SRM 604, Div1-250](http://community.topcoder.com/stat?c=problem_statement&pm=12917&rd=15837)
