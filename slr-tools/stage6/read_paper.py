#!/usr/bin/env python3
"""Condense a corpus TXT for extraction reading.

Keeps: front matter (title/abstract/intro), every numeric-dense paragraph
(quantitative anchors must stay verbatim), limitations/threats sections, and
the conclusion. Drops: the reference list, which is large and carries nothing
the extraction needs.

Usage: read_paper.py <itemKey> [--full] [--cap BYTES]
"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).parent
ROWS = {r["key"]: r for r in json.loads((HERE / "worklist.json").read_text())}

def _spaced(word):
    """PDF text extraction letter-spaces headings ('R EFERENCES', 'L IMITATIONS').
    Build a pattern tolerating optional whitespace between every character."""
    return r"\s*".join(re.escape(c) for c in word)


REF_HEAD = re.compile(
    r"^[^A-Za-z0-9]{0,4}(?:%s)[^A-Za-z0-9]{0,4}$" % "|".join(
        _spaced(w) for w in ("REFERENCES", "References", "BIBLIOGRAPHY",
                             "Bibliography", "Works Cited")),
    re.M)
LIMIT_HEAD = re.compile("|".join(
    _spaced(w) for w in ("THREATS TO VALIDITY", "Threats to Validity",
                         "LIMITATIONS", "Limitations", "FUTURE WORK",
                         "Future Work", "CONCLUSION", "Conclusion",
                         "DISCUSSION", "Discussion")), re.I)
NUM = re.compile(r"\d")


def strip_refs(text):
    """Cut the trailing reference list (last match past the 45% mark)."""
    best = None
    for m in REF_HEAD.finditer(text):
        if m.start() > len(text) * 0.45:
            best = m.start()
    return text[:best] if best else text


def condense(text, cap=45000):
    text = strip_refs(text)
    if len(text) <= cap:
        return text, "full (references stripped)" if len(text) < len(text) else "full"
    paras = re.split(r"\n\s*\n", text)
    head, used, out = [], 0, []
    # 1. front matter
    for p in paras:
        if used > 14000:
            break
        head.append(p); used += len(p)
    out.append("### FRONT MATTER\n" + "\n\n".join(head))
    # 2. numeric-dense paragraphs (anchors) + limitation/conclusion sections
    keep, seen = [], set()
    for i, p in enumerate(paras[len(head):], start=len(head)):
        digits = sum(1 for ch in p if ch.isdigit())
        dense = digits >= 8 and len(p) > 60
        headed = bool(LIMIT_HEAD.search(p[:200]))
        if dense or headed:
            ctx = "\n\n".join(paras[max(0, i - 1):i + 2])
            if ctx not in seen:
                seen.add(ctx); keep.append(ctx)
    body = "\n\n---\n\n".join(keep)
    # ALWAYS reserve the tail: limitations / threats / conclusions live there,
    # and truncating it silently produced empty limitation fields.
    tail_n = min(9000, max(0, len(text) - used))
    tail = text[-tail_n:] if tail_n else ""
    budget = cap - used - tail_n - 700
    if budget < 2000:
        budget = 2000
    if len(body) > budget:
        body = body[:budget] + "\n\n[...middle passages truncated; tail retained below...]"
    out.append("### NUMERIC / LIMITATIONS PASSAGES\n" + body)
    if tail:
        out.append("### TAIL (last %d chars, refs stripped)\n%s" % (tail_n, tail))
    return "\n\n".join(out), f"condensed from {len(text):,} chars"


def main():
    key = sys.argv[1]
    full = "--full" in sys.argv
    cap = 45000
    if "--cap" in sys.argv:
        cap = int(sys.argv[sys.argv.index("--cap") + 1])
    r = ROWS.get(key)
    if not r:
        sys.exit(f"unknown key {key}")
    print(f"=== {key} | {r['title']}")
    print(f"=== type={r['itemType']} date={r['date']} venue={r['pre']['Venue'] or 'n/a'}")
    print(f"=== prepopulated: theme={r['pre']['Primary theme'] or '(none)'} "
          f"contrib={r['pre']['Contribution type'] or '(none)'} "
          f"eval={r['pre']['Evaluation basis'] or '(none)'}")
    if r["notes"]:
        print("=== ZOTERO NOTES (for discrepancy check):")
        for n in r["notes"]:
            print("  * " + n[:900])
    if not r["txt"]:
        print("=== NO TXT. Abstract follows.")
        print(r["abstract"] or "(no abstract in Zotero)")
        return
    text = pathlib.Path(r["txt"]["path"]).expanduser().read_text(errors="ignore")
    if full:
        print(f"=== FULL TEXT ({len(text):,} chars)\n")
        print(text)
        return
    body, how = condense(text, cap)
    print(f"=== TEXT [{how}] orig={len(text):,} chars\n")
    print(body)


if __name__ == "__main__":
    main()
