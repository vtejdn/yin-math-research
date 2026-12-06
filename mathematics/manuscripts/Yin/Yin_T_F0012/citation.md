# Citation map

This map lists every external citation use in the current TeX of the [paper](paper/main.tex).
Each entry gives the TeX location, the role of the citation, the inspected source evidence, and any check that is still unresolved.
Labels refer to the TeX source; section names refer to the files in [paper/sections/](paper/sections/).

## Coh06

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `appendix-axial.tex`, Lemma `lem:ax-affiliated` | Every full square matrix over \(\mathbb C\langle y\rangle\) is invertible over the free field (Chapter 7). | [Coh06-U001](../../../audits/literature/Coh06/Yin_U001.md) inspected only Exercises 7.1, item 3, and the ring conventions, and [Coh06-U002](../../../audits/literature/Coh06/Yin_U002.md) covers Higman linearization. The inversion theorem for full matrices over the free field has no inspected passage; its exact statement and locator in Chapter 7 remain to be checked. |

## Cos00

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `appendix-small-mass.tex`, Lemmas `lem:sm-kernel`, `lem:sm-semialgebraic` and `lem:sm-power` | Normal form of semialgebraic sets (Proposition 2.1) and the Tarski–Seidenberg principle for first-order formulas (Theorem 2.6), in the October 2002 Rennes text. | The [source readme](../../../audits/literature/Cos00/readme.md) identifies the edition and its contents list. No source unit inspects Proposition 2.1 or Theorem 2.6; the locators and the exact formulation used for real coordinates of complex matrices remain to be checked. |

## CS05

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `appendix-axial.tex`, Lemma `lem:ax-free` | Together with MSY23 Section 6: a free semicircular family has maximal \(\Delta\). | [CS05-U001](../../../audits/literature/CS05/Yin_U001.md) inspected relative \(\Delta\) and bounded dual systems (Lemma 2.16, Section 3.1.1, equations (3.7)–(3.13), Theorem 4.11). The citation is supplementary; the conclusion used is supplied by MSY23 Proposition 6.2 below. The precise CS05 statement intended here is not identified. |

## FK52

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `introduction.tex`, Section 1.1 | Definition of the Fuglede–Kadison determinant \(\exp\tau(\log\lvert x\rvert)\), allowed to vanish. | [FK52-U001](../../../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) inspected the published article, Definition p. 521 and the product proof pp. 522–529, with the adaptation from finite factors to finite tracial von Neumann algebras. This covers the convention. |
| `linearization.tex`, proof of Lemma `lem:linearization`(2) and proof of Lemma `lem:free-blocks` | Multiplicativity \(\Delta(ST)=\Delta(S)\Delta(T)\) for bounded \(S,T\in M_q(\mathcal M)\), including zero values, in both proofs; the exponential identity \(\Delta(e^{\mathcal N})=\lvert e^{\tau(\mathcal N)}\rvert\) for the factors in Lemma `lem:linearization`(2). | The same unit checked bounded multiplicativity with zero determinants and the traced derivative identity \(\sigma(\log(e^{A^*}e^Be^A))=\sigma(B)+2\operatorname{Re}\sigma(A)\); with \(B=0\) and \(\Delta(T)^2=\Delta(T^*T)\) this gives the exponential formula. \(M_q(\mathcal M)\) with \(\operatorname{tr}_q\otimes\tau\) is again finite tracial. |

## GNT14

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `appendix-low-space.tex`, before Lemma `lem:ls-smallball`; `appendix-trims.tex`, before Lemma `lem:tr-smallball`; `appendix-regular.tex`, before Lemma `lem:rg-spread` | Maurey's concentration inequality for convex Lipschitz functions of independent bounded coordinates (Theorem 3.7 and Corollary 3.8). | The [source readme](../../../audits/literature/GNT14/readme.md) selects Theorem 3.7 and Corollary 3.8 on p. 30 of arXiv v1, and the same input is used in [C_F0187 v2](../../../claims/Yin_C_F0187_v2.md#argument). The TeX states the inequality as \(4e^{-h^2/4}\) for Euclidean 1-Lipschitz convex functions with support diameter at most 1; the exact constant and the reading of the product norm as Euclidean remain to be confirmed against the source. |

