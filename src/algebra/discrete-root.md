---
tags:
  - Translated
e_maxx_link: discrete_root
---

# Căn rời rạc { #discrete-root }

Bài toán tìm căn rời rạc (discrete root) được định nghĩa như sau. Cho số nguyên tố $n$ và hai số nguyên $a$ và $k$, tìm tất cả các số $x$ sao cho:

$x^k \equiv a \pmod n$

## Thuật toán { #the-algorithm }

Ta sẽ giải bài toán này bằng cách đưa nó về [bài toán logarit rời rạc](discrete-log.md).

Áp dụng khái niệm [căn nguyên thủy](primitive-root.md) modulo $n$. Gọi $g$ là một căn nguyên thủy modulo $n$. Lưu ý rằng vì $n$ là số nguyên tố, căn nguyên thủy chắc chắn tồn tại và có thể tìm được trong thời gian $O(Ans \cdot \log \phi (n) \cdot \log n) = O(Ans \cdot \log^2 n)$ cộng với thời gian phân tích thừa số nguyên tố của $\phi (n)$.

Ta có thể dễ dàng loại bỏ trường hợp $a = 0$. Trong trường hợp này, hiển nhiên chỉ có duy nhất một nghiệm: $x = 0$.

Vì biết $n$ là số nguyên tố và mọi số từ 1 đến $n-1$ đều biểu diễn được dưới dạng một lũy thừa của căn nguyên thủy, ta có thể viết lại bài toán căn rời rạc như sau:

$(g^y)^k \equiv a \pmod n$

trong đó

$x \equiv g^y \pmod n$

Điều này có thể viết lại thành

$(g^k)^y \equiv a \pmod n$

Lúc này ta chỉ còn một ẩn $y$, và đây là bài toán logarit rời rạc. Nghiệm có thể tìm được bằng thuật toán baby-step giant-step của Shanks trong thời gian $O(\sqrt {n} \log n)$ (hoặc ta có thể xác nhận bài toán vô nghiệm).

Sau khi tìm được một nghiệm $y_0$, một nghiệm của bài toán căn rời rạc sẽ là $x_0 = g^{y_0} \pmod n$.

## Tìm tất cả các nghiệm từ một nghiệm đã biết { #finding-all-solutions-from-one-known-solution }

Để giải trọn vẹn bài toán, ta cần tìm tất cả các nghiệm khi đã biết một nghiệm $x_0 = g^{y_0} \pmod n$.

Nhớ lại rằng căn nguyên thủy luôn có bậc bằng $\phi (n)$, tức là số mũ dương nhỏ nhất của $g$ cho kết quả 1 là $\phi (n)$. Do đó, nếu ta cộng thêm bội của $\phi (n)$ vào số mũ, giá trị vẫn không đổi:

$x^k \equiv g^{ y_0 \cdot k + l \cdot \phi (n)} \equiv a \pmod n \forall l \in Z$

Vì vậy, mọi nghiệm đều có dạng:

$x = g^{y_0 + \frac {l \cdot \phi (n)}{k}} \pmod n \forall l \in Z$.

trong đó $l$ được chọn sao cho phân số trên phải là số nguyên. Để điều này đúng, tử số phải chia hết cho bội chung nhỏ nhất của $\phi (n)$ và $k$. Nhớ lại công thức bội chung nhỏ nhất của hai số $lcm(a, b) = \frac{a \cdot b}{gcd(a, b)}$; ta sẽ thu được

$x = g^{y_0 + i \frac {\phi (n)}{gcd(k, \phi (n))}} \pmod n \forall i \in Z$.

Đây là công thức cuối cùng cho tất cả các nghiệm của bài toán căn rời rạc.

## Cài đặt { #implementation }

Dưới đây là cài đặt đầy đủ, bao gồm các thủ tục tìm căn nguyên thủy, tính logarit rời rạc, và tìm rồi in ra tất cả các nghiệm.

```cpp
int gcd(int a, int b) {
	return a ? gcd(b % a, a) : b;
}
 
int powmod(int a, int b, int p) {
	int res = 1;
	while (b > 0) {
		if (b & 1) {
			res = res * a % p;
		}
		a = a * a % p;
		b >>= 1;
	}
	return res;
}
 
// Tìm căn nguyên thủy modulo p
int generator(int p) {
	vector<int> fact;
	int phi = p-1, n = phi;
	for (int i = 2; i * i <= n; ++i) {
		if (n % i == 0) {
			fact.push_back(i);
			while (n % i == 0)
				n /= i;
		}
	}
	if (n > 1)
		fact.push_back(n);
 
	for (int res = 2; res <= p; ++res) {
		bool ok = true;
		for (int factor : fact) {
			if (powmod(res, phi / factor, p) == 1) {
				ok = false;
				break;
			}
		}
		if (ok) return res;
	}
	return -1;
}
 
// Chương trình tìm tất cả các số x sao cho x^k = a (mod n)
int main() {
	int n, k, a;
	scanf("%d %d %d", &n, &k, &a);
	if (a == 0) {
		puts("1\n0");
		return 0;
	}
 
	int g = generator(n);
 
	// Thuật toán logarit rời rạc baby-step giant-step
	int sq = (int) sqrt (n + .0) + 1;
	vector<pair<int, int>> dec(sq);
	for (int i = 1; i <= sq; ++i)
		dec[i-1] = {powmod(g, i * sq * k % (n - 1), n), i};
	sort(dec.begin(), dec.end());
	int any_ans = -1;
	for (int i = 0; i < sq; ++i) {
		int my = powmod(g, i * k % (n - 1), n) * a % n;
		auto it = lower_bound(dec.begin(), dec.end(), make_pair(my, 0));
		if (it != dec.end() && it->first == my) {
			any_ans = it->second * sq - i;
			break;
		}
	}
	if (any_ans == -1) {
		puts("0");
		return 0;
	}
 
	// In tất cả các nghiệm có thể
	int delta = (n-1) / gcd(k, n-1);
	vector<int> ans;
	for (int cur = any_ans % delta; cur < n-1; cur += delta)
		ans.push_back(powmod(g, cur, n));
	sort(ans.begin(), ans.end());
	printf("%d\n", ans.size());
	for (int answer : ans)
		printf("%d ", answer);
}
```

## Bài tập luyện tập { #practice-problems }

* [Codeforces - Lunar New Year and a Recursive Sequence](https://codeforces.com/contest/1106/problem/F)
