---
tags:
  - Translated
e_maxx_link: dijkstra
---

# Thuật toán Dijkstra { #dijkstra-algorithm }

Bạn được cho một đồ thị có hướng hoặc vô hướng có trọng số với $n$ đỉnh và $m$ cạnh. Trọng số của tất cả các cạnh đều không âm. Bạn cũng được cho một đỉnh bắt đầu $s$. Bài viết này bàn về việc tìm độ dài của các đường đi ngắn nhất từ một đỉnh bắt đầu $s$ đến tất cả các đỉnh khác, và xuất ra chính các đường đi ngắn nhất.

Bài toán này cũng được gọi là **bài toán đường đi ngắn nhất một nguồn**.

## Thuật toán { #algorithm }

Dưới đây là thuật toán được nhà khoa học máy tính người Hà Lan Edsger W. Dijkstra mô tả vào năm 1959.

Hãy tạo một mảng $d[]$ trong đó với mỗi đỉnh $v$ ta lưu độ dài hiện tại của đường đi ngắn nhất từ $s$ đến $v$ trong $d[v]$.
Ban đầu $d[s] = 0$, và với tất cả các đỉnh khác độ dài này bằng vô cực.
Trong cài đặt, một số đủ lớn (được đảm bảo lớn hơn bất kỳ độ dài đường đi có thể nào) được chọn làm vô cực.

$$d[v] = \infty,~ v \ne s$$

Ngoài ra, ta duy trì một mảng Boolean $u[]$ lưu với mỗi đỉnh $v$ xem nó đã được đánh dấu hay chưa. Ban đầu tất cả các đỉnh chưa được đánh dấu:

$$u[v] = {\rm false}$$

Thuật toán Dijkstra chạy $n$ vòng lặp. Ở mỗi vòng lặp một đỉnh $v$ chưa được đánh dấu được chọn mà có giá trị $d[v]$ nhỏ nhất:

Hiển nhiên, ở vòng lặp đầu tiên đỉnh bắt đầu $s$ sẽ được chọn.

Đỉnh được chọn $v$ được đánh dấu. Tiếp theo, từ đỉnh $v$ các **phép thư giãn** được thực hiện: tất cả các cạnh có dạng $(v,\text{to})$ được xét, và với mỗi đỉnh $\text{to}$ thuật toán cố cải thiện giá trị $d[\text{to}]$. Nếu độ dài của cạnh hiện tại bằng $len$, mã cho phép thư giãn là:

$$d[\text{to}] = \min (d[\text{to}], d[v] + len)$$

Sau khi tất cả các cạnh như vậy được xét, vòng lặp hiện tại kết thúc. Cuối cùng, sau $n$ vòng lặp, tất cả các đỉnh sẽ được đánh dấu, và thuật toán kết thúc. Ta khẳng định rằng các giá trị tìm được $d[v]$ là độ dài của các đường đi ngắn nhất từ $s$ đến tất cả các đỉnh $v$.

Lưu ý rằng nếu một số đỉnh không thể đạt được từ đỉnh bắt đầu $s$, các giá trị $d[v]$ cho chúng sẽ vẫn là vô cực. Hiển nhiên, vài vòng lặp cuối của thuật toán sẽ chọn các đỉnh đó, nhưng không có công việc hữu ích nào được thực hiện cho chúng. Vì vậy, thuật toán có thể được dừng ngay khi đỉnh được chọn có khoảng cách vô cực đến nó.

### Khôi phục các Đường đi Ngắn nhất { #restoring-shortest-paths }

Thường người ta cần biết không chỉ độ dài của các đường đi ngắn nhất mà cả chính các đường đi ngắn nhất. Hãy xem cách duy trì đủ thông tin để khôi phục đường đi ngắn nhất từ $s$ đến bất kỳ đỉnh nào. Ta sẽ duy trì một mảng các đỉnh trước $p[]$ trong đó với mỗi đỉnh $v \ne s$, $p[v]$ là đỉnh áp chót trong đường đi ngắn nhất từ $s$ đến $v$. Ở đây ta dùng sự thật rằng nếu ta lấy đường đi ngắn nhất đến một đỉnh nào đó $v$ và xóa $v$ khỏi đường đi này, ta sẽ thu được một đường đi kết thúc tại đỉnh $p[v]$, và đường đi này sẽ là đường đi ngắn nhất cho đỉnh $p[v]$. Mảng các đỉnh trước này có thể được dùng để khôi phục đường đi ngắn nhất đến bất kỳ đỉnh nào: bắt đầu với $v$, lặp lại lấy đỉnh trước của đỉnh hiện tại cho đến khi ta đạt đến đỉnh bắt đầu $s$ để thu được đường đi ngắn nhất cần thiết với các đỉnh được liệt kê theo thứ tự ngược. Vậy, đường đi ngắn nhất $P$ đến đỉnh $v$ bằng:

