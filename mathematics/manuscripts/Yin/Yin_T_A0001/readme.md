---
author: Yin
---

# Yin_T_A0001: Strong Atiyah Conjecture Manuscripts and Notes

Primary Task: [Yin_T_A0001](../../../tasks/Yin_T_A0001_v1.md#contract).
This project folder collects manuscripts and standalone notes associated with `Yin_T_A0001`.
No main Task manuscript (`paper/`) has been started yet; the folder currently holds two standalone short research notes.

## Documents

- **The strong Atiyah conjecture via rank-one commutators** (standalone note): [TeX entry](rank-one-commutator-atiyah/main.tex) and [source and build record](rank-one-commutator-atiyah/readme.md) in `rank-one-commutator-atiyah/`.
- **A half-projection criterion for the strong Atiyah conjecture** (standalone note): [TeX entry](half-projection-atiyah/main.tex) and [source and build record](half-projection-atiyah/readme.md) in `half-projection-atiyah/`.

## Writing Choices and Conventions

The standalone note follows Yin's [author-wide writing policy](../../../../profiles/Yin/writing/readme.md), [free-probability writing policy](../../../../profiles/Yin/writing/free_probability.md), and [terminology and notation](../../../../profiles/Yin/terminology.md).
The primary style model is `MSY23`, supplemented by `Yin20` and the [Yin_T_F0001 manuscript](../Yin_T_F0001/paper/main.tex), with completely self-contained exposition aimed at a general professional mathematician outside geometric group theory and operator algebras.
The bibliography follows EMS entry structure, AMS alphabetic author--year labels, and LMS initials-before-surname formatting via `rank-one-commutator-atiyah/yin-amsalpha.bst` and the synchronized subset `rank-one-commutator-atiyah/references.bib` drawn from [references.bib](../../../literature/references.bib).

## Mathematical Provenance

| Note result (`rank-one-commutator-atiyah/`) | Backing local or external source | Scope and verification |
| --- | --- | --- |
| Lemma~\ref{lem:epic-regular}, Lemma~\ref{lem:atiyah-division}, and Lemma~\ref{lem:commutator-balancing} | [JZ19/Yin_U001](../../../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization), [Yin_C_A0131_v1](../../../claims/Yin_C_A0131_v1.md#argument), `Yin26` (`arXiv:2611.39381`, [Yin_T_F0001](../Yin_T_F0001/paper/main.tex)), `MSY23`, `Luc02` | Reuses the tensor realization $\Theta$, commutator-balancing identity, and affiliated denominator clearing from `arXiv:2611.39381` (`Yin_T_F0001`), and supplies direct proofs of the epic property of $\operatorname{Reg}_U(\mathbb CG)$, the division-ring formulation of complex strong Atiyah via linear representations, and the generating-set kernel description. |
| Theorem~\ref{thm:main} and Example~\ref{ex:torsion} | [Yin_C_A0157_v1](../../../claims/Yin_C_A0157_v1.md#statement), `Yin26` (`arXiv:2611.39381`), `Hun74` | Equivalence between $D$ being a division ring (and complex strong Atiyah for torsion-free finitely generated $G$) and the absence of complex-rank-$1$ operators in $\operatorname{im}(\partial_S)$, reusing `Yin26` Theorem~1.4 and Lemma~3.1, plus an explicit finite-order witness. |
| Theorem~\ref{thm:prescribed}, Lemma~\ref{lem:vandermonde}, and Corollary~\ref{cor:char-deletion} | [Yin_C_A0167_v2](../../../claims/Yin_C_A0167_v2.md#statement), [Yin_C_A0022_v1](../../../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Prescribed-list rank-$\le 1$ commutator sums vs.\ noninteger regular rank of linear group-ring pencils with $\le 2k$ rows, self-contained Vandermonde polynomial rank-drop bound, and character-deletion / quantitative $1/n$-gap corollary. |

| Note result (`half-projection-atiyah/`) | Backing local or external source | Scope and verification |
| --- | --- | --- |
| Lemma~\ref{lem:gram-inversion}, Lemma~\ref{lem:div-ring-atiyah}, and Proposition~\ref{prop:complex-to-rational} | [Yin_C_A0132_v1](../../../claims/Yin_C_A0132_v1.md#argument), [Yin_C_A0096_v1](../../../claims/Yin_C_A0096_v1.md#statement), `Yin26` (`arXiv:2611.39381`), `Luc02`, `MSY23` | Self-contained Gram Schur inversion in $D_{\mathbb Q}(G)$, division-ring equivalence for strong Atiyah, and complex-to-rational transfer via direct-power alternation and right Noetherian Ore localization. |
| Lemma~\ref{lem:small-scalar}, Lemma~\ref{lem:solvable-group}, and Proposition~\ref{prop:exact-half-nullity} | [Yin_C_A0248_v2](../../../claims/Yin_C_A0248_v2.md#argument), `Kak14` | Wreath-product lamp compression, $4$-generated torsion-free solvable length-recording group $L_\Lambda$, $8$-coordinate random-interval system, and Kakeya greedy subsum realizing exact nullity $1/2$. |
| Lemma~\ref{lem:free-meet}, Corollary~\ref{cor:free-apps}, Proposition~\ref{prop:scalar-half-proj}, and Theorem~\ref{thm:main} | [Yin_C_A0007_v13](../../../claims/Yin_C_A0007_v13.md#argument), [Yin_C_A0124_v1](../../../claims/Yin_C_A0124_v1.md#the-kernel-projection-and-its-approximants), [Yin_C_A0248_v2](../../../claims/Yin_C_A0248_v2.md#statement), [BBL21/Yin_U001](../../../audits/literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) | Amalgamated free projection intersection via `BBL21` Theorems~3.2 and~3.5(vii), free cyclic row reduction, free scalarization, complementary-rank exact half-projection $p=1-x(x^2+y)^{-1}x$, and unital $M_2(\mathbb Q)\hookrightarrow D_{\mathbb Q}(J)$ equivalence. |

## Definition and Citation Check

A whole-note definition, citation, cross-reference, and TeX syntax check of `rank-one-commutator-atiyah/main.tex` and all four section files was completed on 2026-12-15 (including after refactoring to reuse `arXiv:2611.39381`).
All 38 labels and every `\ref`/`\eqref` resolve without duplicates or missing targets; all 8 citations match `rank-one-commutator-atiyah/references.bib` one-to-one with zero unused entries; all definitions are introduced before use without bracketed definition titles; all TeX and BibTeX sources are ASCII-clean and sentence-oriented.

A whole-note definition, citation, cross-reference, and TeX syntax check of `half-projection-atiyah/main.tex` and all four section files was completed on 2026-12-15.
All 31 labels and every `\ref`/`\eqref` resolve without duplicates or missing targets; all 9 citations match `half-projection-atiyah/references.bib` one-to-one with zero unused entries; all definitions are introduced before use without bracketed definition titles; all TeX and BibTeX sources are ASCII-clean and sentence-oriented.
Local PDF compilation and layout inspection were not requested in this round and remain to be run when desired.
