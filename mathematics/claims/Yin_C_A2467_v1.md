---
author: Yin
---

# Finite triangular selections from affine actions and actions on trees

I obtained this result on 29 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In [C2450](Yin_C_A2450_v1.md#statement) a proper cocycle in copies of the regular representation gives finite matched restrictions for comparing logarithms.
Here we obtain finite diagonal blocks in an actual stationary triangular order, allowing an arbitrarily small proportion of omitted vertices.
The argument applies to extensions, to actions on trees, and to some representations permuting summands with infinite stabilizers.
The main estimate converts a scalar potential on Gaussian data into probabilities on the indices of the summands or on a second set of labels.

## Statement

### Graph property

All groups are countable and discrete.
For a group \(Q\) use the graphs with finitely many types and a finite list of displacements in [C2465](Yin_C_A2465_v1.md#graph-and-matching).
Allow random subsets of the row and column sites, called present sites, and a random graph between the present sites, stationary under simultaneous right translations.
Assume it admits a jointly stationary perfect matching on the present sites.
All constructions may extend the probability space.

Write \(Q\in\mathcal T\) if for every such law and every \(\epsilon>0\) there is a jointly stationary selection as follows.

* Select disjoint, finite, nonempty square blocks of present row and column sites, with a perfect matching within each.
  Give the blocks a total order with no edge from an earlier row block to a later column block.
  These requirements concern the original graph, including **all** edges between selected sites.
* The expected number of present but unselected rows at \(1\) is less than \(\epsilon\).

The same loss holds on the column side by counting along matchings.
By [C2465](Yin_C_A2465_v1.md#the-triangular-form) this attains arbitrarily closely the full count for the support test by finite cut components.

For a group \(H\) write \(H\in\mathcal U\) if whenever \(Q\) maps onto a subgroup of \(H\) with kernel in \(\mathcal T\), we have \(Q\in\mathcal T\).
In particular \(\mathcal U\subseteq\mathcal T\).

### Group constructions

The class \(\mathcal T\) is closed under subgroups and directed unions.
The class \(\mathcal U\) is closed under subgroups, directed unions and extensions.
It includes the following groups.

1. Groups satisfying the right Følner condition.
2. Groups acting on a countable tree by graph automorphisms with vertex stabilizers in \(\mathcal U\).
3. Groups \(H\) with a proper affine isometric action \(\alpha\) on a separable real Hilbert space
   \[
        V=\bigoplus_{y\in Y} V_y,\qquad
        \alpha_h(z)=b_h+U_h z,\qquad U_h V_y=V_{y h^{-1}},           \tag{1}
   \]
   where \(Y\) is a countable right \(H\)-set with point stabilizers in \(\mathcal U\).
   Here proper means \(\{h:\|b_h\|\le L\}\) is finite for every \(L<\infty\).

Thus finite products and iterated extensions of groups with proper cocycles in copies of their regular representations are covered.
No finiteness of edge stabilizers in the tree assertion is required.

### Determinant consequence

Use \(G\to Q\), kernel \(N\), matrix \(A\), block size \(l\) and traces as in [C2465](Yin_C_A2465_v1.md#actual-ranks-and-logarithms).
Take \(Q\in\mathcal T\), with \(k\ge1\) row types and \(k\) column types and a perfect matching on the types.
Let \(S\) range over finite nonempty square restrictions with a perfect matching, using \(m_S\) sites on each side.
Let \(A_S\) keep all the terms of this restriction, as a square matrix over \(N\).
Write \(\ell\) for the trace logarithm of absolute value counting a kernel as \(-\infty\).
Then
\[
  \frac{\Phi_A(t)}{k}\ge\inf_S\frac{\Phi_{A_S}(t)}{m_S}
    \quad(t>0),\qquad
  \frac{\ell(A)}{k}\ge\inf_S\frac{\ell(A_S)}{m_S}.                  \tag{2}
\]
As in [C2450 (3)](Yin_C_A2450_v1.md#statement), use of a common \(S\) is valid for any finite positive combination of regularized tests on the same formal support, or any finite positive combination of full logarithms there.
Entries may be specialized to zero in the tests.
In particular an integral matrix with every such restriction injective has full rank and nonnegative logarithm if \(N\) has nonnegative omitted-zero logarithms on all integral square matrices.
This leaves the question of cancellations on the finite restrictions.

## Argument

### Ordering before taking finite parts

Start with any graph law in the definition of \(\mathcal T\).
Choose a stationary total preorder on the present sites in which each column is at most every incident row.
Call the subgraph of edges within ties \(D\).
Require a jointly stationary fractional matching in \(D\) saturating all present sites.
Minimize the expected number of edges of \(D\) counted at the rows at \(1\).
The completely tied order is feasible, and a minimizing law exists by compactness of the joint laws of the graph, presence and comparison bits and fractional edge values.
Indeed the graph marginal is fixed, all constraints are closed, and the objective uses finitely many coordinates.
There is also a jointly stationary ordinary perfect matching in \(D\) by [C512](Yin_C_A0512_v1.md#an-ordinary-matching-up-to-arbitrarily-small-loss).
As in [C2447](Yin_C_A2447_v1.md#choosing-a-law-and-removing-edges), take joint limits achieving the full density from the short augmenting path argument.
One counts only present sites in it.

We use the following conclusion of the method of [C2447 (4) and (5)](Yin_C_A2447_v1.md#approximation-in-probability).
Write \(\langle\cdot\rangle_E\) for expected sums on \(D\) over the row ends at \(1\), orienting edges from columns to rows, and \(d\) for the difference at the row minus the column.
If \(X\) is any jointly stationary real edge field on \(D\), square integrable in this count, with signed sum zero on every finite closed walk, there are stationary real vertex fields \(z_j\) with
\[
                 \left\langle \mathbf1_{\{d z_j\ne X\}}\right\rangle_E
                                    \longrightarrow0 .                \tag{3}
\]
Here the fields can be taken measurable on the given marked space, using countably many real coordinates.

In fact maximize the expected weight of a fractional matching in \(D\) with edge weights \(j+X_e\).
Use [C512 (6)](Yin_C_A0512_v1.md#stationary-fractional-matchings-and-potentials) on the joint law, putting zero capacities at absent sites by omitting the incident edges and taking prices there zero.
The optimal matching has expected size within \(2\langle|X|\rangle_E/j\) of full by comparison to the given matching.
It is supported on the zero set of \(d z_j-X\ge0\), taking \(z_j\) equal to the row price minus \(j\) and the negative column price.
This field of nonnegative differences minus \(X\) still has signed sums zero.
Within a tie, order the components of \(D\) by independent continuous marks, then refine within each component by the potential obtained by integrating \(d z_j-X\) along paths.
Only differences are used, so the resulting preorder is stationary.
All old strict inequalities persist, and exactly the edges of the zero set stay tied.
Independent marks on components can be assigned by enumerating the classes on the countable vertex set and using independent variables conditionally on the classes.
Their joint law is independent of the enumeration.
The same applies below.
Any limiting joint law of these preorders, graphs and maximizing matchings has full fractional coverage.
Minimality forces the expected number of ties lost on edges to tend to zero.
This proves (3).

### Obtaining labels

Here is a sufficient condition for this graph law.
Suppose \(L\) is a countable right \(Q\)-set and all its point stabilizers belong to \(\mathcal T\).
Suppose there are jointly stationary probability vectors \(\mu_a\) on \(L\) at present sites, with arbitrarily small
\[
                  \left\langle\|\mu_{a'}-\mu_a\|_1\right\rangle_E ,
                     \qquad e=(a,a').                               \tag{4}
\]
Stationarity translates the labels on the right as well.
Then the required finite triangular selections exist.

Indeed sample from the vectors using a common family of independent mean-one exponential clocks on \(L\).
The probability of disagreement is at most the distance in (4), by the calculation in [C2450 after (7)](Yin_C_A2450_v1.md#from-4-to-finite-parts), following [Angel and Spinka, Proposition 6](../literature/pdf/AS19--arxiv-v2.pdf#page=6).
Give each matched pair in \(D\) the sampled label of its row.
Only a set of arbitrarily small expected count changes labels by the matching edges in (4).
Since degrees are bounded, the expected count of edges of \(D\) with different labels is still arbitrarily small.
Omit all matched pairs touching these edges.
For any remaining site at \(x\) of label \(y\) the value \(yx^{-1}\in L\) is a stationary discrete mark.
By truncating to a large finite set of these marks, omitting a pair if either mark is outside, the additional expected loss can be made arbitrarily small.

There are now only finitely many orbits of labels used.
For one label \(y\) representing an orbit, let \(J\) be its stabilizer.
The sites assigned that label lie in finitely many sets of positions \(x_0J\), since \(yx^{-1}=yx_0^{-1}\) implies \(x_0^{-1}x\in J\).
The graph of remaining edges of \(D\) at that label is thus a stationary graph over \(J\), using the cosets and old types for the new types.
Its list of displacements is finite by changing representatives, and the remaining matching is perfect.
Use \(J\in\mathcal T\) there.

For precision about stationarity, condition the resulting selection law on the graph of that label, including site presence.
These conditional probabilities can be taken equivariant almost surely under \(J\).
Indeed the countably many conditional probabilities of cylinders from the joint law are equivariant by uniqueness of conditional expectation.
Their consistency holds simultaneously almost surely and gives the conditional law by finite marginals.
Transport to all labels in the orbit, using independent conditional choices given the collection of graphs.
This gives a stationary extension under \(Q\).
The total expected loss at \(1\) for that orbit equals the expected loss for label \(y\) summed over its finitely many new row types at \(1\in J\).
To see this, translate the event for a site at \(x_0\) labelled \(y\) by \(x_0^{-1}\).
Different positions modulo right \(J\) give different labels at \(1\).
Thus the further loss can be made arbitrarily small in total.

Within each label split the selected blocks by the old ties.
Indeed the matching internal to a block uses edges of \(D\), so the parts are square with a perfect matching.
Order first by the original preorder, then within ties by an independent random order of the labels from continuous marks, then by the selected order for the label.
Edges across distinct old levels respect this order.
Edges within a level are all in \(D\), and none among the retained sites cross labels.
This proves the sufficient condition.

### From scalar differences to probabilities

Suppose \(Q\) acts by (1), allowing now a nonproper action.
Assume the stabilizers on \(Y\) are in \(\mathcal T\).
In addition suppose that for every \(B\ge1\) on the set
\[
               W_B=\bigcup_{q\in Q}\{v:\|v-b_q\|\le B\}
\]
there is an equivariant Lipschitz map \(\lambda_B\) to probability vectors in \(\ell^1(Z)\) for some countable right \(Q\)-set \(Z\) with stabilizers in \(\mathcal T\).
Equivariance means \(\alpha_{s^{-1}}\) on the argument corresponds to right translation by \(s\) on the labels.
The Lipschitz constant may depend on \(B\).
We prove (4) on \(Y\sqcup Z\).

Set \(c_a=b_{x^{-1}}\) for a site at \(x\) and \(h_e=c_{a'}-c_a\).
The \(c_a\) transform by \(\alpha_{s^{-1}}\) under right translation by \(s\).
The \(h_e\) transform by its linear part and have uniformly bounded norm, say at most \(K\), by the displacement list.
Adjoin a standard real Gaussian linear process \(\xi\) on \(V\), independent of the graph data, with \(\mathbb E[\xi(v)\xi(w)]=\langle v,w\rangle\).
Use independent normals in orthonormal bases of the summands, taking series in \(L^2\).
A translation transforms the process by the same orthogonal change of coordinates, so \(X_e=\xi(h_e)\) is a stationary real field.
It has zero sums around finite walks and (3) applies.
The countably many changes of coordinates are measurable and consistent almost surely by the linear isometries on these \(L^2\) series.

Fix \(j\) and use a second independent process \(\xi'\) given the same base data.
Use primes for the construction from it, and put
\[
        U_a^0=z_j(a)-z'_j(a),\qquad \eta=\xi-\xi',
        \qquad T_a=\max(-R,\min(R,U_a^0)),\quad R\ge1 .
\]
Off a set of edges of expected count \(\delta_j\to0\), \(dU^0=\eta(h_e)\).
Write \(E_0\) for conditional expectation over the two processes given the base and let
\(s_a=E_0[(T_a/R)^2]\), meaning the conditional second moment.
The variable \(T_a\) has conditional mean zero by exchange.
Use the product expansion of [C2447](Yin_C_A2447_v1.md#controlling-variations-of-the-potentials) with factors indexed by \(Y\).
For \(T_a/R\) split the squared norm of each term with exact nonempty finite coordinate support equally over its support, obtaining a nonnegative vector \(m_a\) on \(Y\).
Here each factor uses both processes on \(V_y\).
The expansion groups terms by the factors on which they have mean zero, taking constants on all others.
It is complete by density of finite coordinate functions, and the norms of the groups transform by permutation even with orthogonal changes within summands.
Thus the vectors are stationary and
\[
 \|m_a\|_1=s_a,\qquad
 |s_{a'}-s_a|\le\|m_{a'}-m_a\|_1
             \le 2\big(E_0|dT|^2\big)^{1/2}/R .
\]
The last bound is Cauchy--Schwarz on the squared norms of the orthogonal pieces.
The clipping gives
\[
                 \left\langle E_0|dT|^2\right\rangle_E
                             \le C+4R^2\delta_j,                     \tag{5}
\]
using \(|dT|\le|\eta(h_e)|\) on good edges.
Constants \(C\) may increase and depend only on the fixed graph bounds and \(K\).

Also form \(v_a\in V\) by
\[
              \langle v_a,w\rangle=\tfrac12 E_0[T_a\eta(w)] .
\]
The vectors transform by the linear part.
The process \(\eta/\sqrt2\) is an isometry to conditional \(L^2\).
Thus \(\|d v\|^2\le E_0|dT|^2/2\) and
\(\|d v-h_e\|^2\le E_0|dT-\eta(h_e)|^2/2\).
If \(s_a,s_{a'}\le u\) for \(0<u<1\), the conditional probability of clipping at either end is at most \(2u\).
On good edges the error is zero without clipping and at most \(|\eta(h_e)|\) otherwise.
On exceptional edges it is at most \(2R+|\eta(h_e)|\).
The fourth moment of \(\eta(h_e)\) is at most \(12K^4\).
Consequently
\[
 \left\langle \mathbf1_{\{\max(s_a,s_{a'})\le u\}}
                           \|d v-h_e\|^2\right\rangle_E
           \le C\big(\sqrt u+R^2\delta_j+\sqrt{\delta_j}\big).         \tag{6}
\]
This follows by conditional Cauchy--Schwarz on the clipping event and Cauchy--Schwarz in the full edge count on the exceptional set.

Here are the probability vectors, omitting terms of weight zero.
Take weight \(\theta_a=\min(1,s_a/u)\) on \(m_a/s_a\).
In the remaining weight \(1-\theta_a\) take the mixture with weight \(t_a=\min(1,\|v_a\|/B)\) on the first of
\[
           \left(\frac{\|v_a(y)\|^2}{\|v_a\|^2}\right)_{y\in Y},
                         \qquad \lambda_B(c_a-v_a).                  \tag{7}
\]
The second is defined whenever needed, and all distributions have the required transformation law.

For clarity, comparing two mixtures costs at most twice the change of a weight plus the two component distances each multiplied by the smaller of the respective weights.
For the outer mixture the weight change and the weighted distance between normalized \(m\)'s cost at most \(4\|m_{a'}-m_a\|_1/u\), by subtracting the normalization factors.
For the inner one the changes of \(t\) and weighted distances of squared coordinate norms cost at most \(6\|d v\|/B\), as in [C2450 (7)](Yin_C_A2450_v1.md#from-4-to-finite-parts).
Whenever both second terms of (7) have positive final weight, their distance is at most \(\operatorname{Lip}(\lambda_B)\|d v-h_e\|\) and both \(s\)'s are below \(u\).
By (5), (6) and Cauchy--Schwarz, for fixed \(B,u,R\) the upper limit in (4) as \(j\to\infty\) is at most
\[
              C\left(\frac1{Ru}+\frac1B+
                                \operatorname{Lip}(\lambda_B)u^{1/4}\right).
\]
Choose \(B\) large, then \(u\) small, then \(R\) large.
This proves (4).

### Group constructions and the maps on the orbit neighborhoods

A finite group has property \(\mathcal T\) by using the whole present graph when nonempty.
For passage from \(Q\) to \(J\le Q\), put independent copies of a stationary \(J\)-graph on all right cosets \(Jx\) via right translation.
Its law is stationary under \(Q\).
Apply \(\mathcal T\) and intersect the resulting blocks with the identity coset, keeping nonempty intersections with the inherited order.
All matching edges remain in their own cosets, and the loss at \(1\) is unchanged.
For directed unions take a subgroup in the union containing the finite displacement list.
The graph is a union on right cosets and one can apply \(\mathcal T\) of the subgroup on those cosets, using independent conditional choices as in the label argument and ordering cosets by independent continuous marks.
This proves the two closure assertions for \(\mathcal T\).

The definition of \(\mathcal U\) gives subgroup closure.
For directed unions apply the directed union assertion for \(\mathcal T\) to preimages of the intersections of the image with the subgroups in the union.
For an extension with kernel and quotient in \(\mathcal U\), compose the given map from \(Q\) with the quotient map.
The new kernel maps to a subgroup of the extension kernel with the original kernel in \(\mathcal T\).
Hence the new kernel belongs to \(\mathcal T\), as then does \(Q\).

For each of the three constructions, fix a map \(\rho:Q\to H\) with kernel \(N\in\mathcal T\), without assuming surjectivity.
For the right Følner condition use (4) with labels \(H\) acted on through \(\rho\).
Use the uniform probability on \(F\rho(x)\) for a site at \(x\), choosing \(F\) right Følner for the images of the finite displacement list.
All label stabilizers are \(N\).
This also proves closure of \(\mathcal T\) under finite extensions by using the finite quotient.

For a proper action (1) use the action pulled back to \(Q\).
Each point stabilizer on \(Y\) is in \(\mathcal T\) since the preimage maps to a subgroup of a point stabilizer in \(\mathcal U\), with kernel \(N\).
Take \(Z=H\) with the same right action as in the Følner argument.
Use the probability proportional to
\[
                     (B+1-\|v-b_{y^{-1}}\|)_+,\qquad y\in H .
\]
This is the second distribution of [C2450 (7)](Yin_C_A2450_v1.md#from-4-to-finite-parts).
The sum is at least one on \(W_B\).
The support size is uniformly bounded there by properness, since \(\|b_{y^{-1}}-b_{x^{-1}}\|=\|b_{yx^{-1}}\|\).
Each unnormalized weight is Lipschitz with constant one, and summing over the union of two supports and normalizing gives a finite Lipschitz bound.
This construction is equivariant, proving the assertion by (4).

For the tree take the action pulled back to \(Q\), with a base vertex \(o\).
The \(Q\)-stabilizer of each vertex belongs to \(\mathcal T\) by the hypothesis on \(H\).
Any setwise stabilizer of a nonempty finite set of vertices also belongs to \(\mathcal T\), by subgroup closure for the pointwise stabilizer and finite extension.
Give the edges arbitrary reference orientations.
On the real \(\ell^2\) of unoriented edges use the signed permutation representation carrying oriented edges to their images with orientation signs.
Use the right action on edge labels given by the inverse of the left action.
Let \(b_q\) be the signed path from \(o\) to \(qo\).
Cancellation of backtracking gives the cocycle identity, so (1) holds without requiring properness.
The stabilizer of an edge as a label preserves its endpoint set.

The affine action preserves the countable set \(P\) of finite integral edge chains.
Use the inverse affine action for its right labels.
For \(p\in P\), the finitely supported signed vertex vector
\[
                           \delta_o+\partial p
\]
is equivariant for the affine action on \(p\), since the boundary of \(b_q\) is \(\delta_{qo}-\delta_o\).
Its sum is one.
Thus each stabilizer on \(P\) is contained in the stabilizer of a nonempty finite vertex set and lies in \(\mathcal T\).

For \(\lambda_B\) take as labels the disjoint union of the edges and \(P\).
For a vector \(v\) let \(w_e\) be the squared distance of its edge coordinate to \(\mathbb Z\), and \(s=\sum_e w_e\).
On \(W_B\) the sum is at most \(B^2\) by comparison with an orbit point.
Put weight \(\min(1,16s)\) on the probability proportional to \(w\) on the edges, again dropping terms of weight zero.
Put the rest on the point of \(P\) obtained by rounding to nearest integers.
When needed, rounding is unique since the distance to the lattice is then less than \(1/4\), and gives finite support by square summability.
This map is equivariant under signed permutations and integral shifts with their indicated actions on the labels.
The \(\ell^1\) change in \(w\) is at most \(2B\) times the norm change by Cauchy--Schwarz.
Weighting and normalizing these vectors is Lipschitz by the same estimate as for \(m\) above.
When both rounded terms have positive weight but different labels, the two arguments are separated by at least \(1/2\), since distinct lattice points have distance at least one.
Thus \(\lambda_B\) is Lipschitz.
This gives (4) also in the tree case.

### Passing to the logarithm

Lift a perfect matching of the types.
For a triangular selection of size \(\gamma\), the regularized inequality in [C2465 (1)](Yin_C_A2465_v1.md#the-analytic-comparison) holds even without full rank on the diagonal blocks.
Indeed projecting to their input columns and summing the row residual logarithms precedes any use of rank in that proof.
Each block is an allowed restriction, and the expected sum of the normalized block tests over selected rows is at least \(\gamma\) times the infimum of the normalized test.
The selection works simultaneously for the formal graph, hence also for the combinations in the statement.
Taking \(\gamma\to k\) gives the regularized bound.

For full logarithms first subtract \(l\log t\) on each normalized test with block width \(l\), using its own width in a combination.
For \(t\ge1\) the shifted regularizations decrease to twice the corresponding normalized full logarithms by spectral calculus.
They are bounded below by these limits, so the infimum on the right may be bounded below using the full logarithms before taking the limit on the left.
This proves (2) and the sign assertion.

## Current assessment

[Selected decision](#decision-reviewed-triangular-actions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:05 |
| status | open |
| reason | Independent verification is pending for the probabilistic construction, closure properties and determinant consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stationary selections, all class inclusions and closure assertions, the normalized tests and the consequence under the restriction hypotheses. |
| argument | [Argument](#argument) | Preorder refinement, transport to stabilizers, the Gaussian estimate, probability mixtures and orbit maps, tree rounding and logarithmic limits. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Matching duality (6) and ordinary approximation by augmenting paths for the stationary graph. |
| dependency | [C2447](Yin_C_A2447_v1.md#decision-reviewed-finite-cycles) | Adaptations of optimization and (4)–(5) to tied edges, and the product expansion by nonempty coordinate supports. |
| dependency | [C2450](Yin_C_A2450_v1.md#decision-reviewed-finite-matched-parts) | Normalized distributions in (7), exponential sampling bound and comparison to finite matched restrictions. |
| dependency | [C2465](Yin_C_A2465_v1.md#decision-reviewed-simultaneous-matchings) | Conversion to cut counts and the regularized block argument of (1) before taking ranks. |
| support | [AS19](../literature/pdf/AS19--arxiv-v2.pdf#page=6) | Angel and Spinka, Section 2.2, Proposition 6, (5) and (6), pp. 6–7, shared exponential coupling used as proved in C2450. |

### Decision reviewed-triangular-actions

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:10 |
| status | proved |
| reason | I accept the stationary selections, the group constructions and the determinant comparison. The sign implication requires the stated injectivity and kernel assumptions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stationary selections, all class inclusions and closure assertions, the normalized tests and the consequence under the restriction hypotheses. |
| argument | [Argument](#argument) | Preorder refinement, transport to stabilizers, the Gaussian estimate, probability mixtures and orbit maps, tree rounding and logarithmic limits. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Matching duality (6) and ordinary approximation by augmenting paths for the stationary graph. |
| dependency | [C2447](Yin_C_A2447_v1.md#decision-reviewed-finite-cycles) | Adaptations of optimization and (4)–(5) to tied edges, and the product expansion by nonempty coordinate supports. |
| dependency | [C2450](Yin_C_A2450_v1.md#decision-reviewed-finite-matched-parts) | Normalized distributions in (7), exponential sampling bound and comparison to finite matched restrictions. |
| dependency | [C2465](Yin_C_A2465_v1.md#decision-reviewed-simultaneous-matchings) | Conversion to cut counts and the regularized block argument of (1) before taking ranks. |
| support | [AS19](../literature/pdf/AS19--arxiv-v2.pdf#page=6) | Angel and Spinka, Section 2.2, Proposition 6, (5) and (6), pp. 6–7, shared exponential coupling used as proved in C2450. |
| review | [R2439](../audits/reviews/Yin_R_A2439_v1.md#finding) | All selection, closure, Gaussian, tree and logarithmic assertions and the use of the shared exponential coupling. |
