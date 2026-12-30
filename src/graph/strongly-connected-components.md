---
tags:
  - Translated
e_maxx_link: strong_connected_components
---

# Các thành phần liên thông mạnh và đồ thị ngưng tụ { #strongly-connected-components-and-the-condensation-graph }

## Định nghĩa { #definitions }
Gọi $G=(V,E)$ là một đồ thị có hướng với tập đỉnh $V$ và tập cạnh $E \subseteq V \times V$. Ta ký hiệu $n=|V|$ là số đỉnh và $m=|E|$ là số cạnh trong $G$. Dễ dàng mở rộng mọi định nghĩa trong bài này sang đồ thị đa cạnh, nhưng ta sẽ không đi sâu vào đó.

Một tập con các đỉnh $C \subseteq V$ được gọi là một **thành phần liên thông mạnh** nếu các điều kiện sau thỏa mãn:

- với mọi $u,v\in C$, nếu $u \neq v$ thì tồn tại đường đi từ $u$ tới $v$ và đường đi từ $v$ tới $u$, và
- $C$ là cực đại, nghĩa là không thể thêm đỉnh nào mà không vi phạm điều kiện trên.

Ta ký hiệu $\text{SCC}(G)$ là tập các thành phần liên thông mạnh của $G$. Các thành phần liên thông mạnh này không giao nhau, và phủ hết mọi đỉnh trong đồ thị. Vì vậy, tập $\text{SCC}(G)$ là một phép phân hoạch của $V$.

Xét đồ thị $G_\text{example}$ này, trong đó các thành phần liên thông mạnh được tô sáng:

<center><img src="strongly-connected-components-tikzpicture/graph.svg" alt="hình vẽ" style="width:700px;"/></center>

Ở đây ta có $\text{SCC}(G_\text{example})=\{\{0,7\},\{1,2,3,5,6\},\{4,9\},\{8\}\}.$ Ta có thể xác nhận rằng trong mỗi thành phần liên thông mạnh, mọi đỉnh đều đến được lẫn nhau.

Ta định nghĩa **đồ thị ngưng tụ** $G^{\text{SCC}}=(V^{\text{SCC}}, E^{\text{SCC}})$ như sau:

- các đỉnh của $G^{\text{SCC}}$ là các thành phần liên thông mạnh của $G$; tức là $V^{\text{SCC}} = \text{SCC}(G)$, và
- với mọi đỉnh $C_i,C_j$ của đồ thị ngưng tụ, có một cạnh từ $C_i$ tới $C_j$ khi và chỉ khi $C_i \neq C_j$ và tồn tại $a\in C_i$ và $b\in C_j$ sao cho có cạnh từ $a$ tới $b$ trong $G$.

Đồ thị ngưng tụ của $G_\text{example}$ trông như sau:

<center><img src="strongly-connected-components-tikzpicture/cond_graph.svg" alt="hình vẽ" style="width:600px;"/></center>


Tính chất quan trọng nhất của đồ thị ngưng tụ là nó **không có chu trình**. Thật vậy, theo định nghĩa đồ thị ngưng tụ không có 'khuyên tự' nào, và nếu có một chu trình đi qua hai hoặc nhiều đỉnh (thành phần liên thông mạnh) trong đồ thị ngưng tụ, thì do tính đến được của nhau, hợp của các thành phần liên thông mạnh đó phải tự nó là một thành phần liên thông mạnh: mâu thuẫn.

Thuật toán mô tả ở mục tiếp theo tìm tất cả các thành phần liên thông mạnh trong một đồ thị cho trước. Sau đó, đồ thị ngưng tụ có thể được xây dựng.

## Thuật toán Kosaraju { #kosarajus-algorithm }

### Mô tả thuật toán { #description-of-the-algorithm }
Thuật toán được mô tả này do Kosaraju và Sharir độc lập đề xuất vào khoảng năm 1980. Nó dựa trên hai chuỗi [tìm kiếm theo chiều sâu](depth-first-search.md), với thời gian chạy $O(n + m)$.

Ở bước đầu tiên của thuật toán, ta thực hiện một chuỗi các tìm kiếm theo chiều sâu (`dfs`), thăm toàn bộ đồ thị. Tức là, chừng nào còn đỉnh chưa được thăm, ta lấy một trong số đó, và khởi động một tìm kiếm theo chiều sâu từ đỉnh đó. Với mỗi đỉnh, ta theo dõi *thời điểm ra* $t_\text{out}[v]$. Đây là 'dấu thời gian' mà việc thực thi `dfs` trên đỉnh $v$ kết thúc, tức thời điểm mọi đỉnh đến được từ $v$ đã được thăm và thuật toán trở lại $v$. Bộ đếm dấu thời gian *không* được đặt lại giữa các lời gọi `dfs` liên tiếp. Thời điểm ra đóng vai trò then chốt trong thuật toán, điều sẽ trở nên rõ ràng khi ta bàn về định lý sau.

