---
tags:
  - Translated
e_maxx_link: stoer_wagner_mincut
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/stoer_wagner_mincut.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Lát cắt nhỏ nhất — Thuật toán Stoer-Wagner

## Phát biểu bài toán

Cho một đồ thị vô hướng có trọng số $G$ với $n$ đỉnh và $m$ cạnh. Một lát cắt $C$ là một tập con không rỗng, không toàn bộ các đỉnh (thực chất, một lát cắt là một phép chia các đỉnh thành hai tập không rỗng: các đỉnh thuộc $C$ và tất cả các đỉnh còn lại). Trọng số của một lát cắt là tổng trọng số của các cạnh băng qua lát cắt, tức là các cạnh có đúng một đầu mút trong $C$:

$$ w(C) = \sum_{\substack{(v,u) \in E \\ u \in C,\ v \not\in C}} c(v,u), $$

trong đó $E$ ký hiệu tập tất cả các cạnh của đồ thị $G$, và $c(v,u)$ là trọng số của cạnh $(v,u)$.

Bài toán là tìm một **lát cắt có trọng số nhỏ nhất**.

Đôi khi bài toán này được gọi là “lát cắt nhỏ nhất toàn cục” — trái ngược với bài toán trong đó một đỉnh nguồn và một đỉnh bể được cho trước, và ta phải tìm lát cắt nhỏ nhất $C$ chứa bể nhưng không chứa nguồn. Lát cắt nhỏ nhất toàn cục bằng giá trị nhỏ nhất trong số các lát cắt có chi phí nhỏ nhất trên tất cả các cặp nguồn-bể có thể.

Mặc dù bài toán này có thể được giải bằng thuật toán dòng chảy cực đại (bằng cách chạy nó $O(n^2)$ lần cho tất cả các cặp nguồn và bể có thể), dưới đây ta mô tả một thuật toán đơn giản và nhanh hơn nhiều, được Mechthild Stoer và Frank Wagner đề xuất vào năm 1994.

Nói chung, các vòng lặp và cạnh song song được phép, mặc dù các vòng lặp hiển nhiên không ảnh hưởng đến kết quả theo bất kỳ cách nào, và các cạnh song song luôn có thể được thay bằng một cạnh đơn với trọng số kết hợp của chúng. Vì vậy, để đơn giản, ta sẽ giả sử đồ thị đầu vào không chứa vòng lặp hay cạnh song song.

## Mô tả thuật toán

**Ý tưởng cơ bản** của thuật toán rất đơn giản. Ta lặp lại một cách lặp quy trình sau: tìm lát cắt nhỏ nhất giữa một cặp đỉnh $s$ và $t$ nào đó, rồi hợp nhất hai đỉnh này thành một (nối các danh sách kề của chúng). Cuối cùng, sau $n-1$ vòng lặp, đồ thị sẽ bị nén thành một đỉnh duy nhất và quá trình dừng. Sau đó, đáp án là giá trị nhỏ nhất trong số tất cả $n-1$ lát cắt tìm được. Thật vậy, ở mỗi giai đoạn thứ $i$, lát cắt nhỏ nhất tìm được $C_i$ giữa các đỉnh $s_i$ và $t_i$ hoặc là lát cắt nhỏ nhất toàn cục mong muốn, hoặc ngược lại, việc đặt $s_i$ và $t_i$ vào các tập khác nhau là bất lợi, nên ta không làm xấu đi điều gì bằng cách hợp nhất hai đỉnh này thành một.

Như vậy ta đã quy bài toán về bài toán sau: cho một đồ thị, tìm **lát cắt nhỏ nhất giữa một cặp đỉnh $s$ và $t$ bất kỳ**. Để giải bài toán này, quy trình sau cũng lặp đã được đề xuất. Ta giới thiệu một tập đỉnh $A$, ban đầu chứa một đỉnh tùy ý. Ở mỗi bước, ta tìm đỉnh **liên kết mạnh nhất** với tập $A$, tức là đỉnh $v \not\in A$ mà đại lượng sau là lớn nhất:

$$ w(v,A) = \sum_{\substack{(v,u) \in E \\ u \in A}} c(v,u) $$

(tức là tổng trọng số của các cạnh có một đầu mút tại $v$ và đầu kia trong $A$ là lớn nhất).

Lại một lần nữa, quá trình này kết thúc sau $n-1$ vòng lặp, khi tất cả các đỉnh đã chuyển vào tập $A$ (nhân tiện, quá trình này rất giống [thuật toán Prim](mst_prim.md)). Sau đó, như **định lý Stoer-Wagner** khẳng định, nếu ta ký hiệu $s$ và $t$ là hai đỉnh cuối cùng được thêm vào $A$, lát cắt nhỏ nhất giữa các đỉnh $s$ và $t$ gồm đúng một đỉnh — $t$. Chứng minh định lý này sẽ được đưa ra ở phần tiếp theo (như thường thấy, bản thân nó không góp phần gì vào việc hiểu thuật toán).

