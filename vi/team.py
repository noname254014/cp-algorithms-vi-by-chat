#!/usr/bin/env python3
"""Cho nhiều phiên làm song song trên nhánh devin/vi mà không đụng nhau. Xem vi/DEVIN.md.

    python3 vi/team.py start                 vào làm: nhận tên, cập nhật máy
    python3 vi/team.py claim [P12]           nhận gói kế tiếp (hoặc gói chỉ định)
    python3 vi/team.py side FILE [--risk]    in song song Anh - Việt để tự soát
    python3 vi/team.py save FILE...          kiểm tra rồi nộp file
    python3 vi/team.py msg "..." [--loai ASK] [--cho devin-2]
    python3 vi/team.py term "english" ["tiếng Việt"]
    python3 vi/team.py board | status | sync
    python3 vi/team.py release P12 [--force]

Người soát:
    python3 vi/team.py push -m "lời nhắn" FILE...
    python3 vi/team.py review P12

Không lệnh nào tạo merge hay rebase. Mỗi lần ghi, script dựng một commit ngay trên
đầu nhánh mới nhất (git plumbing, không đụng file đang làm dở) rồi push. Nếu phiên
khác push trước thì push bị từ chối, script đọc lại bản mới và làm lại từ đầu.
"""
import argparse
import datetime as dt
import hashlib
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from pathlib import Path

import side
import tool

BRANCH = os.environ.get("VI_BRANCH", "devin/vi")
REMOTE_REF = f"refs/remotes/origin/{BRANCH}"
BOARD = "vi/BOARD.md"
PROGRESS = "vi/PROGRESS.md"
# Các file chỉ script này ghi: khi cập nhật máy luôn lấy bản trên nhánh chung.
MANAGED = ("vi/packages/", BOARD, PROGRESS)
STALE_HOURS = float(os.environ.get("VI_STALE_HOURS", "6"))
ATTEMPTS = 60
KINDS = ["NOTE", "ASK", "ANSWER", "BLOCK"]
SHOWN = {"NOTE", "ASK", "ANSWER", "BLOCK", "TERM"}
TIME = "%Y-%m-%d %H:%M"
ROW = re.compile(r"^\| (\d{4}-\d\d-\d\d \d\d:\d\d) \| ([^|]+?) \| ([A-Z]+) \| (.*) \|$", re.M)
BOARD_HEADER = """# Bảng tin chung của các phiên

File duy nhất để các phiên Devin và người soát nói chuyện với nhau. Mỗi việc một dòng, dòng mới ở cuối.
Chỉ ghi bằng `python3 vi/team.py` (nhận gói, nộp file cũng tự ghi). Không sửa, không xóa dòng cũ.

Loại: JOIN vào làm · CLAIM nhận việc · SAVE nộp file · DONE xong gói · RELEASE trả gói · TERM thuật ngữ mới ·
ASK hỏi · ANSWER trả lời · NOTE lưu ý · BLOCK bị chặn · REVIEW đã soát · PUSH người soát sửa

| Thời gian (UTC+7) | Từ | Loại | Nội dung |
|---|---|---|---|
"""


class Stop(Exception):
    """Từ chối có lý do: in ra cho người dùng rồi thoát với mã 1."""


# ---------------------------------------------------------------- git

def run(*args, check=True, data=None, env=None):
    result = subprocess.run(["git", *args], cwd=tool.ROOT, input=data, capture_output=True, env=env)
    if check and result.returncode:
        raise Stop(f"git {' '.join(args)} lỗi:\n{result.stderr.decode(errors='replace')}")
    return result


def out(*args):
    return run(*args).stdout.decode().strip()


def git_dir():
    return Path(out("rev-parse", "--absolute-git-dir"))


def fetch():
    for attempt in range(4):
        result = run("fetch", "--quiet", "origin", f"+refs/heads/{BRANCH}:{REMOTE_REF}", check=False)
        if result.returncode == 0:
            return
        time.sleep(2 ** attempt * random.random())
    raise Stop("Không fetch được nhánh chung:\n" + result.stderr.decode(errors="replace"))


def blob(commit, path):
    result = run("rev-parse", "--verify", "--quiet", f"{commit}:{path}", check=False)
    return result.stdout.decode().strip() if result.returncode == 0 else None


def work_blob(path):
    full = tool.ROOT / path
    if full.is_symlink():
        return run("hash-object", "--stdin", data=os.readlink(full).encode()).stdout.decode().strip()
    return out("hash-object", "--", path) if full.is_file() else None


