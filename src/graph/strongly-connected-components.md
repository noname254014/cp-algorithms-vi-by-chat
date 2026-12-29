---
tags:
  - Translated
e_maxx_link: strong_connected_components
---

# Các thành phần liên thông mạnh và đồ thị ngưng tụ { #strongly-connected-components-and-the-condensation-graph }

## Định nghĩa { #definitions }
Gọi $G=(V,E)$ là một đồ thị có hướng với tập đỉnh $V$ và tập cạnh $E \subseteq V \times V$. Ta ký hiệu $n=|V|$ là số đỉnh và $m=|E|$ là số cạnh trong $G$. Việc mở rộng mọi định nghĩa trong bài viết này sang multigraph là dễ dàng, nhưng ta sẽ không tập trung vào điều đó.

Một tập con các đỉnh $C \subseteq V$ được gọi là một **thành phần liên thông mạnh** (strongly connected component) nếu các điều kiện sau thỏa mãn:

- với mọi $u,v\in C$, nếu $u \neq v$ thì tồn tại một đường đi từ $u$ đến $v$ và một đường đi từ $v$ đến $u$, và
- $C$ là cực đại, theo nghĩa không đỉnh nào có thể được thêm vào mà không vi phạm điều kiện trên.

Ta ký hiệu $\text{SCC}(G)$ là tập các thành phần liên thông mạnh của $G$. Các thành phần liên thông mạnh này không giao nhau, và bao phủ tất cả các đỉnh trong đồ thị. Do đó, tập $\text{SCC}(G)$ là một phân hoạch của $V$.

Xét đồ thị $G_\text{example}$ này, trong đó các thành phần liên thông mạnh được tô sáng:

<center><img src="strongly-connected-components-tikzpicture/graph.svg" alt="drawing" style="width:700px;"/></center>

Ở đây ta có $\text{SCC}(G_\text{example})=\{\{0,7\},\{1,2,3,5,6\},\{4,9\},\{8\}\}.$ Ta có thể xác nhận rằng trong mỗi thành phần liên thông mạnh, tất cả các đỉnh đều có thể đi tới nhau.

Ta định nghĩa **đồ thị ngưng tụ** (condensation graph) $G^{\text{SCC}}=(V^{\text{SCC}}, E^{\text{SCC}})$ như sau:

- các đỉnh của $G^{\text{SCC}}$ là các thành phần liên thông mạnh của $G$; tức là $V^{\text{SCC}} = \text{SCC}(G)$, và
- với mọi đỉnh $C_i,C_j$ của đồ thị ngưng tụ, có một cạnh từ $C_i$ đến $C_j$ nếu và chỉ nếu $C_i \neq C_j$ và tồn tại $a\in C_i$ và $b\in C_j$ sao cho có một cạnh từ $a$ đến $b$ trong $G$.

Đồ thị ngưng tụ của $G_\text{example}$ trông như sau:

<center><img src="strongly-connected-components-tikzpicture/cond_graph.svg" alt="drawing" style="width:600px;"/></center>


Tính chất quan trọng nhất của đồ thị ngưng tụ là nó **không có chu trình**. Thật vậy, theo định nghĩa không có 'khuyên' trong đồ thị ngưng tụ, và nếu có một chu trình đi qua hai hoặc nhiều đỉnh (thành phần liên thông mạnh) trong đồ thị ngưng tụ, thì do tính chất với tới được, hợp của các thành phần liên thông mạnh này phải tự nó là một thành phần liên thông mạnh: mâu thuẫn.

Thuật toán được mô tả trong phần tiếp theo sẽ tìm tất cả các thành phần liên thông mạnh trong một đồ thị cho trước. Sau đó, đồ thị ngưng tụ có thể được xây dựng.

## Thuật toán của Kosaraju { #kosarajus-algorithm }

### Mô tả thuật toán { #description-of-the-algorithm }
Thuật toán được mô tả được Kosaraju và Sharir đề xuất độc lập vào khoảng năm 1980. Nó dựa trên hai chuỗi [tìm kiếm theo chiều sâu](depth-first-search.md), với thời gian chạy $O(n + m)$.

