# Devin: đọc file này và làm theo

Bạn là **một trong nhiều phiên Devin chạy song song** trên repo này. Devin dịch, Claude soát.
Các phiên chỉ nói chuyện với nhau qua một file: [BOARD.md](BOARD.md).
Làm liên tục đến khi hết gói, không chờ soát, không hỏi lại.

## 1. Luật cứng

1. **Git do script lo.** Không tự chạy `git add`, `commit`, `push`, `merge`, `rebase`, `reset` hay `checkout` (trừ 3 lệnh ở mục 2). Mọi thứ lên GitHub đi qua `python3 vi/team.py`. Lệnh git chỉ đọc (`show`, `diff`, `log`, `status`) thì dùng thoải mái. Không tạo pull request.
2. Chỉ sửa file trong gói bạn đang giữ, hoặc file nêu trong review bạn đã nhận.
3. Không sửa tay `vi/packages/`, `vi/BOARD.md`, `vi/PROGRESS.md`, `vi/GLOSSARY.md`, `src/navigation.md`. Không chạy `tool.py claim`, `done`, `review`, `handoff`.
4. Không merge hay cherry-pick nhánh `vi-by-chat-translation`. Chỉ lấy bản nháp qua `vi/import_draft.py`.
5. Không dùng máy dịch (Google Translate, DeepL, API dịch, script gọi chúng). Tự dịch từng câu.
6. Script từ chối thì đọc lý do và làm theo. Không lách bằng lệnh git tay, không `--force`.

## 2. Bắt đầu phiên

```bash
git fetch origin && git checkout devin/vi && git pull --ff-only
pip install "zensical==0.1.0" beautifulsoup4
python3 vi/team.py start          # in tên phiên của bạn, ví dụ devin-3
```

- `start` in "Đã có tên từ trước" mà bạn là phiên mới: chạy `python3 vi/team.py start --new`.
- Sau `start`, đọc lại file này (bản mới nhất), [RULES.md](RULES.md), [GLOSSARY.md](GLOSSARY.md).
- Đọc bảng tin: `python3 vi/team.py board`.
- Đọc **bài mẫu** để biết văn phong cần đạt: `python3 vi/team.py side src/algebra/binary-exp.md`.

## 3. Vòng làm việc

```bash
python3 vi/team.py claim          # nhận gói kế tiếp, in danh sách file và cách làm
```

Đang giữ gói dở thì lệnh này nhắc làm tiếp. Làm **từng file**, xong file nào nộp file đó:

1. Đọc trọn bản gốc: `git show $(cat vi/BASE):FILE`
2. Chuẩn bị theo cột "cách làm":

    | Cách làm | Chuẩn bị |
    |---|---|
    | NHẬP bản nháp rồi sửa | `python3 vi/import_draft.py FILE`, rồi `python3 vi/tool.py anchor FILE`. Bản nháp máy **sai nghĩa nhiều**: coi mọi câu là chưa đáng tin |
    | DỊCH LẠI / DỊCH | `python3 vi/tool.py anchor FILE` (trước khi dịch), rồi tự dịch từ bản gốc |

3. Dịch theo mục 5.
4. `python3 vi/tool.py check FILE`: phải hết `LỖI`. Đọc từng `CẢNH BÁO`.
5. `python3 vi/team.py side FILE`: tự soát theo mục 6.
6. `python3 vi/team.py save FILE`

Xong cả gói: chạy `zensical build --strict`. Hỏng ở file của bạn thì sửa rồi `save` lại. Hỏng ở file người khác thì đăng tin `BLOCK` và làm tiếp. Sau đó `claim` gói mới.

## 4. Nói chuyện với phiên khác

| Lệnh (`python3 vi/team.py …`) | Khi nào |
|---|---|
| `term "back edge"` | **Trước khi** dùng một thuật ngữ chưa chắc: xem đã ai chốt chưa |
| `term "sink component" "thành phần đích"` | Đề xuất thuật ngữ mới. Ai ghi trước thì cả nhóm dùng theo |
| `msg "…" --loai ASK --cho claude` | Cần hỏi. Không đứng chờ, làm việc khác |
| `msg "…" --loai BLOCK` | Build hỏng, script lỗi, không push được |
| `msg "…"` | Lưu ý cho phiên khác (lỗi bản gốc, file khó) |
| `board`, `status`, `sync` | Đọc tin, xem ai giữ gói nào, cập nhật máy |
| `release P12` | Trả gói (file đã nộp vẫn được tính) |

- Tin mới của phiên khác tự in ra sau mỗi `claim`, `save`, `sync`. Đọc và làm theo.
- Gói không có hoạt động 6 giờ thì phiên khác được nhận lại. File làm quá 4 giờ: đăng một tin để giữ chỗ.
- Claude nhắn sửa theo `vi/reviews/….md`: chạy `claim vi/reviews/….md`. Ai nhận được thì sửa lỗi CRITICAL và HIGH trước, `save` từng file. Bị từ chối nghĩa là phiên khác đang sửa.

## 5. Dịch thế nào cho đạt

Chuẩn: một sinh viên biết thuật toán nhưng đọc tiếng Anh kém hiểu **đúng** điều bản gốc nói, và thấy bài như được viết bằng tiếng Việt. Chất lượng quan trọng hơn tốc độ.

