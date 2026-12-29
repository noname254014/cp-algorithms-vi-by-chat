---
tags:
  - Original
---

# Giao của các nửa mặt phẳng { #half-plane-intersection }

Trong bài viết này, ta sẽ thảo luận về bài toán tính giao của một tập hợp các nửa mặt phẳng. Giao như vậy có thể được biểu diễn một cách thuận tiện dưới dạng một vùng/đa giác lồi, trong đó mọi điểm bên trong nó cũng nằm trong tất cả các nửa mặt phẳng, và chính đa giác này là thứ ta đang cố tìm hoặc xây dựng. Ta đưa ra một số trực giác ban đầu cho bài toán, mô tả cách tiếp cận $O(N \log N)$ được gọi là thuật toán Sort-and-Incremental và đưa ra một số ứng dụng mẫu của kỹ thuật này.

Người đọc được khuyến nghị mạnh mẽ nên quen thuộc với các nguyên hàm và phép toán hình học cơ bản (điểm, vectơ, giao của các đường thẳng). Ngoài ra, kiến thức về [Bao lồi](../geometry/convex-hull.md) hoặc [Mẹo Bao lồi](../geometry/convex_hull_trick.md) có thể giúp hiểu rõ hơn các khái niệm trong bài viết này, nhưng chúng không phải là điều kiện tiên quyết theo bất kỳ cách nào.

## Làm rõ và định nghĩa ban đầu { #initial-clarifications-and-definitions }

Đối với toàn bộ bài viết, ta sẽ đưa ra một số giả định (trừ khi có quy định khác):

1. Ta định nghĩa $N$ là số lượng các nửa mặt phẳng trong tập hợp cho trước.
2. Ta sẽ biểu diễn các đường thẳng và nửa mặt phẳng bởi một điểm và một vectơ (bất kỳ điểm nào nằm trên đường thẳng cho trước, và vectơ phương của đường thẳng). Trong trường hợp nửa mặt phẳng, ta giả sử rằng mọi nửa mặt phẳng cho phép vùng ở phía bên trái vectơ phương của nó. Ngoài ra, ta định nghĩa góc của một nửa mặt phẳng là góc cực của vectơ phương của nó. Xem hình ảnh bên dưới để biết ví dụ.
3. Ta sẽ giả sử rằng giao kết quả luôn hoặc bị chặn hoặc rỗng. Nếu ta cần xử lý trường hợp không bị chặn, ta có thể đơn giản thêm 4 nửa mặt phẳng xác định một hộp bao đủ lớn.
4. Ta sẽ giả sử, để đơn giản, rằng không có nửa mặt phẳng song song nào trong tập hợp cho trước. Về cuối bài viết, ta sẽ thảo luận cách xử lý các trường hợp như vậy.

![](halfplanes_rep.png)

Nửa mặt phẳng $y \geq 2x - 2$ có thể được biểu diễn là điểm $P = (1, 0)$ với vectơ phương $PQ = Q - P = (1, 2)$

## Cách tiếp cận duyệt vét cạn - $O(N^3)$ { #brute-force-approach-on3 data-toc-label="Brute force approach - O(N^3)" }

Một trong những lời giải trực tiếp và hiển nhiên nhất là tính điểm giao của các đường thẳng của tất cả các cặp nửa mặt phẳng và, đối với mỗi điểm, kiểm tra xem nó có nằm trong tất cả các nửa mặt phẳng khác hay không. Vì có $O(N^2)$ điểm giao, và đối với mỗi điểm trong số chúng, ta phải kiểm tra $O(N)$ nửa mặt phẳng, tổng độ phức tạp thời gian là $O(N^3)$. Vùng thực tế của giao sau đó có thể được tái cấu trúc bằng cách, ví dụ, một thuật toán Bao lồi trên tập hợp các điểm giao đã được bao gồm trong tất cả các nửa mặt phẳng.

