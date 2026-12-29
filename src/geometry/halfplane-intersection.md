---
tags:
  - Original
---

# Giao của các nửa mặt phẳng { #half-plane-intersection }

Trong bài viết này ta sẽ bàn về bài toán tính giao của một tập các nửa mặt phẳng. Giao như vậy có thể được biểu diễn thuận tiện dưới dạng một miền/hình đa giác lồi, trong đó mọi điểm nằm bên trong nó cũng nằm trong tất cả các nửa mặt phẳng, và chính hình đa giác này là thứ ta đang cố tìm hoặc dựng. Ta đưa ra một chút trực giác ban đầu cho bài toán, mô tả cách tiếp cận $O(N \log N)$ được biết đến với tên gọi thuật toán Sort-and-Incremental, và nêu một số ứng dụng mẫu của kỹ thuật này.

Người đọc được khuyến khích mạnh nên quen thuộc với các khái niệm và phép toán hình học cơ bản (điểm, vectơ, giao điểm của các đường thẳng). Ngoài ra, kiến thức về [Bao lồi](../geometry/convex-hull.md) hoặc [Convex Hull Trick](../geometry/convex_hull_trick.md) có thể giúp hiểu rõ hơn các khái niệm trong bài này, nhưng chúng hoàn toàn không phải điều kiện tiên quyết.

## Làm rõ và định nghĩa ban đầu { #initial-clarifications-and-definitions }

Trong toàn bộ bài viết, ta sẽ đặt một số giả định (trừ khi có quy định khác):

1. Ta định nghĩa $N$ là số lượng nửa mặt phẳng trong tập đã cho.
2. Ta sẽ biểu diễn đường thẳng và nửa mặt phẳng bằng một điểm và một vectơ (bất kỳ điểm nào nằm trên đường thẳng đã cho, và vectơ chỉ phương của đường thẳng). Trong trường hợp nửa mặt phẳng, ta giả sử mỗi nửa mặt phẳng cho phép miền nằm về phía bên trái vectơ chỉ phương của nó. Ngoài ra, ta định nghĩa góc của một nửa mặt phẳng là góc cực của vectơ chỉ phương của nó. Xem hình bên dưới để có ví dụ.
3. Ta sẽ giả sử giao thu được luôn hoặc bị chặn (bounded) hoặc rỗng. Nếu cần xử lý trường hợp không bị chặn, ta chỉ cần thêm 4 nửa mặt phẳng xác định một hình hộp bao đủ lớn. 
4. Để đơn giản, ta giả sử không có các nửa mặt phẳng song song trong tập đã cho. Về cuối bài viết ta sẽ bàn cách xử lý các trường hợp như vậy.

![](halfplanes_rep.png) 

Nửa mặt phẳng $y \geq 2x - 2$ có thể được biểu diễn bởi điểm $P = (1, 0)$ với vectơ chỉ phương $PQ = Q - P = (1, 2)$

## Cách vét cạn - $O(N^3)$ { #brute-force-approach-on3 data-toc-label="Cách vét cạn - O(N^3)" }

Một trong những lời giải trực tiếp và hiển nhiên nhất là tính điểm giao của các đường thẳng của mọi cặp nửa mặt phẳng, và với mỗi điểm, kiểm tra xem nó có nằm trong tất cả các nửa mặt phẳng còn lại hay không. Vì có $O(N^2)$ điểm giao, và với mỗi điểm ta phải kiểm tra $O(N)$ nửa mặt phẳng, độ phức tạp thời gian tổng là $O(N^3)$. Miền giao thực sự sau đó có thể được dựng lại, ví dụ bằng thuật toán Bao lồi trên tập các điểm giao nằm trong tất cả các nửa mặt phẳng. 

Khá dễ thấy vì sao cách này đúng: các đỉnh của hình đa giác lồi thu được đều là điểm giao của các đường thẳng của nửa mặt phẳng, và mỗi đỉnh đó hiển nhiên thuộc tất cả các nửa mặt phẳng. Ưu điểm chính của phương pháp này là dễ hiểu, dễ nhớ và dễ cài đặt ngay nếu bạn chỉ cần kiểm tra giao có rỗng hay không. Tuy nhiên, nó chậm một cách khủng khiếp và không phù hợp với hầu hết các bài toán, nên ta cần thứ nhanh hơn.

