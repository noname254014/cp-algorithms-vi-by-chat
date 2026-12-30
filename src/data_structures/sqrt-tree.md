---
tags:
  - Original
---

# Cây Sqrt { #sqrt-tree }

Cho một mảng $a$ chứa $n$ phần tử và phép toán $\circ$ thỏa mãn tính chất kết hợp: $(x \circ y) \circ z = x \circ (y \circ z)$ đúng với mọi $x$, $y$, $z$.

Vì vậy, các phép toán như $\gcd$, $\min$, $\max$, $+$, $\text{and}$, $\text{or}$, $\text{xor}$, v.v. thỏa mãn các điều kiện này.

Chúng ta cũng có một số truy vấn $q(l, r)$. Với mỗi truy vấn, chúng ta cần tính $a_l \circ a_{l+1} \circ \dots \circ a_r$.

Cây Sqrt có thể xử lý các truy vấn như vậy trong thời gian $O(1)$ với thời gian tiền xử lý $O(n \cdot \log \log n)$ và bộ nhớ $O(n \cdot \log \log n)$.

## Mô tả { #description }

### Xây dựng phân rã căn bậc hai { #building-sqrt-decomposition }

Hãy tạo một [phân rã căn bậc hai](sqrt_decomposition.md). Chúng ta chia mảng của mình thành $\sqrt{n}$ khối, mỗi khối có kích thước $\sqrt{n}$. Với mỗi khối, chúng ta tính:

1. Các câu trả lời cho các truy vấn nằm trong khối và bắt đầu từ đầu khối ($\text{prefixOp}$)
2. Các câu trả lời cho các truy vấn nằm trong khối và kết thúc ở cuối khối ($\text{suffixOp}$)

Và chúng ta sẽ tính một mảng bổ sung:

3. $\text{between}_{i, j}$ (với $i \le j$) - câu trả lời cho truy vấn bắt đầu từ đầu khối $i$ và kết thúc ở cuối khối $j$. Lưu ý chúng ta có $\sqrt{n}$ khối, nên kích thước của mảng này sẽ là $O(\sqrt{n}^2) = O(n)$.

Hãy xem ví dụ.

Để $\circ$ là $+$ (chúng ta tính tổng trên một đoạn) và chúng ta có mảng $a$ sau:

`{1, 2, 3, 4, 5, 6, 7, 8, 9}`

Nó sẽ được chia thành ba khối: `{1, 2, 3}`, `{4, 5, 6}` và `{7, 8, 9}`.

Với khối đầu tiên $\text{prefixOp}$ là `{1, 3, 6}` và $\text{suffixOp}$ là `{6, 5, 3}`.

Với khối thứ hai $\text{prefixOp}$ là `{4, 9, 15}` và $\text{suffixOp}$ là `{15, 11, 6}`.

Với khối thứ ba $\text{prefixOp}$ là `{7, 15, 24}` và $\text{suffixOp}$ là `{24, 17, 9}`.

Mảng $\text{between}$ là:

~~~~~
{
    {6, 21, 45},
    {0, 15, 39},
    {0, 0,  24}
}
~~~~~

(chúng ta giả sử rằng các phần tử không hợp lệ nơi $i > j$ được điền bằng số không)

Rõ ràng thấy rằng các mảng này có thể dễ dàng được tính trong thời gian và bộ nhớ $O(n)$.

Chúng ta đã có thể trả lời một số truy vấn bằng các mảng này. Nếu truy vấn không nằm trọn trong một khối, chúng ta có thể chia nó thành ba phần: hậu tố của một khối, rồi một đoạn các khối liên tiếp và rồi tiền tố của một khối nào đó. Chúng ta có thể trả lời một truy vấn bằng cách chia nó thành ba phần và lấy phép toán của một giá trị từ $\text{suffixOp}$, rồi một giá trị từ $\text{between}$, rồi một giá trị từ $\text{prefixOp}$.

Nhưng nếu chúng ta có các truy vấn nằm hoàn toàn trong một khối, chúng ta không thể xử lý chúng bằng ba mảng này. Vì vậy, chúng ta cần làm gì đó.

### Tạo một cây { #making-a-tree }

