---
tags:
  - Translated
e_maxx_link: suffix_automata
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/suffix-automaton.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Máy tự động # Suffix
**suffix automaton** là một cấu trúc dữ liệu mạnh mẽ cho phép giải quyết nhiều vấn đề liên quan đến chuỗi.
Ví dụ: bạn có thể tìm kiếm tất cả các lần xuất hiện của một chuỗi trong một chuỗi khác hoặc đếm số lượng chuỗi con khác nhau của một chuỗi nhất định.
Cả hai nhiệm vụ đều có thể được giải quyết trong thời gian tuyến tính với sự trợ giúp của máy tự động hậu tố.
Về mặt trực quan, một máy tự động hậu tố có thể được hiểu là dạng nén của **tất cả các chuỗi con** của một chuỗi nhất định.
Một sự thật ấn tượng là máy tự động hậu tố chứa tất cả thông tin này ở dạng nén cao.
Đối với chuỗi có độ dài $n$, nó chỉ yêu cầu bộ nhớ $O(n)$.
Hơn nữa, nó cũng có thể được xây dựng theo thời gian $O(n)$ (nếu chúng ta coi kích thước $k$ của bảng chữ cái là một hằng số), nếu không thì cả bộ nhớ và độ phức tạp về thời gian sẽ là $O(n \log k)$.
Tính tuyến tính của kích thước của ô tô hậu tố được phát hiện lần đầu tiên vào năm 1983 bởi Blumer và cộng sự, và vào năm 1985, thuật toán tuyến tính đầu tiên cho việc xây dựng đã được trình bày bởi Crochemore và Blumer.
## Định nghĩa của hậu tố automaton
Một máy tự động hậu tố cho một chuỗi nhất định $s$ là một **DFA** tối thiểu (máy tự động hữu hạn xác định / máy trạng thái hữu hạn xác định) chấp nhận tất cả các hậu tố của chuỗi $s$.
Nói cách khác:
Máy tự động hậu tố  -  A là một biểu đồ tuần hoàn có định hướng.
    Các đỉnh được gọi là **states** và các cạnh được gọi là **transitions** giữa các trạng thái.
 -  Một trong các trạng thái $t_0$ là **intrạng thái ban đầu** và nó phải là nguồn của biểu đồ (tất cả các trạng thái khác đều có thể truy cập được từ $t_0$).
 -  Each **transition** được gắn nhãn bằng một số ký tự.
    Tất cả các quá trình chuyển đổi bắt nguồn từ một trạng thái phải có nhãn **Khác**.
 -  Một hoặc nhiều trạng thái được đánh dấu là **trạng thái đầu cuối**.
    Nếu chúng ta bắt đầu từ trạng thái ban đầu $t_0$ và di chuyển dọc theo các chuyển đổi sang trạng thái cuối, thì nhãn của các chuyển đổi đã qua phải đánh vần một trong các hậu tố của chuỗi $s$.
    Mỗi hậu tố của $s$ phải được đánh vần bằng cách sử dụng đường dẫn từ $t_0$ đến trạng thái đầu cuối.
 -   Ôtôm có hậu tố chứa số đỉnh tối thiểu trong số tất cả các ô tô thỏa mãn các điều kiện được mô tả ở trên.
Thuộc tính chuỗi con ### 
Thuộc tính đơn giản và quan trọng nhất của máy tự động hậu tố là nó chứa thông tin về tất cả các chuỗi con của chuỗi $s$.
Bất kỳ đường dẫn nào bắt đầu ở trạng thái ban đầu $t_0$, nếu chúng ta viết ra nhãn của các quá trình chuyển đổi, sẽ tạo thành chuỗi con **** của $s$.
Và ngược lại mọi chuỗi con của $s$ đều tương ứng với một đường dẫn nhất định bắt đầu từ $t_0$.
Để đơn giản hóa việc giải thích, chúng ta sẽ nói rằng chuỗi con **tương ứng** với đường dẫn đó (bắt đầu từ $t_0$ và các nhãn đánh vần chuỗi con).
Và ngược lại, chúng ta nói rằng bất kỳ đường dẫn nào ** đều tương ứng với** với chuỗi được đánh vần bởi nhãn của nó.
Một hoặc nhiều đường dẫn có thể dẫn đến một trạng thái.
Vì vậy, chúng ta sẽ nói rằng trạng thái ** tương ứng với ** với tập hợp các chuỗi tương ứng với các đường dẫn này.
### Ví dụ về automata hậu tố được xây dựng
Ở đây chúng tôi sẽ trình bày một số ví dụ về automata hậu tố cho một số chuỗi đơn giản.
Chúng ta sẽ biểu thị trạng thái ban đầu bằng màu xanh lam và trạng thái cuối bằng màu xanh lá cây.
Đối với chuỗi $s =~ \text{""}$:
![Máy tự động hậu tố cho ""](SA.png)
Đối với chuỗi $s =~ \text{"a"}$:
![Máy tự động hậu tố cho "a"](SAa.png)
Đối với chuỗi $s =~ \text{"aa"}$:
![Máy tự động hậu tố cho "aa"](SAaa.png)
Đối với chuỗi $s =~ \text{"ab"}$:
![Máy tự động hậu tố cho "ab"](SAab.png)
Đối với chuỗi $s =~ \text{"aba"}$:
![Máy tự động hậu tố cho "aba"](SAaba.png)
Đối với chuỗi $s =~ \text{"abb"}$:
![Máy tự động hậu tố cho "abb"](SAabb.png)
Đối với chuỗi $s =~ \text{"abbb"}$:
![Máy tự động hậu tố cho "abbb"](SAabbb.png)
## Xây dựng trong thời gian tuyến tính
Trước khi mô tả thuật toán xây dựng một ô tô hậu tố trong thời gian tuyến tính, chúng ta cần giới thiệu một số khái niệm mới và các chứng minh đơn giản, những khái niệm này sẽ rất quan trọng trong việc hiểu cấu trúc.
### Vị trí cuối $endpos$ {data-toc-label="Vị trí cuối"}
Xem xét mọi chuỗi con không trống $t$ của chuỗi $s$.
Chúng ta sẽ biểu thị bằng $endpos(t)$ tập hợp tất cả các vị trí trong chuỗi $s$, trong đó các lần xuất hiện của $t$ là kết thúc. Ví dụ: chúng ta có $endpos(\text{"bc"}) = \{2, 4\}$ cho chuỗi $\text{"abcbc"}$.
Chúng ta sẽ gọi hai chuỗi con là $t_1$ và $t_2$ $endpos$ tương đương, nếu tập kết thúc của chúng trùng nhau: $endpos(t_1) = endpos(t_2)$.
Do đó, tất cả các chuỗi con không trống của chuỗi $s$ có thể được phân tách thành một số lớp tương đương **** theo tập hợp $endpos$ của chúng.
Hóa ra, trong một máy có hậu tố $endpos$, các chuỗi con tương đương ** tương ứng với cùng một trạng thái**.
Nói cách khác, số trạng thái trong một máy tự động hậu tố bằng số lượng lớp tương đương giữa tất cả các chuỗi con, cộng với trạng thái ban đầu.
Mỗi trạng thái của một máy tự động hậu tố tương ứng với một hoặc nhiều chuỗi con có cùng giá trị $endpos$.
Sau này chúng ta sẽ mô tả thuật toán xây dựng bằng cách sử dụng giả định này.
Sau đó chúng ta sẽ thấy rằng tất cả các thuộc tính cần thiết của một máy tự động hậu tố, ngoại trừ tính chất cực tiểu, đều được đáp ứng.
Và cực tiểu tuân theo định lý Nerode (định lý này sẽ không được chứng minh trong bài viết này).
Chúng ta có thể thực hiện một số nhận xét quan trọng liên quan đến các giá trị $endpos$:
**Llemma 1**:
Hai chuỗi con không trống $u$ và $w$ (với $length(u) \le length(w)$) tương đương với $endpos$, nếu và chỉ khi chuỗi $u$ xuất hiện trong $s$ chỉ ở dạng hậu tố của $w$.
Bằng chứng là hiển nhiên.
Nếu $u$ và $w$ có cùng giá trị $endpos$ thì $u$ là hậu tố của $w$ và chỉ xuất hiện dưới dạng hậu tố của $w$ trong $s$.
Và nếu $u$ là hậu tố của $w$ và chỉ xuất hiện ở dạng hậu tố trong $s$, thì các giá trị $endpos$ theo định nghĩa là bằng nhau.
**Llemma 2**:
Xem xét hai chuỗi con không trống $u$ và $w$ (với $length(u) \le length(w)$).
Khi đó, các tập $endpos$ của họ hoàn toàn không giao nhau hoặc $endpos(w)$ là tập con của $endpos(u)$.
Và nó phụ thuộc vào việc $u$ có phải là hậu tố của $w$ hay không.
$$\begin{cases}
endpos(w) \subseteq endpos(u) & \text{if } u \text{ is a suffix of } w \\\\
endpos(w) \cap endpos(u) = \emptyset & \text{otherwise}
\end{cases}$$

