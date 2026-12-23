---
author: Yin
---

# Subgroup comparison with a separate base point at each coordinate

## Finding

At 2026-12-23T02:31 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A1350_v1.md#statement) and [argument](../../claims/Yin_C_A1350_v1.md#argument) of [C1350 v1 as registered at 2026-12-23T02:28 UTC](../../claims/Yin_C_A1350_v1.md#decision-initial).
I worked in an isolated agent context and took no part in developing the proof.
I received the fixed claim, the applicable rules and the assignment scope, then inspected its mathematical inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I formed my findings before consulting the review records of the dependencies.
I received no proposer discussion, defense or earlier review of this claim.

The argument proves the ring, measurement, fixed entry and agreement assertions under the stated hypotheses.
I found no unresolved mathematical step.
The polynomial lower bound and the regular ring intersection remain hypotheses for the point subgroups.
This finding concerns the comparison theorem alone.

### Entries and measurements

For two labels \(s,t\in D_A(y,x)\), the displacement of \(s^{-1}t\) at \(x\) is at most the sum of their two errors on the intersection of the two sets in \(\omega\).
The same estimate for composition and the exact distance identity for the inverse give both coset descriptions and \(t K_A(x)t^{-1}=K_A(y)\).
The conjugations are sitewise unitary and preserve each operation defining the sequence rings.
Thus (3) follows by using \(r_a r_b^{-1}\) as a label from \(x_b\) to \(x_a\).

Choosing references on the combined list gives a rectangular block for each equivalence class after multiplying by diagonal unitaries on the two sides.
Relative inversion reverses the two unitaries and takes the relative inverse of each block, including zero blocks when one list misses a class.
The identity and every block sign are allowed.
Restriction to a sublist keeps the same entry spaces, so every block diagonal trial splits as claimed.
The row of two projections has range support their join and gives the addition map extended by zero.
Complements give meets and \(I-T^\dagger T\) gives the kernel.

Right cosets give copies of each subgroup operator, preserving spectral projections, relative inverses and the trace at the identity.
Thus the denominator and C1349 (2) pass to both smaller groups with the same polynomial test for each chosen list of labels.
For each fixed trial the block ranks from C1349 sum to a single value in \(D^{-1}\mathbb Z\cap[0,n]\) on a set in \(\omega\), with \(D\) the common denominator.
Each logarithmic tail is additive over the finitely many blocks and unchanged by the two unitaries.
This checks the addition hypothesis and the bounded measurement hypotheses of C1344, with no uniform bound on the site operator norms.

### Changing the reference and moving the copies

In (4) multiplication cancels the middle factors, and injectivity follows on each block from C1349 and the inclusion into \(U_P\).
For \(K=K_\Omega(x)\) and \(u=r_b\), one has \(K_\Omega(x_b)=uKu^{-1}\).
Conjugating a system for the graph of \(Y\) conjugates each group label and leaves its scalar coefficients unchanged.
The coordinate selectors are unchanged as well.
Transporting the equations in either order therefore gives
\[
 \Phi_{uKu^{-1}}(uYu^{-1})=u\Phi_K(Y)u^{-1}.
\]
This verifies the change to reference \(x_b\) even though the two subgroups may differ.
For a moving permutation \(\sigma\), preservation of the fold gives \(k_a=r_a^{-1}\sigma(r_a)\in K\).
In the original coordinates the new middle entry is \(k_a\sigma(Y)k_b^{-1}\).
Equivariance in C1349 and its action on group elements give precisely \(\sigma\) of (4).

If \(g\notin H^\omega\), then \(g_j\notin H_j\) on a set in \(\omega\).
At each such site the finite nonempty list of indices supporting a reduced word can be moved to countably many mutually disjoint lists by separate finite permutations.
Two resulting words differ because their quotient still has a nonempty reduced word across the disjoint lists.
Reading the permutations by their position in this countable family gives distinct images in \(P\), even if the number of indices grows with \(j\).

### Fourier support and agreement

