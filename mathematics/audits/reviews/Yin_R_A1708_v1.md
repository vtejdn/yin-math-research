---
author: Yin
---

# Brown atoms, spherical regularity and optimal tensor costs for free group matrices

## Finding

At 2026-12-24T19:13 UTC I found both assertions of [C1748 v1](../../claims/Yin_C_A1748_v1.md#statement) proved at their stated scope.
I was the independent reviewing agent for Yin and took no part in developing the proof.
I read the submission through its [initial decision](../../claims/Yin_C_A1748_v1.md#decision-initial), then checked its mathematical inputs at the uses below and consulted standard references.
I had no proposer discussion, defense or earlier review of this submission.
This finding covers the complete argument of the Claim and makes no assessment of Task completion.

### Multiplicities and determinants

On the right vector space over the realized free field the kernel chain for \(B=X-\lambda I\) has at most \(k\) strict inclusions.
Taking inverse images under \(B\) propagates any equality.
In particular \(B^k x\in\ker B^k\) implies \(x\in\ker B^{2k}=\ker B^k\), so the image intersects the kernel trivially.
Rank and nullity give the direct sum, and \(B\) acts bijectively on its image summand.
Centrality of the scalars makes every other shift invertible on the nilpotent primary summand.
Thus each removal preserves the other generalized kernels, exhausts the chosen one and strictly reduces the remaining dimension.
The rank agreement in C833 and C1744 identifies the resulting dimensions with summed kernel traces, even for the \(k\)-th powers.

The change of basis and its inverse are rational and lie in the logarithmic ring by C1744.
Their determinants cancel by HS07, including in a product with a singular block.
A diagonal sign conjugates each elementary shear to its inverse, so multiplicativity gives determinant one.
Triangularization on the kernel filtration therefore contributes exactly \(|z-\lambda|^{m_\lambda}\), including zero at \(\lambda\).
Scaling the HS07 probability formula by each block size gives the corresponding Brown mass.
The residual block has positive full determinant at every shift, so a point mass would contradict finiteness of the potential there and the integrable positive logarithm.
For \(q=0\) the residual potential and measure are zero and the residual determinant is one.

### The two coordinates and the mass estimate

For \(v\ne0\) the change of determinant multiplies \(\Delta(v^{-1}I-Y)\) by \(|v|^q\), exactly the factor needed in the second chart.
At zero \(I-vY=I\).
Both pencils have full rank, so C1744 gives positive semialgebraic determinants and C1745 applies to their logarithms on each closed disk of radius two with the other coefficients fixed.
The smooth normalizing term preserves the smaller exponent capped at one.
Compactness gives a positive distance scale below which any pair lies in a common chart disk, and boundedness handles the other pairs.

At a center \(c\) of modulus at most one take \(t\) small enough that the circle of radius \(8t\) stays in the disk of radius two.
The chordal ball lies within Euclidean radius \(4t\) there by the stated distance comparison and separation from the complement.
For an integration variable \(u\) with chart coordinate \(s\), the increase in the circular mean of its logarithmic kernel is \(\log^+(8t/|s-c|)\) off the null set \(s=c\).
In reciprocal coordinates the factor \(|u|\) cancels in the difference for \(u\ne0\), while \(u=0\) gives a constant.
The radial limit at equal moduli is justified by the integrable bound from \(\log|\sin(\theta/2)|\) after rotation.
The positive parts are bounded by \(\log 3+\log^+|u|\) throughout either disk.
The mean negative part is at most the mean positive part plus the negative part at the center, which is integrable by the finite center value.
This justifies integration in either order without any prior mass estimate.
The increase is at least \(\log 2\) inside radius \(4t\), and Hölder continuity of the unnormalized chart logarithms bounds the averaged increase by a constant times \(t^\alpha\).
This includes the reciprocal center zero, and mass \(q\) bounds all larger radii.

### Optimality and elimination

The second tensor factor is the matrix algebra with trace \(\mathrm t/k\), so its full logarithm is \(k^{-1}\log\Delta\).
C1513 applies with the first factor and outer matrix traces unchanged, including zero tested rank, constant polynomials and the maximal scalar rank conclusion under finite omitted-zero logarithm.
The scalar tests \(P(s)=(z-s)/(z-w)\) have value one at \(w\) for \(z\ne w\) and force each ratio in (2), even when the denominator vanishes.
The ratio tends to one at infinity by (4) and the reciprocal chart.
When all eigenvalues lie at \(w\), its remaining local exponent there is \(1-m_w/k\ge0\), with a continuous positive factor.
This also gives cost one for a single primary block of full size.
For \(k=1\) every shift of a nonconstant division ring element is a unit.

With no eigenvalues the supremum includes the zero term at \(z=w\) and is lower semicontinuous in \(w\).
The term at \(z=0\) makes it coercive.
With one eigenvalue there is a unique finite choice, and with two or more there is none.
For a proposed upper bound \(b\ge1\) the exact test is
\[
                |z-w|^k\le b^k\Delta(zI-X)\quad\text{for all }z\ne w.
\]
This ordered field test uses C1744 directly on \(X\) without parametrizing the basis change.
Absence of such a bound, the least bound and minimization over all \(w\) of finite cost are first-order conditions.
Cos00 therefore gives effective elimination over the rationals, and isolating the algebraic inputs leaves singleton real outputs, necessarily algebraic.

### Source scope

I verified the cited inputs at statement and applicability depth, using the recorded source inspections for HS07 and Cos00.
I did not re-audit their full proofs or the proofs of the previously accepted Claims.
The [C347 v7 comparison](../../claims/Yin_C_A0347_v7.md#statement) uses Brown probability and the integral determinant hypothesis for its algebraic-coefficient assertion.
It supplies no premise here.
The elementary splitting is Fitting's lemma as in [Anderson and Fuller, AF92, second edition, Proposition 11.7](https://doi.org/10.1007/978-1-4612-4418-9), since the right space has length \(k\).
The affine circular mean also agrees with [HS07, author edition, (2.38), p. 13](../../literature/pdf/HS07--author.pdf#page=13) applied to a scalar after factoring out the nonzero circle coefficient.
These identifications concern formulas proved directly in the submission.
I found no unresolved mathematical or source dependency.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1748_v1.md#statement) | Both assertions, all normalizations, (1)–(3), the scalar case and effective optimization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1748_v1.md#argument) | Whole proof including (4), chart estimates, integration, obstruction, sharpness and attainment. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Realized division closure and regular ranks. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Logarithmic ring, full-rank criterion, rank and determinant graphs, algebraic outputs. |
| [Finding](#finding) | [C1745](../../claims/Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Compact constant-rank estimate on the two pencils. |
| [Finding](#finding) | [C1513](../../claims/Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Normalized tensor substitution, tested rank, maximality and affine sharpness. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity and matrix trace convention. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Potential, positive logarithmic tail and distributional Laplacian. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective rational elimination for the cost and its minimum. |
