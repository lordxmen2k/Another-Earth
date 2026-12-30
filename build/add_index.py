#!/usr/bin/env python3
"""Insert index marks into the chapter sources.

One mark per term per chapter: the first occurrence of the term in each
chapter file gets an index mark immediately after it.

The script is idempotent and safe to re-run: it removes every mark it has
placed before it places any, so a mark can never end up nested inside
another one. A nested index is a runaway recursion, and the build dies with
a TeX capacity error that explains nothing.

Marks are not placed inside a label, a heading, a caption or an item
argument, because those are written to an auxiliary file and read back,
where the index expands again. Nor inside a verbatim region, where the mark
would be printed as literal text.

Usage:  python3 build/add_index.py
"""
import glob
import os
import re
import sys

TERMS = [
    ("Biosphere", r"biosphere"),
    ("Brightening, solar", r"solar brightening|Sun is brightening|brightening"),
    ("Carbon dioxide", r"carbon dioxide"),
    ("Civilisation", r"civilisation"),
    ("Climate", r"habitable climate|climate"),
    ("Colonisation", r"colonis|colony|colonies"),
    ("Energy, binding", r"binding energy"),
    ("Extinction", r"extinction"),
    ("Fusion", r"\bfusion\b"),
    ("Generation ship", r"generation ship"),
    ("Habitable zone", r"habitable zone"),
    ("Harry, Christopher", r"\bHarry\b"),
    ("Interstellar travel", r"interstellar"),
    ("L1", r"\bL1\b"),
    ("Laser sail", r"light sail|laser sail"),
    ("Light-year", r"light-year"),
    ("Maintenance horizon", r"maintenance horizon"),
    ("Mars", r"\bMars\b"),
    ("Orbit migration", r"orbit migration|move the Earth|moving the Earth"),
    ("Oxygen", r"oxygen"),
    ("Payload", r"payload"),
    ("Proxima Centauri", r"Proxima Centauri"),
    ("Radiation", r"radiation"),
    ("Red dwarf", r"red dwarf"),
    ("Red giant", r"red giant"),
    ("Rocket equation", r"rocket equation"),
    ("Runaway greenhouse", r"runaway greenhouse"),
    ("Sceptics", r"sceptic"),
    ("Stellar engine", r"stellar engine"),
    ("Stellar flare", r"\\bflare|flares"),
    ("Sunshade", r"sunshade"),
    ("Voyager", r"Voyager"),
    ("White dwarf", r"white dwarf"),
]

BLOCKED = re.compile(
    r"\\(label|caption|texttt|code|chapter|section|subsection|part|title|item)\["
    r"|\\(label|caption|texttt|code|chapter|section|subsection|part|title|"
    r"ref|eqref|pageref|includegraphics)\{"
    r"|\\includegraphics\[")
MARK = re.compile(r"\\idx\{[^{}]*\}")
VERB_START = re.compile(r"\\begin\{(codeblock|outblock|verbatim|leanquote)\}")
VERB_END = re.compile(r"\\end\{(codeblock|outblock|verbatim|leanquote)\}")


def bounded(pattern):
    out = []
    for part in pattern.split("|"):
        if part.startswith("\\b") or part.endswith("\\b"):
            out.append(part)
        else:
            out.append(r"\b%s\b" % part)
    return "|".join(out)


def strip_marks(text):
    previous = None
    while previous != text:
        previous = text
        text = MARK.sub("", text)
    return text


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    files = sorted(glob.glob(os.path.join(root, "source", "chapters", "ch*.tex")))
    total = 0
    for path in files:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
        text = strip_marks(text)
        lines = text.split("\n")
        verbatim = False
        for entry, pattern in TERMS:
            placed = False
            for n, line in enumerate(lines):
                if verbatim:
                    if VERB_END.search(line):
                        verbatim = False
                    continue
                if VERB_START.search(line):
                    verbatim = True
                    continue
                if line.lstrip().startswith("%"):
                    continue
                if BLOCKED.search(line):
                    continue
                spans = [m.span() for m in MARK.finditer(line)]
                match = None
                for candidate in re.finditer(bounded(pattern), line):
                    if any(a <= candidate.start() < b for a, b in spans):
                        continue
                    match = candidate
                    break
                if not match:
                    continue
                lines[n] = (line[:match.end()] + ("\\idx{%s}" % entry)
                            + line[match.end():])
                placed = True
                break
            if placed:
                total += 1
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines))
    print("marks inserted:", total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
