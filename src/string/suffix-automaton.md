---
tags:
  - Translated
e_maxx_link: suffix_automata
---

# Automat hậu tố (Suffix Automaton) { #suffix-automaton }

**Automat hậu tố** (suffix automaton) là một cấu trúc dữ liệu mạnh, cho phép giải nhiều bài toán liên quan đến xâu.

Chẳng hạn, ta có thể tìm mọi lần xuất hiện của một xâu trong một xâu khác, hay đếm số xâu con khác nhau của một xâu cho trước.
Cả hai bài toán đều giải được trong thời gian tuyến tính nhờ automat hậu tố.

Một cách trực giác, có thể hiểu automat hậu tố là dạng nén của **mọi xâu con** của một xâu cho trước.
Điều đáng kinh ngạc là automat hậu tố chứa toàn bộ thông tin này dưới một dạng nén rất cao.
Với một xâu độ dài $n$, nó chỉ cần $O(n)$ bộ nhớ.
Hơn nữa, nó còn có thể được xây dựng trong $O(n)$ thời gian (nếu coi kích thước $k$ của bảng chữ cái là hằng số), ngược lại thì cả độ phức tạp bộ nhớ lẫn thời gian sẽ là $O(n \log k)$.

<!-- vi:them -->
> **Ghi chú của người dịch:** Chính xác hơn (xem mục Cài đặt): nếu lưu phép chuyển bằng map thì bộ nhớ là $O(n)$ và thời gian là $O(n \log k)$; nếu dùng mảng thì thời gian $O(n)$ nhưng bộ nhớ $O(nk)$.
<!-- /vi:them -->

Tính tuyến tính của kích thước automat hậu tố được Blumer và các cộng sự phát hiện lần đầu năm 1983, và năm 1985 các thuật toán tuyến tính đầu tiên để xây dựng nó được Crochemore và Blumer trình bày.

## Định nghĩa automat hậu tố { #definition-of-a-suffix-automaton }

Automat hậu tố của một xâu $s$ cho trước là một **DFA** (deterministic finite automaton / deterministic finite state machine, tức automat hữu hạn đơn định) tối tiểu chấp nhận mọi hậu tố của xâu $s$.

Nói cách khác:

 -  Automat hậu tố là một đồ thị có hướng không chu trình.
    Các đỉnh được gọi là **trạng thái**, còn các cạnh được gọi là **phép chuyển** giữa các trạng thái.
 -  Một trong các trạng thái, $t_0$, là **trạng thái đầu**, và nó phải là nguồn của đồ thị (mọi trạng thái khác đều đến được từ $t_0$).
 -  Mỗi **phép chuyển** được gán nhãn là một ký tự.
    Mọi phép chuyển xuất phát từ cùng một trạng thái phải có nhãn **khác nhau**.
 -  Một hay nhiều trạng thái được đánh dấu là **trạng thái kết thúc**.
    Nếu xuất phát từ trạng thái đầu $t_0$ và đi theo các phép chuyển đến một trạng thái kết thúc, thì các nhãn của những phép chuyển đã đi qua phải ghép thành một trong các hậu tố của xâu $s$.
    Mỗi hậu tố của $s$ phải đọc ra được bằng một đường đi từ $t_0$ đến một trạng thái kết thúc.
 -  Automat hậu tố có số đỉnh ít nhất trong mọi automat thỏa các điều kiện trên.

### Tính chất xâu con { #substring-property }

Tính chất đơn giản nhất và quan trọng nhất của automat hậu tố là nó chứa thông tin về mọi xâu con của xâu $s$.
Mọi đường đi bắt đầu tại trạng thái đầu $t_0$, nếu ta viết ra các nhãn của các phép chuyển, đều tạo thành một **xâu con** của $s$.
Ngược lại, mỗi xâu con của $s$ ứng với một đường đi nào đó bắt đầu tại $t_0$.

Để diễn đạt cho gọn, ta nói xâu con **ứng với** đường đi đó (đường đi bắt đầu tại $t_0$ và các nhãn đọc ra xâu con đó).
Ngược lại, ta nói một đường đi bất kỳ **ứng với** xâu được đọc ra từ các nhãn của nó.

Có thể có một hay nhiều đường đi dẫn đến một trạng thái.
Do đó, ta nói một trạng thái **ứng với** tập các xâu ứng với những đường đi này.

### Ví dụ về các automat hậu tố đã dựng { #examples-of-constructed-suffix-automata }

Dưới đây là vài ví dụ về automat hậu tố của một số xâu đơn giản.

Ta tô màu xanh dương cho trạng thái đầu và màu xanh lá cho các trạng thái kết thúc.

Với xâu $s =~ \text{""}$:

![Automat hậu tố của ""](SA.png)

Với xâu $s =~ \text{"a"}$:

![Automat hậu tố của "a"](SAa.png)

Với xâu $s =~ \text{"aa"}$:

![Automat hậu tố của "aa"](SAaa.png)

Với xâu $s =~ \text{"ab"}$:

![Automat hậu tố của "ab"](SAab.png)

Với xâu $s =~ \text{"aba"}$:

![Automat hậu tố của "aba"](SAaba.png)

Với xâu $s =~ \text{"abb"}$:

![Automat hậu tố của "abb"](SAabb.png)

Với xâu $s =~ \text{"abbb"}$:

![Automat hậu tố của "abbb"](SAabbb.png)

## Xây dựng trong thời gian tuyến tính { #construction-in-linear-time }

Trước khi mô tả thuật toán xây dựng automat hậu tố trong thời gian tuyến tính, ta cần đưa vào vài khái niệm mới cùng một số chứng minh đơn giản, chúng rất quan trọng để hiểu cách xây dựng.

### Tập vị trí kết thúc $endpos$ { #end-positions-endpos data-toc-label="Vị trí kết thúc" }

Xét một xâu con không rỗng $t$ bất kỳ của xâu $s$.
Ta ký hiệu $endpos(t)$ là tập mọi vị trí trong xâu $s$ mà tại đó các lần xuất hiện của $t$ kết thúc. Ví dụ, ta có $endpos(\text{"bc"}) = \{2, 4\}$ với xâu $\text{"abcbc"}$.

Ta gọi hai xâu con $t_1$ và $t_2$ là $endpos$-tương đương nếu tập vị trí kết thúc của chúng trùng nhau: $endpos(t_1) = endpos(t_2)$.
Như vậy mọi xâu con không rỗng của xâu $s$ có thể được chia thành một số **lớp tương đương** theo tập $endpos$ của chúng.

Hóa ra trong automat hậu tố, các xâu con $endpos$-tương đương **ứng với cùng một trạng thái**.
Nói cách khác, số trạng thái của automat hậu tố bằng số lớp tương đương trong mọi xâu con, cộng thêm trạng thái đầu.
Mỗi trạng thái của automat hậu tố ứng với một hay nhiều xâu con có cùng giá trị $endpos$.

Ở phần sau ta sẽ mô tả thuật toán xây dựng dựa trên giả thiết này.
Khi đó ta sẽ thấy mọi tính chất cần có của automat hậu tố, trừ tính tối tiểu, đều được thỏa mãn.
Còn tính tối tiểu suy ra từ định lý Nerode (bài này không chứng minh định lý đó).

Ta có thể rút ra một vài nhận xét quan trọng về các giá trị $endpos$:

