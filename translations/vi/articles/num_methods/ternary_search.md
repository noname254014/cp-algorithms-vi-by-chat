---
tags:
  - Translated
e_maxx_link: ternary_search
---	

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/num_methods/ternary_search.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tìm kiếm tam phân

Cho một hàm $f(x)` đơn đỉnh trên một khoảng $[l, r]`. Theo hàm đơn đỉnh, ta hiểu một trong hai hành vi của hàm:

1. Hàm tăng nghiêm ngặt trước, đạt cực đại (tại một điểm hoặc trên một khoảng), rồi giảm nghiêm ngặt.

2. Hàm giảm nghiêm ngặt trước, đạt cực tiểu, rồi tăng nghiêm ngặt.

Trong bài viết này, ta sẽ giả sử kịch bản thứ nhất.
Kịch bản thứ hai hoàn toàn đối xứng với kịch bản thứ nhất.

Nhiệm vụ là tìm cực đại của hàm $f(x)` trên khoảng $[l, r]`.

## Thuật toán

Xét 2 điểm bất kỳ $m_1`, và $m_2` trong khoảng này: $l < m_1 < m_2 < r`. Ta đánh giá hàm tại $m_1` và $m_2`, tức tìm các giá trị $f(m_1)` và $f(m_2)`. Bây giờ, ta nhận được một trong ba khả năng:

-   $f(m_1) < f(m_2)`

    Cực đại mong muốn không thể nằm ở phía bên trái $m_1`, tức trên khoảng $[l, m_1]`, vì hoặc cả hai điểm $m_1` và $m_2` hoặc chỉ $m_1` thuộc vùng hàm tăng. Trong cả hai trường hợp, điều này nghĩa là ta phải tìm cực đại trong đoạn $[m_1, r]`.

-   $f(m_1) > f(m_2)`

    Tình huống này đối xứng với tình huống trước: cực đại không thể nằm ở phía bên phải $m_2`, tức trên khoảng $[m_2, r]`, và không gian tìm kiếm được thu về đoạn $[l, m_2]`.

-   $f(m_1) = f(m_2)`

    Ta có thể thấy rằng hoặc cả hai điểm này đều thuộc vùng giá trị hàm đạt cực đại, hoặc $m_1` nằm trong vùng giá trị tăng và $m_2` nằm trong vùng giá trị giảm (ở đây ta dùng tính nghiêm ngặt của việc hàm tăng/giảm). Như vậy, không gian tìm kiếm được thu về $[m_1, m_2]`. Để đơn giản hóa mã, trường hợp này có thể kết hợp với bất kỳ trường hợp nào trước.

Như vậy, dựa trên phép so sánh giá trị tại hai điểm trong, ta có thể thay khoảng hiện tại $[l, r]` bằng một khoảng mới, ngắn hơn $[l^\prime, r^\prime]`. Áp dụng lặp lại thủ tục mô tả cho khoảng, ta có thể thu được một khoảng ngắn tùy ý. Cuối cùng, độ dài của nó sẽ nhỏ hơn một hằng số định trước nhất định (độ chính xác), và quá trình có thể dừng lại. Đây là một phương pháp số, nên ta có thể giả sử rằng sau đó hàm đạt cực đại tại tất cả các điểm của khoảng cuối cùng $[l, r]`. Không mất tính tổng quát, ta có thể lấy $f(l)` làm giá trị trả về.

Ta không áp đặt ràng buộc nào cho việc chọn các điểm $m_1` và $m_2`. Lựa chọn này sẽ xác định tốc độ hội tụ và độ chính xác của cài đặt. Cách phổ biến nhất là chọn các điểm sao cho chúng chia khoảng $[l, r]` thành ba phần bằng nhau. Như vậy, ta có

$$m_1 = l + \frac{(r - l)}{3}$$

$$m_2 = r - \frac{(r - l)}{3}$$ 

Nếu $m_1` và $m_2` được chọn gần nhau hơn, tốc độ hội tụ sẽ tăng nhẹ.

### Phân tích thời gian chạy

$$T(n) = T({2n}/{3}) + O(1) = \Theta(\log n)$$

Nó có thể được hình dung như sau: mỗi lần sau khi đánh giá hàm tại các điểm $m_1` và $m_2`, về cơ bản ta đang bỏ qua khoảng một phần ba của khoảng, hoặc bên trái hoặc bên phải. Vậy kích thước không gian tìm kiếm là ${2n}/{3}` của kích thước ban đầu.

