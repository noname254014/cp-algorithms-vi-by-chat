---
tags:
  - Translated
e_maxx_link: treap
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/treap.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Treap (cây Cartesian)

Treap là cấu trúc dữ liệu kết hợp cây nhị phân và đống nhị phân (tên gọi ghép từ *tree* + *heap* $\Rightarrow$ Treap).

Cụ thể, treap lưu các cặp $(X,Y)$ trong một cây nhị phân sao cho cây có tính chất cây tìm kiếm nhị phân theo $X$ và tính chất đống nhị phân theo $Y$. Nếu một nút chứa giá trị $(X_0,Y_0)$ thì mọi nút trong cây con trái có $X \leq X_0$, mọi nút trong cây con phải có $X_0 \leq X$, còn mọi nút trong cả hai cây con đều có $Y \leq Y_0$.

Treap cũng thường được gọi là **cây Cartesian**, vì có thể biểu diễn nó trên mặt phẳng Cartesian một cách tự nhiên:

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/e/e4/Treap.svg" width="350px"/>
</center>

Treap được Raimund Siedel và Cecilia Aragon đề xuất vào năm 1989.

## Ưu điểm của cách tổ chức dữ liệu này

Trong cách cài đặt này, các giá trị $X$ là khóa (đồng thời là giá trị được lưu trong treap), còn các giá trị $Y$ được gọi là **độ ưu tiên**. Nếu không có độ ưu tiên, treap chỉ là cây tìm kiếm nhị phân theo $X$; một tập giá trị $X$ có thể tương ứng với nhiều cây khác nhau, trong đó có những cây suy biến (chẳng hạn thành danh sách liên kết), khiến hiệu năng rất kém: các thao tác chính có thể tốn $O(N)$.

Ngược lại, khi các **độ ưu tiên** là duy nhất, chúng **xác định duy nhất** cây sẽ được tạo (và cây đó không phụ thuộc vào thứ tự thêm các giá trị); điều này có thể chứng minh bằng định lý tương ứng. Nếu **chọn độ ưu tiên ngẫu nhiên**, cây trung bình sẽ không suy biến, nhờ đó các thao tác chính có độ phức tạp $O(\log N)$. Vì vậy, cấu trúc này còn được gọi là **cây tìm kiếm nhị phân ngẫu nhiên**.

## Các thao tác

Treap hỗ trợ các thao tác sau:

- **Insert (X,Y)** trong $O(\log N)$.  
  Thêm một nút mới vào cây. Một biến thể là chỉ truyền $X$ và sinh ngẫu nhiên $Y$ ngay trong thao tác.
- **Search (X)** trong $O(\log N)$.  
  Tìm nút có khóa $X$ cho trước. Cách cài đặt giống cây tìm kiếm nhị phân thông thường.
- **Erase (X)** trong $O(\log N)$.  
  Tìm nút có khóa $X$ cho trước rồi xóa nó khỏi cây.
- **Build ($X_1$, ..., $X_N$)** trong $O(N)$.  
  Xây dựng cây từ một danh sách giá trị. Có thể làm trong thời gian tuyến tính nếu $X_1, ..., X_N$ đã được sắp xếp.
- **Union ($T_1$, $T_2$)** trong $O(M \log (N/M))$.  
  Gộp hai cây, giả sử mọi phần tử đều khác nhau. Có thể đạt cùng độ phức tạp nếu loại bỏ các phần tử trùng trong khi gộp.
- **Intersect ($T_1$, $T_2$)** trong $O(M \log (N/M))$.  
  Tìm giao của hai cây, tức các phần tử chung. Bài viết không trình bày cách cài đặt thao tác này.

Vì treap cũng là cây tìm kiếm nhị phân, nó có thể hỗ trợ thêm các thao tác như tìm phần tử lớn thứ $K$ hoặc tìm chỉ số của một phần tử.

## Mô tả cách cài đặt

Mỗi nút chứa $X$, $Y$ và các con trỏ đến cây con trái ($L$) và phải ($R$).

