---
tags:
  - Translated
e_maxx_link: ternary_search
---	

# Tìm kiếm tam phân (Ternary Search) { #ternary-search }

Ta được cho một hàm $f(x)$ đơn điệu (unimodal) trên đoạn $[l, r]$. Hàm đơn điệu nghĩa là hàm có một trong hai hành vi sau:

1. Hàm tăng nghiêm ngặt trước, đạt cực đại (tại một điểm hoặc trên một đoạn), rồi giảm nghiêm ngặt.

2. Hàm giảm nghiêm ngặt trước, đạt cực tiểu, rồi tăng nghiêm ngặt.

Trong bài này, ta sẽ giả sử trường hợp thứ nhất.
Trường hợp thứ hai hoàn toàn đối xứng với trường hợp thứ nhất.

Nhiệm vụ là tìm cực đại của hàm $f(x)$ trên đoạn $[l, r]$.

## Thuật toán { #algorithm }

Xét hai điểm bất kỳ $m_1$ và $m_2$ trong đoạn này: $l < m_1 < m_2 < r$. Ta tính giá trị của hàm tại $m_1$ và $m_2$, tức là tìm $f(m_1)$ và $f(m_2)$. Khi đó có một trong ba khả năng:

-   $f(m_1) < f(m_2)$

    Cực đại cần tìm không thể nằm ở bên trái $m_1$, tức là trên đoạn $[l, m_1]$, vì hoặc cả hai điểm $m_1$ và $m_2$, hoặc chỉ mình $m_1$ thuộc vùng mà hàm đang tăng. Trong cả hai trường hợp, điều này có nghĩa là ta phải tìm cực đại trên đoạn $[m_1, r]$.

-   $f(m_1) > f(m_2)$

    Tình huống này đối xứng với tình huống trước: cực đại không thể nằm ở bên phải $m_2$, tức là trên đoạn $[m_2, r]$, và không gian tìm kiếm được thu nhỏ còn đoạn $[l, m_2]$.

-   $f(m_1) = f(m_2)$

    Ta thấy rằng hoặc cả hai điểm này đều thuộc vùng mà giá trị hàm đạt cực đại, hoặc $m_1$ nằm trong vùng hàm tăng và $m_2$ nằm trong vùng hàm giảm (ở đây ta dùng tính tăng/giảm nghiêm ngặt của hàm). Như vậy, không gian tìm kiếm được thu nhỏ còn $[m_1, m_2]$. Để đơn giản hóa code, trường hợp này có thể gộp với bất kỳ trường hợp nào ở trên.

Như vậy, dựa trên việc so sánh giá trị tại hai điểm trong, ta có thể thay đoạn hiện tại $[l, r]$ bằng một đoạn mới ngắn hơn $[l^\prime, r^\prime]$. Áp dụng lặp lại thủ tục này cho đoạn mới, ta có thể thu được một đoạn ngắn tùy ý. Cuối cùng, độ dài của nó sẽ nhỏ hơn một hằng số định trước (độ chính xác), và quá trình có thể dừng lại. Đây là phương pháp số, nên ta có thể giả sử rằng sau đó hàm đạt cực đại tại mọi điểm của đoạn cuối cùng $[l, r]$. Không mất tính tổng quát, ta có thể lấy $f(l)$ làm giá trị trả về.

Ta không đặt ra ràng buộc nào cho việc chọn hai điểm $m_1$ và $m_2$. Cách chọn này sẽ quyết định tốc độ hội tụ và độ chính xác của cài đặt. Cách phổ biến nhất là chọn hai điểm sao cho chúng chia đoạn $[l, r]$ thành ba phần bằng nhau. Khi đó ta có

$$m_1 = l + \frac{(r - l)}{3}$$

$$m_2 = r - \frac{(r - l)}{3}$$ 

Nếu $m_1$ và $m_2$ được chọn gần nhau hơn, tốc độ hội tụ sẽ tăng lên đôi chút.

### Phân tích thời gian chạy { #run-time-analysis }

$$T(n) = T({2n}/{3}) + O(1) = \Theta(\log n)$$

Có thể hình dung như sau: mỗi lần sau khi tính hàm tại hai điểm $m_1$ và $m_2$, ta về cơ bản bỏ qua khoảng một phần ba của đoạn, là đoạn bên trái hoặc bên phải. Như vậy kích thước không gian tìm kiếm còn ${2n}/{3}$ so với ban đầu. 