Trong bước đầu tiên của thuật toán, ta thực hiện một chuỗi các lần tìm kiếm theo chiều sâu (`dfs`), thăm toàn bộ đồ thị. Tức là, chừng nào còn đỉnh chưa được thăm, ta lấy một trong số chúng, và khởi động một tìm kiếm theo chiều sâu từ đỉnh đó. Với mỗi đỉnh, ta theo dõi *thời điểm ra* (exit time) $t_\text{out}[v]$. Đây là 'mốc thời gian' mà việc thực thi `dfs` trên đỉnh $v$ kết thúc, tức là thời điểm tất cả các đỉnh với tới được từ $v$ đã được thăm và thuật toán quay lại $v$. Bộ đếm mốc thời gian *không* được đặt lại giữa các lần gọi `dfs` liên tiếp. Các thời điểm ra đóng vai trò then chốt trong thuật toán, điều này sẽ trở nên rõ ràng khi ta thảo luận định lý sau.

Trước tiên, ta định nghĩa thời điểm ra $t_\text{out}[C]$ của một thành phần liên thông mạnh $C$ là giá trị lớn nhất trong các giá trị $t_\text{out}[v]$ với mọi $v \in C.$ Hơn nữa, trong chứng minh định lý, ta sẽ nhắc đến *thời điểm vào* (entry time) $t_{\text{in}}[v]$ cho mỗi đỉnh $v\in G$. Số $t_{\text{in}}[v]$ biểu diễn 'mốc thời gian' mà hàm đệ quy `dfs` được gọi trên đỉnh $v$ trong bước đầu tiên của thuật toán. Với một thành phần liên thông mạnh $C$, ta định nghĩa $t_{\text{in}}[C]$ là giá trị nhỏ nhất trong các giá trị $t_{\text{in}}[v]$ với mọi $v \in C$.

!!! info "Định lý"

    Gọi $C$ và $C'$ là hai thành phần liên thông mạnh khác nhau, và giả sử có một cạnh từ $C$ đến $C'$ trong đồ thị ngưng tụ. Khi đó, $t_\text{out}[C] > t_\text{out}[C']$.

??? note "Chứng minh"

    Có hai trường hợp khác nhau, tùy thuộc vào việc thành phần nào được tìm kiếm theo chiều sâu chạm tới trước:

    - Trường hợp 1: thành phần $C$ được chạm tới trước (tức là $t_{\text{in}}[C] < t_{\text{in}}[C']$). Trong trường hợp này, tìm kiếm theo chiều sâu thăm một đỉnh $v \in C$ tại một thời điểm mà tất cả các đỉnh khác của các thành phần $C$ và $C'$ chưa được thăm. Vì có một cạnh từ $C$ đến $C'$ trong đồ thị ngưng tụ, không chỉ tất cả các đỉnh khác trong $C$ với tới được từ $v$ trong $G$, mà tất cả các đỉnh trong $C'$ cũng với tới được. Điều này có nghĩa là lần thực thi `dfs` này, đang chạy từ đỉnh $v$, cũng sẽ thăm tất cả các đỉnh khác của các thành phần $C$ và $C'$ trong tương lai, nên các đỉnh này sẽ là con cháu của $v$ trong cây tìm kiếm theo chiều sâu. Điều này kéo theo với mỗi đỉnh $u \in (C \cup C')\setminus \{v\},$ ta có $t_\text{out}[v] > t_\text{out}[u]$. Do đó, $t_\text{out}[C] > t_\text{out}[C']$, hoàn tất trường hợp này của chứng minh.

    - Trường hợp 2: thành phần $C'$ được chạm tới trước (tức là $t_{\text{in}}[C] > t_{\text{in}}[C']$). Trong trường hợp này, tìm kiếm theo chiều sâu thăm một đỉnh $v \in C'$ tại một thời điểm mà tất cả các đỉnh khác của các thành phần $C$ và $C'$ chưa được thăm. Vì có một cạnh từ $C$ đến $C'$ trong đồ thị ngưng tụ, $C$ không với tới được từ $C'$, theo tính chất không có chu trình. Do đó, lần thực thi `dfs` đang chạy từ đỉnh $v$ sẽ không chạm tới đỉnh nào của $C$, nhưng nó sẽ thăm tất cả các đỉnh của $C'$. Các đỉnh của $C$ sẽ được thăm bởi một lần thực thi `dfs` khác sau đó trong bước này của thuật toán, nên thực sự ta có $t_\text{out}[C] > t_\text{out}[C']$. Điều này hoàn tất chứng minh.