def read(commit, path, default=""):
    result = run("cat-file", "blob", f"{commit}:{path}", check=False)
    return result.stdout.decode("utf-8") if result.returncode == 0 else default


def is_ancestor(old, new):
    return run("merge-base", "--is-ancestor", old, new, check=False).returncode == 0


def make_commit(tip, changes, message):
    """Commit con của `tip` với các file trong `changes`, không đụng index và file trên máy."""
    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "GIT_INDEX_FILE": os.path.join(tmp, "index")}
        run("read-tree", tip, env=env)
        for path, data in changes.items():
            sha = run("hash-object", "-w", "--stdin", "--path", path, data=data).stdout.decode().strip()
            entry = out("ls-tree", tip, "--", path)
            mode = entry.split()[0] if entry else "100644"
            run("update-index", "--add", "--cacheinfo", f"{mode},{sha},{path}", env=env)
        tree = run("write-tree", env=env).stdout.decode().strip()
    # Mã riêng cho mỗi lần ghi. Thiếu nó, hai phiên ghi cùng nội dung trong cùng một giây tạo ra
    # cùng một commit: cả hai push "thành công" và cùng tưởng mình thắng.
    return out("commit-tree", tree, "-p", tip, "-m", message, "-m", f"Vi-Op: {uuid.uuid4().hex}")


def transact(build, message):
    """build(tip) trả {đường dẫn: bytes}. Commit lên đầu nhánh mới nhất; bị giành trước thì làm lại."""
    require_branch()
    stuck = 0
    for attempt in range(ATTEMPTS):
        fetch()
        tip = out("rev-parse", REMOTE_REF)
        changes = build(tip)
        if not changes:
            return tip
        commit = make_commit(tip, changes, message)
        result = run("push", "--quiet", "origin", f"{commit}:refs/heads/{BRANCH}", check=False)
        if result.returncode == 0:
            run("update-ref", REMOTE_REF, commit)
            return commit
        fetch()
        newest = out("rev-parse", REMOTE_REF)
        if is_ancestor(commit, newest):
            return commit
        stuck = stuck + 1 if newest == tip else 0
        if stuck >= 4:
            raise Stop("Push không được dù không ai push trước:\n" + result.stderr.decode(errors="replace"))
        time.sleep(random.uniform(0.1, 0.5) * min(attempt + 1, 8))
    raise Stop("Quá nhiều phiên cùng ghi, chạy lại lệnh này.")


def local_base(tip):
    return out("merge-base", "HEAD", tip)


def require_branch():
    if out("rev-parse", "--abbrev-ref", "HEAD") != BRANCH:
        raise Stop(f"Máy không ở nhánh {BRANCH}. Chạy: python3 vi/team.py start")


def sync():
    """Đưa máy lên đầu nhánh chung mà không mất việc đang làm dở."""
    require_branch()
    target = out("rev-parse", REMOTE_REF)
    head = out("rev-parse", "HEAD")
    if head == target:
        return
    base = local_base(target)
    stamp = dt.datetime.now(tool.TZ).strftime("%Y%m%d-%H%M%S")
    if base != head:
        run("update-ref", f"refs/vi-backup/{stamp}", head)
        print(f"Có commit tự tạo trên máy (đã lưu ở refs/vi-backup/{stamp}). Đừng tự commit, hãy dùng save.")
    changed = run("diff", "--name-only", "-z", "--no-renames", base, target).stdout.decode()
    kept = []
    for path in filter(None, changed.split("\0")):
        have, want, old = work_blob(path), blob(target, path), blob(base, path)
        if have == want:
            continue
        if have != old:
            if not path.startswith(MANAGED):
                kept.append(path)
                continue
            if have is not None:
                copy = git_dir() / "vi-backup" / stamp / path
                copy.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(tool.ROOT / path, copy)
                print(f"{path} do script quản lý, bản sửa tay được cất ở {copy}.")
        if want is None:
            (tool.ROOT / path).unlink(missing_ok=True)
        else:
            run("checkout", "-q", target, "--", path)
    run("reset", "-q", target)
    if kept:
        print("GIỮ BẢN TRÊN MÁY (nhánh chung cũng đổi file này, xem `git diff` trước khi nộp): " + ", ".join(kept))


# ---------------------------------------------------------------- bảng tin, gói, phiên

def rows(commit):
    return ROW.findall(read(commit, BOARD))


