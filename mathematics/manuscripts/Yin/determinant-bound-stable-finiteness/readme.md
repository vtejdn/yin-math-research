# Lück's Determinant Bound and Stable Finiteness

Author: Yin (`Sheng Yin`).

## Purpose and Scope

This standalone research note gives a completely self-contained exposition of the theorem that Lück's integral determinant bound across finite direct powers $G^m$ ($m\ge 1$) implies stable finiteness of the group algebra $kG$ over every field $k$ of positive characteristic, with an explicit power bound $b(s)=\min\{2^{s(s-1)/2},s^s\}$ in terms of the union of defect supports.
It is an independent short note rather than a main manuscript for any Task; its core mathematical chain combines [Yin_C_A0584_v1](../../../claims/Yin_C_A0584_v1.md#a-determinant-identity-and-the-rank-increase), [Yin_C_A0587_v1](../../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime), and [Yin_C_A0591_v2](../../../claims/Yin_C_A0591_v2.md#statement), with interfaces to [Yin_T_A0008_v1](../../../tasks/Yin_T_A0008_v1.md#contract) and [Yin_T_A0006_v2](../../../tasks/Yin_T_A0006_v2.md#contract).

## Document Entrance

- [Note source and build instructions](note/readme.md) (`note/main.tex`).

## Writing Choices and Conventions

This note follows Yin's [author-wide writing policy](../../../../profiles/Yin/writing/readme.md), [free-probability writing policy](../../../../profiles/Yin/writing/free_probability.md), and [terminology and notation](../../../../profiles/Yin/terminology.md).
The primary style model is `MSY23`, supplemented by `Yin20` and the [Yin_T_F0001 manuscript](../Yin_T_F0001/paper/main.tex), with exposition tuned for a general professional mathematician outside $L^2$-invariants and operator algebras: every specialized definition and every external determinant theorem (`FK52`, `HS07`) is stated explicitly with exact hypotheses.
The bibliography follows EMS entry structure, AMS alphabetic author--year labels, and LMS initials-before-surname formatting via `note/yin-amsalpha.bst` and the synchronized subset `note/references.bib` drawn from [references.bib](../../../literature/references.bib).

## Mathematical Provenance

| Note result | Backing local or external source | Scope and verification |
| --- | --- | --- |
| Theorem~\ref{thm:hs-multiplicativity} and Theorem~\ref{thm:hs-triangular} | [FK52/Yin_U001](../../../audits/literature/FK52/Yin_U001.md#fk52-u001), [HS07/Yin_U001](../../../audits/literature/HS07/Yin_U001.md#hs07-u001) | External Fuglede--Kadison determinant multiplicativity on $\M^\Delta$ and bounded block-triangular determinant formula. |
| Proposition~\ref{prop:weak-iso-bound} and Corollary~\ref{cor:mod-p-invertible} | [Yin_C_A0591_v2](../../../claims/Yin_C_A0591_v2.md#an-integral-matrix-for-powers-of-a-fraction) | Single-group congruence bound $\nu_G(T)\log p\le\mathcal P_G(H)$ and affiliated invertibility of mod-$p$ invertible integral matrices. |
| Lemma~\ref{lem:saddle-identity}, Proposition~\ref{prop:evaluation-hom}, and Corollary~\ref{cor:residue-bound} | [Yin_C_A0584_v1](../../../claims/Yin_C_A0584_v1.md#restriction-to-the-kernel), [Yin_C_A0587_v1](../../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime), [Yin_C_A0591_v2](../../../claims/Yin_C_A0591_v2.md#residues-of-analytic-zeroes) | Saddle block-determinant identity, construction of $\theta_{G,p}:R_p(G)\rightarrow L^0(\mathcal N(G))$, and residue-ideal congruence bound. |
| Lemma~\ref{lem:augmentation-equation}, Proposition~\ref{prop:separated-products}, Lemma~\ref{lem:support-interpolation}, and Proposition~\ref{prop:forest-selection} | [Yin_C_A0591_v2](../../../claims/Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates) | Separated-coordinate product test, support interpolation, and simultaneous forest selection without auxiliary wreath products or compactness. |
| Lemma~\ref{lem:locally-p-indicable-descent}, Lemma~\ref{lem:field-specialization}, and Theorem~\ref{thm:main} | [Yin_C_A0591_v2](../../../claims/Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup), [Yin_C_A0587_v1](../../../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Self-contained finite-support descent over locally $p$-indicable normal subgroups, reduction from arbitrary characteristic-$p$ fields to $\mathbb F_p$, and proof of Theorem~\ref{thm:main}. |

## Definition and Citation Check

A whole-note definition, citation, cross-reference, and TeX syntax check of `note/main.tex` and all five section files was completed on 2026-12-15.
All 55 labels and every `\ref`/`\eqref` resolve without duplicates or missing targets; all 13 citations match `note/references.bib` one-to-one with zero unused entries; every specialized notion (group von Neumann algebra, affiliated operators $L^0(\mathcal N(G))$, weak isomorphisms, regular rank, Fuglede--Kadison determinant and $\mathcal M^\Delta$, $p$-adic completed group ring $\mathcal B_p(G)$, locally $p$-indicable groups) is explicitly defined before use without bracketed definition titles; both external determinant theorems (`FK52`, `HS07`) are stated in full with exact hypotheses; all TeX sources are ASCII-clean and sentence-oriented.
Local PDF compilation and layout inspection were not requested in this round and remain to be run when desired.
