---
tags:
  - Translated
e_maxx_link: determinant_gauss
---

# Tính định thức ma trận bằng phương pháp Gauss { #calculating-the-determinant-of-a-matrix-by-gauss }

Bài toán: cho ma trận $A$ kích thước $N \times N$. Hãy tính định thức của nó.

## Thuật toán { #algorithm }

Ta dùng các ý tưởng của [phương pháp Gauss để giải hệ phương trình tuyến tính](linear-system-gauss.md)

Ta thực hiện các bước giống như khi giải hệ phương trình tuyến tính, chỉ bỏ bước chia hàng hiện tại cho $a_{ij}$. Các phép biến đổi này không làm thay đổi giá trị tuyệt đối của định thức ma trận. Tuy nhiên, khi đổi chỗ hai hàng của ma trận, dấu của định thức có thể thay đổi.

<!-- vi:them -->
> **Ghi chú của người dịch:** Mã cài đặt bên dưới vẫn chia hàng hiện tại cho phần tử trụ (pivot), nhưng đã nhân phần tử đó vào `det` trước khi chia, nên kết quả vẫn đúng.
<!-- /vi:them -->

Sau khi áp dụng Gauss lên ma trận, ta thu được một ma trận đường chéo, mà định thức của nó đơn giản là tích các phần tử trên đường chéo. Như đã nói ở trên, dấu được xác định theo số lần đổi chỗ hàng (nếu số lần là lẻ thì phải đảo dấu của định thức). Như vậy, ta có thể dùng thuật toán Gauss để tính định thức ma trận với độ phức tạp $O(N^3)$.

Cần lưu ý rằng nếu tại một bước nào đó ta không tìm được ô khác 0 trong cột hiện tại, thuật toán phải dừng và trả về 0.

## Cài đặt { #implementation }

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

## Bài tập luyện tập { #practice-problems }
* [Codeforces - Wizards and Bets](http://codeforces.com/contest/167/problem/E)
