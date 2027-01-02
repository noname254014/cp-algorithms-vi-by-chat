#!/usr/bin/env python3
"""Công cụ điều phối dự án dịch cp-algorithms sang tiếng Việt. Xem vi/README.md.

    python3 vi/tool.py next    --who TEN         việc tiếp theo cần làm
    python3 vi/tool.py claim   P02 --who TEN     nhận một gói
    python3 vi/tool.py anchor  P02               gắn anchor tiếng Anh vào tiêu đề, chạy TRƯỚC khi dịch
    python3 vi/tool.py check   P02 | src/a.md    so bản dịch với bản gốc
    python3 vi/tool.py done    P02 | src/a.md    check rồi đánh dấu đã dịch
    python3 vi/tool.py review  P02 --who TEN     check rồi đánh dấu gói đã soát
    python3 vi/tool.py status                    tính % và ghi vi/PROGRESS.md
    python3 vi/tool.py handoff --who TEN P02     tạo nhật ký phiên trong vi/log/

Cần: pip install "zensical==0.1.0" (kéo theo markdown và pymdown-extensions).
"""
import argparse
import datetime as dt
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VI = ROOT / "vi"
PKG_DIR = VI / "packages"
LOG_DIR = VI / "log"

STALE_HOURS = 12   # gói "doing" cũ hơn mức này thì phiên khác được nhận lại
REVIEW_AT = 6      # dồn đủ số gói chưa soát này thì phiên sau đi soát
REVIEW_BATCH = 3   # số gói soát trong một phiên soát
TZ = dt.timezone(dt.timedelta(hours=7))
# Các trang này được đọc thẳng trên GitHub, nơi "{ #... }" hiện ra như chữ thường: không gắn anchor.
ANCHOR_FREE = {"README.md", "CONTRIBUTING.md", ".github/CODE_OF_CONDUCT.md"}

ITEM = re.compile(r"^- \[([ x])\] (\S+) \((\d+) từ\)", re.M)
ADDED = re.compile(r"^[ \t]*<!-- vi:them -->.*?<!-- /vi:them -->[ \t]*\n(?:[ \t]*\n)?", re.S | re.M)
FENCE = re.compile(r"^([ \t]*)(`{3,}|~{3,})(.*)$")
C_LIKE = re.compile(r"(\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n]){1,4}')|//[^\n]*|/\*.*?\*/", re.S)
PY_LIKE = re.compile(r"(\"\"\".*?\"\"\"|'''.*?'''|\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*')|#[^\n]*", re.S)
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`)([^\n]+?)(?<!`)\1(?!`)")
MATH = re.compile(
    r"\$\$.+?\$\$"
    r"|\\begin\{(align\*?|equation\*?|gather\*?|eqnarray\*?)\}.+?\\end\{\1\}"
    r"|(?<![\\$])\$(?!\$)(?:\\.|[^$\\])+?\$",
    re.S,
)
TEXT_CMD = re.compile(r"\\(text|textrm|textit|textbf|mbox)\s*\{(?:[^{}]|\{[^{}]*\})*\}")
# Đuôi số thứ tự tiếng Anh (n^{th}, hay i_{th} như ở bellman_ford) không có trong bản tiếng Việt.
# Chỉ số dưới chỉ bỏ "th": c_{st} là cạnh s → t.
ORDINAL = re.compile(
    r"\^(?:\{\s*(?:\\(?:text|textrm|mathrm)\s*\{\s*(?:st|nd|rd|th)\s*\}|(?:st|nd|rd|th))\s*\}"
    r"|\\(?:text|textrm|mathrm)\s*\{\s*(?:st|nd|rd|th)\s*\})"
    r"|_\{\s*th\s*\}"
)
MD_LINK = re.compile(r"\]\(\s*<?([^\s<>()]+(?:\([^\s()]*\)[^\s<>()]*)*)>?(?:\s+\"[^\"\n]*\")?\s*\)")
HTML_LINK = re.compile(r"\b(?:href|src)\s*=\s*[\"']([^\"']*)[\"']")
BARE_URL = re.compile(r"https?://[^\s<>()\[\]\"'`]+(?:\([^\s()]*\)[^\s<>()\[\]\"'`]*)*")
HEADING = re.compile(r"^[ \t]*#{1,6}(?!#)[ \t]*\S")
ATTR_LIST = re.compile(r"[ \t]+\{:?[ \t]*((?:[^{}\"']|\"[^\"]*\"|'[^']*')*?)[ \t]*\}[ \t]*$")
VN_CHAR = re.compile(r"[ăâđêôơưàảãáạằẳẵắặầẩẫấậèẻẽéẹềểễếệìỉĩíịòỏõóọồổỗốộờởỡớợùủũúụừửữứựỳỷỹýỵ]", re.I)
# Lỗi điển hình của dịch máy thô; thấy là phải đọc lại cả đoạn.
MT_SIGNS = [
    (re.compile(r"[Cc]húng tôi"), '"chúng tôi" (quy tắc: xưng "ta")'),
    (re.compile(r"bàn tính"), '"bàn tính" (chuỗi ví dụ "abacaba" bị dịch)'),
    (re.compile(r"thân lồi"), '"thân lồi" (convex hull là "bao lồi")'),
    (re.compile(r"dòng điện"), '"dòng điện" (current là "hiện tại")'),
    (re.compile(r"đường dẫn ngắn nhất"), '"đường dẫn" (shortest path là "đường đi ngắn nhất")'),
    (re.compile(r"[Tt]huật toán tầm thường"), '"tầm thường" (trivial là "đơn giản/trực tiếp")'),
]
EN_WORDS = set(
    "the of and to in is that for we it this are with be as can on an by if not or "
    "which from have has will our you there each all so then".split()
)


# ---------------------------------------------------------------- đọc file

def base_commit():
    return (VI / "BASE").read_text().strip()


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True)


