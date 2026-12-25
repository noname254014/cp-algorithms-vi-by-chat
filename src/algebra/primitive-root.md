---
tags:
  - Translated
e_maxx_link: primitive_root
---

# Căn nguyên thủy { #primitive-root }

## Định nghĩa { #definition }

Trong số học modulo, một số $g$ được gọi là *căn nguyên thủy modulo n* (primitive root modulo n) nếu mọi số nguyên tố cùng nhau với $n$ đều đồng dư với một lũy thừa của $g$ theo modulo $n$. Về mặt toán học, $g$ là *căn nguyên thủy modulo n* khi và chỉ khi với mọi số nguyên $a$ thỏa mãn $\gcd(a, n) = 1$, tồn tại một số nguyên $k$ sao cho:

$g^k \equiv a \pmod n$.

Khi đó $k$ được gọi là *chỉ số* (index) hay *logarit rời rạc* (discrete logarithm) của $a$ cơ số $g$ modulo $n$. $g$ còn được gọi là *phần tử sinh* (generator) của nhóm nhân các số nguyên modulo $n$.

Đặc biệt, trong trường hợp $n$ là số nguyên tố, các lũy thừa của căn nguyên thủy quét qua toàn bộ các số từ $1$ đến $n-1$.

## Điều kiện tồn tại { #existence }

Căn nguyên thủy modulo $n$ tồn tại khi và chỉ khi:

* $n$ bằng 1, 2, 4, hoặc
* $n$ là lũy thừa của một số nguyên tố lẻ $(n = p^k)$, hoặc
* $n$ bằng hai lần lũy thừa của một số nguyên tố lẻ $(n = 2 \cdot p^k)$.

Định lý này được Gauss chứng minh năm 1801.

## Mối liên hệ với hàm Euler { #relation-with-the-euler-function }

Giả sử $g$ là một căn nguyên thủy modulo $n$. Khi đó ta có thể chứng minh số nguyên dương $k$ nhỏ nhất thỏa mãn $g^k \equiv 1 \pmod n$ bằng $\phi (n)$. Hơn nữa, chiều ngược lại cũng đúng, và tính chất này sẽ được dùng trong bài viết để tìm một căn nguyên thủy.

Ngoài ra, số lượng căn nguyên thủy modulo $n$, nếu có tồn tại, bằng $\phi (\phi (n) )$.

## Thuật toán tìm căn nguyên thủy { #algorithm-for-finding-a-primitive-root }

Thuật toán trực tiếp là xét tất cả các số trong đoạn $[1, n-1]$, rồi kiểm tra từng số có phải căn nguyên thủy hay không bằng cách tính mọi lũy thừa của nó xem chúng có đôi một khác nhau hết hay không. Thuật toán này có độ phức tạp $O(g \cdot n)$, quá chậm. Trong mục này, ta đề xuất một thuật toán nhanh hơn dựa trên một số định lý quen thuộc.

Từ mục trước, ta biết rằng nếu số $k$ nhỏ nhất sao cho $g^k \equiv 1 \pmod n$ là $\phi (n)$, thì $g$ là căn nguyên thủy. Vì với mọi số $a$ nguyên tố cùng nhau với $n$, định lý Euler cho ta $a ^ { \phi (n) } \equiv 1 \pmod n$, nên để kiểm tra $g$ có phải căn nguyên thủy hay không, ta chỉ cần kiểm tra với mọi $d$ nhỏ hơn $\phi (n)$ rằng $g^d \not \equiv 1 \pmod n$. Tuy nhiên, thuật toán này vẫn còn quá chậm.

Theo định lý Lagrange, ta biết bậc nhân (chỉ số của 1) của mọi số theo modulo $n$ phải là ước của $\phi (n)$. Do đó, chỉ cần kiểm tra với mọi ước thực sự $d \mid \phi (n)$ rằng $g^d \not \equiv 1 \pmod n$. Thuật toán này đã nhanh hơn nhiều, nhưng ta vẫn có thể làm tốt hơn nữa.

