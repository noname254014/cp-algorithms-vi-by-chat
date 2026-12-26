# Ghi chú dịch thuật

## Phạm vi đợt này

- Người dùng yêu cầu chuyển ngữ toàn bộ kho theo nhiều đợt và chọn bắt đầu tại `src/index.md`.
- `src/index.md` là tệp khung MkDocs, chỉ chứa metadata và lệnh `{% include 'index_body' %}`. Tệp `src/index_body` trỏ đến `../README.md`; vì vậy nội dung cần dịch trong đợt này là README ở gốc kho, không phải chỉ vài dòng trong `src/index.md`.
- Chỉ tạo bản dịch và tài liệu hỗ trợ trong `translations/vi/`; không sửa hoặc ghi đè các tệp nguồn.
- Kho nguồn có giấy phép CC BY-SA 4.0. Bản dịch ghi công CP-Algorithms, liên kết giấy phép và nêu rõ đây là bản dịch không chính thức; không dịch thay thế văn bản pháp lý trong tệp `LICENSE`.

## Quyết định dịch thuật

- Dùng “lập trình thi đấu” nhất quán cho *competitive programming*.
- Dịch tên khái niệm thuật toán sang tiếng Việt; giữ nguyên tên riêng, tên tổ chức, tên nền tảng, URL, nhãn kỹ thuật và ký hiệu Markdown.
- Giữ nguyên các URL, đường dẫn, mã huy hiệu, tên tệp, `$\LaTeX$`, tên dịch vụ và tên riêng trong danh sách maintainer.
- Chuẩn hóa ngày tháng tiếng Anh sang cách ghi ngày tháng tiếng Việt mà không đổi giá trị ngày.
- Dịch *bounty* là “khoản thưởng” trong ngữ cảnh tài trợ thưởng cho bài viết. Không diễn giải đây là một chương trình hay nền tảng cụ thể.
- Giữ *upstream* bằng tiếng Anh vì đây là thuật ngữ Git dễ gây nhập nhằng nếu dịch tách khỏi ngữ cảnh kho nguồn.
- Giữ “MEX” và diễn giải ý nghĩa tiếng Việt ngay sau đó.
- README ghi nhãn liên kết là “Factoring Exponentiation”, nhưng bài được liên kết hiện có tiêu đề “Binary Exponentiation by Factoring”. Giữ nguyên nhãn trong README để không âm thầm sửa nguồn; ghi nhận sai khác này thay vì phỏng đoán cách dịch.
- Dùng “đồ thị co” cho *condensation graph* trong tiêu đề; thuật ngữ được dùng theo ngữ cảnh thành phần liên thông mạnh.
- Giữ nguyên giá trị metadata, lệnh, mã, HTML/JavaScript, cú pháp Markdown trong khối mã, nhãn thẻ `Original`/`Translated`, biến môi trường và URL trong hướng dẫn đóng góp.
- Dịch nhãn điều hướng nhưng giữ nguyên đường dẫn tệp tương đối, do đây là bản dịch độc lập chưa được tích hợp vào website MkDocs.
- Tệp `src/tags.md` có marker `<!-- material/tags -->` do plugin dùng để sinh nội dung; giữ nguyên marker và chỉ dịch tiêu đề/mô tả hiển thị.
- Tệp xem trước chứa JavaScript/HTML và ví dụ mã; giữ mã nguyên dạng thay vì dịch các chuỗi giao diện nằm trong mã.
- Bản dịch bài viết được lưu thành từng tệp trong `translations/vi/articles/`, theo cấu trúc thư mục của `src/`. Tệp `translated_vi.md` là bản tổng hợp lịch sử, không còn là nguồn đầu vào cho các bản dịch mới.
- Dùng “hệ tam phân cân bằng”, “mã Gray” và “submask” nhất quán trong các bài đại số; giải nghĩa submask ở lần đầu trong bài viết.
- Trong bài liệt kê submask, giữ nguyên cảnh báo vòng lặp vô hạn nếu không dừng tại mask 0; bảo toàn hai cách chứng minh $O(3^n)$ và các điều kiện duyệt.
- Với phương trình đồng dư, diễn đạt điều kiện tồn tại là $b$ phải chia hết cho $g=\gcd(a,n)$; phân biệt rõ trường hợp vô nghiệm và trường hợp có đúng $g$ nghiệm.
- Với bài về giai thừa, giữ ký hiệu $k_i^{p_i}$ và cực tiểu theo các số mũ; không đồng nhất trường hợp $k$ nguyên tố với trường hợp hợp số.
- Trong bài số lượng/tổng ước, dùng “đa tập” cho *multiset* và giữ nguyên các ký hiệu $d(n)$, $\sigma(n)$; bảo toàn điều kiện hai số nguyên tố cùng nhau trong định nghĩa hàm nhân tính.
- Bài sàng tuyến tính giữ nguyên ngưỡng tài nguyên mà tác giả nêu, biến `lp`/`pr`, mã C++ và trích dẫn thư mục; không biến khuyến nghị kinh nghiệm thành bảo đảm phổ quát.
- Với căn rời rạc, giữ nguyên giả thiết môđun $n$ là số nguyên tố, cách quy bài toán về logarit rời rạc, công thức sinh các nghiệm và mã nguồn; thuật ngữ baby-step giant-step được giữ kèm giải nghĩa.
- Ở bài căn nguyên thủy, diễn đạt “index of 1” theo ngữ cảnh là cấp nhân của phần tử modulo; câu về cận Shoup được dịch theo nghĩa tồn tại căn nguyên thủy có kích thước $O(\log^6 p)$, phù hợp với sắc thái mệnh đề trong nguồn.
- Bài Euclid mở rộng giữ riêng hai cách cài đặt đệ quy/lặp, các hệ số Bézout và các bất biến; không đổi mã truyền tham chiếu hoặc tuple.
- Bài Garner dùng “cơ số hỗn hợp” cho *mixed radix*; giữ nguyên hai ví dụ mã C++/Java và không thay đổi phần biểu diễn số bằng hệ đồng dư.
- Trong công thức biểu diễn cơ số hỗn hợp của nguồn, giữ nguyên cụm `\text{ with }` bên trong công thức để không thay đổi biểu thức; ý nghĩa điều kiện đã được nêu bằng tiếng Việt trong phần văn xuôi.
- Trong bài Euclid, diễn đạt đúng chiều chia hết: $k \mid a$ nghĩa là $a$ chia hết cho $k$; giữ quy ước $\gcd(0,0)=0$ của nguồn.
- Trong bài giai thừa modulo $p$, dùng “giai thừa đã hiệu chỉnh” cho *modified factorial* và “số mũ của $p$” cho *multiplicity of $p$* để tránh nhầm với bội số theo nghĩa số học; giữ nguyên định lý Wilson, công thức Legendre, ký hiệu và mã C++.
- Trong bài nghịch đảo modulo, giữ sự phân biệt giữa điều kiện khả nghịch tổng quát $\gcd(a,m)=1$ và phương pháp phép chia Euclid chỉ áp dụng trực tiếp khi modulo là số nguyên tố; giữ nguyên các cận độ phức tạp và mức độ bất định được nêu trong nguồn.
- Bài “Lũy thừa nhị phân bằng phân tích thừa số” được gắn nhãn `Original` trong nguồn nên giữ nguyên nhãn. Không diễn giải lại các phép biến đổi chuyên biệt cho nhóm nhân modulo $2^d$. Nguồn có chỗ không nhất quán ký hiệu trong câu định nghĩa bảng ($t_k$ nhưng biểu thức dùng $n$); bản dịch giữ nguyên và không tự đoán cách sửa. Tài liệu M30 được dẫn trong nguồn nhưng chưa xác minh độc lập.
- Bài “Phép nhân Montgomery” giữ nhãn `Original` và nguyên văn các khối mã/công thức. Nguồn nêu $0<n'<n$ cùng một đẳng thức Bézout trong khi phần cài đặt dùng nghịch đảo của $n$ modulo $r$; các điều kiện được nêu không nhất quán tổng quát. Ngoài ra, đoạn chuyển đổi nhanh gọi `mul`, còn cấu trúc trước đó khai báo `mult`. Giữ nguyên nguồn và ghi nhận hai điểm này, không tự ý sửa.
- Bài “Kiểm tra tính nguyên tố” giữ nhãn `Original`, mã kiểm tra 64 bit và tập cơ số xác định như trong nguồn cục bộ; phân biệt “chứng cứ” với “kẻ nói dối” cho phép thử Fermat và Miller–Rabin để không biến kết quả xác suất thành chứng minh.
- Bài “Phương trình Diophantine tuyến tính” giữ nguyên các khối mã, công thức và mệnh đề theo nguồn. Nguồn viết rằng nếu $a$ hoặc $b$ bằng $0$ thì bài toán chỉ có một nghiệm; phát biểu này không đúng nếu xét các cặp số nguyên $(x,y)$, vì khi phương trình có nghiệm thì biến không xuất hiện có thể nhận tùy ý vô số giá trị. Bản dịch giữ nguyên nội dung nguồn và ghi nhận đây là điểm cần thận trọng, không âm thầm hiệu đính.
- Bài “Định lý phần dư Trung Hoa” giữ nguyên mã C++ và các biểu thức, kể cả cụm `\text{ with }` trong công thức hệ cơ số hỗn hợp; điều kiện của các hệ số cũng được diễn giải bằng tiếng Việt ngay sau công thức.
- Bài “Hàm phi Euler” giữ nguyên các khối mã, công thức và liên kết bài tập. Điều kiện nguyên tố cùng nhau của định lý Euler được làm rõ bằng văn xuôi; các biểu thức gốc không bị thay đổi.
- Bài “Lũy thừa nhị phân” giữ nguyên mã và các ma trận/công thức nguồn; dịch văn xuôi về tính kết hợp, lũy thừa modulo và các ứng dụng. Các điều kiện của định lý Fermat và định lý Euler được nêu rõ theo ngữ cảnh.
- Bài “Số học độ chính xác tùy ý” giữ nguyên toàn bộ các khối mã C++ và hướng lưu chữ số từ ít có nghĩa đến nhiều có nghĩa; phân biệt biểu diễn phân tích thừa số, biểu diễn theo phần dư và số học phân số.
- Bài “Logarit rời rạc” giữ nguyên các cài đặt baby-step giant-step và biểu thức modulo. Bản dịch giữ sắc thái rằng nghiệm không phải lúc nào cũng tồn tại, phân biệt nghiệm bất kỳ với nghiệm nhỏ nhất, và nêu riêng quy ước $0^0$ của nguồn.
- Bài “Dãy Fibonacci” giữ nguyên các khối mã, công thức và chỉ số. Mô tả mã Fibonacci theo định lý Zeckendorf được diễn đạt để phân biệt bit biểu diễn với bit đánh dấu kết thúc.
- Bài “Thao tác bit” được gắn nhãn `Original` trong nguồn. Giữ nguyên các ví dụ biểu diễn bit, mã C++ và các tên API; dịch riêng phần giải thích thuật toán.
- Bài “Sàng Eratosthenes” giữ nguyên năm khối mã, công thức và liên kết bài tập. Đường dẫn hình minh họa được điều chỉnh tương đối đến ảnh nguồn để ảnh hiển thị từ thư mục bản dịch. Nguồn có lỗi gõ `p\ is\ prime` trong một biểu thức và dùng các xấp xỉ trong chứng minh độ phức tạp; giữ nguyên biểu thức và mức độ lập luận, không thay bằng một chứng minh khác.
- Bài “Phân số liên tục” được gắn nhãn `Original` trong nguồn. Giữ nguyên 19 khối mã C++/Python, công thức, hình minh họa và URL. Dùng “hội tụ”, “hội tụ bán phần” và “thương đầy đủ” nhất quán; các đoạn chứng minh và ví dụ nâng cao được dịch đầy đủ, không giản lược.
- Bài “Phân tích thừa số nguyên” được gắn nhãn `Original` trong nguồn. Giữ nguyên 11 khối mã C++/giả mã và công thức; chuyển đường dẫn hình Pollard rho sang ảnh nguồn tương đối để hiển thị trong tài liệu tổng hợp. Giữ rõ tính xác suất và khả năng không tìm được thừa số của các phương pháp Pollard.
- Bài “Biến đổi Fourier nhanh” giữ nguyên sáu khối mã, công thức và liên kết bài tập. Dùng “biến đổi Fourier rời rạc (DFT)”, “biến đổi Fourier nhanh (FFT)” và “biến đổi số học (NTT)” nhất quán. Các thông tin lịch sử và giới hạn độ chính xác được trình bày như trong bài nguồn, không xác minh độc lập ngoài nguồn CP-Algorithms.
- Bài “Phép toán trên đa thức và chuỗi” dùng “chuỗi lũy thừa hình thức”, “tích chập”, “phép chia Euclid”, “phương pháp Newton”, “phép nâng Hensel” và “tính giá trị tại nhiều điểm” nhất quán; giữ tên `resultant`, Chirp-z và half-GCD khi chưa có cách dịch tiếng Việt đủ thống nhất. Giữ nguyên hai khối mã C++ và các công thức theo nguồn.
- Công thức resultant trong nguồn có vẻ không nhất quán ở số mũ/tên hệ số của biểu thức giữa: nguồn ghi $b_m^n a_m^n$, trong khi biểu thức cuối dùng $a_n^m$. Bản dịch giữ nguyên công thức và ghi nhận đây là điểm cần xác minh, không tự hiệu đính.
- Bài “Ngăn xếp cực tiểu / hàng đợi cực tiểu” giữ nguyên 16 khối mã C++, phân biệt phương pháp hàng đợi đơn điệu có loại bỏ phần tử với cách mô phỏng bằng hai ngăn xếp lưu cực tiểu; giữ điều kiện so sánh nghiêm ngặt và lập luận mỗi phần tử được thêm/xóa hữu hạn lần.
- Bài “Sparse table” giữ nhãn `Original`, nguyên văn tám khối mã cùng thuộc tính khối, công thức RMQ, liên kết benchmark và danh sách bài tập; dùng “hàm lũy đẳng” cho *idempotent function* và phân biệt truy vấn tổng $O(\log n)$ với RMQ $O(1)$.
- Bài “Cấu trúc hợp nhất tập rời nhau” giữ 12 khối mã C++ và các mức độ chắc chắn về độ phức tạp như nguồn; điều chỉnh đường dẫn hai ảnh và các liên kết đồ thị sang đường dẫn tương đối trong kho. Giữ nguyên câu hỏi biên tập của nguồn về việc tách đoạn kiểm tra tính hai phía.
- Bài “Cây Fenwick” giữ 10 khối mã/mã giả cùng thuộc tính khối, giữ hai cách đánh chỉ số và giới hạn của truy vấn cực tiểu; đổi đường dẫn ảnh sang ảnh nguồn trong kho. Bài nghiên cứu về RMQ bằng BIT được dẫn trong nguồn nhưng chưa được đọc độc lập.
- Bài “Phân rã căn bậc hai” giữ nguyên bốn khối mã C++, ký hiệu và danh sách bài tập; dịch *Mo's algorithm* là “thuật toán Mo” và giữ “mode” kèm giải thích. Không tự bổ sung chi tiết cho các ứng dụng mà nguồn chỉ nêu khái quát.
- Bài “Cây đoạn” giữ nguyên 23 khối mã, công thức toán học và các liên kết; dùng “cây đoạn”, “đẩy lười”, “cây đoạn bền vững” và “cây đoạn động” nhất quán. Nguồn dùng cả quy ước đoạn nửa kín $[l,r)$ lẫn đoạn đóng $[l..r]$ ở các phần khác nhau; bản dịch giữ từng quy ước theo ngữ cảnh, không tự chuẩn hóa.
- Bài “Treap” giữ nguyên chín khối mã, công thức, URL và thuộc tính `data-toc-label`; dùng “độ ưu tiên”, “tách/gộp” và “implicit treap” nhất quán. Nguồn vừa liệt kê thao tác Build trong $O(N)$, vừa mô tả cách dựng bằng $N$ lần Insert trong $O(N\log N)$; giữ cả hai phát biểu và dịch riêng phương pháp dựng ngoại tuyến tuyến tính được trình bày sau đó. Tên “Raimund Siedel” được giữ theo chính tả trong nguồn.
- Bài “Sqrt Tree” giữ nhãn `Original`, các khối fenced, công thức, phép toán `op` và biến/định danh trong mã; giữ tên cấu trúc bằng tiếng Anh để phân biệt với phân rã căn bậc hai. Ở mô tả cách thứ nhất của cập nhật đoạn, nguồn ghi $O(\sqrt{n}$ với dấu ngoặc tròn chưa đóng; bản dịch thêm dấu đóng hiển nhiên để ký hiệu hợp lệ và ghi nhận đây là hiệu đính trình bày, không thay đổi độ phức tạp.
- Bài “Randomized Heap” giữ hai khối mã cùng thuộc tính fence và toàn bộ bất đẳng thức trong chứng minh; phân biệt kỳ vọng độ dài đường đi với xác suất vượt ngưỡng và giới hạn số bước theo xác suất.
- Bài “Xóa phần tử khỏi cấu trúc dữ liệu trong $O(T(n)\log n)$” giữ nhãn `Original`, mã DSU có rollback và điều kiện độ phức tạp $O(T(n))$ thực sự; ghi rõ rollback làm mất hiệu lực của các bảo đảm độ phức tạp khấu hao như nguồn nêu.
- Bài “Giới thiệu về quy hoạch động” giữ nhãn `Original`, sáu khối mã, công thức Fibonacci, bảng bài toán kinh điển và các liên kết nội bộ; phân biệt memo hóa với ghi nhớ thông thường, top-down với bottom-up.
- Bài “Bài toán ba lô” giữ năm khối mã và công thức chuyển trạng thái; nhấn mạnh chiều duyệt giảm dần cho ba lô 0-1 và tăng dần cho ba lô không giới hạn. Các liên kết nội bộ đến bài tiên quyết và hàng đợi được đổi sang tệp nguồn trong kho, còn URL bài tập được giữ nguyên.
- Bài “Dãy con tăng dài nhất” giữ năm khối mã, các công thức và thuộc tính `data-toc-label`; dùng “tăng nghiêm ngặt”, “không giảm” và “khôi phục dãy con” nhất quán. Nguồn mô tả việc tìm phần tử đầu tiên **lớn hơn nghiêm ngặt** bằng tìm kiếm nhị phân nhưng mã dùng `lower_bound` (tìm phần tử không nhỏ hơn); giữ nguyên mã và ghi nhận sai khác này.
- Bài “Quy hoạch động chia để trị” giữ nhãn `Original`, truy hồi, bất đẳng thức và khối mã có thuộc tính fence; duy trì nhất quán các thuật ngữ “điều kiện đơn điệu”, “điểm chia tối ưu” và “bất đẳng thức tứ giác”.

## Điểm mơ hồ và giới hạn

- README mô tả các khoản thưởng cho bài viết nhưng không giải thích cơ chế tài trợ, nên bản dịch giữ cách diễn đạt tổng quát.
- Tỷ lệ trên huy hiệu tiến độ dịch là nội dung động từ một URL ngoài; giữ nguyên mã huy hiệu và không diễn giải con số thành tiến độ dịch tiếng Việt.
- Trang web đang xuất bản có thể hiển thị khác README trong kho do được dựng/cập nhật riêng. Bản dịch này ưu tiên bản nguồn cục bộ được `src/index.md` nhúng.
- README ghi ngày bài Stoer–Wagner là 9 tháng 6 năm 2026, trong khi trang bài viết hiện ghi ngày tạo là 10 tháng 6 năm 2026. Bản dịch giữ ngày của README; chưa đủ căn cứ để kết luận hai ngày này cùng biểu thị một sự kiện.
- Đối chiếu dấu nguồn cùng các tiêu đề không có dấu nguồn trong `translated_vi.md` ban đầu ghi nhận 30 bài đại số, 10 bài cấu trúc dữ liệu và bốn bài quy hoạch động đã dịch (44 bài tổng cộng). Các bản dịch này đã được tách thành tệp riêng dưới `articles/`; danh sách chính xác theo đường dẫn nằm trong `translation_progress.md`. Tiến độ của các đợt dịch tiếp theo được cập nhật theo tệp thực tế.
