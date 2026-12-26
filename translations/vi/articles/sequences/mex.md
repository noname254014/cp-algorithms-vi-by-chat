---
tags:
    - Original
title: MEX (phần tử nhỏ nhất bị loại trừ) của một dãy
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/sequences/mex.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# MEX (phần tử nhỏ nhất bị loại trừ) của một dãy

Cho một mảng $A$ có kích thước $N$. Bạn phải tìm phần tử không âm nhỏ nhất không xuất hiện trong mảng. Số đó thường được gọi là **MEX** (minimal excluded — phần tử nhỏ nhất bị loại trừ).

$$
\begin{align}
\text{mex}(\{0, 1, 2, 4, 5\}) &= 3 \\
\text{mex}(\{0, 1, 2, 3, 4\}) &= 5 \\
\text{mex}(\{1, 2, 3, 4, 5\}) &= 0 \\
\end{align}
$$

Lưu ý rằng MEX của một mảng có kích thước $N$ không bao giờ lớn hơn chính $N$.

Cách tiếp cận dễ nhất là tạo một tập hợp tất cả các phần tử trong mảng $A$, sao cho ta có thể nhanh chóng kiểm tra một số có là một phần của mảng hay không.
Sau đó ta có thể kiểm tra tất cả các số từ $0$ đến $N$, nếu số hiện tại không có trong tập hợp, trả về nó.

## Cài đặt

Thuật toán sau chạy trong thời gian $O(N \log N)$.

```{.cpp file=mex_simple}
int mex(vector<int> const& A) {
    set<int> b(A.begin(), A.end());

    int result = 0;
    while (b.count(result))
        ++result;
    return result;
}
```

Nếu một thuật toán yêu cầu tính MEX trong $O(N)$, điều đó có thể thực hiện bằng cách dùng vector boolean thay vì set.
Lưu ý rằng mảng cần lớn bằng kích thước mảng lớn nhất có thể.


```{.cpp file=mex_linear}
int mex(vector<int> const& A) {
    static bool used[MAX_N+1] = { 0 };

    // mark the given numbers
    for (int x : A) {
        if (x <= MAX_N)
            used[x] = true;
    }

    // find the mex
    int result = 0;
    while (used[result])
        ++result;
 
    // clear the array again
    for (int x : A) {
        if (x <= MAX_N)
            used[x] = false;
    }

    return result;
}
```

Cách tiếp cận này nhanh, nhưng chỉ hoạt động tốt nếu bạn chỉ cần tính MEX một lần.
Nếu bạn cần tính MEX liên tục, ví dụ vì mảng của bạn liên tục thay đổi, thì nó không hiệu quả.
Cho việc đó, ta cần một cái gì đó tốt hơn.

## MEX với các cập nhật mảng

Trong bài toán này bạn cần thay đổi các số riêng lẻ trong mảng, và tính MEX mới của mảng sau mỗi lần cập nhật như vậy.

Cần một cấu trúc dữ liệu tốt hơn xử lý các truy vấn như vậy một cách hiệu quả.

Một cách tiếp cận là lấy tần suất của mỗi số từ $0$ đến $N$, và xây dựng một cấu trúc dữ liệu dạng cây trên nó.
Ví dụ một cây đoạn hoặc một treap.
Mỗi nút biểu diễn một khoảng số, và cùng với tổng tần suất trong khoảng, bạn lưu thêm số lượng các số khác nhau trong khoảng đó.
Có thể cập nhật cấu trúc dữ liệu này trong thời gian $O(\log N)$, và cũng tìm MEX trong thời gian $O(\log N)$, bằng cách thực hiện tìm kiếm nhị phân cho MEX.
Nếu nút biểu diễn khoảng $[0, \lfloor N/2 \rfloor)$ không chứa $\lfloor N/2 \rfloor$ số khác nhau, thì một số bị thiếu và MEX nhỏ hơn $\lfloor N/2 \rfloor$, và bạn có thể đệ quy vào nhánh trái của cây. Ngược lại nó ít nhất là $\lfloor N/2 \rfloor$, và bạn có thể đệ quy vào nhánh phải của cây.

Cũng có thể dùng các cấu trúc dữ liệu thư viện chuẩn `map` và `set` (dựa trên cách tiếp cận được giải thích [ở đây](https://codeforces.com/blog/entry/81287?#comment-677837)).
Với `map` ta sẽ ghi nhớ tần suất của mỗi số, và với `set` ta biểu diễn các số hiện đang thiếu trong mảng.
Vì `set` được sắp xếp, `*set.begin()` sẽ là MEX.
Tổng cộng ta cần $O(N \log N)$ tính toán trước, và sau đó MEX có thể được tính trong $O(1)$ và một cập nhật có thể được thực hiện trong $O(\log N)$.

```{.cpp file=mex_updates}
class Mex {
private:
    map<int, int> frequency;
    set<int> missing_numbers;
    vector<int> A;

public:
    Mex(vector<int> const& A) : A(A) {
        for (int i = 0; i <= A.size(); i++)
            missing_numbers.insert(i);

        for (int x : A) {
            ++frequency[x];
            missing_numbers.erase(x);
        }
    }

    int mex() {
        return *missing_numbers.begin();
    }

    void update(int idx, int new_value) {
        if (--frequency[A[idx]] == 0)
            missing_numbers.insert(A[idx]);
        A[idx] = new_value;
        ++frequency[new_value];
        missing_numbers.erase(new_value);
    }
};
```

## Bài tập

- [AtCoder: Neq Min](https://atcoder.jp/contests/hhkb2020/tasks/hhkb2020_c)
- [Codeforces: Informatics in MAC](https://codeforces.com/contest/1935/problem/B)
- [Codeforces: Replace by MEX](https://codeforces.com/contest/1375/problem/D)
- [Codeforces: Vitya and Strange Lesson](https://codeforces.com/problemset/problem/842/D)
- [Codeforces: MEX Queries](https://codeforces.com/contest/817/problem/F)
