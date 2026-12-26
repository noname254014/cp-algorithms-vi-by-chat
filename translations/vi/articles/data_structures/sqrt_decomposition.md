---
tags:
  - Translated
e_maxx_link: sqrt_decomposition
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/sqrt_decomposition.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Phân rã căn bậc hai

Phân rã căn bậc hai là một phương pháp (hoặc cấu trúc dữ liệu) cho phép thực hiện một số thao tác phổ biến — chẳng hạn tính tổng, tìm giá trị nhỏ nhất/lớn nhất trên mảng con — trong $O(\sqrt n)$ thao tác, nhanh hơn đáng kể so với thuật toán trực tiếp có độ phức tạp $O(n)$.

Trước tiên, ta mô tả cấu trúc dữ liệu cho một ứng dụng đơn giản. Sau đó, ta khái quát hóa để giải một số bài toán khác và cuối cùng xét một cách dùng hơi khác của ý tưởng này: chia các truy vấn đầu vào thành những khối căn bậc hai.

## Cấu trúc dữ liệu dựa trên phân rã căn bậc hai

Cho mảng $a[0 \dots n-1]$. Hãy cài đặt cấu trúc dữ liệu cho phép tính tổng các phần tử $a[l \dots r]$ với $l,r$ bất kỳ trong $O(\sqrt n)$ thao tác.

### Mô tả

Ý tưởng cơ bản của phân rã căn bậc hai là tiền xử lý. Ta chia mảng $a$ thành các khối có độ dài xấp xỉ $\sqrt n$ và tính trước tổng các phần tử trong mỗi khối $i$, lưu vào $b[i]$.

Có thể chọn cả kích thước khối lẫn số khối bằng $\sqrt n$ làm tròn lên:

$$ s = \lceil \sqrt n \rceil $$

Khi đó, mảng $a$ được chia thành các khối như sau:

$$ \underbrace{a[0], a[1], \dots, a[s-1]}_{\text{b[0]}}, \underbrace{a[s], \dots, a[2s-1]}_{\text{b[1]}}, \dots, \underbrace{a[(s-1) \cdot s], \dots, a[n-1]}_{\text{b[s-1]}} $$

Khối cuối cùng có thể ít phần tử hơn các khối còn lại nếu $n$ không chia hết cho $s$; điều này không ảnh hưởng đến lập luận vì có thể xử lý dễ dàng. Với mỗi khối $k$, ta biết tổng các phần tử trong khối đó là $b[k]$:

$$ b[k] = \sum\limits_{i=k\cdot s}^{\min {(n-1,(k+1)\cdot s - 1})} a[i] $$

Ta đã tính các giá trị $b[k]$ trong $O(n)$ thao tác. Vậy chúng giúp trả lời truy vấn $[l,r]$ như thế nào?

Nếu đoạn $[l,r]$ đủ dài, nó sẽ chứa trọn một số khối; có thể lấy tổng của mỗi khối đó chỉ bằng một thao tác. Vì vậy, $[l,r]$ chỉ chứa một phần của tối đa hai khối; tổng các phần này phải tính trực tiếp.

Để tính tổng các phần tử trong $[l,r]$, ta chỉ cần cộng các phần tử thuộc hai “đuôi” $[l\dots (k + 1)\cdot s-1]$ và $[p\cdot s\dots r]$, đồng thời cộng các giá trị $b[i]$ của mọi khối từ $k+1$ đến $p-1$:

$$ \sum\limits_{i=l}^r a[i] = \sum\limits_{i=l}^{(k+1) \cdot s-1} a[i] + \sum\limits_{i=k+1}^{p-1} b[i] + \sum\limits_{i=p\cdot s}^r a[i] $$

_Lưu ý: nếu $k=p$, tức $l$ và $r$ nằm trong cùng một khối, không thể áp dụng công thức này; cần tính tổng trực tiếp._

Cách tiếp cận này giảm đáng kể số thao tác. Mỗi “đuôi” có độ dài không quá $s$, còn số khối cần cộng cũng không quá $s$. Do chọn $s \approx \sqrt n$, tổng số thao tác cần để tính tổng trên $[l,r]$ là $O(\sqrt n)$.

### Cài đặt

Trước tiên, xét cách cài đặt đơn giản nhất:

