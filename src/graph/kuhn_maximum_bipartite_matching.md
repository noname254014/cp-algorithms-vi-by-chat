---
tags:
  - Translated
e_maxx_link: kuhn_matching
---

# Thuật toán Kuhn cho ghép cặp hai phía cực đại { #kuhns-algorithm-for-maximum-bipartite-matching }

## Bài toán { #problem }
Ta được cho một đồ thị hai phía $G$ chứa $n$ đỉnh và $m$ cạnh. Hãy tìm ghép cặp cực đại, tức là chọn càng nhiều cạnh càng tốt sao cho
không cạnh nào được chọn có chung đỉnh với bất kỳ cạnh được chọn nào khác.

## Mô tả thuật toán { #algorithm-description }

### Các định nghĩa cần thiết { #required-definitions }

* Một **ghép cặp** $M$ là một tập các cạnh đôi một không kề nhau của đồ thị (nói cách khác, không quá một cạnh trong tập được kề với bất kỳ đỉnh nào của đồ thị $M$).
**Lực lượng** của một ghép cặp là số cạnh trong nó.
Tất cả các đỉnh có một cạnh kề thuộc ghép cặp (tức là có bậc đúng bằng một trong đồ thị con tạo bởi $M$) được gọi là **bão hòa**
bởi ghép cặp này.

* Một **ghép cặp cực đại** là một ghép cặp $M$ của đồ thị $G$ không là tập con của bất kỳ ghép cặp nào khác.

* Một **ghép cặp cực đại theo lực lượng** (còn gọi là ghép cặp cực đại — maximum-cardinality matching) là một ghép cặp chứa số cạnh lớn nhất có thể. Mọi ghép cặp cực đại theo lực lượng đều là ghép cặp cực đại.

* Một **đường đi** dài $k$ ở đây nghĩa là một đường đi *đơn* (tức không chứa đỉnh hay cạnh lặp lại) chứa $k$ cạnh, trừ khi có quy định khác.

* Một **đường đi luân phiên** (trong đồ thị hai phía, so với một ghép cặp nào đó) là đường đi mà các cạnh luân phiên thuộc / không thuộc ghép cặp.

* Một **đường đi tăng cường** (trong đồ thị hai phía, so với một ghép cặp nào đó) là đường đi luân phiên mà các đỉnh đầu và cuối chưa bão hòa, tức là
chúng không thuộc ghép cặp.

* **Hiệu đối xứng** (còn gọi là **hợp rời**) của các tập $A$ và $B$, ký hiệu $A \oplus B$, là tập mọi phần tử thuộc đúng một trong $A$ hoặc $B$, nhưng không thuộc cả hai.
Tức là, $A \oplus B = (A - B) \cup (B - A) = (A \cup B) - (A \cap B)$.

### Bổ đề Berge { #berges-lemma }

Bổ đề này do nhà toán học người Pháp **Claude Berge** chứng minh năm 1957, mặc dù nó đã được nhà toán học người Đan Mạch **Julius Petersen** nhận thấy năm 1891 và
nhà toán học người Hungary **Dénes Kőnig** năm 1931.

#### Phát biểu { #formulation }
Một ghép cặp $M$ là cực đại $\Leftrightarrow$ không có đường đi tăng cường nào so với ghép cặp $M$.

#### Chứng minh { #proof }

Hai chiều của song suy sẽ được chứng minh bằng phản chứng.

1.  Một ghép cặp $M$ là cực đại $\Rightarrow$ không có đường đi tăng cường nào so với ghép cặp $M$.

    Giả sử có đường đi tăng cường $P$ so với ghép cặp cực đại $M$ cho trước. Đường đi tăng cường $P$ này tất yếu có độ dài lẻ, có nhiều hơn một cạnh không thuộc $M$ so với số cạnh của nó cũng thuộc $M$.
    Ta tạo một ghép cặp mới $M'$ bằng cách đưa vào tất cả các cạnh của ghép cặp gốc $M$ trừ những cạnh cũng thuộc $P$, và các cạnh trong $P$ không thuộc $M$.
    Đây là một ghép cặp hợp lệ vì các đỉnh đầu và cuối của $P$ chưa bão hòa bởi $M$, và các đỉnh còn lại chỉ bão hòa bởi ghép cặp $P \cap M$.
    Ghép cặp mới $M'$ này sẽ có nhiều hơn một cạnh so với $M$, và do đó $M$ không thể là cực đại.

    Một cách hình thức, cho trước một đường đi tăng cường $P$ so với một ghép cặp cực đại $M$ nào đó, ghép cặp $M' = P \oplus M$ thỏa $|M'| = |M| + 1$, mâu thuẫn.

