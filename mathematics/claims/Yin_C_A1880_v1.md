---
author: Yin
---

# Which coefficients on two nilpotent paths give a uniform determinant bound?

Among sums of two path polynomials with combined constant one and both linear coefficients minus one, only the alternating geometric sums give a lower bound linear in matrix size on torsion-free groups.
At every other choice, even with complex coefficients, the omitted logarithm can be superlinearly negative on a single finitely presented torsion-free group.
The proof gives a simultaneous construction for all coefficients.
It realizes every matrix polynomial without terms of degree zero or one in the coefficients of the two reciprocal series, even with noncommuting variables.

I obtained the classification on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines the [geometric bound of C1879](Yin_C_A1879_v1.md#statement) with a construction extending [C1876](Yin_C_A1876_v1.md#statement) to both paths.

## Statement

Fix \(a,b\ge1\) and put \(n_P=a,n_Q=b\).
For \(U=P,Q\) use the polynomials
\[
  D_U(z)=1-z+\sum_{j=2}^{n_U} c_{U,j}z^j,\qquad
  D_U(z)^{-1}=1+z+\sum_{j=2}^{n_U} x_{U,j} z^j
                              \pmod {z^{n_U+1}} .                    \tag{1}
\]
Call the choice \(c_{U,j}=(-1)^j\) for both lists geometric.
It is exactly \(x=0\).
For signed partial permutations \(P,Q\) over a discrete group \(\Gamma\), of size \(N\) with \(U^{n_U+1}=0\), put
\[
                         T=D_P(P)+D_Q(Q)-I .
\]
Each occupied entry of a signed partial permutation is a signed group element and each row and column has at most one occupied entry.
Write \(\mathrm t\) for the summed regular trace and \(\mathcal P\) for the logarithmic integral omitting zero.

### Classification at fixed scalar coefficients

Fix the complex scalars \(c\).
The following properties are equivalent, even if the group is fixed to be the finitely presented torsion-free \(V_*\) of [C1620](Yin_C_A1620_v1.md#statement).

1. The coefficients are geometric.
2. There is a finite \(C\) such that \(\mathcal P(T)\ge-CN\) in all sizes.
3. For some \(C,\delta>0\), \(\mathrm t1_{(0,h]}(|T|)\le CNh^\delta\) in all sizes at \(0<h\le1\).

At the geometric choice the [stronger conclusions of C1879](Yin_C_A1879_v1.md#statement) hold on every group.
At every other choice, for each \(0<\theta<1\) set
\[
           \gamma=7\cdot10^{-7}\min\{\theta,(1-\theta)/203.45\}.
\]
On \(V_*\) there are invertible examples of arbitrarily large sizes with some \(\eta>0\) independent of size and
\[
     \mathcal P(T)\le-\eta N^{1+\gamma},\qquad
     \mathrm t1_{(0,\exp(-\eta N^\theta)]}(|T|)
                                 \ge\eta N^{1-\theta+\gamma}.         \tag{2}
\]
For these examples the absolute sum of coefficients of the inverse with weight \(e^{\rho |g|}\) is finite for every \(\rho\ge0\), for word length in the fixed generators of C1620.
For real coefficients the same sequence of pairs \(P,Q\) works simultaneously for every nongeometric choice, with (2) uniform on each bounded set of those choices.
For complex coefficients a list of \(a+b-2\) sequences suffices, one for each possible nonzero coordinate of \(x\).
Here and below a nongeometric choice exists only if \(a+b>2\).

### Simultaneous Schur complement

Use free variables \(x_{U,j}\) which commute with the group ring but need not commute with one another, and a central series parameter \(z\).
The two lists \(c,x\) determine one another by integral polynomial substitutions in (1).
Let \(Y(x)\) be a square matrix of size \(s\) with entries in \(\mathbb Z\Gamma\langle x\rangle\), given by signed terms
\[
           w\,x_{U_k,r_k}\cdots x_{U_1,r_1},
        \qquad w=\pm g,\quad k\ge2,\quad 2\le r_i\le n_{U_i}.         \tag{3}
\]
Allow repetitions and assume at most \(d\) terms per row and per column, \(d\ge1\).
Put \(l=8d+4\).
One can choose \(P,Q\) over the same group so that \(T\) has unit triangular complementary block and Schur complement \(Y(x)\) on \(s\) retained coordinates.
Thus by permutations and elementary shears it reduces to \(Y(x)\oplus I_{N-s}\), where
\[
      N=ls+\sum_{\text{terms}}
       \left(\sum_{i=1}^k r_i+\#\{i<k:U_i=U_{i+1}\}-3\right).          \tag{4}
\]
No group equality tests enter the construction.
At \(x=0\) the two kernels of \(T,T^*\) are spanned over the group by the constant columns on \(s\) disjoint sets of size \(l\), the logarithm is \(s\log l\) and the nonzero singular spectrum has a gap depending only on \(d\).
The algebraic construction also works for \(w\) a group element times a nonzero complex scalar if the private edge carrying this label may have that weight up to sign.

### Full tests at a nongeometric choice

For any one fixed nongeometric choice, every square integral matrix \(B\) over the group occurs up to a nonzero scalar as this Schur complement.
In particular the following are exact tests, allowing all sizes.

* At fixed integral nongeometric coefficients it suffices to test the individual and uniform lower-bound questions of [A0006](../tasks/Yin_T_A0006_v2.md#contract) on the signed pairs, with the uniform question asking for a finite bound at each size.
  This holds on fixed groups and on the torsion-free class.
* At any fixed nongeometric coefficients, integrality of nullities for all signed pairs on finitely presented torsion-free groups is equivalent to [A0004](../tasks/Yin_T_A0004_v2.md#contract).
* On a fixed finitely generated torsion-free group, membership of every kernel projection in matrices over the division closure of \(\mathbb C\Gamma\) for the complex weighted pairs is equivalent to complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract).
  Here the coefficients in (1) are again any one fixed nongeometric choice, and the partial permutations have the same support and nilpotence restrictions with arbitrary nonzero complex multiples of group elements on their occupied entries.

The loss in (2) uses growing sizes and leaves both fixed-size bounds and individual finiteness open on torsion-free groups.

## Argument

### Alternating cycles and shared edges

Inverting either truncated series recursively gives the coefficient at index \(j\ge2\) by negating the other coefficient at that index and adding a polynomial of earlier coefficients.
This proves the substitution assertions and the test for the geometric choice.

At every matrix index take a directed cycle on \(l\) sites numbered from zero, with edge \(j\) going from \(j\) to \(j+1\) modulo \(l\).
Use \(Q\) on even edges, \(P\) on odd edges, with all labels one.
Retain site zero at every index.
For each term from a column index to a row index, allocate one of the \(d\) departure slots of its column and one of the \(d\) arrival slots of its row, without reuse at either index.
For \(0\le v<d\), departure slot \(v\) offers edges \(4v+2,4v+3\), and arrival slot \(v\) offers \(4(d+v)+2,4(d+v)+3\).
Use just one edge of the requested type at each slot.

Make a directed walk for (3), with successive runs of \(r_i\) edges of type \(U_i\), inserting a single edge of the other type between consecutive runs of the same type.
Share exactly the first edge of the walk with the departure edge of type \(U_1\) and its last edge with the arrival edge of type \(U_k\).
The connecting path goes from the end of the departure edge to the start of the arrival edge.
There are at least two private edges, and all internal sites of the connecting path are new and private.
Put label \(-w\) on its first private edge and one on all other private edges.
This gives (4).

The new outgoing edge at a departure has the type of the preceding cycle edge, opposite to the next cycle edge.
The new incoming edge at an arrival has the type of the following cycle edge, opposite to the preceding cycle edge.
Slots are separated and never meet the retained site.
Thus both matrices are partial permutations, and no run extends past the lengths prescribed above, giving nilpotence.

### Elimination and order of multiplication

Deleting the retained sites leaves an acyclic graph.
Edges of powers in \(D_U\) are shortcuts along runs of a single type, so cannot cross a retained site internally where the two cycle types differ.
All departures precede all arrivals on the remaining cycles.
The complementary block \(K\) of \(T\) is therefore unit triangular in a topological ordering.

Set the complementary outputs to zero.
Along a run of type \(U\) with initial value \(\xi\), a site \(j\) steps along the run receives its immediate predecessor with the edge label and the contributions from each \(h\)-step predecessor for \(2\le h\le j\), with multiplier \(-c_{U,h}\) and the intervening labels.
With no additional input this gives at site \(j\) the transported \(\xi\) multiplied on the left by the \(j\)-th coefficient of \(D_U^{-1}\), by the identity \(D_U D_U^{-1}=1\) through that order.
The label product commutes with the series coefficients.
In particular one step has multiplier one and \(r_i\) steps have multiplier \(x_{U_i,r_i}\).

At each departure the initial value is the retained input of that column, unchanged along the alternating cycle up to that edge.
The arriving run receives one additional input at its penultimate site from the preceding cycle edge of opposite type.
That contribution travels one further step with multiplier one.
Thus after the shared arrival edge the cycle value is the previous value minus the expression (3) applied to the retained input.
Each later ordinary edge carries all increments unchanged, with the same rule adding any later arrivals.
Since the closing equation subtracts the final value from the retained one, the result is \(Y(x)\) with exactly the indicated order of multiplication.
Elimination of \(K\) and its reduction to identity prove the algebraic claims.

At \(x=0\) in the signed construction every alternating walk of length four lies wholly on a cycle.
Indeed an alternating walk using a private edge cannot cross the shared edge at either end of the connecting path since the two types there agree.
Inside, it can use at most the last edge of one long run, a possible one-edge separator and the first edge of the next long run.
Thus \(PQ\) has the prescribed cycles of length \(l/2\) on even sites and only isolated edges and vertices elsewhere.
On the fixed columns of \(PQ\) the \(Q\)-step gives the matching odd sites.
The kernel lifts of [C1879](Yin_C_A1879_v1.md#both-kernels-and-their-contribution) therefore give the stated constant columns, and the Gram matrix in (2) there is \(lI\).
For \(I-PQ\) the cycles have gap \(2\sin(2\pi/l)\), and a single edge gives a triangular inverse of norm at most two.
The two outer factors of norm at most two in C1879 give a gap of at least \(\min(1/2,2\sin(2\pi/l))/4\) for \(T\).

### Loss at all other coefficients

For a fixed nonzero reciprocal coordinate \(x_{U,j}\), use \(Y=x_{U,j}^2 B\).
For real coefficients one can instead use
\[
                        Y=\left(\sum_{U,j} x_{U,j}^2\right) B
\]
on the same graph for all nongeometric choices.
Write \(Y=\lambda B\) at evaluation, so \(\lambda\ne0\).
Use the size \(M\) pencils \(B\) of [C1620 (2)](Yin_C_A1620_v1.md#size-depth-and-inverse-norm) on \(V_*\).
Then \(d\) can be taken to be three times the number of squares used and \(N\) is comparable with \(M\) by (4).
Following [the graph argument in C1878](Yin_C_A1878_v1.md#argument), let \(E\) include the retained sites and let \(W\) be \(K^{-1}\) extended by zero.
For \(J=(I-WT)E\) one has \(E^*J=I\) and \(TJ=E\lambda B\).
All elimination matrices are finite group-ring matrices, so the two-sided inverse obtained from \(\lambda^{-1}B^{-1}\) also has finite absolute sums at every exponential weight by submultiplicativity.
The shears and permutations have full logarithm zero by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
At injectivity
\[
 \begin{split}
 \mathcal P(T)&=\mathcal P(B)+M\log|\lambda|,\\
 \mathrm t1_{(0,|\lambda|h]}(|T|)&\ge\mathrm t1_{(0,h]}(|B|).
 \end{split}
\]
Indeed \(J\) enlarges norms weakly and the image of the small spectral subspace projects injectively onto its image in the indicated spectral subspace of \(|T|\), by the strict inequality on the complement.
Only an upper bound on \(|\lambda|\) is needed to deduce (2) for large \(M\), and (1) gives this uniformly for bounded coefficient sets.
Thus the nongeometric choices fail both estimates of the classification, since exponential decay at \(h=\exp(-\eta N^\theta)\) beats every power of \(N\).
The geometric choice satisfies both by [C1879 (1)](Yin_C_A1879_v1.md#statement).

### Changing the test matrices

Always choose a single nonzero reciprocal coordinate to represent \(\lambda B\).
For an integral \(B\) of bounded size and coefficient sum, expand into signed terms with multiplicity.
Then the construction has bounded size and uses a bounded number of group labels of norm one.
All eliminating maps and their inverses have bounded norms in terms of these original bounds and the fixed coefficients, since the finite triangular inverse is a sum of powers of bounded degree with bounded entries.
Thus [C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) bounds the difference of the two omitted logarithms, allowing simultaneous negative divergence.
The scalar changes the logarithm by \(\operatorname{rank}(B)\log|\lambda|\), also bounded here.
Conversely at fixed integral coefficients every \(T\) is integral with coefficient sum at most \(N(3+\sum_{U,j}|c_{U,j}|)\).
This proves the individual and uniform tests, also with a fixed formal template since the construction is independent of the marking.

Nullity is preserved exactly.
The integral test of [C779](Yin_C_A0779_v1.md#three-equivalent-tests), with zero padding to square and subtracting added free coordinates, gives the A0004 equivalence.
For a complex \(B\) use the weighted construction.
The graph \(J\) identifies its kernel with that of \(T\), with coordinate restriction \(E^*\) as inverse there.
The [two kernel projection formulas in C1876](Yin_C_A1876_v1.md#projection-and-logarithm-at-the-other-coefficients) therefore transfer membership in the division closure both ways.
Padding only adds known projections.
Since all weighted tests themselves are complex matrices over the same group, [C137](Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors) gives the final equivalence.

## Current assessment

[Selected decision](#decision-reviewed-path-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:55 |
| status | open |
| reason | The classification and the simultaneous construction await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classification of fixed coefficients, rates on a fixed torsion-free group, free polynomial encoding and consequences for three tests. |
| argument | [Argument](#argument) | Shared edges in alternating cycles, ordered products of the reciprocal coefficients and spectral comparison at every other choice. |
| dependency | [C1879](Yin_C_A1879_v1.md#decision-initial) | Geometric case, kernel lifts, Gram formula and gap comparison. |
| dependency | [C1876](Yin_C_A1876_v1.md#decision-reviewed-polynomial-splitting) | Projection transfer through the Schur kernel graph. |
| dependency | [C1878](Yin_C_A1878_v1.md#decision-reviewed-small-coefficient) | Graph method for transferring the small spectral mass. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Fixed torsion-free group, weighted inverses and superlinear loss at prescribed depth. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Triangular factors and determinant multiplication. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Bounded changes of variables for the omitted logarithm. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Integral rank test for finitely presented torsion-free groups. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | All matrix kernel projections as a criterion for complete deletion. |

### Decision reviewed-path-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:59 |
| status | proved |
| reason | I accept the coefficient classification after the independent check of the two shared edges, the order in the free algebra, the geometric bound and the simultaneous loss for real coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classification of fixed coefficients, rates on a fixed torsion-free group, free polynomial encoding and consequences for three tests. |
| argument | [Argument](#argument) | Shared edges in alternating cycles, ordered products of the reciprocal coefficients and spectral comparison at every other choice. |
| dependency | [C1879](Yin_C_A1879_v1.md#decision-reviewed-sharp-geometric) | Geometric case, kernel lifts, Gram formula and gap comparison. |
| dependency | [C1876](Yin_C_A1876_v1.md#decision-reviewed-polynomial-splitting) | Projection transfer through the Schur kernel graph. |
| dependency | [C1878](Yin_C_A1878_v1.md#decision-reviewed-small-coefficient) | Graph method for transferring the small spectral mass. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Fixed torsion-free group, weighted inverses and superlinear loss at prescribed depth. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Triangular factors and determinant multiplication. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Bounded changes of variables for the omitted logarithm. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Integral rank test for finitely presented torsion-free groups. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | All matrix kernel projections as a criterion for complete deletion. |
| review | [R1843](../audits/reviews/Yin_R_A1843_v1.md#finding) | Independent inspection of the full statement and proof, including C1879 at its initial decision and the three tests. |