Khá dễ thấy tại sao điều này hoạt động: các đỉnh của đa giác lồi kết quả đều là các điểm giao của các đường thẳng nửa mặt phẳng, và mỗi đỉnh trong số đó rõ ràng là một phần của tất cả các nửa mặt phẳng. Ưu điểm chính của phương pháp này là nó dễ hiểu, dễ nhớ và dễ cài đặt ngay nếu bạn chỉ cần kiểm tra xem giao có rỗng hay không. Tuy nhiên, nó cực kỳ chậm và không phù hợp với hầu hết các bài toán, nên ta cần một thứ nhanh hơn.

## Cách tiếp cận tăng dần - $O(N^2)$ { #incremental-approach-on2 data-toc-label="Incremental approach - O(N^2)" }

Một cách tiếp cận khá trực tiếp khác là xây dựng giao của các nửa mặt phẳng một cách tăng dần, từng cái một. Phương pháp này về cơ bản tương đương với việc cắt một đa giác lồi bởi một đường thẳng $N$ lần, và xóa các nửa mặt phẳng dư thừa ở mỗi bước. Để làm điều này, ta có thể biểu diễn đa giác lồi dưới dạng một danh sách các đoạn thẳng, và để cắt nó với một nửa mặt phẳng, ta chỉ cần tìm các điểm giao của các đoạn với đường thẳng của nửa mặt phẳng (sẽ chỉ có hai điểm giao nếu đường thẳng cắt đa giác một cách đúng đắn), và thay thế tất cả các đoạn thẳng ở giữa bằng đoạn mới tương ứng với nửa mặt phẳng. Vì thủ tục như vậy có thể được cài đặt trong thời gian tuyến tính, ta chỉ cần bắt đầu với một hộp bao lớn và cắt nó xuống với mỗi nửa mặt phẳng, thu được tổng độ phức tạp thời gian $O(N^2)$.

Phương pháp này là một bước lớn theo đúng hướng, nhưng cảm thấy lãng phí khi phải lặp qua $O(N)$ nửa mặt phẳng ở mỗi bước. Ta sẽ thấy tiếp theo rằng, bằng cách đưa ra một số nhận xét khéo léo, các ý tưởng đằng sau cách tiếp cận tăng dần này có thể được tái chế để tạo ra một thuật toán $O(N \log N)$.

## Thuật toán Sort-and-Incremental - $O(N \log N)$ { #sort-and-incremental-algorithm-on-log-n data-toc-label="Sort-and-Incremental algorithm - O(N log N)" }

