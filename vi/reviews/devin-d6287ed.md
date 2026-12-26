# Soát commit d6287ed của Devin (nhánh vi-by-chat-translation), 2026-12-27

Người soát: claude-sonnet-5-6. Phương pháp: `tool.py check` trên cả 151 bản nháp, lọc dấu hiệu dịch máy, đọc mẫu vài file. **Chưa đối chiếu nghĩa từng bài.**

**Phán quyết: không merge.** Commit xóa `vi/` và đưa `src/` đã dịch về tiếng Anh. Chỉ dùng làm bản nháp.

| Kết quả trên 127 file chưa dịch ở `main` | File | Từ |
|---|---:|---:|
| Qua kiểm tra máy, đã nhập vào `main` (chưa soát nghĩa) | 50 | 36.396 |
| Lỗi cấu trúc nhỏ: nhập rồi sửa | 21 | 17.438 |
| Dịch lại: dịch máy thô, tóm tắt hoặc vỡ cấu trúc | 41 | 59.585 |
| Không có bản nháp | 15 | 26.356 |

Lỗi nặng thấy khi đọc mẫu: `abacaba` thành "bàn tính" (z-function), "thân lồi" và "dòng điện" (convex-hull), công thức `$x$` thành `` $x` `` và mất 45 đoạn (binary_search), URL bị đổi (dijkstra).
