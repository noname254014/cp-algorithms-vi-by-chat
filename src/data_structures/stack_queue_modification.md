---
tags:
  - Translated
e_maxx_link: stacks_for_minima
---

# Ngăn xếp cực tiểu / Hàng đợi cực tiểu { #minimum-stack-minimum-queue }

Trong bài này chúng ta sẽ xét ba bài toán:
trước tiên chúng ta sửa đổi ngăn xếp (stack) sao cho có thể tìm phần tử nhỏ nhất của ngăn xếp trong $O(1)$, sau đó làm tương tự với hàng đợi (queue), và cuối cùng dùng các cấu trúc dữ liệu này để tìm cực tiểu trong mọi đoạn con có độ dài cố định của một mảng trong $O(n)$.

## Sửa đổi ngăn xếp { #stack-modification }

Chúng ta muốn sửa đổi cấu trúc dữ liệu ngăn xếp sao cho có thể tìm phần tử nhỏ nhất trong ngăn xếp trong thời gian $O(1)$, đồng thời vẫn giữ nguyên hành vi tiệm cận khi thêm và xóa phần tử khỏi ngăn xếp.
Nhắc lại nhanh: trên ngăn xếp ta chỉ thêm và xóa phần tử ở một đầu.

Để làm vậy, ta không chỉ lưu các phần tử trong ngăn xếp, mà lưu chúng thành cặp: chính phần tử đó và cực tiểu trong ngăn xếp bắt đầu từ phần tử này trở xuống.

```cpp
stack<pair<int, int>> st;
```

Rõ ràng việc tìm cực tiểu của toàn bộ ngăn xếp chỉ cần nhìn vào giá trị `stack.top().second`.

Cũng rõ ràng rằng việc thêm hoặc xóa một phần tử mới khỏi ngăn xếp có thể thực hiện trong thời gian hằng số.

Cài đặt:

* Thêm một phần tử:
```cpp
int new_min = st.empty() ? new_elem : min(new_elem, st.top().second);
st.push({new_elem, new_min});
```

* Xóa một phần tử:
```cpp
int removed_element = st.top().first;
st.pop();
```

* Tìm cực tiểu:
```cpp
int minimum = st.top().second;
```

## Sửa đổi hàng đợi (phương pháp 1) { #queue-modification-method-1 }

Bây giờ chúng ta muốn đạt được các thao tác tương tự với hàng đợi, tức là thêm phần tử ở cuối và xóa ở đầu.

Ở đây ta xét một phương pháp đơn giản để sửa đổi hàng đợi.
Tuy nhiên nó có một nhược điểm lớn, vì hàng đợi đã sửa đổi thực ra không lưu hết mọi phần tử.

Ý tưởng chính là chỉ lưu những phần tử trong hàng đợi cần thiết để xác định cực tiểu.
Cụ thể ta giữ hàng đợi theo thứ tự không giảm (tức là giá trị nhỏ nhất được lưu ở đầu), và tất nhiên không theo cách tùy ý, mà cực tiểu thực sự phải luôn nằm trong hàng đợi.
Như vậy phần tử nhỏ nhất sẽ luôn ở đầu hàng đợi.
Trước khi thêm một phần tử mới vào hàng đợi, chỉ cần thực hiện một "cắt":
ta sẽ xóa mọi phần tử cuối của hàng đợi lớn hơn phần tử mới, rồi sau đó thêm phần tử mới vào hàng đợi.
Như vậy ta không phá vỡ thứ tự của hàng đợi, và cũng không mất phần tử hiện tại nếu ở bất kỳ bước sau nào nó trở thành cực tiểu.
Mọi phần tử ta đã xóa không bao giờ có thể tự nó là cực tiểu, nên thao tác này được phép.
Khi ta muốn lấy một phần tử từ đầu ra, nó có thể không còn ở đó (vì ta đã xóa nó trước đó khi thêm một phần tử nhỏ hơn).
Do đó khi xóa một phần tử khỏi hàng đợi ta cần biết giá trị của phần tử đó.
Nếu đầu hàng đợi có cùng giá trị, ta có thể xóa an toàn, ngược lại ta không làm gì.

Xét các cài đặt của các thao tác trên:

```cpp
deque<int> q;
```

* Tìm cực tiểu:
```cpp
int minimum = q.front();
```

* Thêm một phần tử:
```cpp
while (!q.empty() && q.back() > new_element)
    q.pop_back();
q.push_back(new_element);
```

* Xóa một phần tử:
```cpp
if (!q.empty() && q.front() == remove_element)
    q.pop_front();
```

Rõ ràng trung bình mọi thao tác này chỉ mất thời gian $O(1)$ (vì mỗi phần tử chỉ được đẩy vào và lấy ra một lần).

## Sửa đổi hàng đợi (phương pháp 2) { #queue-modification-method-2 }