Trước tiên, ta định nghĩa thời điểm ra $t_\text{out}[C]$ của một thành phần liên thông mạnh $C$ là giá trị lớn nhất trong các giá trị $t_\text{out}[v]$ với mọi $v \in C.$ Hơn nữa, trong chứng minh định lý, ta sẽ nhắc tới *thời điểm vào* $t_{\text{in}}[v]$ cho mỗi đỉnh $v\in G$. Số $t_{\text{in}}[v]$ biểu diễn 'dấu thời gian' mà hàm đệ quy `dfs` được gọi trên đỉnh $v$ ở bước đầu tiên của thuật toán. Với một thành phần liên thông mạnh $C$, ta định nghĩa $t_{\text{in}}[C]$ là giá trị nhỏ nhất trong các giá trị $t_{\text{in}}[v]$ với mọi $v \in C$.

!!! info "Định lý"

    Gọi $C$ và $C'$ là hai thành phần liên thông mạnh khác nhau, và giả sử có cạnh từ $C$ tới $C'$ trong đồ thị ngưng tụ. Khi đó, $t_\text{out}[C] > t_\text{out}[C']$.

??? note "Chứng minh"

    Có hai trường hợp khác nhau, tùy theo thành phần nào sẽ được tìm kiếm theo chiều sâu gặp trước:

    - Trường hợp 1: thành phần $C$ được gặp trước (tức là $t_{\text{in}}[C] < t_{\text{in}}[C']$ ). Trong trường hợp này, tìm kiếm theo chiều sâu thăm một đỉnh $v \in C$ tại một thời điểm mà tất cả các đỉnh khác của các thành phần $C$ và $C'$ vẫn chưa được thăm. Vì có cạnh từ $C$ tới $C'$ trong đồ thị ngưng tụ, không chỉ mọi đỉnh khác trong $C$ đến được từ $v$ trong $G$, mà mọi đỉnh trong $C'$ cũng đến được. Điều này nghĩa là lần chạy `dfs` này, đang chạy từ đỉnh $v$, cũng sẽ thăm tất cả các đỉnh khác của các thành phần $C$ và $C'$ trong tương lai, nên các đỉnh này sẽ là con cháu của $v$ trong cây tìm kiếm theo chiều sâu. Điều này suy ra rằng với mỗi đỉnh $u \in (C \cup C')\setminus \{v\},$ ta có $t_\text{out}[v] > t_\text{out}[u]$. Vì vậy, $t_\text{out}[C] > t_\text{out}[C']$, hoàn thành trường hợp này của chứng minh.

    - Trường hợp 2: thành phần $C'$ được gặp trước (tức là $t_{\text{in}}[C] > t_{\text{in}}[C']$ ). Trong trường hợp này, tìm kiếm theo chiều sâu thăm một đỉnh $v \in C'$ tại một thời điểm mà tất cả các đỉnh khác của các thành phần $C$ và $C'$ vẫn chưa được thăm. Vì có cạnh từ $C$ tới $C'$ trong đồ thị ngưng tụ, $C$ không đến được từ $C'$, theo tính chất không chu trình. Do đó, lần chạy `dfs` đang chạy từ đỉnh $v$ sẽ không tới được đỉnh nào của $C$, nhưng nó sẽ thăm mọi đỉnh của $C'$. Các đỉnh của $C$ sẽ được thăm bởi một lần chạy `dfs` khác sau đó trong bước này của thuật toán, nên quả thật ta có $t_\text{out}[C] > t_\text{out}[C']$. Điều này hoàn thành chứng minh.

Định lý đã chứng minh rất quan trọng cho việc tìm các thành phần liên thông mạnh. Nó nghĩa là mọi cạnh trong đồ thị ngưng tụ đi từ một thành phần có giá trị $t_\text{out}$ lớn hơn tới một thành phần có giá trị nhỏ hơn.