```cpp
// input data
int n;
vector<int> a (n);

// preprocessing
int len = (int) sqrt (n + .0) + 1; // size of the block and the number of blocks
vector<int> b (len);
for (int i=0; i<n; ++i)
    b[i / len] += a[i];

// answering the queries
for (;;) {
    int l, r;
  // read input data for the next query
    int sum = 0;
    for (int i=l; i<=r; )
        if (i % len == 0 && i + len - 1 <= r) {
            // if the whole block starting at i belongs to [l, r]
            sum += b[i / len];
            i += len;
        }
        else {
            sum += a[i];
            ++i;
        }
}
```

Cài đặt này thực hiện quá nhiều phép chia (chậm hơn đáng kể so với các phép toán số học khác). Thay vào đó, ta có thể tính chỉ số khối $c_l$ và $c_r$ chứa $l$ và $r$, rồi duyệt các khối $c_l+1 \dots c_r-1$, đồng thời xử lý riêng hai “đuôi” thuộc các khối $c_l$ và $c_r$. Cách làm này tương ứng với công thức cuối trong phần mô tả; trường hợp $c_l=c_r$ được xử lý riêng.

```cpp
int sum = 0;
int c_l = l / len,   c_r = r / len;
if (c_l == c_r)
    for (int i=l; i<=r; ++i)
        sum += a[i];
else {
    for (int i=l, end=(c_l+1)*len-1; i<=end; ++i)
        sum += a[i];
    for (int i=c_l+1; i<=c_r-1; ++i)
        sum += b[i];
    for (int i=c_r*len; i<=r; ++i)
        sum += a[i];
}
```

## Các bài toán khác

Đến đây, ta đã xét bài toán tính tổng phần tử của một mảng con liên tiếp. Có thể mở rộng bài toán để **cập nhật từng phần tử của mảng**. Khi $a[i]$ thay đổi, chỉ cần cập nhật $b[k]$ của khối chứa phần tử đó ($k=i/s$) trong một thao tác:

$$ b[k] += a_{new}[i] - a_{old}[i] $$

Mặt khác, thay vì tính tổng, ta có thể tìm phần tử nhỏ nhất/lớn nhất của mảng con. Nếu bài toán cũng yêu cầu cập nhật từng phần tử, việc cập nhật $b[k]$ vẫn thực hiện được nhưng cần duyệt mọi giá trị trong khối $k$, tốn $O(s)=O(\sqrt n)$ thao tác.

Có thể áp dụng phân rã căn bậc hai tương tự cho nhiều bài toán khác: đếm số phần tử bằng $0$, tìm phần tử khác $0$ đầu tiên, đếm số phần tử thỏa một tính chất cho trước, v.v.

Một nhóm bài toán khác yêu cầu **cập nhật các phần tử trên đoạn**: tăng giá trị hiện tại hoặc thay chúng bằng một giá trị cho trước.

Chẳng hạn, xét hai thao tác trên mảng: cộng $\delta$ vào mọi phần tử trên đoạn $[l,r]$ hoặc truy vấn giá trị của $a[i]$. Ta lưu trong $b[k]$ giá trị cần cộng vào mọi phần tử thuộc khối $k$ (ban đầu mọi $b[k]=0$). Mỗi thao tác cộng cần tăng $b[k]$ thêm $\delta$ cho các khối nằm trọn trong $[l,r]$ và tăng $a[i]$ thêm $\delta$ cho các phần tử thuộc hai “đuôi” của đoạn. Đáp án cho truy vấn $i$ là $a[i]+b[i/s]$. Như vậy, thao tác cộng có độ phức tạp $O(\sqrt n)$, còn truy vấn có độ phức tạp $O(1)$.

Cuối cùng, có thể kết hợp hai nhóm bài toán trên nếu cần **vừa cập nhật phần tử trên đoạn vừa truy vấn trên đoạn**. Cả hai thao tác đều có thể thực hiện trong $O(\sqrt n)$. Ta cần hai mảng theo khối $b$ và $c$: một mảng lưu các cập nhật phần tử, mảng còn lại lưu đáp án truy vấn.

Một số bài toán khác cũng có thể giải bằng phân rã căn bậc hai. Chẳng hạn, duy trì một tập số hỗ trợ thêm/xóa số, kiểm tra một số có thuộc tập hay không và tìm số lớn thứ $k$. Ta lưu các số theo thứ tự tăng dần, chia chúng thành các khối mỗi khối có $\sqrt n$ số. Mỗi lần thêm/xóa số, cần cân bằng lại các khối bằng cách chuyển số giữa đầu và cuối của các khối kề nhau.