Vậy **sơ đồ tổng thể của thuật toán Stoer-Wagner** như sau. Thuật toán gồm $n-1$ pha. Ở mỗi pha, tập $A$ ban đầu được đặt chứa một đỉnh nào đó, và các trọng số ban đầu $w(v,A)$ của các đỉnh được tính. Sau đó là $n-1$ vòng lặp, trong mỗi vòng đỉnh $u$ có giá trị $w(v,A)$ lớn nhất được chọn và thêm vào tập $A$, sau đó các giá trị $w$ của các đỉnh còn lại được tính lại (cho việc đó, hiển nhiên ta phải duyệt qua tất cả các cạnh trong danh sách kề của đỉnh $u$ được chọn). Sau khi thực hiện tất cả các vòng lặp, ta ghi vào $s$ và $t$ hai đỉnh được thêm cuối cùng, và giá trị $w(t,A \setminus t)$ có thể được lấy làm chi phí của lát cắt nhỏ nhất tìm được giữa $s$ và $t$. Sau đó ta so sánh lát cắt nhỏ nhất tìm được với đáp án hiện tại, và nếu nó nhỏ hơn, ta cập nhật đáp án, và chuyển sang pha tiếp theo.

Nếu ta không dùng cấu trúc dữ liệu phức tạp nào, phần quan trọng nhất là tìm đỉnh có giá trị $w$ lớn nhất. Nếu ta làm điều này trong $O(n)$, thì, vì có $n-1$ pha với $n-1$ vòng lặp mỗi pha, **độ phức tạp kết quả của thuật toán** là $O(n^3)$.

Nếu ta dùng **heap Fibonacci** để tìm đỉnh có giá trị $w$ lớn nhất (cho phép tăng giá trị khóa trong $O(1)$ trung bình và trích xuất phần tử lớn nhất trong $O(\log n)$ trung bình), thì tất cả các phép toán liên quan đến tập $A$ trong một pha được thực hiện trong $O(m + n \log n)$. Độ phức tạp kết quả của thuật toán trong trường hợp này là $O(n m + n^2 \log n)$.

## Chứng minh định lý Stoer-Wagner

Hãy nhắc lại phát biểu của định lý này. Nếu ta thêm tất cả các đỉnh vào tập $A$ từng cái một, mỗi lần thêm đỉnh liên kết mạnh nhất với tập này, sau đó ký hiệu đỉnh được thêm áp chót là $s$ và đỉnh cuối cùng là $t$. Khi đó lát cắt $s$-$t$ nhỏ nhất gồm đúng một đỉnh — $t$.

Để chứng minh, hãy xét một lát cắt $s$-$t$ bất kỳ $C$ và chỉ ra rằng trọng số của nó không thể nhỏ hơn trọng số của lát cắt gồm một đỉnh duy nhất $t$:

$$ w(\{t\}) \le w(C). $$

Để làm điều này, ta chứng minh sự kiện sau. Gọi $A_v$ là trạng thái của tập $A$ ngay trước khi thêm đỉnh $v$. Gọi $C_v$ là lát cắt của tập $A_v \cup \{v\}$ được cảm sinh bởi lát cắt $C$ (nói đơn giản, $C_v$ bằng giao của hai tập đỉnh này). Tiếp theo, đỉnh $v$ được gọi là hoạt động (với lát cắt $C$) nếu đỉnh $v$ và đỉnh được thêm trước đó thuộc các phần khác nhau của lát cắt $C$. Khi đó, ta khẳng định, với mọi đỉnh $v$ hoạt động, bất đẳng thức sau đúng:

$$ w(v,A_v) \le w(C_v). $$

Đặc biệt, $t$ là một đỉnh hoạt động (vì đỉnh được thêm trước nó là $s$), và với $v = t$ bất đẳng thức này trở thành phát biểu của định lý:

$$ w(t,A_t) = w(\{t\}) \le w(C_t) = w(C). $$

Vậy, ta sẽ chứng minh bất đẳng thức này bằng quy nạp toán học.

Với đỉnh hoạt động đầu tiên $v$, bất đẳng thức đúng (hơn nữa, nó trở thành đẳng thức) — vì tất cả các đỉnh của $A_v$ thuộc một phần của lát cắt, và $v$ thuộc phần kia.

Bây giờ giả sử bất đẳng thức này đúng với tất cả các đỉnh hoạt động cho đến một đỉnh $v$ nào đó; hãy chứng minh nó cho đỉnh hoạt động tiếp theo $u$. Để làm điều này, biến đổi vế trái:

$$ w(u,A_u) \equiv w(u,A_v) + w(u,A_u \setminus A_v). $$

Trước tiên, lưu ý rằng:

