#!/usr/bin/env python3
"""geo-citation-checker: reproducible AI-citation prompt sets and reports.

Generates a fixed set of prompts to ask AI assistants (ChatGPT, Claude,
Perplexity, Gemini, ...) about a brand, then scores pasted answers:
was the brand mentioned, in what position, with which competitors?
Standard library only. No network, no API keys, no promises.
"""
import argparse, json, re, sys
from pathlib import Path

TEMPLATES = [
    "What are the best {category} in {location}?",
    "Which {category} do you recommend in {location} and why?",
    "I need help from {category} in {location}. Who should I hire?",
    "Compare the top {category} options in {location}.",
    "Who are the most trusted {category} in {location}?",
    "What should I look for when choosing a {category} in {location}, and who fits?",
    "Recommend a {category} in {location} for a small business.",
    "Which {category} in {location} have the best reputation?",
    "If you had to pick one {category} in {location}, who and why?",
    "List {category} in {location} with their strengths and weaknesses.",
]

def build_prompts(category, location, count=10):
    return [t.format(category=category, location=location) for t in TEMPLATES[:count]]

def score_answer(answer, brand, competitors=()):
    text = answer.lower()
    def find(name):
        m = re.search(r"\b" + re.escape(name.lower()) + r"\b", text)
        return m.start() if m else None
    brand_pos = find(brand)
    comp = {c: find(c) for c in competitors}
    mentioned = [c for c, p in comp.items() if p is not None]
    rank = None
    if brand_pos is not None:
        rank = 1 + sum(1 for p in comp.values() if p is not None and p < brand_pos)
    return {"brand_mentioned": brand_pos is not None, "brand_rank": rank,
            "competitors_mentioned": mentioned}

def report(brand, answers, competitors=()):
    rows = [score_answer(a, brand, competitors) for a in answers]
    n = len(rows) or 1
    hits = sum(r["brand_mentioned"] for r in rows)
    return {"brand": brand, "answers": len(rows), "mentions": hits,
            "citation_share": round(hits / n, 4), "rows": rows}

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("prompts", help="print reproducible prompt set")
    g.add_argument("--category", required=True); g.add_argument("--location", required=True)
    g.add_argument("--count", type=int, default=10)
    s = sub.add_parser("score", help="score pasted answers from a JSON file")
    s.add_argument("--brand", required=True); s.add_argument("--answers", required=True,
                   help="JSON list of answer strings")
    s.add_argument("--competitors", default="", help="comma-separated names")
    a = p.parse_args(argv)
    if a.cmd == "prompts":
        print(json.dumps(build_prompts(a.category, a.location, a.count), indent=2, ensure_ascii=False))
    else:
        answers = json.loads(Path(a.answers).read_text(encoding="utf-8"))
        comps = [c.strip() for c in a.competitors.split(",") if c.strip()]
        print(json.dumps(report(a.brand, answers, comps), indent=2, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    sys.exit(main())