Nguồn tài liệu đúng đắn đầu tiên của thuật toán này mà ta có thể tìm thấy là luận văn của Zeyuan Zhu cho Chinese Team Selecting Contest có tựa đề [New Algorithm for Half-plane Intersection and its Practical Value](http://people.csail.mit.edu/zeyuan/publications.htm), từ năm 2006. Cách tiếp cận mà ta sẽ mô tả tiếp theo dựa trên cùng thuật toán này, nhưng thay vì tính hai giao riêng biệt cho các nửa dưới và trên của các giao, ta sẽ xây dựng tất cả cùng một lúc trong một lượt với một deque (hàng đợi hai đầu).

Bản thân thuật toán, như tên gọi có thể tiết lộ, tận dụng thực tế rằng vùng kết quả từ giao của các nửa mặt phẳng là lồi, và do đó nó sẽ gồm một số đoạn của các nửa mặt phẳng theo thứ tự được sắp xếp theo góc của chúng. Điều này dẫn đến một nhận xét then chốt: nếu ta tăng dần giao các nửa mặt phẳng theo thứ tự được sắp xếp theo góc của chúng (như chúng sẽ xuất hiện trong hình dạng kết quả cuối cùng của giao) và lưu chúng trong một hàng đợi hai đầu, thì ta sẽ chỉ bao giờ cần xóa các nửa mặt phẳng khỏi phía trước và phía sau của deque.

Để hình dung rõ hơn thực tế này, giả sử ta đang thực hiện cách tiếp cận tăng dần được mô tả trước đó trên một tập hợp các nửa mặt phẳng được sắp xếp theo góc (trong trường hợp này, ta sẽ giả sử chúng được sắp xếp từ $-\pi$ đến $\pi$), và giả sử rằng ta sắp bắt đầu một bước thứ $k$ tùy ý nào đó. Điều này có nghĩa là ta đã xây dựng giao của $k-1$ nửa mặt phẳng đầu tiên. Bây giờ, vì các nửa mặt phẳng được sắp xếp theo góc, bất kể nửa mặt phẳng thứ $k$ là gì, ta có thể chắc chắn rằng nó sẽ tạo thành một góc lồi với nửa mặt phẳng thứ $(K-1)$. Vì lý do đó, một số điều có thể xảy ra:

1. Một số (có thể không có) nửa mặt phẳng ở phía sau của giao có thể trở nên *dư thừa*. Trong trường hợp này, ta cần loại bỏ các nửa mặt phẳng vô dụng này khỏi phía sau của deque.
2. Một số (có thể không có) nửa mặt phẳng ở phía trước có thể trở nên *dư thừa*. Tương tự trường hợp 1, ta chỉ cần loại bỏ chúng khỏi phía trước của deque.
3. Giao có thể trở nên rỗng (sau khi xử lý các trường hợp 1 và/hoặc 2). Trong trường hợp này, ta chỉ cần báo cáo giao là rỗng và kết thúc thuật toán.

*Ta nói một nửa mặt phẳng là "dư thừa" nếu nó không đóng góp gì cho giao. Nửa mặt phẳng như vậy có thể bị xóa và giao kết quả sẽ không thay đổi chút nào.*

Đây là một ví dụ nhỏ với hình minh họa:

Gọi $H = \{ A, B, C, D, E \}$ là tập hợp các nửa mặt phẳng hiện có trong giao. Ngoài ra, gọi $P = \{ p, q, r, s \}$ là tập hợp các điểm giao của các nửa mặt phẳng kề nhau trong H. Bây giờ, giả sử ta muốn giao nó với nửa mặt phẳng $F$, như thấy trong hình minh họa bên dưới:

![](halfplanes_hp1.png)

Lưu ý rằng nửa mặt phẳng $F$ làm cho $A$ và $E$ trở nên dư thừa trong giao. Vậy ta xóa cả $A$ và $E$ khỏi phía trước và phía sau của giao, tương ứng, và thêm $F$ ở cuối. Và cuối cùng ta thu được giao mới $H = \{ B, C, D, F\}$ với $P = \{ q, r, t, u \}$.

![](halfplanes_hp2.png)

Với tất cả những điều này trong đầu, ta đã có hầu hết mọi thứ cần thiết để thực sự cài đặt thuật toán, nhưng ta vẫn cần nói về một số trường hợp đặc biệt. Ở đầu bài viết, ta đã nói rằng ta sẽ thêm một hộp bao để xử lý các trường hợp mà giao có thể không bị chặn, nên trường hợp khó khăn duy nhất ta thực sự cần xử lý là các nửa mặt phẳng song song. Ta có thể có hai trường hợp con: hai nửa mặt phẳng có thể song song với cùng hướng hoặc với hướng ngược nhau. Lý do trường hợp này cần được xử lý riêng là vì ta sẽ cần tính các điểm giao của các đường thẳng nửa mặt phẳng để có thể kiểm tra xem một nửa mặt phẳng có dư thừa hay không, và hai đường thẳng song song không có điểm giao, nên ta cần một cách đặc biệt để xử lý chúng.

Đối với trường hợp các nửa mặt phẳng song song có hướng ngược nhau: Lưu ý rằng, vì ta đang thêm hộp bao để xử lý trường hợp không bị chặn, điều này cũng xử lý trường hợp mà ta có hai nửa mặt phẳng song song kề nhau với hướng ngược nhau sau khi sắp xếp, vì phải có ít nhất một trong các nửa mặt phẳng của hộp bao ở giữa hai nửa này (hãy nhớ chúng được sắp xếp theo góc).

 * Tuy nhiên, có thể sau khi xóa một số nửa mặt phẳng khỏi phía sau của deque, hai nửa mặt phẳng song song có hướng ngược nhau kết thúc cạnh nhau. Trường hợp này chỉ xảy ra, cụ thể, khi hai nửa mặt phẳng này tạo thành một giao rỗng, vì nửa mặt phẳng cuối cùng này sẽ khiến mọi thứ bị xóa khỏi deque. Để tránh vấn đề này, ta phải kiểm tra thủ công các nửa mặt phẳng song song, và nếu chúng có hướng ngược nhau, ta chỉ cần dừng thuật toán ngay lập tức và trả về một giao rỗng.


Như vậy, trường hợp duy nhất ta thực sự cần xử lý là có nhiều nửa mặt phẳng với cùng một góc, và hóa ra trường hợp này khá dễ xử lý: ta chỉ cần giữ nửa mặt phẳng ngoài cùng bên trái và xóa phần còn lại, vì chúng sẽ hoàn toàn dư thừa dù sao đi nữa.
Tóm lại, thuật toán đầy đủ sẽ trông đại khái như sau:

1. Ta bắt đầu bằng cách sắp xếp tập hợp các nửa mặt phẳng theo góc, việc này mất thời gian $O(N \log N)$.
2. Ta sẽ lặp qua tập hợp các nửa mặt phẳng, và đối với mỗi nửa, ta sẽ thực hiện thủ tục tăng dần, loại bỏ từ phía trước và phía sau của hàng đợi hai đầu khi cần thiết. Điều này sẽ mất thời gian tuyến tính tổng cộng, vì mỗi nửa mặt phẳng chỉ có thể được thêm hoặc xóa một lần.
3. Ở cuối, đa giác lồi kết quả từ giao có thể được thu đơn giản bằng cách tính các điểm giao của các nửa mặt phẳng kề nhau trong deque ở cuối thủ tục. Điều này cũng sẽ mất thời gian tuyến tính. Cũng có thể lưu các điểm như vậy trong bước 2 và bỏ qua hoàn toàn bước này, nhưng ta tin rằng nó hơi dễ hơn một chút (về cài đặt) khi tính chúng ngay khi cần.

Tổng cộng, ta đã đạt được độ phức tạp thời gian $O(N \log N)$. Vì sắp xếp rõ ràng là nút thắt cổ chai, thuật toán có thể được làm cho chạy trong thời gian tuyến tính trong trường hợp đặc biệt khi ta được cho các nửa mặt phẳng được sắp xếp trước theo góc của chúng (một ví dụ của trường hợp như vậy là thu được các nửa mặt phẳng xác định một đa giác lồi).

### Cài đặt trực tiếp { #direct-implementation }

Đây là một cài đặt trực tiếp mẫu của thuật toán, với các bình luận giải thích hầu hết các phần:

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


### Thảo luận cài đặt { #implementation-discussion }

Một điều đặc biệt cần lưu ý là, trong trường hợp có nhiều nửa mặt phẳng cắt nhau tại cùng một điểm, thì thuật toán này có thể trả về các điểm kề nhau lặp lại trong đa giác cuối cùng. Tuy nhiên, điều này không nên có bất kỳ ảnh hưởng nào đến việc phán xét chính xác xem giao có rỗng hay không, và nó cũng không ảnh hưởng chút nào đến diện tích đa giác. Bạn có thể muốn xóa các bản trùng này tùy thuộc vào các tác vụ bạn cần làm sau đó. Bạn có thể làm điều này rất dễ dàng với std::unique. Ta muốn giữ các điểm lặp trong quá trình thực hiện thuật toán để các giao có diện tích bằng không có thể được tính chính xác (ví dụ, các giao chỉ gồm một điểm, đường thẳng hoặc đoạn thẳng). Tôi khuyến khích người đọc kiểm tra một số trường hợp nhỏ tự làm mà giao kết quả là một điểm hoặc đường thẳng.

Một điều nữa cần được nói đến là phải làm gì nếu ta được cho các nửa mặt phẳng dưới dạng ràng buộc tuyến tính (ví dụ, $ax + by + c \leq 0$). Trong trường hợp như vậy, có hai lựa chọn. Bạn có thể hoặc cài đặt thuật toán với các sửa đổi tương ứng để hoạt động với biểu diễn như vậy (về cơ bản tạo struct nửa mặt phẳng riêng của bạn, sẽ khá đơn giản nếu bạn quen thuộc với mẹo bao lồi), hoặc bạn có thể biến đổi các đường thẳng thành biểu diễn mà ta đã sử dụng trong bài viết này bằng cách lấy bất kỳ 2 điểm nào của mỗi đường thẳng. Nhìn chung, nên làm việc với biểu diễn mà bạn được cho trong bài toán để tránh các vấn đề độ chính xác bổ sung.

## Các bài tập, tác vụ và ứng dụng { #problems-tasks-and-applications }

Nhiều bài toán có thể được giải bằng giao nửa mặt phẳng cũng có thể được giải mà không cần nó, nhưng với các cách tiếp cận (thường) phức tạp hơn hoặc ít phổ biến hơn. Nhìn chung, giao nửa mặt phẳng có thể xuất hiện khi xử lý các bài toán liên quan đến đa giác (chủ yếu là lồi), khả năng nhìn thấy trong mặt phẳng và lập trình tuyến tính hai chiều. Dưới đây là một số tác vụ mẫu có thể được giải bằng kỹ thuật này:

### Giao của các đa giác lồi { #convex-polygon-intersection }

Một trong những ứng dụng kinh điển của giao nửa mặt phẳng: Cho $N$ đa giác, tính vùng được bao gồm bên trong tất cả các đa giác.

Vì giao của một tập hợp các nửa mặt phẳng là một đa giác lồi, ta cũng có thể biểu diễn một đa giác lồi dưới dạng một tập hợp các nửa mặt phẳng (mỗi cạnh của đa giác là một đoạn của một nửa mặt phẳng). Tạo các nửa mặt phẳng này cho mỗi đa giác và tính giao của toàn bộ tập hợp. Tổng độ phức tạp thời gian là $O(S \log S)$, trong đó S là tổng số cạnh của tất cả các đa giác. Bài toán cũng về mặt lý thuyết có thể được giải trong $O(S \log N)$ bằng cách gộp $N$ tập hợp các nửa mặt phẳng sử dụng một heap rồi chạy thuật toán không có bước sắp xếp, nhưng lời giải như vậy có hệ số xấu hơn nhiều so với sắp xếp trực tiếp và chỉ cung cấp lợi ích tốc độ nhỏ cho $N$ rất nhỏ.

### Khả năng nhìn thấy trong mặt phẳng { #visibility-in-the-plane }

Các bài toán yêu cầu một thứ gì đó trong số các dòng "xác định xem một số đoạn thẳng có nhìn thấy được từ một số điểm trong mặt phẳng hay không" thường có thể được phát biểu dưới dạng các bài toán giao nửa mặt phẳng. Lấy ví dụ, tác vụ sau: Cho một đa giác đơn (không nhất thiết lồi), xác định xem có điểm nào bên trong đa giác sao cho toàn bộ biên của đa giác có thể được quan sát từ điểm đó hay không. Đây cũng được gọi là tìm [lõi của một đa giác](https://en.wikipedia.org/wiki/Star-shaped_polygon) và có thể được giải bằng giao nửa mặt phẳng đơn giản, lấy mỗi cạnh của đa giác làm một nửa mặt phẳng rồi tính giao của nó.

Đây là một bài toán liên quan, thú vị hơn được trình bày bởi Artem Vasilyev trong một trong các [bài giảng Brazilian ICPC Summer School](https://youtu.be/WKyZSitpm6M?t=6463) của anh ấy:
Cho một tập hợp $p$ các điểm $p_1, p_2\ \dots \ p_n$ trên mặt phẳng, xác định xem có điểm $q$ nào mà bạn có thể đứng sao cho bạn có thể nhìn thấy tất cả các điểm của $p$ từ trái sang phải theo thứ tự tăng dần của chỉ số của chúng.

Bài toán như vậy có thể được giải bằng cách nhận thấy rằng có thể nhìn thấy một điểm $p_i$ ở bên trái $p_j$ giống như có thể nhìn thấy phía bên phải của đoạn thẳng từ $p_i$ đến $p_j$ (hoặc tương đương, có thể nhìn thấy phía bên trái của đoạn từ $p_j$ đến $p_i$). Với điều đó trong đầu, ta chỉ cần tạo một nửa mặt phẳng cho mỗi đoạn thẳng $p_i p_{i+1}$ (hoặc $p_{i+1} p_i$ tùy thuộc vào hướng mà bạn chọn) và kiểm tra xem giao của toàn bộ tập hợp có rỗng hay không.

### Giao nửa mặt phẳng với tìm kiếm nhị phân { #half-plane-intersection-with-binary-search }

Một ứng dụng phổ biến khác là sử dụng giao nửa mặt phẳng như một công cụ để xác thực vị từ của một thủ tục tìm kiếm nhị phân. Đây là một ví dụ của bài toán như vậy, cũng được trình bày bởi Artem Vasilyev trong cùng bài giảng đã đề cập trước đó: Cho một đa giác **lồi** $P$, tìm chu vi lớn nhất có thể được nội tiếp bên trong nó.

Thay vì tìm một dạng nghiệm đóng nào đó, các công thức phiền phức hoặc các lời giải thuật toán khó hiểu, hãy thử tìm kiếm nhị phân trên đáp án. Lưu ý rằng, đối với một $r$ cố định, một đường tròn có bán kính $r$ chỉ có thể được nội tiếp bên trong $P$ nếu tồn tại một điểm bên trong $P$ có khoảng cách lớn hơn hoặc bằng $r$ đến tất cả các điểm của biên của $P$. Điều kiện này có thể được xác thực bằng cách "thu nhỏ" đa giác vào trong một khoảng cách $r$ và kiểm tra rằng đa giác vẫn không suy biến (hoặc chính nó là một điểm/đoạn). Thủ tục như vậy có thể được mô phỏng bằng cách lấy các nửa mặt phẳng của các cạnh đa giác theo thứ tự ngược chiều kim đồng hồ, tịnh tiến mỗi nửa một khoảng cách $r$ theo hướng của vùng mà chúng cho phép (tức là vuông góc với vectơ phương của nửa mặt phẳng), và kiểm tra xem giao có không rỗng hay không.

Rõ ràng, nếu ta có thể nội tiếp một đường tròn bán kính $r$, ta cũng có thể nội tiếp bất kỳ đường tròn nào khác có bán kính nhỏ hơn $r$. Vậy ta có thể thực hiện tìm kiếm nhị phân trên bán kính $r$ và xác thực mỗi bước sử dụng giao nửa mặt phẳng. Ngoài ra, lưu ý rằng các nửa mặt phẳng của một đa giác lồi đã được sắp xếp theo góc, nên bước sắp xếp có thể bị bỏ qua trong thuật toán. Như vậy ta thu được tổng độ phức tạp thời gian $O(NK)$, trong đó $N$ là số đỉnh của đa giác và $K$ là số lần lặp của tìm kiếm nhị phân (giá trị thực tế sẽ phụ thuộc vào phạm vi các đáp án có thể và độ chính xác mong muốn).

### Lập trình tuyến tính hai chiều { #two-dimensional-linear-programming }

Một ứng dụng nữa của giao nửa mặt phẳng là lập trình tuyến tính trong hai biến. Tất cả các ràng buộc tuyến tính cho hai biến có thể được biểu diễn dưới dạng $Ax + By + C \leq 0$ (toán tử so sánh bất đẳng thức có thể khác). Rõ ràng, đây chỉ là các nửa mặt phẳng, nên việc kiểm tra xem có tồn tại lời giải khả thi cho một tập hợp các ràng buộc tuyến tính có thể được thực hiện bằng giao nửa mặt phẳng. Ngoài ra, đối với một tập hợp các ràng buộc tuyến tính cho trước, có thể tính vùng các lời giải khả thi (tức là giao của các nửa mặt phẳng) rồi trả lời nhiều truy vấn tối đa hóa/tối thiểu hóa một hàm tuyến tính $f(x, y)$ nào đó chịu các ràng buộc trong $O(\log N)$ mỗi truy vấn bằng tìm kiếm nhị phân (rất giống với mẹo bao lồi).

Đáng nói rằng cũng tồn tại một thuật toán ngẫu nhiên khá đơn giản có thể kiểm tra xem một tập hợp các ràng buộc tuyến tính có lời giải khả thi hay không, và tối đa hóa/tối thiểu hóa một hàm tuyến tính nào đó chịu các ràng buộc cho trước. Thuật toán ngẫu nhiên này cũng được giải thích hay bởi Artem Vasilyev trong bài giảng đã đề cập trước đó. Dưới đây là một số tài nguyên bổ sung về nó, nếu người đọc quan tâm: [CG - Lecture 4, parts 4 and 5](https://youtu.be/5dfc355t2y4) và [blog của Petr Mitrichev (bao gồm lời giải cho bài toán khó nhất trong danh sách bài tập bên dưới)](https://petr-mitrichev.blogspot.com/2016/07/a-half-plane-week.html).

## Các bài tập { #practice-problems }

### Các bài toán kinh điển, ứng dụng trực tiếp { #classic-problems-direct-application }

* [Codechef - Animesh decides to settle down](https://www.codechef.com/problems/CHN02)
* [POJ - How I mathematician Wonder What You Are!](http://poj.org/problem?id=3130)
* [POJ - Rotating Scoreboard](http://poj.org/problem?id=3335)
* [POJ - Video Surveillance](http://poj.org/problem?id=1474)
* [POJ - Art Gallery](http://poj.org/problem?id=1279)
* [POJ - Uyuw's Concert](http://poj.org/problem?id=2451)

### Các bài toán khó hơn { #harder-problems }

* [POJ - Most Distant Point from the Sea - Medium](http://poj.org/problem?id=3525)
* [Baekjoon - Jeju's Island - Same as above but seemingly stronger test cases](https://www.acmicpc.net/problem/3903)
* [POJ - Feng Shui - Medium](http://poj.org/problem?id=3384)
* [POJ - Triathlon - Medium/hard](http://poj.org/problem?id=1755)
* [DMOJ - Arrow - Medium/hard](https://dmoj.ca/problem/ccoprep3p3)
* [POJ - Jungle Outpost - Hard](http://poj.org/problem?id=3968)
* [Codeforces - Jungle Outpost (alternative link, problem J) - Hard](https://codeforces.com/gym/101309/attachments?mobile=false)
* [Yandex - Asymmetry Value (need virtual contest to see, problem F) - Very Hard](https://contest.yandex.com/contest/2540/enter/)

### Các bài toán bổ sung { #additional-problems }

* 40th Petrozavodsk Programming Camp, Winter 2021 - Day 1: Jagiellonian U Contest, Grand Prix of Krakow - Problem B: (Almost) Fair Cake-Cutting. Tại thời điểm viết bài viết này, bài toán này là riêng tư và chỉ có thể truy cập bởi những người tham gia Programming Camp.

## Tài liệu tham khảo, thư mục và các nguồn khác { #references-bibliography-and-other-sources }

### Các nguồn chính { #main-sources }

* [New Algorithm for Half-plane Intersection and its Practical Value.](http://people.csail.mit.edu/zeyuan/publications.htm) Bài báo gốc của thuật toán.
* [Bài giảng Brazilian ICPC Summer School 2020 của Artem Vasilyev.](https://youtu.be/WKyZSitpm6M?t=6463) Bài giảng tuyệt vời về giao nửa mặt phẳng. Cũng bao gồm các chủ đề hình học khác.

### Các blog hay (tiếng Trung) { #good-blogs-chinese }

* [Fundamentals of Computational Geometry - Intersection of Half-planes.](https://zhuanlan.zhihu.com/p/83499723)
* [Detailed introduction to the half-plane intersection algorithm.](https://blog.csdn.net/qq_40861916/article/details/83541403)
* [Summary of Half-plane intersection problems.](https://blog.csdn.net/qq_40482358/article/details/87921815)
* [Sorting incremental method of half-plane intersection.](https://blog.csdn.net/u012061345/article/details/23872929)

### Thuật toán ngẫu nhiên { #randomized-algorithm }

* [Linear Programming and Half-Plane intersection - Parts 4 and 5.](https://youtu.be/5dfc355t2y4)
* [Blog của Petr Mitrichev: A half-plane week.](https://petr-mitrichev.blogspot.com/2016/07/a-half-plane-week.html)