The group automorphisms of \(P\) are implemented by permutations of the group basis.
Hence the bounded transform \(F(Z)=Z(1+Z^*Z)^{-1/2}\) of a fixed image is fixed.
This uses functional calculus in \(U_P\) alone.
Square summability makes its Fourier vector vanish on every infinite orbit.
The subgroup expectation onto \(\mathcal N(H^\omega)\) therefore fixes \(F(Z)\), since the trace vector is separating.
The identity \(I-F(Z)^*F(Z)=(I+Z^*Z)^{-1}\) gives full support for the inverse transform, so \(Z\in U_{H^\omega}\).

Using reference \(x_b\), write \(Z=r_a B\) with \(B\in R_{K_\Omega(x_b)}\).
Then \(F(Z)=r_a F(B)\).
For \(Z\ne0\) the Fourier vector is nonzero, giving a label \(t\in r_a K_\Omega(x_b)\cap H^\omega=D_H(x_a,x_b)\).
If this last set is empty the fixed entry must vanish.
Otherwise \(t^{-1}r_a\in K_\Omega(x_b)\), and C158 v3 (3) applies because \(K_\Omega(x_b)\cap H^\omega=K_H(x_b)\).
Hypothesis (2) puts \(t^{-1}Z\) in \(R_{K_H(x_b)}\).
The restriction of C1349 is onto that ring, so injectivity recovers the original entry over \(H\).
The converse holds because the site permutations fix \(H_j\) pointwise.

A metric over \(\mathcal N(H_j)\) is fixed even when it couples different classes.
The permutations preserve each compressed trace logarithm and the order on trials.
C1344 thus fixes the largest maximizer at every parameter, including ties, separately for each permutation sequence.
This requires no intersection of sets in \(\omega\) over all permutations.
The finitely many entries give an \(H\)-trial since the subgroup inclusions reflect projection identities.
It contains every maximizing trial of either smaller lattice by inclusion and equality of the objectives.

### Source coverage

I found the source evidence adequate at these uses.
I checked the applicable arguments and reused [R1304](Yin_R_A1304_v1.md#finding) for C1349, [R1297](Yin_R_A1297_v1.md#finding) for C1344 and [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) for C399 v4, including conclusion 3 for the example with finite denominator in \(\mathcal B\).
I checked the retained [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) inputs for relative inverses and the finite tracial logarithm rules.
For normal form I used the [recorded check of Diekert and Weiß, arXiv v3](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), Proposition 3.7, Corollary 3.9 and Remark 3.13(ii), pp. 23 and 25, on the finite lists of copies involved at each site.
I did not re-audit the original source proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1350 v1 statement](../../claims/Yin_C_A1350_v1.md#statement) | All assumptions, entry spaces, rectangular operations, measurements, fixed entries and agreement at all parameters. |
| [Finding](#finding) | [C1350 v1 argument](../../claims/Yin_C_A1350_v1.md#argument) | Whole proof including (3)–(4), change of reference, moving permutations, affiliated supports and passage to the smaller lattices. |
| [Finding](#finding) | [C1349 v1](../../claims/Yin_C_A1349_v1.md#statement) | Scalar field, polynomial tests, rank and logarithmic assertions, subgroup restrictions and equivariance. |
| [Finding](#finding) | [C1349 graph transport](../../claims/Yin_C_A1349_v1.md#transport-by-systems-of-equations) | Conjugation between different point subgroups with the same scalar map. |
| [Finding](#finding) | [C1344 v1](../../claims/Yin_C_A1344_v1.md#statement) | Ordered trial lattice, largest maximizers, block signs, symmetries and measurement estimate. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup representations, traces, supports and affiliated operations. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#the-iteration) | Separation of words on disjoint lists of copies and the intersection used in the example. |
| [Finding](#finding) | [C399 v4 conclusion 3](../../claims/Yin_C_A0399_v4.md#an-iteration-and-its-consequences) | All-subgroup intersection for the example with finite denominator. |
| [Finding](#finding) | [C158 v3](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Equation (3) and bounded transforms for arbitrary discrete groups. |
| [Finding](#finding) | [C1346 v1](../../claims/Yin_C_A1346_v1.md#passing-to-the-copies-and-back) | Fixed group permutation comparison as the model only. |
