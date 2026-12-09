#!/usr/bin/env python3
"""Merge per-question OCR output back into the extracted Markdown.

For each PDF, writes extracted/<slug>/<name>.with-figures.md where the first
image marker of a question is replaced by that question's OCR block (Markdown
+ Mermaid + HTML/JS animation) and any further markers of the same question
are dropped, because their images are already inside the same figure sheet.
Questions with no OCR yet keep their markers.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLUGS = ["ai-search-methods", "deep-learning"]
MARK = re.compile(r"^!\[image q(\d+) #(\d+)\]\(([^)]+)\)$")


def main():
    for slug in SLUGS:
        base = ROOT / "extracted" / slug
        md = next(base.glob("*.md"), None)
        if md is None:
            continue
        ocr_dir = base / "ocr"
        out = []
        done = set()
        kept = 0
        for line in md.read_text(encoding="utf-8").splitlines():
            m = MARK.match(line.strip())
            if not m:
                out.append(line)
                continue
            q = int(m.group(1))
            f = ocr_dir / f"q{q:04d}.md"
            if q in done:
                continue  # same question: images already in the sheet above
            if f.exists():
                body = re.sub(r"^<!--.*?-->\n+", "", f.read_text(encoding="utf-8"),
                              flags=re.S).strip()
                out += [
                    f'<details open><summary><b>Figures for question '
                    f'[{q}]</b> — also at '
                    f'<a href="combined/q{q:04d}.png">combined/q{q:04d}.png</a>'
                    f'</summary>',
                    "",
                    body,
                    "",
                    "</details>",
                    "",
                ]
                done.add(q)
                kept += 1
            else:
                out.append(line)
                out.append("")
        dest = base / f"{md.stem}.with-figures.md"
        dest.write_text("\n".join(out) + "\n", encoding="utf-8")
        print(f"{slug}: {kept} question figure blocks merged -> {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
