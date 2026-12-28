---
tags:
  - Translated
e_maxx_link: z_function
---

# Hàm Z và cách tính { #z-function-and-its-calculation }

Cho một xâu $s$ độ dài $n$. **Hàm Z** của xâu này là một mảng độ dài $n$, trong đó phần tử thứ $i$ bằng số ký tự nhiều nhất, tính từ vị trí $i$, trùng với các ký tự đầu tiên của $s$.

Nói cách khác, $z[i]$ là độ dài của xâu dài nhất vừa là tiền tố của $s$, vừa là tiền tố của hậu tố của $s$ bắt đầu tại $i$.

**Lưu ý.** Trong bài này, để tránh nhập nhằng, ta dùng chỉ số tính từ $0$; tức là ký tự đầu tiên của $s$ có chỉ số $0$ và ký tự cuối cùng có chỉ số $n-1$.

Phần tử đầu tiên của hàm Z, $z[0]$, nhìn chung không được định nghĩa rõ ràng. Trong bài này ta coi nó bằng không (tuy điều đó không làm thay đổi gì trong cài đặt thuật toán).

Bài này trình bày một thuật toán tính hàm Z trong $O(n)$ thời gian, cùng nhiều ứng dụng của nó.

## Ví dụ { #examples }

Chẳng hạn, đây là giá trị hàm Z tính cho một vài xâu:

* "aaaaa" - $[0, 4, 3, 2, 1]$
* "aaabaab" - $[0, 2, 1, 0, 2, 1, 0]$
* "abacaba" - $[0, 0, 1, 0, 3, 0, 1]$

## Thuật toán trực tiếp { #trivial-algorithm }

Định nghĩa hình thức có thể được thể hiện bằng cài đặt $O(n^2)$ đơn giản sau.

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

Ta chỉ việc duyệt qua mọi vị trí $i$ và cập nhật $z[i]$ cho từng vị trí, bắt đầu từ $z[i] = 0$ và tăng dần chừng nào chưa gặp ký tự không khớp (và chưa đến cuối xâu).

Dĩ nhiên đây không phải là một cài đặt hiệu quả. Bây giờ ta sẽ xây dựng một cài đặt hiệu quả.

## Thuật toán hiệu quả tính hàm Z { #efficient-algorithm-to-compute-the-z-function }

Để có thuật toán hiệu quả, ta tính lần lượt các giá trị $z[i]$ từ $i = 1$ đến $n - 1$, đồng thời khi tính một giá trị mới, ta cố gắng tận dụng tối đa các giá trị đã tính trước đó.

Để cho gọn, ta gọi những xâu con trùng với một tiền tố của $s$ là các **đoạn khớp**. Ví dụ, giá trị hàm Z cần tìm $z[i]$ là độ dài của đoạn khớp bắt đầu tại vị trí $i$ (và đoạn này kết thúc tại vị trí $i + z[i] - 1$).

Để làm vậy, ta lưu **các chỉ số $[l, r)$ của đoạn khớp nằm lệch về bên phải nhất**. Tức là, trong mọi đoạn đã phát hiện, ta giữ đoạn kết thúc xa nhất về bên phải. Theo một nghĩa nào đó, chỉ số $r$ có thể xem là "ranh giới" mà thuật toán đã quét xâu $s$ đến đó; mọi thứ vượt quá điểm đó thì chưa biết.

Khi đó, nếu chỉ số hiện tại (chỉ số mà ta phải tính giá trị tiếp theo của hàm Z) là $i$, ta có một trong hai trường hợp:

*   $i \geq r$ -- vị trí hiện tại nằm **ngoài** phần ta đã xử lý.

    Khi đó ta tính $z[i]$ bằng **thuật toán trực tiếp** (tức là so sánh từng ký tự một). Lưu ý rằng cuối cùng, nếu $z[i] > 0$, ta sẽ phải cập nhật chỉ số của đoạn bên phải nhất, vì chắc chắn $r = i + z[i]$ mới tốt hơn $r$ cũ.

