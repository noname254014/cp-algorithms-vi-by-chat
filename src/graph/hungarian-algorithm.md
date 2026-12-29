---
tags:
  - Translated
e_maxx_link: assignment_hungary
---

# Thuật toán Hungarian giải bài toán gán { #hungarian-algorithm-for-solving-the-assignment-problem }

## Phát biểu bài toán gán { #statement-of-the-assignment-problem }

Có một số phát biểu chuẩn của bài toán gán (tất cả về cơ bản là tương đương nhau). Dưới đây là một số trong số đó:

- Có $n$ công việc và $n$ công nhân. Mỗi công nhân đưa ra số tiền họ mong đợi cho một công việc cụ thể. Mỗi công nhân chỉ có thể được gán cho một công việc. Mục tiêu là gán các công việc cho các công nhân sao cho tổng chi phí là nhỏ nhất.

- Cho một ma trận $n \times n$ $A$, nhiệm vụ là chọn một số từ mỗi hàng sao cho đúng một số được chọn từ mỗi cột, và tổng các số được chọn là nhỏ nhất.

- Cho một ma trận $n \times n$ $A$, nhiệm vụ là tìm một hoán vị $p$ có độ dài $n$ sao cho giá trị $\sum A[i]\left[p[i]\right]$ là nhỏ nhất.

- Xét một đồ thị hai phía đầy đủ với $n$ đỉnh mỗi phần, trong đó mỗi cạnh được gán một trọng số. Mục tiêu là tìm một ghép cặp hoàn hảo có tổng trọng số nhỏ nhất.

Điều quan trọng cần lưu ý là tất cả các tình huống trên đều là bài toán “**vuông**”, nghĩa là cả hai chiều luôn bằng $n$. Trong thực tế, các phát biểu “**chữ nhật**” tương tự thường gặp, trong đó $n$ không bằng $m$, và nhiệm vụ là chọn $\min(n,m)$ phần tử. Tuy nhiên, có thể nhận thấy rằng bài toán “chữ nhật” luôn có thể được biến thành bài toán “vuông” bằng cách thêm các hàng hoặc cột với các giá trị bằng không hoặc vô hạn, tương ứng.

Ta cũng lưu ý rằng tương tự với việc tìm nghiệm **nhỏ nhất**, ta cũng có thể đặt bài toán tìm nghiệm **lớn nhất**. Tuy nhiên, hai bài toán này tương đương với nhau: chỉ cần nhân tất cả các trọng số với $-1$.

## Thuật toán Hungarian { #hungarian-algorithm }

### Tham khảo lịch sử { #historical-reference }

Thuật toán được phát triển và công bố bởi Harold **Kuhn** vào năm 1955. Chính Kuhn đã đặt cho nó cái tên “Hungarian” vì nó dựa trên công trình trước đó của các nhà toán học người Hungary Dénes Kőnig và Jenő Egerváry.<br>
Năm 1957, James **Munkres** đã chứng minh rằng thuật toán này chạy trong thời gian đa thức (nghiêm ngặt), độc lập với chi phí.<br>
Do đó, trong tài liệu, thuật toán này được biết đến không chỉ với tên “Hungarian”, mà còn là “thuật toán Kuhn-Munkres” hay “thuật toán Munkres”.<br>
Tuy nhiên, gần đây người ta phát hiện vào năm 2006 rằng cùng thuật toán này đã được phát minh **một thế kỷ trước Kuhn** bởi nhà toán học người Đức Carl Gustav **Jacobi**. Công trình của ông, _About the research of the order of a system of arbitrary ordinary differential equations_, được xuất bản sau khi ông mất vào năm 1890, đã chứa, cùng với các phát hiện khác, một thuật toán đa thức để giải bài toán gán. Đáng tiếc, vì ấn phẩm bằng tiếng Latin, nó đã không được các nhà toán học chú ý.

Cũng đáng lưu ý rằng thuật toán nguyên bản của Kuhn có độ phức tạp tiệm cận $\mathcal{O}(n^4)$, và chỉ sau đó Jack **Edmonds** và Richard **Karp** (và độc lập là **Tomizawa**) mới chỉ ra cách cải tiến nó xuống độ phức tạp tiệm cận $\mathcal{O}(n^3)$.

### Thuật toán $\mathcal{O}(n^4)$ { #the-mathcalon4-algorithm }

Để tránh nhầm lẫn, ta lưu ý ngay rằng ta chủ yếu quan tâm đến bài toán gán ở dạng phát biểu ma trận (tức là, cho một ma trận $A$, bạn cần chọn $n$ ô từ đó nằm ở các hàng và cột khác nhau). Ta đánh chỉ số mảng bắt đầu từ $1$, tức là ví dụ, ma trận $A$ có các chỉ số $A[1 \dots n][1 \dots n]$.