Bằng chứng:
Nếu các bộ $endpos(u)$ và $endpos(w)$ có ít nhất một phần tử chung thì các chuỗi $u$ và $w$ đều kết thúc ở vị trí đó, tức là $u$ là hậu tố của $w$.
Nhưng sau đó, ở mỗi lần xuất hiện của $w$ cũng xuất hiện chuỗi con $u$, có nghĩa là $endpos(w)$ là tập con của $endpos(u)$.
**Llemma 3**:
Hãy xem xét lớp tương đương $endpos$.
Sắp xếp tất cả các chuỗi con trong lớp này theo độ dài giảm dần.
Sau đó, trong chuỗi kết quả, mỗi chuỗi con sẽ ngắn hơn chuỗi trước một, đồng thời sẽ là hậu tố của chuỗi trước.
Nói cách khác, trong cùng một lớp tương đương, các chuỗi con ngắn hơn thực sự là hậu tố của các chuỗi con dài hơn và chúng có tất cả độ dài có thể có trong một khoảng nhất định $[x; y]$.
Bằng chứng:
Sửa một số lớp tương đương $endpos$.
Nếu nó chỉ chứa một chuỗi thì bổ đề hiển nhiên đúng.
Bây giờ giả sử số lượng chuỗi trong lớp lớn hơn một.
Theo Bổ đề 1, hai chuỗi tương đương $endpos$ khác nhau luôn theo cách sao cho chuỗi ngắn hơn là hậu tố thích hợp của chuỗi dài hơn.
Do đó, không thể có hai chuỗi có cùng độ dài trong lớp tương đương.
Hãy biểu thị bằng $w$ chuỗi dài nhất và thông qua $u$ chuỗi ngắn nhất trong lớp tương đương.
Theo Bổ đề 1, chuỗi $u$ là hậu tố thích hợp của chuỗi $w$.
Bây giờ hãy xem xét bất kỳ hậu tố nào của $w$ có độ dài trong khoảng $[length(u); length(w)]$.
Dễ dàng nhận thấy hậu tố này cũng được chứa trong cùng một lớp tương đương.
Bởi vì hậu tố này chỉ có thể xuất hiện dưới dạng hậu tố $w$ trong chuỗi $s$ (vì hậu tố ngắn hơn $u$ chỉ xuất hiện trong $s$ dưới dạng hậu tố $w$).
Do đó, theo Bổ đề 1, hậu tố này là $endpos$-tương đương với chuỗi $w$.
Liên kết hậu tố ### $link$ {data-toc-label="Liên kết hậu tố"}
Hãy xem xét một số trạng thái $v \ne t_0$ trong máy tự động.
Như chúng ta đã biết, trạng thái $v$ tương ứng với lớp chuỗi có cùng giá trị $endpos$.
Và nếu chúng ta biểu thị bằng $w$ chuỗi dài nhất trong số các chuỗi này thì tất cả các chuỗi khác đều là hậu tố của $w$.
Chúng tôi cũng biết một số hậu tố đầu tiên của chuỗi $w$ (nếu chúng tôi xem xét các hậu tố theo thứ tự độ dài giảm dần của chúng) đều có trong lớp tương đương này và tất cả các hậu tố khác (ít nhất một hậu tố khác - hậu tố trống) đều nằm trong một số lớp khác.
Chúng tôi biểu thị bằng $t$ hậu tố lớn nhất như vậy và tạo liên kết hậu tố với nó.
Nói cách khác, liên kết hậu tố **** $link(v)$ dẫn đến trạng thái tương ứng với hậu tố ** dài nhất** của $w$ nằm trong lớp tương đương $endpos$ khác.
Ở đây chúng tôi giả sử rằng trạng thái ban đầu $t_0$ tương ứng với lớp tương đương của chính nó (chỉ chứa chuỗi trống) và để thuận tiện, chúng tôi đặt $endpos(t_0) = \{-1, 0, \dots, length(s)-1\}$.
**Llemma 4**:
Liên kết hậu tố tạo thành **tree** với gốc $t_0$.
Bằng chứng:
Hãy xem xét trạng thái tùy ý $v \ne t_0$.
Liên kết hậu tố $link(v)$ dẫn đến trạng thái tương ứng với các chuỗi có độ dài nhỏ hơn hoàn toàn (điều này tuân theo định nghĩa của các liên kết hậu tố và từ Bổ đề 3).
Do đó, bằng cách di chuyển dọc theo các liên kết hậu tố, sớm hay muộn chúng ta sẽ đến trạng thái ban đầu $t_0$, tương ứng với chuỗi trống.
**Llemma 5**:
Nếu chúng ta xây dựng một cây bằng cách sử dụng các tập hợp $endpos$ (theo quy tắc là tập hợp của nút cha chứa các tập hợp của tất cả các nút con dưới dạng tập hợp con), thì cấu trúc sẽ trùng với cây liên kết hậu tố.
Bằng chứng:
Thực tế là chúng ta có thể xây dựng một cây bằng cách sử dụng các tập hợp $endpos$ theo trực tiếp từ Bổ đề 2 (rằng hai tập hợp bất kỳ hoặc không giao nhau hoặc tập hợp này nằm trong tập hợp kia).
Bây giờ chúng ta hãy xem xét trạng thái tùy ý $v \ne t_0$ và liên kết hậu tố $link(v)$ của nó.
Từ định nghĩa của liên kết hậu tố và từ Bổ đề 2, nó suy ra rằng
$$endpos(v) \subseteq endpos(link(v)),$$

cùng với bổ đề trước chứng minh khẳng định:
cây liên kết hậu tố về cơ bản là cây tập hợp $endpos$.
Đây là **example** của một cây liên kết hậu tố trong bản dựng máy tự động hậu tố cho chuỗi $\text{"abcbc"}$.
Các nút được gắn nhãn bằng chuỗi con dài nhất từ ​​lớp tương đương tương ứng.
![Máy tự động hậu tố cho "abcbc" với các liên kết hậu tố](SA_suffix_links.png)
### Tóm tắt
Trước khi tiếp tục với thuật toán, chúng tôi tóm tắt lại kiến ​​thức tích lũy được và giới thiệu một số ký hiệu phụ trợ.
- Các chuỗi con của chuỗi $s$ có thể được phân tách thành các lớp tương đương theo vị trí cuối của chúng là $endpos$.
- Automaton hậu tố bao gồm trạng thái ban đầu $t_0$, cũng như một trạng thái cho mỗi lớp tương đương $endpos$.
- Đối với mỗi trạng thái $v$ một hoặc nhiều chuỗi con khớp với nhau.
  Chúng tôi biểu thị bằng $longest(v)$ chuỗi dài nhất như vậy và thông qua $len(v)$ độ dài của nó.
  Chúng tôi biểu thị bằng $shortest(v)$ chuỗi con ngắn nhất như vậy và độ dài của nó bằng $minlen(v)$.
  Khi đó tất cả các chuỗi tương ứng với trạng thái này là các hậu tố khác nhau của chuỗi $longest(v)$ và có tất cả độ dài có thể có trong khoảng $[minlen(v); len(v)]$.