def with_rows(tip, who, entries):
    text = read(tip, BOARD) or BOARD_HEADER
    for kind, message in entries:
        clean = " ".join(message.split()).replace("|", "\\|")
        text = text.rstrip("\n") + f"\n| {tool.now()} | {who} | {kind} | {clean} |\n"
    return text.encode()


def load(tip):
    names = out("ls-tree", "-r", "--name-only", tip, "--", "vi/packages").split("\n")
    return [tool.Package(tool.ROOT / name, read(tip, name)) for name in sorted(names) if name.endswith(".md")]


def package_changes(packages, touched):
    changes = {f"vi/packages/{p.path.name}": p.dumps().encode() for p in touched}
    changes[PROGRESS] = tool.render_progress(packages).encode()
    return changes


def session_file():
    return git_dir() / "vi-session"


def me():
    if not session_file().is_file():
        raise Stop("Chưa vào làm. Chạy: python3 vi/team.py start")
    return session_file().read_text().strip()


def last_seen(owner, claimed, board):
    return max([claimed] + [when for when, who, _, _ in board if who == owner])


def is_stale(owner, claimed, board):
    try:
        seen = dt.datetime.strptime(last_seen(owner, claimed, board), TIME).replace(tzinfo=tool.TZ)
    except ValueError:
        return True
    return dt.datetime.now(tool.TZ) - seen >= dt.timedelta(hours=STALE_HOURS)


def show_new(commit):
    """In tin của phiên khác mà phiên này chưa thấy."""
    marker = git_dir() / "vi-seen"
    seen = int(marker.read_text()) if marker.is_file() else 0
    board, name = rows(commit), me()
    news = [f"  {when} {who} [{kind}] {text}" for when, who, kind, text in board[seen:]
            if who != name and kind in SHOWN]
    if news:
        print("Tin mới trên bảng:\n" + "\n".join(news))
    marker.write_text(str(len(board)))


def finish(commit):
    sync()
    show_new(commit)


def methods():
    """Cột "Cách làm" trong vi/DEVIN_QUEUE.md."""
    queue = tool.VI / "DEVIN_QUEUE.md"
    text = queue.read_text(encoding="utf-8") if queue.is_file() else ""
    return dict(re.findall(r"^\| P\d+ \| (\S+) \| \d+ \| (.*?) \|$", text, re.M))


def show_package(package):
    how = methods()
    for ticked, name, words in package.files:
        print(f"  [{'x' if ticked else ' '}] {name} ({words} từ) {how.get(name, '')}")


def find(packages, ident):
    for package in packages:
        if package.id == ident:
            return package
    raise Stop(f"Không có gói {ident}.")


def relative(path):
    full = Path(path) if Path(path).is_absolute() else Path.cwd() / path
    if not full.is_file():
        full = tool.ROOT / path
    if not full.is_file():
        raise Stop(f"Không thấy file {path}.")
    return Path(os.path.abspath(full)).relative_to(tool.ROOT).as_posix()


def side_marker(path):
    return git_dir() / "vi-side" / hashlib.sha1(path.encode()).hexdigest()


# ---------------------------------------------------------------- lệnh

def cmd_start(args):
    fetch()
    if out("rev-parse", "--abbrev-ref", "HEAD") != BRANCH:
        if out("status", "--porcelain", "--untracked-files=no"):
            raise Stop("Còn file sửa dở ở nhánh khác. Chạy `git stash`, rồi `start`, rồi `git stash pop`.")
        if run("rev-parse", "--verify", "--quiet", BRANCH, check=False).returncode == 0:
            if not is_ancestor(BRANCH, REMOTE_REF):
                backup = f"vi-backup-{dt.datetime.now(tool.TZ):%Y%m%d-%H%M%S}"
                run("branch", backup, BRANCH)
                print(f"Nhánh {BRANCH} trên máy có commit riêng, đã lưu ở {backup}.")
        run("checkout", "-q", "-B", BRANCH, REMOTE_REF)
    if session_file().is_file() and not args.new and not args.name:
        print(f"Đã có tên từ trước: {me()}. Nếu đây là một phiên MỚI, chạy lại với --new.")
    else:
        chosen = {}

        def build(tip):
            numbers = [0]
            for _, who, _, _ in rows(tip):
                numbers += map(int, re.findall(r"^devin-(\d+)$", who))
            for package in load(tip):
                for who in (package.owner, package.translator):
                    numbers += map(int, re.findall(r"^devin-(\d+)$", who))
            chosen["name"] = args.name or f"devin-{max(numbers) + 1}"
            return {BOARD: with_rows(tip, chosen["name"], [("JOIN", "vào làm")])}

        transact(build, "vi: thêm một phiên vào bảng tin")
        session_file().write_text(chosen["name"])
        print(f"Tên phiên của bạn: {chosen['name']}")
    fetch()
    finish(REMOTE_REF)
    for package in load(REMOTE_REF):
        if package.status == "doing" and package.owner == me():
            print(f"Bạn đang giữ {package.id}:")
            show_package(package)