Định lý đã chứng minh rất quan trọng cho việc tìm các thành phần liên thông mạnh. Nó có nghĩa là mọi cạnh trong đồ thị ngưng tụ đều đi từ một thành phần có giá trị $t_\text{out}$ lớn hơn đến một thành phần có giá trị nhỏ hơn.

Nếu ta sắp xếp tất cả các đỉnh $v \in V$ theo thứ tự giảm dần của thời điểm ra $t_\text{out}[v]$, thì đỉnh đầu tiên $u$ sẽ thuộc về thành phần liên thông mạnh "gốc", thành phần không có cạnh đi vào trong đồ thị ngưng tụ. Bây giờ ta muốn chạy một loại tìm kiếm nào đó từ đỉnh $u$ này sao cho nó sẽ thăm tất cả các đỉnh trong thành phần liên thông mạnh của nó, nhưng không thăm các đỉnh khác. Bằng cách lặp lại việc này, ta có thể dần tìm ra tất cả các thành phần liên thông mạnh: ta xóa tất cả các đỉnh thuộc thành phần đầu tiên tìm được, rồi tìm đỉnh còn lại tiếp theo có giá trị $t_\text{out}$ lớn nhất, và chạy tìm kiếm này từ nó, và cứ thế. Cuối cùng, ta sẽ tìm được tất cả các thành phần liên thông mạnh. Để tìm một phương pháp tìm kiếm hoạt động như ta muốn, ta xét định lý sau:

!!! info "Định lý"

    Gọi $G^T$ là *đồ thị chuyển vị* (transpose graph) của $G$, thu được bằng cách đảo chiều các cạnh trong $G$. Khi đó, $\text{SCC}(G)=\text{SCC}(G^T)$. Hơn nữa, đồ thị ngưng tụ của $G^T$ là đồ thị chuyển vị của đồ thị ngưng tụ của $G$.

Chứng minh được bỏ qua (nhưng đơn giản). Như hệ quả của định lý này, sẽ không có cạnh nào từ thành phần "gốc" đến các thành phần khác trong đồ thị ngưng tụ của $G^T$. Do đó, để thăm toàn bộ thành phần liên thông mạnh "gốc", chứa đỉnh $v$, ta chỉ cần chạy một tìm kiếm theo chiều sâu từ đỉnh $v$ trong đồ thị chuyển vị $G^T$! Việc này sẽ thăm chính xác tất cả các đỉnh của thành phần liên thông mạnh này. Như đã đề cập trước đó, ta có thể xóa các đỉnh này khỏi đồ thị. Sau đó, ta tìm đỉnh tiếp theo có giá trị $t_\text{out}[v]$ lớn nhất, và chạy tìm kiếm trong đồ thị chuyển vị bắt đầu từ đỉnh đó để tìm thành phần liên thông mạnh tiếp theo. Lặp lại việc này, ta tìm được tất cả các thành phần liên thông mạnh.

Vậy, tóm lại, ta đã thảo luận thuật toán sau để tìm các thành phần liên thông mạnh:

 - Bước 1. Chạy một chuỗi các lần tìm kiếm theo chiều sâu trên $G$, cho ra một danh sách (ví dụ `order`) các đỉnh, được sắp xếp theo thời điểm ra $t_\text{out}$ tăng dần.

- Bước 2. Xây dựng đồ thị chuyển vị $G^T$, và chạy một chuỗi các lần tìm kiếm theo chiều sâu trên các đỉnh theo thứ tự ngược lại (tức là theo thứ tự giảm dần của thời điểm ra). Mỗi lần tìm kiếm theo chiều sâu sẽ cho ra một thành phần liên thông mạnh.

- Bước 3 (tùy chọn). Xây dựng đồ thị ngưng tụ.

Độ phức tạp thời gian của thuật toán là $O(n + m)$, vì tìm kiếm theo chiều sâu được thực hiện hai lần. Việc xây dựng đồ thị ngưng tụ cũng là $O(n+m).$

