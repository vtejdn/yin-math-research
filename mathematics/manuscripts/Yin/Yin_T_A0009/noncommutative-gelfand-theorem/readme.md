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

Static definition, citation, syntax, and cross-reference checks across [main.tex](main.tex), all five files in `sections/`, and [references.bib](references.bib) were verified against the independently reviewed proof records [Yin_C_A1281_v2](../../../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) ([Yin_R_A1235_v2](../../../../audits/reviews/Yin_R_A1235_v2.md#finding)), [Yin_C_A2349_v1](../../../../claims/Yin_C_A2349_v1.md#decision-reviewed-balls-and-associativity) ([Yin_R_A2316_v1](../../../../audits/reviews/Yin_R_A2316_v1.md#finding)), [Yin_C_A2373_v1](../../../../claims/Yin_C_A2373_v1.md#decision-reviewed-automatic-algebraicity) ([Yin_R_A2342_v1](../../../../audits/reviews/Yin_R_A2342_v1.md#finding)), [Yin_C_A2376_v1](../../../../claims/Yin_C_A2376_v1.md#decision-reviewed-scalar-bloch-recognition) ([Yin_R_A2344_v1](../../../../audits/reviews/Yin_R_A2344_v1.md#finding)), and [Yin_C_A2395_v1](../../../../claims/Yin_C_A2395_v1.md#decision-reviewed-explicit-bloch-envelopes) ([Yin_R_A2365_v1](../../../../audits/reviews/Yin_R_A2365_v1.md#finding)).
Only the author-wide elementary exemptions (`group` and `ring`) were treated as exempt, with the nontrivial unital $C^*$-algebra convention $\|1\|=1$ ($1\ne 0$) stated explicitly in Subsection~\ref{subsec:cstar-state-spaces}.
All core concepts are separated into an introductory `Notation` environment (`not:bloch-probes`) and numbered `Definition` environments without bracketed titles (`def:cstar-probes`, `def:bloch-ball`, `def:probe-norm`, `def:quadratic-envelope`, `def:polarized-product`, `def:unitarily-invariant`, and `def:minimal-family`).
Section~\ref{sec:preliminaries} also includes compactness, Pauli pullbacks, and $M_2$-convex combinations on $\operatorname{Aff}(B^3,K)$ (`lem:bloch-compactness-and-combinations`).
Section~\ref{sec:main-theorem} contains the key identity and attainment proposition (`prop:cstar-quadratic-envelope`), the proof of the principal theorem (`thm:main`), and the commutative specialization (`prop:commutative-case`).
Section~\ref{sec:axiomatic-duality} contains axioms \ref{ax:a1}--\ref{ax:a3} (`lem:a1-compactness-attainment` and `prop:forward-axioms`), the vector multiplicative identity (`lem:vector-multiplicative-identity`), its single-map product corollary (`cor:single-map-product`) and contextual remark on Choi's multiplicative domain (`rem:multiplicative-domain`), the converse reconstruction and automatic saturation theorem (`thm:converse-reconstruction`), and the contravariant categorical equivalences (`thm:functoriality-duality`).
Section~\ref{sec:minimal-and-examples} contains the minimal-family Bauer-simplex characterization (`def:minimal-family`, `lem:minimal-family-properties`, and `prop:minimal-bauer-simplex`) and the finite-dimensional independence examples (`prop:a2-independence` and `prop:a3-independence`), with 14 cited entries (`Alf71`, `AS01`, `Bic69`, `Cho74`, `Con90`, `DK25`, `EW97`, `GN43`, `Kad51`, `KS22`, `Mun00`, `Pau02`, `Tak67`, and `WW99`) synchronized 1-to-1 in [references.bib](references.bib).
Remaining unchecked scope: local PDF compilation and visual page-layout inspection were not requested in this round and have not been run.