def real(path):
    """Vài trang trong src/ là liên kết tới file khác: trả về đường dẫn file thật."""
    full = ROOT / path
    return full.resolve().relative_to(ROOT).as_posix() if full.is_symlink() else path


def original(path):
    """Nội dung bản tiếng Anh tại commit BASE."""
    path = real(path)
    spec = f"{base_commit()}:{path}"
    result = git("show", spec)
    if result.returncode:
        git("fetch", "--quiet", "origin", base_commit())
        result = git("show", spec)
    if result.returncode:
        sys.exit(f"Không đọc được bản gốc {spec}. Thử: git fetch --unshallow origin")
    return result.stdout.decode("utf-8")


def current(path):
    return (ROOT / path).read_text(encoding="utf-8")


def split_front_matter(text):
    if text.startswith("---\n"):
        end = text.find("\n---\n", 3)
        if end != -1:
            return text[4:end], text[end + 5:]
    return "", text


def split_code(body):
    """Tách khối code: trả về (văn bản với mỗi khối thay bằng CODEBLOCK, [(info, code)])."""
    lines = body.split("\n")
    prose, blocks, i = [], [], 0
    while i < len(lines):
        match = FENCE.match(lines[i])
        if match and not (match.group(2)[0] == "`" and "`" in match.group(3)):
            indent, fence, info = match.groups()
            closing = re.compile(r"^[ \t]*%s{%d,}[ \t]*$" % (fence[0], len(fence)))
            j = i + 1
            while j < len(lines) and not closing.match(lines[j]):
                j += 1
            code = [l[len(indent):] if l.startswith(indent) else l for l in lines[i + 1:j]]
            blocks.append((info.strip(), "\n".join(code)))
            prose.append(indent + "CODEBLOCK")
            i = j + 1
        else:
            prose.append(lines[i])
            i += 1
    return "\n".join(prose), blocks


