---
author: Yin
---
# Similarity costs on the projective line

## Finding

At 2026-12-20T05:01 UTC an isolated Codex reviewer for Yin checked the full statement and argument of [C866 v1](../../claims/Yin_C_A0866_v1.md#decision-initial) in the open revision of 2026-12-20T04:58 UTC.
The reviewer had no part in proof development and received the candidate, its necessary inputs, the applicable rules and the [Task scope](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) without proposer discussion, defenses or prior findings on this candidate.
The equivalence and all realization assertions hold.
This review covers the commuting pair benchmark alone.

### Necessity

Nonzero rescaling preserves the whole class of admissible similarities.
[C862](../../claims/Yin_C_A0862_v1.md#a-single-direction) bounds each cost by \(V\), including at infinity.
In [C865](../../claims/Yin_C_A0865_v1.md#sublevel-sets-and-convergence) distinct projective points visit each proper subspace of the coefficient plane at most once.
Consequently a strict finite sublevel cannot contain the plane, and its finite subspace decomposition gives only finitely many projective points.
Countably many such sublevels exhaust \(\{f<V\}\) for \(V>1\), leaving directions of cost \(V\).
At \(V=1\) every cost is one.

By [C860](../../claims/Yin_C_A0860_v1.md#consequences-at-all-matrix-levels) cost one gives a normal \(Z\), and its spectral projections commute with any independent combination \(T\).
Being self-adjoint they commute with \(T^*\) as well.
Hence they commute with the spectral truncations of the intrinsic positive optimizer for \(T\) whenever its cost is finite.
That optimizer fixes \(Z\), and the inverse change of coordinates gives commuting bounded normal images of the pair.
This proves the reverse cost bound for \(T\), while infinite cost forces \(V=\infty\) directly.

### Variation and normalization

The two rank-one idempotents have sole nonzero singular value \(k\).
The identity \(S Q=e_{11}S\) and the Gram determinant and trace \(1,2k\) give the asserted conjugation and squared singular values.
Each of the two choices at an active index contributes \(k/2\) in normalized trace norm.
Summing tensor products therefore gives (2), including value one with no active indices.
Both squared similarity norms in a row equal the product over all its factors.

For a fixed direction the contracted coordinates give a common spectral disk of radius \(|a|+|b|\).
A finite-variation resolution restricts by central compression to each row with trace norm bound \(1/p_n\), preserving its first moment.
[C860](../../claims/Yin_C_A0860_v1.md#necessity-and-uniqueness) thus fixes each restriction as the bounded row similarity's resolution.
The same nested grids work for all rows, since at each fiber the finite distinct eigenvalues eventually occupy different cells.
The partition sums increase pointwise by the triangle inequality, so monotone convergence gives the full weighted sum as a lower bound, even if it diverges.
For a finite sum of weighted costs over the entire product, its tails bound the tails of the assembled measures uniformly on Borel sets.
Countable additivity follows from the finite row restrictions and this bound, with multiplication and the first moment determined rowwise.
[C859](../../claims/Yin_C_A0859_v1.md#idempotents-of-finite-variation) and C860 then identify the exact minimum and exclude any finite-cost similarity in the divergent case.

### Simultaneous construction

For the zero pair take the identity similarity.
For one normal direction the kernel vector annihilates exactly that projective point.
The scaled \(Q(V)\) costs \(V\) for finite \(V>1\).
In the infinite example each row adds one to the cost, while the two moment sums are bounded by constants times \(\sum_n 2^{-n(1-p/2)}\).

Otherwise finite strict sublevels permit the indicated ordering, including ties, and force a positive gap above one.
The minimum in the definition of \(s_n\) is nondecreasing and strictly above \(s_0\).
The increasing prefactor gives strictly positive increments, limit \(V\) and \(s_{j-1}<v_j\), also for an empty or padded list wherever applicable.
For each listed \(j\) the initial rows contribute \(s_{j-1}\).
The constant tail ratio or the exponential integral gives exactly the remainder in (3).
Every row uses finitely many positive factors, so \(R_n>0\), and the upper bounds on \(p_n\) for \(n\ge1\) sum to less than one.
Thus \(0<p_0\le R_0\) and the product of the \(k_{nj}\) is \(W_n/p_n\).

Each coordinate norm is at most \(\sum_{j\ge0}2^{-j-1}=1\).
For each fixed direction one nonzero coordinate suffices to make the index-zero coefficient atomless by conditioning.
The bilinear kernel removes precisely the listed factor in rows containing it.
Every other active coefficient has an independent continuous scalar parameter, so conditioning on all but one excludes each nontrivial signed collision.
There are finitely many comparisons per row.
The pair is fixed before the direction is chosen, and computing its trace integrals separately requires no common conull set for uncountably many directions.
The weighted cost is therefore \(W_n\) or \(W_na_{nj}\) as claimed.
Unlisted directions force the common lower bound \(V\), with no rate requirement on convergence of finite exceptional costs to \(V\).

The tensor similarities and inverses define affiliated units since the finite row cutoffs exhaust the identity.
They give bounded diagonal coordinates and each squared global norm is \(\sum_nW_n=V\), proving optimality when finite.
For each fixed \(0<p<2\), the bound in the argument is eventually at most
\(2^{(n+1)p/2-(n^2+2)(1-p/2)}\)
because \(n(1-p/2)\ge p/2\).
The same choice of probabilities thus suffices for every stated moment of both operators.

### Ambient algebra and sources

I checked [AP18, Section 1.6, printed pp. 22–24](../../literature/pdf/AP18.pdf#page=28), including the normalized embeddings, faithful vector trace and factor argument.
The concrete tracial closure there suffices.
Disjoint infinite subsequences of the even diagonal bits give independent uniforms by the product trace on dyadic cylinders.
Conditioning on the row selector leaves the required center law and the normalized odd matrix trace unchanged.
The row projections need only be central in the image.
Their disjoint sum is the identity, so the corner embeddings give a unital faithful normal trace-preserving inclusion of the product.
[C864](../../claims/Yin_C_A0864_v1.md#a-mixed-test-and-its-cost) applies both to singletons and to the pair, including infinite cost.
Truncation preserves spectral probabilities and hence the moments, with the inverse and conjugation identities passing in measure.

I found no unresolved source use.
I checked the cited project arguments at their uses, including [C863 on inclusions](../../claims/Yin_C_A0863_v1.md#inclusions-and-directed-unions) and the auxiliary realization and truncated cost in C862–C865.
I used the existing source checks for the [positive cone](../literature/BHL21/Yin_U001.md#separability-in-the-applications), [fidelity formula (2)](../literature/FJR16/Yin_U001.md#fjr16-u001) and [measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) at those interfaces.
This finding does not re-audit all earlier results or their external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0866_v1.md#statement) | Both conditions, all finite and infinite costs, simultaneous realization by commuting contractions in one fixed factor and both moment assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0866_v1.md#argument) | Necessity, normalized tensor costs, measurable resolutions, all exceptional lists, pointwise tests of a single pair, summability and the ambient inclusion with the specified dependencies. |
