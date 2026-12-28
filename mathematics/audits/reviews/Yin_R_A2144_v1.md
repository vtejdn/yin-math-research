---
author: Yin
---

# Independent review of the divergent logarithm near a torsion-free solvable marking

## Finding

At 2026-12-28T10:07 UTC I independently reviewed the whole [initial proposal of C2179 v1](../../claims/Yin_C_A2179_v1.md#decision-initial) for Yin.
I had no role in its development and received the fixed proposal, governing instructions and access to the mathematical inputs.
I read the argument and the relevant dependency passages without prior findings, development discussion or author defenses.
The statement and proof pass at the claimed scope.

### The marking and the two spectral edges

The diagonal vector is primitive, so every finite subgroup of \(K_p\) embeds into the rotation group.
The lamp sum in \(h^p\) is precisely the diagonal, whereas \(g^{-1}h\) is a single nonzero lamp of infinite order.
Thus \(|1-g^{-1}h|^2\le 2A\) gives injectivity and the square root bound by the arc length on the circle.
The column in [C429](../../claims/Yin_C_A0429_v1.md#halving-an-unknown-nullity) only needs that injectivity for the calculation here.
Reversing the products of its entries exchanges the law of \(1-f\) with that of \(yA^{-1}y^*\).
The two Gram operators have the same respective kernels as \(xx^*\) and \(yy^*\), and dominate one eighth of them.
Subtracting those atoms leaves at most \(O(\sqrt d)\) mass near the endpoints, uniformly because the number of nonidentity \(p\)-th roots within distance \(a\) of one is \(O(pa)\).
This also covers \(p=2\), when the endpoint masses exhaust the law.

In the [pair presentation](../../claims/Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances), commuting \(x,y\) give \(a=x\), and each remaining relation forces the recovered \(h_i=1\).
The infinite cyclic retractions ensure that separated lamps have exactly the desired cyclic word tests.
When \(p,N>2l+2\), the two sets of first-factor sites are disjoint, and the second-factor inner lamp indices in \([-l,l]\) stay distinct with a coordinate unused.
Consequently no nonzero diagonal relation can enter the test.
This proves the stated limit and exact finite moment agreement by expansion at the identity.
Restricted sums and extensions here preserve torsion-freeness and solvability in the limit.
Conjugating the displaced lamp changes only the marking at fixed \(p\).

### Localization and the integral realization

The [triangular word equations](../../claims/Yin_C_A2174_v1.md#two-decisions-at-one-interval-length) have unitary diagonal pivots and boundedly many bounded entries.
Their elimination gives identity off \(j=N\) in the original coordinates and the embedded input there.
The graph lift keeps those coordinates, and the inverse changes of variables are uniformly bounded.
This gives both directions of (4) by [spectral dimension comparison](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).

Product trace and the vanishing trace of nonzero shifts justify the origin formula even for the nonabelian lamps, since the only lamp observable used at each site of (5) is \(f\).
At a zero boundary the two tests have separate output slots.
An interior boundary kills the adjacent input in the kernel, and two zero boundaries leave exactly \(M_j\) on the final coordinate, including \(j=0\).
The norm of the lift is \(\sqrt{2(j+1)}\) times the norm of that coordinate.
Summing origin diagonals over the positions gives one block trace with weight \(p^{-N-2}\) in (6).

For (7), the long intervals cost \(O((L+1)2^{-L})\) and the two incident edges cost \(O(\sqrt d)\).
The spectral restriction is charged only at final vertices, so it has no factor \(N+1\).
The remaining interior boundaries have the adjacent input zero or guard multiplier at least \(d/2\).
With two zero boundaries the accumulated deviations from unitary propagation in each column are at most \(\sqrt L\) times the assigned output norm.
The final test then costs \(O(\sqrt{L+1}/d)\) in estimating the last input, and summing over vertices gives (8).
One may discard the mixed tests at interior boundaries because the guard slots on the two sides are distinct.
The restrictions are equivariant, and \(u(L+1)/d\to0\) excludes a nonzero intersection with the small spectral space.
In the limit all boundaries are interior almost surely.

In the integral realization the triangular pivot is invertible on affiliated columns, so the closed graph comparison of C448 applies without a bounded inverse.
Each low-\(A\) restriction on an auxiliary or a residual loses at most \(O(\sqrt r)\) dimension.
The restricted residual belongs to the domain of \(A^{-1}\), and \(x^*z=Aq-e\) therefore does too.
Only \(xq\) feeds the subsequent operations, so errors accumulate through contractions and fixed bounded maps at cost \(O(E/r)\).
For \(r=t^{1/4}\) the term \(O(t/r^2)\) in the full input bound can be absorbed.
Projection onto the original input is bounded below by a constant times \(r\), leaving threshold \(O(t/r^2)=O(t^{1/2})\) for \(Z\) and loss \(O(t^{1/8})\).
Putting \(t=\sqrt u\) gives exactly (9), with constants uniform in \(Q,p,N\) at fixed input words.
The change of scale in either tail only rescales and translates the logarithmic integration variable.

### Two uses of the circuit construction

I checked the use of [C1396 (3)–(13)](../../claims/Yin_C_A1396_v1.md#a-marker-from-positive-contractions) with trivial central subgroup and the supplied contractions.
Degree rotation still gives actual inverses, and the [first return identity](../../claims/Yin_C_A0735_v1.md#one-position-per-period) requires only commuting periodic projections and an infinite-order shift.
Constant weight excludes any interior coordinate from the selected address event.
The permutation units act exactly there, and conditioning on the time endpoints gives uniform bits even at \(\theta=1/2\).
The [two list constructions](../../claims/Yin_C_A0491_v1.md#an-operator-with-fixed-formulas) retain free bases by projection to the fresh free factors.
The [gate and copy equations](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) preserve injectivity and lift the input small spaces regardless of torsion.
On full time orbits the last cut makes the lower correction nilpotent and the inverse shift cancels the accumulated shift.
The Schur complement on starting strings is the negative of the padded input times the injective circle factor, with identity on the other selected strings.
The [actual realization in C1394](../../claims/Yin_C_A1394_v1.md#retaining-the-small-positive-spectrum) thus retains injectivity and the lower bound.

Finite subgroups lie in the base for torsion-free acting quotients and fix vertices for the free product, amalgam and HNN trees.
The pair diagrams embed stage by stage by the free retractions in C447, so a finite subgroup is already present at a finite stage.
Together with products and subgroups these steps preserve the elementary abelian \(p\)-group condition.
No passage to a finitely presented overgroup is needed.

For odd \(p\), the hyperplane differences have trace \((p-1)p^{-2k}\) each and are orthogonal with sum \(1-e_D\).
Their number is even, giving the required equal masses arbitrarily close to one half.
At \(p=2\) strictness of the address inequality suffices directly.
The original polynomial size and exponent in [C1114 (2)](../../claims/Yin_C_A1114_v1.md#effective-small-spaces) yield the loss at most \((H+1)\varepsilon\) in the first circuit estimate.
Taking the first admissible scale in the geometric sequence costs the further exponent \(-\log_2(\theta)/D_0\), leaving more than \(\gamma\).
For the second use, the address mass \(2/p^2\) and all the factors in C1396 (9) are positive for the single padded matrix at that prime.
No asymptotic efficiency estimate is needed there.
The two-site block, the rational formula on \(K_p\), and the list instructions are fixed, while varying powers enter as group labels.
Hence this step fixes the word matrix across primes.
The graph of [C2013 (2)–(3)](../../claims/Yin_C_A2013_v1.md#statement) with modulus two and parameter one keeps the input coordinate and multiplies its residual bound by at most \(2\|F\|\).
It supplies identity augmentation on a torsion-free extra factor.
Restriction to the marked subgroup preserves the laws by right cosets.

Thus the large-\(t\) threshold in (1) may depend on \(p\) alone, and the fixed input size bounds the last term of (9) as in (2).
The lower tail has divergent logarithmic integral for every finite \(p,N\), whereas the power bound is integrable at the limit.
This proves failure of openness in the full marked space and leaves the torsion-free determinant question open.

I found no missing source input in the argument at these interfaces.
I used the cited results at their indicated scopes without auditing their full dependency chains, external literature or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2179_v1.md#statement) | All quantifiers, fixed matrix and markings, finite subgroups, marked limit, injectivity, (1)–(2), (9) and the conclusions on logarithms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2179_v1.md#argument) | Whole proof including (3)–(9), both circuit applications, augmentation and all declared dependency interfaces of the initial decision. |
