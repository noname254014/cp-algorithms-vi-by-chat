---
tags:
  - Original
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/halfplane-intersection.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Giao lộ nửa mặt phẳng

Trong bài này chúng ta sẽ thảo luận về vấn đề tính giao của một tập hợp các nửa mặt phẳng. Một giao điểm như vậy có thể được biểu diễn một cách thuận tiện dưới dạng một vùng/đa giác lồi, trong đó mọi điểm bên trong nó cũng nằm bên trong tất cả các nửa mặt phẳng và chính đa giác này mà chúng ta đang cố gắng tìm hoặc xây dựng. Chúng tôi đưa ra một số trực giác ban đầu cho vấn đề, mô tả cách tiếp cận $O(N \log N)$ được gọi là thuật toán Sắp xếp và Tăng dần và đưa ra một số ứng dụng mẫu của kỹ thuật này.

Người đọc đặc biệt nên làm quen với các phép toán và nguyên hàm hình học cơ bản (điểm, vectơ, giao điểm của các đường thẳng). Ngoài ra, kiến ​​thức về [Convex Hulls](../geometry/convex-hull.md) hoặc [Convex Hull Trick](../geometry/convex_hull_trick.md) có thể giúp hiểu rõ hơn các khái niệm trong bài viết này, nhưng chúng không phải là điều kiện tiên quyết.

## Làm rõ và định nghĩa ban đầu

Đối với toàn bộ bài viết, chúng tôi sẽ đưa ra một số giả định (trừ khi có quy định khác):

1. Chúng ta định nghĩa $N$ là số lượng nửa mặt phẳng trong tập hợp đã cho.
2. Chúng ta sẽ biểu diễn đường thẳng và nửa mặt phẳng bằng một điểm và một vectơ (điểm bất kỳ nằm trên đường thẳng đã cho và vectơ chỉ phương của đường thẳng). Trong trường hợp nửa mặt phẳng, chúng ta giả sử rằng mỗi nửa mặt phẳng cho phép vùng ở phía bên trái của vectơ chỉ phương của nó. Ngoài ra, chúng ta định nghĩa góc của nửa mặt phẳng là góc cực của vectơ chỉ phương của nó. Xem hình ảnh dưới đây ví dụ.
3. Chúng ta sẽ giả sử rằng giao điểm thu được luôn bị chặn hoặc trống. Nếu chúng ta cần xử lý trường hợp không giới hạn, chúng ta có thể chỉ cần thêm 4 nửa mặt phẳng để xác định một hộp giới hạn đủ lớn. 
4. Để đơn giản, chúng ta giả sử rằng không có nửa mặt phẳng song song nào trong tập hợp đã cho. Ở cuối bài viết, chúng ta sẽ thảo luận về cách giải quyết những trường hợp như vậy.

![](halfplanes_rep.png)

Nửa mặt phẳng $y \geq 2x - 2$ có thể được biểu diễn dưới dạng điểm $P = (1, 0)$ với vectơ chỉ hướng $PQ = Q - P = (1, 2)$

## Cách tiếp cận bạo lực - $O(N^3)$ {data-toc-label="Phương pháp tiếp cận bạo lực - O(N^3)"}

Một trong những giải pháp đơn giản và rõ ràng nhất là tính giao điểm của các đường thẳng của tất cả các cặp nửa mặt phẳng và đối với mỗi điểm, hãy kiểm tra xem nó có nằm trong tất cả các nửa mặt phẳng còn lại hay không. Vì có các điểm giao nhau $O(N^2)$ và đối với mỗi điểm trong số đó chúng ta phải kiểm tra các nửa mặt phẳng $O(N)$, nên tổng độ phức tạp về thời gian là $O(N^3)$. Vùng thực tế của giao điểm sau đó có thể được xây dựng lại bằng cách sử dụng thuật toán Convex Hull trên tập hợp các điểm giao nhau được bao gồm trong tất cả các nửa mặt phẳng.