Chúng ta chỉ không thể trả lời các truy vấn nằm hoàn toàn trong một khối. Nhưng điều gì **nếu chúng ta xây dựng cấu trúc giống như đã mô tả ở trên cho mỗi khối?** Có, chúng ta có thể làm điều đó. Và chúng ta làm nó đệ quy, cho đến khi đạt kích thước khối $1$ hoặc $2$. Các câu trả lời cho các khối như vậy có thể được tính dễ dàng trong $O(1)$.

Vì vậy, chúng ta có một cây. Mỗi nút của cây đại diện cho một đoạn nào đó của mảng. Nút đại diện cho đoạn mảng có kích thước $k$ có $\sqrt{k}$ con -- cho mỗi khối. Ngoài ra mỗi nút chứa ba mảng đã mô tả ở trên cho đoạn nó chứa. Gốc của cây đại diện cho toàn bộ mảng. Các nút có độ dài đoạn $1$ hoặc $2$ là lá.

Cũng rõ ràng rằng chiều cao của cây này là $O(\log \log n)$, vì nếu một đỉnh nào đó của cây đại diện cho một mảng có độ dài $k$, thì các con của nó có độ dài $\sqrt{k}$. $\log(\sqrt{k}) = \frac{\log{k}}{2}$, nên $\log k$ giảm hai lần mỗi lớp của cây và do đó chiều cao của nó là $O(\log \log n)$. Thời gian xây dựng và lượng bộ nhớ sử dụng sẽ là $O(n \cdot \log \log n)$, vì mỗi phần tử của mảng xuất hiện đúng một lần trên mỗi lớp của cây.

Bây giờ chúng ta có thể trả lời các truy vấn trong $O(\log \log n)$. Chúng ta có thể đi xuống cây cho đến khi gặp một đoạn có độ dài $1$ hoặc $2$ (câu trả lời cho nó có thể được tính trong thời gian $O(1)$) hoặc gặp đoạn đầu tiên mà truy vấn của chúng ta không nằm hoàn toàn trong một khối. Xem phần đầu về cách trả lời truy vấn trong trường hợp này.

OK, bây giờ chúng ta có thể làm $O(\log \log n)$ mỗi truy vấn. Có thể làm nhanh hơn không?

### Tối ưu độ phức tạp truy vấn { #optimizing-the-query-complexity }

Một trong những tối ưu rõ ràng nhất là tìm kiếm nhị phân nút cây chúng ta cần. Sử dụng tìm kiếm nhị phân, chúng ta có thể đạt độ phức tạp $O(\log \log \log n)$ mỗi truy vấn. Chúng ta có thể làm thậm chí nhanh hơn không?

Câu trả lời là có. Hãy giả sử hai điều sau:

1. Mỗi kích thước khối là lũy thừa của hai.
2. Tất cả các khối đều bằng nhau trên mỗi lớp.

Để đạt được điều này, chúng ta có thể thêm một số phần tử bằng 0 vào mảng của mình sao cho kích thước của nó trở thành lũy thừa của hai.

Khi chúng ta sử dụng điều này, một số kích thước khối có thể trở nên lớn gấp đôi để là lũy thừa của hai, nhưng nó vẫn là $O(\sqrt{k})$ về kích thước và chúng ta giữ độ phức tạp tuyến tính để xây dựng các mảng trong một đoạn.

Bây giờ, chúng ta có thể dễ dàng kiểm tra xem truy vấn có nằm hoàn toàn trong một khối có kích thước $2^k$ hay không. Hãy viết các phạm vi của truy vấn, $l$ và $r$ (chúng ta dùng chỉ số bắt đầu từ 0) dưới dạng nhị phân. Ví dụ, giả sử $k=4, l=39, r=46$. Biểu diễn nhị phân của $l$ và $r$ là:

$l = 39_{10} = 100111_2$

$r = 46_{10} = 101110_2$

