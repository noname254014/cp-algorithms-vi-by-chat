---
tags:
  - Translated
e_maxx_link: inclusion_exclusion_principle
---

# Nguyên lý bao hàm - loại trừ { #the-inclusion-exclusion-principle }

Nguyên lý bao hàm - loại trừ là một phương pháp tổ hợp quan trọng để tính kích thước của một tập hợp hoặc xác suất của các biến cố phức tạp. Nó liên hệ kích thước của các tập riêng lẻ với hợp của chúng.

## Phát biểu { #statement }

### Công thức bằng lời { #the-verbal-formula }

Nguyên lý bao hàm - loại trừ có thể phát biểu như sau:

Để tính kích thước hợp của nhiều tập, ta cần cộng kích thước của các tập đó **một cách riêng rẽ**, rồi trừ đi kích thước của mọi giao **từng đôi một** giữa các tập, sau đó cộng lại kích thước giao của các **bộ ba** tập, trừ đi kích thước giao của các **bộ bốn** tập, và cứ thế cho đến giao của **tất cả** các tập.

### Phát biểu theo ngôn ngữ tập hợp { #the-formulation-in-terms-of-sets }

Định nghĩa trên có thể biểu diễn bằng toán học như sau:

$$\left| \bigcup_{i=1}^n A_i \right| = \sum_{i=1}^n|A_i| - \sum_{1\leq i<j\leq n} |A_i \cap A_j| + \sum _{1\leq i<j<k\leq n}|A_i \cap A_j \cap A_k| - \cdots + (-1)^{n-1} | A_1 \cap \cdots \cap A_n |$$

Và viết gọn hơn:

$$\left|\bigcup_{i=1}^n A_i \right| = \sum_{\emptyset \neq J\subseteq \{1,2,\ldots ,n\}} (-1)^{|J|-1}{\Biggl |}\bigcap_{j\in J}A_{j}{\Biggr |}$$

### Phát biểu bằng sơ đồ Venn { #the-formulation-using-venn-diagrams }

Giả sử sơ đồ biểu diễn ba tập $A$, $B$ và $C$:

![Sơ đồ Venn](venn-inclusion-exclusion.png "Sơ đồ Venn")

Khi đó diện tích của hợp $A \cup B \cup C$ bằng tổng diện tích $A$, $B$ và $C$ trừ đi các phần bị phủ hai lần $A \cap B$, $A \cap C$, $B \cap C$, nhưng cộng thêm diện tích phần bị cả ba tập phủ $A \cap B \cap C$:

$$S(A \cup B \cup C) = S(A) + S(B) + S(C) - S(A \cap B) - S(A \cap C) - S(B \cap C) + S(A \cap B \cap C)$$

Công thức này cũng có thể tổng quát hóa cho hợp của $n$ tập.

### Phát biểu theo ngôn ngữ lý thuyết xác suất { #the-formulation-in-terms-of-probability-theory }

Nếu $A_i$ $(i = 1,2...n)$ là các biến cố và ${\cal P}(A_i)$ là xác suất để biến cố $A_i$ xảy ra, thì xác suất của hợp các biến cố đó (tức xác suất để ít nhất một biến cố xảy ra) bằng:

$$\begin{eqnarray}
{\cal P} \left( \bigcup_{i=1}^n A_i \right) &=& \sum_{i=1}^n{\cal P}(A_i)\ - \sum_{1\leq i<j\leq n} {\cal P}(A_i \cap A_j)\  + \\
&+& \sum _{1\leq i<j<k\leq n}{\cal P}(A_i \cap A_j \cap A_k) - \cdots + (-1)^{n-1} {\cal P}( A_1 \cap \cdots \cap A_n )
\end{eqnarray}$$

Và viết gọn hơn:

$${\cal P} \left(\bigcup_{i=1}^n A_i \right) = \sum_{\emptyset \neq J\subseteq \{1,2,\ldots ,n\}} (-1)^{|J|-1}\ {\cal P}{\Biggl (}\bigcap_{j\in J}A_{j}{\Biggr )}$$

## Chứng minh { #proof }

Để chứng minh, thuận tiện nhất là dùng phát biểu toán học theo ngôn ngữ lý thuyết tập hợp:

$$\left|\bigcup_{i=1}^n A_i \right| = \sum_{\emptyset \neq J\subseteq \{1,2,\ldots ,n\}} (-1)^{|J|-1}{\Biggl |}\bigcap_{j\in J}A_{j}{\Biggr |}$$

Ta muốn chứng minh rằng mọi phần tử thuộc ít nhất một trong các tập $A_i$ chỉ xuất hiện trong công thức đúng một lần (lưu ý rằng các phần tử không thuộc tập $A_i$ nào sẽ không bao giờ được xét ở vế phải của công thức).

