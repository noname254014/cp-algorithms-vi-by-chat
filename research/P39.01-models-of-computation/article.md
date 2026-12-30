# Mô hình tính toán và cách đo chi phí thuật toán

**P39.01** · Bài tổng hợp kiến thức đã biết, không đề xuất thuật toán mới.
**Trạng thái:** bản nháp do AI (Claude) soạn; mã mẫu đã chạy kiểm thử; **chưa được người hay AI độc lập phản biện**.

## Tóm tắt

Phát biểu "sắp xếp cần $\Omega(n \log n)$" chỉ đúng khi đã nói rõ máy được phép làm gì và cái gì bị tính phí. Bài này tổng hợp các mô hình hay gặp: RAM, word-RAM, so sánh, pointer machine, cell-probe, bộ nhớ ngoài (I/O) và song song theo công việc–độ sâu. Với mỗi mô hình, bài nêu bộ nhớ, thao tác được phép, chi phí và một kết quả tiêu biểu. Bài chứng minh ngắn bốn điều: cận tìm kiếm và sắp xếp bằng so sánh, việc cận dưới cell-probe áp dụng được cho word-RAM, thuật toán tổng tập con bằng bitset, và cận của bộ lập lịch tham lam. Kết luận chính: chỉ ghép cận trên với cận dưới khi chúng cùng mô hình, hoặc khi có lập luận chuyển mô hình. Giới hạn: bài không bao quát mô hình lượng tử, luồng, trực tuyến, phân tán và giao tiếp; các định lý khó được viện dẫn chứ không chứng minh lại, và nhiều nguồn mới được đối chiếu ở mức tóm tắt.

## 1. Vấn đề: $O(n \log n)$ theo thước đo nào?

Cho $n$ số nguyên trong $[0, U)$. Cả hai phát biểu sau đều đúng:

- Mọi thuật toán sắp xếp **dựa trên so sánh** cần $\Omega(n \log n)$ phép so sánh trong trường hợp xấu nhất.
- Sắp xếp đếm (counting sort) chạy trong $O(n + U)$ phép toán, tức $O(n)$ khi $U = O(n)$.

Không có mâu thuẫn. Counting sort dùng giá trị khóa làm chỉ số mảng, một thao tác mà mô hình so sánh không có. Vì vậy một cận độ phức tạp luôn gắn với ba thứ: **bài toán**, **mô hình tính toán** và **kiểu phân tích** (xấu nhất, kỳ vọng hay khấu hao).

## 2. Câu hỏi của bài

- **RQ1.** Mỗi mô hình cho phép thao tác gì và tính phí cái gì?
- **RQ2.** Khi nào cận dưới ở mô hình này áp dụng được cho mô hình khác?
- **RQ3.** Gặp một bài toán cụ thể, nên phân tích trong mô hình nào?

Phương pháp: tìm kiếm có mục tiêu trên web ngày 2026-12-30 cho từng mô hình, ưu tiên công trình gốc. Đây không phải tổng quan hệ thống. Tiêu chí chọn nguồn và mức xác minh nằm trong `literature/`.

## 3. Một mô hình gồm những gì

Một mô hình tính toán cần nêu:

1. **Bộ nhớ:** tổ chức thế nào, mỗi ô chứa được gì.
2. **Thao tác:** thuật toán được đọc, ghi và tính gì.
3. **Chi phí:** mỗi thao tác bị tính bao nhiêu.

Với thuật toán $A$ và đầu vào $x$, gọi $\mathrm{cost}_A(x)$ là tổng chi phí khi chạy. Thời gian trong trường hợp xấu nhất là $T(n) = \max_{|x| = n} \mathrm{cost}_A(x)$. Phải nói rõ $|x|$ đếm cái gì: số phần tử, hay số bit để mã hóa $x$.

| Ký hiệu | Nghĩa |
|---|---|
| $n$ | số phần tử (bản ghi) của đầu vào |
| $w$ | số bit của một từ hoặc ô nhớ |
| $M, B$ | dung lượng bộ nhớ trong và kích thước khối, đếm theo bản ghi |
| $p$ | số bộ xử lý |
| $T_1, T_\infty, T_p$ | công việc, độ sâu, thời gian với $p$ bộ xử lý |
| $\lg$ | logarit cơ số 2 |