Cuối cùng, cũng thích hợp khi nhắc đến [sắp xếp topo](topological-sort.md) ở đây. Trong bước 1, ta tìm các đỉnh theo thứ tự thời điểm ra tăng dần. Nếu $G$ không có chu trình, điều này tương ứng với một phép sắp xếp topo (đảo ngược) của $G$. Trong bước 2, thuật toán tìm các thành phần liên thông mạnh theo thứ tự thời điểm ra giảm dần. Do đó, nó tìm các thành phần — các đỉnh của đồ thị ngưng tụ — theo một thứ tự tương ứng với phép sắp xếp topo của đồ thị ngưng tụ.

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

Hàm `dfs` cài đặt tìm kiếm theo chiều sâu. Nó nhận đầu vào một danh sách kề và một đỉnh bắt đầu. Nó cũng nhận một tham chiếu đến vector `output`: mỗi đỉnh được thăm sẽ được thêm vào `output` khi `dfs` rời đỉnh đó.

Lưu ý rằng ta dùng hàm `dfs` cả trong bước đầu tiên lẫn bước thứ hai của thuật toán. Trong bước đầu tiên, ta truyền vào danh sách kề của $G$, và trong các lần gọi `dfs` liên tiếp, ta luôn truyền cùng một 'vector đầu ra' `order`, sao cho cuối cùng ta thu được danh sách các đỉnh theo thứ tự thời điểm ra tăng dần. Trong bước thứ hai, ta truyền vào danh sách kề của $G^T$, và trong mỗi lần gọi, ta truyền một 'vector đầu ra' rỗng `component`, vector này sẽ chứa các đỉnh của một thành phần liên thông mạnh.

## Thuật toán các thành phần liên thông mạnh của Tarjan { #tarjans-strongly-connected-components-algorithm }

### Mô tả thuật toán { #description-of-the-algorithm_1 }

Thuật toán được mô tả được Tarjan đề xuất lần đầu năm 1972.
Nó dựa trên việc thực hiện một chuỗi các lần gọi DFS, sử dụng thông tin vốn có trong cấu trúc của nó để xác định các thành phần liên thông mạnh (SCC), với thời gian chạy $O(n+m)$.

Khi áp dụng DFS trên một đỉnh, ta sẽ duyệt danh sách kề của nó, và nếu tìm thấy một đỉnh chưa được thăm, ta đệ quy áp dụng DFS lên nó.

Hãy xét cây được cảm sinh bởi chuỗi các lần gọi DFS, ta sẽ gọi nó là **cây DFS**.
Khi ta lần đầu gọi DFS trên một đỉnh thuộc một SCC, tất cả các đỉnh của SCC đó sẽ được thăm trước khi lần gọi này kết thúc, vì chúng đều với tới được lẫn nhau.
Trong cây DFS, đỉnh đầu tiên này sẽ là tổ tiên chung của tất cả các đỉnh khác của SCC; ta định nghĩa đỉnh này là **gốc của SCC**.

!!! info "Định lý"

    Tất cả các đỉnh của một SCC cảm sinh một đồ thị con liên thông của cây DFS.

??? note "Chứng minh"

    Ta đã xác định rằng tất cả các đỉnh của một SCC có một tổ tiên chung, là đỉnh đầu tiên được một lần gọi DFS thăm.
    Hãy xét một đỉnh $v$ và gốc của nó, đỉnh $r$.
    Tất cả các đỉnh trên đường đi từ $r$ đến $v$ thuộc cùng một SCC. Tất cả các đỉnh này với tới được từ $r$, và tất cả chúng đều với tới được $v$, và vì theo định nghĩa $v$ với tới được $r$, tất cả các đỉnh này với tới được lẫn nhau.
    Vì tất cả các đường đi từ gốc đến mọi đỉnh khác của SCC đều thuộc cùng một SCC, đồ thị con được tạo thành là liên thông.

Lưu ý rằng các SCC phân chia hoàn hảo cây DFS thành các đồ thị con liên thông.

Ý tưởng của thuật toán sau đó là như sau:

- Ta thực hiện một chuỗi các lần gọi DFS, áp dụng đệ quy chúng lên các đỉnh của các danh sách kề.

- Khi ta kết thúc duyệt danh sách kề của một đỉnh, ta bằng cách nào đó có thể xác định nó có phải là gốc hay không.
Phương pháp này sẽ được giải thích sau.

- Trong trường hợp đỉnh là gốc, ta sẽ ngay lập tức tìm và nhận diện (claim) tất cả các đỉnh của SCC của nó.