Ta cũng sẽ giả sử rằng tất cả các số trong ma trận A đều **không âm** (nếu không phải vậy, bạn luôn có thể làm cho ma trận không âm bằng cách cộng một hằng số nào đó vào tất cả các số).

Ta sẽ gọi **thế năng (potential)** là hai mảng số tùy ý $u[1 \ldots n]$ và $v[1 \ldots n]$, sao cho điều kiện sau được thỏa mãn:

$$u[i]+v[j]\leq A[i][j],\quad i=1\dots n,\ j=1\dots n$$

(Như bạn có thể thấy, $u[i]$ tương ứng với hàng thứ $i$, và $v[j]$ tương ứng với cột thứ $j$ của ma trận).

Ta sẽ gọi **giá trị $f$ của thế năng** là tổng các phần tử của nó:

$$f=\sum_{i=1}^{n} u[i] + \sum_{j=1}^{n} v[j].$$

Một mặt, dễ thấy rằng chi phí của nghiệm mong muốn $sol$ **không nhỏ hơn** giá trị của bất kỳ thế năng nào.

!!! info ""

    **Bổ đề.** $sol\geq f.$

??? info "Chứng minh"

    Nghiệm mong muốn của bài toán gồm $n$ ô của ma trận $A$, nên $u[i]+v[j]\leq A[i][j]$ cho mỗi ô trong số đó. Vì tất cả các phần tử trong $sol$ nằm ở các hàng và cột khác nhau, cộng các bất đẳng thức này trên tất cả các $A[i][j]$ đã chọn, bạn sẽ được $f$ ở vế trái của bất đẳng thức, và $sol$ ở vế phải.

Mặt khác, hóa ra luôn tồn tại một nghiệm và một thế năng biến bất đẳng thức này thành **đẳng thức**. Thuật toán Hungarian mô tả dưới đây sẽ là một chứng minh xây dựng cho sự thật này. Tạm thời, ta chỉ lưu ý rằng nếu một nghiệm bất kỳ có chi phí bằng giá trị của một thế năng nào đó, thì nghiệm đó là **tối ưu**.

Ta cố định một thế năng nào đó. Ta gọi một cạnh $(i,j)$ là **cứng (rigid)** nếu $u[i]+v[j]=A[i][j].$

Nhắc lại một phát biểu thay thế của bài toán gán, dùng đồ thị hai phía. Ký hiệu $H$ là một đồ thị hai phía chỉ gồm các cạnh cứng. Thuật toán Hungarian sẽ duy trì, cho thế năng hiện tại, **ghép cặp có số cạnh lớn nhất** $M$ của đồ thị $H$. Ngay khi $M$ chứa $n$ cạnh, thì lời giải của bài toán chính là $M$ (suy cho cùng, nó sẽ là một nghiệm có chi phí trùng với giá trị của một thế năng).

Ta đi thẳng vào **mô tả thuật toán**.

**Bước 1.** Ban đầu, thế năng được giả sử bằng không ($u[i]=v[i]=0$ cho mọi $i$), và ghép cặp $M$ được giả sử rỗng.

**Bước 2.** Tiếp theo, ở mỗi bước của thuật toán, ta cố gắng, không thay đổi thế năng, tăng lực lượng của ghép cặp hiện tại $M$ thêm một (nhắc lại rằng ghép cặp được tìm trong đồ thị các cạnh cứng $H$). Để làm điều này, ta dùng [Thuật toán Kuhn tìm ghép cặp cực đại trong đồ thị hai phía](kuhn_maximum_bipartite_matching.md) thông thường. Hãy nhắc lại thuật toán ở đây.
Tất cả các cạnh của ghép cặp $M$ được định hướng theo chiều từ phần bên phải sang phần bên trái, và tất cả các cạnh khác của đồ thị $H$ được định hướng theo chiều ngược lại.

Nhắc lại (từ thuật ngữ tìm ghép cặp) rằng một đỉnh được gọi là bão hòa nếu một cạnh của ghép cặp hiện tại kề với nó. Một đỉnh không kề với bất kỳ cạnh nào của ghép cặp hiện tại được gọi là chưa bão hòa. Một đường đi có độ dài lẻ, trong đó cạnh đầu tiên không thuộc ghép cặp, và với tất cả các cạnh tiếp theo có sự xen kẽ thuộc/không thuộc ghép cặp — được gọi là đường đi tăng cường (augmenting path).
Từ tất cả các đỉnh chưa bão hòa ở phần bên trái, một phép duyệt [theo chiều sâu](depth-first-search.md) hoặc [theo chiều rộng](breadth-first-search.md) được khởi động. Nếu, kết quả của phép tìm kiếm, ta có thể đến được một đỉnh chưa bão hòa của phần bên phải, ta đã tìm được một đường đi tăng cường từ phần bên trái sang phần bên phải. Nếu ta đưa các cạnh lẻ của đường đi vào ghép cặp và loại các cạnh chẵn (tức là đưa cạnh thứ nhất vào ghép cặp, loại cạnh thứ hai, đưa cạnh thứ ba, v.v.), thì ta sẽ tăng lực lượng ghép cặp thêm một.