def cmd_claim(args):
    name, result = me(), {}

    def build(tip):
        board, packages = rows(tip), load(tip)
        result.clear()
        if args.package and "reviews/" in args.package:
            key = "vi/reviews/" + args.package.split("reviews/")[1]
            for when, who, kind, text in board:
                if kind == "CLAIM" and text.startswith(key) and who != name and not is_stale(who, when, board):
                    raise Stop(f"{who} đang sửa theo {key}. Làm việc khác.")
            result["review"] = key
            return {BOARD: with_rows(tip, name, [("CLAIM", key)])}
        mine = [p for p in packages if p.status == "doing" and p.owner == name]
        if args.package:
            package = find(packages, args.package)
            if package.status in ("translated", "reviewed"):
                raise Stop(f"{package.id} đã dịch xong.")
            if mine and mine[0].id != package.id:
                raise Stop(f"Bạn đang giữ {mine[0].id}. Làm xong hoặc `release {mine[0].id}` trước.")
            if package.status == "doing" and package.owner != name and not is_stale(
                    package.owner, package.claimed, board):
                raise Stop(f"{package.id} đang do {package.owner} làm (hoạt động lần cuối "
                           f"{last_seen(package.owner, package.claimed, board)}).")
        elif mine:
            package = mine[0]
        else:
            free = [p for p in packages if p.status == "todo"
                    or (p.status == "doing" and is_stale(p.owner, p.claimed, board))]
            if not free:
                raise Stop("Hết gói rảnh. Báo người dùng và kết thúc phiên.")
            package = free[0]
        result["package"] = package
        if package.status == "doing" and package.owner == name:
            result["resume"] = True
            return {}
        note = f" (nhận lại của {package.owner})" if package.status == "doing" else ""
        package.meta.update(status="doing", owner=name, claimed=tool.now())
        changes = package_changes(packages, [package])
        changes[BOARD] = with_rows(tip, name, [("CLAIM", f"{package.id}: {package.title}{note}")])
        return changes

    commit = transact(build, "vi: nhận việc")
    finish(commit)
    if "review" in result:
        print(f"Đã nhận sửa theo {result['review']}. Sửa xong thì `save` từng file.")
    else:
        package = result["package"]
        print(f"{'LÀM TIẾP' if result.get('resume') else 'Đã nhận'} {package.id} ({package.section}: {package.title})")
        show_package(package)


def cmd_side(args):
    path = relative(args.file)
    print(side.render(path, risk_only=args.risk, first=args.tu, last=args.den))
    marker = side_marker(path)
    marker.parent.mkdir(exist_ok=True)
    marker.write_text(work_blob(path))


def cmd_save(args):
    name = me()
    files = [relative(f) for f in args.files]
    if tool.run_check(files):
        raise Stop("Còn lỗi: sửa hết LỖI rồi save lại. Chưa nộp gì.")
    for path in files:
        if not side_marker(path).is_file():
            raise Stop(f"Chưa tự soát {path}. Chạy: python3 vi/team.py side {path}")
        if side_marker(path).read_text() != work_blob(path):
            print(f"Lưu ý: {path} đã sửa sau lần `side` cuối; sửa nhiều thì chạy `side --risk` lại.")
    result = {}

    def build(tip):
        base, packages = local_base(tip), load(tip)
        owner_of = {item: p for p in packages for _, item, _ in p.files}
        changes, touched, saved, done = {}, {}, [], []
        for path in files:
            package = owner_of.get(path)
            if not package:
                raise Stop(f"{path} không thuộc gói nào.")
            if package.status == "todo":
                raise Stop(f"Gói {package.id} chưa có ai nhận. Chạy: python3 vi/team.py claim {package.id}")
            if package.status == "doing" and package.owner != name:
                raise Stop(f"Gói {package.id} giờ do {package.owner} giữ: không nộp {path}. "
                           "Bỏ file này, chạy `claim` để nhận việc khác.")
            real = tool.real(path)
            want = work_blob(real)
            if blob(tip, real) not in (blob(base, real), want):
                raise Stop(f"{real} đã bị người khác đổi trên nhánh chung. Chạy `sync`, "
                           "xem `git diff`, gộp tay phần của họ rồi save lại.")
            ticked = {item for t, item, _ in package.files if t}
            if blob(tip, real) != want:
                changes[real] = (tool.ROOT / real).read_bytes()
            if path not in ticked or real in changes:
                saved.append(path)
                touched[package.id] = package
            package.tick(path)
        for package in touched.values():
            if package.status == "doing" and all(t for t, _, _ in package.files):
                package.meta.update(status="translated", translator=name, owner="", claimed="")
                done.append(package.id)
        result.update(saved=saved, done=done)
        if not saved:
            return {}
        changes.update(package_changes(packages, touched.values()))
        entries = [("SAVE", ", ".join(saved))] + [("DONE", f"{ident} xong cả gói") for ident in done]
        changes[BOARD] = with_rows(tip, name, entries)
        return changes

    commit = transact(build, "vi: dịch " + ", ".join(Path(f).name for f in files))
    finish(commit)
    print("Đã nộp: " + (", ".join(result["saved"]) or "không có gì mới"))
    for ident in result["done"]:
        print(f"{ident} xong. Chạy `zensical build --strict`, rồi `claim` gói tiếp.")


