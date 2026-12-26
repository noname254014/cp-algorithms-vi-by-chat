---
tags:
  - Translated
e_maxx_link: sprague_grundy
---

# Định lý Sprague-Grundy. Nim { #sprague-grundy-theorem-nim }

## Giới thiệu { #introduction }

Định lý này mô tả cái gọi là trò chơi hai người chơi **công bằng** (impartial),
tức là những trò chơi trong đó các nước đi khả dụng và thắng/thua chỉ phụ thuộc vào trạng thái của trò chơi.
Nói cách khác, khác biệt duy nhất giữa hai người chơi là một trong số họ đi trước.

Ngoài ra, ta giả sử rằng trò chơi có **thông tin hoàn hảo**, tức là không có thông tin nào bị giấu khỏi người chơi (họ biết các quy tắc và các nước đi có thể).

Ta giả sử rằng trò chơi là **hữu hạn**, tức là sau một số nước đi nhất định, một trong hai người chơi sẽ kết thúc ở một vị trí thua — mà từ đó họ không thể đi đến một vị trí khác.
Ở phía bên kia, người chơi đặt ra vị trí này cho đối thủ sẽ thắng.
Có thể hiểu rằng, không có hòa trong trò chơi này.

Các trò chơi như vậy có thể được mô tả hoàn toàn bằng một *đồ thị có hướng không chu trình*: các đỉnh là các trạng thái trò chơi và các cạnh là các chuyển đổi (nước đi).
Một đỉnh không có cạnh đi ra là một đỉnh thua (người chơi phải đi từ đỉnh này sẽ thua).

Vì không có hòa, ta có thể phân loại tất cả các trạng thái trò chơi là **thắng** hoặc **thua**.
Các trạng thái thắng là những trạng thái mà từ đó có một nước đi gây ra thất bại không thể tránh khỏi của đối thủ, ngay cả với câu trả lời tốt nhất của họ.
Các trạng thái thua là những trạng thái mà từ đó tất cả các nước đi dẫn đến các trạng thái thắng cho đối thủ.
Tóm lại, một trạng thái là thắng nếu có ít nhất một chuyển đổi đến một trạng thái thua và là thua nếu không có ít nhất một chuyển đổi đến một trạng thái thua.

Nhiệm vụ của chúng ta là phân loại các trạng thái của một trò chơi cho trước.

Lý thuyết của các trò chơi như vậy được Roland Sprague phát triển độc lập vào năm 1935 và Patrick Michael Grundy vào năm 1939.

## Nim { #nim }

Trò chơi này tuân thủ các ràng buộc mô tả ở trên.
Hơn nữa, *bất kỳ* trò chơi hai người chơi công bằng có thông tin hoàn hảo nào cũng có thể được quy về trò chơi Nim.
Nghiên cứu trò chơi này sẽ cho phép ta giải tất cả các trò chơi tương tự khác, nhưng nói thêm về điều đó sau.

Về mặt lịch sử, trò chơi này phổ biến trong thời cổ đại.
Nguồn gốc của nó có lẽ ở Trung Quốc — hoặc ít nhất trò chơi *Jianshizi* rất giống với nó.
Ở châu Âu, các tài liệu tham khảo sớm nhất về nó là từ thế kỷ 16.
Cái tên được Charles Bouton đặt, người vào năm 1901 đã công bố một phân tích đầy đủ về trò chơi này.

### Mô tả trò chơi { #game-description }

Có một số đống, mỗi đống có một số viên đá.
Trong một nước đi, người chơi có thể lấy bất kỳ số dương nào viên đá từ một đống bất kỳ và vứt chúng đi.
Người chơi thua nếu họ không thể đi, điều xảy ra khi tất cả các đống đều trống.

Trạng thái trò chơi được mô tả rõ ràng bởi một đa tập các số nguyên dương.
Một nước đi gồm việc giảm nghiêm ngặt một số nguyên đã chọn (nếu nó trở thành 0, nó bị xóa khỏi tập).

### Lời giải { #the-solution }

Lời giải của Charles L. Bouton trông như sau:

**Định lý.**
Người chơi hiện tại có chiến lược thắng nếu và chỉ nếu tổng xor của các kích thước đống khác 0.
Tổng xor của một dãy $a$ là $a_1 \oplus a_2 \oplus \ldots \oplus  a_n$, trong đó $\oplus$ là *phép or loại trừ theo bit*.