Đây là một biến thể của phương pháp 1.
Ta muốn có thể xóa phần tử mà không cần biết phải xóa phần tử nào.
Ta có thể làm được điều đó bằng cách lưu chỉ số cho mỗi phần tử trong hàng đợi.
Và ta cũng nhớ đã thêm và xóa bao nhiêu phần tử.

```cpp
deque<pair<int, int>> q;
int cnt_added = 0;
int cnt_removed = 0;
```

* Tìm cực tiểu:
```cpp
int minimum = q.front().first;
```

* Thêm một phần tử:
```cpp
while (!q.empty() && q.back().first > new_element)
    q.pop_back();
q.push_back({new_element, cnt_added});
cnt_added++;
```

* Xóa một phần tử:
```cpp
if (!q.empty() && q.front().second == cnt_removed) 
    q.pop_front();
cnt_removed++;
```

## Sửa đổi hàng đợi (phương pháp 3) { #queue-modification-method-3 }

Ở đây ta xét một cách khác để sửa đổi hàng đợi nhằm tìm cực tiểu trong $O(1)$.
Cách này phần nào phức tạp hơn để cài đặt, nhưng lần này ta thực sự lưu hết mọi phần tử.
Và ta cũng có thể xóa một phần tử từ đầu mà không cần biết giá trị của nó.

Ý tưởng là quy bài toán về bài toán ngăn xếp, vốn đã được giải quyết.
Vậy ta chỉ cần học cách mô phỏng hàng đợi bằng hai ngăn xếp.

Ta tạo hai ngăn xếp, `s1` và `s2`.
Tất nhiên các ngăn xếp này sẽ ở dạng đã sửa đổi, để ta có thể tìm cực tiểu trong $O(1)$.
Ta sẽ thêm phần tử mới vào ngăn xếp `s1`, và xóa phần tử khỏi ngăn xếp `s2`.
Nếu bất kỳ lúc nào ngăn xếp `s2` trống, ta chuyển toàn bộ phần tử từ `s1` sang `s2` (điều này về cơ bản đảo ngược thứ tự của các phần tử đó).
Cuối cùng việc tìm cực tiểu trong hàng đợi chỉ cần tìm cực tiểu của cả hai ngăn xếp.

Như vậy ta thực hiện mọi thao tác trong $O(1)$ trung bình (mỗi phần tử sẽ được thêm một lần vào ngăn xếp `s1`, chuyển một lần sang `s2`, và lấy ra một lần khỏi `s2`).

Cài đặt:

```cpp
stack<pair<int, int>> s1, s2;
```

* Tìm cực tiểu:
```cpp
if (s1.empty() || s2.empty()) 
    minimum = s1.empty() ? s2.top().second : s1.top().second;
else
    minimum = min(s1.top().second, s2.top().second);
```

* Thêm phần tử:
```cpp
int minimum = s1.empty() ? new_element : min(new_element, s1.top().second);
s1.push({new_element, minimum});
```

* Xóa một phần tử:
```cpp
if (s2.empty()) {
    while (!s1.empty()) {
        int element = s1.top().first;
        s1.pop();
        int minimum = s2.empty() ? element : min(element, s2.top().second);
        s2.push({element, minimum});
    }
}
int remove_element = s2.top().first;
s2.pop();
```

## Tìm cực tiểu cho mọi đoạn con có độ dài cố định { #finding-the-minimum-for-all-subarrays-of-fixed-length }

Giả sử ta được cho một mảng $A$ độ dài $N$ và một $M \le N$ cho trước.
Ta phải tìm cực tiểu của mỗi đoạn con độ dài $M$ trong mảng này, tức là phải tìm:

$$\min_{0 \le i \le M-1} A[i], \min_{1 \le i \le M} A[i], \min_{2 \le i \le M+1} A[i],~\dots~, \min_{N-M \le i \le N-1} A[i]$$

Ta phải giải bài toán này trong thời gian tuyến tính, tức là $O(n)$.

Ta có thể dùng bất kỳ hàng đợi đã sửa đổi nào trong ba cách trên để giải bài toán.
Lời giải khá rõ ràng:
ta thêm $M$ phần tử đầu của mảng, tìm và xuất cực tiểu của nó, rồi thêm phần tử tiếp theo vào hàng đợi và xóa phần tử đầu của mảng, tìm và xuất cực tiểu, v.v.
Vì mọi thao tác với hàng đợi được thực hiện trong thời gian hằng số trung bình, độ phức tạp của toàn bộ thuật toán sẽ là $O(n)$.

## Bài tập luyện tập { #practice-problems }
* [Queries with Fixed Length](https://www.hackerrank.com/challenges/queries-with-fixed-length/problem)
* [Sliding Window Minimum](https://cses.fi/problemset/task/3221)
* [Binary Land](https://www.codechef.com/MAY20A/problems/BINLAND)