Ta sẽ cài đặt các thao tác cần thiết chỉ bằng hai thao tác phụ: **Split** và **Merge**.

### Split

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/6/69/Treap_split.svg" width="450px"/>
</center>

**Split ($T$, $X$)** tách cây $T$ thành hai cây con $L$ và $R$ (là hai giá trị trả về của thao tác split) sao cho $L$ chứa mọi phần tử có khóa $X_L \le X$, còn $R$ chứa mọi phần tử có khóa $X_R > X$. Thao tác này có độ phức tạp $O(\log N)$ và được cài đặt bằng đệ quy:

1. Nếu giá trị ở nút gốc ($R$) là $\le X$, thì `L` ít nhất gồm `R->L` và `R`. Ta gọi split đệ quy trên `R->R`, nhận hai cây kết quả là `L'` và `R'`. Cuối cùng, `L` cũng chứa `L'`, còn `R = R'`.
2. Nếu giá trị ở nút gốc ($R$) là $> X$, thì `R` ít nhất gồm `R` và `R->R`. Ta gọi split đệ quy trên `R->L`, nhận hai cây kết quả là `L'` và `R'`. Cuối cùng, `L=L'`, còn `R` cũng chứa `R'`.

Vì vậy, thuật toán split thực hiện các bước:

1. xác định nút gốc thuộc cây kết quả nào (trái hay phải);
2. gọi đệ quy trên một trong các cây con của nút gốc;
3. dùng lại kết quả của lời gọi đệ quy để tạo cây kết quả cuối cùng.

### Merge

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/a/a8/Treap_merge.svg" width="500px"/>
</center>

**Merge ($T_1$, $T_2$)** gộp hai cây con $T_1$ và $T_2$ thành cây mới. Thao tác này cũng có độ phức tạp $O(\log N)$. Điều kiện là $T_1$ và $T_2$ đã có thứ tự: mọi khóa $X$ trong $T_1$ nhỏ hơn mọi khóa trong $T_2$. Ta cần gộp hai cây mà không vi phạm thứ tự độ ưu tiên $Y$. Để làm vậy, chọn cây có độ ưu tiên $Y$ lớn hơn tại nút gốc làm gốc mới, rồi gọi Merge đệ quy giữa cây còn lại và cây con tương ứng của gốc đã chọn.

### Insert

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/3/35/Treap_insert.svg" width="500px"/>
</center>

Cách cài đặt **Insert ($X$, $Y$)** lúc này khá rõ. Trước tiên, ta đi xuống cây như khi tìm kiếm nhị phân theo $X$ và dừng ở nút đầu tiên có độ ưu tiên nhỏ hơn $Y$. Đây là vị trí cần chèn phần tử mới. Tiếp theo, gọi **Split (T, X)** trên cây con bắt đầu tại nút vừa tìm được, rồi dùng hai cây con $L$ và $R$ nhận được làm con trái và con phải của nút mới.

Một cách khác là tách treap ban đầu theo $X$, rồi thực hiện hai lần gộp với nút mới (xem hình).

### Erase

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/6/62/Treap_erase.svg" width="500px"/>
</center>

Cách cài đặt **Erase ($X$)** cũng tương tự. Trước tiên, ta đi xuống cây như khi tìm kiếm nhị phân theo $X$ để tìm phần tử cần xóa. Khi tìm được nút đó, gọi **Merge** trên hai cây con của nó rồi đặt cây kết quả vào vị trí của nút bị xóa.

Một cách khác là dùng hai thao tác split để tách cây con chứa $X$, sau đó gộp các treap còn lại (xem hình).

### Build

Ta cài đặt thao tác **Build** với độ phức tạp $O(N \log N)$ bằng cách gọi **Insert** $N$ lần.

### Union