$$P = (s, \ldots, p[p[p[v]]], p[p[v]], p[v], v)$$

Xây dựng mảng các đỉnh trước này rất đơn giản: với mỗi phép thư giãn thành công, tức là khi với một đỉnh được chọn $v$ nào đó, có sự cải thiện trong khoảng cách đến một đỉnh nào đó $\text{to}$, ta cập nhật đỉnh trước cho $\text{to}$ với đỉnh $v$:

$$p[\text{to}] = v$$

## Chứng minh { #proof }

Khẳng định chính mà tính đúng đắn của thuật toán Dijkstra dựa vào là như sau:

**Sau khi bất kỳ đỉnh $v$ nào được đánh dấu, khoảng cách hiện tại đến nó $d[v]$ là ngắn nhất, và sẽ không thay đổi nữa.**

Chứng minh được thực hiện bằng quy nạp. Với vòng lặp đầu tiên phát biểu này hiển nhiên: đỉnh duy nhất được đánh dấu là $s$, và khoảng cách đến nó $d[s] = 0$ thực sự là độ dài của đường đi ngắn nhất đến $s$. Bây giờ giả sử phát biểu này đúng với tất cả các vòng lặp trước, tức là với tất cả các đỉnh đã được đánh dấu; hãy chứng minh rằng nó không bị vi phạm sau khi vòng lặp hiện tại hoàn thành. Gọi $v$ là đỉnh được chọn trong vòng lặp hiện tại, tức là $v$ là đỉnh mà thuật toán sẽ đánh dấu. Bây giờ ta phải chứng minh rằng $d[v]$ thực sự bằng độ dài của đường đi ngắn nhất đến nó $l[v]$.

Xét đường đi ngắn nhất $P$ đến đỉnh $v$. Đường đi này có thể được chia thành hai phần: $P_1$ gồm chỉ các đỉnh đã đánh dấu (ít nhất đỉnh bắt đầu $s$ là một phần của $P_1$), và phần còn lại của đường đi $P_2$ (nó có thể bao gồm một đỉnh đã đánh dấu, nhưng nó luôn bắt đầu với một đỉnh chưa đánh dấu). Hãy ký hiệu đỉnh đầu tiên của đường đi $P_2$ là $p$, và đỉnh cuối cùng của đường đi $P_1$ là $q$.

Trước tiên ta chứng minh phát biểu của chúng ta cho đỉnh $p$, tức là hãy chứng minh rằng $d[p] = l[p]$.
Điều này gần như hiển nhiên: ở một trong các vòng lặp trước ta đã chọn đỉnh $q$ và thực hiện phép thư giãn từ nó.
Vì (do việc chọn đỉnh $p$) đường đi ngắn nhất đến $p$ là đường đi ngắn nhất đến $q$ cộng cạnh $(p,q)$, phép thư giãn từ $q$ đã đặt giá trị của $d[p]$ bằng độ dài của đường đi ngắn nhất $l[p]$.

Vì các trọng số của các cạnh không âm, độ dài của đường đi ngắn nhất $l[p]$ (mà ta vừa chứng minh bằng $d[p]$) không vượt quá độ dài $l[v]$ của đường đi ngắn nhất đến đỉnh $v$. Vì $l[v] \le d[v]$ (vì $d[v]$ là độ dài của một đường đi nào đó từ $s$ tới $v$, nên không thể nhỏ hơn độ dài đường đi ngắn nhất $l[v]$), ta được bất đẳng thức:

$$d[p] = l[p] \le l[v] \le d[v]$$

