---
tags:
  - Translated
e_maxx_link: linear_systems_gauss
---

# Phương pháp Gauss giải hệ phương trình tuyến tính { #gauss-method-for-solving-system-of-linear-equations }

Cho một hệ $n$ phương trình đại số tuyến tính (SLAE) với $m$ ẩn. Yêu cầu giải hệ: xác định xem hệ vô nghiệm, có đúng một nghiệm hay có vô số nghiệm. Trong trường hợp hệ có ít nhất một nghiệm thì tìm một nghiệm bất kỳ.

Phát biểu một cách hình thức, bài toán là giải hệ:

$$\begin{align}
a_{11} x_1 + a_{12} x_2 + &\dots + a_{1m} x_m = b_1 \\
a_{21} x_1 + a_{22} x_2 + &\dots + a_{2m} x_m = b_2\\
&\vdots \\
a_{n1} x_1 + a_{n2} x_2 + &\dots + a_{nm} x_m = b_n
\end{align}$$

trong đó các hệ số $a_{ij}$ (với $i$ từ 1 đến $n$, $j$ từ 1 đến $m$) và $b_i$ ($i$ từ 1 đến $n$) đã biết, còn các biến $x_i$ ($i$ từ 1 đến $m$) là ẩn.

Bài toán này cũng có dạng biểu diễn ma trận đơn giản:

$$Ax = b,$$

trong đó $A$ là ma trận kích thước $n \times m$ gồm các hệ số $a_{ij}$, còn $b$ là vectơ cột kích thước $n$.

Đáng chú ý là phương pháp trình bày trong bài này cũng có thể dùng để giải hệ theo modulo một số p bất kỳ, tức là:

$$\begin{align}
a_{11} x_1 + a_{12} x_2 + &\dots + a_{1m} x_m \equiv b_1 \pmod p \\
a_{21} x_1 + a_{22} x_2 + &\dots + a_{2m} x_m \equiv b_2 \pmod p \\
&\vdots \\
a_{n1} x_1 + a_{n2} x_2 + &\dots + a_{nm} x_m \equiv b_n \pmod p
\end{align}$$

<!-- vi:them -->
> **Ghi chú của người dịch:** Thuật toán cần chia cho phần tử trụ (khi theo modulo là nhân với nghịch đảo modulo), nên cách làm này chỉ áp dụng trực tiếp khi $p$ là số nguyên tố. Với $p$ bất kỳ, phần tử trụ khác 0 có thể không có nghịch đảo.
<!-- /vi:them -->

## Gauss { #gauss }

Nói một cách chặt chẽ, phương pháp mô tả dưới đây phải được gọi là "Gauss-Jordan", hay phép khử Gauss-Jordan, vì nó là một biến thể của phương pháp Gauss do Jordan mô tả vào năm 1887.

## Tổng quan { #overview }

Thuật toán là việc khử tuần tự (`sequential elimination`) các biến trong từng phương trình, cho đến khi mỗi phương trình chỉ còn lại một biến. Nếu $n = m$, có thể hình dung nó là việc biến đổi ma trận $A$ thành ma trận đơn vị rồi giải hệ trong trường hợp hiển nhiên này, khi nghiệm là duy nhất và bằng hệ số $b_i$.

Phép khử Gauss dựa trên hai phép biến đổi đơn giản:

* Có thể đổi chỗ hai phương trình cho nhau.
* Một phương trình bất kỳ có thể được thay bằng một tổ hợp tuyến tính của chính hàng đó (với hệ số khác 0) và một số hàng khác (với hệ số tùy ý).

Ở bước đầu tiên, thuật toán Gauss-Jordan chia hàng đầu tiên cho $a_{11}$. Sau đó, thuật toán cộng hàng đầu tiên vào các hàng còn lại sao cho các hệ số ở cột đầu tiên của những hàng đó đều bằng 0. Để làm vậy, với hàng thứ i, ta phải cộng vào nó hàng đầu tiên nhân với $- a_{i1}$. Lưu ý rằng phép biến đổi này cũng phải được thực hiện trên vectơ $b$. Theo một nghĩa nào đó, vectơ $b$ đóng vai trò như cột thứ $m+1$ của ma trận $A$.

Kết quả là sau bước đầu tiên, cột đầu tiên của ma trận $A$ sẽ gồm số $1$ ở hàng đầu tiên và $0$ ở các hàng khác.

