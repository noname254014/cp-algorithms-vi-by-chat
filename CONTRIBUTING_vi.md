---
search:
  exclude: true
---

# Cách đóng góp

Bất kỳ ai có [tài khoản GitHub](https://github.com) đều có thể đóng góp. Bạn có thể sửa lỗi chính tả, cải thiện một bài viết hoặc thêm bài mới. Gửi thay đổi của bạn dưới dạng pull request tới [repository cp-algorithms](https://github.com/cp-algorithms/cp-algorithms).

Các trang được biên dịch và xuất bản tại [https://cp-algorithms.com](https://cp-algorithms.com).

## Các bước đóng góp

Làm theo các bước sau để bắt đầu đóng góp:

1. **Tìm bài viết bạn muốn cải thiện**. Nhấp vào biểu tượng bút chì (:material-pencil:) cạnh tiêu đề bài viết.
2. **Fork repository** nếu được yêu cầu. Thao tác này tạo một bản sao của repository trong tài khoản GitHub của bạn.
3. **Thực hiện thay đổi** trực tiếp trong trình soạn thảo GitHub hoặc clone repository về máy để làm việc cục bộ.
4. **Xem trước thay đổi** bằng [trang xem trước](preview.md) để đảm bảo chúng hiển thị đúng.
5. **Commit thay đổi** bằng cách nhấp nút _Propose changes_.
6. **Tạo Pull Request (PR)** bằng cách nhấp _Compare & pull request_.
7. **Chờ review**. Một maintainer sẽ xem xét từng pull request. Quá trình review có thể mất từ vài ngày đến vài tuần.

### Thực hiện thay đổi lớn hơn

Nếu bạn dự định thực hiện các thay đổi đáng kể hơn, chẳng hạn thêm bài viết mới hoặc sửa nhiều tệp:

- **Fork project** theo quy trình Git truyền thống (tạo nhánh cho thay đổi của bạn).
- **Chỉnh sửa tệp cục bộ hoặc trong giao diện GitHub**.
- **Gửi pull request** với các cập nhật của bạn.

Mới làm quen với pull request? Đọc [How to Contribute to Open Source](https://opensource.guide/how-to-contribute/).

### Cập nhật các chỉ mục

Khi bạn thêm bài viết mới hoặc sắp xếp lại các bài hiện có, hãy nhớ cập nhật các tệp sau:

- **[navigation.md](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/navigation.md)**: Cập nhật danh sách tất cả bài viết.
- **[README.md](https://github.com/cp-algorithms/cp-algorithms/blob/main/README.md)**: Cập nhật danh sách bài viết mới trên trang chính.

## Cú pháp bài viết

Chúng tôi dùng [Markdown](https://daringfireball.net/projects/markdown) để định dạng bài viết. Bài viết được kết xuất bằng [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/), cung cấp nhiều tính linh hoạt. Dưới đây là một số tính năng chính:

- **Công thức toán**: Dùng [MathJax](https://squidfunk.github.io/mkdocs-material/reference/mathjax/#usage) cho các phương trình. Đảm bảo để một dòng trống trước và sau mọi khối toán `$$`.
- **Khối mã**: [Code blocks](https://squidfunk.github.io/mkdocs-material/reference/code-blocks/#usage) rất hữu ích để thêm đoạn mã vào bài viết.
- **Admonition**: Dùng [admonitions](https://squidfunk.github.io/mkdocs-material/reference/admonitions/#usage) cho nội dung đặc biệt, chẳng hạn định lý hoặc ví dụ.
- **Tabs**: Tổ chức nội dung bằng [content tabs](https://squidfunk.github.io/mkdocs-material/reference/content-tabs/#usage).
- **Bảng**: Dùng [data tables](https://squidfunk.github.io/mkdocs-material/reference/data-tables/#usage) để tổ chức thông tin.

Không phải mọi tính năng của Material for MkDocs đều được bật trên site này. Hãy kiểm tra trang của bạn trong [xem trước](preview.md) trước khi gửi.

### Đặt tiêu đề HTML

Mặc định, header đầu tiên (`# header`) của bài viết sẽ được dùng làm tiêu đề HTML. Nếu header của bạn chứa công thức hoặc văn bản phức tạp, bạn có thể đặt tiêu đề thủ công:

```markdown
---
title: Tiêu đề HTML thay thế
---
# Chứng minh $a^2 + b^2 = c^2$
```

### Xử lý redirect

Nếu bạn di chuyển hoặc đổi tên bài viết, hãy nhớ thiết lập redirect. Tệp redirect sẽ có dạng như sau:

```md
<meta http-equiv="refresh" content="0; url=../new-section/new-article.html">
# Tên bài viết
Bài viết này đã được chuyển đến [vị trí mới](new-section/new-article.md).
```

### Duy trì anchor link

Nếu bạn đổi tên một mục, các liên kết tới anchor cũ (`/article.html#old-section-title`) sẽ ngừng hoạt động. Để giữ chúng hoạt động, thêm anchor cũ thủ công:

```html
<div id="old-section-title"></div>
```

Các liên kết hiện có sẽ tiếp tục hoạt động sau khi tiêu đề mục thay đổi.

### Thẻ bài viết

Chúng tôi dùng thẻ để phân biệt nội dung nguyên bản và bài viết đã dịch. Thêm thẻ phù hợp ở đầu bài viết:

- **Với bài viết nguyên bản**:

    ```md
    ---
    tags:
        - Original
    ---
    ```

- **Với bài viết đã dịch**:

    ```md
    ---
    tags:
        - Translated
    e_maxx_link: <original-link>
    ---
    ```

    Thay `<original-link>` bằng phần cuối của URL (ví dụ, với `http://e-maxx.ru/algo/euler_function`, dùng `euler_function`).

## Quy ước

Chúng tôi tuân theo một số quy ước trong toàn project. Ví dụ, chúng tôi thống nhất dùng ký hiệu `\binom{n}{k}` cho hệ số nhị thức thay vì `C_n^k` như nêu trong [issue #83](https://github.com/cp-algorithms/cp-algorithms/issues/83). Cách thứ nhất hiển thị là $\binom{n}{k}$ và là quy ước phổ quát hơn. Cách thứ hai sẽ hiển thị là $C_n^k$.

## Thêm bài tập

Trước khi thêm một bài tập, hãy kiểm tra kỹ thuật của bài viết có phải là một phần hữu ích trong lời giải hay không. Kiểm tra danh sách chưa dạy cùng ý tưởng đó. Xếp bài tập theo độ khó nếu có thể. Nếu không, cứ thêm vào, maintainer có thể sắp xếp lại danh sách sau.

## Cài đặt môi trường phát triển cục bộ

Bạn có thể xem trước thay đổi cục bộ trước khi push lên GitHub. Để làm điều này:

1. Clone repository:

    ```console
    git clone https://github.com/cp-algorithms/cp-algorithms.git && cd cp-algorithms
    ```

2. Cài đặt dependencies và chạy site:

    ```console
    scripts/install-zensical.sh # requires pip
    zensical serve
    ```

   Lệnh này sẽ chạy site cục bộ để bạn xem trước thay đổi.

### Ngày trang và người đóng góp

Bản build thêm ngày "Cập nhật lần cuối" và "Được tạo" cùng danh sách người đóng góp của mỗi bài viết sau khi Zensical kết xuất site. Bước tương tự cũng gán ngày cho các RSS feed. Để xem chúng cục bộ, chạy lệnh này sau `zensical build`:

```console
python3 scripts/page_meta.py public
```

Đặt `GITHUB_TOKEN` để hiển thị tài khoản GitHub cho các tác giả chưa có trong `authors.json`. Nếu không có, các tác giả đó được hiển thị bằng tên git.

## Kiểm thử đoạn mã

Mỗi đoạn mã thực thi mới hoặc thay đổi cần có test trong thư mục `test`.

1. Đặt tên cho đoạn mã:
````
```{.cpp file=snippet-name}
// code here
```
````
2. Chạy `extract_snippets.py` từ thư mục `test`. Script này trích xuất các đoạn mã có tên thành file header.
3. Tạo file test include các header này và kiểm tra hành vi của chúng.
4. Chạy các test C++ bằng script `test.sh`:
    ```console
    cd test
    ./test.sh
    ```
    **Ví dụ kết quả:**
    ```
    Running test_aho_corasick.cpp - Passed in 635 ms
    Running test_balanced_brackets.cpp - Passed in 1390 ms
    Running test_burnside_tori.cpp - Passed in 378 ms
    ...
    67 PASSED in 49.00 seconds
    ```

Ngoài ra, tất cả pull request sẽ tự động được kiểm thử qua [GitHub Actions](https://github.com/cp-algorithms/cp-algorithms/actions).