Xét một phần tử $x$ thuộc $k \geq 1$ tập $A_i$. Ta sẽ chỉ ra rằng nó chỉ được đếm một lần trong công thức. Lưu ý rằng:

* trong các hạng tử có $|J| = 1$, phần tử $x$ được đếm **$+\ k$** lần;
* trong các hạng tử có $|J| = 2$, phần tử $x$ được đếm **$-\ \binom{k}{2}$** lần, vì nó được đếm trong những hạng tử chứa hai trong số $k$ tập có chứa $x$;
* trong các hạng tử có $|J| = 3$, phần tử $x$ được đếm **$+\ \binom{k}{3}$** lần;
* $\cdots$
* trong các hạng tử có $|J| = k$, phần tử $x$ được đếm **$(-1)^{k-1}\cdot \binom{k}{k}$** lần;
* trong các hạng tử có $|J| \gt k$, phần tử $x$ được đếm **0** lần;

Điều này dẫn ta đến tổng các [hệ số nhị thức](binomial-coefficients.md) sau:

$$ T = \binom{k}{1} - \binom{k}{2} + \binom{k}{3} - \cdots + (-1)^{i-1}\cdot \binom{k}{i} + \cdots + (-1)^{k-1}\cdot \binom{k}{k}$$

Biểu thức này rất giống khai triển nhị thức của $(1 - x)^k$:

$$ (1 - x)^k = \binom{k}{0} - \binom{k}{1} \cdot x + \binom{k}{2} \cdot x^2 - \binom{k}{3} \cdot x^3 + \cdots + (-1)^k\cdot \binom{k}{k} \cdot x^k $$

Khi $x = 1$, $(1 - x)^k$ trông rất giống $T$. Tuy nhiên, biểu thức này có thêm số hạng $\binom{k}{0} = 1$, và phần còn lại bị nhân với $-1$. Điều đó dẫn ta đến $(1 - 1)^k = 1 - T$. Do đó $T = 1 - (1 - 1)^k = 1$, chính là điều phải chứng minh. Phần tử đó chỉ được đếm một lần.

## Tổng quát hóa để tính số phần tử thuộc đúng $r$ tập { #generalization-for-calculating-number-of-elements-in-exactly-r-sets data-toc-label="Tổng quát hóa để tính số phần tử thuộc đúng r tập" }

Nguyên lý bao hàm - loại trừ có thể viết lại để tính số phần tử không thuộc tập nào:

$$\left|\bigcap_{i=1}^n \overline{A_i}\right|=\sum_{m=0}^n (-1)^m \sum_{|X|=m} \left|\bigcap_{i\in X} A_{i}\right|$$

Xét dạng tổng quát của nó để tính số phần tử thuộc đúng $r$ tập:

$$\left|\bigcup_{|B|=r}\left[\bigcap_{i \in B} A_i \cap \bigcap_{j \not\in B} \overline{A_j}\right]\right|=\sum_{m=r}^n (-1)^{m-r}\dbinom{m}{r} \sum_{|X|=m} \left|\bigcap_{i \in X} A_{i}\right|$$

Để chứng minh công thức này, xét một tập $B$ cụ thể nào đó. Theo nguyên lý bao hàm - loại trừ cơ bản, với nó ta có:

$$\left|\bigcap_{i \in B} A_i \cap \bigcap_{j \not \in B} \overline{A_j}\right|=\sum_{m=r}^{n} (-1)^{m-r} \sum_{\substack{|X|=m \newline B \subset X}}\left|\bigcap_{i\in X} A_{i}\right|$$

Các tập ở vế trái ứng với những $B$ khác nhau không giao nhau, do đó ta có thể cộng chúng trực tiếp. Cũng cần lưu ý rằng mọi tập $X$, nếu xuất hiện, luôn có hệ số $(-1)^{m-r}$, và nó xuất hiện ứng với đúng $\dbinom{m}{r}$ tập $B$.

## Ứng dụng khi giải bài toán { #usage-when-solving-problems }

Khó mà hiểu được nguyên lý bao hàm - loại trừ nếu không nghiên cứu các ứng dụng của nó.

Trước tiên, ta xem ba bài toán đơn giản nhất giải "trên giấy" để minh họa cách áp dụng nguyên lý, sau đó xét những bài toán thực tế hơn mà khó giải nếu không dùng nguyên lý bao hàm - loại trừ.

Đáng chú ý là các bài yêu cầu "tìm **số** cách", vì đôi khi chúng dẫn đến lời giải đa thức, không nhất thiết là hàm mũ.

### Một bài toán đơn giản về hoán vị { #a-simple-task-on-permutations }

