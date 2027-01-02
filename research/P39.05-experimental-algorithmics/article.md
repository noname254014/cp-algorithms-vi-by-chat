# Thực nghiệm thuật toán và khả năng tái lập

**P39.05** · Bài tổng hợp phương pháp đã biết, không đề xuất thuật toán hay phép kiểm định mới.
**Trạng thái:** bản nháp do AI (Claude) soạn; mã và số liệu chạy trên một máy ảo; **chưa được người hay AI độc lập phản biện**.

## Tóm tắt

Chạy mỗi phiên bản một lần rồi so hai con số không đủ để kết luận phiên bản nào nhanh hơn. Bài này dựng một thí nghiệm nhỏ để trả lời câu hỏi đó: đo theo khối, xáo thứ tự chạy, tóm tắt bằng trung vị, đối chiếu theo cặp bằng kiểm định dấu và khoảng tin cậy bootstrap, rồi hiệu chỉnh vì đối chiếu nhiều lần.

Đối tượng là merge sort lai có hai thành phần tắt được: sắp chèn cho đoạn ngắn và bước kiểm tra trước khi trộn. Trên máy đo, bỏ bước kiểm tra làm chậm khoảng 5 lần trên mảng đã sắp. Bỏ sắp chèn làm chậm 12–26% trên mảng ngẫu nhiên và gần sắp. Đo bốn lượt trong hai phiên cách nhau năm giờ, 10 trên 12 đối chiếu cho cùng kết luận ở cả bốn lượt. Trên mảng đã sắp, cỡ hiệu ứng giữa hai phiên đổi tới 16%, ra ngoài khoảng tin cậy của phiên đầu. Giới hạn: một máy ảo, một kiểu khóa, một kích thước.

## 1. Vấn đề

Trong lượt đo đầu của bài, có một khối mà **cùng một chương trình** chạy hai lần trên cùng một mảng cho 0,281 ms và 0,195 ms. Mã không đổi mà hai số lệch nhau khoảng 30%. Vậy "bản mới nhanh hơn 20%" sau một lần đo chưa nói lên điều gì. Bài đặt ba câu hỏi:

- **RQ1.** Một chênh lệch đo được đến từ thay đổi trong mã hay từ nhiễu?
- **RQ2.** Mỗi thành phần của chương trình đóng góp bao nhiêu vào tốc độ?
- **RQ3.** Người khác lặp lại được gì từ thí nghiệm?

Cần biết trước merge sort, sắp chèn và phân phối nhị thức. Giáo trình về thực nghiệm thuật toán là [mcgeoch2012]; [johnson2002] là một bài hướng dẫn cho người làm lý thuyết.

## 2. Mô hình và định nghĩa

- **Biến thể**: một phiên bản chương trình được đo.
- **Loại đầu vào**: *ngẫu nhiên* (dãy $0, \dots, n-1$ xáo bằng Fisher–Yates), *gần sắp* (dãy đã sắp rồi đổi chỗ hai vị trí ngẫu nhiên $n/100$ lần), *đã sắp*.
- **Khối**: một đầu vào cụ thể, sinh từ một hạt giống, cùng các lần đo của mọi biến thể trên đúng đầu vào đó.
- **Đối chiếu**: so một biến thể với bản đầy đủ trên một loại đầu vào.

| Ký hiệu | Ý nghĩa |
|---|---|
| $n$ | số phần tử của mảng, ở đây $200\,000$ |
| $k$ | số khối cho mỗi loại đầu vào, ở đây $40$ |
| $b$ | chỉ số khối, $1 \le b \le k$ |
| $t_v(b)$ | thời gian của biến thể $v$ trong khối $b$ |
| $r_b$ | tỉ số $t_v(b) / t_{\text{đầy đủ}}(b)$; lớn hơn $1$ là $v$ chậm hơn |
| $u$, $d$ | số khối có $r_b > 1$, số khối có $r_b < 1$ |
| $N$ | $u + d$, số khối không hòa |
| $m$ | số đối chiếu được xét cùng lúc |
| $\alpha$ | xác suất báo giả chấp nhận được, ở đây $0{,}05$ |

## 3. Đối tượng thí nghiệm

Merge sort lai có hai thành phần tắt được:

1. **Sắp chèn**: đoạn dài không quá 24 phần tử được sắp chèn thay vì chia tiếp.
2. **Kiểm tra trước khi trộn**: nếu phần tử đầu nửa phải không nhỏ hơn phần tử cuối nửa trái thì hai nửa đã đúng thứ tự, khỏi trộn.

