---
tags:
  - Translated
e_maxx_link: games_on_graphs
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/game_theory/games_on_graphs.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Trò chơi trên đồ thị tùy ý

Cho một trò chơi được chơi bởi hai người chơi trên một đồ thị tùy ý $G$.
Tức là, trạng thái hiện tại của trò chơi là một đỉnh nào đó.
Các người chơi thực hiện nước đi luân phiên, và đi từ đỉnh hiện tại đến một đỉnh kề bằng cách dùng một cạnh nối.
Tùy thuộc vào trò chơi, người không thể đi sẽ hoặc thua hoặc thắng trò chơi.

Ta xét trường hợp tổng quát nhất, trường hợp đồ thị có hướng tùy ý với các chu trình.
Nhiệm vụ của chúng ta là xác định, cho một trạng thái ban đầu cho trước, ai sẽ thắng trò chơi nếu cả hai người chơi chơi với chiến lược tối ưu hoặc xác định rằng kết quả của trò chơi sẽ là hòa.

Ta sẽ giải bài toán này rất hiệu quả.
Ta sẽ tìm lời giải cho tất cả các đỉnh bắt đầu có thể của đồ thị trong thời gian tuyến tính theo số cạnh: $O(m)$.

## Mô tả thuật toán

Ta sẽ gọi một đỉnh là đỉnh thắng, nếu người chơi bắt đầu ở trạng thái này sẽ thắng trò chơi, nếu họ chơi tối ưu (bất kể đối thủ đi những nước nào).
Tương tự, ta sẽ gọi một đỉnh là đỉnh thua, nếu người chơi bắt đầu ở đỉnh này sẽ thua trò chơi, nếu đối thủ chơi tối ưu.

Với một số đỉnh của đồ thị, ta đã biết trước rằng chúng là đỉnh thắng hay thua: cụ thể là tất cả các đỉnh không có cạnh đi ra.

Ngoài ra ta có các **quy tắc** sau:

- nếu một đỉnh có một cạnh đi ra dẫn đến một đỉnh thua, thì chính đỉnh đó là đỉnh thắng.
- nếu tất cả các cạnh đi ra của một đỉnh nào đó dẫn đến các đỉnh thắng, thì chính đỉnh đó là đỉnh thua.
- nếu ở một điểm nào đó vẫn còn các đỉnh chưa xác định, và không đỉnh nào phù hợp với quy tắc thứ nhất hoặc thứ hai, thì mỗi đỉnh trong số này, khi được dùng làm đỉnh bắt đầu, sẽ dẫn đến hòa nếu cả hai người chơi chơi tối ưu.

Vậy, ta có thể định nghĩa ngay một thuật toán chạy trong thời gian $O(n m)$.
Ta đi qua tất cả các đỉnh và cố áp dụng quy tắc thứ nhất hoặc thứ hai, rồi lặp lại.

Tuy nhiên, ta có thể tăng tốc thủ tục này, và đưa độ phức tạp xuống $O(m)$.

Ta sẽ đi qua tất cả các đỉnh, mà ban đầu ta biết chúng là trạng thái thắng hay thua.
Với mỗi đỉnh trong số đó, ta bắt đầu một [tìm kiếm theo chiều sâu](../graph/depth-first-search.md).
DFS này sẽ quay ngược qua các cạnh đảo ngược.
Trước hết, nó sẽ không vào các đỉnh đã được định nghĩa là đỉnh thắng hay thua.
Và hơn nữa, nếu phép tìm kiếm đi từ một đỉnh thua đến một đỉnh chưa xác định, thì ta đánh dấu đỉnh này là đỉnh thắng, và tiếp tục DFS dùng đỉnh mới này.
Nếu ta đi từ một đỉnh thắng đến một đỉnh chưa xác định, thì ta phải kiểm tra xem tất cả các cạnh từ đỉnh này có dẫn đến các đỉnh thắng không.
Ta có thể thực hiện phép kiểm tra này trong $O(1)$ bằng cách lưu số cạnh dẫn đến đỉnh thắng cho mỗi đỉnh.
Vậy nếu ta đi từ một đỉnh thắng đến một đỉnh chưa xác định, thì ta tăng bộ đếm, và kiểm tra xem số này có bằng số cạnh đi ra không.
Nếu đúng như vậy, ta có thể đánh dấu đỉnh này là đỉnh thua, và tiếp tục DFS từ đỉnh này.
Nếu không, ta chưa biết, đỉnh này là đỉnh thắng hay thua, và do đó không có ý nghĩa khi tiếp tục DFS dùng nó.