Bài toán: đếm xem có bao nhiêu hoán vị của các số từ $0$ đến $9$ sao cho phần tử đầu tiên lớn hơn $1$ và phần tử cuối cùng nhỏ hơn $8$.

Ta đếm số hoán vị "xấu", tức là các hoán vị có phần tử đầu tiên $\leq 1$ và/hoặc phần tử cuối $\geq 8$.

Gọi $X$ là tập các hoán vị có phần tử đầu tiên $\leq 1$ và $Y$ là tập các hoán vị có phần tử cuối $\geq 8$. Khi đó, theo công thức bao hàm - loại trừ, số hoán vị "xấu" là:

$$ |X \cup Y| = |X| + |Y| - |X \cap Y| $$

Sau một phép tính tổ hợp đơn giản, ta được:

$$ 2 \cdot 9! + 2 \cdot 9! - 2 \cdot 2 \cdot 8! $$

Việc còn lại duy nhất là lấy tổng số $10!$ trừ đi số này để được số hoán vị "tốt".

### Một bài toán đơn giản về dãy (0, 1, 2) { #a-simple-task-on-0-1-2-sequences }

Bài toán: đếm xem có bao nhiêu dãy độ dài $n$ chỉ gồm các số $0,1,2$ sao cho mỗi số xuất hiện **ít nhất một lần**.

Một lần nữa ta chuyển sang bài toán ngược, tức là đếm số dãy **không** chứa **ít nhất một** trong các số đó.

Gọi $A_i (i = 0,1,2)$ là tập các dãy mà chữ số $i$ **không** xuất hiện.
Công thức bao hàm - loại trừ cho số dãy "xấu" là:

$$ |A_0 \cup A_1 \cup A_2| = |A_0| + |A_1| + |A_2| - |A_0 \cap A_1| - |A_0 \cap A_2| - |A_1 \cap A_2| + |A_0 \cap A_1 \cap A_2| $$

* Kích thước mỗi $A_i$ là $2^n$, vì mỗi dãy như vậy chỉ chứa được hai trong ba chữ số.
* Kích thước mỗi giao từng đôi $A_i \cap A_j$ bằng $1$, vì chỉ còn một chữ số để tạo dãy.
* Kích thước giao của cả ba tập bằng $0$, vì không còn chữ số nào để tạo dãy.

Vì ta đã giải bài toán ngược, ta lấy tổng số $3^n$ dãy trừ đi kết quả đó:

$$3^n - (3 \cdot 2^n - 3 \cdot 1 + 0)$$

<div id="the-number-of-integer-solutions-to-the-equation"></div>
### Số nghiệm nguyên của phương trình tổng có chặn trên {: #number-of-upper-bound-integer-sums }

Xét phương trình sau:

$$x_1 + x_2 + x_3 + x_4 + x_5 + x_6 = 20$$

trong đó $0 \le x_i \le 8 ~ (i = 1,2,\ldots 6)$.

Bài toán: đếm số nghiệm của phương trình.

Tạm quên ràng buộc trên $x_i$ và chỉ đếm số nghiệm không âm của phương trình này. Việc đó dễ thực hiện bằng [Stars and bars (chia kẹo Euler)](stars_and_bars.md):
ta muốn chia một dãy $20$ đơn vị thành $6$ nhóm, cũng chính là sắp xếp $5$ _vạch ngăn_ và $20$ _ngôi sao_:

$$N_0 = \binom{25}{5}$$

Bây giờ ta tính số nghiệm "xấu" bằng nguyên lý bao hàm - loại trừ. Nghiệm "xấu" là nghiệm có ít nhất một $x_i$ lớn hơn hoặc bằng $9$.

Gọi $A_k ~ (k = 1,2\ldots 6)$ là tập các nghiệm có $x_k \ge 9$, và mọi $x_i \ge 0 ~ (i \ne k)$ còn lại (chúng có thể $\ge 9$ hoặc không). Để tính kích thước của $A_k$, để ý rằng về cơ bản ta có cùng bài toán tổ hợp đã giải ở hai đoạn trên, nhưng giờ $9$ đơn vị bị loại ra khỏi các vị trí và chắc chắn thuộc về nhóm đầu tiên. Do đó:

<!-- vi:them -->
> **Ghi chú của người dịch:** Chính xác hơn, với $A_k$ thì $9$ đơn vị này thuộc về nhóm thứ $k$.
<!-- /vi:them -->

$$ | A_k | = \binom{16}{5} $$

Tương tự, kích thước giao của hai tập $A_k$ và $A_p$ (với $k \ne p$) bằng:

$$ \left| A_k \cap A_p \right| = \binom{7}{5}$$

