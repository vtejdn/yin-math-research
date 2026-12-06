# Paper source and build

This is the first version of the F0012 paper, *Almost sure Brown measure limits for polynomials in Wigner matrices with finite variance*.
It proves Theorems A and B and contains no examples or comparisons with other work.
The entry point is [main.tex](main.tex).
It reads eight sections and eight appendices from [sections/](sections/) and the fifteen-work [bibliography subset](references.bib).
The main text gives the reductions, the linearization and block decomposition, the separation of blocks, the principal trims, joint detection, restoration and the area argument.
Each appendix proves one proposition or lemma of the main text.
The [project record](../readme.md#mathematical-provenance) maps the results to their fixed mathematical support, and the [citation map](../citation.md) records the external citations.
The local `yin-amsalpha.bst` is copied from the F0011 paper and gives author–year alphabetic labels, initialed given names, full family names and alphabetical author order.

## Local build

Run in this `paper/` directory with an installed TeX distribution and BibTeX:

```powershell
latexmk -pdfxe -interaction=nonstopmode main.tex
```

The document uses AMS-LaTeX, Latin Modern, mathtools, geometry, microtype and hyperref; only the XeTeX build below has been observed.
The document-local ignore exceptions keep `main.pdf` and the bibliography style eligible for Git tracking; other build products remain ignored.

## Latest build facts

On 2026-12-06 at 12:47 (UTC+8), a latexmk build with XeTeX (MiKTeX 25.4) and BibTeX compiled the sources as committed in f37fabc into an 88-page PDF.
The writing agent did not start this build.
The log reports no errors and no undefined references or citations.
It reports 27 overfull horizontal boxes, three underfull vertical boxes during output, and three hyperref warnings about tokens in PDF strings.
No pages were rendered or visually inspected, in accordance with the writer's policy.
These are build facts, not a review of the mathematics.
The current TeX source has not been rebuilt after the triangular-block revision, so the tracked PDF does not include that revision.

## Review state

The mathematics of this version has been checked only by the writing agent.
No independent review of the manuscript has been made.
Some appendix arguments depart from the reviewed proof chain; the [project record](../readme.md#mathematical-provenance) identifies them.