Áp dụng [định lý Master](https://en.wikipedia.org/wiki/Master_theorem_(analysis_of_algorithms)), ta nhận được ước lượng độ phức tạp mong muốn.

### Trường hợp tham số nguyên

Nếu $f(x)` nhận tham số nguyên, khoảng $[l, r]` trở thành rời rạc. Vì ta không áp đặt ràng buộc nào cho việc chọn các điểm $m_1` và $m_2`, tính đúng đắn của thuật toán không bị ảnh hưởng. $m_1` và $m_2` vẫn có thể được chọn để chia $[l, r]` thành 3 phần xấp xỉ bằng nhau.

Sự khác biệt nằm ở tiêu chí dừng của thuật toán. Tìm kiếm tam phân sẽ phải dừng khi $(r - l) < 3`, vì trong trường hợp đó ta không còn có thể chọn $m_1` và $m_2` khác nhau và khác $l` và $r`, và điều này có thể gây vòng lặp vô hạn. Khi $(r - l) < 3`, nhóm điểm ứng viên còn lại $(l, l + 1, \ldots, r)` cần được kiểm tra để tìm điểm tạo giá trị cực đại $f(x)`.

### Tìm kiếm tiết diện vàng

Trong một số trường hợp, việc tính $f(x)` có thể khá chậm, nhưng giảm số lần lặp là bất khả thi do các vấn đề về độ chính xác. May mắn là, có thể tính $f(x)` chỉ một lần ở mỗi lần lặp (trừ lần đầu).

Để xem cách làm điều này, hãy xem lại phương pháp chọn $m_1` và $m_2`. Giả sử ta chọn $m_1` và $m_2` trên $[l, r]` sao cho $\frac{r - l}{r - m_1} = \frac{r - l}{m_2 - l} = \varphi` trong đó $\varphi` là một hằng số nào đó. Để giảm lượng tính toán, ta muốn chọn $\varphi` sao cho ở lần lặp tiếp theo, một trong hai điểm đánh giá mới $m_1'`, $m_2'` sẽ trùng với $m_1` hoặc $m_2`, để ta có thể tái sử dụng giá trị hàm đã tính.

Bây giờ giả sử rằng sau lần lặp hiện tại ta đặt $l = m_1`. Khi đó điểm $m_1'` sẽ thỏa $\frac{r - m_1}{r - m_1'} = \varphi`. Ta muốn điểm này trùng với $m_2`, nghĩa là $\frac{r - m_1}{r - m_2} = \varphi`.

Nhân cả hai vế của $\frac{r - m_1}{r - m_2} = \varphi` với $\frac{r - m_2}{r - l}` ta nhận được $\frac{r - m_1}{r - l} = \varphi\frac{r - m_2}{r - l}`. Lưu ý rằng $\frac{r - m_1}{r - l} = \frac{1}{\varphi}` và $\frac{r - m_2}{r - l} = \frac{r - l + l - m_2}{r - l} = 1 - \frac{1}{\varphi}`. Thay điều đó và nhân với $\varphi`, ta nhận được phương trình sau:

$\varphi^2 - \varphi - 1 = 0`

Đây là phương trình tiết diện vàng nổi tiếng. Giải nó cho $\frac{1 \pm \sqrt{5}}{2}`. Vì $\varphi` phải dương, ta nhận được $\varphi = \frac{1 + \sqrt{5}}{2}`. Bằng cách áp dụng cùng logic cho trường hợp ta đặt $r = m_2` và muốn $m_2'` trùng với $m_1`, ta cũng nhận được cùng giá trị $\varphi`. Vậy, nếu ta chọn $m_1 = l + \frac{r - l}{1 + \varphi}` và $m_2 = r - \frac{r - l}{1 + \varphi}`, ở mỗi lần lặp ta có thể tái sử dụng một trong các giá trị $f(x)` đã tính ở lần lặp trước.

## Cài đặt

```cpp
double ternary_search(double l, double r) {
	double eps = 1e-9;				//set the error limit here
	while (r - l > eps) {
		double m1 = l + (r - l) / 3;
		double m2 = r - (r - l) / 3;
		double f1 = f(m1);		//evaluates the function at m1
		double f2 = f(m2);		//evaluates the function at m2
		if (f1 < f2)
			l = m1;
		else
			r = m2;
	}
	return f(l);					//return the maximum of f(x) in [l, r]
}
```

Ở đây `eps` thực ra là sai số tuyệt đối (không tính các sai số do tính hàm không chính xác).

Thay vì tiêu chí `r - l > eps`, ta có thể chọn một số lần lặp cố định làm tiêu chí dừng. Số lần lặp nên được chọn để đảm bảo độ chính xác yêu cầu. Thông thường, trong hầu hết các bài thi lập trình, giới hạn sai số là ${10}^{-6}` và do đó 200 - 300 lần lặp là đủ. Ngoài ra, số lần lặp không phụ thuộc vào giá trị của $l` và $r`, nên số lần lặp tương ứng với sai số tương đối yêu cầu.

## Bài tập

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