Khá dễ hiểu tại sao điều này lại hiệu quả: các đỉnh của đa giác lồi thu được đều là giao điểm của các nửa đường thẳng, và mỗi đỉnh đó rõ ràng là một phần của tất cả các nửa mặt phẳng. Ưu điểm chính của phương pháp này là dễ hiểu, dễ nhớ và viết mã nhanh chóng nếu bạn chỉ cần kiểm tra xem giao lộ có trống hay không. Tuy nhiên, nó cực kỳ chậm và không phù hợp với hầu hết các vấn đề, vì vậy chúng ta cần thứ gì đó nhanh hơn.

## Phương pháp tiếp cận gia tăng - $O(N^2)$ {data-toc-label="Phương pháp tiếp cận gia tăng - O(N^2)"}

Một cách tiếp cận khá đơn giản khác là xây dựng từng bước giao điểm của các nửa mặt phẳng. Phương pháp này về cơ bản tương đương với việc cắt một đa giác lồi theo một đường $N$ lần và loại bỏ các nửa mặt phẳng dư thừa ở mỗi bước. Để làm điều này, chúng ta có thể biểu diễn đa giác lồi dưới dạng danh sách các đoạn thẳng và để cắt nó bằng một nửa mặt phẳng, chúng ta chỉ cần tìm các điểm giao nhau của các đoạn với đường nửa mặt phẳng (sẽ chỉ có hai điểm giao nhau nếu đường thẳng cắt đa giác một cách chính xác) và thay thế tất cả các đoạn thẳng ở giữa bằng đoạn mới tương ứng với nửa mặt phẳng. Vì thủ tục như vậy có thể được thực hiện trong thời gian tuyến tính, chúng ta có thể chỉ cần bắt đầu với một hộp giới hạn lớn và cắt nó xuống theo từng nửa mặt phẳng, thu được tổng độ phức tạp về thời gian là $O(N^2)$.

Phương pháp này là một bước tiến lớn theo đúng hướng, nhưng sẽ thật lãng phí khi phải lặp lại $O(N)$ nửa mặt phẳng ở mỗi bước. Tiếp theo, chúng ta sẽ thấy rằng bằng cách thực hiện một số quan sát thông minh, các ý tưởng đằng sau cách tiếp cận gia tăng này có thể được tái sử dụng để tạo ra thuật toán $O(N \log N)$.

## Thuật toán sắp xếp và tăng dần - $O(N \log N)$ {data-toc-label="Thuật toán sắp xếp và tăng dần - O(N log N)"}

