"""Sinh research/PROGRESS.md từ danh mục trong đặc tả và các bài đã có.
Dùng: python3 research/tools/progress.py"""
import pathlib
import re

root = pathlib.Path(__file__).resolve().parents[2]
spec = (root / "P39_Phong_nghien_cuu_thuat_toan_moi_v3_2.md").read_text(encoding="utf-8")
topics = re.findall(r"^### (P(?:39|4\d|5[0-2])\.\d\d)(?: \*\([^)]*\)\*)? — (.+?)(?: \([A-Z][^)]*\))?$", spec, re.M)
assert len(topics) == 87, len(topics)

rows, done = [], {}
for ident, title in topics:
    found = sorted(root.glob(f"research/{ident}-*/article.md"))
    chapter = ident.split(".")[0]
    done.setdefault(chapter, [0, 0])
    done[chapter][0] += bool(found)
    done[chapter][1] += 1
    link = f"[bản nháp]({found[0].relative_to(root / 'research').as_posix()})" if found else "chưa làm"
    rows.append(f"| {ident} | {title} | {link} |")

total = sum(d for d, _ in done.values())
percent = f"{100 * total / len(topics):.1f}".replace(".", ",")
chapters = " · ".join(f"{c} {d}/{n}" for c, (d, n) in done.items())
(root / "research/PROGRESS.md").write_text(f"""# Tiến độ nghiên cứu P39–P52

**{total}/{len(topics)} bài có bản nháp = {percent}%.** {chapters}

Mọi bản nháp do AI soạn, chưa được phản biện độc lập; mọi Gate còn `pending`.

## Làm tiếp khi người dùng nói "tiếp"

1. Lấy bài đầu tiên còn "chưa làm" trong bảng dưới. Đọc mục của nó trong đặc tả `P39_Phong_nghien_cuu_thuat_toan_moi_v3_2.md`.
2. Viết kiểm thử trước, thấy nó thất bại, rồi cài mã. Số đo phải từ lần chạy thật, lưu số liệu thô.
3. Viết `article.md` theo `AGENTS.md`. Chỉ trích dẫn nguồn đã đối chiếu, ghi đúng mức xác minh.
4. Tạo tệp dữ liệu `research/tools/aNN.py` (xem `a05.py`), rồi chạy `gen.py` và `docs.py`.
5. Chạy `scripts/validate_research_metadata.py`, commit, chạy `gen.py` và `brief.py` với commit đó, commit lần nữa.
6. Chạy lại `progress.py`, push lên nhánh `research/p39`. Không merge vào `main` khi người dùng chưa đồng ý.
7. Báo cho người dùng tỉ lệ % ở dòng đầu tệp này.

## Danh mục

| Bài | Tên | Trạng thái |
|---|---|---|
""" + "\n".join(rows) + "\n", encoding="utf-8")
print(f"{total}/{len(topics)} = {percent}%  {chapters}")
