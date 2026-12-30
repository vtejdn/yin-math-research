---
author: Yin
---
# Free block replacement and the coupled cyclic modulus

## Finding

On 2026-12-30 at 17:27 UTC an isolated agent for Yin independently checked the entire statement and argument of C2580 v1, including both examples.
The reviewer took no part in developing the proof and received the fixed mathematical inputs listed below without prior findings or development dialogue.
I found no gap in (A), (2) or their stated consequences.

For (B) the regularized lower Gram and the Schur complement both decrease to the claimed limits.
On the common bounded spectral interval, cutting the logarithm off below gives continuous upper bounds whose traces converge by strong convergence.
Removing the cutoff gives the matching upper limit even at minus infinity, while operator monotonicity gives the lower bound.
The unaffected term is common to both couplings and never equals plus infinity, so its possible value minus infinity causes no cancellation.
The kernel projection belongs to the algebra of the second factor and its joint moments follow by bounded strong approximation.
Thus the rectangular comparison of C2471 applies to the two middle Grams with base amplified to size \(2k\).
At mass \(k\) the product gives the entire row logarithm, including zero padding for deficient rank, and the cost is exactly \(k\log 2\).
For the sharp example the relative unitary is Haar in the free coupling and the identity in the coincident coupling.

After conjugation, each \(v_i^{-1}Hv_i\) lies at height zero regardless of the height of \(v_i\).
Distinctness makes every interior separator nontrivial in the free factor, even if an end representative is the identity.
Amalgam normal form therefore gives freeness over the cyclic algebra and preserves the embedding upon enlarging \(H\).
The diagonal characters kill both associated cyclic subgroups in each HNN relation and agree on the free list in the amalgam.
Consequently each replacement preserves the separate law over the base, and only the copies still awaiting replacement need to remain free from the rest.
This accounts for \(n-1\) costs, including zero when \(n=1\).

Every character matrix preserves the splitting by \(S^2\).
On \(\ker S\) the fresh bit inputs give \(PC_rP=-fP\), so the compression to the antisymmetric pairs in \(\ker K\) gives \(f\).
The other two pivots after a column exchange contribute twice the logarithm of \(fK_0\), which is nonnegative.
On the range of \(S^2\) the lower pivot \(fS\) subtracts \(fS\otimes(I-J)\), leaving the required minus sign on the bit coordinates of the off-diagonal block.
The factors \(2f\) and the positive integer row multipliers have nonnegative logarithms.
These calculations also cover \(S=0\) or an empty complementary space by omitting the empty summand.

On the sign spaces \(iLS\) is a symmetry anticommuting with \(L\) and \(S\).
Its negative space has dimension \(d/2\) and compresses both to zero.
The other space gives two triangular pivots \(t^{-1}-a\) of logarithm zero by infinite order of \(ta\).
In the remaining equations the shift commutes with the coefficients, so eliminating the second variable gives \(\bar A+\bar D\).
At this point the equations still separate the outer conjugators from the middle bit.
The first address conjugators survive and the middle projection compresses to \(1/2\), whereas the other bit conjugators compress to zero.
Eliminating the intermediate variables therefore gives precisely the specialization of C2570 at scale zero.
Its uniform lower bound incurs \(d c_0/2\) loss before selfadjoint doubling.
The replacement inequality now gives \(\ell(B)\ge -d c_0-(n-1)k\log 2\).
Thus \((q_0\otimes I_k) B\) is a unit in the logarithmic ring of the height kernel.
C513 applies to the cleared polynomial and to \(q\) separately, giving the loss \(k(\ell(q)-\ell(q_0))\).
Since \(d\le n\), the lower bound per copy is uniform when the logarithmic difference divided by \(n\) stays bounded.

For both Walsh examples the diagonal mean follows from \(16g^{r+1}/(16|g|)=|g|^r\) almost everywhere.
The off-diagonal labels miss the identity by reduction modulo four or free reduction.
Multiplication by \(xQ_x\) leaves constant term \(-\rho S f\) in the numerator, and the denominator bounds give the stated \(4k\log(64/12)\) cost.
For each remaining Walsh column \(h\) the two auxiliary rows together contribute \(32g^{r+1}VhQ_x^{-1}h^*V^*\), with the displayed order valid for noncommuting letters.
All auxiliary pivots have nonnegative logarithms, and for fixed \(r\) the number and coefficients of the terms are bounded independently of the initial scale.
Thus the integral realizations are injective and the bound also holds with zero omitted.
The unrestricted shifts in C2572 can cancel a sign summand in the original example, which is compatible with the bound for this specific integral substitution.
This review checks the direct inputs at their uses and gives no independent audit of their underlying proof chains or completion finding for A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2580 statement](../../claims/Yin_C_A2580_v1.md#statement) | All hypotheses, quantifiers, bounds, sharpness and consequences. |
| [Finding](#finding) | [C2580 argument](../../claims/Yin_C_A2580_v1.md#argument) | Whole argument through both integral realizations and its limits. |
| [Finding](#finding) | [C2471 comparison](../../claims/Yin_C_A2471_v1.md#leading-logarithms-and-metrics) | Two factors, fixed separate laws with the base and entropy cost. |
| [Finding](#finding) | [C2471 rectangles](../../claims/Yin_C_A2471_v1.md#ranks-and-group-coefficients) | Middle Grams and trace mass. |
| [Finding](#finding) | [C513 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Units, elimination, subgroup laws and the height inequality. |
| [Finding](#finding) | [C377 normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam embeddings, torsion and reduced words. |
| [Finding](#finding) | [C2571 groups](../../claims/Yin_C_A2571_v1.md#making-all-bit-inputs-conjugates-of-one-letter) | Stable letters, cyclic identifications and scale labels. |
| [Finding](#finding) | [C2571 interval](../../claims/Yin_C_A2571_v1.md#one-interval-system) | Equations (5) and (6), shift and direct factors. |
| [Finding](#finding) | [C2571 diagonal](../../claims/Yin_C_A2571_v1.md#one-scalar-on-the-diagonal) | Last HNN relation, bit rows and the integral part of (8). |
| [Finding](#finding) | [C2571 embedding](../../claims/Yin_C_A2571_v1.md#finite-presentation) | Inclusion into the final group. |
| [Finding](#finding) | [C2574 letter equations](../../claims/Yin_C_A2574_v1.md#statement) | Separate copied inputs and outputs before compression. |
| [Finding](#finding) | [C2570 specialization](../../claims/Yin_C_A2570_v1.md#the-different-value-that-bounds-the-actual-determinant) | Bit assignments, address inverse and uniform lower bound after (5). |
| [Finding](#finding) | [C2572 line](../../claims/Yin_C_A2572_v1.md#the-line-and-its-feedback) | Circle integral and positivity of the denominator. |
| [Finding](#finding) | [C2572 infimum](../../claims/Yin_C_A2572_v1.md#a-test-for-several-coupled-coordinates) | Scope of unrestricted substitutions in (3). |
| [Finding](#finding) | [C2572 coupled example](../../claims/Yin_C_A2572_v1.md#a-coupled-example-at-both-signs) | Original Walsh matrix, singular shifts and integral pivots. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zeros and the restricted scope of the obstruction. |
