---
author: Yin
---

# Yin_T_A0008: Intrinsic Determinant Characterization Manuscripts and Notes

Primary Task: [Yin_T_A0008](../../../tasks/Yin_T_A0008_v2.md#contract), with historical Claim provenance also touching [Yin_T_A0006](../../../tasks/Yin_T_A0006_v2.md#contract).
This project folder collects manuscripts and standalone notes associated with `Yin_T_A0008`.
No main Task manuscript (`paper/`) has been started yet; the folder currently holds one standalone short research note.

## Documents

- **Lück's determinant bound and stable finiteness** (standalone note): [TeX entry](determinant-bound-stable-finiteness/main.tex) and [source and build record](determinant-bound-stable-finiteness/readme.md) in `determinant-bound-stable-finiteness/`.

## Writing Choices and Conventions

The standalone note follows Yin's [author-wide writing policy](../../../../profiles/Yin/writing/readme.md), [free-probability writing policy](../../../../profiles/Yin/writing/free_probability.md), and [terminology and notation](../../../../profiles/Yin/terminology.md).
The primary style model is `MSY23`, supplemented by `Yin20` and the [Yin_T_F0001 manuscript](../Yin_T_F0001/paper/main.tex), with completely self-contained exposition aimed at a general professional mathematician outside $L^2$-invariants and operator algebras: every specialized definition and every external determinant theorem (`FK52`, `HS07`) is stated explicitly with exact hypotheses.
The bibliography follows EMS entry structure, AMS alphabetic author--year labels, and LMS initials-before-surname formatting via `determinant-bound-stable-finiteness/yin-amsalpha.bst` and the synchronized subset `determinant-bound-stable-finiteness/references.bib` drawn from [references.bib](../../../literature/references.bib).

## Mathematical Provenance

| Note result (`determinant-bound-stable-finiteness/`) | Backing local or external source | Scope and verification |
| --- | --- | --- |
| Theorem~\ref{thm:hs-multiplicativity} and Theorem~\ref{thm:hs-triangular} | [FK52/Yin_U001](../../../audits/literature/FK52/Yin_U001.md#fk52-u001), [HS07/Yin_U001](../../../audits/literature/HS07/Yin_U001.md#hs07-u001) | External Fuglede--Kadison determinant multiplicativity on $\M^\Delta$ and bounded block-triangular determinant formula. |
| Proposition~\ref{prop:weak-iso-bound} and Corollary~\ref{cor:mod-p-invertible} | [Yin_C_A0591_v2](../../../claims/Yin_C_A0591_v2.md#an-integral-matrix-for-powers-of-a-fraction) | Single-group congruence bound $\nu_G(T)\log p\le\mathcal P_G(H)$ and affiliated invertibility of mod-$p$ invertible integral matrices. |
| Lemma~\ref{lem:saddle-identity}, Proposition~\ref{prop:evaluation-hom}, and Corollary~\ref{cor:residue-bound} | [Yin_C_A0584_v1](../../../claims/Yin_C_A0584_v1.md#restriction-to-the-kernel), [Yin_C_A0587_v1](../../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime), [Yin_C_A0591_v2](../../../claims/Yin_C_A0591_v2.md#residues-of-analytic-zeroes) | Saddle block-determinant identity, construction of $\theta_{G,p}:R_p(G)\rightarrow L^0(\mathcal N(G))$, and residue-ideal congruence bound. |
| Lemma~\ref{lem:augmentation-equation}, Proposition~\ref{prop:separated-products}, Lemma~\ref{lem:support-interpolation}, and Proposition~\ref{prop:forest-selection} | [Yin_C_A0591_v2](../../../claims/Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates) | Separated-coordinate product test, support interpolation, and simultaneous forest selection without auxiliary wreath products or compactness. |
| Lemma~\ref{lem:locally-p-indicable-descent}, Lemma~\ref{lem:field-specialization}, and Theorem~\ref{thm:main} | [Yin_C_A0591_v2](../../../claims/Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup), [Yin_C_A0587_v1](../../../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Self-contained finite-support descent over locally $p$-indicable normal subgroups, reduction from arbitrary characteristic-$p$ fields to $\mathbb F_p$, and proof of Theorem~\ref{thm:main}. |

## Definition and Citation Check

A whole-note definition, citation, cross-reference, and TeX syntax check of `determinant-bound-stable-finiteness/main.tex` and all five section files was completed on 2026-12-15.
All 55 labels and every `\ref`/`\eqref` resolve without duplicates or missing targets; all 13 citations match `determinant-bound-stable-finiteness/references.bib` one-to-one with zero unused entries; every specialized notion (group von Neumann algebra, affiliated operators $L^0(\mathcal N(G))$, weak isomorphisms, regular rank, Fuglede--Kadison determinant and $\mathcal M^\Delta$, $p$-adic completed group ring $\mathcal B_p(G)$, locally $p$-indicable groups) is explicitly defined before use without bracketed definition titles; both external determinant theorems (`FK52`, `HS07`) are stated in full with exact hypotheses; all TeX sources are ASCII-clean and sentence-oriented.
Local PDF compilation and layout inspection were not requested in this round and remain to be run when desired.
