# Paper source and build

This manuscript is the rewritten F0012 paper, *Almost sure Brown measure limits for polynomials in Wigner arrays under qualitative Lindeberg decay*.
It proves Theorem A (almost sure weak Brown-measure convergence and local $L^v$ centered logarithmic-potential convergence for fixed matrix-valued noncommutative polynomials in independent Hermitian Wigner triangular arrays under qualitative off-diagonal Lindeberg decay and truncated diagonal decay, under arbitrary cross-size couplings) together with its direct ordinary-potential and power-test corollary under bounded average raw diagonal second moments.
The entry point is [main.tex](main.tex).
It reads nine modular sections from [sections/](sections/) (`introduction.tex`, `linearization.tex`, `ordinary.tex`, `observations.tex`, `rank-one.tex`, `separated.tex`, `signed-prep.tex`, `positive-sign.tex`, and `negative-sign.tex`) and the fifteen-work synchronized [bibliography subset](references.bib).
The [project record](../readme.md#mathematical-provenance) maps every section and theorem to its fixed mathematical support, and the [citation map](../citation.md) records every external citation against its inspected literature audit unit.
The local `yin-amsalpha.bst` gives author--year alphabetic labels, initialed given names, full family names, and alphabetical author order.

## Local build

Run in this `paper/` directory with an installed TeX distribution and BibTeX:

```powershell
latexmk -pdfxe -interaction=nonstopmode main.tex
```

The document uses AMS-LaTeX, Latin Modern, `amsmath`, `amssymb`, `mathtools`, `geometry`, `microtype`, and `hyperref`.
The document-local ignore exceptions keep `main.pdf` and the bibliography style eligible for Git tracking; other build products remain ignored.

## Latest build facts

The rewritten TeX source has not yet been compiled, in accordance with Yin's writing policy (compile only on explicit user request).
The currently tracked `main.pdf` dates from the prior finite-variance scalar-polynomial version (2026-12-06, committed in `f37fabc`) and does not reflect this rewrite.

<a id="review-state"></a>
## Review state

Mechanical source verification across `main.tex`, all nine section files, and `references.bib` confirms balanced environments, braces, and math delimiters, zero duplicate labels, zero undefined cross-references or citations, zero unused bibliography entries, pure ASCII encoding, and sentence-oriented source layout.
An isolated independent manuscript review (read-only, without TeX compilation) audited the end-to-end logical chain from Theorem A (`thm:main`) and Corollary `cor:ordinary-potentials` through `prop:reduction-main`, `thm:strict-block`, `prop:four-regimes`, and the four regime theorems (`thm:rank-one`, `thm:separated`, `thm:positive-sign`, `thm:negative-sign`), verified strict cross-section acyclicity across Sections 2--9, and audited cross-section interfaces, definitions, citations, bibliography rendering, and author writing policy.
Seven substantive findings from the first pass (duplicated proof in `lem:ordinary-recovery`(2), width-parameter mismatch in `prop:proj-least-rank`, site-interval symbol collision `A_0` vs `I_0` in `observations.tex`, `CKMYZ26` author list and arXiv v2 scope, `references.bib` `howpublished`/note/abbreviation formatting for `yin-amsalpha.bst`, `citation.md` location mappings, and first-use notation definitions) were fixed and verified in a second pass with final verdict PASS.
