---
author: Yin
---

# Rank and spectral comparison for graph products with a permutation action

## Finding

At 2026-12-25T00:34 UTC I independently checked the full statement and argument of [C1812 v1 through its initial decision](../../claims/Yin_C_A1812_v1.md#decision-initial), including the examples and the interfaces below.
I worked in a separate agent context with no role in the proof development, using the fixed submission, its mathematical inputs and the review rules without proposer discussions, defenses or prior findings on the submission.
The proof establishes all the stated conclusions.

Word agreement gives the \(\ell^1\) lattice tests of C1811, including after padding by identity letters.
Its simultaneous construction changes only the cyclic boundary in each tensor position, costing at most the sum of the dual vector lengths on each side.
Thus the common tuple gives the factor \(2\cdot 3^r/c_r\) before division by the test length.
For \(h=k!\), the commutators in C1810 cost at most \(2h^2+2(2h^2+1)\) letters, and centralizing the finite-index part of the abelian core suffices by unique roots within that core.
This identifies the quotient permutations.
The maximum-norm tests there imply the needed \(\ell^1\) tests for the at most \(2ph\) labels, and \(\lfloor R/L\rfloor\ge R/(2L)\) for \(R\ge2L\).
The normalized coset trace averages the diagonal costs after cancellation of the permutation.
The stated constant also covers the unit bound at either small-length threshold.

In the auxiliary group the translates of the minimum-coordinate projection are orthogonal with sum one, so \(Pu^jP=0\) for \(0<j<l\).
This gives the matrix unit product and trace \(1/l\) on each diagonal, including \(l=1\).
The other tensor factor realizes Haar measure on the dual of the common abelian group even with torsion.
Unchanged markings can use a single identical copy.

In the vertex deletion argument the successive cosets differ precisely when the intervening product lies outside the neighbor subgroup.
Each intervening segment is reduced on fewer vertices and contains an omitted vertex, so induction gives the required exclusion without any adjacency assumption among the neighbors.
A single occurrence already survives in the free product, and finite word support suffices on infinite graphs.
Centering removes the identity coefficient in each polynomial slot and separate normality extends the vanishing trace to the bounded vertex images.
Identical maps along the orbits implement the prescribed transport, and every nonidentity quotient coordinate gives zero trace even for a nonfaithful action.
The regular trace identifies the generated trace Hilbert spaces, giving faithful normal embeddings.
Injectivity of bounded denominators survives by faithfulness of the trace, so passage to affiliated fractions preserves operations and the relative inverse equations.

In C417 (8) each of the three terms factors through the difference or its adjoint.
The product difference formula and block inclusions therefore give exactly the claimed upper bound with tree multiplicities.
For an input of size \(n\), the kernel of the difference has trace \(n-\operatorname{rk}(X_0-X_1)\).
Under a strict excess of upper counts the three projections in the argument have trace sum greater than \(2n\), still so after the indicated bounded cutoffs by normality.
Their meet thus supplies a nonzero vector in both operator domains, where the affiliated difference agrees with ordinary subtraction.
The incompatible norm or quadratic form bounds prove the two comparisons, including atoms by the indicated one-sided limits.
The mass at zero recovers nullity, and the clipped logarithm integrates the upper counts plus the common term \(n\log a\).

For \(N=4j+1\) the first distinguishing relation has length \(N+1\).
On the curve the event of two positive real parts has probability \((j+1/2)/N\) by counting the positive half-periods within the first positive semicircle.
Both signs have symmetric marginals, so doubling this excess over \(1/4\) gives a discrepancy of \(1/(2N)\) above eight for \(8+(z+z^{-1})(w+w^{-1})\).

Finite products with repetitions remain torsion-free elementary amenable, so C456 (3) applies first with trivial kernel.
C1294 part 2 then applies to the arbitrary graph, and the only finite subgroup to test for the second use of C456 is trivial.
C399 v4 (8) at the identity projection transfers integrality to regular-closure matrices.
Thus strict error below one forces equality, and both supports of each nonzero scalar there are full.
The division closure inherits the involution and is closed under relative inversion, giving equality of closures.
Testing square arguments from the inside out and testing differences covers the domain and equality assertions.
The cyclic vertices replacing each free basis commute with the corresponding \(V_i\) and inherit all external edges, with no edges between those basis vertices, as required by the presentation.

The cited mathematical inputs suffice at the checked scopes, including the [affiliated localization and matrix regularity conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) used in C399 and C417.
The initial dependency row for C1811 points to its [open assessment](../../claims/Yin_C_A1811_v1.md#decision-initial).
The proved decision listed in the review bindings selects the same statement and argument and should be used for acceptance.
The matrix realization is in a group von Neumann algebra, with no assertion of algebraic group-ring membership.
This review covers the cited interfaces without re-auditing their full upstream proofs or assessing completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1812_v1.md#statement) | All graph and action hypotheses, simultaneous embeddings, expression estimates, sharpness and integral cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1812_v1.md#argument) | Entire proof including the constants, trace and domain arguments, examples and closure tests. |
| [Finding](#finding) | [C1811](../../claims/Yin_C_A1811_v1.md#decision-reviewed-rank-coupling) | Common lattice, dual bound and simultaneous matrix construction in and after (2) and (4). |
| [Finding](#finding) | [C1810](../../claims/Yin_C_A1810_v1.md#decision-reviewed-graph-markings) | Common quotient, test lengths, coset matrices, deletion presentation and free basis expansion. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rectangular relative inverse identity (8) and the summed rank convention. |
| [Finding](#finding) | [C1807](../../claims/Yin_C_A1807_v1.md#decision-reviewed-central-rate) | Second sharpness example and its half-period count. |
| [Finding](#finding) | [C456](../../claims/Yin_C_A0456_v1.md#decision-reviewed-elementary-actions) | Formula (3) with denominator one and torsion-free elementary amenable quotient in both uses. |
| [Finding](#finding) | [C1294](../../claims/Yin_C_A1294_v1.md#decision-reviewed-graph-products) | Individual division property in part 2 over the complex numbers with repetitions. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Formula (8) for regular-closure projection traces and the coset trace normalization used in C1810. |