Nếu ta sắp xếp tất cả các đỉnh $v \in V$ theo thứ tự giảm dần của thời điểm ra $t_\text{out}[v]$, thì đỉnh đầu tiên $u$ sẽ thuộc thành phần liên thông mạnh "gốc", thành phần không có cạnh vào trong đồ thị ngưng tụ. Bây giờ ta muốn chạy một loại tìm kiếm nào đó từ đỉnh $u$ này sao cho nó sẽ thăm mọi đỉnh trong thành phần liên thông mạnh của nó, nhưng không thăm các đỉnh khác. Bằng cách lặp lại như vậy, ta có thể dần tìm được tất cả các thành phần liên thông mạnh: ta xóa mọi đỉnh thuộc thành phần tìm được đầu tiên, rồi tìm đỉnh còn lại tiếp theo có giá trị $t_\text{out}$ lớn nhất, và chạy tìm kiếm này từ nó, v.v. Cuối cùng, ta sẽ tìm được tất cả các thành phần liên thông mạnh. Để tìm một phương pháp tìm kiếm hành xử như ta muốn, ta xét định lý sau:

!!! info "Định lý"

    Gọi $G^T$ là *đồ thị chuyển vị* của $G$, thu được bằng cách đảo chiều các cạnh trong $G$. Khi đó, $\text{SCC}(G)=\text{SCC}(G^T)$. Hơn nữa, đồ thị ngưng tụ của $G^T$ là chuyển vị của đồ thị ngưng tụ của $G$.

Chứng minh được bỏ qua (nhưng dễ dàng). Như hệ quả của định lý này, sẽ không có cạnh nào từ thành phần "gốc" tới các thành phần khác trong đồ thị ngưng tụ của $G^T$. Vì vậy, để thăm toàn bộ thành phần liên thông mạnh "gốc", chứa đỉnh $v$, ta chỉ cần chạy tìm kiếm theo chiều sâu từ đỉnh $v$ trong đồ thị chuyển vị $G^T$! Điều này sẽ thăm chính xác mọi đỉnh của thành phần liên thông mạnh này. Như đã đề cập trước đó, ta có thể rồi xóa các đỉnh này khỏi đồ thị. Sau đó, ta tìm đỉnh tiếp theo có giá trị $t_\text{out}[v]$ cực đại, và chạy tìm kiếm trong đồ thị chuyển vị bắt đầu từ đỉnh đó để tìm thành phần liên thông mạnh tiếp theo. Lặp lại như vậy, ta tìm được tất cả các thành phần liên thông mạnh.

Vậy, tóm lại, ta đã bàn thuật toán sau để tìm các thành phần liên thông mạnh:

 - Bước 1. Chạy một chuỗi tìm kiếm theo chiều sâu trên $G$, cho ta một danh sách (ví dụ `order`) các đỉnh, sắp xếp theo thời điểm ra $t_\text{out}$ tăng dần.

- Bước 2. Xây dựng đồ thị chuyển vị $G^T$, và chạy một chuỗi tìm kiếm theo chiều sâu trên các đỉnh theo thứ tự ngược (tức theo thứ tự giảm dần của thời điểm ra). Mỗi tìm kiếm theo chiều sâu sẽ cho một thành phần liên thông mạnh.

- Bước 3 (tùy chọn). Xây dựng đồ thị ngưng tụ.

Độ phức tạp thời gian của thuật toán là $O(n + m)$, vì tìm kiếm theo chiều sâu được thực hiện hai lần. Xây dựng đồ thị ngưng tụ cũng là $O(n+m).$

Cuối cùng, thích hợp khi nhắc tới [sắp xếp tô pô](topological-sort.md) ở đây. Ở bước 1, ta tìm các đỉnh theo thứ tự thời điểm ra tăng dần. Nếu $G$ không có chu trình, điều này tương ứng với phép sắp xếp tô pô (đảo ngược) của $G$. Ở bước 2, thuật toán tìm các thành phần liên thông mạnh theo thứ tự thời điểm ra giảm dần. Vì vậy, nó tìm các thành phần — các đỉnh của đồ thị ngưng tụ — theo một thứ tự tương ứng với phép sắp xếp tô pô của đồ thị ngưng tụ.