def code_skeleton(info, code):
    """Code đã bỏ comment và dòng trống, để comment được phép dịch."""
    words = re.sub(r"[{}.]", " ", info).split()
    lang = words[0].lower() if words else ""
    if lang in ("py", "python"):
        code = PY_LIKE.sub(lambda m: m.group(1) or "", code)
    elif lang in ("cpp", "c", "c++", "java", "js", "javascript"):
        code = C_LIKE.sub(lambda m: m.group(1) or "", code)
    return [l.rstrip() for l in code.split("\n") if l.strip()]


def math_list(prose):
    text = INLINE_CODE.sub(" ", prose)
    out = []
    for match in MATH.finditer(text):
        value = TEXT_CMD.sub(lambda m: "\\%s{}" % m.group(1), ORDINAL.sub("", match.group(0)))
        out.append(re.sub(r"\s+", "", value))
    return out


def heading_ids(text):
    """Danh sách (cấp, id) đúng như trang web sẽ sinh ra."""
    try:
        import markdown
    except ImportError:
        sys.exit('Thiếu thư viện. Chạy: pip install "zensical==0.1.0"')
    md = markdown.Markdown(
        extensions=[
            "toc", "tables", "attr_list", "admonition", "pymdownx.arithmatex",
            "pymdownx.details", "pymdownx.superfences", "pymdownx.tabbed",
            "pymdownx.highlight",
        ],
        extension_configs={
            "pymdownx.arithmatex": {
                "generic": True, "tex_inline_wrap": ["$", "$"], "tex_block_wrap": ["$$", "$$"],
            },
            "pymdownx.tabbed": {"alternate_style": True},
        },
    )
    md.convert(split_front_matter(text)[1])
    out = []

    def walk(tokens):
        for token in tokens:
            out.append((token["level"], token["id"]))
            walk(token["children"])

    walk(md.toc_tokens)
    return out


def heading_line_numbers(text):
    """Số thứ tự các dòng tiêu đề, bỏ qua front matter, khối code và comment HTML."""
    lines = text.split("\n")
    skip_until = 0
    if text.startswith("---\n"):
        end = text.find("\n---\n", 3)
        if end != -1:
            skip_until = text[:end].count("\n") + 2
    found, fence, comment = [], None, False
    for number, line in enumerate(lines):
        if number < skip_until:
            continue
        if fence:
            if re.match(r"^[ \t]*%s{%d,}[ \t]*$" % (fence[0], len(fence)), line):
                fence = None
            continue
        if comment:
            comment = "-->" not in line
            continue
        match = FENCE.match(line)
        if match and not (match.group(2)[0] == "`" and "`" in match.group(3)):
            fence = match.group(2)
        elif line.lstrip().startswith("<!--") and "-->" not in line:
            comment = True
        elif HEADING.match(line):
            found.append(number)
    return found


# ---------------------------------------------------------------- kiểm tra

def structure(prose):
    text = MATH.sub("M", INLINE_CODE.sub("C", prose))
    lines = text.split("\n")
    admonitions = Counter()
    for line in lines:
        match = re.match(r"^\s*(!!!|\?\?\?\+?|===)[ \t]*([\w-]*)", line)
        if match:
            kind = "tab" if match.group(1) == "===" else match.group(2).lower()
            admonitions[(match.group(1), kind)] += 1
    return {
        "số đoạn văn": sum(1 for i, l in enumerate(lines) if l.strip() and (i == 0 or not lines[i - 1].strip())),
        "số mục danh sách": sum(1 for l in lines if re.match(r"^\s*(?:[-*+]|\d+\.)\s+", l)),
        "số dòng bảng": sum(1 for l in lines if l.lstrip().startswith("|")),
        "hộp ghi chú/tab": sorted(admonitions.items()),
        "thẻ HTML": sorted(Counter(re.findall(r"<(/?[a-zA-Z][a-zA-Z0-9]*)[\s/>]", text)).items()),
    }