## Cách tiếp cận tăng dần - $O(N^2)$ { #incremental-approach-on2 data-toc-label="Cách tiếp cận tăng dần - O(N^2)" }

Một cách tiếp cận khá trực tiếp khác là dựng giao của các nửa mặt phẳng một cách tăng dần, từng cái một. Phương pháp này về cơ bản tương đương với việc cắt một hình đa giác lồi bằng một đường thẳng $N$ lần, và loại bỏ các nửa mặt phẳng thừa ở mỗi bước. Để làm vậy, ta có thể biểu diễn hình đa giác lồi bằng một danh sách các đoạn thẳng, và để cắt nó bằng một nửa mặt phẳng, ta chỉ cần tìm các điểm giao của các đoạn với đường thẳng của nửa mặt phẳng (sẽ chỉ có hai điểm giao nếu đường thẳng cắt hình đa giác một cách đàng hoàng), rồi thay tất cả các đoạn thẳng ở giữa bằng đoạn mới tương ứng với nửa mặt phẳng. Vì thủ tục như vậy có thể cài đặt trong thời gian tuyến tính, ta chỉ cần bắt đầu với một hình hộp bao lớn và cắt dần bằng từng nửa mặt phẳng, thu được độ phức tạp thời gian tổng là $O(N^2)$.

Phương pháp này là một bước tiến lớn theo đúng hướng, nhưng thật phí khi phải duyệt qua $O(N)$ nửa mặt phẳng ở mỗi bước. Tiếp theo ta sẽ thấy rằng, nhờ một số quan sát khéo léo, ý tưởng đằng sau cách tiếp cận tăng dần này có thể được tái chế để tạo ra một thuật toán $O(N \log N)$.

## Thuật toán Sort-and-Incremental - $O(N \log N)$ { #sort-and-incremental-algorithm-on-log-n data-toc-label="Thuật toán Sort-and-Incremental - O(N log N)" }