Mặt khác, vì cả hai đỉnh $p$ và $v$ đều chưa được đánh dấu, và vòng lặp hiện tại chọn đỉnh $v$ chứ không phải $p$, ta được một bất đẳng thức khác:

$$d[p] \ge d[v]$$

Từ hai bất đẳng thức này ta kết luận rằng $d[p] = d[v]$, và sau đó từ các phương trình đã tìm được trước đó ta được:

$$d[v] = l[v]$$

Điều phải chứng minh.

## Cài đặt { #implementation }

Thuật toán Dijkstra thực hiện $n$ vòng lặp. Ở mỗi vòng lặp nó chọn một đỉnh chưa được đánh dấu $v$ có giá trị $d[v]$ thấp nhất, đánh dấu nó và kiểm tra tất cả các cạnh $(v, \text{to})$ cố gắng cải thiện giá trị $d[\text{to}]$.

Thời gian chạy của thuật toán gồm:

* $n$ lần tìm một đỉnh có giá trị $d[v]$ nhỏ nhất trong số $O(n)$ đỉnh chưa được đánh dấu
* $m$ lần thử thư giãn

Đối với cài đặt đơn giản nhất của các phép toán này, ở mỗi vòng lặp việc tìm đỉnh yêu cầu $O(n)$ phép toán, và mỗi phép thư giãn có thể được thực hiện trong $O(1)$. Do đó, hành vi tiệm cận kết quả của thuật toán là:

$$O(n^2+m)$$ 

Độ phức tạp này là tối ưu cho đồ thị dày, tức là khi $m \approx n^2$.
Tuy nhiên trong các đồ thị thưa, khi $m$ nhỏ hơn nhiều so với số cạnh tối đa $n^2$, bài toán có thể được giải trong độ phức tạp $O(n \log n + m)$. Thuật toán và cài đặt có thể được tìm trong bài viết [Dijkstra trên đồ thị thưa](dijkstra_sparse.md).


```{.cpp file=dijkstra_dense}
const int INF = 1000000000;
vector<vector<pair<int, int>>> adj;

void dijkstra(int s, vector<int> & d, vector<int> & p) {
    int n = adj.size();
    d.assign(n, INF);
    p.assign(n, -1);
    vector<bool> u(n, false);

    d[s] = 0;
    for (int i = 0; i < n; i++) {
        int v = -1;
        for (int j = 0; j < n; j++) {
            if (!u[j] && (v == -1 || d[j] < d[v]))
                v = j;
        }
        
        if (d[v] == INF)
            break;
        
        u[v] = true;
        for (auto edge : adj[v]) {
            int to = edge.first;
            int len = edge.second;
            
            if (d[v] + len < d[to]) {
                d[to] = d[v] + len;
                p[to] = v;
            }
        }
    }
}
```

Ở đây đồ thị $\text{adj}$ được lưu dưới dạng danh sách kề: với mỗi đỉnh $v$, $\text{adj}[v]$ chứa danh sách các cạnh đi từ đỉnh này, tức là danh sách các `pair<int,int>` trong đó phần tử đầu tiên trong cặp là đỉnh ở đầu kia của cạnh, và phần tử thứ hai là trọng số cạnh.

Hàm nhận đỉnh bắt đầu $s$ và hai vector sẽ được dùng làm giá trị trả về.

Trước hết, mã khởi tạo các mảng: khoảng cách $d[]$, nhãn $u[]$ và các đỉnh trước $p[]$. Sau đó nó thực hiện $n$ vòng lặp. Ở mỗi vòng lặp đỉnh $v$ được chọn có khoảng cách nhỏ nhất $d[v]$ trong số tất cả các đỉnh chưa được đánh dấu. Nếu khoảng cách đến đỉnh được chọn $v$ bằng vô cực, thuật toán dừng. Nếu không, đỉnh được đánh dấu, và tất cả các cạnh đi ra từ đỉnh này được kiểm tra. Nếu phép thư giãn dọc theo cạnh là có thể (tức là khoảng cách $d[\text{to}]$ có thể được cải thiện), khoảng cách $d[\text{to}]$ và đỉnh trước $p[\text{to}]$ được cập nhật.