Áp dụng [định lý Master](https://en.wikipedia.org/wiki/Master_theorem_(analysis_of_algorithms)), ta thu được ước lượng độ phức tạp mong muốn.

### Trường hợp đối số nguyên { #the-case-of-the-integer-arguments }

Nếu $f(x)$ nhận tham số nguyên, đoạn $[l, r]$ trở nên rời rạc. Vì ta không đặt ràng buộc nào cho việc chọn hai điểm $m_1$ và $m_2$, tính đúng đắn của thuật toán không bị ảnh hưởng. $m_1$ và $m_2$ vẫn có thể được chọn để chia $[l, r]$ thành 3 phần gần bằng nhau.

Khác biệt nằm ở tiêu chí dừng của thuật toán. Tìm kiếm tam phân sẽ phải dừng khi $(r - l) < 3$, vì trong trường hợp đó ta không còn chọn được $m_1$ và $m_2$ khác nhau và khác cả $l$ lẫn $r$, điều này có thể gây vòng lặp vô hạn. Khi $(r - l) < 3$, ta cần kiểm tra toàn bộ các điểm ứng viên còn lại $(l, l + 1, \ldots, r)$ để tìm điểm cho giá trị $f(x)$ lớn nhất.

### Tìm kiếm theo tỷ lệ vàng (Golden section search) { #golden-section-search }

Trong một số trường hợp, việc tính $f(x)$ có thể khá chậm, nhưng việc giảm số lần lặp là bất khả thi do vấn đề độ chính xác. May mắn là ta có thể chỉ tính $f(x)$ một lần duy nhất ở mỗi vòng lặp (trừ vòng đầu tiên).

Để thấy cách làm, hãy xem lại phương pháp chọn $m_1$ và $m_2$. Giả sử ta chọn $m_1$ và $m_2$ trên $[l, r]$ sao cho $\frac{r - l}{r - m_1} = \frac{r - l}{m_2 - l} = \varphi$, trong đó $\varphi$ là một hằng số nào đó. Để giảm lượng tính toán, ta muốn chọn $\varphi$ sao cho ở vòng lặp tiếp theo một trong hai điểm tính mới $m_1'$, $m_2'$ sẽ trùng với $m_1$ hoặc $m_2$, nhờ đó ta có thể dùng lại giá trị hàm đã tính.

Giờ giả sử sau vòng lặp hiện tại ta đặt $l = m_1$. Khi đó điểm $m_1'$ sẽ thỏa $\frac{r - m_1}{r - m_1'} = \varphi$. Ta muốn điểm này trùng với $m_2$, nghĩa là $\frac{r - m_1}{r - m_2} = \varphi$.

Nhân cả hai vế của $\frac{r - m_1}{r - m_2} = \varphi$ với $\frac{r - m_2}{r - l}$, ta thu được $\frac{r - m_1}{r - l} = \varphi\frac{r - m_2}{r - l}$. Lưu ý rằng $\frac{r - m_1}{r - l} = \frac{1}{\varphi}$ và $\frac{r - m_2}{r - l} = \frac{r - l + l - m_2}{r - l} = 1 - \frac{1}{\varphi}$. Thay vào và nhân với $\varphi$, ta thu được phương trình sau:

$\varphi^2 - \varphi - 1 = 0$

Đây là phương trình tỷ lệ vàng (golden section) nổi tiếng. Giải nó cho $\frac{1 \pm \sqrt{5}}{2}$. Vì $\varphi$ phải dương, ta có $\varphi = \frac{1 + \sqrt{5}}{2}$. Áp dụng cùng lập luận cho trường hợp ta đặt $r = m_2$ và muốn $m_2'$ trùng với $m_1$, ta cũng thu được cùng giá trị $\varphi$. Như vậy, nếu ta chọn $m_1 = l + \frac{r - l}{1 + \varphi}$ và $m_2 = r - \frac{r - l}{1 + \varphi}$, thì ở mỗi vòng lặp ta có thể dùng lại một trong các giá trị $f(x)$ đã tính ở vòng lặp trước.

## Cài đặt { #implementation }

```cpp
double ternary_search(double l, double r) {
	double eps = 1e-9;				//đặt ngưỡng sai số ở đây
	while (r - l > eps) {
		double m1 = l + (r - l) / 3;
		double m2 = r - (r - l) / 3;
		double f1 = f(m1);		//tính hàm tại m1
		double f2 = f(m2);		//tính hàm tại m2
		if (f1 < f2)
			l = m1;
		else
			r = m2;
	}
	return f(l);					//trả về cực đại của f(x) trên [l, r]
}
```

Ở đây `eps` thực chất là sai số tuyệt đối (không tính đến sai số do việc tính hàm không chính xác).

Thay vì tiêu chí `r - l > eps`, ta có thể chọn một số vòng lặp cố định làm tiêu chí dừng. Số vòng lặp nên được chọn để đảm bảo độ chính xác yêu cầu. Thông thường, trong hầu hết các bài thi lập trình, ngưỡng sai số là ${10}^{-6}$ nên 200 - 300 vòng lặp là đủ. Ngoài ra, số vòng lặp không phụ thuộc vào giá trị của $l$ và $r$, nên số vòng lặp tương ứng với sai số tương đối yêu cầu.

## Bài tập luyện tập { #practice-problems }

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