def untranslated_blocks(prose):
    found = []
    for block in re.split(r"\n\s*\n", MATH.sub(" ", INLINE_CODE.sub(" ", prose))):
        lines = [
            l for l in block.split("\n")
            if not re.match(r"^\s*(?:[-*+]|\d+\.)\s*\[[^\]]*\]\([^)]*(?:\([^)]*\))?[^)]*\)\s*$", l)
        ]
        text = re.sub(r"\]\([^)]*\)", "]", " ".join(lines))
        text = re.sub(r"<[^>]+>|\{[^}]*\}|CODEBLOCK", " ", text)
        words = re.findall(r"[^\W\d_]+", text.lower())
        if len(words) >= 8 and not VN_CHAR.search(text):
            if sum(w in EN_WORDS for w in words) / len(words) > 0.15:
                found.append(" ".join(text.split())[:90])
    return found


def check_file(path):
    errors, warnings = [], []
    source = ADDED.sub("", original(path))
    target = ADDED.sub("", current(path))
    if source == target:
        return ["chưa dịch (giống hệt bản gốc)"], warnings

    fm_source, body_source = split_front_matter(source)
    fm_target, body_target = split_front_matter(target)
    drop_title = lambda fm: [l for l in fm.split("\n") if not l.startswith("title:")]
    if drop_title(fm_source) != drop_title(fm_target):
        errors.append("front matter bị đổi (chỉ được dịch dòng title)")

    prose_source, code_source = split_code(body_source)
    prose_target, code_target = split_code(body_target)
    if len(code_source) != len(code_target):
        errors.append(f"số khối code: gốc {len(code_source)}, bản dịch {len(code_target)}")
    else:
        for n, ((info_s, code_s), (info_t, code_t)) in enumerate(zip(code_source, code_target), 1):
            if info_s != info_t:
                errors.append(f"khối code {n}: dòng mở đầu đổi từ '{info_s}' thành '{info_t}'")
            elif code_skeleton(info_s, code_s) != code_skeleton(info_t, code_t):
                errors.append(f"khối code {n}: code bị đổi (chỉ được dịch comment)")

    math_source, math_target = Counter(math_list(prose_source)), Counter(math_list(prose_target))
    lost = [m for m in math_source if m not in math_target]
    extra = [m for m in math_target if m not in math_source]
    if lost:
        errors.append(f"công thức bị mất hoặc đổi: {[m[:60] for m in lost[:5]]}")
    if extra:
        errors.append(f"công thức lạ so với bản gốc: {[m[:60] for m in extra[:5]]}")
    if not lost and not extra and math_source != math_target:
        diff = (math_source - math_target) + (math_target - math_source)
        warnings.append(f"số lần xuất hiện công thức khác bản gốc: {[m[:40] for m in list(diff)[:5]]}")

    for label, pattern in (("đích liên kết", MD_LINK), ("href/src", HTML_LINK), ("URL", BARE_URL)):
        a = Counter(x.rstrip(".,;:!?") for x in pattern.findall(prose_source))
        b = Counter(x.rstrip(".,;:!?") for x in pattern.findall(prose_target))
        if a != b:
            errors.append(f"{label} khác bản gốc: thiếu {list(a - b)[:4]}, thừa {list(b - a)[:4]}")

    ids_source, ids_target = heading_ids(source), heading_ids(target)
    if path in ANCHOR_FREE:
        ids_source = [level for level, _ in ids_source]
        ids_target = [level for level, _ in ids_target]
        if ids_source != ids_target:
            errors.append("số hoặc cấp tiêu đề khác bản gốc")
        ids_source = ids_target = []
    if ids_source != ids_target:
        a, b = [i for _, i in ids_source], [i for _, i in ids_target]
        errors.append(
            f"tiêu đề/anchor khác bản gốc: thiếu {[x for x in a if x not in b][:4]}, "
            f"thừa {[x for x in b if x not in a][:4]} (chạy lệnh anchor trước khi dịch)"
        )

    s, t = structure(prose_source), structure(prose_target)
    for key in s:
        if s[key] != t[key]:
            errors.append(f"{key}: gốc {s[key]}, bản dịch {t[key]}")

    inline_s = Counter(m[1] for m in INLINE_CODE.findall(prose_source))
    inline_t = Counter(m[1] for m in INLINE_CODE.findall(prose_target))
    if inline_s != inline_t:
        warnings.append(f"code trong dòng khác bản gốc: {list((inline_s - inline_t) + (inline_t - inline_s))[:5]}")

    for pattern, hint in MT_SIGNS:
        hits = len(pattern.findall(prose_target))
        if hits:
            warnings.append(f"dấu hiệu dịch máy ({hits} chỗ): {hint}")
    english_words = len(re.findall(r"[A-Za-z]+", MATH.sub(" ", prose_source)))
    if english_words >= 20 and not VN_CHAR.search(prose_target):
        errors.append("không thấy chữ tiếng Việt nào")
    for block in untranslated_blocks(prose_target):
        warnings.append(f"có vẻ chưa dịch: {block}")
    bare = lambda line: ATTR_LIST.sub("", line).strip()
    old_headings = {bare(source.split("\n")[n]) for n in heading_line_numbers(source)}
    for n in heading_line_numbers(target):
        line = bare(target.split("\n")[n])
        if line in old_headings and len(line.split()) > 2:
            warnings.append(f"tiêu đề giữ nguyên tiếng Anh: {line}")
    return errors, warnings


