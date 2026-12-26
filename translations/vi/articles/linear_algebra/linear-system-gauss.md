---
tags:
  - Translated
e_maxx_link: linear_systems_gauss
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/linear_algebra/linear-system-gauss.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Phương pháp # Gauss giải hệ phương trình tuyến tính
Cho hệ phương trình đại số tuyến tính $n$ (SLAE) với ẩn số $m$. Bạn được yêu cầu giải hệ: để xác định xem nó có vô nghiệm hay không, chính xác là một nghiệm hoặc vô số nghiệm. Và trong trường hợp nó có ít nhất một giải pháp, hãy tìm bất kỳ giải pháp nào trong số đó.
Về mặt hình thức, bài toán được phát biểu như sau: giải hệ:
$$\begin{align}
a_{11} x_1 + a_{12} x_2 + &\dots + a_{1m} x_m = b_1 \\
a_{21} x_1 + a_{22} x_2 + &\dots + a_{2m} x_m = b_2\\
&\vdots \\
a_{n1} x_1 + a_{n2} x_2 + &\dots + a_{nm} x_m = b_n
\end{align}$$

trong đó các hệ số $a_{ij}$ (đối với $i$ từ 1 đến $n$, $j$ từ 1 đến $m$) và $b_i$ ($i$ từ 1 đến $n$) đã biết và các biến $x_i$ ($i$ từ 1 đến $m$) là ẩn số.
Vấn đề này cũng có một biểu diễn ma trận đơn giản:
$$Ax = b,$$

trong đó $A$ là ma trận có kích thước $n \times m$ có hệ số $a_{ij}$ và $b$ là vectơ cột có kích thước $n$.
Điều đáng chú ý là phương pháp được trình bày trong bài viết này cũng có thể được sử dụng để giải phương trình modulo bất kỳ số p nào, tức là:
$$\begin{align}
a_{11} x_1 + a_{12} x_2 + &\dots + a_{1m} x_m \equiv b_1 \pmod p \\
a_{21} x_1 + a_{22} x_2 + &\dots + a_{2m} x_m \equiv b_2 \pmod p \\
&\vdots \\
a_{n1} x_1 + a_{n2} x_2 + &\dots + a_{nm} x_m \equiv b_n \pmod p
\end{align}$$