Kích thước giao của mọi bộ ba tập đều bằng 0, vì $20$ đơn vị không đủ cho ba biến trở lên cùng lớn hơn hoặc bằng $9$.

Kết hợp tất cả vào công thức bao hàm - loại trừ, và lưu ý rằng ta đã giải bài toán ngược, cuối cùng ta được đáp số:

$$\binom{25}{5} - \left(\binom{6}{1} \cdot \binom{16}{5} - \binom{6}{2} \cdot \binom{7}{5}\right) $$

Điều này dễ dàng tổng quát hóa cho $d$ số có tổng bằng $s$ với ràng buộc $0 \le x_i \le b$:

$$\sum_{i=0}^d (-1)^i \binom{d}{i} \binom{s+d-1-(b+1)i}{d-1}$$

Như trên, ta coi các hệ số nhị thức có chỉ số trên âm là bằng 0.

Lưu ý rằng bài này cũng giải được bằng quy hoạch động hoặc hàm sinh. Đáp số theo bao hàm - loại trừ được tính trong thời gian $O(d)$ (giả sử các phép toán như tính hệ số nhị thức tốn thời gian hằng số), trong khi cách quy hoạch động đơn giản tốn thời gian $O(ds)$.

### Số lượng số nguyên tố cùng nhau trong một đoạn cho trước { #the-number-of-relative-primes-in-a-given-interval }

Bài toán: cho hai số $n$ và $r$, đếm số các số nguyên trong đoạn $[1;r]$ nguyên tố cùng nhau với n (ước chung lớn nhất của chúng là $1$).

Ta giải bài toán ngược: đếm số các số không nguyên tố cùng nhau với $n$.

Gọi các thừa số nguyên tố của $n$ là $p_i (i = 1\cdots k)$.

Có bao nhiêu số trong đoạn $[1;r]$ chia hết cho $p_i$? Câu trả lời là:

$$ \left\lfloor \frac{ r }{ p_i } \right\rfloor $$

Tuy nhiên, nếu chỉ đơn giản cộng các số này lại thì một số số sẽ được đếm nhiều lần (những số nhận nhiều $p_i$ làm thừa số). Vì vậy, cần dùng nguyên lý bao hàm - loại trừ.

Ta duyệt qua mọi $2^k$ tập con của các $p_i$, tính tích của chúng rồi cộng hoặc trừ số bội của tích đó.

Dưới đây là cài đặt C++:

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

Độ phức tạp tiệm cận của lời giải là $O (\sqrt{n})$.

### Số các số nguyên trong một đoạn là bội của ít nhất một trong các số cho trước { #the-number-of-integers-in-a-given-interval-which-are-multiple-of-at-least-one-of-the-given-numbers }

Cho $n$ số $a_i$ và số $r$. Cần đếm số các số nguyên trong đoạn $[1; r]$ là bội của ít nhất một trong các $a_i$.

Thuật toán giải gần như giống hệt bài trước: lập công thức bao hàm - loại trừ trên các số $a_i$, tức là mỗi hạng tử trong công thức là số các số chia hết cho một tập con cho trước gồm các số $a_i$ (nói cách khác, chia hết cho [bội chung nhỏ nhất](../algebra/euclid-algorithm.md) của chúng).

Như vậy, ta duyệt mọi $2^n$ tập con của các số nguyên $a_i$, với $O(n \log r)$ phép toán để tìm bội chung nhỏ nhất của chúng, rồi cộng hoặc trừ số bội của nó trong đoạn. Độ phức tạp tiệm cận là $O (2^n\cdot n\cdot \log r)$.

### Số xâu thỏa mãn một mẫu cho trước { #the-number-of-strings-that-satisfy-a-given-pattern }

Xét $n$ mẫu xâu có cùng độ dài, chỉ gồm các chữ cái ($a...z$) hoặc dấu hỏi. Ngoài ra còn cho một số $k$. Một xâu khớp với một mẫu nếu nó có cùng độ dài với mẫu, và tại mỗi vị trí, hoặc hai ký tự tương ứng bằng nhau, hoặc ký tự trong mẫu là dấu hỏi. Yêu cầu đếm số xâu khớp với đúng $k$ mẫu (bài toán thứ nhất) và số xâu khớp với ít nhất $k$ mẫu (bài toán thứ hai).

Trước hết, để ý rằng ta dễ dàng đếm được số xâu thỏa mãn đồng thời tất cả các mẫu được chỉ định. Để làm vậy, chỉ cần "giao" các mẫu: duyệt qua các vị trí ("ô") và xét một vị trí trên tất cả các mẫu. Nếu mọi mẫu đều có dấu hỏi ở vị trí này thì ký tự có thể là chữ cái bất kỳ từ $a$ đến $z$. Ngược lại, ký tự ở vị trí này được xác định duy nhất bởi các mẫu không có dấu hỏi tại đó.

