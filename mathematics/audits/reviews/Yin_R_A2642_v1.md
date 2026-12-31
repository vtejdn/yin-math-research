---
author: Yin
---
# A disappearing kernel and the logarithmic estimates in C2660 v1

## Finding

On 2026-12-31T03:17 UTC an isolated agent for Yin independently checked the entire statement and argument of C2660 v1.
The reviewer had no role in developing the proof and received the fixed mathematics, the direct inputs below, the A0006 v2 contract and the applicable rules without prior findings or development discussion.
The conditional conclusion holds, including the uniformity in (2) and the upper bound (3) at the limit.

The Gram measures have the same total mass, the number of input columns, and common compact support since the word matrix is fixed.
Eventual equality of each moment gives weak convergence, so \(\limsup_i\theta_i\le \nu_{G_\infty}(X)=0\) by the closed-set inequality at zero.
This justifies discarding finitely many indices of the positive subsequence before choosing the distances.
In C248 v2 (8) the common kernel of \(X,V\) thus has dimension zero.
In (9) the two eliminations compare \(S,x\) with \(P,1\), giving the scalar contraction with the original nullity.
Its self-adjointness gives precisely the squares in C429 (1).
The fresh conjugate makes the two kernels free with common trace below \(1/2\), so their intersection vanishes.
The range projection of the two-entry column has first compression \(f\), and its range in the first coordinate alone has dimension \(\nu(x')\).
This yields the masses at zero and one, including both zero masses at the limit.

For each fixed allowed \(\gamma\), C2179 supplies \(Y\) at \(p=2\) before the final interval construction, with identity augmentation, injectivity, the stated lower tail and the required finite subgroups of \(Q_2\).
Shifting \(b'\) back to site zero recovers the second generator of \(V(Q_2)\).
On a word of length \(d\), once \(N_i>2d\) the two sets of lamp sites are disjoint, giving exactly the two independent cyclic coordinates in the first limiting lamp.
Free product normal forms and tests at finitely many sites give convergence in the other factor.
The tree actions place finite subgroups in the indicated factors, and finite-order elements project trivially to the shifts.
Each coordinate of such an element has order dividing two at the stages and equals the identity at the limit.
Testing both \(w\) and \(w^2\) for the finitely many words in each ball excludes late nontrivial involutions there.
The Gaussian congruence \(z-\bar z\in 2\mathbb Z[i]\) gives both tests of C2652, with Hermitian symmetry imposed before substitution.
Fixed finite collections of moments involve only finitely many word tests.

For distance \(j\) the second lamp is at \(j-N_i\), so the linearization in C2179 (4) has Schur complement \(Y\) at \(N_i\) and the identity elsewhere.
Its triangular auxiliary equations preserve injectivity and the graph lift preserves at least the input norm.
The lamp trace gives independent weights and the shift trace gives the expected diagonal trace at the origin.
Almost surely all runs of ones are finite.
An interior boundary kills both adjacent columns, while two zero boundaries give the final relation \(\zeta=v^j b'v^{-j}\xi\) and the test \(M_j\xi=0\), also for \(j=0\).
The last row suffices at the limit.

For \(N=N_i\), the lift of a final vector \(h\) has squared norm \(2(N+1)\|h\|^2\), since every transport is unitary.
The normalized lift of the small spectral space of \(M_N\) therefore contributes \(b_{M_N}(s)/(N+1)\) to the diagonal trace at each of its vertices.
The interval projections are given by finite patterns of the site weights and these translated lifts.
Their inputs are disjoint and even at a shared zero edge the two boundary outputs occupy separate slots.
Summing the \(N+1\) possible positions, each with probability \(\theta_i^{N+2}\), gives (6) by C448 (4) and the graph bound.
No distance-dependent threshold enters.

Eliminating the copies of \(S\) in evaluation order leaves a triangular system with diagonal copies of \(A\).
Thus the auxiliary block is an affiliated unit and the bounded Schur complement is precisely \(Z\).
C448 (5) transfers injectivity and the lower count to \(J\) without a bounded inverse assumption.
Only the markings depend on the distances.
Passing to \(J^*J\) replaces \(t\) by \(t/2\) in the lower tail, so \(a=2^{1-\gamma}a_0\) works above a common threshold.
Each retained coefficient is positive, which suffices for divergence by layer integration.

At the limit all inverses in (7) exist as affiliated operators.
Multiplication using \(S-P=V^*V\) gives the first two identities, and inverting \(f=xA^{-1}x\) and \(1-f=xA^{-1}(x')^2x^{-1}\) gives the stated formulas in their indicated order.
After subtracting the contributions of the auxiliary residuals, applying \((1-f)^{-1}f^{-1}\) to the two unshifted slots of the last row recovers the original input.
Back substitution then recovers every auxiliary input.
Hence \(RJ=I\) in the affiliated ring and after (7) each unbounded factor can be written as a single copy of \(P^{-1}\) between bounded factors.

The spectral projection of \(P\) on \((0,s^2]\) has trace \(b_{X_\infty}(s)\) by the trace-preserving subgroup inclusions.
For each occurrence the excluded component of the truncated suffix applied to \(J\xi\) defines a bounded map into that projection.
Polar decomposition bounds its kernel codimension by this trace, and the costs add as upper bounds even for repeated copies.
On the intersection, induction from the right in each product places each input in the domain of the actual inverse and preserves its value.
The affiliated closure agrees there, so \(R_sJ\xi=\xi\).
Each truncated inverse costs at most \(s^{-2}\) in norm, giving \(\|J\xi\|\ge C^{-1}s^{2q}\|\xi\|\) for \(0<s\le1\).
On the spectral subspace in (3) the upper bound is half this, so its dimension is at most the lost codimension.
Substituting \(s=(u/c)^{1/(4q)}\) transfers a gap or a power bound and changes logarithmic scale by an affine map of positive slope.
The remaining bounded range of logarithmic scales costs finite mass.

The direct mathematical inputs and their cited locations suffice for these uses.
I did not re-audit their transitive sources or check the original literature independently.
The argument assumes (1) and gives no torsion-free divergence or completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2660 v1 statement](../../claims/Yin_C_A2660_v1.md#statement) | All hypotheses, quantifiers, conclusions and implications of (1)–(3). |
| [Finding](#finding) | [C2660 v1 argument](../../claims/Yin_C_A2660_v1.md#argument) | Whole proof, including both spectral comparisons and uniformity. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Equations (8)–(9) for the augmented Gram matrix and scalar nullity. |
| [Finding](#finding) | [C429 v1](../../claims/Yin_C_A0429_v1.md#halving-an-unknown-nullity) | Equation (1), injectivity and both endpoint masses. |
| [Finding](#finding) | [C2179 v1 input](../../claims/Yin_C_A2179_v1.md#supplying-the-inputs-uniformly-in-the-prime) | The augmented injective input at prime two and its lower tail. |
| [Finding](#finding) | [C2179 v1 intervals](../../claims/Yin_C_A2179_v1.md#an-input-at-one-distance) | Group construction, pencil and equations (4)–(6) with the substituted lamp law. |
| [Finding](#finding) | [C448 v1](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Equations (4)–(5) for subspaces and affiliated graph lifts. |
| [Finding](#finding) | [C2652 v1](../../claims/Yin_C_A2652_v1.md#statement) | Condition 3 implies both formal Gaussian tests. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace and omitted-zero convention and scope of the conditional result. |