### Cài đặt { #implementation }
```{.cpp file=strongly_connected_components}
vector<bool> visited; // keeps track of which vertices are already visited

// runs depth first search starting at vertex v.
// each visited vertex is appended to the output vector when dfs leaves it.
void dfs(int v, vector<vector<int>> const& adj, vector<int> &output) {
    visited[v] = true;
    for (auto u : adj[v])
        if (!visited[u])
            dfs(u, adj, output);
    output.push_back(v);
}

// input: adj -- adjacency list of G
// output: components -- the strongy connected components in G
// output: adj_cond -- adjacency list of G^SCC (by root vertices)
void strongly_connected_components(vector<vector<int>> const& adj,
                                  vector<vector<int>> &components,
                                  vector<vector<int>> &adj_cond) {
    int n = adj.size();
    components.clear(), adj_cond.clear();

    vector<int> order; // will be a sorted list of G's vertices by exit time

    visited.assign(n, false);

    // first series of depth first searches
    for (int i = 0; i < n; i++)
        if (!visited[i])
            dfs(i, adj, order);

    // create adjacency list of G^T
    vector<vector<int>> adj_rev(n);
    for (int v = 0; v < n; v++)
        for (int u : adj[v])
            adj_rev[u].push_back(v);

    visited.assign(n, false);
    reverse(order.begin(), order.end());

    vector<int> roots(n, 0); // gives the root vertex of a vertex's SCC

    // second series of depth first searches
    for (auto v : order)
        if (!visited[v]) {
            std::vector<int> component;
            dfs(v, adj_rev, component);
            components.push_back(component);
            int root = *component.begin();
            for (auto u : component)
                roots[u] = root;
        }

    // add edges to condensation graph
    adj_cond.assign(n, {});
    for (int v = 0; v < n; v++)
        for (auto u : adj[v])
            if (roots[v] != roots[u])
                adj_cond[roots[v]].push_back(roots[u]);
}
```

Hàm `dfs` cài đặt tìm kiếm theo chiều sâu. Nó nhận đầu vào là danh sách kề và một đỉnh bắt đầu. Nó cũng nhận một tham chiếu tới vector `output`: mỗi đỉnh được thăm sẽ được thêm vào `output` khi `dfs` rời đỉnh đó.

Lưu ý rằng ta dùng hàm `dfs` cả ở bước đầu và bước hai của thuật toán. Ở bước đầu, ta truyền danh sách kề của $G$, và trong các lời gọi `dfs` liên tiếp, ta tiếp tục truyền cùng một 'vector output' `order`, sao cho cuối cùng ta thu được danh sách các đỉnh theo thứ tự thời điểm ra tăng dần. Ở bước hai, ta truyền danh sách kề của $G^T$, và trong mỗi lời gọi, ta truyền một 'vector output' `component` rỗng, vector này sẽ cho ta một thành phần liên thông mạnh mỗi lần.

## Thuật toán thành phần liên thông mạnh Tarjan { #tarjans-strongly-connected-components-algorithm }

### Mô tả thuật toán { #description-of-the-algorithm_1 }

Thuật toán được mô tả này lần đầu do Tarjan đề xuất năm 1972.
Nó dựa trên việc thực hiện một chuỗi các lời gọi DFS, dùng thông tin cố hữu trong cấu trúc của nó để xác định các thành phần liên thông mạnh (SCC), với thời gian chạy $O(n+m)$.

Khi áp dụng DFS trên một đỉnh, ta sẽ duyệt danh sách kề của nó, và trong trường hợp tìm được một đỉnh chưa được thăm, ta áp dụng đệ quy DFS cho nó.

Hãy xét cây được cảm sinh bởi chuỗi các lời gọi DFS, ta sẽ gọi nó là **cây DFS**.
Một khi ta lần đầu gọi DFS trên một đỉnh thuộc một SCC, mọi đỉnh của SCC đó sẽ được thăm trước khi lời gọi này kết thúc, vì chúng đều đến được lẫn nhau.
Trong cây DFS, đỉnh đầu tiên này sẽ là tổ tiên chung của mọi đỉnh khác của SCC; ta định nghĩa đỉnh này là **gốc của SCC**.

!!! info "Định lý"

    Mọi đỉnh của một SCC cảm sinh một đồ thị con liên thông của cây DFS.

??? note "Chứng minh"

    Ta đã xác định rằng mọi đỉnh của một SCC có một tổ tiên chung, đỉnh đầu tiên được thăm bởi lời gọi DFS.
    Hãy xét một đỉnh $v$ và gốc của nó, đỉnh $r$.
    Mọi đỉnh trên đường đi từ $r$ tới $v$ thuộc cùng một SCC. Tất cả các đỉnh này đến được từ $r$, và tất cả chúng tới được $v$, và vì theo định nghĩa $v$ tới được $r$, tất cả các đỉnh này đến được lẫn nhau.
    Vì mọi đường đi từ một gốc tới mọi đỉnh khác của SCC đều thuộc cùng một SCC, đồ thị con tạo thành là liên thông.

Lưu ý rằng các SCC chia tách hoàn hảo cây DFS thành các đồ thị con liên thông.