Nguồn tài liệu đầu tiên đàng hoàng về thuật toán này mà ta tìm được là luận văn của Zeyuan Zhu cho kỳ tuyển chọn đội tuyển Trung Quốc, tựa đề [New Algorithm for Half-plane Intersection and its Practical Value](http://people.csail.mit.edu/zeyuan/publications.htm), năm 2006. Cách tiếp cận ta sẽ mô tả tiếp theo dựa trên chính thuật toán đó, nhưng thay vì tính hai giao riêng biệt cho nửa dưới và nửa trên của giao, ta sẽ dựng toàn bộ trong một lượt duy nhất bằng một deque (hàng đợi hai đầu).

Bản thân thuật toán, như cái tên có thể đoán, tận dụng sự thật rằng miền thu được từ giao của các nửa mặt phẳng là lồi, nên nó sẽ gồm một số đoạn của các nửa mặt phẳng theo thứ tự sắp xếp theo góc. Điều này dẫn đến một quan sát then chốt: nếu ta giao tăng dần các nửa mặt phẳng theo thứ tự sắp xếp theo góc (như chúng sẽ xuất hiện trong hình dạng cuối cùng của giao) và lưu chúng trong một hàng đợi hai đầu, thì ta sẽ chỉ bao giờ cần loại bỏ nửa mặt phẳng từ phía trước và phía sau của deque.

Để hình dung rõ hơn sự thật này, giả sử ta đang thực hiện cách tiếp cận tăng dần đã mô tả ở trên trên một tập nửa mặt phẳng đã được sắp xếp theo góc (trong trường hợp này, ta giả sử chúng được sắp từ $-\pi$ đến $\pi$), và giả sử ta sắp bắt đầu một bước thứ $k$ bất kỳ. Điều này nghĩa là ta đã dựng xong giao của $k-1$ nửa mặt phẳng đầu tiên. Bây giờ, vì các nửa mặt phẳng được sắp theo góc, bất kể nửa mặt phẳng thứ $k$ là gì, ta có thể chắc chắn rằng nó sẽ tạo thành một góc lồi với nửa mặt phẳng thứ $(K-1)$. Vì lý do đó, một vài điều có thể xảy ra:

1. Một số (có thể không có) nửa mặt phẳng ở phía sau của giao có thể trở nên *thừa*. Trong trường hợp này, ta cần pop các nửa mặt phẳng giờ vô dụng này khỏi phía sau của deque. 
2. Một số (có thể không có) nửa mặt phẳng ở phía trước có thể trở nên *thừa*. Tương tự trường hợp 1, ta chỉ cần pop chúng khỏi phía trước của deque.
3. Giao có thể trở nên rỗng (sau khi xử lý trường hợp 1 và/hoặc 2). Trong trường hợp này, ta chỉ cần báo giao rỗng và kết thúc thuật toán.

*Ta nói một nửa mặt phẳng là "thừa" nếu nó không đóng góp gì vào giao. Nửa mặt phẳng như vậy có thể bị loại bỏ mà giao thu được không hề thay đổi.*

Đây là một ví dụ nhỏ kèm hình minh họa:

Gọi $H = \{ A, B, C, D, E \}$ là tập các nửa mặt phẳng hiện có trong giao. Ngoài ra, gọi $P = \{ p, q, r, s \}$ là tập các điểm giao của các nửa mặt phẳng kề nhau trong H. Bây giờ, giả sử ta muốn giao nó với nửa mặt phẳng $F$, như thấy trong hình minh họa dưới đây:

![](halfplanes_hp1.png)

Lưu ý nửa mặt phẳng $F$ khiến $A$ và $E$ trở nên thừa trong giao. Vậy ta loại $A$ khỏi phía trước và $E$ khỏi phía sau của giao, và thêm $F$ vào cuối. Cuối cùng ta thu được giao mới $H = \{ B, C, D, F\}$ với $P = \{ q, r, t, u \}$.

![](halfplanes_hp2.png)

Với tất cả những điều này, ta gần như đã có mọi thứ cần thiết để thực sự cài đặt thuật toán, nhưng vẫn cần bàn về một số trường hợp đặc biệt. Ở đầu bài viết ta đã nói sẽ thêm một hình hộp bao để xử lý các trường hợp giao có thể không bị chặn, nên trường hợp khó xử lý duy nhất ta thực sự cần quan tâm là các nửa mặt phẳng song song. Ta có thể có hai trường hợp con: hai nửa mặt phẳng có thể song song với cùng chiều hoặc ngược chiều. Lý do trường hợp này cần xử lý riêng là vì ta sẽ cần tính các điểm giao của các đường thẳng của nửa mặt phẳng để kiểm tra một nửa mặt phẳng có thừa hay không, và hai đường thẳng song song không có điểm giao, nên ta cần một cách riêng để xử lý chúng.

Đối với trường hợp các nửa mặt phẳng song song ngược chiều: Lưu ý rằng, vì ta thêm hình hộp bao để xử lý trường hợp không bị chặn, điều này cũng xử lý luôn trường hợp ta có hai nửa mặt phẳng kề nhau song song ngược chiều sau khi sắp xếp, vì giữa hai nửa mặt phẳng đó bắt buộc phải có ít nhất một nửa mặt phẳng của hình hộp bao (hãy nhớ chúng được sắp theo góc). 

 * Tuy nhiên, có thể xảy ra rằng, sau khi loại bỏ một số nửa mặt phẳng khỏi phía sau của deque, hai nửa mặt phẳng song song ngược chiều trở nên kề nhau. Trường hợp này chỉ xảy ra, cụ thể, khi hai nửa mặt phẳng này tạo thành giao rỗng, vì nửa mặt phẳng cuối cùng này sẽ khiến mọi thứ bị loại khỏi deque. Để tránh vấn đề này, ta phải kiểm tra thủ công các nửa mặt phẳng song song, và nếu chúng ngược chiều, ta chỉ cần dừng thuật toán ngay lập tức và trả về giao rỗng.


Vậy trường hợp duy nhất ta thực sự cần xử lý là có nhiều nửa mặt phẳng cùng góc, và hóa ra trường hợp này khá dễ xử lý: ta chỉ cần giữ nửa mặt phẳng bên trái nhất và xóa phần còn lại, vì chúng dù sao cũng hoàn toàn thừa.
Tóm lại, thuật toán đầy đủ sẽ đại khái như sau:

1. Ta bắt đầu bằng việc sắp xếp tập các nửa mặt phẳng theo góc, mất $O(N \log N)$ thời gian.
2. Ta sẽ duyệt qua tập các nửa mặt phẳng, và với mỗi nửa mặt phẳng, thực hiện thủ tục tăng dần, pop từ phía trước và phía sau của hàng đợi hai đầu khi cần. Việc này mất thời gian tuyến tính tổng cộng, vì mỗi nửa mặt phẳng chỉ có thể được thêm hoặc loại bỏ một lần.
3. Cuối cùng, hình đa giác lồi thu được từ giao có thể đơn giản thu được bằng cách tính các điểm giao của các nửa mặt phẳng kề nhau trong deque ở cuối thủ tục. Việc này cũng mất thời gian tuyến tính. Cũng có thể lưu các điểm đó trong lúc thực hiện bước 2 và bỏ qua hoàn toàn bước này, nhưng ta tin rằng hơi dễ hơn (xét về cài đặt) khi tính chúng ngay trong quá trình.

Tổng cộng, ta đạt được độ phức tạp thời gian $O(N \log N)$. Vì sắp xếp rõ ràng là nút thắt, thuật toán có thể được làm chạy trong thời gian tuyến tính trong trường hợp đặc biệt khi ta được cho các nửa mặt phẳng đã được sắp xếp sẵn theo góc (một ví dụ của trường hợp như vậy là thu được các nửa mặt phẳng xác định một hình đa giác lồi). 

### Cài đặt trực tiếp { #direct-implementation }

Đây là một cài đặt mẫu, trực tiếp của thuật toán, kèm chú thích giải thích hầu hết các phần: 

Các struct điểm/vectơ và nửa mặt phẳng đơn giản:

```cpp
// Redefine epsilon and infinity as necessary. Be mindful of precision errors.
const long double eps = 1e-9, inf = 1e9; 

// Basic point/vector struct.
struct Point { 

    long double x, y;
    explicit Point(long double x = 0, long double y = 0) : x(x), y(y) {}

    // Addition, subtraction, multiply by constant, dot product, cross product.

    friend Point operator + (const Point& p, const Point& q) {
        return Point(p.x + q.x, p.y + q.y); 
    }

    friend Point operator - (const Point& p, const Point& q) { 
        return Point(p.x - q.x, p.y - q.y); 
    }

    friend Point operator * (const Point& p, const long double& k) { 
        return Point(p.x * k, p.y * k); 
    } 
    
    friend long double dot(const Point& p, const Point& q) {
    	return p.x * q.x + p.y * q.y;
    }

    friend long double cross(const Point& p, const Point& q) { 
        return p.x * q.y - p.y * q.x; 
    }
};

// Basic half-plane struct.
struct Halfplane { 

    // 'p' is a passing point of the line and 'pq' is the direction vector of the line.
    Point p, pq; 
    long double angle;

    Halfplane() {}
    Halfplane(const Point& a, const Point& b) : p(a), pq(b - a) {
        angle = atan2l(pq.y, pq.x);    
    }

    // Check if point 'r' is outside this half-plane. 
    // Every half-plane allows the region to the LEFT of its line.
    bool out(const Point& r) { 
        return cross(pq, r - p) < -eps; 
    }

    // Comparator for sorting. 
    bool operator < (const Halfplane& e) const { 
        return angle < e.angle;
    } 

    // Intersection point of the lines of two half-planes. It is assumed they're never parallel.
    friend Point inter(const Halfplane& s, const Halfplane& t) {
        long double alpha = cross((t.p - s.p), t.pq) / cross(s.pq, t.pq);
        return s.p + (s.pq * alpha);
    }
};
```

Thuật toán: 

```cpp
// Actual algorithm
vector<Point> hp_intersect(vector<Halfplane>& H) { 

    Point box[4] = {  // Bounding box in CCW order
        Point(inf, inf), 
        Point(-inf, inf), 
        Point(-inf, -inf), 
        Point(inf, -inf) 
    };

    for(int i = 0; i<4; i++) { // Add bounding box half-planes.
        Halfplane aux(box[i], box[(i+1) % 4]);
        H.push_back(aux);
    }

    // Sort by angle and start algorithm
    sort(H.begin(), H.end());
    deque<Halfplane> dq;
    int len = 0;
    for(int i = 0; i < int(H.size()); i++) {

        // Remove from the back of the deque while last half-plane is redundant
        while (len > 1 && H[i].out(inter(dq[len-1], dq[len-2]))) {
            dq.pop_back();
            --len;
        }

        // Remove from the front of the deque while first half-plane is redundant
        while (len > 1 && H[i].out(inter(dq[0], dq[1]))) {
            dq.pop_front();
            --len;
        }
        
        // Special case check: Parallel half-planes
        if (len > 0 && fabsl(cross(H[i].pq, dq[len-1].pq)) < eps) {
        	// Opposite parallel half-planes that ended up checked against each other.
        	if (dot(H[i].pq, dq[len-1].pq) < 0.0)
        		return vector<Point>();
        	
        	// Same direction half-plane: keep only the leftmost half-plane.
        	if (H[i].out(dq[len-1].p)) {
        		dq.pop_back();
        		--len;
        	}
        	else continue;
        }
        
        // Add new half-plane
        dq.push_back(H[i]);
        ++len;
    }

    // Final cleanup: Check half-planes at the front against the back and vice-versa
    while (len > 2 && dq[0].out(inter(dq[len-1], dq[len-2]))) {
        dq.pop_back();
        --len;
    }

    while (len > 2 && dq[len-1].out(inter(dq[0], dq[1]))) {
        dq.pop_front();
        --len;
    }

    // Report empty intersection if necessary
    if (len < 3) return vector<Point>();

    // Reconstruct the convex polygon from the remaining half-planes.
    vector<Point> ret(len);
    for(int i = 0; i+1 < len; i++) {
        ret[i] = inter(dq[i], dq[i+1]);
    }
    ret.back() = inter(dq[len-1], dq[0]);
    return ret;
}
```


### Bàn về cài đặt { #implementation-discussion }

Một điểm đặc biệt cần lưu ý là, trong trường hợp có nhiều nửa mặt phẳng giao nhau tại cùng một điểm, thuật toán này có thể trả về các điểm kề nhau bị lặp trong hình đa giác cuối cùng. Tuy nhiên, điều này không ảnh hưởng gì đến việc phán đoán đúng giao có rỗng hay không, và cũng không ảnh hưởng gì đến diện tích hình đa giác. Bạn có thể muốn loại bỏ các điểm trùng lặp này tùy theo những gì bạn cần làm sau đó. Bạn có thể làm điều này rất dễ dàng bằng std::unique. Ta muốn giữ các điểm lặp trong lúc chạy thuật toán để các giao có diện tích bằng không được tính đúng (ví dụ, các giao chỉ gồm một điểm, một đường thẳng hoặc một đoạn thẳng). Ta khuyến khích người đọc thử một số trường hợp nhỏ tự làm, trong đó giao thu được là một điểm hoặc một đường thẳng.

Một điều nữa cần bàn là phải làm gì nếu ta được cho các nửa mặt phẳng dưới dạng một ràng buộc tuyến tính (ví dụ, $ax + by + c \leq 0$). Trong trường hợp đó, có hai lựa chọn. Bạn có thể cài đặt thuật toán với các sửa đổi tương ứng để làm việc với biểu diễn như vậy (về cơ bản là tự tạo struct nửa mặt phẳng của riêng mình, sẽ khá trực tiếp nếu bạn quen với convex hull trick), hoặc bạn có thể biến đổi các đường thẳng sang biểu diễn ta đã dùng trong bài viết này bằng cách lấy bất kỳ 2 điểm nào của mỗi đường thẳng. Nhìn chung, khuyến nghị làm việc với biểu diễn mà đề bài cho để tránh các vấn đề độ chính xác bổ sung.

## Bài toán, nhiệm vụ và ứng dụng { #problems-tasks-and-applications }

Nhiều bài toán có thể giải bằng giao nửa mặt phẳng cũng có thể giải mà không cần nó, nhưng bằng các cách (thường) phức tạp hơn hoặc ít phổ biến hơn. Nhìn chung, giao nửa mặt phẳng có thể xuất hiện khi xử lý các bài toán liên quan đến hình đa giác (chủ yếu là lồi), tính khả kiến trong mặt phẳng và quy hoạch tuyến tính hai chiều. Đây là một số bài tập mẫu có thể giải bằng kỹ thuật này: 

### Giao của các hình đa giác lồi { #convex-polygon-intersection } 

Một trong những ứng dụng kinh điển của giao nửa mặt phẳng: Cho $N$ hình đa giác, tính miền nằm bên trong tất cả các hình đa giác. 

Vì giao của một tập các nửa mặt phẳng là một hình đa giác lồi, ta cũng có thể biểu diễn một hình đa giác lồi bằng một tập các nửa mặt phẳng (mỗi cạnh của hình đa giác là một đoạn của một nửa mặt phẳng). Sinh các nửa mặt phẳng này cho mỗi hình đa giác và tính giao của toàn bộ tập. Độ phức tạp thời gian tổng là $O(S \log S)$, trong đó S là tổng số cạnh của tất cả các hình đa giác. Bài toán cũng về mặt lý thuyết có thể giải trong $O(S \log N)$ bằng cách gộp $N$ tập nửa mặt phẳng bằng một heap rồi chạy thuật toán bỏ qua bước sắp xếp, nhưng lời giải như vậy có hệ số hằng tệ hơn nhiều so với sắp xếp trực tiếp và chỉ mang lại tăng tốc nhẹ cho $N$ rất nhỏ.

### Khả kiến trong mặt phẳng { #visibility-in-the-plane }

Các bài toán đòi hỏi một dạng "xác định xem một số đoạn thẳng có nhìn thấy được từ một số điểm trong mặt phẳng hay không" thường có thể được phát biểu thành bài toán giao nửa mặt phẳng. Lấy ví dụ bài toán sau: Cho một đa giác đơn giản (không nhất thiết lồi), xác định xem có điểm nào bên trong đa giác sao cho toàn bộ biên của đa giác đều có thể quan sát được từ điểm đó. Đây cũng được biết đến là bài toán tìm [kernel của một đa giác](https://en.wikipedia.org/wiki/Star-shaped_polygon) và có thể giải bằng giao nửa mặt phẳng đơn giản, lấy mỗi cạnh của đa giác làm một nửa mặt phẳng rồi tính giao của chúng.

Đây là một bài toán liên quan, thú vị hơn, do Artem Vasilyev trình bày trong một trong các [bài giảng Brazil ICPC Summer School](https://youtu.be/WKyZSitpm6M?t=6463) của ông: 
Cho một tập $p$ gồm các điểm $p_1, p_2\ \dots \ p_n$ trong mặt phẳng, xác định xem có điểm $q$ nào mà bạn có thể đứng ở đó để nhìn thấy tất cả các điểm của $p$ từ trái sang phải theo thứ tự tăng dần của chỉ số.

Bài toán như vậy có thể giải bằng cách nhận ra rằng có thể nhìn thấy điểm $p_i$ ở bên trái $p_j$ cũng giống như có thể nhìn thấy phía bên phải của đoạn thẳng từ $p_i$ đến $p_j$ (hoặc tương đương, có thể nhìn thấy phía bên trái của đoạn từ $p_j$ đến $p_i$). Với điều đó trong đầu, ta chỉ cần tạo một nửa mặt phẳng cho mỗi đoạn thẳng $p_i p_{i+1}$ (hoặc $p_{i+1} p_i$ tùy theo chiều bạn chọn) và kiểm tra giao của toàn bộ tập có rỗng hay không.

### Giao nửa mặt phẳng kết hợp tìm kiếm nhị phân { #half-plane-intersection-with-binary-search }

Một ứng dụng phổ biến khác là dùng giao nửa mặt phẳng như một công cụ để kiểm chứng vị từ của một thủ tục tìm kiếm nhị phân. Đây là ví dụ của một bài toán như vậy, cũng do Artem Vasilyev trình bày trong bài giảng đã nhắc đến trước: Cho một đa giác **lồi** $P$, tìm chu vi lớn nhất có thể nội tiếp trong nó.

Thay vì tìm kiếm một dạng nghiệm đóng nào đó, các công thức phiền phức hay các lời giải thuật toán khó hiểu, hãy thử tìm kiếm nhị phân trên đáp án. Lưu ý rằng, với một $r$ cố định, một đường tròn bán kính $r$ chỉ có thể nội tiếp trong $P$ nếu tồn tại một điểm bên trong $P$ có khoảng cách lớn hơn hoặc bằng $r$ đến mọi điểm trên biên của $P$. Điều kiện này có thể được kiểm chứng bằng cách "co" đa giác vào trong một khoảng cách $r$ và kiểm tra rằng đa giác vẫn không suy biến (hoặc bản thân nó là một điểm/đoạn thẳng). Thủ tục như vậy có thể được mô phỏng bằng cách lấy các nửa mặt phẳng của các cạnh đa giác theo thứ tự ngược chiều kim đồng hồ, tịnh tiến mỗi nửa mặt phẳng một khoảng cách $r$ theo hướng của miền chúng cho phép (tức là vuông góc với vectơ chỉ phương của nửa mặt phẳng), và kiểm tra xem giao có rỗng hay không.

Rõ ràng, nếu ta có thể nội tiếp một đường tròn bán kính $r$, ta cũng có thể nội tiếp bất kỳ đường tròn nào bán kính nhỏ hơn $r$. Vậy ta có thể thực hiện tìm kiếm nhị phân trên bán kính $r$ và kiểm chứng mỗi bước bằng giao nửa mặt phẳng. Ngoài ra, lưu ý rằng các nửa mặt phẳng của một đa giác lồi đã được sắp theo góc, nên bước sắp xếp có thể bỏ qua trong thuật toán. Như vậy ta thu được độ phức tạp thời gian tổng là $O(NK)$, trong đó $N$ là số đỉnh của đa giác và $K$ là số lần lặp của tìm kiếm nhị phân (giá trị thực tế sẽ phụ thuộc vào miền giá trị đáp án có thể và độ chính xác mong muốn).

### Quy hoạch tuyến tính hai chiều { #two-dimensional-linear-programming }

Một ứng dụng nữa của giao nửa mặt phẳng là quy hoạch tuyến tính hai biến. Mọi ràng buộc tuyến tính cho hai biến đều có thể biểu diễn dưới dạng $Ax + By + C \leq 0$ (dấu so sánh của bất đẳng thức có thể khác). Rõ ràng, đây chỉ là các nửa mặt phẳng, nên việc kiểm tra có nghiệm khả thi cho một tập ràng buộc tuyến tính có thể làm bằng giao nửa mặt phẳng. Ngoài ra, với một tập ràng buộc tuyến tính cho trước, có thể tính miền các nghiệm khả thi (tức là giao của các nửa mặt phẳng) rồi trả lời nhiều truy vấn cực đại/cực tiểu một hàm tuyến tính $f(x, y)$ chịu các ràng buộc trong $O(\log N)$ mỗi truy vấn bằng tìm kiếm nhị phân (rất giống convex hull trick).

Đáng nói là cũng tồn tại một thuật toán ngẫu nhiên khá đơn giản có thể kiểm tra xem một tập ràng buộc tuyến tính có nghiệm khả thi hay không, và cực đại/cực tiểu một hàm tuyến tính chịu các ràng buộc đã cho. Thuật toán ngẫu nhiên này cũng được Artem Vasilyev giải thích hay trong bài giảng đã nhắc đến trước. Đây là một số tài liệu bổ sung về nó, nếu người đọc quan tâm: [CG - Lecture 4, parts 4 and 5](https://youtu.be/5dfc355t2y4) và [blog của Petr Mitrichev (bao gồm lời giải cho bài khó nhất trong danh sách bài tập luyện tập bên dưới)](https://petr-mitrichev.blogspot.com/2016/07/a-half-plane-week.html).

## Bài tập luyện tập { #practice-problems }

### Bài toán kinh điển, áp dụng trực tiếp { #classic-problems-direct-application }

* [Codechef - Animesh decides to settle down](https://www.codechef.com/problems/CHN02)
* [POJ - How I mathematician Wonder What You Are!](http://poj.org/problem?id=3130)
* [POJ - Rotating Scoreboard](http://poj.org/problem?id=3335)
* [POJ - Video Surveillance](http://poj.org/problem?id=1474)
* [POJ - Art Gallery](http://poj.org/problem?id=1279)
* [POJ - Uyuw's Concert](http://poj.org/problem?id=2451)

### Bài toán khó hơn { #harder-problems }

* [POJ - Most Distant Point from the Sea - Medium](http://poj.org/problem?id=3525)
* [Baekjoon - Jeju's Island - Same as above but seemingly stronger test cases](https://www.acmicpc.net/problem/3903)
* [POJ - Feng Shui - Medium](http://poj.org/problem?id=3384)
* [POJ - Triathlon - Medium/hard](http://poj.org/problem?id=1755)
* [DMOJ - Arrow - Medium/hard](https://dmoj.ca/problem/ccoprep3p3)
* [POJ - Jungle Outpost - Hard](http://poj.org/problem?id=3968)
* [Codeforces - Jungle Outpost (alternative link, problem J) - Hard](https://codeforces.com/gym/101309/attachments?mobile=false) 
* [Yandex - Asymmetry Value (need virtual contest to see, problem F) - Very Hard](https://contest.yandex.com/contest/2540/enter/)

### Bài toán bổ sung { #additional-problems }

* 40th Petrozavodsk Programming Camp, Winter 2021 - Day 1: Jagiellonian U Contest, Grand Prix of Krakow - Problem B: (Almost) Fair Cake-Cutting. Tại thời điểm viết bài viết này, bài toán này còn private và chỉ truy cập được bởi người tham gia Programming Camp.

## Tài liệu tham khảo, thư mục và các nguồn khác { #references-bibliography-and-other-sources }

### Nguồn chính { #main-sources }

* [New Algorithm for Half-plane Intersection and its Practical Value.](http://people.csail.mit.edu/zeyuan/publications.htm) Bài báo gốc của thuật toán.
* [Artem Vasilyev's Brazilian ICPC Summer School 2020 lecture.](https://youtu.be/WKyZSitpm6M?t=6463) Bài giảng tuyệt vời về giao nửa mặt phẳng. Cũng bao gồm các chủ đề hình học khác.

### Blog hay (tiếng Trung) { #good-blogs-chinese }

* [Fundamentals of Computational Geometry - Intersection of Half-planes.](https://zhuanlan.zhihu.com/p/83499723)
* [Detailed introduction to the half-plane intersection algorithm.](https://blog.csdn.net/qq_40861916/article/details/83541403)
* [Summary of Half-plane intersection problems.](https://blog.csdn.net/qq_40482358/article/details/87921815)
* [Sorting incremental method of half-plane intersection.](https://blog.csdn.net/u012061345/article/details/23872929)

### Thuật toán ngẫu nhiên { #randomized-algorithm }

* [Linear Programming and Half-Plane intersection - Parts 4 and 5.](https://youtu.be/5dfc355t2y4)
* [Petr Mitrichev's Blog: A half-plane week.](https://petr-mitrichev.blogspot.com/2016/07/a-half-plane-week.html)
