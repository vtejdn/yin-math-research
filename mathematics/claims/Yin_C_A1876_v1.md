---
author: Yin
---

# Realizing any matrix polynomial at a quadratic splitting of the kernel

A single coefficient in a pencil with two partial permutations can carry an arbitrary integral matrix polynomial.
At the distinguished coefficient the kernel is explicit and the rest of the singular spectrum has a gap independent of polynomial degree.
At other values one can recover the polynomial matrix, with a quadratic scalar factor, by elementary operations over the original group.
In particular arbitrarily small changes of this coefficient can recover the full questions on ranks, rationality and logarithmic finiteness.

I obtained the construction on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It tests the quadratic estimate in [C1875](Yin_C_A1875_v1.md#statement).
Compare [C1723](Yin_C_A1723_v1.md#statement), which uses two group labels on an overgroup at one parameter and controls the path growth.

## Statement

Let \(\Gamma\) be a discrete group, \(s\ge1\) and \(B(u)\in M_s(\mathbb Z\Gamma[u])\) for a central variable \(u\).
Use a list of signed terms \(b u^j\) in the entries, \(b=\pm g,\ g\in\Gamma,\ j\ge0\), allowing repetitions.
Assume at most \(d\) terms per row and per column, \(d\ge1\), and set
\[
           m=2d+1,\qquad
           N=2ms+\sum_{\text{terms } b u^j}(2+3j).
\]
One can choose signed partial permutation matrices \(P,Q\) over \(\Gamma\) of size \(N\), with \(Q\) a zero-one matrix, \(P^2=Q^3=0\), so that
\[
  H(u)=I-P-Q+(1-u)Q^2,\qquad
     L(u)H(u)R(u)=(u^2 B(u))\oplus I_{N-s}.                          \tag{1}
\]
The two changes and their inverses are products of permutations and elementary shears over \(\mathbb Z\Gamma[u]\).
The changes use no tests for group equality.
The construction and the algebraic identity also hold over \(\mathbb C\Gamma[u]\) if each input term may have an arbitrary nonzero complex weight and the corresponding entry of \(P\) may have that weight up to sign.

Use summed regular traces, \(\nu\) for nullity, \(\mathcal P\) for the logarithmic integral omitting the kernel and \(N_X^+(h)=\mathrm t1_{(0,h]}(|X|)\).
At \(u=0\) in the signed case, the two kernels of \(H(0),H(0)^*\) agree and have an orthonormal basis over the group given by normalized constant columns on \(s\) disjoint coordinate sets of size \(2m\).
The remaining singular spectrum is bounded below by \(c_d>0\) depending only on \(d\), and
\[
                          \mathcal P(H(0))=s\log(2m).                \tag{2}
\]

At every scalar \(u\ne0\) the nullities of \(H(u),B(u)\) agree, and the kernel projection of the first has entries in the division closure of \(\mathbb C\Gamma\) exactly when the second one does.
For \(r=s-\nu(B(u))\),
\[
 \mathcal P(H(u))=\mathcal P(B(u))+2r\log |u|+\Delta(u),\qquad
                  \Delta(u)\ge0.                                   \tag{3}
\]
The correction is finite, is zero at injectivity, and for fixed scalar and input template is bounded independently of \(\Gamma\) and its marking.
This includes simultaneous negative divergence.
These assertions hold also for complex weights.

In the signed case uniformly for \(0<|u|\le c'_d\), independently of the size and polynomial degree,
\[
 \begin{split}
       \Delta(u)&=\nu(B(u))\big(\log(2m)+O_d(|u|)\big),\\
  N_{B(u)}^+\big(h/(1+C_d |u|)\big)
      &\le N_{H(u)}^+\big(|u|^2 h/(2m)\big)
                   \le N_{B(u)}^+\big((1+C_d |u|)h\big)
                 \qquad(0<h\le2d).                                 \tag{4}
 \end{split}
\]
Thus every positive singular scale of the polynomial evaluation is seen, including scales much smaller than any fixed power of \(|u|\).

## Argument

### The two sets of positions

Use directed edges in order of action, multiplying the last label on the left.
At each index \(i=1,\ldots,s\) make \(m\) successive pairs \(A_{i,k},D_{i,k}\), \(0\le k<m\), in a cycle.
Use the following edges of weight one, reading positions modulo \(m\).
\[
             A_{i,k}\xrightarrow{Q}D_{i,k}
                         \xrightarrow{P}A_{i,k+1}.
\]
Use distinct positions in \(0,\ldots,d-1\) for the terms leaving each index, and distinct positions in \(d,\ldots,2d-1\) for those entering each index.
The position \(2d\) is unused by either list.
A term \(b u^j\) in row \(i\), column \(a\), assigned positions \(k,l\) at its departure and arrival, adds the path
\[
  D_{a,k}\xrightarrow{Q} C\xrightarrow{P,\,-b} E_0
          \xrightarrow{(Q Q P)^j} E_j
          \xrightarrow{Q} A_{i,l}.
\]
Each repeated block has two fresh intermediate vertices and the new final vertex \(E_v\) at that stage, with all edge weights one.
Here the stage index \(v\) runs from one to \(j\), independently of the group label.
All internal vertices are private to the term.
For \(j=0\) the two displayed \(E\) vertices coincide.
There are \(2+3j\) internal vertices.

Each vertex has at most one incoming and one outgoing edge of each type.
No target of a \(P\)-edge emits a \(P\)-edge.
Each run of \(Q\)-edges has length at most two, because the two sets of positions are disjoint.
This proves the required sparsity and nilpotence.

### Elimination at every parameter

Keep only the coordinates \(A_{i,0}\) as both inputs and outputs, writing \(x_i\) for their input values.
For the remaining equations impose zero output.
A vertex receives the sum of incoming labelled values, with \((1-u)\) times the value along an incoming path of type \(Q Q\) subtracted.
The remaining vertices form an acyclic graph even with these additional edges.
Indeed the initial parts of the cycles feed the connecting paths, which feed the terminal parts, and an edge of \(Q^2\) cannot cross a retained vertex internally since no \(Q\)-edge enters it.
At every departure both values of the pair are \(x_a\).
Then \(C\) has value \(u x_a\), and \(E_0\) has value \(-u b x_a\).
Each repeated block multiplies the value by \(u\), since the second \(Q\)-step subtracts \(1-u\) times the initial value.
At the arrival, \(A_{i,l}\) receives the previous \(D\)-value plus \(E_j\), and \(D_{i,l}\) receives this sum minus \((1-u) E_j\), writing the vertex also for its value.
The net increment is \(-u^{j+2} b x_a\).
Thus the closing equation \(x_i-D_{i,m-1}\) gives exactly row \(i\) of \(u^2 B(u)x\).
The complementary block \(K(u)\) is unit triangular in a topological ordering.
Its elimination and reduction to identity use only the indicated shears and permutations, proving (1).

### The distinguished coefficient

In the signed case \(PQ\) has one cycle on the \(A\)-positions at each index, with all weights one.
Every remaining \(PQ\)-edge is an isolated edge.
In fact it starts at the \(D\) of a departure or at the first intermediate vertex of a repeated block, with endpoint one of the \(E\)'s.
There is no \(PQ\)-step out of any \(E\).
Consequently the nonzero singular values of \(I-PQ\) are at least
\[
                     \min(1/2,2\sin(\pi/m)),
\]
using the two-site triangular inverse of norm at most two on each edge.
The factors in [C1875 (3)](Yin_C_A1875_v1.md#the-two-kernel-volumes) have norm at most two, giving a gap at least one quarter of this bound for \(H(0)\).
The projection and cycle formula of [C1875 (1)](Yin_C_A1875_v1.md#statement) give the constant columns and (2).

### Projection and logarithm at the other coefficients

Let \(E\) be the isometric inclusion at the retained coordinates and denote by \(J(u)\) the graph of the solved coordinates with retained input identity.
Thus
\[
           E^* J(u)=I,\qquad H(u)J(u)=E u^2 B(u).
\]
Let \(J'(u)\) denote the analogous graph for the adjoint, using the same coordinates.
Here a prime denotes the adjoint graph.
For \(u\ne0\) let \(p,q\) be the kernel projections of \(B(u),B(u)^*\).
The kernel projection \(f\) of \(H(u)\) is
\[
      f=J(u)p\big(p J(u)^* J(u)p+I-p\big)^{-1} p J(u)^* .
\]
This follows from the kernel graph and \(J(u)^*J(u)\ge I\).
The inverse belongs to the matrix ring over the division closure if \(p\) does, by [Gram elimination in C132](Yin_C_A0132_v1.md#argument).
Conversely \(E^* f E\) has support \(p\), but taking a support operation is unnecessary.
The map \(E^*\) sends the kernel isomorphically to the kernel of \(B(u)\), so
\[
      p=E^* f\big(f E E^* f+I-f\big)^{-1} f E
\]
with a bounded inverse by the graph description.
This proves the reverse implication as well.
Throughout, one can restrict to the countable subgroup generated by all labels for the matrix inverse argument, or use its scalar Gram pivots directly in the ambient affiliated algebra.

By [the two shear computation in C1725 (3)](Yin_C_A1725_v1.md#the-determinant-correction), the exact correction to the logarithm of the Schur complement is
\[
  \Delta(u)=\tfrac12\mathrm t_p\log(p J(u)^* J(u)p)
          +\tfrac12\mathrm t_q\log(q J'(u)^* J'(u)q),                \tag{5}
\]
with restricted traces and zero terms for zero corners.
Indeed the computation uses only the unit triangular pivot and the two graph maps, since these give the restrictions of the inverse shear and inverse adjoint shear to the two kernels.
The metric identity there holds also at negative divergence.
Each graph has its retained component equal to identity, giving nonnegativity.
Their entries are finite expressions of fixed support and scalar bounds for fixed input template and scalar, so both costs are uniformly bounded there.
Scaling the nonzero singular values of \(B(u)\) by \(|u|^2\) now proves (3).

### Uniform estimates in polynomial degree

In the signed case let \(F\) be the isometry of normalized constant columns at zero and put \(p_0=F F^*\), \(a_0=\sqrt{2m}\).
Thus \(F^* E=E^* F=I/a_0\).
We claim \(K(0)^{-1}\) is bounded in norm in terms of \(d\) alone.
To solve the complementary equations with right hand side \(v\) supported outside \(E\), first add \(-a_0 E F^* v\) to \(v\) so the new right hand side is orthogonal to \(F\).
Use the inverse of \(H(0)\) between the orthogonal complements of its kernels, bounded by the gap estimate.
From the resulting solution \(w\) subtract \(a_0 F E^* w\).
This preserves all equations and leaves zero retained inputs, proving the bound.
Since \(\|H(u)-H(0)\|\le |u|\), the inverse identity and a geometric series give the same type of bound on \(K(u)^{-1}\) and its adjoint for \(|u|\) small enough in terms of \(d\).
The graph formulas, using these inverses against the off-diagonal blocks of norm at most \(4+|u|\), now give
\[
           J(u)=a_0 F+O_d(|u|),\qquad J'(u)=a_0 F+O_d(|u|)
\]
in operator norm, since both graphs are \(a_0 F\) at zero.
Substitution in (5) proves the correction estimate in (4).

For the singular counts take a second Schur complement, now using the orthogonal decomposition by \(F\) and its complement.
Write \(D(u)\) for the complementary compression of \(H(u)\) and \(S(u)\) for this Schur complement on the \(s\) coordinates.
By the gap, \(D(u)^{-1}\) has norm at most \(2/c_d\) for \(|u|\) small enough.
Both off-diagonal blocks have norm at most \(|u|\), so both eliminating shears and their inverses have norm at most \(1+2|u|/c_d\).
Applying the corresponding elimination of the complementary output to \(H(u)J(u)=E u^2 B(u)\) gives the exact identity
\[
 S(u) F^*J(u)=
 \big(F^*E-F^*H(u)(I-p_0)D(u)^{-1}(I-p_0)E\big)u^2 B(u).
\]
Here \(D(u)^{-1}\) is written on the complementary space.
Since \(F^* J(u)=a_0 I+O_d(|u|)\) and the parenthesis is \(I/a_0+O_d(|u|)\), this represents \(S(u)\) as \(u^2 B(u)/(2m)\) multiplied on both sides by matrices \(I+O_d(|u|)\) with inverses of the same form.
Extending these multipliers by identity and combining with the shears compares \(H(u)\) with
\[
                        (u^2 B(u)/(2m))\oplus D(u)
\]
by two invertible multipliers whose norm product and inverse norm product are at most \(1+C_d |u|\).
Use the [singular comparison of C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values) in each direction and subtract the matching nullities.
For \(h\le2d\) shrink \(c'_d\) so the tested thresholds including the distortion stay below \(c_d/2\), excluding \(D(u)\).
This gives (4), with \(\|B(u)\|\le d\) for \(|u|\le1\) by the row and column sums.

## Current assessment

[Selected decision](#decision-reviewed-polynomial-splitting)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:37 |
| status | open |
| reason | The exact polynomial identity, the two kernel metrics and the uniform bounds for unbounded polynomial degree await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A simultaneous polynomial encoding at a gapped coefficient, rational kernel transfer, the logarithmic correction and the uniform singular comparison. |
| argument | [Argument](#argument) | Directed pairs with private connecting paths, two different Schur complements and the metrics of their graph maps. |
| dependency | [C1875](Yin_C_A1875_v1.md#decision-reviewed-quadratic-concentration) | Exact calculation of the gap, kernels and determinant at the distinguished coefficient. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inverses over the scalar division closure. |
| dependency | [C1725](Yin_C_A1725_v1.md#decision-reviewed-branch-cost) | The two-shear identity (3) for the kernel metrics. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Distribution comparisons under bounded multiplication. |

### Decision reviewed-polynomial-splitting

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:40 |
| status | proved |
| reason | I accept the polynomial construction after checking the two disjoint sets of positions, the exact eliminations and the relative control of the small block with the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A simultaneous polynomial encoding at a gapped coefficient, rational kernel transfer, the logarithmic correction and the uniform singular comparison. |
| argument | [Argument](#argument) | Directed pairs with private connecting paths, two different Schur complements and the metrics of their graph maps. |
| dependency | [C1875](Yin_C_A1875_v1.md#decision-reviewed-quadratic-concentration) | Exact calculation of the gap, kernels and determinant at the distinguished coefficient. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inverses over the scalar division closure. |
| dependency | [C1725](Yin_C_A1725_v1.md#decision-reviewed-branch-cost) | The two-shear identity (3) for the kernel metrics. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Distribution comparisons under bounded multiplication. |
| review | [R1839](../audits/reviews/Yin_R_A1839_v1.md#finding) | Independent inspection of the full statement and proof, including the scalar and complex versions and both estimates independent of polynomial degree. |