**Bổ đề 1**:
Hai xâu con không rỗng $u$ và $w$ (với $length(u) \le length(w)$) là $endpos$-tương đương khi và chỉ khi xâu $u$ chỉ xuất hiện trong $s$ dưới dạng một hậu tố của $w$.

Chứng minh là hiển nhiên.
Nếu $u$ và $w$ có cùng giá trị $endpos$ thì $u$ là hậu tố của $w$ và trong $s$ nó chỉ xuất hiện dưới dạng một hậu tố của $w$.
Còn nếu $u$ là hậu tố của $w$ và trong $s$ chỉ xuất hiện dưới dạng hậu tố đó, thì theo định nghĩa các giá trị $endpos$ bằng nhau.

**Bổ đề 2**:
Xét hai xâu con không rỗng $u$ và $w$ (với $length(u) \le length(w)$).
Khi đó hai tập $endpos$ của chúng hoặc hoàn toàn không giao nhau, hoặc $endpos(w)$ là tập con của $endpos(u)$.
Và điều đó phụ thuộc vào việc $u$ có phải hậu tố của $w$ hay không.

$$\begin{cases}
endpos(w) \subseteq endpos(u) & \text{nếu } u \text{ là hậu tố của } w \\\\
endpos(w) \cap endpos(u) = \emptyset & \text{ngược lại}
\end{cases}$$

Chứng minh:
Nếu hai tập $endpos(u)$ và $endpos(w)$ có ít nhất một phần tử chung thì các xâu $u$ và $w$ cùng kết thúc tại vị trí đó, tức là $u$ là hậu tố của $w$.
Nhưng khi đó tại mỗi lần xuất hiện của $w$ cũng xuất hiện xâu con $u$, nghĩa là $endpos(w)$ là tập con của $endpos(u)$.

**Bổ đề 3**:
Xét một lớp $endpos$-tương đương.
Sắp xếp mọi xâu con trong lớp này theo độ dài giảm dần.
Khi đó trong dãy thu được, mỗi xâu con ngắn hơn xâu đứng trước nó đúng một ký tự, đồng thời là hậu tố của xâu đứng trước.
Nói cách khác, trong cùng một lớp tương đương, các xâu con ngắn hơn thực ra là hậu tố của các xâu con dài hơn, và chúng nhận mọi độ dài có thể trong một đoạn $[x; y]$ nào đó.

Chứng minh:
Cố định một lớp $endpos$-tương đương nào đó.
Nếu lớp chỉ chứa một xâu thì bổ đề hiển nhiên đúng.
Bây giờ giả sử số xâu trong lớp lớn hơn một.

Theo Bổ đề 1, với hai xâu $endpos$-tương đương khác nhau, xâu ngắn hơn luôn là hậu tố thực sự của xâu dài hơn.
Do đó, trong lớp tương đương không thể có hai xâu cùng độ dài.

Gọi $w$ là xâu dài nhất và $u$ là xâu ngắn nhất trong lớp tương đương.
Theo Bổ đề 1, xâu $u$ là hậu tố thực sự của xâu $w$.
Bây giờ xét một hậu tố bất kỳ của $w$ có độ dài nằm trong đoạn $[length(u); length(w)]$.
Dễ thấy hậu tố này cũng thuộc cùng lớp tương đương.
Vì hậu tố này chỉ có thể xuất hiện trong xâu $s$ dưới dạng một hậu tố của $w$ (do hậu tố ngắn hơn $u$ cũng chỉ xuất hiện trong $s$ dưới dạng hậu tố của $w$).
Vậy theo Bổ đề 1, hậu tố này $endpos$-tương đương với xâu $w$.

### Liên kết hậu tố $link$ { #suffix-links-link data-toc-label="Liên kết hậu tố" }

Xét một trạng thái $v \ne t_0$ nào đó của automat.
Như đã biết, trạng thái $v$ ứng với lớp các xâu có cùng giá trị $endpos$.
Nếu gọi $w$ là xâu dài nhất trong số đó thì mọi xâu còn lại đều là hậu tố của $w$.

Ta cũng biết rằng vài hậu tố đầu tiên của xâu $w$ (nếu xét các hậu tố theo thứ tự độ dài giảm dần) đều nằm trong lớp tương đương này, còn mọi hậu tố khác (ít nhất có một - hậu tố rỗng) nằm trong các lớp khác.
Ta ký hiệu $t$ là hậu tố lớn nhất như vậy, và tạo một liên kết hậu tố đến nó.

Nói cách khác, **liên kết hậu tố** $link(v)$ dẫn đến trạng thái ứng với **hậu tố dài nhất** của $w$ mà thuộc một lớp $endpos$-tương đương khác.

Ở đây ta giả sử trạng thái đầu $t_0$ ứng với một lớp tương đương riêng (chỉ chứa xâu rỗng), và để tiện, ta đặt $endpos(t_0) = \{-1, 0, \dots, length(s)-1\}$.

**Bổ đề 4**:
Các liên kết hậu tố tạo thành một **cây** có gốc $t_0$.

Chứng minh:
Xét một trạng thái $v \ne t_0$ bất kỳ.
Liên kết hậu tố $link(v)$ dẫn đến trạng thái ứng với các xâu có độ dài nhỏ hơn hẳn (điều này suy ra từ định nghĩa liên kết hậu tố và từ Bổ đề 3).
Do đó, đi theo các liên kết hậu tố, sớm muộn ta cũng đến trạng thái đầu $t_0$, trạng thái ứng với xâu rỗng.

**Bổ đề 5**:
Nếu ta dựng một cây từ các tập $endpos$ (theo quy tắc tập của nút cha chứa tập của mọi con như tập con), thì cấu trúc thu được sẽ trùng với cây liên kết hậu tố.

Chứng minh:
Việc dựng được một cây từ các tập $endpos$ suy ra trực tiếp từ Bổ đề 2 (hai tập bất kỳ hoặc không giao nhau, hoặc tập này chứa trong tập kia).

Bây giờ ta xét một trạng thái $v \ne t_0$ bất kỳ và liên kết hậu tố $link(v)$ của nó.
Từ định nghĩa liên kết hậu tố và Bổ đề 2 suy ra

$$endpos(v) \subseteq endpos(link(v)),$$

cùng với bổ đề trước, điều này chứng minh khẳng định:
cây liên kết hậu tố về bản chất là cây của các tập $endpos$.

Dưới đây là một **ví dụ** về cây liên kết hậu tố trong automat hậu tố dựng cho xâu $\text{"abcbc"}$.
Các nút được gán nhãn là xâu con dài nhất trong lớp tương đương tương ứng.

![Automat hậu tố của "abcbc" kèm các liên kết hậu tố](SA_suffix_links.png)

### Tóm tắt lại { #recap }

Trước khi đi vào thuật toán, ta tóm tắt những kiến thức đã tích lũy và đưa vào vài ký hiệu phụ.

- Các xâu con của xâu $s$ có thể được chia thành các lớp tương đương theo vị trí kết thúc $endpos$.
- Automat hậu tố gồm trạng thái đầu $t_0$, cùng với một trạng thái cho mỗi lớp $endpos$-tương đương.
- Mỗi trạng thái $v$ khớp với một hay nhiều xâu con.
  Ta ký hiệu $longest(v)$ là xâu dài nhất trong số đó, và $len(v)$ là độ dài của nó.
  Ta ký hiệu $shortest(v)$ là xâu con ngắn nhất trong số đó, và $minlen(v)$ là độ dài của nó.
  Khi đó mọi xâu ứng với trạng thái này là các hậu tố khác nhau của xâu $longest(v)$ và có mọi độ dài có thể trong đoạn $[minlen(v); len(v)]$.
