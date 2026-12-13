---
author: Yin
---

# Matching bounds for group-ring determinants from a random weight on a quotient graph

The main agent for Yin developed this argument on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#route).
A phase from a lamp monomial can be applied independently of the size of the acting group.
We use weights at the individual rows and columns to remove all terms except those on a forest.
In the resulting determinant comparison the number of terms that we can retain is determined by an ordinary finite bipartite graph.

## Statement

Let \(\pi:G\to K\) be a surjection of countable discrete groups and write \(\bar g=\pi(g)\).
Give a finite matrix over \(\mathbb CG\) by a list of nonzero terms
\[
           A_{ij}=\sum_{e:\, i(e)=i,\ j(e)=j} a_e g_e,\qquad
                   1\le i\le m,\quad 1\le j\le n ,
\]
using distinct \(g_e\) in each entry.
The finite bipartite multigraph has the \(m\) row types and \(n\) column types as vertices and one edge per term.
Write \(r\) for the largest size of a matching, and put
\[
               B=\min_{\substack{M\text{ a matching}\\ |M|=r}}
                                       \sum_{e\in M}\log|a_e| .       \tag{1}
\]
The graph over \(K\) has an edge \((s,e)\) between row \((s,i(e))\) and column \((\bar g_e^{-1}s,j(e))\) for every \(s\in K\).
The graph over \(G\) uses the same rule with the original \(g_e\), and projects to the graph over \(K\).
Both graphs allow parallel edges, and a pair of different parallel edges is a simple cycle of length two.
For an even walk use the alternating sum of edge weights with multiplicity.

Suppose there is a jointly distributed family of real weights \(x_e(s)\) with finite second moments, invariant in law under simultaneous right translations of \(s\), with the following properties almost surely.

* On the projection of every closed walk in the graph over \(G\), the alternating sum is zero.
* On every simple cycle in the graph over \(K\), the alternating sum is nonzero.

Then for the left regular representation, with the canonical trace summed on matrix diagonals,
\[
               \operatorname{rk}_G A=r,\qquad
               \mathcal P_G(A)\ge B,                               \tag{2}
\]
where \(\mathcal P\) is the integral of the logarithm over positive singular values, including for rectangular matrices.
This proves the original determinant bound of one for integral inputs satisfying the hypotheses.
For arbitrary complex coefficients (2) gives an integer rank and a finite logarithm.
In fact the estimate holds at every \(\epsilon>0\) in the form
\[
       \tfrac12\operatorname{tr}\log(A^*A+\epsilon I_n)
                             \ge B+\tfrac{n-r}{2}\log\epsilon .     \tag{3}
\]
No group approximation or determinant hypothesis is required.

### Explicit lamp matrices

