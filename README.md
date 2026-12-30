# Another Earth

**Why Interstellar Travel Is the Only Path to Human Survival**

Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC · Apache License 2.0 ·
DOI `10.5281/zenodo.25803204`

The Sun is brightening as it ages, and independent lines of published work put
the end of a habitable climate, and of the oxygenated atmosphere, between one
and two billion years from now. This book takes that date seriously: it sets
out the date, puts the alternatives to leaving Earth on one scale, and asks in
what sense interstellar travel is the only path that survives the comparison.

## The argument in one paragraph

The alternatives do not fail for lack of engineering. A sunshade at L1, an
Earth moved outward, a shifted orbit, the safeguards of the 2026 concept
papers, a class B stellar engine: each is bounded either by the Sun or by how
long an institution can keep maintaining it. Measure every plan by its
*maintenance horizon* — how long the works have to be kept in repair — and only
a crossing to another star removes the planet from the thing that is expiring.
The book says what the claim does **not** say, and it faces the sceptics, the
climate objection and the persistence problem in their own terms.

## What is in it

- **Part I — The Clock.** A star that is getting brighter; the age of oxygen;
  the red giant and the long dark; what has to survive.
- **Part II — The Alternatives on Trial.** The sunshade; moving the Earth;
  keeping the Earth habitable; stellar engines; the machines.
- **Part III — The Only Path.** The distance and the speed; the ships; the
  crossing; arrival.
- **Part IV — The Objections.** The sceptics' case; the climate objection; the
  persistence problem.
- **Part V — The Verdict.** What only means.
- **Appendices.** A: the numbers, with the arithmetic. B: a note on sources,
  and where they disagree.

Seventeen chapters in five parts, two appendices, three computed figures, three
tables and ten photographic plates: the road to Proxima Centauri on the front,
a wild coast and a night lake on the covers, a photograph opening each of the
five parts, and three mounted plates inside the book. 31 sources, each dated,
in the book's Notes and References and in `research/source_ledger.md`.

It is set like a star atlas rather than a monograph: dark ink-blue pages, cream
text, a low-sun gold accent, every part opening on a full-bleed photograph, and
a chart of the road on the frontispiece. The dedication reads: *A gift for the
future generations, who will get us there.*

## The numbers

Every derived quantity is shown with its arithmetic in Appendix A, and the
figures are computed rather than drawn. The load-bearing ones: Proxima Centauri
at 4.24 light-years; 0.085 of the speed of light for a 50-year crossing;
3.25 × 10¹¹ J per gram of payload at that speed, about 90 megawatt-hours; a
sunshade of 1.28 million square kilometres for one per cent of the intercepted
sunlight; the Earth's binding energy at 2.65 × 10³³ J; and the 2026 safeguards
paper's maintenance horizon of 9.1 × 10¹⁵ years, which is about 660,000 ages of
the universe.

## Sources

31 sources, all public, each with the date it was published and the date it was
read. `research/source_ledger.md` carries the same 31 in the same order as the
book's Notes and References. Facts are current as of 30 December 2026, 12:00
UTC.

## Building

Requires XeLaTeX, `makeindex`, `pdfinfo` (poppler-utils), matplotlib for the
figures and the cover plates, and the fonts in `fonts/`.

```sh
sh build/make_covers.sh # the two cover leaves, if the identity changed
./build.sh              # index marks, figures, xelatex, page-count loop
python3 build/verify.py # the gate, against the finished PDF
```

The finished book is `output/Another-Earth.pdf`. Production detail, including
the gate's checklist, is in `BUILD_NOTES.md`.

## Repository contents

| Path | What it is |
|---|---|
| `source/` | The manuscript, the appendices, the preamble, the identity file and the cover typography |
| `figures/` | Every figure (computed), the ten photographic plates, and the cover plates |
| `build/` | Figure, cover, index and verification scripts |
| `research/` | Source ledger, research log, corrections, cover draw |
| `output/` | The built book |
| `fonts/` | Outfit, DejaVu Sans Mono |

## Licence and DOI

Apache License 2.0 (see `LICENSE`). DOI `10.5281/zenodo.25803204`, the number
printed in the book, on both covers and in `source/identity.tex`.