- Đối với mỗi trạng thái $v \ne t_0$, một liên kết hậu tố được xác định là một liên kết dẫn đến trạng thái tương ứng với hậu tố của chuỗi $longest(v)$ có độ dài $minlen(v) - 1$.
  Các liên kết hậu tố tạo thành một cây có gốc là $t_0$, đồng thời cây này tạo thành mối quan hệ bao hàm giữa các bộ $endpos$.
- Chúng tôi có thể thể hiện $minlen(v)$ cho $v \ne t_0$ bằng cách sử dụng liên kết hậu tố $link(v)$ như:  
$$minlen(v) = len(link(v)) + 1$$

- Nếu chúng ta bắt đầu từ trạng thái tùy ý $v_0$ và đi theo các liên kết hậu tố thì sớm hay muộn chúng ta sẽ đạt đến trạng thái ban đầu $t_0$.
  Trong trường hợp này, chúng ta thu được một chuỗi các khoảng rời rạc $[minlen(v_i); len(v_i)]$, kết hợp lại tạo thành khoảng liên tục $[0; len(v_0)]$.
Thuật toán ### 
Bây giờ chúng ta có thể tiến hành thuật toán.
Thuật toán sẽ là **online**, tức là chúng ta sẽ thêm từng ký tự của chuỗi và sửa đổi máy tự động cho phù hợp trong từng bước.
Để đạt được mức tiêu thụ bộ nhớ tuyến tính, chúng tôi sẽ chỉ lưu trữ các giá trị $len$, $link$ và danh sách chuyển đổi ở mỗi trạng thái.
Chúng tôi sẽ không gắn nhãn các trạng thái đầu cuối (nhưng sau này chúng tôi sẽ chỉ ra cách sắp xếp các nhãn này sau khi xây dựng máy tự động hậu tố).
Ban đầu máy tự động bao gồm một trạng thái duy nhất $t_0$, trạng thái này sẽ là chỉ mục $0$ (các trạng thái còn lại sẽ nhận được chỉ số $1, 2, \dots$).
Chúng tôi chỉ định nó là $len = 0$ và $link = -1$ để thuận tiện ($-1$ sẽ là trạng thái hư cấu, không tồn tại).
Bây giờ toàn bộ nhiệm vụ tập trung vào việc triển khai quy trình **thêm một ký tự** $c$ vào cuối chuỗi hiện tại.
Hãy để chúng tôi mô tả quá trình này:
  - Hãy để $last$ là trạng thái tương ứng với toàn bộ chuỗi trước khi thêm ký tự $c$.
    (Ban đầu, chúng tôi đặt $last = 0$ và chúng tôi sẽ thay đổi $last$ ở bước cuối cùng của thuật toán cho phù hợp.)
  - Tạo trạng thái mới $cur$ và gán nó với $len(cur) = len(last) + 1$.
    Giá trị $link(cur)$ chưa được biết vào thời điểm đó.
  - Bây giờ chúng ta thực hiện quy trình sau:
    Chúng tôi bắt đầu ở trạng thái $last$.
    Mặc dù không có quá trình chuyển đổi thông qua chữ cái $c$, chúng tôi sẽ thêm quá trình chuyển đổi sang trạng thái $cur$ và theo liên kết hậu tố.
    Nếu tại một thời điểm nào đó đã tồn tại sự chuyển đổi thông qua chữ cái $c$ thì chúng tôi sẽ dừng và biểu thị trạng thái này bằng $p$.
  - Nếu chúng tôi không tìm thấy trạng thái như vậy $p$ thì chúng tôi đã đạt đến trạng thái hư cấu $-1$, khi đó chúng tôi chỉ cần gán $link(cur) = 0$ và rời đi.
  - Giả sử bây giờ chúng ta đã tìm thấy trạng thái $p$, từ đó tồn tại sự chuyển đổi thông qua chữ cái $c$.
    Chúng ta sẽ biểu thị trạng thái mà quá trình chuyển đổi dẫn tới bằng $q$.
  - Bây giờ chúng ta có hai trường hợp. $len(p) + 1 = len(q)$ hoặc không.
  - Nếu $len(p) + 1 = len(q)$, thì chúng ta chỉ cần gán $link(cur) = q$ và rời đi.
  - Nếu không thì phức tạp hơn một chút.
    Cần phải có **clone** trạng thái $q$:
    chúng tôi tạo trạng thái mới $clone$, sao chép tất cả dữ liệu từ $q$ (liên kết hậu tố và chuyển tiếp) ngoại trừ giá trị $len$.
    Chúng tôi sẽ chỉ định $len(clone) = len(p) + 1$.
Sau khi nhân bản, chúng tôi chuyển liên kết hậu tố từ $cur$ đến $clone$, cũng như từ $q$ để sao chép.
Cuối cùng, chúng ta cần đi bộ từ trạng thái $p$ trở lại bằng cách sử dụng các liên kết hậu tố miễn là có sự chuyển đổi qua $c$ sang trạng thái $q$ và chuyển hướng tất cả những trạng thái đó sang trạng thái $clone$.
  - Trong bất kỳ trường hợp nào trong ba trường hợp, sau khi hoàn tất quy trình, chúng tôi cập nhật giá trị $last$ với trạng thái $cur$.
Nếu chúng ta cũng muốn biết trạng thái nào là **terminal** và trạng thái nào không, chúng ta có thể tìm thấy tất cả các trạng thái đầu cuối sau khi xây dựng máy tự động hậu tố hoàn chỉnh cho toàn bộ chuỗi $s$.
Để thực hiện việc này, chúng ta lấy trạng thái tương ứng với toàn bộ chuỗi (được lưu trong biến $last$) và đi theo các liên kết hậu tố của nó cho đến khi đạt đến trạng thái ban đầu.
Chúng tôi sẽ đánh dấu tất cả các trạng thái đã truy cập là điểm cuối.
Dễ hiểu là làm như vậy chúng ta sẽ đánh dấu chính xác các trạng thái tương ứng với tất cả các hậu tố của chuỗi $s$, chính là các trạng thái cuối.
Trong phần tiếp theo, chúng ta sẽ xem xét chi tiết từng bước và hiển thị độ chính xác **** của nó.
Ở đây chúng tôi chỉ lưu ý rằng, vì chúng tôi chỉ tạo một hoặc hai trạng thái mới cho mỗi ký tự của $s$, nên máy tự động hậu tố chứa số trạng thái tuyến tính ****.
Độ tuyến tính của số lần chuyển đổi và nói chung độ tuyến tính của thời gian chạy của thuật toán chưa rõ ràng và chúng sẽ được chứng minh sau khi chúng tôi chứng minh tính đúng đắn.
### Tính đúng đắn
  - Chúng tôi sẽ gọi quá trình chuyển đổi $(p, q)$ **continuous** nếu $len(p) + 1 = len(q)$.
    Mặt khác, tức là khi $len(p) + 1 < len(q)$, quá trình chuyển đổi sẽ được gọi là **không liên tục**.
