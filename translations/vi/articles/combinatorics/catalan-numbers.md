---
tags:
  - Translated
e_maxx_link: catalan_numbers
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/catalan-numbers.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Số Catalan
Số Catalan tạo thành một dãy số hữu ích trong nhiều bài toán tổ hợp, thường liên quan đến các đối tượng được định nghĩa đệ quy.

Dãy số này được đặt theo nhà toán học Bỉ [Catalan](https://en.wikipedia.org/wiki/Eug%C3%A8ne_Charles_Catalan), sống ở thế kỷ 19. (Thực tế nó đã được Euler biết đến từ trước, người sống một thế kỷ trước Catalan).

Vài số Catalan đầu tiên $C_n$ (bắt đầu từ không):

 $1, 1, 2, 5, 14, 42, 132, 429, 1430, \ldots$

### Ứng dụng trong một số bài toán tổ hợp

Số Catalan $C_n$ là nghiệm cho

- Số dãy ngoặc đúng gồm $n$ ngoặc mở và $n$ ngoặc đóng.
- Số cây nhị phân đầy đủ có gốc với $n + 1$ lá (các đỉnh không được đánh số). Một cây nhị phân có gốc là đầy đủ nếu mỗi đỉnh có hai con hoặc không có con nào.
- Số cách đặt ngoặc hoàn toàn cho $n + 1$ thừa số.
- Số cách tam giác hóa một đa giác lồi có $n + 2$ cạnh (tức số cách chia đa giác thành các tam giác rời nhau bằng các đường chéo).
- Số cách nối $2n$ điểm trên một đường tròn để tạo thành $n$ dây cung rời nhau.
- Số cây nhị phân đầy đủ [không đồng cấu](https://en.wikipedia.org/wiki/Graph_isomorphism) với $n$ đỉnh trong (tức các đỉnh có ít nhất một con).
- Số đường đi đơn điệu trên lưới từ điểm $(0, 0)$ đến điểm $(n, n)$ trong lưới vuông kích thước $n \times n$, không đi phía trên đường chéo chính (tức đường nối $(0, 0)$ với $(n, n)$).
- Số hoán vị độ dài $n$ có thể được [sắp xếp bằng ngăn xếp](https://en.wikipedia.org/wiki/Stack-sortable_permutation) (tức có thể chứng minh rằng sự sắp xếp lại là sắp xếp bằng ngăn xếp khi và chỉ khi không tồn tại chỉ số $i < j < k$ nào đó sao cho $a_k < a_i < a_j$).
- Số [phân hoạch không cắt](https://en.wikipedia.org/wiki/Noncrossing_partition) của một tập có $n$ phần tử.
- Số cách phủ cái thang $1 \ldots n$ bằng $n$ hình chữ nhật (cái thang gồm $n$ cột, trong đó cột thứ $i$ có chiều cao $i$).


## Tính toán

Có hai công thức cho số Catalan: **đệ quy và giải tích**. Vì chúng ta cho rằng tất cả các bài toán đã nêu trên là tương đương (có cùng nghiệm), để chứng minh các công thức dưới đây ta sẽ chọn bài toán dễ làm nhất.

### Công thức đệ quy
 
$$C_0 = C_1 = 1$$

$$C_n = \sum_{k = 0}^{n-1} C_k C_{n-1-k} , {n} \geq 2$$

Công thức truy hồi có thể dễ dàng suy ra từ bài toán dãy ngoặc đúng.

Ngoặc mở ngoài cùng bên trái $l$ tương ứng với một ngoặc đóng $r$ nào đó. Giả sử có $k$ cặp ngoặc giữa $l$ và $r$. Chuỗi con giữa chúng có thể là bất kỳ dãy ngoặc đúng nào với $k$ cặp, và hậu tố sau $r$ có thể là bất kỳ dãy ngoặc đúng nào với $n-1-k$ cặp. Như vậy, với $k$ cố định, có đúng $C_k C_{n-1-k}$ dãy ngoặc như vậy. Cộng trên tất cả $k=0,1,\ldots,n-1$ cho ta công thức truy hồi cho $C_n$.

Tương đương, mọi dãy ngoặc đúng khác rỗng đều có thể phân rã duy nhất thành $(A)B$, trong đó $A$ và $B$ là các dãy ngoặc đúng. Nếu $A$ chứa $k$ cặp, thì $B$ chứa $n-1-k$ cặp, cho cùng công thức truy hồi.

#### Cài đặt C++ 

```cpp
const int MOD = ....
const int MAX = ....
int catalan[MAX];
void init(int n) {
    catalan[0] = catalan[1] = 1;
    for (int i=2; i<=n; i++) {
        catalan[i] = 0;
        for (int j=0; j < i; j++) {
            catalan[i] += (catalan[j] * catalan[i-j-1]) % MOD;
            if (catalan[i] >= MOD) {
                catalan[i] -= MOD;
            }
        }
    }
}
```

### Công thức giải tích

$$C_n = \frac{1}{n + 1} {\binom{2n}{n}}$$

(ở đây $\binom{n}{k}$ chỉ hệ số nhị thức thông thường, tức số cách chọn $k$ vật từ tập $n$ vật).

Công thức trên có thể dễ dàng suy ra từ bài toán đường đi đơn điệu trên lưới vuông. Tổng số đường đi đơn điệu trên lưới kích thước $n \times n$ là $\binom{2n}{n}$.

Bây giờ ta đếm số đường đi đơn điệu cắt đường chéo chính. Xét các đường đi như vậy cắt đường chéo chính và tìm cạnh đầu tiên trong nó nằm phía trên đường chéo. Phản chiếu đường đi qua đường chéo suốt quãng đường, đi sau cạnh này. Kết quả luôn là một đường đi đơn điệu trên lưới $(n - 1) \times (n + 1)$. Mặt khác, bất kỳ đường đi đơn điệu nào trên lưới $(n - 1) \times (n + 1)$ đều phải cắt đường chéo. Vậy, ta đã liệt kê tất cả các đường đi đơn điệu cắt đường chéo chính trên lưới $n \times n$.

Số đường đi đơn điệu trên lưới $(n - 1) \times (n + 1)$ là $\binom{2n}{n-1}$. Gọi các đường đi đó là đường đi "xấu". Kết quả là, để có số đường đi đơn điệu không cắt đường chéo chính, ta trừ các đường đi "xấu" trên, nhận được công thức:

$$C_n = \binom{2n}{n} - \binom{2n}{n-1} = \frac{1}{n + 1} \binom{2n}{n} , {n} \geq 0$$

## Tài liệu tham khảo

- [Catalan Number by Tom Davis](http://www.geometer.org/mathcircles/catalan.pdf)
- [Catalan Numbers and Catalan Convolution](https://codeforces.com/blog/entry/87585)

## Bài tập
- [Codechef - PANSTACK](https://www.codechef.com/APRIL12/problems/PANSTACK/)
- [Spoj - Skyline](http://www.spoj.com/problems/SKYLINE/)
- [UVA - Safe Salutations](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=932)
- [Codeforces - How many trees?](http://codeforces.com/problemset/problem/9/D)
- [SPOJ - FUNPROB](http://www.spoj.com/problems/FUNPROB/)
* [LOJ - 1170 - Counting Perfect BST](http://lightoj.com/volume_showproblem.php?problem=1170)
* [UVA - 12887 - The Soldier's Dilemma](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4752)
