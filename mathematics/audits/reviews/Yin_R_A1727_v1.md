---
author: Yin
---

# Independent review of label concentration and the projected logarithm in C1767

## Finding

At 2026-12-24T20:30 UTC an isolated agent independent of proof development checked the whole [initial submission of C1767](../../claims/Yin_C_A1767_v1.md#decision-initial).
The agent read the fixed statement and argument, the submitted proof of C1766 and the cited mathematical inputs at their uses, without proposer discussion, defenses or prior review findings.
The proof establishes all the stated conclusions, with the last linear lower bound conditional on C1490 (1).

### Chains in the cover

The tree translations of C1762 preserve singular laws, and restriction to the label subgroup gives copies on right cosets with the original trace on the identity coset.
The collected terms give a simple connected cover after restriction.
C1368 excludes a noncyclic torsion-free virtually cyclic subgroup, so every retained block has an infinite cover satisfying C1766.

I checked the successive cuts in C1766 including their use of [C1761](../../claims/Yin_C_A1761_v1.md#finding-a-translation).
At any finite integral width \(R\ge1\) the displacement lower bound \(14R+10-10R>0\) and a finite band give finite index by freeness.
Thus the original cover admits the third arm at arbitrary distance from the line.
After a cut the stabilizer still has finitely many orbits in an infinite component, so moving midpoints gives an intrinsic line.
The shortest path to an incident cut can continue into at least \(h+4\) deleted internal vertices when needed.
Even using \(h+1\) edges leaves three internal vertices unused, excluding contact from the far end, including a return to the same endpoint.
Replacing the middle of two line contacts by the first branch vertex preserves geodesicity and leaves at least \(h\) branch edges.

For \(6\le i\le h-10\), a further neighbor in the component meeting the branch would force \(i\le4\) by intrinsic distance.
A neighbor outside it lies on a cut chain and the unused length prevents contact from the opposite direction.
At most two line contacts contribute, both within the tree.
Two contacts are two steps apart, so the modulus ratio \(2\) and the edge bound \(\sqrt{5/2+2^{-t}}<8/5\) leave at least \(2^{-i/2}/5\).
Against the three tips' total squared loss at most \(9\cdot2^{-h}\) and input mass below four, this gives an excess at least \((2^{10}/25-9)2^{-h}/4>2^{-t}\).
The resulting \(h-15=t-20j+1\) degree-two vertices project without repetition since the degree-two part of the quotient consists of paths and the projection preserves incident edges.
Restoring each cut chain except for one internal edge adds only finite paths to finite components of bounded degree.

The local cut number is at most its position in the combined list.
Thus the first \(q\) cuts use at least \(qt-10q(q+1)\) distinct interior vertices, ruling out \(q=k\).
In every uncut component the closed products at a root form a subgroup contained in a finite fiber of the lifted component, hence trivial by torsion-freeness.
Extending the forest to a tree leaves only cut labels as possible generators.
This proves the generator bound also for complex weights and forces at least two cuts if any noncyclic block remains.

### Arithmetic and singular laws

On each selected column the two rows are distinct by the chain length, and the integral weights must be units since the squared column norm is below five.
Each entry of \(DY^*QY\) has at most four contributions bounded by \(D\) before collection, giving both size estimates.
The Gram determinant on a maximal independent set of columns clears every entry of \(Q\).
Cauchy–Binet bounds it by the product of the positive squared singular values of \(X\), at most \(5^{\rho(X)}\), with empty product one.

For \(S=[X,QY]\) and the right shear \(V\), the rank follows from \(S^*S=X^*X\oplus A/D\).
C347 applied with \(D\) there equal to \(V^{-1}\) gives the inverse shear metric on \(\ker S\) since the shear has logarithm zero.
Padding contributes only identity to this metric.
The image of \(Z\) is orthogonal to \(\ker X\), leaving precisely the correction \(E\) of (4).
The singular value measures of \(ZK\) and its adjoint agree off zero, and \(ZKZ^*\le5X^\dagger(X^\dagger)^*\).
Adding the resulting bound to \(\mathcal P(X)\) gives at most \(\tfrac12\sum_{\sigma>0}\log(\sigma^2+5)\le\tfrac12\rho(X)\log 10\).
All additive corrections are finite, so the metric identity preserves negative divergence.

The cyclic minor calculation gives integral rank and a finite nonnegative logarithm for every integral cyclic block, including ordinary and rank-zero blocks.
A nonzero projected column has rank one by the same rank test on its single generator.
When the projected rank is at most one this column therefore supplies the entire extra rank.
Above each positive threshold the larger Gram operator's spectral projection is injective on the smaller operator's upper spectral space by the quadratic form inequality.
Equal positive masses then give the claimed comparison by lower truncation of the logarithm.
For zero projected rank (4) suffices directly.

### Parameters and sources

At \(k=2\) the vertex bound is \(2\lfloor d/2\rfloor+40>d\).
For \(d=2N\) rationalizing the threshold difference with denominator below eight gives the strict bound \(2^{-N-53}\).
With \(a=c/(2\log 2)\) and \(ka>1\), the vertex bound holds eventually and \(2^{-\lfloor ad\rfloor}\ge e^{-cd/2}\) absorbs the squared norm error.
C1490 (1) would apply at \(n=p,\ s=4p^2\), with both \(\log(2+\|A\|_{\ell^1})\) and \(\rho(A)\log D\) bounded by \(O_c(d)\).

The cited interfaces suffice at these scopes.
In particular C1762 supplies its cover construction and circle calculation independently of its global threshold, and the proof adapts C1487 directly to rectangular matrices and the new norm bound.
I found no missing substantive source at the checked uses.
This review covers neither a proof of the height hypothesis nor completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1767 statement](../../claims/Yin_C_A1767_v1.md#statement) | All hypotheses and conclusions, including complex weights, divergence, low rank and the conditional bound. |
| [Finding](#finding) | [C1767 argument](../../claims/Yin_C_A1767_v1.md#argument) | Whole proof, constants and dependency interfaces. |
| [Finding](#finding) | [C1766 initial submission](../../claims/Yin_C_A1766_v1.md#decision-initial) | Successive chain lengths, disjoint interiors and finite components after single edge cuts. |
| [Finding](#finding) | [C1762](../../claims/Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Tree translations, regular covers, cyclic rank and logarithm. |
| [Finding](#finding) | [C1368](../../claims/Yin_C_A1368_v1.md#decision-reviewed-cyclic-edges) | Torsion-free virtually cyclic case. |
| [Finding](#finding) | [C1487](../../claims/Yin_C_A1487_v1.md#decision-reviewed-ordinary-columns) | Gram denominators and kernel calculation as adapted here. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of metric under the right shear, including negative divergence. |
| [Finding](#finding) | [C1490](../../claims/Yin_C_A1490_v1.md#statement) | Assertion (1) as an explicit hypothesis only. |
