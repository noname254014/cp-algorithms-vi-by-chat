---
tags:
  - Translated
e_maxx_link: balanced_ternary
---

# Hệ tam phân cân bằng {#balanced-ternary}

![Máy tính Setun sử dụng hệ tam phân cân bằng](https://earltcampbell.files.wordpress.com/2014/12/setun.jpeg?w=300)

Đây là một **hệ thống chữ số theo vị trí** không phổ biến. Điểm đặc biệt là mỗi chữ số có thể nhận một trong ba giá trị `-1`, `0` hoặc `1`. Cơ số của hệ vẫn là `3`, vì có ba giá trị chữ số hợp lệ. Do không thuận tiện khi dùng `-1` làm một chữ số, trong phần tiếp theo ta sẽ dùng ký tự `Z` để biểu diễn giá trị này. Hệ thống có vẻ khá lạ, nhưng hình minh họa cho thấy đã từng có máy tính sử dụng nó.

Dưới đây là một số số nguyên đầu tiên được biểu diễn trong hệ tam phân cân bằng:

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

Hệ này cho phép biểu diễn số âm mà không cần dấu trừ ở đầu: chỉ cần đổi dấu từng chữ số của biểu diễn số dương tương ứng.

```nohighlight
    -1   Z
    -2   Z1
    -3   Z0
    -4   ZZ
    -5   Z11
```

Lưu ý: số âm bắt đầu bằng `Z`, còn số dương bắt đầu bằng `1`.

## Thuật toán chuyển đổi {#conversion-algorithm}

Ta có thể biểu diễn một số trong **hệ tam phân cân bằng** bằng cách trước tiên chuyển nó sang hệ tam phân thông thường. Trong hệ tam phân chuẩn, các chữ số chỉ có thể là `0`, `1` hoặc `2`. Khi duyệt từ chữ số thấp nhất (bên phải) sang trái, ta giữ nguyên `0` và `1`; riêng chữ số `2` phải được đổi thành `Z` và cộng thêm `1` vào chữ số kế tiếp bên trái. Tương tự, chữ số `3` được đổi thành `0` và cộng `1` vào chữ số bên trái. Ban đầu không có chữ số `3`, nhưng nó có thể xuất hiện sau khi ta tăng một chữ số `2` ở bên trái.

**Ví dụ 1:** Chuyển đổi số `64` sang hệ tam phân cân bằng. Trước tiên, biểu diễn số này trong hệ tam phân thông thường:

$$64_{10} = 02101_{3}$$

Ta xử lý từ chữ số có trọng số nhỏ nhất (ngoài cùng bên phải):

- Các chữ số `1`, `0` và `1` được giữ nguyên vì chúng đều hợp lệ trong hệ tam phân cân bằng.
- Chữ số `2` được đổi thành `Z`, đồng thời tăng chữ số bên trái lên `1`, thu được `1Z101`.

Kết quả cuối cùng là `1Z101`.

Để kiểm tra, ta chuyển ngược về hệ thập phân bằng cách cộng các giá trị theo trọng số vị trí:

$$1Z101 = 81 \cdot 1 + 27 \cdot (-1) + 9 \cdot 1 + 3 \cdot 0 + 1 \cdot 1 = 64_{10}$$

**Ví dụ 2:** Chuyển đổi số `237` sang hệ tam phân cân bằng. Trước hết, ta viết số này trong hệ tam phân thông thường:

$$237_{10} = 22210_{3}$$

Ta tiếp tục duyệt từ phải sang trái:

- Các chữ số `0` và `1` được giữ nguyên.
- Chữ số `2` được đổi thành `Z` và tăng chữ số bên trái lên `1`, ta thu được `23Z10`.
- Chữ số `3` được đổi thành `0` và tăng chữ số bên trái lên `1`, ta thu được `30Z10`.
- Chữ số `3` tiếp theo cũng được đổi thành `0`; chữ số bên trái nó (ban đầu bằng `0`) được tăng lên `1`, ta thu được `100Z10`.

Kết quả cuối cùng là `100Z10`.

Chuyển ngược về hệ thập phân để kiểm tra:

$$100Z10 = 243 \cdot 1 + 81 \cdot 0 + 27 \cdot 0 + 9 \cdot (-1) + 3 \cdot 1 + 1 \cdot 0 = 237_{10}$$

## Bài tập luyện tập {#practice-problems}

* [Topcoder SRM 604, Div1-250](http://community.topcoder.com/stat?c=problem_statement&pm=12917&rd=15837)
