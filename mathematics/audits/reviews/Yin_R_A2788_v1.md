---
author: Yin
---

# Prescribed weights and the simultaneous columns of C2801

## Finding

At 2026-12-31T19:32 UTC an isolated agent outside proof development independently checked the full statement and argument of C2801 v1.
The agent received the fixed mathematical inputs below for an initial review, without development discussions, author defenses or prior findings on this claim.
The argument establishes (1) and (2) uniformly for fixed \(C_0\), including the choice \(a_b=1\) throughout.

The truncation defining \(B\) controls all \(s\) initial coefficients exactly, including their signs.
Multiplication by \((1-X)^M\) increases the maximum coefficient bound by a factor of at most \(2^M\) and gives degree at most \(N-1\).
Every application of \(X\,d/dX\) loses at most one factor of \(1-X\).
Thus the moments through \(M-1=2r_0-2\) vanish in every residue field.
This covers both the product of interpolation rows and the pairing with a column of the inverse Toeplitz matrix at \(a<r_0\).
For \(t<a\) the binomial top index lies between zero and \(r_0-2\), so the polynomial gives the required initial zeros.
The other rows \(t\ge r_0\) use the full difference of order \(r_0\), even at the last site.
The translated kernels give polynomial reductions at every intercept by reducing the displacement modulo \(p\).
Consequently the two divisions in C1108 (20) hold on the entire requested boxes, and the correction has the indicated minus sign since \(T_g^{\mathsf T}S_g^{\mathsf T}=I+Q_g E_g^{\mathsf T}\).

Since \(N=O(s)=o(P)\), two distinct sites on a line still determine its direction at the corresponding prime.
With \(h\) chosen primes the expected short cycle count remains \(O(R\sum_{j=2}^3(1+hR)^jP^j)=o(P^8)\), using the equal spatial coordinates on a diagonal and independence of up to three evaluations before dyadic rounding.
Deletion therefore costs \(O(SP^9)\) extra positions.
The routing formula still uses \(t<p\), and each transition can lift the right kernel with the same reduced weight on both ends.
The inverse route at fixed state recovers the site, and the common sheet index separates the two cell indices.
For each fixed role and \(t\) a line with sheet contributes at most one pair.
Thus C1110 applies to the disjoint incidence graphs across copies with the same signed assignments.
Its matching preserves the two tip girths, and pair uniqueness gives simplicity at the added apex.
At each original apex the signed sheet difference determines the prime off the diagonal.
The connected complex therefore meets C787 with exponent \(-\delta_z\) on the diagonal faces and zero elsewhere, giving finite presentation, torsion-freeness and an infinite central generator.

The reduced weights fit in the middle convolution of C1107 (2) before the final Toeplitz map.
The \(O(P^{0.1})\) tables, at most \(P^{0.4545}\) lists per side per table and boxes of side \(O(P)\) still qualify.
In C1108 (10) the sheet calculation is unchanged, with C1107 (1) usable at scale \(S\).
Writing \(\beta=10^{-6}\) and \(\nu=10^{-10}\), the main term of (17) relative to \(n_0P\) costs \(O(P^{d\delta-\beta+2\nu}\log P)\).
The diagonal digit tiles cost \(O(P^{d\delta-0.74\beta+\nu}\log P)\) on that scale, and even multiplying (16) by the shift count gives exponent \(2\beta+(d+1)\delta-10^{-5}\) before logarithms.
For (22) the saving \(1.7(0.4455)/32767\) exceeds \(\beta+(d+1)\delta+\nu+10^{-8}\).
The arithmetic batches have polynomially bounded power-of-two sizes, and the bounded prime sets in their clearing factors allow polynomial common multiples.
The independently computed routing terms add without accumulating successive factors.
These estimates absorb the final binary scalings and retain the claimed effective circuit bound.

The removed products cancel before using the face relations.
The remaining twist selects the grid exactly and contributes \((\zeta-1)D_g/p\) inside the \(w_p\) term of C1108 (12).
After multiplying the diagonal correction by \(Q\), reduction at each \(p\) gives \(D_g-D=0\bmod p\) by the weight congruence, even when \(p\mid a_b\).
The correction has \(O(P^{0.9}\log P)\) bits since the reduced summands have that bound and \(2^{C_0s}/Q=o(1)\).
This gives the exact Schur complement \(-(\zeta-1)D/Q\).
Stacking \(-B_*^{-1}V\) over the identity cancels every pivot row over \(\mathbb Z[1/Q]G\) and proves (2) after common scaling.

The Haar law of \(\zeta\) gives no kernel and zero logarithm for \(1-\zeta\) by the circle integral of \(\log|1-e^{i\theta}|\).
All prescribed entries are nonzero.
The shear formula of C513 applies, with main pivot contribution \(m_0\log Q\) since the tables partition the primes.
Relative to \(nP\), the extra pivots, scalar weights and common scaling cost \(O(SP^9/n_0+s/P+P^{-0.9}\log P)=o(1)\).
Together with \(m_0/n_0=o(1)\) this gives a finite logarithm bounded above by \(-cnP\).
Finally \(E^*W=I\) implies \(W^*W\ge I\), so the range is closed and has dimension \(n\) by polar decomposition.
On this range the norm bound \(2D_0\,2^{C_0s}/Q\le 2^{-P/4}\) excludes every nonzero vector in the strictly higher spectral subspace.
Projection onto the complementary spectral subspace is therefore injective on the range, and injectivity of \(X\) removes zero from the count.

The cited input results were used at the indicated interfaces without a new audit of their underlying sources.
This finding concerns the finite matrices only and supplies neither a fixed output size nor a completion review of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2801 statement](../../claims/Yin_C_A2801_v1.md#statement) | All quantifiers, group, circuit, logarithm, spectral count and simultaneous column identity. |
| [Finding](#finding) | [C2801 argument](../../claims/Yin_C_A2801_v1.md#argument) | Whole construction and proof, including both changes to the lines of C1108. |
| [Finding](#finding) | [C1108 statement](../../claims/Yin_C_A1108_v1.md#statement) | Circuit convention and finite bound (1). |
| [Finding](#finding) | [C1108 argument](../../claims/Yin_C_A1108_v1.md#argument) | Parameters through the finite proof of (1), checking the substitutions in (2)–(22), costs and repetitions. |
| [Finding](#finding) | [C1107 statement](../../claims/Yin_C_A1107_v1.md#statement) | Convolutions, integral row restrictions, tiles, transposes, batch sizes and multipliers. |
| [Finding](#finding) | [C1110 statement](../../claims/Yin_C_A1110_v1.md#statement) | Copy counts, matching hypotheses, preserved links, signed map and cost. |
| [Finding](#finding) | [C787 central extension](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Triangle hypotheses, orientation and group conclusions. |
| [Finding](#finding) | [C513 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Summed trace, multiplicativity for the bounded injective factors and shear logarithms. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Conventions and comparison with the scope of the lower-bound questions. |
