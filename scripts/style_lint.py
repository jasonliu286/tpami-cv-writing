#!/usr/bin/env python3
"""Style linter for TPAMI-grade CV academic English drafts.

Checks an academic prose draft against quantitative L1 stylometry baselines
distilled from 10 IEEE TPAMI / TIP CV papers (67,555 words, 3,000 sentences).

Usage:
    python style_lint.py path/to/draft.md
    python style_lint.py --stdin < draft.txt
"""

import argparse
import json
import re
import statistics
import sys

AI_SLOP_PATTERNS = [
    r"\bdelve\s+into\b",
    r"\bdive\s+deep\s+into\b",
    r"\bever-evolving\b",
    r"\btapestry\b",
    r"\bin\s+the\s+realm\s+of\b",
    r"\bgame-?chang(?:er|ing)\b",
    r"\brevolutioniz(?:e|es|ing|ed)\b",
    r"\bgroundbreaking\b",
    r"\bparamount\b",
    r"\bpivotal\s+role\b",
    r"\bunderscore\s+the\s+(?:vital|crucial|critical|pivotal)\b",
    r"\bplethora\b",
    r"\bmyriad\b",
    r"\bleverage\s+the\s+power\s+of\b",
    r"\bcutting-?edge\b",
    r"\bunleash(?:es|ing|ed)?\b",
    r"\bharness(?:es|ing|ed)?\s+the\s+power\b",
    r"\btestament\s+to\b",
]

EMOTIONAL_CRITIQUE = [
    r"\bterrible\b",
    r"\bhorrible\b",
    r"\bawful\b",
    r"\bbad\s+(?:performance|results|method)\b",
    r"\bworst\b",
    r"\buseless\b",
    r"\bcompletely\s+wrong\b",
]


def clean_prose(text: str) -> str:
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"<table.*?</table>", " ", text, flags=re.S | re.I)
    text = re.sub(r"!\[.*?\]\(.*?\)", " ", text)
    text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)
    text = re.sub(r"\$[^$\n]+\$", " MATH ", text)
    lines = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or (s.startswith("|") and s.endswith("|")):
            continue
        lines.append(s)
    return "\n".join(lines)


def split_sentences(text: str):
    protected = text
    for abbr in [
        "Fig.", "Figs.", "Eq.", "Eqs.", "Sec.", "Secs.", "Tab.", "Tabs.",
        "Ref.", "Refs.", "et al.", "i.e.", "e.g.", "vs.", "etc.", "No.",
        "Vol.", "Dr.", "Prof.", "al."
    ]:
        protected = protected.replace(abbr, abbr.replace(".", "<DOT>"))
    protected = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", protected)
    raw = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\[(])", protected)
    sents = []
    for s in raw:
        s = s.replace("<DOT>", ".").strip()
        words = re.findall(r"[A-Za-z0-9'-]+", s)
        if len(words) >= 4:
            sents.append((s, len(words)))
    return sents


def lint_text(raw: str) -> dict:
    prose = clean_prose(raw)
    sents = split_sentences(prose)
    words = re.findall(r"[A-Za-z]+", prose)
    n_words = max(len(words), 1)
    n_sents = max(len(sents), 1)
    lens = [l for _, l in sents] or [0]

    mean_len = round(statistics.mean(lens), 1)
    med_len = round(statistics.median(lens), 1)
    very_long = [s for s, l in sents if l > 42]
    very_long_pct = round(100.0 * len(very_long) / n_sents, 1)

    we_sents = sum(1 for s, _ in sents if re.search(r"\b(we|our|us)\b", s, flags=re.I))
    passive_sents = sum(
        1 for s, _ in sents
        if re.search(r"\b(is|are|was|were|be|been|being)\s+[a-z]+(?:ed|en|wn|lt)\b", s, flags=re.I)
    )
    we_pct = round(100.0 * we_sents / n_sents, 1)
    passive_pct = round(100.0 * passive_sents / n_sents, 1)

    em_dashes = prose.count("—") + prose.count("--")
    exclamations = prose.count("!")
    questions = prose.count("?")
    ie_missing_comma = len(re.findall(r"\bi\.e\.(?!,)", prose, flags=re.I))
    eg_missing_comma = len(re.findall(r"\be\.g\.(?!,)", prose, flags=re.I))

    slop_hits = []
    for pat in AI_SLOP_PATTERNS:
        found = re.findall(pat, prose, flags=re.I)
        if found:
            slop_hits.extend(found)

    emo_hits = []
    for pat in EMOTIONAL_CRITIQUE:
        found = re.findall(pat, prose, flags=re.I)
        if found:
            emo_hits.extend(found)

    warnings = []
    if mean_len > 28:
        warnings.append(f"Mean sentence length ({mean_len}w) exceeds TPAMI sweet spot (19-25w); split dense clauses.")
    elif mean_len < 15 and n_sents >= 5:
        warnings.append(f"Mean sentence length ({mean_len}w) is choppy (<15w); combine related clauses with ', which' or ', thereby + V-ing'.")
    if very_long_pct > 12.0:
        warnings.append(f"{very_long_pct}% of sentences exceed 42 words (baseline: 5.5%).")
    if we_pct < 15.0 and n_sents >= 8:
        warnings.append(f"Low active first-person rate ({we_pct}% vs. 39.2% baseline); consider stronger active 'We' framing.")
    if passive_pct > 35.0 and n_sents >= 8:
        warnings.append(f"High passive voice estimate ({passive_pct}% vs. 20.0% baseline).")
    if em_dashes > max(1, int(n_words / 2000)):
        warnings.append(f"Excessive em-dashes ({em_dashes}); TPAMI style prefers parentheses (...) or ', i.e., ...'.")
    if exclamations > 0:
        warnings.append(f"Found {exclamations} exclamation mark(s); strictly avoid '!' in TPAMI prose.")
    if questions > max(1, int(n_sents / 25)):
        warnings.append(f"Found {questions} question mark(s); keep questions near zero unless used as deliberate numbered Intro hooks.")
    if ie_missing_comma or eg_missing_comma:
        warnings.append(f"Missing trailing comma after i.e./e.g. (i.e.: {ie_missing_comma}, e.g.: {eg_missing_comma}); use 'i.e.,' and 'e.g.,'.")
    if slop_hits:
        warnings.append(f"AI-slop / promotional clichés detected: {sorted(set(slop_hits))}")
    if emo_hits:
        warnings.append(f"Emotional critique terms detected (replace with mechanism verbs): {sorted(set(emo_hits))}")

    return {
        "metrics": {
            "words": len(words),
            "sentences": len(sents),
            "mean_sent_len": mean_len,
            "median_sent_len": med_len,
            "very_long_gt42w_pct": very_long_pct,
            "active_we_our_pct": we_pct,
            "passive_est_pct": passive_pct,
            "em_dashes": em_dashes,
            "exclamations": exclamations,
            "questions": questions,
        },
        "status": "PASS" if not warnings else "NEEDS_POLISH",
        "warnings": warnings,
        "very_long_samples": [s[:120] + "..." for s in very_long[:3]],
    }


def main():
    parser = argparse.ArgumentParser(description="Lint academic prose against TPAMI CV writing baselines.")
    parser.add_argument("file", nargs="?", help="Path to draft text/markdown file.")
    parser.add_argument("--stdin", action="store_true", help="Read draft text from stdin.")
    args = parser.parse_args()

    if args.stdin or not args.file:
        text = sys.stdin.read()
    else:
        with open(args.file, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()

    report = lint_text(text)
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
