---
tags:
  - Translated
e_maxx_link: ternary_search
---	

# Tìm kiếm tam phân { #ternary-search }

Cho một hàm $f(x)$ đơn đỉnh (unimodal) trên khoảng $[l, r]$. Hàm đơn đỉnh nghĩa là một trong hai hành vi của hàm: 

1. Hàm tăng nghiêm ngặt trước, đạt cực đại (tại một điểm hoặc trên một khoảng), rồi giảm nghiêm ngặt.

2. Hàm giảm nghiêm ngặt trước, đạt cực tiểu, rồi tăng nghiêm ngặt.

Trong bài này, ta giả sử trường hợp thứ nhất.
Trường hợp thứ hai hoàn toàn đối xứng với trường hợp thứ nhất.

Nhiệm vụ là tìm cực đại của hàm $f(x)$ trên khoảng $[l, r]$.

## Thuật toán { #algorithm }

Xét hai điểm bất kỳ $m_1$ và $m_2$ trong khoảng này: $l < m_1 < m_2 < r$. Ta đánh giá hàm tại $m_1$ và $m_2$, tức là tìm giá trị $f(m_1)$ và $f(m_2)$. Bây giờ, ta có một trong ba khả năng:

-   $f(m_1) < f(m_2)$

    Cực đại cần tìm không thể nằm ở phía bên trái của $m_1$, tức trên khoảng $[l, m_1]$, vì hoặc cả hai điểm $m_1$ và $m_2$, hoặc chỉ $m_1$, đều thuộc vùng hàm đang tăng. Trong cả hai trường hợp, điều này nghĩa là ta phải tìm cực đại trên đoạn $[m_1, r]$.

-   $f(m_1) > f(m_2)$

    Tình huống này đối xứng với tình huống trước: cực đại không thể nằm ở phía bên phải của $m_2$, tức trên khoảng $[m_2, r]$, và không gian tìm kiếm thu nhỏ còn đoạn $[l, m_2]$.

-   $f(m_1) = f(m_2)$

    Ta thấy rằng hoặc cả hai điểm này đều thuộc vùng giá trị hàm đạt cực đại, hoặc $m_1$ nằm trong vùng giá trị tăng và $m_2$ nằm trong vùng giá trị giảm (ở đây ta đã dùng tính nghiêm ngặt của việc hàm tăng/giảm). Như vậy, không gian tìm kiếm thu nhỏ còn $[m_1, m_2]$. Để đơn giản hóa code, trường hợp này có thể gộp với bất kỳ trường hợp nào trước đó.

Như vậy, dựa trên phép so sánh giá trị tại hai điểm trong, ta có thể thay khoảng hiện tại $[l, r]$ bằng một khoảng mới, ngắn hơn $[l^\prime, r^\prime]$. Áp dụng lặp lại thủ tục mô tả cho khoảng, ta có thể thu được một khoảng ngắn tùy ý. Cuối cùng, độ dài của nó sẽ nhỏ hơn một hằng số định trước (độ chính xác), và quá trình có thể dừng lại. Đây là một phương pháp số, nên ta có thể giả sử rằng sau đó hàm đạt cực đại tại mọi điểm của khoảng cuối cùng $[l, r]$. Không mất tính tổng quát, ta có thể lấy $f(l)$ làm giá trị trả về.

Ta không đặt ràng buộc nào lên cách chọn các điểm $m_1$ và $m_2$. Cách chọn này sẽ quyết định tốc độ hội tụ và độ chính xác của cài đặt. Cách phổ biến nhất là chọn các điểm sao cho chúng chia khoảng $[l, r]$ thành ba phần bằng nhau. Khi đó, ta có

$$m_1 = l + \frac{(r - l)}{3}$$

$$m_2 = r - \frac{(r - l)}{3}$$ 

Nếu $m_1$ và $m_2$ được chọn gần nhau hơn, tốc độ hội tụ sẽ tăng nhẹ.

### Phân tích thời gian chạy { #run-time-analysis }

$$T(n) = T({2n}/{3}) + O(1) = \Theta(\log n)$$

Có thể hình dung như sau: mỗi lần sau khi đánh giá hàm tại $m_1$ và $m_2$, ta về cơ bản bỏ qua khoảng một phần ba của khoảng, bên trái hoặc bên phải. Như vậy kích thước không gian tìm kiếm còn ${2n}/{3}$ so với ban đầu. 

Áp dụng [định lý Master](https://en.wikipedia.org/wiki/Master_theorem_(analysis_of_algorithms)), ta được ước lượng độ phức tạp mong muốn.

### Trường hợp tham số nguyên { #the-case-of-the-integer-arguments }

Nếu $f(x)$ nhận tham số nguyên, khoảng $[l, r]$ trở nên rời rạc. Vì ta không đặt ràng buộc nào lên cách chọn $m_1$ và $m_2$, tính đúng đắn của thuật toán không bị ảnh hưởng. $m_1$ và $m_2$ vẫn có thể được chọn để chia $[l, r]$ thành 3 phần gần bằng nhau.

Điểm khác biệt nằm ở tiêu chí dừng của thuật toán. Tìm kiếm tam phân sẽ phải dừng khi $(r - l) < 3$, vì trong trường hợp đó ta không còn chọn được $m_1$ và $m_2$ khác nhau cũng như khác $l$ và $r$ nữa, và điều này có thể gây vòng lặp vô hạn. Khi $(r - l) < 3$, tập các điểm ứng viên còn lại $(l, l + 1, \ldots, r)$ cần được kiểm tra để tìm điểm cho giá trị $f(x)$ lớn nhất.

### Tìm kiếm tiết diện vàng { #golden-section-search }

Trong một số trường hợp, việc tính $f(x)$ có thể khá chậm, nhưng giảm số vòng lặp là bất khả thi do vấn đề độ chính xác. May mắn là có thể chỉ tính $f(x)$ một lần trong mỗi vòng lặp (trừ vòng đầu tiên).

Để thấy cách làm, hãy xem lại phương pháp chọn $m_1$ và $m_2$. Giả sử ta chọn $m_1$ và $m_2$ trên $[l, r]$ sao cho $\frac{r - l}{r - m_1} = \frac{r - l}{m_2 - l} = \varphi$ với $\varphi$ là một hằng số nào đó. Để giảm lượng tính toán, ta muốn chọn $\varphi$ sao cho ở vòng lặp tiếp theo một trong hai điểm đánh giá mới $m_1'$, $m_2'$ sẽ trùng với $m_1$ hoặc $m_2$, nhờ đó ta có thể dùng lại giá trị hàm đã tính.

Giờ giả sử sau vòng lặp hiện tại ta đặt $l = m_1$. Khi đó điểm $m_1'$ sẽ thỏa $\frac{r - m_1}{r - m_1'} = \varphi$. Ta muốn điểm này trùng với $m_2$, nghĩa là $\frac{r - m_1}{r - m_2} = \varphi$.

