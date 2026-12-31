---
author: Yin
---

# Finite inputs for integral moment approximation of orbit sums

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), we allow the approximating integral matrices to grow in order.
An average can isolate a desired product in the trace Hilbert norm while losing integrality.
We first recover its individual entries on a limiting graph and then round the averages.
The pointwise information comes from the circle argument in [C2426](Yin_C_A2426_v1.md#what-positivity-and-integrality-force-on-a-circle).

## Statement

Let \(\Delta\) be a finitely generated group and \(A\) a group of order \(L<\infty\) acting on it by automorphisms.
Put
\[
            G=\Delta\times\mathbb Z^A,\qquad
            S(g)=\sum_{\alpha\in A}\alpha(g),
\]
where \(A\) also acts by its regular left permutation on the abelian generators \(z_a\).
Write \(z=z_1\) for the coordinate indexed by the identity of \(A\).
Fix a finite symmetric generating set \(E\) of \(G\).
Use the following finite tuple as in [C2674](Yin_C_A2674_v1.md#statement).
\[
 \begin{split}
   &\text{The elementary symmetric polynomials in the }z_a,\\
   & S\left(\prod_a z_a^{b_a}\right)\quad(0\le b_a<L),\\
   & S(g z^r)\quad (g\in E,\quad 0\le r<L).                           \tag{1}
 \end{split}
\]

Let \(D=\mathbb Z\) or \(\mathbb Z[i]\), and let \(H_p\) be arbitrary discrete groups and \(s_p\ge1\) integers.
Suppose tuples over \(M_{s_p}(D H_p)\) approximate (1), meaning that the traces of all words including adjoints converge to the corresponding group traces.
On each target use the group trace times **normalized** matrix trace.
There is no a priori norm bound.
Then after passing to a subsequence one can include all \(S(g)\), \(g\in G\), in the same moment approximation, using the same orders and groups on that subsequence and retaining (1).
The approximants of each additional operator may be chosen uniformly bounded in norm.

We will also use the following description of local limits.
After removing exceptional rows and columns as below, pass to any subsequence with a local limit for the tuple.
On almost every resulting component, with countable vertex set \(I\) and distinguished vertex \(o\), the tuple acts on \(\ell^2(I)\).
It extends to operators \(F(g)\) for all \(S(g)\) with entries in \(D\) and norms at most \(L\).
The expected diagonal entries at \(o\) of words in these operators and the tuple agree with the source traces.
There is a unitary representation of \(G\) on a possibly larger Hilbert space in which the tuple and all the orbit sums reduce \(\ell^2(I)\) and restrict there to the indicated operators.
In this larger representation every nonconstant monomial in the \(z_a\) has absolutely continuous spectral measures on the circle.
The same assertions hold for a local limit taken with all orbit sums already included in the approximating family.

## Argument

### Bounded rows and a random root

For the finitely or countably many input colors, write \(T_p\) for one operator with source \(T\).
Choose an integer \(K>\|T\|^2\).
Delete the rows and columns whose squared coefficient sums exceed \(K\), by left and right multiplication by the respective diagonal projections keeping the other indices.
The fraction of deleted rows is at most
\[
                    K^{-q}\operatorname{tr}_p((T_pT_p^*)^q)
\]
for each integer \(q\ge1\), by scalar Jensen in the spectral measure at each row over the identity label.
Here \(\operatorname{tr}_p\) denotes the normalized target trace.
The limiting upper bound \((\|T\|^2/K)^q\) tends to zero with \(q\).
The column argument uses the opposite product.
The resulting absolute row and column sums are bounded by \(K\) since any nonzero coefficient has modulus at least one.
Thus the operator norms are at most \(K\) by Cauchy–Schwarz with these row and column sums.
Each input difference tends to zero in the normalized trace Hilbert norm.
Indeed for a discarded projection \(P\) the squared norm of \(P T_p\) is at most \(\operatorname{tr}_p(P)^{1/2}\operatorname{tr}_p((T_pT_p^*)^2)^{1/2}\) by Cauchy–Schwarz.
Use the adjoint for the other side and the triangle inequality.

This change preserves all joint moments, even in the presence of additional uniformly bounded operators.
To see this, the trace Hilbert norm of any fixed product \(X_1\cdots X_b\) of original, trimmed or additional operators or their adjoints stays bounded.
For \(R\ge1\) its singular mass above \(R^b\) is at most the sum of those of the \(X_i\) above \(R\).
Indeed impose on each suffix \(X_{i+1}\cdots X_b\) the condition that its image lie in the input subspace \(|X_i|\le R\).
Each condition costs codimension at most the trace of the discarded projection by polar decomposition of that projection times the suffix.
Their intersection has codimension at most the sum, by stacking these projected maps.
On the intersection the norm bound is \(R^b\), giving the tail inequality by intersection with the strictly higher singular subspace.
The sum of tails is \(O(R^{-2b-2})\) by the available moments.
Integration with the variable \(R^b\) gives the claimed uniform trace Hilbert norm.
Now telescope any word trace and apply cyclicity and Cauchy–Schwarz to the changed factor against the product of the other factors.

Regard the trimmed matrices as arrays on \(\{1,\ldots,s_p\}\times H_p\), with nonzero entries as directed colored edges marked by the coefficients.
The root is a uniform first index at group label one.
Use both directions for distances.
With any fixed finite list of colors the degrees are bounded and the marks range over finite sets.
The law of the graph seen from the root has a subsequential limit on all finite radii and initial color lists.
Indeed successively stabilize in distribution the finite possibilities for the neighborhood of radius \(n\) using the first \(n\) colors.
The restrictions are consistent, so one can sample nested neighborhoods by their conditional probabilities and take their union.
Use only the component of the root.
Relabeling its vertices does not affect the calculations.
A bounded function determined by one such finite neighborhood has convergent expectation.

For every nonnegative measurable rule \(f\) on graphs with an ordered pair of vertices, invariant under relabeling,
\[
                     \mathbb E\sum_{j\in I} f(o,j)
                           =\mathbb E\sum_{j\in I} f(j,o) .          \tag{2}
\]
This is the mass transport identity, as in [L17](../ledger/Yin_L_A0017_v1.md#mass-transport-atoms).
Before the limit, invert the group label of the second site and interchange the two first indices, using simultaneous right translation.
For bounded rules determined by finite neighborhoods and supported on pairs within fixed distance using a fixed finite set of colors, the identity therefore passes to the limit.
On each such pair domain the expected counting measures have finite mass and agree on generating cylinder sets, hence agree on all Borel sets.
Exhaust the pairs and use monotone convergence.
In particular a measurable property holding almost surely at the root holds throughout almost every component, by counting exceptional vertices within each finite neighborhood.
All the array operations below are invariant under relabeling and use finite calculations or countable limits.

### Extending a component representation

The input operators on a component have the given row and column bounds.
Their words have expected root diagonals equal to the source traces by local convergence.
For each star polynomial \(Q\) with rational complex coefficients, the expected spectral measure of \(Q^*Q\) at the root is the source measure by compact support and moment equality.
Thus almost surely at every vertex this measure vanishes above \(\|Q_{\rm source}\|^2\).
Here one first takes the nonnegative mass on the open ray and then uses (2).
It follows that the corresponding spectral projection is zero by vanishing on all vertex vectors.
Take all such polynomials and then approximate coefficients, obtaining a representation on \(\ell^2(I)\) of the unital norm-closed star algebra of the input tuple in \(C^*_r(G)\).

Extend this representation on a larger Hilbert space to one of \(C^*_r(G)\), with \(\ell^2(I)\) reducing the input algebra.
Indeed take an orthogonal direct sum decomposition into cyclic representations of the input algebra, by successively taking cyclic subspaces and their reducing complements or using a maximal family.
Extend each cyclic unit vector state to \(C^*_r(G)\) and take its cyclic representation.
The original cyclic space is isometric to the subspace generated by the smaller algebra on the new cyclic vector, since their inner products are given by the same state on products.
Take the direct sum.
We use the state extension and cyclic representation theorems of Conway, [VIII.5.16](../literature/pdf/Con90.pdf#page=267) and [VIII.5.14](../literature/pdf/Con90.pdf#page=265).
These apply to the unital inclusion just obtained and are accepted here at statement level.
I checked the statements and the quotient, cyclic isometry and state extension steps on printed pages 250–253 of the second edition, without an independent review of the textbook proofs.
The larger space is generated by the vertex vectors under the full representation.
Write the group elements also for their representing unitaries.

### The circle measures at a vertex

The monic equation \(\prod_a(X-z_a)=0\) at each coordinate gives a recurrence of order \(L\), with the inverse of its constant coefficient given by the adjoint.
As its symmetric coefficients are invariant, application in each exponent gives every \(S(\prod_a z_a^{b_a})\), \(b_a\in\mathbb Z\), as a star polynomial with integer coefficients in (1).
It also gives \(S(g z^r)\) for \(g\in E\) and all integer \(r\).
Thus these operators reduce the vertex space and have entries in \(D\) there.

For a nonconstant coordinate monomial \(u\) and a vertex \(j\), let \(\mu_j\) be the average of the spectral measures at \(\delta_j\) of the unitaries \(\alpha(u)\), \(\alpha\in A\).
It is determined by the tuple, regardless of the choice of extension, since its \(n\)-th moment is the \(j\)-th diagonal entry of \(S(u^n)/L\).
Its expectation at the root is Haar probability, by the infinite order of \(u\).
The positive measure \(L(\mu_j+\check\mu_j)\), with the check denoting inversion on the circle, has integer moments even in the Gaussian case.
The circle calculation in [C2426](Yin_C_A2426_v1.md#what-positivity-and-integrality-force-on-a-circle) up to the end of the argument for the continuous part applies to exactly this hypothesis.
The atomic part has integer Fourier coefficients and a positive period, hence is supported on roots of unity.
The continuous part has only finitely many nonzero Fourier coefficients, hence has a trigonometric polynomial density.
Neither the prime congruences nor the later constant-density assertion there are required.

The expected mass on the countable set of roots of unity is zero, so there is no such mass almost surely at any vertex by (2).
Take all the countably many \(u\) at once.
This proves absolute continuity of each \(\mu_j\) and then of each individual spectral measure in its average.
For any Haar null set, its spectral projection for \(u\) kills all the vertex vectors.
Since \(u\) is central, the projection commutes with the whole group and thus kills the larger space.
Consequently \(u^n\) tends weakly to zero as \(|n|\to\infty\) by decay of Fourier coefficients of integrable densities.

### Recovery of all the operators

If families for \(g,l\) at all shifts \(z^r\) have been obtained, multiply to get
\[
        S(g z^{n+r})S(l z^{-n})
           = S(gl z^r)+\sum_{\beta\ne1}
                         S\big(g\beta(l) z^r(z/z_\beta)^n\big).      \tag{3}
\]
All terms of the extra sum tend weakly to zero in the larger space by the preceding paragraph, since \(\alpha(z/z_\beta)\) is nonconstant.
The products on the left reduce the vertex space, so \(S(gl z^r)\) does as well by weak convergence.
All its entries there are limits of entries in \(D\), hence are in \(D\).
Each row and column has at most \(L^2\) nonzero entries by the norm bound \(L\), so finite products retain entries in \(D\).
This gives every \(F(g)\) by induction on word length.
The construction is measurable since the matrix entries are obtained by countable limits already on the vertex space.

Expected moments agree with the source.
Indeed (3) also converges weakly to the desired term in the regular representation, by the same character decay or by escape of the group labels.
In any word with newly adjoined operators, replace one occurrence at a time by the bounded products in (3), taking successive weak limits, also for adjoints.
Each scalar diagonal converges with a uniform bound, so its expectation converges.
At each stage only finitely many occurrences have to be replaced to reduce a moment to the preceding stage.
This proves the moment assertion.
When all orbit sums were included initially, the same extension construction already represents them and gives the same operators by (3).

### Returning to matrices on the original groups

On the limit graph use the squared seminorm \(\mathbb E\|T\delta_o\|^2\).
The expectation of the root diagonal is tracial on bounded measurable equivariant arrays with uniform operator bounds, by (2) applied to products of opposite entries.
The sums are absolutely bounded by the product of the norm bounds by Cauchy–Schwarz.
Thus a fixed product is continuous for this seminorm on uniformly bounded sets by telescoping, and the same is true of adjoints.

We approximate the new operators to arbitrary accuracy in this seminorm by bounded rules on finite neighborhoods, with entries in \(D\), using only the trimmed input colors.
The initial integral polynomial formulas already have these properties.
For one step of (3) average its left side over \(1\le n\le N\).
The average tends in the seminorm to the desired operator by the mixed moments already proved.
Indeed in the source each summand of the error, expanded before summing over \(A\), has pairwise orthogonal labels as \(n\) varies.
The seminorm of the error is at most \(L(L-1)/\sqrt N\).
Each of the finitely many factors for the chosen \(N\) can be replaced to arbitrary precision by the preceding stage, with a uniform bound appropriate to that stage.
To ensure uniform bounds over shifts one can use the following convention at **every** stage.
For any desired integral operator of norm at most \(L\), round a preliminary local approximation entrywise to a nearest element of \(D\), breaking ties by a fixed rule, and retain at most \(L^2\) entries in each row and column as described next.
For real input all calculations before rounding are real.
Rounding increases the distance to the true entry by at most a factor two.
If the preliminary rule has operator bound \(B\), rounding gives absolute row and column sums at most \(4B^2\) by the squared Euclidean norms.
It sends zero to zero.

For a bound independent of the preliminary rule, delete any rounded row or column with squared Euclidean norm exceeding \(L^2\).
Such a row or column disagrees with the true one and hence has squared error at least one by discreteness.
The expected fractions at the root are bounded by the expected squared column error, for rows by (2).
After deletion the new error is bounded in the seminorm by the old error plus \(L\) times the sum of the square roots of these two fractions.
Indeed the new difference is a compression of the previous difference plus the two discarded portions of the true operator, and one uses traciality and its norm bound.
The output has norm at most \(L^2\) by the row and column estimates, also on the original approximating graphs.
All rules still use finite neighborhoods since the preliminary matrices in this induction have finite propagation in finitely many colors, with bounded degrees.
This completes the induction with arbitrarily small error and fixed norm control.

For each fixed rule the same operations on the original graphs give matrices over \(D H_p\).
They preserve right translation and finite column support.
Their mixed moments together with the trimmed inputs converge to the local ones.
The original inputs can replace their trimmed versions by the mixed estimate at the start of the argument.
A diagonal choice over the countably many operators and tests proves the assertion.

## Current assessment

[Selected decision](#decision-reviewed-local-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:00 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite inputs for approximation in joint moments, arbitrary orders and groups, and the representation and circle laws on a rooted limit. |
| argument | [Argument](#argument) | Trimming rows and columns, double counting, extension of vertex states, integer Fourier coefficients, weak limits, rounding and return to integral matrices. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Positive circle measure with integral moments, periodic atomic part and trigonometric polynomial density of the continuous part. |
| dependency | [Con90, VIII.5.14](../literature/pdf/Con90.pdf#page=265) | Cyclic representation for a positive functional on a unital C*-algebra. Accepted at statement level. |
| dependency | [Con90, VIII.5.16](../literature/pdf/Con90.pdf#page=267) | Extension of a state from the unital subalgebra. Accepted at statement level. |
| support | [C2674](Yin_C_A2674_v1.md#decision-reviewed-permissible-orders) | Finite list and product identity in the exact setting, extended here to arbitrary finitely generated base with action. |
| support | [L17](../ledger/Yin_L_A0017_v1.md#mass-transport-atoms) | Terminology of mass transport only. The identity used here is proved directly. |

### Decision reviewed-local-extension

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:04 |
| status | proved |
| reason | The averaged spectral laws remove the only possible atoms in the coordinate directions. Iterated weak limits recover individual integral entries. Moment convergence and rounding then give bounded operators of the original orders, also together with the original inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite inputs for approximation in joint moments, arbitrary orders and groups, and the representation and circle laws on a rooted limit. |
| argument | [Argument](#argument) | Trimming rows and columns, double counting, extension of vertex states, integer Fourier coefficients, weak limits, rounding and return to integral matrices. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Positive circle measure with integral moments, periodic atomic part and trigonometric polynomial density of the continuous part. |
| dependency | [Con90, VIII.5.14](../literature/pdf/Con90.pdf#page=265) | Cyclic representation for a positive functional on a unital C*-algebra. Accepted at statement level. |
| dependency | [Con90, VIII.5.16](../literature/pdf/Con90.pdf#page=267) | Extension of a state from the unital subalgebra. Accepted at statement level. |
| support | [C2674](Yin_C_A2674_v1.md#decision-reviewed-permissible-orders) | Finite list and product identity in the exact setting, extended here to arbitrary finitely generated base with action. |
| support | [L17](../ledger/Yin_L_A0017_v1.md#mass-transport-atoms) | Terminology of mass transport only. The identity used here is proved directly. |
| review | [R2658](../audits/reviews/Yin_R_A2658_v1.md#finding) | Independent review of both coefficient rings, all limit and rounding steps, and the precise use of C2426 and the two accepted statements in Con90. |
