---
author: Yin
---

# Reducing a determinant comparison to a matched graph whose square summable flows come from finite cycles

I obtained this reduction on 29 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
[C512](Yin_C_A0512_v1.md#statement) uses a separating weight on a quotient to retain a forest.
Here the graph is over the group itself and may retain cycles.
The main point is to exclude a square summable flow orthogonal to the finite cycles, even though the optimizing potentials need only approximate their differences in probability.

## Statement

Let \(G\) be a countable discrete group and take a finite \(k\)-by-\(k\) array of lists of group elements, distinct within each entry.
Assume the bipartite graph on the types admits a perfect matching.
The graph \(X\) has column and row sites, one copy of \(G\) per type on either side.
A term of label \(g\) in position \((i,j)\) gives edges from \((x,j)\) to \((gx,i)\) for every \(x\).
Orient edges from columns to rows.
Stationarity means invariance in law under simultaneous right translations.

Give each term a fixed complex square matrix coefficient of common size \(l\), allowing zeros.
Let \(A\) be the resulting matrix of left convolutions.
For a stationary spanning subgraph \(D\) retain just its edges to obtain \(A_D\).
Use the expected sum of the diagonals at the identity, with all matrix coordinates counted, as trace \(\mathrm t\).
It gives the usual summed regular trace on \(A\).
Put
\[
             \Phi_T(t)=\mathrm t\log(I+tT^*T),\qquad t>0 .
\]

There is one stationary law of \(D\), with a jointly stationary perfect matching, such that

\[
                 \boxed{\quad \Phi_A(t)\ \ge\ \Phi_{A_D}(t)
                          \quad(t>0).\quad}                         \tag{1}
\]

The same law works simultaneously for every \(l\) and every coefficient list.
Almost surely on \(D\) we have
\[
 \boxed{\quad \ker(d^*:\ell^2(E(D))\to\ell^2(V(X)))
              =\overline{\operatorname{span}}\{
                   \text{signed vectors of finite simple cycles in }D\} .\quad}     \tag{2}
\]
Here \(d f(e)=f(\mathrm{row}(e))-f(\mathrm{col}(e))\).
Equivalently any harmonic function on the vertices with square summable differences is constant on components.

For any jointly stationary perfect matching of this law, contract its edges and keep the directions of the others.
Almost surely no nonempty finite edge cut of the contracted graph is directed entirely from one side to the other.
In particular **each edge outside the matching belongs to a finite simple cycle before contraction**.
The assertion about cuts permits both sides to be infinite.

For a bounded square operator write \(\ell(T)=\mathrm t\log|T|\), counting a kernel as \(-\infty\).
Then \(\ell(A)\ge\ell(A_D)\), and the rank of \(A\) is at least the rank of \(A_D\).
At equal ranks the same comparison holds for the omitted-zero logarithms.
For instance if the only stationary matched subgraphs satisfying the cut condition and (2) are matchings, then for scalar nonzero coefficients \(a_e\) the original matrix is injective and
\[
             \ell(A)\ \ge\ \min_M\sum_{e\in M}\log|a_e|,             \tag{3}
\]
where \(M\) ranges over perfect matchings on the types, with the individual terms as edges.
This applies in particular if \(X\) is a forest.
The reduction gives no automatic lower bound on \(\ell(A_D)\) for a general graph with cycles.

## Argument

### Choosing a law and removing edges

We use the stationary operator trace and the two comparisons of [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds).
We give the adaptations here.
Site counts below mean expected sums over the types at the identity.
An edge count uses its row site, equivalently its column site by translation.
Write \(\langle\cdot\rangle_V,\langle\cdot\rangle_E\) for the corresponding sums, using both sides for vertices.

Take the laws of a subgraph \(D\) with a stationary fractional perfect matching \(f\) and satisfying (1) for all tests there.
The matching has nonnegative edge values, zero off \(D\), with sum one at every vertex.
These laws form a nonempty compact set.
Indeed the graph together with these marks lies in a closed subspace of a countable product of compact metric spaces, with the original lifted matching available.
Stationarity is closed and every fixed trace in (1) is continuous by polynomial approximation on a common bounded interval and finite dependence of each diagonal moment.
Choose a law minimizing \(\langle 1\rangle_E\) on the retained graph.
A stationary genuine perfect matching exists on an extension of the graph law.
In fact the [short augmenting path argument of C512](Yin_C_A0512_v1.md#argument) uses only bounded degree, stationarity and a stationary fractional matching, also when the graph is random.
Starting empty, use fresh independent priorities on augmenting paths of length at most \(2j+1\), augmenting along the local minima among intersecting paths.
Every available path has probability bounded below in terms of \(j\) and the degree of being used, and total matching size is bounded.
Hence we can achieve expected unmatched row count admitting such a path at most \(\eta\).
From the unmatched rows follow up to \(j\) alternating pairs of edges.
At every step the neighboring columns have count at least that of the reached rows by the fractional matching.
All but at most \(\eta\) in count among those columns are matched, since the unmatched ones end short augmenting paths.
For this last estimate one can require expected count of **paths** at most \(\eta\), by the same probability bound.
So if the initial unmatched count is \(u\), the reached row count increases by at least \(u-\eta\) at each step, including the original unmatched rows at each stage.
Thus \(u\le \eta+k/j\).
Taking a limit of joint laws proves the assertion, since matched row and column counts agree.

On a stationary extension let \(b_e\ge0\) be finite real numbers on \(D\) with signed sum zero on every finite closed walk.
The zero set of \(b\) still satisfies (1).
Indeed multiply the retained entries by \(\exp(-z b_e)\) on the right half-plane.
These matrices are uniformly bounded for fixed coefficients and norm analytic in the open half-plane by the uniform exponential bounds on derivatives there.
On the imaginary axis traces of all Gram powers are unchanged by cancellation on the closed walks, also with matrix coefficients.
As in [the phase comparison of C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison), the regularized log trace is bounded and subharmonic in the open half-plane.
Here it is even constant along vertical lines by the same walk argument, hence convex on the real axis inside the half-plane.
It is nonincreasing there by boundedness above.
At zero and at real \(+\infty\) the diagonal moments converge by bounded convergence, giving the comparison by polynomial approximation.
Thus if a stationary fractional perfect matching survives the deletion, minimality forces \(b=0\) almost surely.

A directed finite cut after contraction gives a nonnegative vector on the original edges, one on the cut and zero elsewhere.
It is a difference of vertex indicators up to a common sign, zero on the matching.
To apply the comparison stationarily, take any one finite edge set in \(X\) and sum the indicators of its distinct translates that are such cuts.
There are boundedly many through each edge.
The condition is measurable, since after deleting the specified edges it suffices to check no remaining undirected path connects any prescribed source to any prescribed target, with matching edges kept.
The sum has zero integral around every finite walk, using just finitely many summands on that walk.
By minimality none of these cuts can occur with positive probability.
There are only countably many finite sets.
A bridge outside the matching gives a singleton cut, proving the cycle assertion.

### Approximation in probability

Let \(x_e\) be any jointly stationary real edge field on \(D\) with \(\langle x_e^2\rangle_E<\infty\), having signed sum zero on every finite closed walk.
Use a standard probability space carrying the graph and fractional matching and any indicated countably many extra real marks.
For \(T>0\) maximize
\(\langle(T+x_e)h_e\rangle_E\) over stationary fractional matchings \(h\) with sums at most one.
The [duality of C512 (6)](Yin_C_A0512_v1.md#stationary-fractional-matchings-and-potentials) gives a maximizing \(h\) and nonnegative square integrable row and column potentials \(u,v\) with
\[
 b_e=u_{\mathrm{row}(e)}+v_{\mathrm{col}(e)}-T-x_e\ge0,\qquad
 b_e h_e=0,\qquad
                     \langle h_e\rangle_E\ge k-2\langle|x_e|\rangle_E/T .            \tag{4}
\]
Indeed in that weak compactness proof one simply imposes zero off the random graph on the box of edge fields.
All vertex constraints are still weakly closed, and the bound on a clipped potential by the incident positive weights remains square integrable.
The size estimate compares with the given fractional perfect matching.

The field \(b\) has zero sums around walks.
Its zero graph satisfies (1) and carries \(h\).
Along any sequence \(T\to\infty\) the joint laws of these subgraphs with \(h\) have limit points, each feasible for the original minimum since the vertex deficits have vanishing expectation.
By minimality the expected count of removed edges tends to zero.
Thus for integer \(T\to\infty\) there are stationary real vertex fields \(z_T\) satisfying
\[
                      d z_T=x\quad\text{off an edge set of count }o(1).             \tag{5}
\]
Take \(z_T=u-T\) on rows and \(-v\) on columns.
The potentials are measurable on the given marked space, as in the optimization over its \(L^2\) fields.
There is no uniform bound on their norms.

### Controlling variations of the potentials

Work over the reals first.
For a realization let \(P\) project onto the subspace of \(\ker d^*\) orthogonal to the cycles in (2), and put \(w_a=\sum_{e\ni a}P_{ee}\) at vertex \(a\).
These objects are measurable and covariant.
For example one may impose the countably many vertex and cycle equations by decreasing intersections of kernels of finite lists, using strong limits of projections.
Any vector in the subspace is a difference of vertex values, by path integration, and the values are harmonic by the vertex equations.
This proves the equivalence in the statement, also by taking real and imaginary parts.

For every finite vertex set \(S\), write \(\partial S\) for the crossing edges.
We have
\[
                      \sum_{a\in S} w_a\ \le\ 3|\partial S| .          \tag{6}
\]
Indeed the restrictions of the vectors to internal edges are determined by harmonic vertex values on \(S\) given their values at vertices incident to a crossing edge.
On components without such vertices the differences vanish.
On the others uniqueness follows by the finite maximum principle.
Thus the compression of \(P\) to internal edges has rank at most \(|\partial S|\), and since it is a contraction its trace has this bound too.
Count these edges twice and the crossing edges once.

Condition on the base marks consisting of \(D\) and its fractional matching.
Adjoin independent identically distributed random variables at group sites, independently of this base.
For any stationary real fields \(F_a\) with \(|F_a|\le1\) and conditional mean zero, measurable on this extension, we claim
\[
                   \langle w_a F_a^2\rangle_V
                     \ \le\ C \langle |dF|^2\rangle_E^{1/2},          \tag{7}
\]
where \(C\) depends only on the finite lists.
Here we need only finite tuples of independent standard normal variables at each group site.

In conditional \(L^2\) expand each \(F_a\) in the product orthonormal basis from a common countable real orthonormal basis including the constant one at each group site.
Finite coordinate functions are dense.
Each term has a finite nonempty set of sites using a nonconstant basis element.
Distribute its squared coefficient equally among these sites and write \(m_a(y)\) for the total assigned to \(y\in G\).
The construction is covariant and
\[
 \sum_y m_a(y)=\mathbb E(F_a^2\mid\text{base})\le1,\qquad
 \sum_y(\sqrt{m_a(y)}-\sqrt{m_b(y)})^2
                 \le \mathbb E((F_a-F_b)^2\mid\text{base}).
\]
The second inequality applies the reverse triangle inequality to the lists of coefficients with the square roots of the distributing weights.

By stationarity \(\mathbb E\sum_a m_a(1)\le 2k\), now summing over **all** vertices.
Apply (6) to the almost surely finite positive superlevel sets of \(m_a(1)\), and integrate the levels.
Taking expectations and translating the sums back gives
\[
    \langle w_a F_a^2\rangle_V
      \le 3\left\langle\sum_y |m_a(y)-m_b(y)|\right\rangle_{E},\qquad e=(a,b).
\]
These exchanges just translate the first site of each nonnegative pair sum to the identity instead of the second.
The sum over \(y\) is at most twice the conditional \(L^2\) norm of \(F_a-F_b\) by Cauchy--Schwarz.
This proves (7).

### Excluding the orthogonal complement

Take independent standard real normals \(\gamma_f\) on the possible edges, grouped by the site of their row.
Use
\[
                            x_e=\sum_{f\in E(D)}P_{ef}\gamma_f .
\]
This is defined in conditional \(L^2\), with conditional variance \(P_{ee}\), and is a measurable stationary field.
The finite vertex and cycle equations hold almost surely because their coefficient vectors are killed by \(P\).
In particular all closed walks have zero signed sum by decomposition at repeated vertices.
Apply (5) with this Gaussian extension.
Take a second independent copy of the Gaussian data given the same base, use primes for the corresponding fields, and set
\[
       Z=x-x',\qquad U_T=z_T-z_T',\qquad
       F_{T,R}=\max(-1,\min(1,U_T/R)),\qquad R\ge1 .
\]
The conditional means of \(F_{T,R}\) vanish by symmetry.
Off a set of edge count \(o(1)\) as \(T\to\infty\), \(dU_T=Z\).
There \(|dF_{T,R}|\le |Z|/R\), while everywhere it is at most two.
Thus (7) gives
\[
 \limsup_{T\to\infty}
      \left\langle w_a\,\mathbf1_{\{|U_T(a)|\ge R\}}\right\rangle_V
                   \le C'/R .                                        \tag{8}
\]

On the other hand \(\langle Z\,d(RF_{T,R})\rangle_E=0\) by stationarity and the zero divergence equations, since the vertex field is bounded for fixed \(R\).
On good edges where \(dU_T=Z\) the integrand is nonnegative, and equals \(Z^2\) if neither endpoint is clipped.
On the other edges the contribution goes to zero at fixed \(R\) by Cauchy--Schwarz and the exceptional count.
To bound the missing \(Z^2\), let \(I_e\) indicate an endpoint with \(|U_T|\ge R\).
Then
\[
     \langle Z_e^2 I_e\rangle_E^2
       \le \langle Z_e^4/P_{ee}\rangle_E\,
            \langle P_{ee} I_e\rangle_E
       \le 12\langle P_{ee}\rangle_E\,
            \left\langle w_a\mathbf1_{\{|U_T(a)|\ge R\}}\right\rangle_V .
\]
The quotient is set to zero when \(P_{ee}=0\).
The conditional variance of \(Z_e\) is \(2P_{ee}\).
The missing \(Z^2\) on the exceptional edges of (5) also tends to zero by the fourth moment bound.
Letting \(T\) tend to infinity and then \(R\) to infinity gives
\(\langle Z^2\rangle_E=2\langle P_{ee}\rangle_E=0\).
Hence \(P=0\) almost surely, proving (2).

### Passing to the determinant

Divide (1) by \(\log t\) and take \(t\to\infty\) for the rank comparison.
Subtract the full column dimension times \(\log t\) before taking the limit to compare twice the full logarithms, by decreasing convergence.
At equal ranks subtract that rank times \(\log t\) instead and use just the positive spectra.
For a matching the logarithm with nonzero scalar coefficients is the expected sum of the coefficient logarithms at the identity rows.
Expected edge frequencies give a fractional perfect matching on the types, a convex combination of perfect matchings by [C512](Yin_C_A0512_v1.md#two-finite-matching-facts).
This proves (3).

## Current assessment

[Selected decision](#decision-reviewed-finite-cycles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:35 |
| status | open |
| reason | Independent verification is pending for the stationary reduction and the exclusion of harmonic differences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One law for all coefficient lists, finite cycle density, the cut condition and the rank and determinant consequences. |
| argument | [Argument](#argument) | Minimum over laws, duality and deletion, finite boundaries, conditional product expansions, Gaussian clipping and spectral limits. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Matching duality, augmenting paths, phase comparison and finite matching decomposition, with the random graph adaptations given here. |

### Decision reviewed-finite-cycles

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:39 |
| status | proved |
| reason | One minimizing law gives all the comparisons. The clipping estimate on the jointly stationary product extension rules out any harmonic differences in the orthogonal complement of finite cycles. The retained rank may still drop. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One law for all coefficient lists, finite cycle density, the cut condition and the rank and determinant consequences. |
| argument | [Argument](#argument) | Minimum over laws, duality and deletion, finite boundaries, conditional product expansions, Gaussian clipping and spectral limits. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Matching duality, augmenting paths, phase comparison and finite matching decomposition, with the random graph adaptations given here. |
| review | [R2418](../audits/reviews/Yin_R_A2418_v1.md#finding) | Common-law comparisons, matching and cuts, the full Gaussian argument on the marked space, spectral limits and the specified C512 interfaces. |