Như chúng ta có thể thấy từ mô tả thuật toán, các chuyển đổi liên tục và không liên tục sẽ dẫn đến các trường hợp khác nhau của thuật toán.
    Quá trình chuyển đổi liên tục được cố định và sẽ không bao giờ thay đổi nữa.
    Ngược lại, quá trình chuyển đổi không liên tục có thể thay đổi khi các chữ cái mới được thêm vào chuỗi (phần cuối của cạnh chuyển tiếp có thể thay đổi).
  - Để tránh sự mơ hồ, chúng tôi sẽ biểu thị chuỗi mà hậu tố tự động được tạo trước khi thêm ký tự hiện tại $c$, bằng $s$.
  - Thuật toán bắt đầu bằng việc tạo trạng thái mới $cur$, trạng thái này sẽ tương ứng với toàn bộ chuỗi $s + c$.
    Rõ ràng là tại sao chúng ta phải tạo ra một trạng thái mới.
    Cùng với ký tự mới, một lớp tương đương mới được tạo ra.
  - Sau khi tạo trạng thái mới, chúng ta duyệt qua các liên kết hậu tố bắt đầu từ trạng thái tương ứng với toàn bộ chuỗi $s$.
    Đối với mỗi trạng thái, chúng tôi cố gắng thêm một quá trình chuyển đổi có ký tự $c$ sang trạng thái mới $cur$.
    Do đó, chúng tôi thêm vào mỗi hậu tố của $s$ ký tự $c$.
    Tuy nhiên, chúng tôi chỉ có thể thêm các chuyển đổi mới này nếu chúng không xung đột với chuyển đổi hiện có.
    Do đó, ngay khi chúng tôi tìm thấy quá trình chuyển đổi hiện có với $c$, chúng tôi phải dừng lại.
  - Trong trường hợp đơn giản nhất, chúng tôi đã đạt đến trạng thái hư cấu $-1$.
    Điều này có nghĩa là chúng tôi đã thêm phần chuyển đổi bằng $c$ vào tất cả các hậu tố của $s$.
    Điều này cũng có nghĩa là ký tự $c$ trước đây chưa từng là một phần của chuỗi $s$.
    Do đó, liên kết hậu tố của $cur$ phải dẫn đến trạng thái $0$.
  - Trong trường hợp thứ hai, chúng tôi đã gặp một quá trình chuyển đổi $(p, q)$ hiện có.
    Điều này có nghĩa là chúng tôi đã cố thêm chuỗi $x + c$ (trong đó $x$ là hậu tố của $s$) vào máy mà ** đã tồn tại** trong máy (chuỗi $x + c$ đã xuất hiện dưới dạng chuỗi con của $s$).
    Vì chúng tôi giả định rằng máy tự động cho chuỗi $s$ được xây dựng chính xác nên chúng tôi không nên thêm quá trình chuyển đổi mới tại đây.
Tuy nhiên có một khó khăn.
    Liên kết hậu tố từ trạng thái $cur$ sẽ dẫn đến trạng thái nào?
    Chúng ta phải tạo một liên kết hậu tố đến một trạng thái, trong đó chuỗi dài nhất chính xác là $x + c$, tức là $len$ của trạng thái này phải là $len(p) + 1$.
    Tuy nhiên, có thể trạng thái đó chưa tồn tại, tức là $len(q) > len(p) + 1$.
    Trong trường hợp này, chúng ta phải tạo một trạng thái như vậy, bằng cách **splitting** trạng thái $q$.
  - Nếu quá trình chuyển đổi $(p, q)$ diễn ra liên tục thì $len(q) = len(p) + 1$.
    Trong trường hợp này mọi thứ đều đơn giản.
    Chúng tôi hướng liên kết hậu tố từ $cur$ đến trạng thái $q$.
  - Nếu không thì quá trình chuyển đổi không liên tục, tức là $len(q) > len(p) + 1$.
    Điều này có nghĩa là trạng thái $q$ không chỉ tương ứng với hậu tố của $s + c$ có độ dài $len(p) + 1$ mà còn tương ứng với các chuỗi con dài hơn của $s$.
    Chúng ta không thể làm gì khác hơn là **tách** trạng thái $q$ thành hai trạng thái phụ, sao cho trạng thái đầu tiên có độ dài $len(p) + 1$.
Làm thế nào chúng ta có thể chia cắt một tiểu bang?
    Chúng tôi có **clone** trạng thái $q$, trạng thái này cung cấp cho chúng tôi trạng thái $clone$ và chúng tôi đặt $len(clone) = len(p) + 1$.
    Chúng tôi sao chép tất cả các quá trình chuyển đổi từ $q$ sang $clone$, vì chúng tôi không muốn thay đổi các đường dẫn đi qua $q$.
    Ngoài ra, chúng tôi đặt liên kết hậu tố từ $clone$ thành đích của liên kết hậu tố của $q$ và đặt liên kết hậu tố của $q$ thành $clone$.
Và sau khi tách trạng thái, chúng ta đặt liên kết hậu tố từ $cur$ thành $clone$.
Ở bước cuối cùng, chúng tôi thay đổi một số chuyển đổi sang $q$, chúng tôi chuyển hướng chúng sang $clone$.
    Những chuyển đổi nào chúng ta phải thay đổi?
    Chỉ cần chuyển hướng các chuyển tiếp tương ứng với tất cả các hậu tố của chuỗi $w + c$ là đủ (trong đó $w$ là chuỗi dài nhất của $p$), tức là chúng ta cần tiếp tục di chuyển dọc theo các liên kết hậu tố, bắt đầu từ đỉnh $p$ cho đến khi chúng ta đạt đến trạng thái hư cấu $-1$ hoặc một quá trình chuyển đổi mà dẫn đến trạng thái khác với $q$.
### Số hoạt động tuyến tính
Đầu tiên, chúng ta ngay lập tức giả định rằng kích thước của bảng chữ cái là **constant**.
Nếu không đúng như vậy thì sẽ không thể nói về độ phức tạp thời gian tuyến tính.
Danh sách các chuyển đổi từ một đỉnh sẽ được lưu trữ dưới dạng cây cân bằng, cho phép bạn thực hiện nhanh chóng các thao tác tìm kiếm phím và thêm phím.
Do đó, nếu chúng ta biểu thị kích thước của bảng chữ cái bằng $k$ thì hành vi tiệm cận của thuật toán sẽ là $O(n \log k)$ với bộ nhớ $O(n)$.
Tuy nhiên, nếu bảng chữ cái đủ nhỏ thì bạn có thể hy sinh bộ nhớ bằng cách tránh các cây cân bằng và lưu trữ các chuyển đổi ở mỗi đỉnh dưới dạng một mảng có độ dài $k$ (để tìm kiếm nhanh bằng phím) và một danh sách động (để duyệt nhanh tất cả các phím có sẵn).
Do đó, chúng tôi đạt được độ phức tạp về thời gian $O(n)$ cho thuật toán, nhưng với chi phí là độ phức tạp của bộ nhớ $O(n k)$.
Vì vậy, chúng tôi sẽ coi kích thước của bảng chữ cái là không đổi, tức là mỗi thao tác tìm kiếm chuyển tiếp trên một ký tự, thêm chuyển tiếp, tìm kiếm chuyển tiếp tiếp theo - tất cả các thao tác này có thể được thực hiện trong $O(1)$.
Nếu chúng ta xem xét tất cả các phần của thuật toán, thì nó sẽ chứa ba vị trí trong thuật toán trong đó độ phức tạp tuyến tính không rõ ràng:
  - Vị trí đầu tiên là duyệt qua các liên kết hậu tố từ trạng thái $last$, thêm các hiệu ứng chuyển tiếp với ký tự $c$.
  - Vị trí thứ hai là sao chép các chuyển đổi khi trạng thái $q$ được sao chép sang trạng thái mới $clone$.
  - Vị trí thứ ba đang thay đổi quá trình chuyển đổi dẫn đến $q$, chuyển hướng chúng đến $clone$.
