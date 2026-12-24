---
author: Yin
---

# A single scalar inverse for a matrix over the regular closure

## Finding

At 2026-12-24T15:19 UTC I independently checked the full [initial proposal](../../claims/Yin_C_A1698_v1.md#decision-initial) dated 2026-12-24T15:17 UTC for Yin.
I worked in a separate agent context with no role in the proof development.
I read the fixed statement and argument, then the mathematical inputs at their invoked scopes, without proposer discussion, defenses or prior findings on this submission.
The statement follows, including the common choice of group, the simultaneous formula for rectangular matrices and the equivalence with the scalar descent test.

### The projection coordinate

For \(K=[J\ \ e]\), the map \(K^*\) includes the first \(n-1\) rows of \(J\) and \(e^*\), which together form a boundedly invertible triangular matrix.
Consequently \(KK^*\) is bounded below by a positive constant, \(K\) is onto and \(I-K^*(KK^*)^{-1}K\) has summed trace \((n+1)-n=1\).
In scalar elimination of a positive matrix bounded below by \(\epsilon I\), the minimum over earlier coordinates at a fixed last vector \(\xi\) is at least \(\epsilon\|\xi\|^2\).
Thus each needed bounded inverse is allowed in \(\mathcal B_\Gamma\), by spectral permanence in the faithful reduced representation.

The first \(n-1\) columns of \(J\) have orthogonal complement with projection \(whw^*\), since \(w^*w=h^{-1}\) and their adjoint has kernel exactly the graph parametrized by \(w\).
The last column has image \(s\) under \(w^*\), so its residual Gram matrix is \(shs\), with another \(I\) contributed by \(e^*\) in \(K^*\).
Also \(s=w^*Jw\) is positive injective since \(J\) and \(w\) are injective.
Hence \(D=shs(I+shs)^{-1}\) is an injective positive contraction.
In the affiliated ring \(D^{-1}-I=s^{-1}h^{-1}s^{-1}\), which gives precisely the left multiplier \(hs\) in (3) without interchanging factors.
For \(n=1\) the same calculation gives \(D=J^2(I+J^2)^{-1}\).

### One system and one inverse

The two equations of C158 v2 (3) impose the initial support condition on the output and the range projection condition on its image.
They remain valid on all affiliated input columns after subgroup inclusion, since relative inverses and their support identities are preserved.
Separate auxiliary variables and row sums therefore give a single system with all outputs forced, even if the hidden variables are nonunique.
Appending an identity equation on a new variable preserves the outputs and ensures positive rank.

With \(m\) enlarged input coordinates, the complementary nullity gives \(r=m-\lceil\nu(T_0)\rceil\).
The [countability and simultaneous realization argument](../../claims/Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) used by C124 v2 covers all finite complex matrices in a countable family.
A positive deficit supplies a nonintegral rank already on a finitely generated subgroup by restriction to the finite supports.
When all deficits vanish one may omit the auxiliary equations.
The two-generator embedding preserves the matrices and their nullities.
For nontrivial \(G\), distinct conjugating powers in C124 v2 (5) leave two free cyclic factors independent of both \(G\) and the copy carrying the auxiliary equations.
If the original rank is \(p/q\), the direct sum of \(q\) copies has rank \(p\).
Feeding zero to the extra copies preserves the desired outputs, so the two cyclic factors in \(G*\mathbb Z\) suffice in the rational case.
For \(G=1\) the constant matrix and \(J=1\) work for every supplementary group.

For the rescaled \(T^*T\), the support has normalized trace \(r/m\).
The [free Schur complement](../../claims/Yin_C_A1694_v1.md#statement) used in C1695 has \(a=(r-1)/m<r/m\) and \(c=1/m\) at the last pivot.
This gives a bounded inverse on the preceding block when present and full scalar support on the last pivot, including \(r=1\) and \(r=m\).
The first \(r\) columns of the group ring unitary are isometric, so \(J\) is a contraction and block elimination gives injectivity.

The range projections of \(TV\) and \(T\) are ordered and both have summed trace \(r\).
Faithfulness gives equality of the closures of their Hilbert space ranges.
No closedness of either image is required.
On affiliated columns, \(TVJ^{-1}(TV)^*\) is this common projection and fixes \(M\), since each standard input has a lift.
Thus the indicated solution has all prescribed outputs.
For the matrix \(P\) selecting the output rows, the term containing \(D^{-1}\) is exactly
\[
               (PVwhs)\,D^{-1}\,(w^*V^*T^*M).
\]
Both factors and the remaining summand have entries in \(\mathcal B_\Gamma\).
The middle coordinate bounds the summed rank by one for every matrix size.
Only \(H\) must work uniformly, while the denominator can depend on the entire chosen matrix.

Conversely \(D\) is an affiliated unit, so every resulting entry belongs to \(D_\Gamma\).
The free-factor inclusion in C124 v2 (6) applies entrywise upon intersection with \(U_G\).
For finitely generated \(G\), C131 identifies the unrestricted existential test with \(R_G\), and \(D_G\subseteq R_G\).
Consequently (2) in size one gives the claimed equivalence, leaving the descent into \(D_G\) itself open.

### Source scope

The six declared inputs supply the interfaces used above.
I found no missing substantive source for the new steps.
I used the established inputs at their stated scopes without a fresh audit of their full proofs or original literature.
This finding concerns the fixed claim alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1698_v1.md#statement) | All denominator properties, rectangular equality, rank bound, simultaneous group choices and scalar descent equivalence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1698_v1.md#argument) | Whole proof of (1)–(3), graph system, rank adjustment, compression, affiliated solution and both inclusions, including the degenerate cases. |
| [Finding](#finding) | [C124 v2](../../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Preservation of graph systems, common complementary nullities, two generators, free subgroups in (5) and inclusion (6). |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted existential finite-rank criterion and equality of the closures for complete deletion. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Relative inverse graphs over affiliated modules and the free-factor descent used in C124 v2. |
| [Finding](#finding) | [C1687](../../claims/Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Lower bound by minimization at each scalar pivot of a boundedly invertible positive matrix. |
| [Finding](#finding) | [C1693](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Group ring unitary using two free generators and freeness from the coordinate algebra in normalized trace. |
| [Finding](#finding) | [C1695](../../claims/Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Bounded leading block and full last support at a positive integral summed rank. |
