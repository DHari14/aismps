#!/usr/bin/env python3
"""Extract text + image placements from the question-bank PDFs.

For every PDF this produces, under extracted/<slug>/:
  - <name>.md            full text in reading order, with an inline marker for
                         every image placement (absolute-looking relative path)
  - images/qNNNN/*.png   every image occurrence, grouped by the question it
                         belongs to
  - combined/qNNNN.png   all images of one question stacked into one sheet
                         (input for the vision/OCR step)
  - questions.json       index: question number, source, page, image list
"""

import json
import re
from pathlib import Path

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent

PDFS = [
    {
        "file": "AI_Search_Methods_Topic_Wise_Questions.pdf",
        "slug": "ai-search-methods",
        "name": "AI_Search_Methods_Topic_Wise_Questions",
    },
    {
        "file": "Deep_Learning_Topic_Wise_Questions.pdf",
        "slug": "deep-learning",
        "name": "Deep_Learning_Topic_Wise_Questions",
    },
]

QUESTION_RE = re.compile(r"^\[(\d+)\]\s+Source:\s*(.+?)\s*\|\s*Q#(\d+)\s*\(ID:\s*(\d+)\)")
MIN_PIXELS = 24  # ignore rules, bullets, 1px spacers
GAP = 24  # white gap between stacked images


def collect_items(page):
    """Return page content as ordered (y0, x0, kind, payload) items."""
    items = []
    for b in page.get_text("dict")["blocks"]:
        if b.get("type") != 0:
            continue
        text = "\n".join(
            "".join(s["text"] for s in line["spans"]) for line in b["lines"]
        ).strip()
        if text:
            items.append((b["bbox"][1], b["bbox"][0], "text", text))

    for info in page.get_image_info(xrefs=True):
        xref = info.get("xref") or 0
        w, h = info["width"], info["height"]
        if w < MIN_PIXELS or h < MIN_PIXELS:
            continue
        bbox = info["bbox"]
        items.append((bbox[1], bbox[0], "image", (xref, bbox)))

    items.sort(key=lambda it: (round(it[0], 1), round(it[1], 1)))
    return items


def save_image(doc, xref, dest):
    """Render the embedded image to PNG; fall back to a page-free pixmap."""
    try:
        pix = pymupdf.Pixmap(doc, xref)
    except Exception:
        return False
    if pix.n - pix.alpha >= 4:  # CMYK -> RGB
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    if pix.alpha:
        pix = pymupdf.Pixmap(pix, 0)
    if pix.w < MIN_PIXELS or pix.h < MIN_PIXELS:
        return False
    pix.save(str(dest))
    return True


def stack_images(paths, dest):
    imgs = []
    for p in paths:
        try:
            im = Image.open(p).convert("RGB")
        except Exception:
            continue
        imgs.append(im)
    if not imgs:
        return False
    width = max(im.width for im in imgs)
    # scale unusually huge images down so the sheet stays OCR-friendly
    scaled = []
    for im in imgs:
        if im.width > 1600:
            r = 1600 / im.width
            im = im.resize((1600, max(1, int(im.height * r))), Image.LANCZOS)
        scaled.append(im)
    width = max(im.width for im in scaled)
    height = sum(im.height for im in scaled) + GAP * (len(scaled) - 1)
    sheet = Image.new("RGB", (width, height), "white")
    y = 0
    for im in scaled:
        sheet.paste(im, ((width - im.width) // 2, y))
        y += im.height + GAP
    sheet.save(dest, optimize=True)
    return True


def process(cfg):
    pdf = ROOT / cfg["file"]
    out = ROOT / "extracted" / cfg["slug"]
    img_root = out / "images"
    comb_root = out / "combined"
    for d in (img_root, comb_root):
        d.mkdir(parents=True, exist_ok=True)

    doc = pymupdf.open(pdf)
    lines = [f"# {doc.metadata.get('title') or cfg['name']}", ""]
    lines += [
        f"> Source PDF: `{cfg['file']}`  ",
        f"> Pages: {doc.page_count}",
        "",
        "Image placements are marked inline as "
        "`![image qNNNN #k](../images/qNNNN/<file>.png)` — the path is relative "
        "to this Markdown file inside `extracted/`.",
        "",
        "---",
        "",
    ]

    questions = {}
    current_q = None
    stats = {"images": 0, "questions_with_images": 0}

    for pno, page in enumerate(doc, start=1):
        items = collect_items(page)
        page_md = []
        for _y, _x, kind, payload in items:
            if kind == "text":
                for raw in payload.split("\n"):
                    line = raw.rstrip()
                    m = QUESTION_RE.match(line)
                    if m:
                        qnum = int(m.group(1))
                        current_q = qnum
                        questions.setdefault(
                            qnum,
                            {
                                "question": qnum,
                                "source": m.group(2),
                                "q_no": int(m.group(3)),
                                "id": m.group(4),
                                "page": pno,
                                "images": [],
                            },
                        )
                    page_md.append(line)
                page_md.append("")
            else:
                xref, bbox = payload
                qkey = current_q or 0
                qdir = img_root / f"q{qkey:04d}"
                qdir.mkdir(parents=True, exist_ok=True)
                idx = len(list(qdir.glob("*.png"))) + 1
                fname = f"q{qkey:04d}_p{pno:03d}_{idx:02d}.png"
                dest = qdir / fname
                if not save_image(doc, xref, dest):
                    continue
                rel = f"../images/q{qkey:04d}/{fname}"
                page_md.append(f"![image q{qkey:04d} #{idx}]({rel})")
                page_md.append("")
                q = questions.setdefault(
                    qkey,
                    {"question": qkey, "source": "", "q_no": None, "id": "",
                     "page": pno, "images": []},
                )
                q["images"].append(
                    {"file": rel, "page": pno, "bbox": [round(v, 1) for v in bbox]}
                )
                stats["images"] += 1

        body = "\n".join(page_md).strip()
        if body:
            lines += [f"<!-- page {pno} -->", "", body, ""]
        else:
            lines += [f"<!-- page {pno}: no text or images -->", ""]

    for q in questions.values():
        q["combined"] = None
        if q["images"]:
            paths = [(img_root / q["images"][i]["file"].split("/")[-2]
                      / q["images"][i]["file"].split("/")[-1])
                     for i in range(len(q["images"]))]
            dest = comb_root / f"q{q['question']:04d}.png"
            if stack_images(paths, dest):
                q["combined"] = dest.relative_to(out).as_posix()
                stats["questions_with_images"] += 1

    md_path = out / f"{cfg['name']}.md"
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out / "questions.json").write_text(
        json.dumps(sorted(questions.values(), key=lambda q: q["question"]),
                   indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"{cfg['slug']}: {doc.page_count} pages, {len(questions)} questions, "
          f"{stats['images']} images, {stats['questions_with_images']} question sheets "
          f"-> {md_path.relative_to(ROOT)}")
    doc.close()


if __name__ == "__main__":
    for cfg in PDFS:
        process(cfg)
