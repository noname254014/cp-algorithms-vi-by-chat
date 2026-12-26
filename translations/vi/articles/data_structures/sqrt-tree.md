---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/sqrt-tree.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Sqrt Tree

Cho mảng $a$ gồm $n$ phần tử và phép toán $\circ$ có tính kết hợp:
$(x \circ y) \circ z = x \circ (y \circ z)$ đúng với mọi $x$, $y$, $z$.

Các phép toán như $\gcd$, $\min$, $\max$, $+$, $\text{and}$, $\text{or}$, $\text{xor}$, v.v. đều thỏa mãn điều kiện này.

Ta có một số truy vấn $q(l,r)$. Với mỗi truy vấn, cần tính $a_l \circ a_{l+1} \circ \dots \circ a_r$.

Sqrt Tree có thể trả lời truy vấn trong $O(1)$, với thời gian tiền xử lý $O(n \cdot \log \log n)$ và bộ nhớ $O(n \cdot \log \log n)$.

## Mô tả

### Xây dựng phân rã căn bậc hai

Ta bắt đầu bằng [phân rã căn bậc hai](sqrt_decomposition.md). Chia mảng thành $\sqrt{n}$ khối, mỗi khối có kích thước $\sqrt{n}$. Với từng khối, tính:

1. Đáp án cho các truy vấn nằm trọn trong khối và bắt đầu tại đầu khối ($\text{prefixOp}$).
2. Đáp án cho các truy vấn nằm trọn trong khối và kết thúc tại cuối khối ($\text{suffixOp}$).

Ngoài ra, tính thêm mảng:

3. $\text{between}_{i,j}$ (với $i \le j$) — đáp án cho truy vấn bắt đầu ở đầu khối $i$ và kết thúc ở cuối khối $j$. Có $\sqrt{n}$ khối nên kích thước mảng này là $O(\sqrt{n}^2)=O(n)$.

Xét ví dụ.

Cho $\circ$ là phép cộng ($+$; ta tính tổng trên đoạn) và mảng $a$ như sau:

`{1, 2, 3, 4, 5, 6, 7, 8, 9}`

Mảng được chia thành ba khối: `{1, 2, 3}`, `{4, 5, 6}` và `{7, 8, 9}`.

Với khối thứ nhất, $\text{prefixOp}$ là `{1, 3, 6}` và $\text{suffixOp}$ là `{6, 5, 3}`.

Với khối thứ hai, $\text{prefixOp}$ là `{4, 9, 15}` và $\text{suffixOp}$ là `{15, 11, 6}`.

Với khối thứ ba, $\text{prefixOp}$ là `{7, 15, 24}` và $\text{suffixOp}$ là `{24, 17, 9}`.

Mảng $\text{between}$ là:

~~~~~
{
    {6, 21, 45},
    {0, 15, 39},
    {0, 0,  24}
}
~~~~~

(Giả sử các phần tử không hợp lệ, ứng với $i>j$, được điền bằng $0$.)

Có thể tính các mảng này dễ dàng trong thời gian và bộ nhớ $O(n)$.

Với các mảng trên, ta đã trả lời được một số truy vấn. Nếu truy vấn không nằm trọn trong một khối, có thể chia nó thành ba phần: hậu tố của một khối, một đoạn gồm các khối liên tiếp, rồi tiền tố của một khối. Ta trả lời bằng cách áp dụng phép toán lên giá trị tương ứng trong $\text{suffixOp}$, $\text{between}$ rồi $\text{prefixOp}$.

Tuy nhiên, ba mảng này không xử lý được truy vấn nằm trọn trong một khối. Vì vậy, cần bổ sung cấu trúc khác.

### Tạo cây

Ta chưa thể trả lời các truy vấn nằm trọn trong một khối. Nhưng có thể xây dựng cùng cấu trúc như trên cho từng khối. Ta thực hiện đệ quy cho đến khi kích thước khối còn $1$ hoặc $2$; đáp án cho những khối này có thể tính trong $O(1)$.

Kết quả là một cái cây. Mỗi nút biểu diễn một đoạn của mảng. Nút ứng với đoạn có độ dài $k$ có $\sqrt{k}$ con — mỗi con tương ứng với một khối. Mỗi nút cũng chứa ba mảng đã mô tả ở trên cho đoạn mà nó biểu diễn. Gốc biểu diễn toàn bộ mảng; các nút ứng với đoạn dài $1$ hoặc $2$ là lá.