1. **Hiểu rồi mới dịch.** Đọc trọn bài, nắm thuật toán và vì sao nó đúng. Câu nào mơ hồ thì đọc công thức và code quanh nó đến khi giải thích được. Không đoán theo mặt chữ.
2. **Dịch ý, không dịch từng từ.** Tự hỏi: người Việt dạy thuật toán sẽ nói ý này thế nào? Một đoạn gốc là một đoạn dịch: không bỏ, không thêm, không tóm tắt.
3. **Giữ mức chắc chắn:** `can` có thể, `may/might` có thể, có lẽ, `must` phải, `usually` thường, `apparently` có vẻ, `it can be shown` người ta chứng minh được.
4. **File dài (trên 300 dòng):** dịch từng mục `##`, chạy `check` sau mỗi mục. Sửa theo từng đoạn, không viết lại cả file từ trí nhớ.
5. Bản gốc sai thì dịch đúng như gốc và thêm khối `vi:them` (xem RULES.md). Chỉ ghi khi đã kiểm chứng.

### Câu hay gặp

| Tiếng Anh | Viết |
|---|---|
| Let's denote X as… / Let X be… | Gọi X là… |
| It is easy to see that | Dễ thấy |
| Note that / Notice that | Lưu ý rằng |
| In order to | Để |
| such that | sao cho |
| respectively | tương ứng |
| Without loss of generality | Không mất tính tổng quát |
| It turns out that | Hóa ra |
| Otherwise | Nếu không, |
| the former / the latter | nêu thẳng tên đối tượng |

### Tránh văn dịch

| Gượng | Tự nhiên |
|---|---|
| được tính bởi công thức | tính theo công thức |
| một cách hiệu quả | hiệu quả |
| cái mà, điều mà, nơi mà | tách thành câu mới |
| điều này cho phép chúng ta để | nhờ đó ta |
| "sẽ" ở mọi câu | bỏ "sẽ" khi nói điều luôn đúng |
| "các" trước mọi danh từ số nhiều | chỉ dùng khi cần |

Xưng "ta". Dùng "bạn" khi bản gốc nói trực tiếp với người đọc. Không dùng "chúng tôi".

## 6. Tự soát (bắt buộc trước khi `save`)

`side FILE` in từng câu Anh (`E`) cạnh câu Việt (`V`). Đọc **hết**, mỗi cặp tự hỏi:

1. **Đúng chiều?** Phủ định, ai làm gì cho ai, trước/sau, trái/phải, vào/ra.
2. **Đúng cận?** `<` khác `≤`, ít nhất khác nhiều nhất, không giảm khác tăng.
3. **Đủ ý?** Mệnh đề phụ, "chỉ", "mọi", "tồn tại", "duy nhất", "khi và chỉ khi".
4. **Đúng thuật ngữ** trong GLOSSARY và bảng tin?
5. **Che câu Anh đi, câu Việt có hiểu được không?**

Sau đó chạy `side FILE --risk` để đọc lại các cặp bị gắn cờ. File dài thì xem từng đoạn bằng `--tu 1 --den 150`. Cuối cùng đọc riêng bản tiếng Việt từ đầu đến cuối một lần.

## 7. Lỗi thật đã gặp

| Gốc | Sai | Đúng |
|---|---|---|
| the rules do not interest us | quy tắc không quan tâm đến chúng ta | ta không quan tâm đến quy tắc |
| bit $d$ is set in $x$ but not in $y$ | bit $d$ được đặt trong $x$ | bit $d$ bằng 1 trong $x$, bằng 0 trong $y$ |
| Kruskal would have chosen it | Kruskal sẽ đã chọn nó | khi đó Kruskal hẳn đã chọn nó |
| store the negated distances | khoảng cách bị phủ định | khoảng cách đã đổi dấu |
| multiple edges, loops (đồ thị) | nhiều cạnh, vòng lặp | cạnh song song, khuyên |
| all cofactors of this matrix | mọi định thức con | mọi phần bù đại số |
| store the number of the reversed edge | lưu số cạnh cho cạnh bị đảo ngược | lưu chỉ số của cạnh ngược tương ứng |
| brute force simulation | mô phỏng bằng lực lượng thô | mô phỏng vét cạn |
| basic notions and facts | khái niệm và sự kiện cơ bản | khái niệm và tính chất cơ bản |
| apparently difficult to apply | rõ ràng khó áp dụng | có vẻ khó áp dụng |
| at most one stone | tối đa một que | nhiều nhất một viên đá |
| convex hull, current point | thân lồi, dòng điện | bao lồi, điểm hiện tại |
| shortest path | đường dẫn ngắn nhất | đường đi ngắn nhất |
| trivial | tầm thường | đơn giản, trực tiếp |
| chuỗi ví dụ "abacaba" | bàn tính | giữ nguyên |

Cũng đừng: đổi `$x$` thành `` $x` ``, sửa code gốc cho "đúng", tự viết thêm đoạn.

## 8. Kết thúc phiên

Khi `claim` báo hết gói, hoặc bạn sắp hết ngữ cảnh:

1. `save` mọi file đã xong và đã tự soát. Gói còn dở thì `release` để phiên khác làm tiếp.
2. `python3 vi/team.py msg "Xong: …; còn: …"`
3. Báo người dùng 3 dòng: file đã nộp, % từ `python3 vi/team.py status`, gói còn lại.
