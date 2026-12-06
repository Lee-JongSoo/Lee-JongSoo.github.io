#!/usr/bin/env python3
"""study-notes 저장소의 노트를 Chirpy 포스트로 변환한다.

사용법: python3 tools/sync_notes.py <study-notes 경로> <블로그 루트 경로>

- <study-notes>/posts.yml 에 있는 노트만 변환한다.
- 첫 번째 '# 제목' 줄은 front matter 의 title 로 옮기고 본문에서 뺀다.
- 노트 옆 그림 폴더의 이미지는 assets/img/posts/<slug>/ 로 복사하고 경로를 바꾼다.
- 다른 노트(.md)로 가는 링크는 블로그 글 주소로 바꾼다. 블로그에 없는 노트면 링크를 풀어 글자만 남긴다.
- source 가 있으면(요약 글) 글 끝에 GitHub 원본 노트 링크를 붙인다.
"""

import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote, unquote

import yaml

NOTES_REPO_URL = "https://github.com/Lee-JongSoo/study-notes"

IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s#]+\.md)(#[^)\s]*)?\)")
H1_RE = re.compile(r"^#\s+(.+?)\s*$")
ANCHOR_RE = re.compile(r'<a id="([^"]+)"></a>')


def yaml_str(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main() -> int:
    notes_root = Path(sys.argv[1]).resolve()
    site_root = Path(sys.argv[2]).resolve()
    entries = yaml.safe_load((notes_root / "posts.yml").read_text(encoding="utf-8")) or []

    posts_dir = site_root / "_posts"
    img_root = site_root / "assets" / "img" / "posts"
    posts_dir.mkdir(parents=True, exist_ok=True)
    # 이전에 생성한 글·그림은 지우고 다시 만든다(노트에서 지운 글이 블로그에 남지 않도록).
    for old in posts_dir.glob("*.md"):
        old.unlink()
    shutil.rmtree(img_root, ignore_errors=True)

    slug_by_file = {(notes_root / e["file"]).resolve(): e["slug"] for e in entries}

    for e in entries:
        src = (notes_root / e["file"]).resolve()
        slug = e["slug"]
        if not re.fullmatch(r"[a-z0-9-]+", slug):
            raise SystemExit(f"잘못된 slug: {slug}")
        lines = src.read_text(encoding="utf-8").splitlines()

        title = e.get("title")
        for i, line in enumerate(lines):
            m = H1_RE.match(line)
            if m:
                title = title or m.group(1)
                del lines[i]
                break
        if not title:
            raise SystemExit(f"제목을 찾을 수 없음: {e['file']}")
        body = "\n".join(lines).lstrip("\n")

        def replace_image(m: re.Match) -> str:
            alt, url = m.group(1), m.group(2)
            if re.match(r"[a-z]+://", url) or url.startswith("/"):
                return m.group(0)
            img = (src.parent / unquote(url)).resolve()
            if not img.is_file():
                raise SystemExit(f"그림 없음: {img} ({e['file']})")
            dest = img_root / slug / img.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(img, dest)
            return f"![{alt}](/assets/img/posts/{slug}/{img.name})"

        def replace_link(m: re.Match) -> str:
            text, url, anchor = m.group(1), m.group(2), m.group(3) or ""
            if re.match(r"[a-z]+://", url):
                return m.group(0)
            target = (src.parent / unquote(url)).resolve()
            if target in slug_by_file:
                return f"[{text}](/posts/{slug_by_file[target]}/{anchor})"
            return text

        body = IMAGE_RE.sub(replace_image, body)
        body = MD_LINK_RE.sub(replace_link, body)
        # <a id="x"></a> 앵커는 href 가 없어 html-proofer 가 실패로 본다. 같은 역할의 span 으로 바꾼다.
        body = ANCHOR_RE.sub(r'<span id="\1"></span>', body)

        # 요약 글이면 끝에 원본 노트 링크를 붙인다.
        if e.get("source"):
            source_path = notes_root / e["source"]
            if not source_path.is_file():
                raise SystemExit(f"원본 노트 없음: {e['source']}")
            source_url = f"{NOTES_REPO_URL}/blob/main/{quote(e['source'])}"
            body = body.rstrip() + (
                "\n\n---\n\n"
                "> 이 글은 요약본입니다. 예제 코드와 출력 순서 풀이, 전체 면접 답변, 출처는 "
                f"[원본 노트]({source_url})에서 볼 수 있습니다.\n"
                "{: .prompt-info }\n"
            )

        date = str(e["date"])
        front = [
            "---",
            f"title: {yaml_str(title)}",
            f"date: {date}",
            f"categories: [{', '.join(e.get('categories', []))}]",
            f"tags: [{', '.join(e.get('tags', []))}]",
            # 본문의 Kotlin 코드에 {{ }} 같은 문법이 있어도 Liquid 로 해석하지 않는다.
            "render_with_liquid: false",
            "---",
            "",
        ]
        out = posts_dir / f"{date[:10]}-{slug}.md"
        out.write_text("\n".join(front) + body.rstrip() + "\n", encoding="utf-8")
        print(f"{e['file']} -> {out.relative_to(site_root)}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