**Union ($T_1$, $T_2$)** có độ phức tạp lý thuyết $O(M \log (N/M))$, nhưng trong thực tế hoạt động rất tốt, có lẽ do hằng số ẩn rất nhỏ. Không mất tính tổng quát, giả sử $T_1 \rightarrow Y > T_2 \rightarrow Y$, tức nút gốc của $T_1$ sẽ là gốc của kết quả. Để tạo kết quả, ta cần gộp các cây $T_1 \rightarrow L$, $T_1 \rightarrow R$ và $T_2$ thành hai cây có thể làm con của gốc $T_1$. Ta gọi Split ($T_2$, $T_1\rightarrow X$), tách $T_2$ thành hai phần $L$ và $R$, rồi gộp đệ quy chúng với các cây con của $T_1$: Union ($T_1 \rightarrow L$, $L$) và Union ($T_1 \rightarrow R$, $R$). Kết quả thu được là cây con trái và phải của cây mới.

## Cài đặt

```cpp
struct item {
	int key, prior;
	item *l, *r;
	item () { }
	item (int key) : key(key), prior(rand()), l(NULL), r(NULL) { }
	item (int key, int prior) : key(key), prior(prior), l(NULL), r(NULL) { }
};
typedef item* pitem;
```

Đây là định nghĩa của `item`. Lưu ý rằng mỗi nút có hai con trỏ con, một khóa nguyên (dùng cho BST) và một độ ưu tiên nguyên (dùng cho heap). Độ ưu tiên được sinh bằng bộ sinh số ngẫu nhiên.

```cpp
void split (pitem t, int key, pitem & l, pitem & r) {
	if (!t)
		l = r = NULL;
	else if (t->key <= key)
        split (t->r, key, t->r, r),  l = t;
	else
        split (t->l, key, l, t->l),  r = t;
}
```

`t` là treap cần tách, còn `key` là giá trị BST dùng làm mốc tách. Lưu ý rằng hàm không `return` các cây kết quả; thay vào đó, hai treap kết quả được ghi qua `l` và `r`. Ví dụ:

```cpp
pitem l = nullptr, r = nullptr;
split(t, 5, l, r);
```

Hàm `split` này có thể khó hiểu vì nó vừa dùng con trỏ (`pitem`), vừa dùng tham chiếu đến con trỏ đó (`pitem &l`). Hãy diễn giải lời gọi `split(t, k, l, r)` như sau: “tách treap `t` theo giá trị `k` thành hai treap, lưu cây trái vào `l` và cây phải vào `r`”. Bây giờ, áp dụng cách hiểu này cho hai lời gọi đệ quy theo từng trường hợp đã phân tích ở phần trước (điều kiện `if` đầu tiên là trường hợp cơ sở hiển nhiên khi treap rỗng):

1. Khi giá trị ở nút gốc không lớn hơn `key`, ta gọi `split (t->r, key, t->r, r)`, nghĩa là: “tách treap `t->r` (cây con phải của `t`) theo giá trị `key`, lưu cây con trái vào `t->r` và cây con phải vào `r`”. Sau đó đặt `l = t`. Khi ấy, kết quả `l` chứa `t->l`, `t` và cả `t->r` (là kết quả của lời gọi đệ quy), tất cả đã được ghép theo đúng thứ tự. Hãy dừng lại để kiểm tra rằng hai cây `l` và `r` đúng như mô tả ở phần cài đặt.
2. Khi giá trị ở nút gốc lớn hơn `key`, ta gọi `split (t->l, key, l, t->l)`, nghĩa là: “tách treap `t->l` (cây con trái của `t`) theo giá trị `key`, lưu cây con trái vào `l` và cây con phải vào `t->l`”. Sau đó đặt `r = t`. Khi ấy, kết quả `r` chứa `t->l` (là kết quả của lời gọi đệ quy), `t` và `t->r`, tất cả đã được ghép theo đúng thứ tự. Hãy kiểm tra rằng hai cây `l` và `r` đúng như mô tả ở phần cài đặt.

Nếu vẫn khó hiểu cách cài đặt, hãy xem xét theo quy nạp: đừng cố phân tích liên tiếp các lời gọi đệ quy. Giả sử cách cài đặt split đúng với treap rỗng, rồi xét treap một nút, hai nút, v.v.; ở mỗi bước, dùng lại hiểu biết rằng split trên các treap nhỏ hơn đã hoạt động đúng.

