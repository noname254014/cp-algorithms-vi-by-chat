---
tags:
  - Translated
e_maxx_link: aho_corasick
---

# Thuật toán Aho-Corasick { #aho-corasick-algorithm }

Thuật toán Aho-Corasick cho phép tìm nhanh nhiều mẫu cùng lúc trong một văn bản.
Tập các xâu mẫu còn được gọi là _từ điển_.
Ta ký hiệu tổng độ dài các xâu trong đó là $m$ và kích thước bảng chữ cái là $k$.
Thuật toán dựng một automat hữu hạn trạng thái dựa trên trie trong $O(m k)$ thời gian, rồi dùng nó để xử lý văn bản.

Thuật toán do Alfred Aho và Margaret Corasick đề xuất năm 1975.

## Xây dựng trie { #construction-of-the-trie }

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/e/e2/Trie.svg" width="400px">
<br>
<i>Trie dựng từ các từ "Java", "Rad", "Rand", "Rau", "Raum" và "Rose".</i>
<br>
<i><a href="https://commons.wikimedia.org/wiki/File:Trie.svg">Hình</a> của [nd](https://de.wikipedia.org/wiki/Benutzer:Nd) được phát hành theo giấy phép <a href="https://creativecommons.org/licenses/by-sa/3.0/deed.en">CC BY-SA 3.0</a>.</i>
</center>

Một cách hình thức, trie là một cây có gốc, trong đó mỗi cạnh của cây được gán một chữ cái
và các cạnh đi ra từ một đỉnh có nhãn đôi một khác nhau.

Ta đồng nhất mỗi đỉnh của trie với xâu tạo bởi các nhãn trên đường đi từ gốc đến đỉnh đó.

Mỗi đỉnh còn có thêm một cờ $\text{output}$, cờ này được bật
nếu đỉnh ứng với một mẫu trong từ điển.

Theo đó, trie của một tập xâu là một trie sao cho mỗi đỉnh $\text{output}$ ứng với đúng một xâu của tập, và ngược lại, mỗi xâu của tập ứng với một đỉnh $\text{output}$.

Bây giờ ta mô tả cách dựng trie cho một tập xâu cho trước trong thời gian tuyến tính theo tổng độ dài của chúng.

Ta đưa vào một cấu trúc cho các đỉnh của cây:
```{.cpp file=aho_corasick_trie_definition}
const int K = 26;

struct Vertex {
    int next[K];
    bool output = false;

    Vertex() {
        fill(begin(next), end(next), -1);
    }
};

vector<Vertex> trie(1);
```

Ở đây ta lưu trie dưới dạng một mảng các $\text{Vertex}$.
Mỗi $\text{Vertex}$ chứa cờ $\text{output}$ và các cạnh dưới dạng mảng $\text{next}[]$, trong đó $\text{next}[i]$ là chỉ số của đỉnh mà ta đến được khi đi theo ký tự $i$, hoặc $-1$ nếu không có cạnh như vậy.
Ban đầu, trie chỉ gồm một đỉnh - gốc - có chỉ số $0$.

Bây giờ ta cài đặt một hàm thêm xâu $s$ vào trie.
Cài đặt rất đơn giản:
ta bắt đầu từ nút gốc, và chừng nào còn có cạnh ứng với các ký tự của $s$ thì đi theo chúng.
Nếu không có cạnh cho một ký tự, ta tạo đỉnh mới và nối nó bằng một cạnh.
Cuối quá trình, ta đánh dấu đỉnh cuối cùng bằng cờ $\text{output}$.

```{.cpp file=aho_corasick_trie_add}
void add_string(string const& s) {
    int v = 0;
    for (char ch : s) {
        int c = ch - 'a';
        if (trie[v].next[c] == -1) {
            trie[v].next[c] = trie.size();
            trie.emplace_back();
        }
        v = trie[v].next[c];
    }
    trie[v].output = true;
}
```

Cài đặt này hiển nhiên chạy trong thời gian tuyến tính,
và vì mỗi đỉnh lưu $k$ liên kết, nó dùng $O(m k)$ bộ nhớ.

Có thể giảm bộ nhớ tiêu tốn xuống $O(m)$ bằng cách dùng map thay cho mảng ở mỗi đỉnh.
Tuy nhiên, khi đó độ phức tạp thời gian tăng lên $O(m \log k)$.

## Xây dựng automat { #construction-of-an-automaton }

Giả sử ta đã dựng trie cho tập xâu đã cho.
Bây giờ hãy nhìn nó từ một góc độ khác.
Nếu xét một đỉnh bất kỳ,
thì xâu ứng với nó là tiền tố của một hay nhiều xâu trong tập, do đó mỗi đỉnh của trie có thể hiểu là một vị trí trong một hay nhiều xâu của tập.

Thực chất, các đỉnh của trie có thể hiểu là các trạng thái của một **automat hữu hạn đơn định**.
Từ một trạng thái bất kỳ, ta có thể chuyển - bằng một chữ cái đầu vào nào đó - sang trạng thái khác, tức là sang một vị trí khác trong tập xâu.
Ví dụ, nếu trong từ điển chỉ có một xâu $abc$ và ta đang đứng ở đỉnh $ab$, thì dùng chữ cái $c$ ta có thể đi đến đỉnh $abc$.

Vì vậy ta có thể hiểu các cạnh của trie là các phép chuyển trong automat theo chữ cái tương ứng.
Tuy nhiên, trong một automat ta cần có phép chuyển cho mọi tổ hợp trạng thái và chữ cái.
Nếu ta thử chuyển bằng một chữ cái mà trong trie không có cạnh tương ứng, thì dù vậy ta vẫn phải đi đến một trạng thái nào đó.

Cụ thể hơn, giả sử ta đang ở trạng thái ứng với xâu $t$ và muốn chuyển sang trạng thái khác bằng ký tự $c$.
Nếu có cạnh mang nhãn $c$ này, ta chỉ việc đi qua cạnh đó và đến đỉnh ứng với $t + c$.
Nếu không có cạnh như vậy, vì muốn duy trì bất biến rằng trạng thái hiện tại là đoạn khớp một phần dài nhất trong xâu đã xử lý, ta phải tìm xâu dài nhất trong trie là hậu tố thực sự của xâu $t$, rồi thử chuyển từ đó.

Ví dụ, giả sử trie được dựng từ các xâu $ab$ và $bc$, và ta đang ở đỉnh ứng với $ab$, đỉnh này cũng là một đỉnh $\text{output}$.
Để chuyển bằng chữ cái $c$, ta buộc phải đi đến trạng thái ứng với xâu $b$, rồi từ đó đi theo cạnh mang chữ cái $c$.

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/9/90/A_diagram_of_the_Aho-Corasick_string_search_algorithm.svg" width="300px">
<br>
<i>Automat Aho-Corasick dựng từ các từ "a", "ab", "bc", "bca", "c" và "caa".</i>
<br>
<i>Mũi tên xanh dương là liên kết hậu tố, mũi tên xanh lá là liên kết kết thúc.</i>
</center>

**Liên kết hậu tố** (suffix link) của đỉnh $p$ là một cạnh trỏ đến hậu tố thực sự dài nhất của xâu ứng với đỉnh $p$.
Trường hợp đặc biệt duy nhất là gốc của trie, liên kết hậu tố của nó trỏ về chính nó.
Bây giờ ta có thể phát biểu lại khẳng định về các phép chuyển trong automat như sau:
chừng nào chưa có phép chuyển từ đỉnh hiện tại của trie bằng chữ cái hiện tại (hoặc cho đến khi về đến gốc), ta đi theo liên kết hậu tố.

Như vậy ta đã quy bài toán dựng automat về bài toán tìm liên kết hậu tố cho mọi đỉnh của trie.
Tuy nhiên, kỳ lạ thay, ta sẽ dựng các liên kết hậu tố này bằng chính các phép chuyển đã dựng trong automat.

Liên kết hậu tố của đỉnh gốc và mọi con trực tiếp của nó đều trỏ về đỉnh gốc.
Với một đỉnh $v$ bất kỳ nằm sâu hơn trong cây, ta tính liên kết hậu tố như sau:
nếu $p$ là đỉnh cha của $v$, với $c$ là chữ cái gán trên cạnh từ $p$ đến $v$,
thì đi đến $p$,
rồi đi theo liên kết hậu tố của nó, và từ đó thực hiện phép chuyển bằng chữ cái $c$.

Như vậy, bài toán tìm phép chuyển đã được quy về bài toán tìm liên kết hậu tố, và bài toán tìm liên kết hậu tố được quy về bài toán tìm một liên kết hậu tố và một phép chuyển, nhưng là của các đỉnh gần gốc hơn.
Vậy ta có một sự phụ thuộc đệ quy giải được trong thời gian tuyến tính.

<!-- vi:them -->
> **Ghi chú của người dịch:** Bản gốc viết "except for vertices closer to the root"; ý đúng là các bài toán con ứng với những đỉnh gần gốc hơn, nhờ đó đệ quy dừng lại.
<!-- /vi:them -->

Hãy chuyển sang phần cài đặt.
Lưu ý rằng bây giờ với mỗi đỉnh $v$ ta sẽ lưu đỉnh cha $p$ và ký tự $pch$ trên cạnh từ $p$ đến $v$.
Ngoài ra, tại mỗi đỉnh ta lưu liên kết hậu tố $\text{link}$ (hoặc $-1$ nếu chưa được tính), và trong mảng $\text{go}[k]$ là các phép chuyển của automat ứng với từng ký hiệu (cũng là $-1$ nếu chưa được tính).

```{.cpp file=aho_corasick_automaton}
const int K = 26;

struct Vertex {
    int next[K];
    bool output = false;
    int p = -1;
    char pch;
    int link = -1;
    int go[K];

    Vertex(int p=-1, char ch='$') : p(p), pch(ch) {
        fill(begin(next), end(next), -1);
        fill(begin(go), end(go), -1);
    }
};

vector<Vertex> t(1);

void add_string(string const& s) {
    int v = 0;
    for (char ch : s) {
        int c = ch - 'a';
        if (t[v].next[c] == -1) {
            t[v].next[c] = t.size();
            t.emplace_back(v, ch);
        }
        v = t[v].next[c];
    }
    t[v].output = true;
}

int go(int v, char ch);

int get_link(int v) {
    if (t[v].link == -1) {
        if (v == 0 || t[v].p == 0)
            t[v].link = 0;
        else
            t[v].link = go(get_link(t[v].p), t[v].pch);
    }
    return t[v].link;
}

int go(int v, char ch) {
    int c = ch - 'a';
    if (t[v].go[c] == -1) {
        if (t[v].next[c] != -1)
            t[v].go[c] = t[v].next[c];
        else
            t[v].go[c] = v == 0 ? 0 : go(get_link(v), ch);
    }
    return t[v].go[c];
} 
```

Dễ thấy rằng nhờ lưu nhớ (memoization) các liên kết hậu tố và phép chuyển,
tổng thời gian để tìm mọi liên kết hậu tố và phép chuyển là tuyến tính.

Để xem hình minh họa cho khái niệm này, hãy xem slide số 103 trong [bộ slide của Stanford](http://web.stanford.edu/class/archive/cs/cs166/cs166.1166/lectures/02/Slides02.pdf).

### Xây dựng dựa trên BFS { #bfs-based-construction }

Thay vì tính các phép chuyển và liên kết hậu tố bằng các lời gọi đệ quy `go` và `get_link`, ta có thể tính chúng từ dưới lên, bắt đầu từ gốc.
(Thực tế, khi từ điển chỉ gồm một xâu, ta thu được thuật toán Knuth-Morris-Pratt quen thuộc.)

Cách này có một số ưu điểm so với cách đã mô tả ở trên: thời gian chạy của nó không phụ thuộc vào tổng độ dài $m$ mà chỉ phụ thuộc vào số đỉnh $n$ của trie. Hơn nữa, có thể điều chỉnh nó cho bảng chữ cái lớn bằng cấu trúc dữ liệu mảng bền vững (persistent array), nhờ đó thời gian dựng là $O(n \log k)$ thay vì $O(mk)$, một cải thiện đáng kể vì $m$ có thể lên đến $n^2$.

Ta có thể lập luận quy nạp dựa trên việc BFS từ gốc duyệt các đỉnh theo thứ tự độ dài tăng dần.
Ta có thể giả sử rằng khi đang ở đỉnh $v$, liên kết hậu tố $u = link[v]$ của nó đã được tính xong, và với mọi đỉnh có độ dài ngắn hơn, các phép chuyển từ chúng cũng đã được tính đầy đủ.

Giả sử lúc này ta đang đứng ở đỉnh $v$ và xét ký tự $c$. Về cơ bản có hai trường hợp:

1. $go[v][c] = -1$. Khi đó, ta có thể gán $go[v][c] = go[u][c]$, giá trị này đã biết theo giả thiết quy nạp;
2. $go[v][c] = w \neq -1$. Khi đó, ta có thể gán $link[w] = go[u][c]$.

Bằng cách này, ta tốn $O(1)$ thời gian cho mỗi cặp đỉnh và ký tự, nên thời gian chạy là $O(nk)$. Phần chi phí lớn ở đây là ta phải sao chép rất nhiều phép chuyển từ $u$ trong trường hợp thứ nhất, trong khi các phép chuyển của trường hợp thứ hai tạo thành trie và tổng cộng trên mọi đỉnh là $n$. Để tránh việc sao chép $go[u][c]$, ta có thể dùng cấu trúc dữ liệu mảng bền vững: ban đầu sao chép $go[u]$ vào $go[v]$, rồi chỉ cập nhật giá trị ở những ký tự mà phép chuyển khác đi. Điều này dẫn đến thuật toán $O(n \log k)$.

<!-- vi:them -->
> **Ghi chú của người dịch:** Gốc là trường hợp đặc biệt (khi đó $u$ chính là gốc): phép chuyển còn thiếu từ gốc quay về gốc, và mọi con trực tiếp của gốc có liên kết hậu tố trỏ về gốc. Hai phép gán ở trên chỉ áp dụng cho các đỉnh khác gốc.
<!-- /vi:them -->

## Ứng dụng { #applications }

### Tìm mọi xâu của một tập cho trước trong văn bản { #find-all-strings-from-a-given-set-in-a-text }

Cho một tập xâu và một văn bản.
Ta phải in ra mọi lần xuất hiện của mọi xâu trong tập bên trong văn bản đã cho trong $O(\text{len} + \text{ans})$, trong đó $\text{len}$ là độ dài văn bản và $\text{ans}$ là kích thước đáp án.

Ta dựng một automat cho tập xâu này.
Bây giờ ta xử lý văn bản từng chữ cái một bằng automat,
bắt đầu từ gốc của trie.
Nếu tại một thời điểm nào đó ta đang ở trạng thái $v$ và chữ cái tiếp theo là $c$, ta chuyển sang trạng thái kế tiếp bằng $\text{go}(v, c)$, qua đó hoặc tăng độ dài đoạn đang khớp thêm $1$, hoặc giảm nó bằng cách đi theo một liên kết hậu tố.

Làm sao biết được ở một trạng thái $v$ có khớp nào với các xâu của tập hay không?
Trước hết, rõ ràng nếu ta đứng ở một đỉnh $\text{output}$ thì xâu ứng với đỉnh đó kết thúc tại vị trí này trong văn bản.
Tuy nhiên đây hoàn toàn không phải trường hợp duy nhất có khớp:
nếu đi dọc theo các liên kết hậu tố mà đến được một hay nhiều đỉnh $\text{output}$, thì cũng có một khớp ứng với mỗi đỉnh $\text{output}$ tìm được.
Một ví dụ đơn giản minh họa tình huống này có thể tạo bằng tập xâu $\{dabce, abc, bc\}$ và văn bản $dabc$.

Vì vậy, nếu ở mỗi đỉnh $\text{output}$ ta lưu chỉ số của xâu ứng với nó (hoặc danh sách chỉ số nếu trong tập có các xâu trùng nhau), thì ta có thể tìm trong $O(n)$ thời gian chỉ số của mọi xâu khớp với trạng thái hiện tại, bằng cách đơn giản là đi theo các liên kết hậu tố từ đỉnh hiện tại về gốc.
Đây chưa phải lời giải hiệu quả nhất, vì tổng độ phức tạp là $O(n ~ \text{len})$.
Tuy nhiên, có thể tối ưu bằng cách tính và lưu đỉnh $\text{output}$ gần nhất đến được bằng các liên kết hậu tố (đôi khi gọi là **liên kết kết thúc**, exit link).
Giá trị này có thể tính lười (lazy) trong thời gian tuyến tính.
Nhờ đó, từ mỗi đỉnh ta có thể nhảy trong $O(1)$ thời gian đến đỉnh được đánh dấu tiếp theo trên đường liên kết hậu tố, tức là đến khớp tiếp theo.
Như vậy mỗi khớp tốn $O(1)$ thời gian, do đó ta đạt độ phức tạp $O(\text{len} + \text{ans})$.

Nếu chỉ muốn đếm số lần xuất hiện mà không cần tìm chính các chỉ số, ta có thể tính số đỉnh được đánh dấu trên đường liên kết hậu tố của mỗi đỉnh $v$.
Tất cả có thể tính trong tổng cộng $O(n)$ thời gian.
Nhờ đó ta cộng dồn được mọi khớp trong $O(\text{len})$.

### Tìm xâu nhỏ nhất theo thứ tự từ điển có độ dài cho trước không chứa xâu nào đã cho { #finding-the-lexicographically-smallest-string-of-a-given-length-that-doesnt-match-any-given-strings }

Cho một tập xâu và một độ dài $L$.
Ta phải tìm một xâu độ dài $L$ không chứa xâu nào trong số đó, và đưa ra xâu nhỏ nhất theo thứ tự từ điển trong các xâu như vậy.

Ta có thể dựng automat cho tập xâu.
Nhắc lại rằng các đỉnh $\text{output}$ là những trạng thái ở đó ta có khớp với một xâu của tập.
Vì trong bài này phải tránh mọi khớp, ta không được phép đi vào các trạng thái đó.
Ngược lại, ta được đi vào mọi đỉnh khác.
Do đó ta xóa mọi đỉnh "xấu" khỏi automat, và trong đồ thị còn lại của automat, ta tìm đường đi độ dài $L$ nhỏ nhất theo thứ tự từ điển.
Bài toán này giải được trong $O(L)$, chẳng hạn bằng [tìm kiếm theo chiều sâu](../graph/depth-first-search.md).

<!-- vi:them -->
> **Ghi chú của người dịch:** Đỉnh "xấu" không chỉ gồm các đỉnh $\text{output}$ mà cả những đỉnh đi theo liên kết hậu tố thì đến được một đỉnh $\text{output}$, vì ở đó cũng đã có khớp.
<!-- /vi:them -->

### Tìm xâu ngắn nhất chứa mọi xâu đã cho { #finding-the-shortest-string-containing-all-given-strings }

Ở đây ta dùng cùng những ý tưởng đó.
Với mỗi đỉnh, ta lưu một mặt nạ bit (mask) cho biết những xâu nào khớp tại trạng thái này.
Khi đó bài toán có thể phát biểu lại như sau:
ban đầu ở trạng thái $(v = \text{root},~ \text{mask} = 0)$, ta muốn đến được trạng thái $(v,~ \text{mask} = 2^n - 1)$, trong đó $n$ là số xâu trong tập.
Khi chuyển từ trạng thái này sang trạng thái khác bằng một chữ cái, ta cập nhật mask tương ứng.
Bằng [tìm kiếm theo chiều rộng](../graph/breadth-first-search.md), ta tìm được đường đi ngắn nhất đến trạng thái $(v,~ \text{mask} = 2^n - 1)$.

### Tìm xâu nhỏ nhất theo thứ tự từ điển có độ dài $L$ chứa $k$ xâu { #finding-the-lexicographically-smallest-string-of-length-l-containing-k-strings data-toc-label="Tìm xâu nhỏ nhất theo thứ tự từ điển độ dài L chứa k xâu" }

Như ở bài trước, với mỗi đỉnh ta tính số khớp ứng với nó (tức là số đỉnh được đánh dấu đến được bằng các liên kết hậu tố).
Ta phát biểu lại bài toán: trạng thái hiện tại được xác định bởi bộ ba số $(v,~ \text{len},~ \text{cnt})$, và từ trạng thái $(\text{root},~ 0,~ 0)$ ta muốn đến trạng thái $(v,~ L,~ k)$, trong đó $v$ là đỉnh bất kỳ.
Như vậy ta có thể tìm đường đi đó bằng tìm kiếm theo chiều sâu (và nếu phép tìm kiếm xét các cạnh theo thứ tự tự nhiên của chúng, thì đường đi tìm được sẽ tự động là nhỏ nhất theo thứ tự từ điển).

## Bài tập { #problems }

- [UVA #11590 - Prefix Lookup](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2637)
- [UVA #11171 - SMS](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2112)
- [UVA #10679 - I Love Strings!!](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1620)
- [Codeforces - x-prime Substrings](https://codeforces.com/problemset/problem/1400/F)
- [Codeforces - Frequency of String](http://codeforces.com/problemset/problem/963/D)
- [CodeChef - TWOSTRS](https://www.codechef.com/MAY20A/problems/TWOSTRS)

## Tài liệu tham khảo { #references }
- [Stanford's CS166 - Aho-Corasick Automata](http://web.stanford.edu/class/archive/cs/cs166/cs166.1166/lectures/02/Slides02.pdf) ([Bản rút gọn](http://web.stanford.edu/class/archive/cs/cs166/cs166.1166/lectures/02/Small02.pdf))