## Gauss
Nói một cách chính xác, phương pháp được mô tả dưới đây nên được gọi là "Gauss-Jordan", hay phép khử Gauss-Jordan, vì nó là một biến thể của phương pháp Gauss, được Jordan mô tả vào năm 1887.
## Tổng quan
Thuật toán là `sequential elimination` của các biến trong mỗi phương trình, cho đến khi mỗi phương trình sẽ chỉ còn một biến duy nhất. Nếu $n = m$, bạn có thể coi nó như việc chuyển đổi ma trận $A$ thành ma trận nhận dạng và giải phương trình trong trường hợp hiển nhiên này, trong đó nghiệm là duy nhất và bằng hệ số $b_i$.
Việc loại bỏ Gaussian dựa trên hai phép biến đổi đơn giản:
* Có thể hoán đổi hai phương trình
* Bất kỳ phương trình nào cũng có thể được thay thế bằng tổ hợp tuyến tính của hàng đó (có hệ số khác 0) và một số hàng khác (có hệ số tùy ý).
Ở bước đầu tiên, thuật toán Gauss-Jordan chia hàng đầu tiên cho $a_{11}$. Sau đó, thuật toán thêm hàng đầu tiên vào các hàng còn lại sao cho các hệ số ở cột đầu tiên đều bằng 0. Để đạt được điều này, ở hàng thứ i, chúng ta phải cộng hàng đầu tiên nhân với $- a_{i1}$. Lưu ý rằng, thao tác này cũng phải được thực hiện trên vectơ $b$. Theo một nghĩa nào đó, nó hoạt động như thể vectơ $b$ là cột thứ $m+1$ của ma trận $A$.
Kết quả là, sau bước đầu tiên, cột đầu tiên của ma trận $A$ sẽ bao gồm $1$ ở hàng đầu tiên và $0$ ở các hàng khác.
Tương tự, chúng tôi thực hiện bước thứ hai của thuật toán, trong đó chúng tôi xem xét cột thứ hai của hàng thứ hai. Đầu tiên, hàng được chia cho $a_{22}$, sau đó được trừ khỏi các hàng khác để tất cả cột thứ hai trở thành $0$ (trừ hàng thứ hai).
Chúng tôi tiếp tục quá trình này cho tất cả các cột của ma trận $A$. Nếu $n = m$ thì $A$ sẽ trở thành ma trận nhận dạng.
## Tìm kiếm phần tử xoay
Đề án được mô tả đã bỏ sót nhiều chi tiết. Ở bước $i$th, nếu $a_{ii}$ bằng 0, chúng tôi không thể áp dụng trực tiếp phương pháp được mô tả. Thay vào đó, trước tiên chúng ta phải `select a pivoting row`: tìm một hàng của ma trận trong đó cột $i$th khác 0, sau đó hoán đổi hai hàng.
Lưu ý rằng, ở đây chúng ta hoán đổi hàng chứ không hoán đổi cột. Bởi vì nếu đổi cột thì khi tìm được lời giải phải nhớ hoán đổi về đúng vị trí. Vì vậy, việc hoán đổi hàng dễ thực hiện hơn nhiều.
Trong nhiều triển khai, khi $a_{ii} \neq 0$, bạn có thể thấy mọi người vẫn hoán đổi hàng $i$th bằng một số hàng xoay vòng, sử dụng một số phương pháp phỏng đoán như chọn hàng xoay vòng có giá trị tuyệt đối tối đa là $a_{ji}$. Heuristic này được sử dụng để giảm phạm vi giá trị của ma trận trong các bước sau. Nếu không có heuristic này, ngay cả đối với các ma trận có kích thước khoảng $20$, lỗi sẽ quá lớn và có thể gây tràn cho các kiểu dữ liệu dấu phẩy động của C++.
## Các trường hợp thoái hóa
Trong trường hợp $m = n$ và hệ thống không suy biến (tức là nó có định thức khác 0 và có nghiệm duy nhất), thuật toán được mô tả ở trên sẽ biến đổi $A$ thành ma trận nhận dạng.
Bây giờ chúng ta xem xét `general case`, trong đó $n$ và $m$ không nhất thiết phải bằng nhau và hệ thống có thể bị suy biến. Trong những trường hợp này, có thể không tìm thấy phần tử xoay trong bước $i$th. Điều này có nghĩa là trên cột $i$th, bắt đầu từ dòng hiện tại, tất cả đều chứa số không. Trong trường hợp này, hoặc không có giá trị nào có thể có của biến $x_i$ (có nghĩa là SLAE không có nghiệm) hoặc $x_i$ là biến độc lập và có thể nhận giá trị tùy ý. Khi triển khai Gauss-Jordan, bạn nên tiếp tục công việc cho các biến tiếp theo và chỉ cần bỏ qua cột $i$th (điều này tương đương với việc loại bỏ cột $i$th của ma trận).
Vì vậy, một số biến trong quá trình này có thể được coi là độc lập. Khi số lượng biến $m$ lớn hơn số phương trình $n$ thì ít nhất sẽ tìm thấy các biến độc lập $m - n$.
Nói chung, nếu bạn tìm thấy ít nhất một biến độc lập, nó có thể nhận bất kỳ giá trị tùy ý nào, trong khi các biến (phụ thuộc) khác được biểu thị thông qua nó.  Điều này có nghĩa là khi chúng ta làm việc trong trường số thực, hệ có khả năng có vô số nghiệm. Nhưng bạn nên nhớ rằng khi có các biến độc lập thì SLAE không thể có nghiệm nào cả. Điều này xảy ra khi các phương trình chưa được xử lý còn lại có ít nhất một số hạng không đổi khác 0. Bạn có thể kiểm tra điều này bằng cách gán số 0 cho tất cả các biến độc lập, tính toán các biến khác, sau đó cắm vào SLAE ban đầu để kiểm tra xem chúng có thỏa mãn hay không.
## Thực hiện
Sau đây là cách triển khai Gauss-Jordan. Việc chọn hàng xoay được thực hiện theo phương pháp phỏng đoán: chọn giá trị lớn nhất trong cột hiện tại.
Đầu vào của hàm `gauss` là ma trận hệ thống $a$. Cột cuối cùng của ma trận này là vector $b$.
Hàm trả về số nghiệm của hệ $(0, 1,\textrm{or } \infty)$. Nếu có ít nhất một giải pháp tồn tại thì giải pháp đó sẽ được trả về trong vectơ $ans$.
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