Let \(K\) act on a countable set \(X\) and use \(G=\mathbb Z^{(X)}\rtimes K\) with the projection onto \(K\).
Write \(g_e=b_e k_e\) with \(b_e\in\mathbb Z^{(X)}\) and \(k_e\in K\).
It suffices that on every simple cycle over \(K\) the alternating sum of the **vectors**
\[
                             s^{-1}b_e\qquad((s,e)\text{ an edge})  \tag{4}
\]
be nonzero.
In particular on the regular site set \(X=K\), write \(u_s\) for the infinite cyclic generator at site \(s\).
Take any list of terms, any \(k_e\in K\), any infinite-order elements \(h_e\in K\) and pairwise distinct nonnegative integers \(j_e'\).
Then (2) and (3) hold with group labels
\[
                    g_e=(u_1 u_{h_e}^{-1})^{3^{j_e'}} k_e .         \tag{5}
\]
This allows arbitrary coincidences among the \(k_e\) and among the \(h_e\).
Even the coefficient matrix obtained by replacing every lamp by one can be zero.
For torsion-free \(K\) the group in this example is torsion-free by projection to \(K\).

## Argument

### Two finite matching facts

The size \(r\) is the minimum number of vertices meeting all edges.
Indeed from the unmatched rows of a largest matching follow alternately unused edges toward columns and matched edges back to rows.
Every reached column is matched, by absence of an augmenting path.
All neighbors of reached rows are reached, since the matched neighbor of a reached matched row was already encountered.
Take the unreached rows and reached columns.
These cover all edges and count exactly one vertex per matched edge.
This proves the assertion and bounds the analytic rank of \(A\) above by \(r\), by separating the covered rows from the remaining matrix supported on the covered columns.

Also, any assignment \(0\le f_e\le1\) on this finite graph with total at most one at each vertex is a convex combination of matchings.
If the strictly fractional edges contain a cycle, move alternately in opposite directions along its edges.
In both directions stop when one more edge is integral.
Otherwise a nontrivial component of the fractional edges is a finite tree.
Use a path between two leaves and make the same alternating adjustment.
The ends have only one fractional edge and cannot be incident to an edge of weight one, so one can again continue to an integral edge in both directions.
The original assignment is a convex combination of the two new ones, and induction gives the result.
In particular a fractional assignment of total \(r\) has cost at least \(B\) for edge costs \(\log|a_e|\).

### Stationary fractional matchings and potentials

Use the weight array itself as probability space with its given law.
The shifts \(S_s\) are specified by \(x_e(b,S_s\omega)=x_e(bs,\omega)\).
Thus \(S_s S_t=S_{st}\).
A stationary edge field \(f\) means \(f_e(s,\omega)=f_e(1,S_s\omega)\), and we use the same convention for vertex fields.
Several independent stationary arrays may be added later.
Count an edge by its row, and count a family of vertices by the expected number of its types at the identity.
Use \(\langle f\rangle\) for \(\mathbb E\sum_e f_e(1)\), and the corresponding notation for row or column fields.
Counting edges at their columns gives the same total by invariance.
In particular a stationary matching has the same expected count of matched rows and matched columns.
These statements follow term by term by translating \(1\) to \(\bar g_e\) when the column index is prescribed.

For \(T>0\) give the edges weights \(w_e=T+x_e\).
Among stationary fractional matchings \(f\), meaning nonnegative edge fields with sums at most one at every row and column, maximize \(\langle wf\rangle\).
There are a maximizer and nonnegative square integrable stationary potentials \(u,v\) on rows and columns satisfying
\[
       u_{i(e)}(s)+v_{j(e)}(\bar g_e^{-1}s)\ge w_e(s),\qquad
                       \langle u\rangle+\langle v\rangle
                                          =\langle wf\rangle .        \tag{6}
\]
We give the duality argument since no finite approximation of the group is assumed.

First allow all \(0\le f\le1\) and use the functional
\[
      L(f,u,v)=\langle wf\rangle+
          \langle u(1-\operatorname{row}f)\rangle+
          \langle v(1-\operatorname{col}f)\rangle ,
\]
where the two sums at a vertex include all its incident edges with the indicated shifts.
The box of fields is weakly compact in the finite sum of real \(L^2\) spaces, and the constraints of the matching problem are weakly closed.
Indeed the box and each constraint are norm closed and convex, and the shifts are isometries.
For compactness one can use a countable Hilbert basis, since the law is on countably many real coordinates.
On bounded sets convergence of the basis coordinates gives weak convergence by finite approximation, and the coordinate limit has the same bound on the norm by finite partial sums.
Thus the maximum exists.

The infimum of \(L\) over nonnegative square integrable \(u,v\) is the objective for a feasible \(f\) and is \(-\infty\) for any violation on a set of positive measure.
If \(b\) exceeds the primal maximum, the open sets \(L(f,u,v)<b\) for these potentials therefore cover the box.
Take a finite subcover.
The compact convex image of the box under the corresponding list of functionals is disjoint from the orthant with all coordinates at least \(b\).
Separating by the segment between closest points gives a nonnegative separating normal, since the orthant is unbounded in every positive coordinate direction.
Normalize its entries to sum to one.
The corresponding convex combination of the potentials has \(\sup_f L(f,u,v)<b\).

This last supremum equals the sum of the potential costs plus the expected sum of \((w_e-u_{i(e)}-v_{j(e)})_+\) at the edge ends.
Adding the positive deficits at each row to its potential makes the inequalities in (6) hold at exactly that total cost.
Conversely feasible potentials bound every matching objective above.
Taking \(b\) down to the maximum thus gives equality of the two optimal values.
In minimizing the potential cost we can clip each potential to the maximum of zero and the incident weights, since the opposite potentials are nonnegative.
These local bounds are square integrable by finite degree, so weak compactness with the closed inequalities gives attainment.
All assertions hold at every vertex simultaneously off a single null set by countability.

Let \(D_T\) be the subgraph of edges of equality in (6).
Subtracting the primal value from the dual one expresses zero as a sum of nonnegative terms including the products of slack with \(f_e\).
Thus the fractional matching is supported on \(D_T\).
On any simple cycle there the alternating sum of \(x_e\) would vanish, because the two potentials cancel at each vertex and the common \(T\) cancels.
So \(D_T\) is a forest.
Moreover a fixed largest finite matching repeated at every site is feasible, and hence
\[
          r-2\langle |x|\rangle/T\ \le\ \langle f\rangle\ \le\ r .   \tag{7}
\]
The lower bound compares its weight to the optimum, and the upper bound uses the fractional matching \(\mathbb E f_e(1)\) on the finite graph.

### An ordinary matching up to arbitrarily small loss

For any stationary subgraph of this bounded-degree graph carrying a stationary fractional matching \(f\), and any \(\delta>0\), there is a stationary ordinary matching, allowing extra independent random variables, of expected size at least \(\langle f\rangle-\delta\).
We give the argument on the graph over \(K\).

Start with the empty matching and fix an integer \(l\ge1\).
At each round list the simple augmenting paths of length at most \(2l+1\), starting at an unmatched row, following alternately unused and matched edges, and ending at an unmatched column.
Give them independent fresh uniform labels in \([0,1]\), and use all paths whose label is lower than those of every other listed path sharing a vertex.
These choices can be made on an independent product indexed by rounds and potential paths, with the right translation permuting the indices.
The selected paths are disjoint almost surely, and reversing matching status along each one gives a matching.
Every selected path increases the matched row count at its starting point by one and leaves all other row statuses unchanged.
Each path has conditional chance at least \(1/C_l>0\) of being selected, since the number of conflicting paths is bounded in terms of \(l\) and the maximum degree.
The expected matching size is bounded by \(m\).
Thus at some finite round before the choices are made the expected number of augmenting paths starting at the identity rows is at most \(\eta\), for any prescribed \(\eta>0\).

For this matching of expected size \(a\), let \(R_0\) be the unmatched rows, \(C_j\) all neighbors of \(R_j\), and \(R_{j+1}\) the union of \(R_0\) and the rows matched to members of \(C_j\).
These sets increase, and every unmatched member of \(C_j\), \(j\le l\), is reached by an augmenting path of length at most \(2j+1\).
This follows by alternating reachability, since a matched neighbor of a reached row along its own matching edge has already been reached.
Repeated vertices of an alternating walk can be removed between occurrences of the same vertex, preserving parity and edge status.
Write \(|\cdot|_0\) for the expected count of vertices at the identity.
An unmatched column in \(C_j\) contributes at least one path counted by its end.
Counting paths by their ends or their starts gives the same expectation by translating for each of the finitely many path types.
Thus
\[
        |C_j|_0\le |R_{j+1}|_0-|R_0|_0+\eta .
\]
The complement of \(R_j\) on the row side together with \(C_j\) is a vertex cover, so
\[
      \langle f\rangle\le m-|R_j|_0+|C_j|_0
                       \le a+|R_{j+1}|_0-|R_j|_0+\eta .
\]
Here the cover bound counts the fractional edges at the covering ends, using invariance and the vertex constraints.
Some increment for \(0\le j\le l\) is at most \(m/(l+1)\).
This proves the assertion by taking \(l\) large and \(\eta\) small.
In particular (7) gives matchings on \(D_T\) with expected sizes tending to \(r\) as \(T\to\infty\).

### Removing edges by a phase comparison

Use stationary bounded operator fields on the graph over \(G\), pulling all random data back from \(K\).
Concretely, the matrix term at row \((b,i(e))\) acts on the coordinate \((g_e^{-1}b,j(e))\) with multiplier \(a_e\) times the specified edge factor at \(s=\bar b\).
The trace is the expected sum of the diagonal entries at the identity.
As in [the orbit trace computation of C468](Yin_C_A0468_v1.md#trace-on-the-changed-orbits), the bounded fields covariant under right translation and the associated probability action form a finite von Neumann algebra in each square size.
Indeed trace cyclicity follows by translating each summand in the product diagonal to interchange the two factors, with absolute summability by Cauchy–Schwarz.
Normality follows from the diagonal formula and faithfulness from covariance at every group index.
Rectangular products can be taken between the two corners of their direct sum.
Constant convolution operators have their usual group trace.

For \(T\) fixed let
\[
            d_e(s)=u_{i(e)}(s)+v_{j(e)}(\bar g_e^{-1}s)-w_e(s).
\]
These numbers are nonnegative.
For \(\operatorname{Re}z\ge0\), multiply each term of \(A\) in the indicated fields by
\(\exp(-z d_e(s))\), calling the matrix \(A_z\).
All operator norms are bounded by \(\sum_e |a_e|\).
On the imaginary axis the positive operators \(A_z^* A_z\) have exactly the moments of \(A^*A\).
Expand the diagonal of each power into closed walks over \(G\).
The potentials and the constant \(T\) cancel in the alternating sum on a closed walk, and the sum of the remaining weights vanishes by the first hypothesis.
Complex conjugation on the adjoint edges therefore makes the total phase one.
Compact spectral support gives equality also of the traces of the regularized logarithms.

For clarity, for a bounded analytic matrix function \(Z(z)\) in this finite tracial algebra the function
\[
          L_\epsilon(Z(z))=\tfrac12\operatorname{tr}
                                      \log(Z(z)^* Z(z)+\epsilon I)
\]
is subharmonic.
Cyclic trace differentiation with \(W=Z/\sqrt\epsilon\) gives
\[
   2\partial_{\bar z}\partial_z L_\epsilon
        =\operatorname{tr}\big((I+W^*W)^{-1}
                  (W')^*(I+WW^*)^{-1}W'\big)\ \ge0 ,
\]
using \(I-W(I+W^*W)^{-1}W^*=(I+WW^*)^{-1}\), as in [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
The derivative of the logarithm inside the trace is justified by the resolvent integral on strictly positive bounded inputs.
The trace is continuous for convergence in the trace \(L^2\)-norm on norm-bounded sets, by approximation by polynomials and the product estimate for \(L^2\).
The family \(A_z\) is norm analytic in the open right half-plane even for unbounded nonnegative \(d_e\), by the uniform bounds for \(v^j e^{-c v}\) on \(v\ge0\) at each \(c>0\) and \(j=1,2\).
It is continuous in the trace \(L^2\)-norm up to the boundary by dominated convergence at the finitely many terms.

For each real \(t>0\), compose with the disk map \(z=t(1+\zeta)/(1-\zeta)\).
The submean inequality at zero on circles tending to the boundary gives \(L_\epsilon(A_t)\le L_\epsilon(A)\).
All boundary values except at \(\zeta=1\) equal the asserted constant, and the functions have common upper and lower bounds for fixed \(\epsilon>0\).
Let \(t\to\infty\).
Dominated convergence in trace \(L^2\) now gives
\[
                      L_\epsilon(A)\ge L_\epsilon(A_{D_T}),           \tag{8}
\]
where \(A_{D_T}\) retains precisely the edges of equality, with the original coefficients.

Choose any of the stationary matchings on this forest and keep its edges unchanged while multiplying all other retained terms by a common scalar \(\zeta\).
On \(|\zeta|=1\) the moments are independent of \(\zeta\), since a closed walk projects to a closed walk in a forest and hence traverses each projected edge equally often in both directions.
For each edge this follows by deleting it and counting crossings between the two resulting sides.
The same submean inequality at \(\zeta=0\) shows that the right side of (8) bounds below the regularized logarithm of the matrix on the matching alone.

The pullback of a matching is a matching, since each incident edge type has just one lift at each fixed row or column.
If \(p_e\) is the probability that edge \((1,e)\) is matched and \(a=\sum_e p_e\), the last logarithm is
\[
       \tfrac12\sum_e p_e\log(|a_e|^2+\epsilon)
                                      +\tfrac{n-a}{2}\log\epsilon .
\]
Indeed the Gram matrix is diagonal and a matched column has exactly the indicated squared coefficient.
Take the matchings above as \(T\to\infty\) with \(a\to r\), passing to a limit of the finite lists of \(p_e\).
The limit is a fractional matching of size \(r\) on the finite graph.
Replacing \(\tfrac12\log(|a_e|^2+\epsilon)\) by its lower bound \(\log|a_e|\) gives (3) by (1) and the finite decomposition.
Dividing by \(\tfrac12\log\epsilon<0\) and letting \(\epsilon\downarrow0\) gives nullity at most \(n-r\).
The finite cover bound supplies the reverse inequality.
Subtracting the now exact zero term and passing to the monotone limit gives the determinant bound in (2).

### Weights for the lamp matrices

Use independent uniform real variables on \([0,1]\) at the sites of \(X\) and pair the vector in (4) with that field to get \(x_e(s)\).
The weights are bounded and their law is stationary since simultaneous right translation permutes the sites in the pairings.
A traversal from an input column to the row on the graph over \(G\) changes the lamp in right coordinates by exactly \(s^{-1}b_e\).
Indeed \(b_e k_e(k_e^{-1}s\,c)=s(s^{-1}b_e+c)\), writing the right lamp \(c\) additively.
The reverse traversal gives its negative, so the alternating sum on a closed walk over \(G\) is zero.
Any nonzero finite vector paired with the field is nonzero almost surely by conditioning on one variable with nonzero coefficient.
There are only countably many simple cycles.
This proves the implication of (4).

For (5), suppose a simple cycle has zero alternating vector sum.
For each fixed term \(e\), let \(\sigma_{s,e}\) be the signed number of uses of \((s,e)\).
It belongs to \(\{-1,0,1\}\) since no edge repeats.
At every site, the contribution before multiplication by \(3^{j_e'}\) is a coefficient of
\[
                        \sum_s \sigma_{s,e}
                            (\delta_{s^{-1}}-\delta_{s^{-1}h_e}).
\]
Its absolute value is at most two, because each of the two maps from \(s\) to a site is injective.
A vanishing sum in distinct powers of three with integer coefficients between \(-2\) and \(2\) forces all coefficients zero.
Divide by the least power and reduce modulo three, then repeat.
It follows for every \(e\) that the finitely supported signed function with coefficients \(\sigma_{s,e}\) at \(s^{-1}\) is invariant under right multiplication by \(h_e\).
Every orbit is infinite, so all signs vanish.
This contradicts the use of any edge of the cycle.
Finally two different terms of an entry can have the same shift \(k_e\) and opposite scalar coefficients.
Using just this pair in a scalar gives the stated zero specialization and still has rank one by (2).

## Current assessment

[Selected decision](#decision-reviewed-matching-bounds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:58 |
| status | open |
| reason | The stationary matching argument and both analytic comparisons on the covering graph require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact ranks and logarithmic bounds, stationary weights on a quotient, arbitrary complex coefficients and the two lamp tests. |
| argument | [Argument](#argument) | Whole proof including (6)–(8), weak compactness, duality and approximation of fractional matchings, boundary phases and the explicit examples. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Covariant tracial fields and the trace logarithm calculation, both given here in the form for arbitrary bounded operator fields and the half-plane. |
| support | [S23](../strategies/Yin_S_A0023.md#current-question-and-mechanism) | The problem of an injective lamp input when direct specialization has a kernel. |

### Decision reviewed-matching-bounds

| Field | Value |
| --- | --- |
| date | 2026-12-13T23:05 |
| status | proved |
| reason | The stationary fractional matchings are supported on the equality edges of the potentials. The cycle assumptions permit the two phase comparisons and give the coefficient bound on approaching the finite matching size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact ranks and logarithmic bounds, stationary weights on a quotient, arbitrary complex coefficients and the two lamp tests. |
| argument | [Argument](#argument) | Whole proof including (6)–(8), weak compactness, duality and approximation of fractional matchings, boundary phases and the explicit examples. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Covariant tracial fields and the trace logarithm calculation, both given here in the form for arbitrary bounded operator fields and the half-plane. |
| support | [S23](../strategies/Yin_S_A0023.md#current-question-and-mechanism) | The problem of an injective lamp input when direct specialization has a kernel. |
| support | [Paf10](../literature/pdf/Paf10.pdf#page=105) | Paffenholz, 19 February 2013 version, pp. 11–1 and [11–2](../literature/pdf/Paf10.pdf#page=106), on the matching polytope near (11.2) and the König–Egerváry theorem, Theorem 11.2. These are attributions for the two finite facts proved here, with parallel edges allowed directly. |
| support | [EL09](../literature/pdf/EL09.pdf#page=2) | Elek and Lippner, arXiv v1, Proposition 1.1 on p. 2, for comparison with the absence of short augmenting paths in bounded-degree Borel graphs. The stationary finite-round argument here bounds an expected count and uses no assertion of an exact Borel choice. |
| review | [Independent finding R455](../audits/reviews/Yin_R_A0455_v1.md#finding) | The whole proof, both graph hypotheses, the analytic removal of edges, the two lamp criteria and the scope of the lower bound. |
