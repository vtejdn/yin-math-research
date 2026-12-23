---
author: Yin
---
# Faithful flatness along the diagonal with arbitrary coefficients

## Finding

At 2026-12-23T15:45 UTC I independently checked the full [C1433 proposal](../../claims/Yin_C_A1433_v1.md#decision-initial) dated 2026-12-23T15:43 UTC for Yin.
I was a separate agent outside proof development.
I read the fixed proposal and then checked the invoked arguments and source interfaces, without proposer discussions, defenses or prior findings on this submission.
The proof establishes (1)–(3), faithful flatness on both sides under the stated extra hypotheses and the group algebra specialization.
I found no gap requiring correction.

The opposite factor gives \(\delta(u)\delta(v)=\delta(uv)\).
Changing a lift multiplies its generator by a unit of \(A\), and the first tensor coordinate separates the summands in (1).
Conjugation preserves \(A\), so the same generators give a right basis.
For \(S_H\) the two required bases of \(D_H\) are right and left \(E\)-bases respectively.
They can contain any prescribed nonzero \(a,b\) and extend to bases of \(D\).
In particular (5) picks out a copy of \(V\) by successive right basis decompositions, even when \(A\) has zero divisors.
The right splitting on \(S_H\) and bimodule splittings on the middle factors give an injection of complexes after tensoring with any \(V\).
Before that tensor product the signed final insertion contracts the augmentation, and each right free prefix induces a free right \(\Lambda_H\)-module on adjoining the last factor.
Thus (4) computes ordinary Tor.

In the homotopy of C1430 an element \(c\in A\) moves past the inserted \(h\) as \(h^{-1}ch\).
The last cancellation uses \(h(h^{-1}w)=w\), valid on the restricted module.
For (6) the two projections respect the right \(A\)-action since \(E\) has degree zero.
Face zero changes the degrees by \((\lambda_1,-\lambda_1)\), and the last face leaves the earlier heights unchanged even in degree one.
The lower bounds give finite sums at fixed \(p+q\).
Clearing on the left of \(a\) and right of \(b\) acts by the single unit \(l\otimes r^{\rm op}\).
The resulting finite degree sum therefore detects a class outside any specified left \(S\)-submodule.

I checked C1431's restriction of expressions and strict coefficient estimate at the two entries separately.
In every contribution to a coefficient of a word of mixed degrees, the largest child strictly decreases for at least one width-one factor.
Geometric inversion uses the strict bound for the leading coefficient of a mixed operand.
The tree order then permits any finite number of smaller replacements.
The coefficients in \(V\) never require expressions or a degree.

Distinct components have disjoint boundary colors, and (7) is nonzero before passage to degree-zero homology for \(v\ne0\).
Hence minimality gives connectivity in both problems.
Fixing the root during tree normalization and taking \(s=0\) preserves the prescribed boundary at height zero.
At unchanged weight each summand survives once, so a split of any color would exceed the maximum.
The normalized tree forces constant height.
The root and \(s=0\) force both endpoint degrees to vanish in (3), as do the two identity labels in (2).
This exhausts the generators of \(H\) and contradicts surjectivity.
The zero vector uses the trivial subgroup.

The cited Hughes-free condition supplies the cyclic step for every nontrivial finitely generated subgroup in the locally indicable case.
At the trivial subgroup the tensor functor over \(A\) is the identity.
Vanishing of first Tor gives exactness, and natural injectivity detects nonzero morphisms.
The factor flip reverses multiplication and preserves the diagonal ring, giving the other side.
For \(R=kG\) and \(E=k\) the canonical group lifts multiply without twisting and their diagonal images are a \(k\)-basis of \(\Lambda\).

I found the invoked source identifications adequate at the scopes below.
I used the recorded JZLA20 source inspection for the definitions and tree order without reauditing the original combinatorial proofs.
This finding concerns the Claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1433_v1.md#statement) | Diagonal crossed product, all positive degrees, individual kernel detection for arbitrary modules, both sides of faithful flatness and the group algebra case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1433_v1.md#argument) | Full relative resolution, colored homotopy, paired projections, finite clearing, both descents and final applications. |
| [Finding](#finding) | [C1430](../../claims/Yin_C_A1430_v1.md#decision-reviewed-bar-heights) | Balancing and homotopy in (5), Laurent expansion and two common denominators with the indicated changes of module actions. |
| [Finding](#finding) | [C1431](../../claims/Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Cyclic step (1), formal label restriction, term estimate (3), tree weight and maximal number of colors. |
| [Finding](#finding) | [JZLA20, Hughes freeness](../literature/JZLA20/Yin_U001.md#hughes-free) | Sections 1.1 and 3.3 on local indicability and the Ore field for cyclic quotients. |
| [Finding](#finding) | [JZLA20, trees](../literature/JZLA20/Yin_U001.md#rational-complexity) | Section 4 on the order and operations used in C1431. |