Tương tự, ta thực hiện bước thứ hai của thuật toán, trong đó xét cột thứ hai của hàng thứ hai. Đầu tiên, chia hàng này cho $a_{22}$, rồi trừ nó khỏi các hàng khác sao cho toàn bộ cột thứ hai bằng $0$ (trừ hàng thứ hai).

Ta tiếp tục quá trình này với mọi cột của ma trận $A$. Nếu $n = m$ thì $A$ trở thành ma trận đơn vị.

## Tìm phần tử trụ { #search-for-the-pivoting-element }

Sơ đồ vừa mô tả bỏ qua nhiều chi tiết. Ở bước thứ $i$, nếu $a_{ii}$ bằng 0 thì ta không thể áp dụng trực tiếp phương pháp trên. Thay vào đó, trước hết ta phải chọn một hàng trụ (`select a pivoting row`): tìm một hàng của ma trận có phần tử ở cột thứ $i$ khác 0, rồi đổi chỗ hai hàng.

<!-- vi:them -->
> **Ghi chú của người dịch:** Hàng này phải được chọn trong số các hàng chưa dùng làm hàng trụ (từ hàng hiện tại trở xuống). Nếu đổi với một hàng đã xử lý thì kết quả của các bước trước bị phá hỏng.
<!-- /vi:them -->

Lưu ý rằng ở đây ta đổi chỗ các hàng chứ không đổi chỗ các cột. Lý do là nếu đổi chỗ cột thì khi tìm được nghiệm, ta phải nhớ đổi chúng về đúng vị trí. Vì vậy, đổi chỗ hàng dễ thực hiện hơn nhiều.

Trong nhiều bản cài đặt, khi $a_{ii} \neq 0$, ta vẫn thấy người ta đổi chỗ hàng thứ $i$ với một hàng trụ nào đó, theo một heuristic chẳng hạn như chọn hàng trụ có giá trị tuyệt đối của $a_{ji}$ lớn nhất. Heuristic này được dùng để thu hẹp miền giá trị của ma trận ở các bước sau. Không có nó, ngay cả với ma trận kích thước khoảng $20$, sai số cũng sẽ quá lớn và có thể gây tràn số đối với các kiểu dữ liệu dấu phẩy động của C++.

## Các trường hợp suy biến { #degenerate-cases }

Trong trường hợp $m = n$ và hệ không suy biến (tức là có định thức khác 0 và có nghiệm duy nhất), thuật toán mô tả ở trên sẽ biến $A$ thành ma trận đơn vị.

Bây giờ ta xét trường hợp tổng quát (`general case`), khi $n$ và $m$ không nhất thiết bằng nhau và hệ có thể suy biến. Trong các trường hợp này, có thể không tìm được phần tử trụ ở bước thứ $i$. Điều đó nghĩa là ở cột thứ $i$, tính từ hàng hiện tại trở xuống, mọi phần tử đều bằng 0. Khi đó, hoặc không có giá trị nào cho biến $x_i$ (tức là SLAE vô nghiệm), hoặc $x_i$ là một biến độc lập (biến tự do) và có thể nhận giá trị tùy ý. Khi cài đặt Gauss-Jordan, ta cần tiếp tục xử lý các biến sau đó và chỉ bỏ qua cột thứ $i$ (tương đương với việc xóa cột thứ $i$ khỏi ma trận).

Như vậy, trong quá trình thực hiện có thể phát hiện một số biến là biến tự do. Khi số biến $m$ lớn hơn số phương trình $n$ thì sẽ tìm được ít nhất $m - n$ biến tự do.

Nói chung, nếu tìm được ít nhất một biến tự do thì biến đó có thể nhận giá trị tùy ý, còn các biến khác (biến phụ thuộc) được biểu diễn qua nó. Điều này nghĩa là khi làm việc trên trường số thực, hệ có khả năng có vô số nghiệm. Nhưng cần nhớ rằng khi có biến tự do, SLAE vẫn có thể hoàn toàn vô nghiệm. Điều này xảy ra khi trong số các phương trình còn lại chưa được xử lý có ít nhất một phương trình có vế phải khác 0. Ta có thể kiểm tra bằng cách gán 0 cho mọi biến tự do, tính các biến còn lại, rồi thay vào SLAE ban đầu xem chúng có thỏa mãn hay không.

## Cài đặt { #implementation }

