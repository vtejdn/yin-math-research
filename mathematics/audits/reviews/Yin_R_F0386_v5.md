---
author: Yin
---

# Independent review of the semialgebraic exceptional centers of a positive-factor pulse

<a id="exceptional-curve-whole-proof"></a>
## Finding on the exact free resonance set and the original ordinary comparison

Review performed on 2026-12-01T21:29 UTC for Yin.
The reviewer had inspected the negative-index pulse for a specific odd second factor but did not develop this semialgebraic exception argument or its general real-coefficient formulation.
The fixed v5 and the necessary fixed inputs below were used without working drafts or developer explanations.
For \(\alpha\ge2\) real and any fixed real-coefficient formally selfadjoint \(B\), the exact nonreal first-pulse eigenvalue set is semialgebraic over \(k=\mathbb Q(\alpha,\operatorname{coeff} B)\) and is contained in the zero set of a nonzero polynomial in \(k[a,b]\).
Outside that curve at every prescribed nonreal point the original critical-or-bounded ensemble has the stated all-size probability limit, almost-sure deterministic dyadic subsequence and full almost-sure limsup under each coupling.
The exact set is decidable for real algebraic model and point data; the comparison is sufficient and a free resonance does not establish failure of the original determinant statement.

### Exact kernel identity before taking the projection

The free \(A=\alpha+s_1\) is nonnegative even at \(\alpha=2\).
By cyclic exchange with the selfadjoint \(A^{1/2}B(s)A^{1/2}\), \(P(s)-zI\) is invertible at every nonreal \(z\) and its normalized free logarithm is finite.
The word-chain pencil \(L_z=C_0(z)+\sum C_js_j\) uses only coefficients in \(k\) besides \(z\), with a unit triangular auxiliary pivot at every substitution, including a noncommuting rank-one vacuum pulse.
Thus its kernel identifies in both directions with the physical kernel using the first coordinate and the uniquely determined auxiliary coordinates.
Let \(U\) insert the coefficient-space vector at the Fock vacuum and \(M=U^*L_z^{-1}U\).
A first-color update is exactly \(L_z+t U C_1 U^*\).
If \((I+t C_1 M)a=0\) for \(a\ne0\), then \(L_z^{-1}Ua\ne0\) is killed by that update.
Conversely a nonzero updated kernel vector \(v\) must satisfy \(v=L_z^{-1}Ua\) with \(a=-t C_1U^*v\ne0\), hence \((I+tC_1 M)a=0\).
No inverse of \(C_1\), sign condition on \(B\) beyond selfadjointness, or identification of continuous spectrum with point spectrum is involved.
The determinant equals one at \(t=0\), including the case of absent first-color dependence.

### A finite formula over the actual coefficient field

For \(H_z=\left(\begin{smallmatrix}0&L_z\\L_z^*&0\end{smallmatrix}\right)\), affine Hermitian covariance gives the unique \(G\) with \(-\Im G>0\) solving \((ivI-H_0-\sum H_j G H_j)G=I\) at each \(v>0\).
The fixed pointwise uniqueness and existence result applies without a variance lower bound.
This finite matrix equation splits into real polynomial equations and the positive Hermitian form test into positive leading principal minors, using real and imaginary coordinates.
Writing \(z=a+ib\), the formal \(i\) disappears on realification; the real coefficients remaining are in \(k\).
At \(v=0\) invertibility of \(H_z\) gives norm convergence of \((iv-H_z)^{-1}\) to \(-H_z^{-1}\).
The lower-left block of \(H_z^{-1}\) is \(L_z^{-1}\), which fixes both the sign and ordering of the vacuum limit.
The quantified epsilon-delta condition in v5 uniquely specifies \(M\), since for every positive \(v\) the admissible solution exists and is unique.
Squared Euclidean tolerance and the restricted domain \(b\ne0\) are polynomial conditions over \(k\).
The projection theorem over a real closed field, with the original real coefficients as parameters, eliminates the real matrix entries, \(v\) and the limiting quantifiers without introducing fixed numerical constants from outside \(k\).
Adding the real and imaginary determinant equations and \(b>0\) gives the finite semialgebraic set description in amplitude and center; it does not assert finitely many total centers.
The same reasoning applies to the exact projected center set with an existential real \(t\).

### Dimension, curve and finite fibers

For each real \(t\), the form of \(A_t=\alpha+s_1+tP_\Omega\) agrees with a nonnegative form on the codimension-one vacuum orthogonal complement.
Its negative spectral projection therefore has rank at most one.
Writing \(S=|A_t|^{1/2}\), \(J=I-2{\bf1}_{(-\infty,0)}(A_t)\), cyclic reversal maps an eigenvector at a nonzero eigenvalue of \(A_tB_t\) to a nonzero eigenvector of \(JC\) with \(C=SB_tS=C^*\).
For upper-half-plane eigenvalues \(\lambda,\mu\), testing the two equations with the \(J\)-form gives \((\bar\lambda-\mu)[v,u]=0\), even when \(\lambda=\mu\).
The span of eigenvectors at distinct upper-half-plane values is totally isotropic and projects injectively onto the negative space of \(J\).
Consequently there is at most one distinct upper-half-plane center at each real amplitude.
Real Fock conjugation gives the lower-half-plane reflection without requiring an oddness involution of \(B\).

