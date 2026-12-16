---
author: Yin
---

# Recovering graph vectors by regular equations at arbitrary exponential precision

<a id="statement"></a>
## A uniform count including the threshold

Use the [two-direction graph](Yin_C_F0429_v1.md#statement) with the vertex, degree, cut and small-set assumptions there, writing \(V\subset[n]\) for its vertices, \(0<\lambda\le10^{-6}\) and \(D\ge1\) for its fixed constants.
Take \(b=\log n,\ L=e^{A b^3}\) with fixed \(A\ge1\), and fix \(a,\beta>0\).
Put \(g=\beta n/b^{16}\).
Allow any real \(t\ge a n/b^3\).
For vectors \(v_i\in\mathbb C^2\), offsets \(p_{ij}\in\mathbb C^2\) and multipliers \(r_{ij}\) with all norms and moduli at most \(L\), suppose for every ordered graph edge
\[
     \|v_j-p_{ij}-r_{ij}v_i\|\le L e^{-t},\qquad
                     |v_i\wedge v_j|\ge L^{-1},                          \tag{1}
\]
where \(v\wedge w=v_1w_2-v_2w_1\).
In every subset of at least \(10^{-5}D\) neighbors of a vertex require a pair of vectors with wedge of modulus at least \(L^{-1}\).

Use a single sample, with at most \(n^{1/2}\) complex parameters and at most \(n^A\) candidate offsets per ordered pair, linear in those parameters with fixed complex coefficients.
All candidates have norm at most \(L\) at the actual parameters.
For each graph edge in each orientation fix the choice of candidate in (1) before the count.
For all sufficiently large \(n\) there is a family of at most \(\exp(C n)\) records, depending only on the graph, fixed data and constants, **independent of \(t\)**.
Each record names a subset \(J\subset V\) and gives a pass or fail for each ordered pair of distinct sites in \(J\) and each candidate offset there.
For every data set satisfying the hypotheses some record omits at most \(\lambda n\) sites in \(V\), and for all indicated tests
\[
          |v_i\wedge(v_j-p_{ij})|\le e^{-t}
           \quad\Longrightarrow\quad\text{pass}
           \quad\Longrightarrow\quad |v_i\wedge(v_j-p_{ij})|\le e^{-t+g}. \tag{2}
\]
The records can be listed measurably for Borel coefficients.

One can include \(O(n)\) additional sites with the same bounds on vectors and candidates and the same tests.
For each recovery choice with its particular \(J\), allow any additional site to be included if it has two incoming relations as in (1) from transverse directions in \(J\), with the same lower bound for the pair wedge.
The two incoming relations need only the residual and size bounds.
One may likewise add back omitted sites satisfying this condition using \(J\) before the additions.
The possible pairs of incoming relations at each target, including their offset labels, must come from fixed lists of bounded length.
Enlarge \(A\) by a fixed amount for polynomially many candidate tests if needed.
The constant \(C\) may depend on all fixed bounds.

Consequently the count over \(O(\log n)\) samples, even with a separate \(t\) in each, is \(\exp(O(n\log n))\).
This allows an initial \(\exp(O(n\log n))\) common choice of data including the edge labels and a further \(\exp(O(n))\) choice of graphs or used sites per sample.
The result addresses the [implicit equations proposal](../ledger/Yin_L_F0080_v11.md#implicit) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## Intersections with bounded local degree

Set \(H=\lceil10\log\log n\rceil\), \(\sigma=g/(100H)\), and \(\epsilon=L e^{-t}\).
Use the [intersection formulas](Yin_C_F0429_v1.md#formulas), calling an arrow weak when \(|r_{ij}|< e^{-\sigma}\), strong otherwise.
Every fixed power of \(L\) can be absorbed into \(Q=e^{C_0 b^3}\) by enlarging \(C_0\).
Take \(Q\) sufficiently large in each one-step estimate below.

* If \(i\to j\) is strong, from \(v_j\) known with error \(\eta\) recover \(v_i\) by intersecting the line through \(p_{ji}\) in the supplied direction and the span of the supplied vector minus \(p_{ij}\).
  The two directions have wedge of modulus at least \(L^{-1}e^{-\sigma}/2\) if \(\eta+\epsilon\le Q^{-1}e^{-\sigma}\).
  The error is at most \(Q e^\sigma(\eta+\epsilon)\) by the residual in the two equations and inversion of the two-by-two matrix.
* For incoming arrows to \(j\) from \(i,l\) with \(|v_i\wedge v_l|\ge L^{-1}\), let \(T(w_i,w_l)\) be the intersection of the lines through \(p_{ij},p_{lj}\) in the supplied directions \(w_i,w_l\).
  If both direction errors are at most \(\eta\le Q^{-1}\), then \(|w_i\wedge w_l|\ge L^{-1}/2\).
  Writing \(M=\max(|r_{ij}|,|r_{lj}|)\) we have
  \[
          \|T-v_j\|\le Q(\epsilon+M\eta),\qquad
          \|DT\|\le Q(\epsilon+M).                                      \tag{3}
  \]
  The derivative is with respect to the supplied directions in the maximum of Euclidean norms.
  In fact \(w_i\wedge(v_j-p_{ij})\) has modulus at most \((L+1)\epsilon+L M\eta\), and likewise for the other row.
  Invert the matrix of the two wedge equations to obtain the first estimate.
  For the derivative the right sides after differentiation are wedge products of the changes of the directions with \(T-p_{ij}\) or \(T-p_{lj}\).
  These latter vectors have norm bounded by a fixed power of \(L\) times \(\epsilon+M\), by the first estimate and (1).
  The inverse matrix again costs only a fixed power of \(L\), proving (3).

Each intersection is rational with a bounded number of inputs and fixed numerator and denominator degrees.
We retain equations for its coordinates instead of expanding repeated substitutions.

<a id="weak"></a>
## Many weak arrows give a contractive map

Suppose at least \(Dn/100\) ordered edges are weak.
For \(A_0\subset V\) let \(W(A_0)\) consist of vertices receiving at least \(10^{-5}D\) weak arrows from \(A_0\).
Let \(J(A_0)\) be the set of sites in \(V\) with at least \(10^{-5}D\) neighbors in \(W(A_0)\).
If \(|V\setminus A_0|\le\lambda n\), then
\[
                     |W(A_0)|\ge10^{-3}n,\qquad
                     |V\setminus J(A_0)|\le\lambda n .
\]
Indeed at least \((1/100-4\lambda)Dn\) outgoing weak arrows remain, and fewer than \(10^{-3}n\) such targets could account, together with all other targets, for at most \((4\cdot10^{-3}+10^{-5})Dn\).
The second assertion follows from the cut bound on the deficient sites and \(W(A_0)\), as in the [common extension](Yin_C_F0429_v1.md#many).

The map \(J(\cdot)\) preserves inclusions.
Starting from \(V\) and iterating it gives a decreasing sequence stabilizing at \(J_*=J(J_*)\) with \(|V\setminus J_*|\le\lambda n\).
Write \(W_*=W(J_*)\).
For each site in \(W_*\) choose a transverse pair of incoming weak arrows from \(J_*\).
For each site in \(J_*\) choose a transverse pair from \(W_*\), with arrows now of either kind.
Such choices exist by the neighbor hypothesis.
Use two separate lists of coordinates even at sites in both sets.
Denote the first list of intersection functions by \(\Phi_1\), from directions on \(J_*\) to vectors on \(W_*\), and the second list by \(\Phi_2\), going back.

On the closed ball of radius \(e^{-\sigma}\) about the true list on \(J_*\), in maximum norm, the first map has error at most \(Q(\epsilon+e^{-2\sigma})\le Q^{-1}\) from the true list on \(W_*\).
Its derivative has norm at most \(2Qe^{-\sigma}\).
On the needed inputs of the second map its derivative has norm at most \(Q^2\), increasing \(Q\) in advance to dominate \(L+1\).
The composite \(\Phi=\Phi_2\Phi_1\) therefore has derivative norm at most \(2Q^3 e^{-\sigma}<1/2\).
At the center its defect is at most \(Q^4\epsilon\) by (3).
Here \(\log Q=o(\sigma)\) and \(\sigma=o(t)\) uniformly, so this defect is less than half the radius.
Consequently the composite maps the ball into itself, and successive iteration from the center converges by the geometric difference bound to a fixed point with error at most \(2Q^4\epsilon\).
No number of iterations enters the equations.

For the computed values \(z\) on \(J_*\) and intermediate values \(y\) on \(W_*\) use
\[
                          y=\Phi_1(z),\qquad z=\Phi_2(y).
\]
At this solution, the Jacobian of the residuals in \((z,y)\) is invertible since elimination gives \(I-D\Phi\), invertible by the geometric series.
Here complex coordinates can be viewed as pairs of real coordinates.
Clearing nonzero denominators preserves invertibility at a zero because each residual derivative is multiplied there by its nonzero denominator.
This gives \(O(n)\) real polynomial equations of bounded degree in as many implicit variables with the offset parameters left free.
Use \(J=J_*\).

<a id="strong"></a>
## Few weak arrows and extension

When fewer than \(Dn/100\) ordered edges are weak, use the [short paths](Yin_C_F0429_v1.md#few).
Indeed the pairs strong in both directions have at least \(Dn/10\) edges.
Deleting vertices of current degree below \(D/50\) leaves at least \(10^{-3}n\) vertices by the degree bound.
The small-set condition makes the closed neighborhood in this remaining graph of any nonempty set of size at most \(b^4\) more than twice as large.
Otherwise its size is at most \(2b^4\), with at least \(D/100\) times the original set size in edges by minimum degree.
This contradicts the small-set bound.
Thus radius-\(H\) balls have at least \(b^4\) vertices and at most \(n/b^2\) selected roots can meet them all by sampling with probability \(1/(2b^2)\), using Markov's inequality for size and the union bound over balls.

Use the actual root values as free variables.
Recover from them along a shortest-path forest by the strong formula, using arrows directed toward the roots.
Each site gets one equation for its vector.
The maximum error at distance \(s\le H\) is at most \((2Qe^\sigma)^s\epsilon\).
This follows by induction, since \(H\sigma=g/100,\ H\log(2Q)=o(g)\), and \(g=o(t)\) keep all errors in the range of the strong formula.
Use transverse pairs from the remaining graph to extend to all but at most \(\lambda n\) of \(V\).
The cut estimate and the neighbor property suffice as in the second count for the weak case.
The extension uses (3), and we keep all already computed sites.
Take \(J\) to be this final set.
These equations in computation order have triangular implicit Jacobian with identity diagonal before denominators are cleared.

In both cases one additional level of (3) gives the allowed extra sites.
It preserves regularity by the block triangular form, and the final maximum error on the sites used in (2) is at most \(e^{-t+g/5}\) for large \(n\).
All choices of arrows, pairs, sites, roots and extra relations cost at most \(\exp(O(n))\).
In fact the graph has bounded degree, one may fix orders for every choice from a set, and each additional site has a bounded list of incoming pairs.

<a id="count"></a>
## Counting strict signs with implicit variables

We justify the following estimate.
Take \(q\) polynomial equations and \(s\) polynomial strict sign tests on \(k=p+q\) real coordinates, all of degree at most a fixed \(d\ge1\).
On the solutions regular in the last \(q\) coordinates, at most
\[
                            C_d^k(s+1)^p                               \tag{4}
\]
different strict sign patterns occur.
No restriction is required on components elsewhere.

<a id="bb12"></a>
Here is the external input used for (4).
[Barone and Basu, BB12, Theorem 1.1, arXiv v4, p. 3](https://arxiv.org/pdf/1104.0636#page=3) bounds the sum of numbers of semialgebraically connected components of the realizations of all signs on the common real zero set.
In its equal degree bound form the summand at \(j\le k'\), for ambient dimension \(k\), real dimension \(k'\), equation degrees at most \(d_0\) and test degrees at most \(d\), is
\[
       4^j\binom{s+1}j
       \left(\binom{k+1}{k-k'+j+1}(2d_0)^{k-k'}d^j
                 \max(2d_0,d)^{k'-j}+2(k-j+1)\right).
\]
We use the checked statement as an established theorem over \(\mathbb R\), without a review of its proof.
Each realized strict pattern contributes at least one component.
For \(d_0=d,\ k'\le p,\ k\ge1\), the finite sum is bounded by (4), enlarging \(C_d\) to include the binomial, linear and summation factors in \(k\).
The zero-variable case is immediate.

To apply the bound when \(q>0\), choose one regular witness for each realized strict pattern, doing nothing if there are none.
Perturb the equations \(F_i(x)\) to \(F_i(x)+a_i\cdot x+c_i=0\) with arbitrarily small real parameters.
The [real implicit function theorem](../audits/literature/dO14/Yin_U001.md#do14-u001) applied at each witness with the first \(p\) coordinates fixed preserves a solution realizing its strict signs under all sufficiently small perturbations.
There are finitely many witnesses.

We can also ensure that the full gradients are independent at every real zero.
Indeed a dependence with coefficients \(u_i\) can be normalized by \(u_j=1\) at some index.
Given \(x\), the other \(q-1\) coefficients and the \(q-1\) other vectors \(a_i\), the dependence determines \(a_j\).
Then the equations determine every \(c_i\).
This parameterizes all bad perturbations by finitely many polynomial maps from dimension
\[
                  k+q-1+k(q-1)=q(k+1)-1
\]
to dimension \(q(k+1)\).
Their images have measure zero since on bounded boxes the maps are Lipschitz, and subdividing a box into side \(h\) cubes gives total covering volume \(O(h)\) in the target.
At every real zero for the resulting good perturbation, an invertible \(q\)-column minor now gives a local graph over \(p\) coordinates.
Thus the real dimension is at most \(p\).
Explicitly one may cover by countably many such patches, locally Lipschitz by the implicit function theorem, so projection onto any \(p+1\) coordinates has measure zero by the same cube argument and cannot have interior.
Apply the cited bound on this perturbed variety to the unchanged sign tests.
When \(q=0\) use the whole space directly.

<a id="records"></a>
## Applying the count

For each discrete choice above, retain the real and imaginary coordinates of all computed vectors as variables in the corresponding equations.
Use the free parameters for the offsets and any supplied roots, with one more real parameter for a positive test threshold.
Thus \(p=O(1+n^{1/2}+n/b^2)\), \(q=O(n)\).
Each intersection imposes the equations for the target coordinates equal to its rational output with denominators cleared, imposing nonvanishing by strict signs of squared moduli.
All equations and tests have degree bounded by an absolute constant.
For every candidate on two computed vertices test its computed squared wedge modulus against the square of the threshold.
At the actual data one may choose the threshold in
\[
                         (e^{-t+g/2},2e^{-t+g/2})
\]
avoiding all ties.
Indeed the approximation error in the wedge is at most \(O((1+L)e^{-t+g/5})\), by the bounds on all vectors and offsets, hence negligible compared to the lower end.
This gives the required two implications in (2).
In counting, let the threshold be free, only requiring strict positivity.

The number \(s\) of tests is at most polynomial in \(n\).
By (4) the number of patterns at regular solutions is at most \(\exp(O(n))\), since \(p\log(s+1)=O(n)\).
The union over the discrete choices and the product over samples give the claimed bounds.
The true multipliers, numerical thresholds and sizes of the offsets enter the estimates without needing any discretization in this count.

For measurability consider the unperturbed system with its strict tests.
For a given pattern, exhaust all coefficient and variable spaces by closed bounded boxes and require margins at least \(1/l\) in every strict test and in the absolute implicit Jacobian determinant, taking the union over positive integers \(l\).
Each restricted system gives a compact set of coefficients and witnesses, whose projection to coefficients is compact.
Thus the feasibility set is Borel.
List the feasible strict patterns in a fixed order, translating each into its pass decisions and padding by blanks where needed.
Finitely many discrete cases and Borel choices of coefficients preserve measurability.

## Current assessment

[Selected decision](#decision-implicit-reviewed)

## Assessment history

### Decision implicit-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:47 |
| status | open |
| reason | A stable pair of vertex sets gives a regular implicit solution in the many-weak case, and ordered equations describe the short paths in the other case. Both use one count of strict signs. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One-sample count](#statement) | Graph hypotheses, threshold uniformity, optional extensions, sample products and measurability. |
| argument | [Intersection estimates](#proof) | Directional derivatives and residual bounds at the required precision. |
| support | [Weak arrows](#weak) | A monotone selection of sets, contraction and invertible implicit derivative. |
| support | [Short paths](#strong) | Selection of roots, extension, errors, and counting discrete choices. |
| support | [Strict signs](#count) | Perturbation to a regular real algebraic set and use of its dimension. |
| support | [Records of tests](#records) | Variables, polynomial degrees, free threshold, error margins and Borel enumeration. |
| dependency | [Two-direction graph](Yin_C_F0429_v1.md#statement) | Underlying graph conditions. |
| dependency | [Implicit equations proposal](../ledger/Yin_L_F0080_v11.md#implicit) | Exploratory source of the construction. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure convergence question. |
| dependency | [Intersection formulas](Yin_C_F0429_v1.md#formulas) | The two rational operations and their error estimates. |
| dependency | [Common extension](Yin_C_F0429_v1.md#many) | Neighbor counts used for the stable sets. |
| dependency | [Short paths](Yin_C_F0429_v1.md#few) | Strong subgraph and ball covering. |
| dependency | [Barone and Basu, BB12, Theorem 1.1, arXiv v4, p. 3](#bb12) | Established component bound for sign conditions at the indicated statement in real dimension at most p. |
| dependency | [Real implicit function theorem](../audits/literature/dO14/Yin_U001.md#do14-u001) | Persistence at regular witnesses and local graphs. |

### Decision implicit-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:52 |
| status | proved |
| reason | The implicit equations have an invertible derivative at the required witnesses. The separate inspection confirms both recovery cases and the dimension bound for signs including a free threshold. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One-sample count](#statement) | Graph hypotheses, threshold uniformity, optional extensions, sample products and measurability. |
| argument | [Intersection estimates](#proof) | Directional derivatives and residual bounds at the required precision. |
| support | [Weak arrows](#weak) | A monotone selection of sets, contraction and invertible implicit derivative. |
| support | [Short paths](#strong) | Selection of roots, extension, errors, and counting discrete choices. |
| support | [Strict signs](#count) | Perturbation to a regular real algebraic set and use of its dimension. |
| support | [Records of tests](#records) | Variables, polynomial degrees, free threshold, error margins and Borel enumeration. |
| dependency | [Two-direction graph](Yin_C_F0429_v1.md#statement) | Underlying graph conditions. |
| dependency | [Implicit equations proposal](../ledger/Yin_L_F0080_v11.md#implicit) | Exploratory source of the construction. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure convergence question. |
| dependency | [Intersection formulas](Yin_C_F0429_v1.md#formulas) | The two rational operations and their error estimates. |
| dependency | [Common extension](Yin_C_F0429_v1.md#many) | Neighbor counts used for the stable sets. |
| dependency | [Short paths](Yin_C_F0429_v1.md#few) | Strong subgraph and ball covering. |
| dependency | [Barone and Basu, BB12, Theorem 1.1, arXiv v4, p. 3](#bb12) | Established component bound for sign conditions at the indicated statement in real dimension at most p. |
| dependency | [Real implicit function theorem](../audits/literature/dO14/Yin_U001.md#do14-u001) | Persistence at regular witnesses and local graphs. |
| review | [Independent review](../audits/reviews/Yin_R_F0474_v1.md#finding) | All proof steps with extension and measurability, checking both external inputs at statement level. |
