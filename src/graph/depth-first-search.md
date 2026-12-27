---
tags:
  - Translated
e_maxx_link: dfs
---

# Tìm kiếm theo chiều sâu (Depth First Search) { #depth-first-search }

Tìm kiếm theo chiều sâu (DFS) là một trong những thuật toán đồ thị cơ bản nhất.

DFS tìm đường đi có thứ tự từ điển đầu tiên trong đồ thị từ một đỉnh nguồn $u$ đến mỗi đỉnh.
DFS cũng sẽ tìm các đường đi ngắn nhất trong một cây (vì ở đó chỉ tồn tại một đường đi đơn), nhưng trong các đồ thị tổng quát thì không phải vậy.

Thuật toán chạy trong thời gian $O(m + n)$ trong đó $n$ là số đỉnh và $m$ là số cạnh.

## Mô tả thuật toán { #description-of-the-algorithm }

Ý tưởng đằng sau DFS là đi sâu nhất có thể vào đồ thị, và quay ngược khi bạn ở một đỉnh không còn đỉnh kề chưa được thăm nào.

Mô tả / cài đặt thuật toán theo cách đệ quy rất dễ dàng:
Ta bắt đầu tìm kiếm tại một đỉnh.
Sau khi thăm một đỉnh, ta tiếp tục thực hiện DFS cho mỗi đỉnh kề mà ta chưa thăm trước đó.
Bằng cách này ta thăm tất cả các đỉnh có thể đạt được từ đỉnh bắt đầu.

Để biết thêm chi tiết, xem phần cài đặt.

## Các ứng dụng của Tìm kiếm theo chiều sâu { #applications-of-depth-first-search }

  * Tìm một đường đi bất kỳ trong đồ thị từ đỉnh nguồn $u$ đến tất cả các đỉnh.

  * Tìm đường đi có thứ tự từ điển đầu tiên trong đồ thị từ đỉnh nguồn $u$ đến tất cả các đỉnh.

  * Kiểm tra xem một đỉnh trong cây có phải là tổ tiên của một đỉnh khác không:

    Ở đầu và cuối mỗi lời gọi tìm kiếm, ta lưu lại “thời điểm” vào và ra của mỗi đỉnh.
    Bây giờ bạn có thể tìm đáp án cho bất kỳ cặp đỉnh nào $(i, j)$ trong $O(1)$:
    đỉnh $i$ là tổ tiên của đỉnh $j$ nếu và chỉ nếu $\text{entry}[i] < \text{entry}[j]$ và $\text{exit}[i] > \text{exit}[j]$.

  * Tìm tổ tiên chung gần nhất (LCA) của hai đỉnh.

  * Sắp xếp tô pô:

    Chạy một chuỗi tìm kiếm theo chiều sâu sao cho thăm mỗi đỉnh đúng một lần trong thời gian $O(n + m)$.
    Thứ tự tô pô mong muốn sẽ là các đỉnh được sắp xếp theo thứ tự giảm dần của thời điểm thoát.

  * Kiểm tra xem một đồ thị cho trước có phải là đồ thị không chu trình hay không, và tìm các chu trình trong đồ thị. (Như nêu ở phần dưới, bằng cách đếm các cạnh ngược trong mỗi thành phần liên thông).

  * Tìm các thành phần liên thông mạnh trong một đồ thị có hướng:

    Trước tiên thực hiện sắp xếp tô pô của đồ thị.
    Sau đó chuyển vị đồ thị và chạy một chuỗi tìm kiếm theo chiều sâu khác theo thứ tự được định nghĩa bởi sắp xếp tô pô. Với mỗi lời gọi DFS, thành phần được tạo ra bởi nó là một thành phần liên thông mạnh.

  * Tìm các cầu (bridge) trong một đồ thị vô hướng:

    Trước tiên chuyển đồ thị cho trước thành đồ thị có hướng bằng cách chạy một chuỗi tìm kiếm theo chiều sâu và định hướng mỗi cạnh khi ta đi qua nó, theo hướng ta đi. Thứ hai, tìm các thành phần liên thông mạnh trong đồ thị có hướng này. Các cầu là các cạnh có hai đầu mút thuộc các thành phần liên thông mạnh khác nhau.

## Phân loại các cạnh của đồ thị { #classification-of-edges-of-a-graph }

Ta có thể phân loại các cạnh của đồ thị, $G$, bằng cách dùng thời điểm vào và ra của hai đầu mút $u$ và $v$ của mỗi cạnh $(u,v)$.
Các phân loại này thường được dùng cho các bài toán như [tìm cầu](bridge-searching.md) và [tìm đỉnh khớp](cutpoints.md).

Ta thực hiện một DFS và phân loại các cạnh gặp được bằng các quy tắc sau:

Nếu $v$ chưa được thăm:

* Cạnh cây — Nếu $v$ được thăm sau $u$, thì cạnh $(u,v)$ được gọi là cạnh cây. Nói cách khác, nếu $v$ được thăm lần đầu và $u$ đang được thăm, thì $(u,v)$ được gọi là cạnh cây.
Các cạnh này tạo thành cây DFS và vì vậy có tên là cạnh cây.

Nếu $v$ được thăm trước $u$:

* Cạnh ngược (back edges) — Nếu $v$ là tổ tiên của $u$, thì cạnh $(u,v)$ là cạnh ngược. $v$ là tổ tiên chính xác khi ta đã vào $v$ nhưng chưa thoát khỏi nó. Các cạnh ngược hoàn thành một chu trình vì có một đường đi từ tổ tiên $v$ đến hậu duệ $u$ (trong đệ quy DFS) và một cạnh từ hậu duệ $u$ đến tổ tiên $v$ (cạnh ngược), do đó một chu trình được tạo thành. Các chu trình có thể được phát hiện bằng các cạnh ngược.

* Cạnh xuôi (forward edges) — Nếu $v$ là hậu duệ của $u$, thì cạnh $(u, v)$ là cạnh xuôi. Nói cách khác, nếu ta đã thăm và thoát khỏi $v$ và $\text{entry}[u] < \text{entry}[v]$ thì cạnh $(u,v)$ tạo thành một cạnh xuôi.
* Cạnh chéo (cross edges): nếu $v$ không phải tổ tiên hay hậu duệ của $u$, thì cạnh $(u, v)$ là cạnh chéo. Nói cách khác, nếu ta đã thăm và thoát khỏi $v$ và $\text{entry}[u] > \text{entry}[v]$ thì $(u,v)$ là một cạnh chéo.

**Định lý**. Cho $G$ là một đồ thị vô hướng. Khi đó, thực hiện một DFS trên $G$ sẽ phân loại mọi cạnh gặp được là cạnh cây hoặc cạnh ngược, tức là, các cạnh xuôi và chéo chỉ tồn tại trong các đồ thị có hướng.

Giả sử $(u,v)$ là một cạnh tùy ý của $G$ và không mất tính tổng quát, $u$ được thăm trước $v$, tức là, $\text{entry}[u] < \text{entry}[v]$. Vì DFS chỉ xử lý mỗi cạnh một lần, chỉ có hai cách ta có thể xử lý cạnh $(u,v)$ và do đó phân loại nó:

* Lần đầu ta khám phá cạnh $(u,v)$ là theo hướng từ $u$ đến $v$. Vì $\text{entry}[u] < \text{entry}[v]$, tính chất đệ quy của DFS nghĩa là nút $v$ sẽ được khám phá hoàn toàn và do đó thoát ra trước khi ta có thể “quay ngược lên ngăn xếp lời gọi” để thoát nút $u$. Vậy, nút $v$ phải chưa được thăm khi DFS lần đầu khám phá cạnh $(u,v)$ từ $u$ đến $v$, vì nếu không, phép tìm kiếm hẳn đã khám phá $(u,v)$ từ $v$ đến $u$ trước khi thoát nút $v$, vì các nút $u$ và $v$ là láng giềng. Vì vậy, cạnh $(u,v)$ là cạnh cây.

* Lần đầu ta khám phá cạnh $(u,v)$ là theo hướng từ $v$ đến $u$. Vì ta phát hiện nút $u$ trước khi phát hiện nút $v$, và ta chỉ xử lý mỗi cạnh một lần, cách duy nhất ta có thể khám phá cạnh $(u,v)$ theo hướng từ $v$ đến $u$ là nếu có một đường đi khác từ $u$ đến $v$ không đi qua cạnh $(u,v)$, do đó biến $u$ thành tổ tiên của $v$. Cạnh $(u,v)$ do đó hoàn thành một chu trình vì nó đi từ hậu duệ, $v$, đến tổ tiên, $u$, mà ta chưa thoát ra. Vì vậy, cạnh $(u,v)$ là cạnh ngược.

Vì chỉ có hai cách xử lý cạnh $(u,v)$, với hai trường hợp và các phân loại kết quả đã nêu ở trên, việc thực hiện một DFS trên $G$ do đó sẽ phân loại mọi cạnh gặp được là cạnh cây hoặc cạnh ngược, tức là, các cạnh xuôi và chéo chỉ tồn tại trong các đồ thị có hướng. Điều này hoàn tất chứng minh.

## Cài đặt { #implementation }

