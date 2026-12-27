---
author: Yin
---

# A change of rank in the common mean and the shorter border

## Finding

On 2026-12-27T19:18 UTC an isolated agent for Yin independently checked the complete statement and argument of [the one-rank example](../../claims/Yin_C_F0804_v1.md#statement), fixed at the [candidate decision](../../claims/Yin_C_F0804_v1.md#decision-mean-rank-candidate).
The reviewer took no part in development and received the fixed candidate, its specified dependencies and the relevant Task scope.
The reviewer consulted the linked definitions of the arrays, physical coordinates and matching equations without access to the development discussion, an author defense or prior review findings.

**Verdict.** The proof establishes the claim at its stated scope.
The original full first matching fails for \(X=W_1\) at either chain length with probability tending to one.
The spectral conclusion holds for \(X=W_1-W_2\) at either length and for \(X=W_1,\ Z=0\) through all dimensions almost surely under the respective hypotheses.
No repair is required for these assertions.
For \(X=W_1,\ Z=W_3-W_4\) the spectral question remains outside this finding.

### The two realizations

The four normalized difference directions are orthonormal in the Fock model.
The stacked creation part has norm \(2\|v\|\) on a vector \(v\), and the stacked annihilation part has norm at most \(\|v\|\).
Restoring the factor \(\sqrt2\) gives \(\Gamma(s)^*\Gamma(s)\ge 2I\).
The Schur complement of \(I_4\) in \(A\) is \(-\Gamma^*\Gamma\), giving the free inverse and the finite kernel \(E_0\ker\Gamma\).
For every pair of choices, triangularity gives a bounded inverse of \(Q(s)\) and preserves the right nullity of \(A(W)\) at each finite tuple.
In particular \(Q(0)\) is singular.

The sum of coefficients five and six isolates twice the \(Y\) unit.
Removing its multiples from coefficients nine through twenty-five recovers all first row and column units.
The column units give the whole image on any input space meeting the set of vectors with nonzero first coordinate.
For a nonzero subspace of the denominator coordinates the row units give a separate first output, and a real scalar substitution with one nonzero difference maps the subspace injectively after projection onto the denominator outputs.
This verifies strict expansion over the level field.
A two-sided stabilizer of the units acts by inverse scalars, so equivalence to a constant tuple would force equal drifts at two distinct generic levels.
Thus (B) has one strict summand.

On the displayed denominator flag the diagonal sums vanish, also on any refinement.
The total sum is zero for the difference and has exactly the single \(E_0\) insertion for the single letter.
One can also normalize all coefficients by the inverse of the invertible scalar substitution on the left.
The normalized sum lowers the displayed flag, which every normalized coefficient preserves.
On any simple subquotient the induced flag has just one nonzero jump, so the sum acts there by zero as well.
Hence a change of strict flag cannot recover the missing rank.
The common law has \(np_n=(7/64)\log n\to\infty\), entries bounded by \(O((np_n)^{-1/2})\) and zero diagonals, giving the centered theorem for the difference without changing the sample.

### Probability of the simultaneous kernel event

With \(q'=2p_n(1-p_n)\), the shared edge of two sites contributes exactly the factor \((1-q')^{-4}\) in the isolation ratio.
Thus the variance divided by the squared mean is \(O(u^{-1}+q')\), with mean asymptotic to \(u=n^{1/8}\).
An incidence in the first letter at an isolated site requires two successes in its pair, giving conditional probability \(p_n^2/(1-q')\).
The resulting error \(O(unp_n^2)\) and the variance bound are dyadically summable.

After deleting the isolated coordinates of a binary kernel vector, each remaining support vertex contributes at least one incidence.
For a fixed support the exterior parity constraints use disjoint edge sets and leave internal edges independent.
For \(s\le n^{1/4}\) the error in replacing \(4(n-s)\log r_s\) by \(s\log(u/n)\) is \(O(s^2\log^2 n/n)=o(1)\) uniformly.
Dividing the even terms of the binomial generating function by the mass at zero gives the stated hyperbolic cosine bound.
At \(t^2=n/(s\log^2 n)\) the exterior contribution to the conditional log moment is \(O(ns^2(q')^2t^2)=O(s)\), and the internal contribution is \(O(s^2q't^2)=O(s/\log n)\) with both endpoints counted.
Multiplying \(e^{O(s)}t^{-s}\) by the parity probability and \(\binom ns\) gives a geometric majorant with ratio \(O(n^{-3/8}\log n)\).

In the next range \(0.9\cdot7/8>0.77>3/4\), so the singleton probability beats the support count even with \(s/n=O(1/\log n)\).
For \(\epsilon/q'<s\le\eta n\) the fixed gap of \(r_s\) from one beats the entropy of the supports as \(\eta\downarrow0\).
For \(s>\eta n\) the unexposed cut supplies independent counts at all vertices outside the chosen half, including vertices still in the support.
Even after the union the bound is \(2^n(1/2+o(1))^{2n}\).
These errors are dyadically summable.
An odd minor of order \(n-|K|\) gives the real lower rank bound, and the zero columns on \(K\) give the reverse bound.
No independence across sizes enters this argument.

### The original first equations

For a singleton in \(K\), the two opposite coordinate columns in (4) have stacked norm \(\sqrt2\) and zero exterior image.
The simultaneous ordinary test therefore omits all of \(K\) even though \(K\) is random.
Off \(K\), \(XE=-v\mathbf1^{\mathsf T}/\sqrt n\) row by row when \(X=W_1\) on (20).

Triangular substitution gives the displayed basis \(L\) of the left kernel and puts the right kernel entirely on the first channel over \(K\).
The [unprojected middle slots](../../claims/Yin_C_F0659_v1.md#slots) permit arbitrary ordinary middle forces after undoing the channel changes, and an extra last source supported there is orthogonal to the right kernel.
For a unit force in slot six of the denominator at one nonreserved ordinary site, the output solution tends to zero at infinity.
Consequently the [bordered equations](../../claims/Yin_C_F0621_v1.md#border) give \(r=Lt\) with \(\mathbf1^{\mathsf T}t\) tending to
\[
 -\frac{v}{\sqrt n}\mathbf1^{\mathsf T}(L^*L)^{-1}\mathbf1\ne0 .
\]
This tests a nonzero rational functional before the invertible changes.
A full Gaussian probe therefore gives a nonzero sum almost surely at almost every regular level by integration.

The [common equation](../../claims/Yin_C_F0636_v1.md#statement) \(\alpha_xGf=0\) identifies \(\beta_x\delta\) with the full variation applied to the solution.
Every first axis avoids \(K\), so the first two blocks of \(\dot Q^*r\) vanish and the first equation has zero border term by transversality.
Thus \(r'_1=E_0Et'\) and \(r'_2=-XEt'\).
The [full extraction](../../claims/Yin_C_F0643_v1.md#matching) in \(R_hG\beta_x=0\) forces the latter to vanish at each ordinary primary center.
This gives \(\mathbf1^{\mathsf T}t'=0\).
The next block of the marked right matching instead requires \(\mathbf1^{\mathsf T}t'=\xi_0\mathbf1^{\mathsf T}t\), since every marked coefficient of \(Y\) is nonzero.
Hence \(\xi_0=0\) at every ordinary nonreserved comparison site, regardless of the transpose equation.

### Changing the shorter border

For \(Z=0\), direct substitution gives \((u,a)\in\ker N_L\) exactly for \(u\in\ker A\) and \(a=XE_0^*u\), while \(\ker N_R^*=\ker A\).
Both outer pencils have bounded free inverses.
The two embedded kernels have the claimed bases, and the change supported on the output has level-independent image of dimension at most \(k=\dim\ker A\).
The maximal-minor rule is measurable and includes the empty basis.
The upper right block after multiplication is \(M_z Z_L-D_L=-F_L U\), the lower left is \(-D_K=-V^*F_R\), and the lower right vanishes since \(D_KZ_L=0\).
The map \(F_L\) is affine on the whole outer input because \(a\) there is a separate coordinate.

The \(W_{16}\) coefficient cancels in \(Y-B_7\).
Its only remaining entries are in \(M_z\), at the \(Y\) and \(B_7\) positions in distinct rows and columns.
Both ranks in (R) are therefore two for the sole nonconstant type.
The signed alternative applies under the [signed array hypotheses](../../claims/Yin_C_F0655_v1.md#statement) independently of (20), including the mean measures and the unit-disk-centered norm conclusions.
For the longer chain, the omitted \(-ZYa\) can be nonzero even on a kernel vector.
For example take \(W_1=W_2\) equal to the two-coordinate swap, \(W_3=\operatorname{diag}(0,1)\) and all remaining letters zero.
Then \(u=E_0e_1\) gives \(a=e_2\) and \(ZYa=e_2\).

**Source scope.** The cited fixed results supply the spectral comparisons and ordinary test at the required hypotheses.
I checked the interfaces and the adapted local arguments, taking the established general comparison theorems as inputs.
I found no missing substantive source for this example.
This review makes no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0804_v1.md#statement) | Both choices of each block, free and finite hypotheses, strict expansion and common ranks. |
| [Finding](#finding) | [Kernel argument](../../claims/Yin_C_F0804_v1.md#argument) | All four support ranges, incidence and isolation bounds, rank transfer and dyadic errors in (20). |
| [Finding](#finding) | [Original matching](../../claims/Yin_C_F0804_v1.md#homogeneous) | Omission, force, first equations and all marked letters for both chain lengths. |
| [Finding](#finding) | [Shorter border](../../claims/Yin_C_F0804_v1.md#shear) | Every finite Hermitian tuple, signed alternative, spectral scope and longer-chain limitation. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose evaluation in tier R2 only. |
| [Finding](#finding) | [Centered comparison](../../claims/Yin_C_F0801_v1.md#statement) | Common law and rank hypotheses (A) and (B), positive conclusion for the difference. |
| [Finding](#finding) | [First matching obstruction](../../claims/Yin_C_F0803_v1.md#obstruction) | Full force test and the homogenized primary and comparison equations. |
| [Finding](#finding) | [Four differences](../../claims/Yin_C_F0740_v1.md#pencil) | Free lower bound, finite kernel and binary support method with the new count checked separately. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Simultaneous test (4) at a singleton with opposite columns. |
| [Finding](#finding) | [Centered rows](../../claims/Yin_C_F0803_v1.md#isolated) | Identity (12) off the random isolated set under (20). |
| [Finding](#finding) | [Smaller border](../../claims/Yin_C_F0660_v1.md#statement) | Identity (1), full physical coefficient in (2), marked rank (R) and signed conclusion (W). |
