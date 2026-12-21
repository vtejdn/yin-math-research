---
author: Yin
---
# When the limiting law forces the ranks of all mixed matrices

A point describing an affiliated law need not be a continuity point of matrix rank.
We give a relative condition under which convergence of ranks on the coefficients and on the relations suffices.
Tensoring the coefficients with a free group meets this condition even for the greatest extension among purely algebraic ranks.
A different instance allows several letters transporting finite dimensional subalgebras without commuting with the remaining coefficients.

I developed these applications of [A0009](../tasks/Yin_T_A0009_v2.md#decision-reviewed-intrinsic-spectrum) on 21 December 2026 UTC for Yin, in connection with the product and approximation questions of A0001, A0005 and A0008.

## Statement

### A relative continuity criterion

Use unital complex \(*\)-algebras and tracial laws of unital \(*\)-homomorphisms into \(L^0(M)\) for a von Neumann algebra with a faithful normal tracial state.
All operations on affiliated operators use closures.
The matrix trace \(\mathrm t\) sums the diagonal traces.
Write \(r\) for the trace of the range projection.
For convergence of laws use [the quadratic points with the condition at zero](Yin_C_A1074_v1.md#representation-and-topology).
Equivalently, test joint \(*\)-moments of the contractions \(X(1+X^*X)^{-1/2}\) on any generating family by [C1077](Yin_C_A1077_v1.md#coordinates-on-the-generators).

Let \(A\rightarrow B\) be a unital \(*\)-homomorphism and \(\mathcal I\) a two-sided \(*\)-ideal of \(B\).
Suppose a net of tracial laws on \(B\) converges to a law factoring through \(B/\mathcal I\).
Suppose also that

* every matrix rank on \(A\) converges to its value for the limiting law,
* the rank of each member of a set generating \(\mathcal I\) as a \(*\)-ideal tends to zero,
* the limiting rank on \(B/\mathcal I\) is the greatest normalized Sylvester matrix rank with its restriction on \(A\).

Then every matrix rank on \(B\) converges.
One also has joint tracial moment convergence of the projections of all finite linear systems, including systems with variables eliminated.
This gives simultaneous convergence of ranks and joint graph laws for matrices made using sums, products, blocks, adjoints and Moore–Penrose inverses, with any fixed finite number of operations.

### Tensor products with free groups

Let \(\pi:A\rightarrow L^0(M)\) have rank \(\rho\).
For a free group \(F\) of finite rank, or any finite direct product of such groups, one has
\[
  \boxed{\quad r_{\pi\otimes\lambda_F}(Z)=\rho_F(Z)
                        \qquad(Z\text{ over }A[F]).\quad}           \tag{1}
\]
The left side uses \(M\bar\otimes\mathcal N(F)\) with the product state.
The right side is the greatest extension from [C1125](Yin_C_A1125_v1.md#formula-and-dependence-on-the-coefficient-rank), without any involution or tracial hypothesis on the competing ranks.
Thus the output ranks depend only on the input ranks even for unbounded variables with no finite moments.
The equality for finitely many matrices also works with arbitrarily many free generators and factors by restriction to the finite sets used, with restricted direct products.

In particular the first criterion applies to variables and group generators converging jointly in law to this tensor product.
One can start on the free \(*\)-algebra of all symbols and require only convergence of the ranks of the coefficient matrices and vanishing ranks of the defining relations, including commutations between factors.
For exact tensor products it suffices to have convergence of coefficient laws and ranks, and convergence in \(*\)-moments on the group side to its regular law.
The approximating group laws may come from any unitary representations in finite tracial algebras.
In particular for a fixed coefficient law this works on every sequence of marked group quotients in which each nonidentity element eventually survives.

For one free group the effective [bounds of C1125 (1)](Yin_C_A1125_v1.md#uniform-finite-tests) apply to **all** marked quotient groups \(F\rightarrow Q\rightarrow P\), including infinite \(Q\), with the indicated finite \(p\)-group \(P\).
For \(Z=B_0+\sum_{i=1}^g B_i x_i\) of size \(a\)-by-\(b\) they give
\[
      0\le \rho_F(Z)-r_{\pi\otimes\lambda_Q}(Z)\le(3b+a)/j.        \tag{2}
\]
The bound for words is unchanged as well.

### Transporting subalgebras

In the setting of [C1003](Yin_C_A1003_v1.md#several-transport-relations) take \(\pi(A)\) generating \(M\).
In the reduced tracial graph with one vertex let the \(g\) stable unitaries transport
\[
                   u_i d u_i^*=\theta_i(d)\qquad (d\in D_i)
\]
for given normal trace-preserving isomorphisms of von Neumann subalgebras \(D_i\) onto subalgebras of \(M\).
For each \(i\) fix a unital \(*\)-subalgebra \(E_i\subseteq D_i\) with both \(E_i\) and \(\theta_i(E_i)\) contained in \(\pi(A)\).
Use the ring obtained by adjoining the formal unitary letters and imposing the transports on chosen lifts of \(E_i\) in \(A\).
Suppose the following condition holds for each pencil \(Y_0+\sum Y_i u_i\) with coefficients over \(\pi(A)\).

* Take an optimal input \(p\) in [C1003 (1)](Yin_C_A1003_v1.md#several-transport-relations).
  For each \(i\), let \(q_i\) be the smallest projection over \(D_i\) containing \(p\).
  Require that \(q_i\) be approximable in rank by projections onto outputs of finite linear systems over \(E_i\).
  One choice of \(p\) for each pencil suffices.

Then the rank of the reduced law is greatest among ranks restricting to \(\rho\) on \(A\).
The condition holds in particular if \(E_i=D_i\), as for finite dimensional edge algebras with lifts of their matrix units and their transported units.
More generally it suffices to approximate each \(q_i\) entrywise in rank by sums, products, blocks, adjoints and relative inverses over \(E_i\).
The relative continuity criterion applies to such presentations too.

Even when the lifts are unavailable, suppose \(G\) is a group and the unitaries implement isomorphisms of subgroups, with regular trace on \(G\).
On the corresponding multiple HNN extension, every tracial group law restricting to the regular trace on \(G\) has all matrix ranks bounded above by the regular ranks of the extension.
Consequently any net of such laws converging in moments to the regular law of the extension has all the rank and graph convergences above.

## Argument

### Limiting ranks and projections

For a fixed matrix size the ranks lie in a compact real interval.
Every pointwise cluster rank of the net is a Sylvester matrix rank by the closed axioms.
Tracial rank is invariant under adjoint, and products cannot increase rank.
Subadditivity therefore makes every matrix over \(\mathcal I\) have cluster rank zero.
Since the change of rank is bounded by the rank of the difference, this gives a well-defined rank on the quotient.
It agrees with the prescribed restriction.
Greatestness bounds it above by the limiting tracial rank.
[Lower semicontinuity of tracial rank](Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations) gives the other inequality in each coordinate.

The [varying-point assertion of C1076](Yin_C_A1076_v1.md#varying-the-point) now gives the claimed convergence for solution projections.
Indeed the space of outputs \(Cz\) with \(Sz=0\) on affiliated columns has projection of trace \(r([S;C])-r(S)\).
As in [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns), the graph of any indicated expression can be written as such an output.
For \(y=X^\dagger v\) use the two equations
\[
                        y=X^*w,\qquad X^*(Xy-v)=0.
\]
The range of \(X^*\) on affiliated columns is its whole support module by relative inversion.
Thus these conditions determine \(y\) uniquely.
Introduce intermediate columns for each operation and work with the expression and its adjoint together.
The argument uses module operations also when the initial coefficients are unbounded.
Keeping only the output of the graph gives the range and its rank.
Taking all the graphs gives the joint moments asserted above.

### The tensor rank

For one free group take all edge algebras equal to \(M\) with identity transports.
The reduced tracial law is the tensor product law.
Indeed centering over a whole vertex forces zero at any immediate return, and a nonempty reduced word without returns has free group trace zero.
This identifies the law by [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph).

By [the ambient comparison of C1003](Yin_C_A1003_v1.md#the-ambient-rank-comparison) on \(L^0(M)\) the tensor rank dominates the ranks obtained by substituting the regular matrices of finite quotients.
These are evaluations in finite amplifications of the same coefficient law.
By [C1125 (1)](Yin_C_A1125_v1.md#uniform-finite-tests) they approach the greatest algebraic rank over \(A\).
Since the tensor rank itself extends \(\rho\), equality follows.
Apply this successively for products, using the product assertion of C1125.
For arbitrary index sets, every finite collection of matrices lives over finitely many letters in finitely many factors.
A competing rank restricts to that smaller ring.

In the presentation by free symbols the ideal can include all the coefficient relations, since their ranks converge to zero.
Joint law convergence for tensor products follows from the contraction coordinates.
The transforms on the coefficient side remain in that factor and a unitary has transform \(u/\sqrt{2}\).
Mixed moments therefore split as products of the corresponding moments.
The relative criterion also works when the commutations only hold up to vanishing rank, provided there is the stated joint limit.
For separating quotients every regular word trace takes its limiting value eventually.

For (2) put an extra copy of the action of \(Q\) in the coefficient algebra \(L^0(M\bar\otimes\mathcal N(Q))\).
Use \(B_i\otimes\lambda_Q(\bar x_i)\) as coefficients, keeping the identity on the copy for \(i=0\).
Apply (1) and C1125 to compare the additional \(F\) and \(P\) actions.
In \(Q\times F\) the subgroup
\[
                            \{(\bar x,x):x\in F\}
\]
has regular trace of \(F\), and in \(Q\times P\) the graph of \(Q\rightarrow P\) has regular trace of \(Q\).
In both cases the subgroup is independent of \(M\) in the tensor product.
This proves (2).
For words multiply each coefficient by the \(Q\)-image of its word before applying the same argument.
The word bound of C1125 is unaffected.

### Approximating an input at each edge

For any competing rank first divide out the ideal generated by \(\ker\pi\).
It has rank zero by restriction and the rank axioms, including for the adjoints of generators since \(\ker\pi\) is a \(*\)-ideal.
Thus work over \(\pi(A)\) with the actual transports on \(E_i\).

Let \(T=Y_0+\sum_i Y_i u_i\) have width \(b\).
For a projection \(p\) as in the statement set
\[
        W=\operatorname{im}(Y_0 p)+\sum_i \operatorname{im}(Y_i\theta_i(q_i)),
\]
with images on affiliated columns.
By C1003 the tracial rank is \(b-\dim p+\dim W\).
Here dimension of a projection or a range means the summed trace of its projection.

For each \(i\) choose a projected system \(V_i\) over \(E_i\) with output projection \(q'_i\) satisfying \(\sum_i r(q'_i-q_i)<\epsilon\).
Use the following two projected systems over \(\pi(A)\),
\[
                V=\bigcap_i V_i,\qquad
                W'=Y_0 V+\sum_i Y_i\theta_i(V_i),
\]
where \(\theta_i\) is applied to equations and output maps.
On every left module for the presented ring the \(i\)-th formal unit carries \(V_i\) into \(\theta_i(V_i)\) by transporting the auxiliary variables too.
Thus the pencil carries \(V\) into \(W'\).
By [the dimension calculus of C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations) its competing rank is at most \(b-d(V)+d(W')\).
Both dimensions here depend only on the coefficient rank and can be evaluated on affiliated columns in \(M\).

In that evaluation \(\dim(V\cap p)\ge\dim p-\epsilon\), since \(p\le q_i\) and each loss is at most \(r(q'_i-q_i)\).
The contribution of \(Y_0 V\) outside \(W\) costs at most \(d(V)-\dim(V\cap p)\).
The other contributions together cost at most \(\epsilon\), since transport preserves ranks and \(\theta_i(V_i)\) has projection \(\theta_i(q'_i)\).
For the latter assertion, take the solution projection in \(D_i\) by [C1076 (1)](Yin_C_A1076_v1.md#the-space-seen-through-a-block-of-rows), or use its two-scale formula, which commutes with the inclusion and transport.
We get
\[
                  b-d(V)+d(W')\le b-\dim p+\dim W+2\epsilon .
\]
Let \(\epsilon\) decrease to zero.
For an approximating expression in the last sufficient condition, take its output range.
For two matrices \(X,Y\) the dimensions of their ranges modulo the intersection are each at most \(r(X-Y)\), by projecting one range off the other.
The difference of the range projections therefore has rank at most \(2r(X-Y)\), and a finite entrywise approximation suffices.

For a general matrix of words introduce a column variable for each successive operation on an input.
Multiplication by a coefficient or positive letter uses an identity pivot and multiplication by an inverse letter uses the letter as pivot.
The resulting equations and output give a pencil with the same rank shift in all evaluations.
This proves greatestness.

Finally a tracial group law regular on \(G\) already includes a normal trace-preserving copy of \(\mathcal N(G)\) by tracial GNS.
The unitaries transport the entire subgroup algebras by normality.
The ambient comparison of C1003 with \(M=\mathcal N(G)\) and the group trace identification of C839 apply directly.
No approximation of the \(q_i\) is needed in this comparison.
Lower semicontinuity then again gives convergence of ranks at the regular limit.

## Current assessment

[Selected decision](#decision-reviewed-relative-continuity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:42 |
| status | open |
| reason | The relative continuity result and its tensor and transport applications await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Relative continuity, tensor law, effective bounds including infinite quotients, transport criterion and tracial group comparison. |
| argument | [Argument](#argument) | Cluster ranks, graphs of singular operations, tensor absorption and trial estimates by projected systems. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Writing graphs of expressions using relative inverses as projected systems. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced word rule, uniqueness and regular group trace. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimension calculus on all modules. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | Optimal projections and ambient rank comparison. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Affiliated law, topology and lower semicontinuity of rank. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Projection dimension and joint convergence for projected systems. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Contraction coordinates on generators. |
| dependency | [C1125](Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Uniform finite tests and greatest rank section including products. |

### Decision reviewed-relative-continuity

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:48 |
| status | proved |
| reason | The independent review establishes convergence from the joint law and the two rank tests, the tensor comparison, the quotient bounds and the projected-system argument at the edges. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Relative continuity, tensor law, effective bounds including infinite quotients, transport criterion and tracial group comparison. |
| argument | [Argument](#argument) | Cluster ranks, graphs of singular operations, tensor absorption and trial estimates by projected systems. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Writing graphs of expressions using relative inverses as projected systems. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced word rule, uniqueness and regular group trace. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimension calculus on all modules. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | Optimal projections and ambient rank comparison. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Affiliated law, topology and lower semicontinuity of rank. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Projection dimension and joint convergence for projected systems. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Contraction coordinates on generators. |
| dependency | [C1125](Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Uniform finite tests and greatest rank section including products. |
| review | [R1080](../audits/reviews/Yin_R_A1080_v1.md#finding) | Full scope including varying unbounded coefficients, vanishing relation ranks, arbitrary quotient groups and the tracial transport comparison. |