Chiều cao của cây là $O(\log \log n)$. Thật vậy, nếu một nút biểu diễn mảng dài $k$ thì các nút con biểu diễn đoạn dài $\sqrt{k}$. Vì $\log(\sqrt{k})=\frac{\log{k}}{2}$, giá trị $\log k$ giảm một nửa ở mỗi tầng, nên chiều cao là $O(\log \log n)$. Thời gian xây dựng và bộ nhớ đều là $O(n \cdot \log \log n)$, vì mỗi phần tử của mảng xuất hiện đúng một lần ở mỗi tầng.

Lúc này, ta có thể trả lời truy vấn trong $O(\log \log n)$. Đi xuống cây cho đến khi gặp đoạn dài $1$ hoặc $2$ (có thể tính đáp án trong $O(1)$), hoặc gặp đoạn đầu tiên mà truy vấn không nằm trọn trong một khối. Trường hợp sau được xử lý như ở phần đầu.

Như vậy, mỗi truy vấn tốn $O(\log \log n)$. Có thể nhanh hơn nữa không?

### Tối ưu độ phức tạp truy vấn

Một cách tối ưu hiển nhiên là tìm kiếm nhị phân nút cần đến trong cây. Cách này đưa độ phức tạp mỗi truy vấn xuống $O(\log \log \log n)$. Có thể nhanh hơn nữa không?

Có. Ta giả sử hai điều kiện sau:

1. Kích thước mỗi khối là một lũy thừa của $2$.
2. Các khối ở mỗi tầng có kích thước bằng nhau.

Để đạt được điều này, ta có thể thêm một số phần tử $0$ vào mảng để kích thước mảng trở thành lũy thừa của $2$.

Khi đó, một số khối có thể phải tăng gấp đôi kích thước để trở thành lũy thừa của $2$, nhưng kích thước vẫn là $O(\sqrt{k})$ và việc xây dựng các mảng trong một đoạn vẫn có độ phức tạp tuyến tính.

Giờ đây, ta có thể dễ dàng kiểm tra liệu truy vấn có nằm trọn trong một khối kích thước $2^k$ hay không. Viết các chỉ số truy vấn $l$ và $r$ (đánh chỉ số từ $0$) ở dạng nhị phân. Chẳng hạn, giả sử $k=4, l=39, r=46$:

$l = 39_{10} = 100111_2$

$r = 46_{10} = 101110_2$

Ở mỗi tầng, các đoạn có cùng kích thước và các khối cũng có cùng kích thước (trong ví dụ này, kích thước khối là $2^k=2^4=16$). Các khối phủ kín mảng: khối đầu tiên chứa các phần tử $(0-15)$ ($(000000_2-001111_2)$ ở dạng nhị phân), khối thứ hai chứa các phần tử $(16-31)$ ($(010000_2-011111_2)$), v.v. Ta thấy chỉ $k$ bit cuối của các chỉ số thuộc cùng một khối có thể khác nhau. Trong ví dụ, $l$ và $r$ có các bit giống nhau, ngoại trừ bốn bit cuối, nên chúng thuộc cùng một khối.

Vì vậy, ta cần kiểm tra xem có khác biệt nào ngoài $k$ bit thấp nhất hay không (hay $l\ \text{xor}\ r$ có vượt quá $2^k-1$ không).

Dựa trên nhận xét này, ta có thể tìm tầng thích hợp để trả lời truy vấn nhanh chóng:

1. Với mỗi $i$ không vượt quá kích thước mảng, tìm bit cao nhất có giá trị $1$. Ta làm nhanh việc này bằng quy hoạch động và một mảng tính trước.
2. Với mỗi truy vấn $q(l,r)$, tìm bit cao nhất của $l\ \text{xor}\ r$. Dựa vào đó, dễ dàng chọn tầng có thể xử lý truy vấn. Ở đây cũng có thể dùng mảng tính trước.

Xem mã bên dưới để biết thêm chi tiết.

Nhờ vậy, ta có thể trả lời mỗi truy vấn trong $O(1)$. Tuyệt! :)

## Cập nhật phần tử

Sqrt Tree cũng hỗ trợ cập nhật phần tử đơn lẻ và cập nhật trên cả đoạn.

### Cập nhật một phần tử