Ghi chú thực hiện:
* Hàm sử dụng hai con trỏ - cột hiện tại $col$ và hàng hiện tại $row$.
* Đối với mỗi biến $x_i$, giá trị $where(i)$ là dòng trong đó cột này không bằng 0. Vectơ này cần thiết vì một số biến có thể độc lập.
* Trong triển khai này, dòng $i$th hiện tại không được chia cho $a_{ii}$ như mô tả ở trên, vì vậy cuối cùng ma trận không phải là ma trận nhận dạng (mặc dù rõ ràng việc chia dòng $i$th có thể giúp giảm lỗi).
* Sau khi tìm ra lời giải, nó được đưa trở lại ma trận - để kiểm tra xem hệ thống có ít nhất một lời giải hay không. Nếu giải pháp thử nghiệm thành công thì hàm trả về 1 hoặc $\inf$, tùy thuộc vào việc có ít nhất một biến độc lập hay không.
## Độ phức tạp
Bây giờ chúng ta nên ước tính độ phức tạp của thuật toán này. Thuật toán bao gồm các giai đoạn $m$, trong mỗi giai đoạn:
* Tìm kiếm và sắp xếp lại hàng xoay. Việc này cần đến $O(n + m)$ khi sử dụng phương pháp phỏng đoán được đề cập ở trên.
* Nếu tìm thấy phần tử trụ trong cột hiện tại - thì chúng ta phải thêm phương trình này vào tất cả các phương trình khác, việc này sẽ mất thời gian $O(nm)$.
Vì vậy, độ phức tạp cuối cùng của thuật toán là $O(\min (n, m) . nm)$.
Trong trường hợp $n = m$, độ phức tạp chỉ đơn giản là $O(n^3)$.
Lưu ý rằng khi SLAE không nằm trên số thực mà ở dạng modulo hai, thì hệ thống có thể được giải nhanh hơn nhiều, được mô tả dưới đây.
## Tăng tốc thuật toán
Việc triển khai trước đó có thể được tăng tốc lên gấp hai lần bằng cách chia thuật toán thành hai giai đoạn: tiến và lùi:
Giai đoạn * Forward: Tương tự như cách triển khai trước đó, nhưng hàng hiện tại chỉ được thêm vào các hàng sau nó. Kết quả là chúng ta thu được ma trận tam giác thay vì ma trận đường chéo.
* Giai đoạn đảo ngược: Khi ma trận có dạng tam giác, trước tiên chúng ta tính giá trị của biến cuối cùng. Sau đó cắm giá trị này để tìm giá trị của biến tiếp theo. Sau đó cắm hai giá trị này để tìm các biến tiếp theo...
Pha đảo ngược chỉ mất $O(nm)$, nhanh hơn nhiều so với pha thuận. Trong giai đoạn chuyển tiếp, chúng tôi giảm một nửa số lượng thao tác, do đó giảm thời gian chạy triển khai.
## Giải quyết SLAE mô-đun
Để giải SLAE theo một số mô đun, chúng ta vẫn có thể sử dụng thuật toán được mô tả. Tuy nhiên, trong trường hợp mô đun bằng 2, chúng ta có thể thực hiện loại bỏ Gauss-Jordan hiệu quả hơn nhiều bằng cách sử dụng các phép toán theo bit và kiểu dữ liệu bitset C++:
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

Vì chúng tôi sử dụng nén bit nên việc triển khai không chỉ ngắn hơn mà còn nhanh hơn 32 lần.
## A lưu ý nhỏ về các phương pháp phỏng đoán khác nhau khi chọn hàng xoay
Không có quy tắc chung nào cho việc sử dụng phương pháp phỏng đoán nào.
Các phương pháp phỏng đoán được sử dụng trong quá trình triển khai trước đó hoạt động khá tốt trong thực tế. Hóa ra nó cũng đưa ra các câu trả lời gần như giống như "xoay vòng hoàn toàn" - trong đó hàng xoay vòng được tìm kiếm trong số tất cả các phần tử của ma trận con có (từ hàng hiện tại và cột hiện tại).
Tuy nhiên, bạn nên lưu ý rằng cả hai phương pháp phỏng đoán đều phụ thuộc vào mức độ thu nhỏ của phương trình ban đầu. Ví dụ: nếu một trong các phương trình được nhân với $10^6$ thì phương trình này gần như chắc chắn được chọn làm trục trong bước đầu tiên. Điều này có vẻ khá lạ, vì vậy có vẻ hợp lý khi chuyển sang một phương pháp phỏng đoán phức tạp hơn, được gọi là `implicit pivoting`.
Xoay vòng ngầm so sánh các phần tử như thể cả hai dòng đã được chuẩn hóa, sao cho phần tử tối đa sẽ là sự thống nhất. Để thực hiện kỹ thuật này, người ta cần duy trì mức tối đa trong mỗi hàng (hoặc duy trì từng dòng sao cho mức tối đa là thống nhất, nhưng điều này có thể dẫn đến sai số tích lũy tăng lên).
## Cải tiến giải pháp
Mặc dù có nhiều phương pháp phỏng đoán khác nhau, thuật toán Gauss-Jordan vẫn có thể dẫn đến sai số lớn trong các ma trận đặc biệt ngay cả ở kích thước $50 - 100$.
Do đó, giải pháp Gauss-Jordan thu được đôi khi phải được cải thiện bằng cách áp dụng một phương pháp số đơn giản - ví dụ: phương pháp lặp đơn giản.
Do đó, lời giải gồm hai bước: Đầu tiên, áp dụng thuật toán Gauss-Jordan, sau đó áp dụng phương pháp số lấy lời giải ban đầu làm lời giải ở bước đầu tiên.
## Bài tập thực hành
* [Spoj - Tối đa hóa Xor](http://www.spoj.com/problems/XMAX/)
* [Codechef - Hiệp sĩ di chuyển](https://www.codechef.com/SEP12/problems/KNGHTMOV)
* [Lightoj - Tô màu đồ thị](http://lightoj.com/volume_showproblem.php?problem=1279)
* [UVA 12910 - Rắn và Thang](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4775)
* [Hệ thống sưởi trung tâm TIMUS1042](http://acm.timus.ru/problem.aspx?space=1&num=1042)
* [TIMUS1766 Humpty Dumpty](http://acm.timus.ru/problem.aspx?space=1&num=1766)
* [Định luật TIMUS1266 Kirchhoff](http://acm.timus.ru/problem.aspx?space=1&num=1266)
* [Codeforces - Không game không có sự sống](https://codeforces.com/problemset/problem/1411/G)