## 4. RAM và cái bẫy "mỗi phép tính giá 1"

RAM (random access machine) có bộ nhớ là dãy ô đánh địa chỉ; đọc ghi ô bất kỳ là một lệnh. Cook và Reckhow (1973) tính giá mỗi lệnh qua một hàm $l(\cdot)$ của độ lớn số được xử lý [cook1973]. Hai lựa chọn tự nhiên:

- **Chi phí đơn vị:** $l \equiv 1$, mọi lệnh giá như nhau.
- **Chi phí logarit:** $l(x)$ cỡ số bit của $x$.

Chi phí đơn vị cộng với số nguyên không giới hạn cho ra kết luận phi thực tế. Đặt $x \gets 2$ rồi lặp $k$ lần $x \gets x \cdot x$. Theo quy nạp, sau $k$ bước $x = 2^{2^k}$, cần $2^k + 1$ bit. Mô hình đơn vị tính $k$ bước, trong khi chỉ ghi kết quả ra đã cần cỡ $2^k$ bit.

Ví dụ quen thuộc hơn là số Fibonacci. $F_n$ có $\Theta(n)$ bit (khoảng $0{,}694\,n$ bit). Tính $F_n$ bằng $n$ phép cộng số lớn tốn $\sum_{i \le n} \Theta(i) = \Theta(n^2)$ phép toán trên bit, không phải $O(n)$.

Cách sửa phổ biến là giới hạn kích thước ô nhớ. Đó là word-RAM.

## 5. Word-RAM

Bộ nhớ gồm các từ $w$ bit, với giả thiết $w \ge \lg n$ để một chỉ số nằm vừa một từ. Cộng, trừ, so sánh, phép toán bit, dịch bit và truy cập gián tiếp tốn $O(1)$. Nhân và chia có được tính $O(1)$ hay không tùy biến thể, nên cần nói rõ.

Đây là mô hình gần với C++ nhất. Nó cho phép **song song theo bit**: một lệnh xử lý $w$ giá trị 0/1 cùng lúc.

### 5.1. Ví dụ: tổng tập con bằng bitset

**Bài toán.** Cho các số nguyên không âm $a_1, \dots, a_n$ và cận $C$. Với mỗi $s \in [0, C]$, có tập con nào có tổng bằng $s$ không?

Quy hoạch động thông thường cập nhật từng ô: $O(nC)$ phép toán. Trong word-RAM, gói $C + 1$ bit vào các từ và cập nhật cả dãy:

$$B \gets B \lor (B \ll a_i).$$

**Ví dụ tính tay** với $C = 15$ và các số $3, 5, 7$:

| Sau khi xét | Các $s$ có $B[s] = 1$ |
|---|---|
| (khởi tạo) | 0 |
| 3 | 0, 3 |
| 5 | 0, 3, 5, 8 |
| 7 | 0, 3, 5, 7, 8, 10, 12, 15 |

**Cài đặt** (`src/subset_sum.hpp`):

```cpp
#pragma once
#include <bitset>
#include <cassert>
#include <cstddef>
#include <vector>

// Trả về bitset B với B[s] = 1 khi và chỉ khi có một tập con của items có tổng s,
// với mọi 0 <= s <= MaxSum. Điều kiện trước: mọi phần tử không âm.
// Chi phí trong mô hình word-RAM (từ w bit): mỗi phần tử tốn O(MaxSum / w + 1)
// phép toán trên từ, tổng O(n * (MaxSum / w + 1)).
template <std::size_t MaxSum>
std::bitset<MaxSum + 1> reachable_sums(const std::vector<int>& items) {
    std::bitset<MaxSum + 1> can;
    can[0] = true;
    for (int a : items) {
        assert(a >= 0);
        if (static_cast<std::size_t>(a) <= MaxSum) can |= can << a;
    }
    return can;
}
```

**Tính đúng.** Bất biến: sau khi xét $i$ phần tử đầu, $B[s] = 1$ khi và chỉ khi có tập con của $i$ phần tử đầu có tổng $s$, với mọi $0 \le s \le C$.