*   $i < r$ -- vị trí hiện tại nằm bên trong đoạn khớp hiện tại $[l, r)$.

    Khi đó ta có thể dùng các giá trị Z đã tính để "khởi tạo" giá trị $z[i]$ bằng một số nào đó (chắc chắn tốt hơn là "bắt đầu từ không"), thậm chí có thể là một số lớn.

    Để làm vậy, ta nhận thấy rằng các xâu con $s[l \dots r)$ và $s[0 \dots r-l)$ **trùng nhau**. Nghĩa là, để làm xấp xỉ ban đầu cho $z[i]$, ta có thể lấy giá trị đã tính cho đoạn tương ứng $s[0 \dots r-l)$, tức là $z[i-l]$.

    Tuy nhiên, giá trị $z[i-l]$ có thể quá lớn: khi áp dụng cho vị trí $i$, nó có thể vượt quá chỉ số $r$. Điều này không được phép vì ta không biết gì về các ký tự bên phải $r$: chúng có thể khác với các ký tự cần có.

    Đây là **một ví dụ** về tình huống như vậy:

    $$ s = "aaaabaa" $$

    Khi đến vị trí cuối cùng ($i = 6$), đoạn khớp hiện tại là $[5, 7)$. Khi đó vị trí $6$ tương ứng với vị trí $6 - 5 = 1$, tại đó giá trị hàm Z là $z[1] = 3$. Rõ ràng ta không thể khởi tạo $z[6]$ bằng $3$, như thế là hoàn toàn sai. Giá trị lớn nhất mà ta có thể khởi tạo cho nó là $1$ -- vì đó là giá trị lớn nhất không đưa ta vượt quá chỉ số $r$ của đoạn khớp $[l, r)$.

    Vì vậy, để làm **xấp xỉ ban đầu** cho $z[i]$, ta có thể lấy một cách an toàn:

    $$ z_0[i] = \min(r - i,\; z[i-l]) $$

    Sau khi khởi tạo $z[i]$ bằng $z_0[i]$, ta thử tăng $z[i]$ bằng cách chạy **thuật toán trực tiếp** -- vì nói chung, sau ranh giới $r$, ta không thể biết đoạn có còn khớp tiếp hay không.

Như vậy, toàn bộ thuật toán được chia thành hai trường hợp, chỉ khác nhau ở **giá trị khởi tạo** của $z[i]$: trường hợp đầu coi nó bằng không, trường hợp sau xác định nó từ các giá trị đã tính (theo công thức trên). Sau đó, cả hai nhánh của thuật toán đều quy về cài đặt của **thuật toán trực tiếp**, bắt đầu ngay sau khi ta chỉ định giá trị khởi tạo.

Thuật toán hóa ra rất đơn giản. Mặc dù ở mỗi lần lặp đều chạy thuật toán trực tiếp, ta đã tiến được một bước đáng kể khi có một thuật toán chạy trong thời gian tuyến tính. Sau đây ta sẽ chứng minh thời gian chạy là tuyến tính.

## Cài đặt { #implementation }

Cài đặt hóa ra khá ngắn gọn:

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

### Nhận xét về cài đặt này { #comments-on-this-implementation }

Toàn bộ lời giải được viết thành một hàm trả về một mảng độ dài $n$ -- hàm Z của $s$.

Mảng $z$ ban đầu được điền toàn số không. Đoạn khớp bên phải nhất hiện tại được coi là $[0; 0)$ (tức là một đoạn cố ý nhỏ, không chứa $i$ nào).

Bên trong vòng lặp với $i = 1 \dots n - 1$, trước tiên ta xác định giá trị khởi tạo $z[i]$ -- nó hoặc vẫn bằng không, hoặc được tính theo công thức trên.

Sau đó, thuật toán trực tiếp cố tăng giá trị $z[i]$ nhiều nhất có thể.

Cuối cùng, nếu cần (tức là nếu $i + z[i] > r$), ta cập nhật đoạn khớp bên phải nhất $[l, r)$.

## Dáng điệu tiệm cận của thuật toán { #asymptotic-behavior-of-the-algorithm }

Ta sẽ chứng minh thuật toán trên có thời gian chạy tuyến tính theo độ dài xâu -- tức là $O(n)$.

Chứng minh rất đơn giản.

