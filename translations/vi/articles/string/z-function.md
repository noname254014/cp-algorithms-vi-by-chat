---
tags:
  - Translated
e_maxx_link: z_function
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/z-function.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Hàm # Z và cách tính của nó
Giả sử chúng ta có một chuỗi $s$ có độ dài $n$. **Z-function** cho chuỗi này là một mảng có độ dài $n$ trong đó phần tử thứ $i$ bằng số lượng ký tự lớn nhất bắt đầu từ vị trí $i$ trùng với các ký tự đầu tiên của $s$.
Nói cách khác, $z[i]$ là độ dài của chuỗi dài nhất, đồng thời là tiền tố của $s$ và tiền tố của hậu tố $s$ bắt đầu từ $i$.
**Note.** Trong bài viết này, để tránh sự mơ hồ, chúng tôi giả định các chỉ mục dựa trên $0$; tức là: ký tự đầu tiên của $s$ có chỉ mục $0$ và ký tự cuối cùng có chỉ mục $n-1$.
Phần tử đầu tiên của hàm Z, $z[0]$, thường không được xác định rõ. Trong bài viết này, chúng tôi sẽ giả sử nó bằng 0 (mặc dù nó không thay đổi bất kỳ điều gì trong quá trình triển khai thuật toán).
Bài viết này trình bày một thuật toán tính hàm Z trong thời gian $O(n)$ cũng như một số ứng dụng của nó.
## Ví dụ
Ví dụ: đây là các giá trị của hàm Z được tính cho các chuỗi khác nhau:
* "aaaaa" - $[0, 4, 3, 2, 1]$
* "aabaab" - $[0, 2, 1, 0, 2, 1, 0]$
* "bàn tính" - $[0, 0, 1, 0, 3, 0, 1]$
## Thuật toán tầm thường
Định nghĩa chính thức có thể được trình bày trong triển khai $O(n^2)$ cơ bản sau đây.
```cpp
vector<int> z_function_trivial(string s) {
	int n = s.size();
	vector<int> z(n);
	for (int i = 1; i < n; i++) {
		while (i + z[i] < n && s[z[i]] == s[i + z[i]]) {
			z[i]++;
		}
	}
	return z;
}
```

Chúng tôi chỉ lặp lại qua từng vị trí $i$ và cập nhật $z[i]$ cho từng vị trí trong số đó, bắt đầu từ $z[i] = 0$ và tăng dần miễn là chúng tôi không tìm thấy điểm không khớp (và miễn là chúng tôi không đến cuối dòng).
Tất nhiên, đây không phải là cách triển khai hiệu quả. Bây giờ chúng tôi sẽ trình bày việc xây dựng một triển khai hiệu quả.
## Thuật toán hiệu quả để tính hàm Z
Để có được thuật toán hiệu quả, chúng tôi sẽ tính toán các giá trị của $z[i]$ lần lượt từ $i = 1$ đến $n - 1$ nhưng đồng thời, khi tính toán một giá trị mới, chúng tôi sẽ cố gắng tận dụng tốt nhất có thể các giá trị được tính toán trước đó.
Để cho ngắn gọn, hãy gọi phân đoạn ** khớp với ** là những chuỗi con trùng với tiền tố của $s$. Ví dụ: giá trị của hàm Z mong muốn $z[i]$ là độ dài của đoạn khớp bắt đầu tại vị trí $i$ (và kết thúc tại vị trí $i + z[i] - 1$).
Để thực hiện việc này, chúng tôi sẽ giữ cho **các chỉ số $[l, r)$ của phân đoạn ngoài cùng bên phải khớp với**. Nghĩa là, trong số tất cả các phân đoạn được phát hiện, chúng tôi sẽ giữ lại phân đoạn kết thúc ngoài cùng bên phải. Theo một cách nào đó, chỉ mục $r$ có thể được coi là "ranh giới" mà chuỗi $s$ của chúng tôi đã được quét bằng thuật toán; mọi thứ ngoài thời điểm đó vẫn chưa được biết đến.
Sau đó, nếu chỉ mục hiện tại (mà chúng ta phải tính giá trị tiếp theo của hàm Z) là $i$, thì chúng ta có một trong hai tùy chọn:
*   $i \geq r$ -- vị trí hiện tại là **outside** của nội dung chúng tôi đã xử lý.
Sau đó, chúng tôi sẽ tính toán $z[i]$ bằng thuật toán tầm thường **** (nghĩa là chỉ so sánh từng giá trị một). Lưu ý rằng cuối cùng, nếu $z[i] > 0$, chúng tôi sẽ phải cập nhật các chỉ số của phân khúc ngoài cùng bên phải, vì nó đảm bảo rằng $r = i + z[i]$ mới tốt hơn $r$ trước đó.
*   $i < r$ -- vị trí hiện tại nằm trong phân đoạn hiện tại khớp với $[l, r)$.
Sau đó, chúng ta có thể sử dụng các giá trị Z đã được tính toán để "khởi tạo" giá trị của $z[i]$ thành một thứ gì đó (chắc chắn là tốt hơn là "bắt đầu từ số 0"), thậm chí có thể là một số lớn.
Đối với điều này, chúng tôi quan sát thấy các chuỗi con $s[l \dots r)$ và $s[0 \dots r-l)$ **match**. Điều này có nghĩa là dưới dạng xấp xỉ ban đầu cho $z[i]$, chúng ta có thể lấy giá trị đã được tính toán cho phân đoạn $s[0 \dots r-l)$ tương ứng và đó là $z[i-l]$.
Tuy nhiên, giá trị $z[i-l]$ có thể quá lớn: khi áp dụng cho vị trí $i$, nó có thể vượt quá chỉ số $r$. Điều này không được phép vì chúng tôi không biết gì về các ký tự bên phải của $r$: chúng có thể khác với những ký tự được yêu cầu.
Đây là ví dụ **an** của một kịch bản tương tự:
    $$ s = "aaaabaa" $$

