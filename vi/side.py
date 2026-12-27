#!/usr/bin/env python3
"""In song song từng đơn vị văn xuôi Anh - Việt để tự soát nghĩa.

    python3 vi/team.py side src/graph/dijkstra.md            in cả bài
    python3 vi/team.py side src/graph/dijkstra.md --risk     chỉ in cặp bị gắn cờ
    python3 vi/team.py side FILE --tu 1 --den 120            theo dòng của bản tiếng Anh

Cờ chỉ là gợi ý để đọc kỹ: không có cờ không có nghĩa là câu đúng.
"""
import difflib
import re

import tool

PREFIX = re.compile(r"^(\s*(?:>\s*)*(?:(?:[*+-]|\d+\.)\s+|#{1,6}\s+)?)(.*)$")
ADMONITION = re.compile(r'^\s*(?:!!!|\?\?\?\+?)\s+[\w-]+(?:\s+[\w-]+)*\s+"(.*)"\s*$')
CAPTION = re.compile(r"^\s*<figcaption[^>]*>(.*?)</figcaption>")
LINK_ONLY = re.compile(r"^\s*((?:[*+-]|\d+\.)\s+)?\[[^\]]*\]\([^)]*\)\s*$|^\s*!\[\]\([^)]*\)\S*\s*$")
ANCHOR = re.compile(r"\s*\{\s*#[^}]*\}\s*$")
STRIP = re.compile(r"\$\$.*?\$\$|\$[^$]*\$|`[^`]*`|\]\([^)]*\)|\{[^}]*\}|<[^>]*>|https?://\S+")
ENGLISH = re.compile(r"\b(the|of|and|is|are|we|to|in|that|with|for|this|be|it|can)\b", re.I)


def rx(pattern):
    return re.compile(pattern, re.I)


# (tên cờ, dấu hiệu ở câu Anh, từ phải thấy ở câu Việt)
CHECKS = [
    ("PHỦ ĐỊNH", rx(r"\b(not|no|never|cannot|without|neither|nor|none|nothing|impossible|unless|non\w*)\b|n't"
                    r"|\bun(visited|used|reachable|marked|processed|changed|matched)\b"),
     rx(r"\b(không|chưa|chẳng|đừng|chớ|trừ khi|vô nghiệm|bất khả)\b")),
    ("NHỎ HƠN", rx(r"\b(less|smaller|fewer|below|lower|at most)\b"),
     rx(r"nhỏ|ít|dưới|thấp|nhiều nhất|tối đa|không quá|bé|giảm|cận dưới")),
    ("LỚN HƠN", rx(r"\b(greater|larger|bigger|above|higher|at least|more than)\b"),
     rx(r"lớn|nhiều|trên|cao|ít nhất|tối thiểu|hơn|vượt")),
    ("MIN", rx(r"\b(minimum|minimal|smallest|lowest|shortest|cheapest)\b"),
     rx(r"nhỏ nhất|tối thiểu|ít nhất|min|thấp nhất|ngắn nhất|cực tiểu|rẻ nhất|bé nhất")),
    ("MAX", rx(r"\b(maximum|maximal|largest|biggest|highest|longest)\b"),
     rx(r"lớn nhất|tối đa|nhiều nhất|max|cao nhất|dài nhất|cực đại")),
    ("TRÁI", rx(r"\bleft(most)?\b"), rx(r"trái|còn lại|left")),
    ("PHẢI", rx(r"\bright(most)?\b"), rx(r"phải|đúng|right|vuông")),
    ("TĂNG", rx(r"\bincreas|\bascending|\bnon-?decreasing"), rx(r"tăng|không giảm")),
    ("GIẢM", rx(r"\bdecreas|\bdescending"), rx(r"giảm|không tăng")),
]