Ta quan tâm đến vòng `while` lồng bên trong, vì mọi phần còn lại chỉ là một số thao tác hằng số, tổng cộng $O(n)$.

Ta sẽ chỉ ra rằng **mỗi lần lặp** của vòng `while` đều làm tăng biên phải $r$ của đoạn khớp.

Để làm vậy, ta xét cả hai nhánh của thuật toán:

*   $i \geq r$

    Trong trường hợp này, hoặc vòng `while` không lặp lần nào (nếu $s[0] \ne s[i]$), hoặc nó lặp vài lần, bắt đầu tại vị trí $i$, mỗi lần dịch sang phải một ký tự. Sau đó, biên phải $r$ chắc chắn được cập nhật.

    Như vậy ta thấy rằng khi $i \geq r$, mỗi lần lặp của vòng `while` đều làm tăng giá trị của chỉ số $r$ mới.

*   $i < r$

    Trong trường hợp này, ta khởi tạo $z[i]$ bằng một giá trị $z_0$ cho bởi công thức trên. Hãy so sánh giá trị khởi tạo $z_0$ này với giá trị $r - i$. Ta có ba trường hợp:

      *   $z_0 < r - i$

          Ta chứng minh rằng trong trường hợp này vòng `while` sẽ không lặp lần nào.

          Dễ chứng minh điều này, chẳng hạn bằng phản chứng: nếu vòng `while` lặp ít nhất một lần, thì nghĩa là xấp xỉ ban đầu $z[i] = z_0$ không chính xác (nhỏ hơn độ dài khớp thực sự). Nhưng vì $s[l \dots r)$ và $s[0 \dots r-l)$ giống nhau, điều này kéo theo $z[i-l]$ đang giữ giá trị sai (nhỏ hơn đúng ra phải có).

          Vì vậy, do $z[i-l]$ đúng và nhỏ hơn $r - i$, suy ra giá trị này trùng với giá trị cần tìm $z[i]$.

      *   $z_0 = r - i$

          Trong trường hợp này, vòng `while` có thể lặp vài lần, nhưng mỗi lần đều làm tăng giá trị của chỉ số $r$, vì ta bắt đầu so sánh từ $s[r]$, vị trí đi ra ngoài đoạn $[l, r)$.

      *   $z_0 > r - i$

          Trường hợp này không thể xảy ra, theo định nghĩa của $z_0$.

Vậy ta đã chứng minh mỗi lần lặp của vòng trong đều đẩy con trỏ $r$ sang phải. Vì $r$ không thể lớn hơn $n-1$, nên vòng trong sẽ không lặp quá $n-1$ lần.

<!-- vi:them -->
> **Ghi chú của người dịch:** Vì $[l, r)$ là nửa khoảng nên $r$ có thể bằng $n$ (chẳng hạn với xâu "aaaa"). Kết luận rằng vòng trong lặp $O(n)$ lần vẫn đúng.
<!-- /vi:them -->

Do phần còn lại của thuật toán hiển nhiên chạy trong $O(n)$, ta đã chứng minh toàn bộ thuật toán tính hàm Z chạy trong thời gian tuyến tính.

## Ứng dụng { #applications }

Bây giờ ta xét một số cách dùng hàm Z cho các bài toán cụ thể.

Các ứng dụng này phần lớn tương tự các ứng dụng của [hàm tiền tố](prefix-function.md).

### Tìm xâu con { #search-the-substring }

Để tránh nhầm lẫn, ta gọi $t$ là **xâu văn bản**, còn $p$ là **mẫu**. Bài toán là: tìm mọi lần xuất hiện của mẫu $p$ bên trong văn bản $t$.

Để giải bài này, ta tạo xâu mới $s = p + \diamond + t$, tức là ghép xâu $p$ với $t$ nhưng đặt thêm một ký tự phân cách $\diamond$ ở giữa (ta chọn $\diamond$ sao cho chắc chắn nó không xuất hiện ở bất kỳ đâu trong xâu $p$ hay $t$).