Nếu không có đường đi tăng cường, thì ghép cặp hiện tại $M$ là cực đại trong đồ thị $H$.

**Bước 3.** Nếu ở bước hiện tại, không thể tăng lực lượng của ghép cặp hiện tại, thì một phép tính lại thế năng được thực hiện sao cho, ở các bước tiếp theo, sẽ có nhiều cơ hội hơn để tăng ghép cặp.

Ký hiệu $Z_1$ là tập các đỉnh của phần bên trái đã được duyệt trong lần duyệt cuối của thuật toán Kuhn, và $Z_2$ là tập các đỉnh đã duyệt của phần bên phải.

Ta tính giá trị $\Delta$:

$$\Delta = \min_{i\in Z_1,\ j\notin Z_2} A[i][j]-u[i]-v[j].$$

!!! info ""

     **Bổ đề.** $\Delta > 0.$

??? info "Chứng minh"

    Giả sử $\Delta=0$. Khi đó tồn tại một cạnh cứng $(i,j)$ với $i\in Z_1$ và $j\notin Z_2$. Suy ra cạnh $(i,j)$ phải được định hướng từ phần bên phải sang phần bên trái, tức là $(i,j)$ phải nằm trong ghép cặp $M$. Tuy nhiên, điều này là không thể, vì ta không thể đến được đỉnh bão hòa $i$ trừ khi đi dọc theo cạnh từ j đến i. Vậy $\Delta > 0$.

Giờ ta **tính lại thế năng** theo cách này:

- với tất cả các đỉnh $i\in Z_1$, thực hiện $u[i] \gets u[i]+\Delta$,

- với tất cả các đỉnh $j\in Z_2$, thực hiện $v[j] \gets v[j]-\Delta$.

!!! info ""

    **Bổ đề.** Thế năng thu được vẫn là một thế năng đúng.

??? info "Chứng minh"

    Ta sẽ chứng minh rằng, sau khi tính lại, $u[i]+v[j]\leq A[i][j]$ cho mọi $i,j$. Với tất cả các phần tử của $A$ có $i\in Z_1$ và $j\in Z_2$, tổng $u[i]+v[j]$ không đổi, nên bất đẳng thức vẫn đúng. Với tất cả các phần tử có $i\notin Z_1$ và $j\in Z_2$, tổng $u[i]+v[j]$ giảm đi $\Delta$, nên bất đẳng thức vẫn đúng. Với các phần tử còn lại có $i\in Z_1$ và $j\notin Z_2$, tổng tăng lên, nhưng bất đẳng thức vẫn được bảo toàn, vì giá trị $\Delta$ theo định nghĩa là mức tăng tối đa không làm thay đổi bất đẳng thức.

!!! info ""

    **Bổ đề.** Ghép cặp cũ $M$ của các cạnh cứng vẫn hợp lệ, tức là tất cả các cạnh của ghép cặp sẽ vẫn cứng.

??? info "Chứng minh"

    Để một cạnh cứng $(i,j)$ nào đó ngừng là cứng do thay đổi thế năng, cần đẳng thức $u[i] + v[j] = A[i][j]$ trở thành bất đẳng thức $u[i] + v[j] < A[i][j]$. Tuy nhiên, điều này chỉ có thể xảy ra khi $i \notin Z_1$ và $j \in Z_2$. Nhưng $i \notin Z_1$ hàm ý cạnh $(i,j)$ không thể là cạnh ghép cặp.

!!! info ""

    **Bổ đề.** Sau mỗi lần tính lại thế năng, số đỉnh có thể đến được bằng phép duyệt, tức là $|Z_1|+|Z_2|$, tăng nghiêm ngặt.

