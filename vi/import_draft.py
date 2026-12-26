#!/usr/bin/env python3
"""Nhập bản nháp của Devin (nhánh vi-by-chat-translation) vào src/.

Dùng:  python3 vi/import_draft.py src/graph/dijkstra.md [...]
Sau đó sửa lỗi và chạy `python3 vi/tool.py done <file> --who devin-1`.

Chỉ đọc nhánh nháp bằng `git show`. Không bao giờ merge nhánh đó vào main.
"""
import re
import sys

import tool

BRANCH = "vi-by-chat-translation"
HEADER = re.compile(r"^> \*\*Bản dịch:\*\*[^\n]*\n(?:[ \t]*\n)*", re.M)


def draft(path):
    spec = f"origin/{BRANCH}:translations/vi/articles/{path.removeprefix('src/')}"
    result = tool.git("show", spec)
    if result.returncode:
        tool.git("fetch", "--quiet", "origin", f"{BRANCH}:refs/remotes/origin/{BRANCH}")
        result = tool.git("show", spec)
    if result.returncode:
        return None
    text = result.stdout.decode("utf-8").replace("\r\n", "\n")
    return HEADER.sub("", text).rstrip("\n") + "\n"


def main():
    done = {name for p in tool.packages() for ticked, name, _ in p.files if ticked}
    missing = False
    for path in sys.argv[1:]:
        if path in done:
            print(f"{path}: đã dịch trên main, bỏ qua.")
            continue
        text = draft(path)
        if text is None:
            print(f"{path}: không có bản nháp, hãy dịch từ bản gốc.")
            missing = True
            continue
        (tool.ROOT / path).write_text(text, encoding="utf-8")
        print(f"{path}: đã nhập bản nháp.")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
