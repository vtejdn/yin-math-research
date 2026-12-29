---
author: Yin
---

# Independent review of the Gram determinant bounds in arbitrary size

## Finding

At 2026-12-29T19:11 UTC I found the full statement and argument of [C2418 v1](../../claims/Yin_C_A2418_v1.md#decision-initial) valid under the stated hypotheses.
I reviewed the fixed proposal for Yin in an isolated agent context, with no part in its development.
I received the proposal and its necessary mathematical inputs without prior review findings, development discussion or author defenses.

### Height and metric hypotheses

The zero cost condition passes from entries to matrices by C2401, using integral coordinate selections and sums.
The graph embedding in C2416 (6) is isometric on the restricted kernel and its remaining logarithm cancels on projection to the output.
This proves the applicability of (5) for any height on \(G\).
In particular (5) is applied to \(C_j\) on \(K_{j-1}\), without assuming zero cost for the kernel projection.
C516 supplies both logarithmic tails under \(D(G)\).
The scalar metric changes have bounded inverses on their images, so C675's composition argument adds the support logarithms even when the changed image is outside the domain of the height.

I traced the free product assumption through the full argument of C2416, including the exceptional line, equality, lists and arithmetic.
Besides \(D(G)\) and the height on \(G\), the only estimates needed from that extension are C692 (3) in size two under its intersection condition and the size one case at \(B=1\).
C2415 gives both for every height under the stated algebraic rank and determinant hypotheses.
For general \(n\), C676 and C692 give the claimed sufficient condition using the restricted height.

### The flag and the block estimates

The dimension formula on the common input kernels gives the stated direction of submodularity.
Right multiplication by the affiliated invertible \(L\) preserves the image rank and gives a norm-continuous family of bounded operators.
Lower semicontinuity of the support trace then gives attainment on the finitely many compact sets of frames.
Independence gives a positive first slope.
Submodularity forces the sum of two minimizing spaces to minimize, and pooling consecutive increments rules out a decrease or a tie after the largest minimizer is chosen.

In the graph systems of C837 the only variable coefficients occur in the linear output rows.
C476 part 2 thus preserves the rank under every field embedding, including those moving algebraic coefficients.
The preceding rational space remains contained in the transformed space and the pivots are unchanged.
Uniqueness fixes the reduced basis, so C2404's field argument gives rational entries.
The successive integral intersections are primitive even in the next lattice, allowing one simultaneous unimodular basis.

For \(a\) independent rows of a block, their rank on \(K_{j-1}\) equals the increase in joint rank and is at least \(a\rho_j\).
Taking all rows gives equality, taking one gives independence of the projected entries, and taking an annihilator gives C692 (2) for every complex subspace.
Right projection onto \(K_{j-1}\) kills the earlier entries and contracts every linear combination of the residuals, giving (6) by Gram factorization.
Coefficient conjugation fixes the regular expressions, so \(J_j\) is real symmetric and the normalization of its inverse gives \(\det B_j=1\).
The squared singular values after the metric change have total mass \(k_j\rho_j\) off zero and first moment \(k_j(\det J_j)^{1/k_j}\).
The tangent bound for the logarithm at their mean gives the stated upper estimate, with equality only at a constant value on the support.
After multiplication by \(2/\rho_j\) and summation, the weights on \(4h(K_j)\) are \(1/\rho_j-1/\rho_{j+1}>0\) for \(j<b\) and \(1/\rho_b\) for \(j=b\).
The size one bound on each kernel therefore gives (7), with the differences telescoping over equal slopes.

### Comparison, equality and consequences

In (8) the two occurrences of \(-\log t_i\) from the entropy terms cancel \(2\log t_i\).
Reflecting \(v\) in the denominator alone preserves the integral of its logarithm.
All endpoint singularities are integrable, including those for \(\sigma_0=0\) and \(\sigma_n=1\).
Interpolation of the partial sums gives the first factor comparison.
For \(t_i\le u\) both numerator and denominator of the fraction compare in the required directions.
For \(t_i>u\), replacing its denominator by the proposed upper bound and clearing the positive denominators gives the difference
\[
  \frac{t_i-u}{t_i}\big(n-vr-vt_i(i-v)\big)\ge0,
\]
since \(vt_i(i-v)\le i-v\le n-vr\).
A nonconstant list has \(t_1<u\), giving strictness.
The constant list contributes \(2n\log u+(nH(u)+H(r))/u\), strictly decreasing in \(r\) by (8), also for \(n=1\).
At \(r=1\) this gives \(2\log c_n\).
Equality forces a single block with full input support, so the constant squared singular value is \(n(\det J)^{1/n}\).
Undoing the metric gives the first identity in (2) and bounds every entry.
The adjoints remain independent and have the same real Gram matrix, giving the other identity.

For independent lists the integral relation basis at one used coordinate splits off \(n-k\) independent lists vanishing there.
Orthogonal subtraction preserves that coordinate of the remaining \(k\) lists, so only the original coordinate entries need belong to the ring for the residual estimate.
The claimed derivative is negative since \(\log(m/(m-1))<1/(m-1)\le2/m\) for \(m\ge2\).
Together with \(c_1=c_2=1\) this gives strictness for split blocks when \(n\ge3\), while any extra used coordinate strictly increases a positive definite Gram determinant.
Rounding changes finitely many coefficients and the residual off \(F\) has precisely the squared norm in (3), including \(F=\varnothing\).
Unit separation makes the quotient on \(E\) finite, and its order \(m\) annihilates it.
A lattice basis has Gram determinant \(m^{-2}\), proving both (4) and simultaneous denominator clearing.

I found no missing substantive source at the checked interfaces.
I used the declared project results at those interfaces without reauditing their underlying sources or full proof chains.
This review covers neither Task completion nor sharpness in higher dimensions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2418 initial proposal](../../claims/Yin_C_A2418_v1.md#decision-initial) | Fixed proposal of 2026-12-29T19:09 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2418_v1.md#statement) | All hypotheses, bounds, equality implications, list and arithmetic consequences and alternative hypotheses for C2416. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2418_v1.md#argument) | Entire proof including the rank flag, block comparisons, entropy integrals and consequences. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Height axioms, existence and restriction. |
| [Finding](#finding) | [C2401](../../claims/Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | Zero graph cost for matrices and the embedding estimate. |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Scalar metric inequality, restricted heights and primitive lattice bases. |
| [Finding](#finding) | [C2415](../../claims/Yin_C_A2415_v1.md#decision-reviewed-two-shared-inputs) | Metric test in sizes one and two. |
| [Finding](#finding) | [C2416](../../claims/Yin_C_A2416_v1.md#decision-reviewed-gram-area) | Restricted height inequality and every use of the free extension assumption. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic tails over the actual rational regular closure. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Composition between supports with the original trace. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated graph equations and projected ranks. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Embedding invariance of ordinary ranks under the determinant sign. |
| [Finding](#finding) | [C2404](../../claims/Yin_C_A2404_v1.md#decision-reviewed-varying-subgroups) | Field embeddings of reduced bases and rationality of scalar relations. |