def units(text):
    """[(số dòng, văn bản)] cho mỗi đoạn văn, tiêu đề, gạch đầu dòng. Bỏ code, công thức, khối vi:them."""
    lines = text.split("\n")
    found = []
    code = math = comment = added = None
    front = bool(lines) and lines[0].strip() == "---"
    for number, line in enumerate(lines, 1):
        stripped = line.strip()
        if front:
            if number > 1 and stripped == "---":
                front = False
            elif stripped.startswith("title:"):
                found.append((number, stripped[6:].strip()))
            continue
        if added:
            added = "<!-- /vi:them -->" not in stripped
            continue
        if stripped.startswith("<!-- vi:them -->"):
            added = "<!-- /vi:them -->" not in stripped
            continue
        if code:
            if stripped.startswith(code):
                code = None
            continue
        if math:
            if (math == "end" and "\\end{" in stripped) or (math == "$$" and stripped.endswith("$$")):
                math = None
            continue
        if comment:
            comment = "-->" not in stripped
            continue
        fence = re.match(r"(`{3,}|~{3,})", stripped)
        if fence:
            code = fence.group(1)
        elif stripped.startswith("$$"):
            if not (len(stripped) > 2 and stripped.endswith("$$")):
                math = "$$"
        elif stripped.startswith("\\begin{"):
            if "\\end{" not in stripped:
                math = "end"
        elif stripped.startswith("<!--"):
            comment = "-->" not in stripped
        elif CAPTION.match(line):
            found.append((number, CAPTION.match(line).group(1)))
        elif ADMONITION.match(line):
            found.append((number, ADMONITION.match(line).group(1)))
        elif not (not stripped or re.match(r"^(!!!|\?\?\?\+?|===)\s", stripped)
                  or re.match(r"^<[^>]*>$", stripped) or re.match(r"^</?\w[^<]*/?>$", stripped)
                  or (stripped.startswith("<") and not re.sub(r"<[^>]+>", "", stripped).strip())
                  or re.match(r"^[-*_]{3,}$", stripped) or re.match(r"^\|[\s:|-]+\|$", stripped)
                  or LINK_ONLY.match(line)):
            found.append((number, ANCHOR.sub("", PREFIX.match(line).group(2))))
    return found


def key(text):
    return repr((sorted(set(re.findall(r"(?<!\$)\$(?!\$)[^$]+?\$", text))), text[:1] in "#-*1!|"))


def pairs(source, target):
    """Ghép đơn vị Anh - Việt. Chỗ số đơn vị lệch nhau được trả riêng để đọc cả khối."""
    if len(source) == len(target):
        return list(zip(source, target)), []
    matcher = difflib.SequenceMatcher(
        a=[key(t) for _, t in source], b=[key(t) for _, t in target], autojunk=False)
    matched, odd = [], []
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        if op == "equal" or i2 - i1 == j2 - j1:
            matched += zip(source[i1:i2], target[j1:j2])
        else:
            odd.append((source[i1:i2], target[j1:j2]))
    return matched, odd


def flags(source, target):
    english, vietnamese = STRIP.sub(" ", source), STRIP.sub(" ", target)
    found = []
    for name, in_source, in_target in CHECKS:
        has_source, has_target = bool(in_source.search(english)), bool(in_target.search(vietnamese))
        if has_source and not has_target:
            found.append(name)
        elif name == "PHỦ ĐỊNH" and has_target and not has_source:
            found.append("THỪA PHỦ ĐỊNH")
    if len(english) > 90 and len(vietnamese) < 0.62 * len(english):
        found.append("NGẮN, có thể sót ý")
    if len(ENGLISH.findall(vietnamese)) >= 4:
        found.append("CÒN TIẾNG ANH")
    return found


def render(path, risk_only=False, first=1, last=None):
    matched, odd = pairs(units(tool.original(path)), units(tool.current(path)))
    inside = lambda number: number >= first and (last is None or number <= last)
    out, flagged = [], 0
    for (i, source), (j, target) in matched:
        if not inside(i):
            continue
        marks = flags(source, target)
        flagged += bool(marks)
        if marks or not risk_only:
            out.append(f"E{i}: {source}\nV{j}: {target}" + (f"\n    ⚠ {', '.join(marks)}" if marks else ""))
    shown_odd = 0
    for source, target in odd:
        if source and not inside(source[0][0]):
            continue
        shown_odd += 1
        out.append("LỆCH (số đoạn hai bên khác nhau, đọc kỹ xem có sót hay thêm ý):\n"
                   + "\n".join(f"  E{i}: {t}" for i, t in source) + "\n"
                   + "\n".join(f"  V{j}: {t}" for j, t in target))
    total = sum(1 for (i, _), _ in matched if inside(i))
    out.append(f"--- {path}: {total} cặp, {flagged} cặp có cờ, {shown_odd} chỗ lệch.")
    return "\n\n".join(out)
