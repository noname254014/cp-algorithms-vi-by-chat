---
tags:
  - Translated
e_maxx_link: length_of_segments_union
---

# Độ dài hợp của các đoạn thẳng { #length-of-the-union-of-segments }

Cho $n$ đoạn thẳng trên một đường thẳng, mỗi đoạn được mô tả bởi cặp tọa độ $(a_{i1}, a_{i2})$.
Ta phải tìm độ dài hợp của chúng.

Thuật toán sau do Klee đề xuất năm 1977.
Nó chạy trong $O(n\log n)$ và đã được chứng minh là tối ưu về tiệm cận.

## Lời giải { #solution }

Ta lưu các đầu mút của mọi đoạn thẳng vào mảng $x$, sắp xếp theo giá trị.
Đồng thời lưu thêm thông tin đó là đầu mút trái hay đầu mút phải của đoạn.
Bây giờ ta duyệt qua mảng, giữ một bộ đếm $c$ số đoạn đang mở.
Khi phần tử hiện tại là đầu mút trái, ta tăng bộ đếm này, ngược lại ta giảm nó.
Để tính đáp án, ta lấy độ dài giữa hai giá trị $x$ liên tiếp cuối cùng $x_i - x_{i-1}$ mỗi khi tới một tọa độ mới và có ít nhất một đoạn đang mở.

## Cài đặt { #implementation }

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