Chúng tôi sử dụng thực tế là kích thước của máy tự động hậu tố (cả về số lượng trạng thái và số lần chuyển đổi) là **Tuyến tính**.
(Bằng chứng về tính tuyến tính của số trạng thái là chính thuật toán và bằng chứng về tính tuyến tính của số trạng thái được đưa ra dưới đây, sau khi thực hiện thuật toán).
Do đó, tổng độ phức tạp của ** vị trí thứ nhất và thứ hai** là rõ ràng, xét cho cùng thì mỗi thao tác chỉ thêm một lần chuyển đổi mới được khấu hao vào máy tự động.
Vẫn còn phải ước tính tổng độ phức tạp của **vị trí thứ ba**, trong đó chúng tôi chuyển hướng các chuyển tiếp, ban đầu chỉ tới $q$, tới $clone$.
Chúng tôi biểu thị $v = longest(p)$.
Đây là hậu tố của chuỗi $s$ và với mỗi lần lặp, độ dài của nó giảm đi - và do đó, vị trí $v$ là hậu tố của chuỗi $s$ tăng đều đều sau mỗi lần lặp.
Trong trường hợp này, nếu trước lần lặp đầu tiên của vòng lặp, chuỗi $v$ tương ứng ở độ sâu $k$ ($k \ge 2$) từ $last$ (bằng cách tính độ sâu là số lượng liên kết hậu tố), thì sau lần lặp cuối cùng, chuỗi $v + c$ sẽ là $2$-th liên kết hậu tố trên đường dẫn từ $cur$ (sẽ trở thành giá trị mới $last$).
Như vậy, mỗi lần lặp của vòng lặp này sẽ dẫn đến vị trí của chuỗi $longest(link(link(last))$ làm hậu tố của chuỗi hiện tại sẽ tăng lên một cách đơn điệu.
Do đó, chu trình này không thể được thực hiện nhiều hơn số lần lặp $n$, điều này bắt buộc phải chứng minh.
### Thực hiện
Đầu tiên chúng tôi mô tả cấu trúc dữ liệu sẽ lưu trữ tất cả thông tin về một quá trình chuyển đổi cụ thể ($len$, $link$ và danh sách các chuyển đổi).
Nếu cần, bạn có thể thêm cờ đầu cuối tại đây cũng như các thông tin khác.
Chúng tôi sẽ lưu trữ danh sách chuyển đổi dưới dạng $map$, cho phép chúng tôi đạt được tổng bộ nhớ $O(n)$ và thời gian $O(n \log k)$ để xử lý toàn bộ chuỗi.
```{.cpp file=suffix_automaton_struct}
struct state {
    int len, link;
    map<char, int> next;
};
```

Bản thân máy tự động hậu tố sẽ được lưu trữ trong một mảng các cấu trúc này $state$.
Chúng tôi lưu trữ kích thước hiện tại $sz$ và cả biến $last$, trạng thái tương ứng với toàn bộ chuỗi tại thời điểm hiện tại.
```{.cpp file=suffix_automaton_def}
const int MAXLEN = 100000;
state st[MAXLEN * 2];
int sz, last;
```

Chúng tôi đưa ra một hàm khởi tạo một máy tự động hậu tố (tạo một máy tự động hậu tố với một trạng thái duy nhất).
```{.cpp file=suffix_automaton_init}
void sa_init() {
    st[0].len = 0;
    st[0].link = -1;
    sz++;
    last = 0;
}
```

Và cuối cùng chúng tôi thực hiện chức năng chính - thêm ký tự tiếp theo vào cuối dòng hiện tại, xây dựng lại máy cho phù hợp.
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

Như đã đề cập ở trên, nếu bạn hy sinh bộ nhớ ($O(n k)$, trong đó $k$ là kích thước của bảng chữ cái), thì bạn có thể đạt được thời gian xây dựng của máy trong $O(n)$, ngay cả đối với bất kỳ kích thước bảng chữ cái nào $k$.
Nhưng để làm được điều này, bạn sẽ phải lưu trữ một mảng có kích thước $k$ ở mỗi trạng thái (để chuyển nhanh sang phần chuyển đổi của chữ cái) và bổ sung một danh sách tất cả các phần chuyển đổi (để nhanh chóng lặp lại các phần chuyển đổi của chúng).
## Thuộc tính bổ sung
### Số trạng thái
Số trạng thái trong một ô tô hậu tố của chuỗi $s$ có độ dài $n$ ** không vượt quá** $2n - 1$ (đối với $n \ge 2$).
Bằng chứng là chính thuật toán xây dựng, vì ban đầu máy tự động bao gồm một trạng thái và trong lần lặp thứ nhất và thứ hai, chỉ một trạng thái duy nhất sẽ được tạo và trong các bước $n-2$ còn lại, hầu hết các trạng thái $2$ sẽ được tạo từng trạng thái.
Tuy nhiên, chúng ta cũng có thể **hiển thị** ước tính ** này mà không cần biết thuật toán**.
Chúng ta hãy nhớ lại rằng số lượng trạng thái bằng số lượng các bộ $endpos$ khác nhau.
Ngoài ra, các tập hợp $endpos$ này tạo thành một cây (một đỉnh cha chứa tất cả các tập hợp con trong tập hợp của nó).
Hãy xem xét cây này và biến đổi nó một chút:
miễn là nó có một đỉnh trong chỉ có một con (có nghĩa là tập con thiếu ít nhất một vị trí so với tập cha), chúng ta tạo một con mới với tập các vị trí còn thiếu.
Cuối cùng, chúng ta có một cây trong đó mỗi đỉnh bên trong có bậc lớn hơn một và số lượng lá không vượt quá $n$.
Do đó, không có nhiều hơn các đỉnh $2n - 1$ trong một cây như vậy.
Giới hạn số lượng trạng thái này thực sự có thể đạt được đối với mỗi $n$.
Một chuỗi có thể là:
$$\text{"abbb}\dots \text{bbb"}$$

Trong mỗi lần lặp, bắt đầu từ lần lặp thứ ba, thuật toán sẽ phân chia một trạng thái, dẫn đến chính xác các trạng thái $2n - 1$.
### Số lần chuyển đổi
Số lần chuyển tiếp trong máy tự động hậu tố của chuỗi $s$ có độ dài $n$ ** không vượt quá** $3n - 4$ (đối với $n \ge 3$).
Hãy để chúng tôi chứng minh điều này:
Đầu tiên chúng ta hãy ước tính số lần chuyển tiếp liên tục.
Hãy xem xét cây bao trùm của các đường đi dài nhất trong máy tự động bắt đầu ở trạng thái $t_0$.
Khung này sẽ chỉ bao gồm các cạnh liên tục và do đó số lượng của chúng ít hơn số lượng trạng thái, tức là nó không vượt quá $2n - 2$.
Bây giờ chúng ta hãy ước tính số lần chuyển tiếp không liên tục.
Đặt quá trình chuyển đổi không liên tục hiện tại là $(p, q)$ với ký tự $c$.
Chúng tôi lấy chuỗi tương ứng $u + c + w$, trong đó chuỗi $u$ tương ứng với đường đi dài nhất từ ​​trạng thái ban đầu đến $p$ và $w$ đến đường dẫn dài nhất từ ​​$q$ đến bất kỳ trạng thái đầu cuối nào.
Một mặt, mỗi chuỗi $u + c + w$ như vậy đối với mỗi chuỗi không hoàn chỉnh sẽ khác nhau (vì các chuỗi $u$ và $w$ chỉ được hình thành bằng các chuyển đổi hoàn chỉnh).
Mặt khác, mỗi chuỗi $u + c + w$ như vậy, theo định nghĩa của các trạng thái đầu cuối, sẽ là hậu tố của toàn bộ chuỗi $s$.
Vì chỉ có $n$ hậu tố không trống của $s$ và không có chuỗi nào $u + c + w$ có thể chứa $s$ (vì toàn bộ chuỗi chỉ chứa các chuyển tiếp hoàn chỉnh), nên tổng số chuyển đổi không hoàn chỉnh không vượt quá $n - 1$.
Kết hợp hai ước tính này sẽ cho chúng ta $3n - 3$ bị ràng buộc.
Tuy nhiên, vì số lượng trạng thái tối đa chỉ có thể đạt được với trường hợp thử nghiệm $\text{"abbb\dots bbb"}$ và trường hợp này rõ ràng có ít hơn các chuyển đổi $3n - 3$, nên chúng tôi có được giới hạn chặt chẽ hơn của $3n - 4$ cho số lượng chuyển đổi trong một máy tự động hậu tố.
Giới hạn này cũng có thể đạt được bằng chuỗi:
$$\text{"abbb}\dots \text{bbbc"}$$

## Ứng dụng
Ở đây chúng ta xem xét một số nhiệm vụ có thể được giải quyết bằng cách sử dụng máy tự động hậu tố.
Để đơn giản, chúng tôi giả định rằng kích thước bảng chữ cái $k$ là không đổi, điều này cho phép chúng tôi coi độ phức tạp của việc thêm một ký tự và quá trình truyền tải là không đổi.
### Kiểm tra sự xuất hiện
Cho một văn bản $T$ và nhiều mẫu $P$.
Chúng ta phải kiểm tra xem chuỗi $P$ có xuất hiện dưới dạng chuỗi con của $T$ hay không.
Chúng tôi xây dựng một máy tự động hậu tố của văn bản $T$ trong thời gian $O(length(T))$.
Để kiểm tra xem mẫu $P$ có xuất hiện trong $T$ hay không, chúng tôi thực hiện theo các chuyển đổi, bắt đầu từ $t_0$, theo các ký tự của $P$.
Nếu tại một thời điểm nào đó không tồn tại quá trình chuyển đổi thì mẫu $P$ sẽ không xuất hiện dưới dạng chuỗi con của $T$.
Nếu chúng ta có thể xử lý toàn bộ chuỗi $P$ theo cách này thì chuỗi đó sẽ xuất hiện trong $T$.
Rõ ràng là việc này sẽ mất thời gian $O(length(P))$ cho mỗi chuỗi $P$.
Hơn nữa, thuật toán thực sự tìm thấy độ dài của tiền tố dài nhất $P$ xuất hiện trong văn bản.
### Số lượng chuỗi con khác nhau
Cho một chuỗi $S$.
Bạn muốn tính số lượng chuỗi con khác nhau.
Chúng ta hãy xây dựng một máy tự động hậu tố cho chuỗi $S$.
Mỗi chuỗi con của $S$ tương ứng với một số đường dẫn trong máy tự động.
Do đó, số lượng chuỗi con khác nhau bằng số lượng đường dẫn khác nhau trong máy tự động bắt đầu từ $t_0$.
Cho rằng máy tự động hậu tố là một đồ thị tuần hoàn có hướng, số cách khác nhau có thể được tính toán bằng lập trình động.
Cụ thể, gọi $d[v]$ là số đường đi, bắt đầu từ trạng thái $v$ (bao gồm cả đường đi có độ dài bằng 0).
Khi đó ta có đệ quy:
$$d[v] = 1 + \sum_{w : (v, w, c) \in DAWG} d[w]$$

tức là $d[v]$ có thể được biểu thị dưới dạng tổng các câu trả lời cho tất cả các đầu của quá trình chuyển đổi của $v$.
Số lượng chuỗi con khác nhau là giá trị $d[t_0] - 1$ (vì chúng tôi không tính chuỗi con trống).
Tổng thời gian phức tạp: $O(length(S))$

Ngoài ra, chúng ta có thể lợi dụng thực tế là mỗi trạng thái $v$ khớp với các chuỗi con có độ dài $[minlen(v),len(v)]$.
Do đó, với $minlen(v) = 1 + len(link(v))$, chúng ta có tổng số chuỗi con riêng biệt ở trạng thái $v$ là $len(v) - minlen(v) + 1 = len(v) - (1 + len(link(v))) + 1 = len(v) - len(link(v))$.
Điều này được thể hiện ngắn gọn dưới đây:
```cpp
long long get_diff_strings(){
    long long tot = 0;
    for(int i = 1; i < sz; i++) {
        tot += st[i].len - st[st[i].link].len;
    }
    return tot;
}
```

Mặc dù đây cũng là $O(length(S))$ nhưng nó không yêu cầu thêm dung lượng và không có lệnh gọi đệ quy, do đó chạy nhanh hơn trong thực tế.
### Tổng độ dài của tất cả các chuỗi con khác nhau
Cho một chuỗi $S$.
Chúng tôi muốn tính tổng chiều dài của tất cả các chuỗi con khác nhau của nó.
Cách giải tương tự như cách trước, chỉ có điều bây giờ cần xét hai đại lượng cho phần quy hoạch động:
số lượng chuỗi con khác nhau $d[v]$ và tổng độ dài $ans[v]$ của chúng.
Chúng tôi đã mô tả cách tính $d[v]$ trong nhiệm vụ trước.
Giá trị $ans[v]$ có thể được tính bằng cách sử dụng đệ quy:
$$ans[v] = \sum_{w : (v, w, c) \in DAWG} d[w] + ans[w]$$

Chúng tôi lấy câu trả lời của mỗi đỉnh liền kề $w$ và thêm vào đó $d[w]$ (vì mỗi chuỗi con dài hơn một ký tự khi bắt đầu từ trạng thái $v$).
Một lần nữa, nhiệm vụ này có thể được tính toán trong thời gian $O(length(S))$.
Ngoài ra, một lần nữa, chúng ta có thể tận dụng thực tế là mỗi trạng thái $v$ khớp với các chuỗi con có độ dài $[minlen(v),len(v)]$.
Vì $minlen(v) = 1 + len(link(v))$ và công thức chuỗi số học $S_n = n \cdot \frac{a_1+a_n}{2}$ (trong đó $S_n$ biểu thị tổng của các số hạng $n$, $a_1$ đại diện cho số hạng đầu tiên và $a_n$ đại diện cho số hạng cuối cùng), chúng ta có thể tính toán độ dài của chuỗi con tại một trạng thái trong thời gian không đổi.  Sau đó, chúng tôi tổng hợp các tổng này cho từng trạng thái $v \neq t_0$ trong máy tự động. Điều này được hiển thị bằng mã dưới đây:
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

Cách tiếp cận này chạy trong thời gian $O(length(S))$ nhưng chạy thử nghiệm nhanh hơn 20 lần so với phiên bản lập trình động được ghi nhớ trên các chuỗi ngẫu nhiên. Nó không yêu cầu thêm không gian và không có đệ quy.
### LChuỗi con thứ k theo từ điển $k$ {data-toc-label="Chuỗi con thứ k theo từ điển"}
Cho một chuỗi $S$.
Chúng tôi phải trả lời nhiều câu hỏi.
Đối với mỗi số $K_i$ nhất định, chúng ta phải tìm chuỗi thứ $K_i$ trong danh sách được sắp xếp theo thứ tự từ điển của tất cả các chuỗi con.
Giải pháp cho vấn đề này dựa trên ý tưởng của hai vấn đề trước.
Chuỗi con thứ $k$-th theo từ điển tương ứng với đường dẫn thứ $k$-th theo từ điển trong máy tự động hậu tố.
Do đó, sau khi đếm số lượng đường dẫn từ mỗi trạng thái, chúng ta có thể dễ dàng tìm kiếm đường dẫn thứ $k$ bắt đầu từ gốc của máy tự động.
Việc này làm mất thời gian $O(length(S))$ để xử lý trước và sau đó là $O(length(ans) \cdot k)$ cho mỗi truy vấn (trong đó $ans$ là câu trả lời cho truy vấn và $k$ là kích thước của bảng chữ cái).
### Sự dịch chuyển theo chu kỳ nhỏ nhất
Cho một chuỗi $S$.
Chúng tôi muốn tìm sự dịch chuyển theo chu kỳ nhỏ nhất về mặt từ điển.
Chúng tôi xây dựng một máy tự động hậu tố cho chuỗi $S + S$.
Sau đó, máy tự động sẽ chứa trong chính nó dưới dạng các đường dẫn tất cả các dịch chuyển theo chu kỳ của chuỗi $S$.
Do đó, vấn đề được giảm xuống còn việc tìm đường đi có độ dài nhỏ nhất về mặt từ điển $length(S)$, có thể được thực hiện theo cách đơn giản: chúng ta bắt đầu ở trạng thái ban đầu và nhanh chóng chuyển qua các chuyển đổi với ký tự tối thiểu.
Tổng thời gian phức tạp là $O(length(S))$.
### Số lần xuất hiện
Đối với một văn bản nhất định $T$.
Chúng tôi phải trả lời nhiều câu hỏi.
Đối với mỗi mẫu $P$ nhất định, chúng ta phải tìm hiểu xem chuỗi $P$ xuất hiện bao nhiêu lần trong chuỗi $T$ dưới dạng chuỗi con.
Chúng tôi xây dựng máy tự động hậu tố cho văn bản $T$.
Tiếp theo chúng ta thực hiện quá trình tiền xử lý sau:
đối với mỗi trạng thái $v$ trong máy tự động, chúng tôi tính toán số $cnt[v]$ bằng với kích thước của tập hợp $endpos(v)$.
Trong thực tế, tất cả các chuỗi tương ứng với cùng một trạng thái $v$ xuất hiện trong văn bản $T$ với số lần bằng nhau, bằng số vị trí trong tập $endpos$.
Tuy nhiên, chúng tôi không thể xây dựng các bộ $endpos$ một cách rõ ràng, do đó chúng tôi chỉ xem xét kích thước của chúng là $cnt$.
Để tính toán chúng ta tiến hành như sau.
Đối với mỗi trạng thái, nếu nó không được tạo bằng cách nhân bản (và nếu nó không phải là trạng thái ban đầu $t_0$), chúng tôi sẽ khởi tạo nó bằng $cnt = 1$.
Sau đó, chúng ta sẽ đi qua tất cả các trạng thái theo thứ tự giảm dần độ dài $len$ và thêm giá trị hiện tại $cnt[v]$ vào các liên kết hậu tố:
$$cnt[link(v)] \text{ += } cnt[v]$$

Điều này mang lại giá trị chính xác cho mỗi trạng thái.
Tại sao điều này đúng?
Tổng số trạng thái thu được _not_ thông qua nhân bản chính xác là $length(T)$ và $i$ đầu tiên trong số đó xuất hiện khi chúng tôi thêm các ký tự $i$ đầu tiên.
Do đó, đối với mỗi trạng thái này, chúng tôi tính vị trí tương ứng mà tại đó nó được xử lý.
Do đó, ban đầu chúng ta có $cnt = 1$ cho từng trạng thái như vậy và $cnt = 0$ cho tất cả các trạng thái khác.
Sau đó, chúng tôi áp dụng thao tác sau cho mỗi $v$: $cnt[link(v)] \text{ += } cnt[v]$.
Ý nghĩa đằng sau điều này là nếu một chuỗi $v$ xuất hiện lần $cnt[v]$, thì tất cả các hậu tố của nó cũng xuất hiện ở cùng vị trí cuối, do đó cũng xuất hiện $cnt[v]$ lần.
Tại sao chúng ta không tính quá mức trong quy trình này (tức là không tính một số vị trí hai lần)?
Bởi vì chúng ta chỉ thêm vị trí của một trạng thái vào một trạng thái khác nên không thể xảy ra trường hợp một trạng thái chuyển vị trí của nó sang trạng thái khác hai lần theo hai cách khác nhau.
Vì vậy, chúng ta có thể tính toán đại lượng $cnt$ cho tất cả các trạng thái trong máy tự động trong thời gian $O(length(T))$.
Sau đó, trả lời truy vấn bằng cách tra cứu giá trị $cnt[t]$, trong đó $t$ là trạng thái tương ứng với mẫu, nếu trạng thái đó tồn tại.
Nếu không thì hãy trả lời bằng $0$.
Việc trả lời một truy vấn sẽ mất thời gian của $O(length(P))$.
### Vị trí xuất hiện đầu tiên
Đưa ra một văn bản $T$ và nhiều truy vấn.
Đối với mỗi chuỗi truy vấn $P$, chúng tôi muốn tìm vị trí xuất hiện đầu tiên của $P$ trong chuỗi $T$ (vị trí bắt đầu của $P$).
Chúng tôi lại xây dựng một máy tự động hậu tố.
Ngoài ra, chúng tôi tính toán trước vị trí $firstpos$ cho tất cả các trạng thái trong máy tự động, tức là đối với mỗi trạng thái $v$, chúng tôi muốn tìm vị trí $firstpos[v]$ ở cuối lần xuất hiện đầu tiên.
Nói cách khác, chúng ta muốn tìm trước phần tử tối thiểu của mỗi bộ $endpos$ (vì rõ ràng không thể duy trì rõ ràng tất cả các bộ $endpos$).
Để duy trì các vị trí này $firstpos$, chúng tôi mở rộng chức năng `sa_extend()`.
Khi chúng tôi tạo trạng thái mới $cur$, chúng tôi đặt:
$$firstpos(cur) = len(cur) - 1$$

Và khi chúng tôi sao chép một đỉnh $q$ thành $clone$, chúng tôi đặt:
$$firstpos(clone) = firstpos(q)$$

(vì tùy chọn duy nhất khác cho một giá trị sẽ là $firstpos(cur)$, giá trị này chắc chắn là quá lớn)
Do đó, câu trả lời cho một truy vấn chỉ đơn giản là $firstpos(t) - length(P) + 1$, trong đó $t$ là trạng thái tương ứng với chuỗi $P$.
Việc trả lời lại truy vấn chỉ mất thời gian $O(length(P))$.
### Tất cả vị trí xuất hiện
Lần này chúng ta phải hiển thị tất cả các vị trí xuất hiện trong chuỗi $T$.
Một lần nữa chúng ta xây dựng một máy tự động hậu tố cho văn bản $T$.
Tương tự như trong nhiệm vụ trước, chúng ta tính toán vị trí $firstpos$ cho tất cả các trạng thái.
Rõ ràng $firstpos(t)$ là một phần của câu trả lời, nếu $t$ là trạng thái tương ứng với chuỗi truy vấn $P$.
Vì vậy, chúng tôi đã tính đến trạng thái của máy tự động chứa $P$.
Chúng ta cần tính đến những trạng thái nào khác?
Tất cả các trạng thái tương ứng với các chuỗi mà $P$ là hậu tố.
Nói cách khác, chúng ta cần tìm tất cả các trạng thái có thể đạt tới trạng thái $t$ thông qua các liên kết hậu tố.
Vì vậy để giải quyết vấn đề chúng ta cần lưu cho mỗi trạng thái một danh sách các tham chiếu hậu tố dẫn đến trạng thái đó.
Khi đó, câu trả lời cho truy vấn sẽ chứa tất cả $firstpos$ cho từng trạng thái mà chúng ta có thể tìm thấy trên DFS/BFS bắt đầu từ trạng thái $t$ chỉ sử dụng các tham chiếu hậu tố.
Nhìn chung, điều này yêu cầu $O(length (T))$ để xử lý trước và $O(length(P) + answer(P))$ cho mỗi yêu cầu, trong đó $answer(P)$ — đây là kích thước của câu trả lời.
Đầu tiên, chúng tôi đi xuống máy tự động cho từng ký tự trong mẫu để tìm nút bắt đầu yêu cầu $O(length(P))$.  Sau đó, chúng tôi sử dụng giải pháp thay thế sẽ hoạt động kịp thời $O(answer(P))$, vì chúng tôi sẽ không truy cập một trạng thái hai lần (vì chỉ có một liên kết hậu tố rời khỏi mỗi trạng thái, do đó không thể có hai đường dẫn khác nhau dẫn đến cùng một trạng thái).
Chúng ta chỉ phải tính đến việc hai trạng thái khác nhau có thể có cùng giá trị $firstpos$.
Điều này xảy ra nếu một trạng thái có được bằng cách nhân bản một trạng thái khác.
Tuy nhiên, điều này không làm mất đi sự phức tạp vì mỗi trạng thái chỉ có thể có nhiều nhất một bản sao.
Hơn nữa, chúng ta cũng có thể loại bỏ các vị trí trùng lặp nếu chúng ta không xuất các vị trí từ các trạng thái được nhân bản.
Trên thực tế, một trạng thái mà trạng thái nhân bản có thể đạt tới cũng có thể đạt được từ trạng thái ban đầu.
Do đó, nếu chúng ta nhớ cờ `is_cloned` cho mỗi trạng thái, chúng ta có thể đơn giản bỏ qua các trạng thái được sao chép và chỉ xuất $firstpos$ cho tất cả các trạng thái khác.
Dưới đây là một số bản phác thảo thực hiện:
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

### Chuỗi không xuất hiện ngắn nhất
Cho một chuỗi $S$ và một bảng chữ cái nhất định.
Chúng ta phải tìm một chuỗi có độ dài nhỏ nhất không xuất hiện trong $S$.
Chúng tôi sẽ áp dụng lập trình động trên máy tự động hậu tố được xây dựng cho chuỗi $S$.
Đặt $d[v]$ là câu trả lời cho nút $v$, tức là chúng tôi đã xử lý một phần của chuỗi con, hiện đang ở trạng thái $v$ và muốn tìm số lượng ký tự nhỏ nhất phải được thêm vào để tìm quá trình chuyển đổi không tồn tại.
Việc tính toán $d[v]$ rất đơn giản.
Nếu không có quá trình chuyển đổi sử dụng ít nhất một ký tự trong bảng chữ cái thì $d[v] = 1$.
Mặt khác, một ký tự là không đủ và vì vậy chúng ta cần lấy tối thiểu tất cả các câu trả lời của tất cả các chuyển đổi:
$$d[v] = 1 + \min_{w:(v,w,c) \in SA} d[w].$$

Câu trả lời cho vấn đề sẽ là $d[t_0]$ và chuỗi thực tế có thể được khôi phục bằng mảng tính toán $d[]$.
### Chuỗi con chung dài nhất của hai chuỗi
Cho hai chuỗi $S$ và $T$.
Chúng ta phải tìm chuỗi con chung dài nhất, tức là chuỗi $X$ xuất hiện dưới dạng chuỗi con trong $S$ và cả trong $T$.
Chúng tôi xây dựng một máy tự động hậu tố cho chuỗi $S$.
Bây giờ chúng ta sẽ lấy chuỗi $T$ và với mỗi tiền tố, hãy tìm hậu tố dài nhất của tiền tố này trong $S$.
Nói cách khác, với mỗi vị trí trong chuỗi $T$, chúng ta muốn tìm chuỗi con chung dài nhất của $S$ và $T$ kết thúc ở vị trí đó.
Để làm điều này, chúng ta sẽ sử dụng hai biến, trạng thái hiện tại **** $v$ và chiều dài hiện tại **** $l$.
Hai biến này sẽ mô tả phần khớp hiện tại: độ dài và trạng thái tương ứng với nó.
Ban đầu là $v = t_0$ và $l = 0$, tức là trận đấu trống.
Bây giờ chúng ta hãy mô tả cách chúng ta có thể thêm một ký tự $T[i]$ và tính toán lại câu trả lời cho nó.
  - Nếu có sự chuyển đổi từ $v$ với ký tự $T[i]$, thì chúng tôi chỉ cần thực hiện theo quá trình chuyển đổi và tăng $l$ lên một.
  - Nếu không có quá trình chuyển đổi như vậy, chúng ta phải rút ngắn phần khớp hiện tại, nghĩa là chúng ta cần đi theo liên kết hậu tố: $v = link(v)$.
    Đồng thời, chiều dài hiện tại phải được rút ngắn.
    Rõ ràng là chúng ta cần gán $l = len(v)$, vì sau khi đi qua liên kết hậu tố, chúng ta sẽ ở trạng thái có chuỗi dài nhất tương ứng là chuỗi con.
  - Nếu vẫn không có quá trình chuyển đổi bằng cách sử dụng ký tự được yêu cầu, chúng tôi lặp lại và đi qua liên kết hậu tố và giảm $l$, cho đến khi chúng tôi tìm thấy quá trình chuyển đổi hoặc chúng tôi đạt đến trạng thái hư cấu $-1$ (có nghĩa là ký hiệu $T[i]$ hoàn toàn không xuất hiện trong $S$, vì vậy chúng tôi chỉ định $v = l = 0$).
Câu trả lời cho nhiệm vụ sẽ là giá trị lớn nhất trong tất cả các giá trị $l$.
Độ phức tạp của phần này là $O(length(T))$, vì trong một lần di chuyển, chúng ta có thể tăng $l$ lên một hoặc thực hiện nhiều lần chuyển qua các liên kết hậu tố, mỗi lần chuyển sẽ làm giảm giá trị $l$.
Thực hiện:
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

### LChuỗi con chung lớn nhất của nhiều chuỗi
Có chuỗi $k$ $S_i$ đã cho.
Chúng ta phải tìm chuỗi con chung dài nhất, tức là chuỗi $X$ xuất hiện dưới dạng chuỗi con trong mỗi chuỗi $S_i$.
Chúng ta nối tất cả các chuỗi thành một chuỗi lớn $T$, phân tách các chuỗi bằng ký tự đặc biệt $D_i$ (một ký tự cho mỗi chuỗi):
$$T = S_1 + D_1 + S_2 + D_2 + \dots + S_k + D_k.$$

Sau đó, chúng tôi xây dựng máy tự động hậu tố cho chuỗi $T$.
Bây giờ chúng ta cần tìm một chuỗi trong máy, chuỗi này có trong tất cả các chuỗi $S_i$ và điều này có thể được thực hiện bằng cách sử dụng các ký tự được thêm đặc biệt.
Lưu ý rằng nếu một chuỗi con được bao gồm trong một số chuỗi $S_j$, thì trong hậu tố tự động tồn tại một đường dẫn bắt đầu từ chuỗi con này chứa ký tự $D_j$ và không chứa các ký tự khác $D_1, \dots, D_{j-1}, D_{j+1}, \dots, D_k$.
Vì vậy, chúng ta cần tính toán khả năng đạt được, điều này cho chúng ta biết từng trạng thái của máy và từng ký hiệu $D_i$ nếu tồn tại một đường dẫn như vậy.
Điều này có thể dễ dàng được tính toán bằng DFS hoặc BFS và lập trình động.
Sau đó, câu trả lời cho vấn đề sẽ là chuỗi $longest(v)$ cho trạng thái $v$, từ đó tồn tại các đường dẫn cho tất cả các ký tự đặc biệt.
## Bài tập thực hành
  - [CSES - Tìm mẫu](https://cses.fi/problemset/task/2102)
  - [CSES - Mẫu đếm](https://cses.fi/problemset/task/2103)
  - [CSES - So khớp chuỗi](https://cses.fi/problemset/task/1753)
  - [CSES - Vị trí mẫu](https://cses.fi/problemset/task/2104)
  - [CSES - Chuỗi con riêng biệt](https://cses.fi/problemset/task/2105)
  - [CSES - Tổ hợp từ](https://cses.fi/problemset/task/1731)
  - [CSES - Phân phối chuỗi](https://cses.fi/problemset/task/2110)
  - [AtCoder - Chuỗi con thứ K](https://atcoder.jp/contests/abc097/tasks/arc097_a)
  - [SPOJ - SUBLEX](https://www.spoj.com/problems/SUBLEX/)
  - [Codeforces - Nhiệm vụ theo chu kỳ](https://codeforces.com/problemset/problem/235/C)
  - [Codeforces - Chuỗi](https://codeforces.com/contest/128/problem/B)