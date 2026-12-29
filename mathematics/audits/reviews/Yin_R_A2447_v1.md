---
author: Yin
---

# Independent review of the two power sequences and cyclic pole graphs

## Finding

At 2026-12-29T22:59 UTC I independently checked the full statement and argument of [C2475 v1 through its initial decision](../../claims/Yin_C_A2475_v1.md#decision-initial), Git blob `70ea6703db347efa128570d566e82ca4df906364`, for Yin.
I worked in a separate agent context with no role in developing the proof.
I received the fixed proposal and its mathematical inputs without proposer discussion, defenses or prior findings on the proposal.
The persistence assertion, both estimates in (4) and both necessary graph tests hold under (1).
I found no substantive gap.

### Product and persistence

The malnormality and torsion assumptions give precisely the setting of C2283 for the ordinary case, the lift and the two residue rows.
Interpolating at all paired phases as in C2473 works for either order of the moduli because the two representations of \(S\) use only those arrays.
In particular \(cS=\lambda dP\) and (5) give \((\lambda d-cU)P\in R\).
At each actual root the nonzero row of \(P\) forces the corresponding first vector of \(\lambda d-cU\) to vanish.
Hence \(\lambda d-cU=Ya\) by cosetwise division and \(\lambda Q a^{-1}=c^{-1}Y+U a^{-1}\in M_1\).
This use of C2305 and the integral basis construction of C2281 require no finite generating set or length estimate.

In (6) the unwanted terms reduce to left multiples of \(QP^{n-1}\) and \(PQ^{n-1}\), which lie in \(T_{n-1}\) by commutation and induction from (5).
At a paired phase each selected fraction is a left multiple of the other member modulo \(R\), so both paired classes vanish at \(n=2\).
Vanishing propagates by right multiplication, so failure of persistence for the finitely many nonzero multipliers kills \(uP^{m+1}\) and \(vQ^{m+1}\) modulo \(T_m\) for one common \(m\).
Thus \(T_m S\subset T_m\), including \(Q^m S=\lambda Q^{m+1}P\).

Start the fixed matrix iteration at a late list entirely in the least eventual level \(j\).
The quotient permutation action bounds all coordinates by \(\exp(O(n+1))\) uniformly on the fixed disks and all branches, including the case of no variables.
Using \(P^nQ^n\) for \(|\lambda|<1\) and \(Q^nP^n\) for \(|\lambda|>1\) gives factors \(\lambda^{n(n-1)/2}\) and \(\lambda^{-n(n+1)/2}\), respectively.
Every branch fixes the rational multiplier, hence the bound becomes \(\exp(-\delta n^2+O(n+1))\) for some \(\delta>0\).
Integral reduction of the original words only takes integer combinations of products of \(2n+O(1)\) fixed scalars.
Their cleared multiplication matrices thus have linear degree regardless of the size of those integers.
Bounded Vandermonde inversion, clearing and Cauchy estimates including translation of centers preserve the quadratic decay.
Every integer coefficient then vanishes, contradicting minimality of \(j\), or the unit image of \(S^n\) for \(j=0\).

### Separation and uniform estimates

The finite transcendence basis embeds in \(\mathbb Q_p\) by successive avoidance of countable algebraic closures.
Extending this embedding to the coefficient field requires only finitely many algebraic elements over \(\mathbb Q_p\).
The field norm construction works since the normalized absolute norm is positive and continuous on the compact coordinate unit sphere.
Comparison with the coordinate maximum in the binomial expansion costs a fixed factor before taking roots.
Finite linear systems preserve the span tests under either scalar extension.
In the simple basis the moved powers contribute units or integral corrections, and a partial fraction division costs at most \(D\) per lost inverse.
Thus each decrease of level costs at most \(D/\rho=\epsilon\) in weighted norm, also for concatenations.

For algebraic separation, a new nonzero class at its least representing level has leading vector supported at \(H\) in the indicated phase by malnormality.
Its distinct coset translates are independent at that level and already span its whole orbit in the quotient.
Hence no cancellation adds a lower relation.
At each level the removed rows form a fixed finite-dimensional space per coset and phase.
Lifting a basis at \(H\) and translating gives a bound uniform over cosets by the ultrametric inequality.
This suffices at fixed \(i\) to subtract the top row of a limit and then the vanishing residual top rows of its approximants, descending through finitely many levels.

For the uniform bound the weighted shift minus a unit preserves the maximum on each infinite orbit by inspecting an endpoint of the finite set of maximizers.
The error in the group action therefore confines a primitive vector's maximum to its own phase at \(H\), since \(D\epsilon<1\).
On the chosen copy of \(G/H\) the translated columns have invertible diagonal and normalized error at most \(\epsilon\) on sequences tending to zero.
Geometric inversion gives a closed orbit span and a contractive projection clearing that copy.
The remaining coordinates are invariant under the permutation part, so projection leaves the error bound unchanged at each step.
For distinct phases and cosets the maxima are disjoint.
On the resulting orbit coefficients \(g-\alpha\) acts exactly by weighted shift differences off \(H\) and by \(\beta-\alpha\) at \(H\).
This proves (7) with the representative \(1\) at \(H\).

### Comparison and graphs

Right multiplication by \(Q\) of a representative within twice the quotient norm adds only the orbit span of the \(y_{n,\beta}\) to the leading term in (6).
For each \(p\mid t\), \(|\lambda|_p>1\), so (7) forces the matching class for all large \(n\), hence for all \(n\) by propagation of zeros.
The equality \(|k_n|_p\|y_{n,\alpha}\|=\|w_{n,\alpha}\|\) cancels the varying coefficient when passing to the quotient by \(T_n\).
The mixed products vanish there, giving the factor \(O(|\lambda|_p^{-n})\) for each sequence separately and the summed exponent in (4).

At full level the interior reductions are independent, with unequal neighbors on the trivial double coset giving zero.
Distinct phase lists cannot cancel, so a path to a cycle gives arbitrarily long products with an exponential lower bound untouched by \(T_{n-1}\).
This contradicts (4) in either graph.
In \(PQ^2=\lambda QS\) the term \(QP_\eta\) has level at most one by the divisibility above.
Thus every edge forces \(v_\beta=\lambda v_\eta\), precluding a cycle reachable from a nonzero value.
If all values vanish, persistence supplies a starting vertex with no reachable cycle instead.
In both cases a maximal path from that vertex ends at a vertex with no outgoing edge.
For \(|s|>1\) reversal has a denominator prime, preserves \(T_n\) and replaces the first sequence by \(x y_{n,\alpha}\).
The row indices change by the same bijection for both members, and the exchanged multipliers acquire the common factor \(\lambda^{-1}\).

I checked the cited mathematical inputs at their uses and found no missing substantive source there.
I relied on the fixed results at those scopes without reauditing their entire ancestry.
The finding gives necessary conditions and does not resolve the [A0006 v2 determinant questions](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2475_v1.md#statement) | All hypotheses, persistence, simultaneous estimates at every denominator prime, both pole tests and reversal. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2475_v1.md#argument) | Entire proof from the two leading power spaces through the graph conclusions. |
| [Finding](#finding) | [C2283](../../claims/Yin_C_A2283_v1.md#decision-reviewed-conjugate-residues) | Ordinary case, formal lift, residue arrays and specialization of the fixed list on the surviving quotient. |
| [Finding](#finding) | [C2473](../../claims/Yin_C_A2473_v1.md#decision-reviewed-finite-paired-lists) | Multipliers and principal parts with all paired phases selected in either order. |
| [Finding](#finding) | [C2305](../../claims/Yin_C_A2305_v1.md#decision-reviewed-conjugate-inverse-counts) | Interpolation in the two representations and the single inverse bound for the opposite denominator. |
| [Finding](#finding) | [C2281](../../claims/Yin_C_A2281_v1.md#decision-reviewed-double-coset-lengths) | Integral basis, permutation action and integral reduction of fixed words. |
| [Finding](#finding) | [C2303](../../claims/Yin_C_A2303_v1.md#decision-reviewed-separate-pole-sets) | Simple basis over the selected field, orbit structure and normalization at all double cosets. |