Ý tưởng của thuật toán sau đó như sau:

- Ta thực hiện một chuỗi các lời gọi DFS, áp dụng chúng đệ quy cho các đỉnh của các danh sách kề.

- Một khi ta kết thúc duyệt danh sách kề của một đỉnh, ta bằng cách nào đó có thể xác định nó có phải gốc hay không.
Phương pháp này sẽ được giải thích sau.

- Trong trường hợp đỉnh là gốc, ta sẽ ngay lập tức tìm và chiếm hữu tất cả các đỉnh của SCC của nó.

Khi mọi lời gọi kết thúc, tất cả các gốc sẽ được phát hiện và tất cả các đỉnh sẽ được chiếm hữu như một phần của một SCC nào đó.

Bây giờ ta hãy phân tích các tính chất của DFS khi quá trình chiếm hữu này được đưa vào.

!!! info "Định lý"

    Hãy xét đỉnh $v$ và giả sử ta vừa kết thúc duyệt danh sách kề của nó.
    Mọi đỉnh chưa được chiếm hữu trong cây con của nó thuộc cùng một SCC.

??? note "Chứng minh"

    Thuật toán sẽ chiếm hữu các đỉnh của một SCC khi gốc của nó được tìm thấy.
    Vì danh sách kề của $v$ đã được duyệt, mọi lời gọi DFS trên cây con của nó đã kết thúc, các gốc đã được phát hiện và các đỉnh thuộc SCC của chúng đã được chiếm hữu.
    Gốc của các đỉnh chưa được chiếm hữu còn lại sẽ là một tổ tiên mà quá trình chiếm hữu của nó chưa thực thi, nên nó là $v$ hoặc một tổ tiên của $v$.
    Vì $v$ nằm trên đường đi từ mọi đỉnh tới gốc của chúng và các SCC phải cảm sinh một đồ thị con liên thông của cây, cả $v$ và tất cả các đỉnh còn lại thuộc cùng một SCC.

!!! info "Định lý"

    Hãy xét đỉnh $v$ và giả sử ta đang duyệt danh sách kề của nó, hiện đang xử lý cạnh $(v, u)$.
    Nếu $u$ đã được một lời gọi DFS nào đó thăm và vẫn chưa được chiếm hữu, $v$ và $u$ thuộc cùng một SCC.

??? note "Chứng minh"

    Có các trường hợp khác nhau tùy theo loại cạnh:

    - Cạnh cây: nếu đây là cạnh cây, đây là lần đầu ta tìm thấy đỉnh $u$. Điều này nghĩa là ta phải trước tiên áp dụng đệ quy lời gọi DFS trên $u$ và xét nó sau khi lời gọi DFS của nó kết thúc. Nếu đỉnh $u$ vẫn chưa được chiếm hữu, gốc của nó là $v$ hoặc một tổ tiên của $v$, nên chúng phải thuộc cùng một SCC.

    - Cạnh ngược: đây là trường hợp đơn giản hơn, nếu $u$ là tổ tiên của $v$, chúng đến được lẫn nhau và theo định nghĩa thuộc cùng một SCC.

    - Cạnh xuôi: trước khi cạnh này được xử lý, có một chuỗi các lời gọi DFS kết thúc mà không tìm thấy gốc của $u$, đã quay lại $v$ mà lời gọi DFS của nó tiếp tục.
    Gốc của $u$ khi đó sẽ là một tổ tiên mà quá trình chiếm hữu của nó chưa thực thi, nên nó là $v$ hoặc một tổ tiên của $v$, nên chúng phải thuộc cùng một SCC.

    - Cạnh chéo: tương tự, trước khi cạnh này được xử lý, có một chuỗi các lời gọi DFS kết thúc mà không tìm thấy gốc của $u$, đã quay lại một tổ tiên chung của $u$ và $v$ mà lời gọi DFS của nó tiếp tục và khởi động một chuỗi lời gọi DFS mới dẫn tới lời gọi trên $v$.
    Gốc của $u$ khi đó sẽ là một tổ tiên mà quá trình chiếm hữu của nó chưa thực thi, và tất cả các ứng viên khả dĩ đều là tổ tiên chung với $v$.
    Vì gốc của $u$ là tổ tiên của $v$, nó tới được $v$, và vì $v$ bây giờ tới được $u$, chúng phải thuộc cùng một SCC.

Lưu ý, khi hai đỉnh thuộc cùng một thành phần, gốc của chúng phải là tổ tiên chung của cả hai đỉnh.

