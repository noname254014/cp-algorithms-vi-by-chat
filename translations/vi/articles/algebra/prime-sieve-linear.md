---
tags:
  - Translated
e_maxx_link: prime_sieve_linear
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/prime-sieve-linear.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Sàng tuyến tính

Cho số $n$, hãy tìm tất cả số nguyên tố trong đoạn $[2;n]$.

Cách giải tiêu chuẩn là dùng [sàng Eratosthenes](sieve-of-eratosthenes.md). Thuật toán này rất đơn giản và có độ phức tạp $O(n \log \log n)$.

Có nhiều thuật toán đã biết có thời gian chạy dưới tuyến tính (tức $o(n)$), nhưng thuật toán dưới đây đáng chú ý vì đơn giản: nó không phức tạp hơn sàng Eratosthenes cổ điển.

Ngoài ra, thuật toán này còn tính **phân tích thừa số nguyên tố của mọi số** trong đoạn $[2; n]$ như một kết quả phụ, điều có thể hữu ích trong nhiều ứng dụng thực tế.

Nhược điểm của thuật toán là cần nhiều bộ nhớ hơn sàng Eratosthenes cổ điển: nó cần một mảng gồm $n$ số, trong khi sàng Eratosthenes cổ điển chỉ cần $n$ bit bộ nhớ (ít hơn 32 lần).

Vì vậy, thuật toán này chỉ phù hợp với các giá trị cỡ $10^7$ trở xuống.

Thuật toán do Paul Pritchard đề xuất. Đây là một biến thể của Thuật toán 3.3 trong (Pritchard, 1987; xem tài liệu tham khảo ở cuối bài).

## Thuật toán

Mục tiêu là tính **ước nguyên tố nhỏ nhất** $lp[i]$ cho mọi số $i$ trong đoạn $[2; n]$.

Ngoài ra, ta cần lưu danh sách tất cả số nguyên tố đã tìm được; gọi danh sách đó là $pr[]$.

Khởi tạo các giá trị $lp[i]$ bằng 0, tức tạm xem mọi số đều là số nguyên tố. Trong quá trình chạy thuật toán, mảng này sẽ dần được điền.

Tiếp theo, duyệt các số từ 2 đến $n$. Với số hiện tại $i$, có hai trường hợp:

- $lp[i] = 0$: điều này có nghĩa $i$ là số nguyên tố, tức ta chưa tìm thấy ước nhỏ hơn nào của nó. Vì vậy, đặt $lp[i] = i$ và thêm $i$ vào cuối danh sách $pr[]$.

- $lp[i] \neq 0$: điều này có nghĩa $i$ là hợp số và ước nguyên tố nhỏ nhất của nó là $lp[i]$.

Trong cả hai trường hợp, ta cập nhật các giá trị $lp[]$ của những số chia hết cho $i$. Mục tiêu là làm sao để mỗi giá trị $lp[]$ của một số chỉ được gán nhiều nhất một lần. Ta thực hiện như sau:

Xét các số $x_j = i \cdot p_j$, trong đó $p_j$ là mọi số nguyên tố không vượt quá $lp[i]$ (vì vậy ta cần lưu danh sách các số nguyên tố).

Với mỗi số dạng đó, đặt giá trị mới $lp[x_j] = p_j$.

Chứng minh tính đúng đắn và độ phức tạp của thuật toán được trình bày sau phần cài đặt.

## Cài đặt

```cpp
const int N = 10000000;
vector<int> lp(N+1);
vector<int> pr;
 
for (int i=2; i <= N; ++i) {
	if (lp[i] == 0) {
		lp[i] = i;
		pr.push_back(i);
	}
	for (int j = 0; i * pr[j] <= N; ++j) {
		lp[i * pr[j]] = pr[j];
		if (pr[j] == lp[i]) {
			break;
		}
	}
}
```

## Chứng minh tính đúng đắn

Ta cần chứng minh thuật toán gán đúng mọi giá trị $lp[]$ và mỗi giá trị được gán đúng một lần. Khi đó, thuật toán có thời gian chạy tuyến tính, vì các thao tác còn lại hiển nhiên chạy trong $O(n)$.

Lưu ý rằng mỗi số $i$ có đúng một biểu diễn dạng:

$$i = lp [i] \cdot x,$$

trong đó $lp[i]$ là ước nguyên tố nhỏ nhất của $i$, còn số $x$ không có thừa số nguyên tố nào nhỏ hơn $lp[i]$, tức là:

$$lp [i] \le lp [x].$$

Bây giờ so sánh điều này với các thao tác của thuật toán: với mỗi $x$, thuật toán duyệt mọi số nguyên tố có thể nhân với $x$, tức tất cả số nguyên tố không vượt quá $lp[x]$, để tạo ra các số có dạng như trên.

Do đó, thuật toán duyệt qua mỗi hợp số đúng một lần và gán giá trị $lp[]$ chính xác. Đpcm.

## Thời gian chạy và bộ nhớ

Mặc dù thời gian chạy $O(n)$ tốt hơn $O(n \log \log n)$ của sàng Eratosthenes cổ điển, chênh lệch giữa hai thuật toán không lớn. Trên thực tế, sàng tuyến tính chạy nhanh xấp xỉ một cách cài đặt thông thường của sàng Eratosthenes.

So với các phiên bản tối ưu của sàng Eratosthenes, chẳng hạn sàng phân đoạn, thuật toán này chậm hơn nhiều.

Xét yêu cầu bộ nhớ: thuật toán cần một mảng $lp[]$ độ dài $n$ và một mảng $pr[]$ độ dài $\frac n {\ln n}$. Vì vậy, thoạt nhìn thuật toán này có vẻ kém hơn sàng cổ điển ở mọi mặt.

Tuy nhiên, ưu điểm bù lại là thuật toán tính được mảng $lp[]$, nhờ đó có thể phân tích thừa số của mọi số trong đoạn $[2; n]$ với thời gian tỷ lệ theo kích thước của phép phân tích. Hơn nữa, chỉ cần thêm một mảng là có thể tránh phép chia khi tìm phân tích thừa số.

Biết phân tích thừa số của mọi số rất hữu ích trong một số bài toán; đây là một trong số ít thuật toán cho phép tìm các phân tích đó trong thời gian tuyến tính.

## Tài liệu tham khảo

- Paul Pritchard, **Linear Prime-Number Sieves: a Family Tree**, Science of Computer Programming, tập 9 (1987), tr. 17–35.
