---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/strong-orientation.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Định hướng mạnh

Một **định hướng mạnh** của một đồ thị vô hướng là phép gán hướng cho mỗi cạnh sao cho nó trở thành một [đồ thị liên thông mạnh](strongly-connected-components.md).
Tức là, sau khi *định hướng* ta phải có thể đi từ bất kỳ đỉnh nào đến bất kỳ đỉnh nào bằng cách đi theo các cạnh có hướng.

## Lời giải

Tất nhiên, điều này không thể thực hiện được với *mọi* đồ thị.
Hãy xét một [cầu](bridge-searching.md) trong đồ thị.
Ta phải gán hướng cho nó và khi làm vậy, ta khiến cây cầu này chỉ “đi qua được” theo một chiều. Nghĩa là ta không thể đi từ một đầu của cầu đến đầu kia, nên không thể làm đồ thị liên thông mạnh.

Bây giờ hãy xét một [DFS](depth-first-search.md) trên một đồ thị liên thông không có cầu.
Rõ ràng, ta sẽ thăm mỗi đỉnh.
Và vì không có cầu, ta có thể xóa bất kỳ cạnh cây DFS nào mà vẫn có thể đi
từ phía dưới cạnh lên phía trên cạnh bằng một đường đi chứa ít nhất một cạnh quay ngược.
Từ đây suy ra rằng từ bất kỳ đỉnh nào ta có thể đi đến gốc của cây DFS.
Ngoài ra, từ gốc của cây DFS ta có thể thăm bất kỳ đỉnh nào ta chọn.
Ta đã tìm được một định hướng mạnh!

Nói cách khác, để định hướng mạnh một đồ thị liên thông không có cầu,
chạy DFS trên nó và để các cạnh cây DFS hướng ra xa khỏi gốc DFS,
còn tất cả các cạnh khác hướng từ con cháu đến tổ tiên trong cây DFS.

Kết quả rằng các đồ thị liên thông không có cầu chính xác là các đồ thị có định hướng mạnh được gọi là **định lý Robbins**.

## Mở rộng bài toán

Hãy xét bài toán tìm một phép định hướng đồ thị sao cho số lượng SCC là tối thiểu.

Tất nhiên, mỗi thành phần đồ thị có thể được xét riêng.
Bây giờ, vì chỉ các đồ thị không có cầu mới định hướng mạnh được, hãy tạm thời xóa tất cả các cầu.
Ta thu được một số lượng thành phần không có cầu
(đúng bằng *số thành phần ban đầu* + *số cầu ban đầu*)
và ta biết rằng ta có thể định hướng mạnh từng thành phần trong số đó.

Ta chỉ được phép định hướng các cạnh, không được xóa chúng, nhưng hóa ra ta có thể định hướng các cầu một cách tùy ý.
Tất nhiên, cách dễ nhất để định hướng chúng là chạy thuật toán mô tả ở trên không thay đổi trên mỗi thành phần liên thông gốc.

### Cài đặt

Ở đây, đầu vào là *n* — số đỉnh, *m* — số cạnh, sau đó là *m* dòng mô tả các cạnh.

Đầu ra là số SCC tối thiểu ở dòng đầu tiên và ở dòng thứ hai
là một chuỗi *m* ký tự,
hoặc `>` — cho ta biết cạnh tương ứng từ đầu vào
được định hướng từ đỉnh trái sang đỉnh phải (như trong đầu vào),
hoặc `<` — ngược lại.

Đây là thuật toán tìm cầu được sửa đổi để cũng định hướng các cạnh,
bạn cũng có thể định hướng các cạnh như bước đầu tiên và đếm các SCC trên đồ thị đã định hướng như bước thứ hai.

```cpp
vector<vector<pair<int, int>>> adj; // adjacency list - vertex and edge pairs
vector<pair<int, int>> edges;

vector<int> tin, low;
int bridge_cnt;
string orient;
vector<bool> edge_used;
void find_bridges(int v) {
	static int time = 0;
	low[v] = tin[v] = time++;
	for (auto p : adj[v]) {
		if (edge_used[p.second]) continue;
		edge_used[p.second] = true;
		orient[p.second] = v == edges[p.second].first ? '>' : '<';
		int nv = p.first;
		if (tin[nv] == -1) { // if nv is not visited yet
			find_bridges(nv);
			low[v] = min(low[v], low[nv]);
			if (low[nv] > tin[v]) {
				// a bridge between v and nv
				bridge_cnt++;
			}
		} else {
			low[v] = min(low[v], tin[nv]);
		}
	}
}

int main() {
	int n, m;
	scanf("%d %d", &n, &m);
	adj.resize(n);
	tin.resize(n, -1);
	low.resize(n, -1);
	orient.resize(m);
	edges.resize(m);
	edge_used.resize(m);
	for (int i = 0; i < m; i++) {
		int a, b;
		scanf("%d %d", &a, &b);
		a--; b--;
		adj[a].push_back({b, i});
		adj[b].push_back({a, i});
		edges[i] = {a, b};
	}
	int comp_cnt = 0;
	for (int v = 0; v < n; v++) {
		if (tin[v] == -1) {
			comp_cnt++;
			find_bridges(v);
		}
	}
	printf("%d\n%s\n", comp_cnt + bridge_cnt, orient.c_str());
}
```

## Bài tập

* [26th Polish OI - Osiedla](https://szkopul.edu.pl/problemset/problem/nldsb4EW1YuZykBlf4lcZL1Y/site/)