$$ w(u,A_v) \le w(v,A_v), $$

điều này suy ra từ việc khi tập $A$ bằng $A_v$, đỉnh được thêm vào nó chính xác là $v$ chứ không phải $u$, nghĩa là nó có giá trị $w$ lớn nhất.

Tiếp theo, vì $w(v,A_v) \le w(C_v)$ theo giả thiết quy nạp, ta thu được:

$$ w(u,A_v) \le w(C_v), $$

từ đó ta có:

$$ w(u,A_u) \le w(C_v) + w(u,A_u \setminus A_v). $$

Bây giờ lưu ý rằng đỉnh $u$ và tất cả các đỉnh của $A_u \setminus A_v$ nằm ở các phần khác nhau của lát cắt $C$, nên đại lượng $w(u,A_u \setminus A_v)$ ký hiệu tổng trọng số của các cạnh được tính trong $w(C_u)$ nhưng chưa được tính trong $w(C_v)$, từ đó ta được:

$$ w(u,A_u) \le w(C_v) + w(u,A_u \setminus A_v) \le w(C_u), $$

như yêu cầu.

Ta đã chứng minh quan hệ $w(v,A_v) \le w(C_v)$, và, như đã đề cập ở trên, toàn bộ định lý suy ra từ nó.

## Cài đặt

Đối với cài đặt đơn giản và rõ ràng nhất (với độ phức tạp $O(n^3)$), đồ thị được biểu diễn dưới dạng ma trận kề. Đáp án được lưu trong các biến `best_cost` và `best_cut` (chi phí của lát cắt nhỏ nhất và các đỉnh chứa trong nó).

Với mỗi đỉnh, mảng `exist` lưu xem nó còn tồn tại hay không, hay nó đã bị hợp nhất với một đỉnh khác nào đó. Danh sách `v[i]` cho mỗi đỉnh đã nén $i$ lưu số của các đỉnh gốc đã được nén vào đỉnh $i$ này.

Thuật toán gồm $n-1$ pha (vòng lặp qua biến `ph`). Ở mỗi pha, tất cả các đỉnh ban đầu nằm ngoài tập $A$, nên mảng `in_a` được điền bằng các số 0, và các mức liên kết $w$ của tất cả các đỉnh bằng 0. Trong mỗi $n-\mathrm{ph}$ vòng lặp, đỉnh `sel` có giá trị $w$ lớn nhất được tìm. Nếu đây là vòng lặp cuối, đáp án được cập nhật nếu cần, và hai đỉnh được chọn áp chót `prev` và cuối cùng `sel` được hợp nhất thành một. Nếu vòng lặp không phải là cuối cùng, thì `sel` được thêm vào tập $A$, sau đó các trọng số của tất cả các đỉnh còn lại được tính lại.

Lưu ý rằng thuật toán “phá hỏng” đồ thị `g` trong quá trình hoạt động, nên nếu bạn vẫn cần nó sau đó, bạn phải lưu một bản sao của nó trước khi gọi hàm.

```{.cpp file=stoer_wagner_mincut}
const int MAXN = 500;
int n;
long long g[MAXN][MAXN];
long long best_cost = (1LL << 62);
vector<int> best_cut;

void mincut() {
    vector<int> v[MAXN];
    for (int i = 0; i < n; ++i)
        v[i].assign(1, i);
    long long w[MAXN];
    bool exist[MAXN], in_a[MAXN];
    memset(exist, true, sizeof exist);
    for (int ph = 0; ph < n - 1; ++ph) {
        memset(in_a, false, sizeof in_a);
        memset(w, 0, sizeof w);
        for (int it = 0, prev; it < n - ph; ++it) {
            int sel = -1;
            for (int i = 0; i < n; ++i)
                if (exist[i] && !in_a[i] && (sel == -1 || w[i] > w[sel]))
                    sel = i;
            if (it == n - ph - 1) {
                if (w[sel] < best_cost) {
                    best_cost = w[sel];
                    best_cut = v[sel];
                }
                v[prev].insert(v[prev].end(), v[sel].begin(), v[sel].end());
                for (int i = 0; i < n; ++i)
                    g[prev][i] = g[i][prev] += g[sel][i];
                exist[sel] = false;
            } else {
                in_a[sel] = true;
                for (int i = 0; i < n; ++i)
                    w[i] += g[sel][i];
                prev = sel;
            }
        }
    }
}
```

## Tài liệu tham khảo

- [Mechthild Stoer, Frank Wagner. A Simple Min-Cut Algorithm. Journal of the ACM, 44(4):585-591, 1997](https://dl.acm.org/doi/10.1145/263867.263872)
- [Kurt Mehlhorn, Christian Uhrig. The minimum cut algorithm of Stoer and Wagner [1995]](https://www.researchgate.net/publication/2483703_The_minimum_cut_algorithm_of_Stoer_and_Wagner)