??? info "Chứng minh"

    Thứ nhất, lưu ý rằng bất kỳ đỉnh nào có thể đến được trước khi tính lại, vẫn có thể đến được. Thật vậy, nếu một đỉnh nào đó có thể đến được, thì tồn tại một đường đi nào đó từ các đỉnh có thể đến được đến nó, bắt đầu từ đỉnh chưa bão hòa của phần bên trái; vì với các cạnh dạng $(i,j),\ i\in Z_1,\ j\in Z_2$ tổng $u[i]+v[j]$ không đổi, toàn bộ đường đi này sẽ được bảo toàn sau khi thay đổi thế năng.
    Thứ hai, ta chứng minh rằng sau khi tính lại, ít nhất một đỉnh mới sẽ có thể đến được. Điều này suy ra từ định nghĩa của $\Delta$: cạnh $(i,j)$ mà $\Delta$ tham chiếu tới sẽ trở thành cứng, nên đỉnh $j$ sẽ có thể đến được từ đỉnh $i$.

Do bổ đề cuối cùng, **không quá $n$ lần tính lại thế năng có thể xảy ra** trước khi một đường đi tăng cường được tìm thấy và lực lượng ghép cặp của $M$ được tăng.
Như vậy, sớm hay muộn, một thế năng tương ứng với ghép cặp hoàn hảo $M^*$ sẽ được tìm thấy, và $M^*$ sẽ là đáp án của bài toán.
Nếu nói về độ phức tạp của thuật toán, thì nó là $\mathcal{O}(n^4)$: tổng cộng tối đa nên có $n$ lần tăng ghép cặp, trước mỗi lần có không quá $n$ lần tính lại thế năng, mỗi lần được thực hiện trong thời gian $\mathcal{O}(n^2)$.

Ta sẽ không đưa cài đặt cho thuật toán $\mathcal{O}(n^4)$ ở đây, vì nó sẽ không ngắn hơn cài đặt cho thuật toán $\mathcal{O}(n^3)$, được mô tả dưới đây.

### Thuật toán $\mathcal{O}(n^3)$ { #the-mathcalon3-algorithm }

Giờ ta học cách cài đặt cùng thuật toán đó trong $\mathcal{O}(n^3)$ (đối với bài toán chữ nhật $n \times m$, là $\mathcal{O}(n^2m)$).

Ý tưởng chính là **xét các hàng của ma trận từng hàng một**, chứ không phải tất cả cùng lúc. Như vậy, thuật toán đã mô tả ở trên sẽ có dạng sau:

1.  Xét hàng tiếp theo của ma trận $A$.

2.  Trong khi chưa có đường đi tăng cường bắt đầu từ hàng này, tính lại thế năng.

3.  Ngay khi tìm được đường đi tăng cường, truyền ghép cặp dọc theo nó (qua đó đưa cạnh cuối cùng vào ghép cặp), và khởi động lại từ bước 1 (để xét hàng tiếp theo).

Để đạt được độ phức tạp yêu cầu, cần cài đặt các bước 2-3, được thực hiện cho mỗi hàng của ma trận, trong thời gian $\mathcal{O}(n^2)$ (đối với bài toán chữ nhật là $\mathcal{O}(nm)$).

Để làm điều này, nhắc lại hai sự thật đã chứng minh ở trên:

- Khi thế năng thay đổi, các đỉnh có thể đến được bằng phép duyệt của Kuhn sẽ vẫn có thể đến được.

- Tổng cộng, chỉ $\mathcal{O}(n)$ lần tính lại thế năng có thể xảy ra trước khi một đường đi tăng cường được tìm thấy.

Từ đó suy ra các **ý tưởng chính** cho phép ta đạt độ phức tạp yêu cầu:

- Để kiểm tra sự tồn tại của đường đi tăng cường, không cần khởi động lại phép duyệt của Kuhn sau mỗi lần tính lại thế năng. Thay vào đó, ta có thể thực hiện phép duyệt của Kuhn ở **dạng lặp**: sau mỗi lần tính lại thế năng, xem xét các cạnh cứng mới được thêm và, nếu đầu bên trái của chúng có thể đến được, đánh dấu đầu bên phải của chúng cũng có thể đến được và tiếp tục phép duyệt từ chúng.

- Phát triển ý tưởng này xa hơn, ta có thể trình bày thuật toán như sau: ở mỗi bước của vòng lặp, thế năng được tính lại. Sau đó, một cột đã trở nên có thể đến được được xác định (luôn tồn tại khi các đỉnh mới có thể đến được xuất hiện sau mỗi lần tính lại thế năng). Nếu cột chưa bão hòa, một chuỗi tăng cường được phát hiện. Ngược lại, nếu cột đã bão hòa, hàng ghép cặp tương ứng cũng trở nên có thể đến được.