Phân tích thừa số nguyên tố $\phi (n) = p_1 ^ {a_1} \cdots p_s ^ {a_s}$. Ta chứng minh rằng trong thuật toán trước, chỉ cần xét các giá trị $d$ có dạng $\frac { \phi (n) } {p_j}$. Thật vậy, giả sử $d$ là một ước thực sự bất kỳ của $\phi (n)$. Khi đó hiển nhiên tồn tại $j$ sao cho $d \mid \frac { \phi (n) } {p_j}$, tức là $d \cdot k = \frac { \phi (n) } {p_j}$. Tuy nhiên, nếu $g^d \equiv 1 \pmod n$, ta sẽ có:

$g ^ { \frac { \phi (n)} {p_j} } \equiv g ^ {d \cdot k} \equiv (g^d) ^k \equiv 1^k \equiv 1 \pmod n$.

nghĩa là trong số các giá trị dạng $\frac {\phi (n)} {p_i}$, sẽ có ít nhất một giá trị không thỏa mãn điều kiện.

Bây giờ ta có một thuật toán hoàn chỉnh để tìm căn nguyên thủy:

* Trước tiên, tính $\phi (n)$ và phân tích nó ra thừa số nguyên tố.
* Sau đó duyệt qua tất cả các số $g \in [1, n]$, và với mỗi số, để kiểm tra xem nó có phải căn nguyên thủy hay không, ta làm như sau:

    * Tính tất cả các giá trị $g ^ { \frac {\phi (n)} {p_i}} \pmod n$.
    * Nếu tất cả các giá trị tính được đều khác $1$, thì $g$ là một căn nguyên thủy.

    Thời gian chạy của thuật toán là $O(Ans \cdot \log \phi (n) \cdot \log n)$ (giả sử $\phi (n)$ có $\log \phi (n)$ ước).

<!-- vi:them -->
> **Ghi chú của người dịch:** Khi $n$ không phải số nguyên tố, cần kiểm tra thêm điều kiện $\gcd(g, n) = 1$ (đồng thời giả sử $n$ thuộc các dạng tồn tại căn nguyên thủy ở mục trên). Nếu bỏ qua điều kiện $\gcd(g, n) = 1$, chẳng hạn với $n = 6$ ($\phi(6) = 2$), số $g = 2$ vẫn cho $2^{\phi(6)/2} \equiv 2 \not\equiv 1 \pmod 6$ dù $2$ không nguyên tố cùng nhau với $6$ và không phải căn nguyên thủy modulo $6$.
<!-- /vi:them -->

Shoup (1990, 1992) đã chứng minh rằng, dưới [giả thuyết Riemann mở rộng](http://en.wikipedia.org/wiki/Generalized_Riemann_hypothesis), $g$ có bậc $O(\log^6 p)$.

## Cài đặt { #implementation }

Đoạn mã sau giả sử modulo `p` là một số nguyên tố. Để nó hoạt động với giá trị `p` bất kỳ, ta phải bổ sung bước tính $\phi (p)$.

```cpp
int powmod (int a, int b, int p) {
	int res = 1;
	while (b)
		if (b & 1)
			res = int (res * 1ll * a % p),  --b;
		else
			a = int (a * 1ll * a % p),  b >>= 1;
	return res;
}
 
int generator (int p) {
	vector<int> fact;
	int phi = p-1,  n = phi;
	for (int i=2; i*i<=n; ++i)
		if (n % i == 0) {
			fact.push_back (i);
			while (n % i == 0)
				n /= i;
		}
	if (n > 1)
		fact.push_back (n);
 
	for (int res=2; res<=p; ++res) {
		bool ok = true;
		for (size_t i=0; i<fact.size() && ok; ++i)
			ok &= powmod (res, phi / fact[i], p) != 1;
		if (ok)  return res;
	}
	return -1;
}
```
