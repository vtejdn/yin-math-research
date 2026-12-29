---
author: Yin
---

# Rank stability under virtually nilpotent tests of two free letters

## Finding

At 2026-12-29T06:27 UTC I found the full statement and argument of [C2267 v1](../../claims/Yin_C_A2267_v1.md#decision-initial) valid in all three scopes.
I reviewed the fixed proposal for Yin as an isolated agent with no role in its development.
I read the statement and proof, then the relevant contract clauses and the declared inputs at their uses, without development dialogue, author defenses or prior review findings.

### The estimate and the three scopes

At \(R=2L\), [C2266](../../claims/Yin_C_A2266_v1.md#decision-reviewed-distant-commutations) excludes every alternating product of nonzero powers needed through length \(2L\), including a single power.
Each cyclic algebra thus has the required trace in the free model.
After collecting coefficients in \(Q\), the expectation onto its algebra kills each such product.
Separate normality extends this to centered elements, and entrywise expansion preserves it on amplification.
The word equations can be grouped into two blocks with Grams in the respective amplified algebras.
Each added coordinate depends by a bounded linear map on the original inputs at each evaluation, so projecting back is an isomorphism of kernel spaces with bounded inverse.
Thus the signed stack estimate in [C2263 (2)](../../claims/Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) applies with trace mass \(K\), independent of the labels and \(d\).

For [A0004](../../tasks/Yin_T_A0004_v2.md#contract), both products with \(U\) are torsion-free and recursively presentable by the word test for the varying factor and finite presentations for \(U,F\).
The universality in [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) therefore gives integrality under the assertion by restriction to right cosets.
For [A0002](../../tasks/Yin_T_A0002_v2.md#contract) the tested products with the virtually nilpotent groups are amenable and torsion-free.
The [division ring in C2189](../../claims/Yin_C_A2189_v1.md#the-scalar-case) permits reduction to a diagonal of ones and zeros by affiliated automorphisms, giving integer ranks.
With each \(d\) and all coefficient labels held fixed, the free rank is a limit of these integers.
Once this holds for every \(d\), the threshold \(L+1>K\) works simultaneously for every \(D,d\).
For [A0001](../../tasks/Yin_T_A0001_v1.md#contract) integrality applies directly, and [C2090 (1)](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) identifies precisely the universal deletion assertion of [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
Eventual equality implies both remaining tests since the free value is independent of \(D\).

### The witnesses under failure

[C1093](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) supplies a regular half projection in \(U\).
[C1402 (2)](../../claims/Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) supplies a positive integral scalar of rank \(1/2\) on a finitely generated torsion-free amenable group.
In the unrestricted case a failure restricts to the finitely generated subgroup of matrix labels.
[C248 v2 (10)](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) then supplies a half projection using actual inverses on a possibly different finitely generated torsion-free group.
Both wreath products preserve finite generation and torsion-freeness by their shift and base descriptions.
They preserve amenability in the second row, and in the first the site relations and the explicit group law of C248 v2 (3) give recursive presentations, allowing a fixed embedding in \(U\).

In the [weighted return of C2196](../../claims/Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay), the cylinder starting at zero and returning at \(r\) gives \(S^r g^r\) before multiplication by \(W_1^*\).
The ending cylinders partition the marked corner by the unique preceding mark, so this multiplication leaves \(g^r\) on the initial cylinder.
Independence and positive mark probability in both applications exhaust the line by finite intervals and justify the affiliated inverses.
In the first application the exponent correction is \(r-1-d\).
By C248 v2 (4) the commutator minus one equals \(c_0-1\) exactly on the selected cylinder and vanishes on the others, as in [C2197](../../claims/Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants).
Hence the selected trace is \(2^{-d-2}\), including \(d=0\).
In the second application \(a\) commutes with the cylinder projections, so conjugation on each cylinder uses \(v^r\) even though \(a,v\) need not commute.
The commutator is nontrivial in the free basis \(a,v\) for every \(r>0\).
In the other group C2266 (1) gives exactly \(E_D\), including the positive multiples of \(M\).
Every remaining value acts without fixed vectors by its infinite cyclic cosets, giving the asserted sum of cylinder traces.

In the graph calculation of C1093, the relative inverse equations impose the initial support condition and determine the output there.
Swapping the input and output of a unit preserves uniqueness of the computed values even with auxiliary choices inside the half projection systems.
Thus on zero original input each separate system contributes its own fixed kernel, with dimension preserved on embedding.
In C2267 (5) the equation fixes \(s(c)w\) and leaves \((1-s(c))w\) arbitrary, contributing trace \(1/2\) as in C2197 (9).
This gives the stated additive constant, zero for the actual inverse construction.
One equation per extra coordinate and the final output row give a square system in the last two rows.
Clearing fixed denominators and passing to a Gram preserve its kernel and require only the prescribed power slot.

For the [scalar construction of C2202 (6)](../../claims/Yin_C_A2202_v1.md#decision-reviewed-amenable-periods), \(s_0\ge m+1\) implies \(0<4^{-s_0}r_*\le s_0 4^{-s_0}\le1/4\).
Thus the triple of ranks satisfies the strict sum condition in C1402.
The rotated supports are disjoint by the position of \(h_0\) and each misses the support of \(h_2^{[0]}\) at site zero.
The partial isometry transports the matrix block to the tensor product with \(h_*^2\), whose support has trace \(4^{-s_0}\).
The scalar rank is consequently \(1/2-\rho\,\nu(Y)\), with the same coefficient group and \(\rho\) for all parameters.

### Separation and limits

The residues of \(D\) and \(-D\) are disjoint since \(2L<M/2\).
After the common geometric factor is removed, a nonzero difference polynomial has leading coefficient \(\pm1\), excluding the nonintegral rational \(q\) as a root.
At the prescribed logarithmic choice of \(d\), the lower estimate gives \(c=1/64\) since \((1-1/(2L))^L\ge1/2\).
Thus each single failure witness violates all three tests.
For each fixed evaluation the logarithmic integrand in (3) is bounded in absolute value by \(\max(1,\log(1+\|B(d)\|^2)/\log 2)\) for \(0<s<1/2\).
Its pointwise limit is the indicator of zero, so the slope statements require no control uniform in \(L,d\).

The cited project inputs cover the substantive uses above.
I found no missing source at these interfaces.
I did not re-audit their underlying proofs or external sources, or assess completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2267_v1.md#statement) | All three equivalences in each scope, uniform estimate, failure witnesses, scalar squares, distinct values, sharp order and shifted logarithms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2267_v1.md#argument) | Whole proof, including all declared dependency interfaces of the initial decision, both returns, graph dimensions, scalar compression, separation and limits. |