Nhớ rằng một lớp chứa các đoạn có kích thước bằng nhau, và các khối trên một lớp cũng có kích thước bằng nhau (trong trường hợp của chúng ta, kích thước của chúng là $2^k = 2^4 = 16$. Các khối bao phủ toàn bộ mảng, nên khối đầu tiên bao phủ các phần tử $(0 - 15)$ ($(000000_2 - 001111_2)$ trong nhị phân), khối thứ hai bao phủ các phần tử $(16 - 31)$ ($(010000_2 - 011111_2)$ trong nhị phân) và cứ thế. Chúng ta thấy rằng các chỉ số của các vị trí được bao phủ bởi một khối chỉ có thể khác nhau ở $k$ (trong trường hợp của chúng ta, $4$) bit cuối cùng. Trong trường hợp của chúng ta $l$ và $r$ có các bit bằng nhau ngoại trừ bốn bit thấp nhất, nên chúng nằm trong một khối.

Vì vậy, chúng ta cần kiểm tra xem không có nhiều hơn $k$ bit nhỏ nhất khác nhau (hoặc $l\ \text{xor}\ r$ không vượt quá $2^k-1$).

Sử dụng quan sát này, chúng ta có thể tìm một lớp phù hợp để trả lời truy vấn nhanh chóng. Cách làm:

1. Với mỗi $i$ không vượt quá kích thước mảng, chúng ta tìm bit cao nhất bằng $1$. Để làm nhanh, chúng ta dùng DP và một mảng tiền tính.

2. Bây giờ, với mỗi $q(l, r)$ chúng ta tìm bit cao nhất của $l\ \text{xor}\ r$ và, sử dụng thông tin này, dễ dàng chọn lớp mà chúng ta có thể xử lý truy vấn dễ dàng. Chúng ta cũng có thể dùng một mảng tiền tính ở đây.

Để biết thêm chi tiết, xem mã dưới đây.

Vì vậy, sử dụng điều này, chúng ta có thể trả lời các truy vấn trong $O(1)$ mỗi cái. Hoan hô! :)

## Cập nhật các phần tử { #updating-elements }

Chúng ta cũng có thể cập nhật các phần tử trong Cây Sqrt. Cả cập nhật một phần tử đơn và cập nhật trên một đoạn đều được hỗ trợ.

### Cập nhật một phần tử đơn { #updating-a-single-element }

Xem xét một truy vấn $\text{update}(x, val)$ thực hiện phép gán $a_x = val$. Chúng ta cần thực hiện truy vấn này đủ nhanh.

#### Cách tiếp cận ngây thơ { #naive-approach }

Đầu tiên, hãy xem những gì thay đổi trong cây khi một phần tử đơn thay đổi. Xem xét một nút cây có độ dài $l$ và các mảng của nó: $\text{prefixOp}$, $\text{suffixOp}$ và $\text{between}$. Dễ thấy rằng chỉ $O(\sqrt{l})$ phần tử từ $\text{prefixOp}$ và $\text{suffixOp}$ thay đổi (chỉ bên trong khối có phần tử thay đổi). $O(l)$ phần tử bị thay đổi trong $\text{between}$. Do đó, $O(l)$ phần tử trong nút cây được cập nhật.

Chúng ta nhớ rằng bất kỳ phần tử $x$ nào đều có mặt đúng trong một nút cây ở mỗi lớp. Nút gốc (lớp $0$) có độ dài $O(n)$, các nút trên lớp $1$ có độ dài $O(\sqrt{n})$, các nút trên lớp $2$ có độ dài $O(\sqrt{\sqrt{n}})$, v.v. Vì vậy độ phức tạp thời gian mỗi cập nhật là $O(n + \sqrt{n} + \sqrt{\sqrt{n}} + \dots) = O(n)$.

Nhưng nó quá chậm. Có thể làm nhanh hơn không?

#### Một cây sqrt bên trong cây sqrt { #an-sqrt-tree-inside-the-sqrt-tree }

Lưu ý rằng nút thắt cổ chai của cập nhật là việc xây dựng lại $\text{between}$ của nút gốc. Để tối ưu cây, hãy loại bỏ mảng này! Thay vì mảng $\text{between}$, chúng ta lưu một cây sqrt khác cho nút gốc. Hãy gọi nó là $\text{index}$. Nó đóng vai trò giống như $\text{between}$&mdash; trả lời các truy vấn trên các đoạn khối. Lưu ý rằng phần còn lại của các nút cây không có $\text{index}$, chúng giữ các mảng $\text{between}$ của chúng.

Một cây sqrt là _có chỉ mục_, nếu nút gốc của nó có $\text{index}$. Một cây sqrt có mảng $\text{between}$ ở nút gốc là _không có chỉ mục_. Lưu ý rằng $\text{index}$ **chính nó là _không có chỉ mục_**.

Vì vậy, chúng ta có thuật toán sau để cập nhật một cây _có chỉ mục_:

