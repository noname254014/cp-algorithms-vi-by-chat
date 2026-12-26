#!/usr/bin/env python3
"""Mirror the English docs and overlay standalone Vietnamese article translations."""

import argparse
import json
import posixpath
import re
import shutil
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src"
DESTINATION = ROOT / "src_vi"
AGGREGATE = ROOT / "translations" / "vi" / "translated_vi.md"
ARTICLES_DIRECTORY = ROOT / "translations" / "vi" / "articles"
MANIFEST = ROOT / "translations" / "vi" / "source_mirror_manifest.json"
LOCALIZED_SITE_FILES = {
    "index.md",
    "index_body",
    "navigation.md",
    "tags.md",
    "preview.md",
    "contrib.md",
    "code_of_conduct.md",
}
ARTICLE_MARKER = re.compile(r"`(src/[^`]+\.md)`")
SOURCE_LINK = re.compile(
    r"(?P<before>\]\(|src=\")(?P<prefix>(?:\.\./)+)src/(?P<target>[^)#>\s\"']+)"
)
UNMARKED_ARTICLES = {
    "# Phương trình Diophantine tuyến tính": "src/algebra/linear-diophantine-equation.md",
    "# Định lý phần dư Trung Hoa": "src/algebra/chinese-remainder-theorem.md",
    "# Hàm phi Euler": "src/algebra/phi-function.md",
    "# Lũy thừa nhị phân": "src/algebra/binary-exp.md",
    "# Số học độ chính xác tùy ý": "src/algebra/big-integer.md",
    "# Logarit rời rạc": "src/algebra/discrete-log.md",
    "# Dãy Fibonacci": "src/algebra/fibonacci-numbers.md",
    "# Thao tác bit": "src/algebra/bit-manipulation.md",
    "# Sàng Eratosthenes": "src/algebra/sieve-of-eratosthenes.md",
    "# Phân số liên tục": "src/algebra/continued-fractions.md",
    "# Phân tích thừa số nguyên": "src/algebra/factorization.md",
    "# Biến đổi Fourier nhanh": "src/algebra/fft.md",
    "# Phép toán trên đa thức và chuỗi": "src/algebra/polynomial.md",
}


def load_manifest():
    if not MANIFEST.exists():
        return set()
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not all(isinstance(item, str) for item in data):
        raise ValueError(f"Invalid source mirror manifest: {MANIFEST}")
    return set(data)


def extract_articles():
    lines = AGGREGATE.read_text(encoding="utf-8").splitlines(keepends=True)
    marker_paths = []
    for line_number, line in enumerate(lines):
        match = ARTICLE_MARKER.search(line)
        if not match:
            continue
        source_path = PurePosixPath(match.group(1))
        if len(source_path.parts) != 3 or source_path.parts[0] != "src":
            continue
        if not (SOURCE / Path(*source_path.parts[1:])).is_file():
            raise FileNotFoundError(f"Translation marker references missing source: {source_path}")
        marker_paths.append((line_number, source_path))

    headings = []
    in_fence = False
    for line_number, line in enumerate(lines):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
        elif not in_fence and line.startswith("# "):
            headings.append((line_number, line.rstrip("\r\n")))

    articles_by_heading = {}
    marker_headings = set()
    for marker_line, source_path in marker_paths:
        heading = next(
            (index for index, title in headings if index > marker_line),
            None,
        )
        if heading is None:
            raise ValueError(f"Missing article heading after translation marker: {source_path}")
        if heading in marker_headings:
            raise ValueError(f"Multiple translation markers before one heading: {source_path}")
        marker_headings.add(heading)
        articles_by_heading[heading] = (source_path, marker_line)

    found_unmarked = set()
    for heading_line, title in headings:
        if title not in UNMARKED_ARTICLES:
            continue
        source_path = PurePosixPath(UNMARKED_ARTICLES[title])
        if not (SOURCE / Path(*source_path.parts[1:])).is_file():
            raise FileNotFoundError(f"Translation heading references missing source: {source_path}")
        if heading_line in articles_by_heading:
            raise ValueError(f"Article has both a source marker and an unmarked mapping: {title}")
        articles_by_heading[heading_line] = (source_path, None)
        found_unmarked.add(title)

    missing_unmarked = set(UNMARKED_ARTICLES) - found_unmarked
    if missing_unmarked:
        raise ValueError(f"Unmarked article headings not found in aggregate: {sorted(missing_unmarked)}")

    ordered_articles = sorted(articles_by_heading.items())
    articles = {}
    for article_index, (heading_line, (source_path, marker_line)) in enumerate(ordered_articles):
        start_line = marker_line + 1 if marker_line is not None else heading_line
        if article_index + 1 < len(ordered_articles):
            next_heading, (_, next_marker) = ordered_articles[article_index + 1]
            if next_marker is None:
                end_line = next_heading
            else:
                section_heading = next_marker - 1
                while section_heading >= 0 and not lines[section_heading].strip():
                    section_heading -= 1
                if section_heading < 0 or not lines[section_heading].startswith("## "):
                    raise ValueError(f"Missing section heading before translation marker: {next_marker + 1}")
                end_line = section_heading - 1
                while end_line >= 0 and not lines[end_line].strip():
                    end_line -= 1
                if end_line < 0 or lines[end_line].strip() != "---":
                    raise ValueError(f"Missing section separator before translation marker: {next_marker + 1}")
        else:
            end_line = len(lines)
        body_lines = lines[start_line:end_line]

        body = "".join(body_lines).strip()
        if marker_line is None:
            body = source_front_matter(source_path) + body
        if not body:
            raise ValueError(f"Empty translated article: {source_path}")

        article_relative = PurePosixPath(*source_path.parts[1:])

        def rewrite_source_link(match):
            target_text = match.group("target")
            target_path, separator, query = target_text.partition("?")
            target = PurePosixPath(target_path)
            relative_target = posixpath.relpath(target.as_posix(), article_relative.parent.as_posix())
            return match.group("before") + relative_target + (separator + query if separator else "")

        body = SOURCE_LINK.sub(rewrite_source_link, body)
        articles[article_relative.as_posix()] = body + "\n"

    if not articles:
        raise ValueError(f"No article translations found in {AGGREGATE}")
    return articles


