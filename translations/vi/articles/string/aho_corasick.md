---
tags:
  - Translated
e_maxx_link: aho_corasick
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/aho_corasick.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).



Thuật toán # Aho-Corasick
Thuật toán Aho-Corasick cho phép chúng ta tìm kiếm nhanh chóng nhiều mẫu trong một văn bản.
Tập hợp các chuỗi mẫu còn được gọi là _dictionary_.
Chúng tôi sẽ biểu thị tổng chiều dài của các chuỗi cấu thành của nó bằng $m$ và kích thước của bảng chữ cái bằng $k$.
Thuật toán xây dựng một máy tự động trạng thái hữu hạn dựa trên trie trong thời gian $O(m k)$ và sau đó sử dụng nó để xử lý văn bản.
Thuật toán được Alfred Aho và Margaret Corasick đề xuất vào năm 1975.
## Xây dựng trie
<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/e/e2/Trie.svg" width="400px">
<br>
<i>A ba từ dựa trên các từ "Java", "Rad", "Rand", "Rau", "Raum" và "Rose".</i>
<br>
<i><a href="https://commons.wikimedia.org/wiki/File:Trie.svg">image</a> của [nd](https://de.wikipedia.org/wiki/Benutzer:Nd) được phân phối theo giấy phép <a href="https://creativecommons.org/licenses/by-sa/3.0/deed.en">CC BY-SA 3.0</a>.</i>
</center>
Về mặt hình thức, trie là một cây có gốc, trong đó mỗi cạnh của cây được gắn nhãn bằng một chữ cái nào đó.
và các cạnh đi ra của một đỉnh có nhãn riêng biệt.
Chúng ta sẽ xác định từng đỉnh trong bộ ba bằng chuỗi được tạo bởi các nhãn trên đường đi từ gốc tới đỉnh đó.
Mỗi đỉnh cũng sẽ có một cờ $\text{output}$ sẽ được đặt
nếu đỉnh tương ứng với một mẫu trong từ điển.
Theo đó, một trie cho một tập hợp các chuỗi là một trie sao cho mỗi đỉnh $\text{output}$ tương ứng với một chuỗi trong tập hợp và ngược lại, mỗi chuỗi của tập hợp tương ứng với một đỉnh $\text{output}$.
Bây giờ chúng ta mô tả cách xây dựng một phép thử cho một tập hợp các chuỗi cho trước theo thời gian tuyến tính đối với tổng chiều dài của chúng.
Chúng tôi giới thiệu cấu trúc cho các đỉnh của cây:```{.cpp file=aho_corasick_trie_definition}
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

Ở đây, chúng tôi lưu trữ trie dưới dạng một mảng $\text{Vertex}$.
Mỗi $\text{Vertex}$ chứa cờ $\text{output}$ và các cạnh ở dạng mảng $\text{next}[]$, trong đó $\text{next}[i]$ là chỉ mục của đỉnh mà chúng ta đạt tới bằng cách tuân theo ký tự $i$ hoặc $-1$ nếu không có cạnh đó.
Ban đầu, trie chỉ bao gồm một đỉnh - gốc - với chỉ số $0$.
Bây giờ chúng ta triển khai một hàm sẽ thêm một chuỗi $s$ vào trie.
Việc thực hiện rất đơn giản:
chúng tôi bắt đầu từ nút gốc và miễn là có các cạnh tương ứng với các ký tự của $s$, chúng tôi sẽ theo dõi chúng.
Nếu không có cạnh nào cho một ký tự, chúng ta tạo một đỉnh mới và kết nối nó với một cạnh.
Khi kết thúc quá trình, chúng tôi đánh dấu đỉnh cuối cùng bằng cờ $\text{output}$.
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

Việc triển khai này rõ ràng chạy theo thời gian tuyến tính,
và vì mỗi đỉnh đều lưu trữ các liên kết $k$ nên nó sẽ sử dụng bộ nhớ $O(m k)$.
Có thể giảm mức tiêu thụ bộ nhớ xuống $O(m)$ bằng cách sử dụng bản đồ thay vì mảng ở mỗi đỉnh.
Tuy nhiên, điều này sẽ làm tăng độ phức tạp về thời gian lên $O(m \log k)$.
## Xây dựng máy tự động
Giả sử chúng ta đã xây dựng một bản thử nghiệm cho tập hợp các chuỗi đã cho.
Bây giờ chúng ta hãy nhìn nó từ một khía cạnh khác.
Nếu chúng ta nhìn vào bất kỳ đỉnh nào,
chuỗi tương ứng với nó là tiền tố của một hoặc nhiều chuỗi trong tập hợp, do đó mỗi đỉnh của trie có thể được hiểu là một vị trí trong một hoặc nhiều chuỗi trong tập hợp.
Trong thực tế, ba đỉnh có thể được hiểu là các trạng thái trong máy tự động xác định hữu hạn ****.
Từ bất kỳ trạng thái nào, chúng ta có thể chuyển đổi - sử dụng một số chữ cái đầu vào - sang các trạng thái khác, tức là sang một vị trí khác trong tập hợp các chuỗi.
Ví dụ: nếu chỉ có một chuỗi $abc$ trong từ điển và chúng ta đang đứng ở đỉnh $ab$, thì sử dụng chữ cái $c$, chúng ta có thể đi tới đỉnh $abc$.
Như vậy chúng ta có thể hiểu các cạnh của trie là sự chuyển tiếp trong máy tự động theo chữ cái tương ứng.
Tuy nhiên, trong máy tự động, chúng ta cần có các chuyển đổi cho mỗi sự kết hợp giữa trạng thái và chữ cái.
Nếu chúng ta cố gắng thực hiện một phép chuyển đổi bằng cách sử dụng một chữ cái và không có cạnh tương ứng nào trong bộ ba thì chúng ta vẫn phải chuyển sang một trạng thái nào đó.
Chính xác hơn, giả sử chúng ta đang ở trạng thái tương ứng với chuỗi $t$ và chúng ta muốn chuyển sang trạng thái khác bằng cách sử dụng ký tự $c$.
Nếu có một cạnh được gắn nhãn bằng chữ cái này $c$ thì chúng ta chỉ cần đi qua cạnh này và lấy đỉnh tương ứng với $t + c$.
Nếu không có cạnh đó, vì chúng ta muốn duy trì bất biến rằng trạng thái hiện tại là phần khớp dài nhất trong chuỗi đã xử lý, chúng ta phải tìm chuỗi dài nhất trong bộ ba là hậu tố thích hợp của chuỗi $t$ và cố gắng thực hiện chuyển đổi từ đó.
Ví dụ: giả sử bộ ba được xây dựng bởi các chuỗi $ab$ và $bc$, và chúng ta hiện đang ở đỉnh tương ứng với $ab$, cũng là một đỉnh $\text{output}$.
Để chuyển tiếp bằng chữ $c$, chúng ta buộc phải chuyển sang trạng thái tương ứng với chuỗi $b$, rồi từ đó đi theo cạnh có chữ $c$.
<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/9/90/A_diagram_of_the_Aho-Corasick_string_search_algorithm.svg" width="300px">
<br>
<i>Một máy tự động Aho-Corasick dựa trên các từ "a", "ab", "bc", "bca", "c" và "caa".</i>
<br>
<i>Mũi tên màu xanh là liên kết hậu tố, mũi tên màu xanh lá cây là liên kết đầu cuối.</i>
</center>
Liên kết hậu tố **** cho đỉnh $p$ là cạnh trỏ đến hậu tố thích hợp dài nhất của chuỗi tương ứng với đỉnh $p$.
Trường hợp đặc biệt duy nhất là gốc của trie, có liên kết hậu tố sẽ trỏ đến chính nó.
Bây giờ chúng ta có thể phát biểu lại phát biểu về các chuyển đổi trong máy tự động như thế này:
trong khi không có sự chuyển đổi nào từ đỉnh hiện tại của trie bằng chữ cái hiện tại (hoặc cho đến khi chúng ta đến gốc), chúng ta đi theo liên kết hậu tố.
Vì vậy, chúng ta đã đơn giản hóa vấn đề xây dựng một máy tự động thành vấn đề tìm liên kết hậu tố cho tất cả các đỉnh của trie.
Tuy nhiên, kỳ lạ thay, chúng ta sẽ xây dựng các liên kết hậu tố này bằng cách sử dụng các chuyển đổi được xây dựng trong máy tự động.
Các liên kết hậu tố của đỉnh gốc và tất cả các nút con trực tiếp của nó đều trỏ đến đỉnh gốc.
Đối với bất kỳ đỉnh $v$ nào sâu hơn trong cây, chúng ta có thể tính liên kết hậu tố như sau:
nếu $p$ là tổ tiên của $v$ với $c$ là chữ cái dán nhãn cạnh từ $p$ đến $v$,
đi tới $p$,
sau đó nhấp vào liên kết hậu tố của nó và thực hiện chuyển đổi bằng chữ cái $c$ từ đó.
Như vậy, bài toán tìm các chuyển tiếp đã được quy giản thành bài toán tìm liên kết hậu tố, và bài toán tìm liên kết hậu tố đã được quy giản thành bài toán tìm liên kết hậu tố và chuyển tiếp, ngoại trừ các đỉnh gần gốc hơn.
Vì vậy, chúng ta có một sự phụ thuộc đệ quy mà chúng ta có thể giải quyết theo thời gian tuyến tính.
Hãy chuyển sang thực hiện.
Lưu ý rằng bây giờ chúng ta sẽ lưu trữ tổ tiên $p$ và ký tự $pch$ của cạnh từ $p$ đến $v$ cho mỗi đỉnh $v$.
Ngoài ra, tại mỗi đỉnh, chúng tôi sẽ lưu trữ liên kết hậu tố $\text{link}$ (hoặc $-1$ nếu nó chưa được tính toán) và trong mảng $\text{go}[k]$ các chuyển đổi trong máy cho mỗi ký hiệu (lại là $-1$ nếu nó chưa được tính toán).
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

Dễ dàng nhận thấy nhờ ghi nhớ các liên kết hậu tố và chuyển tiếp,
tổng thời gian để tìm tất cả các liên kết hậu tố và chuyển tiếp sẽ là tuyến tính.
Để biết minh họa về khái niệm này, hãy tham khảo slide số 103 của [slide Stanford](http://web.stanford.edu/class/archive/cs/cs166/cs166.1166/lectures/02/Slides02.pdf).
Xây dựng dựa trên ### BFS
Thay vì tính toán các chuyển tiếp và liên kết hậu tố với các lệnh gọi đệ quy tới `go` và `get_link`, có thể tính toán chúng từ dưới lên bắt đầu từ gốc.
(Trên thực tế, khi từ điển chỉ bao gồm một chuỗi, chúng ta thu được thuật toán Knuth-Morris-Pratt quen thuộc.)
Cách tiếp cận này sẽ có một số ưu điểm so với cách được mô tả ở trên, thay vì tổng chiều dài $m$, thời gian chạy của nó chỉ phụ thuộc vào số đỉnh $n$ trong bộ ba. Hơn nữa, có thể điều chỉnh nó cho các bảng chữ cái lớn bằng cách sử dụng cấu trúc dữ liệu mảng liên tục, do đó làm cho thời gian xây dựng $O(n \log k)$ thay vì $O(mk)$, đây là một cải tiến đáng kể vì $m$ có thể tăng lên $n^2$.
Chúng ta có thể suy luận một cách quy nạp bằng cách sử dụng thực tế là BFS từ gốc đi qua các đỉnh theo thứ tự độ dài tăng dần.
Chúng ta có thể giả sử rằng khi chúng ta ở đỉnh $v$, liên kết hậu tố $u = link[v]$ của nó đã được tính toán thành công và đối với tất cả các đỉnh có chuyển tiếp độ dài ngắn hơn từ chúng cũng được tính toán đầy đủ.
Giả sử hiện tại chúng ta đang đứng ở đỉnh $v$ và xét ký tự $c$. Về cơ bản chúng tôi có hai trường hợp:
1. $go[v][c] = -1$. Trong trường hợp này, chúng ta có thể gán $go[v][c] = go[u][c]$, vốn đã được biết đến theo giả thuyết quy nạp;
2. $go[v][c] = w \neq -1$. Trong trường hợp này, chúng tôi có thể chỉ định $link[w] = go[u][c]$.
Bằng cách này, chúng tôi dành thời gian $O(1)$ cho mỗi cặp đỉnh và ký tự, tạo thành thời gian chạy $O(nk)$. Vấn đề chính ở đây là chúng tôi sao chép rất nhiều chuyển đổi từ $u$ trong trường hợp đầu tiên, trong khi các chuyển đổi của trường hợp thứ hai tạo thành trie và tổng thành $n$ trên tất cả các đỉnh. Để tránh sao chép $go[u][c]$, chúng tôi có thể sử dụng cấu trúc dữ liệu mảng liên tục, bằng cách sử dụng cấu trúc này ban đầu chúng tôi sao chép $go[u]$ vào $go[v]$ và sau đó chỉ cập nhật các giá trị cho các ký tự trong đó quá trình chuyển đổi sẽ khác nhau. Điều này dẫn đến thuật toán $O(n \log k)$.
## Ứng dụng
### Tìm tất cả các chuỗi từ một tập hợp nhất định trong văn bản
Chúng ta được cấp một tập hợp các chuỗi và một văn bản.
Chúng ta phải in tất cả các lần xuất hiện của tất cả các chuỗi từ tập hợp trong văn bản đã cho trong $O(\text{len} + \text{ans})$, trong đó $\text{len}$ là độ dài của văn bản và $\text{ans}$ là kích thước của câu trả lời.
Chúng tôi xây dựng một máy tự động cho bộ chuỗi này.
Bây giờ chúng ta sẽ xử lý từng chữ cái bằng cách sử dụng máy tự động,
bắt đầu từ gốc của tri.
Nếu chúng ta đang ở trạng thái $v$ bất kỳ lúc nào và chữ cái tiếp theo là $c$ thì chúng ta chuyển sang trạng thái tiếp theo bằng $\text{go}(v, c)$, do đó tăng độ dài của chuỗi con khớp hiện tại lên $1$ hoặc giảm nó bằng cách đi theo một liên kết hậu tố.
Làm cách nào chúng tôi có thể tìm ra trạng thái $v$, nếu có bất kỳ kết quả trùng khớp nào với chuỗi cho tập hợp?
Đầu tiên, rõ ràng là nếu chúng ta đứng trên đỉnh $\text{output}$ thì chuỗi tương ứng với đỉnh đó kết thúc tại vị trí này trong văn bản.
Tuy nhiên, đây không phải là trường hợp duy nhất có thể đạt được kết quả phù hợp:
nếu chúng ta có thể tiếp cận một hoặc nhiều đỉnh $\text{output}$ bằng cách di chuyển dọc theo các liên kết hậu tố thì cũng sẽ có một kết quả khớp tương ứng với mỗi đỉnh $\text{output}$ được tìm thấy.
Một ví dụ đơn giản chứng minh tình huống này có thể được tạo bằng cách sử dụng tập hợp các chuỗi $\{dabce, abc, bc\}$ và văn bản $dabc$.
Do đó, nếu chúng ta lưu trữ trong mỗi đỉnh $\text{output}$ chỉ mục của chuỗi tương ứng với nó (hoặc danh sách các chỉ mục nếu các chuỗi trùng lặp xuất hiện trong tập hợp), thì chúng ta có thể tìm thấy trong thời gian $O(n)$ chỉ mục của tất cả các chuỗi khớp với trạng thái hiện tại, bằng cách chỉ cần đi theo các liên kết hậu tố từ đỉnh hiện tại đến gốc.
Đây không phải là giải pháp hiệu quả nhất vì điều này dẫn đến độ phức tạp của $O(n ~ \text{len})$ nói chung.
Tuy nhiên, điều này có thể được tối ưu hóa bằng cách tính toán và lưu trữ đỉnh $\text{output}$ gần nhất có thể truy cập bằng các liên kết hậu tố (điều này đôi khi được gọi là liên kết **exit**).
Giá trị này chúng ta có thể tính toán một cách lười biếng trong thời gian tuyến tính.
Do đó, đối với mỗi đỉnh, chúng ta có thể tiến tới đỉnh được đánh dấu tiếp theo trong đường dẫn liên kết hậu tố trong thời gian $O(1)$, tức là tới trận đấu tiếp theo.
Do đó, đối với mỗi trận đấu, chúng tôi dành thời gian cho $O(1)$ và do đó chúng tôi đạt được độ phức tạp $O(\text{len} + \text{ans})$.
Nếu bạn chỉ muốn đếm số lần xuất hiện và không tìm thấy các chỉ số, bạn có thể tính số đỉnh được đánh dấu trong đường dẫn liên kết hậu tố cho mỗi đỉnh $v$.
Điều này có thể được tính tổng cộng theo thời gian $O(n)$.
Như vậy chúng ta có thể tổng hợp tất cả các kết quả trùng khớp trong $O(\text{len})$.
### Tìm chuỗi nhỏ nhất về mặt từ điển có độ dài nhất định không khớp với bất kỳ chuỗi nhất định nào
Một tập hợp các chuỗi và độ dài $L$ được cung cấp.
Chúng ta phải tìm một chuỗi có độ dài $L$, chuỗi này không chứa bất kỳ chuỗi nào và rút ra chuỗi nhỏ nhất về mặt từ điển trong số các chuỗi đó.
Chúng ta có thể xây dựng máy tự động cho tập hợp các chuỗi.
Hãy nhớ lại rằng các đỉnh $\text{output}$ là các trạng thái mà chúng ta khớp với một chuỗi trong tập hợp.
Vì trong nhiệm vụ này, chúng tôi phải tránh các trận đấu nên chúng tôi không được phép vào các trạng thái như vậy.
Mặt khác chúng ta có thể nhập tất cả các đỉnh khác.
Do đó, chúng tôi xóa tất cả các đỉnh "xấu" khỏi máy và trong biểu đồ còn lại của máy tự động, chúng tôi tìm thấy đường đi có độ dài nhỏ nhất theo từ điển $L$.
Nhiệm vụ này có thể được giải quyết trong $O(L)$ chẳng hạn bằng [tìm kiếm theo chiều sâu](../graph/depth-first-search.md).
### Tìm chuỗi ngắn nhất chứa tất cả các chuỗi đã cho
Ở đây chúng tôi sử dụng những ý tưởng tương tự.
Đối với mỗi đỉnh, chúng tôi lưu trữ một mặt nạ biểu thị các chuỗi khớp ở trạng thái này.
Khi đó bài toán có thể được phát biểu lại như sau:
ban đầu ở trạng thái $(v = \text{root},~ \text{mask} = 0)$, chúng tôi muốn đạt đến trạng thái $(v,~ \text{mask} = 2^n - 1)$, trong đó $n$ là số chuỗi trong tập hợp.
Khi chúng tôi chuyển từ trạng thái này sang trạng thái khác bằng một chữ cái, chúng tôi sẽ cập nhật mặt nạ cho phù hợp.
Bằng cách chạy [tìm kiếm theo chiều rộng đầu tiên] (../graph/breadth-first-search.md), chúng tôi có thể tìm thấy đường dẫn đến trạng thái $(v,~ \text{mask} = 2^n - 1)$ có độ dài nhỏ nhất.
### Tìm chuỗi có độ dài nhỏ nhất về mặt từ điển $L$ chứa các chuỗi $k$ {data-toc-label="Tìm chuỗi có độ dài nhỏ nhất theo từ điển L chứa k chuỗi"}
Như trong bài toán trước, chúng tôi tính toán cho mỗi đỉnh số lượng kết quả phù hợp với nó (đó là số đỉnh được đánh dấu có thể truy cập được bằng cách sử dụng các liên kết hậu tố).
Chúng ta trình bày lại bài toán: trạng thái hiện tại được xác định bởi bộ ba số $(v,~ \text{len},~ \text{cnt})$ và chúng ta muốn từ trạng thái $(\text{root},~ 0,~ 0)$ đến trạng thái $(v,~ L,~ k)$, trong đó $v$ có thể là bất kỳ đỉnh nào.
Do đó, chúng ta có thể tìm thấy đường dẫn như vậy bằng cách sử dụng tìm kiếm theo chiều sâu (và nếu tìm kiếm xem xét các cạnh theo thứ tự tự nhiên của chúng thì đường dẫn tìm thấy sẽ tự động là đường dẫn nhỏ nhất về mặt từ điển).
## Sự cố
- [UVA #11590 - Tra cứu tiền tố](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2637)
- [UVA #11171 - SMS](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2112)
- [UVA #10679 - Tôi Yêu Dây!!](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1620)
- [Codeforces - Chuỗi con x-prime](https://codeforces.com/problemset/problem/1400/F)
- [Codeforces - Tần số của chuỗi](http://codeforces.com/problemset/problem/963/D)
- [CodeChef - TWOSTRS](https://www.codechef.com/MAY20A/problems/TWOSTRS)
## Tham khảo
- [Stanford's CS166 - Aho-Corasick Automata](http://web.stanford.edu/class/archive/cs/cs166/cs166.1166/lectures/02/Slides02.pdf) ([Ngưng tụ](http://web.stanford.edu/class/archive/cs/cs166/cs166.1166/lectures/02/Small02.pdf))