def run_check(files):
    failed = []
    for path in files:
        errors, warnings = check_file(path)
        if errors or warnings:
            print(f"{path}: {len(errors)} lỗi, {len(warnings)} cảnh báo")
            for message in errors:
                print(f"    LỖI       {message}")
            for message in warnings:
                print(f"    CẢNH BÁO  {message}")
        else:
            print(f"{path}: OK")
        if errors:
            failed.append(path)
    return failed


# ---------------------------------------------------------------- gói việc

class Package:
    def __init__(self, path, text=None):
        """`text` cho phép đọc gói từ một commit thay vì từ file trên máy (vi/team.py)."""
        self.path = path
        if text is None:
            text = path.read_text(encoding="utf-8")
        match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
        if not match:
            sys.exit(f"{path}: thiếu front matter")
        self.meta = {}
        for line in match.group(1).split("\n"):
            key, _, value = line.partition(":")
            self.meta[key.strip()] = value.strip()
        self.body = match.group(2)

    def __getattr__(self, name):
        try:
            return self.__dict__["meta"][name]
        except KeyError:
            raise AttributeError(name)

    @property
    def files(self):
        return [(mark == "x", name, int(words)) for mark, name, words in ITEM.findall(self.body)]

    @property
    def words(self):
        return sum(w for _, _, w in self.files)

    def tick(self, name):
        self.body = re.sub(r"^- \[ \] %s " % re.escape(name), f"- [x] {name} ", self.body, flags=re.M)

    def stale(self):
        try:
            claimed = dt.datetime.strptime(self.meta.get("claimed", ""), "%Y-%m-%d %H:%M")
        except ValueError:
            return True
        return dt.datetime.now(TZ) - claimed.replace(tzinfo=TZ) > dt.timedelta(hours=STALE_HOURS)

    def dumps(self):
        head = "\n".join(f"{k}: {v}".rstrip() for k, v in self.meta.items())
        return f"---\n{head}\n---\n{self.body}"

    def save(self):
        self.path.write_text(self.dumps(), encoding="utf-8")


def packages():
    return [Package(p) for p in sorted(PKG_DIR.glob("P*.md"))]


def find_package(pkgs, ident):
    for p in pkgs:
        if p.id == ident:
            return p
    sys.exit(f"Không có gói {ident}")