Khi chúng ta đến vị trí cuối cùng ($i = 6$), phân đoạn khớp hiện tại sẽ là $[5, 7)$. Vị trí $6$ sau đó sẽ khớp với vị trí $6 - 5 = 1$, trong đó giá trị của hàm Z là $z[1] = 3$. Rõ ràng, chúng ta không thể khởi tạo $z[6]$ thành $3$, điều đó sẽ hoàn toàn không chính xác. Giá trị tối đa mà chúng tôi có thể khởi tạo là $1$ -- bởi vì đó là giá trị lớn nhất không đưa chúng tôi vượt quá chỉ số $r$ của phân đoạn đối sánh $[l, r)$.
Do đó, với tư cách là **inxấp xỉ ban đầu** cho $z[i]$, chúng ta có thể lấy:
    $$ z_0[i] = \min(r - i,\; z[i-l]) $$

Sau khi khởi tạo $z[i]$ thành $z_0[i]$, chúng tôi cố gắng tăng $z[i]$ bằng cách chạy thuật toán tầm thường **** -- vì nói chung, sau đường viền $r$, chúng tôi không thể biết liệu phân đoạn có tiếp tục khớp hay không.
Do đó, toàn bộ thuật toán được chia thành hai trường hợp, chỉ khác nhau ở **giá trị ban đầu** của $z[i]$: trong trường hợp đầu tiên, nó được coi là bằng 0, trong trường hợp thứ hai, nó được xác định bởi các giá trị được tính toán trước đó (sử dụng công thức trên). Sau đó, cả hai nhánh của thuật toán này có thể được rút gọn thành việc triển khai **thuật toán tầm thường**, bắt đầu ngay sau khi chúng ta chỉ định giá trị ban đầu.
Thuật toán hóa ra rất đơn giản. Mặc dù thực tế là trên mỗi lần lặp, thuật toán tầm thường được chạy, nhưng chúng tôi đã đạt được tiến bộ đáng kể, có thuật toán chạy theo thời gian tuyến tính. Sau này chúng ta sẽ chứng minh rằng thời gian chạy là tuyến tính.
## Thực hiện
Việc thực hiện hóa ra khá ngắn gọn:
```cpp
vector<int> z_function(string s) {
    int n = s.size();
    vector<int> z(n);
    int l = 0, r = 0;
    for(int i = 1; i < n; i++) {
        if(i < r) {
            z[i] = min(r - i, z[i - l]);
        }
        while(i + z[i] < n && s[z[i]] == s[i + z[i]]) {
            z[i]++;
        }
        if(i + z[i] > r) {
            l = i;
            r = i + z[i];
        }
    }
    return z;
}
```

