---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/minkowski.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tổng Minkowski của các đa giác lồi

## Định nghĩa
Xét hai tập điểm $A$ và $B$ trên mặt phẳng. Tổng Minkowski $A + B$ được định nghĩa là $\{a + b| a \in A, b \in B\}$.
Ở đây ta sẽ xét trường hợp khi $A$ và $B$ gồm các đa giác lồi $P$ và $Q$ cùng phần trong của chúng.
Trong suốt bài viết này, ta sẽ đồng nhất đa giác với các dãy đỉnh có thứ tự của nó, sao cho ký hiệu như $|P|$ hay
$P_i$ có nghĩa.
Hóa ra tổng của các đa giác lồi $P$ và $Q$ là một đa giác lồi có tối đa $|P| + |Q|$ đỉnh.

## Thuật toán

Ở đây ta coi các đa giác được liệt kê theo vòng, tức là $P_{|P|} = P_0,\ Q_{|Q|} = Q_0$ và cứ thế.

Vì kích thước của tổng là tuyến tính theo kích thước của các đa giác ban đầu, ta nên hướng đến một thuật toán chạy tuyến tính.
Giả sử cả hai đa giác được sắp xếp theo chiều ngược kim đồng hồ. Xét các dãy cạnh $\{\overrightarrow{P_iP_{i+1}}\}$
và $\{\overrightarrow{Q_jQ_{j+1}}\}$ được sắp xếp theo góc cực. Ta khẳng định rằng dãy cạnh của $P + Q$ có thể thu được bằng cách trộn
hai dãy này, giữ nguyên thứ tự góc cực và thay các vectơ đồng hướng liên tiếp bằng tổng của chúng. Việc dùng ý tưởng này một cách trực tiếp cho
thuật toán tuyến tính, tuy nhiên, việc khôi phục các đỉnh của $P + Q$ từ dãy các cạnh đòi hỏi cộng vectơ lặp lại,
điều này có thể gây ra các vấn đề độ chính xác không mong muốn nếu ta làm việc với tọa độ dấu phẩy động, nên ta sẽ mô tả một sự
biến đổi nhẹ của ý tưởng này.


Trước tiên ta nên sắp xếp lại các đỉnh sao cho đỉnh đầu tiên
của mỗi đa giác có tọa độ y nhỏ nhất (trong trường hợp có nhiều đỉnh như vậy, chọn đỉnh có tọa độ x nhỏ nhất). Sau đó các cạnh của cả hai đa giác
sẽ trở nên được sắp xếp theo góc cực, nên không cần sắp xếp chúng thủ công.
Bây giờ ta tạo hai con trỏ $i$ (trỏ đến một đỉnh của $P$) và $j$ (trỏ đến một đỉnh của $Q$), cả hai ban đầu đều đặt bằng 0.
Ta lặp lại các bước sau trong khi $i < |P|$ hoặc $j < |Q|$.

1. Thêm $P_i + Q_j$ vào $P + Q$.

2. So sánh các góc cực của $\overrightarrow{P_iP_{i + 1}}$ và $\overrightarrow{Q_jQ_{j+1}}$.

3. Tăng con trỏ tương ứng với góc nhỏ nhất (nếu các góc bằng nhau, tăng cả hai).

## Minh họa

Đây là một hình minh họa đẹp, có thể giúp bạn hiểu chuyện gì đang xảy ra.

<div style="text-align: center;">
  <img src="minkowski.gif" alt="Minh họa">
</div>

## Khoảng cách giữa hai đa giác
Một trong những ứng dụng phổ biến nhất của tổng Minkowski là tính khoảng cách giữa hai đa giác lồi (hoặc đơn giản là kiểm tra xem chúng có giao nhau không).
Khoảng cách giữa hai đa giác lồi $P$ và $Q$ được định nghĩa là $\min\limits_{a \in P, b \in Q} ||a - b||$. Nếu các đa giác giao nhau, khoảng cách này là $0$.
Ngược lại, khoảng cách nhỏ nhất đạt được giữa hai đỉnh hoặc giữa một đỉnh và một cạnh, nên việc kiểm tra từng cặp một cách trực tiếp mất thời gian $O(|P||Q|)$. Tuy nhiên,
bằng cách sử dụng tổng Minkowski một cách khéo léo, ta có thể giảm độ phức tạp xuống $O(|P| + |Q|)$.

Nếu ta phản chiếu $Q$ qua điểm $(0, 0)$ thu được đa giác $-Q$, bài toán quy về việc tìm khoảng cách nhỏ nhất giữa một điểm trong
$P + (-Q)$ và $(0, 0)$. Ta có thể tìm khoảng cách đó trong thời gian tuyến tính bằng ý tưởng sau.
Nếu $(0, 0)$ nằm trong hoặc trên biên của đa giác, khoảng cách là $0$, ngược lại khoảng cách đạt được giữa $(0, 0)$ và một đỉnh hoặc cạnh nào đó của đa giác.
Vì tổng Minkowski có thể được tính
trong thời gian tuyến tính, ta thu được một thuật toán tuyến tính để tìm khoảng cách giữa hai đa giác lồi.

## Cài đặt
Dưới đây là cài đặt tổng Minkowski cho các đa giác có điểm nguyên. Lưu ý rằng trong trường hợp này mọi tính toán có thể được thực hiện bằng số nguyên vì
thay vì tính các góc cực và so sánh trực tiếp chúng, ta có thể nhìn dấu của tích vect có hướng của hai vectơ.

```{.cpp file=minkowski}
struct pt{
    long long x, y;
    pt operator + (const pt & p) const {
        return pt{x + p.x, y + p.y};
    }
    pt operator - (const pt & p) const {
        return pt{x - p.x, y - p.y};
    }
    long long cross(const pt & p) const {
        return x * p.y - y * p.x;
    }
};

void reorder_polygon(vector<pt> & P){
    size_t pos = 0;
    for(size_t i = 1; i < P.size(); i++){
        if(P[i].y < P[pos].y || (P[i].y == P[pos].y && P[i].x < P[pos].x))
            pos = i;
    }
    rotate(P.begin(), P.begin() + pos, P.end());
}

vector<pt> minkowski(vector<pt> P, vector<pt> Q){
    // the first vertex must be the lowest
    reorder_polygon(P);
    reorder_polygon(Q);
    // we must ensure cyclic indexing
    P.push_back(P[0]);
    P.push_back(P[1]);
    Q.push_back(Q[0]);
    Q.push_back(Q[1]);
    // main part
    vector<pt> result;
    size_t i = 0, j = 0;
    while(i < P.size() - 2 || j < Q.size() - 2){
        result.push_back(P[i] + Q[j]);
        auto cross = (P[i + 1] - P[i]).cross(Q[j + 1] - Q[j]);
        if(cross >= 0 && i < P.size() - 2)
            ++i;
        if(cross <= 0 && j < Q.size() - 2)
            ++j;
    }
    return result;
}

```

## Bài tập
 * [Codeforces 87E Mogohu-Rea Idol](https://codeforces.com/problemset/problem/87/E)
 * [Codeforces 1195F Geometers Anonymous Club](https://codeforces.com/contest/1195/problem/F)
 * [TIMUS 1894 Non-Flying Weather](https://acm.timus.ru/problem.aspx?space=1&num=1894)
