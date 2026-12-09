#!/usr/bin/env python3
"""Place the OCR'd image text (images.md) into the Deep Learning PDF text.

images.md is indexed as "Page N", where N is the N-th image in image.json
order; image.json's file name (`page_<PDF page>_img_<k>.png`) gives the real
PDF page of that image.

Placement strategy, per figure part (sections are split on `---`):

1. The candidate questions are the ones whose page span contains the image's
   PDF page (an image always sits inside the question being displayed there).
2. Among those candidates the part is matched by idf-weighted token overlap
   against each question's text.
3. If the page yields no candidate, the best text match over the whole
   document is used, and as a last resort the question open on that page.
4. Sections that are only a continuation/duplicate note ("Exact duplicate of
   Page 7", "Bottom portion of Page 134", "Combined page containing Page 14
   (top) and Page 15 (bottom)") are not placed as content: the note is
   attached to the question that owns the referenced figure.

The figure block is inserted directly after the image marker of its question,
or at the end of the question's block when it has no marker.

Output:
    extracted/deep-learning/Deep_Learning_Topic_Wise_Questions.with-figures.md
    extracted/deep-learning/figure-placement.json
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "extracted" / "deep-learning"
TEXT_MD = BASE / "Deep_Learning_Topic_Wise_Questions.md"
IMAGES_MD = ROOT / "images.md"
IMAGE_JSON = ROOT / "image.json"
OUT_MD = BASE / "Deep_Learning_Topic_Wise_Questions.with-figures.md"
REPORT = BASE / "figure-placement.json"

Q_RE = re.compile(r"^\[(\d+)\] Source:")
PAGE_RE = re.compile(r"^<!-- page (\d+) -->$")
TOPIC_RE = re.compile(r"^\d+\.\s+(.+?)\s*\((\d+) Questions\)")
MARK_RE = re.compile(r"^!\[image q\d+ #\d+\]")
STOP = set("""about above after again against answer answers assume based below both
case correct decimal places compute consider could does each enter exact find
following from give given have here into just more most much must need note only
other over same should show since some such than that their them then there
these they this those through under using value values want were what when where
which while with would your question questions numeric alphanumeric accepted
options option total mark type source image figure shown
""".split())


def tokens(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\$[^$]*\$", " ", text)
    text = re.sub(r"\\[a-zA-Z]+", " ", text)
    return [w for w in re.findall(r"[a-z][a-z0-9\-]{3,}", text.lower())
            if w not in STOP]


def load_sections():
    md = IMAGES_MD.read_text(encoding="utf-8")
    parts = re.split(r"(?m)^## Page (\d+)\s*$", md)
    secs = {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}
    pages = {}
    for entry in json.loads(IMAGE_JSON.read_text(encoding="utf-8"))["descriptions"]:
        m = re.search(r"page_(\d+)_img_(\d+)", entry["file"])
        if m:
            pages[len(pages) + 1] = int(m.group(1))
    return secs, pages


def split_parts(body):
    parts, buf, fence = [], [], False
    for line in body.splitlines():
        if line.strip().startswith("```"):
            fence = not fence
        if not fence and line.strip() == "---":
            if any(l.strip() for l in buf):
                parts.append("\n".join(buf).strip())
            buf = []
            continue
        buf.append(line)
    if any(l.strip() for l in buf):
        parts.append("\n".join(buf).strip())
    return parts


def main():
    text = TEXT_MD.read_text(encoding="utf-8").splitlines()
    secs, sec_page = load_sections()

    # --- line -> page, questions with page spans -----------------------------
    line_page, page, topic, open_q = [], None, "", None
    questions = []
    for i, line in enumerate(text):
        m = PAGE_RE.match(line)
        if m:
            page = int(m.group(1))
        m = TOPIC_RE.match(line)
        if m:
            topic = m.group(1)
        m = Q_RE.match(line)
        if m:
            if open_q:
                open_q["end"] = i
                questions.append(open_q)
            open_q = {"start": i, "end": len(text), "num": int(m.group(1)),
                      "topic": topic}
        line_page.append(page or 1)
    if open_q:
        questions.append(open_q)

    for q in questions:
        q["text"] = " ".join(text[q["start"]:q["end"]])
        q["tokens"] = set(tokens(q["text"]))
        q["pg0"] = line_page[q["start"]]
        q["pg1"] = line_page[max(q["start"], q["end"] - 1)]
        q["markers"] = [j for j in range(q["start"], q["end"])
                        if MARK_RE.match(text[j])]
    by_line = {q["start"]: q for q in questions}

    df = Counter()
    for q in questions:
        for w in q["tokens"]:
            df[w] += 1
    n = max(1, len(questions))
    idf = {w: math.log(1 + n / (1 + c)) for w, c in df.items()}

    def overlap(part_tokens, q):
        shared = part_tokens & q["tokens"]
        if not shared:
            return 0.0
        den = sum(idf.get(w, 0) for w in part_tokens) or 1.0
        return sum(idf.get(w, 0) for w in shared) / den

    cursor = {}  # page -> how many figures on that page were already placed

    def pick(part, page_no):
        """Question that owns this figure.

        The image sits on page `page_no`, so only the questions displayed on
        that page are candidates (that is what the document itself shows).
        The OCR text decides when it is distinctive; otherwise figures are
        handed out to the page's questions in order, which is how they appear
        in the PDF.
        """
        pt = set(tokens(part))
        cands = [q for q in questions if q["pg0"] <= page_no <= q["pg1"]]
        if not cands:
            scored = [(overlap(pt, q), q) for q in questions]
            scored.sort(key=lambda x: x[0], reverse=True)
            if scored and scored[0][0] >= 0.5:
                return scored[0][1], round(scored[0][0], 3), "text"
            near = [q for q in questions if q["pg0"] <= page_no]
            return (near[-1], 0.0, "page") if near else (None, 0.0, "none")

        best = max(((overlap(pt, q), q) for q in cands), key=lambda x: x[0])
        if best[0] >= 0.2:
            idx = cands.index(best[1]) + 1
            cursor[page_no] = max(cursor.get(page_no, 0), idx)
            return best[1], round(best[0], 3), "text"
        i = min(cursor.get(page_no, 0), len(cands) - 1)
        cursor[page_no] = i + 1
        return cands[i], round(best[0], 3), "page-order"

    # --- place sections ------------------------------------------------------
    blocks, report, stubs = {}, [], []
    for idx in sorted(secs):
        body = secs[idx]
        page_no = sec_page.get(idx, 1)
        parts = split_parts(body)
        real = []
        for part in parts:
            # a part is content unless all it holds is a blockquote note
            stripped = "\n".join(
                l for l in part.splitlines()
                if not l.strip().startswith(">")).strip()
            if stripped and stripped.replace("-", "").strip():
                real.append(part)
        if not real:
            # note-only section: point at the figure it refers to
            refs = [int(x) for x in re.findall(r"Page\s+(\d+)", body)]
            stubs.append({"image": idx, "page": page_no, "refs": refs,
                          "note": body.strip(), "refs_all": refs})
            continue
        for pi, part in enumerate(real, start=1):
            q, score, method = pick(part, page_no)
            if q is None:
                report.append({"image": idx, "part": pi, "placed": False})
                continue
            label = f"image #{idx}, PDF page {page_no}"
            if len(real) > 1:
                label += f", part {pi}/{len(real)}"
            blocks.setdefault(q["start"], []).append([
                f"<!-- figure: {label}, match={method} {score} -->",
                "<details open>",
                f"<summary><b>OCR of the figure image (image #{idx}, "
                f"PDF page {page_no})</b></summary>",
                "",
                part,
                "",
                "</details>",
                "",
            ])
            report.append({"image": idx, "part": pi, "page": page_no,
                           "question": q["num"], "topic": q["topic"],
                           "question_line": q["start"], "match": method,
                           "score": score, "placed": True})

    # continuation / duplicate notes follow the figure they refer to
    for stub in stubs:
        targets = [r for r in report
                   if r.get("placed") and r["image"] in stub["refs"]]
        if not targets:
            continue
        target = targets[0]
        q = by_line[target["question_line"]]
        note = " ".join(stub["note"].split())
        note = re.sub(r"^>\s*|\*", "", note).strip()
        note = re.sub(r"[\s\-]*---[\s\-]*$", "", note).strip()
        blocks.setdefault(q["start"], []).append([
            f"<!-- duplicate/continuation: image #{stub['image']} "
            f"(PDF page {stub['page']}) -> image #{target['image']} -->",
            f"> _Image #{stub['image']} (PDF page {stub['page']}): {note} "
            f"— same figure as image #{target['image']} above._",
            "",
        ])
        report.append({"image": stub["image"], "page": stub["page"],
                       "duplicate_of": target["image"],
                       "question": q["num"], "question_line": q["start"],
                       "placed": True})

    # --- rebuild the document ------------------------------------------------
    inserts = {}
    for start, chunks in blocks.items():
        q = by_line[start]
        at = (q["markers"][-1] + 1) if q["markers"] else q["end"]
        inserts.setdefault(at, []).extend(chunks)

    out = []
    for i, line in enumerate(text):
        out.append(line)
        if i in inserts:
            out.append("")
            for chunk in inserts[i]:
                out += chunk

    OUT_MD.write_text("\n".join(out) + "\n", encoding="utf-8")
    REPORT.write_text(json.dumps(report, indent=2), encoding="utf-8")

    placed = [r for r in report if r.get("placed")]
    content = [r for r in placed if not r.get("duplicate_of")]
    print(f"questions in text: {len(questions)}")
    print(f"questions that received figures: {len(blocks)}")
    print(f"figure parts placed: {len(content)} "
          f"({dict(Counter(r['match'] for r in content))})")
    print(f"duplicate/continuation notes: {len(placed) - len(content)}")
    print(f"-> {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
