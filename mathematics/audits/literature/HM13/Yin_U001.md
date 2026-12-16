---
author: Yin
---

# Finite values and attainment in radial isotropic position

<a id="hm13-u001"></a>
## A boundary point of the basis polytope

On 16 December 2026 UTC the reviewer of [C733](../../../claims/Yin_C_A0733_v1.md#an-average-intersection-estimate) identified a boundary problem in the attribution in [Theorem 18, PDF p. 11](../../../literature/pdf/HM13.pdf#page=11) and the attainment step on [PDF p. 17](../../../literature/pdf/HM13.pdf#page=17) of the PMLR paper.
I checked the argument there, [Definition 15 on PDF p. 10](../../../literature/pdf/HM13.pdf#page=10), Definition 17 and the determinant expansion on [PDF p. 18](../../../literature/pdf/HM13.pdf#page=18).
The basis polytope \(K_A\) is the convex hull of the indicators of bases among the columns of the real matrix \(A\).
With \(c\in K_A\), Theorem 18 asserts in particular that a linear transformation puts those columns in radial isotropic position with weights \(c\).
The claim fails in this generality.

Use the reviewer's example, scaling the second column to make all four distinct.
Take
\[
           A=(e_1,2e_1,e_2,e_1+e_2),\qquad c=(1/2,1/2,1/2,1/2).
\]
The two bases on indices \(\{1,3\},\{2,4\}\) place \(c\) in \(K_A\) by averaging.
A transformation giving the identity as the sum of the weighted projections onto the transformed columns must have full rank.
The first two columns would contribute the full orthogonal projection onto their common line.
The other two columns would therefore both lie on its perpendicular, contradicting their independence.

The supremum of \(c\cdot t-\log\det(A\operatorname{diag}(e^{t_i})A^*)\) is finite.
In the determinant expansion the two indicated bases already contribute at least \(2\exp(c\cdot t)\), by the geometric mean inequality and the nonzero integer minors.
At a finite maximizer the gradient equations of Lemma 24 would hold.
Writing \(U=A\operatorname{diag}(e^{t_i})A^*\), these say \(e^{t_i}\|U^{-1/2}u_i\|^2=c_i\).
The identity \(U^{-1/2}UU^{-1/2}=I\) would give radial isotropic position, already excluded.
This also refutes the inference of attainment from concavity and finiteness at the end of the calculation on p. 17.
It leaves intact the necessary gradient equations at a maximizer.
C733 uses a quadratic regularization and only approaches the required diagonal, with a direct proof in the complex case.

The local issue concerns the particular formulation in this edition.
A search on that date for the boundary and relative interior question also located [Artstein-Avidan, Kaplan and Sharir](https://arxiv.org/abs/2005.04918) as a lead on radial isotropic position.
Neither their results nor an inference about the original work of Barthe is needed for this example.
The remaining claims of the PMLR paper were not audited.