* Cập nhật $\text{prefixOp}$ và $\text{suffixOp}$ trong $O(\sqrt{n})$.

* Cập nhật $\text{index}$. Nó có độ dài $O(\sqrt{n})$ và chúng ta chỉ cần cập nhật một mục trong nó (đại diện cho khối thay đổi). Vì vậy, độ phức tạp thời gian cho bước này là $O(\sqrt{n})$. Chúng ta có thể dùng thuật toán được mô tả ở đầu phần này (cái "chậm") để làm điều đó.

* Đi vào nút con đại diện cho khối thay đổi và cập nhật nó trong $O(\sqrt{n})$ với thuật toán "chậm".

Lưu ý rằng độ phức tạp truy vấn vẫn là $O(1)$: chúng ta cần dùng $\text{index}$ trong truy vấn không quá một lần, và điều này sẽ mất thời gian $O(1)$.

Vì vậy, tổng độ phức tạp thời gian để cập nhật một phần tử đơn là $O(\sqrt{n})$. Hoan hô! :)

### Cập nhật một đoạn { #updating-a-segment }

Cây sqrt cũng có thể làm những việc như gán một phần tử trên một đoạn. $\text{massUpdate}(x, l, r)$ nghĩa là $a_i = x$ với mọi $l \le i \le r$.

Có hai cách tiếp cận để làm điều này: một trong số chúng làm $\text{massUpdate}$ trong $O(\sqrt{n}\cdot \log \log n)$, giữ $O(1)$ mỗi truy vấn. Cách thứ hai làm $\text{massUpdate}$ trong $O(\sqrt{n})$, nhưng độ phức tạp truy vấn trở thành $O(\log \log n)$.

Chúng ta sẽ thực hiện lazy propagation theo cách giống như được làm trong các cây đoạn: chúng ta đánh dấu một số nút là _lazy_, nghĩa là chúng ta sẽ đẩy chúng khi cần thiết. Nhưng một điều khác với các cây đoạn: việc đẩy một nút tốn kém, nên không thể làm trong các truy vấn. Trên lớp $0$, việc đẩy một nút mất thời gian $O(\sqrt{n})$. Vì vậy, chúng ta không đẩy các nút bên trong các truy vấn, chúng ta chỉ nhìn xem nút hiện tại hoặc cha của nó có _lazy_ hay không, và chỉ tính đến nó khi thực hiện các truy vấn.

#### Cách tiếp cận đầu tiên { #first-approach }