```cpp
void insert (pitem & t, pitem it) {
	if (!t)
		t = it;
	else if (it->prior > t->prior)
		split (t, it->key, it->l, it->r),  t = it;
	else
		insert (t->key <= it->key ? t->r : t->l, it);
}

void merge (pitem & t, pitem l, pitem r) {
	if (!l || !r)
		t = l ? l : r;
	else if (l->prior > r->prior)
		merge (l->r, l->r, r),  t = l;
	else
		merge (r->l, l, r->l),  t = r;
}

void erase (pitem & t, int key) {
	if (t->key == key) {
		pitem th = t;
		merge (t, t->l, t->r);
		delete th;
	}
	else
		erase (key < t->key ? t->l : t->r, key);
}

pitem unite (pitem l, pitem r) {
	if (!l || !r)  return l ? l : r;
	if (l->prior < r->prior)  swap (l, r);
	pitem lt, rt;
	split (r, l->key, lt, rt);
	l->l = unite (l->l, lt);
	l->r = unite (l->r, rt);
	return l;
}
```

## Duy trì kích thước các cây con

Để mở rộng chức năng của treap, ta thường cần lưu số nút trong cây con của mỗi nút — trường `int cnt` trong cấu trúc `item`. Chẳng hạn, trường này có thể dùng để tìm phần tử lớn thứ $K$ của cây trong $O(\log N)$, hoặc tìm chỉ số của phần tử trong danh sách đã sắp xếp với cùng độ phức tạp. Cách cài đặt các thao tác này giống với cây tìm kiếm nhị phân thông thường.

Khi cây thay đổi (thêm hoặc xóa nút, v.v.), cần cập nhật `cnt` của một số nút. Ta tạo hai hàm: `cnt()` trả về giá trị hiện tại của `cnt`, hoặc $0$ nếu nút không tồn tại; `upd_cnt()` cập nhật giá trị của nút, với giả định `cnt` của hai cây con $L$ và $R$ đã được cập nhật. Chỉ cần gọi `upd_cnt()` ở cuối các hàm `insert`, `erase`, `split` và `merge` để duy trì các giá trị `cnt`.

```cpp
int cnt (pitem t) {
	return t ? t->cnt : 0;
}

void upd_cnt (pitem t) {
	if (t)
		t->cnt = 1 + cnt(t->l) + cnt (t->r);
}
```

## Xây dựng Treap trong $O(N)$ ở chế độ ngoại tuyến {data-toc-label="Building a Treap in O(N) in offline mode"}

