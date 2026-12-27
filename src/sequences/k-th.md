---
title: Thống kê bậc $K$ trong $O(N)$
tags:
  - Translated
e_maxx_link: kth_order_statistics
---

# Phần tử thống kê bậc $K$ trong $O(N)$ { #kth-order-statistic-in-on }

Cho một mảng $A$ có kích thước $N$ và một số $K$. Bài toán là tìm số lớn thứ $K$ trong mảng, tức là thống kê bậc $K$.

Ý tưởng cơ bản là dùng ý tưởng của thuật toán sắp xếp nhanh. Thực ra, thuật toán thì đơn giản; phần khó hơn là chứng minh rằng nó chạy trung bình trong $O(N)$, khác với sắp xếp nhanh.

## Cài đặt (không đệ quy) { #implementation-not-recursive }

```cpp
template <class T>
T order_statistics (std::vector<T> a, unsigned n, unsigned k)
{
    using std::swap;
    for (unsigned l=1, r=n; ; )
    {
        if (r <= l+1)
        {
            // the current part size is either 1 or 2, so it is easy to find the answer
            if (r == l+1 && a[r] < a[l])
                swap (a[l], a[r]);
            return a[k];
        }

        // ordering a[l], a[l+1], a[r]
        unsigned mid = (l + r) >> 1;
        swap (a[mid], a[l+1]);
        if (a[l] > a[r])
            swap (a[l], a[r]);
        if (a[l+1] > a[r])
            swap (a[l+1], a[r]);
        if (a[l] > a[l+1])
            swap (a[l], a[l+1]);

        // performing division
        // barrier is a[l + 1], i.e. median among a[l], a[l + 1], a[r]
        unsigned
            i = l+1,
            j = r;
        const T
            cur = a[l+1];
        for (;;)
        {
            while (a[++i] < cur) ;
            while (a[--j] > cur) ;
            if (i > j)
                break;
            swap (a[i], a[j]);
        }

        // inserting the barrier
        a[l+1] = a[j];
        a[j] = cur;
        
        // we continue to work in that part, which must contain the required element
        if (j >= k)
            r = j-1;
        if (j <= k)
            l = i;
    }
}
```

## Ghi chú { #notes }
* Thuật toán ngẫu nhiên ở trên được gọi là [quickselect](https://en.wikipedia.org/wiki/Quickselect). Bạn nên xáo trộn ngẫu nhiên $A$ trước khi gọi nó hoặc dùng một phần tử ngẫu nhiên làm phần tử chốt (pivot) để nó chạy đúng. Cũng có các thuật toán tất định giải bài toán đã nêu trong thời gian tuyến tính, chẳng hạn [median of medians](https://en.wikipedia.org/wiki/Median_of_medians).
* [std::nth_element](https://en.cppreference.com/w/cpp/algorithm/nth_element) giải bài này trong C++ nhưng cài đặt của gcc chạy trong trường hợp xấu nhất là $O(n \log n )$.
* Việc tìm $K$ phần tử nhỏ nhất có thể được quy về việc tìm phần tử thứ $K$ với chi phí thêm tuyến tính, vì chúng chính là các phần tử nhỏ hơn phần tử thứ $K$.

## Bài tập { #practice-problems }
- [Leetcode: Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/description/)
- [CODECHEF: Median](https://www.codechef.com/problems/CD1IT1)