Dưới đây là một bản cài đặt của Gauss-Jordan. Hàng trụ được chọn theo heuristic: chọn giá trị lớn nhất (theo trị tuyệt đối) trong cột hiện tại.

Đầu vào của hàm `gauss` là ma trận của hệ $a$. Cột cuối của ma trận này là vectơ $b$.

Hàm trả về số nghiệm của hệ $(0, 1,\textrm{hoặc } \infty)$. Nếu tồn tại ít nhất một nghiệm thì nghiệm đó được trả về trong vectơ $ans$.

```{.cpp file=gauss}
const double EPS = 1e-9;
const int INF = 2; // it doesn't actually have to be infinity or a big number

int gauss (vector < vector<double> > a, vector<double> & ans) {
	int n = (int) a.size();
	int m = (int) a[0].size() - 1;

	vector<int> where (m, -1);
	for (int col=0, row=0; col<m && row<n; ++col) {
		int sel = row;
		for (int i=row; i<n; ++i)
			if (abs (a[i][col]) > abs (a[sel][col]))
				sel = i;
		if (abs (a[sel][col]) < EPS)
			continue;
		for (int i=col; i<=m; ++i)
			swap (a[sel][i], a[row][i]);
		where[col] = row;

		for (int i=0; i<n; ++i)
			if (i != row) {
				double c = a[i][col] / a[row][col];
				for (int j=col; j<=m; ++j)
					a[i][j] -= a[row][j] * c;
			}
		++row;
	}

	ans.assign (m, 0);
	for (int i=0; i<m; ++i)
		if (where[i] != -1)
			ans[i] = a[where[i]][m] / a[where[i]][i];
	for (int i=0; i<n; ++i) {
		double sum = 0;
		for (int j=0; j<m; ++j)
			sum += ans[j] * a[i][j];
		if (abs (sum - a[i][m]) > EPS)
			return 0;
	}

	for (int i=0; i<m; ++i)
		if (where[i] == -1)
			return INF;
	return 1;
}
```

Ghi chú cài đặt:

* Hàm dùng hai con trỏ: cột hiện tại $col$ và hàng hiện tại $row$.
* Với mỗi biến $x_i$, giá trị $where(i)$ là hàng mà tại đó cột này khác 0. Vectơ này cần thiết vì một số biến có thể là biến tự do.
* Trong bản cài đặt này, hàng thứ $i$ hiện tại không được chia cho $a_{ii}$ như mô tả ở trên, nên cuối cùng ma trận không phải là ma trận đơn vị (dù có vẻ việc chia hàng thứ $i$ có thể giúp giảm sai số).
* Sau khi tìm được một nghiệm, nghiệm này được thay ngược vào ma trận để kiểm tra xem hệ có ít nhất một nghiệm hay không. Nếu nghiệm thử thỏa mãn thì hàm trả về 1 hoặc $\inf$, tùy theo việc có ít nhất một biến tự do hay không.

## Độ phức tạp { #complexity }

Bây giờ ta ước lượng độ phức tạp của thuật toán. Thuật toán gồm $m$ giai đoạn, trong mỗi giai đoạn:

* Tìm và hoán đổi hàng trụ. Với heuristic nêu trên, việc này tốn $O(n + m)$.
* Nếu tìm được phần tử trụ ở cột hiện tại thì ta phải cộng phương trình này vào mọi phương trình khác, tốn thời gian $O(nm)$.

Vậy độ phức tạp cuối cùng của thuật toán là $O(\min (n, m) . nm)$.
Trong trường hợp $n = m$, độ phức tạp đơn giản là $O(n^3)$.

Lưu ý rằng khi SLAE không xét trên số thực mà theo modulo 2 thì có thể giải hệ nhanh hơn nhiều, được mô tả ở phần sau.

## Tăng tốc thuật toán { #acceleration-of-the-algorithm }

Có thể tăng tốc bản cài đặt trên lên gấp đôi bằng cách chia thuật toán thành hai pha: pha thuận và pha ngược.

* Pha thuận: tương tự bản cài đặt trên, nhưng hàng hiện tại chỉ được cộng vào các hàng phía sau nó. Kết quả là ta thu được ma trận tam giác thay vì ma trận đường chéo.
* Pha ngược: khi ma trận đã ở dạng tam giác, trước hết ta tính giá trị của biến cuối cùng. Sau đó thế giá trị này vào để tìm giá trị của biến kế tiếp. Rồi thế hai giá trị đó vào để tìm các biến tiếp theo...

