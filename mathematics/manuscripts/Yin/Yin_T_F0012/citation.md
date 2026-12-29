# Citation map

This map lists every external citation used in the rewritten TeX of the [paper](paper/main.tex).
Each entry records the TeX locations, the mathematical role of the citation, and the inspected source evidence in `mathematics/audits/literature/`.
Labels refer to the TeX source; section filenames refer to files in [paper/sections/](paper/sections/).

## BCH24

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `introduction.tex`, Subsection `subsec:background` | Qualitative Lindeberg condition as necessary and sufficient for the almost sure circular law (Theorem 1.1). | [BCH24-U001](../../../audits/literature/BCH24/Yin_U001.md#bch24-u001) performed a full 25-page proof audit of arXiv:2408.13490v2; used for background comparison only. |

## CKMYZ26

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `introduction.tex`, Subsection `subsec:background` | Almost sure Brown measure convergence for scalar noncommutative polynomials in GUE matrices via holomorphic Gaussian rotations and second eigenvalue moments (Theorem 1.1). | [CKMYZ26-U001](../../../audits/literature/CKMYZ26/Yin_U001.md#v2-main-results) inspected both arXiv:2611.12785v1 and arXiv:2611.12785v2; used for background comparison only. |

## Cos00

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `ordinary.tex` (`prop:ordinary-sites`), `rank-one.tex` (`prop:enlarged-visibility`, `lem:fitted-gauge-scalar`, `prop:many-col-scalar`, `lem:rank-one-sync`, `lem:schur-lift`, `thm:rank-one`), `signed-prep.tex` (`lem:sp-nonprincipal-del`, `prop:many-col-rank`, `prop:site-gauge`, `prop:signed-prep`), `positive-sign.tex` (`prop:signed-proj`), `negative-sign.tex` (`prop:neg-disk-bound`) | Real quantifier elimination / Tarski--Seidenberg principle for first-order real formulas (Theorem 2.6), establishing Borel measurability of finite rank-stratum and existential witness tests. | [Cos00 readme](../../../audits/literature/Cos00/readme.md#ordered-real-field) inspected Theorem 2.6 on printed p. 28 (PDF p. 29) of the October 2002 Rennes text. |

## FK52

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `introduction.tex` (`subsec:setting` before `def:brown-potential`, `subsec:background`), `linearization.tex` (`sec:linearization`, `lem:word-chain`, `prop:strict-flag`), `rank-one.tex` (`lem:rank-one-sync`, `thm:rank-one`), `separated.tex` (`thm:separated`) | Definition and bounded multiplicativity of the Fuglede--Kadison determinant in finite tracial von Neumann algebras (including channel left/right scaling and zero determinants). | [FK52-U001](../../../audits/literature/FK52/Yin_U001.md#fk52-u001) audited the Annals article, Definition p. 521 and Theorem 1 / Lemmas 2--5 pp. 522--529, with the finite-tracial adaptation. |

## GNT14

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `ordinary.tex`, proof of `prop:weak-singular`(3) | Dimension-free convex Lipschitz concentration for independent bounded coordinates (Theorem 3.7 and Corollary 3.8). | [GNT14 readme](../../../audits/literature/GNT14/readme.md) selected Theorem 3.7 and Corollary 3.8 on printed/PDF p. 30 of arXiv:1404.7013v1. |

## GT10

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `observations.tex` (lead-in and proof of `lem:central-cube`), `separated.tex` (`prop:sep-principal-del`), `signed-prep.tex` (`lem:sp-nonprincipal-del`) | Gowers box norm and Cauchy--Schwarz--Gowers inequality on finite product sets (Appendix B, Definition B.1 and Lemma B.2). | [GT10 readme](../../../audits/literature/GT10/readme.md) inspected Appendix B, pp. 1811--1812, Definition B.1, Lemma B.2, and (B.5); the short iterated Cauchy--Schwarz proof is also included directly in `observations.tex`. |

## Han26

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `introduction.tex`, Subsection `subsec:background` | Brown measure convergence in probability for holomorphic polynomials in Ginibre or bounded-density i.i.d. matrices (Theorems 1.2 and 1.4). | [Han26-U001](../../../audits/literature/Han26/Yin_U001.md#han26-u001) audited Sections 1--6 and Appendix A of arXiv v1; used for background comparison only. |

## Han26b

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `introduction.tex`, Subsection `subsec:background` | Brown measure convergence in probability for fixed-law bounded-density Wigner polynomials and tensor pencils (Theorem 1.4 and Theorem 1.5). | [Han26b-U001](../../../audits/literature/Han26b/Yin_U001.md#han26b-u001) and [Han26b-U002](../../../audits/literature/Han26b/Yin_U002.md#han26b-u002) audited Sections 1--7 of arXiv v1; used for background comparison only. |

## HS07

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `introduction.tex` (`subsec:setting`, `def:brown-potential`, `subsec:background`), `linearization.tex` (`lem:word-chain`, `prop:reduction-main`) | Brown measure, distributional Laplacian identity, and logarithmic potential representation (Theorem 2.7). | [HS07-U002](../../../audits/literature/HS07/Yin_U002.md#hs07-u002) inspected Theorem 2.7 and (2.15) on pp. 7--8 of the 50-page author edition. |
| `linearization.tex` (`lem:word-chain`, `prop:strict-flag`) | Bounded block-triangular determinant factorization with normalized corner traces (Proposition 2.24). | [HS07-U001](../../../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) inspected Proposition 2.24 and its complete short proof on pp. 22--23, equations (2.60)--(2.62). |

## Hun74

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `linearization.tex`, proof of `prop:strict-flag` | Primitive element theorem in characteristic zero (Theorem V.6.15) and Jacobson density theorem on simple modules (Theorem IX.1.12). | [Hun74 readme](../../../audits/literature/Hun74/readme.md) inspected Theorem IX.1.12 on printed pp. 420--422 (PDF pp. 446--448), and [C_F0423 v1](../../../claims/Yin_C_F0423_v1.md#curve) verified Theorem V.6.15 on printed pp. 287--288 (PDF p. 313) of the retained copy. |

## Miy22

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `ordinary.tex`, proof of `lem:free-nonshrunk` | Full Fock space realization of free standard semicircular operators $s_j = \ell_j + \ell_j^*$ and faithful normal vacuum trace (Section 2.1). | [Miy22-U001](../../../audits/literature/Miy22/Yin_U001.md#miy22-u001) inspected Section 2.1, pp. 3--6, Definitions 2.1--2.3. |

## MSY23

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `ordinary.tex`, proof of `lem:free-nonshrunk` | Hollow/shrunk-space characterization of non-full affine linear matrices (Theorem 2.10), bounded dual systems giving maximal $\Delta$ (Definition 6.1 and Proposition 6.2), trivial kernel of full linear matrices at maximal-$\Delta$ tuples (Theorem 1.1 and Theorem 3.1), and affiliated invertibility via polar decomposition (Lemma 5.2). | [MSY23-U001](../../../audits/literature/MSY23/Yin_U001.md#msy23-u001) (Theorem 1.1 and repaired Theorem 2.10), [MSY23-U002](../../../audits/literature/MSY23/Yin_U002.md#msy23-u002) (Theorem 3.1), [MSY23-U004](../../../audits/literature/MSY23/Yin_U004.md#msy23-u004) (Lemma 5.2), and [MSY23-U005](../../../audits/literature/MSY23/Yin_U005.md#msy23-u005) (Definition 6.1 and Proposition 6.2) audited the published 50-page article. |

## Sni02

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `introduction.tex`, Subsection `subsec:background` | Convergence of Brown measures under vanishing independent Ginibre regularization. | [Sni02-U001](../../../audits/literature/Sni02/Yin_U001.md) inspected arXiv:math/0105109v4; used for background comparison only. |

## War16

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `ordinary.tex` (`prop:weak-singular`, `lem:cross-row`), `rank-one.tex` (`lem:rank-one-sync`, `lem:rank-one-field-prep`), `signed-prep.tex` (`prop:site-gauge`) | McDiarmid's bounded-differences inequality for independent coordinates (Theorem 1). | [War16 readme](../../../audits/literature/War16/readme.md) selected Theorem 1 on PDF p. 2 of arXiv:1212.5796v1. |

## You61

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `observations.tex`, proof of `prop:rank-two-test` | Complex symmetric and complex skew-symmetric normal forms under unitary congruence (equations (1)--(3)). | [You61-U001](../../../audits/literature/You61/Yin_U001.md#you61-u001) inspected equations (1)--(3) on printed p. 694 (PDF p. 1) of the 1961 Canadian Journal of Mathematics article. |
