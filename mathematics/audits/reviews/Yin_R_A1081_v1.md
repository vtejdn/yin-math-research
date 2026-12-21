---
author: Yin
---
# Independent review of the two evaluations for letters centralizing a subgroup

## Finding

At 2026-12-21T17:49 UTC I found that the [argument of C1129 v1](../../claims/Yin_C_A1129_v1.md#argument) establishes its [full statement](../../claims/Yin_C_A1129_v1.md#statement) for each fixed prime.
The inverse assertion transfers for every subgroup.
Under the list condition, either chosen implication in (1) transfers from all the targets together with the inverse assertion.
All three consequences follow with the stated product hypotheses.
I found no unresolved mathematical dependency.
This review concerns the Claim alone.

I reviewed Git blob `6d57dd4a737489e05bf1225b3c41d268c8425519` for Yin in an isolated agent context and took no part in development or repair.
I received the fixed input, scope, applicable rules and human objective without development dialogue, defenses or prior verdicts.
I formed my initial findings from the statement, argument and relevant mathematics of the inputs before consulting assessment tables and earlier reviews.

### The two triangular tests

The right cosets give copies of the subgroup regular representation with the same spectral projections on each copy.
The trace at the identity therefore preserves ranks, and the relative inverse on the supports is preserved.
At each modulus the distinct subgroup labels stay distinct.
These observations also justify restricting to the finitely many letters in a test and its modular inverse.
With no letters the inverse assertion is immediate.
Otherwise the loop relations in C839 have identical edge embeddings, and reduction tests membership in \(H\) at each immediate reversal.
This identifies the regular rank with the rank in C1003.
Sending every letter to \(1\) preserves the modular inverse, giving the lower bound of full rank for the original square matrix.
The converse follows by subgroup inclusion.

In the linearization the successive suffix variables have triangular auxiliary equations with diagonal entries \(1\) or \(t_i\).
These pivots remain units modulo \(p\), and elimination leaves the original equations including the output and the scalar input.
After collecting constant terms at \(t_i=1\), left multiplication by \(A_0^{-1}\) places \(D_i\) to the left of \(t_i-1\).
The only path from position zero to \(k\) in the strict upper blocks takes every consecutive step, giving the order in (4), also for repeated letters.
For \(k=0\) the value is \(\alpha_0(Bv)\).
The product pivot of C587 has invertible diagonal blocks modulo \(p\), so finite sums of products of entries in (4) are admissible scalar tests without a determinant condition.

Each diagonal embedding preserves the tracial rank, hence their direct sum preserves it with the normalized trace on the \(k+1\) copies.
The embeddings agree normally on \(\mathcal N(H)\), so the triangular units satisfy all transport relations.
C1003 compares arbitrary Sylvester ranks extending the coefficient rank and therefore applies to these nonunitary substitutions.
With invertible pivot of size \(d\), the bordered rank is \(d\) plus the rank of the Schur complement in this normalization.
Thus zero affiliated value forces zero of the entire substituted value by faithfulness.
In the completion, the group substitutions give compatible ring maps at every precision.

### Recovering the two values

Conjugating a letter by \(g\) depends only on \(gH\).
The inverse assignment in the semidirect product sends \(t_i\) to the generator at \((i,H)\), since \(H\) fixes this coset.
At each precision C744 v2 gives injectivity for the free group ring even with additive torsion, and the trailing group labels separate its copies.
For fixed degree and letters the partial cosets and the final product identify precisely the tuples modulo passing elements of \(H\) between adjacent positions.
The tests respect those passes.
After aligning a common prefix, a collision at the first differing coset forces the image of a difference outside \(H\) to be a word in later copies.
Differences confined to the last entry are separated by injectivity.
There are finitely many pairs in a chosen homogeneous part at a fixed modulus, so one list works for all pairs.
Truncation of inverse letters is exact in the corner being tested because an extra strict upper factor kills the product.
Consequently even a single nonzero coefficient at any precision is detected.

For the affiliated converse, finite membership tests preserve normality of the limiting kernel, injectivity on each factor and agreement on \(H\).
Every forbidden equality is eventually excluded, giving (6) even for an uncountable group.
The pivot with just the first output and last input as border is a fixed group-ring matrix over the free product.
Its norm is bounded independently of the quotient by its finite coefficient sums.
Convergence of word traces gives convergence of continuous tests on the common bounded interval for its squared singular values.
Approximating the positive support indicator from below gives exactly the rank inequality of C1074.
Along the subnet the summed border rank equals \(d(k+1)\), and in the limit the diagonal pivots still give this lower bound.
Equality tests only (4) and needs no evaluation hypothesis on the limit group.

For (5), restriction of Fourier coefficients to \(P\) on a \(Q\)-projection coincides with restriction to \(H\).
The least containing projection from C1003 is therefore the same over both algebras.
Applying the kernel test also to \((1-e)X\) for each \(H\)-projection \(e\) proves equality of the two least projections.
This allows deletion of a suffix even though the auxiliary groups for different lengths can differ.
The last step retains \(BD_i\) as one factor, giving \(BD_i p_w=0\), while \(Bv=0\) comes separately from length zero.

The join \(p\) lies over the common subgroup.
The kernel inclusions extend to this join, so \(Tp\) has final support at most \(p\) and initial support \(p\) by invertibility of \(T\).
Equality of support traces and faithfulness give final support \(p\).
The relative inverse then gives surjectivity on affiliated columns, even when a Hilbert space image fails to be closed.
Thus \(z=T^{-1}v\) lies in the module of \(p\), and commutation of \(t_i\) with \(p\) gives \(Bz=Bv=0\).
Applying the chosen implication only on the list targets now suffices.

### Constructing and using the lists

For \(H=G\) condition (2) is empty and the constant list suffices.
The regular matrix expansion for a finite factor is faithful at every modulus and preserves analytic ranks with normalized copy trace.
Testing its scalar entries uses no division by the group order in the residue ring.
In the common equalizer construction the untwisted component fixes the later word's value, so the cut immediately after the tested position forces the forbidden equality of the two maps.
For a finite quotient the stabilizer of the indicator of \(D\) under left translation is precisely \(D\).
The extra diagonal quotient coordinates determine all the later \(s\)-values even after changing the conjugators in the first component.

At each backward choice the prohibited conjugators form empty sets or left cosets of infinite-index stabilizers in \(C_G(H)\).
The unique minimum norm vector of the closed convex hull is fixed, hence zero because a constant square-summable vector on each infinite orbit vanishes.
A finite cover would keep the specified inner product at least one on that hull.
This proves the needed case of B. H. Neumann's coset covering lemma directly.
The inspected proposal omits its attribution.
I verified the match to [Lettl and Sun, Theorem 1.1, p. 341](../../literature/pdf/LS08.pdf#page=1) using the recorded statement checks in [R596](Yin_R_A0596_v1.md#finding) and [R597](Yin_R_A0597_v1.md#finding) for arbitrary groups.

For the power statement the induction permits arbitrarily many remaining \(G\)-factors for each fixed number of replacements.
The next step therefore has every repeated factor required by the cuts.
For vertex deletion, \(tAt^{-1}\) centralizes the neighbor group, and a return in its expanded word has a nonidentity \(A\)-entry or an internal \(D\)-entry outside \(H\).
C839 excludes every such positive-length word from the identity.
The inverse assertion alone retains each deleted vertex once as an extra direct factor.
For the stronger assertion, the retraction onto \(L\times H\) and the repeated-factor induction apply to \(L\times D\times A\).
Finite induced subgraphs contain each test and a chosen inverse modulo \(p\), and each finite list of vertex groups embeds using separate graph product coordinates.
This also covers isolated vertices, trivial factors and the empty graph, whose group is trivial.

### Evidence used

I compared the six input arguments at their uses below with [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R533](Yin_R_A0533_v1.md#finding), [R695 v2](Yin_R_A0695_v2.md#finding), [R793](Yin_R_A0793_v1.md#finding), [R961](Yin_R_A0961_v1.md#finding) and [R1031](Yin_R_A1031_v1.md#finding).
Restoring the initial selector and omitting the later decision in memory reproduced the reviewed proposal blobs of C587, C744 v2 and C1074.
I used the recorded [HNN construction](../literature/Ued08/Yin_U001.md#ued08-u001), [affiliated operations](../literature/Miy26/Yin_U004.md#miy26-u004) and [relative inverse conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) at the indicated scopes.
I did not re-audit the underlying external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1129_v1.md#statement) | All subgroup, prime and list quantifiers, inverse equivalence, separate implications, products, powers and graphs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1129_v1.md#argument) | Whole proof including (4) in both rings, separation, the marked limit, (5)–(6), the invariant projection, mixed choices and induction. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Right coset decomposition, rank, support and inverse preservation without a division assumption. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Two-sided modular lifts and triangular product pivots without using the determinant bound. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#decision-reviewed-power-tests) | Free group ring expansion with arbitrary additive coefficients and the vertex deletion presentation. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Regular loop law, subgroup expectations and positive-length reduced words. |
| [Finding](#finding) | [C1003](../../claims/Yin_C_A1003_v1.md#decision-reviewed-transports) | Least containing projections and maximal Sylvester rank on the ring with transport relations for arbitrary units. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Lower semicontinuity of the bounded bordered rank under convergence of marked word traces. |
| [Finding](#finding) | [Lettl and Sun](../../literature/pdf/LS08.pdf#page=1) | Attribution for the coset covering lemma via the recorded inspections of Theorem 1.1. |