def resolve(targets, pkgs):
    files = []
    for target in targets:
        if re.fullmatch(r"P\d+", target):
            files += [name for _, name, _ in find_package(pkgs, target).files]
        else:
            path = Path(target).resolve()
            if not path.is_file():
                sys.exit(f"Không thấy file {target}")
            files.append(path.relative_to(ROOT).as_posix())
    return files


def now():
    return dt.datetime.now(TZ).strftime("%Y-%m-%d %H:%M")


# ---------------------------------------------------------------- tiến độ

def totals(pkgs):
    total = done = reviewed = files = files_done = 0
    for p in pkgs:
        for ticked, _, words in p.files:
            total += words
            files += 1
            if ticked:
                done += words
                files_done += 1
                if p.status == "reviewed":
                    reviewed += words
    return total, done, reviewed, files, files_done


def pct(part, whole):
    return 100 * part / whole if whole else 0.0


def vn(number):
    return f"{number:,}".replace(",", ".")


def vn_pct(value):
    return f"{value:.1f}".replace(".", ",") + "%"


def logs():
    rows = []
    for path in sorted(LOG_DIR.glob("*.md")):
        match = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
        if not match:
            continue
        meta = dict(l.split(": ", 1) for l in match.group(1).split("\n") if ": " in l)
        meta["file"] = path.name
        rows.append(meta)
    return rows


def log_pct(value):
    """Nhật ký có thể bị sửa tay (ví dụ `~16`): đọc số nếu được, không thì giữ nguyên chữ."""
    text = str(value).strip()
    try:
        number = float(text.lstrip("~").rstrip("%").replace(",", "."))
    except ValueError:
        return text
    return ("~" if text.startswith("~") else "") + vn_pct(number)


def progress_line(pkgs):
    total, done, reviewed, files, files_done = totals(pkgs)
    return (f"Đã dịch {vn_pct(pct(done, total))} ({vn(done)}/{vn(total)} từ, {files_done}/{files} file). "
            f"Đã soát {vn_pct(pct(reviewed, total))}.")


