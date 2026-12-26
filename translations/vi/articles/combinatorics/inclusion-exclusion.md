---
tags:
  - Translated
e_maxx_link: inclusion_exclusion_principle
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/inclusion-exclusion.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Nguyên lý bù trừ

Nguyên lý bù trừ là một cách tổ hợp quan trọng để tính kích thước của một tập hợp hoặc xác suất của các sự kiện phức tạp. Nó liên hệ kích thước của các tập hợp riêng lẻ với hợp của chúng.

## Phát biểu

### Công thức bằng lời

Nguyên lý bù trừ có thể phát biểu như sau:

Để tính kích thước hợp của nhiều tập hợp, cần cộng kích thước của các tập hợp này **riêng rẽ**, rồi trừ kích thước của tất cả các giao **đôi một** của các tập hợp, sau đó cộng lại kích thước của các giao của **bộ ba** tập hợp, trừ kích thước của **bộ bốn** tập hợp, và cứ thế, cho đến giao của **tất cả** các tập hợp.

### Phát biểu theo tập hợp

Định nghĩa trên có thể biểu diễn toán học như sau:

$$\left| \bigcup_{i=1}^n A_i \right| = \sum_{i=1}^n|A_i| - \sum_{1\leq i<j\leq n} |A_i \cap A_j| + \sum _{1\leq i<j<k\leq n}|A_i \cap A_j \cap A_k| - \cdots + (-1)^{n-1} | A_1 \cap \cdots \cap A_n |$$

Và theo cách gọn hơn:

$$\left|\bigcup_{i=1}^n A_i \right| = \sum_{\emptyset \neq J\subseteq \{1,2,\ldots ,n\}} (-1)^{|J|-1}{\Biggl |}\bigcap_{j\in J}A_{j}{\Biggr |}$$

### Phát biểu bằng sơ đồ Venn

Giả sử sơ đồ thể hiện ba tập $A$, $B$ và $C$:

![Venn diagram](venn-inclusion-exclusion.png "Venn diagram")

Khi đó diện tích hợp $A \cup B \cup C$ bằng tổng diện tích $A$, $B$ và $C$ trừ các vùng bị phủ hai lần $A \cap B$, $A \cap C$, $B \cap C$, nhưng cộng thêm diện tích được phủ bởi ba tập $A \cap B \cap C$:

$$S(A \cup B \cup C) = S(A) + S(B) + S(C) - S(A \cap B) - S(A \cap C) - S(B \cap C) + S(A \cap B \cap C)$$

Nó cũng có thể tổng quát hóa cho hợp của $n$ tập hợp.

### Phát biểu theo lý thuyết xác suất

Nếu $A_i$ $(i = 1,2...n)$ là các sự kiện và ${\cal P}(A_i)$ là xác suất sự kiện $A_i$ xảy ra, thì xác suất hợp của chúng (tức xác suất ít nhất một sự kiện xảy ra) bằng:

$$\begin{eqnarray}
{\cal P} \left( \bigcup_{i=1}^n A_i \right) &=& \sum_{i=1}^n{\cal P}(A_i)\ - \sum_{1\leq i<j\leq n} {\cal P}(A_i \cap A_j)\  + \\
&+& \sum _{1\leq i<j<k\leq n}{\cal P}(A_i \cap A_j \cap A_k) - \cdots + (-1)^{n-1} {\cal P}( A_1 \cap \cdots \cap A_n )
\end{eqnarray}$$

Và theo cách gọn hơn:

$${\cal P} \left(\bigcup_{i=1}^n A_i \right) = \sum_{\emptyset \neq J\subseteq \{1,2,\ldots ,n\}} (-1)^{|J|-1}\ {\cal P}{\Biggl (}\bigcap_{j\in J}A_{j}{\Biggr )}$$

## Chứng minh

Để chứng minh, tiện lợi nhất là dùng phát biểu toán học theo lý thuyết tập hợp:

$$\left|\bigcup_{i=1}^n A_i \right| = \sum_{\emptyset \neq J\subseteq \{1,2,\ldots ,n\}} (-1)^{|J|-1}{\Biggl |}\bigcap_{j\in J}A_{j}{\Biggr |}$$

Ta muốn chứng minh rằng bất kỳ phần tử nào thuộc ít nhất một trong các tập $A_i$ sẽ chỉ xuất hiện đúng một lần trong công thức (lưu ý rằng các phần tử không thuộc bất kỳ tập $A_i$ nào sẽ không bao giờ được xét ở vế phải của công thức).

Xét một phần tử $x$ xuất hiện trong $k \geq 1$ tập $A_i$. Ta sẽ chỉ ra nó chỉ được đếm một lần trong công thức. Lưu ý rằng:

* trong các số hạng có $|J| = 1$, phần tử $x$ sẽ được đếm **$+\ k$** lần;
* trong các số hạng có $|J| = 2$, phần tử $x$ sẽ được đếm **$-\ \binom{k}{2}$** lần — vì nó sẽ được đếm trong những số hạng chứa hai trong $k$ tập chứa $x$;
* trong các số hạng có $|J| = 3$, phần tử $x` sẽ được đếm **$+\ \binom{k}{3}$** lần;
* $\cdots$
* trong các số hạng có $|J| = k`, phần tử $x` sẽ được đếm **$(-1)^{k-1}\cdot \binom{k}{k}$** lần;
* trong các số hạng có $|J| \gt k`, phần tử $x` sẽ được đếm **không** lần;

Điều này đưa ta đến tổng các [hệ số nhị thức](binomial-coefficients.md) sau:

$$ T = \binom{k}{1} - \binom{k}{2} + \binom{k}{3} - \cdots + (-1)^{i-1}\cdot \binom{k}{i} + \cdots + (-1)^{k-1}\cdot \binom{k}{k}$$

Biểu thức này rất giống khai triển nhị thức của $(1 - x)^k`:

$$ (1 - x)^k = \binom{k}{0} - \binom{k}{1} \cdot x + \binom{k}{2} \cdot x^2 - \binom{k}{3} \cdot x^3 + \cdots + (-1)^k\cdot \binom{k}{k} \cdot x^k $$

Khi $x = 1`, $(1 - x)^k` trông rất giống $T`. Tuy nhiên, biểu thức có thêm $\binom{k}{0} = 1`, và nó bị nhân với $-1`. Điều đó đưa ta đến $(1 - 1)^k = 1 - T`. Do đó $T = 1 - (1 - 1)^k = 1`, đúng như cần chứng minh. Phần tử chỉ được đếm một lần.

## Tổng quát hóa để tính số phần tử thuộc đúng $r$ tập {data-toc-label="Tổng quát hóa để tính số phần tử thuộc đúng r tập"}

Nguyên lý bù trừ có thể viết lại để tính số phần tử không thuộc tập nào:

$$\left|\bigcap_{i=1}^n \overline{A_i}\right|=\sum_{m=0}^n (-1)^m \sum_{|X|=m} \left|\bigcap_{i\in X} A_{i}\right|$$

Xét sự tổng quát hóa của nó để tính số phần tử thuộc đúng $r` tập:

$$\left|\bigcup_{|B|=r}\left[\bigcap_{i \in B} A_i \cap \bigcap_{j \not\in B} \overline{A_j}\right]\right|=\sum_{m=r}^n (-1)^{m-r}\dbinom{m}{r} \sum_{|X|=m} \left|\bigcap_{i \in X} A_{i}\right|$$

Để chứng minh công thức này, xét một $B` cụ thể nào đó. Theo nguyên lý bù trừ cơ bản, ta có thể nói về nó rằng:

$$\left|\bigcap_{i \in B} A_i \cap \bigcap_{j \not \in B} \overline{A_j}\right|=\sum_{m=r}^{n} (-1)^{m-r} \sum_{\substack{|X|=m \newline B \subset X}}\left|\bigcap_{i\in X} A_{i}\right|$$

Các tập ở vế trái không giao nhau với các $B` khác nhau, nên ta có thể cộng chúng trực tiếp. Cũng cần lưu ý rằng bất kỳ tập $X` nào cũng luôn có hệ số $(-1)^{m-r}` nếu nó xuất hiện, và nó sẽ xuất hiện đúng $\dbinom{m}{r}` tập $B`.

## Cách dùng khi giải bài toán

Nguyên lý bù trừ khó hiểu nếu không nghiên cứu các ứng dụng của nó.

Trước tiên, ta sẽ xem ba bài toán đơn giản nhất "trên giấy", minh họa các ứng dụng của nguyên lý, rồi xét các bài toán thực tế hơn khó giải nếu không có nguyên lý bù trừ.

Các bài toán yêu cầu "tìm **số lượng** cách" đáng chú ý, vì chúng đôi khi dẫn đến lời giải đa thức, không nhất thiết là mũ.

### Bài toán đơn giản về hoán vị

Bài toán: đếm có bao nhiêu hoán vị của các số từ $0` đến $9` tồn tại sao cho phần tử đầu tiên lớn hơn $1` và phần tử cuối cùng nhỏ hơn $8`.

Hãy đếm số hoán vị "xấu", tức các hoán vị mà phần tử đầu tiên $\leq 1` và/hoặc phần tử cuối $\geq 8`.

Ta sẽ ký hiệu $X` là tập các hoán vị có phần tử đầu tiên $\leq 1` và $Y` là tập các hoán vị có phần tử cuối cùng $\geq 8`. Khi đó số hoán vị "xấu", theo công thức bù trừ, sẽ là:

$$ |X \cup Y| = |X| + |Y| - |X \cap Y| $$

Sau một phép tính tổ hợp đơn giản, ta sẽ có:

$$ 2 \cdot 9! + 2 \cdot 9! - 2 \cdot 2 \cdot 8! $$

Điều duy nhất còn lại là trừ số này khỏi tổng $10!` để có số hoán vị "tốt".

### Bài toán đơn giản về dãy (0, 1, 2)

Bài toán: đếm có bao nhiêu dãy độ dài $n` tồn tại chỉ gồm các số $0,1,2` sao cho mỗi số xuất hiện **ít nhất một lần**.

Lại hãy chuyển sang bài toán ngược, tức tính số dãy **không** chứa **ít nhất một** trong các số.

Gọi $A_i (i = 0,1,2)` là tập các dãy không chứa chữ số $i`.
Công thức bù trừ cho số dãy "xấu" sẽ là:

$$ |A_0 \cup A_1 \cup A_2| = |A_0| + |A_1| + |A_2| - |A_0 \cap A_1| - |A_0 \cap A_2| - |A_1 \cap A_2| + |A_0 \cap A_1 \cap A_2| $$

* Kích thước của mỗi $A_i` là $2^n`, vì mỗi dãy chỉ có thể chứa hai trong các chữ số.
* Kích thước của mỗi giao đôi $A_i \cap A_j` bằng $1`, vì chỉ có một chữ số để dựng dãy.
* Kích thước của giao của cả ba tập bằng $0`, vì sẽ không có chữ số nào để dựng dãy.

Vì ta đã giải bài toán ngược, ta trừ nó khỏi tổng $3^n` dãy:

$$3^n - (3 \cdot 2^n - 3 \cdot 1 + 0)$$

<div id="the-number-of-integer-solutions-to-the-equation"></div>
### Số tổng số nguyên có cận trên {: #number-of-upper-bound-integer-sums }

Xét phương trình sau:

$$x_1 + x_2 + x_3 + x_4 + x_5 + x_6 = 20$$

trong đó $0 \le x_i \le 8 ~ (i = 1,2,\ldots 6)`.

Bài toán: đếm số nghiệm của phương trình.

Tạm quên ràng buộc trên $x_i` một lúc và chỉ đếm số nghiệm không âm của phương trình này. Điều này dễ làm bằng [Sao và vạch](stars_and_bars.md):
ta muốn chia một dãy $20` đơn vị thành $6` nhóm, tương đương với việc sắp xếp $5` _vạch_ và $20` _sao_:

$$N_0 = \binom{25}{5}$$

Bây giờ ta sẽ tính số nghiệm "xấu" bằng nguyên lý bù trừ. Các nghiệm "xấu" là những nghiệm mà một hoặc nhiều $x_i` lớn hơn hoặc bằng $9`.

Gọi $A_k ~ (k = 1,2\ldots 6)` là tập các nghiệm mà $x_k \ge 9`, và tất cả $x_i` khác $\ge 0 ~ (i \ne k)` (chúng có thể $\ge 9` hoặc không). Để tính kích thước $A_k`, lưu ý rằng ta về cơ bản có cùng bài toán tổ hợp đã giải ở hai đoạn trên, nhưng giờ $9` đơn vị bị loại khỏi các ô và chắc chắn thuộc nhóm đầu tiên. Như vậy:

$$ | A_k | = \binom{16}{5} $$

