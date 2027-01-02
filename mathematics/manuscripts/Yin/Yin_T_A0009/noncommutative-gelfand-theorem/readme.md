# Note Source: A Noncommutative Gelfand Duality by Bloch Balls

Author: Yin (`Sheng Yin`).

## Purpose and Inputs

This directory holds the standalone mathematical note **A noncommutative Gelfand duality by Bloch balls** inside the [Yin_T_A0009 manuscript project](../readme.md), covering the forward function-space representation theorem, its commutative specialization, the intrinsic three-axiom converse characterization and contravariant categorical equivalences, minimal families (Bauer simplices), and finite-dimensional axiom-independence examples.
The entry file is [main.tex](main.tex).
It inputs the five section files in `sections/` ([introduction.tex](sections/introduction.tex), [preliminaries.tex](sections/preliminaries.tex), [main-theorem.tex](sections/main-theorem.tex), [axiomatic-duality.tex](sections/axiomatic-duality.tex), and [minimal-and-examples.tex](sections/minimal-and-examples.tex)) and the local cited-items-only BibTeX subset [references.bib](references.bib).
Complete bibliographic data remains in the [canonical bibliography](../../../../literature/references.bib).
No figures or external network inputs are required.

## Writing Choices

The note follows Yin's [author-wide writing policy](../../../../../profiles/Yin/writing/readme.md) and [terminology and notation](../../../../../profiles/Yin/terminology.md), with `MSY23` ([MSY23 presentation observations](../../../../audits/literature/MSY23/readme.md#presentation-observations)) as the primary style model and Yin's `Yin_T_F0001` manuscript ([Rationality criteria of affiliated operators](../../Yin_T_F0001/paper/readme.md)) as an additional style model for article organization and subsectioned preliminaries, together with `Con90`, `Pau02`, and `Mun00` as primary foundational terminology sources.
It uses `amsart` (`11pt,reqno`), `\date{\today}`, omitted TeX author byline by default, defining equality `:=`, unboxed displayed equations, definition environments without bracketed titles, modular `Definition -> Lemma/Proposition -> Theorem -> Corollary` statement hierarchy, and complete self-contained proofs in the state-space Bloch-ball setting $(S_1(\mathcal{A}),\mathcal{G}(\mathcal{A}))$.

## Build

Compile from this directory with pdfLaTeX and BibTeX:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The document uses `amsart` (`11pt,reqno`), `fontenc`, `lmodern`, `amsmath`, `amssymb`, `mathtools`, `geometry`, `microtype`, `enumitem`, `needspace`, and `hyperref`.
The bibliography uses the local [yin-amsalpha.bst](yin-amsalpha.bst) style.

## Verification Status

A whole-manuscript definition, citation, syntax, and cross-reference review of the explicit pointwise rewrite across [main.tex](main.tex), all three files in `sections/`, and [references.bib](references.bib) was completed on 2026-12-29 against the independently reviewed proof records [Yin_C_A1281_v2](../../../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) ([Yin_R_A1235_v2](../../../../audits/reviews/Yin_R_A1235_v2.md#finding)) and [Yin_C_A2395_v1](../../../../claims/Yin_C_A2395_v1.md#decision-reviewed-explicit-bloch-envelopes) ([Yin_R_A2365_v1](../../../../audits/reviews/Yin_R_A2365_v1.md#finding)).
Only the author-wide elementary exemptions (`group` and `ring`) were treated as exempt, with the nontrivial unital $C^*$-algebra convention $\|1\|=1$ ($1\ne 0$) stated explicitly in Subsection~\ref{subsec:cstar-state-spaces}.
All core concepts are separated into an introductory `Notation` environment (`not:bloch-probes`) and six numbered `Definition` environments without bracketed titles (`def:cstar-probes`, `def:bloch-ball`, `def:probe-norm`, `def:quadratic-envelope`, `def:polarized-product`, and `def:unitarily-invariant`) collected in Section~\ref{sec:preliminaries} ahead of their supporting lemmas, propositions, and remark (`lem:kadison-surjectivity`, `lem:choi-schwarz`, `lem:bloch-pullback`, `prop:probe-norm`, `prop:quadratic-envelope`, `prop:polarized-product`, `rem:unitary-invariance-envelope`, and `lem:cstar-probes-basic`), followed in Section~\ref{sec:main-theorem} by the key identity and attainment proposition (`prop:cstar-quadratic-envelope`), the proof of the principal theorem (`thm:main`), the single-maximizer product proposition (`prop:single-map-product`), the contextual remark on Choi's multiplicative domain (`rem:multiplicative-domain`), and the commutative specialization (`cor:commutative-case`).
On 2026-12-30, a local citation, prose, and cross-reference check verified the added contextual comparison prose in [introduction.tex](sections/introduction.tex), both new remarks in [main-theorem.tex](sections/main-theorem.tex), and synchronization of the 15 cited entries (`Alf71`, `AS01`, `Bic69`, `Cho74`, `Con90`, `DK25`, `EW97`, `GN43`, `Kad51`, `KS22`, `Mun00`, `Pau02`, `Tak67`, `WW99`, and `Xha11`) in [references.bib](references.bib), using formal publication metadata and literature-level attribution for sources inspected in arXiv preprint editions (`DK25`, `KS22`, and `Xha11`) alongside the verified locator `\cite[Theorem~3.18]{Pau02}`.
Remaining unchecked scope: local PDF compilation and visual page-layout inspection were not requested in this round and have not been run.