```cpp
// Hai thành phần bật/tắt được của merge sort lai, dùng cho thí nghiệm bóc tách.
struct Options {
    bool insertion = true;     // đoạn dài không quá kCutoff thì sắp chèn
    bool skip_ordered = true;  // hai nửa đã đúng thứ tự thì khỏi trộn
};
inline constexpr std::size_t kCutoff = 24;

template <class T, class Less>
void merge_sort_range(T* a, T* buffer, std::size_t n, const Options& options, Less& less) {
    if (n < 2) return;
    if (options.insertion && n <= kCutoff) {
        for (std::size_t i = 1; i < n; ++i) {
            T value = std::move(a[i]);
            std::size_t j = i;
            for (; j > 0 && less(value, a[j - 1]); --j) a[j] = std::move(a[j - 1]);
            a[j] = std::move(value);
        }
        return;
    }
    const std::size_t half = n / 2;
    merge_sort_range(a, buffer, half, options, less);
    merge_sort_range(a + half, buffer, n - half, options, less);
    if (options.skip_ordered && !less(a[half], a[half - 1])) return;
    std::move(a, a + half, buffer);  // chỉ cần chép nửa trái
    std::size_t left = 0, right = half, out = 0;
    while (left < half && right < n)
        a[out++] = less(a[right], buffer[left]) ? std::move(a[right++]) : std::move(buffer[left++]);
    std::move(buffer + left, buffer + half, a + out);
}

// Sắp ổn định. Cấp phát thêm n/2 phần tử.
template <class T, class Less = std::less<T>>
void merge_sort(std::vector<T>& a, Options options, Less less = Less{}) {
    std::vector<T> buffer(a.size() / 2);
    merge_sort_range(a.data(), buffer.data(), a.size(), options, less);
}
```

**Bóc tách thành phần** (ablation) là tắt lần lượt từng thành phần rồi đo thay đổi. Thí nghiệm có sáu biến thể:

| Biến thể | Sắp chèn | Kiểm tra | Vai trò |
|---|---|---|---|
| đầy đủ | có | có | mốc so sánh |
| bỏ sắp chèn | không | có | bóc tách |
| bỏ kiểm tra trước khi trộn | có | không | bóc tách |
| bỏ cả hai | không | không | hiệu ứng kết hợp |
| đầy đủ, chạy thêm lần nữa (A/A) | có | có | đo nhiễu |
| `std::stable_sort` | | | mốc bên ngoài |

Đối chứng **A/A** so một chương trình với chính nó. Mọi chênh lệch ở đó là nhiễu.

Đo một chương trình sai là vô nghĩa. Test so cả bốn tổ hợp với `std::stable_sort`, kể cả tính ổn định, và chương trình đo kiểm tra mảng đã sắp sau mỗi lần chạy.

## 4. Cách tự nhiên và chỗ nó hỏng

Cách tự nhiên: chạy bản cũ, chạy bản mới, so hai số. Nó hỏng ở ba chỗ.

### 4.1. Một số đo chỉ là một mẫu của nhiễu

Bảng đầu dưới đây dùng đối chứng A/A, và độ lệch của một khối là $\lvert r_b - 1 \rvert$.

| Lượt | Đầu vào | Độ lệch trung vị | Độ lệch lớn nhất | Khối lệch quá 5% | p thô |
|---|---|---|---|---|---|
| 1 | ngẫu nhiên | 5,7% | 29,8% | 21/40 | 0,430 |
| 1 | gần sắp | 6,8% | 27,2% | 25/40 | 0,875 |
| 1 | đã sắp | 6,8% | 30,6% | 21/40 | 0,081 |
| 2 | ngẫu nhiên | 1,1% | 13,6% | 8/40 | 0,636 |
| 2 | gần sắp | 5,3% | 13,4% | 21/40 | 0,430 |
| 2 | đã sắp | 3,4% | 23,9% | 17/40 | 0,430 |

Thời gian tương đối theo vị trí chạy trong khối (1 là mức điển hình):

| Lượt | vị trí 1 | vị trí 2 | vị trí 3 | vị trí 4 | vị trí 5 | vị trí 6 |
|---|---|---|---|---|---|---|
| 1 | 1,016 | 0,996 | 1,000 | 0,997 | 1,001 | 0,998 |
| 2 | 1,003 | 1,000 | 0,999 | 1,000 | 1,000 | 0,998 |

Xét cả 40 khối thì kiểm định dấu (mục 7) không thấy khác biệt: mọi p thô đều lớn hơn $0{,}05$. Nhưng từng khối riêng lẻ có thể lệch tới 30%. Lượt 1 ồn hơn lượt 2 rõ rệt; bài không biết nguyên nhân.

### 4.2. Thứ tự chạy có ảnh hưởng

Theo bảng vị trí ở trên, lần chạy đầu tiên của một khối trong lượt 1 chậm hơn mức điển hình 1,6%. Nếu bản mới luôn chạy trước, nó chịu trọn phần chậm đó. Xáo thứ tự trong từng khối cho mọi biến thể cùng cơ hội rơi vào vị trí xấu.

### 4.3. Trình biên dịch bỏ công việc không ai dùng