<!-- vi:them -->
> **Ghi chú của người dịch:** Bản gốc bỏ sót trường hợp xung đột: nếu hai mẫu có hai chữ cái khác nhau ở cùng một vị trí thì không xâu nào thỏa mãn đồng thời, tức là số xâu bằng 0.
<!-- /vi:them -->

Giờ ta học cách giải phiên bản thứ nhất của bài toán: khi xâu phải thỏa mãn đúng $k$ mẫu.

Để giải, ta duyệt và cố định một tập con $X$ cụ thể gồm $k$ mẫu từ tập các mẫu. Sau đó ta phải đếm số xâu thỏa mãn tập mẫu này và chỉ khớp với nó, nghĩa là không khớp với bất kỳ mẫu nào khác. Ta dùng nguyên lý bao hàm - loại trừ theo cách hơi khác: lấy tổng trên mọi tập cha $Y$ (các tập con của tập xâu ban đầu có chứa $X$), và cộng vào đáp số hiện tại hoặc trừ đi số xâu tương ứng:

<!-- vi:them -->
> **Ghi chú của người dịch:** "Tập xâu ban đầu" ở đây phải hiểu là tập mẫu ban đầu.
<!-- /vi:them -->

$$ ans(X) = \sum_{Y \supseteq X} (-1)^{|Y|-k} \cdot f(Y) $$

Trong đó $f(Y)$ là số xâu khớp với $Y$ (ít nhất là khớp với $Y$).

(Nếu thấy khó hiểu chỗ này, bạn có thể thử vẽ sơ đồ Venn.)

Nếu cộng tất cả các $ans(X)$, ta được đáp số cuối cùng:

$$ ans = \sum_{X ~ : ~ |X| = k} ans(X) $$

Có $\binom{n}{k}$ cách chọn $X$, và mỗi tập như vậy có $2^{n-k}$ tập cha. Nếu xử lý một tập tốn $O(n)$ thì cách làm trực tiếp này tốn thời gian $O\left(\binom{n}{k} 2^{n-k} n\right)$. Để cải thiện, để ý rằng các phép tính $ans(X)$ khác nhau thường xuyên dùng chung các tập $Y$.

Ta đảo công thức bao hàm - loại trừ và lấy tổng theo các tập $Y$. Khi đó rõ ràng cùng một tập $Y$ sẽ được tính đến trong việc tính $ans(X)$ của $\binom{|Y|}{k}$ tập với cùng dấu $(-1)^{|Y| - k}$.

$$ ans = \sum_{Y ~ : ~ |Y| \ge k} (-1)^{|Y|-k} \cdot \binom{|Y|}{k} \cdot f(Y) $$

Giờ lời giải của ta có độ phức tạp tiệm cận $O(2^n \cdot n)$.

Bây giờ ta giải phiên bản thứ hai của bài toán: tìm số xâu khớp với **ít nhất** $k$ mẫu.

Dĩ nhiên, ta có thể chỉ dùng lời giải của phiên bản thứ nhất rồi cộng thêm đáp số cho các tập có kích thước lớn hơn $k$. Tuy nhiên, có thể nhận thấy rằng trong bài này, một tập $Y$ kích thước $|Y|$ được xét trong công thức của mọi tập con của $Y$ có kích thước $\ge k$. Vì vậy, ta có thể viết phần biểu thức được nhân với $f(Y)$ dưới dạng:


$$ (-1)^{|Y|-k} \cdot \binom{|Y|}{k} + (-1)^{|Y|-k-1} \cdot \binom{|Y|}{k+1} + (-1)^{|Y|-k-2} \cdot \binom{|Y|}{k+2} + \cdots + (-1)^{|Y|-|Y|} \cdot \binom{|Y|}{|Y|} $$

Tra sách của Graham (Graham, Knuth, Patashnik. "Concrete mathematics" [1998]), ta thấy một công thức quen thuộc về [hệ số nhị thức](binomial-coefficients.md):

$$ \sum_{k=0}^m (-1)^k \cdot \binom{n}{k} = (-1)^m \cdot \binom{n-1}{m} $$

Áp dụng vào đây, ta thấy toàn bộ tổng các hệ số nhị thức được rút gọn thành:

$$ (-1)^{|Y|-k} \cdot \binom{|Y|-1}{|Y|-k} $$

Như vậy, với bài này ta cũng được lời giải có độ phức tạp tiệm cận $O(2^n \cdot n)$:

$$ ans = \sum_{Y ~ : ~ |Y| \ge k} (-1)^{|Y|-k} \cdot \binom{|Y|-1}{|Y|-k} \cdot f(Y) $$

### Số cách đi từ một ô đến ô khác { #the-number-of-ways-of-going-from-a-cell-to-another }

Cho một bảng $n \times m$, trong đó có $k$ ô là tường không đi qua được. Ban đầu robot ở ô $(1,1)$ (góc dưới bên trái). Robot chỉ được đi sang phải hoặc đi lên, và cuối cùng phải đến ô $(n,m)$ mà tránh mọi chướng ngại vật. Cần đếm số cách để nó làm được điều đó.

Giả sử kích thước $n$ và $m$ rất lớn (chẳng hạn $10^9$), còn số $k$ nhỏ (khoảng $100$).

Trước mắt, sắp xếp các chướng ngại vật theo tọa độ $x$, nếu bằng nhau thì theo tọa độ $y$.

Đồng thời, ta cũng học cách giải bài toán không có chướng ngại vật: tức là đếm số cách đi từ một ô đến ô khác. Theo một trục, ta cần đi qua $x$ ô, còn theo trục kia là $y$ ô. Từ tổ hợp đơn giản, ta được công thức dùng [hệ số nhị thức](binomial-coefficients.md):

$$\binom{x+y}{x}$$

Bây giờ, để đếm số cách đi từ một ô đến ô khác mà tránh mọi chướng ngại vật, ta có thể dùng bao hàm - loại trừ để giải bài toán ngược: đếm số cách đi qua bảng mà giẫm lên một tập con các chướng ngại vật (rồi trừ nó khỏi tổng số cách).

Khi duyệt qua một tập con các chướng ngại vật mà ta sẽ giẫm lên, để đếm số cách làm điều này, chỉ cần nhân số đường đi từ ô xuất phát đến chướng ngại vật đầu tiên được chọn, từ chướng ngại vật đầu tiên đến chướng ngại vật thứ hai, và cứ thế, rồi cộng số này vào đáp số hoặc trừ đi theo công thức bao hàm - loại trừ chuẩn.

Tuy nhiên, cách này vẫn có độ phức tạp không đa thức $O(2^k \cdot k)$.

Sau đây là lời giải đa thức:

Ta dùng quy hoạch động. Để tiện, thêm (1,1) vào đầu và (n,m) vào cuối mảng chướng ngại vật. Ta tính các số $d[i]$: số cách đi từ điểm xuất phát (chỉ số $0$) đến chỉ số $i$ mà không giẫm lên bất kỳ chướng ngại vật nào khác (tất nhiên trừ $i$). Ta tính số này cho mọi ô chướng ngại vật và cả ô kết thúc.

Tạm quên các chướng ngại vật và chỉ đếm số đường đi từ ô $0$ đến $i$. Ta cần xét một số đường đi "xấu", là những đường đi qua chướng ngại vật, và trừ chúng khỏi tổng số cách đi từ $0$ đến $i$.

Khi xét một chướng ngại vật $t$ nằm giữa $0$ và $i$ ($0 < t < i$) mà ta có thể giẫm lên, ta xét các đường đi từ $0$ đến $i$ qua $t$ trong đó $t$ là **chướng ngại vật đầu tiên giữa điểm xuất phát và $i$**. Số đường đi này tính bằng $d[t]$ nhân với số đường đi bất kỳ từ $t$ đến $i$. Cộng lại theo mọi $t$ nằm giữa $0$ và $i$, ta được số cách đi "xấu".

Ta tính được $d[i]$ trong $O(k)$ với $O(k)$ chướng ngại vật, nên lời giải này có độ phức tạp $O(k^2)$.

### Số bộ bốn nguyên tố cùng nhau { #the-number-of-coprime-quadruples }

Cho $n$ số: $a_1, a_2, \ldots, a_n$. Cần đếm số cách chọn ra bốn số sao cho ước chung lớn nhất của cả bốn số bằng một.

Ta giải bài toán ngược: tính số bộ bốn "xấu", tức là các bộ bốn mà mọi số đều chia hết cho một số $d > 1$.

Ta dùng nguyên lý bao hàm - loại trừ, lấy tổng theo các ước không có nhân tử chính phương (square-free) $d > 1$, tức là tích của các số nguyên tố phân biệt. Các ước có nhân tử chính phương không ứng với giao mới nào của các điều kiện chia hết cho số nguyên tố, và không được tính riêng.

$$ans = \sum_{\substack{d \ge 2 \\ d\text{ square-free}}} (-1)^{deg(d)-1} \cdot f(d)$$