def post(kind, message):
    name = me()
    commit = transact(lambda tip: {BOARD: with_rows(tip, name, [(kind, message)])}, f"vi: tin {kind}")
    finish(commit)


def cmd_msg(args):
    post(args.loai, (f"→ {args.cho}: " if args.cho else "") + args.text)
    print("Đã đăng.")


def glossary(tip):
    """{thuật ngữ tiếng Anh viết thường: (bản dịch, nguồn)} từ GLOSSARY.md rồi tới bảng tin."""
    terms = {}
    for english, vietnamese in re.findall(r"^\| ([^|\n]+?) \| ([^|\n]+?) \|$", read(tip, "vi/GLOSSARY.md"), re.M):
        if english in ("English",) or set(english) <= set("-: "):
            continue
        for piece in [english, *re.split(r"\s*[,/]\s*", re.sub(r"\s*\(.*?\)", "", english))]:
            terms.setdefault(piece.strip().lower(), (vietnamese, "GLOSSARY.md"))
    for _, who, kind, text in rows(tip):
        if kind == "TERM":
            english, _, vietnamese = text.partition(" = ")
            terms.setdefault(english.strip().lower(), (vietnamese.strip(), who))
    return terms


def cmd_term(args):
    word = args.english.strip().lower()

    def existing(tip):
        return glossary(tip).get(word)

    if not args.vietnamese:
        fetch()
        terms = glossary(REMOTE_REF)
        if word in terms:
            print(f"{args.english} = {terms[word][0]}  ({terms[word][1]})")
        else:
            near = [f"  {k} = {v[0]}" for k, v in terms.items() if word in k][:10]
            print(f"Chưa có '{args.english}'." + ("\nGần giống:\n" + "\n".join(near) if near else ""))
        return
    name = me()

    def build(tip):
        found = existing(tip)
        if found:
            raise Stop(f"Đã có: {args.english} = {found[0]} ({found[1]}). Dùng đúng từ này. "
                       "Không đồng ý thì `msg --loai ASK --cho claude`.")
        return {BOARD: with_rows(tip, name, [("TERM", f"{args.english.strip()} = {args.vietnamese.strip()}")])}

    finish(transact(build, "vi: thêm thuật ngữ"))
    print("Đã ghi thuật ngữ.")


def cmd_board(args):
    fetch()
    for when, who, kind, text in rows(REMOTE_REF)[-args.n:]:
        print(f"{when} {who} [{kind}] {text}")
    if session_file().is_file():
        (git_dir() / "vi-seen").write_text(str(len(rows(REMOTE_REF))))


def cmd_status(args):
    fetch()
    packages, board = load(REMOTE_REF), rows(REMOTE_REF)
    print(tool.progress_line(packages))
    for p in packages:
        if p.status == "doing":
            flag = " (quá lâu không hoạt động, được nhận lại)" if is_stale(p.owner, p.claimed, board) else ""
            print(f"  {p.id} {p.owner}: {sum(t for t, _, _ in p.files)}/{len(p.files)} file, "
                  f"lần cuối {last_seen(p.owner, p.claimed, board)}{flag}")
    free = [p.id for p in packages if p.status == "todo"]
    print(f"Còn {len(free)} gói chưa ai nhận: {', '.join(free)}")