Xét truy vấn $\text{update}(x, val)$, thực hiện phép gán $a_x=val$. Ta cần xử lý truy vấn này đủ nhanh.

#### Cách tiếp cận ngây thơ

Trước tiên, xem xét những gì thay đổi trong cây khi một phần tử thay đổi. Xét nút cây ứng với đoạn dài $l$ cùng các mảng $\text{prefixOp}$, $\text{suffixOp}$ và $\text{between}$. Có thể thấy chỉ $O(\sqrt{l})$ phần tử của $\text{prefixOp}$ và $\text{suffixOp}$ thay đổi (chỉ trong khối chứa phần tử được cập nhật), còn $O(l)$ phần tử trong $\text{between}$ thay đổi. Do đó, cập nhật $O(l)$ phần tử của nút cây.

Mỗi phần tử $x$ xuất hiện trong đúng một nút cây ở mỗi tầng. Nút gốc (tầng $0$) có độ dài $O(n)$, các nút tầng $1$ có độ dài $O(\sqrt{n})$, các nút tầng $2$ có độ dài $O(\sqrt{\sqrt{n}})$, v.v. Vì thế, thời gian mỗi lần cập nhật là $O(n + \sqrt{n} + \sqrt{\sqrt{n}} + \dots)=O(n)$.

Cách này quá chậm. Có thể làm nhanh hơn không?

#### Một sqrt-tree nằm trong sqrt-tree

Nút thắt khi cập nhật là phải xây dựng lại mảng $\text{between}$ ở nút gốc. Để tối ưu cây, ta loại bỏ mảng này! Thay vào đó, lưu một sqrt-tree khác cho nút gốc, gọi là $\text{index}$. Nó đóng vai trò như mảng $\text{between}$ — trả lời truy vấn trên các đoạn gồm nhiều khối. Các nút còn lại của cây không có $\text{index}$ mà vẫn giữ mảng $\text{between}$.

Một sqrt-tree được gọi là _có chỉ mục_ (*indexed*) nếu nút gốc có $\text{index}$. Sqrt-tree có mảng $\text{between}$ ở nút gốc được gọi là _không có chỉ mục_ (*unindexed*). Lưu ý rằng bản thân $\text{index}$ **là một sqrt-tree không có chỉ mục**.

Vì vậy, ta có thuật toán cập nhật cây _có chỉ mục_ như sau:

* Cập nhật $\text{prefixOp}$ và $\text{suffixOp}$ trong $O(\sqrt{n})$.
* Cập nhật $\text{index}$. Nó có độ dài $O(\sqrt{n})$ và chỉ cần cập nhật một phần tử (ứng với khối bị thay đổi), nên bước này tốn $O(\sqrt{n})$. Có thể dùng cách cập nhật “chậm” đã mô tả ở đầu mục này.
* Đi xuống nút con biểu diễn khối bị thay đổi và cập nhật nó trong $O(\sqrt{n})$ bằng cách “chậm”.

Độ phức tạp truy vấn vẫn là $O(1)$: mỗi truy vấn chỉ cần dùng $\text{index}$ nhiều nhất một lần, thao tác này tốn $O(1)$.

Vậy tổng thời gian cập nhật một phần tử là $O(\sqrt{n})$. Tuyệt! :)

### Cập nhật một đoạn

Sqrt-tree cũng hỗ trợ các thao tác như gán giá trị cho mọi phần tử trên một đoạn. $\text{massUpdate}(x, l, r)$ có nghĩa là gán $a_i=x$ với mọi $l \le i \le r$.

Có hai cách thực hiện. Cách thứ nhất xử lý $\text{massUpdate}$ trong $O(\sqrt{n}\cdot \log \log n)$ và giữ truy vấn ở $O(1)$. Cách thứ hai xử lý $\text{massUpdate}$ trong $O(\sqrt{n})$, nhưng độ phức tạp truy vấn tăng thành $O(\log \log n)$.

Ta dùng lan truyền trì hoãn như trong cây đoạn: đánh dấu một số nút là _lazy_, nghĩa là chỉ đẩy các nút này xuống khi cần. Tuy nhiên, khác với cây đoạn, thao tác đẩy một nút tốn kém nên không thể thực hiện trong lúc truy vấn. Ở tầng $0$, đẩy một nút tốn $O(\sqrt{n})$. Vì vậy, trong truy vấn, ta không đẩy nút mà chỉ kiểm tra xem nút hiện tại hoặc nút cha của nó có được đánh dấu _lazy_ hay không, rồi tính đến dấu này khi xử lý truy vấn.