```cpp
// Trình biên dịch được phép bỏ phép tính mà kết quả không ai dùng.
#include <chrono>
#include <iostream>
#include <string>

int main(int argc, char** argv) {
    const long long n = argc > 1 ? std::stoll(argv[1]) : 100000000;
    using clock = std::chrono::steady_clock;

    const auto t0 = clock::now();
    unsigned long long unused = 0;
    for (long long i = 0; i < n; ++i) unused += static_cast<unsigned long long>(i) * i;
    (void)unused;  // tắt cảnh báo, nhưng giá trị vẫn không đi đâu cả
    const auto t1 = clock::now();
    unsigned long long used = 0;
    for (long long i = 0; i < n; ++i) used += static_cast<unsigned long long>(i) * i;
    const auto t2 = clock::now();

    const auto ms = [](auto d) { return std::chrono::duration<double, std::milli>(d).count(); };
    std::cout << "kết quả bỏ đi:   " << ms(t1 - t0) << " ms\n";
    std::cout << "kết quả được in: " << ms(t2 - t1) << " ms (tổng = " << used << ")\n";
}
```

Một lần chạy với g++ 13.3.0:

```text
== -O0
kết quả bỏ đi:   240.107 ms
kết quả được in: 232.587 ms (tổng = 662921401752298880)
== -O2
kết quả bỏ đi:   6.8e-05 ms
kết quả được in: 31.6437 ms (tổng = 662921401752298880)
```

Với `-O2`, đoạn đo vòng lặp có kết quả bỏ đi chỉ còn khoảng 70 ns: vòng lặp đã bị xóa. Cách chữa là dùng kết quả (in ra, kiểm tra), hoặc dùng công cụ có sẵn như `benchmark::DoNotOptimize` của Google Benchmark [googlebench].

## 5. Thiết kế thí nghiệm

Đo theo khối giải quyết hai việc. Đầu vào khác nhau cho thời gian khác nhau, nhưng trong một khối mọi biến thể nhận cùng một mảng. Máy cũng thay đổi theo thời gian, nhưng các lần đo của một khối nằm sát nhau. Xáo thứ tự trong từng khối chia ảnh hưởng của vị trí cho mọi biến thể một cách ngẫu nhiên. Thiết kế này gọi là *khối ngẫu nhiên đầy đủ*.

Các chi tiết khác:

- một lượt chạy nóng, không ghi, trước khi đo;
- việc chép mảng đầu vào nằm ngoài vùng đo;
- hạt giống của đầu vào và của thứ tự chạy cố định, nên chạy lại cho đúng các mảng và thứ tự đó;
- mỗi lượt có $3 \times 40 \times 6 = 720$ số đo; một phiên gồm hai lượt cách nhau một phút;
- có hai phiên, cách nhau khoảng năm giờ, trên cùng cấu hình. Các mục 4 đến 9 dùng phiên đầu; mục 10 dùng cả hai.

Hàm đo và vòng lặp chính trong `bench/bench_sort.cpp`:

```cpp
double time_once(const Variant& variant, const std::vector<int>& input) {
    std::vector<int> work = input;  // chép ngoài vùng đo
    const auto start = std::chrono::steady_clock::now();
    run(variant, work, std::less<int>{});
    const auto stop = std::chrono::steady_clock::now();
    // Dùng kết quả: vừa kiểm đúng, vừa không cho trình biên dịch bỏ công việc.
    if (!std::is_sorted(work.begin(), work.end())) {
        std::cerr << "sai kết quả: " << variant.name << "\n";
        std::exit(1);
    }
    return std::chrono::duration<double, std::nano>(stop - start).count();
}
```

```cpp
    for (int block = 1; block <= blocks; ++block) {
        int kind_index = 0;
        for (const char* kind : kInputs) {
            const auto input = make_input(kind, n, block);  // mọi biến thể dùng chung đầu vào
            std::vector<int> order{0, 1, 2, 3, 4, 5};
            std::mt19937 rng(1000 * block + kind_index++);
            shuffle_with(order, rng);
            for (int position = 0; position < 6; ++position) {
                const Variant& variant = kVariants[order[position]];
                const double ns = time_once(variant, input);
                std::cout << block << "," << kind << "," << variant.name << "," << position << ","
                          << static_cast<long long>(ns) << "\n";
            }
        }
    }
```

Máy đo:

```text
thời điểm (UTC): 2027-01-01 04:57
CPU(s):                                  2
Model name:                              Intel(R) Xeon(R) Processor @ 2.10GHz
Thread(s) per core:                      1
Core(s) per socket:                      2
Hypervisor vendor:                       KVM
L1d cache:                               96 KiB (2 instances)
L2 cache:                                4 MiB (2 instances)
L3 cache:                                260 MiB (1 instance)
kernel: 6.18.44-fc-v5796
g++ (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0
cờ biên dịch: -std=c++17 -O2
N = 200000, 40 khối, hai lượt cách nhau một phút
```

