---
author: Yin
---

# Almost unitary identification of normal models with the same ranks

For normal tuples the joint law determines all polynomial ranks.
Weak convergence alone need not preserve those ranks at the matrix stages.
If two sequences recover the masses of the polynomial zero sets, we can identify them at vanishing relative rank by similarities whose distance to the unitaries tends to zero in operator norm.
One application transfers joint eigenvalue prescriptions from a freely chosen sequence to the given matrices.

## Statement

### Two normal models

Let \(X_j,Y_j\) be uniformly bounded commuting normal \(d\)-tuples of complex matrices of sizes \(n_j\to\infty\), with joint diagonal probabilities \(\mu_j,\nu_j\) tending weakly to the same \(\mu\) on \(\mathbb C^d\).
Suppose for every scalar holomorphic polynomial \(p\),
\[
             \mu_j(Z(p)),\ \nu_j(Z(p))\ \longrightarrow\mu(Z(p)),
                      \qquad Z(p)=\{z:p(z)=0\}.                     \tag{1}
\]
Then there are invertible \(S_j\) and unitaries \(U_j\) of those sizes such that
\[
          \|S_j-U_j\|\to0,\qquad
           \max_i\frac{\operatorname{rank}
                        (X_{j,i} S_j-S_jY_{j,i})}{n_j}\to0 .        \tag{2}
\]
In particular \(\|S_j\|\|S_j^{-1}\|\to1\).
The conclusion concerns a single similarity for the whole tuple, without asserting a rank bound after replacing it by its polar unitary.

For either of the uniformly bounded lists converging weakly to \(\mu\), its own comparison in (1) implies uniform convergence of the zero-set masses for **all** polynomials of each fixed degree bound, even if the coefficients vary with the index.
For any fixed rectangular size and degree bound the same holds for normalized ranks of polynomial matrices, with limiting comparison given by integrating their ordinary scalar ranks against \(\mu\).
If (1) is imposed also for every polynomial in the coordinates and their conjugates, all these assertions hold for that larger list of polynomials, with (2) also for the adjoint coordinates using the same \(S_j\).

### Consequence for prescribed commuting matrices

