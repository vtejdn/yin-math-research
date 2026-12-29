---
author: Yin
---

# Endomorphisms at the sup norm endpoint and contractive actions on sequence spaces

## Finding

At 2026-12-29T17:11 UTC I found all three assertions of [C2391 v1](../../claims/Yin_C_A2391_v1.md#statement) proved at their stated scopes.
Yin is the record author.
I performed the initial independent review in a separate agent context outside proof development.
I received the fixed Claim, the Task scope and the dependency references without development discussion or prior conclusions on the Claim.
I checked the whole statement and argument at Git blob `664561aba9ee997516f5b1c3ea642726c299b9b2`, prepared against `f2568561eb0168fedcfea81202deaf3a9ea0b68a`, and followed the mathematical inputs directly.
This covers the sequence space application of the base and analytic modules in A0009 v6.
The rest of the Task and its completion remain outside this finding.

### Recovering the coordinates

The arrow condition of C2346 gives precisely the unital ring maps in the reverse direction.
Indeed, on a pair related by left translation by \(h(u)\), the inclusion tests \(x(h(ua))=x(h(u)h(a))\) for every additive character \(x\).
In the forward direction right translation intertwines with pullback.
No continuity or scalar preservation of the ring map enters this correspondence.

I checked the uses of C2390 v1 at blob `d63c4dd5eb69c4891704b09277008228f5aad23f`.
The block compression argument bounds the additive map even at infinity, so continuity gives real linearity.
The operator \(\rho(\mathrm i I)\) commutes with the image and has square \(-I\), giving the two signs.
On a nonzero sign space the extension \(\pi(T)P\) is multiplicative since \(P\) fixes \(Y\).
Its kernel, if nonzero, would contain every rank-one operator.
The almost disjoint projections would then have nonzero images with uniformly bounded finite signed sums, impossible by testing each ambient coordinate.
Here C2390's square sum bound follows from phase tests on a common finite partition and the second and fourth sign moments, giving \(\sum\|f_i\|^2\le3C^2\).
The same bound for disjoint blocks of the \(h_i\) forces the unconditional Cauchy criterion.
Deleting finite overlaps leaves \(r_A\) unchanged, so their signed sums cost at most \(2C\).
One set \(A\) works for every coordinate, and \(Vy=0\) forces \(\pi(E_{ii})\pi(U)y=0\) for every \(i\).
Thus \(\pi(P_A)\pi(U)y=0\) coordinatewise, and \(LP_AU=I\) proves injectivity of \(V\).

For (2), composing the signed sum of the \(g_{ij}\) with the image of the corresponding norm-one column gives \(Nf_i\).
The common partition and Cauchy–Schwarz therefore give total cell maxima at least \(N\|f_i\|/(4C^3)\) for each \(i\).
The probability of selecting a designated maximum alone is \(N^{-1}(1-1/N)^{n-1}\ge1/(2N)\).
Averaging the other signs preserves that contribution as a lower bound on the expected absolute value.
The selector bound contributes one further factor \(C\), giving \(8C^4\) in (2) and \(8C^5\) after testing \(hA_i\).
In particular \(W\) sums absolutely at each coordinate into \(X\).
Only \(PW\) needs to take values in \(Y\).
Every coordinate of \(VPW-I\) vanishes on \(c_0(Z)\), so removing finite overlaps and aligning phases bounds the finite sums of its restriction norms by its norm.
The countably many separating coordinates allow a single infinite set on which all these restrictions vanish.
Inserting there, applying \(PW\) and restricting by \(\pi(L)\) gives a bounded right inverse on every bounded sequence.

### Averages and similarity

A common closed separable span supports any countable list of bidual elements in \(Z^\diamond\), hence also their norm limits and bounded row averages.
Every bounded family of scalar rows defines an operator on \(X\), so multiplication proves (4) even for rows vanishing on \(c_0\).
For (5), the averaging map from \(X^*\) to \(Z^{**}\) is weak star continuous because its tests are the sequences \((f(z_j))_j\).
Within each convex basic neighborhood of \(\mu\) the finite rows in the prescribed closed ball still approximate \(\mu\) in the weak star topology.
Separating the resulting convex set of vector sums from the open ball of radius \(\|w\|+\eta\) would give a norm-one functional with real part at \(w\) at least this radius.
The two strict bounds permit rational approximation.
The resulting countable family satisfies \(|\mu(x)|\le\sup_i|a^i(x)|\), which justifies the factorization through a contractive row.
Substitution in (4) gives (5) as \(\eta\) decreases to zero.

Restriction to the common separable span followed by evaluation on its dense unit ball sequence gives simultaneous presentations with \(\|\nu_i\|\le\|w_i\|\) by Hahn–Banach.
Interleaving realizes differences of presentations, so (5) gives a well-defined bounded linear \(Q\).
Coordinate rows give \(QJ=I\).
Applying (4) to a common presentation yields (6), and conversely averaging \(w_i-JQw_i\) in the kernel gives (6) and hence multiplicativity.
Extraction in this unital model recovers the original pair.
On each sign space the \(E_{1i}\) force a complex-linear intertwiner to act coordinatewise by its first range map \(D\).
Since \(D\) and its inverse preserve separable subspaces, \(D^{**}\) maps \(Z^\diamond\) onto \((Z')^\diamond\).
The presentations test \(DQ=Q'D^{**}\) everywhere on \(Z^\diamond\), equivalent to \(D^{**}K=K'\) since \(D^{**}J=J'D\).
Splitting off a scalar from nonzero \(Z\) leaves a complemented remainder whose bounded sequence space is complemented in \(X\simeq\ell^\infty(X)\).
Reindexing the countably many copies absorbs this remainder into \(X\).
This realizes either single sign and their sum, with both signs zero excluded by unitality.

### Preduals and contractivity

Restriction to \(E\) gives a stable kernel.
For \(f\) at distance \(d>0\) from \(E\), the restriction to \(F_j^\perp\) has norm at least \(d\) since \((F_j^\perp)^\perp=F_j\).
The resulting unit ball subsequence converges pointwise to zero on \(E\) by density, while its limiting value at \(f\) has real part at least \(d/2\).
An extension of the limit thus separates \(f\) from the annihilator of \(K\).
This recovers \(E\) and makes restriction of \(D^*\) and passage to the adjoint of a predual isomorphism work in the two directions.

The dyadic level pairings give exactly the averaging relations and the sup norm on the dual.
Using one absolute level for both children makes those relations hold after applying the fixed extension of the limit, which kills finite initial errors and fixes convergent averages.
The disjoint subtree prescription has a contractive left inverse by root restriction, so the complemented copy of \(X\) yields \(Z_d\simeq X\) by absorption.
The first \(m\) digit signs are orthonormal at level \(m\), giving the uniform square sum bound for their evaluations and hence weak convergence to zero.
Their norms stay one, whereas disjoint block approximation and a single choice of phases force weakly null sequences in \(\ell^1\) to tend to zero in norm.
Thus the preduals distinguish actions agreeing on all matrix units.

For contractive maps both a phase and its inverse remain contractions.
Differentiation at zero tests reality on norming pairs.
At \(p=1\) varying the functional tests the entire column, and at \(p=\infty\) varying the vector in the kernel of a coordinate tests the entire row, including its possible singular part.
For \(1<p<\infty\) the two powers \(r,r^{p-1}\) force the off-diagonal entries to vanish except at \(p=2\), where they give selfadjointness.
Applying these tests first to the scalar phase and then to individual coordinate phases gives the isometric sign and range decompositions.
For finite \(p\), approximating the vector in \(x\otimes f\) by finite truncations places every finite rank image in the closed span of the matrix unit ranges.
If that span were proper, the quotient would give a nonzero separable representation killing the finite ranks, excluded by C2390.
Truncating \(Te_i\) suffices for the column formula even at \(p=1\).
At infinity injectivity of \(V\) rules out unused coordinates.
The inverse matrix units are contractions on the respective ranges, so the coordinate identifications are isometric.
Now (5) gives \(\|Q\|\le1\), and the scalar sup summand in the bidual forces \(\delta Q(w)=w(\delta)\) by the phase test.
This recovers exactly the separate copies, selecting the \(\ell^1\) predual at infinite multiplicity and excluding the dyadic pair under bounded similarity.
Every listed sum preserves the operator norm, and the two first ranges determine its ordered multiplicities.

### Source checks

I verified the applicable textbook statements in Conway, second edition, without auditing their original proofs.
Corollaries III.6.5 and III.6.7 give extension and norming, and Theorems III.13.1–2 apply to the closed complementary summands of the Banach space \(Z^\diamond\).
Theorems IV.3.7 on the underlying real space, IV.3.13 and V.1.3 justify the two separations and the weak star tests.
Proposition V.4.1 applied to \(\ell^1\) also gives the row density after finite truncation.
For the dyadic comparison, I checked Bessel's inequality I.4.8 and the Schur property in Proposition V.5.2, p. 135, the latter proved locally by blocks.
Schlumprecht's proof of Theorem 5.4.2 on p. 133 supplies a comparison for the reindexing argument with finite exponents and \(c_0\).
The sup sum calculation is proved directly in C2391.
I found no unresolved source dependency in these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2391_v1.md#statement) | All definitions and assertions on ordered pairs, predual equivalence, the example and contractive endomorphisms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2391_v1.md#argument) | Entire proof including (1)–(6), both directions of realization and similarity, the dyadic distinction and every exponent. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Base arrows and the Banach specialization on this sequence space family only. |
| [Finding](#finding) | [C2346](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Unital endomorphisms as contravariant spectral arrows and the inclusion test. |
| [Finding](#finding) | [C2390](../../claims/Yin_C_A2390_v1.md#decision-reviewed-sequence-space-arrows) | Blocking, sign splitting, finite partitions, square sums, kernel dichotomy, finite-exponent density and columns. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Banach and Hilbert space inputs and additional textbook locators checked above. |
| [Finding](#finding) | [Sch23](../literature/Sch23/readme.md#yin) | Comparison to the countable decomposition in §5.4, p. 133. |