## 6. Tóm tắt số đo

Một phép đo thời gian có thể chậm bất thường vì ngắt hay tiến trình khác. **Trung vị** không bị vài giá trị như thế kéo đi, còn trung bình thì có: năm số đo 10, 10, 11, 10, 50 ms có trung bình 18,2 ms và trung vị 10 ms. Độ phân tán được báo bằng **IQR**, khoảng cách giữa phân vị 25% và 75%. Cả hai đều không giả định phân phối chuẩn, một giả định không nên đặt sẵn cho số đo hiệu năng [hoefler2015].

Lượt 1, trung vị (IQR), đơn vị ms:

| Biến thể | ngẫu nhiên | gần sắp | đã sắp |
|---|---|---|---|
| đầy đủ | 14,967 (1,488) | 2,103 (0,312) | 0,222 (0,037) |
| bỏ sắp chèn | 16,387 (2,206) | 2,367 (0,374) | 0,692 (0,110) |
| bỏ kiểm tra trước khi trộn | 14,625 (1,356) | 2,081 (0,348) | 1,135 (0,179) |
| bỏ cả hai | 16,513 (1,268) | 3,295 (0,458) | 2,424 (0,367) |
| đầy đủ, chạy thêm lần nữa (A/A) | 14,676 (1,765) | 2,077 (0,263) | 0,222 (0,044) |
| `std::stable_sort` | 13,864 (1,544) | 1,941 (0,291) | 1,122 (0,161) |

Trên mảng ngẫu nhiên, bản bỏ kiểm tra (14,625) trông nhanh hơn bản đầy đủ (14,967). Nhưng bản A/A, cùng mã với bản đầy đủ, cũng cho 14,676. Muốn biết chênh lệch nào là thật thì phải so theo cặp.

## 7. Đối chiếu theo cặp

Với mỗi khối, ta tính tỉ số $r_b$. Hai số trong tỉ số đo trên cùng đầu vào và gần cùng lúc, nên những yếu tố chung được khử bớt.

### 7.1. Ví dụ nhỏ: sáu khối

Xét đầu vào gần sắp, bỏ sắp chèn so với đầy đủ. Khối 1 đến 6 của lượt 1 cho $r_b$ là 1,154; 1,281; 0,997; 1,278; 1,324; 1,319. Năm khối chậm hơn, một khối nhanh hơn một chút, trung vị 1,279. Thế đã đủ để nói "chậm hơn" chưa?

### 7.2. Kiểm định dấu

Giả thuyết không $H_0$: trong mỗi khối, $r_b > 1$ và $r_b < 1$ có xác suất như nhau. Thêm giả sử các khối độc lập thì dưới $H_0$, với $N$ đã biết, $u$ có phân phối nhị thức $\mathrm{Bin}(N, 1/2)$. Giá trị p hai phía là xác suất gặp độ lệch ít nhất bằng độ lệch đã thấy:

$$p = \min\left(1,\; 2\sum_{i=0}^{\min(u,d)} \binom{N}{i} 2^{-N}\right).$$

Với sáu khối trên, $u = 5$ và $d = 1$, nên $p = 2 \cdot (1 + 6)/64$, tức 0,219. Chưa đủ: đồng xu cân cũng lệch như thế hơn một lần trong năm. Với cả 40 khối (38 chậm, 2 nhanh) thì p nhỏ hơn $0{,}001$.

Kiểm định này không cần biết dạng phân phối của thời gian. Đổi lại, nó bỏ qua độ lớn của chênh lệch, nên có thể cần nhiều khối hơn những kiểm định dùng độ lớn, như Wilcoxon. Vì p chỉ nhận các giá trị rời rạc, xác suất báo giả thật thấp hơn $\alpha$: với 40 khối không hòa, nó là $0{,}0385$.

### 7.3. Độ lớn: khoảng tin cậy bootstrap

p nhỏ chỉ nói chênh lệch khó xảy ra do may rủi, không nói nó lớn cỡ nào. Độ lớn được đo bằng trung vị của $r_b$, kèm khoảng tin cậy *bootstrap phân vị* [efron1979]:

1. Rút $k$ lần, có hoàn lại, từ $k$ tỉ số đã đo.
2. Tính trung vị của mẫu vừa rút.
3. Lặp 10 000 lần rồi lấy phân vị 2,5% và 97,5% của các trung vị.

Đây là phép xấp xỉ: độ phủ thật không đúng bằng 95%. Test kiểm độ phủ trên 400 mẫu log-chuẩn cỡ 40.

Khoảng tin cậy cũng giúp tách **ý nghĩa thống kê** khỏi **ý nghĩa thực tế**. Đo đủ nhiều khối thì một chênh lệch 1% có thật cũng cho p nhỏ, nhưng có thể không đáng để thêm mã. Nên quyết định trước mức chênh lệch đáng quan tâm.