**Chứng minh.**
Chìa khóa của chứng minh là sự tồn tại của một **chiến lược đối xứng cho đối thủ**.
Ta chỉ ra rằng một khi ở một vị trí có tổng xor bằng 0, người chơi sẽ không thể làm cho nó khác 0 trong dài hạn —
nếu họ chuyển đến một vị trí có tổng xor khác 0, đối thủ sẽ luôn có một nước đi đưa tổng xor trở lại 0.

Ta sẽ chứng minh định lý bằng quy nạp toán học.

Với một Nim rỗng (trong đó tất cả các đống đều trống, tức là đa tập rỗng) tổng xor là 0 và định lý đúng.

Bây giờ giả sử ta ở một trạng thái không rỗng.
Dùng giả thiết quy nạp (và tính không chu trình của trò chơi) ta giả sử rằng định lý đã được chứng minh cho tất cả các trạng thái có thể đạt được từ trạng thái hiện tại.

Sau đó chứng minh chia thành hai phần:
nếu với vị trí hiện tại tổng xor $s = 0$, ta phải chứng minh rằng trạng thái này là thua, tức là tất cả các trạng thái có thể đạt được có tổng xor $t \neq 0$.
Nếu $s \neq 0$, ta phải chứng minh rằng có một nước đi dẫn đến một trạng thái có $t = 0$.

*   Cho $s = 0$ và xét một nước đi bất kỳ.
    Nước đi này giảm kích thước của một đống $x$ xuống kích thước $y$.
    Dùng các tính chất cơ bản của $\oplus$, ta có

    \[ t = s \oplus x \oplus y = 0 \oplus x \oplus y = x \oplus y \]

    Vì $y < x$, $y \oplus x$ không thể bằng 0, nên $t \neq 0$.
    Điều đó nghĩa là bất kỳ trạng thái nào có thể đạt được đều là trạng thái thắng (theo giả thiết quy nạp), nên ta ở một vị trí thua.

*   Cho $s \neq 0$.
    Xét biểu diễn nhị phân của số $s$.
    Gọi $d$ là chỉ số của bit khác 0 cao nhất (giá trị lớn nhất) của nó.
    Nước đi của chúng ta sẽ là trên một đống mà bit số $d$ của kích thước được đặt (nó phải tồn tại, nếu không bit sẽ không được đặt trong $s$).
    Ta sẽ giảm kích thước $x$ của nó xuống $y = x \oplus s$.
    Tất cả các bit ở các vị trí lớn hơn $d$ trong $x$ và $y$ khớp nhau và bit $d$ được đặt trong $x$ nhưng không được đặt trong $y$.
    Vì vậy, $y < x$, đây là tất cả những gì ta cần để nước đi hợp lệ.
    Bây giờ ta có:

    \[ t = s \oplus x \oplus y = s \oplus x \oplus (s \oplus x) = 0 \]

    Điều này nghĩa là ta tìm được một trạng thái thua có thể đạt được (theo giả thiết quy nạp) và trạng thái hiện tại là thắng.

**Hệ quả.**
Bất kỳ trạng thái nào của Nim đều có thể được thay bằng một trạng thái tương đương miễn là tổng xor không thay đổi.
Hơn nữa, khi phân tích một Nim với nhiều đống, ta có thể thay nó bằng một đống duy nhất có kích thước $s$.

### Trò chơi misère { #misere-game }

Trong một **trò chơi misère**, mục tiêu của trò chơi ngược lại, nên người chơi lấy que cuối cùng sẽ thua trò chơi.
Hóa ra trò chơi nim misère có thể được chơi tối ưu gần như giống trò chơi nim chuẩn.
Ý tưởng là trước tiên chơi trò chơi misère giống trò chơi chuẩn, nhưng thay đổi chiến lược ở cuối trò chơi.
Chiến lược mới sẽ được giới thiệu trong tình huống mà sau nước đi tiếp theo mỗi đống sẽ chứa tối đa một que.
Trong trò chơi chuẩn, ta nên chọn một nước đi mà sau đó có một số chẵn các đống với một que. Tuy nhiên, trong
trò chơi misère, ta chọn một nước đi sao cho có một số lẻ các đống với một que.
Chiến lược này hoạt động vì một trạng thái mà chiến lược thay đổi luôn xuất hiện trong trò chơi, và trạng thái này là một
trạng thái thắng, vì nó chứa chính xác một đống có nhiều hơn một que nên tổng nim không phải 0.