2.  Một ghép cặp $M$ là cực đại $\Leftarrow$ không có đường đi tăng cường nào so với ghép cặp $M$.

    Giả sử có một ghép cặp $M'$ có lực lượng lớn hơn $M$. Ta xét hiệu đối xứng $Q = M \oplus M'$. Đồ thị con $Q$ không còn nhất thiết là một ghép cặp.
    Mọi đỉnh trong $Q$ có bậc tối đa bằng $2$, nghĩa là mọi thành phần liên thông trong nó là một trong ba loại —

      * một đỉnh cô lập
      * một đường đi (đơn) mà các cạnh luân phiên thuộc $M$ và $M'$
      * một chu trình độ dài chẵn mà các cạnh luân phiên thuộc $M$ và $M'$

    Vì $M'$ có lực lượng lớn hơn $M$, $Q$ có nhiều cạnh từ $M'$ hơn từ $M$. Theo nguyên lý Dirichlet, ít nhất một thành phần liên thông sẽ là một đường đi có
    nhiều cạnh từ $M'$ hơn từ $M$. Vì mọi đường đi như vậy là luân phiên, nó sẽ có các đỉnh đầu và cuối chưa bão hòa bởi $M$, khiến nó trở thành đường đi tăng cường cho $M$,
    điều mâu thuẫn với giả thiết. &ensp; $\blacksquare$

### Thuật toán Kuhn { #kuhns-algorithm }

Thuật toán Kuhn là một ứng dụng trực tiếp của bổ đề Berge. Về cơ bản nó được mô tả như sau:

Trước tiên, ta lấy một ghép cặp rỗng. Sau đó, chừng nào thuật toán còn tìm được một đường đi tăng cường, ta cập nhật ghép cặp bằng cách luân phiên nó dọc theo đường đi này và lặp lại quá trình tìm đường đi tăng cường. Ngay khi không thể tìm được đường đi như vậy, ta dừng quá trình — ghép cặp hiện tại là cực đại.

Còn lại là chi tiết cách tìm các đường đi tăng cường. Thuật toán Kuhn đơn giản tìm bất kỳ đường đi nào trong số đó bằng cách duyệt [theo chiều sâu](depth-first-search.md) hoặc [theo chiều rộng](breadth-first-search.md). Thuật toán
xét lần lượt tất cả các đỉnh của đồ thị, khởi động mỗi lần duyệt từ nó, cố tìm một đường đi tăng cường bắt đầu tại đỉnh này.

Thuật toán tiện mô tả hơn nếu ta giả sử đồ thị đầu vào đã được chia thành hai phần (mặc dù, thực tế, thuật toán có thể được cài đặt sao cho
đồ thị đầu vào không được chia tường minh thành hai phần).

Thuật toán xét tất cả các đỉnh $v$ của phần thứ nhất của đồ thị: $v = 1 \ldots n_1$. Nếu đỉnh hiện tại $v$ đã bão hòa với ghép cặp hiện tại
(tức là một cạnh kề với nó đã được chọn), thì có thể bỏ qua. Ngược lại, thuật toán cố bão hòa đỉnh này, mà nó khởi động
một tìm kiếm đường đi tăng cường bắt đầu từ đỉnh này.