Tổng cộng ta thăm mỗi đỉnh thắng và mỗi đỉnh thua đúng một lần (các đỉnh chưa xác định không được thăm), và ta đi qua mỗi cạnh tối đa một lần.
Do đó độ phức tạp là $O(m)$.

## Cài đặt

Dưới đây là cài đặt của một DFS như vậy.
Ta giả sử biến `adj_rev` lưu danh sách kề của đồ thị ở dạng **đảo ngược**, tức là thay vì lưu cạnh $(i, j)$ của đồ thị, ta lưu $(j, i)$.
Ngoài ra với mỗi đỉnh ta giả sử bậc đi ra đã được tính.

```cpp 
vector<vector<int>> adj_rev;

vector<bool> winning;
vector<bool> losing;
vector<bool> visited;
vector<int> degree;

void dfs(int v) {
    visited[v] = true;
    for (int u : adj_rev[v]) {
        if (!visited[u]) {
            if (losing[v])
                winning[u] = true;
            else if (--degree[u] == 0)
                losing[u] = true;
            else
                continue;
            dfs(u);
        }
    }
}
```

## Ví dụ: “Cảnh sát và trộm”

Đây là một ví dụ cụ thể của trò chơi như vậy.

Có một bàn cờ $m \times n$. Một số ô không thể đi vào.
Tọa độ ban đầu của cảnh sát và của kẻ trộm được biết.
Một trong các ô là lối thoát.
Nếu cảnh sát và kẻ trộm ở cùng một ô tại bất kỳ thời điểm nào, cảnh sát thắng.
Nếu kẻ trộm ở ô lối thoát (mà cảnh sát không cũng ở ô đó), thì kẻ trộm thắng.
Cảnh sát có thể đi theo cả 8 hướng, kẻ trộm chỉ theo 4 hướng (dọc theo trục tọa độ).
Cả cảnh sát và kẻ trộm sẽ luân phiên đi.
Tuy nhiên họ cũng có thể bỏ qua một lượt nếu họ muốn.
Nước đi đầu tiên do cảnh sát thực hiện.

Bây giờ ta sẽ **xây dựng đồ thị**.
Cho việc này ta phải hình thức hóa các quy tắc của trò chơi.
Trạng thái hiện tại của trò chơi được xác định bởi tọa độ của cảnh sát $P$, tọa độ của kẻ trộm $T$, và cũng bởi đến lượt ai, gọi biến này là $P_{\text{turn}}$ (đúng khi đến lượt cảnh sát).
Vậy một đỉnh của đồ thị được xác định bởi bộ ba $(P, T, P_{\text{turn}})$
Đồ thị sau đó có thể dễ dàng được xây dựng, chỉ bằng cách đi theo các quy tắc của trò chơi.

Tiếp theo ta cần xác định đỉnh nào là thắng và đỉnh nào là thua ban đầu.
Có một **điểm tinh tế** ở đây.
Các đỉnh thắng / thua phụ thuộc, ngoài tọa độ, còn vào $P_{\text{turn}}$ - đến lượt ai.
Nếu đến lượt cảnh sát, thì đỉnh là đỉnh thắng, nếu tọa độ của cảnh sát và kẻ trộm trùng nhau, và đỉnh là đỉnh thua nếu nó không phải đỉnh thắng và kẻ trộm ở đỉnh lối thoát.
Nếu đến lượt kẻ trộm, thì một đỉnh là đỉnh thua, nếu tọa độ của hai người chơi trùng nhau, và nó là đỉnh thắng nếu nó không phải đỉnh thua, và kẻ trộm ở đỉnh lối thoát.