## Thuật toán Mo

Một ý tưởng tương tự, dựa trên phân rã căn bậc hai, có thể dùng để trả lời ngoại tuyến $Q$ truy vấn đoạn trong $O((N+Q)\sqrt N)$.

Độ phức tạp này có vẻ kém hơn nhiều so với các phương pháp ở phần trước: nó chậm hơn đôi chút và không thể cập nhật giá trị giữa hai truy vấn. Tuy nhiên, trong nhiều tình huống, phương pháp này có ưu điểm. Với phân rã căn bậc hai thông thường, ta cần tính trước đáp án cho mỗi khối rồi kết hợp chúng khi trả lời truy vấn. Bước kết hợp có thể rất khó trong một số bài toán. Chẳng hạn, mỗi truy vấn yêu cầu tìm **mode** của đoạn (giá trị xuất hiện nhiều nhất). Khi đó, mỗi khối cần lưu số lần xuất hiện của từng giá trị trong một cấu trúc dữ liệu nào đó, khiến việc kết hợp không còn đủ nhanh.

**Thuật toán Mo** dùng cách tiếp cận hoàn toàn khác, có thể trả lời nhanh những truy vấn này vì chỉ duy trì một cấu trúc dữ liệu; các thao tác trên cấu trúc đó đều đơn giản và nhanh.

Ý tưởng là trả lời truy vấn theo thứ tự đặc biệt dựa trên chỉ số. Trước tiên, trả lời mọi truy vấn có chỉ số trái nằm trong khối $0$, sau đó đến khối $1$, v.v. Bên trong mỗi khối, sắp xếp truy vấn theo chỉ số phải.

Như đã nói, ta chỉ dùng một cấu trúc dữ liệu để lưu thông tin về đoạn hiện tại. Ban đầu đoạn này rỗng. Khi cần trả lời truy vấn tiếp theo theo thứ tự đặc biệt, ta mở rộng hoặc thu hẹp đoạn bằng cách thêm/xóa phần tử ở hai đầu cho đến khi đoạn hiện tại trùng với đoạn truy vấn. Như vậy, mỗi lần chỉ cần thêm hoặc xóa một phần tử, việc này thường dễ thực hiện trong cấu trúc dữ liệu.

Vì thay đổi thứ tự trả lời truy vấn, chỉ có thể dùng phương pháp này khi được phép xử lý truy vấn ngoại tuyến.

### Cài đặt

Trong thuật toán Mo, ta dùng hai hàm để thêm một chỉ số vào đoạn hiện tại và xóa một chỉ số khỏi đoạn đó.

```cpp
void remove(idx);  // TODO: remove value at idx from data structure
void add(idx);     // TODO: add value at idx from data structure
int get_answer();  // TODO: extract the current answer of the data structure

int block_size;

struct Query {
    int l, r, idx;
    bool operator<(Query other) const
    {
        return make_pair(l / block_size, r) <
               make_pair(other.l / block_size, other.r);
    }
};

vector<int> mo_s_algorithm(vector<Query> queries) {
    vector<int> answers(queries.size());
    sort(queries.begin(), queries.end());

    // TODO: initialize data structure

    int cur_l = 0;
    int cur_r = -1;
    // invariant: data structure will always reflect the range [cur_l, cur_r]
    for (Query q : queries) {
        while (cur_l > q.l) {
            cur_l--;
            add(cur_l);
        }
        while (cur_r < q.r) {
            cur_r++;
            add(cur_r);
        }
        while (cur_l < q.l) {
            remove(cur_l);
            cur_l++;
        }
        while (cur_r > q.r) {
            remove(cur_r);
            cur_r--;
        }
        answers[q.idx] = get_answer();
    }
    return answers;
}
```

Tùy bài toán, ta có thể dùng cấu trúc dữ liệu khác và điều chỉnh các hàm `add`/`remove`/`get_answer` cho phù hợp.

Chẳng hạn, nếu cần truy vấn tổng đoạn, cấu trúc dữ liệu chỉ cần là một số nguyên, ban đầu bằng $0$. Hàm `add` cộng giá trị tại vị trí vào số này; hàm `remove` trừ giá trị đó; còn `get_answer` trả về số nguyên hiện tại.

