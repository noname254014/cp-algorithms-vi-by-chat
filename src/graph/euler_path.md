---
title: Tìm đường đi Euler trong $O(M)$
tags:
  - Translated
e_maxx_link: euler_path
---
# Tìm đường đi Euler trong $O(M)$ { #finding-the-eulerian-path-in-om }

Đường đi Euler là một đường đi trong đồ thị đi qua tất cả các cạnh của nó đúng một lần.
Chu trình Euler là một đường đi Euler là một chu trình.

Bài toán là tìm đường đi Euler trong một **multigraph vô hướng có khuyên** (loops).

## Thuật toán { #algorithm }

Trước tiên ta có thể kiểm tra xem có đường đi Euler hay không.
Ta có thể dùng định lý sau. Một chu trình Euler tồn tại nếu và chỉ nếu bậc của tất cả các đỉnh đều chẵn.
Và một đường đi Euler tồn tại nếu và chỉ nếu số đỉnh có bậc lẻ là hai (hoặc bằng không, trong trường hợp tồn tại chu trình Euler).
Ngoài ra, tất nhiên, đồ thị phải đủ liên thông (tức là, nếu ta xóa tất cả các đỉnh cô lập khỏi nó, ta phải thu được một đồ thị liên thông).

Để tìm đường đi Euler / chu trình Euler, ta có thể dùng chiến lược sau:
Ta tìm tất cả các chu trình đơn và kết hợp chúng thành một — đây sẽ là chu trình Euler.
Nếu đồ thị là loại mà đường đi Euler không phải là chu trình, thì thêm cạnh còn thiếu, tìm chu trình Euler, rồi xóa cạnh thừa.

Việc tìm tất cả các chu trình và kết hợp chúng có thể được thực hiện bằng một thủ tục đệ quy đơn giản:

```nohighlight
procedure FindEulerPath(V)
  1. iterate through all the edges outgoing from vertex V;
       remove this edge from the graph,
       and call FindEulerPath from the second end of this edge;
  2. add vertex V to the answer.
```

Độ phức tạp của thuật toán này hiển nhiên là tuyến tính theo số cạnh.

Nhưng ta có thể viết cùng thuật toán đó ở dạng không đệ quy:

```nohighlight
stack St;
put start vertex in St;
until St is empty
  let V be the value at the top of St;
  if degree(V) = 0, then
    add V to the answer;
    remove V from the top of St;
  otherwise
    find any edge coming out of V;
    remove it from the graph;
    put the second end of this edge in St;
```

Dễ dàng kiểm tra sự tương đương của hai dạng thuật toán này. Tuy nhiên, dạng thứ hai hiển nhiên nhanh hơn, và mã sẽ hiệu quả hơn nhiều.

## Bài toán Domino { #the-domino-problem }

Ở đây ta đưa ra một bài toán chu trình Euler kinh điển — bài toán Domino.

Có $N$ quân domino, như đã biết, ở cả hai đầu quân domino có ghi một số (thường từ 1 đến 6, nhưng trong trường hợp của ta điều đó không quan trọng). Ta muốn xếp tất cả các quân domino thành một hàng sao cho các số trên bất kỳ hai quân domino kề nhau, ghi trên cạnh chung của chúng, trùng nhau. Các quân domino được phép lật.

Phát biểu lại bài toán. Gọi các số ghi trên mặt dưới là các đỉnh của đồ thị, và các quân domino là các cạnh của đồ thị này (mỗi domino với các số $(a,b)$ là các cạnh $(a,b)$ và $(b,a)$). Khi đó bài toán của ta được quy về bài toán tìm đường đi Euler trong đồ thị này.

## Cài đặt { #implementation }

Chương trình dưới đây tìm kiếm và xuất ra một chu trình hoặc đường đi Euler trong một đồ thị, hoặc xuất $-1$ nếu nó không tồn tại.