Tương tự, kích thước của giao giữa hai tập $A_k` và $A_p` (với $k \ne p`) bằng:

$$ \left| A_k \cap A_p \right| = \binom{7}{5}$$

Kích thước của mỗi giao của ba tập bằng không, vì $20` đơn vị sẽ không đủ cho ba hoặc nhiều hơn biến lớn hơn hoặc bằng $9`.

Kết hợp tất cả điều này vào công thức bù trừ và vì ta đã giải bài toán ngược, cuối cùng ta nhận được đáp án:

$$\binom{25}{5} - \left(\binom{6}{1} \cdot \binom{16}{5} - \binom{6}{2} \cdot \binom{7}{5}\right) $$

Điều này dễ dàng tổng quát hóa cho $d` số có tổng $s` với ràng buộc $0 \le x_i \le b`:

$$\sum_{i=0}^d (-1)^i \binom{d}{i} \binom{s+d-1-(b+1)i}{d-1}$$

Như trên, ta coi các hệ số nhị thức có chỉ số trên âm bằng không.

Lưu ý bài toán này cũng có thể giải bằng quy hoạch động hoặc hàm sinh. Đáp án bù trừ được tính trong thời gian $O(d)` (giả sử các phép toán như hệ số nhị thức là thời gian hằng), trong khi cách DP đơn giản sẽ mất $O(ds)` thời gian.

### Số số nguyên tố cùng nhau trong một khoảng cho trước

Bài toán: cho hai số $n` và $r`, đếm số số nguyên trong khoảng $[1;r]` nguyên tố cùng nhau với $n` (ước chung lớn nhất của chúng là $1`).

Hãy giải bài toán ngược — tính số không nguyên tố cùng nhau với $n`.

Gọi các thừa số nguyên tố của $n` là $p_i (i = 1\cdots k)`.

Có bao nhiêu số trong khoảng $[1;r]` chia hết cho $p_i`? Đáp án cho câu hỏi này là:

$$ \left\lfloor \frac{ r }{ p_i } \right\rfloor $$

Tuy nhiên, nếu ta đơn giản cộng các số này, một số số sẽ bị tổng nhiều lần (những số chia sẻ nhiều $p_i` làm thừa số). Do đó, cần dùng nguyên lý bù trừ.

Ta sẽ duyệt qua tất cả $2^k` tập con của các $p_i`, tính tích của chúng và cộng hoặc trừ số các bội của tích đó.

Đây là một cài đặt C++:

```cpp
int solve (int n, int r) {
	vector<int> p;
	for (int i=2; i*i<=n; ++i)
		if (n % i == 0) {
			p.push_back (i);
			while (n % i == 0)
				n /= i;
		}
	if (n > 1)
		p.push_back (n);

	int sum = 0;
	for (int msk=1; msk<(1<<p.size()); ++msk) {
		int mult = 1,
			bits = 0;
		for (int i=0; i<(int)p.size(); ++i)
			if (msk & (1<<i)) {
				++bits;
				mult *= p[i];
			}

		int cur = r / mult;
		if (bits % 2 == 1)
			sum += cur;
		else
			sum -= cur;
	}

	return r - sum;
}
```

Độ phức tạp tiệm cận của lời giải là $O (\sqrt{n})`.

### Số số nguyên trong một khoảng cho trước là bội của ít nhất một trong các số cho trước

Cho $n` số $a_i` và số $r`. Bạn muốn đếm số số nguyên trong khoảng $[1; r]` là bội của ít nhất một trong các $a_i`.

Thuật toán lời giải gần như giống hệt với bài trước — lập công thức bù trừ trên các số $a_i`, tức mỗi số hạng trong công thức này là số các số chia hết cho một tập con cho trước của các số $a_i` (nói cách khác, chia hết cho [bội chung nhỏ nhất](../algebra/euclid-algorithm.md) của chúng).

Vậy bây giờ ta sẽ duyệt qua tất cả $2^n` tập con của các số nguyên $a_i` với $O(n \log r)` phép toán để tìm bội chung nhỏ nhất của chúng, cộng hoặc trừ số các bội của nó trong khoảng. Độ phức tạp tiệm cận là $O (2^n\cdot n\cdot \log r)`.

### Số chuỗi thỏa một mẫu cho trước

Xét $n` mẫu của các chuỗi có cùng độ dài, chỉ gồm các chữ cái ($a...z`) hoặc dấu chấm hỏi. Bạn cũng được cho một số $k`. Một chuỗi khớp một mẫu nếu nó có cùng độ dài với mẫu, và ở mỗi vị trí, hoặc các ký tự tương ứng bằng nhau hoặc ký tự trong mẫu là dấu chấm hỏi. Nhiệm vụ là đếm số chuỗi khớp đúng $k` trong các mẫu (bài toán thứ nhất) và ít nhất $k` trong các mẫu (bài toán thứ hai).

Trước tiên nhận thấy rằng ta có thể dễ dàng đếm số chuỗi thỏa đồng thời tất cả các mẫu đã cho. Để làm vậy, chỉ cần "cắt" các mẫu: duyệt qua các vị trí ("ô") và nhìn vào một vị trí trên tất cả các mẫu. Nếu tất cả các mẫu đều có dấu chấm hỏi ở vị trí này, ký tự có thể là bất kỳ chữ cái nào từ $a` đến $z`. Ngược lại, ký tự của vị trí này được xác định duy nhất bởi các mẫu không chứa dấu chấm hỏi.

Bây giờ học cách giải phiên bản thứ nhất của bài toán: khi chuỗi phải thỏa đúng $k` trong các mẫu.

Để giải nó, duyệt và cố định một tập con $X` cụ thể từ tập các mẫu gồm $k` mẫu. Sau đó ta phải đếm số chuỗi thỏa tập mẫu này, và chỉ khớp nó, tức chúng không khớp bất kỳ mẫu nào khác. Ta sẽ dùng nguyên lý bù trừ theo cách hơi khác: ta cộng trên tất cả các tập cha $Y` (các tập con từ tập chuỗi ban đầu chứa $X`), và hoặc cộng vào đáp án hiện tại hoặc trừ nó khỏi số chuỗi:

$$ ans(X) = \sum_{Y \supseteq X} (-1)^{|Y|-k} \cdot f(Y) $$

Trong đó $f(Y)` là số chuỗi khớp $Y` (ít nhất $Y`).

(Nếu bạn khó hình dung điều này, bạn có thể thử vẽ sơ đồ Venn.)

Nếu ta cộng tất cả các $ans(X)`, ta sẽ có đáp án cuối cùng:

$$ ans = \sum_{X ~ : ~ |X| = k} ans(X) $$

Có $\binom{n}{k}` lựa chọn cho $X`, và mỗi cái có $2^{n-k}` tập cha. Nếu xử lý một tập tốn $O(n)`, cách tiếp cận trực tiếp này mất $O\left(\binom{n}{k} 2^{n-k} n\right)` thời gian. Để cải thiện nó, nhận thấy rằng các phép tính $ans(X)` khác nhau rất thường xuyên chia sẻ các tập $Y`.

Ta sẽ đảo ngược công thức bù trừ và cộng theo các tập $Y`. Bây giờ rõ ràng rằng cùng một tập $Y` sẽ được tính đến trong phép tính $ans(X)` của $\binom{|Y|}{k}` tập với cùng dấu $(-1)^{|Y| - k}`.

$$ ans = \sum_{Y ~ : ~ |Y| \ge k} (-1)^{|Y|-k} \cdot \binom{|Y|}{k} \cdot f(Y) $$

Bây giờ lời giải của ta có độ phức tạp tiệm cận $O(2^n \cdot n)`.

Bây giờ ta sẽ giải phiên bản thứ hai của bài toán: tìm số chuỗi khớp **ít nhất** $k` trong các mẫu.

Đương nhiên, ta có thể chỉ dùng lời giải cho phiên bản thứ nhất của bài toán và cộng các đáp án cho các tập có kích thước lớn hơn $k`. Tuy nhiên, bạn có thể nhận thấy rằng trong bài toán này, một tập $Y` có kích thước $|Y|` được xét trong công thức cho tất cả các tập có kích thước $\ge k` nằm trong $Y`. Như vậy, ta có thể viết phần biểu thức được nhân với $f(Y)` là:


$$ (-1)^{|Y|-k} \cdot \binom{|Y|}{k} + (-1)^{|Y|-k-1} \cdot \binom{|Y|}{k+1} + (-1)^{|Y|-k-2} \cdot \binom{|Y|}{k+2} + \cdots + (-1)^{|Y|-|Y|} \cdot \binom{|Y|}{|Y|} $$

Nhìn vào Graham (Graham, Knuth, Patashnik. "Concrete mathematics" [1998]), ta thấy một công thức quen thuộc cho [hệ số nhị thức](binomial-coefficients.md):

$$ \sum_{k=0}^m (-1)^k \cdot \binom{n}{k} = (-1)^m \cdot \binom{n-1}{m} $$

Áp dụng nó ở đây, ta thấy toàn bộ tổng các hệ số nhị thức được tối giản thành:

$$ (-1)^{|Y|-k} \cdot \binom{|Y|-1}{|Y|-k} $$

Như vậy, cho bài toán này, ta cũng có được lời giải với độ phức tạp tiệm cận $O(2^n \cdot n)`:

$$ ans = \sum_{Y ~ : ~ |Y| \ge k} (-1)^{|Y|-k} \cdot \binom{|Y|-1}{|Y|-k} \cdot f(Y) $$

### Số cách đi từ ô này sang ô khác

Có một sân $n \times m`, và $k` trong các ô của nó là tường không đi qua được. Một robot ban đầu ở ô $(1,1)` (góc dưới trái). Robot chỉ có thể di chuyển sang phải hoặc lên, và cuối cùng cần đến ô $(n,m)`, tránh tất cả chướng ngại vật. Bạn cần đếm số cách nó có thể làm điều đó.

Giả sử các kích thước $n` và $m` rất lớn (nói, $10^9`), và số $k` nhỏ (khoảng $100`).

Trước tiên, sắp xếp các chướng ngại vật theo tọa độ $x`, và nếu bằng nhau — theo tọa độ $y`.

Cũng chỉ cần học cách giải bài toán không có chướng ngại vật: tức học cách đếm số cách đi từ ô này sang ô khác. Trên một trục, ta cần đi qua $x` ô, và trên trục kia, $y` ô. Từ tổ hợp đơn giản, ta có công thức dùng [hệ số nhị thức](binomial-coefficients.md):

$$\binom{x+y}{x}$$

Bây giờ để đếm số cách đi từ ô này sang ô khác, tránh tất cả chướng ngại vật, bạn có thể dùng bù trừ để giải bài toán ngược: đếm số cách đi qua sân mà giẫm lên một tập con các chướng ngại vật (và trừ nó khỏi tổng số cách).

Khi duyệt qua một tập con các chướng ngại vật mà ta sẽ giẫm lên, để đếm số cách làm điều này, chỉ cần nhân số tất cả các đường từ ô bắt đầu đến chướng ngại vật đầu tiên được chọn, từ chướng ngại vật thứ nhất đến thứ hai, v.v., rồi cộng hoặc trừ số này vào đáp án, theo công thức bù trừ chuẩn.

Tuy nhiên, điều này lại sẽ có độ phức tạp không đa thức $O(2^k \cdot k)`.

Đây là một lời giải đa thức:

Ta sẽ dùng quy hoạch động. Để tiện lợi, đẩy (1,1) vào đầu và (n,m) vào cuối mảng chướng ngại vật. Hãy tính các số $d[i]` — số cách đi từ điểm bắt đầu (chỉ số $0`) đến chỉ số $i`, không giẫm lên bất kỳ chướng ngại vật nào khác (trừ $i`, đương nhiên). Ta sẽ tính số này cho tất cả các ô chướng ngại vật, và cả ô kết thúc.

Hãy tạm quên các chướng ngại vật và chỉ đếm số đường từ ô $0` đến $i`. Ta cần xét một số đường "xấu", những đường đi qua các chướng ngại vật, và trừ chúng khỏi tổng số cách đi từ $0` đến $i`.

Khi xét một chướng ngại vật $t` giữa $0` và $i` ($0 < t < i`), mà ta có thể giẫm lên, ta thấy rằng số đường từ $0` đến $i` đi qua $t` mà có $t` là **chướng ngại vật đầu tiên giữa điểm đầu và $i`**. Ta có thể tính nó là: $d[t]` nhân với số các đường tùy ý từ $t` đến $i`. Ta có thể đếm số cách "xấu" bằng cách cộng đại lượng này cho tất cả $t` giữa $0` và $i`.

Ta có thể tính $d[i]` trong $O(k)` cho $O(k)` chướng ngại vật, nên lời giải này có độ phức tạp $O(k^2)`.

### Số bộ bốn nguyên tố cùng nhau

Bạn được cho $n` số: $a_1, a_2, \ldots, a_n`. Bạn phải đếm số cách chọn bốn số sao cho ước chung lớn nhất kết hợp của chúng bằng một.

Ta sẽ giải bài toán ngược — tính số bộ bốn "xấu", tức các bộ bốn trong đó tất cả các số đều chia hết cho một số $d > 1`.

Ta sẽ dùng nguyên lý bù trừ khi cộng trên các ước số không bình phương $d > 1`, tức các tích của các số nguyên tố phân biệt. Các ước số có bình phương không tương ứng với các giao mới của các điều kiện chia hết cho số nguyên tố và không được đưa vào riêng.

$$ans = \sum_{\substack{d \ge 2 \\ d\text{ square-free}}} (-1)^{deg(d)-1} \cdot f(d)$$

trong đó $deg(d)` là số các số nguyên tố phân biệt trong phân tích thừa số của số $d` và $f(d)` là số các bộ bốn chia hết cho $d`.

Để tính hàm $f(d)`, bạn chỉ cần đếm số các bội của $d` (như đã đề cập ở bài toán trước) và dùng [hệ số nhị thức](binomial-coefficients.md) để đếm số cách chọn bốn trong số đó.

Như vậy, dùng công thức bù trừ, ta cộng số các nhóm bốn chia hết cho một số nguyên tố, rồi trừ số các bộ bốn chia hết cho tích của hai số nguyên tố, cộng các bộ bốn chia hết cho ba số nguyên tố, v.v.


### Số bộ ba hài hòa

Bạn được cho một số $n \le 10^6`. Bạn phải đếm số bộ ba $2 \le a < b < c \le n` thỏa một trong các điều kiện sau:

* hoặc ${\rm gcd}(a,b) = {\rm gcd}(a,c) = {\rm gcd}(b,c) = 1`,
* hoặc ${\rm gcd}(a,b) > 1, {\rm gcd}(a,c) > 1, {\rm gcd}(b,c) > 1`.

Trước tiên, đi thẳng vào bài toán ngược — tức đếm số bộ ba không hài hòa.

Thứ hai, lưu ý rằng bất kỳ bộ ba không hài hòa nào cũng gồm một cặp nguyên tố cùng nhau và một số thứ ba không nguyên tố cùng nhau với ít nhất một số trong cặp.

Vậy, số bộ ba không hài hòa chứa $i` bằng số các số nguyên từ $2` đến $n` nguyên tố cùng nhau với $i` nhân với số các số nguyên không nguyên tố cùng nhau với $i`.

Hoặc $gcd(a,b) = 1 \wedge gcd(a,c) > 1 \wedge gcd(b,c) > 1`

hoặc $gcd(a,b) = 1 \wedge gcd(a,c) = 1 \wedge gcd(b,c) > 1`

Trong cả hai trường hợp này, nó sẽ được đếm hai lần. Trường hợp thứ nhất sẽ được đếm khi $i = a` và khi $i = b`. Trường hợp thứ hai sẽ được đếm khi $i = b` và khi $i = c`. Do đó, để tính số bộ ba không hài hòa, ta cộng phép tính này trên tất cả $i` từ $2` đến $n` và chia nó cho $2`.

Bây giờ tất cả những gì còn lại để giải là học cách đếm số các số nguyên tố cùng nhau với $i` trong khoảng $[2;n]`. Mặc dù bài toán này đã được đề cập, lời giải trên không phù hợp ở đây — nó sẽ đòi hỏi phân tích thừa số của từng số nguyên từ $2` đến $n`, rồi duyệt qua tất cả các tập con của các số nguyên tố này.

Một lời giải nhanh hơn có thể với sự chỉnh sửa sàng Eratosthenes như sau:

1. Trước tiên, ta tìm tất cả các số trong khoảng $[2;n]` sao cho phân tích thừa số nguyên tố của nó không chứa một thừa số nguyên tố nào hai lần. Ta cũng sẽ cần biết, đối với các số này, nó chứa bao nhiêu thừa số.
    * Để làm vậy ta sẽ duy trì một mảng $deg[i]` lưu số các số nguyên tố trong phân tích thừa số của $i`, và một mảng $good[i]`, để đánh dấu xem $i` chứa mỗi thừa số tối đa một lần ($good[i] = 1`) hay không ($good[i] = 0`). Khi duyệt từ $2` đến $n`, nếu ta đến một số có $deg` bằng $0`, thì nó là số nguyên tố và $deg` của nó là $1`.
    * Trong quá trình sàng Eratosthenes, ta sẽ duyệt $i` từ $2` đến $n`. Khi xử lý một số nguyên tố, ta đi qua tất cả các bội của nó và tăng $deg[]` của chúng. Nếu một trong các bội này là bội của bình phương của $i`, thì ta có thể đặt $good` là false.

2. Thứ hai, ta cần tính đáp án cho tất cả $i` từ $2` đến $n`, tức mảng $cnt[]` — số các số nguyên không nguyên tố cùng nhau với $i`.
    * Để làm vậy, nhớ cách công thức bù trừ hoạt động — thực tế ở đây ta cài đặt cùng khái niệm, nhưng với logic đảo ngược: ta duyệt qua một thành phần (một tích các số nguyên tố từ phân tích thừa số) và cộng hoặc trừ số hạng của nó trên công thức bù trừ của từng bội của nó.
    * Vậy, giả sử ta đang xử lý một số $i` sao cho $good[i] = true`, tức nó tham gia vào công thức bù trừ. Duyệt qua tất cả các số là bội của $i`, và hoặc cộng hoặc trừ $\lfloor n/i \rfloor` vào $cnt[]` của chúng (dấu phụ thuộc vào $deg[i]`: nếu $deg[i]` lẻ, ta phải cộng, ngược lại trừ).

Đây là một cài đặt C++:

```cpp
int n;
bool good[MAXN];
int deg[MAXN], cnt[MAXN];

long long solve() {
	memset (good, 1, sizeof good);
	memset (deg, 0, sizeof deg);
	memset (cnt, 0, sizeof cnt);

	long long ans_bad = 0;
	for (int i=2; i<=n; ++i) {
		if (good[i]) {
			if (deg[i] == 0)  deg[i] = 1;
			for (int j=1; i*j<=n; ++j) {
				if (j > 1 && deg[i] == 1)
					if (j % i == 0)
						good[i*j] = false;
					else
						++deg[i*j];
				cnt[i*j] += (n / i) * (deg[i]%2==1 ? +1 : -1);
			}
		}
		ans_bad += (cnt[i] - 1) * 1ll * (n-1 - cnt[i]);
	}

	return (n-1) * 1ll * (n-2) * (n-3) / 6 - ans_bad / 2;
}
```

Độ phức tạp tiệm cận của lời giải là $O(n \log n)`, vì với hầu như mọi số đến $n` ta thực hiện $n/i` lần lặp ở vòng lặp lồng.

### Số hoán vị không có điểm bất động (derangement)

Chứng minh rằng số hoán vị độ dài $n` không có điểm bất động (tức không số $i` nào ở vị trí $i` — còn gọi là derangement) bằng số sau:

$$n! - \binom{n}{1} \cdot (n-1)! + \binom{n}{2} \cdot (n-2)! - \binom{n}{3} \cdot (n-3)! + \cdots \pm \binom{n}{n} \cdot (n-n)! $$

và xấp xỉ bằng:

$$ \frac{ n! }{ e } $$

(nếu bạn làm tròn biểu thức này đến số nguyên gần nhất — bạn nhận được đúng số hoán vị không có điểm bất động)

Gọi $A_k` là tập các hoán vị độ dài $n` có điểm bất động ở vị trí $k` ($1 \le k \le n`) (tức phần tử $k` ở vị trí $k`).

Bây giờ ta dùng công thức bù trừ để đếm số hoán vị có ít nhất một điểm bất động. Để làm vậy ta cần học cách đếm kích thước của giao các tập $A_i`, như sau:

$$\begin{eqnarray}
\left| A_p \right| &=& (n-1)!\ , \\
\left| A_p \cap A_q \right| &=& (n-2)!\ , \\
\left| A_p \cap A_q \cap A_r \right| &=& (n-3)!\ , \\
\cdots ,
\end{eqnarray}$$

vì nếu ta biết số điểm bất động bằng $x`, thì ta biết vị trí của $x` phần tử của hoán vị, và tất cả $(n-x)` phần tử khác có thể đặt ở bất kỳ đâu.

Thay điều này vào công thức bù trừ, và vì số cách chọn một tập con kích thước $x` từ tập $n` phần tử bằng $\binom{n}{x}`, ta nhận được công thức cho số hoán vị có ít nhất một điểm bất động:

$$\binom{n}{1} \cdot (n-1)! - \binom{n}{2} \cdot (n-2)! + \binom{n}{3} \cdot (n-3)! - \cdots \pm \binom{n}{n} \cdot (n-n)! $$

Khi đó số hoán vị không có điểm bất động bằng:

$$n! - \binom{n}{1} \cdot (n-1)! + \binom{n}{2} \cdot (n-2)! - \binom{n}{3} \cdot (n-3)! + \cdots \pm \binom{n}{n} \cdot (n-n)! $$

Đơn giản hóa biểu thức này, ta nhận được **các biểu thức chính xác và xấp xỉ cho số hoán vị không có điểm bất động**:

$$ n! \left( 1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \cdots \pm \frac{1}{n!} \right ) \approx \frac{n!}{e} $$

(vì tổng trong ngoặc là $n+1` số hạng đầu của khai triển chuỗi Taylor của $e^{-1}`)

Đáng chú ý rằng một bài toán tương tự có thể giải theo cách này: khi bạn cần các điểm bất động không nằm trong $m` phần tử đầu của hoán vị (và không phải trong tất cả, như ta vừa giải). Công thức thu được chính xác như công thức trên, nhưng nó sẽ đi đến tổng của $m`, thay vì $n`.

## Bài tập

Danh sách các bài có thể giải bằng nguyên lý bù trừ:

* [UVA #10325 "The Lottery" [độ khó: thấp]](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1266)
* [UVA #11806 "Cheerleaders" [độ khó: thấp]](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2906)
* [TopCoder SRM 477 "CarelessSecretary" [độ khó: thấp]](http://www.topcoder.com/stat?c=problem_statement&pm=10875)
* [TopCoder TCHS 16 "Divisibility" [độ khó: thấp]](http://community.topcoder.com/stat?c=problem_statement&pm=6658&rd=10068)
* [SPOJ #6285 NGM2 , "Another Game With Numbers" [độ khó: thấp]](http://www.spoj.com/problems/NGM2/)
* [TopCoder SRM 382 "CharmingTicketsEasy" [độ khó: trung bình]](http://community.topcoder.com/stat?c=problem_statement&pm=8470)
* [TopCoder SRM 390 "SetOfPatterns" [độ khó: trung bình]](http://www.topcoder.com/stat?c=problem_statement&pm=8307)
* [TopCoder SRM 176 "Deranged" [độ khó: trung bình]](http://community.topcoder.com/stat?c=problem_statement&pm=2013)
* [TopCoder SRM 457 "TheHexagonsDivOne" [độ khó: trung bình]](http://community.topcoder.com/stat?c=problem_statement&pm=10702&rd=14144&rm=303184&cr=22697599)
* [SPOJ #4191 MSKYCODE "Sky Code" [độ khó: trung bình]](http://www.spoj.com/problems/MSKYCODE/)
* [SPOJ #4168 SQFREE "Square-free integers" [độ khó: trung bình]](http://www.spoj.com/problems/SQFREE/)
* [CodeChef "Count Relations" [độ khó: trung bình]](http://www.codechef.com/JAN11/problems/COUNTREL/)
* [SPOJ - Almost Prime Numbers Again](http://www.spoj.com/problems/KPRIMESB/)
* [SPOJ - Find number of Pair of Friends](http://www.spoj.com/problems/IITKWPCH/)
* [SPOJ - Balanced Cow Subsets](http://www.spoj.com/problems/SUBSET/)
* [SPOJ - EASY MATH [độ khó: trung bình]](http://www.spoj.com/problems/EASYMATH/)
* [SPOJ - MOMOS - FEASTOFPIGS [độ khó: dễ]](https://www.spoj.com/problems/MOMOS/)
* [Atcoder - Grid 2 [độ khó: dễ]](https://atcoder.jp/contests/dp/tasks/dp_y/)
* [Codeforces - Count GCD](https://codeforces.com/contest/1750/problem/D)