Với một danh sách khóa đã sắp xếp, có thể xây dựng treap nhanh hơn cách lần lượt chèn từng khóa, vốn tốn $O(N \log N)$. Vì các khóa đã được sắp xếp, ta có thể dễ dàng dựng cây tìm kiếm nhị phân cân bằng trong thời gian tuyến tính. Các giá trị heap $Y$ được khởi tạo ngẫu nhiên, sau đó có thể vun đống độc lập với các khóa $X$ để [xây dựng heap](https://en.wikipedia.org/wiki/Binary_heap#Building_a_heap) trong $O(N)$.

```cpp
void heapify (pitem t) {
	if (!t) return;
	pitem max = t;
	if (t->l != NULL && t->l->prior > max->prior)
		max = t->l;
	if (t->r != NULL && t->r->prior > max->prior)
		max = t->r;
	if (max != t) {
		swap (t->prior, max->prior);
		heapify (max);
	}
}

pitem build (int * a, int n) {
	// Construct a treap on values {a[0], a[1], ..., a[n - 1]}
	if (n == 0) return NULL;
	int mid = n / 2;
	pitem t = new item (a[mid], rand ());
	t->l = build (a, mid);
	t->r = build (a + mid + 1, n - mid - 1);
	heapify (t);
	upd_cnt(t);
	return t;
}
```

Lưu ý: chỉ cần gọi `upd_cnt(t)` nếu cần kích thước cây con.

Cách tiếp cận trên luôn tạo ra cây cân bằng hoàn hảo, thường có lợi trong thực tế, nhưng phải đánh đổi bằng việc không giữ nguyên độ ưu tiên đã gán ban đầu cho từng nút. Vì vậy, cách này không phù hợp để giải bài toán sau:

!!! example "[acmsguru - Cây Cartesian](https://codeforces.com/problemsets/acmsguru/problem/99999/155)"
    Cho một dãy cặp $(x_i, y_i)$, hãy dựng cây Cartesian trên các cặp đó. Mọi $x_i$ và mọi $y_i$ đều đôi một khác nhau.

Trong bài toán này, độ ưu tiên không được chọn ngẫu nhiên; do đó, chỉ chèn lần lượt các đỉnh có thể dẫn đến thuật toán bậc hai.

Một cách giải là tìm, với mỗi phần tử, phần tử gần nhất ở bên trái và bên phải có độ ưu tiên nhỏ hơn nó. Trong hai phần tử đó, phần tử có độ ưu tiên lớn hơn phải là cha của phần tử hiện tại.

Bài toán này có thể giải trong thời gian tuyến tính bằng một biến thể của [ngăn xếp cực tiểu](stack_queue_modification.md). Cách dựng dưới đây dùng quy ước min-heap cho độ ưu tiên, khác với quy ước max-heap trong cài đặt treap thông thường ở trên; giả sử cấu trúc `item` được bổ sung con trỏ cha `p`, khởi tạo bằng `nullptr`:

```cpp
void connect(auto from, auto to) {
    vector<pitem> st;
    for(auto it: ranges::subrange(from, to)) {
        while(!st.empty() && st.back()->prior > it->prior) {
            st.pop_back();
        }
        if(!st.empty()) {
            if(!it->p || it->p->prior < st.back()->prior) {
                it->p = st.back();
            }
        }
        st.push_back(it);
    }
}

pitem build(int *x, int *y, int n) {
    vector<pitem> nodes(n);
    for(int i = 0; i < n; i++) {
        nodes[i] = new item(x[i], y[i]);
    }
    connect(nodes.begin(), nodes.end());
    connect(nodes.rbegin(), nodes.rend());
    for(int i = 0; i < n; i++) {
        if(nodes[i]->p) {
            if(nodes[i]->p->key < nodes[i]->key) {
                nodes[i]->p->r = nodes[i];
            } else {
                nodes[i]->p->l = nodes[i];
            }
        }
    }
    return nodes[min_element(y, y + n) - y];
}
```

## Implicit Treap

Implicit treap là một biến thể đơn giản nhưng rất mạnh của treap thông thường. Có thể xem implicit treap như một mảng hỗ trợ các thao tác sau (đều có độ phức tạp $O(\log N)$ trong chế độ trực tuyến):

- Chèn phần tử vào bất kỳ vị trí nào trong mảng.
- Xóa một phần tử bất kỳ.
- Tìm tổng, phần tử nhỏ nhất/lớn nhất, v.v. trên một đoạn bất kỳ.
- Cộng giá trị hoặc gán giá trị trên một đoạn bất kỳ.
- Đảo thứ tự các phần tử trên một đoạn bất kỳ.

Ý tưởng là khóa của các nút tương ứng với **chỉ số bắt đầu từ 0** của các phần tử trong mảng. Tuy nhiên, ta không lưu tường minh các chỉ số này (nếu làm vậy, chẳng hạn khi chèn một phần tử, ta sẽ phải cập nhật khóa của $O(N)$ nút).

Khóa của một nút là số nút nhỏ hơn nó; các nút đó không chỉ có thể nằm trong cây con trái mà còn ở các cây con trái của tổ tiên. Cụ thể hơn, **khóa ẩn** của một nút $T$ bằng số đỉnh $cnt (T \rightarrow L)$ trong cây con trái của nút này, cộng với các giá trị tương tự $cnt (P \rightarrow L) + 1$ cho mỗi tổ tiên $P$ của $T$ mà $T$ nằm trong cây con phải của $P$.

Từ đó, có thể nhanh chóng tính khóa ẩn của nút hiện tại. Vì trong mọi thao tác, ta đến một nút bằng cách đi xuống cây, chỉ cần tích lũy tổng này và truyền nó vào hàm. Nếu đi xuống cây con trái, tổng tích lũy không đổi; nếu đi xuống cây con phải, cộng thêm $cnt (T \rightarrow L) + 1$.

Dưới đây là các cài đặt mới của **Split** và **Merge**:

```cpp
void merge (pitem & t, pitem l, pitem r) {
	if (!l || !r)
		t = l ? l : r;
	else if (l->prior > r->prior)
		merge (l->r, l->r, r),  t = l;
	else
		merge (r->l, l, r->l),  t = r;
	upd_cnt (t);
}

void split (pitem t, pitem & l, pitem & r, int key, int add = 0) {
	if (!t)
		return void( l = r = 0 );
	int cur_key = add + cnt(t->l); //implicit key
	if (key <= cur_key)
		split (t->l, l, t->l, key, add),  r = t;
	else
		split (t->r, t->r, r, key, add + 1 + cnt(t->l)),  l = t;
	upd_cnt (t);
}
```

Sau lời gọi $split(T, T_1, T_2, k)$, cây $T_1$ chứa $k$ phần tử đầu tiên của $T$ (tức các phần tử có khóa ẩn nhỏ hơn $k$), còn $T_2$ chứa tất cả phần tử còn lại.

Tiếp theo, xét cách cài đặt các thao tác khác nhau trên implicit treap:

- **Chèn phần tử.** Giả sử cần chèn một phần tử tại vị trí `pos`. Ta chia treap thành hai phần, tương ứng với các mảng $[0..pos-1]$ và $[pos..sz]$, bằng lời gọi $split(T, T_1, T_2, pos)$. Sau đó, gộp cây $T_1$ với nút mới bằng $merge(T_1, T_1, \text{new item})$ (có thể thấy các điều kiện tiên quyết đều thỏa mãn). Cuối cùng, gộp lại $T_1$ và $T_2$ vào $T$ bằng $merge(T, T_1, T_2)$.
- **Xóa phần tử.** Thao tác này còn đơn giản hơn: tìm phần tử $T$ cần xóa, gộp hai cây con $L$ và $R$ của nó, rồi thay $T$ bằng kết quả. Thực chất, xóa phần tử trong implicit treap giống hệt trong treap thông thường.
- **Tính tổng, tìm giá trị nhỏ nhất, v.v. trên đoạn.** Trước tiên, thêm trường $F$ vào cấu trúc `item` để lưu giá trị của hàm cần tính trên cây con của nút đó. Có thể duy trì trường này tương tự như kích thước cây con: viết hàm tính giá trị tại một nút dựa trên giá trị của các nút con, rồi gọi hàm này ở cuối mọi thao tác làm thay đổi cây. Tiếp theo, cần xử lý truy vấn trên đoạn bất kỳ $[A; B]$. Để lấy phần cây tương ứng với đoạn này, gọi $split(T, T_2, T_3, B+1)$, rồi gọi $split(T_2, T_1, T_2, A)$. Khi đó, $T_2$ chỉ chứa các phần tử trong đoạn $[A; B]$. Vì vậy, câu trả lời nằm trong trường $F$ của gốc $T_2$. Sau khi trả lời truy vấn, khôi phục cây bằng cách gọi $merge(T, T_1, T_2)$ và $merge(T, T, T_3)$.
- **Cộng hoặc gán giá trị trên đoạn.** Làm tương tự đoạn trên, nhưng thay vì trường $F$, ta lưu trường `add` chứa giá trị cần cộng cho cây con (hoặc giá trị cần gán cho cây con). Trước khi thực hiện thao tác, phải “đẩy” giá trị này đúng cách: cập nhật $T \rightarrow L \rightarrow add$ và $T \rightarrow R \rightarrow add$, rồi xóa giá trị `add` ở nút cha. Nhờ vậy, thông tin không bị mất sau các thay đổi trên cây.
- **Đảo thứ tự trên đoạn.** Tương tự thao tác trước, ta thêm cờ Boolean `rev` và bật/tắt cờ này khi cần đảo cây con của nút hiện tại. Việc “đẩy” cờ phức tạp hơn một chút: hoán đổi hai cây con của nút này rồi bật/tắt cờ tương ứng ở chúng.

Dưới đây là ví dụ cài đặt implicit treap hỗ trợ đảo thứ tự trên đoạn. Mỗi nút lưu trường `value`, là giá trị thực của phần tử mảng tại vị trí hiện tại. Ta cũng cài đặt hàm `output()` để xuất mảng tương ứng với trạng thái hiện tại của implicit treap.

```cpp
typedef struct item * pitem;
struct item {
	int prior, value, cnt;
	bool rev;
	pitem l, r;
};

int cnt (pitem it) {
	return it ? it->cnt : 0;
}

void upd_cnt (pitem it) {
	if (it)
		it->cnt = cnt(it->l) + cnt(it->r) + 1;
}

void push (pitem it) {
	if (it && it->rev) {
		it->rev = false;
		swap (it->l, it->r);
		if (it->l)  it->l->rev ^= true;
		if (it->r)  it->r->rev ^= true;
	}
}

void merge (pitem & t, pitem l, pitem r) {
	push (l);
	push (r);
	if (!l || !r)
		t = l ? l : r;
	else if (l->prior > r->prior)
		merge (l->r, l->r, r),  t = l;
	else
		merge (r->l, l, r->l),  t = r;
	upd_cnt (t);
}

void split (pitem t, pitem & l, pitem & r, int key, int add = 0) {
	if (!t)
		return void( l = r = 0 );
	push (t);
	int cur_key = add + cnt(t->l);
	if (key <= cur_key)
		split (t->l, l, t->l, key, add),  r = t;
	else
		split (t->r, t->r, r, key, add + 1 + cnt(t->l)),  l = t;
	upd_cnt (t);
}

void reverse (pitem t, int l, int r) {
	pitem t1, t2, t3;
	split (t, t1, t2, l);
	split (t2, t2, t3, r-l+1);
	t2->rev ^= true;
	merge (t, t1, t2);
	merge (t, t, t3);
}

void output (pitem t) {
	if (!t)  return;
	push (t);
	output (t->l);
	printf ("%d ", t->value);
	output (t->r);
}
```

## Tài liệu tham khảo

* [Blelloch, Reid-Miller “Fast Set Operations Using Treaps”](https://www.cs.cmu.edu/~scandal/papers/treaps-spaa98.pdf)

## Bài tập

* [SPOJ - Ada and Aphids](http://www.spoj.com/problems/ADAAPHID/)
* [SPOJ - Ada and Harvest](http://www.spoj.com/problems/ADACROP/)
* [Codeforces - Radio Stations](http://codeforces.com/contest/762/problem/E)
* [SPOJ - Ghost Town](http://www.spoj.com/problems/COUNT1IT/)
* [SPOJ - Arrangement Validity](http://www.spoj.com/problems/IITWPC4D/)
* [SPOJ - All in One](http://www.spoj.com/problems/ALLIN1/)
* [Codeforces - Dog Show](http://codeforces.com/contest/847/problem/D)
* [Codeforces - Yet Another Array Queries Problem](http://codeforces.com/contest/863/problem/D)
* [SPOJ - Mean of Array](http://www.spoj.com/problems/MEANARR/)
* [SPOJ - TWIST](http://www.spoj.com/problems/TWIST/)
* [SPOJ - KOILINE](http://www.spoj.com/problems/KOILINE/)
* [CodeChef - The Prestige](https://www.codechef.com/problems/PRESTIGE)
* [Codeforces - T-Shirts](https://codeforces.com/contest/702/problem/F)
* [Codeforces - Wizards and Roads](https://codeforces.com/problemset/problem/167/D)
* [Codeforces - Yaroslav and Points](https://codeforces.com/contest/295/problem/E)
* [Codeforces - KiaKio and Energy Intervals](https://codeforces.com/contest/2268/problem/C)
