---
author: Yin
---

# Do finite commutation relations suffice for a rational identity using two types of lamps?

On 31 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
The zero test of [C2731](../claims/Yin_C_A2731_v1.md#three-consequences-which-also-suffice) can be attacked using only nonhomogeneous path cancellations.
For a rational expression with uniformly bounded inverses, the auxiliary square \(A\) in C2731 (7) can be replaced in the inverse by
\[
            A^{-1}=(qI-(qI-A^*A))^{-1} A^*
\]
for a fixed large integer \(q\) and a common bound \(\|qI-A^*A\|<q\).
Compare [L95, Proposition 3](../ledger/Yin_L_A0095_v1.md#formal-noncommutative-rational-series-convergent-quotient-realizations-radial-limits-and-geodesic-sections).
If cancellation is separate at each power, the first \(m\) powers for \(m\) states suffice under integer ranks.
The span of the reachable columns must stabilize in these \(m\) steps.
Thus in this case vanishing is forced by finitely many word tests at any integral-rank sample.
The delegated two-visit separation and the signed extension are in [C2736](../claims/Yin_C_A2736_v1.md#statement).
I now treat all finite numbers of visits and combine this with the finite-dimensional stabilization.

## A finite extraction

Use two types \(x,y\) of positive visits at sites in \(H\), with no relations within a type and commuting different types in the limit.
For \(S\subset H\) impose only the commutations between \(x_g\) and \(y_{gs}\) for \(g\in H,\ s\in S\).
For any fixed lists of ordered \(x\)- and \(y\)-positions and a final site, sum coefficients of all shuffles of the two lists.
Allow any finite sum of products \(a_0 u_1 a_1\cdots u_n a_n\) with \(a_j\in\mathcal N(H)\) and \(u_j\in\{x,y\}\).
At fixed first positions \(g,h=gs\), write the two first-letter parts as
\[
                     \sum P_a(g)R_a+\sum Q_b(h)T_b
\]
where the two families of first coefficient functions are each linearly independent.
The tails depend on the remaining positions and endpoint relative to the respective first position.
At fixed \(s\) and fixed relative data vary \(g\).
By [C2051 (5)](../claims/Yin_C_A2051_v1.md#separating-translates-on-a-finite-union-of-cosets) the first coefficient spaces have disjoint translates for all but finitely many \(s\).
If the total is zero, every \(x\)-tail is supported on first \(y\) positions in a fixed finite set.

If the total is supported on **absolute** first \(y\) position in a finite set \(D\), the same reasoning works upon adding the point functions on \(D\) to the \(Q\)-space.
Thus each \(x\)-tail is supported on **relative** first \(y\) positions in some finite set \(F\).
In the original total restricted to \(h\in D\), the \(x\)-first part consequently only uses \(g\in D F^{-1}\).
By induction on visits, rewrite each such tail in the limiting group with \(y\) first at a fixed relative site.
Now the restriction to \(D\) is finite on those first two positions, so one can interchange them and rewrite the whole total with \(y\) first and finite initial support.
This proves extraction in the limit, without any requirement to truncate ordinary motion in \(H\).

## Transferring a zero

Apply extraction to each \(x\)-tail of a zero total.
The rewrite is itself an equality on fewer visits, hence holds already for finite commutations by induction.
The first interchange now uses only the finite relative positions from those tails, even though \(g\) itself is unrestricted.
The result starts with \(y\).
Use linear independence of its initial coefficient vectors to see that all new tails vanish separately, and apply the same induction.
No sense of independence between separate heights of a resolvent on \(H\) is used.

## Signed visits and arbitrary subsets of commutations

Use reduced words modulo interchanging commuting distinct generators.
Two words of maximum possible length represent the same group element exactly when these interchanges suffice.
Suppose the degree \(n\) expression has all its terms at reduced length \(n\) supported on words admitting one of finitely many prescribed initial oriented lamps \(D\).
When \(D\) is empty there are no terms at that length.
The desired stronger induction statement rewrites the expression with only those first lamps, up to terms of lower degree.
The identity must be valid after keeping only some finite subset of the specified commutations.

First extract the terms whose displayed first lamp lies in \(D\) by truncating the initial coefficient at finitely many group positions.
They already have the right form and subtracting them preserves the support condition.
Separate an \(x\)-first tail by translating the complete reduced word.
A tail beginning with an inverse of the initial visit at the same site can instead cancel.
In all other cases, the first \(x\) can be exchanged only with a \(y\) that is initial in the tail and commutes with it.
The previous translation argument applies to the two possible initial visits of a reduced word, adding point functions for the permitted positions of **both** possible first letters.
The truncated coefficients vanish on their respective permitted positions, so independence off the finite set gives vanishing everywhere.
Thus each such tail has a finite list of permitted initial letters, either an inverse that cancels, or a commuting \(y\) at a finite relative position.
By induction on degree one may rewrite it in that form, and interchange or cancel the first two lamps.
Now the remaining top terms all start with type \(y\).

For this single type, no first \(x\) contributions can hide an output.
At zero prescribed support, a tail can then contribute only through a cancellation, which is handled by the induction on degree.
For general \(D\), again remove visible allowed \(y\) positions.
After rewriting the tails as before, any remaining noncancelling pair starts with \(y_g x_{gs}\) for finitely many relative positions \(s\).
Retain only those \(g\) for which the second visit is allowed at \(gs\) and swap the pair.
Every unretained top term has no possible prescribed start, so the remaining single-type expression has zero coefficients in degree \(n\).
Use the single-type zero case just proved.
Finally descend on \(n\) when the full expression is zero.
All steps involve finitely many commutations.

For application to an expression with infinitely many visits and a genuine absolute majorant, replace \(x,y\) by \(1+t x,1+t y\) and expand inverses near \(t=0\).
If this is legitimate in an absolutely convergent group algebra, finitely many resulting coefficients can be tested using the finite-visit assertion.
To return to the original generators use \(1+t(x-1),1+t(y-1)\) instead, which also makes the specialization at one exact.
For merely bounded inverses the proposal needs additional input at the trivial lamp representation.
The rank route using the normal free subgroup is in [D306](Yin_D_A0306.md#a-more-direct-argument).