A finite cylindrical cell decomposition with the \(t\)-coordinate first cannot have a positive-width sector over \(t\) in the \(a\)- or \(b\)-coordinate for a cell in that graph: it would give at least two distinct centers over a fixed \(t\).
Thus the triple set and its planar projection have dimension at most one, and their reflected union has empty interior.
The same two steps follow directly by applying the injective and then the general part of [Coste, Lemma 3.17, printed p. 56](../../literature/pdf/Cos00--october-2002.pdf#page=57), whose projection statement was checked against that page.
In a real quantifier-free description discard identically zero sign polynomials.
At a point where every remaining polynomial is nonzero, its whole sign pattern persists in an open neighborhood.
No point of the exact set can satisfy that condition.
Multiplication of the finitely many remaining nonzero polynomials yields a nonzero \(D\in k[a,b]\); if the exact set is empty the constant one suffices.
Vanishing identically on a fixed horizontal or vertical line forces the corresponding real linear factor.
A nonzero bivariate polynomial has only finitely many such factors, and along every other fixed line its nonzero one-variable specialization has finitely many zeros.
The original conclusions are stated only at nonreal points.
For real algebraic model parameters and coordinates, standard effective real quantifier elimination on exact algebraic representations decides membership in the exact set rather than just in its algebraic superset.

### Passage to the original laws

The comparison theorem requires independent real Wigner colors with bounded upper laws or symmetric critical upper laws satisfying both its \(CT^{-3}\) tail and conditional relative-disk bounds, with the fixed centered second-moment diagonals.
At nonreal \(z\) every color pulse besides the first preserves the positive first factor, so its selfadjoint sandwich excludes \(z\).
At \(z\) outside the exact set the first pulse is also excluded for every real amplitude.
The fixed-cap genuine matching comparison and stopped restoration then leave at most \(C L^{-4}+o_N(1)\) lower-failure probability at each fixed tolerance, followed by \(L\to\infty\).
Together with the original regularized upper bound this gives marginal probability convergence at all \(N\).
Selecting deterministic dyadic dimensions with summable deviations and using the first Borel--Cantelli lemma gives the stated subsequence under every coupling; the pathwise upper bound on all sizes gives the full almost-sure limsup.
If the first upper law is bounded its pulse exclusion is unnecessary.
Neither a common event for uncountably many centers nor almost-sure convergence along the entire dyadic sequence is used in this general theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Exceptional pulse centers](#exceptional-curve-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Exceptional pulse centers](#exceptional-curve-whole-proof) | [Exact v5 theorem](../../claims/Yin_C_F0380_v5.md#statement) | Coefficient field, exact semialgebraic exceptional set, its algebraic container, line fibers, effective algebraic-data test and ordinary probability conclusions. |
| [Exceptional pulse centers](#exceptional-curve-whole-proof) | [Finite formula](../../claims/Yin_C_F0380_v5.md#argument) | Equivalence in both directions, unit triangular linearization and uniquely selected lower-left vacuum Dyson limit. |
| [Exceptional pulse centers](#exceptional-curve-whole-proof) | [Dimension and original return](../../claims/Yin_C_F0380_v5.md#curve) | Single-point upper fibers, plane projection, finite exceptional lines and application at each prescribed nonreal point. |
| [Exceptional pulse centers](#exceptional-curve-whole-proof) | [Original law and pulse criterion](../../claims/Yin_C_F0380_v3.md#statement) | Critical-or-bounded upper tails, unrestricted second-moment diagonals, allowed coupling and deterministic dyadic subsequence. |
| [Exceptional pulse centers](#exceptional-curve-whole-proof) | [Genuine stopped recovery](../../claims/Yin_C_F0380_v3.md#return) | Fixed cap, degree bound, original conditional values, limit order and marginal lower-deviation transfer. |
| [Exceptional pulse centers](#exceptional-curve-whole-proof) | [Negative index](../../claims/Yin_C_F0380_v2.md#argument) | Indefinite selfadjoint product and distinct upper-half-plane eigenvectors. |
| [Exceptional pulse centers](#exceptional-curve-whole-proof) | [Word-chain pivot](../../ledger/Yin_L_F0058_v2.md#exact-linearization) | Real coefficient-field operations and exact finite and Fock physical kernels. |
| [Exceptional pulse centers](#exceptional-curve-whole-proof) | [Dyson physical solution](../../claims/Yin_C_F0119_v1.md#resolvent-existence-and-pointwise-uniqueness) | Strict negative imaginary part, existence and uniqueness at every positive imaginary argument. |
| [Exceptional pulse centers](#exceptional-curve-whole-proof) | [Semialgebraic projection input](../../claims/Yin_C_F0195_v2.md#argument) | Real closed field elimination for polynomial equalities, inequalities and the bounded-domain resolvent limit. |