!!! info "Định lý"

    Gọi $v$ là một đỉnh. Các phát biểu sau là tương đương:

    1. Một đỉnh nào đó trong cây con của $v$ tới được một đỉnh chưa được chiếm hữu ngoài cây con.
    2. $v$ không phải gốc của một SCC.

??? note "Chứng minh"

    - $1. \implies 2.$:
    Giả sử một đỉnh $u$ nào đó trong cây con của $v$ tới được một đỉnh $w$ chưa được chiếm hữu ngoài cây con.
    Ta đã thiết lập rằng $u$ và $w$ thuộc cùng một SCC và gốc của chúng phải là tổ tiên chung của cả hai.
    Tổ tiên chung này tất yếu nằm ngoài cây con, và nó cũng sẽ là tổ tiên của $v$.
    Vì $v$ nằm trên đường đi từ gốc tới $u$, nó phải thuộc cùng một SCC, mà gốc của nó không phải $v$.

    - $\neg 1. \implies \neg 2.$:
    Giả sử không đỉnh nào trong cây con của $v$ tới được một đỉnh chưa được chiếm hữu ngoài cây con.
    Điều này phải nghĩa là không đỉnh nào trong cây con của $v$ tới được một tổ tiên của $v$.
    Các cạnh duy nhất khả dĩ tới các đỉnh ngoài cây con là các cạnh chéo tới các đỉnh đã được chiếm hữu;
    các đỉnh này không thể tới được một tổ tiên của $v$, vì nếu chúng làm vậy, chúng sẽ thuộc cùng SCC với $v$, điều bất khả thi vì SCC của chúng đã được xác định.
    Vì không tổ tiên nào của $v$ đến được từ cây con của nó, gốc của $v$ phải là chính $v$.

Bây giờ, ta phải tìm phương pháp cho phép xác định một đỉnh có phải gốc hay không, và các tính chất của quá trình chiếm hữu là cần thiết cho tính đúng đắn của nó.
Để đạt mục tiêu này, ta định nghĩa thời điểm vào $t_{in}[v]$ cho mỗi đỉnh $v \in G$ tương ứng với 'dấu thời gian' mà DFS được gọi trên $v$.
Theo định nghĩa, gốc là đỉnh đầu tiên của một SCC được DFS thăm nên nó sẽ có giá trị $t_{in}$ nhỏ nhất của SCC đó.

Gọi $v$ là một đỉnh và xét cây con của nó.
Tại thời điểm ta kết thúc duyệt danh sách kề của nó, mọi đỉnh đã được DFS thăm ngoài cây con sẽ có giá trị $t_{in}$ nhỏ hơn, vì DFS được gọi trên chúng trước khi bắt đầu trên $v$.

Khi xét quá trình chiếm hữu, giá trị $t_{in}$ của mọi đỉnh chưa được chiếm hữu ngoài cây con của $v$ nhỏ hơn $t_{in}[v]$.
Bây giờ ta có thể thấy cách dùng $t_{in}$ để xác định các gốc.
Ta xét giá trị nhỏ nhất của $t_{in}$ của các đỉnh chưa được chiếm hữu mà ta có thể tới được và ta truyền thông tin này tới các tổ tiên qua các cạnh cây.
Ta sẽ gọi giá trị được truyền là $t_{low}$.

Chính xác hơn, ta định nghĩa $t_{low}[v]$ là giá trị thấp nhất của $t_{in}$ mà một đỉnh trong cây con của $v$ có thể tới được qua một cạnh trực tiếp.
Do đó ta có thể phát hiện một đỉnh $v$ có phải gốc hay không bằng cách kiểm tra $t_{low}[v] < t_{in}[v]$.

Cuối cùng, để chiếm hữu các đỉnh, có nhiều cách làm, chẳng hạn một thuật toán duyệt đồ thị khác, nhưng cũng có thể dùng một cấu trúc dữ liệu đơn giản để theo dõi các đỉnh chưa được chiếm hữu.
Để xác định cấu trúc dữ liệu từ nguyên lý đầu tiên, hãy đi qua các phương thức nó phải cài đặt, chỉ có hai:

- Khi ta lần đầu thăm một đỉnh, ta đơn giản chèn nó vào cấu trúc dữ liệu, vì đỉnh này chưa được chiếm hữu.

- Khi ta tìm thấy một gốc, ta phải tìm tất cả các đỉnh chưa được chiếm hữu còn lại trong cây con của nó và xóa chúng khỏi cấu trúc dữ liệu.

