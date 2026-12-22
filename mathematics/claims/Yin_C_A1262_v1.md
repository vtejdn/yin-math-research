---
author: Yin
---
# Attainment of opposite-square fits detects bounded matrix size

A bound on the sizes of matrix units inside a von Neumann algebra has two consequences for its spectrum of weights.
One can solve every opposite-square fitting problem of finite cost in the algebra.
Also, the squared distance between the projections of two states grows at most linearly with their predual distance.
Either conclusion characterizes the same class of algebras.

I obtained this criterion for Yin on 22 December 2026 UTC for the [weight and operator space tests of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
The obstruction to attainment already occurs with a single normal state used in both terms of the fit.

## Statement

### Two tests for subhomogeneity

Let \(\mathcal M\ne0\) be a von Neumann algebra.
Write \(d(\mathcal M)\) for the supremum of the integers \(n\) for which \(\mathcal M\) contains a system of nonzero \(n\times n\) matrix units.
Their diagonal sum may be smaller than the identity.
Use \(\infty\) for an unbounded supremum.
For normal weights \(\varphi,\psi\), a scalar \(c>0\) and \(y\in\mathcal M\), use the cost
\[
           C_y(x)=\psi((y-x)^*(y-x))+c\,\varphi(xx^*)
                  \qquad(x\in\mathcal M).                           \tag{1}
\]
For states use [the projections and distances of C1261](Yin_C_A1261_v1.md#statement), so
\(\delta=\|\varphi-\psi\|\) and \(D^2=\|P-Q\|_{2,\tau}^2\).

The following are equivalent.

1. \(d=d(\mathcal M)<\infty\), equivalently \(\mathcal M\) is a finite direct sum of \(M_k(Z_k)\) with abelian von Neumann algebras \(Z_k\) and \(k\le d\).
2. For every choice in (1) with finite infimum there is a minimizing \(x\in\mathcal M\).
3. There is a minimizing \(x\in\mathcal M\) for every \(y\) when \(c=1\) and \(\varphi=\psi\) ranges over normal states.
4. There is a constant \(L<\infty\) with \(D^2\le L\delta\) for all normal states on \(\mathcal M\).

For finite \(d\), take \(L=\lceil\log_2(2d)\rceil\).
In item 2 a minimizer can be taken with \(\|x\|\le L\|y\|\).
Both logarithmic orders are necessary as \(d\) grows.
For \(d\ge2\), including infinity, and \(0<\delta\le2\), the supremum of \(D^2\) for states at that distance satisfies
\[
             W_{\mathcal M}(\delta)
                  \asymp\delta\big(1+\log\min(d,2/\delta)\big)        \tag{2}
\]
with absolute constants.
For \(d=1\) one has \(D^2=\delta\) whenever the pair exists.
For \(d=\infty\) the failure in item 3 is witnessed by a single state and a single mark.
On \(\prod_{n\ge1}M_n(\mathbb C)\) the witnessing state can be faithful.

## Argument

### Where to find the matrix units

We give details to ensure that in the unbounded case the different sizes can be realized in mutually orthogonal corners.
We use [bounded spectral calculus and polar decomposition](../literature/pdf/AP18.pdf#page=38) and [joins of projections](../literature/pdf/AP18.pdf#page=42).
The central support of a projection \(e\) is the join of \(u e u^*\) over all unitaries \(u\) since the join is invariant and is dominated by any central projection above \(e\).
In particular, \(r\mathcal M e=0\) implies \(r\) is orthogonal to the central support of \(e\) for every projection \(r\).

First suppose the largest size \(k\) is finite.
For a largest system let \(e\) be its first diagonal projection, \(p\) its diagonal sum and \(z\) the central support of \(e\).
Each diagonal projection has central support \(z\), so \(p\le z\).
If \(r=z-p\ne0\), then \(r\mathcal M e\ne0\).
The polar part of a nonzero such element gives equivalent nonzero subprojections of \(e\) and \(r\).
Copy the former into each of the \(k\) diagonal corners with the matrix units.
Together with the one in \(r\) these give \(k+1\) equivalent orthogonal nonzero projections, a contradiction.
Here a family \((e_i)\) of equivalent orthogonal projections gives matrix units \(u_i u_j^*\) by choosing partial isometries from the first onto each \(e_i\).

Moreover \(e\mathcal M e\) must be abelian.
In any nonabelian corner there is a noncentral projection by spectral approximation, and hence a nonzero off-diagonal corner relative to it.
Polar decomposition splits off two equivalent orthogonal nonzero subprojections.
For \(e\) one could copy this pair \(k\) times, again a contradiction.
Consequently \(p=z\) and \(z\mathcal M\cong M_k(e\mathcal M e)\) via the matrix units.
Taking a maximal family of disjoint central summands of this form exhausts the unit, since any nonzero central remainder still has bounded matrix size and hence such a summand.
Summands with the same \(k\) combine into one by taking the bounded product of their abelian coefficient algebras.
Conversely a nonzero system in such a sum survives in one summand and at one character of its coefficient algebra by [the commutative Gelfand theorem](../literature/pdf/Bla06--author-2017-02-08.pdf#page=70).
There it has size at most \(k\).

Now suppose the sizes are unbounded.
Take a maximal family of orthogonal central summands of the form \(M_k(Z)\) for \(k<\infty\) and abelian \(Z\ne0\).
If their sizes are unbounded we have the promised sequence.
Otherwise the central remainder is nonzero and has no such summand.
Work within that remainder.
If it has no nonzero abelian projection, every nonzero corner admits the splitting just used.
In one half keep splitting and copying to obtain as large a finite family of equivalent projections as desired, and reserve the other half for the next step.

If instead there is a nonzero abelian projection \(e\), restrict to its central support.
We can find countably many orthogonal copies of \(e\).
For a finite family of such copies the complementary projection \(r\) still has full central support, since otherwise on a nonzero central summand the copies fill the unit and give an excluded finite matrix summand.
There is a copy of \(e\) under \(r\).
Indeed take a maximal family of partial isometries with mutually orthogonal initial projections under \(e\) and mutually orthogonal final projections under \(r\).
Their sum converges strongly to a partial isometry by orthogonality.
If its initial projection misses \(0\ne f\le e\), then \(f\) and the used initial part have orthogonal central supports, since their cross corner vanishes by abelianness of \(e\mathcal M e\).
Thus the used final part is orthogonal to the central support of \(f\).
But \(r\mathcal M f\ne0\) by full central support of \(r\), so a nonzero polar part there extends the family.
This proves the assertion and permits induction.
Grouping the copies into finite disjoint sets now gives the desired corners.

### Finite matrices and the norm of the fit

In \(M_k(\mathbb C)\) let \(A,B\) be the densities of \(\varphi,\psi\) for the usual trace, with eigenvalues \(a_i,b_j\).
Use the eigenbasis of \(A\) in the range and of \(B\) in the source.
The cost is the sum of
\[
                   b_j|y_{ij}-x_{ij}|^2+c a_i|x_{ij}|^2 .
\]
Thus one minimizing matrix is
\[
                 x_{ij}=\frac{b_j}{b_j+c a_i} y_{ij},                \tag{3}
\]
with zero at a zero denominator.
The scalar coefficient is the integral from zero to one of \(1_{\{(1-t)b_j>tc a_i\}}\) in \(t\).
Each mask has entrywise multiplier norm at most \(\lceil\log_2(2k)\rceil\) on matrices in operator norm.
Indeed sort the \(2k\) tagged values, putting the column values first at ties.
Bisect as in [C1261 (7)](Yin_C_A1261_v1.md#the-matrix-formula-and-a-dimension-bound).
At each depth retain only the rectangles having the row in the earlier half and the column in the later half.
They have disjoint domains and disjoint ranges, giving norm at most one at that depth.
Integration proves the desired bound for (3).

This order of growth is necessary even for \(c=1\) and equal faithful states.
Use the density proportional to \(\operatorname{diag}(4,4^2,\ldots,4^k)\).
Take \(Y_{ij}=1/(i-j)\) for \(i\ne j\), with zero diagonal.
Then \(\|Y\|\le\pi\), since \(Y\) is the compression of multiplication by \(\mathrm i(\pi-t)\) to the functions \(e^{\mathrm i jt}\), \(1\le j\le k\), in \(L^2([0,2\pi],dt/(2\pi))\), by integration by parts.
The unique minimizer has entries \(X_{ij}=Y_{ij}/(1+4^{i-j})\).
Pairing with the normalized constant vector gives
\[
       \|X\|\ge\frac1k\sum_{l=1}^{k-1}\frac{k-l}{l}\,
                             \frac{4^l-1}{4^l+1},
\]
which grows at least as a positive constant times \(\log k\).

### Passing to an abelian center

Suppose \(d<\infty\), and first let the two weights be bounded.
Work on one summand \(M_k(Z_k)\), using \(\eta(z)=(\varphi+\psi)(z I_k)\) on its center.
On the complement of the support of \(\eta\) both functionals vanish.
On the support use the faithful finite normal trace \(\sigma(H)=\sum_i\eta(H_{ii})\).
For \(H\ge0\), \(H\le k\operatorname{diag}(H_{ii})\), by the squared norm estimate for a sum of \(k\) vectors applied to \(H^{1/2}\).
Thus each functional is bounded above by \(k\sigma\).
It has a bounded density relative to \(\sigma\), by [C1256](Yin_C_A1256_v1.md#decision-reviewed-bounded-densities).
Indeed the coordinate of \(k\sigma\) is \(k/(1+k)\), so for a dominated functional its coordinate \(b\) has bounded \(b/(1-b)\), and the inverse formula gives that density.

Combining the finitely many summands gives one faithful finite trace on the active central part.
Write \(A,B\) for the two bounded densities there.
Use the directed family of finite central partitions in each \(Z_k\), ordered by refinement.
Matrices constant on the pieces form finite-dimensional subalgebras, with dense union in norm by simultaneous spectral step approximation of finitely many real and imaginary parts of central entries.
For each fixed element take approximants in these subalgebras converging along this net, for example within twice the distance to the subalgebra and exactly when the distance is zero.
Approximate positive densities by positive matrices using squares of approximants to their square roots.
These approximations converge also in predual norm as functionals, since the trace is finite.

At a partition use the approximate densities and mark.
Restricted to the finite subalgebra the cost is a sum of matrix costs with positive scalar factors.
The preceding bound gives minimizers with norms at most \(L\) times the norm of the approximating mark.
Take a weak operator cluster point along a converging subnet on a bounded tail by [AP18, Corollary 2.3.2](../literature/pdf/AP18.pdf#page=41).
Its norm is at most \(L\|y\|\).
On bounded sets the errors from replacing the approximate data by the original data tend uniformly to zero in the costs.
Both quadratic terms are weak operator lower semicontinuous by the [vector sum description of a normal weight](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals).
Approximate any fixed competitor on the same partitions.
The minimizing inequalities pass to the limit by lower semicontinuity on the minimizing side and norm convergence on the competitor side.
Extending the cluster point by zero on the inactive central part proves the bounded-functional assertion.

For arbitrary normal weights take increasing approximations by bounded normal positive functionals as in [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights), on a product directed set.
Let \(C\) be the finite infimum in (1).
In the weak operator compact ball of radius \(L\|y\|\), each approximating cost has a nonempty closed sublevel set at \(C\), by the preceding result.
These sets have the finite intersection property by directedness.
Any point in the intersection has original cost at most \(C\) by increasing convergence.
This proves item 2 and hence item 3 under item 1.

### Projection distance in the presence of a center

Still for finite \(d\), use the same approximating densities for bounded normal positive functionals and extend \(\sigma\) by zero.
Its core projection \(H\) commutes with \(\mathcal M\) by C1257.
For a positive step density \(A=\sum_i a_i e_i\) with orthogonal projections \(e_i\), the corresponding projection is
\[
                  \sum_{a_i>0} e_i\,\theta_{-\log a_i}(H).          \tag{4}
\]
All translates commute with \(\mathcal M\), and the sum is decreasing under forward translations.
Trace compression and orthogonality give the functional \(h\mapsto\sigma(Ah)\) using [the scaling rule of C1257](Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection).
In the product of two such projections the translates are nested, so their smaller one gives the coefficient \(\min(a_i,b_j)\) in the overlap.
The squared distance is therefore the sum over the partition of the matrix expression [C1261 (6)](Yin_C_A1261_v1.md#the-matrix-formula-and-a-dimension-bound) with the corresponding central trace factors.
The predual distance is \(\sigma(|A-B|)\), given by the same weighted sum of matrix trace norm distances.
Indeed the sign of \(A-B\) attains it and traciality bounds all contractions by this value.
Thus \(D^2\le L\delta\) by C1261 (7), with equality \(D^2=\delta\) if \(d=1\).
Pass to general bounded functionals by predual approximation and [C1261 (1)](Yin_C_A1261_v1.md#decision-reviewed-logarithmic-modulus), applied separately to each functional and its approximants.
The masses stay bounded, so the two projections converge in the trace Hilbert space.
This proves item 4 under item 1 and yields the upper bound in (2) by combining with C1261 (1).

### Matrix corners inside an arbitrary algebra

Take matrix units \((e_{ij})_{1\le i,j\le n}\) and a unit vector \(\zeta\) in the range of \(e_{11}\) in a faithful normal representation.
Write \(\omega\) for its vector state, and
\[
                E(x)_{ij}=\omega(e_{1i}x e_{j1}).
\]
This is compression to the orthonormal family \(e_{j1}\zeta\), hence normal and contractive, with \(E(x^*x)\ge E(x)^*E(x)\).
It is a left inverse of the isometric inclusion \(j([a_{ik}])=\sum a_{ik}e_{ik}\).
For the lifted matrix state after (3) and mark \(j(Y)\), compression of the two squares gives a lower bound by the matrix cost at \(E(x)\), attained by \(j(X)\).
Thus any minimizer must have \(E(x)=X\), proving the same lower order for the norm bound inside any algebra containing this size.
In particular states lifted by composition with \(E\) have exactly their original predual distances.

They also keep their projection distances.
Let \(H\) now be the projection of \(\omega\).
Then \(H\le e_{11}\) by vanishing of the state at \(1-e_{11}\), compression and faithfulness of \(\tau\).
All its translates satisfy the same inclusion.
For a unit vector \(u\in\mathbb C^n\) put \(w_u=\sum u_i e_{i1}\).
We have \(w_u^*w_v=\langle u,v\rangle e_{11}\).
For a matrix density \(\sum_i a_i u_i u_i^*\) in an orthonormal eigenbasis its lifted projection is
\[
              \sum_{a_i>0} w_{u_i}\,\theta_{-\log a_i}(H)\,w_{u_i}^*.
\]
It is a sum of orthogonal decreasing projections and implements the lifted functional by trace compression.
In an overlap with a second such projection the term for \(u_i,v_j\) is
\(\min(a_i,b_j)|\langle u_i,v_j\rangle|^2\), by the partial isometry identity and nesting.
Thus (6) of C1261 holds exactly.
For \(d<\infty\), \(d\ge2\), take \(n=d\) and use (2) of C1261 for the lower bound in (2).
For \(d=\infty\) take an integer \(n\ge\max(2,2/\delta)\).
Together with C1261 (1), this gives (2) also in that case and rules out item 4.
The lower examples have unbounded \(D^2/\delta\) on this one algebra.

### Failure of attainment on one mark

Suppose \(d=\infty\).
Use the mutually orthogonal corners constructed above for sizes \(n=1,2,\ldots\), with maps \(E_n,j_n\).
Let \(\omega_n\) be the matrix state used for the size \(n\) example after (3), and \(Y_n,X_n\) the corresponding mark and unique minimizer.
Set
\[
          \varphi=\psi=\sum_{n\ge1}2^{-n}\omega_n\circ E_n,\qquad
          y=\sum_{n\ge1}j_n(Y_n),\qquad c=1 .
\]
This is a normal state by summability, and the second sum converges strongly to an element of norm at most \(\pi\) by orthogonality.
Compression of each square gives the lower bound by the sum of the matrix costs at \(E_n(x)\) with coefficients \(2^{-n}\).
In particular their weighted sum of minima bounds the global infimum from below.
Using the first \(N\) minimizing blocks and zero elsewhere gives equality in the limit.
Indeed the corner actions on each compressed family of vectors are the indicated scalar matrices, also for adjoints, and the remaining cost is at most \(\pi^2\sum_{n>N}2^{-n}\).
An optimizer would force \(E_n(x)=X_n\) for every \(n\), contradicting \(\|E_n(x)\|\le\|x\|\) because the norms of \(X_n\) are unbounded.
This disproves item 3.
For the matrix product take the coordinate projections as \(E_n\).
Each matrix state is faithful and all coefficients are positive, proving the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-subhomogeneity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:03 |
| status | open |
| reason | I checked the disjoint corner construction and both upper bounds, including passage from bounded functionals to general weights in the attainment test. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of subhomogeneity, attainment and a linear distance bound, logarithmic estimates and fixed-algebra examples. |
| argument | [Argument](#argument) | Matrix corners, dyadic multipliers, central approximation, compactness, lifted projections and failure of attainment. |
| dependency | [C1261](Yin_C_A1261_v1.md#decision-reviewed-logarithmic-modulus) | Global modulus, matrix overlap, sign multiplier bound and optimal order at fixed distance in matrices. |
| dependency | [C1257](Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | The projection, trace criterion, compression and scaling. |
| dependency | [C1256](Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Bounded densities for a pair of functionals dominated by a multiple of a trace. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | Arbitrary normal weights as increasing limits of bounded normal positive functionals. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Vector sum description and lower semicontinuity of the two quadratic costs. |
| dependency | [AP18, Sections 2.2–2.4](../literature/pdf/AP18.pdf#page=38) | Bounded spectral calculus, polar parts, weak operator compactness and joins on draft pp. 32–37. |
| dependency | [Blackadar II.2.2.4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=70) | Characters separate the entries of matrices over an abelian algebra. |

### Decision reviewed-subhomogeneity

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:11 |
| status | proved |
| reason | I accept R1213 on both tests and the matching orders in matrix size. See its [source comparisons](../audits/reviews/Yin_R_A1213_v1.md#sources-and-attribution) for the matrix size characterization in Blackadar III.1.5.14, splitting and [Hilbert's inequality](../audits/literature/MV74/readme.md#unaudited-discovery-overview). The matrix calculation with finite densities applies first to bounded functionals. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of subhomogeneity, attainment and a linear distance bound, logarithmic estimates and fixed-algebra examples. |
| argument | [Argument](#argument) | Matrix corners, dyadic multipliers, central approximation, compactness, lifted projections and failure of attainment. |
| dependency | [C1261](Yin_C_A1261_v1.md#decision-reviewed-logarithmic-modulus) | Global modulus, matrix overlap, sign multiplier bound and optimal order at fixed distance in matrices. |
| dependency | [C1257](Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | The projection, trace criterion, compression and scaling. |
| dependency | [C1256](Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Bounded densities for a pair of functionals dominated by a multiple of a trace. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | Arbitrary normal weights as increasing limits of bounded normal positive functionals. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Vector sum description and lower semicontinuity of the two quadratic costs. |
| dependency | [AP18, Sections 2.2–2.4](../literature/pdf/AP18.pdf#page=38) | Bounded spectral calculus, polar parts, weak operator compactness and joins on draft pp. 32–37. |
| dependency | [Blackadar II.2.2.4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=70) | Characters separate the entries of matrices over an abelian algebra. |
| review | [R1213](../audits/reviews/Yin_R_A1213_v1.md#finding) | Full statement, proof, seven declared dependencies and attribution for the elementary arguments. |
