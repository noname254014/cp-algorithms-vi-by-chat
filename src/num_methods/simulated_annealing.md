---
tags:
    - Original
---

# Mô phỏng luyện kim (Simulated Annealing) { #simulated-annealing }

**Mô phỏng luyện kim (SA)** là một thuật toán ngẫu nhiên, xấp xỉ cực trị toàn cục của một hàm. Nó được gọi là thuật toán ngẫu nhiên, vì nó sử dụng một lượng ngẫu nhiên nhất định trong việc tìm kiếm và do đó đầu ra của nó có thể khác nhau cho cùng một đầu vào.

## Bài toán { #the-problem }

Ta được cho một hàm $E(s)$, tính năng lượng của trạng thái $s$. Nhiệm vụ của ta là tìm trạng thái $s_{best}$ tại đó $E(s)$ được tối thiểu hóa. **SA** phù hợp với các bài toán mà các trạng thái là rời rạc và $E(s)$ có nhiều cực tiểu địa phương. Ta sẽ lấy ví dụ về [Bài toán Người bán hàng lưu động (TSP)](https://en.wikipedia.org/wiki/Travelling_salesman_problem).

### Bài toán Người bán hàng lưu động (TSP) { #travelling-salesman-problem-tsp }

Bạn được cho một tập các nút trong không gian 2 chiều. Mỗi nút được đặc trưng bởi tọa độ $x$ và $y$ của nó. Nhiệm vụ của bạn là tìm một thứ tự của các nút, sẽ tối thiểu hóa khoảng cách cần đi khi thăm các nút này theo thứ tự đó.

## Động lực { #motivation }
Luyện kim (annealing) là một quá trình luyện kim, trong đó một vật liệu được nung nóng và để nguội, nhằm cho phép các nguyên tử bên trong sắp xếp lại chính chúng theo một cấu hình có năng lượng nội tại tối thiểu, điều này lần lượt khiến vật liệu có các tính chất khác nhau. Trạng thái là cấu hình của các nguyên tử và năng lượng nội tại là hàm đang được tối thiểu hóa. Ta có thể nghĩ trạng thái ban đầu của các nguyên tử như một cực tiểu địa phương cho năng lượng nội tại của nó. Để khiến vật liệu sắp xếp lại các nguyên tử của nó, ta cần thúc đẩy nó đi qua một vùng mà năng lượng nội tại của nó không được tối thiểu hóa để đạt đến cực tiểu toàn cục. Sự thúc đẩy này được cho bởi việc nung nóng vật liệu đến nhiệt độ cao hơn.

Mô phỏng luyện kim, theo nghĩa đen, mô phỏng quá trình này. Ta bắt đầu với một trạng thái ngẫu nhiên nào đó (vật liệu) và đặt một nhiệt độ cao (nung nóng nó). Bây giờ, thuật toán sẵn sàng chấp nhận các trạng thái có năng lượng cao hơn trạng thái hiện tại, vì nó được thúc đẩy bởi nhiệt độ cao. Điều này ngăn thuật toán bị mắc kẹt trong các cực tiểu địa phương và di chuyển về phía cực tiểu toàn cục. Khi thời gian trôi qua, thuật toán nguội đi và từ chối các trạng thái có năng lượng cao hơn và di chuyển vào cực tiểu gần nhất mà nó đã tìm được.

### Hàm năng lượng E(s) { #the-energy-function-es }

$E(s)$ là hàm cần được tối thiểu hóa (hoặc tối đa hóa). Nó ánh xạ mỗi trạng thái đến một số thực. Trong trường hợp TSP, $E(s)$ trả về khoảng cách đi một vòng tròn đầy đủ theo thứ tự các nút trong trạng thái.

### Trạng thái { #state }

Không gian trạng thái là miền của hàm năng lượng, $E(s)$, và một trạng thái là bất kỳ phần tử nào thuộc không gian trạng thái. Trong trường hợp TSP, tất cả các đường đi có thể mà ta có thể thực hiện để thăm tất cả các nút là không gian trạng thái, và bất kỳ một trong các đường đi này có thể được coi là một trạng thái.

### Trạng thái lân cận { #neighbouring-state }

Đó là một trạng thái trong không gian trạng thái gần với trạng thái trước đó. Điều này thường nghĩa là ta có thể thu được trạng thái lân cận từ trạng thái gốc bằng một phép biến đổi đơn giản. Trong trường hợp Bài toán Người bán hàng lưu động, một trạng thái lân cận được thu được bằng cách chọn ngẫu nhiên 2 nút, và hoán đổi vị trí của chúng trong trạng thái hiện tại.

## Thuật toán { #algorithm }

Ta bắt đầu với một trạng thái ngẫu nhiên $s$. Ở mỗi bước, ta chọn một trạng thái lân cận $s_{next}$ của trạng thái hiện tại $s$. Nếu $E(s_{next}) < E(s)$, thì ta cập nhật $s = s_{next}$. Nếu không, ta dùng một hàm chấp nhận xác suất $P(E(s),E(s_{next}),T)$ quyết định xem ta có nên di chuyển đến $s_{next}$ hay ở lại $s$. $T$ ở đây là nhiệt độ, ban đầu được đặt ở giá trị cao và giảm chậm theo mỗi bước. Nhiệt độ càng cao, càng có khả năng di chuyển đến $s_{next}$.
Đồng thời ta cũng theo dõi trạng thái tốt nhất $s_{best}$ qua tất cả các vòng lặp. Tiếp tục cho đến khi hội tụ hoặc hết thời gian.


<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/d/d5/Hill_Climbing_with_Simulated_Annealing.gif" width="800px">
<br>
<i>Một biểu diễn trực quan của mô phỏng luyện kim, tìm kiếm các cực đại của hàm này với nhiều cực đại địa phương.</i>
<br>
</center>

### Nhiệt độ(T) và suy giảm(u) { #temperaturet-and-decayu }

Nhiệt độ của hệ thống lượng hóa mức độ sẵn sàng của thuật toán để chấp nhận một trạng thái có năng lượng cao hơn. Sự suy giảm là một hằng số lượng hóa “tốc độ làm nguội” của thuật toán. Tốc độ làm nguội chậm (giá trị $u$ lớn hơn) được biết là cho kết quả tốt hơn.

## Hàm Chấp nhận Xác suất (PAF) { #probability-acceptance-functionpaf }

$P(E,E_{next},T) = 
    \begin{cases}
       \text{True} &\quad\text{nếu }  \mathcal{U}_{[0,1]} \le \exp(-\frac{E_{next}-E}{T}) \\
       \text{False} &\quad\text{ngược lại}\\
     \end{cases}$

Ở đây, $\mathcal{U}_{[0,1]}$ là một giá trị ngẫu nhiên đều liên tục trên $[0,1]$. Hàm này nhận trạng thái hiện tại, trạng thái tiếp theo và nhiệt độ, trả về một giá trị boolean, cho phép tìm kiếm của ta biết xem nó có nên di chuyển đến $s_{next}$ hay ở lại $s$. Lưu ý rằng với $E_{next} < E$ , hàm này sẽ luôn trả về True, nếu không nó vẫn có thể thực hiện bước đi với xác suất $\exp(-\frac{E_{next}-E}{T})$, tương ứng với [độ đo Gibbs](https://en.wikipedia.org/wiki/Gibbs_measure).

```cpp
bool P(double E,double E_next,double T,mt19937 rng){
    double prob =  exp(-(E_next-E)/T);
    if(prob > 1) return true;
    else{
        bernoulli_distribution d(prob); 
        return d(rng);
    }
}
```
## Mẫu mã { #code-template }

```cpp
class state {
    public:
    state() {
        // Generate the initial state
    }
    state next() {
        state s_next;
        // Modify s_next to a random neighboring state
        return s_next;
    }
    double E() {
        // Implement the energy function here
    };
};


pair<double, state> simAnneal() {
    state s = state();
    state best = s;
    double T = 10000; // Initial temperature
    double u = 0.995; // decay rate
    double E = s.E();
    double E_next;
    double E_best = E;
    mt19937 rng(chrono::steady_clock::now().time_since_epoch().count());
    while (T > 1) {
        state next = s.next();
        E_next = next.E();
        if (P(E, E_next, T, rng)) {
            s = next;
            if (E_next < E_best) {
                best = s;
                E_best = E_next;
            }
            E = E_next;
        }
        T *= u;
    }
    return {E_best, best};
}

```
## Cách sử dụng: { #how-to-use }
Điền vào các hàm của lớp state cho phù hợp. Nếu bạn đang cố tìm một cực đại toàn cục chứ không phải cực tiểu, hãy đảm bảo hàm $E()$ trả về số đối của hàm bạn đang tối đa hóa và in $-E_{best}$ ở cuối. Đặt các tham số dưới đây theo nhu cầu của bạn.

### Các tham số { #parameters }
- $T$ : Nhiệt độ ban đầu. Đặt nó ở giá trị cao hơn nếu bạn muốn tìm kiếm chạy lâu hơn.
- $u$ : Sự suy giảm. Quyết định tốc độ làm nguội. Tốc độ làm nguội chậm hơn (giá trị u lớn hơn) thường cho kết quả tốt hơn, với cái giá là chạy lâu hơn. Đảm bảo $u < 1$.

Số vòng lặp mà vòng lặp sẽ chạy là được cho bởi biểu thức

$N =   \lceil -\log_{u}{T} \rceil$

Mẹo chọn $T$ và $u$ : Nếu có nhiều cực tiểu địa phương và không gian trạng thái rộng, đặt $u = 0.999$, cho tốc độ làm nguội chậm, sẽ cho phép thuật toán khám phá nhiều khả năng hơn. Mặt khác, nếu không gian trạng thái hẹp hơn, $u = 0.99$ sẽ đủ. Nếu bạn không chắc, hãy an toàn bằng cách đặt $u = 0.998$ hoặc cao hơn. Tính độ phức tạp thời gian của một vòng lặp đơn của thuật toán, và dùng nó để xấp xỉ một giá trị $N$ sẽ ngăn TLE, sau đó dùng công thức dưới đây để thu $T$.

$T = u^{-N}$

### Cài đặt ví dụ cho TSP { #example-implementation-for-tsp }
```cpp

class state {
    public:
    vector<pair<int, int>> points;
	std::mt19937 mt{ static_cast<std::mt19937::result_type>(
		std::chrono::steady_clock::now().time_since_epoch().count()
		) };
    state() {
        points = {%raw%} {{0,0},{2,2},{0,2},{2,0},{0,1},{1,2},{2,1},{1,0}} {%endraw%};
    }
    state next() {
        state s_next;
        s_next.points = points;
        uniform_int_distribution<> choose(0, points.size()-1);
        int a = choose(mt);
        int b = choose(mt);
        s_next.points[a].swap(s_next.points[b]);
        return s_next;
    }

    double euclidean(pair<int, int> a, pair<int, int> b) {
        return hypot(a.first - b.first, a.second - b.second);
    }
    
    double E() {
        double dist = 0;
        int n = points.size();
        for (int i = 0;i < n; i++)
            dist += euclidean(points[i], points[(i+1)%n]);
        return dist;
    };
};

int main() {
    pair<double, state> res;
    res = simAnneal();
    double E_best = res.first;
    state best = res.second;
    cout << "Length of shortest path found : " << E_best << "\n";
    cout << "Order of points in shortest path : \n";
    for(auto x: best.points) {
        cout << x.first << " " << x.second << "\n";
    }
}
```

## Các sửa đổi tiếp theo của thuật toán: { #further-modifications-to-the-algorithm }

- Thêm điều kiện thoát dựa trên thời gian vào vòng lặp while để ngăn TLE
- Sự suy giảm được cài đặt ở trên là suy giảm hàm mũ. Bạn luôn có thể thay nó bằng một hàm suy giảm theo nhu cầu của bạn.
- Hàm chấp nhận xác suất cho ở trên, ưu tiên chấp nhận các trạng thái có năng lượng thấp hơn vì hệ số $E_{next} - E$ trong tử số của số mũ. Bạn có thể đơn giản xóa hệ số này, để làm cho PAF độc lập với sự khác biệt trong các năng lượng.
- Ảnh hưởng của sự khác biệt trong các năng lượng, $E_{next} - E$, lên PAF có thể được tăng/giảm bằng cách tăng/giảm cơ số của số mũ như hiển thị bên dưới:
```cpp
bool P(double E, double E_next, double T, mt19937 rng) {
    double e = 2; // set e to any real number greater than 1
    double prob =  pow(e,-(E_next-E)/T);
    if (prob > 1)
        return true;
    else {
        bernoulli_distribution d(prob); 
        return d(rng);
    }
}
```

## Bài tập { #problems }

- [USACO Jan 2017 - Subsequence Reversal](https://usaco.org/index.php?page=viewproblem2&cpid=698)
- [Deltix Summer 2021 - DIY Tree](https://codeforces.com/contest/1556/problem/H)
- [AtCoder Contest Scheduling](https://atcoder.jp/contests/intro-heuristics/tasks/intro_heuristics_a)