- Cơ sở $i = 0$: chỉ tập rỗng, tổng 0.
- Bước: một tập con của $i$ phần tử đầu hoặc không chứa $a_i$ (khi đó $B[s]$ cũ bằng 1), hoặc chứa $a_i$ (khi đó $s \ge a_i$ và $B[s - a_i]$ cũ bằng 1, tức bit $s$ của $B \ll a_i$ bằng 1).
- Các bit bị đẩy quá $C$ được bỏ đi. Vì mọi $a_i \ge 0$, một tổng đã vượt $C$ không thể quay lại dưới $C$. $\square$

**Chi phí.** Mỗi phần tử tốn $O(C/w + 1)$ phép toán trên từ, tổng $O(n(C/w + 1))$, bộ nhớ $O(C/w + 1)$ từ. Điều này giả sử `std::bitset` được lưu thành mảng từ máy, như trong các thư viện phổ biến; chuẩn C++ không cam kết độ phức tạp.

Thuật toán vẫn là **giả đa thức**: $C$ được mã hóa bằng $\lg C$ bit, nên $O(nC/w)$ vẫn có thể là hàm mũ theo độ dài đầu vào.

### 5.2. Sắp xếp số nguyên

Andersson, Hagerup, Nilsson và Raman chỉ ra rằng word-RAM sắp được $n$ số nguyên $w$ bit trong $O(n \log\log n)$ thời gian, với mọi $w \ge \lg n$. Nếu $w \ge (\lg n)^{2+\varepsilon}$ với một hằng $\varepsilon > 0$, có thuật toán ngẫu nhiên chạy trong thời gian kỳ vọng tuyến tính [andersson1998]. Xem thêm tổng quan của Hagerup về sắp xếp và tìm kiếm trên word-RAM [hagerup1998].

## 6. Mô hình so sánh

Thuật toán chỉ biết về khóa qua phép so sánh hai khóa, và chi phí là số phép so sánh. Mỗi thuật toán tất định trong mô hình này ứng với một **cây quyết định**: nút trong là một phép so sánh, lá là đầu ra.

### 6.1. Tìm kiếm

**Định lý 1.** Tìm khóa $q$ trong mảng đã sắp gồm $n$ khóa phân biệt, với phép so sánh ba kết quả ($<, =, >$) trên một miền khóa trù mật, cần ít nhất $\lceil \lg(n+1) \rceil$ phép so sánh trong trường hợp xấu nhất.

**Chứng minh.** Xét đầu vào $q = a_i$. Thuật toán phải so sánh $q$ với $a_i$. Nếu không, đổi $q$ thành một giá trị khác $a_i$ nằm giữa $a_{i-1}$ và $a_{i+1}$: mọi phép so sánh đã làm cho cùng kết quả, nên thuật toán vẫn trả lời "vị trí $i$", sai.

Vậy trên đường chạy của $q = a_i$ có nút so sánh $q$ với $a_i$, và đó là lần đầu gặp kết quả "$=$". Đến được nút đó chỉ qua các nhánh "$<$" và "$>$". Với $n$ giá trị $i$ ta có $n$ nút khác nhau trong một cây **nhị phân**. Gọi $h$ là số phép so sánh tối đa; cây nhị phân gồm các nút ở $h$ tầng đầu có nhiều nhất $2^h - 1$ nút. Suy ra $n \le 2^h - 1$. $\square$

Tìm kiếm nhị phân đạt $\lfloor \lg n \rfloor + 1 = \lceil \lg(n+1) \rceil$ phép so sánh ba kết quả, nên cận này chặt.

### 6.2. Sắp xếp

**Định lý 2.** Sắp xếp $n$ khóa phân biệt bằng so sánh cần ít nhất $\lceil \lg n! \rceil$ phép so sánh trong trường hợp xấu nhất.

**Chứng minh.** Với khóa phân biệt, mỗi phép so sánh có hai kết quả. Hai hoán vị đầu vào khác nhau phải đến hai lá khác nhau, vì cùng một lá nghĩa là cùng một cách đổi chỗ, chỉ sắp đúng được một trong hai. Cây nhị phân độ cao $h$ có nhiều nhất $2^h$ lá, nên $2^h \ge n!$. $\square$

Vì $n! \ge (n/2)^{n/2}$, ta có $\lg n! \ge (n/2) \lg (n/2) = \Omega(n \log n)$.

Với $n = 3$: có $3! = 6$ hoán vị, nên cần ít nhất $\lceil \lg 6 \rceil = 3$ phép so sánh.

