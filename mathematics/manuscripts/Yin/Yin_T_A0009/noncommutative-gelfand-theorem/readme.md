# Note Source: A Noncommutative Gelfand Theorem

Author: Yin (`Sheng Yin`).

## Purpose and Inputs

This directory holds the standalone mathematical note **A noncommutative Gelfand theorem** inside the [Yin_T_A0009 manuscript project](../readme.md).
The entry file is [main.tex](main.tex).
It inputs the five section files in `sections/` ([introduction.tex](sections/introduction.tex), [kernel-obstruction.tex](sections/kernel-obstruction.tex), [bloch-probes.tex](sections/bloch-probes.tex), [main-duality.tex](sections/main-duality.tex), and [minimal-probes-and-examples.tex](sections/minimal-probes-and-examples.tex)) and the local cited-items-only BibTeX subset [references.bib](references.bib).
Complete bibliographic data remains in the [canonical bibliography](../../../../literature/references.bib).
No figures or external network inputs are required.

## Writing Choices

The note follows Yin's [author-wide writing policy](../../../../../profiles/Yin/writing/readme.md) and [terminology and notation](../../../../../profiles/Yin/terminology.md), with `MSY23` ([MSY23 presentation observations](../../../../audits/literature/MSY23/readme.md#presentation-observations)) and Yin's [F0001 manuscript](../../Yin_T_F0001/paper/main.tex) as style models and `Con90`, `Pau02`, and `Mun00` as primary foundational terminology sources.
It uses `amsart` (`11pt,reqno`), `\date{\today}`, omitted TeX author byline by default, defining equality `:=`, unboxed displayed equations, definition environments without bracketed titles, modular `Definition -> Lemma/Proposition -> Theorem -> Corollary -> Example/Remark` statement hierarchy, and complete self-contained proofs in the classical $(S(\mathcal{A}),\mathcal{G}(\mathcal{A}))$ and abstract $(K,\mathcal{G})$ setting.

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

A whole-manuscript definition, citation, syntax, and cross-reference review of the initial revision across [main.tex](main.tex), all five files in `sections/`, and [references.bib](references.bib) was completed on 2026-12-22 against the independently reviewed proof record [Yin_C_A1281_v2](../../../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) ([Yin_R_A1235_v2](../../../../audits/reviews/Yin_R_A1235_v2.md#finding)).
Only the author-wide elementary exemptions (`group` and `ring`) were treated as exempt, with the nontrivial unital $C^*$-algebra convention $\lVert 1\rVert=1$ ($1\neq 0$) stated explicitly in Definition~\ref{def:state-and-affine-spaces} so $S(\mathcal{A})$ is nonempty.
All core objects and morphisms are separated into five numbered `Definition` environments without bracketed titles (Definitions~\ref{def:state-and-affine-spaces}--\ref{def:bloch-probe-morphisms}) ahead of their well-definedness lemmas, structural propositions, and principal theorems, and every specialized definition or external theorem carries an exact verified locator at first substantive use across the 13 cited entries (`Alf71`, `AS01`, `Bic69`, `Cho74`, `Cho80`, `Con90` including `Proposition VIII.1.14` and `Theorem VIII.4.8`, `EW97`, `GN43`, `Kad51`, `Mun00`, `Pau02`, `Tak67`, and `WW99`).
During preparation, four proof steps mirrored from [Yin_R_A1235_v1](../../../../audits/reviews/Yin_R_A1235_v1.md#finding) were tightened in Sections~\ref{sec:bloch-probes}--\ref{sec:main-duality}: explicit finite-dimensional automatic continuity of affine maps on $B^3$ in Lemma~\ref{lem:bloch-probe-pullback}, explicit $\lVert 1\rVert=1$ convention in Definition~\ref{def:state-and-affine-spaces}, global norm-continuity of $\star$ via $\lVert u\star v\rVert_{\mathcal{G}}\le 4\lVert u\rVert_{\mathcal{G}}\lVert v\rVert_{\mathcal{G}}$ prior to submultiplicativity in Theorem~\ref{thm:intrinsic-converse}, and direct-sum $*$-representation $\pi=\pi_0\oplus\pi_0$ on $\mathcal{H}_0\oplus\mathcal{H}_0$ in Theorem~\ref{thm:functoriality}.
Remaining unchecked scope: local PDF compilation and visual page-layout inspection were not requested in this round and have not been run yet.
