---
tags:
  - Translated
e_maxx_link: prime_sieve_linear
---

# Sàng tuyến tính { #linear-sieve }

Cho một số $n$, hãy tìm tất cả các số nguyên tố trong đoạn $[2;n]$.

Cách chuẩn để giải bài toán này là dùng [sàng Eratosthenes](sieve-of-eratosthenes.md). Thuật toán đó rất đơn giản nhưng có thời gian chạy $O(n \log \log n)$.

Dù có nhiều thuật toán đã biết với thời gian chạy dưới tuyến tính (tức là $o(n)$), thuật toán được mô tả dưới đây vẫn thú vị nhờ tính đơn giản: nó không hề phức tạp hơn sàng Eratosthenes cổ điển.

Bên cạnh đó, thuật toán này còn tính luôn **phân tích thừa số nguyên tố của mọi số** trong đoạn $[2; n]$ như một hệ quả phụ, điều rất hữu ích trong nhiều ứng dụng thực tế.

Điểm yếu của thuật toán là tốn nhiều bộ nhớ hơn sàng Eratosthenes cổ điển: nó cần một mảng gồm $n$ số, trong khi sàng Eratosthenes cổ điển chỉ cần $n$ bit bộ nhớ (ít hơn 32 lần).

Vì vậy, thuật toán này chỉ hợp lý để dùng với các số cỡ $10^7$ trở xuống.

Thuật toán này do Paul Pritchard đề xuất. Đây là một biến thể của Thuật toán 3.3 trong (Pritchard, 1987: xem tài liệu tham khảo cuối bài).

## Thuật toán { #algorithm }

Mục tiêu của chúng ta là tính **ước nguyên tố nhỏ nhất** $lp [i]$ cho mỗi số $i$ trong đoạn $[2; n]$.

Bên cạnh đó, ta cần lưu danh sách tất cả các số nguyên tố đã tìm được - ta gọi danh sách đó là $pr []$.

Ta khởi tạo các giá trị $lp [i]$ bằng 0, nghĩa là tạm coi mọi số đều là số nguyên tố. Trong quá trình chạy thuật toán, mảng này sẽ được điền dần.

Bây giờ ta duyệt qua các số từ 2 đến $n$. Với số hiện tại $i$, có hai trường hợp:

- $lp[i] = 0$ - nghĩa là $i$ là số nguyên tố, tức ta chưa tìm thấy ước nào nhỏ hơn của nó.  
  Do đó, ta gán $lp [i] = i$ và thêm $i$ vào cuối danh sách $pr[]$.

- $lp[i] \neq 0$ - nghĩa là $i$ là hợp số, và ước nguyên tố nhỏ nhất của nó là $lp [i]$.

Trong cả hai trường hợp, ta đều cập nhật giá trị $lp []$ cho các số chia hết cho $i$. Tuy nhiên, mục tiêu của ta là làm sao để mỗi số chỉ bị gán giá trị $lp []$ tối đa một lần. Ta có thể thực hiện như sau:

Xét các số $x_j = i \cdot p_j$, trong đó $p_j$ là tất cả các số nguyên tố nhỏ hơn hoặc bằng $lp [i]$ (đây là lý do ta cần lưu danh sách mọi số nguyên tố).

Ta sẽ gán giá trị mới $lp [x_j] = p_j$ cho tất cả các số có dạng này.

Chứng minh tính đúng đắn và thời gian chạy của thuật toán nằm ở phần sau phần cài đặt.

## Cài đặt { #implementation }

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

## Chứng minh tính đúng đắn { #correctness-proof }

Ta cần chứng minh thuật toán gán đúng mọi giá trị $lp []$, và mỗi giá trị được gán đúng một lần. Từ đó suy ra thuật toán chạy trong thời gian tuyến tính, vì tất cả các thao tác còn lại của thuật toán hiển nhiên chỉ tốn $O (n)$.

Nhận xét rằng mỗi số $i$ có duy nhất một cách biểu diễn dưới dạng:

$$i = lp [i] \cdot x,$$

trong đó $lp [i]$ là ước nguyên tố nhỏ nhất của $i$, và số $x$ không có ước nguyên tố nào nhỏ hơn $lp [i]$, tức là

$$lp [i] \le lp [x].$$

Bây giờ hãy so sánh điều đó với các bước của thuật toán: thực chất, với mỗi $x$, thuật toán duyệt qua tất cả các số nguyên tố có thể nhân với nó, tức là mọi số nguyên tố nhỏ hơn hoặc bằng $lp [x]$, để tạo ra các số có dạng trên.

Vì vậy, thuật toán sẽ đi qua mỗi hợp số đúng một lần và gán đúng giá trị $lp []$ cho nó. Điều phải chứng minh.

## Thời gian chạy và bộ nhớ { #runtime-and-memory }

Mặc dù thời gian chạy $O(n)$ tốt hơn $O(n \log \log n)$ của sàng Eratosthenes cổ điển, sự khác biệt giữa chúng không quá lớn.
Trên thực tế, sàng tuyến tính chạy nhanh xấp xỉ một cài đặt thông thường của sàng Eratosthenes.

So với các phiên bản tối ưu của sàng Eratosthenes, chẳng hạn sàng phân đoạn, nó chậm hơn nhiều.

Xét đến yêu cầu bộ nhớ của thuật toán - một mảng $lp []$ độ dài $n$ và một mảng $pr []$ độ dài $\frac n {\ln n}$, thuật toán này dường như thua kém sàng cổ điển về mọi mặt.

Tuy nhiên, điểm gỡ lại của nó là thuật toán tính ra mảng $lp []$, cho phép ta phân tích thừa số nguyên tố của bất kỳ số nào trong đoạn $[2; n]$ trong thời gian tỷ lệ với số lượng thừa số của phép phân tích đó. Hơn nữa, chỉ cần dùng thêm một mảng phụ nữa là ta có thể tránh hoàn toàn phép chia khi phân tích thừa số.

Biết phân tích thừa số của tất cả các số rất hữu ích trong một số bài toán, và đây là một trong số ít thuật toán cho phép tính chúng trong thời gian tuyến tính.

## Tài liệu tham khảo { #references }

- Paul Pritchard, **Linear Prime-Number Sieves: a Family Tree**, Science of Computer Programming, vol. 9 (1987), pp.17-35.
