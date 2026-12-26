---
author: Yin
---

# A logarithmic comparison on graph products with arbitrary permutation actions

A matrix over a graph product with a shift may use a vertex letter only once even though infinitely many translates of that letter act in the regular representation.
An estimate per occurrence still suffices for the logarithmic determinant at every scale.
In particular a free or partially commuting family of infinite cyclic markers can be specialized to prescribed unitary labels at cost at most \(\log 2\) per occurrence.

I obtained the estimates on 26 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I combine [resampling over the stabilizer in C468](Yin_C_A0468_v1.md#resampling) with [free addition in C1808](Yin_C_A1808_v1.md#statement).
This gives a one-sided logarithmic comparison for the permutation actions of [C1812](Yin_C_A1812_v1.md#statement) where rank distance on its own would charge for the entire length of a logarithmic interval.

## Statement

Let a countable discrete group \(K\) act on a countable simple graph by permutations preserving adjacency.
Assign the same marked discrete group to all vertices of each orbit.
Form the graph product \(G\) by imposing commutation between groups at adjacent vertices in their free product.
Let \(K\) transport each group element to the identical element at the translated vertex.
Use the group \(G\rtimes K\) with the regular trace.

Allow also a von Neumann algebra \(D\) with a faithful normal tracial state and a trace-preserving action \(\alpha\) of \(K\).
Work then in
\[
           (D\ \bar\otimes\ \mathcal N(G))\rtimes K
\]
with diagonal action and the trace given by the product trace at the identity of \(K\).
Use the trace \(\mathrm t\) summed on matrix diagonals.
Let \(P\) be a finite rectangular matrix of finite sums of scalar words in vertex generators and their inverses, elements of \(D\) and letters of \(K\).
Coefficients may be arbitrary.
For \(s>0\) put \(J_s(P)=\frac12\mathrm t\log(P^*P+sI)\).

### Changing the vertex groups

On designated orbits choose two versions of the marked vertex group, with corresponding generators.
Subscripts one and zero denote the two evaluations.
Suppose the following test holds at each such orbit with constant \(c\ge0\), possibly depending on the orbit.
For every \(\ell\)-square selfadjoint affine pencil \(A\) in the generators and their adjoints with coefficients from any finite von Neumann algebra with a faithful normal tracial state in an independent tensor factor, and every \(Z\) in matrices over that coefficient algebra with strictly positive invertible imaginary part, require
\[
                \mathrm t\log|Z-A_1|
                \ \ge\ \mathrm t\log|Z-A_0|-c\ell.                   \tag{1}
\]
Use formal selfadjointness so the same pencil is available at both markings.
Count \(N\) occurrences from that orbit in the scalar word summands of \(P\), before collecting terms.
Then
\[
                 \boxed{\quad J_s(P_1)\ \ge\ J_s(P_0)
                                  -\sum_{\rm orbits}cN .\quad}        \tag{2}
\]
Only the orbits occurring in \(P\) need be changed, by restricting to their union with all other orbits used in the formula.

In particular, at each variable vertex of the [common group construction of C1813](Yin_C_A1813_v1.md#common-cosets-and-an-equivariant-lattice) use a torsion-free group on at most \(p\) generators having an abelian subgroup of index at most \(k\).
Fix realizable answers to word tests through length \(R\), constant on each orbit.
Use the common choice of C1813 for version one and any realization for version zero.
Then (2) holds with \(c=C_{p,k}/R\) for sufficiently large \(R\), irrespective of the graph and action.
Indeed the [affine estimate there](Yin_C_A1813_v1.md#changing-one-vertex-in-the-graph) before free addition uses only an independent finite tracial coefficient algebra.
The vertex coset expansion has Laurent exponents of length at most one, the number of variables is bounded in terms of \(p,k\) and the projection length in [C1811 (3)](Yin_C_A1811_v1.md#comparison-with-a-common-group) is at least a fixed multiple of \(R\).
The trace is divided by the coset count.
The common choice still maps onto every realization in the orbit.

### Cyclic letters

At each changing orbit take the infinite cyclic group in version one and the cyclic group of order \(q\ge1\) in version zero, with the respective standard generators.
The integer \(q\) may vary by orbit.
Then (2) holds with
\[
                              c=(\log 2)/q .                          \tag{3}
\]
Here we will use a row count in place of (1).
The constant per occurrence is sharp already for a single vertex and the polynomial \(1+u^q\), by the circle mean of \(\log|1+z^q|\) and the value \(2\) after specialization.

For example, take all vertex groups infinite cyclic, with generators \(u_x\).
Take unitaries \(v_x\in D\) satisfying \(\alpha_g(v_x)=v_{gx}\) and commuting across edges.
For a matrix with just scalar coefficients, the \(u_x\) and the acting group, (2) gives
\[
      J_s(P\text{ on }G\rtimes K)
        \ \ge\ J_s(P(v)\text{ in }D\rtimes K)-N_{\rm all}\log 2 .     \tag{4}
\]
Indeed use \(u_x v_x\) in place of \(u_x\) and take all \(q=1\).
In version one this does not change the joint tracial law with \(K\).
A word with nonidentity \(K\)-component has trace zero, as does a remaining nonidentity graph word by the regular graph trace.
If both components are trivial, equivariance and the homomorphism \(u_x\mapsto v_x\) also make its \(D\)-component one.
In particular fixing all generators to the same scalar phase is allowed.
No independence of the \(v_x\) is needed.

In all cases version one has rank at least that of version zero.
At equal ranks the same inequalities hold for the logarithmic integrals omitting zero, allowing \(-\infty\).
Indeed divide by \(\frac12\log s\) as \(s\downarrow0\) for the comparison of nullities, then at equal nullities subtract their common logarithmic contribution and use monotone convergence after a constant upper bound.
These estimates require no amenability or finite approximation of the action.

## Argument

### An affine matrix with the required count

Treat one orbit \(X\) at a time.
Write \(N\) for its occurrence count and \(P\) as an \(m\)-by-\(n\) matrix.
Start with
\[
                 \begin{pmatrix}sI_n&P^*\\-P&I_m\end{pmatrix}.
\]
It is boundedly invertible, with full logarithmic determinant \(2J_s(P)\) by the Schur complement of \(I_m\).
Use [bounded determinant multiplicativity as in C1744](Yin_C_A1744_v1.md#polynomial-and-rational-borders).
All shears have logarithm zero by conjugacy to their inverse.
Move each product of letters to a chain of auxiliary variables with identity pivots, one occurrence of each letter in the chain including its output.
Explicitly a term \(a_1\cdots a_d\) acting on an input \(b\) uses the equations \(y_d=a_d b,\ y_j=a_j y_{j+1}\) and contributes \(y_1\).
The auxiliary block is unit triangular and elimination recovers the displayed matrix.
Thus the resulting matrix \(M\) has the same full logarithm, is boundedly invertible and uses \(2N\) occurrences in \(X\).
Set
\[
            T=\begin{pmatrix}0&M\\M^*&0\end{pmatrix}.
\]
This is a boundedly invertible selfadjoint affine matrix with \(4N\) occurrences, each in a scalar entry, paired by adjunction.
The variables from \(X\) occur by themselves, without a shift attached.
The trace of \(\log|T|\) equals \(4J_s(P)\) by the two squares of \(M\) and polar decomposition.
It therefore suffices to bound the decrease of \(\mathrm t f_\epsilon(T)\) by \(4Nc\), where \(f_\epsilon(u)=\log|i\epsilon-u|\), and then take \(\epsilon\downarrow0\).

### Resampling on the orbit

At each site of \(X\) put the free product of the two vertex groups, keeping all other vertices fixed.
Call the enlarged graph product \(G'\).
The subgroup for any choice of one version per site is its indicated graph product by the retraction killing the unused factors.
Give each site of \(X\) an independent Bernoulli mark with parameter \(t\), and use the indicated version of each generator.
Write \(T_t\) for the corresponding matrix over the crossed product with coefficient algebra
\[
           L^\infty(\{0,1\}^X)\ \bar\otimes\ D\
                         \bar\otimes\ \mathcal N(G')
\]
with this probability and diagonal action.
At the endpoints take just the occupied marks.
For a real polynomial \(f\) put \(\Phi_f(t)=\mathrm t f(T_t)\).
Its endpoint values give the required evaluations of \(f\).
For a fixed degree the expression uses only finitely many marks, as seen by expanding the diagonal at the identity of \(K\).

Fix \(o\in X,\ H=\operatorname{Stab}_K(o)\).
Force the mark there to \(i=0,1\), leaving the other marks independent of parameter \(t\).
Let \(A\) be the displayed coefficient algebra with the mark at \(o\) omitted, and write \(\beta\) for the action of \(H\) on it.
We describe the two resulting operators \(T^{(i)}\) as matrices indexed by \(K/H\) over \(A\rtimes H\), retaining the scalar matrix indices.
Use representatives \(r\) of the cosets \(rH\).
In the regular representation indexed by \(K\), a coefficient \(a\) at index \(r\) is translated by \(r^{-1}\), then the mark is forced in the resulting expression.
Denote this entry by \(a_r^{(i)}\).
At \(rh\) the entry is \(\beta_{h^{-1}}(a_r^{(i)})\), since \(H\) fixes \(o\).
Thus the coset block is precisely the regular diagonal representation of \(a_r^{(i)}\) over \(H\).
A shift by \(g\) from \(r'H\) to \(rH\) is the regular shift by \(h\) where \(gr'=rh\).
In particular all these operators have a common finite norm bound \(B\) from their finitely many summands.
The trace on a diagonal coset block takes the expected product trace at its representative.
This is the stabilizer trace of [C468](Yin_C_A0468_v1.md#trace-on-the-changed-orbits), here including the graph and \(D\) factors.

Changing the forced mark can affect only the occurrences of letters at \(x\) on the coset \(rH\) with \(ro=x\).
There is exactly one such coset per occurrence.
Thus the differing terms are contained in a common principal corner of at most \(4N\) scalar coset indices, since adjoints are counted too.
The number of entries counted with multiplicity in these terms is at most \(4N\).
On each row and column only finitely many cosets can occur, uniformly in the marks.

Let \(F\) be a finite set of cosets, and \(T_F^{(i)}\) the principal compressions on these cosets with all scalar indices.
Use \(\mathfrak t_F\) for the summed matrix trace over \(A\rtimes H\).
For every sufficiently large \(F\) depending on the polynomial,
\[
           \Phi_f'(t)=\mathfrak t_F
                           \big(f(T_F^{(1)})-f(T_F^{(0)})\big).       \tag{5}
\]
Indeed differentiating the finite product probabilities gives a sum over sites of the effect of forcing that mark first to one and then subtracting the value at zero.
For \(x=ro\) move all indices \(s'\) to \(s'r\) and translate the coefficient algebra and the marks by \(r^{-1}\).
This preserves all shifts and traces, takes the changed site to \(o\) and the original diagonal at the identity to the diagonal at \(r\).
This gives exactly the sum of the diagonal block traces of the differences.
Each surviving path in the difference visits the changed corner and has length at most the degree.
All such paths stay in a finite set of cosets obtained by following the finitely many shifts and their inverses from that corner up to this length.
Including that set in \(F\) proves (5), without any boundary hypothesis on \(F\).

### The comparison on finitely many cosets

Let \(D_0\) be the graph product off \(o\) in \(G'\), let \(L\) be the graph product on the neighbors of \(o\), and let \(W\) be the enlarged vertex group there.
Both \(D_0\) and \(L\) are \(H\)-invariant and \(H\) fixes \(W\) pointwise.
Put \(E=L^\infty(\{0,1\}^{X\setminus\{o\}})\bar\otimes D\) with the remaining Bernoulli law, and
\[
              B_0=(E\bar\otimes\mathcal N(L))\rtimes H .
\]
Inside \(A\rtimes H\) the two algebras
\[
              (E\bar\otimes\mathcal N(D_0))\rtimes H,\qquad
              B_0\bar\otimes\mathcal N(W)
\]
are free over \(B_0\).
Indeed the [coset description in C1810](Yin_C_A1810_v1.md#affine-tests-over-the-neighbors) gives \(G'=(*_{D_0/L}W)\rtimes D_0\) for any link.
The expectation keeps precisely the graph letters belonging to \(L\), preserving the \(E\) coefficients and \(H\) shifts.
In an alternating product of centered monomials, transport the shifts to the right.
The transported graph terms are still outside \(L\) on their respective sides.
Their product is outside \(L\) by that description, since successive nontrivial \(W\)-terms occur in different consecutive cosets.
This proves the assertion first on algebraic sums and then by separate normality, also after matrix amplification by centering entries.

Write \(T_F^{(i)}=Y+X_i\), taking only the forced terms at \(o\) in \(X_i\).
The common \(Y\) belongs to matrices over the first algebra.
The alternative \(X_i\) is a selfadjoint affine pencil in \(W\) supported on the indicated principal corner.
Apply [C1808 (1)](Yin_C_A1808_v1.md#statement) over the matrix amplification of \(B_0\) with argument \(i\epsilon I\).
The difference of the two \(\mathfrak t_F f_\epsilon\) values is an average of
\[
             \mathfrak t_F\log|Z-X_1|-\mathfrak t_F\log|Z-X_0|
\]
at upper half-plane arguments \(Z\) in that base.
Here the real part of the traced analytic logarithm is the full logarithmic determinant, as in [C1808](Yin_C_A1808_v1.md#the-same-real-shifts-for-the-two-components).

For (1) take the Schur complement of \(Z\) off the changed corner in both terms.
The omitted principal block has strictly positive imaginary part, hence is invertible, and its logarithm cancels.
The remaining argument still has strictly positive invertible imaginary part.
Indeed, writing the changed corner first, test \(Z\) on \((v,-Z_{22}^{-1}Z_{21}v)\) and use the lower bound on its imaginary part.
The resulting real difference is at least \(-4Nc\) by (1), including zero change for an empty corner.

### Counting the cyclic occurrences

For (3) one may use the same corner.
The two real parts are the means of
\[
                        v(z)=\mathfrak t\log|Z'-X(z)|
\]
on the circle and on the \(q\)-th roots of unity respectively.
Here \(Z'\) is the compressed Schur argument, \(\mathfrak t\) is the summed base trace on this corner, and \(X(z)\) is the forced pencil with its generator replaced by \(z\) and its inverse by \(z^{-1}\).
This follows from the independent tensor law of the cyclic group on each side.
For a row \(j\) let \(d_j\) be the width of its set of exponents including zero.
The only possible nonzero exponents are \(1,-1\), so the sum of widths is at most the occurrence count \(4N\).

On the circle multiply each row by the monomial subtracting its least exponent.
The logarithmic determinant is unchanged and the resulting polynomial matrix \(U(z)\) has row degrees at most \(d_j\).
Apply the [local comparison (6) of C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) to
\[
                      \tfrac12\mathfrak t\log(I+b^2 U(z)U(z)^*)
\]
for \(b>0\).
Its proof uses just the finite trace, subharmonicity and growth at most a constant plus \(\sum_j d_j\log^+|z|\), with each scalar row of trace one.
Thus the discrete mean exceeds the circle mean by at most \(4N(\log 2)/q\).
Subtract the corner size times \(\log b\) and send \(b\to\infty\).
On the circle \(U(z)\) is uniformly bounded below by the imaginary part bound, since the row multipliers there are unitary and \(X(z)\) is selfadjoint.
This proves the same comparison for \(v\), and hence in both cases
\[
            \mathfrak t_F(f_\epsilon(T_F^{(1)})
                           -f_\epsilon(T_F^{(0)}))\ge -4Nc .         \tag{6}
\]

### Passing from polynomials to logarithms

Choose real polynomials \(f\) approximating \(f_\epsilon\) and its derivative uniformly on \([-B,B]\) by integrating approximations of the derivative.
For each such polynomial choose \(F\) as in (5).
Replacing \(f_\epsilon\) by \(f\) in the difference in (6) costs at most
\[
                  8NB\,\|f'-f_\epsilon'\|_{\infty,[-B,B]} .
\]
Indeed integrate the derivative of the traced function on the segment between the two compressions.
For polynomials the derivative is the trace of the ordinary polynomial derivative times the difference of the arguments by cyclicity.
The formula extends by the same uniform approximation on each fixed finite corner.
The difference has norm at most \(2B\) and is supported on at most \(4N\) scalar coset indices, giving the asserted bound independently of \(F,t\).
Integrate (5) over \(0<t<1\) and pass to the polynomial limit at the two endpoints, where the matrix size is fixed.
This proves the required comparison of the two \(\mathrm t f_\epsilon(T)\) values.
The limit in the affine construction and summation over the finitely many relevant orbits give (2) and (3).

The bound controls the logarithm in the direction from a specialization to the more freely generated group.
It supplies no lower estimate at a quotient from the estimate at its lift.

## Current assessment

[Selected decision](#decision-reviewed-orbit-logarithms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:33 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The per-occurrence comparison, virtually abelian markings, the sharp cyclic constant, equivariant unitary substitutions, rank and equal-rank consequences. |
| argument | [Argument](#argument) | Linearization, resampling, finite coset traces, freeness over the stabilizer algebra, the row count and the uniform polynomial limit. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | The stabilizer resampling method and the circle comparison (6) from the sum of row degrees. |
| dependency | [C1808](Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | The upper half-plane interpolation and the real part of the traced logarithm over a finite tracial base. |
| dependency | [C1810](Yin_C_A1810_v1.md#decision-reviewed-graph-markings) | The vertex deletion description by the free product over cosets. |
| dependency | [C1811](Yin_C_A1811_v1.md#decision-reviewed-rank-coupling) | Laurent matrix comparison (3) with independent finite tracial coefficients. |
| dependency | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Comparison with the rank-distance control on finite logarithmic intervals for permutation actions. |
| dependency | [C1813](Yin_C_A1813_v1.md#decision-reviewed-graph-upper) | The common group and the affine upper half-plane bound before adding any other vertices. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Bounded determinant multiplicativity and the auxiliary chains for polynomial entries. |

### Decision reviewed-orbit-logarithms

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:39 |
| status | proved |
| reason | I accept the bounds after R1869 checked the resampling identity on stabilizer cosets, freeness over the enlarged link and the occurrence count independent of the compression size. The cyclic constant is sharp. The comparison for omitted-zero logarithms retains equal rank as a hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The per-occurrence comparison, virtually abelian markings, the sharp cyclic constant, equivariant unitary substitutions, rank and equal-rank consequences. |
| argument | [Argument](#argument) | Linearization, resampling, finite coset traces, freeness over the stabilizer algebra, the row count and the uniform polynomial limit. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | The stabilizer resampling method and the circle comparison (6) from the sum of row degrees. |
| dependency | [C1808](Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | The upper half-plane interpolation and the real part of the traced logarithm over a finite tracial base. |
| dependency | [C1810](Yin_C_A1810_v1.md#decision-reviewed-graph-markings) | The vertex deletion description by the free product over cosets. |
| dependency | [C1811](Yin_C_A1811_v1.md#decision-reviewed-rank-coupling) | Laurent matrix comparison (3) with independent finite tracial coefficients. |
| dependency | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Comparison with the rank-distance control on finite logarithmic intervals for permutation actions. |
| dependency | [C1813](Yin_C_A1813_v1.md#decision-reviewed-graph-upper) | The common group and the affine upper half-plane bound before adding any other vertices. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Bounded determinant multiplicativity and the auxiliary chains for polynomial entries. |
| review | [R1869](../audits/reviews/Yin_R_A1869_v1.md#finding) | Independent review of the transfer, both applications, sharpness and the limits at zero. |