## 8. Nhiều đối chiếu cùng lúc

Bài có $m = 12$ đối chiếu: 4 biến thể trên 3 loại đầu vào. A/A là đối chứng, không phải một khẳng định, nên không tính vào họ.

Mỗi phép kiểm định có thể báo giả. Làm càng nhiều phép thì xác suất có ít nhất một báo giả càng lớn. Mô phỏng 500 thí nghiệm, mỗi thí nghiệm 20 đối chiếu độc lập không có khác biệt nào, trên 40 khối:

| Cách đọc | Mô phỏng | Tính chính xác |
|---|---|---|
| p thô ≤ 0,05 | 55,4% | 54,4% |
| p sau Holm ≤ 0,05 | 4,8% | 4,4% |

Cách chữa đơn giản nhất là dùng mức $\alpha/m$ cho từng phép (Bonferroni). Holm [holm1979] làm tốt hơn. Sắp các p tăng dần $p_{(1)} \le \dots \le p_{(m)}$, rồi lần lượt bác bỏ giả thuyết thứ $j$ khi $p_{(j)} \le \alpha/(m - j + 1)$. Dừng ở lần đầu điều kiện sai. Tương đương, so với $\alpha$ giá trị đã hiệu chỉnh

$$\tilde p_{(j)} = \max_{i \le j} \, \min\{1,\, (m - i + 1)\, p_{(i)}\}.$$

**Định lý (Holm).** Giả sử mọi giả thuyết đúng đều có $\Pr[p \le t] \le t$ với mọi $t$. Khi đó xác suất bác bỏ nhầm ít nhất một giả thuyết đúng không quá $\alpha$, kể cả khi các phép kiểm định phụ thuộc nhau.

**Chứng minh.** Gọi $T$ là tập giả thuyết đúng và $m_0 = |T|$. Giả sử có bác bỏ nhầm. Holm bác bỏ một đoạn đầu của thứ tự, nên giả thuyết đúng đứng đầu tiên, ở vị trí $j$, cũng bị bác bỏ. Trước nó chỉ có giả thuyết sai, nhiều nhất $m - m_0$ cái, nên $j \le m - m_0 + 1$. Do đó p của nó không quá $\alpha/(m - j + 1) \le \alpha/m_0$. Vậy có bác bỏ nhầm kéo theo có một giả thuyết trong $T$ mang $p \le \alpha/m_0$. Cận hợp trên $m_0$ giả thuyết cho xác suất không quá $m_0 \cdot \alpha/m_0 = \alpha$. $\blacksquare$

Giá trị p của kiểm định dấu ở mục 7.2 thỏa giả thiết của định lý khi các khối độc lập. Khoảng tin cậy trong bảng kết quả thì **không** được hiệu chỉnh: chúng để đọc độ lớn, còn kết luận dựa trên p đã hiệu chỉnh.

## 9. Kết quả bóc tách

Lượt 1. "Tỉ số" là trung vị của $r_b$; p là của kiểm định dấu, đã hiệu chỉnh Holm trên 12 đối chiếu.

| Đầu vào | Biến thể | Tỉ số | KTC 95% | Khối chậm/nhanh | p (Holm) | Kết luận |
|---|---|---|---|---|---|---|
| ngẫu nhiên | bỏ sắp chèn | 1,117 | [1,088; 1,128] | 37/3 | <0,001 | chậm hơn |
| ngẫu nhiên | bỏ kiểm tra trước khi trộn | 0,967 | [0,957; 1,003] | 15/25 | 0,462 | chưa kết luận |
| ngẫu nhiên | bỏ cả hai | 1,117 | [1,088; 1,140] | 37/3 | <0,001 | chậm hơn |
| ngẫu nhiên | `std::stable_sort` | 0,937 | [0,916; 0,972] | 4/36 | <0,001 | nhanh hơn |
| gần sắp | bỏ sắp chèn | 1,233 | [1,187; 1,279] | 38/2 | <0,001 | chậm hơn |
| gần sắp | bỏ kiểm tra trước khi trộn | 1,033 | [0,989; 1,055] | 23/17 | 0,536 | chưa kết luận |
| gần sắp | bỏ cả hai | 1,657 | [1,599; 1,687] | 40/0 | <0,001 | chậm hơn |
| gần sắp | `std::stable_sort` | 0,983 | [0,953; 1,012] | 16/24 | 0,536 | chưa kết luận |
| đã sắp | bỏ sắp chèn | 3,230 | [3,197; 3,282] | 40/0 | <0,001 | chậm hơn |
| đã sắp | bỏ kiểm tra trước khi trộn | 5,112 | [5,093; 5,143] | 40/0 | <0,001 | chậm hơn |
| đã sắp | bỏ cả hai | 11,147 | [10,935; 11,245] | 40/0 | <0,001 | chậm hơn |
| đã sắp | `std::stable_sort` | 5,074 | [5,002; 5,193] | 40/0 | <0,001 | chậm hơn |