- Để tính lại thế năng nhanh (nhanh hơn phiên bản ngây thơ $\mathcal{O}(n^2)$), cần duy trì các cực tiểu phụ cho mỗi cột:

    <br><div style="text-align:center">$minv[j]=\min_{i\in Z_1} A[i][j]-u[i]-v[j].$</div><br>

    Dễ thấy rằng giá trị $\Delta$ mong muốn được biểu diễn theo chúng như sau:

    <br><div style="text-align:center">$\Delta=\min_{j\notin Z_2} minv[j].$</div><br>

    Như vậy, việc tìm $\Delta$ bây giờ có thể thực hiện trong $\mathcal{O}(n)$.

    Cần cập nhật mảng $minv$ khi các hàng đã duyệt mới xuất hiện. Điều này có thể thực hiện trong $\mathcal{O}(n)$ cho hàng được thêm (cộng lại trên tất cả các hàng thành $\mathcal{O}(n^2)$). Cũng cần cập nhật mảng $minv$ khi tính lại thế năng, việc này cũng được thực hiện trong thời gian $\mathcal{O}(n)$ ($minv$ chỉ thay đổi đối với các cột chưa được đến: cụ thể, nó giảm đi $\Delta$).

Như vậy, thuật toán có dạng sau: trong vòng lặp ngoài, ta xét các hàng của ma trận từng hàng một. Mỗi hàng được xử lý trong thời gian $\mathcal{O}(n^2)$, vì chỉ $\mathcal{O}(n)$ lần tính lại thế năng có thể xảy ra (mỗi lần trong thời gian $\mathcal{O}(n)$), và mảng $minv$ được duy trì trong thời gian $\mathcal{O}(n^2)$; thuật toán của Kuhn sẽ chạy trong thời gian $\mathcal{O}(n^2)$ (vì nó được trình bày dưới dạng $\mathcal{O}(n)$ vòng lặp, mỗi vòng duyệt một cột mới).

Độ phức tạp thu được là $\mathcal{O}(n^3)$ hoặc, nếu bài toán là chữ nhật, $\mathcal{O}(n^2m)$.

## Cài đặt thuật toán Hungarian { #implementation-of-the-hungarian-algorithm }

Cài đặt dưới đây được phát triển bởi **Andrey Lopatin** cách đây vài năm. Nó nổi bật với sự ngắn gọn đáng kinh ngạc: toàn bộ thuật toán gồm **30 dòng mã**.

Cài đặt tìm nghiệm cho ma trận chữ nhật $A[1\dots n][1\dots m]$, trong đó $n\leq m$. Ma trận được đánh chỉ số từ 1 để tiện lợi và ngắn gọn mã: cài đặt này đưa vào một hàng không giả và một cột không giả, cho phép ta viết nhiều vòng lặp ở dạng tổng quát, không cần kiểm tra bổ sung.

Các mảng $u[0 \ldots n]$ và $v[0 \ldots m]$ lưu thế năng. Ban đầu, chúng được đặt bằng không, điều này phù hợp với ma trận các hàng không (Lưu ý rằng đối với cài đặt này, việc ma trận $A$ có chứa số âm hay không là không quan trọng).

Mảng $p[0 \ldots m]$ chứa một ghép cặp: với mỗi cột $j = 1 \ldots m$, nó lưu số $p[j]$ của hàng được chọn (hoặc $0$ nếu chưa có gì được chọn). Để tiện cho cài đặt, $p[0]$ được giả sử bằng số của hàng hiện tại.

Mảng $minv[1 \ldots m]$ chứa, cho mỗi cột $j$, các cực tiểu phụ cần thiết cho việc tính lại thế năng nhanh, như đã mô tả ở trên.

Mảng $way[1 \ldots m]$ chứa thông tin về nơi các cực tiểu này đạt được để sau đó ta có thể tái dựng đường đi tăng cường. Lưu ý rằng, để tái dựng đường đi, chỉ cần lưu các giá trị cột, vì số hàng có thể lấy từ ghép cặp (tức là từ mảng $p$). Như vậy, $way[j]$, với mỗi cột $j$, chứa số của cột trước đó trong đường đi (hoặc $0$ nếu không có).

Bản thân thuật toán là một **vòng lặp ngoài qua các hàng của ma trận**, bên trong đó hàng thứ $i$ của ma trận được xét. Vòng lặp _do-while_ đầu tiên chạy cho đến khi tìm được một cột tự do $j0$. Mỗi vòng lặp đánh dấu đã duyệt một cột mới với số $j0$ (được tính ở vòng lặp cuối; và ban đầu bằng không - tức là ta bắt đầu từ một cột giả), cũng như một hàng mới $i0$ - kề với nó trong ghép cặp (tức là $p[j0]$; và ban đầu khi $j0=0$ thì lấy hàng thứ $i$). Do sự xuất hiện của một hàng đã duyệt mới $i0$, cần tính lại mảng $minv$ và $\Delta$ tương ứng. Nếu $\Delta$ được cập nhật, thì cột $j1$ trở thành cột cực tiểu đã đạt được (lưu ý rằng với cài đặt như vậy $\Delta$ có thể bằng không, nghĩa là thế năng không thể thay đổi ở bước hiện tại: đã có một cột mới có thể đến được). Sau đó, thế năng và mảng $minv$ được tính lại. Ở cuối vòng lặp "do-while", ta tìm được một đường đi tăng cường kết thúc ở cột $j0$ có thể được "gỡ" bằng mảng tổ tiên $way$.