## Sự tương đương của các trò chơi công bằng và Nim (định lý Sprague-Grundy) { #the-equivalence-of-impartial-games-and-nim-sprague-grundy-theorem }

Bây giờ ta sẽ học cách tìm, cho bất kỳ trạng thái trò chơi nào của bất kỳ trò chơi công bằng nào, một trạng thái tương ứng của Nim.

### Bổ đề về Nim với phép tăng { #lemma-about-nim-with-increases }

Ta xét sửa đổi sau của Nim: ta cũng cho phép **thêm đá vào một đống đã chọn**.
Các quy tắc chính xác về cách và khi nào phép tăng được phép **không quan tâm đến chúng ta**, tuy nhiên các quy tắc phải giữ trò chơi của chúng ta **không chu trình**. Ở các phần sau, một số trò chơi ví dụ được xét.

**Bổ đề.**
Việc thêm phép tăng vào Nim không thay đổi cách các trạng thái thắng và thua được xác định.
Nói cách khác, các phép tăng là vô ích, và ta không cần dùng chúng trong một chiến lược thắng.

**Chứng minh.**
Giả sử một người chơi đã thêm đá vào một đống. Khi đó đối thủ của anh ta có thể đơn giản hoàn tác nước đi của anh ta — giảm số lượng trở lại giá trị trước đó.
Vì trò chơi không chu trình, sớm muộn người chơi hiện tại sẽ không thể dùng nước đi tăng và sẽ phải thực hiện nước đi Nim thông thường.

### Định lý Sprague-Grundy { #sprague-grundy-theorem }

Hãy xét một trạng thái $v$ của một trò chơi hai người chơi công bằng và gọi $v_i$ là các trạng thái có thể đạt được từ nó (trong đó $i \in \{ 1, 2, \dots, k \} , k \ge 0$).
Với trạng thái này, ta có thể gán một trò chơi Nim tương đương hoàn toàn với một đống có kích thước $x$.
Số $x$ được gọi là giá trị Grundy hoặc nim-value của trạng thái $v$.

Hơn nữa, số này có thể được tìm theo cách đệ quy sau:

$$ x = \text{mex}\ \{ x_1, \ldots, x_k \}, $$

trong đó $x_i$ là giá trị Grundy cho trạng thái $v_i$ và hàm $\text{mex}$ (*minimum excludant*) là số nguyên không âm nhỏ nhất không có trong tập đã cho.

Xem trò chơi như một đồ thị, ta có thể tính dần các giá trị Grundy bắt đầu từ các đỉnh không có cạnh đi ra.
Giá trị Grundy bằng không nghĩa là trạng thái thua.

**Chứng minh.**
Ta sẽ dùng chứng minh quy nạp.

Với các đỉnh không có nước đi, giá trị $x$ là $\text{mex}$ của một tập rỗng, đó là 0.
Điều đó đúng, vì một Nim rỗng là thua.

Bây giờ xét một đỉnh bất kỳ khác $v$.
Theo quy nạp, ta giả sử các giá trị $x_i$ tương ứng với các đỉnh có thể đạt được từ nó đã được tính.

Gọi $p = \text{mex}\ \{ x_1, \ldots, x_k \}$.
Khi đó ta biết rằng với bất kỳ số nguyên $i \in [0, p)$ nào tồn tại một đỉnh có thể đạt được có giá trị Grundy $i$.
Điều này nghĩa là $v$ **tương đương với một trạng thái của trò chơi Nim có phép tăng với một đống có kích thước $p$**.
Trong trò chơi như vậy ta có các chuyển đổi đến các đống có mọi kích thước nhỏ hơn $p$ và có thể có các chuyển đổi đến các đống có kích thước lớn hơn $p$.
Vì vậy, $p$ thực sự là giá trị Grundy mong muốn cho trạng thái đang xét.

## Ứng dụng của định lý { #application-of-the-theorem }

Cuối cùng, ta mô tả một thuật toán để xác định kết quả thắng/thua của một trò chơi, áp dụng được cho bất kỳ trò chơi hai người chơi công bằng nào.

Để tính giá trị Grundy của một trạng thái cho trước bạn cần:

* Lấy tất cả các chuyển đổi có thể từ trạng thái này