Việc tìm đường đi tăng cường được thực hiện bằng một phép duyệt theo chiều sâu hoặc chiều rộng đặc biệt (thường dùng duyệt theo chiều sâu cho dễ cài đặt).
Ban đầu, phép duyệt theo chiều sâu đang ở đỉnh chưa bão hòa hiện tại $v$ của phần thứ nhất. Hãy xét tất cả các cạnh từ đỉnh này. Gọi cạnh hiện tại là cạnh
$(v, to)$. Nếu đỉnh $to$ chưa bão hòa với ghép cặp, thì ta đã tìm được đường đi tăng cường: nó chỉ gồm một cạnh $(v, to)$;
trong trường hợp này, ta đơn giản đưa cạnh này vào ghép cặp và dừng tìm đường đi tăng cường từ đỉnh $v$. Ngược lại, nếu $to$ đã bão hòa với một cạnh nào đó
$(to, p)$,
thì sẽ đi dọc theo cạnh này: như vậy ta sẽ cố tìm đường đi tăng cường đi qua các cạnh $(v, to),(to, p), \ldots$.
Để làm việc đó, chỉ cần đi tới đỉnh $p$ trong phép duyệt của ta — bây giờ ta cố tìm đường đi tăng cường từ đỉnh này.

Vậy, phép duyệt này, khởi động từ đỉnh $v$, sẽ hoặc tìm được một đường đi tăng cường, và qua đó bão hòa đỉnh $v$, hoặc nó sẽ không tìm được đường đi tăng cường nào (và do đó đỉnh $v$ này không thể bão hòa).

Sau khi tất cả các đỉnh $v = 1 \ldots n_1$ đã được quét, ghép cặp hiện tại sẽ là cực đại.

### Thời gian chạy { #running-time }

Thuật toán Kuhn có thể được coi là một chuỗi $n$ lần chạy duyệt theo chiều sâu/chiều rộng trên toàn bộ đồ thị. Vì vậy, toàn bộ thuật toán chạy trong thời gian $O(nm)$, mà
trong trường hợp xấu nhất là $O(n^3)$.

Tuy nhiên, ước lượng này có thể được cải thiện đôi chút. Hóa ra đối với thuật toán Kuhn, quan trọng là phần nào của đồ thị được chọn làm phần thứ nhất và phần nào làm phần thứ hai.
Thật vậy, trong cài đặt mô tả ở trên, phép duyệt theo chiều sâu/chiều rộng chỉ bắt đầu từ các đỉnh của phần thứ nhất, nên toàn bộ thuật toán chạy trong
thời gian $O(n_1m)$, trong đó $n_1$ là số đỉnh của phần thứ nhất. Trong trường hợp xấu nhất, đây là $O(n_1 ^ 2 n_2)$ (trong đó $n_2$ là số đỉnh của phần thứ hai).
Điều này cho thấy có lợi hơn khi phần thứ nhất chứa ít đỉnh hơn phần thứ hai. Trên các đồ thị rất mất cân bằng (khi $n_1$ và $n_2$ rất khác nhau),
điều này chuyển thành khác biệt đáng kể về thời gian chạy.

## Cài đặt { #implementation }

### Cài đặt chuẩn { #standard-implementation }
Hãy trình bày ở đây một cài đặt của thuật toán trên dựa trên phép duyệt theo chiều sâu và nhận một đồ thị hai phía dưới dạng đồ thị được chia tường minh thành hai phần.
Cài đặt này rất súc tích, và có lẽ nên được ghi nhớ dưới dạng này.

Ở đây $n$ là số đỉnh ở phần thứ nhất, $k$ — ở phần thứ hai, $g[v]$ là danh sách các cạnh đi từ đỉnh của phần thứ nhất (tức là danh sách các số
của các đỉnh mà các cạnh này dẫn tới từ $v$). Trong cài đặt dưới đây, các đỉnh ở cả hai phần được đánh chỉ số độc lập từ số không: phần thứ nhất dùng chỉ số $0 \ldots n-1$, và phần thứ hai dùng $0 \ldots k-1$. Đầu ra được in thêm một vào các chỉ số này.

Sau đó có hai mảng phụ trợ: $\rm mt$ và $\rm used$. Cái đầu tiên — $\rm mt$ — chứa thông tin về ghép cặp hiện tại. Để tiện lập trình,
thông tin này chỉ chứa cho các đỉnh của phần thứ hai: $\textrm{mt[} i \rm]$ — đây là số của đỉnh thuộc phần thứ nhất nối bằng một cạnh với đỉnh $i$ của
phần thứ hai (hoặc $-1$, nếu không có cạnh ghép cặp nào đi ra từ nó). Mảng thứ hai là $\rm used$: mảng "thăm" thông thường tới các đỉnh trong phép duyệt theo chiều sâu
(nó chỉ cần để phép duyệt theo chiều sâu không vào cùng một đỉnh hai lần).