Khi tất cả các lần gọi kết thúc, tất cả các gốc sẽ được phát hiện và tất cả các đỉnh sẽ được nhận diện như một phần của một SCC nào đó.

Bây giờ ta phân tích các tính chất của DFS khi quá trình nhận diện này được đưa vào.

!!! info "Định lý"

    Hãy xét đỉnh $v$ và giả sử ta vừa kết thúc duyệt danh sách kề của nó.
    Tất cả các đỉnh chưa được nhận diện trong cây con của nó thuộc cùng một SCC.

??? note "Chứng minh"

    Thuật toán sẽ nhận diện các đỉnh của một SCC khi gốc của nó được tìm thấy.
    Vì danh sách kề của $v$ đã được duyệt, tất cả các lần gọi DFS trên cây con của nó đã kết thúc, các gốc đã được phát hiện và các đỉnh thuộc các SCC của chúng đã được nhận diện.
    Gốc của các đỉnh chưa được nhận diện còn lại sẽ là một tổ tiên mà quá trình nhận diện của nó chưa chạy, nên nó hoặc là $v$ hoặc là một tổ tiên của $v$.
    Vì $v$ nằm trên đường đi từ tất cả các đỉnh đến gốc của chúng và các SCC phải cảm sinh một đồ thị con liên thông của cây, cả $v$ lẫn tất cả các đỉnh còn lại đều thuộc cùng một SCC.

!!! info "Định lý"

    Hãy xét đỉnh $v$ và giả sử ta đang duyệt danh sách kề của nó, hiện đang xử lý cạnh $(v, u)$.
    Nếu $u$ đã được thăm bởi một lần gọi DFS nào đó và vẫn chưa được nhận diện, $v$ và $u$ thuộc cùng một SCC.

??? note "Chứng minh"

    Có các trường hợp khác nhau tùy thuộc vào loại cạnh:

    - Cạnh cây (tree-edge): nếu đây là cạnh cây, đây là lần đầu tiên ta tìm thấy đỉnh $u$. Điều này có nghĩa là ta phải trước tiên đệ quy áp dụng lần gọi DFS trên $u$ và xét nó sau khi lần gọi DFS của nó kết thúc. Nếu đỉnh $u$ vẫn chưa được nhận diện, gốc của nó hoặc là $v$ hoặc là một tổ tiên của $v$, nên chúng phải thuộc cùng một SCC.

    - Cạnh ngược (back-edge): đây là trường hợp đơn giản hơn, nếu $u$ là tổ tiên của $v$, chúng với tới được lẫn nhau và theo định nghĩa thuộc cùng một SCC.

    - Cạnh xuôi (forward-edge): trước khi cạnh này được xử lý, đã có một chuỗi các lần gọi DFS kết thúc mà không tìm thấy gốc của $u$, đã quay lại $v$ mà lần gọi DFS của nó tiếp tục.
    Gốc của $u$ sau đó sẽ là một tổ tiên mà quá trình nhận diện của nó chưa chạy, nên nó hoặc là $v$ hoặc là một tổ tiên của $v$, nên chúng phải thuộc cùng một SCC.

    - Cạnh ngang (cross-edge): tương tự, trước khi cạnh này được xử lý, đã có một chuỗi các lần gọi DFS kết thúc mà không tìm thấy gốc của $u$, đã quay lại một tổ tiên chung của $u$ và $v$ mà lần gọi DFS của nó tiếp tục và khởi động một chuỗi các lần gọi DFS mới dẫn đến một lần gọi trên $v$.
    Gốc của $u$ sau đó sẽ là một tổ tiên mà quá trình nhận diện của nó chưa chạy, và tất cả các ứng viên có thể đều là tổ tiên chung với $v$.
    Vì gốc của $u$ là một tổ tiên của $v$, nó với tới được $v$, và vì $v$ bây giờ với tới được $u$, chúng phải thuộc cùng một SCC.

Lưu ý, khi hai đỉnh thuộc cùng một thành phần, gốc của chúng phải là một tổ tiên chung của cả hai đỉnh.

!!! info "Định lý"

    Gọi $v$ là một đỉnh. Các phát biểu sau là tương đương:

    1. Một số đỉnh trong cây con của $v$ với tới được một đỉnh chưa được nhận diện ngoài cây con.
    2. $v$ không phải là gốc của một SCC.