def cmd_sync(args):
    fetch()
    finish(REMOTE_REF)
    print("Máy đã cập nhật.")


def cmd_release(args):
    name = me()

    def build(tip):
        packages = load(tip)
        package = find(packages, args.package)
        if package.status != "doing":
            raise Stop(f"{package.id} không ở trạng thái đang làm.")
        if package.owner != name and not args.force:
            raise Stop(f"{package.id} do {package.owner} giữ. Chỉ dùng --force khi người dùng bảo phiên đó đã bỏ.")
        package.meta.update(status="todo", owner="", claimed="")
        changes = package_changes(packages, [package])
        changes[BOARD] = with_rows(tip, name, [("RELEASE", package.id)])
        return changes

    finish(transact(build, f"vi: trả gói {args.package}"))
    print(f"Đã trả {args.package}.")


def cmd_push(args):
    name = me()
    files = [tool.real(relative(f)) for f in args.files]

    def build(tip):
        base, changes = local_base(tip), {}
        for path in files:
            want = work_blob(path)
            if blob(tip, path) == want:
                continue
            if blob(tip, path) != blob(base, path):
                raise Stop(f"{path} đã đổi trên nhánh chung. Chạy `sync`, xem `git diff`, sửa lại rồi push.")
            changes[path] = (tool.ROOT / path).read_bytes()
        if not changes:
            return {}
        note = f"{args.m} ({', '.join(changes)})"
        packages = load(tip)
        for package in packages:
            path = f"vi/packages/{package.path.name}"
            if path in changes:
                fresh = tool.Package(package.path, changes[path].decode())
                package.meta, package.body = fresh.meta, fresh.body
        changes[PROGRESS] = tool.render_progress(packages).encode()
        changes[BOARD] = with_rows(tip, name, [("PUSH", note)])
        return changes

    finish(transact(build, "vi: " + args.m))
    print("Đã push.")


def cmd_review(args):
    name = me()
    fetch()
    finish(REMOTE_REF)
    package = find(load(REMOTE_REF), args.package)
    files = [item for _, item, _ in package.files]
    if tool.run_check(files):
        raise Stop(f"{package.id}: còn lỗi, chưa đánh dấu.")

    def build(tip):
        packages = load(tip)
        package = find(packages, args.package)
        if package.status not in ("translated", "reviewed"):
            raise Stop(f"{package.id} chưa dịch xong.")
        for path in files:
            if work_blob(tool.real(path)) != blob(tip, tool.real(path)):
                raise Stop(f"{path} trên máy khác nhánh chung. `push` phần sửa (hoặc `sync`) trước.")
        package.meta.update(status="reviewed", reviewer=name)
        changes = package_changes(packages, [package])
        changes[BOARD] = with_rows(tip, name, [("REVIEW", f"{package.id} đã soát")])
        return changes

    finish(transact(build, f"vi: đã soát {args.package}"))
    print(f"{args.package} đã đánh dấu soát xong.")


def main():
    parser = argparse.ArgumentParser(description="Làm song song nhiều phiên, xem vi/DEVIN.md")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("start")
    p.add_argument("--new", action="store_true", help="bỏ tên cũ, lấy tên mới")
    p.add_argument("--name", help="tên tự chọn, ví dụ claude")
    sub.add_parser("claim").add_argument("package", nargs="?")
    p = sub.add_parser("side")
    p.add_argument("file")
    p.add_argument("--risk", action="store_true")
    p.add_argument("--tu", type=int, default=1)
    p.add_argument("--den", type=int)
    sub.add_parser("save").add_argument("files", nargs="+")
    p = sub.add_parser("msg")
    p.add_argument("text")
    p.add_argument("--loai", choices=KINDS, default="NOTE")
    p.add_argument("--cho")
    p = sub.add_parser("term")
    p.add_argument("english")
    p.add_argument("vietnamese", nargs="?")
    sub.add_parser("board").add_argument("--n", type=int, default=30)
    sub.add_parser("status")
    sub.add_parser("sync")
    p = sub.add_parser("release")
    p.add_argument("package")
    p.add_argument("--force", action="store_true")
    p = sub.add_parser("push")
    p.add_argument("files", nargs="+")
    p.add_argument("-m", required=True)
    sub.add_parser("review").add_argument("package")
    args = parser.parse_args()
    try:
        globals()["cmd_" + args.command](args)
    except Stop as reason:
        print(reason)
        sys.exit(1)


if __name__ == "__main__":
    main()