### Nhận xét về việc triển khai này
Toàn bộ lời giải được đưa ra dưới dạng hàm trả về một mảng có độ dài $n$ -- hàm Z của $s$.
Mảng $z$ ban đầu chứa đầy các số 0. Phân đoạn khớp ngoài cùng bên phải hiện tại được giả định là $[0; 0)$ (nghĩa là một phân đoạn nhỏ có chủ ý không chứa bất kỳ $i$ nào).
Bên trong vòng lặp cho $i = 1 \dots n - 1$, trước tiên chúng tôi xác định giá trị ban đầu $z[i]$ -- giá trị này sẽ giữ nguyên bằng 0 hoặc được tính bằng công thức trên.
Sau đó, thuật toán tầm thường cố gắng tăng giá trị của $z[i]$ càng nhiều càng tốt.
Cuối cùng, nếu cần thiết (nghĩa là nếu $i + z[i] > r$), chúng tôi sẽ cập nhật phân đoạn khớp ngoài cùng bên phải $[l, r)$.
## Hành vi tiệm cận của thuật toán
Chúng tôi sẽ chứng minh rằng thuật toán trên có thời gian chạy tuyến tính theo độ dài của chuỗi - do đó, nó là $O(n)$.
Bằng chứng rất đơn giản.
Chúng tôi quan tâm đến vòng lặp `while` lồng nhau, vì mọi thứ khác chỉ là một loạt các hoạt động liên tục có tổng cộng là $O(n)$.
Chúng tôi sẽ chỉ ra rằng **mỗi lần lặp** của vòng lặp `while` sẽ tăng đường viền bên phải $r$ của phân đoạn khớp.
Để làm điều đó, chúng ta sẽ xem xét cả hai nhánh của thuật toán:
*   $i \geq r$
Trong trường hợp này, vòng lặp `while` sẽ không thực hiện bất kỳ lần lặp nào (nếu $s[0] \ne s[i]$) hoặc sẽ mất một vài lần lặp, bắt đầu từ vị trí $i$, mỗi lần di chuyển một ký tự sang phải. Sau đó, đường viền bên phải $r$ chắc chắn sẽ được cập nhật.
Vì vậy, chúng tôi đã phát hiện ra rằng, khi $i \geq r$, mỗi lần lặp của vòng lặp `while` sẽ làm tăng giá trị của chỉ số $r$ mới.
*   $i < r$
Trong trường hợp này, chúng tôi khởi tạo $z[i]$ thành một giá trị nhất định $z_0$ được đưa ra bởi công thức trên. Hãy so sánh giá trị ban đầu $z_0$ này với giá trị $r - i$. Chúng ta sẽ có ba trường hợp:
      *   $z_0 < r - i$
Chúng tôi chứng minh rằng trong trường hợp này sẽ không có vòng lặp `while` diễn ra.
Chẳng hạn, thật dễ dàng để chứng minh bằng mâu thuẫn: nếu vòng lặp `while` thực hiện ít nhất một lần lặp, điều đó có nghĩa là giá trị gần đúng ban đầu $z[i] = z_0$ là không chính xác (nhỏ hơn độ dài thực tế của trận đấu). Nhưng vì $s[l \dots r)$ và $s[0 \dots r-l)$ giống nhau, điều này có nghĩa là $z[i-l]$ giữ giá trị sai (ít hơn mức cần thiết).
Do đó, vì $z[i-l]$ là chính xác và nhỏ hơn $r - i$, nên giá trị này trùng với giá trị được yêu cầu $z[i]$.
      *   $z_0 = r - i$
Trong trường hợp này, vòng lặp `while` có thể thực hiện một vài lần lặp, nhưng mỗi lần lặp sẽ dẫn đến sự gia tăng giá trị của chỉ số $r$ vì chúng tôi sẽ bắt đầu so sánh từ $s[r]$, chỉ số này sẽ vượt quá khoảng $[l, r)$.
      *   $z_0 > r - i$