Ta có thể tìm một cách diễn đạt thay thế cho phép xóa bằng cách nhận thấy rằng ngay sau khi duyệt danh sách kề của một đỉnh $v$, tất cả các đỉnh được đặt vào cấu trúc dữ liệu sau $v$ đều thuộc cây con của nó.
Nếu $v$ là gốc, tất cả các đỉnh còn lại được chèn sau $v$ phải bị xóa.
Vậy phép xóa có thể được mô tả thay thế như sau:

- Khi ta tìm thấy một gốc, ta phải tìm và xóa tất cả các đỉnh còn lại được chèn sau nó.

Bây giờ ta có thể thấy điều này có thể được cài đặt bằng một ngăn xếp:

- Khi ta lần đầu thăm một đỉnh, ta đẩy nó lên ngăn xếp.

- Khi ta tìm thấy một gốc, ta lấy ra mọi phần tử cho tới khi lấy ra chính gốc đó.

Điều này cuối cùng cho phép ta cài đặt thuật toán.

Độ phức tạp thời gian của chuỗi các lời gọi DFS là $O(n + m)$.
Xét ngăn xếp, độ phức tạp của nó là $O(n)$ tổng hợp vì mỗi đỉnh chỉ được đẩy và lấy ra một lần.
Tổng độ phức tạp thời gian do đó là $O(n + m)$.

Như một nhận xét thêm, các gốc được tìm theo thứ tự tô pô đảo ngược.
Trong thuật toán, đỉnh là gốc nếu không có cạnh nào tới các đỉnh chưa được chiếm hữu ngoài cây con của nó, nghĩa là mọi thành phần khác đến được đều hoặc nằm trong cây con của nó (và do đó gốc của chúng đã được tìm thấy) hoặc chúng nối tới các đỉnh đã được chiếm hữu ngoài cây con (mà gốc của chúng cũng đã được tìm thấy).
Vậy mọi thành phần đến được đều đã được tìm thấy, nghĩa là chúng được giới thiệu theo một thứ tự tô pô đảo ngược hợp lệ của đồ thị ngưng tụ.

### Cài đặt { #implementation_1 }

```{.cpp file=tarjan_scc}
vector<int> st;    // - stack holding the unclaimed vertices
vector<int> roots; // - keeps track of the SCC roots of the vertices
int timer;         // - dfs timestamp counter
vector<int> t_in;  // - keeps track of the dfs timestamp of the vertices
vector<int> t_low; // - keeps track of the lowest t_in of unclaimed vertices
                   // reachable in the subtree

// implements the tarjan algorithm for strongly connected components
void dfs(int v, vector<vector<int>> const &adj, vector<vector<int>> &components) {

  t_low[v] = t_in[v] = timer++;
  st.push_back(v);

  for (auto u : adj[v]) {
    if (t_in[u] == -1) { // tree-edge
      dfs(u, adj, components);
      t_low[v] = min(t_low[v], t_low[u]);
    } else if (roots[u] == -1) { // back-edge, cross-edge or forward-edge to an unclaimed vertex
      t_low[v] = min(t_low[v], t_in[u]);
    }
  }

  if (t_low[v] == t_in[v]) { // vertex is a root
    components.push_back({v}); // initializes a new component with root v
    while (true) {
      int u = st.back();
      st.pop_back();
      roots[u] = v; // claims the vertex
      if (u == v)
        break;
      components.back().push_back(u); // adds vertex u to the component of v
    }
  }
}

// input: adj -- adjacency list of G
// output: components -- the strongy connected components in G
// output: adj_cond -- adjacency list of G^SCC (by root vertices)
void strongly_connected_components(vector<vector<int>> const &adj,
                                   vector<vector<int>> &components,
                                   vector<vector<int>> &adj_cond) {
  components.clear();
  adj_cond.clear();

  int n = adj.size();

  st.clear();
  roots.assign(n, -1);
  timer = 0;
  t_in.assign(n, -1);
  t_low.assign(n, -1);

  // applies the tarjan algorithm to all the vertices
  // adds vertices to the components in reverse topological order
  for (int v = 0; v < n; v++) {
    if (t_in[v] == -1) {
      dfs(v, adj, components);
    }
  }

  // adds edges to the condensation graph
  adj_cond.assign(n, {});
  for (int v = 0; v < n; v++) {
    for (auto u : adj[v])
      if (roots[v] != roots[u])
        adj_cond[roots[v]].push_back(roots[u]);
  }
}
```