trong đó $deg(d)$ là số các số nguyên tố phân biệt trong phân tích của số $d$, còn $f(d)$ là số bộ bốn chia hết cho $d$.

Để tính hàm $f(d)$, bạn chỉ cần đếm số bội của $d$ (như đã nêu ở một bài trước) rồi dùng [hệ số nhị thức](binomial-coefficients.md) để đếm số cách chọn bốn trong số đó.

Như vậy, dùng công thức bao hàm - loại trừ, ta cộng số nhóm bốn chia hết cho một số nguyên tố, rồi trừ đi số bộ bốn chia hết cho tích hai số nguyên tố, cộng số bộ bốn chia hết cho ba số nguyên tố, v.v.


### Số bộ ba điều hòa { #the-number-of-harmonic-triplets }

Cho một số $n \le 10^6$. Cần đếm số bộ ba $2 \le a < b < c \le n$ thỏa mãn một trong các điều kiện sau:

* hoặc ${\rm gcd}(a,b) = {\rm gcd}(a,c) = {\rm gcd}(b,c) = 1$,
* hoặc ${\rm gcd}(a,b) > 1, {\rm gcd}(a,c) > 1, {\rm gcd}(b,c) > 1$.

Trước hết, chuyển ngay sang bài toán ngược, tức là đếm số bộ ba không điều hòa.

Thứ hai, để ý rằng mọi bộ ba không điều hòa đều gồm một cặp số nguyên tố cùng nhau và một số thứ ba không nguyên tố cùng nhau với ít nhất một số trong cặp đó.

Do đó, số bộ ba không điều hòa chứa $i$ bằng số các số nguyên từ $2$ đến $n$ nguyên tố cùng nhau với $i$ nhân với số các số nguyên không nguyên tố cùng nhau với $i$.

<!-- vi:them -->
> **Ghi chú của người dịch:** Phát biểu trên chưa chính xác: tích này đếm các bộ ba không điều hòa trong đó $i$ nguyên tố cùng nhau với đúng một trong hai số còn lại, chứ không phải mọi bộ ba chứa $i$.
<!-- /vi:them -->

Hoặc $gcd(a,b) = 1 \wedge gcd(a,c) > 1 \wedge gcd(b,c) > 1$

hoặc $gcd(a,b) = 1 \wedge gcd(a,c) = 1 \wedge gcd(b,c) > 1$

Trong cả hai trường hợp này, bộ ba sẽ được đếm hai lần. Trường hợp thứ nhất được đếm khi $i = a$ và khi $i = b$. Trường hợp thứ hai được đếm khi $i = b$ và khi $i = c$. Vì vậy, để tính số bộ ba không điều hòa, ta lấy tổng phép tính này theo mọi $i$ từ $2$ đến $n$ rồi chia cho $2$.

Giờ việc còn lại là học cách đếm số các số nguyên tố cùng nhau với $i$ trong đoạn $[2;n]$. Mặc dù bài này đã được nhắc đến, lời giải ở trên không phù hợp ở đây: nó đòi hỏi phân tích từng số nguyên từ $2$ đến $n$ ra thừa số nguyên tố, rồi duyệt mọi tập con của các số nguyên tố đó.

Có thể làm nhanh hơn bằng cách cải biên sàng Eratosthenes như sau:

1. Trước tiên, ta tìm mọi số trong đoạn $[2;n]$ mà phân tích thừa số nguyên tố không chứa thừa số nào hai lần. Với các số này, ta cũng cần biết chúng có bao nhiêu thừa số.
    * Để làm điều này, ta duy trì mảng $deg[i]$ lưu số các số nguyên tố trong phân tích của $i$, và mảng $good[i]$ đánh dấu xem $i$ có chứa mỗi thừa số nhiều nhất một lần ($good[i] = 1$) hay không ($good[i] = 0$). Khi duyệt từ $2$ đến $n$, nếu gặp một số có $deg$ bằng $0$ thì đó là số nguyên tố và $deg$ của nó là $1$.
    * Trong sàng Eratosthenes, ta duyệt $i$ từ $2$ đến $n$. Khi xử lý một số nguyên tố, ta đi qua mọi bội của nó và tăng $deg[]$ của chúng. Nếu một trong các bội này là bội của bình phương của $i$ thì ta đặt $good$ thành false.