def source_front_matter(source_path):
    source_file = SOURCE / Path(*source_path.parts[1:])
    lines = source_file.read_text(encoding="utf-8").splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return ""
    closing = next((index for index in range(1, len(lines)) if lines[index].strip() == "---"), None)
    if closing is None:
        raise ValueError(f"Unclosed source front matter: {source_path}")
    return "".join(lines[: closing + 1]).strip() + "\n\n"


def import_aggregate_articles():
    articles = extract_articles()
    for relative, content in articles.items():
        relative_path = PurePosixPath(relative)
        destination = ARTICLES_DIRECTORY / Path(*relative_path.parts)
        destination.parent.mkdir(parents=True, exist_ok=True)
        lines = content.splitlines()
        if not lines or lines[0].strip() != "---":
            metadata = source_front_matter(PurePosixPath("src") / relative_path)
            if metadata:
                content = metadata + "\n" + content
                lines = content.splitlines()

        attribution = (
            f"> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/"
            f"blob/main/src/{relative}); giấy phép "
            "[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)."
        )
        lines = [
            line for line in lines
            if not line.startswith("> **Bản dịch:** [Bài gốc]")
        ]
        if lines and lines[0].strip() == "---":
            closing = next(
                (index for index in range(1, len(lines)) if lines[index].strip() == "---"),
                None,
            )
            if closing is None:
                raise ValueError(f"Unclosed front matter: {relative}")
            lines[closing + 1:closing + 1] = ["", attribution, ""]
        else:
            lines = [attribution, ""] + lines
        destination.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")
    print(f"Imported {len(articles)} articles into {ARTICLES_DIRECTORY}")


def load_translated_articles():
    if not ARTICLES_DIRECTORY.is_dir():
        raise FileNotFoundError(
            f"Translation directory not found: {ARTICLES_DIRECTORY}. "
            "Run scripts/build_vi.py --import-aggregate once to migrate the existing translations."
        )

    articles = {}
    for translation_file in sorted(ARTICLES_DIRECTORY.rglob("*.md")):
        relative = translation_file.relative_to(ARTICLES_DIRECTORY).as_posix()
        source_file = SOURCE / Path(*PurePosixPath(relative).parts)
        if not source_file.is_file():
            raise FileNotFoundError(f"Translation has no matching source article: {relative}")
        content = translation_file.read_text(encoding="utf-8")
        if not content.strip():
            raise ValueError(f"Empty translation: {relative}")
        source_url = (
            "https://github.com/cp-algorithms/cp-algorithms/blob/main/src/"
            + relative
        )
        if source_url not in content or "CC BY-SA 4.0" not in content:
            raise ValueError(f"Missing source attribution or license in translation: {relative}")
        articles[relative] = content.rstrip() + "\n"

    if not articles:
        raise ValueError(f"No translated articles found in {ARTICLES_DIRECTORY}")
    return articles


def mirror_sources(translated_paths):
    previous_manifest = load_manifest()
    generated_paths = set()
    copied = 0

    for source_file in SOURCE.rglob("*"):
        if not source_file.is_file():
            continue
        relative = source_file.relative_to(SOURCE).as_posix()
        if relative in LOCALIZED_SITE_FILES or relative in translated_paths:
            continue
        if relative.startswith("overrides/"):
            continue

        destination_file = DESTINATION / Path(*PurePosixPath(relative).parts)
        if relative in previous_manifest or not destination_file.exists():
            destination_file.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_file, destination_file)
            generated_paths.add(relative)
            copied += 1

    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(
        json.dumps(sorted(generated_paths), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return copied


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--import-aggregate",
        action="store_true",
        help="Import the legacy aggregate translations into translations/vi/articles.",
    )
    args = parser.parse_args()
    if args.import_aggregate:
        import_aggregate_articles()
        return

    articles = load_translated_articles()
    copied = mirror_sources(set(articles))
    for relative, content in articles.items():
        destination = DESTINATION / Path(*PurePosixPath(relative).parts)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8", newline="\n")

    print(f"Mirrored or refreshed {copied} source files in {DESTINATION}")
    print(f"Applied {len(articles)} translated articles:")
    counts = {}
    for relative in articles:
        section = PurePosixPath(relative).parts[0]
        counts[section] = counts.get(section, 0) + 1
    for section, count in sorted(counts.items()):
        print(f"  {section}: {count}")


if __name__ == "__main__":
    main()