Trước tiên, chương trình kiểm tra bậc của các đỉnh: nếu không có đỉnh nào có bậc lẻ, thì đồ thị có chu trình Euler, nếu có $2$ đỉnh có bậc lẻ, thì trong đồ thị chỉ có đường đi Euler (nhưng không có chu trình Euler), nếu có nhiều hơn $2$ đỉnh như vậy, thì trong đồ thị không có chu trình Euler hay đường đi Euler.
Để tìm đường đi Euler (không phải chu trình), hãy làm như sau: nếu $V1$ và $V2$ là hai đỉnh có bậc lẻ, thì chỉ cần thêm một cạnh $(V1, V2)$, trong đồ thị thu được ta tìm chu trình Euler (nó hiển nhiên sẽ tồn tại), rồi xóa cạnh "giả" $(V1, V2)$ khỏi đáp án.
Ta sẽ tìm chu trình Euler chính xác như mô tả ở trên (dạng không đệ quy), và đồng thời ở cuối thuật toán này ta sẽ kiểm tra xem đồ thị có liên thông hay không (nếu đồ thị không liên thông, thì ở cuối thuật toán sẽ còn một số cạnh trong đồ thị, và trong trường hợp này ta cần in $-1$).
Cuối cùng, chương trình tính đến việc có thể có các đỉnh cô lập trong đồ thị.

Lưu ý rằng ta dùng một ma trận kề trong bài toán này.
Đồng thời cài đặt này xử lý việc tìm cạnh tiếp theo bằng duyệt vét, đòi hỏi lặp qua toàn bộ hàng trong ma trận lặp đi lặp lại.
Cách tốt hơn sẽ là lưu đồ thị dưới dạng danh sách kề, và xóa các cạnh trong $O(1)$ đồng thời đánh dấu các cạnh ngược trong một danh sách riêng.
Theo cách này ta có thể đạt được một thuật toán $O(M)$.

```cpp
int main() {
    int n;
    cin >> n;
    vector<vector<int>> g(n, vector<int>(n));
    // reading the graph in the adjacency matrix

    vector<int> deg(n);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j)
            deg[i] += g[i][j];
    }

    int first = 0;
    while (first < n && !deg[first])
        ++first;
    if (first == n) {
        cout << -1;
        return 0;
    }

    int v1 = -1, v2 = -1;
    bool bad = false;
    for (int i = 0; i < n; ++i) {
        if (deg[i] & 1) {
            if (v1 == -1)
                v1 = i;
            else if (v2 == -1)
                v2 = i;
            else
                bad = true;
        }
    }

    if (v1 != -1)
        ++g[v1][v2], ++g[v2][v1];

    stack<int> st;
    st.push(first);
    vector<int> res;
    while (!st.empty()) {
        int v = st.top();
        int i;
        for (i = 0; i < n; ++i)
            if (g[v][i])
                break;
        if (i == n) {
            res.push_back(v);
            st.pop();
        } else {
            --g[v][i];
            --g[i][v];
            st.push(i);
        }
    }

    if (v1 != -1) {
        for (size_t i = 0; i + 1 < res.size(); ++i) {
            if ((res[i] == v1 && res[i + 1] == v2) ||
                (res[i] == v2 && res[i + 1] == v1)) {
                vector<int> res2;
                for (size_t j = i + 1; j < res.size(); ++j)
                    res2.push_back(res[j]);
                for (size_t j = 1; j <= i; ++j)
                    res2.push_back(res[j]);
                res = res2;
                break;
            }
        }
    }

    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            if (g[i][j])
                bad = true;
        }
    }

    if (bad) {
        cout << -1;
    } else {
        for (int x : res)
            cout << x << " ";
    }
}
```
### Bài tập: { #practice-problems }

- [CSES : Mail Delivery](https://cses.fi/problemset/task/1691)
- [CSES : Teleporters Path](https://cses.fi/problemset/task/1693)
- [Codeforces - Melody](https://codeforces.com/contest/2110/problem/E)
- [Codeforces - Tanya and Password](https://codeforces.com/contest/508/problem/D)