- **Sắp chèn** có ích trên cả ba loại đầu vào: bỏ nó làm chậm khoảng 12% (ngẫu nhiên), 23% (gần sắp) và hơn 3 lần (đã sắp).
- **Kiểm tra trước khi trộn** tác động rõ khi mảng đã sắp (hơn 5 lần). Trên hai loại còn lại, lượt 1 chưa kết luận được.
- **Hiệu ứng không đơn giản cộng lại.** Trên mảng đã sắp, bỏ riêng từng phần cho tỉ số 3,23 và 5,11. Nếu hai phần chậm thêm cộng nhau thì bỏ cả hai cho khoảng 7,3; nếu hai tỉ số nhân nhau thì khoảng 16,5. Đo được 11,1, nằm giữa hai cách đoán, và phiên 2 ở mục 10 cũng vậy. Muốn biết hiệu ứng kết hợp thì phải đo chính tổ hợp đó.
- **`std::stable_sort`** của libstdc++ (g++ 13.3.0) nhanh hơn bản đầy đủ khoảng 6% trên mảng ngẫu nhiên và chậm hơn khoảng 5 lần trên mảng đã sắp. Đây là mốc tham chiếu, không phải kết luận về thư viện khác.

### Số phép so sánh không thay được thời gian

Số phép so sánh khóa trên đầu vào của khối 1. Số này xác định, không phụ thuộc tải của máy:

| Biến thể | ngẫu nhiên | gần sắp | đã sắp |
|---|---|---|---|
| đầy đủ | 3 740 191 | 2 486 620 | 199 999 |
| bỏ sắp chèn | 3 410 615 | 2 502 917 | 199 999 |
| bỏ kiểm tra trước khi trộn | 3 728 608 | 2 617 498 | 1 526 400 |
| bỏ cả hai | 3 272 037 | 2 804 885 | 1 730 048 |
| `std::stable_sort` | 3 390 691 | 2 911 479 | 1 859 838 |

- Trên mảng ngẫu nhiên, bỏ sắp chèn dùng **ít hơn** 8,8% phép so sánh mà vẫn **chậm hơn**.
- Trên mảng đã sắp, bản đầy đủ và bản bỏ sắp chèn cùng làm đúng $n - 1 = 199\,999$ phép so sánh, vậy mà thời gian chênh khoảng 3 lần. Một khác biệt thấy được là số lời gọi đệ quy của bản bỏ sắp chèn và bản đầy đủ: 399 999 so với 23 167. Chi phí gọi hàm là cách giải thích hợp lý; bài chưa dùng công cụ profile để khẳng định.

Đếm thao tác theo một mô hình ([P39.01](../P39.01-models-of-computation/article.md)) không bắt được những chi phí này. Bài P39.06 sẽ bàn về hằng số và bộ nhớ đệm.

## 10. Lặp lại cả thí nghiệm

Phiên thứ hai chạy lại toàn bộ bằng `bench/run.sh`, cùng mã và cùng hạt giống. Bảng ghi tỉ số của từng lượt, đặt tên theo phiên.lượt; mỗi lượt tự hiệu chỉnh Holm trên 12 đối chiếu của nó.

| Đầu vào | Biến thể | 1.1 | 1.2 | 2.1 | 2.2 | Kết luận |
|---|---|---|---|---|---|---|
| ngẫu nhiên | bỏ sắp chèn | 1,117 | 1,123 | 1,119 | 1,116 | chậm hơn 4/4 |
| ngẫu nhiên | bỏ kiểm tra trước khi trộn | 0,967 | 1,000 | 1,001 | 1,000 | chưa kết luận 4/4 |
| ngẫu nhiên | bỏ cả hai | 1,117 | 1,140 | 1,136 | 1,134 | chậm hơn 4/4 |
| ngẫu nhiên | `std::stable_sort` | 0,937 | 0,930 | 0,928 | 0,927 | nhanh hơn 4/4 |
| gần sắp | bỏ sắp chèn | 1,233 | 1,260 | 1,234 | 1,234 | chậm hơn 4/4 |
| gần sắp | bỏ kiểm tra trước khi trộn | 1,033 | 1,064 | 1,074 | 1,066 | chậm hơn 3/4, chưa kết luận 1/4 |
| gần sắp | bỏ cả hai | 1,657 | 1,695 | 1,635 | 1,637 | chậm hơn 4/4 |
| gần sắp | `std::stable_sort` | 0,983 | 1,009 | 0,931 | 0,924 | chưa kết luận 2/4, nhanh hơn 2/4 |
| đã sắp | bỏ sắp chèn | 3,230 | 3,269 | 2,705 | 2,704 | chậm hơn 4/4 |
| đã sắp | bỏ kiểm tra trước khi trộn | 5,112 | 5,101 | 4,738 | 4,779 | chậm hơn 4/4 |
| đã sắp | bỏ cả hai | 11,147 | 11,160 | 9,381 | 9,443 | chậm hơn 4/4 |
| đã sắp | `std::stable_sort` | 5,074 | 5,112 | 4,252 | 4,263 | chậm hơn 4/4 |