Nguồn tài liệu chính xác đầu tiên của thuật toán này mà chúng tôi có thể tìm thấy là luận án của Zeyuan Zhu cho Cuộc thi tuyển chọn đội Trung Quốc có tiêu đề [New Algorithm for Half-plane Intersection and its Practical Value](http://people.csail.mit.edu/zeyuan/publications.htm), từ năm 2006. Cách tiếp cận mà chúng tôi sẽ mô tả tiếp theo dựa trên cùng một thuật toán này, nhưng thay vì tính toán hai giao điểm riêng biệt cho nửa dưới và nửa trên của giao lộ, chúng tôi sẽ xây dựng tất cả cùng một lúc trong một lượt bằng deque (hàng đợi hai đầu).

Bản thân thuật toán, như tên gọi có thể bị hỏng, lợi dụng thực tế là vùng kết quả từ giao điểm của các nửa mặt phẳng là lồi và do đó nó sẽ bao gồm một số đoạn của nửa mặt phẳng được sắp xếp theo các góc của chúng. Điều này dẫn đến một quan sát quan trọng: nếu chúng ta giao nhau dần dần các nửa mặt phẳng theo thứ tự sắp xếp theo góc (như chúng sẽ xuất hiện trong hình dạng cuối cùng, kết quả của giao điểm) và lưu chúng trong một hàng đợi hai đầu, thì chúng ta sẽ chỉ cần loại bỏ các nửa mặt phẳng khỏi mặt trước và mặt sau của deque.

Để hình dung rõ hơn thực tế này, giả sử chúng ta đang thực hiện cách tiếp cận tăng dần được mô tả trước đây trên một tập hợp các nửa mặt phẳng được sắp xếp theo góc (trong trường hợp này, chúng ta giả sử chúng được sắp xếp từ $-\pi$ đến $\pi$) và giả sử rằng chúng ta sắp bắt đầu một số bước $k$' tùy ý. Điều này có nghĩa là chúng ta đã xây dựng giao điểm của nửa mặt phẳng $k-1$ đầu tiên. Bây giờ, vì các nửa mặt phẳng được sắp xếp theo góc, bất kể nửa mặt phẳng thứ $k$' là gì, chúng ta có thể chắc chắn rằng nó sẽ tạo thành một góc lồi với nửa mặt phẳng thứ $(K-1)$'. Vì lý do đó, một số điều có thể xảy ra:

1. Một số (có thể không có) nửa mặt phẳng ở phía sau giao lộ có thể trở thành *dư thừa*. Trong trường hợp này, chúng ta cần bật những nửa mặt phẳng giờ đã vô dụng này ra khỏi mặt sau của deque. 
2. Một số (có thể không có) nửa mặt phẳng ở phía trước có thể trở thành *dư thừa*. Tương tự như trường hợp 1, chúng ta chỉ cần bật chúng từ phía trước deque.
3. Nút giao có thể trống (sau khi xử lý trường hợp 1 và/hoặc 2). Trong trường hợp này, chúng tôi chỉ báo cáo giao điểm trống và kết thúc thuật toán.

*Chúng ta nói nửa mặt phẳng là "dư thừa" nếu nó không đóng góp gì vào giao điểm. Nửa mặt phẳng như vậy có thể được loại bỏ và giao điểm thu được sẽ không thay đổi chút nào.*

Đây là một ví dụ nhỏ có minh họa:

Đặt $H = \{ A, B, C, D, E \}$ là tập hợp các nửa mặt phẳng hiện có trong giao điểm. Ngoài ra, đặt $P = \{ p, q, r, s \}$ là tập hợp giao điểm của các nửa mặt phẳng liền kề trong H. Bây giờ, giả sử chúng ta muốn giao nó với nửa mặt phẳng $F$, như trong hình minh họa bên dưới:

![](halfplanes_hp1.png)

Lưu ý nửa mặt phẳng $F$ làm cho $A$ và $E$ dư thừa ở giao lộ. Vì vậy, chúng tôi lần lượt xóa cả $A$ và $E$ khỏi mặt trước và mặt sau của giao lộ và thêm $F$ vào cuối. Và cuối cùng chúng ta cũng có được giao lộ mới $H = \{ B, C, D, F\}$ với $P = \{ q, r, t, u \}$.

![](halfplanes_hp2.png)

Với tất cả những điều này, chúng ta có hầu hết mọi thứ cần thiết để thực sự triển khai thuật toán, nhưng chúng ta vẫn cần nói về một số trường hợp đặc biệt. Ở đầu bài viết, chúng tôi đã nói rằng chúng tôi sẽ thêm một hộp giới hạn để xử lý các trường hợp giao điểm có thể không bị giới hạn, do đó, trường hợp phức tạp duy nhất mà chúng tôi thực sự cần xử lý là các nửa mặt phẳng song song. Chúng ta có thể có hai trường hợp con: hai nửa mặt phẳng có thể song song cùng chiều hoặc ngược chiều. Sở dĩ trường hợp này cần phải xử lý riêng là vì chúng ta sẽ cần tính giao điểm của các đường nửa mặt phẳng để có thể kiểm tra xem nửa mặt phẳng có dư thừa hay không và hai đường thẳng song song không có điểm giao nhau nên chúng ta cần một cách đặc biệt để xử lý chúng.

Đối với trường hợp các nửa mặt phẳng song song có hướng ngược nhau: Lưu ý rằng, vì chúng ta đang thêm hộp giới hạn để xử lý trường hợp không bị chặn, nên điều này cũng giải quyết trường hợp chúng ta có hai nửa mặt phẳng song song liền kề có hướng ngược nhau sau khi sắp xếp, vì sẽ phải có ít nhất một trong các nửa mặt phẳng hộp giới hạn ở giữa hai nửa mặt phẳng này (hãy nhớ rằng chúng được sắp xếp theo góc).

* Tuy nhiên, có thể là sau khi loại bỏ một số nửa mặt phẳng ở phía sau deque, hai nửa mặt phẳng song song có hướng ngược nhau sẽ kết hợp với nhau. Trường hợp này chỉ xảy ra, cụ thể là khi hai nửa mặt phẳng này tạo thành một giao điểm trống, vì nửa mặt phẳng cuối cùng này sẽ khiến mọi thứ bị xóa khỏi deque. Để tránh vấn đề này, chúng ta phải kiểm tra thủ công các nửa mặt phẳng song song và nếu chúng có hướng ngược nhau, chúng ta chỉ cần dừng thuật toán ngay lập tức và trả về một giao điểm trống.


Vì vậy, trường hợp duy nhất chúng ta thực sự cần xử lý là có nhiều nửa mặt phẳng có cùng một góc, và hóa ra trường hợp này khá dễ xử lý: chúng ta chỉ giữ nửa mặt phẳng ngoài cùng bên trái và xóa phần còn lại, vì dù sao chúng cũng sẽ hoàn toàn dư thừa.
Tóm lại, thuật toán đầy đủ sẽ trông như sau:

1. Chúng ta bắt đầu bằng cách sắp xếp tập hợp các nửa mặt phẳng theo góc, mất thời gian $O(N \log N)$.
2. Chúng ta sẽ lặp lại tập hợp các nửa mặt phẳng và với mỗi nửa mặt phẳng, chúng ta sẽ thực hiện quy trình tăng dần, xuất hiện từ phía trước và phía sau của hàng đợi hai đầu nếu cần. Việc này sẽ mất tổng thời gian tuyến tính vì mỗi nửa mặt phẳng chỉ có thể được thêm hoặc bớt một lần.
3. Cuối cùng, có thể thu được đa giác lồi từ giao điểm một cách đơn giản bằng cách tính điểm giao nhau của các nửa mặt phẳng liền kề trong deque ở cuối quy trình. Điều này cũng sẽ mất thời gian tuyến tính. Cũng có thể lưu trữ các điểm như vậy trong bước 2 và bỏ qua hoàn toàn bước này, nhưng chúng tôi tin rằng việc tính toán chúng một cách nhanh chóng sẽ dễ dàng hơn một chút (về mặt triển khai).

Tổng cộng, chúng tôi đã đạt được độ phức tạp về thời gian là $O(N \log N)$. Vì việc sắp xếp rõ ràng là nút cổ chai nên thuật toán có thể được thực hiện để chạy trong thời gian tuyến tính trong trường hợp đặc biệt khi chúng ta có các nửa mặt phẳng được sắp xếp trước theo các góc của chúng (một ví dụ về trường hợp như vậy là thu được các nửa mặt phẳng xác định một đa giác lồi).

### Thực hiện trực tiếp

Đây là một mẫu, cách triển khai trực tiếp thuật toán, kèm theo các nhận xét giải thích hầu hết các phần:

Cấu trúc điểm/vectơ và nửa mặt phẳng đơn giản:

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


### Thảo luận triển khai

Điều đặc biệt cần lưu ý là, trong trường hợp có nhiều nửa mặt phẳng cắt nhau tại cùng một điểm thì thuật toán này có thể trả về các điểm liền kề lặp lại trong đa giác cuối cùng. Tuy nhiên, điều này sẽ không có bất kỳ tác động nào đến việc đánh giá chính xác liệu giao lộ có trống hay không và nó cũng không ảnh hưởng đến khu vực đa giác. Bạn có thể muốn loại bỏ những bản sao này tùy thuộc vào nhiệm vụ bạn cần làm sau đó. Bạn có thể thực hiện việc này rất dễ dàng với std::unique. Chúng tôi muốn giữ lại các điểm lặp lại trong quá trình thực hiện thuật toán để có thể tính toán chính xác các giao điểm có diện tích bằng 0 (ví dụ: các giao điểm bao gồm một điểm, đường hoặc đoạn thẳng). Tôi khuyến khích người đọc thử nghiệm một số trường hợp thủ công nhỏ trong đó giao điểm dẫn đến một điểm hoặc đường duy nhất.

Một điều nữa cần được nói đến là phải làm gì nếu chúng ta được cho nửa mặt phẳng dưới dạng ràng buộc tuyến tính (ví dụ: $ax + by + c \leq 0$). Trong trường hợp như vậy, có hai lựa chọn. Bạn có thể triển khai thuật toán với các sửa đổi tương ứng để làm việc với cách biểu diễn đó (về cơ bản là tạo cấu trúc nửa mặt phẳng của riêng bạn, khá đơn giản nếu bạn quen với thủ thuật bao lồi) hoặc bạn có thể chuyển đổi các đường thành biểu diễn mà chúng tôi đã sử dụng trong bài viết này bằng cách lấy 2 điểm bất kỳ của mỗi dòng. Nói chung, bạn nên làm việc với cách trình bày mà bạn đưa ra trong bài toán để tránh các vấn đề bổ sung về độ chính xác.

## Vấn đề, nhiệm vụ và ứng dụng

Nhiều bài toán có thể giải bằng phép giao nửa mặt phẳng cũng có thể được giải mà không cần nó, nhưng (thường) bằng các cách tiếp cận phức tạp hơn hoặc không phổ biến hơn. Nói chung, giao điểm nửa mặt phẳng có thể xuất hiện khi giải quyết các vấn đề liên quan đến đa giác (chủ yếu là lồi), khả năng hiển thị trong mặt phẳng và lập trình tuyến tính hai chiều. Dưới đây là một số nhiệm vụ mẫu có thể được giải quyết bằng kỹ thuật này:

### Giao điểm đa giác lồi

Một trong những ứng dụng cổ điển của giao tuyến nửa mặt phẳng: Cho đa giác $N$, tính vùng nằm bên trong tất cả các đa giác.

Vì giao điểm của một tập hợp các nửa mặt phẳng là một đa giác lồi nên chúng ta cũng có thể biểu diễn một đa giác lồi dưới dạng một tập hợp các nửa mặt phẳng (mỗi cạnh của đa giác là một đoạn của nửa mặt phẳng). Tạo các nửa mặt phẳng này cho mọi đa giác và tính giao điểm của toàn bộ tập hợp. Tổng độ phức tạp về thời gian là $O(S \log S)$, trong đó S là tổng số cạnh của tất cả các đa giác. Về mặt lý thuyết, vấn đề cũng có thể được giải quyết trong $O(S \log N)$ bằng cách hợp nhất các bộ nửa mặt phẳng $N$ bằng cách sử dụng một đống và sau đó chạy thuật toán mà không cần bước sắp xếp, nhưng giải pháp như vậy có hệ số hằng số kém hơn nhiều so với việc sắp xếp đơn giản và chỉ mang lại mức tăng tốc độ nhỏ cho $N$ rất nhỏ.

### Tầm nhìn trên máy bay

Các bài toán yêu cầu nội dung nào đó trong số các dòng "xác định xem một số đoạn thẳng có nhìn thấy được từ một số điểm trong mặt phẳng hay không" thường có thể được hình thành dưới dạng các bài toán giao nhau nửa mặt phẳng. Ví dụ, hãy thực hiện nhiệm vụ sau: Cho một số đa giác đơn giản (không nhất thiết phải lồi), hãy xác định xem có điểm nào bên trong đa giác sao cho có thể quan sát được toàn bộ đường bao của đa giác từ điểm đó hay không. Điều này còn được gọi là tìm [kernel of a polygon](https://en.wikipedia.org/wiki/Star-shaped_polygon) và có thể được giải quyết bằng giao điểm nửa mặt phẳng đơn giản, lấy mỗi cạnh của đa giác làm nửa mặt phẳng và sau đó tính toán giao điểm của nó.

Đây là một vấn đề liên quan, thú vị hơn đã được Artem Vasilyev trình bày trong một trong những [Brazilian ICPC Summer School lectures](https://youtu.be/WKyZSitpm6M?t=6463) của anh ấy: 
Cho một tập hợp $p$ gồm các điểm $p_1, p_2\ \dots \ p_n$ trên mặt phẳng, hãy xác định xem có điểm nào $q$ mà bạn có thể đứng tại đó để có thể nhìn thấy tất cả các điểm của $p$ từ trái sang phải theo thứ tự tăng dần của chỉ số của chúng hay không.

Vấn đề như vậy có thể được giải quyết bằng cách nhận thấy rằng việc có thể nhìn thấy một số điểm $p_i$ ở bên trái của $p_j$ cũng giống như việc có thể nhìn thấy phía bên phải của đoạn thẳng từ $p_i$ đến $p_j$ (hoặc tương đương, có thể nhìn thấy phía bên trái của đoạn thẳng từ $p_j$ đến $p_i$). Với ý nghĩ đó, chúng ta có thể chỉ cần tạo một nửa mặt phẳng cho mỗi đoạn thẳng $p_i p_{i+1}$ (hoặc $p_{i+1} p_i$ tùy theo hướng bạn chọn) và kiểm tra xem giao điểm của toàn bộ tập hợp có trống hay không.

### Giao điểm nửa mặt phẳng với tìm kiếm nhị phân

Một ứng dụng phổ biến khác là sử dụng giao điểm nửa mặt phẳng làm công cụ để xác thực vị từ của thủ tục tìm kiếm nhị phân. Đây là một ví dụ về một bài toán như vậy, cũng được Artem Vasilyev trình bày trong cùng bài giảng đã được đề cập trước đó: Cho một đa giác **lồi** $P$, hãy tìm chu vi lớn nhất có thể nội tiếp được bên trong nó.

Thay vì tìm kiếm một số loại giải pháp dạng đóng, các công thức khó chịu hoặc các giải pháp thuật toán khó hiểu, thay vào đó, hãy thử tìm kiếm nhị phân trên câu trả lời. Lưu ý rằng, đối với một số $r$ cố định, một đường tròn có bán kính $r$ chỉ có thể nội tiếp bên trong $P$ nếu tồn tại một số điểm bên trong $P$ có khoảng cách lớn hơn hoặc bằng $r$ tới tất cả các điểm trên biên của $P$. Điều kiện này có thể được xác thực bằng cách "thu nhỏ" đa giác vào trong một khoảng $r$ và kiểm tra xem đa giác có duy trì không suy biến hay không (hoặc chính nó là một điểm/đoạn). Quy trình như vậy có thể được mô phỏng bằng cách lấy các nửa mặt phẳng của các cạnh đa giác theo thứ tự ngược chiều kim đồng hồ, dịch mỗi nửa mặt phẳng theo khoảng cách $r$ theo hướng của vùng mà chúng cho phép (nghĩa là trực giao với vectơ chỉ hướng của nửa mặt phẳng) và kiểm tra xem giao điểm có trống không.

Rõ ràng, nếu chúng ta có thể nội tiếp một đường tròn bán kính $r$, thì chúng ta cũng có thể nội tiếp bất kỳ đường tròn bán kính nào khác nhỏ hơn $r$. Vì vậy, chúng ta có thể thực hiện tìm kiếm nhị phân trên bán kính $r$ và xác thực từng bước bằng cách sử dụng giao điểm nửa mặt phẳng. Ngoài ra, hãy lưu ý rằng các nửa mặt phẳng của đa giác lồi đã được sắp xếp theo góc, do đó bước sắp xếp có thể được bỏ qua trong thuật toán. Do đó, chúng ta thu được tổng độ phức tạp về thời gian là $O(NK)$, trong đó $N$ là số đỉnh đa giác và $K$ là số lần lặp của tìm kiếm nhị phân (giá trị thực tế sẽ phụ thuộc vào phạm vi các câu trả lời có thể có và độ chính xác mong muốn).

### Lập trình tuyến tính hai chiều

Một ứng dụng nữa của giao tuyến nửa mặt phẳng là quy hoạch tuyến tính theo hai biến. Tất cả các ràng buộc tuyến tính cho hai biến có thể được biểu diễn dưới dạng $Ax + By + C \leq 0$ (bộ so sánh bất đẳng thức có thể khác nhau). Rõ ràng, đây chỉ là các nửa mặt phẳng, vì vậy việc kiểm tra xem có tồn tại giải pháp khả thi nào cho một tập hợp các ràng buộc tuyến tính hay không bằng giao điểm nửa mặt phẳng. Ngoài ra, đối với một tập hợp các ràng buộc tuyến tính nhất định, có thể tính toán vùng của các giải pháp khả thi (tức là giao điểm của các nửa mặt phẳng) và sau đó trả lời nhiều truy vấn tối đa hóa/tối thiểu hóa một số hàm tuyến tính $f(x, y)$ tuân theo các ràng buộc trong $O(\log N)$ cho mỗi truy vấn bằng cách sử dụng tìm kiếm nhị phân (rất giống với thủ thuật bao lồi).

Điều đáng nói là cũng tồn tại một thuật toán ngẫu nhiên khá đơn giản có thể kiểm tra xem một tập hợp các ràng buộc tuyến tính có nghiệm khả thi hay không và cực đại hóa/cực tiểu hóa một số hàm tuyến tính tuân theo các ràng buộc đã cho. Thuật toán ngẫu nhiên này cũng đã được Artem Vasilyev giải thích rất hay trong bài giảng đã đề cập trước đó. Dưới đây là một số tài nguyên bổ sung về nó, nếu người đọc quan tâm: [CG - Lecture 4, parts 4 and 5](https://youtu.be/5dfc355t2y4) và [Petr Mitrichev's blog (which includes the solution to the hardest problem in the practice problems list below)](https://petr-mitrichev.blogspot.com/2016/07/a-half-plane-week.html).

## Vấn đề thực hành

### Những bài toán kinh điển, ứng dụng trực tiếp

* [Codechef - Animesh decides to settle down](https://www.codechef.com/problems/CHN02)
* [POJ - How I mathematician Wonder What You Are!](http://poj.org/problem?id=3130)
* [POJ - Rotating Scoreboard](http://poj.org/problem?id=3335)
* [POJ - Video Surveillance](http://poj.org/problem?id=1474)
* [POJ - Art Gallery](http://poj.org/problem?id=1279)
* [POJ - Uyuw's Concert](http://poj.org/problem?id=2451)

### Những vấn đề khó khăn hơn

* [POJ - Most Distant Point from the Sea - Medium](http://poj.org/problem?id=3525)
* [Baekjoon - Jeju's Island - Same as above but seemingly stronger test cases](https://www.acmicpc.net/problem/3903)
* [POJ - Feng Shui - Medium](http://poj.org/problem?id=3384)
* [POJ - Triathlon - Medium/hard](http://poj.org/problem?id=1755)
* [DMOJ - Arrow - Medium/hard](https://dmoj.ca/problem/ccoprep3p3)
* [POJ - Jungle Outpost - Hard](http://poj.org/problem?id=3968)
* [Codeforces - Jungle Outpost (alternative link, problem J) - Hard](https://codeforces.com/gym/101309/attachments?mobile=false) 
* [Yandex - Asymmetry Value (need virtual contest to see, problem F) - Very Hard](https://contest.yandex.com/contest/2540/enter/)

### Các vấn đề khác

* Trại lập trình Petrozavodsk lần thứ 40, Mùa đông năm 2021 - Ngày 1: Cuộc thi Jagiellonian U, Grand Prix of Krakow - Vấn đề B: (Gần như) Cắt bánh đẹp. Tại thời điểm viết bài, vấn đề này là riêng tư và chỉ những người tham gia Trại lập trình mới có thể truy cập được.

## Tài liệu tham khảo, thư mục và các nguồn khác

### Nguồn chính

* [New Algorithm for Half-plane Intersection and its Practical Value.](http://people.csail.mit.edu/zeyuan/publications.htm) Bài viết gốc của thuật toán.
* [Artem Vasilyev's Brazilian ICPC Summer School 2020 lecture.](https://youtu.be/WKyZSitpm6M?t=6463) Bài giảng hay về giao tuyến nửa mặt phẳng. Cũng bao gồm các chủ đề hình học khác.

### Blog hay (tiếng Trung)

* [Fundamentals of Computational Geometry - Intersection of Half-planes.](https://zhuanlan.zhihu.com/p/83499723)
* [Detailed introduction to the half-plane intersection algorithm.](https://blog.csdn.net/qq_40861916/article/details/83541403)
* [Summary of Half-plane intersection problems.](https://blog.csdn.net/qq_40482358/article/details/87921815)
* [Sorting incremental method of half-plane intersection.](https://blog.csdn.net/u012061345/article/details/23872929)

### Thuật toán ngẫu nhiên

* [Linear Programming and Half-Plane intersection - Parts 4 and 5.](https://youtu.be/5dfc355t2y4)
* [Petr Mitrichev's Blog: A half-plane week.](https://petr-mitrichev.blogspot.com/2016/07/a-half-plane-week.html)
