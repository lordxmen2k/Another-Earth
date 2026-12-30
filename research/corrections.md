# Corrections after the first build

Two defects were found by inspection of the built pages, not by the build log.

## 1. An orphan bullet of a summary card

**What happened.** Chapters 2, 14 and 17 each ended on a page that held a single
bullet of the Key Takeaways card and nothing else: pages 9, 57 and 69 of the
first build. The card was `breakable`, so LaTeX split it where a page ended,
which left the last bullet alone on a fresh page.

**What changed.** `source/preamble.tex` now defines `keybox`, a non-breakable
tcardo with the same styling as `takeaway`, and `keytakeaways` uses it. A card
that does not fit moves to the next page whole. Nothing else in the book uses
the old environment.

**What it cost.** One chapter that previously ended with the summary split in
two now ends with the card on its own last page, which reads as a summary rather
than a fragment. If any chapter's card ever becomes taller than a page, this
choice has to be reversed.

## 2. A two-line widow after Further Reading

The last paragraph of Further Reading spilled two lines onto a page by itself.
It is pulled back with `\enlargethispage{3\baselineskip}` immediately before
that paragraph. If the section is edited, that line has to be re-checked.

## 3. Index terms that could not be placed

Four index patterns were written with doubled backslashes in the term list, so
word-bounded terms (Fusion, Harry, L1, Mars) never matched, and nine terms were
in the list that the manuscript never uses. The four were corrected and the nine
removed, so the term list is exactly the index: 33 terms, 113 marks.

## 4. Two numbers, before the first build

Three chapters were edited after the arithmetic check so that a derived number
agrees wherever it is quoted: the screen area in Chapter 5, the solar recoil in
Chapter 8, and the restatement of the maintenance horizon in Chapter 17.

## 5. The atlas edition (second printing)

At the owner's direction the book was reissued illustrated and photographically:
the cover and nine interior plates were directed to a brief — photorealistic,
natural in tone, a roadmap to the stars in the manner of the old atlases — and
the palette moved from cyan on near-black to cream and low-sun gold on deep
ink-blue. Things that bit, all fixed:

- **A stretched part plate.** `\includegraphics[width=\paperwidth,height=\paperheight]`
  distorts a landscape photograph into a portrait page. The part plate now sets
  only `height=\paperheight` and is centred, so the page crops the sides.
- **A scrim shading to white.** `\shade[top color=black!84,bottom color=black!0]`
  ends at `black!0`, which is white, not transparent. Scrims are now sixty vector
  bands with an explicit `opacity`, anchored to the page.
- **A leaked opacity.** A `\foreach` that sets `opacity` on each `\fill` leaves
  the last value in force, so later text nodes are drawn almost transparent.
  Every scrim loop is wrapped in `\begingroup ... \endgroup`.
- **A `\par` inside a titlesec argument.** A part note after the rule was tried
  and abandoned: `\par` cannot be scanned as a titlesec argument, and a literal
  line break there repaginated the book to 210 pages. The part pages carry the
  photograph, the number, the title and the rule, and no note.
- **The frontispiece plate split from its caption.** At 6.15 in tall the chart
  plus its caption exceeded the measure; the plate is set at 5.55 in.
- **The back-cover blurb overran its card.** The card was enlarged to 2.8 in and
  the blurb trimmed by two lines.