Sau khi thực hiện tất cả các vòng lặp, mảng $d[]$ lưu độ dài của các đường đi ngắn nhất đến tất cả các đỉnh, và mảng $p[]$ lưu các đỉnh trước của tất cả các đỉnh (ngoại trừ đỉnh bắt đầu $s$). Đường đi đến bất kỳ đỉnh $t$ nào có thể được khôi phục theo cách sau:

```{.cpp file=dijkstra_restore_path}
vector<int> restore_path(int s, int t, vector<int> const& p) {
    vector<int> path;

    for (int v = t; v != s; v = p[v])
        path.push_back(v);
    path.push_back(s);

    reverse(path.begin(), path.end());
    return path;
}
```

## Tài liệu tham khảo { #references }

* Edsger Dijkstra. A note on two problems in connexion with graphs [1959]
* Thomas Cormen, Charles Leiserson, Ronald Rivest, Clifford Stein. Introduction to Algorithms [2005]

## Bài tập { #practice-problems }
* [Timus - Ivan's Car](http://acm.timus.ru/problem.aspx?space=1&num=1930) [Difficulty:Medium]
* [Timus - Sightseeing Trip](http://acm.timus.ru/problem.aspx?space=1&num=1004)
* [SPOJ - SHPATH](http://www.spoj.com/problems/SHPATH/) [Difficulty:Easy]
* [Codeforces - Dijkstra?](http://codeforces.com/problemset/problem/20/C) [Difficulty:Easy]
* [Codeforces - Shortest Path](http://codeforces.com/problemset/problem/59/E)
* [Codeforces - Jzzhu and Cities](http://codeforces.com/problemset/problem/449/B)
* [Codeforces - The Classic Problem](http://codeforces.com/problemset/problem/464/E)
* [Codeforces - President and Roads](http://codeforces.com/problemset/problem/567/E)
* [Codeforces - Complete The Graph](http://codeforces.com/problemset/problem/715/B)
* [TopCoder - SkiResorts](https://community.topcoder.com/stat?c=problem_statement&pm=12468)
* [TopCoder - MaliciousPath](https://community.topcoder.com/stat?c=problem_statement&pm=13596)
* [SPOJ - Ada and Trip](http://www.spoj.com/problems/ADATRIP/)
* [LA - 3850 - Here We Go(relians) Again](https://vjudge.net/problem/UVALive-3850)
* [GYM - Destination Unknown (D)](http://codeforces.com/gym/100625)
* [UVA 12950 - Even Obsession](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=4829)
* [GYM - Journey to Grece (A)](http://codeforces.com/gym/100753)
* [UVA 13030 - Brain Fry](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=866&page=show_problem&problem=4918)
* [UVA 1027 - Toll](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3468)
* [UVA 11377 - Airport Setup](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=2372)
* [Codeforces - Dynamic Shortest Path](http://codeforces.com/problemset/problem/843/D)
* [UVA 11813 - Shopping](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2913)
* [UVA 11833 - Route Change](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=226&page=show_problem&problem=2933)
* [SPOJ - Easy Dijkstra Problem](http://www.spoj.com/problems/EZDIJKST/en/)
* [LA - 2819 - Cave Raider](https://vjudge.net/problem/UVALive-2819)
* [UVA 12144 - Almost Shortest Path](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3296)
* [UVA 12047 - Highest Paid Toll](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3198)
* [UVA 11514 - Batman](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=2509)
* [Codeforces - Team Rocket Rises Again](http://codeforces.com/contest/757/problem/F)
* [UVA - 11338 - Minefield](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2313)
* [UVA 11374 - Airport Express](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2369)
* [UVA 11097 - Poor My Problem](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2038)
* [UVA 13172 - The music teacher](https://uva.onlinejudge.org/index.php?option=onlinejudge&Itemid=8&page=show_problem&problem=5083)
* [Codeforces - Dirty Arkady's Kitchen](http://codeforces.com/contest/827/problem/F)
* [SPOJ - Delivery Route](http://www.spoj.com/problems/DELIVER/)
* [SPOJ - Costly Chess](http://www.spoj.com/problems/CCHESS/)
* [CSES - Shortest Routes 1](https://cses.fi/problemset/task/1671)
* [CSES - Flight Discount](https://cses.fi/problemset/task/1195)
* [CSES - Flight Routes](https://cses.fi/problemset/task/1196)