## Gui12

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `appendix-hermitian.tex`, before display `eq:herm-second-moment` | Convergence of expected normalized traces of words in independent bounded-moment Wigner matrices to the free semicircular moments (Section 2.3, Theorem 4 and Remark 7). | The [source readme](../../../audits/literature/Gui12/readme.md) selects Section 2.3, Theorem 4, PDF pp. 13–14, applied after fixed truncation. Remark 7, which identifies the limit with free semicircular moments, has no recorded inspection. The appendix applies the theorem to a rescaled comparison matrix with Rademacher diagonals so that its variance hypotheses hold; this application has not been checked against the source wording. |

## HL00

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `introduction.tex`, Section 1.1 | Reference for the Brown measure \(\frac1{2\pi}\nabla^2\log\Delta(x-w)\). | The [source readme](../../../audits/literature/HL00/readme.md) records only Theorem 4.4 of the 1999 preprint, which concerns R-diagonal elements. The passage giving the definition and normalization has not been inspected. |
| `reduction.tex`, Section 2.2 | The identity \(\log\Delta(x-w)=\int\log\lvert\lambda-w\rvert\,d\mu_x(\lambda)\) for bounded \(x\). | Not inspected; the statement, hypotheses and locator remain to be checked. |

## HS07

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `linearization.tex`, proof of Lemma `lem:free-blocks` | Bounded specialization of Proposition 2.24, including its short triangular-factorization proof; iteration gives the exact diagonal-block sum. | [HS07-U001](../../../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) inspects Proposition 2.24 and its complete proof, equations (2.60)–(2.62), on pp. 22–23 of the 50-page author edition. The lemma uses a bounded operator in the finite tracial algebra \(M_q(\mathcal M)\), with \(\operatorname{tr}_q\otimes\tau\); the [normalized corner weights](../../../audits/literature/HS07/Yin_U001.md#block-trace-weights) are \(j_b/q\). Multiplying the logarithmic identity by \(q\) matches the \(f_b\) normalization used in Corollary `cor:block-sum`, as in the [monic specialization](../../../audits/literature/HS07/Yin_U001.md#monic-block-identity). Diagonal determinants may vanish; neither block invertibility nor freeness is needed. Only the bounded specialization is used, with multiplicativity supplied by FK52 above. |

## Luc02

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `appendix-axial.tex`, Lemma `lem:ax-affiliated` | The affiliated operators form the Ore localization of a finite von Neumann algebra (Theorem 8.22). | [Luc02-U001](../../../audits/literature/Luc02/Yin_U001.md) inspected only Definition 8.14 on Ore localization and explicitly supplies no localization theorem for affiliated operators. Theorem 8.22 remains to be inspected. |

## Miy22

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `appendix-small-mass.tex`, Lemma `lem:sm-kernel` | The full Fock space model of free semicircular elements and its faithful normal trace (Section 2.1). | [Miy22-U001](../../../audits/literature/Miy22/Yin_U001.md) inspected Section 2.1, pp. 3–6, with Definitions 2.1–2.3. This covers the model used. |

## MNV16

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `appendix-initial.tex`, Section `subsec:in-anti` | Anticoncentration of multilinear polynomials in terms of their matching rank (Theorem 1.6). | [MNV16-U001](../../../audits/literature/MNV16/Yin_U001.md) inspected Definition 1.5 and Theorem 1.6 at statement depth and accepts the theorem as an external input. The application to the initial boxes, with the variables taken from the real supports of the entry laws, has not been checked against the theorem's hypotheses. |

## MSY23

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `appendix-detection.tex`, before Lemma `lem:det-entries` | The \(*\)-algebra of affiliated operators with strong sums and products. | [MSY23-U004](../../../audits/literature/MSY23/Yin_U004.md) inspected Section 5.1, pp. 28–34. |
| `appendix-detection.tex`, before Lemma `lem:det-taylor`; `appendix-axial.tex`, Lemma `lem:ax-free` | Full linear matrices evaluated at a tuple with maximal \(\Delta\) are invertible over the affiliated operators (Theorem 1.1). | Theorem 1.1, p. 4, was read in [MSY23-U001](../../../audits/literature/MSY23/Yin_U001.md); its proof is covered by [U002](../../../audits/literature/MSY23/Yin_U002.md) (Section 3, including Theorem 3.1) and U004. Applied to free semicircular families, which have maximal \(\Delta\) as in the next row. |
| `appendix-detection.tex`, before Lemma `lem:det-taylor`; `appendix-axial.tex`, Lemma `lem:ax-free`; `appendix-small-mass.tex`, Lemma `lem:sm-kernel` | Dual systems (Definition 6.1) give maximal \(\Delta\) (Proposition 6.2); a free semicircular family has a bounded dual system given by the right annihilators. | [MSY23-U005](../../../audits/literature/MSY23/Yin_U005.md) inspected Section 6, pp. 45–48, and records a sign correction in the Haar-dual example needed for consistency with Definition 6.1. The semicircular dual system is verified directly in the appendix. |
| `appendix-small-mass.tex`, Lemma `lem:sm-kernel` | Kernels of full linear matrices at tuples with maximal \(\Delta\) (Section 3, Theorem 3.1). | [MSY23-U002](../../../audits/literature/MSY23/Yin_U002.md) read all of Section 3 and reconstructed Theorem 3.1. |

## NS06

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `appendix-small-mass.tex`, display `eq:sm-dyson` | Moment formula for free semicircular elements (equation (14.5)), with the trivial algebra. | [NS06-U004](../../../audits/literature/NS06/Yin_U004.md) inspected equation (14.5) on printed p. 228. |
| `appendix-small-mass.tex`, Lemma `lem:sm-kernel`; `appendix-axial.tex`, Lemma `lem:ax-free` | The full Fock space model \(s_a=\ell_a+\ell_a^*\) (Lecture 7). | No unit inspects Lecture 7; the same model is covered by Miy22-U001 above. |
| `appendix-detection.tex`, Lemmas `lem:det-free`, `lem:det-subordination`; `appendix-axial.tex`, Lemma `lem:ax-intersection` | Mixed moments of a semicircular family and an algebra free from it, via free cumulants and the Kreweras complement (Theorem 14.4). | Not inspected: NS06-U004 covers equation (14.5), Notation 14.7 and Theorem 14.10, but not Theorem 14.4. Its statement and hypotheses remain to be checked. |
| `appendix-detection.tex`, Lemmas `lem:det-free`, `lem:det-subordination` | Free cumulants of semicircular families (Lectures 8 and 11); counting bounds for noncrossing partitions and their Möbius function (Lectures 10 and 11). | [NS06-U002](../../../audits/literature/NS06/Yin_U002.md) inspected Definition 11.3 and Lecture 12 statements; the counting bounds used and the semicircular cumulants have no recorded inspection. |
| `appendix-axial.tex`, Lemma `lem:ax-noisy-free` | Reduced free products of tracial von Neumann algebras. | Standard construction; no specific passage is cited or inspected. |

## RV18

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `appendix-low-space.tex`, Lemma `lem:ls-rows` | Regularization of the operator norm by zeroing a small submatrix (Theorem 1.1). | The [source readme](../../../audits/literature/RV18/readme.md#local-regularization) records Theorem 1.1 at statement-and-applicability depth in the author manuscript. The appendix applies it to \(\sigma_R^{-1}\operatorname{Re}Y\) and \(\sigma_I^{-1}\operatorname{Im}Y\) for square off-diagonal blocks \(Y\) with i.i.d. entries distributed as \(\xi_a\); these have i.i.d. centered real entries of variance one, as the theorem requires. The constants \(1-7e^{-\epsilon h/12}\) and \(\epsilon\le1/6\) quoted in the appendix remain to be compared with the inspected statement. |

## War16

| TeX use | Role | Evidence and applicability |
| --- | --- | --- |
| `appendix-hermitian.tex`, before display `eq:herm-clip-mean`; `appendix-regular.tex`, proof of Lemma `lem:rg-history` | McDiarmid's bounded-differences inequality (Theorem 1). | The [source readme](../../../audits/literature/War16/readme.md) selects Theorem 1, PDF p. 2, of arXiv v1, and [C_F0186 v4](../../../claims/Yin_C_F0186_v4.md) records the same inspection. Both uses apply it to independent site families with bounded changes, matching its hypotheses. |