Suppose no nonzero holomorphic polynomial vanishes on a set of positive \(\mu\) measure.
Let the \(X_j\) be given as above, requiring only weak convergence and uniform boundedness.
Put \(K=\operatorname{supp}\mu\).
For any compact \(E\supset K\) and any \(\lambda\preceq_E\mu\) in the sense of [C954](Yin_C_A0954_v1.md#three-regions-of-testing), there exist exactly commuting \(B_j\) with joint eigenvalue probabilities tending to \(\lambda\), satisfying
\[
    \max_i\frac{\operatorname{rank}(B_{j,i}-X_{j,i})}{n_j}\to0,
                    \qquad \max_{i,l}\|[B_{j,i}^*,B_{j,l}]\|\to0
\]
and the operator norm bounds [C955 (4)](Yin_C_A0955_v1.md#local-order-and-norms-with-adjoints).
In particular with \(E=\widehat K\), **every** law allowed by the polynomial inequalities of C954 occurs at vanishing relative rank from the given matrices, preserving all the holomorphic matrix norm limits in C955 (3).
The new star moments converge to those of \(\mu\).
The changes preserve the normalized ranks of fixed expressions with relative inverses up to \(o(1)\) compared with \(X_j\).

## Argument

### Separate the parts detected at one finite degree

Work first with the holomorphic coordinates.
Fix \(L\ge1\).
Let \(V\) be the finite-dimensional space of polynomials of degree at most \(L\) and \(v(x)\in V^*\) evaluation at \(x\).
All measures are on a common compact ball.
For each fixed polynomial zero set the restricted empirical measures converge weakly to the corresponding restriction of \(\mu\).
Indeed each subsequential limit of the restrictions is dominated by \(\mu\), supported on the closed set and has its full required mass by (1).
The same is true for finite Boolean combinations of such sets.
Finite unions are zero sets of products, so inclusion-exclusion gives convergence on intersections and then on all the Boolean combinations, using (1) for the required higher degrees.

For each linear subspace \(W\subseteq V^*\), write \(E_W=\{x:v(x)\in W\}\).
It is a finite intersection of polynomial zero sets.
Partition \(\mu\), up to a null set, into countably many parts \(\beta_i\), of positive mass, carried by sets \(E_{W_i}\), such that
\[
           \beta_i(E_W)=0\qquad\text{for every proper }W<W_i.       \tag{3}
\]
To do this, take the possible dimensions in increasing order.
At dimension \(r\) there is no subspace of smaller dimension whose inverse image has positive mass for the remaining measure.
Hence the inverse images for distinct \(r\)-dimensional spaces are mutually disjoint up to null sets for this remaining measure, since intersections have smaller dimension.
At most countably many can have positive mass.
Take all such parts and remove their union, then proceed to the next dimension.
By dimension \(\dim V^*\) this exhausts \(\mu\).
Within each dimension order the countable family arbitrarily and assign each point to the first set containing it, always processing lower dimensions first.

In the empirical lists the labeling has to be done with **finite** subfamilies.
Enumerate all selected subspaces for exhaustion by finite lists, using the same order within each dimension.
At a cutoff \(b\) take just the first \(b\) in the enumeration, but process them in increasing order of dimension.
The label sets for these finitely many parts are finite Boolean combinations.
For fixed \(i\), once \(i\) is included, its label sets decrease to the actual assigned set for \(i\) as all predecessors are included.
Thus the restrictions of \(\mu\) converge to \(\beta_i\).
At each finite cutoff we already have convergence of both empirical restrictions.
Choose the cutoff tending to exhaustion sufficiently slowly so that for **every fixed** \(i\) the two resulting empirical submeasures tend weakly to \(\beta_i\).
For instance on the common compact ball use the first \(b\) continuous tests of a countable dense list including the constant and require errors at most \(1/b\) on all \(b\) current labels before increasing the cutoff.
If there are finitely many labels simply use all of them.
Every assigned site with label \(i\) belongs exactly to \(E_{W_i}\).
The mass outside sufficiently many fixed labels is uniformly small on tails since the sum of the limiting masses is one.

### Uniform zero sets and ranks

Write \(\alpha_{i,j}\) for the labeled empirical part for either tuple.
A polynomial \(p\in V\) with zero restriction as a linear functional on \(W_i\) vanishes everywhere on this part.
Otherwise normalize that functional to have norm one.
Uniformly over such functionals the empirical mass of its zero set on this part tends to zero.
If not, take a subsequence with the normalized functionals converging to a unit functional on \(W_i\).
By compactness the evaluations on the indicated sites converge uniformly to the evaluations of this limit.
A fixed continuous linear extension to \(V^*\) allows the closed strip bound on the common compact ball.
Taking decreasing strips about its zero set contradicts (3).
Thus the zero-set comparisons are uniform on each fixed part.
Sum over a large finite family of labels and use the small remainder, for both the empirical and limiting measures.

For fixed matrix shape and degree, each scalar rank condition is a Boolean combination of a bounded number of zero sets of minors of bounded degree.
Unions are zero sets of products, so finite inclusion-exclusion and the scalar result at a sufficiently large degree give uniform convergence of the integrals of these integer ranks.
For a normal model these integrals against its empirical probability are the normalized matrix ranks by diagonalization.

### Interpolation on the assigned pieces

Fix \(\epsilon>0\) and choose \(L\) sufficiently large that
\[
                     (1+\epsilon)^L>\dim V={L+d\choose d}.
\]
Carry out the preceding grouping at this \(L\).
For a fixed label \(i\) let \(b_a\) be the dimension of polynomials of degree at most \(a\) as functions on \(E_{W_i}\), for \(0\le a\le L\).
Thus \(b_0=1\) and \(b_L\le\dim V\).
There is an \(a\ge1\) with \(b_a\le(1+\epsilon)b_{a-1}\), by multiplying the successive ratios.
Take \(m=b_a\) and choose representative polynomials \(p_1,\ldots,p_m\) forming a basis on this set in degree at most \(a\).
For \(m\) independent samples \(z_1,\ldots,z_m\) from the normalized law of \(\beta_i\), the evaluation matrix
\[
                     P(z)=(p_b(z_c))_{1\le c,b\le m}
\]
is invertible almost surely.
Indeed any nonzero linear combination of the chosen polynomials is a nonzero functional on \(W_i\).
Its zero set has measure zero by (3).
After any number less than \(m\) of independent rows, a proper span lies in a fixed hyperplane for that choice of rows, and Fubini gives the next independence step.

Discard surplus sites so the two lists for label \(i\) have the same size, a multiple of \(m\), losing \(o(n_j)\) sites for this fixed part.
Match the lists so their joint empirical law converges to the diagonal pair of the normalized limiting probability, using the [small cell matching of C950](Yin_C_A0950_v1.md#necessity-and-a-matching-observation).
Use groups of \(m\) of these pairs, writing \(x,y\) for the two ordered lists on one group.
When both evaluation matrices are invertible, put
\[
                              S=P(x)P(y)^{-1}.
\]
The groups can be chosen so that on all but a vanishing fraction, both matrices are invertible and \(\|S-I\|<\min(\epsilon,1/2)\).
Indeed randomly permute the matched pairs and form successive groups.
The distribution of one group converges to \(m\) independent diagonal pairs.
Sampling with replacement has that limit by product convergence, and the chance of any collision of indices with replacement is at most \({m\choose2}\) divided by the list length.
The desired condition is open and has limiting probability one.
Thus the expected fraction of exceptional groups tends to zero, proving the deterministic choice.

For a good group let \(X_l,Y_l\) be the diagonal matrices at the \(l\)-th coordinate.
Then \(S\) maps the evaluations of all polynomials of degree at most \(a\) on \(y\) to their evaluations on \(x\).
These sets of sites belong to the same \(E_{W_i}\), so every polynomial identity used to expand a representative in the chosen basis holds on both.
Multiplication by the \(l\)-th coordinate maps polynomials of degree at most \(a-1\) to those of degree at most \(a\).
Consequently \(X_l S-SY_l\) kills the \(b_{a-1}\)-dimensional evaluation space of the lower degree, and
\[
                    \operatorname{rank}(X_l S-SY_l)
                             \le m-b_{a-1}\le\epsilon m .
\]

Use labels of total limiting mass at least \(1-\epsilon\) from a fixed finite family.
On their good groups use the stated \(S\).
On all remaining positions use any matching and the identity in the matched bases.
The latter positions have relative size at most \(\epsilon+o(1)\).
The direct sum in these bases differs from the identity by norm at most \(\epsilon\), with total relative rank error at most \(2\epsilon+o(1)\).
Transport from the \(Y_j\) eigenbasis to the \(X_j\) eigenbasis to obtain a map within \(\epsilon\) of a unitary in the original coordinates.
Finally let \(\epsilon\) decrease sufficiently slowly, proving (2).
For the additional coordinate and conjugate tests use the same construction with all \(2d\) coordinates.
The bound \({L+2d\choose 2d}\) on the polynomial space suffices and expansion on its restrictions still works.

### Transferring an eigenvalue prescription

Take the tuples from [C955](Yin_C_A0955_v1.md#local-order-and-norms-with-adjoints), writing \(C_j\) for the normal partners and \(B'_j\) for the matrices with the prescribed eigenvalue limit.
Under the zero-set hypothesis in the statement, (1) holds automatically for \(X_j,C_j\) by the closed set inequality, treating the zero polynomial separately.
Take the resulting maps in (2) for \(Y_j=C_j\), and set \(B_{j,i}=S_j B'_{j,i} S_j^{-1}\).
This keeps exact commutation and all joint eigenvalues.
The rank of \(X_{j,i}-B_{j,i}\) is at most the sum of the rank error in (2) and the rank of \(C_{j,i}-B'_{j,i}\), hence is \(o(n_j)\).
The new tuple differs by vanishing operator norm from the simultaneous unitary conjugate of \(B'_j\), since \(\|S_j-U_j\|\to0\), \(\|S_j^{-1}-U_j^*\|\to0\) and the model norms are bounded.
Thus all star norm bounds and commutator limits persist, as do the limiting star moments.
The relative inverse tests follow from [C950](Yin_C_A0950_v1.md#what-the-rank-comparisons-preserve) by telescoping in the changed coordinates.
This last comparison is relative to \(X_j\) and does not presume rank convergence at the limit for tests involving conjugates.

For comparison, [Bachner, Theorem 1.1](../audits/literature/Bac26/Yin_U001.md#domain-hypothesis) gives uniqueness up to conjugacy of linear sofic representations under an amenability and domain hypothesis.
Here the normal lists and common weak law allow estimates on the norms of the conjugating maps at the original sizes.
The decomposition by finite evaluations allows limiting zero sets of positive measure.

## Current assessment

[Selected decision](#decision-reviewed-normal-interpolation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:51 |
| status | open |
| reason | Identify which data let one keep the original relative rank class while imposing exact commutation throughout the matrix construction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous approximate intertwining by invertibles close to unitaries, uniform zero-set and matrix ranks, the additional conjugate tests and the application on a measure charging no proper algebraic set. |
| argument | [Argument](#argument) | Finite-degree stratification with a separate slow cutoff on labels, uniformity by compactness, interpolation and random grouping on matched lists, and simultaneous transport of all norm and rank bounds. |
| dependency | [C950](Yin_C_A0950_v1.md#decision-reviewed-eigenvalue-limits) | Finite-cell matching and relative inverse rank comparisons. |
| dependency | [C955](Yin_C_A0955_v1.md#statement) | Commuting realization with a normal partner and the operator norm ranges. |
| dependency | [C954](Yin_C_A0954_v1.md#decision-reviewed-hull-tests) | The order on the compact set and the polynomial criterion. |
| support | [Bac26 U001](../audits/literature/Bac26/Yin_U001.md#domain-hypothesis) | Comparison with the stated domain requirement in Theorem 1.1. |

### Decision reviewed-normal-interpolation

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:59 |
| status | proved |
| reason | The finite label cutoffs retain the zero-set constraints on every selected part. Low degree interpolation identifies all the coordinates with one small relative rank cost. Weak convergence is needed throughout, as made explicit in R914. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous approximate intertwining by invertibles close to unitaries, uniform zero-set and matrix ranks, the additional conjugate tests and the application on a measure charging no proper algebraic set. |
| argument | [Argument](#argument) | Finite-degree stratification with a separate slow cutoff on labels, uniformity by compactness, interpolation and random grouping on matched lists, and simultaneous transport of all norm and rank bounds. |
| dependency | [C950](Yin_C_A0950_v1.md#decision-reviewed-eigenvalue-limits) | Finite-cell matching and relative inverse rank comparisons. |
| dependency | [C955](Yin_C_A0955_v1.md#statement) | Commuting realization with a normal partner and the operator norm ranges. |
| dependency | [C954](Yin_C_A0954_v1.md#decision-reviewed-hull-tests) | The order on the compact set and the polynomial criterion. |
| support | [Bac26 U001](../audits/literature/Bac26/Yin_U001.md#domain-hypothesis) | Comparison with the stated domain requirement in Theorem 1.1. |
| review | [R914](../audits/reviews/Yin_R_A0914_v1.md#finding) | The entire proof under the standing weak convergence and boundedness. The moving point example in R914 rules out dropping weak convergence. |
