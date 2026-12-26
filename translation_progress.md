# Tiến độ bản dịch tiếng Việt

## Trạng thái hiện tại

Số liệu được đối chiếu trực tiếp từ số tệp Markdown trong `src/` và `translations/vi/articles/` (các trang site như `index.md`, `navigation.md`, `preview.md`, `tags.md`, `contrib.md`, `code_of_conduct.md` không được tính là bài thuật toán).

| Nhóm | Đã dịch | Tổng số bài | Trạng thái |
|---|---:|---:|---|
| Đại số | 30 | 30 | Hoàn tất nhóm |
| Cấu trúc dữ liệu | 10 | 10 | Hoàn tất nhóm |
| Quy hoạch động | 7 | 7 | Hoàn tất nhóm |
| Xử lý chuỗi | 12 | 12 | Hoàn tất nhóm |
| Đại số tuyến tính | 4 | 4 | Hoàn tất nhóm |
| Tổ hợp | 9 | 9 | Hoàn tất nhóm |
| Phương pháp số | 5 | 5 | Hoàn tất nhóm |
| Hình học | 22 | 26 | Còn 4 bài |
| Đồ thị | 38 | 47 | Còn 9 bài |
| Lý thuyết trò chơi | 2 | 2 | Hoàn tất nhóm |
| Lịch biểu | 3 | 3 | Hoàn tất nhóm |
| Dãy số | 4 | 4 | Hoàn tất nhóm |
| Chủ đề khác | 5 | 5 | Hoàn tất nhóm |
| **Tổng** | **151** | **164** | **13 bài còn lại** |

Ngoài các bài thuật toán, `src_vi/` có các trang tiếng Việt cho trang chủ, điều hướng,
thẻ, xem trước, hướng dẫn đóng góp và quy tắc ứng xử. Nội dung dịch chính thức được
lưu riêng trong `translations/vi/articles/`, theo cùng cấu trúc thư mục với `src/`;
`src_vi/` là cây dựng website được tạo từ bản gốc và các tệp dịch này. Những bài
chưa có tệp dịch vẫn hiển thị tiếng Anh và không được tính là đã dịch.

## Các bài còn lại (13)

- `geometry/nearest_points.md`
- `geometry/planar.md`
- `geometry/point-location.md`
- `geometry/vertical_decomposition.md`
- `graph/bellman_ford.md`
- `graph/bridge-searching-online.md`
- `graph/centroid_decomposition.md`
- `graph/edmonds_karp.md`
- `graph/hungarian-algorithm.md`
- `graph/kuhn_maximum_bipartite_matching.md`
- `graph/lca_binary_lifting.md`
- `graph/pruefer_code.md`
- `graph/strongly-connected-components.md`

## Tạo và cập nhật bản dựng tiếng Việt

`translations/vi/articles/` là nơi chỉnh sửa bản dịch. Không sửa thủ công các
bài thuật toán trong `src_vi/`, vì bộ dựng sẽ ghi đè chúng. Bộ dựng đồng bộ các
tệp chưa dịch từ `src/` sang `src_vi/` và phủ lên các bài có bản dịch. Chạy lệnh
sau khi thêm/sửa bản dịch hoặc đồng bộ mã nguồn:

```powershell
python scripts\build_vi.py
```

Các lệnh sau cài phiên bản Zensical mà dự án đang ghim, dựng cả hai ngôn ngữ,
rồi phục vụ thư mục kết quả chung để nút chuyển ngôn ngữ hoạt động giữa các trang:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install zensical==0.1.0
.\.venv\Scripts\python.exe scripts\build_vi.py
.\.venv\Scripts\zensical.exe build --strict
.\.venv\Scripts\zensical.exe build --config-file mkdocs-vi.yml --strict
python -m http.server 8000 --directory public
```

Mở <http://127.0.0.1:8000/>. Trang tiếng Việt nằm dưới `/vi/`. `public/` là
thư mục kết quả sinh ra; không chỉnh sửa thủ công các trang trong đó.

## Ghi chú bàn giao

- Thư mục cục bộ **không phải là git repository** (không có `.git`), nên chưa thể
  commit/push từ đây. Cần clone lại repo GitHub hoặc khởi tạo git trước khi đồng bộ.
- Tiến độ thật lấy từ đếm tệp trong `translations/vi/articles/`, không phải từ
  các báo cáo cũ.

## Tài liệu liên quan

- Thuật ngữ: `translations/vi/glossary.md`
- Nguồn tham khảo: `translations/vi/research_sources.md`
- Quyết định dịch: `translations/vi/translation_notes.md`
- Rà soát chất lượng: `translations/vi/quality_report.md`
- Tệp tổng hợp bản dịch: `translations/vi/translated_vi.md`
