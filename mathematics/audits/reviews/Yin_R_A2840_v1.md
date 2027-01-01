---
author: Yin
---

# Independent review of the finite tree construction for polynomial matrices

## Finding

At 2027-01-01T00:13 UTC an isolated agent for Yin reviewed the entire statement and argument of [C2851 v1](../../claims/Yin_C_A2851_v1.md#statement).
The agent took no part in development and received the fixed mathematics and the inputs identified below, without prior findings, development discussion or author defenses.
I find both conclusions valid with the stated dependence of the exponent on the matrix.

For each fixed letter the child coordinates used at distinct vertices are disjoint, giving the asserted contraction.
Ordering words by length places all edges strictly above the diagonal.
Each coordinate has a bounded inverse by finite triangular elimination, so a vector in the global kernel vanishes in every coordinate.
The eliminating shears have determinant one since changing sign on one of the two summands conjugates each shear to its inverse.
Thus only the old root contributes to the summed logarithm.
The normalized average divides its old normalized value by \(b_r\), since the new dimension is \(n_rb_r\).
In fact \(b_r\le(3/2)3^{r/64}\le 2N_r^{1/32}\).
The weights are summable, and after weighting the negative logarithm contributes at least a fixed positive multiple of \(N_r^{3/32}\) per block.
The uniform norm bound controls the positive part, so the integral is well defined and equals \(-\infty\).

For the rectangular test, the induction starts with \(W_0=\ker T_*\).
The inclusion \(S_{-1}\subseteq S_0\) propagates by inverse images and sums, giving stabilization and \(W=T_*^{-1}(S)\).
At a processed child only its free coordinate can enter the parent equation.
Indeed, after the child pivot rows have only pivot columns, subtracting those rows at the parent removes precisely the complementary columns and leaves the original coefficient on the free subspace.
At the next vertex the combined free map has range \(S_{j-1}\).
Its kernel becomes zero columns because the free variables enter only this equation.
On the orthogonal complement the map is an isomorphism onto \(S_{j-1}\), so subtracting the preimage of \(P_{S_{j-1}}T_*x_v\) there leaves the parent equation unchanged.
The residual kernel is exactly \(W_j\).
Unused orthogonal output directions give zero rows, and empty pivots require no inverse.

At the stabilized root the same subtraction uses \(Z_r\).
The projection kills the entire \(W\)-part by \(T_*W,T_iW\subseteq S\).
On \(W^\perp\) the projected constant term is injective by the inverse image identity.
If \(W^\perp\ne0\), take a fixed left inverse \(L\) of that constant term.
After interchanging factors the substitution is \(Y_i=-LP_{S^\perp}T_i|_{W^\perp}\).
Hence (3) is bounded below by \(N_r^{-C_Y}/\|L\|\) eventually, including at every angle.
If \(W=E\), only scalar pivots can contribute positive singular values after elimination.

The scalar decompositions stabilize and the parent shears combine at most three terms on disjoint families of children.
Thus the product of the bounds per height grows at most exponentially in \(l_r+1\), hence polynomially in \(N_r\).
For invertible changes \(U,V\), rank is preserved and \(s_k(UTV)\le\|U\|\|V\|s_k(T)\) by rank approximation, also for rectangular matrices.
This transfers the lower bound at the last positive index without treating a zero singular value as invertible.
The tail is bounded by a constant times \(\dim E\sum_r N_r^{-1/8+\alpha C_4}\), finite in the indicated range.
In an early block of generic rank \(d>0\), a nonzero maximal minor has modulus at most \(\|T\|^{d-1}s_d(T)\) almost everywhere by exterior powers.
Finite vanishing orders permit a common smaller positive exponent across the finitely many blocks, and identically zero blocks contribute zero.
The unit triangular auxiliary system for monomials has uniformly bounded inverse by a finite expansion.
The two invertible changes to the original rectangular matrix plus an identity preserve the same moment bound off zero, and the identity contributes only its fixed size.

The final observation on denominators also follows from the root construction, though the argument leaves this implication implicit.
If one positive integer \(q\) cleared every Fourier denominator, the scalar Schur complement \(Q_z(x)\) of C2850 would have Laurent coefficients in \(q^{-s}\mathbb Z\) in the two circle variables, since each path uses at most \(s\) transitions before returning to the input.
Collecting equal group elements preserves this bound.
The mean logarithm of its modulus is at least \(-s\log q\) by taking the leading coefficient successively in the two variables.
Indeed, after removing monomial factors each monic linear factor with nonzero root \(a\) has mean logarithm \(\log^+|a|\), by the logarithm series off the unit circle and the factorization of \(1-w^2\) on it.
Exceptional zeros of a nonzero leading coefficient have measure zero.
Since \(s=O(\log N_r)\), this contradicts the root mean at most \(-n_rN_r^{1/4}\).
The block sizes themselves grow at least as fast as \(b_r\).

I checked the interfaces to the specified sections of C2850, taking its earlier construction and bounded determinant multiplicativity in finite von Neumann algebras as supplied inputs.
All uses of multiplicativity here concern bounded invertible elements in individual finite tracial coordinates.
I did not re-audit the earlier construction or the cited external source, so source verification stops at those interfaces.
The result concerns polynomials without adjoints and a pencil with operator coefficients.
It supplies no integral group-ring matrix resolving the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2851 statement](../../claims/Yin_C_A2851_v1.md#statement) | Both conclusions, quantifiers, traces and coefficient restrictions. |
| [Finding](#finding) | [C2851 argument](../../claims/Yin_C_A2851_v1.md#argument) | Entire tree construction, elimination, singular values, weights, divergence and linearization. |
| [Finding](#finding) | [C2850 statement](../../claims/Yin_C_A2850_v1.md#statement) | Tuple, group elements, coefficients and trace conventions. |
| [Finding](#finding) | [C2850 closing computation](../../claims/Yin_C_A2850_v1.md#closing-the-computation) | Root block, transition product, sizes, normalized logarithm and choice of parameters. |
| [Finding](#finding) | [C2850 inverse moments](../../claims/Yin_C_A2850_v1.md#inverse-moments-at-finite-substitutions) | Eventual uniform inverse norm for each fixed ordinary tuple and level count. |
| [Finding](#finding) | [C2850 polynomial matrices](../../claims/Yin_C_A2850_v1.md#polynomial-matrices-with-invertible-constant-term) | Unit triangular auxiliary equations and their applicability to rectangular tests. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. |