- Với mỗi trạng thái $v \ne t_0$, liên kết hậu tố được định nghĩa là liên kết dẫn đến trạng thái ứng với hậu tố độ dài $minlen(v) - 1$ của xâu $longest(v)$.
  Các liên kết hậu tố tạo thành một cây có gốc tại $t_0$, đồng thời cây này thể hiện quan hệ bao hàm giữa các tập $endpos$.
- Ta có thể biểu diễn $minlen(v)$ với $v \ne t_0$ qua liên kết hậu tố $link(v)$ như sau:
  
$$minlen(v) = len(link(v)) + 1$$

- Nếu xuất phát từ một trạng thái $v_0$ bất kỳ và đi theo các liên kết hậu tố, thì sớm muộn ta sẽ đến trạng thái đầu $t_0$.
  Khi đó ta thu được một dãy các đoạn rời nhau $[minlen(v_i); len(v_i)]$, hợp của chúng tạo thành đoạn liên tục $[0; len(v_0)]$.

### Thuật toán { #algorithm }

Bây giờ ta có thể đi vào chính thuật toán.
Thuật toán là **trực tuyến** (online), tức là ta thêm lần lượt từng ký tự của xâu, và ở mỗi bước sửa automat cho phù hợp.

Để bộ nhớ tiêu tốn là tuyến tính, ở mỗi trạng thái ta chỉ lưu các giá trị $len$, $link$ và danh sách các phép chuyển.
Ta sẽ không đánh dấu các trạng thái kết thúc (nhưng sau này sẽ chỉ ra cách gán các dấu này sau khi dựng xong automat hậu tố).

Ban đầu automat chỉ gồm một trạng thái $t_0$, có chỉ số $0$ (các trạng thái còn lại sẽ nhận các chỉ số $1, 2, \dots$).
Để tiện, ta gán cho nó $len = 0$ và $link = -1$ ($-1$ là một trạng thái giả, không tồn tại).

Giờ toàn bộ nhiệm vụ quy về việc cài đặt thao tác **thêm một ký tự** $c$ vào cuối xâu hiện tại.
Ta mô tả thao tác này:

  - Gọi $last$ là trạng thái ứng với toàn bộ xâu trước khi thêm ký tự $c$.
    (Ban đầu ta đặt $last = 0$, và ở bước cuối của thuật toán sẽ thay đổi $last$ cho phù hợp.)
  - Tạo một trạng thái mới $cur$ và gán $len(cur) = len(last) + 1$.
    Lúc này giá trị $link(cur)$ chưa biết.
  - Bây giờ ta làm thủ tục sau:
    Ta bắt đầu từ trạng thái $last$.
    Chừng nào chưa có phép chuyển theo chữ cái $c$, ta thêm một phép chuyển đến trạng thái $cur$, rồi đi theo liên kết hậu tố.
    Nếu đến một lúc nào đó đã có sẵn phép chuyển theo chữ cái $c$ thì ta dừng và gọi trạng thái đó là $p$.
  - Nếu không tìm được trạng thái $p$ như vậy, tức là ta đã đến trạng thái giả $-1$, thì chỉ việc gán $link(cur) = 0$ rồi kết thúc.
  - Bây giờ giả sử ta đã tìm được một trạng thái $p$ có phép chuyển theo chữ cái $c$.
    Ta gọi trạng thái mà phép chuyển đó dẫn đến là $q$.
  - Khi đó có hai trường hợp: hoặc $len(p) + 1 = len(q)$, hoặc không.
  - Nếu $len(p) + 1 = len(q)$ thì ta chỉ việc gán $link(cur) = q$ rồi kết thúc.
  - Ngược lại thì phức tạp hơn một chút.
    Cần phải **nhân bản** (clone) trạng thái $q$:
    ta tạo trạng thái mới $clone$, sao chép mọi dữ liệu của $q$ (liên kết hậu tố và các phép chuyển), trừ giá trị $len$.
    Ta gán $len(clone) = len(p) + 1$.

    Sau khi nhân bản, ta trỏ liên kết hậu tố của $cur$ đến $clone$, và của $q$ cũng đến clone.

    Cuối cùng, ta cần đi ngược từ trạng thái $p$ theo các liên kết hậu tố chừng nào còn có phép chuyển theo $c$ đến trạng thái $q$, và chuyển hướng tất cả các phép chuyển đó sang trạng thái $clone$.

  - Trong cả ba trường hợp, sau khi hoàn tất thủ tục, ta cập nhật giá trị $last$ thành trạng thái $cur$.

Nếu còn muốn biết trạng thái nào là **kết thúc** và trạng thái nào không, ta có thể tìm mọi trạng thái kết thúc sau khi dựng xong automat hậu tố cho toàn bộ xâu $s$.
Để làm vậy, ta lấy trạng thái ứng với toàn bộ xâu (được lưu trong biến $last$) và đi theo các liên kết hậu tố của nó cho đến khi về trạng thái đầu.
Ta đánh dấu mọi trạng thái đã đi qua là trạng thái kết thúc.
Dễ hiểu rằng làm như vậy ta đánh dấu đúng những trạng thái ứng với mọi hậu tố của xâu $s$, tức là đúng các trạng thái kết thúc.

Ở mục tiếp theo ta sẽ xem xét chi tiết từng bước và chỉ ra **tính đúng đắn** của nó.

Ở đây ta chỉ lưu ý rằng, vì với mỗi ký tự của $s$ ta chỉ tạo một hoặc hai trạng thái mới, automat hậu tố chứa **số trạng thái tuyến tính**.

Tính tuyến tính của số phép chuyển, và nói chung là tính tuyến tính của thời gian chạy, thì khó thấy hơn, và chúng sẽ được chứng minh sau khi ta chứng minh tính đúng đắn.

