---
author: Yin
---

# Separating inputs in the support of a canonical kernel column

## Finding

At 2026-12-27T21:18 UTC I independently reviewed for Yin the [initial version of C2140 v1](../../claims/Yin_C_A2140_v1.md#decision-initial) dated 2026-12-27T21:16 UTC.
I worked in a separate context and took no part in developing the proof.
I read the fixed statement and argument, the relevant Task contract and the trace identity with its argument before consulting the selected dependency decision and its review evidence.
I received no prior verdict on C2140 and used no development discussion, draft or author defense.

The entire argument establishes the statement for both choices of the class over which the minimum is taken.
I found no mathematical gap or unresolved source requirement at this scope.
These are necessary conditions on a hypothetical failure of [A0001](../../tasks/Yin_T_A0001_v1.md#contract), since the kernel dimension is the number of columns minus the rank with the prescribed trace.
The result gives neither a failure nor the integrality assertion.

### Rank and finite support

For closed right invariant spaces \(U,W\), the orthogonal projection onto \(U^\perp\) restricted to \(W\) has kernel \(W\cap U\) and range dense in \(\overline{U+W}\ominus U\).
Polar decomposition equates the dimensions of the initial and final spaces for the summed regular trace.
This proves the dimension formula used in the proof, bounds a one-column increment by one and gives equal ranks for a matrix and its adjoint.
The empty list has rank zero.
Every proper list has integral rank by the first minimum.
A zero increment along such a list would give containment by faithfulness and hence a redundant column even in the full matrix.
Deleting it would then preserve the nonintegral rank of \(A\), contradicting the first minimum.
Thus every proper list has rank equal to its length.
The rank of \(A\) lies strictly between each of the two sizes and its predecessor, forcing the sizes to coincide.

Take \(I=\{j:d_j\le t\}\) and \(p\in V\) with at most \(t\) sites.
Its entire column image lies in \(V\) by right translation and closure.
For \(j\notin I\) the shorter replacement has integer rank in \([n-1,\operatorname{rk} A]\), giving \(p\in V_{-j}\).
For \(k\notin I\cup\{j\}\), adjoining \(p\) to the columns other than \(j,k\) gives integral rank at most \(n-1\).
Equality would give all of \(V_{-j}\), so restoring \(j\) would preserve the original rank while saving at least \(d_k-t\) terms.
Consequently \(p\in V_{-j,-k}\).
Within the independent list omitting \(j\), the dimension formula gives \(\dim(V_E\cap V_F)=|E\cap F|\), which forces equality with \(V_{E\cap F}\).
Intersection over the remaining exclusions therefore gives \(V_I\), with \(V_{-j}\) itself when there are no further exclusions.
This covers \(n=1\) and the empty \(I\).
Translates of columns in \(I\) give the converse, including the full list, and a shortest column attains the nonzero support minimum.

A scalar with two terms reduces to a linear polynomial in an infinite-order shift.
On each right coset the Fourier multiplier vanishes at most at one point, so this and the invertible single term exclude \(d<3\) for \(n=1\).
For \(n>1\) every nonzero scalar has positive integer rank at most one by size minimality, hence is injective with dense range.
A monomial pivot permits invertible row and column elimination over the group ring and contributes exactly one to rank.
A column confined to one row fills that row in closure, so projection off it also drops rank by exactly one.
Either operation would leave a smaller nonintegral example.
This gives at least two occupied rows per column and at least two terms in each.

A dependence of the \(Q\delta_y\) is precisely a nonzero vector of \(V\) supported on the chosen sites.
On \(N(v)\) a relation missing any site belongs to \(V_{-j}\) by (1).
If the relation is nonzero, a suitable multiple cancels one coefficient of \(A\delta_v\) without introducing a site.
All its translates belong to \(V_{-j}\), so the replaced and original columns generate the same closed space together with the other columns, contradicting minimality.
Subtracting a multiple of \(A\delta_v\) from any relation to make it miss one site proves uniqueness.
On arbitrary distinct sites the least size follows from the minimum for \(V\).

### The canonical vector and the trace input

Deleting a column gives an injective map on the other inputs.
Thus every nonzero kernel vector uses every column type.
If \(P\delta_o=0\), right translations force a whole type to vanish on the kernel, contradicting its dimension in \((0,1)\).
For \(\xi=P\delta_o\) the value at \(o\) is \(\|\xi\|^2\).
When \(n>1\), a nonzero finite kernel vector would generate a column of rank one by any nonzero scalar entry, too large for the kernel.

When \(n=1\), finite support at any \(o\) would make \(P\delta_e\) finite by translation.
The group-ring element \(E\) with those coefficients acts as \(P\) on every basis vector by right equivariance, hence \(E^2=E\) by faithfulness.
In [C400 (1)](../../claims/Yin_C_A0400_v1.md#noncommutative-coefficients) take \(B=\mathbb C\), whose additive commutators vanish.
Every nonidentity element has infinite order by torsion-freeness.
Summing the finitely many contributing class sums gives \(\tau_G(P)=E_e=\varepsilon E\in\{0,1\}\), impossible.
This argument applies the augmentation only after establishing finite support.

I checked the [selected C400 decision](../../claims/Yin_C_A0400_v1.md#decision-reviewed-controlled-trace) and the [path argument](../../claims/Yin_C_A0400_v1.md#the-path-argument-with-an-arbitrary-linear-trace) for this use.
The coefficient equations sum out a deleted vertex and cyclicity preserves the twisted rotation.
The degree bound on the coset graph is fixed before the choice of even dimension, so the vanishing theorem applies to the connected simplex supports and forces the detector value \(2^{-m}\lambda\) to vanish.
I used [R342](Yin_R_A0342_v1.md#controlled-trace) for the independently checked trace adaptation and [R308](Yin_R_A0308_v1.md#support-theorem) for the unchanged proof underlying the [source unit](../literature/Ope26g/Yin_U001.md#the-complete-support-proof-mechanism) on the 24 September 2026 preprint.
I did not re-audit the original preprint or the other conclusions of C400.

### Output cuts and deletion of an input

For any nontrivial partition the restriction of \(\xi\) to the part away from \(o\) has inner product with \(\xi\) equal to its positive squared norm.
If it lay in the kernel this would equal its inner product with \(\delta_o\), which is zero.
The two restrictions therefore have opposite nonzero images supported on shared outputs.
This uses boundedness of \(A\) and finite incidence at each output even for two infinite parts.
Fewer than \(d\) shared sites would violate (1), and containment in a proper subset of any \(N(v)\) would violate (2).
A separation after output deletion partitions the inputs by taking one component against the rest, with all shared sites among the deleted outputs.
Conversely deleting all shared sites separates the parts.
Every output has at least two inputs in \(S\) because its terms cancel and each incident contribution is nonzero.
A singleton of a shortest type thus attains \(d\).

The connected graph is locally finite, so removing \(v\) and \(W\) leaves finitely many components, each touching the removed set in the original graph.
At a surviving output away from \(N(v)\) all contributing inputs remain in the same component.
The image of a component restriction is therefore supported on \(W\) and the surviving neighbors of \(v\) in that component.
If every component contained fewer than \(d_j-|W|\) of those neighbors, (1) would place every image in \(V_{-j}\).
Their sum is \(-\xi(v)A\delta_v\), so right translation and \(\xi(v)\ne0\) would make column \(j\) redundant.
For \(W=\varnothing\) one component therefore contains every neighbor of \(v\), and every component must meet one of them.

Each edge has a detour through another neighbor of its input and a path avoiding that input, so there is no bridge.
In an infinite tree component after finite deletion the vertices adjacent to deleted sites lie in a finite subtree, chosen nonempty even for empty boundary.
An edge leaving this subtree cuts off a side with no connection to the deleted set or any other remaining component.
It would be an original bridge.
Finite deletion leaves an infinite component because there are only finitely many components.
Iterating gives pairwise vertex-disjoint finite cycles without a density estimate.
Taking adjoints preserves both minima and exchanges the two sides, including the lengths used in the cuts.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2140_v1.md#statement) | Both minimizations, (1) and (2), all three graph assertions for every input and the adjoint assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2140_v1.md#argument) | Whole proof, including rank exchanges, scalar and matrix cases, local relations, infinite partitions, component bounds and repeated cycle deletion. |
| [Finding](#finding) | [C400](../../claims/Yin_C_A0400_v1.md#decision-reviewed-controlled-trace) | Only (1) for a finite scalar group-ring idempotent on a torsion-free group, used to exclude finite canonical support when the size is one. |
| [Finding](#finding) | [C2020](../../claims/Yin_C_A2020_v1.md#shorter-full-rank-replacements) | Comparison only with the earlier two-piece row replacement test. |
| [Finding](#finding) | [C2103](../../claims/Yin_C_A2103_v1.md#cut-vertices-in-the-lift) | Comparison only with cut vertices for the whole lift under term and squared-degree minima. |
| [Finding](#finding) | [C2131](../../claims/Yin_C_A2131_v1.md#the-closed-walks) | Motivation for using the actual support of one column, without assuming any condition on the free-group multipliers. |