Để trả lời truy vấn mode, ta có thể dùng cây tìm kiếm nhị phân (chẳng hạn `map<int, int>`) lưu số lần xuất hiện của mỗi giá trị trong đoạn hiện tại, cùng một cây tìm kiếm nhị phân thứ hai (chẳng hạn `set<pair<int, int>>`) lưu số đếm của các giá trị theo thứ tự. Phương thức `add` xóa số hiện tại khỏi cây thứ hai, tăng số đếm của nó trong cây thứ nhất rồi chèn lại vào cây thứ hai. `remove` làm tương tự nhưng giảm số đếm. `get_answer` chỉ cần xem cây thứ hai và trả về giá trị tốt nhất trong $O(1)$.

### Độ phức tạp

Sắp xếp mọi truy vấn mất $O(Q \log Q)$.

Còn các thao tác khác thì sao? Hàm `add` và `remove` được gọi bao nhiêu lần?

Gọi kích thước khối là $S$.

Nếu chỉ xét các truy vấn có chỉ số trái nằm trong cùng một khối thì chúng được sắp xếp theo chỉ số phải. Vì vậy, tổng số lần gọi `add(cur_r)` và `remove(cur_r)` cho các truy vấn này chỉ là $O(N)$. Do đó, với tất cả các khối, có $O(\frac{N}{S}N)$ lời gọi.

Giá trị `cur_l` thay đổi nhiều nhất $O(S)$ lần giữa hai truy vấn. Vì vậy, có thêm $O(SQ)$ lời gọi `add(cur_l)` và `remove(cur_l)`.

Với $S \approx \sqrt N$, tổng số thao tác là $O((N+Q)\sqrt N)$. Do đó, độ phức tạp là $O((N+Q)F\sqrt N)$, trong đó $O(F)$ là độ phức tạp của các hàm `add` và `remove`.

### Mẹo cải thiện thời gian chạy

* Kích thước khối đúng bằng $\sqrt N$ không phải lúc nào cũng cho thời gian chạy tốt nhất. Chẳng hạn, nếu $\sqrt N=750$, kích thước khối $700$ hoặc $800$ có thể nhanh hơn. Quan trọng hơn, không nên tính kích thước khối khi chạy; hãy khai báo nó là `const`. Trình biên dịch tối ưu phép chia cho hằng số rất tốt.
* Trong các khối lẻ, sắp xếp chỉ số phải tăng dần; trong các khối chẵn, sắp xếp giảm dần. Cách này giảm số lần con trỏ phải di chuyển, vì cách sắp xếp thông thường khiến con trỏ phải đi từ cuối về đầu khi bắt đầu mỗi khối. Với cách cải tiến này, không cần đặt lại con trỏ như vậy.

```cpp
bool cmp(pair<int, int> p, pair<int, int> q) {
    if (p.first / BLOCK_SIZE != q.first / BLOCK_SIZE)
        return p < q;
    return (p.first / BLOCK_SIZE & 1) ? (p.second < q.second) : (p.second > q.second);
}
```

Có thể đọc về cách sắp xếp còn nhanh hơn [tại đây](https://codeforces.com/blog/entry/61203).

## Bài tập thực hành

* [Codeforces - Kuriyama Mirai's Stones](https://codeforces.com/problemset/problem/433/B)
* [Codeforces - Another Problem about Beautiful Pairs](https://codeforces.com/contest/2197/problem/D)
* [UVA - 12003 - Array Transformer](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3154)
* [UVA - 11990 Dynamic Inversion](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3141)
* [SPOJ - Give Away](http://www.spoj.com/problems/GIVEAWAY/)
* [Codeforces - Till I Collapse](http://codeforces.com/contest/786/problem/C)
* [Codeforces - Destiny](http://codeforces.com/contest/840/problem/D)
* [Codeforces - Holes](http://codeforces.com/contest/13/problem/E)
* [Codeforces - XOR and Favorite Number](https://codeforces.com/problemset/problem/617/E)
* [Codeforces - Powerful array](http://codeforces.com/problemset/problem/86/D)
* [SPOJ - DQUERY](https://www.spoj.com/problems/DQUERY)
* [Codeforces - Robin Hood Archery](https://codeforces.com/contest/2014/problem/H)
