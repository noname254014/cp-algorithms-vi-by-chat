---
tags:
  - Translated
e_maxx_link: stacks_for_minima
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/stack_queue_modification.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Ngăn xếp cực tiểu / hàng đợi cực tiểu

Bài viết này xét ba bài toán: trước hết, biến đổi ngăn xếp để tìm phần tử nhỏ nhất trong $O(1)$; tiếp theo, làm tương tự với hàng đợi; cuối cùng, dùng các cấu trúc dữ liệu này để tìm giá trị nhỏ nhất trong mọi đoạn con có độ dài cố định của một mảng trong $O(n)$.

## Biến đổi ngăn xếp

Ta muốn biến đổi cấu trúc dữ liệu ngăn xếp sao cho có thể tìm phần tử nhỏ nhất trong ngăn xếp với thời gian $O(1)$, đồng thời giữ nguyên độ phức tạp tiệm cận của thao tác thêm và xóa phần tử. Nhắc lại, với ngăn xếp, ta chỉ thêm và xóa phần tử ở một đầu.

Để làm vậy, ngoài các phần tử trong ngăn xếp, ta lưu mỗi phần tử dưới dạng một cặp: giá trị của phần tử và giá trị nhỏ nhất trong ngăn xếp tính từ phần tử đó trở xuống.

```cpp
stack<pair<int, int>> st;
```

Rõ ràng, muốn tìm giá trị nhỏ nhất trong toàn bộ ngăn xếp, ta chỉ cần xem `stack.top().second`.

Việc thêm hoặc xóa một phần tử cũng hiển nhiên thực hiện được trong thời gian hằng số.

Cài đặt:

* Thêm phần tử:
```cpp
int new_min = st.empty() ? new_elem : min(new_elem, st.top().second);
st.push({new_elem, new_min});
```

* Xóa phần tử:
```cpp
int removed_element = st.top().first;
st.pop();
```

* Tìm giá trị nhỏ nhất:
```cpp
int minimum = st.top().second;
```

## Biến đổi hàng đợi (phương pháp 1)

Bây giờ ta muốn thực hiện các thao tác tương tự với hàng đợi: thêm phần tử ở cuối và xóa phần tử ở đầu.

Trước tiên, xét một cách đơn giản để biến đổi hàng đợi. Cách này có nhược điểm lớn: hàng đợi sau khi biến đổi không thực sự lưu tất cả các phần tử.

Ý tưởng chính là chỉ lưu những phần tử cần thiết để xác định giá trị nhỏ nhất. Cụ thể, ta duy trì hàng đợi theo thứ tự không giảm (giá trị nhỏ nhất nằm ở đầu); đồng thời, giá trị nhỏ nhất hiện tại luôn phải có mặt trong hàng đợi. Nhờ vậy, phần tử đầu hàng đợi luôn là phần tử nhỏ nhất.

Trước khi thêm phần tử mới, ta “cắt” hàng đợi: xóa ở cuối mọi phần tử lớn hơn phần tử mới, rồi thêm phần tử mới vào cuối. Thao tác này giữ nguyên thứ tự của hàng đợi và không loại bỏ phần tử hiện tại nếu ở một thời điểm sau nó có thể trở thành giá trị nhỏ nhất. Mọi phần tử bị xóa theo cách này sẽ không bao giờ có thể là giá trị nhỏ nhất.

Khi cần xóa phần tử ở đầu hàng đợi, phần tử đó có thể không còn ở đó vì đã bị loại bỏ trước khi thêm một phần tử nhỏ hơn. Vì vậy, khi xóa, ta cần biết giá trị của phần tử cần xóa. Nếu phần tử đầu hàng đợi có cùng giá trị, ta xóa nó; nếu không thì không làm gì.

Cài đặt các thao tác:

```cpp
deque<int> q;
```

* Tìm giá trị nhỏ nhất:
```cpp
int minimum = q.front();
```

* Thêm phần tử:
```cpp
while (!q.empty() && q.back() > new_element)
    q.pop_back();
q.push_back(new_element);
```

* Xóa phần tử:
```cpp
if (!q.empty() && q.front() == remove_element)
    q.pop_front();
```