```cpp
vector<vector<int>> adj; // đồ thị được biểu diễn dưới dạng danh sách kề
int n; // số đỉnh

vector<bool> visited;

void dfs(int v) {
	visited[v] = true;
	for (int u : adj[v]) {
		if (!visited[u])
			dfs(u);
    }
}
```
Đây là cài đặt đơn giản nhất của Tìm kiếm theo chiều sâu.
Như đã mô tả trong phần ứng dụng, có thể hữu ích khi cũng tính thời gian vào và ra cùng màu của đỉnh.
Ta sẽ tô tất cả các đỉnh với màu 0, nếu ta chưa thăm chúng, với màu 1 nếu ta đã thăm chúng, và với màu 2, nếu ta đã thoát khỏi đỉnh đó.

Dưới đây là một cài đặt tổng quát tính thêm các giá trị đó:

```cpp
vector<vector<int>> adj; // đồ thị được biểu diễn dưới dạng danh sách kề
int n; // số đỉnh

vector<int> color;

vector<int> time_in, time_out;
int dfs_timer = 0;

void dfs(int v) {
	time_in[v] = dfs_timer++;
	color[v] = 1;
	for (int u : adj[v])
		if (color[u] == 0)
			dfs(u);
	color[v] = 2;
	time_out[v] = dfs_timer++;
}
```

## Bài tập { #practice-problems }

* [SPOJ: ABCPATH](http://www.spoj.com/problems/ABCPATH/)
* [SPOJ: EAGLE1](http://www.spoj.com/problems/EAGLE1/)
* [Codeforces: Kefa and Park](http://codeforces.com/problemset/problem/580/C)
* [Timus:Werewolf](http://acm.timus.ru/problem.aspx?space=1&num=1242)
* [Timus:Penguin Avia](http://acm.timus.ru/problem.aspx?space=1&num=1709)
* [Timus:Two Teams](http://acm.timus.ru/problem.aspx?space=1&num=1106)
* [SPOJ - Ada and Island](http://www.spoj.com/problems/ADASEA/)
* [UVA 657 - The die is cast](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=598)
* [SPOJ - Sheep](http://www.spoj.com/problems/KOZE/)
* [SPOJ - Path of the Rightenous Man](http://www.spoj.com/problems/RIOI_2_3/)
* [SPOJ - Validate the Maze](http://www.spoj.com/problems/MAKEMAZE/)
* [SPOJ - Ghosts having Fun](http://www.spoj.com/problems/GHOSTS/)
* [Codeforces - Underground Lab](http://codeforces.com/contest/781/problem/C)
* [DevSkill - Maze Tester (archived)](http://web.archive.org/web/20200319103915/https://www.devskill.com/CodingProblems/ViewProblem/3)
* [DevSkill - Tourist (archived)](http://web.archive.org/web/20190426175135/https://devskill.com/CodingProblems/ViewProblem/17)
* [Codeforces - Anton and Tree](http://codeforces.com/contest/734/problem/E)
* [Codeforces - Transformation: From A to B](http://codeforces.com/contest/727/problem/A)
* [Codeforces - One Way Reform](http://codeforces.com/contest/723/problem/E)
* [Codeforces - Centroids](http://codeforces.com/contest/709/problem/E)
* [Codeforces - Generate a String](http://codeforces.com/contest/710/problem/E)
* [Codeforces - Broken Tree](http://codeforces.com/contest/758/problem/E)
* [Codeforces - Dasha and Puzzle](http://codeforces.com/contest/761/problem/E)
* [Codeforces - Making genome In Berland](http://codeforces.com/contest/638/problem/B)
* [Codeforces - Road Improvement](http://codeforces.com/contest/638/problem/C)
* [Codeforces - Garland](http://codeforces.com/contest/767/problem/C)
* [Codeforces - Labeling Cities](http://codeforces.com/contest/794/problem/D)
* [Codeforces - Send the Fool Further!](http://codeforces.com/contest/802/problem/J1)
* [Codeforces - The tag Game](http://codeforces.com/contest/813/problem/C)
* [Codeforces - Leha and Another game about graphs](http://codeforces.com/contest/841/problem/D)
* [Codeforces - Shortest path problem](http://codeforces.com/contest/845/problem/G)
* [Codeforces - Upgrading Tree](http://codeforces.com/contest/844/problem/E)
* [Codeforces - From Y to Y](http://codeforces.com/contest/849/problem/C)
* [Codeforces - Chemistry in Berland](http://codeforces.com/contest/846/problem/E)
* [Codeforces - Wizards Tour](http://codeforces.com/contest/861/problem/F)
* [Codeforces - Ring Road](http://codeforces.com/contest/24/problem/A)
* [Codeforces - Mail Stamps](http://codeforces.com/contest/29/problem/C)
* [Codeforces - Ant on the Tree](http://codeforces.com/contest/29/problem/D)
* [SPOJ - Cactus](http://www.spoj.com/problems/CAC/)
* [SPOJ - Mixing Chemicals](http://www.spoj.com/problems/AMR10J/)