def render_progress(pkgs):
    total, done, reviewed, files, files_done = totals(pkgs)
    percent, percent_reviewed = pct(done, total), pct(reviewed, total)
    bar = "#" * int(percent // 2.5)
    labels = {"todo": "Chưa làm", "doing": "Đang làm", "translated": "Đã dịch", "reviewed": "Đã soát"}
    out = [
        "# Tiến độ dịch",
        "",
        "> File này do `python3 vi/tool.py status` tạo ra. Không sửa tay.",
        "",
        f"**Đã dịch: {vn_pct(percent)}** ({vn(done)} / {vn(total)} từ, {files_done} / {files} file)",
        "",
        f"**Đã soát: {vn_pct(percent_reviewed)}** ({vn(reviewed)} từ)",
        "",
        f"`[{bar:.<40}]`",
        "",
        "## Theo chủ đề",
        "",
        "| Chủ đề | Đã dịch | File |",
        "|---|---:|---:|",
    ]
    sections = {}
    for p in pkgs:
        row = sections.setdefault(p.section, [0, 0, 0, 0])
        for ticked, _, words in p.files:
            row[0] += words
            row[1] += words if ticked else 0
            row[2] += 1
            row[3] += 1 if ticked else 0
    for name, (words, words_done, count, count_done) in sections.items():
        out.append(f"| {name} | {vn_pct(pct(words_done, words))} | {count_done}/{count} |")
    out += [
        "",
        "## Theo gói",
        "",
        "| Gói | Chủ đề | Nội dung | Trạng thái | File | Từ | Người dịch | Người soát |",
        "|---|---|---|---|---:|---:|---|---|",
    ]
    for p in pkgs:
        count_done = sum(t for t, _, _ in p.files)
        out.append(
            f"| [{p.id}](packages/{p.path.name}) | {p.section} | {p.title} | {labels.get(p.status, p.status)} "
            f"| {count_done}/{len(p.files)} | {vn(p.words)} | {p.translator} | {p.reviewer} |"
        )
    history = logs()
    if history:
        out += ["", "## Lịch sử phiên", "", "| Thời điểm | Người làm | Gói | Đã dịch | Đã soát | Nhật ký |",
                "|---|---|---|---:|---:|---|"]
        for row in history:
            out.append(
                f"| {row.get('date', '')} | {row.get('who', '')} | {row.get('packages', '')} "
                f"| {log_pct(row.get('translated', 0))} | {log_pct(row.get('reviewed', 0))} "
                f"| [{row['file']}](log/{row['file']}) |"
            )
    return "\n".join(out) + "\n"


def write_progress(pkgs):
    (VI / "PROGRESS.md").write_text(render_progress(pkgs), encoding="utf-8")
    print(progress_line(pkgs))


# ---------------------------------------------------------------- lệnh

def cmd_next(args, pkgs):
    doing = [p for p in pkgs if p.status == "doing"]
    mine = [p for p in doing if p.owner == args.who]
    abandoned = [p for p in doing if p.owner != args.who and p.stale()]
    backlog = [p for p in pkgs if p.status == "translated"]
    todo = [p for p in pkgs if p.status == "todo"]
    busy = [p for p in doing if p not in mine and p not in abandoned]
    for p in busy:
        print(f"(bỏ qua {p.id}: {p.owner} đang làm từ {p.claimed})")
    if mine or abandoned:
        p = (mine or abandoned)[0]
        print(f"LÀM TIẾP {p.id} ({p.section}: {p.title}), đang dở của {p.owner}.")
    elif not args.who.startswith("devin") and (len(backlog) >= REVIEW_AT or (backlog and not todo)):
        names = ", ".join(f"{p.id} (dịch bởi {p.translator})" for p in backlog[:REVIEW_BATCH])
        print(f"SOÁT: {names}. Xem mục 'Soát bài' trong vi/README.md.")
        return
    elif todo:
        p = todo[0]
        print(f"DỊCH {p.id} ({p.section}: {p.title}), {len(p.files)} file, {vn(p.words)} từ.")
    else:
        print("Không còn gói nào rảnh. Xem vi/PROGRESS.md.")
        return
    print(f"  Nhận gói: python3 vi/tool.py claim {p.id} --who {args.who}")
    for ticked, name, words in p.files:
        print(f"  [{'x' if ticked else ' '}] {name} ({words} từ)")


def cmd_claim(args, pkgs):
    p = find_package(pkgs, args.package)
    if p.status in ("translated", "reviewed"):
        sys.exit(f"{p.id} đã dịch xong.")
    if p.status == "doing" and p.owner != args.who and not p.stale():
        sys.exit(f"{p.id} đang do {p.owner} làm (nhận lúc {p.claimed}). Chọn gói khác.")
    p.meta.update(status="doing", owner=args.who, claimed=now())
    p.save()
    write_progress(packages())
    print(f"Đã nhận {p.id}. Commit và push NGAY để giữ chỗ:")
    print(f"  git add vi && git commit -m 'vi: nhận {p.id}' && git push")


def cmd_anchor(args, pkgs):
    ticked = {name for p in pkgs for t, name, _ in p.files if t}
    failed = False
    for path in resolve(args.targets, pkgs):
        if path in ticked:
            continue
        if path in ANCHOR_FREE:
            print(f"{path}: trang đọc trên GitHub, không gắn anchor.")
            continue
        source = original(path)
        ids = [i for _, i in heading_ids(source)]
        if not ids:
            print(f"{path}: không có tiêu đề, bỏ qua.")
            continue
        source_lines = heading_line_numbers(source)
        text = current(path)
        lines = text.split("\n")
        numbers = heading_line_numbers(text)
        if not (len(ids) == len(source_lines) == len(numbers)):
            print(f"{path}: KHÔNG gắn được, số tiêu đề lệch "
                  f"(trang {len(ids)}, gốc {len(source_lines)}, hiện tại {len(numbers)}). Gắn tay.")
            failed = True
            continue
        for number, slug in zip(numbers, ids):
            line = lines[number].rstrip()
            match = ATTR_LIST.search(line)
            if not match:
                lines[number] = f"{line} {{ #{slug} }}"
            elif not re.search(r"(?:^|\s)#\S", match.group(1)):
                lines[number] = f"{line[:match.start()]} {{ #{slug} {match.group(1)} }}"
        (ROOT / path).write_text("\n".join(lines), encoding="utf-8")
        if heading_ids(current(path)) != heading_ids(source):
            print(f"{path}: đã gắn nhưng anchor vẫn lệch, kiểm tra tay.")
            failed = True
        else:
            print(f"{path}: {len(numbers)} tiêu đề có anchor.")
    sys.exit(1 if failed else 0)


def cmd_check(args, pkgs):
    sys.exit(1 if run_check(resolve(args.targets, pkgs)) else 0)


def cmd_done(args, pkgs):
    files = resolve(args.targets, pkgs)
    owner_of = {name: p for p in pkgs for _, name, _ in p.files}
    orphans = [f for f in files if f not in owner_of]
    if orphans:
        sys.exit(f"File không thuộc gói nào: {orphans}")
    failed = run_check(files)
    touched = {}
    for path in files:
        if path not in failed:
            p = owner_of[path]
            p.tick(path)
            touched[p.id] = p
    for p in touched.values():
        if all(t for t, _, _ in p.files) and p.status != "reviewed":
            p.meta.update(status="translated", translator=args.who or p.owner, owner="", claimed="")
            print(f"{p.id}: đã dịch xong cả gói.")
        p.save()
    write_progress(packages())
    sys.exit(1 if failed else 0)


def cmd_review(args, pkgs):
    p = find_package(pkgs, args.package)
    if p.status not in ("translated", "reviewed"):
        sys.exit(f"{p.id} chưa dịch xong, không soát được.")
    if run_check([name for _, name, _ in p.files]):
        sys.exit(f"{p.id}: còn lỗi, sửa rồi chạy lại.")
    p.meta.update(status="reviewed", reviewer=args.who)
    p.save()
    write_progress(packages())


def cmd_status(args, pkgs):
    write_progress(pkgs)


def cmd_handoff(args, pkgs):
    total, done, reviewed, _, _ = totals(pkgs)
    LOG_DIR.mkdir(exist_ok=True)
    stamp = dt.datetime.now(TZ).strftime("%Y-%m-%d-%H%M")
    path = LOG_DIR / f"{stamp}-{re.sub(r'[^A-Za-z0-9_-]+', '-', args.who)}.md"
    path.write_text(
        f"---\ndate: {now()}\nwho: {args.who}\npackages: {', '.join(args.packages)}\n"
        f"translated: {pct(done, total):.1f}\nreviewed: {pct(reviewed, total):.1f}\n---\n\n"
        "## Đã làm\n\n- \n\n## Còn dở hoặc cần chú ý\n\n- \n\n## Bước tiếp theo\n\n- \n",
        encoding="utf-8",
    )
    write_progress(pkgs)
    print(f"Điền nội dung vào {path.relative_to(ROOT)}")


def main():
    parser = argparse.ArgumentParser(description="Công cụ điều phối dịch, xem vi/README.md")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("next").add_argument("--who", required=True)
    for name in ("claim", "review"):
        p = sub.add_parser(name)
        p.add_argument("package")
        p.add_argument("--who", required=True)
    for name in ("anchor", "check"):
        sub.add_parser(name).add_argument("targets", nargs="+")
    p = sub.add_parser("done")
    p.add_argument("targets", nargs="+")
    p.add_argument("--who", default="")
    sub.add_parser("status")
    p = sub.add_parser("handoff")
    p.add_argument("packages", nargs="+")
    p.add_argument("--who", required=True)
    args = parser.parse_args()
    globals()["cmd_" + args.command](args, packages())


if __name__ == "__main__":
    main()