### 6.3. Mở rộng: cây tính toán đại số

Ben-Or (1983) cho phép thêm phép tính số học trên đầu vào và vẫn chứng minh được cận dưới, chẳng hạn $\Omega(n \log n)$ cho bài toán phần tử phân biệt (element distinctness) [benor1983]. Trong word-RAM, với khóa nguyên vừa một từ, bảng băm dùng họ hàm băm phổ dụng [carter1979] giải bài này trong thời gian kỳ vọng $O(n)$. Băm không nằm trong các thao tác của cây tính toán đại số, nên hai kết quả không mâu thuẫn.

## 7. Pointer machine

Bộ nhớ là các bản ghi có số trường hằng, mỗi trường chứa dữ liệu hoặc con trỏ. Chỉ đi được theo con trỏ; không có số học trên địa chỉ, nên không có truy cập mảng trong $O(1)$. Danh sách liên kết và cây cân bằng nằm trong mô hình này; bảng băm dùng mảng thì không.

Tarjan (1979) dùng một mô hình kiểu này để chứng minh rằng một lớp thuật toán duy trì các tập rời nhau cần thời gian phi tuyến trong trường hợp xấu nhất [tarjan1979]. Kết quả áp dụng cho lớp thuật toán con trỏ đó, không tự động áp dụng cho RAM.

## 8. Cell-probe

Chi phí chỉ là số ô $w$ bit được đọc hoặc ghi; mọi tính toán khác miễn phí. Yao (1981) dùng mô hình này cho cấu trúc dữ liệu tĩnh [yao1981]; Fredman và Saks (1989) mở đầu hướng cận dưới cho cấu trúc động [fredman1989].

**Định lý 3.** Một cận dưới $L(n)$ cho số lần truy cập ô trong cell-probe cũng là cận dưới cho thời gian trên word-RAM cùng $w$.

**Chứng minh.** Một thuật toán word-RAM chạy $t$ lệnh chạm nhiều nhất $O(t)$ ô. Xem nó như một thuật toán cell-probe thì $O(t) \ge L(n)$, nên $t = \Omega(L(n))$. $\square$

Hai kết quả đáng nhớ:

- **Hợp tập rời nhau.** Fredman và Saks chứng minh một dãy $m$ thao tác find xen kẽ unite cần $\Omega(m \cdot \alpha(m, n))$ trong cell-probe với ô $O(\log n)$ bit [fredman1989]. Vì vậy phân tích $\alpha$ của DSU quen thuộc là tối ưu theo nghĩa khấu hao.
- **Tổng tiền tố động.** Cho mảng số modulo $2^\delta$, hỗ trợ cập nhật một phần tử và hỏi tổng tiền tố. Với ô $b = \Omega(\lg n)$ bit và $\delta = \Theta(b)$, mọi cấu trúc dữ liệu (kể cả khấu hao, ngẫu nhiên kiểu Las Vegas) có $\max(t_u, t_q) = \Omega(\lg n)$ [patrascu2006].

Cận này cho thấy cây Fenwick (BIT), khi phần tử và cập nhật chiếm trọn một từ (ví dụ `unsigned long long`, cộng modulo $2^{64}$), là tối ưu sai khác hằng số. Chú ý định lý chặn **giá trị lớn hơn** trong hai chi phí: mảng thường vẫn có $t_u = O(1)$, đổi lại $t_q = O(n)$. Khi $\delta = o(b)$, cận trở thành $\Theta(\lg n / \lg(b/\delta))$ [patrascu2006].

## 9. Bộ nhớ ngoài (mô hình I/O)

Dữ liệu nằm trên đĩa; bộ nhớ trong chứa được $M$ bản ghi; mỗi lần chuyển một khối $B$ bản ghi tốn 1. Tính toán trong RAM không tính phí.

- Đọc tuần tự $n$ bản ghi: $\lceil n/B \rceil$ lần chuyển.
- Sắp xếp: $\Theta\!\left(\dfrac{n}{B} \cdot \dfrac{\log(1 + n/B)}{\log(1 + M/B)}\right)$, thường viết $\Theta\!\left(\frac{n}{B} \log_{M/B} \frac{n}{B}\right)$. Aggarwal và Vitter cho cận trên và cận dưới khớp nhau, và merge sort nhiều đường đạt được cận này [aggarwal1988]. Cận dưới dựa trên giả thiết của mô hình về cách bản ghi được di chuyển; xem bài gốc trước khi áp dụng cho kỹ thuật nén hay đóng gói bit.