2. Thứ hai, ta cần tính đáp số cho mọi $i$ từ $2$ đến $n$, tức là mảng $cnt[]$: số các số nguyên không nguyên tố cùng nhau với $i$.
    * Để làm điều này, hãy nhớ lại cách công thức bao hàm - loại trừ hoạt động. Thực ra ở đây ta cài đặt cùng ý tưởng đó, nhưng với logic đảo ngược: ta duyệt qua một thành phần (một tích các số nguyên tố trong phân tích) rồi cộng hoặc trừ hạng tử của nó trong công thức bao hàm - loại trừ cho từng bội của nó.
    * Vậy giả sử ta đang xử lý một số $i$ có $good[i] = true$, tức là nó tham gia vào công thức bao hàm - loại trừ. Duyệt mọi số là bội của $i$, và cộng $\lfloor n/i \rfloor$ vào $cnt[]$ của chúng hoặc trừ đi (dấu phụ thuộc vào $deg[i]$: nếu $deg[i]$ lẻ thì phải cộng, ngược lại thì trừ).

Dưới đây là cài đặt C++:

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

Độ phức tạp tiệm cận của lời giải là $O(n \log n)$, vì với hầu hết mọi số đến $n$, ta thực hiện $n/i$ lần lặp trong vòng lặp lồng.

### Số hoán vị không có điểm bất động (hoán vị xáo trộn) { #the-number-of-permutations-without-fixed-points-derangements }

Chứng minh rằng số hoán vị độ dài $n$ không có điểm bất động (tức không có số $i$ nào ở vị trí $i$, còn gọi là hoán vị xáo trộn, derangement) bằng số sau:

$$n! - \binom{n}{1} \cdot (n-1)! + \binom{n}{2} \cdot (n-2)! - \binom{n}{3} \cdot (n-3)! + \cdots \pm \binom{n}{n} \cdot (n-n)! $$

và xấp xỉ bằng:

$$ \frac{ n! }{ e } $$

(nếu làm tròn biểu thức này đến số nguyên gần nhất, bạn sẽ được đúng số hoán vị không có điểm bất động)

Gọi $A_k$ là tập các hoán vị độ dài $n$ có điểm bất động tại vị trí $k$ ($1 \le k \le n$) (tức là phần tử $k$ nằm ở vị trí $k$).

Giờ ta dùng công thức bao hàm - loại trừ để đếm số hoán vị có ít nhất một điểm bất động. Muốn vậy, ta cần học cách đếm kích thước giao của các tập $A_i$, như sau:

$$\begin{eqnarray}
\left| A_p \right| &=& (n-1)!\ , \\
\left| A_p \cap A_q \right| &=& (n-2)!\ , \\
\left| A_p \cap A_q \cap A_r \right| &=& (n-3)!\ , \\
\cdots ,
\end{eqnarray}$$

vì nếu biết số điểm bất động bằng $x$ thì ta đã biết vị trí của $x$ phần tử trong hoán vị, còn tất cả $(n-x)$ phần tử khác có thể đặt ở bất kỳ đâu.

Thay vào công thức bao hàm - loại trừ, và lưu ý rằng số cách chọn một tập con kích thước $x$ từ tập $n$ phần tử bằng $\binom{n}{x}$, ta được công thức tính số hoán vị có ít nhất một điểm bất động:

$$\binom{n}{1} \cdot (n-1)! - \binom{n}{2} \cdot (n-2)! + \binom{n}{3} \cdot (n-3)! - \cdots \pm \binom{n}{n} \cdot (n-n)! $$

Khi đó số hoán vị không có điểm bất động bằng:

$$n! - \binom{n}{1} \cdot (n-1)! + \binom{n}{2} \cdot (n-2)! - \binom{n}{3} \cdot (n-3)! + \cdots \pm \binom{n}{n} \cdot (n-n)! $$

Rút gọn biểu thức này, ta được **biểu thức chính xác và xấp xỉ cho số hoán vị không có điểm bất động**:

$$ n! \left( 1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \cdots \pm \frac{1}{n!} \right ) \approx \frac{n!}{e} $$

(vì tổng trong ngoặc là $n+1$ số hạng đầu trong khai triển chuỗi Taylor của $e^{-1}$)

Đáng lưu ý là một bài toán tương tự cũng giải được theo cách này: khi bạn cần các điểm bất động không nằm trong $m$ phần tử đầu tiên của hoán vị (chứ không phải trong tất cả, như bài ta vừa giải). Công thức thu được giống công thức chính xác ở trên, nhưng chỉ lấy tổng đến $m$ thay vì $n$.

<!-- vi:them -->
> **Ghi chú của người dịch:** Cụ thể, đáp số là $\sum_{x=0}^{m} (-1)^x \binom{m}{x} (n-x)!$. Không thể chỉ cắt biểu thức rút gọn $n! \left( 1 - \frac{1}{1!} + \cdots \right)$ ở số hạng $\frac{1}{m!}$.
<!-- /vi:them -->

## Bài tập luyện tập { #practice-problems }

Danh sách các bài có thể giải bằng nguyên lý bao hàm - loại trừ:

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