Tùy chọn này là không thể, theo định nghĩa của $z_0$.
Vì vậy, chúng tôi đã chứng minh rằng mỗi lần lặp của vòng lặp bên trong sẽ làm cho con trỏ $r$ tiến về bên phải. Vì $r$ không thể nhiều hơn $n-1$, điều này có nghĩa là vòng lặp bên trong sẽ không thực hiện nhiều hơn số lần lặp $n-1$.
Vì phần còn lại của thuật toán rõ ràng hoạt động trong $O(n)$, chúng tôi đã chứng minh rằng toàn bộ thuật toán tính toán hàm Z chạy trong thời gian tuyến tính.
## Ứng dụng
Bây giờ chúng ta sẽ xem xét một số cách sử dụng hàm Z cho các nhiệm vụ cụ thể.
Các ứng dụng này phần lớn sẽ tương tự như các ứng dụng của [chức năng tiền tố](prefix-function.md).
### Tìm kiếm chuỗi con
Để tránh nhầm lẫn, chúng tôi gọi $t$ là **chuỗi của văn bản** và $p$ là **pattern**. Vấn đề là: tìm tất cả các lần xuất hiện của mẫu $p$ bên trong văn bản $t$.
Để giải quyết vấn đề này, chúng ta tạo một chuỗi mới $s = p + \diamond + t$, nghĩa là chúng ta áp dụng nối chuỗi cho $p$ và $t$ nhưng chúng ta cũng đặt ký tự phân cách $\diamond$ ở giữa (chúng ta sẽ chọn $\diamond$ để chắc chắn nó sẽ không xuất hiện ở bất kỳ đâu trong chuỗi $p$ hoặc $t$).
Tính hàm Z cho $s$. Sau đó, đối với bất kỳ $i$ nào trong khoảng $[0; \; \operatorname{length}(t) - 1]$, chúng tôi sẽ xem xét giá trị tương ứng $k = z[i + \operatorname{length}(p) + 1]$. Nếu $k$ bằng $\operatorname{length}(p)$ thì chúng ta biết có một lần xuất hiện của $p$ ở vị trí thứ $i$ của $t$, nếu không thì không có sự xuất hiện của $p$ ở vị trí thứ $i$ của $t$.
Thời gian chạy (và mức tiêu thụ bộ nhớ) là $O(\operatorname{length}(t) + \operatorname{length}(p))$.
### Số chuỗi con riêng biệt trong một chuỗi
Cho một chuỗi $s$ có độ dài $n$, đếm số chuỗi con riêng biệt của $s$.
Chúng tôi sẽ giải quyết vấn đề này lặp đi lặp lại. Nghĩa là: biết số chuỗi con khác nhau hiện tại, tính toán lại số lượng này sau khi thêm vào cuối $s$ một ký tự.
Vì vậy, gọi $k$ là số chuỗi con riêng biệt hiện tại của $s$. Chúng tôi thêm ký tự mới $c$ vào $s$. Rõ ràng, có thể có một số chuỗi con mới kết thúc bằng ký tự mới $c$ này (cụ thể là tất cả các chuỗi kết thúc bằng ký hiệu này mà chúng tôi chưa gặp).
Lấy một chuỗi $t = s + c$ và đảo ngược nó (viết các ký tự của nó theo thứ tự ngược lại). Nhiệm vụ của chúng ta bây giờ là đếm xem có bao nhiêu tiền tố của $t$ không được tìm thấy ở bất kỳ nơi nào khác trong $t$. Hãy tính hàm Z của $t$ và tìm giá trị lớn nhất của nó $z_{max}$. Rõ ràng, tiền tố có độ dài $z_{max}$ của $t$ cũng xuất hiện ở đâu đó ở giữa $t$. Rõ ràng, các tiền tố ngắn hơn cũng xuất hiện.
Vì vậy, chúng tôi đã phát hiện ra rằng số lượng chuỗi con mới xuất hiện khi ký hiệu $c$ được thêm vào $s$ bằng $\operatorname{length}(t) - z_{max}$.
Do đó, thời gian chạy của giải pháp này là $O(n^2)$ cho chuỗi có độ dài $n$.
Cần lưu ý rằng theo cách tương tự, chúng ta có thể tính toán lại, vẫn theo thời gian $O(n)$, số lượng chuỗi con riêng biệt khi thêm một ký tự vào đầu chuỗi cũng như khi xóa nó (từ cuối hoặc đầu chuỗi).
### Nén chuỗi
Cho một chuỗi $s$ có độ dài $n$. Tìm biểu diễn "nén" ngắn nhất của nó, nghĩa là: tìm một chuỗi $t$ có độ dài ngắn nhất sao cho $s$ có thể được biểu diễn dưới dạng nối của một hoặc nhiều bản sao của $t$.
Một giải pháp là: tính hàm Z của $s$, lặp qua tất cả $i$ sao cho $i$ chia $n$. Dừng lại ở $i$ đầu tiên sao cho $i + z[i] = n$. Sau đó, chuỗi $s$ có thể được nén thành độ dài $i$.
Bằng chứng cho thực tế này cũng giống như giải pháp sử dụng [hàm tiền tố](prefix-function.md).
## Bài tập thực hành
* [CSES - Tìm đường viền](https://cses.fi/problemset/task/1732)
* [eolymp - Khối chuỗi](https://www.eolymp.com/en/problems/1309)
* [Codeforces - Mật khẩu [Độ khó: Dễ]](http://codeforces.com/problemset/problem/126/B)
* [UVA # 455 "Chuỗi định kỳ" [Độ khó: Trung bình]](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=396)
* [UVA # 11022 "Bao thanh toán chuỗi" [Độ khó: Trung bình]](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1963)
* [UVa 11475 - Mở rộng sang Palindrome](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=24&page=show_problem&problem=2470)
* [LA 6439 - Pasti Pas!](https://icpcarchive.ecs.baylor.edu/index.php?option=com_onlinejudge&Itemid=8&category=588&page=show_problem&problem=4450)
* [Codechef - Đầu bếp và Dây](https://www.codechef.com/problems/CHSTR)
* [Codeforces - Tiền tố và Hậu tố](http://codeforces.com/problemset/problem/432/D)
* [Codeforces - Sự cố chuỗi "a"](https://codeforces.com/problemset/problem/1984/D)