**Ví dụ.** $n = 10^9$, $M = 10^7$, $B = 10^4$. Merge sort ngoài tạo $n/M = 100$ đoạn đã sắp (đọc và ghi toàn bộ một lần: $2 \cdot 10^5$ lần chuyển), rồi trộn cả 100 đoạn trong một lượt vì $M/B = 1000$ (thêm $2 \cdot 10^5$). Tổng $4 \cdot 10^5$. Nếu mỗi bản ghi tốn một lần truy cập đĩa riêng thì riêng việc đọc đã là $10^9$.

## 10. Song song: công việc và độ sâu

Biểu diễn phép tính bằng đồ thị có hướng không chu trình: mỗi đỉnh là một phép toán đơn vị, cạnh là phụ thuộc. **Công việc** $T_1$ là số đỉnh, **độ sâu** $T_\infty$ là số đỉnh trên đường dài nhất. Với $p$ bộ xử lý, $T_p \ge T_1/p$ (mỗi bước chạy tối đa $p$ đỉnh) và $T_p \ge T_\infty$ (một chuỗi phụ thuộc phải chạy lần lượt).

**Định lý 4.** Bộ lập lịch tham lam (mỗi bước chạy $\min(p, \text{số đỉnh sẵn sàng})$ đỉnh) có $T_p \le (T_1 - T_\infty)/p + T_\infty$.

**Chứng minh.** Gọi $k_f$ là số bước chạy đủ $p$ đỉnh, $k_i$ là số bước còn lại. Ở một bước không đủ, mọi đỉnh sẵn sàng đều được chạy, nên đường dài nhất trong phần đồ thị còn lại ngắn đi đúng 1; vậy $k_i \le T_\infty$. Mỗi bước không đủ chạy ít nhất 1 đỉnh, nên $p\,k_f + k_i \le T_1$. Do đó
$$T_p = k_f + k_i \le \frac{T_1 - k_i}{p} + k_i = \frac{T_1}{p} + k_i\left(1 - \frac1p\right) \le \frac{T_1 - T_\infty}{p} + T_\infty. \qquad \square$$

Kỹ thuật mô phỏng này gắn với bổ đề của Brent (1974) về tính biểu thức song song [brent1974]. Hệ quả: lịch tham lam chậm không quá 2 lần lịch tối ưu, vì tối ưu cũng phải $\ge \max(T_1/p, T_\infty)$.

PRAM là mô hình cụ thể hơn: $p$ bộ xử lý đồng bộ dùng chung bộ nhớ, chia thành EREW, CREW, CRCW theo cách cho phép đọc ghi đồng thời.

## 11. So sánh tổng hợp

| Mô hình | Tính phí cái gì | Hay dùng để |
|---|---|---|
| RAM chi phí đơn vị | lệnh | phân tích hằng ngày khi số vừa một từ |
| Word-RAM | lệnh trên từ $w$ bit | bitset, số nguyên, băm |
| So sánh | phép so sánh khóa | cận dưới sắp xếp, tìm kiếm |
| Pointer machine | bước đi theo con trỏ | cấu trúc liên kết |
| Cell-probe | ô được đọc, ghi | cận dưới mạnh cho cấu trúc dữ liệu |
| I/O | khối được chuyển | dữ liệu lớn hơn RAM |
| Công việc–độ sâu | đỉnh và đường dài nhất | thuật toán song song |

Cùng một bài toán, câu trả lời đổi theo mô hình:

| Bài toán | Mô hình hạn chế | Mô hình mạnh hơn |
|---|---|---|
| Sắp $n$ khóa | so sánh: $\Theta(n \log n)$ | word-RAM, khóa nguyên: $O(n \log\log n)$ |
| Kiểm tra thành viên | so sánh: $\Theta(\log n)$ | băm: $O(1)$ kỳ vọng |
| Phần tử phân biệt | cây đại số: $\Omega(n \log n)$ | băm: $O(n)$ kỳ vọng |

Trả lời RQ2:

- Cell-probe → word-RAM: **chuyển được** (Định lý 3).
- So sánh → word-RAM: **không** (counting sort là phản ví dụ khi $U = O(n)$).
- Pointer machine → RAM: **không nói chung**, vì RAM có truy cập mảng.

## 12. Chọn mô hình khi phân tích

1. Số có vừa một từ máy không? Nếu không, tính theo số bit.
2. Thuật toán có chỉ so sánh khóa không? Nếu có, cận dưới so sánh áp dụng.
3. Dữ liệu có vượt RAM hoặc cache không? Nếu có, đếm khối (I/O).
4. Định chứng minh "không thể nhanh hơn"? Chọn mô hình càng mạnh thì kết luận càng đáng giá.

## 13. Lỗi thường gặp

- Viết "sắp xếp cần $\Omega(n \log n)$" mà bỏ cụm "dựa trên so sánh".
- Coi cộng, nhân số lớn là $O(1)$.
- Gọi thuật toán cái túi $O(nC)$ là đa thức.
- Coi tra bảng băm là $O(1)$ trong trường hợp xấu nhất, trong khi đó là kỳ vọng (xem P39.04).
- Nói một cấu trúc dữ liệu "tối ưu" mà không nói tối ưu đại lượng nào: cập nhật, truy vấn, hay giá trị lớn hơn của hai.

## 14. Giới hạn và đe dọa đến độ tin cậy

- **Phạm vi:** không bàn mô hình lượng tử, luồng (P48), trực tuyến (P47), giao tiếp (P39.02), phân tán.
- **Nguồn:** tìm một lượt bằng tiếng Anh; có thể bỏ sót công trình và có thiên lệch chọn lọc.
- **Mức xác minh:** nhiều kết quả được dùng theo tóm tắt hoặc trang thư mục, chưa đọc toàn văn; xem `claim_evidence_matrix.md`.

## 15. Kết luận

Độ phức tạp luôn là độ phức tạp **trong một mô hình**. Khi đọc hay viết một cận, hãy hỏi ba câu: máy được làm gì, cái gì bị tính phí, và phân tích kiểu nào.

## Tài liệu tham khảo

- [aggarwal1988] A. Aggarwal, J. S. Vitter. The input/output complexity of sorting and related problems. *Communications of the ACM* 31(9), 1116–1127, 1988.
- [andersson1998] A. Andersson, T. Hagerup, S. Nilsson, R. Raman. Sorting in linear time? *Journal of Computer and System Sciences* 57(1), 74–93, 1998. <https://doi.org/10.1006/jcss.1998.1580>
- [benor1983] M. Ben-Or. Lower bounds for algebraic computation trees. *STOC 1983*, 80–86. <https://doi.org/10.1145/800061.808735>
- [brent1974] R. P. Brent. The parallel evaluation of general arithmetic expressions. *Journal of the ACM* 21(2), 201–206, 1974. <https://maths-people.anu.edu.au/~brent/pd/rpb022.pdf>
- [carter1979] J. L. Carter, M. N. Wegman. Universal classes of hash functions. *JCSS* 18(2), 143–154, 1979. <https://doi.org/10.1016/0022-0000(79)90044-8>
- [cook1973] S. A. Cook, R. A. Reckhow. Time bounded random access machines. *JCSS* 7(4), 354–375, 1973. <https://doi.org/10.1016/S0022-0000(73)80029-7>
- [fredman1989] M. L. Fredman, M. E. Saks. The cell probe complexity of dynamic data structures. *STOC 1989*, 345–354.
- [hagerup1998] T. Hagerup. Sorting and searching on the word RAM. *STACS 1998*, LNCS 1373, 366–398. <https://doi.org/10.1007/BFb0028575>
- [patrascu2006] M. Pătrașcu, E. D. Demaine. Logarithmic lower bounds in the cell-probe model. *SIAM Journal on Computing* 35(4), 932–963, 2006. <https://arxiv.org/abs/cs/0502041>
- [tarjan1979] R. E. Tarjan. A class of algorithms which require nonlinear time to maintain disjoint sets. *JCSS* 18(2), 110–127, 1979. <https://doi.org/10.1016/0022-0000(79)90042-4>
- [yao1981] A. C. Yao. Should tables be sorted? *Journal of the ACM* 28(3), 615–628, 1981. <https://doi.org/10.1145/322261.322274>