* Mỗi chuyển đổi có thể dẫn đến một **tổng của các trò chơi độc lập** (một trò chơi trong trường hợp suy biến).
Tính giá trị Grundy cho mỗi trò chơi độc lập và xor-sum chúng.
Tất nhiên xor không làm gì nếu chỉ có một trò chơi.

* Sau khi ta tính các giá trị Grundy cho mỗi chuyển đổi, ta tìm giá trị của trạng thái là $\text{mex}$ của các số này.

* Nếu giá trị là 0, thì trạng thái hiện tại là thua, nếu không nó là thắng.

So với phần trước, ta tính đến việc có thể có các chuyển đổi đến các trò chơi kết hợp.
Ta coi chúng là một Nim với các kích thước đống bằng các giá trị Grundy của các trò chơi độc lập.
Ta có thể xor-sum chúng giống như Nim thông thường theo định lý của Bouton.

## Các quy luật trong giá trị Grundy { #patterns-in-grundy-values }

Rất thường xuyên khi giải các bài toán cụ thể dùng giá trị Grundy, có thể có lợi khi **nghiên cứu bảng các giá trị** để tìm các quy luật.

Trong nhiều trò chơi, có thể có vẻ khá khó cho phân tích lý thuyết,
các giá trị Grundy hóa ra có tính chu kỳ hoặc có dạng dễ hiểu.
Trong đa số áp đảo các trường hợp, quy luật quan sát được hóa ra là đúng và có thể được chứng minh bằng quy nạp nếu muốn.

Tuy nhiên, các giá trị Grundy còn lâu mới *luôn* chứa các quy luật như vậy và ngay cả với một số trò chơi rất đơn giản, bài toán hỏi xem các quy luật đó có tồn tại không vẫn còn mở (ví dụ “Grundy's game”).

## Các trò chơi ví dụ { #example-games }

### Crosses-crosses { #crosses-crosses }

**Quy tắc.**
Xét một dải bàn cờ có kích thước $1 \times n$. Trong một nước đi, người chơi phải đặt một chữ thập, nhưng cấm đặt hai chữ thập cạnh nhau (trong các ô kề). Như thường lệ, người chơi không có nước đi hợp lệ sẽ thua.

**Lời giải.**
Khi một người chơi đặt một chữ thập trong bất kỳ ô nào, ta có thể nghĩ rằng dải bị chia thành hai phần độc lập:
bên trái chữ thập và bên phải nó.
Trong trường hợp này, ô có chữ thập, cũng như các láng giềng trái và phải của nó bị phá hủy — không thể đặt thêm gì vào chúng.
Vì vậy, nếu ta đánh số các ô từ $1$ đến $n$ thì đặt chữ thập ở vị trí $1 < i < n$ phá vỡ dải
thành hai dải có độ dài $i-2$ và $n-i-1$, tức là ta đi đến tổng các trò chơi $i-2$ và $n-i-1$.
Với trường hợp biên của chữ thập được đánh ở vị trí $1$ hoặc $n$, ta đi đến trò chơi $n-2$.

Vậy, giá trị Grundy $g(n)$ có dạng:

$$g(n) = \text{mex} \Bigl( \{ g(n-2) \} \cup \{g(i-2) \oplus g(n-i-1) \mid 2 \leq i \leq n-1\} \Bigr) .$$

Vậy ta có một lời giải $O(n^2)$.

Thực tế, $g(n)$ có chu kỳ có độ dài 34 bắt đầu từ $n=52$.

## Bài tập { #practice-problems }

- [KATTIS S-Nim](https://open.kattis.com/problems/snim)
- [CodeForces - Marbles (2018-2019 ACM-ICPC Brazil Subregional)](https://codeforces.com/gym/101908/problem/B)
- [KATTIS - Cuboid Slicing Game](https://open.kattis.com/problems/cuboidslicinggame)
- [HackerRank - Tower Breakers, Revisited!](https://www.hackerrank.com/contests/5-days-of-game-theory/challenges/tower-breakers-2)
- [HackerRank - Tower Breakers, Again!](https://www.hackerrank.com/contests/5-days-of-game-theory/challenges/tower-breakers-3/problem)
- [HackerRank - Chessboard Game, Again!](https://www.hackerrank.com/contests/5-days-of-game-theory/challenges/a-chessboard-game)
- [Atcoder - ABC368F - Dividing Game](https://atcoder.jp/contests/abc368/tasks/abc368_f)
