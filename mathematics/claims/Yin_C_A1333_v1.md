---
author: Yin
---

# Comparing two products at the intersections of the support groups

Consider a scalar discrepancy \(A_0 B_1=\lambda B_0 A_1\) between two products, where the \(A\)'s come from two embeddings of one group and the \(B\)'s from two embeddings of another.
The [two marginal laws in C1327](Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) alone still allow a discrepancy with both tails of order \(1/t\) in logarithmic depth.
If the two intermediate intersections and the four copies of a common subgroup are compatible, we obtain the stronger rectangle bound for **each** pair of injective parts on double cosets.
In particular, one may disprove the proposed equality without knowing determinant class for either full factor.

I developed this comparison on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1332](Yin_C_A1332_v1.md#statement) for two positive maps on one subgroup algebra.
There is no torsion or rank assumption.

## Statement

### Four embeddings and two intersections

Let \(K,H,V,G\) be discrete groups with embeddings
\[
  h_0,h_1:K\to H,\qquad v_0,v_1:K\to V,\qquad
  \alpha_0,\alpha_1:H\to G,\qquad \beta_0,\beta_1:V\to G
\]
such that
\[
           k_{ij}:=\alpha_j h_i=\beta_i v_j
                              \qquad(i,j\in\{0,1\}).               \tag{1}
\]
Write \(H_j=\alpha_j(H)\), \(V_i=\beta_i(V)\), \(K_{ij}=k_{ij}(K)\).
The first version uses just the two intersections
\[
                  H_0\cap V_1=K_{10},\qquad
                  V_0\cap H_1=K_{01}.                              \tag{2}
\]
There are no equalities required at the other two intersections.

Use the regular tracial algebras with normalized matrix traces.
Write the same symbols for the induced embeddings.
Take \(n\)-square matrices \(A,B\) in trace square norm over \(H,V\) respectively, allowing unbounded affiliated operators, and put \(A_j=\alpha_j(A)\), \(B_i=\beta_i(B)\).
Require that left multiplication by \(A\) on finitely supported columns on \(h_1(K)\) is bounded in Hilbert norm, and similarly for \(B\) on \(v_1(K)\).
This holds for bounded \(A,B\).
By separate positive scalar rescalings take both bounds at most one.
We study the equation, invariant under these rescalings,
\[
                            A_0 B_1=\lambda B_0 A_1,\qquad
                              0<|\lambda|\ne1.                      \tag{3}
\]

One can replace (2) by
\[
  P^{-1}K_{00}P\cap V_1\subset K_{10},\qquad
  Q^{-1}K_{00}Q\cap H_1\subset K_{01},                               \tag{4}
\]
where \(P,Q\) are the unions of the Fourier supports of the entries of \(A_0,B_0\), respectively.
The fixed common subgroup can be trivial.

### Consequences

On \(M_n(\mathcal N(K))\) use the positive maps \(S,T\) given, for bounded coefficients, by
\[
  h_1(S(D))=E_{h_1(K)}(A^*h_0(D) A),\qquad
  v_1(T(D))=E_{v_1(K)}(B^*v_0(D) B).                               \tag{5}
\]
Use the trace-preserving matrix expectations.
For the general inputs use the bounded quadratic forms on the indicated subgroup columns, as detailed below.
If (1), (4) and (3) hold then
\[
           S(I),T(I)\le I,\qquad
                          T S=|\lambda|^2 S T .                     \tag{6}
\]

Suppose also \(A,B\) are injective.
A part \(A'\) is obtained by keeping any union of double cosets \(h_0(K) g h_1(K)\) in the Fourier coefficients of \(A\), the same union in every entry.
Use \(v_0(K)g v_1(K)\) for \(B'\).
The whole matrices are included.
For **every** pair of injective parts, with \(L_R\) as in [C1332](Yin_C_A1332_v1.md#a-conditional-comparison),
\[
                     \liminf_{R\to\infty}
                         \frac{L_R(A') L_R(B')}{R}
                       \ \ge\ \frac{|\log|\lambda||}{4}.           \tag{7}
\]
Each loss tends to infinity.
In particular a single injective part with finite negative logarithmic integral rules out (3).
This includes a single coset of the indicated double coset partition on which the matrix has just one nonzero Fourier coefficient and that coefficient is invertible.
If \(A',B'\) belong to the rational regular closures on the two groups, there are fixed integral square matrices on \(H,V\) respectively, with zero omitted, whose corresponding truncated negative logarithmic integrals in summed trace have product at least \(cR\) at large \(R\).
Both integrals diverge.

## Argument

### Restricting the input columns

We use the [subgroup inclusion and decomposition over right cosets](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and [expectation by orthogonal projection](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection).
The trace square space of a discrete group algebra is its square-summable coefficient space.
For a matrix one may identify its columns with the results of applying it to the identity vectors in the respective coordinates.
For unbounded square-integrable matrices these vectors are in the domain by spectral integration of the squared modulus, and the same holds for finitely supported columns by right translation.
The polar truncations converge on these columns and in trace square norm.

Identify the input space \(\ell^2(K)^n\) with the columns on \(h_1(K)\), and let \(F_A\) be multiplication by \(A\) there, into \(\ell^2(H)^n\).
The assumed bound extends it to this whole space and closedness gives actual multiplication there.
Define \(S(D)=F_A^* h_0(D) F_A\) on the identified input space.
For bounded \(A\), compression of a group operator to this subgroup is exactly the subgroup expectation, as one sees first on group labels and then by normality.
This proves (5) for \(S\).
For a polar truncation at height \(l\) the corresponding \(F\) is a contraction, since clipping the modulus cannot increase the norm on any vector.
It converges strongly to \(F_A\), first on the dense finite columns and then by the common bound.
The compressed products thus converge weakly for every \(D\) and their limit belongs to \(M_n(\mathcal N(K))\).
This also proves positivity and the bound at \(I\).
Use the same construction for \(T\).

### Passing through an intermediate subgroup

On each right coset \(K_{10}g\) in \(V_1\) use the column map for \(A_0\).
It is a right translate of \(F_A\), with image supported on \(P K_{10}g\).
For distinct such cosets even the sets \(K_{00} P K_{10}g\) are disjoint.
Indeed an equality of two labels gives an element of \(P^{-1}K_{00}P\cap V_1\) equal to \(k g(g')^{-1}(k')^{-1}\) for \(k,k'\in K_{10}\).
Condition (4) would give \(K_{10}g=K_{10}g'\).
Hence the image spaces from distinct cosets are orthogonal even after acting on either one by all of \(M_n(\mathcal N(K_{00}))\).
Here each enlarged set is invariant under left translation by \(K_{00}\), so its coordinate projection commutes with the algebra.

Thus multiplication by \(A_0\) on \(\ell^2(V_1)^n\) is a contraction, again by closedness.
Call it \(F\).
By the same orthogonality the operator \(F^* k_{00}(D) F\) there is the direct sum of right translates of the compression \(S(D)\) on \(K_{10}\).
This is precisely the action of \(\beta_1 v_0(S(D))\) on \(V_1\).
Multiplication by \(B_1\) from \(K_{11}\) into \(V_1\) acts as \(F_B\) in those coordinates.
Consequently multiplication \(F F_B\), with the indicated identifications, is the restriction of \(A_0 B_1\) to \(K_{11}\), and
\[
           (F F_B)^* k_{00}(D) (F F_B)= T(S(D))
\]
in the \(K_{11}\) coordinates of \(K\).
Both successive actions are defined on every input in the indicated subspace, so the affiliated closure of the product agrees there.
Use the second inclusion of (4) for \(B_0 A_1\) to obtain \(S(T(D))\) on that same space.
Equation (3) proves (6).

### Selecting parts of either factor

On the target of \(F_A\) let \(p\) project onto the chosen union of double cosets in every coordinate.
The projection commutes with \(h_0(D)\).
On finitely supported columns on \(h_1(K)\) the action of \(A'\) is \(p F_A\), by right invariance of the union.
As a trace square element, \(A'\) is the affiliated matrix corresponding to its columns at the identity.
The same bound and closedness give multiplication by \(A'\) on the entire subgroup subspace.
For bounded \(b\in M_n(\mathcal N(K))\) and \(0\le D\le I\), apply the compression formula to the columns of \(b\) and sum their inner products, dividing by \(n\).
Dropping the complement of \(p\) gives
\[
             \tau(b^* S(D)b)\ \ge\
                         \| h_0(D)^{1/2} A' h_1(b)\|_2^2 .
\]
This is (4) of C1332.
The same holds for \(T,B'\).
Interchanging the two maps in (6) if necessary gives scalar \(e^{-2d}\) for \(d=|\log|\lambda||\).
Now [C1332 (6)](Yin_C_A1332_v1.md#a-conditional-comparison) gives (7), with the separate divergences.
Injectivity on the whole also shows that \(S,T\) send positive inputs of zero kernel to positive outputs of zero kernel, by the formula for \(F_A,F_B\).

The single-coefficient case has bounded inverse and hence bounded negative logarithmic integral.
For the rational regular closure assertion use [C516 (1)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) separately for the two parts.
At \(s>0\) its integral test for the small singular values has positive cutoff \(e^{-s}/\sqrt{1+e^{-2s}}\), which is at most \(e^{-s}\).
No kernel contribution occurs in \(L_R\) of an injective part.
Integration in \(s\) from zero to \(R\), with zero padding of the test if needed, gives the assertion since summed traces dominate the normalized ones.

## Current assessment

[Selected decision](#decision-reviewed-intermediate-groups)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T00:09 |
| status | open |
| reason | The two compositions and the loss on every selected part await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(7), all square-integrable inputs with the subgroup bounds, Fourier selections and integral tests. |
| argument | [Argument](#argument) | Column compressions, coset disjointness, products, injectivity, comparison and the two integral tests. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions and actions on right cosets. |
| dependency | [AP18](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | The subgroup expectation on bounded inputs. |
| dependency | [C1332](Yin_C_A1332_v1.md#a-conditional-comparison) | The two losses for a pair of dominated injective forms. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One integral matrix per selected part for the small singular values. |

### Decision reviewed-intermediate-groups

| Field | Value |
| --- | --- |
| date | 2026-12-23T00:13 |
| status | proved |
| reason | I accept the proof of the two compositions and the estimates on all the selected parts. The separate positive map estimates now also have their own affirmative decision. No group realization of a scalar discrepancy is inferred. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(7), all square-integrable inputs with the subgroup bounds, Fourier selections and integral tests. |
| argument | [Argument](#argument) | Column compressions, coset disjointness, products, injectivity, comparison and the two integral tests. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions and actions on right cosets. |
| dependency | [AP18](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | The subgroup expectation on bounded inputs. |
| dependency | [C1332](Yin_C_A1332_v1.md#a-conditional-comparison) | The two losses for a pair of dominated injective forms. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One integral matrix per selected part for the small singular values. |
| review | [R1286](../audits/reviews/Yin_R_A1286_v1.md#finding) | Independent verification including unbounded restrictions, trace conventions, both orders in the composition and the then open input C1332. |