Số đối chiếu cho cùng kết luận ở cả bốn lượt: 10/12.
Thời gian trung vị của bản đầy đủ trên mảng đã sắp, theo bốn lượt: 0,222; 0,226; 0,255; 0,266 ms.

Ba điều rút ra:

- **Trong một phiên**, hai lượt gần nhau. Đối chiếu duy nhất đổi kết luận trong cùng phiên là "bỏ kiểm tra trên đầu vào gần sắp" ở phiên 1.
- **Giữa hai phiên**, chiều của các hiệu ứng lớn giữ nguyên nhưng cỡ có thể đổi. Trên đầu vào ngẫu nhiên và gần sắp, tỉ số bỏ sắp chèn gần như không đổi. Trên mảng đã sắp thì cả bốn tỉ số đều giảm, mạnh nhất khoảng 16%. Thời gian của mốc so sánh cũng đổi: 0,222 ms ở phiên 1 và 0,255 ms ở phiên 2. Bài không biết nguyên nhân.
- **Khoảng tin cậy của một lượt không bao được thay đổi giữa các phiên.** Ở mục 9, bỏ sắp chèn trên mảng đã sắp có khoảng [3,197; 3,282]; phiên 2 đo được khoảng 2,70. Bootstrap chỉ đo độ bất định do chọn khối, trong điều kiện của đúng phiên đó.

Nếu chỉ đo một phiên, bài sẽ báo các tỉ số trên mảng đã sắp với độ chắc chắn cao hơn mức chúng có. Vì thế, khi cỡ của hiệu ứng quan trọng, hãy đo nhiều phiên, và nếu được thì nhiều máy.

Có hai việc không nên làm khi các lượt không khớp. Một là chọn lượt có kết quả mình thích. Hai là đo thêm từng đợt rồi dừng ngay khi p đủ nhỏ, vì mỗi lần nhìn là thêm một cơ hội báo giả.

## 11. Khả năng tái lập

ACM phân biệt ba mức [acm-badging]:

| Thuật ngữ | Ai làm | Với gì |
|---|---|---|
| repeatability (lặp lại) | cùng nhóm | cùng thiết lập thí nghiệm |
| reproducibility (tái lập) | nhóm khác | cùng thiết lập thí nghiệm |
| replicability (kiểm chứng độc lập) | nhóm khác | thiết lập khác |

Mục 10 thuộc mức thứ nhất: cùng người, cùng cấu hình. Với thư mục bài này, người khác làm được:

- **Tính lại phân tích** từ số liệu đã lưu: `python3 src/analyze.py bench/results`. Bootstrap chỉ dùng `random.random()` với hạt giống cố định, và Python cam kết giữ nguyên dãy của hàm này qua các phiên bản [pythonrandom].
- **Đếm lại phép so sánh**: đầu vào sinh bằng `std::mt19937`, có đầu ra được chuẩn C++ quy định [cppstd], và Fisher–Yates viết trong mã. Bài không dùng `std::shuffle` hay `std::uniform_int_distribution` vì chuẩn để mỗi thư viện tự chọn thuật toán. Số của `std::stable_sort` vẫn phụ thuộc thư viện.
- **Đo lại thời gian**: `sh bench/run.sh /tmp/moi`. Thời gian sẽ khác. Theo mục 10, nên mong chiều của các hiệu ứng lớn được giữ, còn cỡ thì có thể lệch.

Khi báo cáo một phép đo, nên ghi đủ [hoefler2015]:

- máy, hệ điều hành, trình biên dịch, cờ biên dịch;
- mã, số liệu thô, hạt giống và lệnh chạy lại;
- thiết kế: số khối, thứ tự chạy, chạy nóng, phần nào nằm trong vùng đo;
- số tóm tắt kèm độ phân tán, tỉ số kèm khoảng tin cậy;
- đã làm bao nhiêu đối chiếu và hiệu chỉnh thế nào;
- cả những đối chiếu chưa kết luận được.

## 12. Giới hạn