Hàm $\textrm{try_kuhn}$ là một phép duyệt theo chiều sâu. Nó trả về $\rm true$ nếu nó tìm được đường đi tăng cường từ đỉnh $v$, và được coi rằng hàm này
đã thực hiện việc luân phiên ghép cặp dọc theo đường đi tìm được.

Bên trong hàm, tất cả các cạnh đi ra từ đỉnh $v$ của phần thứ nhất được quét, và sau đó kiểm tra như sau: nếu cạnh này dẫn tới một đỉnh chưa bão hòa
$to$, hoặc nếu đỉnh $to$ này đã bão hòa, nhưng có thể tìm được đường đi tăng cường bằng cách đệ quy bắt đầu từ $\textrm{mt[}to \rm ]$, thì ta nói rằng ta đã tìm được một
đường đi tăng cường, và trước khi trả về từ hàm với kết quả $\rm true$, ta luân phiên cạnh hiện tại: ta chuyển hướng cạnh kề với $to$ về đỉnh $v$.

Chương trình chính trước tiên chỉ ra rằng ghép cặp hiện tại là rỗng (danh sách $\rm mt$ được điền các số $-1$). Sau đó đỉnh $v$ của phần thứ nhất được tìm bởi $\textrm{try_kuhn}$,
và một phép duyệt theo chiều sâu được khởi động từ nó, sau khi đã xóa mảng $\rm used$ về không.

Đáng chú ý rằng kích thước của ghép cặp dễ dàng lấy được bằng số lần gọi $\textrm{try_kuhn}$ trong chương trình chính trả về kết quả $\rm true$. Chính ghép cặp cực đại
mong muốn được chứa trong mảng $\rm mt$.

```cpp
int n, k;
vector<vector<int>> g;
vector<int> mt;
vector<bool> used;

bool try_kuhn(int v) {
    if (used[v])
        return false;
    used[v] = true;
    for (int to : g[v]) {
        if (mt[to] == -1 || try_kuhn(mt[to])) {
            mt[to] = v;
            return true;
        }
    }
    return false;
}

int main() {
    //... reading the graph ...

    mt.assign(k, -1);
    for (int v = 0; v < n; ++v) {
        used.assign(n, false);
        try_kuhn(v);
    }

    for (int i = 0; i < k; ++i)
        if (mt[i] != -1)
            printf("%d %d\n", mt[i] + 1, i + 1);
}
```

Ta nhắc lại một lần nữa rằng thuật toán Kuhn dễ cài đặt theo cách hoạt động trên các đồ thị được biết là hai phía, nhưng việc chia tường minh chúng thành hai phần
chưa được đưa ra. Trong trường hợp này, sẽ cần từ bỏ cách chia tiện lợi thành hai phần, và lưu tất cả thông tin cho mọi đỉnh của đồ thị. Để làm việc đó,
mảng các danh sách $g$ giờ được chỉ định không chỉ cho các đỉnh của phần thứ nhất, mà cho tất cả các đỉnh của đồ thị (tất nhiên, giờ các đỉnh của cả hai phần được đánh số
trong một đánh số chung — từ $1$ tới $n$). Các mảng $\rm mt$ và $\rm used$ giờ cũng được định nghĩa cho các đỉnh của cả hai phần, và tương ứng, chúng cần được giữ ở trạng thái đó.

### Cài đặt cải tiến { #improved-implementation }

