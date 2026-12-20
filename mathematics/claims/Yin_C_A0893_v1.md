---
author: Yin
---

# Exact tests for rank and determinant of a compressed free derivative

In the two equal-trace corners the strict dimension inequality gives a bounded scaling.
A non-strict inequality suffices for rank.
For the determinant, the cases of equality either split off a diagonal block or require the logarithm of the projection of one subspace onto another.
All the latter tests are in the initial algebra.

## Statement

Use the notation of [C891](Yin_C_A0891_v1.md#two-corners-and-the-scaling), including
\[
           D=Q X P,\qquad X=\sum_{i=1}^d A_i S_i v_i,\qquad
                   \mathrm t(P)=\mathrm t(Q)=a>0.
\]
Use \(\mathcal P\) for the trace logarithm of the modulus with zero omitted and all matrix traces summed.
Call \(D\) full between \(P,Q\) when it has input support \(P\) and output support \(Q\).
Then it is full if and only if for every pair of scalar projections \(0\ne p\le P_s,\ 0\ne q\le Q_s\) one has
\[
         q A_i p=0\quad(1\le i\le d)
                  \quad\Longrightarrow\quad
            \mathrm t(P\wedge p)+\mathrm t(Q\wedge q)\le a .        \tag{1}
\]
Here \(P_s,Q_s\) are the least scalar projections containing \(P,Q\).

### The determinant when (1) holds

At each step retain \(X\) and the original trace.
Use the new pair of projections for the two corners, recomputing \(a,P_s,Q_s\).
If all inequalities in (1) are strict, use the finite value in [C891, (5)](Yin_C_A0891_v1.md#the-determinant).
Otherwise choose **any** annihilating scalar pair giving equality with both projections nonzero as in (1).

- If \(0<b=\mathrm t(P\wedge p)<a\), put \(P_1=P\wedge p,\ Q_2=Q\wedge q,\ P_2=P-P_1,\ Q_1=Q-Q_2\).
  Use the sum of the results for \((P_1,Q_1)\) and \((P_2,Q_2)\).
- If \(b=0\), put \(E=(P_s-p)P\) and \(P'=\pi_{\overline{\operatorname{im}E}}\).
  Add \(\mathcal P(E)\) to the result for \((P',Q)\).
- If \(b=a\), put \(E=(Q_s-q)Q\) and \(Q'=\pi_{\overline{\operatorname{im}E}}\).
  Add \(\mathcal P(E)\) to the result for \((P,Q')\).

Each branch is finite, and the sum is exactly \(\mathcal P(D)\).
In particular \(\mathcal P(D)>-\infty\) if and only if all the projection products \(E\) used in that recursion have finite logarithm.
This is a finite reduction given choices at equality and access to the stated subspace tests.
It does not assert an effective search for equality over the complex projections.

For \(\mathcal M=\mathcal N(\Gamma)\) at the canonical trace, if \(P,Q\) belong to matrix rings over the star-regular closure of \(\mathbb C\Gamma\) and every complex group-ring matrix has finite omitted logarithm, (1) implies \(\mathcal P(D)>-\infty\).
One can restrict the hypothesis to integral group-ring matrices if \(P,Q\) start in the regular closure over \(\overline{\mathbb Q}\) and all the scalar projections used in a recursion, including the containing projections used in the differences, have algebraic entries.
No algebraicity assertion on arbitrary maximizing spaces is included.

## Argument

### Necessity and two elementary facts

For a pair as in (1), \(X\) maps the subspace \(p\) into \(I-q\), since the individual tracial letters act on a different leg from the scalar coordinate spaces.
Thus \(D\) sends \(P\wedge p\) into \(Q-(Q\wedge q)\).
If \(D\) has zero kernel inside \(P\), the dimension of that image after closure is \(\mathrm t(P\wedge p)\).
This proves necessity, and equality of the two corner traces makes fullness on the input equivalent to fullness on both sides.

For use in the recursion, if two bounded operators are full between successive corner pairs of equal positive trace then their product is full between the first and last corners.
This follows by injectivity and equality of traces, or by the [affiliated inverses between supports](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
The logarithms add, including \(-\infty\), by identifying all corners with the first using their polar isometries, applying [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and multiplying by the common trace.
Likewise, a triangular block operator between orthogonal input and output sums with full diagonal blocks is full, and its logarithm is the sum of their logarithms by [the triangular identity](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization), identifying the diagonal pairs by their polar isometries.
The two diagonal pairs need not have the same size as each other.
The weights in the normalized triangular identity give exactly the original trace on each corner.

### A split with two positive sizes

Suppose (1) holds and the chosen equality has \(0<b<a\).
Then \(Q_2 X P_1=0\).
The diagonal pairs have respective common dimensions \(b,a-b\).
Both inherit (1).
Indeed if \(p',q'\) is a test pair for the first, then \(p'\le p\), and \((p',q\vee q')\) is an annihilating pair for the parent.
Here the join is in the scalar output space and is contained in \(Q_s\).
The two orthogonal projections \(Q_2\) and \(Q_1\wedge q'\) lie under \(Q\wedge(q\vee q')\).
Also \(P_1\wedge p'\le P\wedge p'\).
Applying (1) and subtracting \(\mathrm t(Q_2)=a-b\) proves the first inequality.
For the second use \(q'\le q\), lift to \((p\vee p',q')\), and subtract \(\mathrm t(P_1)=b\).

Both \(p<P_s\) and \(q<Q_s\) are proper here by the two strictly intermediate traces.
Thus for the first child the dimension of the scalar input support strictly decreases and the scalar output support does not increase.
For the second child the scalar output support strictly decreases and the input support does not increase.
Once the children are full, the triangular identity gives the announced determinant.

### A projection product

If \(b=0\), equality implies \(Q\le q\), hence \(q=Q_s\).
The map \(E=(P_s-p)P\) is injective on \(P\) and full from \(P\) to \(P'\) of the same trace.
The new scalar input support lies in \(P_s-p\).
Also
\[
                         Q X P=(Q X P')E
\]
since \(Q X p=0\).
For a test pair \(p',q'\) for the new problem, \((p+p',q')\) is an annihilating pair for the parent.
The input projections \(p,p'\) are orthogonal.
We have
\[
                   \mathrm t(P'\wedge p')=\mathrm t(P\wedge(p+p')).
\]
Indeed on \(P\) the kernel of \((I-p')E\) is precisely the right-hand intersection, and the closed image of \((I-p')E\) coincides with the closed image of \(I-p'\) restricted to \(P'\) by density.
Subtract the rank of this map from the equal input traces.
This proves (1) for the child.
The product formula supplies the logarithm when the child is full.

If \(b=a\), equality gives \(p=P_s\), and \(q X P=0\).
Use \(E=(Q_s-q)Q\), with initial support \(Q\) and final support \(Q'\).
Then \(Q X P=E^*(Q' X P)\).
For a new test pair lift to \((p',q+q')\) using \(p'\le P_s\).
The same restriction argument on the output gives \(\mathrm t(Q'\wedge q')=\mathrm t(Q\wedge(q+q'))\).
Thus the child satisfies (1) and the product formula gives the required sum since adjoints preserve the nonzero singular measure.
Each of these endpoint operations strictly decreases one scalar support dimension.

### Termination and the initial algebra

Use induction on \(\dim P_s+\dim Q_s\), evaluating only pairs with positive equal traces.
Each step either finishes by the [strict scaling of C891](Yin_C_A0891_v1.md#statement) or has one or two children satisfying (1) with a smaller integer.
The preceding identities prove both fullness and the logarithmic formula.
Since the strict contributions are finite, the finite sum can diverge only at a projection product and necessarily does so if one such term diverges.
The total value is independent of every admissible choice by these identities.

For the group consequence, products and range projections stay in the indicated regular closure by [matrix regularity in C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Intersections do also, since the meet of two projections is the kernel projection of the sum of their complements.
Thus [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) gives both logarithmic tails on every projection product in the first case.
In the algebraic case use its scalar extension from integral to algebraic coefficients first, with the explicit scalar projection hypothesis in the statement.
The result follows.

## Current assessment

[Selected decision](#decision-reviewed-weak-scaling-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:19 |
| status | open |
| reason | Check necessity, full-rank sufficiency of all weak inequalities, inheritance at equality, and both directions of the logarithmic test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compressed free semicircular derivative between equal trace corners, all subspace pairs, recursive determinant calculation and conditional group applications. |
| argument | [Argument](#argument) | Strict scaling, triangular blocks, discarded scalar directions handled by polar isometries, inherited rank tests and descending finite dimensions. |
| dependency | [C891](Yin_C_A0891_v1.md#statement) | Scaling and finite determinant at each strict leaf. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inversion on supports, matrix regular closure and projection operations. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products after identifying equal trace corners by polar isometries. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular determinant with inherited traces. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Logarithmic tails on actual regular closures and the algebraic coefficient implication. |

### Decision reviewed-weak-scaling-test

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:24 |
| status | proved |
| reason | For the two individually nonzero test projections of C891, equality either gives two smaller triangular blocks or factors off one projection product. Every child inherits the weak inequalities and the total scalar support dimension decreases. This separates full rank from finiteness of the logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compressed free semicircular derivative between equal trace corners, all subspace pairs, recursive determinant calculation and conditional group applications. |
| argument | [Argument](#argument) | Strict scaling, triangular blocks, discarded scalar directions handled by polar isometries, inherited rank tests and descending finite dimensions. |
| dependency | [C891](Yin_C_A0891_v1.md#statement) | Scaling and finite determinant at each strict leaf. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inversion on supports, matrix regular closure and projection operations. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products after identifying equal trace corners by polar isometries. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular determinant with inherited traces. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Logarithmic tails on actual regular closures and the algebraic coefficient implication. |
| review | [R850](../audits/reviews/Yin_R_A0850_v1.md#finding) | Independent full check of the C891 quantifier that each projection is nonzero, both cases of discarded directions, the two positive sizes, termination, the strict estimates and conditional group applications. |
