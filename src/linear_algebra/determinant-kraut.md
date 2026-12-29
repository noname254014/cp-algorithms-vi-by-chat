---
title: Calculating the determinant using Kraut method
tags:
  - Original
---
# Tính định thức bằng phương pháp Kraut trong $O(N^3)$ { #calculating-the-determinant-using-kraut-method-in-on3 }

Bài này mô tả cách tìm định thức của ma trận bằng phương pháp Kraut, chạy trong $O(N^3)$.

<!-- vi:them -->
> **Ghi chú của người dịch:** "Kraut" là cách bản gốc viết tên phương pháp Crout.
<!-- /vi:them -->

Thuật toán Kraut tìm một phân rã của ma trận $A$ dưới dạng $A = L U$, trong đó $L$ là ma trận tam giác dưới và $U$ là ma trận tam giác trên. Không mất tính tổng quát, ta có thể giả sử mọi phần tử trên đường chéo của $L$ đều bằng 1. Khi đã biết hai ma trận này, việc tính định thức của $A$ rất dễ: nó bằng tích tất cả các phần tử trên đường chéo chính của ma trận $U$.

Có một định lý nói rằng mọi ma trận khả nghịch đều có phân rã LU, và phân rã đó là duy nhất, khi và chỉ khi tất cả các định thức con chính của nó đều khác 0. Ta chỉ xét phân rã mà đường chéo của ma trận $L$ gồm toàn số 1.

<!-- vi:them -->
> **Ghi chú của người dịch:** Phát biểu chính xác là: ma trận khả nghịch có phân rã LU như vậy (và duy nhất) khi và chỉ khi mọi định thức con chính *dẫn đầu* (leading principal minor, lấy ở góc trên bên trái, cấp từ 1 đến $N$) đều khác 0. Không cần mọi định thức con chính khác 0.
<!-- /vi:them -->

Gọi $A$ là ma trận và $N$ là kích thước của nó. Ta tìm các phần tử của hai ma trận $L$ và $U$ theo các bước sau:

 1. Đặt $L_{i i} = 1$ với $i = 1, 2, ..., N$.
 2. Với mỗi $j = 1, 2, ..., N$, thực hiện:
      - Với $i = 1, 2, ..., j$, tìm các giá trị
        
        \[U_{ij} = A_{ij} - \sum_{k=1}^{i-1} L_{ik} \cdot U_{kj}\]
 
      - Tiếp theo, với $i = j+1, j+2, ..., N$, tìm các giá trị
 
        \[L_{ij} = \frac{1}{U_{jj}} \left(A_{ij} - \sum_{k=1}^{j-1} L_{ik} \cdot U_{kj} \right).\]

## Cài đặt { #implementation }

<!-- vi:them -->
> **Ghi chú của người dịch:** So với mô tả ở trên, mã bên dưới còn đổi chỗ hàng để chọn phần tử trụ (có chuẩn hóa theo tỉ lệ) và đổi dấu tương ứng. Lưu ý: bước kiểm tra hàng toàn số 0 ở đầu hàm dùng `> 0`, nên một hàng không có số dương nào cũng bị coi là hàng 0. Ví dụ, với ma trận `[[-1]]` hàm trả về 0 thay vì -1. Điều kiện đúng phải là `!= 0`.
<!-- /vi:them -->

```java
static BigInteger det (BigDecimal a [][], int n) {
	try {

	for (int i=0; i<n; i++) {
		boolean nonzero = false;
		for (int j=0; j<n; j++)
			if (a[i][j].compareTo (new BigDecimal (BigInteger.ZERO)) > 0)
				nonzero = true;
		if (!nonzero)
			return BigInteger.ZERO;
	}

	BigDecimal scaling [] = new BigDecimal [n];
	for (int i=0; i<n; i++) {
		BigDecimal big = new BigDecimal (BigInteger.ZERO);
		for (int j=0; j<n; j++)
			if (a[i][j].abs().compareTo (big) > 0)
				big = a[i][j].abs();
		scaling[i] = (new BigDecimal (BigInteger.ONE)) .divide
			(big, 100, BigDecimal.ROUND_HALF_EVEN);
	}

	int sign = 1;

	for (int j=0; j<n; j++) {
		for (int i=0; i<j; i++) {
			BigDecimal sum = a[i][j];
			for (int k=0; k<i; k++)
				sum = sum.subtract (a[i][k].multiply (a[k][j]));
			a[i][j] = sum;
		}

		BigDecimal big = new BigDecimal (BigInteger.ZERO);
		int imax = -1;
		for (int i=j; i<n; i++) {
			BigDecimal sum = a[i][j];
			for (int k=0; k<j; k++)
				sum = sum.subtract (a[i][k].multiply (a[k][j]));
			a[i][j] = sum;
			BigDecimal cur = sum.abs();
			cur = cur.multiply (scaling[i]);
			if (cur.compareTo (big) >= 0) {
				big = cur;
				imax = i;
			}
		}

		if (j != imax) {
			for (int k=0; k<n; k++) {
				BigDecimal t = a[j][k];
				a[j][k] = a[imax][k];
				a[imax][k] = t;
			}

			BigDecimal t = scaling[imax];
			scaling[imax] = scaling[j];
			scaling[j] = t;

			sign = -sign;
		}

		if (j != n-1)
			for (int i=j+1; i<n; i++)
				a[i][j] = a[i][j].divide
					(a[j][j], 100, BigDecimal.ROUND_HALF_EVEN);

	}

	BigDecimal result = new BigDecimal (1);
	if (sign == -1)
		result = result.negate();
	for (int i=0; i<n; i++)
		result = result.multiply (a[i][i]);

	return result.divide
		(BigDecimal.valueOf(1), 0, BigDecimal.ROUND_HALF_EVEN).toBigInteger();
	}
	catch (Exception e) {
		return BigInteger.ZERO;
	}
}
```