Hằng số <tt>INF</tt> là "vô cực", tức là một số nào đó, rõ ràng lớn hơn tất cả các số có thể có trong ma trận đầu vào $A$.

```{.cpp file=hungarian}
vector<int> u (n+1), v (m+1), p (m+1), way (m+1);
for (int i=1; i<=n; ++i) {
    p[0] = i;
    int j0 = 0;
    vector<int> minv (m+1, INF);
    vector<bool> used (m+1, false);
    do {
        used[j0] = true;
        int i0 = p[j0],  delta = INF,  j1;
        for (int j=1; j<=m; ++j)
            if (!used[j]) {
                int cur = A[i0][j]-u[i0]-v[j];
                if (cur < minv[j])
                    minv[j] = cur,  way[j] = j0;
                if (minv[j] < delta)
                    delta = minv[j],  j1 = j;
            }
        for (int j=0; j<=m; ++j)
            if (used[j])
                u[p[j]] += delta,  v[j] -= delta;
            else
                minv[j] -= delta;
        j0 = j1;
    } while (p[j0] != 0);
    do {
        int j1 = way[j0];
        p[j0] = p[j1];
        j0 = j1;
    } while (j0);
}
```

Để khôi phục đáp án ở dạng quen thuộc hơn, tức là tìm cho mỗi hàng $i = 1 \ldots n$ số $ans[i]$ của cột được chọn trong đó, có thể làm như sau:

```cpp
vector<int> ans (n+1);
for (int j=1; j<=m; ++j)
    ans[p[j]] = j;
```

Chi phí của ghép cặp có thể đơn giản lấy là thế năng của cột không (lấy với dấu ngược lại). Thật vậy, như bạn có thể thấy từ mã, $-v[0]$ chứa tổng tất cả các giá trị của $\Delta$​, tức là tổng thay đổi thế năng. Mặc dù một số giá trị $u[i]$ và $v[j]$ có thể thay đổi cùng lúc, tổng thay đổi thế năng đúng bằng $\Delta$, vì cho đến khi có đường đi tăng cường, số hàng có thể đến được đúng bằng số cột có thể đến được cộng thêm một (chỉ hàng hiện tại $i$ không có "cặp" dưới dạng cột đã duyệt):

```cpp
int cost = -v[0];
```

## Liên hệ với thuật toán Đường đi Ngắn nhất Kế tiếp { #connection-to-the-successive-shortest-path-algorithm }

Thuật toán Hungarian có thể được xem là [Thuật toán Đường đi Ngắn nhất Kế tiếp](min_cost_flow.md), được điều chỉnh cho bài toán gán. Không đi vào chi tiết, ta đưa ra trực giác về mối liên hệ giữa chúng.

Thuật toán Đường đi Ngắn nhất Kế tiếp dùng một phiên bản biến đổi của thuật toán Johnson làm kỹ thuật gán lại trọng số. Nó được chia thành bốn bước:

- Dùng thuật toán [Bellman-Ford](bellman_ford.md), bắt đầu từ đỉnh nguồn $s$ và, cho mỗi đỉnh, tìm trọng số nhỏ nhất $h(v)$ của đường đi từ $s$ đến $v$.

Với mỗi bước của thuật toán chính:

- Gán lại trọng số các cạnh của đồ thị ban đầu theo cách này: $w(u,v) \gets w(u,v)+h(u)-h(v)$.
- Dùng thuật toán [Dijkstra](dijkstra.md) để tìm đồ thị con đường đi ngắn nhất của mạng ban đầu.
- Cập nhật thế năng cho vòng lặp tiếp theo.

Với mô tả này, ta có thể nhận thấy rằng có một sự tương tự mạnh giữa $h(v)$ và các thế năng: có thể kiểm tra rằng chúng bằng nhau sai khác một hằng số cộng. Ngoài ra, có thể chứng minh rằng, sau khi gán lại trọng số, tập tất cả các cạnh có trọng số bằng không biểu diễn đồ thị con đường đi ngắn nhất nơi thuật toán chính cố tăng luồng. Điều này cũng xảy ra trong thuật toán Hungarian: ta tạo một đồ thị con gồm các cạnh cứng (những cạnh có đại lượng $A[i][j]-u[i]-v[j]$ bằng không), và ta cố tăng kích thước của ghép cặp.