### Tính đúng đắn { #correctness }

  - Ta gọi một phép chuyển $(p, q)$ là **liên tục** nếu $len(p) + 1 = len(q)$.
    Ngược lại, tức là khi $len(p) + 1 < len(q)$, phép chuyển được gọi là **không liên tục**.

    Như có thể thấy từ mô tả thuật toán, phép chuyển liên tục và không liên tục dẫn đến những trường hợp khác nhau của thuật toán.
    Các phép chuyển liên tục là cố định và sẽ không bao giờ thay đổi nữa.
    Ngược lại, phép chuyển không liên tục có thể thay đổi khi các chữ cái mới được thêm vào xâu (đầu cuối của cạnh chuyển có thể thay đổi).

  - Để tránh nhập nhằng, ta ký hiệu $s$ là xâu mà automat hậu tố đã được dựng cho nó trước khi thêm ký tự $c$ hiện tại.

  - Thuật toán bắt đầu bằng việc tạo trạng thái mới $cur$, trạng thái này sẽ ứng với toàn bộ xâu $s + c$.
    Lý do phải tạo trạng thái mới là rõ ràng.
    Cùng với ký tự mới, một lớp tương đương mới được tạo ra.

  - Sau khi tạo trạng thái mới, ta duyệt theo các liên kết hậu tố, bắt đầu từ trạng thái ứng với toàn bộ xâu $s$.
    Với mỗi trạng thái, ta thử thêm một phép chuyển theo ký tự $c$ đến trạng thái mới $cur$.
    Như vậy ta nối ký tự $c$ vào mỗi hậu tố của $s$.
    Tuy nhiên ta chỉ có thể thêm các phép chuyển mới này nếu chúng không xung đột với một phép chuyển đã có.
    Vì thế, ngay khi gặp một phép chuyển theo $c$ đã có sẵn thì ta phải dừng.

  - Trong trường hợp đơn giản nhất, ta đến được trạng thái giả $-1$.
    Điều này nghĩa là ta đã thêm phép chuyển theo $c$ cho mọi hậu tố của $s$.
    Nó cũng có nghĩa là ký tự $c$ trước đó chưa từng có trong xâu $s$.
    Do đó liên kết hậu tố của $cur$ phải dẫn về trạng thái $0$.

  - Trong trường hợp thứ hai, ta gặp một phép chuyển $(p, q)$ đã có.
    Điều này nghĩa là ta đã thử thêm vào automat một xâu $x + c$ (trong đó $x$ là một hậu tố của $s$) mà xâu đó **đã tồn tại** trong automat (xâu $x + c$ đã xuất hiện như một xâu con của $s$).
    Vì ta giả sử automat của xâu $s$ đã được dựng đúng, ở đây ta không được thêm phép chuyển mới.

    Tuy nhiên có một khó khăn.
    Liên kết hậu tố của trạng thái $cur$ phải dẫn đến trạng thái nào?
    Ta phải tạo liên kết hậu tố đến một trạng thái mà xâu dài nhất trong đó đúng là $x + c$, tức là $len$ của trạng thái đó phải bằng $len(p) + 1$.
    Tuy nhiên có thể trạng thái như vậy chưa tồn tại, tức là $len(q) > len(p) + 1$.
    Trong trường hợp này ta phải tạo ra một trạng thái như thế, bằng cách **tách** trạng thái $q$.

  - Nếu phép chuyển $(p, q)$ là liên tục thì $len(q) = len(p) + 1$.
    Trường hợp này mọi thứ đều đơn giản.
    Ta trỏ liên kết hậu tố của $cur$ đến trạng thái $q$.

  - Ngược lại, phép chuyển là không liên tục, tức là $len(q) > len(p) + 1$.
    Điều này nghĩa là trạng thái $q$ không chỉ ứng với hậu tố độ dài $len(p) + 1$ của $s + c$, mà còn ứng với cả những xâu con dài hơn của $s$.
    Ta không có cách nào khác ngoài **tách** trạng thái $q$ thành hai trạng thái con, sao cho trạng thái thứ nhất có độ dài $len(p) + 1$.

    Làm sao để tách một trạng thái?
    Ta **nhân bản** trạng thái $q$, được trạng thái $clone$, và đặt $len(clone) = len(p) + 1$.
    Ta sao chép mọi phép chuyển từ $q$ sang $clone$, vì không muốn làm thay đổi các đường đi qua $q$.
    Ngoài ra, ta đặt liên kết hậu tố của $clone$ trỏ đến đích của liên kết hậu tố của $q$, rồi đặt liên kết hậu tố của $q$ trỏ đến $clone$.

    Và sau khi tách trạng thái, ta đặt liên kết hậu tố của $cur$ trỏ đến $clone$.

    Ở bước cuối, ta thay đổi một số phép chuyển đến $q$, chuyển hướng chúng sang $clone$.
    Ta phải thay đổi những phép chuyển nào?
    Chỉ cần chuyển hướng các phép chuyển ứng với mọi hậu tố của xâu $w + c$ (trong đó $w$ là xâu dài nhất của $p$), tức là ta cần tiếp tục đi theo các liên kết hậu tố, bắt đầu từ đỉnh $p$, cho đến khi gặp trạng thái giả $-1$ hoặc gặp một phép chuyển dẫn đến trạng thái khác $q$.

### Số thao tác là tuyến tính { #linear-number-of-operations }

Trước hết, ta giả sử ngay rằng kích thước bảng chữ cái là **hằng số**.
Nếu không thì không thể nói đến độ phức tạp thời gian tuyến tính.
Danh sách phép chuyển đi ra từ một đỉnh được lưu trong một cây cân bằng, cho phép thực hiện nhanh các thao tác tìm khóa và thêm khóa.
Do đó, nếu ký hiệu $k$ là kích thước bảng chữ cái thì dáng điệu tiệm cận của thuật toán là $O(n \log k)$ với $O(n)$ bộ nhớ.
Tuy nhiên, nếu bảng chữ cái đủ nhỏ thì có thể hy sinh bộ nhớ để không dùng cây cân bằng, và lưu các phép chuyển ở mỗi đỉnh bằng một mảng độ dài $k$ (để tìm nhanh theo khóa) cùng một danh sách động (để duyệt nhanh mọi khóa đang có).
Như vậy ta đạt độ phức tạp thời gian $O(n)$ cho thuật toán, nhưng với cái giá là độ phức tạp bộ nhớ $O(n k)$.

Vì vậy ta sẽ coi kích thước bảng chữ cái là hằng số, tức là mỗi thao tác tìm phép chuyển theo một ký tự, thêm phép chuyển, tìm phép chuyển tiếp theo - tất cả đều làm được trong $O(1)$.

Nếu xét mọi phần của thuật toán thì có ba chỗ mà độ phức tạp tuyến tính không hiển nhiên:

  - Chỗ thứ nhất là việc duyệt theo các liên kết hậu tố từ trạng thái $last$, thêm các phép chuyển theo ký tự $c$.
  - Chỗ thứ hai là việc sao chép các phép chuyển khi trạng thái $q$ được nhân bản thành trạng thái mới $clone$.
  - Chỗ thứ ba là việc thay đổi các phép chuyển dẫn đến $q$, chuyển hướng chúng sang $clone$.

Ta sử dụng sự kiện là kích thước của automat hậu tố (cả số trạng thái lẫn số phép chuyển) là **tuyến tính**.
(Chứng minh tính tuyến tính của số trạng thái chính là bản thân thuật toán, còn chứng minh tính tuyến tính của số trạng thái được trình bày ở dưới, sau phần cài đặt thuật toán).

<!-- vi:them -->
> **Ghi chú của người dịch:** Vế sau phải là "số phép chuyển" (bản gốc ghi nhầm thành số trạng thái).
<!-- /vi:them -->

Do đó tổng độ phức tạp của **chỗ thứ nhất và thứ hai** là hiển nhiên, vì xét cho cùng, mỗi thao tác chỉ thêm một phép chuyển mới (tính theo khấu hao) vào automat.

Còn lại là ước lượng tổng độ phức tạp của **chỗ thứ ba**, nơi ta chuyển hướng các phép chuyển ban đầu trỏ đến $q$ sang $clone$.
Ta ký hiệu $v = longest(p)$.
Đây là một hậu tố của xâu $s$, và qua mỗi lần lặp độ dài của nó giảm - do đó vị trí của $v$ với tư cách hậu tố của xâu $s$ tăng đơn điệu sau mỗi lần lặp.
Trong trường hợp này, nếu trước lần lặp đầu tiên của vòng lặp, xâu $v$ tương ứng nằm ở độ sâu $k$ ($k \ge 2$) tính từ $last$ (tính độ sâu là số liên kết hậu tố), thì sau lần lặp cuối, xâu $v + c$ sẽ là liên kết hậu tố thứ $2$ trên đường đi từ $cur$ (trạng thái này sẽ trở thành giá trị $last$ mới).