Ta có một [submission được chấp nhận](https://judge.yosupo.jp/submission/334251) với mã này trên Library Checker.

Như nhận xét cuối cùng, có một cách khác để duyệt danh sách kề.
Hiện tại, ta đang làm như sau:

```c++
for (auto u : adj[v]) {
  if (t_in[u] == -1) { // tree-edge
    dfs(u, adj);
    t_low[v] = min(t_low[v], t_low[u]);
  } else if (roots[u] == -1) { // back-edge, cross-edge or forward-edge to an unclaimed vertex
    t_low[v] = min(t_low[v], t_in[u]);
  }
}
```

Ngoài ra, ta có thể làm:

```c++
for (auto u : adj[v]) {
  if (t_in[u] == -1) // vertex is not visited
    dfs(u, adj);
  if (roots[u] == -1) // vertex has not been claimed
    t_low[v] = min(t_low[v], t_low[u]);
}
```

$ t_{low} $ được dùng để truyền thông tin tới gốc, và khi ta thực hiện `t_low[v] = min(t_low[v], t_in[u])`, ta biết rằng $u$ và $v$ thuộc cùng một SCC.
Nếu $t_{low}[u]$ được truyền cho tới gốc của $u$, nó cũng có thể được truyền qua $v$ vì gốc là giống nhau.
Vì $t_{low}[u] \leq t_{in}[u]$, điều này không gây ra xung đột nào, mà chỉ cải thiện chặn trên trên gốc của $v$.

## Xây dựng đồ thị ngưng tụ { #building-the-condensation-graph }

Khi xây dựng danh sách kề của đồ thị ngưng tụ, ta chọn *gốc* của mỗi thành phần làm đỉnh đầu tiên trong danh sách đỉnh của nó (đây là lựa chọn tùy ý). Đỉnh gốc này đại diện cho toàn bộ SCC của nó. Với mỗi đỉnh `v`, giá trị `roots[v]` chỉ ra đỉnh gốc của SCC mà `v` thuộc về.

Đồ thị ngưng tụ của ta bây giờ được cho bởi các đỉnh `components` (một thành phần liên thông mạnh tương ứng một đỉnh trong đồ thị ngưng tụ), và danh sách kề được cho bởi `adj_cond`, chỉ dùng các đỉnh gốc của các thành phần liên thông mạnh. Lưu ý rằng ta sinh một cạnh từ $C$ tới $C'$ trong $G^\text{SCC}$ cho mỗi cạnh từ một $a\in C$ nào đó tới một $b\in C'$ nào đó trong $G$ (nếu $C\neq C'$). Điều này suy ra rằng trong cài đặt của ta, ta có thể có nhiều cạnh giữa hai thành phần trong đồ thị ngưng tụ.

## Tài liệu tham khảo { #literature }

* Thomas Cormen, Charles Leiserson, Ronald Rivest, Clifford Stein. Introduction to Algorithms [2005].
* M. Sharir. A strong-connectivity algorithm and its applications in data-flow analysis [1979].
* Robert Tarjan. Depth-first search and linear graph algorithms [1972].

## Bài tập { #practice-problems }

* [SPOJ - Good Travels](http://www.spoj.com/problems/GOODA/)
* [SPOJ - Lego](http://www.spoj.com/problems/LEGO/)
* [Codechef - Chef and Round Run](https://www.codechef.com/AUG16/problems/CHEFRRUN)
* [UVA - 11838 - Come and Go](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2938)
* [UVA 247 - Calling Circles](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=183)
* [UVA 13057 - Prove Them All](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4955)
* [UVA 12645 - Water Supply](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4393)
* [UVA 11770 - Lighting Away](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2870)
* [UVA 12926 - Trouble in Terrorist Town](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=862&page=show_problem&problem=4805)
* [UVA 11324 - The Largest Clique](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2299)
* [UVA 11709 - Trust groups](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2756)
* [UVA 12745 - Wishmaster](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4598)
* [SPOJ - True Friends](http://www.spoj.com/problems/TFRIENDS/)
* [SPOJ - Capital City](http://www.spoj.com/problems/CAPCITY/)
* [Codeforces - Scheme](http://codeforces.com/contest/22/problem/E)
* [SPOJ - Ada and Panels](http://www.spoj.com/problems/ADAPANEL/)
* [CSES - Flight Routes Check](https://cses.fi/problemset/task/1682)
* [CSES - Planets and Kingdoms](https://cses.fi/problemset/task/1683)
* [CSES - Coin Collector](https://cses.fi/problemset/task/1686)
* [Codeforces - Checkposts](https://codeforces.com/problemset/problem/427/C)