Tính hàm Z cho $s$. Sau đó, với mỗi $i$ trong đoạn $[0; \; \operatorname{length}(t) - 1]$, ta xét giá trị tương ứng $k = z[i + \operatorname{length}(p) + 1]$. Nếu $k$ bằng $\operatorname{length}(p)$ thì ta biết có một lần xuất hiện của $p$ tại vị trí thứ $i$ của $t$, ngược lại không có lần xuất hiện nào của $p$ tại vị trí thứ $i$ của $t$.

Thời gian chạy (và bộ nhớ tiêu tốn) là $O(\operatorname{length}(t) + \operatorname{length}(p))$.

### Số xâu con phân biệt trong một xâu { #number-of-distinct-substrings-in-a-string }

Cho một xâu $s$ độ dài $n$, hãy đếm số xâu con phân biệt của $s$.

Ta sẽ giải bài toán này bằng cách lặp. Tức là: khi đã biết số xâu con khác nhau hiện tại, tính lại số này sau khi thêm vào cuối $s$ một ký tự.

Gọi $k$ là số xâu con phân biệt hiện tại của $s$. Ta thêm một ký tự mới $c$ vào $s$. Hiển nhiên có thể có một số xâu con mới kết thúc bằng ký tự mới $c$ này (cụ thể là mọi xâu kết thúc bằng ký hiệu đó mà ta chưa từng gặp).

Lấy xâu $t = s + c$ rồi đảo ngược nó (viết các ký tự theo thứ tự ngược lại). Nhiệm vụ bây giờ là đếm xem có bao nhiêu tiền tố của $t$ không xuất hiện ở chỗ nào khác trong $t$. Hãy tính hàm Z của $t$ và tìm giá trị lớn nhất $z_{max}$ của nó. Rõ ràng tiền tố độ dài $z_{max}$ của $t$ cũng xuất hiện ở đâu đó giữa $t$. Hiển nhiên các tiền tố ngắn hơn cũng xuất hiện.

Vậy ta đã thấy rằng số xâu con mới xuất hiện khi ký hiệu $c$ được thêm vào $s$ bằng $\operatorname{length}(t) - z_{max}$.

Do đó, thời gian chạy của lời giải này là $O(n^2)$ với xâu độ dài $n$.

Đáng chú ý là hoàn toàn tương tự, ta cũng có thể tính lại, vẫn trong $O(n)$ thời gian, số xâu con phân biệt khi thêm một ký tự vào đầu xâu, cũng như khi xóa ký tự (ở cuối hoặc ở đầu).

### Nén xâu { #string-compression }

Cho một xâu $s$ độ dài $n$. Hãy tìm biểu diễn "nén" ngắn nhất của nó, tức là: tìm một xâu $t$ ngắn nhất sao cho $s$ biểu diễn được bằng cách ghép một hoặc nhiều bản sao của $t$.

Một lời giải là: tính hàm Z của $s$, duyệt qua mọi $i$ sao cho $i$ là ước của $n$. Dừng ở $i$ đầu tiên thỏa $i + z[i] = n$. Khi đó, xâu $s$ có thể được nén xuống độ dài $i$.

Chứng minh điều này giống như lời giải dùng [hàm tiền tố](prefix-function.md).

## Bài tập luyện tập { #practice-problems }

* [CSES - Finding Borders](https://cses.fi/problemset/task/1732)
* [eolymp - Blocks of string](https://www.eolymp.com/en/problems/1309)
* [Codeforces - Password [Độ khó: Dễ]](http://codeforces.com/problemset/problem/126/B)
* [UVA # 455 "Periodic Strings" [Độ khó: Trung bình]](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=396)
* [UVA # 11022 "String Factoring" [Độ khó: Trung bình]](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1963)
* [UVa 11475 - Extend to Palindrome](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=24&page=show_problem&problem=2470)
* [LA 6439 - Pasti Pas!](https://icpcarchive.ecs.baylor.edu/index.php?option=com_onlinejudge&Itemid=8&category=588&page=show_problem&problem=4450)
* [Codechef - Chef and Strings](https://www.codechef.com/problems/CHSTR)
* [Codeforces - Prefixes and Suffixes](http://codeforces.com/problemset/problem/432/D)
* [Codeforces - "a" String Problem](https://codeforces.com/problemset/problem/1984/D)
