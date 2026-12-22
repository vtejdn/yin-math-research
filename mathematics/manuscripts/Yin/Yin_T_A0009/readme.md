---
author: Yin
---

# Yin_T_A0009: Noncommutative Spectral Theory Manuscripts

Primary Task: [Yin_T_A0009](../../../tasks/Yin_T_A0009_v2.md#contract), continuing from the completed first contract [Yin_T_A0009_v1](../../../tasks/Yin_T_A0009_v1.md#decision-reviewed-spectral-separation).
This project directory collects manuscripts associated with `Yin_T_A0009`.

## Documents

- **Noncommutative Spaces** (monograph draft): [TeX entry](monograph/main.tex) and [source and build record](monograph/readme.md) in `monograph/`.

## Writing Choices and Conventions

The monograph draft follows Yin's [author-wide writing policy](../../../../profiles/Yin/writing/readme.md) and [terminology and notation](../../../../profiles/Yin/terminology.md), subject to Yin's explicit instructions to collect foundational definitions in Chapter 0, to state only the definitions of noncommutative spaces (with the three basic examples), valuations and spectra, and tracial valuations and tracial spectra across Sections 1.1--1.3 of Chapter 1, and to organize Chapters 2--5 as Noncommutative Algebraic Spaces, Noncommutative Analytic Spaces (starting with Section 3.1 on matrix-normed algebras and their multiplier-norm noncommutative space example), Noncommutative Probability Spaces, and Noncommutative Geometric Spaces.
The designated style models for this monograph are `MSY23` ([MSY23 presentation observations](../../../audits/literature/MSY23/readme.md#presentation-observations)) and Yin's rationality-criteria manuscript for `Yin_T_F0001` ([Yin_T_F0001 manuscript](../Yin_T_F0001/paper/main.tex), *Rationality criteria of affiliated operators*).
The TeX entry uses `amsbook` (`11pt,reqno`), `\date{\today}`, author byline for `Sheng Yin` with affiliation and email, defining equality `:=`, unboxed displayed equations, and definition environments without bracketed titles.
Throughout this monograph, calligraphic letters denote ambient rings and algebras ($\mathcal{R},\mathcal{S}$ for general unital associative rings, $\mathcal{A},\mathcal{B}$ for unital complex algebras, $*$-algebras, and matrix-normed algebras, and $\mathcal{M},\mathcal{N}$ for von Neumann algebras), uppercase Roman letters $A,B,C,D$ are reserved for matrices, and by default $p,q$ denote matrix row counts and $n,m$ denote matrix column counts (as in $M_{p,n}(\mathcal{R})$ and $M_{q,m}(\mathcal{R})$).
No local PDF compilation or bibliography is attached yet; compilation awaits explicit authorization.

## Mathematical Provenance

| Manuscript item (`monograph/`) | Backing local material | Scope and verification |
| --- | --- | --- |
| Chapter~\ref{ch:preliminaries}, Definitions~\ref{def:preorder}--\ref{def:star-algebra} and \ref{def:pointwise-topology-order}; Chapter~\ref{ch:definitions}, Section~\ref{sec:noncommutative-spaces} (Definition~\ref{def:noncommutative-space}, Examples~\ref{ex:exact-space}--\ref{ex:quadratic-space}), Section~\ref{sec:valuations} (Definitions~\ref{def:valuation}--\ref{def:spectrum}), and Section~\ref{sec:tracial-valuations} (Definitions~\ref{def:tracial-valuation}--\ref{def:tracial-spectrum}) | [Yin_C_A1186_v2](../../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations), reviewed in [Yin_R_A1137_v2](../../../audits/reviews/Yin_R_A1137_v2.md#finding) (building on [Yin_C_A1059_v1](../../../claims/Yin_C_A1059_v1.md#decision-reviewed-comparison) and [Yin_C_A1068_v1](../../../claims/Yin_C_A1068_v1.md#decision-reviewed-marked-systems)) | Symmetric noncommutative space quadruple $(\mathcal{R},e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})$, basic examples at $e=0$ (factorization over any unital ring $\mathcal{R}$) and $e=1$ (sums of Hermitian squares over any unital complex $*$-algebra $\mathcal{A}$), valuations $V=(V_{\mathrm{L}},V_{\mathrm{R}})$ using central mark mixing over $Z(\mathcal{R})$ and square-matrix difference coupling and their spectrum, and tracial valuations $V\colon\Mat(\mathcal{R})\rightarrow\R$ and their tracial spectrum. |
| Chapter~\ref{ch:preliminaries}, Definitions~\ref{def:complex-algebra} and \ref{def:norm}; Chapter~\ref{ch:definitions}, Section~\ref{sec:noncommutative-spaces} (Example~\ref{ex:complex-algebra-space}); Chapter~\ref{ch:analytic-spaces}, Section~\ref{sec:matrix-normed-algebras} (Definition~\ref{def:matrix-normed-algebra}, Example~\ref{ex:matrix-normed-space}) | [Yin_L_A0164_v1](../../../ledger/Yin_L_A0164_v1.md) | Scale-$1$ noncommutative space examples on a unital complex algebra $\mathcal{A}$ without involution via complex scalar contractions (matching restriction from $\mathcal{A}_{\mathrm{u}}^*$) and on a matrix-normed algebra $\mathcal{A}$ via left and right multiplier norm comparisons (matching Hermitian-square preorders on $C^*$-algebras). |