Trong cách tiếp cận đầu tiên, chúng ta nói rằng chỉ các nút trên lớp $1$ (có độ dài $O(\sqrt{n}$) có thể là _lazy_. Khi đẩy nút như vậy, nó cập nhật toàn bộ cây con của nó bao gồm cả chính nó trong $O(\sqrt{n}\cdot \log \log n)$. Quá trình $\text{massUpdate}$ được thực hiện như sau:

* Xem xét các nút trên lớp $1$ và các khối tương ứng với chúng.

* Một số khối được bao phủ hoàn toàn bởi $\text{massUpdate}$. Đánh dấu chúng là _lazy_ trong $O(\sqrt{n})$.

* Một số khối được bao phủ một phần. Lưu ý không có nhiều hơn hai khối loại này. Xây dựng lại chúng trong $O(\sqrt{n}\cdot \log \log n)$. Nếu chúng đã là _lazy_, hãy tính đến điều đó.

* Cập nhật $\text{prefixOp}$ và $\text{suffixOp}$ cho các khối được bao phủ một phần trong $O(\sqrt{n})$ (vì chỉ có hai khối như vậy).

* Xây dựng lại $\text{index}$ trong $O(\sqrt{n}\cdot \log \log n)$.

Vì vậy chúng ta có thể làm $\text{massUpdate}$ nhanh. Nhưng lazy propagation ảnh hưởng đến các truy vấn như thế nào? Chúng sẽ có các sửa đổi sau:

* Nếu truy vấn của chúng ta nằm hoàn toàn trong một khối _lazy_, tính nó và tính đến _lazy_. $O(1)$.

* Nếu truy vấn của chúng ta bao gồm nhiều khối, một số trong đó là _lazy_, chúng ta cần quan tâm đến _lazy_ chỉ trên khối ngoài cùng bên trái và ngoài cùng bên phải. Phần còn lại của các khối được tính bằng $\text{index}$, cái đã biết câu trả lời trên khối _lazy_ (vì nó được xây dựng lại sau mỗi sửa đổi). $O(1)$.

Độ phức tạp truy vấn vẫn giữ là $O(1)$.

#### Cách tiếp cận thứ hai { #second-approach }

Trong cách tiếp cận này, mỗi nút có thể là _lazy_ (ngoại trừ gốc). Ngay cả các nút trong $\text{index}$ cũng có thể là _lazy_. Vì vậy, khi xử lý một truy vấn, chúng ta phải tìm các thẻ _lazy_ trong tất cả các nút cha, tức là độ phức tạp truy vấn sẽ là $O(\log \log n)$.

Nhưng $\text{massUpdate}$ trở nên nhanh hơn. Nó trông như sau:

* Một số khối được bao phủ hoàn toàn với $\text{massUpdate}$. Vì vậy, các thẻ _lazy_ được thêm vào chúng. Đó là $O(\sqrt{n})$.

* Cập nhật $\text{prefixOp}$ và $\text{suffixOp}$ cho các khối được bao phủ một phần trong $O(\sqrt{n})$ (vì chỉ có hai khối như vậy).

* Đừng quên cập nhật chỉ mục. Đó là $O(\sqrt{n})$ (chúng ta dùng cùng thuật toán $\text{massUpdate}$).

* Cập nhật mảng $\text{between}$ cho các cây con _không có chỉ mục_. 

* Đi vào các nút đại diện cho các khối được bao phủ một phần và gọi $\text{massUpdate}$ đệ quy.

Lưu ý rằng khi chúng ta thực hiện lời gọi đệ quy, chúng ta làm $\text{massUpdate}$ tiền tố hoặc hậu tố. Nhưng với các cập nhật tiền tố và hậu tố chúng ta có thể có không nhiều hơn một con được bao phủ một phần. Vì vậy, chúng ta thăm một nút trên lớp $1$, hai nút trên lớp $2$ và hai nút trên bất kỳ cấp sâu hơn nào. Vì vậy, độ phức tạp thời gian là $O(\sqrt{n} + \sqrt{\sqrt{n}} + \dots) = O(\sqrt{n})$. Cách tiếp cận ở đây tương tự với cập nhật hàng loạt trên cây đoạn.

## Cài đặt { #implementation }

Cài đặt sau của Cây Sqrt có thể thực hiện các phép toán sau: xây dựng trong $O(n \cdot \log \log n)$, trả lời các truy vấn trong $O(1)$ và cập nhật một phần tử trong $O(\sqrt{n})$.

~~~~~cpp
SqrtTreeItem op(const SqrtTreeItem &a, const SqrtTreeItem &b);

inline int log2Up(int n) {
	int res = 0;
	while ((1 << res) < n) {
		res++;
	}
	return res;
}

class SqrtTree {
private:
	int n, lg, indexSz;
	vector<SqrtTreeItem> v;
	vector<int> clz, layers, onLayer;
	vector< vector<SqrtTreeItem> > pref, suf, between;
	
	inline void buildBlock(int layer, int l, int r) {
		pref[layer][l] = v[l];
		for (int i = l+1; i < r; i++) {
			pref[layer][i] = op(pref[layer][i-1], v[i]);
		}
		suf[layer][r-1] = v[r-1];
		for (int i = r-2; i >= l; i--) {
			suf[layer][i] = op(v[i], suf[layer][i+1]);
		}
	}
	
	inline void buildBetween(int layer, int lBound, int rBound, int betweenOffs) {
		int bSzLog = (layers[layer]+1) >> 1;
		int bCntLog = layers[layer] >> 1;
		int bSz = 1 << bSzLog;
		int bCnt = (rBound - lBound + bSz - 1) >> bSzLog;
		for (int i = 0; i < bCnt; i++) {
			SqrtTreeItem ans;
			for (int j = i; j < bCnt; j++) {
				SqrtTreeItem add = suf[layer][lBound + (j << bSzLog)];
				ans = (i == j) ? add : op(ans, add);
				between[layer-1][betweenOffs + lBound + (i << bCntLog) + j] = ans;
			}
		}
	}
	
	inline void buildBetweenZero() {
		int bSzLog = (lg+1) >> 1;
		for (int i = 0; i < indexSz; i++) {
			v[n+i] = suf[0][i << bSzLog];
		}
		build(1, n, n + indexSz, (1 << lg) - n);
	}
	
	inline void updateBetweenZero(int bid) {
		int bSzLog = (lg+1) >> 1;
		v[n+bid] = suf[0][bid << bSzLog];
		update(1, n, n + indexSz, (1 << lg) - n, n+bid);
	}
	
	void build(int layer, int lBound, int rBound, int betweenOffs) {
		if (layer >= (int)layers.size()) {
			return;
		}
		int bSz = 1 << ((layers[layer]+1) >> 1);
		for (int l = lBound; l < rBound; l += bSz) {
			int r = min(l + bSz, rBound);
			buildBlock(layer, l, r);
			build(layer+1, l, r, betweenOffs);
		}
		if (layer == 0) {
			buildBetweenZero();
		} else {
			buildBetween(layer, lBound, rBound, betweenOffs);
		}
	}
	
	void update(int layer, int lBound, int rBound, int betweenOffs, int x) {
		if (layer >= (int)layers.size()) {
			return;
		}
		int bSzLog = (layers[layer]+1) >> 1;
		int bSz = 1 << bSzLog;
		int blockIdx = (x - lBound) >> bSzLog;
		int l = lBound + (blockIdx << bSzLog);
		int r = min(l + bSz, rBound);
		buildBlock(layer, l, r);
		if (layer == 0) {
			updateBetweenZero(blockIdx);
		} else {
			buildBetween(layer, lBound, rBound, betweenOffs);
		}
		update(layer+1, l, r, betweenOffs, x);
	}
	
	inline SqrtTreeItem query(int l, int r, int betweenOffs, int base) {
		if (l == r) {
			return v[l];
		}
		if (l + 1 == r) {
			return op(v[l], v[r]);
		}
		int layer = onLayer[clz[(l - base) ^ (r - base)]];
		int bSzLog = (layers[layer]+1) >> 1;
		int bCntLog = layers[layer] >> 1;
		int lBound = (((l - base) >> layers[layer]) << layers[layer]) + base;
		int lBlock = ((l - lBound) >> bSzLog) + 1;
		int rBlock = ((r - lBound) >> bSzLog) - 1;
		SqrtTreeItem ans = suf[layer][l];
		if (lBlock <= rBlock) {
			SqrtTreeItem add = (layer == 0) ? (
				query(n + lBlock, n + rBlock, (1 << lg) - n, n)
			) : (
				between[layer-1][betweenOffs + lBound + (lBlock << bCntLog) + rBlock]
			);
			ans = op(ans, add);
		}
		ans = op(ans, pref[layer][r]);
		return ans;
	}
public:
	inline SqrtTreeItem query(int l, int r) {
		return query(l, r, 0, 0);
	}
	
	inline void update(int x, const SqrtTreeItem &item) {
		v[x] = item;
		update(0, 0, n, 0, x);
	}
	
	SqrtTree(const vector<SqrtTreeItem>& a)
		: n((int)a.size()), lg(log2Up(n)), v(a), clz(1 << lg), onLayer(lg+1) {
		clz[0] = 0;
		for (int i = 1; i < (int)clz.size(); i++) {
			clz[i] = clz[i >> 1] + 1;
		}
		int tlg = lg;
		while (tlg > 1) {
			onLayer[tlg] = (int)layers.size();
			layers.push_back(tlg);
			tlg = (tlg+1) >> 1;
		}
		for (int i = lg-1; i >= 0; i--) {
			onLayer[i] = max(onLayer[i], onLayer[i+1]);
		}
		int betweenLayers = max(0, (int)layers.size() - 1);
		int bSzLog = (lg+1) >> 1;
		int bSz = 1 << bSzLog;
		indexSz = (n + bSz - 1) >> bSzLog;
		v.resize(n + indexSz);
		pref.assign(layers.size(), vector<SqrtTreeItem>(n + indexSz));
		suf.assign(layers.size(), vector<SqrtTreeItem>(n + indexSz));
		between.assign(betweenLayers, vector<SqrtTreeItem>((1 << lg) + bSz));
		build(0, 0, n, 0);
	}
};

~~~~~

## Bài tập { #problems }

[CodeChef - SEGPROD](https://www.codechef.com/NOV17/problems/SEGPROD)