??? note "Chứng minh"

    - $1. \implies 2.$:
    Giả sử một đỉnh $u$ nào đó trong cây con của $v$ với tới được một đỉnh chưa được nhận diện $w$ ngoài cây con.
    Ta đã thiết lập rằng $u$ và $w$ thuộc cùng một SCC và gốc của chúng phải là một tổ tiên chung của cả hai.
    Tổ tiên chung này nhất thiết nằm ngoài cây con, và nó cũng sẽ là một tổ tiên của $v$.
    Vì $v$ nằm trên đường đi từ gốc đến $u$, nó phải thuộc cùng một SCC, mà gốc của SCC đó không phải là $v$.

    - $\neg 1. \implies \neg 2.$:
    Giả sử không đỉnh nào trong cây con của $v$ với tới được một đỉnh chưa được nhận diện ngoài cây con.
    Điều này phải có nghĩa là không đỉnh nào trong cây con của $v$ với tới được một tổ tiên của $v$.
    Các cạnh duy nhất có thể đến các đỉnh ngoài cây con là các cạnh ngang đến các đỉnh đã được nhận diện;
    các đỉnh này không thể với tới một tổ tiên của $v$, vì nếu chúng làm được, chúng sẽ thuộc cùng một SCC với $v$, điều bất khả thi vì SCC của chúng đã được xác định.
    Vì không tổ tiên nào của $v$ với tới được từ cây con của nó, gốc của $v$ phải là chính $v$.

Bây giờ, ta phải tìm phương pháp cho phép xác định một đỉnh có phải là gốc hay không, và các tính chất của quá trình nhận diện là cần thiết cho tính đúng đắn của nó.
Để làm điều này, ta định nghĩa thời điểm vào $t_{in}[v]$ cho mỗi đỉnh $v \in G$ tương ứng với 'mốc thời gian' mà DFS được gọi trên $v$.
Theo định nghĩa, gốc là đỉnh đầu tiên của một SCC được DFS thăm, nên nó sẽ có giá trị $t_{in}$ nhỏ nhất trong SCC của nó.

Gọi $v$ là một đỉnh và hãy xét cây con của nó.
Tại thời điểm ta kết thúc duyệt danh sách kề của nó, bất kỳ đỉnh nào đã được một DFS ngoài cây con thăm sẽ có giá trị $t_{in}$ nhỏ hơn, vì DFS được gọi trên chúng trước khi nó bắt đầu trên $v$.

Khi xét quá trình nhận diện, giá trị $t_{in}$ của tất cả các đỉnh chưa được nhận diện ngoài cây con của $v$ đều nhỏ hơn $t_{in}[v]$.
Bây giờ ta có thể thấy cách dùng $t_{in}$ để xác định các gốc.
Ta xét giá trị nhỏ nhất của $t_{in}$ trong các đỉnh chưa được nhận diện mà ta có thể với tới và ta truyền thông tin này lên các tổ tiên qua các cạnh cây.
Ta sẽ gọi giá trị được truyền này là $t_{low}$.

Chính xác hơn, ta định nghĩa $t_{low}[v]$ là giá trị thấp nhất của $t_{in}$ mà một đỉnh trong cây con của $v$ có thể với tới qua một cạnh trực tiếp.
Do đó ta có thể phát hiện một đỉnh $v$ có phải là gốc hay không bằng cách kiểm tra $t_{low}[v] < t_{in}[v]$.

Cuối cùng, để nhận diện các đỉnh, có nhiều cách để làm, chẳng hạn một thuật toán duyệt đồ thị khác, nhưng cũng có thể dùng một cấu trúc dữ liệu đơn giản để theo dõi các đỉnh chưa được nhận diện.
Để xác định cấu trúc dữ liệu từ nguyên lý đầu tiên, hãy đi qua các phương thức mà nó phải cài đặt, chỉ có hai:

- Khi ta lần đầu thăm một đỉnh, ta chỉ cần chèn nó vào cấu trúc dữ liệu, vì đỉnh này chưa được nhận diện.

- Khi ta tìm thấy một gốc, ta phải tìm tất cả các đỉnh chưa được nhận diện còn lại trong cây con của nó và xóa chúng khỏi cấu trúc dữ liệu.