#### Cách thứ nhất

Ở cách thứ nhất, ta chỉ đánh dấu _lazy_ cho các nút tầng $1$ (có độ dài $O(\sqrt{n})$). Khi đẩy một nút như vậy, cập nhật toàn bộ cây con của nó, kể cả chính nó, trong $O(\sqrt{n}\cdot \log \log n)$. Thao tác $\text{massUpdate}$ được thực hiện như sau:

* Xét các nút tầng $1$ và những khối tương ứng.
* Một số khối được $\text{massUpdate}$ phủ kín. Đánh dấu chúng là _lazy_ trong $O(\sqrt{n})$.
* Một số khối chỉ được phủ một phần; có nhiều nhất hai khối như vậy. Xây dựng lại chúng trong $O(\sqrt{n}\cdot \log \log n)$. Nếu chúng đang được đánh dấu _lazy_, hãy tính đến dấu đó.
* Cập nhật $\text{prefixOp}$ và $\text{suffixOp}$ cho các khối bị phủ một phần trong $O(\sqrt{n})$ (vì chỉ có hai khối như vậy).
* Xây dựng lại $\text{index}$ trong $O(\sqrt{n}\cdot \log \log n)$.

Như vậy, ta có thể thực hiện $\text{massUpdate}$ nhanh. Lan truyền trì hoãn ảnh hưởng đến truy vấn như sau:

* Nếu truy vấn nằm trọn trong một khối _lazy_, tính đáp án có xét đến dấu _lazy_. Thời gian $O(1)$.
* Nếu truy vấn gồm nhiều khối, trong đó có một số khối _lazy_, chỉ cần xử lý dấu _lazy_ ở khối ngoài cùng bên trái và ngoài cùng bên phải. Các khối còn lại được xử lý bằng $\text{index}$, vốn đã có đáp án cho các khối _lazy_ (vì được xây dựng lại sau mỗi lần cập nhật). Thời gian $O(1)$.

Độ phức tạp truy vấn vẫn là $O(1)$.

#### Cách thứ hai

Ở cách này, nút nào cũng có thể được đánh dấu _lazy_, ngoại trừ gốc; ngay cả các nút trong $\text{index}$ cũng có thể như vậy. Do đó, khi xử lý truy vấn, ta cần kiểm tra dấu _lazy_ ở mọi nút cha, khiến độ phức tạp truy vấn là $O(\log \log n)$.

Đổi lại, $\text{massUpdate}$ nhanh hơn:

* Một số khối được $\text{massUpdate}$ phủ kín, nên ta thêm dấu _lazy_ vào chúng. Thời gian $O(\sqrt{n})$.
* Cập nhật $\text{prefixOp}$ và $\text{suffixOp}$ cho các khối bị phủ một phần trong $O(\sqrt{n})$ (vì chỉ có hai khối như vậy).
* Cập nhật $\text{index}$ trong $O(\sqrt{n})$ bằng cùng thuật toán $\text{massUpdate}$.
* Cập nhật mảng $\text{between}$ cho các cây con _không có chỉ mục_.
* Đi xuống các nút biểu diễn khối bị phủ một phần và gọi đệ quy $\text{massUpdate}$.

Trong lời gọi đệ quy, ta cập nhật tiền tố hoặc hậu tố. Với các thao tác cập nhật tiền tố/hậu tố, mỗi nút có nhiều nhất một nút con bị phủ một phần. Vì vậy, ta thăm một nút ở tầng $1$, hai nút ở tầng $2$ và hai nút ở mọi tầng sâu hơn. Độ phức tạp là $O(\sqrt{n}+\sqrt{\sqrt{n}}+\dots)=O(\sqrt{n})$. Cách tiếp cận này tương tự cập nhật trên đoạn trong cây đoạn.

## Cài đặt

Cài đặt Sqrt Tree sau hỗ trợ xây dựng trong $O(n \cdot \log \log n)$, trả lời truy vấn trong $O(1)$ và cập nhật một phần tử trong $O(\sqrt{n})$.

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

## Bài tập

[CodeChef - SEGPROD](https://www.codechef.com/NOV17/problems/SEGPROD)
