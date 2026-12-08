#!/usr/bin/env python3
"""OCR the per-question figure sheets with a free vision model on OpenRouter.

Implements the approach of github.com/ceodaniyal/free-llm-image-to-text
(base64 image -> vision LLM -> text) and asks for Markdown with LaTeX,
Mermaid for graphs/trees, and a self-contained HTML+JS animation for
step-by-step processes.

Usage:
    export OPENROUTER_API_KEY=...        # or put it in .env
    python scripts/ocr.py                # all sheets, resumable
    python scripts/ocr.py --slug deep-learning --limit 5
    python scripts/ocr.py --models amazon/nova-2-lite-v1:free

Output: extracted/<slug>/ocr/qNNNN.md
Existing files are skipped, so the run can be resumed after a rate limit.
"""

import argparse
import base64
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
API = "https://openrouter.ai/api/v1/chat/completions"
SLUGS = ["ai-search-methods", "deep-learning"]

# Free vision models (from /api/v1/models, image input, :free), tried in
# order until one answers.
DEFAULT_MODELS = [
    "nvidia/nemotron-3.5-super-vl:free",
    "google/gemma-4-31b-it:free",
    "google/gemma-4-26b-a4b-it:free",
    "meta/muse-ember-1.1:free",
]

PROMPT = """You are an OCR + diagram-reconstruction engine for exam question banks.

The image is one sheet: every figure/image that belongs to a single exam
question, stacked top to bottom.

Return Markdown only (no preamble, no closing remarks) with this structure:

1. `### Figure <n>` for each stacked figure, in order.
2. Under it, transcribe EVERY piece of visible text exactly — labels, node
   names, edge weights, matrices, tables, formulas — in reading order.
   Write all mathematics as LaTeX (`$...$` inline, `$$...$$` display).
3. Then describe the structure in words only where the transcription alone
   would be ambiguous (e.g. which node is the root of a tree).
4. If the figure is a graph, tree, automaton, state-space diagram, flow or
   block diagram, ALSO emit a ````mermaid` fenced block that reproduces it.
   Use `graph TD`/`graph LR` for trees and graphs (edge labels with `|w|`),
   `stateDiagram-v2` for automata, `flowchart TD` for flows.
   Mermaid node ids must be short (n1, n2...), with the real label in
   brackets.
5. If the figure shows a process that unfolds in steps (search expansion,
   gradient-descent iterations, backpropagation, attention, pooling,
   minimax/alpha-beta pruning, CSP assignment...), ALSO emit ONE fenced
   ```html block: a single self-contained file with inline CSS + vanilla JS
   that animates the steps (SVG or Canvas, no external libraries, no network
   requests), with Play/Pause and step controls. Keep it under 120 lines.
6. Never invent values that are not visible. If a region is unreadable write
   `<!-- unreadable -->` instead of guessing.
"""


def load_key():
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if key:
        return key
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("OPENROUTER_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def post(key, model, b64, timeout=240):
    body = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": PROMPT},
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/png;base64,{b64}"},
                    },
                ],
            }
        ],
        "temperature": 0,
        "max_tokens": 4000,
    }
    r = requests.post(
        API,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/DHari14/aismps",
            "X-Title": "aismps-figure-ocr",
        },
        json=body,
        timeout=timeout,
    )
    return r


def ocr_one(key, models, slug, qid, png, retries=4):
    b64 = base64.b64encode(png.read_bytes()).decode()
    last = ""
    for attempt in range(retries):
        for model in models:
            try:
                r = post(key, model, b64)
            except Exception as exc:  # network / timeout
                last = f"{model}: {exc}"
                continue
            if r.status_code == 200:
                try:
                    data = r.json()
                    text = data["choices"][0]["message"]["content"]
                except Exception:
                    last = f"{model}: unparsable response"
                    continue
                text = (text or "").strip()
                text = re.sub(r"^```(?:markdown|md)?\s*|\s*```$", "", text).strip()
                if text:
                    return text, model
                last = f"{model}: empty content"
            elif r.status_code in (402, 403):
                raise SystemExit(
                    f"OpenRouter refused the key ({r.status_code}): {r.text[:300]}"
                )
            elif r.status_code == 429:
                last = f"{model}: rate limited"
                time.sleep(min(60, 5 * (attempt + 1)))
            else:
                last = f"{model}: HTTP {r.status_code} {r.text[:200]}"
        time.sleep(2 * (attempt + 1))
    raise RuntimeError(last)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", choices=SLUGS)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--models", nargs="+", default=DEFAULT_MODELS)
    args = ap.parse_args()

    key = load_key()
    if not key:
        sys.exit(
            "OPENROUTER_API_KEY is not set.\n"
            "Create a free key at https://openrouter.ai/keys and either put\n"
            "  OPENROUTER_API_KEY=sk-or-...\n"
            "in this project's .env file or export it in the environment."
        )

    slugs = [args.slug] if args.slug else SLUGS
    jobs = []
    for slug in slugs:
        base = ROOT / "extracted" / slug
        out = base / "ocr"
        out.mkdir(parents=True, exist_ok=True)
        for png in sorted((base / "combined").glob("q*.png")):
            dest = out / (png.stem + ".md")
            if dest.exists() and dest.stat().st_size > 0:
                continue
            jobs.append((slug, png.stem, png, dest))
    if args.limit:
        jobs = jobs[: args.limit]
    print(f"{len(jobs)} sheets to OCR ({args.workers} workers)", flush=True)

    ok = failed = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {
            pool.submit(ocr_one, key, args.models, s, q, p, 4): (s, q, d)
            for s, q, p, d in jobs
        }
        for fut in as_completed(futs):
            slug, qid, dest = futs[fut]
            try:
                text, model = fut.result()
                dest.write_text(
                    f"<!-- {slug}/{qid} | model: {model} -->\n\n{text}\n",
                    encoding="utf-8",
                )
                ok += 1
                print(f"ok  {slug}/{qid} ({model})", flush=True)
            except SystemExit:
                raise
            except Exception as exc:
                failed += 1
                print(f"ERR {slug}/{qid}: {exc}", flush=True)
    print(f"done: {ok} ok, {failed} failed")


if __name__ == "__main__":
    main()
