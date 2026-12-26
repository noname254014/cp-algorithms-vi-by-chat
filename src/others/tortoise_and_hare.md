---
tags:
  - Original
---

# Thuật toán Floyd tìm chu trình trong danh sách liên kết { #floyds-linked-list-cycle-finding-algorithm }

Cho một danh sách liên kết trong đó điểm bắt đầu của danh sách liên kết đó được ký hiệu là **head**, và có thể có hoặc không có chu trình. Ví dụ:

<div style="text-align: center;">
  <img src="tortoise_hare_algo.png" alt=""Danh sách liên kết có chu trình"">
</div>

Ở đây ta cần tìm ra điểm **C**, tức là điểm bắt đầu của chu trình.

## Thuật toán đề xuất { #proposed-algorithm }
Thuật toán này được gọi là **Thuật toán chu trình Floyd hay thuật toán Rùa và Thỏ**.
Để tìm ra điểm bắt đầu của chu trình, trước tiên ta cần xác định xem có chu trình tồn tại hay không.
Điều này gồm hai bước:
1. Xác định sự tồn tại của chu trình.
2. Tìm điểm bắt đầu của chu trình.

### Bước 1: Sự tồn tại của chu trình { #step-1-presence-of-the-cycle }
1. Lấy hai con trỏ $slow$ và $fast$.
2. Cả hai ban đầu đều trỏ đến đầu của danh sách liên kết.
3. $slow$ sẽ di chuyển một bước mỗi lần.
4. $fast$ sẽ di chuyển hai bước mỗi lần (nhanh gấp đôi con trỏ $slow$).
5. Kiểm tra xem tại một thời điểm nào đó chúng có trỏ đến cùng một nút trước khi một trong hai (hoặc cả hai) chạm null hay không.
6. Nếu chúng trỏ đến cùng một nút tại một thời điểm nào đó trong hành trình, điều đó cho thấy danh sách liên kết thực sự có chu trình.
7. Nếu ta nhận được null, điều đó cho thấy danh sách liên kết không có chu trình.

<div style="text-align: center;">
  <img src="tortoise_hare_cycle_found.png" alt=""Đã tìm thấy chu trình"">
</div>

Bây giờ, sau khi đã xác định được có chu trình trong danh sách liên kết hay không, cho bước tiếp theo ta cần tìm điểm bắt đầu của chu trình, tức là **C**.
### Bước 2: Điểm bắt đầu của chu trình { #step-2-starting-point-of-the-cycle }
1. Đặt lại con trỏ $slow$ về **đầu** của danh sách liên kết.
2. Di chuyển cả hai con trỏ một bước mỗi lần.
3. Điểm mà chúng gặp nhau sẽ là điểm bắt đầu của chu trình.

```java
// Presence of cycle
public boolean hasCycle(ListNode head) {
    ListNode slow = head;
    ListNode fast = head;

    while(fast != null && fast.next != null){
        slow = slow.next;
        fast = fast.next.next;
        if(slow==fast){
            return true;
        }
    }

    return false;
}
```

```java
// Assuming there is a cycle present and slow and fast are point to their meeting point
slow = head;
while(slow!=fast){
	slow = slow.next;
	fast = fast.next;
}

return slow; // the starting point of the cycle.
```

## Tại sao nó hoạt động { #why-does-it-work }

### Bước 1: Sự tồn tại của chu trình { #step-1-presence-of-the-cycle_1 }
Vì con trỏ $fast$ di chuyển với tốc độ gấp đôi $slow$, ta có thể nói rằng tại bất kỳ thời điểm nào, $fast$ sẽ đã đi được quãng đường gấp đôi $slow$.
Ta cũng có thể suy ra rằng hiệu của quãng đường đi được bởi cả hai con trỏ này tăng thêm $1$ mỗi lần.
```
slow: 0 --> 1 --> 2 --> 3 --> 4 (distance covered)
fast: 0 --> 2 --> 4 --> 6 --> 8 (distance covered)
diff: 0 --> 1 --> 2 --> 3 --> 4 (difference between distance covered by both pointers)
```
Gọi $L$ là độ dài của chu trình, và $a$ là số bước cần thiết để con trỏ $slow$ đến được lối vào của chu trình. Tồn tại một số nguyên dương $k$ ($k > 0$) sao cho $k \cdot L \geq a$.
Khi con trỏ $slow$ đã di chuyển $k \cdot L$ bước, và con trỏ $fast$ đã đi được $2 \cdot k \cdot L$ bước, cả hai con trỏ đều nằm trong chu trình. Tại thời điểm này, khoảng cách giữa chúng là $k \cdot L$. Vì độ dài chu trình vẫn là $L$, điều này có nghĩa là chúng gặp nhau tại cùng một điểm trong chu trình, dẫn đến việc chúng gặp nhau.

### Bước 2: Điểm bắt đầu của chu trình { #step-2-starting-point-of-the-cycle_1 }

Hãy thử tính quãng đường đi được bởi cả hai con trỏ cho đến điểm chúng gặp nhau trong chu trình.

<div style="text-align: center;">
  <img src="tortoise_hare_proof.png" alt=""Chứng minh"">
</div>

$slowDist = a + xL + b$            , $x\ge0$

$fastDist = a + yL + b$            , $y\ge0$

- $slowDist$ là tổng quãng đường đi được bởi con trỏ chậm.
- $fastDist$ là tổng quãng đường đi được bởi con trỏ nhanh.
- $a$ là số bước mà cả hai con trỏ cần đi để vào chu trình.
- $b$ là khoảng cách giữa **C** và **G**, tức là khoảng cách giữa điểm bắt đầu của chu trình và điểm gặp nhau của cả hai con trỏ.
- $x$ là số lần con trỏ chậm đã vòng lặp trong chu trình, bắt đầu và kết thúc tại **C**.
- $y$ là số lần con trỏ nhanh đã vòng lặp trong chu trình, bắt đầu và kết thúc tại **C**.

$fastDist = 2 \cdot (slowDist)$

$a + yL + b = 2(a + xL + b)$

Giải công thức, ta được:

$a=(y-2x)L-b$

trong đó $y-2x$ là một số nguyên

Về cơ bản điều này nghĩa là $a$ bước tương đương với việc đi một số vòng lặp đầy đủ trong chu trình rồi đi ngược lại $b$ bước.
Vì con trỏ nhanh đã đi trước lối vào chu trình $b$ bước, nếu con trỏ nhanh đi thêm $a$ bước nữa nó sẽ đến đúng lối vào của chu trình.
Và vì ta cho con trỏ chậm bắt đầu từ đầu của danh sách liên kết, sau $a$ bước nó cũng sẽ đến lối vào của chu trình. Vậy nếu cả hai cùng di chuyển $a$ bước, cả hai sẽ gặp nhau tại lối vào của chu trình.

# Bài tập: { #problems }
- [Linked List Cycle (DỄ)](https://leetcode.com/problems/linked-list-cycle/)
- [Happy Number (Dễ)](https://leetcode.com/problems/happy-number/)
- [Find the Duplicate Number (Trung bình)](https://leetcode.com/problems/find-the-duplicate-number/)
- [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/)
