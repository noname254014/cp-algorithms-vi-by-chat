# Devin: đọc file này và làm theo

Bạn (Devin) là **người dịch**. Claude là **người soát**. Làm liên tục đến hết [hàng đợi](DEVIN_QUEUE.md), không chờ soát, không hỏi lại.

## 1. Luật cứng

- Làm trên `main`. **Không** merge, rebase hay cherry-pick nhánh `vi-by-chat-translation`: nó xóa `vi/` và đưa `src/` đã dịch về tiếng Anh. Chỉ lấy bản nháp qua `vi/import_draft.py`.
- Không `push --force`. Chỉ sửa file của gói đang nhận, và `vi/`.
- Không push được vào `main`: dùng nhánh `devin/vi`. Claude soát rồi merge vào `main`. Trước mỗi gói chạy `git fetch origin && git merge origin/main`.
- **Không dùng máy dịch** (Google Translate, DeepL hay script gọi chúng). Dịch từ bản tiếng Anh tại `vi/BASE`: `git show $(cat vi/BASE):src/…/bai.md`.
- **Không tóm tắt.** Một đoạn gốc là một đoạn dịch.
- Code, công thức, URL, anchor giữ nguyên. Bản gốc sai thì dịch đúng như gốc và thêm khối `vi:them`.
- Đọc [RULES.md](RULES.md) và [GLOSSARY.md](GLOSSARY.md) trước file đầu tiên.

## 2. Cài đặt (một lần mỗi phiên)

```bash
git checkout main && git pull --rebase
git fetch origin vi-by-chat-translation:refs/remotes/origin/vi-by-chat-translation
pip install "zensical==0.1.0" beautifulsoup4
```

Tên của bạn là `devin-1` (phiên chạy song song: `devin-2`, `devin-3`). Giữ một tên cả phiên.

## 3. Vòng làm việc

1. `git pull --rebase`, rồi đọc các file mới trong [reviews/](reviews/). Có lỗi CRITICAL hoặc HIGH của Claude thì sửa trước.
2. Nhận gói, commit và push **ngay** để phiên khác biết:

    ```bash
    python3 vi/tool.py next --who devin-1
    python3 vi/tool.py claim PXX --who devin-1
    git add vi && git commit -m "vi: nhận PXX" && git push
    ```

3. Với mỗi file trong gói, xem cột "Cách làm" trong [DEVIN_QUEUE.md](DEVIN_QUEUE.md):

    | Cách làm | Việc |
    |---|---|
    | NHẬP bản nháp rồi sửa | `python3 vi/import_draft.py FILE`, `python3 vi/tool.py anchor FILE`, `python3 vi/tool.py check FILE`, sửa mọi `LỖI`, đọc lại cả bài so với bản gốc |
    | DỊCH LẠI / DỊCH | `python3 vi/tool.py anchor FILE`, rồi tự dịch cả file từ bản gốc |
    | BỔ SUNG | Giữ file trên `main`, chỉ dịch phần còn thiếu |

4. Xong một file:

    ```bash
    python3 vi/tool.py done FILE --who devin-1     # còn LỖI thì chưa được tính
    git add FILE vi && git commit -m "vi: dịch ten-bai" && git pull --rebase && git push
    ```

5. Xong một gói: `zensical build --strict` phải qua, rồi `python3 vi/tool.py handoff PXX --who devin-1`, commit, push, **làm gói tiếp theo ngay**.

`vi/PROGRESS.md` bị xung đột thì chạy `python3 vi/tool.py status`, `git add vi/PROGRESS.md`, `git rebase --continue`.

## 4. Lỗi đã gặp ở đợt trước (Claude sẽ soát đúng các lỗi này)

| Sai | Đúng |
|---|---|
| chuỗi `"abacaba"` thành "bàn tính" | chuỗi ví dụ giữ nguyên |
| convex hull → "thân lồi" | bao lồi |
| current point → "dòng điện" | điểm hiện tại |
| ties are broken → "mối nối bị đứt" | khi bằng nhau thì xét theo … |
| shortest path → "đường dẫn ngắn nhất" | đường đi ngắn nhất |
| trivial → "tầm thường" | đơn giản, trực tiếp |
| "we" → "chúng tôi" | "ta" |
| `$x$` thành `` $x` `` | giữ đúng dấu `$` |
| sửa code gốc cho "đúng", thêm đoạn tự viết | giữ nguyên; ghi chú trong khối `vi:them` |
| ghi chú "lỗi bản gốc" suy đoán hoặc dài dòng | chỉ ghi khi đã kiểm chứng, 1–2 câu; đọc lại giả định của bài trước khi kết luận |
| bàn giao để trống | điền file đã xong, chỗ còn dở |
| "fact" → "sự kiện" | điều, điều kiện, tính chất |
| "apparently" → "rõ ràng" | có vẻ |
| "do not interest us" → "không quan tâm đến chúng ta" | ta không quan tâm (xác định đúng chủ ngữ) |
| "bit is set" → "bit được đặt" | bit bằng 1 |
| "stone" → "que"; "loop" trên đồ thị → "vòng lặp" | viên đá; khuyên |
| "sẽ đã" | "hẳn đã" hoặc bỏ "sẽ" |

`tool.py check` cảnh báo "dấu hiệu dịch máy" thì đọc lại cả đoạn đó, không chỉ thay một từ.

## 5. Sửa bài đã soát (làm ngay ở phiên đầu)

- `src/algebra/polynomial.md`: theo [reviews/P06.md](reviews/P06.md) (1 HIGH, 7 MEDIUM, 5 LOW), dịch nhãn `data-toc-label="k-th power"`, bỏ "chúng tôi".
- `src/algebra/fft.md`: theo [reviews/P05.md](reviews/P05.md) mục H3–H8. Code NTT, phần cài đặt lặp và M1 đã sửa.

## 6. Cuối phiên

Báo người dùng 3 dòng: file đã xong, % trong `vi/PROGRESS.md`, gói tiếp theo.
