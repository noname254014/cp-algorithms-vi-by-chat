---
title: Tìm đường Euler trong $O(M)$
tags:
  - Translated
e_maxx_link: euler_path
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/euler_path.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tìm đường Euler trong $O(M)$

Một đường Euler là một đường đi trong đồ thị đi qua tất cả các cạnh của nó đúng một lần.
Một chu trình Euler là một đường Euler là một chu trình.

Bài toán là tìm đường Euler trong một **đa đồ thị vô hướng có vòng lặp**.

## Thuật toán

Trước tiên ta có thể kiểm tra xem có đường Euler không.
Ta có thể dùng định lý sau. Một chu trình Euler tồn tại nếu và chỉ nếu bậc của tất cả các đỉnh là chẵn.
Và một đường Euler tồn tại nếu và chỉ nếu số đỉnh có bậc lẻ là hai (hoặc không, trong trường hợp tồn tại chu trình Euler).
Ngoài ra, tất nhiên, đồ thị phải đủ liên thông (tức là, nếu bạn xóa tất cả các đỉnh cô lập khỏi nó, bạn sẽ thu được một đồ thị liên thông).

Để tìm đường Euler / chu trình Euler, ta có thể dùng chiến lược sau:
Ta tìm tất cả các chu trình đơn và kết hợp chúng thành một — đây sẽ là chu trình Euler.
Nếu đồ thị sao cho đường Euler không phải là chu trình, thì thêm cạnh còn thiếu, tìm chu trình Euler, rồi xóa cạnh thừa.

Tìm tất cả các chu trình và kết hợp chúng có thể được thực hiện bằng một thủ tục đệ quy đơn giản:

```nohighlight
procedure FindEulerPath(V)
  1. duyệt qua tất cả các cạnh đi ra từ đỉnh V;
       xóa cạnh này khỏi đồ thị,
       và gọi FindEulerPath từ đầu kia của cạnh này;
  2. thêm đỉnh V vào đáp án.
```

Độ phức tạp của thuật toán này hiển nhiên là tuyến tính theo số cạnh.

Nhưng ta có thể viết cùng thuật toán dưới dạng không đệ quy:

```nohighlight
stack St;
đặt đỉnh bắt đầu vào St;
khi St không rỗng
  cho V là giá trị ở đỉnh của St;
  nếu degree(V) = 0, thì
    thêm V vào đáp án;
    xóa V khỏi đỉnh của St;
  ngược lại
    tìm một cạnh bất kỳ đi ra từ V;
    xóa nó khỏi đồ thị;
    đặt đầu kia của cạnh này vào St;
```

Dễ dàng kiểm tra sự tương đương của hai dạng thuật toán này. Tuy nhiên, dạng thứ hai hiển nhiên nhanh hơn, và mã sẽ hiệu quả hơn nhiều.

## Bài toán Domino

Ta đưa ra ở đây một bài toán chu trình Euler cổ điển — bài toán Domino.

Có $N$ quân domino, như đã biết, ở cả hai đầu domino một số được ghi (thường từ 1 đến 6, nhưng trong trường hợp của chúng ta điều đó không quan trọng). Bạn muốn xếp tất cả các quân domino thành một hàng sao cho các số trên bất kỳ hai domino kề nào, được ghi trên phía chung của chúng, trùng nhau. Các quân domino được phép lật.

Tái phát biểu bài toán. Cho các số được ghi ở hai đầu là các đỉnh của đồ thị, và các quân domino là các cạnh của đồ thị này (mỗi domino với các số $(a,b)$ là các cạnh $(a,b)$ và $(b,a)$). Khi đó bài toán của chúng ta quy về bài toán tìm đường Euler trong đồ thị này.

## Cài đặt

Chương trình dưới đây tìm và xuất ra một chu trình hoặc đường Euler trong một đồ thị, hoặc xuất $-1$ nếu nó không tồn tại.

Trước tiên, chương trình kiểm tra bậc của các đỉnh: nếu không có đỉnh nào có bậc lẻ, thì đồ thị có chu trình Euler, nếu có $2$ đỉnh có bậc lẻ, thì trong đồ thị chỉ có đường Euler (nhưng không có chu trình Euler), nếu có nhiều hơn $2$ đỉnh như vậy, thì trong đồ thị không có chu trình Euler hay đường Euler.
Để tìm đường Euler (không phải chu trình), hãy làm như sau: nếu $V1$ và $V2$ là hai đỉnh có bậc lẻ, thì chỉ cần thêm một cạnh $(V1, V2)$, trong đồ thị kết quả ta tìm chu trình Euler (nó hiển nhiên sẽ tồn tại), rồi xóa cạnh “hư cấu” $(V1, V2)$ khỏi đáp án.
Ta sẽ tìm chu trình Euler chính xác như mô tả ở trên (dạng không đệ quy), và đồng thời ở cuối thuật toán này ta sẽ kiểm tra xem đồ thị có liên thông không (nếu đồ thị không liên thông, thì ở cuối thuật toán một số cạnh sẽ còn lại trong đồ thị, và trong trường hợp này ta cần in $-1$).
Cuối cùng, chương trình tính đến việc có thể có các đỉnh cô lập trong đồ thị.

Lưu ý rằng ta dùng ma trận kề trong bài toán này.
Cũng lưu ý cài đặt này xử lý việc tìm cạnh tiếp theo bằng lực lượng thô, yêu cầu duyệt qua toàn bộ hàng trong ma trận lặp đi lặp lại.
Cách tốt hơn sẽ là lưu đồ thị dưới dạng danh sách kề, và xóa các cạnh trong $O(1)$ và đánh dấu các cạnh ngược trong một danh sách riêng.
Bằng cách này ta có thể đạt được thuật toán $O(M)$.

```cpp
int main() {
    int n;
    cin >> n;
    vector<vector<int>> g(n, vector<int>(n));
    // đọc đồ thị trong ma trận kề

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

### Bài tập:

- [CSES : Mail Delivery](https://cses.fi/problemset/task/1691)
- [CSES : Teleporters Path](https://cses.fi/problemset/task/1693)
- [Codeforces - Melody](https://codeforces.com/contest/2110/problem/E)
- [Codeforces - Tanya and Password](https://codeforces.com/contest/508/problem/D)
