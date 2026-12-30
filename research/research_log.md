# Research log — Another Earth

## What the question was

Whether the demand for a book arguing that interstellar travel is the only path to
human survival existed, whether the shelf was saturated, and which angles had not
been taken. The survey ran before the manuscript: 40 references were read, of which
31 are cited in the book. The finding that shaped the argument was that the survival
shelf sells, the interstellar shelf is thin, and no affirmative trade book defends
the "only path" claim in its own terms.

## The shape the argument had to take

1. A date, stated four ways, with the disagreements left visible.
2. A single measure that can be applied to every alternative. That measure became
   the *maintenance horizon*: the time over which the works have to be kept in
   repair. Without one measure, "only" cannot be argued at all; with it, the
   alternatives can be placed and the sense of "only" can be stated.
3. A definition of what has to survive, fixed before the alternatives are judged.
   The book defines it as species plus civilisation, and says in Chapter 4 what it
   is not claiming about lineage or biosphere.
4. The objections in their own terms, each in its own chapter, before the verdict.

## Arithmetic, checked in code before the chapter text was fixed

Every derived quantity in the book was computed in Python from the published inputs
and then written into the chapter that uses it. The checks that mattered:

- A light-year is 9.46 × 10¹² km; 0.085c is 25,482 km/s, about 1,500 times Voyager 1.
- Kinetic energy at 0.085c: 3.25 × 10¹¹ J per gram (about 90 MWh), 3.25 × 10¹⁴ J
  per kilogram (about 78 kt TNT); at 200 GW the beam takes 1.6 s.
- Sunlight intercepted by the Earth: 1.74 × 10¹⁷ W; one per cent of it is
  1.28 × 10¹² m² of screen, 1.28 million square kilometres.
- The Earth's binding energy, 2.65 × 10³³ J; the lift from 1 to 1.225 AU,
  4.9 × 10³² J; spread over 5 Gyr, 3.1 × 10¹⁵ W.
- Solar recoil under perfect reflection: 2 L☉/c over 1 Gyr, 40 km/s against the
  Sun's mass.
- Harry's maintenance horizon of 9.1 × 10¹⁵ years is about 660,000 ages of the
  universe; a 0.99 per century survival probability over 1 Gyr is e⁻¹⁰⁰⁰⁰⁰.

Three chapter edits followed, to keep the derived numbers identical wherever they
appear: Chapter 5 (screen area), Chapter 8 (solar recoil), Chapter 17 (the
maintenance horizon restated in the verdict's own terms).

## What was checked in the built book

- `build/verify.py`: all eleven house checks pass against the finished PDF.
- The index: 33 terms, 113 marks, one per term per chapter, none inside a caption,
  heading, label, `\texttt` or `\item` argument.
- Every display number in Appendix A was re-read against the chapter that uses it.
- Page by page ink coverage, to find pages that a reader would experience as empty.

## Corrections found in production

See `research/corrections.md` for the two typographic defects found at the first
build and what was changed to fix them.
