---
tags:
  - Translated
e_maxx_link: balanced_ternary
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/balanced-ternary.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Hệ tam phân cân bằng

!["Máy tính Setun sử dụng hệ tam phân cân bằng"](https://earltcampbell.files.wordpress.com/2014/12/setun.jpeg?w=300)

Đây là một **hệ đếm theo vị trí** không phổ biến. Điểm đặc biệt là mỗi chữ số có thể nhận một trong ba giá trị `-1`, `0` và `1`. Tuy vậy, cơ số của hệ vẫn là `3`, vì có ba giá trị chữ số. Do không tiện dùng `-1` làm chữ số, trong phần tiếp theo ta sẽ dùng chữ cái `Z` để biểu diễn giá trị này. Nếu thấy hệ đếm này khá kỳ lạ, hãy xem hình: đây là một trong những máy tính từng sử dụng nó.

Dưới đây là một số số đầu tiên viết trong hệ tam phân cân bằng:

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

Hệ này cho phép biểu diễn số âm mà không cần dấu trừ ở đầu: chỉ cần đổi dấu tất cả các chữ số của số dương tương ứng.

```nohighlight
    -1   Z
    -2   Z1
    -3   Z0
    -4   ZZ
    -5   Z11
```

Lưu ý: số âm bắt đầu bằng `Z`, còn số dương bắt đầu bằng `1`.

## Thuật toán chuyển đổi

Có thể biểu diễn một số trong **hệ tam phân cân bằng** bằng cách tạm thời viết số đó trong hệ tam phân thông thường. Trong hệ tam phân chuẩn, các chữ số chỉ có thể là `0`, `1` hoặc `2`. Khi duyệt từ chữ số thấp nhất, ta giữ nguyên các chữ số `0` và `1`; còn chữ số `2` được đổi thành `Z` và cộng thêm `1` vào chữ số kế tiếp. Tương tự, chữ số `3` được đổi thành `0` và cộng `1` vào chữ số kế tiếp. Chữ số `3` không xuất hiện trong biểu diễn ban đầu, nhưng có thể phát sinh khi cộng nhớ từ một chữ số `2`.

**Ví dụ 1:** Chuyển `64` sang hệ tam phân cân bằng. Trước tiên, viết số đó trong hệ tam phân thông thường:

$$ 64_{10} = 02101_{3} $$

Ta xử lý từ chữ số có trọng số nhỏ nhất (chữ số ngoài cùng bên phải):

- Giữ nguyên các chữ số `1`, `0` và `1` (vì `0` và `1` đều hợp lệ trong hệ tam phân cân bằng).
- Đổi `2` thành `Z` và cộng `1` vào chữ số bên trái, thu được `1Z101`.

Kết quả cuối cùng là `1Z101`.

Đổi ngược về hệ thập phân bằng cách cộng các giá trị theo trọng số vị trí:

$$ 1Z101 = 81 \cdot 1 + 27 \cdot (-1) + 9 \cdot 1 + 3 \cdot 0 + 1 \cdot 1 = 64_{10} $$

**Ví dụ 2:** Chuyển `237` sang hệ tam phân cân bằng. Trước tiên, viết số đó trong hệ tam phân thông thường:

$$ 237_{10} = 22210_{3} $$

Ta xử lý từ chữ số có trọng số nhỏ nhất (chữ số ngoài cùng bên phải):

- Giữ nguyên các chữ số `0` và `1` (vì `0` và `1` đều hợp lệ trong hệ tam phân cân bằng).
- Đổi `2` thành `Z` và cộng `1` vào chữ số bên trái, thu được `23Z10`.
- Đổi `3` thành `0` và cộng `1` vào chữ số bên trái, thu được `30Z10`.
- Đổi `3` thành `0` và cộng `1` vào chữ số bên trái (chữ số này mặc định là `0`), thu được `100Z10`.

Kết quả cuối cùng là `100Z10`.

Đổi ngược về hệ thập phân bằng cách cộng các giá trị theo trọng số vị trí:

$$ 100Z10 = 243 \cdot 1 + 81 \cdot 0 + 27 \cdot 0 + 9 \cdot (-1) + 3 \cdot 1 + 1 \cdot 0 = 237_{10} $$

## Bài tập thực hành

* [Topcoder SRM 604, Div1-250](http://community.topcoder.com/stat?c=problem_statement&pm=12917&rd=15837)
