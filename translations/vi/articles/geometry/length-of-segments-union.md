---
tags:
  - Translated
e_maxx_link: length_of_segments_union
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/length-of-segments-union.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Độ dài của sự kết hợp các phân đoạn

Cho các đoạn $n$ trên một dòng, mỗi đoạn được mô tả bằng một cặp tọa độ $(a_{i1}, a_{i2})$.
Chúng ta phải tìm độ dài của sự kết hợp của họ.

Thuật toán sau đây được Klee đề xuất vào năm 1977.
Nó hoạt động trong $O(n\log n)$ và đã được chứng minh là tối ưu tiệm cận.

## Giải pháp

Chúng tôi lưu trữ trong một mảng $x$ điểm cuối của tất cả các phân đoạn được sắp xếp theo giá trị của chúng.
Ngoài ra, chúng tôi còn lưu trữ xem đó là đầu bên trái hay đầu bên phải của một đoạn.
Bây giờ chúng ta lặp lại mảng, giữ một bộ đếm $c$ của các phân đoạn hiện đang mở.
Bất cứ khi nào phần tử hiện tại ở đầu bên trái, chúng tôi sẽ tăng bộ đếm này và nếu không thì chúng tôi sẽ giảm nó.
Để tính toán câu trả lời, chúng tôi lấy độ dài giữa hai giá trị $x$ cuối cùng $x_i - x_{i-1}$ bất cứ khi nào chúng tôi đến tọa độ mới và ít nhất một đoạn hiện đang mở.

## Triển khai

```cpp
int length_union(const vector<pair<int, int>> &a) {
    int n = a.size();
    vector<pair<int, bool>> x(n*2);
    for (int i = 0; i < n; i++) {
        x[i*2] = {a[i].first, false};
        x[i*2+1] = {a[i].second, true};
    }

    sort(x.begin(), x.end());

    int result = 0;
    int c = 0;
    for (int i = 0; i < n * 2; i++) {
        if (i > 0 && x[i].first > x[i-1].first && c > 0)
            result += x[i].first - x[i-1].first;
        if (x[i].second)
            c--;
        else
            c++;
    }
    return result;
}
```