Rõ ràng, trung bình mỗi thao tác chỉ mất $O(1)$ thời gian, vì mỗi phần tử chỉ được thêm và xóa nhiều nhất một lần.

## Biến đổi hàng đợi (phương pháp 2)

Đây là biến thể của phương pháp 1. Ta muốn xóa phần tử mà không cần biết giá trị của phần tử cần xóa. Có thể làm điều đó bằng cách lưu chỉ số của mỗi phần tử trong hàng đợi, đồng thời theo dõi số phần tử đã thêm và đã xóa.

```cpp
deque<pair<int, int>> q;
int cnt_added = 0;
int cnt_removed = 0;
```

* Tìm giá trị nhỏ nhất:
```cpp
int minimum = q.front().first;
```

* Thêm phần tử:
```cpp
while (!q.empty() && q.back().first > new_element)
    q.pop_back();
q.push_back({new_element, cnt_added});
cnt_added++;
```

* Xóa phần tử:
```cpp
if (!q.empty() && q.front().second == cnt_removed) 
    q.pop_front();
cnt_removed++;
```

## Biến đổi hàng đợi (phương pháp 3)

Ta xét một cách khác để biến đổi hàng đợi nhằm tìm giá trị nhỏ nhất trong $O(1)$. Cách này hơi phức tạp hơn khi cài đặt, nhưng lần này ta thực sự lưu mọi phần tử. Ta cũng có thể xóa phần tử ở đầu mà không cần biết giá trị của nó.

Ý tưởng là quy bài toán về bài toán ngăn xếp đã giải ở trên. Vì vậy, ta chỉ cần biết cách mô phỏng hàng đợi bằng hai ngăn xếp.

Ta dùng hai ngăn xếp `s1` và `s2`. Đây là các ngăn xếp đã biến đổi, nên có thể tìm giá trị nhỏ nhất trong mỗi ngăn xếp trong $O(1)$. Ta thêm phần tử mới vào `s1` và xóa phần tử khỏi `s2`. Nếu `s2` rỗng, chuyển mọi phần tử từ `s1` sang `s2` (thao tác này đảo ngược thứ tự các phần tử).

Cuối cùng, để tìm giá trị nhỏ nhất trong hàng đợi, ta chỉ cần tìm giá trị nhỏ nhất của hai ngăn xếp.

Như vậy, trung bình mỗi thao tác mất $O(1)$: mỗi phần tử được thêm vào `s1`, chuyển sang `s2` và lấy ra khỏi `s2` đúng một lần.

Cài đặt:

```cpp
stack<pair<int, int>> s1, s2;
```

* Tìm giá trị nhỏ nhất:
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

* Xóa phần tử:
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

## Tìm giá trị nhỏ nhất trong mọi đoạn con có độ dài cố định

Giả sử ta có một mảng $A$ độ dài $N$ và một số $M \le N$. Cần tìm giá trị nhỏ nhất của mỗi đoạn con độ dài $M$ trong mảng, tức là:

$$\min_{0 \le i \le M-1} A[i], \min_{1 \le i \le M} A[i], \min_{2 \le i \le M+1} A[i],~\dots~, \min_{N-M \le i \le N-1} A[i]$$

Ta cần giải bài toán trong thời gian tuyến tính, tức $O(n)$.

Có thể dùng một trong ba biến thể hàng đợi ở trên. Cách giải khá rõ ràng: thêm $M$ phần tử đầu tiên của mảng vào hàng đợi, tìm và xuất giá trị nhỏ nhất; sau đó thêm phần tử tiếp theo, xóa phần tử đầu tiên của mảng, rồi tìm và xuất giá trị nhỏ nhất, cứ tiếp tục như vậy. Vì các thao tác trên hàng đợi có thời gian trung bình hằng số, toàn bộ thuật toán có độ phức tạp $O(n)$.

## Bài tập thực hành

* [HackerRank - Queries with Fixed Length](https://www.hackerrank.com/challenges/queries-with-fixed-length/problem)
* [CSES - Sliding Window Minimum](https://cses.fi/problemset/task/3221)
* [CodeChef - Binary Land](https://www.codechef.com/MAY20A/problems/BINLAND)