Ta có thể tìm một cách khác để mô tả phép toán xóa bằng cách nhận ra rằng ngay sau khi duyệt danh sách kề của một đỉnh $v$, tất cả các đỉnh được đặt vào cấu trúc dữ liệu sau $v$ đều thuộc cây con của nó.
Nếu $v$ là gốc, tất cả các đỉnh còn lại được chèn sau $v$ phải được xóa.
Vậy phép toán xóa có thể được mô tả lại như sau:

- Khi ta tìm thấy một gốc, ta phải tìm và xóa tất cả các đỉnh còn lại được chèn sau nó.

Bây giờ ta có thể thấy điều này có thể được cài đặt bằng một ngăn xếp:

- Khi ta lần đầu thăm một đỉnh, ta đẩy nó lên ngăn xếp.

- Khi ta tìm thấy một gốc, ta lấy ra tất cả các phần tử cho đến khi lấy ra chính gốc.

Điều này cuối cùng cho phép ta cài đặt thuật toán.

Độ phức tạp thời gian của chuỗi các lần gọi DFS là $O(n + m)$.
Xét ngăn xếp, độ phức tạp của nó được khấu hao thành $O(n)$ vì mỗi nút chỉ được đẩy và lấy ra một lần.
Tổng độ phức tạp thời gian do đó là $O(n + m)$.

Như một nhận xét bổ sung, các gốc được tìm thấy theo thứ tự topo đảo ngược.
Trong thuật toán, đỉnh là gốc nếu không có cạnh nào đến các đỉnh chưa được nhận diện ngoài cây con của nó, nghĩa là tất cả các thành phần khác với tới được đều hoặc nằm trong cây con của nó (và do đó các gốc của chúng đã được tìm thấy) hoặc chúng kết nối đến các đỉnh đã được nhận diện ngoài cây con (mà gốc của chúng cũng đã được tìm thấy).
Vậy tất cả các thành phần với tới được đều đã được tìm thấy, nghĩa là chúng được giới thiệu theo một thứ tự topo đảo ngược hợp lệ của đồ thị ngưng tụ.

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

Ta có một [lời nộp được chấp nhận](https://judge.yosupo.jp/submission/334251) với mã này trên Library Checker.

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

Một cách khác, ta có thể làm:

```c++
for (auto u : adj[v]) {
  if (t_in[u] == -1) // vertex is not visited
    dfs(u, adj);
  if (roots[u] == -1) // vertex has not been claimed
    t_low[v] = min(t_low[v], t_low[u]);
}
```

$t_{low}$ được dùng để truyền thông tin đến gốc, và khi ta thực hiện `t_low[v] = min(t_low[v], t_in[u])`, ta biết rằng $u$ và $v$ thuộc cùng một SCC.
Nếu $t_{low}[u]$ được truyền cho đến gốc của $u$, nó cũng có thể được truyền qua $v$ vì gốc là giống nhau.
Vì $t_{low}[u] \leq t_{in}[u]$, điều này không gây ra xung đột nào, mà chỉ cải thiện giới hạn trên gốc của $v$.

## Xây dựng đồ thị ngưng tụ { #building-the-condensation-graph }

Khi xây dựng danh sách kề của đồ thị ngưng tụ, ta chọn *gốc* của mỗi thành phần làm đỉnh đầu tiên trong danh sách các đỉnh của nó (đây là một lựa chọn tùy ý). Đỉnh gốc này đại diện cho toàn bộ SCC của nó. Với mỗi đỉnh `v`, giá trị `roots[v]` chỉ đỉnh gốc của SCC mà `v` thuộc về.

Đồ thị ngưng tụ của ta bây giờ được cho bởi các đỉnh `components` (một thành phần liên thông mạnh tương ứng với một đỉnh trong đồ thị ngưng tụ), và danh sách kề được cho bởi `adj_cond`, chỉ dùng các đỉnh gốc của các thành phần liên thông mạnh. Lưu ý rằng ta sinh một cạnh từ $C$ đến $C'$ trong $G^\text{SCC}$ cho mỗi cạnh từ một $a\in C$ nào đó đến một $b\in C'$ nào đó trong $G$ (nếu $C\neq C'$). Điều này kéo theo trong cài đặt của ta, ta có thể có nhiều cạnh giữa hai thành phần trong đồ thị ngưng tụ.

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
