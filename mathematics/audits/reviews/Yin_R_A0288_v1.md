---
author: Yin
---

# Independent review of the universal mixed-Schur family and endpoint kernel

Review performed at 2026-12-01T23:30 UTC for Yin.
The target is the complete [Statement](../../claims/Yin_C_A0170_v4.md#statement) and [Argument](../../claims/Yin_C_A0170_v4.md#argument) in the fixed candidate.
The primary reviewer did not participate in this development and read no draft or author development discussion.
Initial findings were formed from the fixed mathematics and its necessary interfaces before reading the candidate assessment.
Earlier v2 representation and rank-interface checks are reused only at their unchanged scopes.

A separately arranged read-only reviewer additionally checked the ordered Schur calculation, Hilbert kernel projection, norm identity, spectral interval, inverse bound and example.
That reviewer treated punctured full rank as an input to the narrower check and found no gap in that scope.
Their initial read inadvertently included the open candidate-assessment metadata before initial findings; no previous mathematical verdict, draft, review record or development discussion was read.
The primary review below covers the entire proof, including punctured full rank, rather than assigning whole-proof coverage to that partial check.
No new native computation is involved.

## Whole punctured-family and endpoint argument

The statement and complete argument are correct for every finite \(n\ge1\), every \(X\in M_n(\mathbb CN)\), and every indicated complex parameter.
The asserted affiliated units off zero, ordered Schur formula, exact endpoint projection, rank identity, spectral trace bound and conditional inverse-norm bound all follow.
The example is in the same actual torsion-free group and has the stated integral rank jump.
No correction or unresolved dependency-applicability issue was found.
The argument does not infer a bounded inverse or remove the unknown rank of X.

### Fixed phases and arbitrary matrix entries

The mod-two representation and graph weight spaces are exactly the accepted v2 construction, with d equal to 168.
One may take the 42 representative phases to be distinct 257th roots.
The K-character multiplies phases by minus one under a and leaves them unchanged under b.
Thus the a corner is a permutation unit and the b corner is zero.

Since s bar is outside K, the sets \(K\bar s x\) and Kx differ for every x.
The representative-phase ratio is a nontrivial 257th root, possibly multiplied by minus one.
It cannot equal one: the root is nontrivial and minus one has order two, which is not an order dividing 257.
Every coefficient of the weighted permutation B(s) is consequently nonzero.
Finite dimension makes B(s) boundedly invertible.
These phases can be fixed independently of n, X and z; no generic choice depending on X is required here.

The kernel of reduction modulo two inside V is the level-six subgroup, by the simultaneous entrywise congruences modulo two and three.
For every original h in this kernel, its finite representation is the identity but its regular twist remains \(\lambda_G(h)\otimes I\).
Therefore each matrix entry of X has zero off-diagonal auxiliary corner.
The original operator has not been replaced by a scalar or by its finite quotient.
The same zero-corner statement holds for c because the graph weight spaces reduce b.
Arbitrary matrix-coordinate mixing in X does not change this entrywise conclusion.

The scalar theorem in C170 v1 only permits edge Laurent additions in its statement.
The present proof does not apply that statement to a general matrix X.
It reuses the explicit row/column and corner calculation and supplies the new zero-corner reason for every entry of X.
C123 already covers arbitrary matrix sizes and the required vertex coefficients.
This is a justified proof-level adaptation.

### Amplification and the punctured full-rank conclusion

The stated block column addition followed by block row addition gives (4), with the signs and every X entry in the displayed positions.
Splitting its entries into the two vertex parts gives precisely (5).
The two corners have size \(2nd\), with triangular diagonal blocks \(A_1,-zS_1\) and \(A_2,-zA_2\), respectively.
All these diagonal blocks are bounded units for any complex \(z\ne0\).
No commutation between the group translations is needed for triangular inversion.

The coefficient z is not the unit-circle bending parameter.
For each fixed nonzero complex z, the latter remains a separate parameter and gives genuine unitary representations of the original amalgam at all unit phases, because it commutes with the common edge action.
Thus C123 applies to every such z, without a restriction on its argument or magnitude.

The regular twist multiplies the original unnormalized rank by \(2d=336\).
Each corner has unnormalized rank \(2nd\).
Consequently the lower bound is \(2d\,\operatorname{rk}_G M_X(z)\ge4nd\), and the row-size upper bound gives \(2n\).
The matrix amplification does not introduce another factor n into the trace multiplier.
The matching, strict-upper classification and computational certificates of v2 or v3 are not needed for this proof.

### Ordered affiliated elimination

Put \(P=pI_n\), \(B=P+zs_1I_n-X\), and \(C=P+za_2I_n\).
The original matrix is \(\left(\begin{smallmatrix}P&-B\\-C&P\end{smallmatrix}\right)\).
The known actual unit P permits the invertible affiliated elementary multipliers
\[
 L=\begin{pmatrix}I&0\\CP^{-1}&I\end{pmatrix},
 \qquad
 R=\begin{pmatrix}I&P^{-1}B\\0&I\end{pmatrix}.
\]
They give \(LM_X(z)R=\operatorname{diag}(P,P-CP^{-1}B)\).

Expanding the second block in this order gives exactly
\[
 X-zs_1I_n-za_2I_n
   +za_2p^{-1}X-z^2a_2p^{-1}s_1I_n.
\]
No factor is commuted across X or \(p^{-1}\).
All products here are products in the finite tracial affiliated matrix algebra.
Rank is invariant under the elementary affiliated units and additive on this block diagonal matrix.
It follows that \(\operatorname{rk}_G M_X(z)=n+\operatorname{rk}_G Q_X(z)\).
For nonzero z, full square rank gives an affiliated inverse of Q.
At zero the polynomial evaluation is X; the argument never assumes X invertible.

Only the actual affiliated invertibility of p is required.
Neither a bounded inverse of p nor boundedness of the elementary elimination operators is claimed.
The later Hilbert-space norm calculation is performed on the original bounded M, so it does not apply these unbounded multipliers to arbitrary Hilbert vectors.

### Exact endpoint projection and trace

At zero, the second block equation is \(p(y-x)=0\).
The bounded p is injective because it is an actual affiliated unit, so x equals y.
The first equation then reduces to \(Xy=0\).
The complete Hilbert kernel is therefore exactly the diagonal copy of \(\ker X\).

The map \(Jv=(v,v)/\sqrt2\) is an isometry.
Thus \(JP_XJ^*\) is the orthogonal projection onto that kernel, giving precisely (6), not merely a dimension-equivalent projection.
Its unnormalized trace is \(\operatorname{Tr}(P_X)=\nu\), with no extra factor two or n.
The matrix has 2n columns, so its rank is \(2n-\nu=n+\operatorname{rk}_G X\), proving (3).

The trace-preserving subgroup inclusion carries the spectral kernel projection over N to that over G.
Equivalently, the regular restriction decomposes into N-coset copies with the same operator.
Hence the unknown endpoint dimension is exactly the original dimension over N.
Formula (6) transports P_X but does not independently compute or quantize it.

For \(n=2\), the actual group-ring matrix \(\operatorname{diag}(0,1)\) has rank one and kernel dimension one.
Thus the endpoint rank is three and every nonzero-parameter rank is four.
The group is the same torsion-free congruence double supplied by C121.
No torsion quotient or finite-dimensional rank replaces the original representation in this example.
All displayed ranks are integral.

### The closed spectral interval and inverse norm

For every \(v\in\ker X\), direct multiplication in the bounded original matrix gives
\[
 M_X(z)Jv=-z(s_1v,a_2v)/\sqrt2.
\]
Both translations are unitary, so its norm is exactly \(|z|\|Jv\|\), for all complex z including zero.
There is no \(p^{-1}\) domain issue in this identity.

Let \(r=|z|\), \(E=1_{[0,r]}(|M_X(z)|)\), and \(P=P_{M_X(0)}\).
All are projections or spectral objects in the indicated finite matrix von Neumann algebra.
If \(\operatorname{Tr}(E)<\nu\), the projection dimension inequality gives
\[
 \operatorname{Tr}\bigl(P\wedge(I-E)\bigr)
       \ge \nu-\operatorname{Tr}(E)>0.
\]
A nonzero vector in this intersection is in the transported kernel subspace and has spectral measure for \(|M_X(z)|\) supported in \((r,\infty)\).
Integrating \(t^2-r^2>0\) against its nonzero spectral measure gives a norm strictly greater than r times its norm.
This contradicts the preceding exact identity.
A uniform spectral gap above r is unnecessary.

The closed right endpoint is essential to this particular strict-inequality argument.
No containment \(P\le E\) is asserted.
At z equal to zero the spectral projection is P itself, and the bound is equality.
When \(\nu=0\) the trace lower bound is simply vacuous.

If \(\nu>0\), \(z\ne0\), and the original bounded matrix M has a bounded inverse, any nonzero vector in the range of P gives
\[
 \|w\|\le\|M_X(z)^{-1}\|\|M_X(z)w\|
       =\|M_X(z)^{-1}\||z|\|w\|.
\]
This proves the lower bound \(1/|z|\).
It is a statement about a bounded inverse of M when one exists, not about a bounded inverse of Q or about the norm of an arbitrary unbounded affiliated inverse.
Punctured affiliated invertibility alone supplies no contrary uniform estimate.

### Comparison statements and remaining scope

For a nonzero endpoint kernel the punctured kernel projections are all zero and cannot converge to the nonzero projection (6).
The explicit rank jump already disproves general endpoint rank preservation from punctured invertibility.
It does not refute Atiyah integrality.

The C121 v3 comparison is only the accepted example of a drop in expected graph support with unchanged row nullity.
Its scope does not supply an identification or continuity theorem for the present projections.
The C143 comparison correctly separates actual rational evaluation from formal Laurent invertibility and its pole hypotheses.
No formal Laurent inverse, zero-regular inverse, finite-jet bound or resolvent-pole theorem is applied to this new family.

The corner test gives the same punctured rank for every X because it sees none of X in the off-diagonal auxiliary blocks.
The endpoint formula and norm estimate keep the unknown \(\operatorname{rk}_N X\) and kernel mass explicit.
Consequently this is a valid boundary on the proposed endpoint transfer, not a new solution of the unknown-rank problem.
The three declared dependencies are used at their exact interfaces below, without a new full audit of their unrelated conclusions or source chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole punctured-family and endpoint argument](#whole-punctured-family-and-endpoint-argument) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole punctured-family and endpoint argument](#whole-punctured-family-and-endpoint-argument) | [Statement](../../claims/Yin_C_A0170_v4.md#statement) | Entire all-size and all-X punctured-rank statement, ordered Schur unit, endpoint rank/projection, spectral and inverse bounds, and actual rank-jump example. |
| [Whole punctured-family and endpoint argument](#whole-punctured-family-and-endpoint-argument) | [Argument](../../claims/Yin_C_A0170_v4.md#argument) | Whole fixed phase choice, zero-corner matrix adaptation, trace normalization, affiliated elimination, exact Hilbert kernel, norm and closed-interval arguments, comparisons and limitations. |
| [Whole punctured-family and endpoint argument](#whole-punctured-family-and-endpoint-argument) | [Accepted graph representation](../../claims/Yin_C_A0170_v2.md#decision-reviewed-three-translation-corner) | Exact declared dependency: original group, mod-two graph representation and single-translation blocks only; no matching, classification or new coefficient conclusion imported. |
| [Whole punctured-family and endpoint argument](#whole-punctured-family-and-endpoint-argument) | [Graph representation interface](../../claims/Yin_C_A0170_v2.md#the-exact-fixed-representation) | Unchanged quotient and character construction; fixed 257th-root specialization and B(s) invertibility independently checked for this version. |
| [Whole punctured-family and endpoint argument](#whole-punctured-family-and-endpoint-argument) | [Accepted mixed denominator](../../claims/Yin_C_A0121_v1.md#decision-property-t-bending-test) | Exact declared dependency: actual affiliated unit p in the original group; no bounded-inverse or unknown-closure premise. |
| [Whole punctured-family and endpoint argument](#whole-punctured-family-and-endpoint-argument) | [Original group and unit](../../claims/Yin_C_A0121_v1.md#statement) | Same congruence double, its torsion-free status for the example, and the actual p-unit interface; unrelated property (T) conclusions are not used. |
| [Whole punctured-family and endpoint argument](#whole-punctured-family-and-endpoint-argument) | [Accepted two-corner inequality](../../claims/Yin_C_A0123_v1.md#decision-mixed-denominator-chain-ranks) | Exact declared dependency: normal regular twists, unnormalized trace factor and amplified matrix corner inequality, applied with d=168 and size 2n. |
| [Whole punctured-family and endpoint argument](#whole-punctured-family-and-endpoint-argument) | [Matrix rank interface](../../claims/Yin_C_A0123_v1.md#a-polynomial-with-affiliated-coefficients) | Actual bending family and trace-preserving rank comparison; no endpoint converse or bounded inverse inferred. |
| [Whole punctured-family and endpoint argument](#whole-punctured-family-and-endpoint-argument) | [Earlier corner calculation](../../claims/Yin_C_A0170_v1.md#two-triangular-vertex-corners) | Only row/column operations and the two-corner proof mechanism; the old scalar theorem's edge-Laurent statement is not applied to arbitrary X. |
| [Whole punctured-family and endpoint argument](#whole-punctured-family-and-endpoint-argument) | [Marker comparison](../../claims/Yin_C_A0121_v3.md#consequence-for-continuation) | Comparison only: accepted support-trace degeneration with unchanged row nullity, retaining its own rational-limit and projection-continuity limits. |
| [Whole punctured-family and endpoint argument](#whole-punctured-family-and-endpoint-argument) | [Formal Laurent comparison](../../claims/Yin_C_A0143_v1.md#statement) | Comparison only: distinction between actual evaluation and formal Laurent/pole conditions; no application of its resolvent criterion to Q_X or new full proof audit. |