Ở bước 4, tất cả các $h(v)$ được cập nhật: mỗi lần ta sửa mạng luồng, ta phải đảm bảo rằng các khoảng cách từ đỉnh nguồn là đúng (nếu không, ở vòng lặp tiếp theo, thuật toán Dijkstra có thể thất bại). Điều này nghe giống phép cập nhật thực hiện trên các thế năng, nhưng trong trường hợp này, chúng không được tăng đều như nhau.

Để hiểu sâu hơn về thế năng, tham khảo [bài viết này](https://codeforces.com/blog/entry/105658).

## Ví dụ bài toán { #task-examples }

Dưới đây là một vài ví dụ liên quan đến bài toán gán, từ rất đơn giản đến các bài ít hiển nhiên hơn:

- Cho một đồ thị hai phía, yêu cầu tìm trong đó **ghép cặp cực đại có trọng số nhỏ nhất** (tức là, trước hết, kích thước ghép cặp được tối đa hóa, và thứ hai, chi phí của nó được tối thiểu hóa).<br>
  Để giải, ta đơn giản xây dựng một bài toán gán, đặt số "vô cực" thay cho các cạnh thiếu. Sau đó, ta giải bài toán bằng thuật toán Hungarian, và loại các cạnh trọng số vô cực khỏi đáp án (chúng có thể đi vào đáp án nếu bài toán không có lời giải dưới dạng ghép cặp hoàn hảo).

- Cho một đồ thị hai phía, yêu cầu tìm trong đó **ghép cặp cực đại có trọng số lớn nhất**.<br>
  Lời giải lại hiển nhiên, tất cả các trọng số phải được nhân với trừ một.

- Bài toán **phát hiện vật thể chuyển động trong ảnh**: hai bức ảnh được chụp, kết quả là thu được hai tập tọa độ. Yêu cầu tương quan các vật thể trong ảnh thứ nhất và thứ hai, tức là xác định cho mỗi điểm của ảnh thứ hai, nó tương ứng với điểm nào của ảnh thứ nhất. Trong trường hợp này, yêu cầu tối thiểu hóa tổng khoảng cách giữa các điểm được so sánh (tức là, ta đang tìm nghiệm mà các vật thể đã đi quãng đường ngắn nhất tổng cộng).<br>
  Để giải, ta đơn giản xây dựng và giải một bài toán gán, trong đó trọng số của các cạnh là khoảng cách Euclid giữa các điểm.

- Bài toán **phát hiện vật thể chuyển động bằng bộ định vị**: có hai bộ định vị không thể xác định vị trí của vật thể trong không gian, mà chỉ xác định hướng của nó. Cả hai bộ định vị (nằm ở các điểm khác nhau) nhận được thông tin dưới dạng $n$ hướng như vậy. Yêu cầu xác định vị trí của các vật thể, tức là xác định các vị trí kỳ vọng của vật thể và các cặp hướng tương ứng của chúng sao cho tổng khoảng cách từ vật thể đến các tia hướng là nhỏ nhất.<br>
  Lời giải: lại, ta đơn giản xây dựng và giải bài toán gán, trong đó các đỉnh của phần bên trái là $n$ hướng từ bộ định vị thứ nhất, các đỉnh của phần bên phải là $n$ hướng từ bộ định vị thứ hai, và trọng số của các cạnh là khoảng cách giữa các tia tương ứng.

- Phủ một **đồ thị có hướng không chu trình bằng các đường đi**: cho một đồ thị có hướng không chu trình, yêu cầu tìm số đường đi nhỏ nhất (nếu bằng nhau, với tổng trọng số nhỏ nhất) sao cho mỗi đỉnh của đồ thị nằm trong đúng một đường đi.<br>
  Lời giải là xây dựng đồ thị hai phía tương ứng từ đồ thị đã cho và tìm ghép cặp cực đại có trọng số nhỏ nhất trong đó. Xem bài viết riêng để biết thêm chi tiết.

- **Sách tô màu cây**. Cho một cây trong đó mỗi đỉnh, trừ các lá, có đúng $k-1$ con. Yêu cầu chọn cho mỗi đỉnh một trong $k$ màu có sẵn sao cho không có hai đỉnh kề nhau có cùng màu. Ngoài ra, với mỗi đỉnh và mỗi màu, chi phí tô đỉnh đó bằng màu đó là đã biết, và yêu cầu tối thiểu hóa tổng chi phí.<br>
  Để giải bài toán này, ta dùng quy hoạch động. Cụ thể, hãy học cách tính giá trị $d[v][c]$, trong đó $v$ là số đỉnh, $c$ là số màu, và bản thân giá trị $d[v][c]$ là chi phí nhỏ nhất cần thiết để tô tất cả các đỉnh trong cây con có gốc tại $v$, và chính đỉnh $v$ bằng màu $c$. Để tính giá trị $d[v][c]$ như vậy, cần phân phối $k-1$ màu còn lại cho các con của đỉnh $v$, và để làm điều này, cần xây dựng và giải bài toán gán (trong đó các đỉnh của phần bên trái là các màu, các đỉnh của phần bên phải là các con, và trọng số của các cạnh là các giá trị $d$ tương ứng).<br>
  Như vậy, mỗi giá trị $d[v][c]$ được tính bằng lời giải của bài toán gán, cuối cùng cho độ phức tạp tiệm cận $\mathcal{O}(nk^4)$.

- Nếu, trong bài toán gán, các trọng số không nằm trên các cạnh, mà trên các đỉnh, và chỉ **trên các đỉnh của cùng một phần**, thì không cần dùng thuật toán Hungarian: chỉ cần sắp xếp các đỉnh theo trọng số và chạy [thuật toán Kuhn](kuhn_maximum_bipartite_matching.md) thông thường (để biết thêm chi tiết, xem [bài viết riêng](http://e-maxx.ru/algo/vertex_weighted_matching)).

- Xét **trường hợp đặc biệt** sau. Gán cho mỗi đỉnh của phần bên trái một số $\alpha[i]$ nào đó, và mỗi đỉnh của phần bên phải $\beta[j]$. Cho trọng số của bất kỳ cạnh $(i,j)$ nào bằng $\alpha[i]\cdot \beta[j]$ (các số $\alpha[i]$ và $\beta[j]$ là đã biết). Giải bài toán gán.<br>
  Để giải nó không cần thuật toán Hungarian, ta trước hết xét trường hợp khi cả hai phần có hai đỉnh. Trong trường hợp này, như bạn dễ dàng thấy, tốt hơn là nối các đỉnh theo thứ tự ngược: nối đỉnh có $\alpha[i]$ nhỏ hơn với đỉnh có $\beta[j]$ lớn hơn. Quy tắc này có thể dễ dàng tổng quát hóa cho số đỉnh tùy ý: bạn cần sắp xếp các đỉnh của phần thứ nhất theo thứ tự tăng dần của giá trị $\alpha[i]$, phần thứ hai theo thứ tự giảm dần của giá trị $\beta[j]$, và nối các đỉnh thành từng cặp theo thứ tự đó. Như vậy, ta thu được một lời giải với độ phức tạp $\mathcal{O}(n\log n)$.

- **Bài toán Thế năng**. Cho một ma trận $A[1 \ldots n][1 \ldots m]$, yêu cầu tìm hai mảng $u[1 \ldots n]$ và $v[1 \ldots m]$ sao cho, với bất kỳ $i$ và $j$, $u[i] + v[j] \leq a[i][j]$ và tổng các phần tử của các mảng $u$ và $v$ là lớn nhất.<br>
  Biết thuật toán Hungarian, lời giải cho bài toán này sẽ không khó: thuật toán Hungarian chỉ đơn giản tìm một thế năng $u, v$ thỏa mãn điều kiện của bài toán. Mặt khác, không biết thuật toán Hungarian, dường như gần như không thể giải bài toán như vậy.

    !!! info "Nhận xét"

        Bài toán này còn được gọi là **bài toán đối ngẫu** của bài toán gán: việc tối thiểu hóa tổng chi phí của phép gán tương đương với việc tối đa hóa tổng các thế năng.

## Tài liệu tham khảo { #literature }

- [Ravindra Ahuja, Thomas Magnanti, James Orlin. Network Flows [1993]](https://books.google.it/books/about/Network_Flows.html?id=rFuLngEACAAJ&redir_esc=y)

- [Harold Kuhn. The Hungarian Method for the Assignment Problem [1955]](https://link.springer.com/chapter/10.1007/978-3-540-68279-0_2)

- [James Munkres. Algorithms for Assignment and Transportation Problems [1957]](https://www.jstor.org/stable/2098689)

## Bài tập luyện tập { #practice-problems }

- [UVA - Crime Wave - The Sequel](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1687)

- [UVA - Warehouse](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1829)

- [SGU - Beloved Sons](http://acm.sgu.ru/problem.php?contest=0&problem=210)

- [UVA - The Great Wall Game](http://livearchive.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1277)

- [UVA - Jogging Trails](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1237)