- Một máy ảo 2 vCPU, không ghim lõi, không khóa xung nhịp, không biết máy chủ vật lý đang chạy gì.
- Chỉ khóa `int`, $n = 200\,000$, ba loại đầu vào. Ngưỡng 24 không được chỉnh.
- Xáo thứ tự không trừ được mọi sai lệch. Mytkowicz và cộng sự cho thấy những chi tiết tưởng như vô hại của thiết lập có thể dẫn tới kết luận sai, và đề nghị ngẫu nhiên hóa cả thiết lập [mytkowicz2009]. Bài chỉ ngẫu nhiên hóa đầu vào và thứ tự chạy.
- Kiểm định dấu và bootstrap giả sử các khối độc lập. Nhiễu trôi theo thời gian có thể vi phạm điều đó.
- Chỉ đo thời gian, không đo bộ nhớ, năng lượng hay lỗi cache.
- Hai phiên đều trên một cấu hình máy, nên chưa nói được gì về máy khác.

## 13. Kiểm chứng bằng chương trình

| Phát biểu | Cách kiểm |
|---|---|
| bốn tổ hợp merge sort đúng và ổn định | so với `std::stable_sort`, $n$ từ 0 đến 4097, khóa trùng nhiều và ít |
| mảng đã sắp tốn đúng $n - 1$ phép so sánh khi có bước kiểm tra | đếm trực tiếp |
| trung vị, IQR | so với `statistics.quantiles` |
| kiểm định dấu | so với liệt kê mọi $2^N$ dãy, $N \le 12$ |
| Holm | so với định nghĩa từng bước trên 3000 bộ p |
| khoảng bootstrap | độ phủ trên 400 mẫu nằm trong 90–99% |
| mô phỏng ở mục 8 | p thô báo giả ở hơn 45% thí nghiệm, Holm dưới 7% |
| thiết kế thí nghiệm | mỗi ô đo đúng một lần, vị trí chạy là hoán vị của 6 |
| số trong bài | bảng và số trong ví dụ được tính lại từ CSV rồi so nguyên văn |

Test C++ chạy với AddressSanitizer và UBSan.

## 14. Lỗi thường gặp

- Đo mỗi bản một lần rồi kết luận.
- Luôn chạy bản cũ trước, bản mới sau.
- Cho hai bản chạy trên hai đầu vào khác nhau.
- Bỏ những lần đo "xấu" sau khi đã nhìn số.
- Thử nhiều cấu hình rồi chỉ báo cấu hình thắng.
- Đọc "p > 0,05" thành "hai bản như nhau".
- Đo đoạn mã có kết quả không ai dùng.

## 15. Kết luận

Nói một chương trình nhanh hơn là một khẳng định thống kê, gắn với máy, trình biên dịch và đầu vào cụ thể.

- **RQ1.** Một chênh lệch đáng tin khi nó đứng vững qua nhiều khối, so theo cặp, và được đặt cạnh nhiễu đo bằng A/A.
- **RQ2.** Bóc tách cho đóng góp của từng thành phần trong bối cảnh đã đo. Các thành phần có thể tương tác.
- **RQ3.** Phân tích tái lập chính xác được từ số liệu thô. Thời gian đo thì không: giữa hai phiên, chiều của các hiệu ứng lớn giữ nguyên, cỡ thì đổi.

## Tài liệu tham khảo

- [acm-badging] ACM. Artifact Review and Badging, phiên bản 1.1. <https://www.acm.org/publications/policies/artifact-review-and-badging-current>
- [cppstd] Bản nháp chuẩn C++17 (N4659), mục [rand.predef]. <https://www.ece.uvic.ca/~frodo/cppdraft/n4659/html/rand.predef>
- [efron1979] B. Efron. Bootstrap methods: another look at the jackknife. *The Annals of Statistics* 7(1), 1–26, 1979. <https://doi.org/10.1214/aos/1176344552>
- [googlebench] Google. Benchmark user guide. <https://github.com/google/benchmark/blob/main/docs/user_guide.md>
- [hoefler2015] T. Hoefler, R. Belli. Scientific benchmarking of parallel computing systems: twelve ways to tell the masses when reporting performance results. *SC15*, 73:1–73:12, 2015. <https://doi.org/10.1145/2807591.2807644>
- [holm1979] S. Holm. A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics* 6(2), 65–70, 1979. <https://www.jstor.org/stable/4615733>
- [johnson2002] D. S. Johnson. A theoretician's guide to the experimental analysis of algorithms. Trong *Data Structures, Near Neighbor Searches, and Methodology: Fifth and Sixth DIMACS Implementation Challenges*, AMS, 2002.
- [mcgeoch2012] C. C. McGeoch. *A Guide to Experimental Algorithmics*. Cambridge University Press, 2012. <https://doi.org/10.1017/CBO9780511843747>
- [mytkowicz2009] T. Mytkowicz, A. Diwan, M. Hauswirth, P. F. Sweeney. Producing wrong data without doing anything obviously wrong! *ASPLOS*, 265–276, 2009. <https://doi.org/10.1145/1508244.1508275>
- [pythonrandom] Python documentation. random: Notes on reproducibility. <https://docs.python.org/3/library/random.html#notes-on-reproducibility>
