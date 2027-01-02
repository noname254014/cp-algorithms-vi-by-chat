#!/usr/bin/env python3
"""Giả lập nhiều phiên làm song song với vi/team.py trên một repo cục bộ.

    python3 vi/test_team.py            (cần zensical như tool.py; không đụng tới repo thật)

Mỗi bài test dựng một "GitHub" là repo bare tạm, mỗi phiên là một clone riêng.
Gói việc trong đó là gói giả trên file thật, nội dung đưa về bản tiếng Anh tại BASE,
nên test không đổi theo tiến độ dịch.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FILES = [
    "src/string/rabin-karp.md", "src/linear_algebra/determinant-gauss.md",
    "src/linear_algebra/determinant-kraut.md", "src/linear_algebra/rank-matrix.md",
    "src/geometry/length-of-segments-union.md", "src/geometry/check-segments-intersection.md",
    "src/geometry/lines-intersection.md", "src/geometry/area-of-simple-polygon.md",
    "src/others/15-puzzle.md", "src/string/suffix-tree-ukkonen.md",
    "src/combinatorics/bishops-on-chessboard.md", "src/combinatorics/counting_labeled_graphs.md",
    "src/algebra/factorial-divisors.md", "src/geometry/circle-circle-intersection.md",
]
SESSIONS = 6
ENV = {
    **os.environ,
    "GIT_AUTHOR_NAME": "test", "GIT_AUTHOR_EMAIL": "test@example.com",
    "GIT_COMMITTER_NAME": "test", "GIT_COMMITTER_EMAIL": "test@example.com",
    "VI_BRANCH": "devin/vi",
}
ENV.pop("VI_STALE_HOURS", None)


def sh(cwd, *args, check=True, env=ENV):
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True, env=env)
    if check and result.returncode:
        raise AssertionError(f"{args} -> {result.returncode}\n{result.stdout}\n{result.stderr}")
    return result


def fake_translate(path):
    """Thêm một chữ tiếng Việt vào cuối đoạn văn đầu tiên: đủ để qua `tool.py check`."""
    lines = path.read_text(encoding="utf-8").split("\n")
    in_code = in_front = in_math = False
    for i, line in enumerate(lines):
        stripped = line.strip()
        if i == 0 and stripped == "---":
            in_front = True
        elif in_front:
            in_front = stripped != "---"
        elif stripped.startswith(("```", "~~~")):
            in_code = not in_code
        elif not in_code and stripped.count("$$") == 1:
            in_math = not in_math
        elif not in_code and not in_math and len(stripped.split()) >= 5 and stripped[0].isalpha():
            lines[i] = line.rstrip() + " Đã."
            path.write_text("\n".join(lines), encoding="utf-8")
            return
    raise AssertionError(f"{path}: không tìm được câu văn thường")


class TeamTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(tempfile.mkdtemp(prefix="vi-team-"))
        work = cls.root / "seedwork"
        sh(cls.root, "git", "clone", "-q", str(REPO), str(work))
        sh(work, "git", "checkout", "-q", "-B", "devin/vi")
        for source in (REPO / "vi").glob("*.py"):
            shutil.copy(source, work / "vi" / source.name)
        for name in ("vi/BOARD.md", "vi/GLOSSARY.md", ".gitattributes"):
            if (REPO / name).exists():
                shutil.copy(REPO / name, work / name)
        board = work / "vi" / "BOARD.md"  # bảng trống để test đếm dòng từ đầu
        text = board.read_text(encoding="utf-8")
        board.write_text(text[:text.index("\n", text.index("|---|")) + 1], encoding="utf-8")
        base = (work / "vi" / "BASE").read_text().strip()
        for path in FILES:
            (work / path).write_bytes(
                subprocess.run(["git", "show", f"{base}:{path}"], cwd=work, capture_output=True, check=True).stdout)
        for old in (work / "vi" / "packages").glob("*.md"):
            old.unlink()
        for n in range(len(FILES) // 2):
            items = "".join(f"- [ ] {p} (100 từ)\n" for p in FILES[2 * n:2 * n + 2])
            (work / "vi" / "packages" / f"P{n:02d}.md").write_text(
                f"---\nid: P{n:02d}\nsection: Thử\ntitle: Gói {n}\nstatus: todo\nowner:\nclaimed:\n"
                f"translator:\nreviewer:\n---\n\n# P{n:02d}\n\n{items}", encoding="utf-8")
        shutil.rmtree(work / "vi" / "__pycache__", ignore_errors=True)
        sh(work, "git", "add", "-A", "vi", "src")
        if (work / ".gitattributes").exists():
            sh(work, "git", "add", ".gitattributes")
        sh(work, "git", "commit", "-q", "--allow-empty", "-m", "seed")
        cls.seed = cls.root / "seed.git"
        sh(cls.root, "git", "clone", "-q", "--bare", str(work), str(cls.seed))
        cls.seed_commit = sh(cls.seed, "git", "rev-parse", "devin/vi").stdout.strip()

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.root, ignore_errors=True)

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(dir=self.root))
        self.bare = self.tmp / "hub.git"
        sh(self.tmp, "git", "clone", "-q", "--bare", str(self.seed), str(self.bare))
        # Làm chậm lúc nhận push để các phiên chắc chắn chạm nhau.
        hook = self.bare / "hooks" / "pre-receive"
        hook.write_text("#!/bin/sh\nsleep 0.3\n")
        hook.chmod(0o755)

    # ------------------------------------------------------------ tiện ích

    def clone(self, i):
        path = self.tmp / f"s{i}"
        sh(self.tmp, "git", "clone", "-q", "--branch", "devin/vi", str(self.bare), str(path))
        return path

    def team(self, clone, *args, check=True, env=ENV):
        return sh(clone, sys.executable, "vi/team.py", *args, check=check, env=env)

    def together(self, jobs):
        """jobs: [(clone, [args])]. Chạy đồng thời, trả về [(mã thoát, stdout+stderr)]."""
        running = [subprocess.Popen([sys.executable, "vi/team.py", *args], cwd=clone, env=ENV, text=True,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT) for clone, args in jobs]
        outputs = [p.communicate(timeout=300)[0] for p in running]
        return [(p.returncode, out) for p, out in zip(running, outputs)]

    def assert_all_ok(self, results):
        for code, output in results:
            self.assertEqual(code, 0, output)

    def hub(self, path):
        return sh(self.bare, "git", "show", f"devin/vi:{path}").stdout

    def board(self, kind):
        return [line for line in self.hub("vi/BOARD.md").split("\n") if f"| {kind} |" in line]

    def meta(self, package, key):
        return re.search(rf"^{key}:(.*)$", self.hub(f"vi/packages/{package}.md"), re.M).group(1).strip()

    def join(self, count):
        clones = [self.clone(i) for i in range(count)]
        results = self.together([(c, ["start"]) for c in clones])
        self.assert_all_ok(results)
        return clones, [re.search(r"devin-\d+", out).group(0) for _, out in results]

    def claim(self, clone, *args):
        output = self.team(clone, "claim", *args).stdout
        return re.search(r"(?:Đã nhận|LÀM TIẾP) (P\d\d)", output).group(1)

    def files_of(self, package):
        return re.findall(r"^- \[[ x]\] (\S+)", self.hub(f"vi/packages/{package}.md"), re.M)

    def translate_and_review(self, clone, path):
        fake_translate(clone / path)
        self.team(clone, "side", path)

    def assert_linear(self):
        merges = sh(self.bare, "git", "log", "--merges", "--oneline", f"{self.seed_commit}..devin/vi").stdout
        self.assertEqual(merges, "")

    # ------------------------------------------------------------ bài test

    def test_sessions_starting_together_get_different_names(self):
        _, names = self.join(SESSIONS)
        self.assertEqual(len(set(names)), SESSIONS, names)
        self.assertEqual(len(self.board("JOIN")), SESSIONS)
        self.assert_linear()

    def test_sessions_claiming_together_get_different_packages(self):
        clones, names = self.join(SESSIONS)
        results = self.together([(c, ["claim"]) for c in clones])
        self.assert_all_ok(results)
        packages = [re.search(r"Đã nhận (P\d\d)", out).group(1) for _, out in results]
        self.assertEqual(len(set(packages)), SESSIONS, packages)
        for name, package in zip(names, packages):
            self.assertEqual(self.meta(package, "owner"), name)
        self.assertEqual(len(self.board("CLAIM")), SESSIONS)
        self.assert_linear()

    def test_saves_made_together_all_arrive(self):
        clones, _ = self.join(SESSIONS)
        packages = [self.claim(c) for c in clones]
        paths = [self.files_of(p)[0] for p in packages]
        for clone, path in zip(clones, paths):
            self.translate_and_review(clone, path)
        self.assert_all_ok(self.together([(c, ["save", p]) for c, p in zip(clones, paths)]))
        for clone, package, path in zip(clones, packages, paths):
            self.assertEqual(self.hub(path), (clone / path).read_text(encoding="utf-8"), path)
            self.assertIn(f"- [x] {path} ", self.hub(f"vi/packages/{package}.md"))
            status = sh(clone, "git", "status", "--porcelain", "--untracked-files=no").stdout
            self.assertEqual(status, "", "máy của phiên phải sạch sau khi save")
        self.assertEqual(len(self.board("SAVE")), SESSIONS)
        self.assertIn(f"{SESSIONS} / {len(FILES)} file", self.hub("vi/PROGRESS.md"))
        self.assert_linear()

    def test_finishing_a_package_marks_it_translated(self):
        (clone,), (name,) = self.join(1)
        package = self.claim(clone)
        paths = self.files_of(package)
        for path in paths:
            self.translate_and_review(clone, path)
        self.team(clone, "save", *paths)
        self.assertEqual(self.meta(package, "status"), "translated")
        self.assertEqual(self.meta(package, "translator"), name)
        self.assertNotEqual(self.claim(clone), package)

    def test_save_needs_side_by_side_review_first(self):
        (clone,), _ = self.join(1)
        path = self.files_of(self.claim(clone))[0]
        fake_translate(clone / path)
        before = self.hub(path)
        result = self.team(clone, "save", path, check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("team.py side", result.stdout)
        self.assertEqual(self.hub(path), before)

    def test_save_refuses_a_file_that_fails_the_checks(self):
        (clone,), _ = self.join(1)
        path = self.files_of(self.claim(clone))[0]
        self.team(clone, "side", path)
        result = self.team(clone, "save", path, check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("chưa dịch", result.stdout)

    def test_cannot_save_a_file_another_session_holds(self):
        (first, second), (first_name, _) = self.join(2)
        package = self.claim(first)
        self.claim(second)
        path = self.files_of(package)[0]
        self.team(second, "sync")
        self.translate_and_review(second, path)
        before = self.hub(path)
        result = self.team(second, "save", path, check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(first_name, result.stdout)
        self.assertEqual(self.hub(path), before)

    def test_stale_claim_is_taken_over_and_old_owner_is_refused(self):
        (old, new), (_, new_name) = self.join(2)
        package = self.claim(old)
        path = self.files_of(package)[0]
        self.translate_and_review(old, path)
        refused = self.team(new, "claim", package, check=False)
        self.assertNotEqual(refused.returncode, 0, "gói còn mới thì không ai lấy được")
        output = self.team(new, "claim", package, env={**ENV, "VI_STALE_HOURS": "0"}).stdout
        self.assertIn(f"Đã nhận {package}", output)
        self.assertEqual(self.meta(package, "owner"), new_name)
        result = self.team(old, "save", path, check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(new_name, result.stdout)

    def test_release_gives_the_package_back(self):
        (first, second), _ = self.join(2)
        package = self.claim(first)
        refused = self.team(second, "release", package, check=False)
        self.assertNotEqual(refused.returncode, 0)
        self.team(first, "release", package)
        self.assertEqual(self.meta(package, "status"), "todo")
        self.assertEqual(self.claim(second), package)

    def test_sync_keeps_unsaved_work(self):
        (first, second), _ = self.join(2)
        mine = self.files_of(self.claim(first))[0]
        theirs = self.files_of(self.claim(second))[0]
        fake_translate(first / mine)
        draft = (first / mine).read_text(encoding="utf-8")
        self.translate_and_review(second, theirs)
        self.team(second, "save", theirs)
        self.team(first, "sync")
        self.assertEqual((first / mine).read_text(encoding="utf-8"), draft)
        self.assertEqual((first / theirs).read_text(encoding="utf-8"), self.hub(theirs))
        head = sh(first, "git", "rev-parse", "HEAD").stdout
        self.assertEqual(head, sh(self.bare, "git", "rev-parse", "devin/vi").stdout)

    def test_work_committed_by_hand_is_not_lost(self):
        (first, second), _ = self.join(2)
        mine = self.files_of(self.claim(first))[0]
        fake_translate(first / mine)
        draft = (first / mine).read_text(encoding="utf-8")
        sh(first, "git", "commit", "-q", "-am", "tự commit trái luật")
        self.claim(second)
        self.team(first, "side", mine)
        self.team(first, "save", mine)
        self.assertEqual((first / mine).read_text(encoding="utf-8"), draft)
        self.assertEqual(self.hub(mine), draft)
        self.assert_linear()

    def test_first_term_proposal_wins(self):
        (first, second), _ = self.join(2)
        results = self.together([(first, ["term", "zorblax graph", "đồ thị zoblax"]),
                                 (second, ["term", "Zorblax Graph", "đồ thị doblax"])])
        codes = sorted(code for code, _ in results)
        self.assertEqual(codes[0], 0, results)
        self.assertNotEqual(codes[1], 0, results)
        rows = self.board("TERM")
        self.assertEqual(len(rows), 1, rows)
        winner = "đồ thị zoblax" if "zoblax" in rows[0] else "đồ thị doblax"
        self.assertIn(winner, self.team(second, "term", "zorblax graph").stdout)

    def test_glossary_terms_are_not_redefined(self):
        (clone,), _ = self.join(1)
        result = self.team(clone, "term", "back edge", "cạnh lùi", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("cạnh ngược", result.stdout)

    def test_messages_reach_other_sessions(self):
        (first, second), (first_name, _) = self.join(2)
        self.team(first, "msg", "Build lỗi | ở file X\nxem giúp", "--loai", "BLOCK")
        output = self.team(second, "sync").stdout
        self.assertIn("Build lỗi", output)
        self.assertIn(first_name, output)
        self.assertNotIn("Build lỗi", self.team(second, "sync").stdout, "tin đã đọc không in lại")
        self.assertEqual(len(self.board("BLOCK")), 1)

    def test_only_one_session_takes_a_review_file(self):
        (first, second), (first_name, _) = self.join(2)
        results = self.together([(first, ["claim", "vi/reviews/devin-d6287ed.md"]),
                                 (second, ["claim", "vi/reviews/devin-d6287ed.md"])])
        self.assertEqual(sum(code == 0 for code, _ in results), 1, results)

    def test_reviewer_push_never_overwrites_a_newer_file(self):
        (worker, reviewer), _ = self.join(2)
        package = self.claim(worker)
        paths = self.files_of(package)
        for path in paths:
            self.translate_and_review(worker, path)
        self.team(reviewer, "sync")
        self.team(worker, "save", *paths)
        stale_edit = (reviewer / paths[0]).read_text(encoding="utf-8") + "\n"
        (reviewer / paths[0]).write_text(stale_edit, encoding="utf-8")
        result = self.team(reviewer, "push", "-m", "sửa cũ", paths[0], check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertNotEqual(self.hub(paths[0]), stale_edit)

    def test_nothing_is_pushed_from_the_wrong_branch(self):
        (clone,), _ = self.join(1)
        sh(clone, "git", "checkout", "-q", "-b", "khac")
        before = sh(self.bare, "git", "rev-parse", "devin/vi").stdout
        result = self.team(clone, "claim", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("team.py start", result.stdout)
        self.assertEqual(sh(self.bare, "git", "rev-parse", "devin/vi").stdout, before)

    def test_reviewer_can_fix_and_mark_a_package_reviewed(self):
        (worker, reviewer), (_, reviewer_name) = self.join(2)
        package = self.claim(worker)
        paths = self.files_of(package)
        for path in paths:
            self.translate_and_review(worker, path)
        self.team(worker, "save", *paths)
        self.team(reviewer, "sync")
        fixed = (reviewer / paths[0]).read_text(encoding="utf-8").replace("Đã.", "Đã sửa.")
        (reviewer / paths[0]).write_text(fixed, encoding="utf-8")
        self.team(reviewer, "push", "-m", "sửa một câu", paths[0])
        self.assertEqual(self.hub(paths[0]), fixed)
        (reviewer / "vi" / "reviews" / "devin-test.md").write_text("sửa dòng 3\n", encoding="utf-8")
        self.team(reviewer, "push", "-m", "ghi lỗi", "vi/reviews/devin-test.md")
        self.assertEqual(self.hub("vi/reviews/devin-test.md"), "sửa dòng 3\n")
        self.team(reviewer, "review", package)
        self.assertEqual(self.meta(package, "status"), "reviewed")
        self.assertEqual(self.meta(package, "reviewer"), reviewer_name)
        self.assert_linear()


class FormulaTest(unittest.TestCase):
    """Đuôi số thứ tự tiếng Anh được bỏ khi so công thức (RULES.md mục 2)."""

    def math(self, text):
        sys.path.insert(0, str(REPO / "vi"))
        import tool
        return tool.math_list(text)

    def test_english_ordinal_suffix_may_be_dropped(self):
        self.assertEqual(self.math("pha $i_{th}$, $(n-1)_{th}$ và $k^{th}$"), self.math("pha $i$, $(n-1)$ và $k$"))

    def test_other_subscripts_still_count(self):
        self.assertNotEqual(self.math("cạnh $c_{st}$"), self.math("cạnh $c$"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
