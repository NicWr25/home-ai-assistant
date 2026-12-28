"""Check the Markdown conventions used here and resolve local inline links."""

import posixpath
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit


def inspect_markdown(text):
    anchors, links, errors = set(), [], []
    fence = None
    level = 0
    for number, line in enumerate(text.splitlines(), 1):
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{" + str(len(fence)) + r",}\s*", line):
                fence = None
            continue
        if match := re.match(r" {0,3}(`{3,}|~{3,})", line):
            fence = match[1]
            continue
        if heading := re.match(r"^(#{1,6})(.*)$", line):
            depth = len(heading[1])
            title = heading[2].strip()
            if not heading[2].startswith(" ") or not title:
                errors.append(f"{number}: expected a space and title after heading marker")
            if depth > level + 1 or (depth == 1 and level):
                errors.append(f"{number}: invalid heading level")
            level = depth
            slug = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            anchor, suffix = slug, 0
            while anchor in anchors:
                suffix += 1
                anchor = f"{slug}-{suffix}"
            anchors.add(anchor)
        prose = re.sub(r"`[^`]*`", "", line)
        for link in re.finditer(r"\[[^\]]*\]\(([^)]*)\)", prose):
            links.append((number, link[1]))
    if not level:
        errors.append("missing document title")
    if fence:
        errors.append("unclosed code fence")
    return anchors, links, errors


def validate(files, pages):
    directories = {str(parent) for path in files for parent in Path(path).parents}
    parsed = {name: inspect_markdown(text) for name, text in pages.items()}
    for name, (_, links, errors) in parsed.items():
        for error in errors:
            yield f"{name}:{error}"
        for number, href in links:
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            path = unquote(url.path)
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), path)) if path else name
            if not href or target not in files | directories:
                yield f"{name}:{number}: missing link target"
            elif url.fragment and target in parsed and unquote(url.fragment) not in parsed[target][0]:
                yield f"{name}:{number}: missing heading anchor"


if __name__ == "__main__":
    paths = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    files = {path for path in paths if path and Path(path).exists()}
    pages = {path: Path(path).read_text(encoding="utf-8") for path in files
             if path.lower().endswith(".md") and not Path(path).is_symlink()}
    failures = list(validate(files, pages))
    for failure in failures:
        print(failure)
    print(f"Checked {len(pages)} Markdown files, {len(failures)} errors")
    raise SystemExit(bool(failures))