Hãy sửa đổi thuật toán như sau. Trước vòng lặp chính của thuật toán, ta sẽ tìm một **ghép cặp tùy ý** bằng một thuật toán đơn giản nào đó (một **thuật toán heuristic** đơn giản),
và chỉ sau đó ta sẽ thực thi vòng lặp với các lời gọi hàm $\textrm{try_kuhn}()$, hàm này sẽ cải thiện ghép cặp này. Kết quả là, thuật toán sẽ chạy nhanh hơn đáng kể trên
các đồ thị ngẫu nhiên — vì trong hầu hết các đồ thị, ta có thể dễ dàng tìm một ghép cặp có kích thước đủ lớn bằng heuristic, rồi cải thiện ghép cặp tìm được thành cực đại bằng
thuật toán Kuhn thông thường. Như vậy, ta sẽ tiết kiệm việc khởi động phép duyệt theo chiều sâu từ những đỉnh mà ta đã đưa vào bằng heuristic trong ghép cặp hiện tại.

Ví dụ, ta có thể đơn giản duyệt qua tất cả các đỉnh của phần thứ nhất, và với mỗi đỉnh, tìm một cạnh tùy ý có thể thêm vào ghép cặp, rồi thêm nó.
Ngay cả heuristic đơn giản như vậy cũng có thể tăng tốc thuật toán Kuhn lên vài lần.

Xin lưu ý rằng vòng lặp chính sẽ phải được sửa đổi đôi chút. Vì khi gọi hàm $\textrm{try_kuhn}$ trong vòng lặp chính, ta giả định rằng đỉnh hiện tại
chưa được đưa vào ghép cặp, ta cần thêm một phép kiểm tra thích hợp.

Trong cài đặt, chỉ mã trong hàm $\textrm{main}()$ sẽ thay đổi:

```cpp
int main() {
    // ... reading the graph ...

    mt.assign(k, -1);
    vector<bool> used1(n, false);
    for (int v = 0; v < n; ++v) {
        for (int to : g[v]) {
            if (mt[to] == -1) {
                mt[to] = v;
                used1[v] = true;
                break;
            }
        }
    }
    for (int v = 0; v < n; ++v) {
        if (used1[v])
            continue;
        used.assign(n, false);
        try_kuhn(v);
    }

    for (int i = 0; i < k; ++i)
        if (mt[i] != -1)
            printf("%d %d\n", mt[i] + 1, i + 1);
}
```

**Một heuristic tốt khác** như sau. Ở mỗi bước, nó sẽ tìm đỉnh có bậc nhỏ nhất (nhưng không cô lập), chọn một cạnh bất kỳ từ nó và thêm vào ghép cặp,
rồi xóa cả hai đỉnh này cùng mọi cạnh kề với chúng khỏi đồ thị. Cách tham lam này hoạt động rất tốt trên các đồ thị ngẫu nhiên; trong nhiều trường hợp nó thậm chí xây dựng được ghép cặp cực đại (mặc dù
có một test case chống lại nó, mà trên đó nó sẽ tìm một ghép cặp nhỏ hơn nhiều so với cực đại).

## Ghi chú { #notes }

* Thuật toán Kuhn là một chương trình con trong **thuật toán Hungary**, còn gọi là **thuật toán Kuhn-Munkres**.
* Thuật toán Kuhn chạy trong thời gian $O(nm)$. Nhìn chung nó đơn giản để cài đặt, tuy nhiên tồn tại các thuật toán hiệu quả hơn cho bài toán ghép cặp hai phía cực đại — chẳng hạn
    **thuật toán Hopcroft-Karp-Karzanov**, chạy trong thời gian $O(\sqrt{n}m)$.
* [Bài toán phủ đỉnh cực tiểu](https://en.wikipedia.org/wiki/Vertex_cover) là NP-khó cho đồ thị tổng quát. Tuy nhiên, [định lý Kőnig](https://en.wikipedia.org/wiki/K%C5%91nig%27s_theorem_(graph_theory)) cho thấy rằng, với đồ thị hai phía, lực lượng của ghép cặp cực đại bằng lực lượng của phủ đỉnh cực tiểu. Vì vậy, ta có thể dùng các thuật toán ghép cặp hai phía cực đại để giải bài toán phủ đỉnh cực tiểu trong thời gian đa thức cho đồ thị hai phía.

## Bài tập { #practice-problems }

* [Kattis - Gopher II](https://open.kattis.com/problems/gopher2)
* [Kattis - Borders](https://open.kattis.com/problems/borders)