Điểm duy nhất trước khi cài đặt là bạn cần quyết định xem bạn muốn xây đồ thị **một cách tường minh** hay chỉ xây nó **ngay khi cần**.
Một mặt, xây đồ thị một cách tường minh sẽ dễ hơn nhiều và có ít khả năng mắc lỗi hơn.
Mặt khác, nó sẽ tăng lượng mã và thời gian chạy sẽ chậm hơn so với việc bạn xây đồ thị ngay khi cần.

Cài đặt sau sẽ xây dựng đồ thị một cách tường minh:

```cpp
struct State {
    int P, T;
    bool Pstep;
};

vector<State> adj_rev[100][100][2]; // [P][T][Pstep]
bool winning[100][100][2];
bool losing[100][100][2];
bool visited[100][100][2];
int degree[100][100][2];

void dfs(State v) {
    visited[v.P][v.T][v.Pstep] = true;
    for (State u : adj_rev[v.P][v.T][v.Pstep]) {
        if (!visited[u.P][u.T][u.Pstep]) {
            if (losing[v.P][v.T][v.Pstep])
                winning[u.P][u.T][u.Pstep] = true;
            else if (--degree[u.P][u.T][u.Pstep] == 0)
                losing[u.P][u.T][u.Pstep] = true;
            else
                continue;
            dfs(u);
        }
    }
}

int main() {
    int n, m;
    cin >> n >> m;
    vector<string> a(n);
    for (int i = 0; i < n; i++)
        cin >> a[i];

    for (int P = 0; P < n*m; P++) {
        for (int T = 0; T < n*m; T++) {
            for (int Pstep = 0; Pstep <= 1; Pstep++) {
                int Px = P/m, Py = P%m, Tx = T/m, Ty = T%m;
                if (a[Px][Py]=='*' || a[Tx][Ty]=='*')
                    continue;
                
                bool& win = winning[P][T][Pstep];
                bool& lose = losing[P][T][Pstep];
                if (Pstep) {
                    win = Px==Tx && Py==Ty;
                    lose = !win && a[Tx][Ty] == 'E';
                } else {
                    lose = Px==Tx && Py==Ty;
                    win = !lose && a[Tx][Ty] == 'E';
                }
                if (win || lose)
                    continue;

                State st = {P,T,!Pstep};
                adj_rev[P][T][Pstep].push_back(st);
                st.Pstep = Pstep;
                degree[P][T][Pstep]++;
                
                const int dx[] = {-1, 0, 1, 0, -1, -1, 1, 1};
                const int dy[] = {0, 1, 0, -1, -1, 1, -1, 1};
                for (int d = 0; d < (Pstep ? 8 : 4); d++) {
                    int PPx = Px, PPy = Py, TTx = Tx, TTy = Ty;
                    if (Pstep) {
                        PPx += dx[d];
                        PPy += dy[d];
                    } else {
                        TTx += dx[d];
                        TTy += dy[d];
                    }

                    if (PPx >= 0 && PPx < n && PPy >= 0 && PPy < m && a[PPx][PPy] != '*' &&
                        TTx >= 0 && TTx < n && TTy >= 0 && TTy < m && a[TTx][TTy] != '*')
                    {
                        adj_rev[PPx*m+PPy][TTx*m+TTy][!Pstep].push_back(st);
                        ++degree[P][T][Pstep];
                    }
                }
            }
        }
    }

    for (int P = 0; P < n*m; P++) {
        for (int T = 0; T < n*m; T++) {
            for (int Pstep = 0; Pstep <= 1; Pstep++) {
                if ((winning[P][T][Pstep] || losing[P][T][Pstep]) && !visited[P][T][Pstep])
                    dfs({P, T, (bool)Pstep});
            }
        }
    }

    int P_st, T_st;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (a[i][j] == 'P')
                P_st = i*m+j;
            else if (a[i][j] == 'T')
                T_st = i*m+j;
        }
    }

    if (winning[P_st][T_st][true]) {
        cout << "Police catches the thief"  << endl;
    } else if (losing[P_st][T_st][true]) {
        cout << "The thief escapes" << endl;
    } else {
        cout << "Draw" << endl;
    }
}
```
