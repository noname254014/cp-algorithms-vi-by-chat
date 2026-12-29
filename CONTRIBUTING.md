---
search:
  exclude: true
---

# Cách đóng góp

Bất kỳ ai có [tài khoản GitHub](https://github.com) đều có thể đóng góp. Bạn có thể sửa lỗi chính tả, cải thiện một bài viết hoặc thêm bài viết mới. Gửi thay đổi của bạn dưới dạng pull request tới [kho lưu trữ cp-algorithms](https://github.com/cp-algorithms/cp-algorithms).

Các trang được biên dịch và xuất bản tại [https://cp-algorithms.com](https://cp-algorithms.com).

## Các bước đóng góp

Làm theo các bước sau để bắt đầu đóng góp:

1. **Tìm bài viết bạn muốn cải thiện**. Nhấp vào biểu tượng bút chì (:material-pencil:) bên cạnh tiêu đề bài viết.
2. **Fork kho lưu trữ** nếu được yêu cầu. Việc này tạo một bản sao của kho lưu trữ trong tài khoản GitHub của bạn.
3. **Thực hiện thay đổi** trực tiếp trong trình soạn thảo GitHub hoặc clone kho lưu trữ về để làm việc cục bộ.
4. **Xem trước thay đổi** bằng [trang xem trước](preview.md) để đảm bảo chúng hiển thị đúng.
5. **Commit thay đổi** bằng cách nhấp nút _Propose changes_.
6. **Tạo Pull Request (PR)** bằng cách nhấp _Compare & pull request_.
7. **Chờ duyệt**. Một maintainer xem xét từng pull request. Việc duyệt có thể mất từ vài ngày đến vài tuần.

### Thực hiện thay đổi lớn hơn

Nếu bạn dự định thực hiện các thay đổi đáng kể hơn, chẳng hạn thêm bài viết mới hoặc sửa nhiều file:

- **Fork dự án** bằng quy trình Git truyền thống (tạo một nhánh cho thay đổi của bạn).
- **Chỉnh sửa file cục bộ hoặc trong giao diện GitHub**.
- **Gửi pull request** với các cập nhật của bạn.

Mới với pull request? Đọc [Cách đóng góp cho mã nguồn mở](https://opensource.guide/how-to-contribute/).

### Cập nhật các chỉ mục

Khi bạn thêm bài viết mới hoặc sắp xếp lại các bài viết hiện có, hãy nhớ cập nhật các file sau:

- **[navigation.md](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/navigation.md)**: Cập nhật danh sách tất cả các bài viết.
- **[README.md](https://github.com/cp-algorithms/cp-algorithms/blob/main/README.md)**: Cập nhật danh sách các bài viết mới trên trang chính.

## Cú pháp bài viết

Ta dùng [Markdown](https://daringfireball.net/projects/markdown) để định dạng bài viết. Các bài viết được render bằng [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/), cung cấp nhiều tính linh hoạt. Dưới đây là một số tính năng chính:

- **Công thức toán**: Dùng [MathJax](https://squidfunk.github.io/mkdocs-material/reference/mathjax/#usage) cho các phương trình. Nhớ để một dòng trống trước và sau mọi khối toán `$$`.
- **Khối mã**: [Khối mã](https://squidfunk.github.io/mkdocs-material/reference/code-blocks/#usage) rất tốt để thêm đoạn mã vào bài viết.
- **Admonition**: Dùng [admonition](https://squidfunk.github.io/mkdocs-material/reference/admonitions/#usage) cho nội dung đặc biệt, chẳng hạn định lý hoặc ví dụ.
- **Tab**: Tổ chức nội dung bằng [content tabs](https://squidfunk.github.io/mkdocs-material/reference/content-tabs/#usage).
- **Bảng**: Dùng [bảng dữ liệu](https://squidfunk.github.io/mkdocs-material/reference/data-tables/#usage) để tổ chức thông tin.

Không phải mọi tính năng của Material for MkDocs đều được bật trên trang này. Hãy kiểm tra trang của bạn trong [xem trước](preview.md) trước khi gửi.

### Đặt tiêu đề HTML

Theo mặc định, tiêu đề đầu tiên (`# header`) của bài viết sẽ được dùng làm tiêu đề HTML. Nếu tiêu đề của bạn chứa công thức hoặc văn bản phức tạp, bạn có thể đặt tiêu đề thủ công:

```markdown
---
title: Alternative HTML Title
---
# Proof of $a^2 + b^2 = c^2$
```

### Xử lý chuyển hướng

Nếu bạn di chuyển hoặc đổi tên một bài viết, hãy nhớ thiết lập chuyển hướng. Một file chuyển hướng sẽ trông như sau:

```md
<meta http-equiv="refresh" content="0; url=../new-section/new-article.html">
# Article Name
This article has been moved to a [new location](new-section/new-article.md).
```

### Duy trì liên kết anchor

Nếu bạn đổi tên một mục, các liên kết đến anchor cũ của nó (`/article.html#old-section-title`) sẽ ngừng hoạt động. Để giữ chúng hoạt động, hãy thêm anchor cũ bằng tay:

```html
<div id="old-section-title"></div>
```

Các liên kết hiện có sẽ tiếp tục hoạt động sau khi tiêu đề mục thay đổi.

### Thẻ bài viết

Ta dùng thẻ để phân biệt nội dung gốc và các bài viết đã dịch. Thêm thẻ phù hợp ở đầu bài viết của bạn:

- **Đối với bài viết gốc**:

    ```md
    ---
    tags:
        - Original
    ---
    ```

- **Đối với bài viết đã dịch**:

    ```md
    ---
    tags:
        - Translated
    e_maxx_link: <original-link>
    ---
    ```

    Thay `<original-link>` bằng phần cuối của URL (ví dụ, với `http://e-maxx.ru/algo/euler_function`, dùng `euler_function`).

## Quy ước

Ta tuân theo một số quy ước trên toàn dự án. Ví dụ, ta đã thống nhất dùng ký hiệu `\binom{n}{k}` cho hệ số nhị thức thay vì `C_n^k` như nêu trong [issue #83](https://github.com/cp-algorithms/cp-algorithms/issues/83). Cách thứ nhất render thành $\binom{n}{k}$ và là quy ước phổ quát hơn. Cách thứ hai sẽ render thành $C_n^k$.

## Thêm bài toán

Trước khi thêm một bài toán, hãy kiểm tra xem kỹ thuật của bài viết có phải là một phần hữu ích trong lời giải của nó không. Kiểm tra rằng danh sách chưa dạy cùng ý tưởng đó. Xếp bài toán theo độ khó nếu có thể. Nếu không thể, cứ thêm nó, và một maintainer có thể sắp xếp lại danh sách sau.

## Thiết lập phát triển cục bộ

Bạn có thể xem trước thay đổi cục bộ trước khi đẩy lên GitHub. Để làm điều này:

1. Clone kho lưu trữ:

    ```console
    git clone https://github.com/cp-algorithms/cp-algorithms.git && cd cp-algorithms
    ```

2. Cài đặt phụ thuộc và phục vụ trang:

    ```console
    scripts/install-zensical.sh # requires pip
    python3 scripts/editor/build.py # only if you need the browser editor
    zensical serve
    ```

   Việc này sẽ chạy trang cục bộ để bạn có thể xem trước thay đổi của mình.

### Ngày trang và người đóng góp

Bản build thêm ngày "Last update" và "Created" của mỗi bài viết cùng danh sách người đóng góp sau khi Zensical đã render trang. Cùng bước đó cũng đặt ngày cho các feed RSS. Để xem chúng cục bộ, chạy lệnh này sau `zensical build`:

```console
python3 scripts/page_meta.py public
```

Đặt `GITHUB_TOKEN` để hiển thị tài khoản GitHub cho các tác giả chưa có trong `authors.json`. Không có nó, các tác giả đó được hiển thị bằng tên git của họ.

## Kiểm thử đoạn mã

Mỗi đoạn mã thực thi mới hoặc thay đổi cần một bài kiểm thử trong thư mục `test`.

1. Đặt tên cho đoạn mã:
````
```{.cpp file=snippet-name}
// code here
```
````
2. Chạy `extract_snippets.py` từ thư mục `test`. Nó trích xuất các đoạn mã có tên thành các file header.
3. Tạo một file kiểm thử include các header này và kiểm tra hành vi của chúng.
4. Chạy các bài kiểm thử C++ bằng script `test.sh`:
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

Ngoài ra, tất cả các pull request sẽ được kiểm thử tự động qua [GitHub Actions](https://github.com/cp-algorithms/cp-algorithms/actions).
