---
author: Yin
---

# Finite commutations for signed lamp visits

## Finding

At 2026-12-31T12:08 UTC an isolated agent for Yin independently checked the entire statement and argument of C2736 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the specified dependency passages and the contract for scope, without prior findings or development dialogue.
The argument establishes (2), including its finite algebraic form and the stated marked-group consequences.

Moving \(H\) to the right translates indices on the left and gives the semidirect product, since the maps on \(H,x,y\) and on their indexed conjugates are inverse.
Between two inverse letters, an occurrence of the same generator or of a noncommuting generator cannot escape that interval by interchanges.
Disjoint deletions commute even for interlaced pairs, and overlapping deletions leave the same signed letter movable across both intervening blocks.
Length induction therefore gives unique reduction modulo interchanges.
The order within either type is fixed, so deleting a given possible first letter leaves a unique class.
These checks use the local proof of the word rule.

On each right coset the \(H\)-action is a copy of the regular action, with the original trace on the identity coset.
At full length, each ordered list determines the successive \(H\)-increments in (3) uniquely, and only finitely many orders occur.
Replacing one coefficient at a time is valid since
\(\|P(a-a')Q\|_2\le\|P\|\|Q\|\|a-a'\|_2\)
for fixed remaining factors.
This proves (3) and vanishing above the visit count even for infinite Fourier supports.

Removing the prescribed Fourier entries contributes at top length only to allowed classes.
For one visit the remaining coefficient vanishes at every \(g\) with endpoint \(gk\), so independence for each sign forces every tail coefficient at \(k\) to vanish.
For longer tails, a first cancellation with the prefix requires the inverse prefix to be initial in the tail.
Otherwise the possible second start at \(gs\) has relative endpoint \((gs)^{-1}gk=s^{-1}k\) and its residual class is translated back by \(s^{-1}\) in the original relative coordinates.
The commutation condition is \(s\in S\) for an \(x\)-prefix and \(s^{-1}\in S\) for a \(y\)-prefix.

Write \(R_s v(g)=v(gs)\), corresponding to right multiplication by \(s^{-1}\).
The cross inner products for finite supports \(E,F\) vanish outside \(E^{-1}F\).
Approximation of the two finite orthonormal bases gives (7) uniformly in the tail and endpoint, as in C2051 (5).
If \(F+R_sG=p+R_sq\) with \(p,q\) supported on the two prescribed sets respectively, then \(F-p=R_s(q-G)\) belongs to the intersection in (7).
Outside the finite exceptions this gives \(F=p=0\) by the earlier removal.
Independence gives the required support for each tail separately, including when the opposite family is empty.

After applying extraction at smaller degree to the \(x\)-starts, cancellations lower degree and interchanges give displayed \(y\)-starts.
Reapplying the support argument to these starts and extracting \(g\in D_\rho s^{-1}\) leaves only commuting pairs with both starts outside \(D\).
At top length both are available and exhaust the possible starts.
The residual sum thus has zero top coefficients everywhere.
For this sum the other displayed type is absent, so (6) vanishes even on classes with two starts.
At full tail length only classes admitting an initial cancelling letter remain, so the smaller-degree induction applies with that single prescribed letter.
This avoids a circular invocation at the same degree.
Descent with \(D=\varnothing\) ends in the faithful coefficient algebra, and taking finite unions of relations over the rewrites and matrix entries proves persistence for every superset.

In the two successive amalgams cyclically reduced words of syllable length at least two have reduced positive powers by the normal form cited in C377 v4.
The vertex groups are torsion-free at each step.
For finite \(S'\) one can choose words for its elements and add finitely many relators, meeting C413's universality hypothesis.
Each marked word tests finitely many commutations, and pointwise membership eventually includes all of \(S_0\).
Bounded inversions confined to \(M_H\) preserve the coefficient hypothesis.
This review covers the cited interfaces, with no separate audit of the underlying publications or background links.
The conclusion concerns exact vanishing of the specified expressions and supplies no determinant estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2736 v1 statement](../../claims/Yin_C_A2736_v1.md#statement) | All hypotheses and conclusions, including matrices and marked groups. |
| [Finding](#finding) | [C2736 v1 argument](../../claims/Yin_C_A2736_v1.md#argument) | Whole proof, including signed reduction, coefficient limits, extraction and finite descent. |
| [Finding](#finding) | [C2051 v1](../../claims/Yin_C_A2051_v1.md#separating-translates-on-a-finite-union-of-cosets) | Right translates in (5) for two finite-dimensional spaces of bounded coefficients. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Reduced-word normal form for the one-edge amalgams. |
| [Finding](#finding) | [C413 v1](../../claims/Yin_C_A0413_v1.md#statement) | Embedding of recursively presentable torsion-free groups in the fixed group. |
| [Finding](#finding) | [C413 v1 argument](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Scope of the cited universality theorem and the presentation convention. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