Nhân hai vế của $\frac{r - m_1}{r - m_2} = \varphi$ với $\frac{r - m_2}{r - l}$ ta được $\frac{r - m_1}{r - l} = \varphi\frac{r - m_2}{r - l}$. Lưu ý rằng $\frac{r - m_1}{r - l} = \frac{1}{\varphi}$ và $\frac{r - m_2}{r - l} = \frac{r - l + l - m_2}{r - l} = 1 - \frac{1}{\varphi}$. Thay vào và nhân với $\varphi$, ta được phương trình sau:

$\varphi^2 - \varphi - 1 = 0$

Đây là phương trình tiết diện vàng nổi tiếng. Giải nó cho $\frac{1 \pm \sqrt{5}}{2}$. Vì $\varphi$ phải dương, ta được $\varphi = \frac{1 + \sqrt{5}}{2}$. Áp dụng cùng lập luận cho trường hợp ta đặt $r = m_2$ và muốn $m_2'$ trùng với $m_1$, ta cũng được cùng giá trị $\varphi$. Vậy nếu ta chọn $m_1 = l + \frac{r - l}{1 + \varphi}$ và $m_2 = r - \frac{r - l}{1 + \varphi}$, ở mỗi vòng lặp ta có thể dùng lại một trong các giá trị $f(x)$ đã tính ở vòng trước.

## Cài đặt { #implementation }

```cpp
double ternary_search(double l, double r) {
	double eps = 1e-9;				//đặt giới hạn sai số ở đây
	while (r - l > eps) {
		double m1 = l + (r - l) / 3;
		double m2 = r - (r - l) / 3;
		double f1 = f(m1);		//đánh giá hàm tại m1
		double f2 = f(m2);		//đánh giá hàm tại m2
		if (f1 < f2)
			l = m1;
		else
			r = m2;
	}
	return f(l);					//trả về cực đại của f(x) trên [l, r]
}
```

Ở đây `eps` thực ra là sai số tuyệt đối (không tính đến sai số do việc tính hàm không chính xác).

Thay vì tiêu chí `r - l > eps`, ta có thể chọn một số vòng lặp cố định làm tiêu chí dừng. Số vòng lặp nên được chọn để đảm bảo độ chính xác yêu cầu. Thông thường, trong hầu hết các bài lập trình thi đấu giới hạn sai số là ${10}^{-6}$ nên 200 - 300 vòng lặp là đủ. Ngoài ra, số vòng lặp không phụ thuộc vào giá trị của $l$ và $r$, nên số vòng lặp tương ứng với sai số tương đối yêu cầu.

## Bài tập { #practice-problems }

- [Codeforces - New Bakery](https://codeforces.com/problemset/problem/1978/B)
- [Codechef - Race time](https://www.codechef.com/problems/AMCS03)
- [Hackerearth - Rescuer](https://www.hackerearth.com/problem/algorithm/rescuer-2d2495cb/)
- [Spoj - Building Construction](http://www.spoj.com/problems/KOPC12A/)
- [Codeforces - Weakness and Poorness](http://codeforces.com/problemset/problem/578/C)
* [LOJ - Closest Distance](http://lightoj.com/volume_showproblem.php?problem=1146)
* [GYM - Dome of Circus (D)](http://codeforces.com/gym/101309)
* [UVA - Galactic Taxes](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4898)
* [GYM - Chasing the Cheetahs (A)](http://codeforces.com/gym/100829)
* [UVA - 12197 - Trick or Treat](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3349)
* [SPOJ - Building Construction](http://www.spoj.com/problems/KOPC12A/)
* [Codeforces - Devu and his Brother](https://codeforces.com/problemset/problem/439/D)
* [Codechef - Is This JEE ](https://www.codechef.com/problems/ICM2003)
* [Codeforces - Restorer Distance](https://codeforces.com/contest/1355/problem/E)
* [TIMUS 1058 Chocolate](https://acm.timus.ru/problem.aspx?space=1&num=1058)
* [TIMUS 1436 Billboard](https://acm.timus.ru/problem.aspx?space=1&num=1436)
* [TIMUS 1451 Beerhouse Tale](https://acm.timus.ru/problem.aspx?space=1&num=1451)
* [TIMUS 1719 Kill the Shaitan-Boss](https://acm.timus.ru/problem.aspx?space=1&num=1719)
* [TIMUS 1913 Titan Ruins: Alignment of Forces](https://acm.timus.ru/problem.aspx?space=1&num=1913)