Như vậy, mỗi lần lặp của vòng này làm cho vị trí của xâu $longest(link(link(last))$, với tư cách hậu tố của xâu hiện tại, tăng đơn điệu.
Do đó vòng lặp này không thể thực hiện quá $n$ lần, đó là điều phải chứng minh.

### Cài đặt { #implementation }

Trước hết ta mô tả một cấu trúc dữ liệu lưu mọi thông tin về một trạng thái cụ thể ($len$, $link$ và danh sách các phép chuyển).
Nếu cần, có thể thêm vào đây một cờ kết thúc cũng như các thông tin khác.
Ta lưu danh sách phép chuyển dưới dạng $map$, nhờ đó đạt được tổng cộng $O(n)$ bộ nhớ và $O(n \log k)$ thời gian để xử lý toàn bộ xâu.

<!-- vi:them -->
> **Ghi chú của người dịch:** Câu đầu của đoạn này trong bản gốc viết "transition" (phép chuyển); phải là trạng thái.
<!-- /vi:them -->

```{.cpp file=suffix_automaton_struct}
struct state {
    int len, link;
    map<char, int> next;
};
```

Bản thân automat hậu tố được lưu trong một mảng các cấu trúc $state$ này.
Ta lưu kích thước hiện tại $sz$ cùng biến $last$, là trạng thái ứng với toàn bộ xâu tại thời điểm đó.

```{.cpp file=suffix_automaton_def}
const int MAXLEN = 100000;
state st[MAXLEN * 2];
int sz, last;
```

Đây là hàm khởi tạo automat hậu tố (tạo một automat hậu tố chỉ có một trạng thái).

```{.cpp file=suffix_automaton_init}
void sa_init() {
    st[0].len = 0;
    st[0].link = -1;
    sz++;
    last = 0;
}
```

Và cuối cùng là cài đặt của hàm chính - hàm này thêm ký tự tiếp theo vào cuối xâu hiện tại và xây lại automat cho phù hợp.

```{.cpp file=suffix_automaton_extend}
void sa_extend(char c) {
    int cur = sz++;
    st[cur].len = st[last].len + 1;
    int p = last;
    while (p != -1 && !st[p].next.count(c)) {
        st[p].next[c] = cur;
        p = st[p].link;
    }
    if (p == -1) {
        st[cur].link = 0;
    } else {
        int q = st[p].next[c];
        if (st[p].len + 1 == st[q].len) {
            st[cur].link = q;
        } else {
            int clone = sz++;
            st[clone].len = st[p].len + 1;
            st[clone].next = st[q].next;
            st[clone].link = st[q].link;
            while (p != -1 && st[p].next[c] == q) {
                st[p].next[c] = clone;
                p = st[p].link;
            }
            st[q].link = st[cur].link = clone;
        }
    }
    last = cur;
}
```

Như đã nói ở trên, nếu hy sinh bộ nhớ ($O(n k)$, trong đó $k$ là kích thước bảng chữ cái) thì có thể đạt thời gian dựng automat $O(n)$, kể cả với bảng chữ cái kích thước $k$ bất kỳ.
Nhưng để làm vậy, ở mỗi trạng thái phải lưu một mảng kích thước $k$ (để nhảy nhanh đến phép chuyển theo chữ cái), và thêm một danh sách mọi phép chuyển (để duyệt nhanh qua chúng).

## Các tính chất bổ sung { #additional-properties }

### Số trạng thái { #number-of-states }

Số trạng thái trong automat hậu tố của xâu $s$ độ dài $n$ **không vượt quá** $2n - 1$ (với $n \ge 2$).

Chứng minh chính là bản thân thuật toán xây dựng, vì ban đầu automat gồm một trạng thái, ở lần lặp thứ nhất và thứ hai chỉ tạo một trạng thái, còn ở $n-2$ bước còn lại mỗi bước tạo nhiều nhất $2$ trạng thái.

Tuy nhiên ta cũng có thể **chỉ ra** ước lượng này **mà không cần biết thuật toán**.
Nhắc lại rằng số trạng thái bằng số tập $endpos$ khác nhau.
Ngoài ra các tập $endpos$ này tạo thành một cây (đỉnh cha chứa trong tập của nó tập của mọi con).
Xét cây này và biến đổi nó một chút:
chừng nào nó còn một đỉnh trong chỉ có một con (nghĩa là tập của đỉnh con thiếu ít nhất một vị trí so với tập của cha), ta tạo thêm một con mới có tập gồm các vị trí còn thiếu.
Cuối cùng ta có một cây trong đó mỗi đỉnh trong có bậc lớn hơn một, và số lá không vượt quá $n$.
Do đó trong một cây như vậy không có quá $2n - 1$ đỉnh.

Cận này của số trạng thái thực sự đạt được với mọi $n$.
Một xâu như vậy là:

$$\text{"abbb}\dots \text{bbb"}$$

Ở mỗi lần lặp, kể từ lần thứ ba, thuật toán sẽ tách một trạng thái, cho ra đúng $2n - 1$ trạng thái.

### Số phép chuyển { #number-of-transitions }

Số phép chuyển trong automat hậu tố của xâu $s$ độ dài $n$ **không vượt quá** $3n - 4$ (với $n \ge 3$).

Ta chứng minh điều này:

Trước tiên ta ước lượng số phép chuyển liên tục.
Xét một cây khung gồm các đường đi dài nhất trong automat bắt đầu tại trạng thái $t_0$.
Bộ khung này chỉ gồm các cạnh liên tục, do đó số cạnh của nó nhỏ hơn số trạng thái, tức là không vượt quá $2n - 2$.

Bây giờ ta ước lượng số phép chuyển không liên tục.
Gọi phép chuyển không liên tục đang xét là $(p, q)$ với ký tự $c$.
Ta lấy xâu tương ứng $u + c + w$, trong đó xâu $u$ ứng với đường đi dài nhất từ trạng thái đầu đến $p$, còn $w$ ứng với đường đi dài nhất từ $q$ đến một trạng thái kết thúc bất kỳ.
Một mặt, các xâu $u + c + w$ ứng với các phép chuyển không liên tục khác nhau là khác nhau (vì các xâu $u$ và $w$ chỉ được tạo bởi các phép chuyển liên tục).
Mặt khác, theo định nghĩa trạng thái kết thúc, mỗi xâu $u + c + w$ như vậy là một hậu tố của toàn bộ xâu $s$.
Vì $s$ chỉ có $n$ hậu tố không rỗng, và không xâu $u + c + w$ nào có thể chứa $s$ (do toàn bộ xâu chỉ gồm các phép chuyển liên tục), tổng số phép chuyển không liên tục không vượt quá $n - 1$.

Kết hợp hai ước lượng này ta được cận $3n - 3$.
Tuy nhiên, vì số trạng thái lớn nhất chỉ đạt được với bộ thử $\text{"abbb\dots bbb"}$ và trường hợp này rõ ràng có ít hơn $3n - 3$ phép chuyển, ta được cận chặt hơn là $3n - 4$ cho số phép chuyển trong automat hậu tố.

Cận này cũng đạt được với xâu:

$$\text{"abbb}\dots \text{bbbc"}$$

## Ứng dụng { #applications }

Ở đây ta xem xét một số bài toán giải được bằng automat hậu tố.
Để đơn giản, ta giả sử kích thước bảng chữ cái $k$ là hằng số, nhờ đó có thể coi độ phức tạp của việc thêm một ký tự và việc duyệt là hằng số.

### Kiểm tra sự xuất hiện { #check-for-occurrence }

Cho một văn bản $T$ và nhiều mẫu $P$.
Ta phải kiểm tra xem các xâu $P$ có xuất hiện như một xâu con của $T$ hay không.

Ta dựng automat hậu tố của văn bản $T$ trong $O(length(T))$ thời gian.
Để kiểm tra mẫu $P$ có xuất hiện trong $T$ không, ta đi theo các phép chuyển, bắt đầu từ $t_0$, theo các ký tự của $P$.
Nếu đến một lúc nào đó không có phép chuyển, thì mẫu $P$ không xuất hiện như một xâu con của $T$.
Nếu xử lý được toàn bộ xâu $P$ theo cách này thì xâu đó có xuất hiện trong $T$.

Rõ ràng việc này tốn $O(length(P))$ thời gian cho mỗi xâu $P$.
Hơn nữa, thuật toán thực chất tìm được độ dài của tiền tố dài nhất của $P$ xuất hiện trong văn bản.

### Số xâu con khác nhau { #number-of-different-substrings }

Cho một xâu $S$.
Cần tính số xâu con khác nhau.

Ta dựng automat hậu tố cho xâu $S$.

Mỗi xâu con của $S$ ứng với một đường đi nào đó trong automat.
Do đó số xâu con khác nhau bằng số đường đi khác nhau trong automat bắt đầu tại $t_0$.

Vì automat hậu tố là đồ thị có hướng không chu trình, số đường đi khác nhau có thể tính bằng quy hoạch động.

Cụ thể, gọi $d[v]$ là số đường đi bắt đầu tại trạng thái $v$ (kể cả đường đi độ dài không).
Khi đó ta có công thức truy hồi:

$$d[v] = 1 + \sum_{w : (v, w, c) \in DAWG} d[w]$$

Tức là $d[v]$ biểu diễn được dưới dạng tổng các đáp án của mọi đầu cuối của các phép chuyển từ $v$.

Số xâu con khác nhau là giá trị $d[t_0] - 1$ (vì ta không đếm xâu con rỗng).

Tổng độ phức tạp thời gian: $O(length(S))$


Một cách khác là tận dụng việc mỗi trạng thái $v$ khớp với các xâu con có độ dài $[minlen(v),len(v)]$.
Do đó, với $minlen(v) = 1 + len(link(v))$, tổng số xâu con phân biệt tại trạng thái $v$ là $len(v) - minlen(v) + 1 = len(v) - (1 + len(link(v))) + 1 = len(v) - len(link(v))$.

Điều này được minh họa ngắn gọn dưới đây:

```cpp
long long get_diff_strings(){
    long long tot = 0;
    for(int i = 1; i < sz; i++) {
        tot += st[i].len - st[st[i].link].len;
    }
    return tot;
}
```

Cách này cũng là $O(length(S))$, nhưng không cần bộ nhớ phụ và không có lời gọi đệ quy, nên trên thực tế chạy nhanh hơn.

### Tổng độ dài của mọi xâu con khác nhau { #total-length-of-all-different-substrings }

Cho một xâu $S$.
Ta muốn tính tổng độ dài của tất cả các xâu con khác nhau của nó.

Lời giải tương tự bài trước, chỉ khác là giờ phần quy hoạch động phải xét hai đại lượng:
số xâu con khác nhau $d[v]$ và tổng độ dài của chúng $ans[v]$.

Cách tính $d[v]$ đã được mô tả ở bài trước.
Giá trị $ans[v]$ có thể tính bằng công thức truy hồi:

$$ans[v] = \sum_{w : (v, w, c) \in DAWG} d[w] + ans[w]$$

Ta lấy đáp án của mỗi đỉnh kề $w$ rồi cộng thêm $d[w]$ (vì mỗi xâu con dài thêm một ký tự khi xuất phát từ trạng thái $v$).

Bài này cũng tính được trong $O(length(S))$ thời gian.

Một cách khác, ta lại tận dụng việc mỗi trạng thái $v$ khớp với các xâu con có độ dài $[minlen(v),len(v)]$.
Vì $minlen(v) = 1 + len(link(v))$ và theo công thức tổng cấp số cộng $S_n = n \cdot \frac{a_1+a_n}{2}$ (trong đó $S_n$ là tổng của $n$ số hạng, $a_1$ là số hạng đầu và $a_n$ là số hạng cuối), ta tính được tổng độ dài các xâu con tại một trạng thái trong thời gian hằng số. Sau đó cộng các tổng này trên mọi trạng thái $v \neq t_0$ của automat. Đoạn mã dưới đây thể hiện điều đó:

```cpp
long long get_tot_len_diff_substings() {
    long long tot = 0;
    for(int i = 1; i < sz; i++) {
        long long shortest = st[st[i].link].len + 1;
        long long longest = st[i].len;
        
        long long num_strings = longest - shortest + 1;
        long long cur = num_strings * (longest + shortest) / 2;
        tot += cur;
    }
    return tot;
}
```

Cách này chạy trong $O(length(S))$ thời gian, nhưng theo thực nghiệm nhanh hơn 20 lần so với phiên bản quy hoạch động có nhớ trên các xâu ngẫu nhiên. Nó không cần bộ nhớ phụ và không dùng đệ quy.

### Xâu con thứ $k$ theo thứ tự từ điển { #lexicographically-k-th-substring data-toc-label="Xâu con thứ k theo thứ tự từ điển" }

Cho một xâu $S$.
Ta phải trả lời nhiều truy vấn.
Với mỗi số $K_i$ cho trước, ta phải tìm xâu thứ $K_i$ trong danh sách mọi xâu con sắp theo thứ tự từ điển.

Lời giải bài này dựa trên ý tưởng của hai bài trước.
Xâu con thứ $k$ theo thứ tự từ điển ứng với đường đi thứ $k$ theo thứ tự từ điển trong automat hậu tố.
Do đó, sau khi đếm số đường đi từ mỗi trạng thái, ta dễ dàng tìm được đường đi thứ $k$ bắt đầu từ gốc của automat.

Cách này tốn $O(length(S))$ thời gian tiền xử lý, sau đó $O(length(ans) \cdot k)$ cho mỗi truy vấn (trong đó $ans$ là đáp án của truy vấn và $k$ là kích thước bảng chữ cái).

### Phép dịch vòng nhỏ nhất { #smallest-cyclic-shift }

Cho một xâu $S$.
Ta muốn tìm xâu dịch vòng nhỏ nhất theo thứ tự từ điển.

Ta dựng automat hậu tố cho xâu $S + S$.
Khi đó automat sẽ chứa mọi xâu dịch vòng của xâu $S$ dưới dạng các đường đi.

Vì vậy bài toán quy về tìm đường đi độ dài $length(S)$ nhỏ nhất theo thứ tự từ điển, việc này làm được một cách đơn giản: bắt đầu ở trạng thái đầu và tham lam đi theo các phép chuyển có ký tự nhỏ nhất.

Tổng độ phức tạp thời gian là $O(length(S))$.

### Số lần xuất hiện { #number-of-occurrences }

Cho một văn bản $T$.
Ta phải trả lời nhiều truy vấn.
Với mỗi mẫu $P$ cho trước, ta phải tìm số lần xâu $P$ xuất hiện trong xâu $T$ như một xâu con.

Ta dựng automat hậu tố cho văn bản $T$.

Tiếp theo, ta tiền xử lý như sau:
với mỗi trạng thái $v$ của automat, ta tính số $cnt[v]$ bằng kích thước của tập $endpos(v)$.
Thực tế, mọi xâu ứng với cùng một trạng thái $v$ xuất hiện trong văn bản $T$ số lần bằng nhau, và bằng số vị trí trong tập $endpos$.

Tuy nhiên ta không thể dựng tường minh các tập $endpos$, nên chỉ xét kích thước $cnt$ của chúng.

Để tính chúng, ta làm như sau.
Với mỗi trạng thái, nếu nó không được tạo ra bằng nhân bản (và không phải trạng thái đầu $t_0$), ta khởi tạo $cnt = 1$.
Sau đó ta duyệt mọi trạng thái theo thứ tự độ dài $len$ giảm dần, và cộng giá trị hiện tại $cnt[v]$ vào liên kết hậu tố:

$$cnt[link(v)] \text{ += } cnt[v]$$

Việc này cho giá trị đúng ở mọi trạng thái.

Tại sao điều này đúng?
Số trạng thái được tạo ra _không_ bằng nhân bản đúng bằng $length(T)$, và $i$ trạng thái đầu trong số đó xuất hiện khi ta thêm $i$ ký tự đầu.
Vì vậy với mỗi trạng thái này ta đếm vị trí tương ứng mà tại đó nó được xử lý.
Do đó ban đầu ta có $cnt = 1$ cho mỗi trạng thái như vậy, và $cnt = 0$ cho mọi trạng thái còn lại.

Sau đó ta áp dụng phép toán sau cho mỗi $v$: $cnt[link(v)] \text{ += } cnt[v]$.
Ý nghĩa của nó là: nếu xâu $v$ xuất hiện $cnt[v]$ lần thì mọi hậu tố của nó cũng xuất hiện tại đúng các vị trí kết thúc đó, do đó cũng $cnt[v]$ lần.

Tại sao thủ tục này không đếm thừa (tức là không đếm một vị trí hai lần)?
Vì ta chỉ cộng các vị trí của một trạng thái vào đúng một trạng thái khác, nên không thể xảy ra chuyện một trạng thái chuyển các vị trí của nó đến một trạng thái khác hai lần theo hai cách.

Như vậy ta tính được các đại lượng $cnt$ cho mọi trạng thái của automat trong $O(length(T))$ thời gian.

Sau đó, để trả lời một truy vấn chỉ cần tra giá trị $cnt[t]$, trong đó $t$ là trạng thái ứng với mẫu, nếu trạng thái đó tồn tại.
Ngược lại thì trả lời $0$.
Trả lời một truy vấn tốn $O(length(P))$ thời gian.

### Vị trí xuất hiện đầu tiên { #first-occurrence-position }

Cho một văn bản $T$ và nhiều truy vấn.
Với mỗi xâu truy vấn $P$, ta muốn tìm vị trí của lần xuất hiện đầu tiên của $P$ trong xâu $T$ (vị trí bắt đầu của $P$).

Ta lại dựng automat hậu tố.
Ngoài ra, ta tính trước vị trí $firstpos$ cho mọi trạng thái của automat, tức là với mỗi trạng thái $v$ ta muốn tìm vị trí $firstpos[v]$ kết thúc của lần xuất hiện đầu tiên.
Nói cách khác, ta muốn tìm trước phần tử nhỏ nhất của mỗi tập $endpos$ (vì hiển nhiên không thể duy trì tường minh mọi tập $endpos$).

Để duy trì các vị trí $firstpos$ này, ta mở rộng hàm `sa_extend()`.
Khi tạo trạng thái mới $cur$, ta đặt:

$$firstpos(cur) = len(cur) - 1$$

Còn khi nhân bản đỉnh $q$ thành $clone$, ta đặt:

$$firstpos(clone) = firstpos(q)$$

(vì lựa chọn giá trị duy nhất còn lại là $firstpos(cur)$, mà giá trị này chắc chắn quá lớn)

Như vậy đáp án của một truy vấn đơn giản là $firstpos(t) - length(P) + 1$, trong đó $t$ là trạng thái ứng với xâu $P$.
Trả lời một truy vấn cũng chỉ tốn $O(length(P))$ thời gian.

### Mọi vị trí xuất hiện { #all-occurrence-positions }

Lần này ta phải đưa ra mọi vị trí xuất hiện trong xâu $T$.

Ta lại dựng automat hậu tố cho văn bản $T$.
Tương tự bài trước, ta tính vị trí $firstpos$ cho mọi trạng thái.

Rõ ràng $firstpos(t)$ thuộc đáp án, nếu $t$ là trạng thái ứng với xâu truy vấn $P$.
Vậy là ta đã tính đến trạng thái của automat chứa $P$.
Còn cần tính đến những trạng thái nào khác?
Mọi trạng thái ứng với những xâu nhận $P$ làm hậu tố.
Nói cách khác, ta cần tìm mọi trạng thái đến được trạng thái $t$ qua các liên kết hậu tố.

Do đó, để giải bài này ta cần lưu ở mỗi trạng thái một danh sách các tham chiếu hậu tố trỏ đến nó.
Đáp án của truy vấn sẽ gồm mọi $firstpos$ của từng trạng thái tìm được khi chạy DFS / BFS từ trạng thái $t$, chỉ dùng các tham chiếu hậu tố.

Tổng cộng, cách này cần $O(length (T))$ để tiền xử lý và $O(length(P) + answer(P))$ cho mỗi truy vấn, trong đó $answer(P)$ — là kích thước đáp án.

Trước hết, ta đi xuống automat theo từng ký tự của mẫu để tìm nút xuất phát, tốn $O(length(P))$. Sau đó ta dùng cách làm trên, chạy trong $O(answer(P))$ thời gian, vì ta không thăm một trạng thái hai lần (do từ mỗi trạng thái chỉ có một liên kết hậu tố đi ra, nên không thể có hai đường đi khác nhau dẫn đến cùng một trạng thái).

Ta chỉ cần lưu ý rằng hai trạng thái khác nhau có thể có cùng giá trị $firstpos$.
Điều này xảy ra nếu một trạng thái được tạo ra bằng cách nhân bản trạng thái kia.
Tuy nhiên, việc này không làm hỏng độ phức tạp, vì mỗi trạng thái chỉ có thể có nhiều nhất một bản sao.

<!-- vi:them -->
> **Ghi chú của người dịch:** Thực ra một trạng thái có thể bị nhân bản nhiều lần (ví dụ khi dựng automat cho xâu "cabbab"). Độ phức tạp $O(answer(P))$ vẫn đúng: mỗi trạng thái nhân bản có ít nhất hai con trong cây liên kết hậu tố, nên số bản sao được thăm ít hơn số trạng thái không phải bản sao.
<!-- /vi:them -->

Hơn nữa, ta còn có thể loại được các vị trí trùng bằng cách không in vị trí từ các trạng thái nhân bản.
Thực vậy, trạng thái nào mà một trạng thái nhân bản đi đến được thì trạng thái gốc cũng đi đến được.
Vì vậy, nếu ta ghi nhớ cờ `is_cloned` cho mỗi trạng thái thì có thể đơn giản bỏ qua các trạng thái nhân bản và chỉ in $firstpos$ của các trạng thái còn lại.

Đây là phác thảo cài đặt:

```cpp
struct state {
    ...
    bool is_clone;
    int first_pos;
    vector<int> inv_link;
};

// after constructing the automaton
for (int v = 1; v < sz; v++) {
    st[st[v].link].inv_link.push_back(v);
}

// output all positions of occurrences
void output_all_occurrences(int v, int P_length) {
    if (!st[v].is_clone)
        cout << st[v].first_pos - P_length + 1 << endl;
    for (int u : st[v].inv_link)
        output_all_occurrences(u, P_length);
}
```

### Xâu ngắn nhất không xuất hiện { #shortest-non-appearing-string }

Cho một xâu $S$ và một bảng chữ cái nào đó.
Ta phải tìm một xâu có độ dài nhỏ nhất không xuất hiện trong $S$.

Ta sẽ áp dụng quy hoạch động trên automat hậu tố dựng cho xâu $S$.

Gọi $d[v]$ là đáp án cho nút $v$, tức là ta đã xử lý xong một phần xâu con, hiện đang ở trạng thái $v$, và muốn tìm số ký tự ít nhất phải thêm vào để gặp một phép chuyển không tồn tại.
Tính $d[v]$ rất đơn giản.
Nếu có ít nhất một ký tự của bảng chữ cái không có phép chuyển tương ứng thì $d[v] = 1$.
Ngược lại thì một ký tự là không đủ, nên ta phải lấy giá trị nhỏ nhất trong các đáp án qua mọi phép chuyển:

$$d[v] = 1 + \min_{w:(v,w,c) \in SA} d[w].$$

Đáp án của bài toán là $d[t_0]$, và có thể khôi phục xâu cụ thể nhờ mảng $d[]$ đã tính.

### Xâu con chung dài nhất của hai xâu { #longest-common-substring-of-two-strings }

Cho hai xâu $S$ và $T$.
Ta phải tìm xâu con chung dài nhất, tức là một xâu $X$ xuất hiện như xâu con trong $S$ và cũng trong $T$.

Ta dựng automat hậu tố cho xâu $S$.

Bây giờ ta lấy xâu $T$, và với mỗi tiền tố, tìm hậu tố dài nhất của tiền tố này có trong $S$.
Nói cách khác, với mỗi vị trí trong xâu $T$, ta muốn tìm xâu con chung dài nhất của $S$ và $T$ kết thúc tại vị trí đó.

Để làm việc này ta dùng hai biến: **trạng thái hiện tại** $v$ và **độ dài hiện tại** $l$.
Hai biến này mô tả phần đang khớp: độ dài của nó và trạng thái ứng với nó.

Ban đầu $v = t_0$ và $l = 0$, tức là phần khớp rỗng.

Bây giờ ta mô tả cách thêm một ký tự $T[i]$ và tính lại đáp án cho nó.

  - Nếu từ $v$ có phép chuyển theo ký tự $T[i]$ thì ta chỉ việc đi theo phép chuyển đó và tăng $l$ lên một.
  - Nếu không có phép chuyển như vậy, ta phải rút ngắn phần đang khớp, nghĩa là cần đi theo liên kết hậu tố: $v = link(v)$.
    Đồng thời phải rút ngắn độ dài hiện tại.
    Hiển nhiên ta cần gán $l = len(v)$, vì sau khi đi qua liên kết hậu tố, ta đến một trạng thái mà xâu dài nhất ứng với nó là một xâu con.
  - Nếu vẫn không có phép chuyển theo ký tự cần thiết, ta lặp lại, tiếp tục đi qua liên kết hậu tố và giảm $l$, cho đến khi tìm được phép chuyển hoặc đến trạng thái giả $-1$ (nghĩa là ký hiệu $T[i]$ hoàn toàn không xuất hiện trong $S$, nên ta gán $v = l = 0$).

Đáp án của bài toán là giá trị lớn nhất trong mọi giá trị $l$.

Độ phức tạp của phần này là $O(length(T))$, vì trong một bước ta hoặc tăng $l$ lên một, hoặc đi vài lần qua các liên kết hậu tố, mỗi lần đều làm giảm giá trị $l$.

Cài đặt:

```cpp
string lcs (string S, string T) {
    sa_init();
    for (int i = 0; i < S.size(); i++)
        sa_extend(S[i]);
 
    int v = 0, l = 0, best = 0, bestpos = 0;
    for (int i = 0; i < T.size(); i++) {
        while (v && !st[v].next.count(T[i])) {
            v = st[v].link ;
            l = st[v].len;
        }
        if (st[v].next.count(T[i])) {
            v = st [v].next[T[i]];
            l++;
        }
        if (l > best) {
            best = l;
            bestpos = i;
        }
    }
    return T.substr(bestpos - best + 1, best);
} 
```

### Xâu con chung dài nhất của nhiều xâu { #largest-common-substring-of-multiple-strings }

Cho $k$ xâu $S_i$.
Ta phải tìm xâu con chung dài nhất, tức là một xâu $X$ xuất hiện như xâu con trong mọi xâu $S_i$.

Ta nối tất cả các xâu thành một xâu lớn $T$, ngăn cách chúng bằng các ký tự đặc biệt $D_i$ (mỗi xâu một ký tự):

$$T = S_1 + D_1 + S_2 + D_2 + \dots + S_k + D_k.$$

Sau đó ta dựng automat hậu tố cho xâu $T$.

Bây giờ ta cần tìm trong automat một xâu nằm trong mọi xâu $S_i$, và việc này làm được nhờ các ký tự đặc biệt đã thêm.
Để ý rằng nếu một xâu con nằm trong xâu $S_j$ nào đó, thì trong automat hậu tố tồn tại một đường đi bắt đầu từ xâu con này, chứa ký tự $D_j$ và không chứa các ký tự còn lại $D_1, \dots, D_{j-1}, D_{j+1}, \dots, D_k$.

Vì vậy ta cần xác định khả năng đến được: với mỗi trạng thái của automat và mỗi ký hiệu $D_i$, có tồn tại đường đi như vậy hay không.
Việc này dễ dàng tính được bằng DFS hoặc BFS kết hợp quy hoạch động.
Sau đó, đáp án của bài toán là xâu $longest(v)$ của trạng thái $v$ mà từ đó tồn tại các đường đi cho mọi ký tự đặc biệt.

## Bài tập luyện tập { #practice-problems }

  - [CSES - Finding Patterns](https://cses.fi/problemset/task/2102)
  - [CSES - Counting Patterns](https://cses.fi/problemset/task/2103)
  - [CSES - String Matching](https://cses.fi/problemset/task/1753)
  - [CSES - Patterns Positions](https://cses.fi/problemset/task/2104)
  - [CSES - Distinct Substrings](https://cses.fi/problemset/task/2105)
  - [CSES - Word Combinations](https://cses.fi/problemset/task/1731)
  - [CSES - String Distribution](https://cses.fi/problemset/task/2110)
  - [AtCoder - K-th Substring](https://atcoder.jp/contests/abc097/tasks/arc097_a)
  - [SPOJ - SUBLEX](https://www.spoj.com/problems/SUBLEX/)
  - [Codeforces - Cyclical Quest](https://codeforces.com/problemset/problem/235/C)
  - [Codeforces - String](https://codeforces.com/contest/128/problem/B)