Pha ngược chỉ tốn $O(nm)$, nhanh hơn nhiều so với pha thuận. Ở pha thuận, ta giảm được một nửa số phép toán, nhờ đó giảm thời gian chạy của bản cài đặt.

## Giải SLAE theo modulo { #solving-modular-slae }

Để giải SLAE theo một modulo nào đó, ta vẫn có thể dùng thuật toán đã mô tả. Tuy nhiên, khi modulo bằng 2, ta có thể thực hiện phép khử Gauss-Jordan hiệu quả hơn nhiều bằng các phép toán trên bit và kiểu dữ liệu bitset của C++:

```cpp
int gauss (vector < bitset<N> > a, int n, int m, bitset<N> & ans) {
	vector<int> where (m, -1);
	for (int col=0, row=0; col<m && row<n; ++col) {
		for (int i=row; i<n; ++i)
			if (a[i][col]) {
				swap (a[i], a[row]);
				break;
			}
		if (! a[row][col])
			continue;
		where[col] = row;

		for (int i=0; i<n; ++i)
			if (i != row && a[i][col])
				a[i] ^= a[row];
		++row;
	}
        // The rest of implementation is the same as above
}
```

Nhờ nén bit, bản cài đặt không chỉ ngắn hơn mà còn nhanh hơn 32 lần.

## Đôi lời về các heuristic chọn hàng trụ khác nhau { #a-little-note-about-different-heuristics-of-choosing-pivoting-row }

Không có quy tắc chung nào về việc nên dùng heuristic nào.

Heuristic dùng trong bản cài đặt trên hoạt động khá tốt trong thực tế. Hóa ra nó cũng cho đáp số gần như giống với "full pivoting" (chọn trụ toàn phần), trong đó hàng trụ được tìm trong mọi phần tử của toàn bộ ma trận con (tính từ hàng hiện tại và cột hiện tại).

Tuy nhiên, cần lưu ý rằng cả hai heuristic đều phụ thuộc vào việc các phương trình ban đầu được nhân tỉ lệ ra sao. Ví dụ, nếu một phương trình được nhân với $10^6$ thì gần như chắc chắn phương trình đó sẽ được chọn làm trụ ở bước đầu tiên. Điều này có vẻ khá kỳ lạ, nên việc chuyển sang một heuristic phức tạp hơn, gọi là chọn trụ ẩn (`implicit pivoting`), là hợp lý.

Chọn trụ ẩn so sánh các phần tử như thể cả hai hàng đã được chuẩn hóa sao cho phần tử lớn nhất bằng 1. Để cài đặt kỹ thuật này, ta cần duy trì giá trị lớn nhất của mỗi hàng (hoặc duy trì mỗi hàng sao cho giá trị lớn nhất bằng 1, nhưng cách này có thể làm sai số tích lũy tăng lên).

## Cải thiện nghiệm { #improve-the-solution }

Dù dùng nhiều heuristic, thuật toán Gauss-Jordan vẫn có thể gây sai số lớn đối với một số ma trận đặc biệt, ngay cả khi kích thước chỉ khoảng $50 - 100$.

Vì vậy, đôi khi phải cải thiện nghiệm Gauss-Jordan thu được bằng cách áp dụng một phương pháp số đơn giản, ví dụ phương pháp lặp đơn.

Như vậy, việc giải trở thành hai bước: trước tiên áp dụng thuật toán Gauss-Jordan, sau đó dùng một phương pháp số lấy nghiệm ở bước một làm nghiệm ban đầu.

## Bài tập luyện tập { #practice-problems }
* [Spoj - Xor Maximization](http://www.spoj.com/problems/XMAX/)
* [Codechef - Knight Moving](https://www.codechef.com/SEP12/problems/KNGHTMOV)
* [Lightoj - Graph Coloring](http://lightoj.com/volume_showproblem.php?problem=1279)
* [UVA 12910 - Snakes and Ladders](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4775)
* [TIMUS1042 Central Heating](http://acm.timus.ru/problem.aspx?space=1&num=1042)
* [TIMUS1766 Humpty Dumpty](http://acm.timus.ru/problem.aspx?space=1&num=1766)
* [TIMUS1266 Kirchhoff's Law](http://acm.timus.ru/problem.aspx?space=1&num=1266)
* [Codeforces - No game no life](https://codeforces.com/problemset/problem/1411/G)
