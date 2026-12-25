# Thuật toán cho Lập trình Thi đấu

<!-- vi:them -->
> **Bản dịch tiếng Việt không chính thức** của [cp-algorithms](https://cp-algorithms.com/), do AI dịch. Nội dung gốc thuộc về các tác giả cp-algorithms, theo giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), và bản dịch dùng cùng giấy phép. Phần đã dịch và đã soát: [vi/PROGRESS.md](https://github.com/noname254014/cp-algorithms-vi-by-chat/blob/main/vi/PROGRESS.md). Trang chưa dịch vẫn là tiếng Anh.
<!-- /vi:them -->

[![Contributors](https://img.shields.io/github/contributors/cp-algorithms/cp-algorithms.svg)](https://github.com/cp-algorithms/cp-algorithms/graphs/contributors)
[![Pull Requests](https://img.shields.io/github/issues-pr/cp-algorithms/cp-algorithms.svg)](https://github.com/cp-algorithms/cp-algorithms/pulls)
[![Closed Pull Requests](https://img.shields.io/github/issues-pr-closed/cp-algorithms/cp-algorithms.svg)](https://github.com/cp-algorithms/cp-algorithms/pulls?q=is%3Apr+is%3Aclosed)
[![Build](https://img.shields.io/github/actions/workflow/status/cp-algorithms/cp-algorithms/test.yml)](https://github.com/cp-algorithms/cp-algorithms/actions?query=branch%3Amain+workflow%3Atest)
[![Translation Progress](https://img.shields.io/badge/translation_progress-89.0%25-yellowgreen.svg)](https://github.com/cp-algorithms/cp-algorithms/wiki/Translation-Progress)

Dự án này dịch [e-maxx.ru/algo](https://e-maxx.ru/algo) sang tiếng Anh.
Nội dung mô tả các thuật toán và cấu trúc dữ liệu phổ biến trong lập trình thi đấu.
Chúng tôi cũng mở rộng các bài đã dịch và bổ sung bài mới.

Chúng tôi là một trang web không quảng cáo, do tình nguyện viên vận hành và miễn phí cho mọi người. Người dùng có thể đóng góp bài viết hoặc tài trợ tiền thưởng cho các bài viết để trang bao quát được nhiều thuật toán hơn. Chúng tôi rất trân trọng sự giúp đỡ của bạn.

Các trang đã biên dịch được đăng tại [https://cp-algorithms.com/](https://cp-algorithms.com/).

## Trở thành người đóng góp

- [Cách đóng góp](https://cp-algorithms.com/contrib.html)
- [Quy tắc ứng xử](https://cp-algorithms.com/code_of_conduct.html)
- [Xem trước bài viết](https://cp-algorithms.com/preview.html)

## Tài trợ cho chúng tôi

- [Trở thành nhà tài trợ](https://github.com/sponsors/cp-algorithms)

## Nhật ký thay đổi

- Tháng 12/2026: [Xem trước bài viết](https://cp-algorithms.com/preview.html) nay hiển thị Markdown ngay trên trình duyệt trong lúc bạn gõ. Bạn có thể cuộn phần nguồn và phần xem trước cùng lúc, và lưu bản xem trước thành PDF.
- Tháng 8/2025: Đại tu [hệ thống quyên góp](https://github.com/sponsors/cp-algorithms) của CP-Algorithms. Hãy cân nhắc ủng hộ để chúng tôi có thể phát triển!
- Tháng 8/2025: Mở [máy chủ Discord](https://discord.gg/HZ5AecN3KX)!
- Tháng 10/2024: Chào mừng những người bảo trì mới: [jxu](https://github.com/jxu), [mhayter](https://github.com/mhayter) và [kostero](https://github.com/kostero)!
- 15/10/2024: Bản sao (mirror) chạy trên GitHub Pages hiện được phục vụ tại [https://gh.cp-algorithms.com/](https://gh.cp-algorithms.com/), và một thư viện lập trình thi đấu bổ trợ có tại [https://lib.cp-algorithms.com/](https://lib.cp-algorithms.com/).
- 16/7/2024: Đại tu bài [Tìm thành phần liên thông mạnh / Dựng đồ thị cô đọng](https://cp-algorithms.com/graph/strongly-connected-components.html).
- 26/6/2023: Thêm nguồn cấp RSS tự động cho [bài viết mới](https://cp-algorithms.com/feed_rss_created.xml) và [bài viết được cập nhật](https://cp-algorithms.com/feed_rss_updated.xml).
- 20/12/2022: Tên kho mã và tổ chức sở hữu đã được đổi! Kho hiện nằm tại [https://github.com/cp-algorithms/cp-algorithms](https://github.com/cp-algorithms/cp-algorithms). Nếu bạn có kho mã cục bộ, nên cập nhật liên kết upstream.
- 31/10/2022: Nay đã có thể chọn và sao chép mã nguồn $\LaTeX$ của công thức trong các bài viết.
- 8/6/2022: Đã bật thẻ (tag). Mỗi bài nay được gắn thẻ là bài dịch hoặc bài gốc. Mọi thẻ được liệt kê trong [chỉ mục thẻ](https://cp-algorithms.com/tags.html). Với bài dịch, bấm vào thẻ `From: X` sẽ dẫn tới bài gốc.
- 7/6/2022: Mỗi trang được theo dõi ngày commit cuối và danh sách tác giả kèm tỷ lệ đóng góp.
- 5/6/2022: Bật tab nội dung và thanh điều hướng bên. Phần điều hướng được chuyển sang một [trang riêng](https://cp-algorithms.com/navigation.html), và cấu trúc của nó cần được chỉnh trong [navigation.md](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/navigation.md) mỗi khi có bài mới hoặc bài cũ bị di chuyển.
- 16/1/2022: Chuyển sang trình tạo trang [MkDocs](https://www.mkdocs.org/) với giao diện [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/), giúp trang web trông hiện đại hơn, có thêm vài tính năng mới (chế độ tối, tìm kiếm tốt hơn, ...), ổn định hơn (về việc hiển thị công thức toán) và giúp việc đóng góp dễ dàng hơn.

### Bài viết mới

- (9/6/2026) [Lát cắt nhỏ nhất - Thuật toán Stoer-Wagner](https://cp-algorithms.com/graph/stoer_wagner_mincut.html)
- (28/3/2026) [Phân tách trọng tâm (Centroid Decomposition)](https://cp-algorithms.com/graph/centroid_decomposition.html)
- (19/8/2025) [Đường tròn bao nhỏ nhất](https://cp-algorithms.com/geometry/enclosing-circle.html)
- (21/5/2025) [Mô phỏng luyện kim (Simulated Annealing)](https://cp-algorithms.com/num_methods/simulated_annealing.html)
- (12/7/2024) [Khoảng cách Manhattan](https://cp-algorithms.com/geometry/manhattan-distance.html)
- (8/6/2024) [Bài toán cái túi](https://cp-algorithms.com/dynamic_programming/knapsack.html)
- (28/1/2024) [Nhập môn quy hoạch động](https://cp-algorithms.com/dynamic_programming/intro-to-dp.html)
- (8/12/2023) [Thuật toán Hungary](https://cp-algorithms.com/graph/hungarian-algorithm.html)
- (10/9/2023) [Thuật toán Rùa và Thỏ](https://cp-algorithms.com/others/tortoise_and_hare.html)
- (12/7/2023) [Tìm các mặt của đồ thị phẳng](https://cp-algorithms.com/geometry/planar.html)
- (18/4/2023) [Thao tác trên bit](https://cp-algorithms.com/algebra/bit-manipulation.html)
- (17/10/2022) [Tìm kiếm nhị phân](https://cp-algorithms.com/num_methods/binary_search.html)
- (17/10/2022) [MEX (phần tử nhỏ nhất không xuất hiện trong mảng)](https://cp-algorithms.com/sequences/mex.html)
- (12/5/2022) [Phân tích thừa số để tính lũy thừa](https://cp-algorithms.com/algebra/factoring-exp.html)
- (7/5/2022) [Tối ưu Knuth](https://cp-algorithms.com/dynamic_programming/knuth-optimization.html)
- (31/3/2022) [Liên phân số](https://cp-algorithms.com/algebra/continued-fractions.html)

Toàn bộ cập nhật: [Lịch sử commit](https://github.com/cp-algorithms/cp-algorithms/commits/main)

Toàn bộ bài viết: [Mục lục](https://cp-algorithms.com/navigation.html)

