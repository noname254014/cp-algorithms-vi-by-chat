---
tags:
  - Translated
e_maxx_link: determinant_gauss
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/linear_algebra/determinant-gauss.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tính định thức của ma trận bằng Gauss
Bài toán: Cho ma trận $A$ có kích thước $N \times N$. Tính định thức của nó.
Thuật toán ## 
Chúng tôi sử dụng ý tưởng của [Phương pháp Gauss để giải hệ phương trình tuyến tính](linear-system-gauss.md)
Chúng ta sẽ thực hiện các bước tương tự như khi giải hệ phương trình tuyến tính, chỉ loại trừ việc chia đường thẳng hiện tại cho $a_{ij}$. Các thao tác này sẽ không làm thay đổi giá trị tuyệt đối của định thức của ma trận. Tuy nhiên, khi chúng ta đổi chỗ hai dòng của ma trận, dấu của định thức có thể thay đổi.
Sau khi áp dụng Gauss vào ma trận, chúng ta nhận được một ma trận đường chéo, định thức của nó chính là tích của các phần tử trên đường chéo. Dấu, như đã đề cập trước đó, có thể được xác định bằng số hàng hoán đổi (nếu lẻ thì dấu của định thức phải đảo ngược). Như vậy, chúng ta có thể sử dụng thuật toán Gauss để tính định thức của ma trận có độ phức tạp $O(N^3)$.
Cần lưu ý rằng nếu tại một thời điểm nào đó, chúng ta không tìm thấy ô khác 0 trong cột hiện tại thì thuật toán sẽ dừng và trả về 0.
## Thực hiện
```cpp
const double EPS = 1E-9;
int n;
vector < vector<double> > a (n, vector<double> (n));

double det = 1;
for (int i=0; i<n; ++i) {
	int k = i;
	for (int j=i+1; j<n; ++j)
		if (abs (a[j][i]) > abs (a[k][i]))
			k = j;
	if (abs (a[k][i]) < EPS) {
		det = 0;
		break;
	}
	swap (a[i], a[k]);
	if (i != k)
		det = -det;
	det *= a[i][i];
	for (int j=i+1; j<n; ++j)
		a[i][j] /= a[i][i];
	for (int j=0; j<n; ++j)
		if (j != i && abs (a[j][i]) > EPS)
			for (int k=i+1; k<n; ++k)
				a[j][k] -= a[i][k] * a[j][i];
}

cout << det;
```

## Bài tập thực hành
* [Codeforces - Pháp sư và Cược](http://codeforces.com/contest/167/problem/E)