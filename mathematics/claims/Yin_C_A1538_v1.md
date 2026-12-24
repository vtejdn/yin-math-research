---
author: Yin
---
# A rank two test for rationality with one commutator

In the marked group equation one can require all the witnesses to be multiples of one finite-rank operator.
For the implication to rationality over all markings, testing a common selfadjoint operator of rank at most two already suffices.
Rank one only tests fractional linear expressions.
There is also a test for the full unrestricted question, using one bounded rational multiplier on the original Hilbert space.

I obtained these tests on 24 December 2026 UTC for Yin's [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S3](../strategies/Yin_S_A0003.md#route).
They use [C1537](Yin_C_A1537_v1.md#statement).
The rank bound concerns the one common witness, independently of the size of the marking, whereas [C189](Yin_C_A0189_v1.md#statement) bounds the sum of the individual ranks.

## Statement

Let \(G\) be any finitely generated discrete group.
Write \(M=\mathcal N(G)\), \(U=L^0(M)\) and \(D=D_G\) for the division closure of \(\mathbb CG\) in \(U\).
For \(k\ge1\) put \(M'=M_k(M)\), \(U'=M_k(U)\), \(D'=M_k(D)\).
Use the normalized matrix trace for the Hilbert space \(L^2(M')\).
Call a matrix rational if it is in \(D'\).
For \(X\in M'\) consider
\[
  u=a^{-1}b=c d^{-1},\qquad [\rho(X),W]=aP_1 c-bP_1 d,                 \tag{1}
\]
where \(a,b,c,d\in M'\), \(a,d\) are units of \(U'\), right multiplication is denoted by \(\rho\), \(P_1\) projects onto \(1\), and \(W\) has finite complex rank and is bounded.
Write \(E_X\) for all attainable \(u\).

* For fixed \(X\), restricting to \(\operatorname{rank}_{\mathbb C} W\le1\) gives exactly
  \[
                 (A+B X)^{-1}(C+F X),\qquad A,B,C,F\in\mathbb C,
                              \quad A+B X\in (U')^\times .              \tag{2}
  \]
* For fixed rational \(X\), \(E_X\subseteq D'\) if and only if for each \(\lambda\in\mathbb C\) at which the kernels of powers of \(X-\lambda\) stabilize, their eventual orthogonal projection is rational.

For each fixed \(k\) the following three properties are equivalent.

1. For every rectangular group-ring matrix \(Y\) with \(k\) input columns, its orthogonal kernel projection is rational.
2. For every \(X\in M_k(\mathbb CG)\), (1) implies rationality of \(u\).
3. The implication in 2 holds for \(X=Y^*Y\) alone, with \(a=d\) positive, \(b=c=u\) a projection, and \(W=W^*\) of rank at most two.

For \(k=1\), property 2 is precisely the implication to \(D\) in [the marked equation](../tasks/Yin_T_A0003_v3.md#contract) with the witnesses spanning at most one complex dimension, over all finite markings.
For a fixed marking \(g_1,\ldots,g_m\) the attainable set with that restriction is
\[
                       \bigcup_{\alpha\in\mathbb C^m}
                                      E_{\sum_j\alpha_j g_j}.         \tag{3}
\]
Thus (3) uses exactly the scalar algebras described in C1537, including for nonselfadjoint combinations.
This implication for all markings is also equivalent to the implication with at most three vectors in [C137](Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors).

The full deletion question for this \(G\) has an affirmative answer if and only if the three equivalent properties hold at every size.
Equivalently, one can keep \(k=1\) and test just (1) for all **positive rational contractions** \(X\) with the restrictions on \(a,b,c,d,u,W\) in 3.
Here rationality of the multiplier permits divisions in the affiliated ring.
These equivalences leave open whether the implications always hold for torsion-free groups.

## Argument

### Rank one

Use the tensor identification of [C1537](Yin_C_A1537_v1.md#passage-to-hilbert-space).
After multiplying the first factors on the left by \(a^{-1}\) and the second on the right by \(d^{-1}\), a rank at most one solution gives
\[
        1\otimes u-u\otimes1=vX\otimes w-v\otimes Xw
                          \quad\text{over }\mathbb C .                 \tag{4}
\]
Zero and scalar outputs satisfy (2).
For nonscalar \(u\) the left tensor has rank two and its first factors span exactly \(\mathbb C1+\mathbb C u\), as seen by slicing the second factor.
Hence \(v,vX\) span that same space.
Write \(1=v(A+B X)\), \(u=v(C+F X)\).
In a finite affiliated ring a left inverse implies invertibility, by full rank and polar decomposition, giving (2).
Conversely take \(v=w=(A+B X)^{-1}\).
Then the right side of (4) multiplied by \(BC-AF\) equals its left side for the output (2).
Absorb that constant in one factor and clear denominators as in C1537.
The rank stays at most one.

### Rationality at a stabilized shift

The ring \(D\) is closed under the adjoint, since the generators are closed under it and inversion respects adjoints.
A matrix in \(D'\) invertible in \(U'\) has inverse in \(D'\) by [scalar Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
In particular (2) is rational for rational \(X\).

Fix a stabilization time \(s\) for \(Z=X-\lambda\).
Put \(T=Z^s\), and let \(p,f\) be the orthogonal projections onto the kernel and closed range of \(T\), respectively.
Let \(e\) project algebraically onto \(T U'\) along its complementary kernel as in C1537.
It commutes with \(Z\), and \(e=Z D_\lambda\).

Suppose \(E_X\subseteq D'\).
By C1537 the element \(D_\lambda\) belongs to \(E_X\), so for rational \(X\) the idempotent \(q=1-e\) is rational.
Its range projection is \(p\).
We have \(pq=q,\ qp=p\), giving
\[
             p=q(q+q^*-1)^{-1}
\]
by \(p(q+q^*-1)=q\) and \((q+q^*-1)^2=1+(q-q^*)^*(q-q^*)\).
This gives rationality of \(p\).

Conversely suppose \(p\) is rational and \(X\) is rational.
Then
\[
           f=T(T^*T+p)^{-1}T^*,\qquad e=f(p+f)^{-1}
\]
are rational.
The first equality follows by polar decomposition and orthogonality of the kernel and its complement.
For the second, \(p+f\) has trivial kernel since the right modules generated by \(p,f\) sum to \(U'\), and \(e(p+f)=f\).
Finally \(Ze+1-e\) is an affiliated unit by the splitting, so
\[
                     D_\lambda=e(Ze+1-e)^{-1}
\]
is rational.
Applying this implication at every stabilized shift and using (1) of C1537 proves \(E_X\subseteq D'\).

### The rank two witness

Property 1 gives the stabilized kernel projections required for property 2 by applying it to \((X-\lambda)^s\).
Property 2 implies 3 by restriction.
For the converse take \(X=Y^*Y\), \(p=p_{\ker Y}\), \(h=1-p\) and put
\[
         a=d=X+p,\qquad b=c=u=p,\qquad W=hP_1p+pP_1h .
\]
Then \(a\) is positive and injective, \(ap=pa=p\), and \(W\) is selfadjoint of rank at most two.
The commutator corresponds to
\[
       hX\otimes p-h\otimes Xp+pX\otimes h-p\otimes Xh
           =X\otimes p-p\otimes X
           =a\otimes c-b\otimes d .
\]
Thus 3 gives property 1, including the zero and full kernel cases.
The same construction works for the kernel projection of any bounded positive \(X\) in \(M'\).

For the marked equation \(W_j=\alpha_j W\) yields precisely the commutator in (3) by complex linearity, and the same assignments give the reverse implication.
Over all markings one may include the finite support of any group-ring scalar, omitting the identity whose commutator vanishes.
The assertions about three vectors and all sizes now follow from [C137](Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors).

Finally, by [C131](Yin_C_A0131_v1.md#which-rationality-is-detected) full deletion is equivalent to rationality of the kernel projections of all \(x\in D\).
Given this condition, the stabilized shift criterion at \(k=1\) works for every bounded rational \(X\), hence for the indicated contractions.
Conversely take
\[
                    X=1-(1+x^*x)^{-1}\in M\cap D .
\]
It is a positive contraction with kernel that of \(x\).
The rank two construction therefore gives the required projection in \(D\) from the restricted test.

## Current assessment

[Selected decision](#decision-reviewed-rank-two-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:46 |
| status | open |
| reason | The quantifiers over markings and matrix sizes and the two rank thresholds await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank one classification, rationality at stabilized shifts, equivalent rank two tests for scalar and matrix kernel projections, and a single multiplier formulation of complete deletion. |
| argument | [Argument](#argument) | Use slices of a rank two tensor, express both splitting projections rationally from each other, and construct a selfadjoint commutator witness on the two complementary support vectors. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Full deletion and rationality of all kernel projections of elements of the division closure. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Matrix inversion over the division closure by Gram elimination. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | The three vector equivalence and the equivalence at all sizes with full deletion. |
| support | [C189](Yin_C_A0189_v1.md#decision-low-witness-ranks) | Comparison with the total rank restriction on marked generators. |
| dependency | [C1537](Yin_C_A1537_v1.md#decision-reviewed-drazin-equalizer) | The Drazin generators, splitting at stabilized shifts, tensor correspondence and cleared finite-rank witnesses. |

### Decision reviewed-rank-two-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:49 |
| status | proved |
| reason | I accept the rank one formula and rank two equivalences after checking the scalar coefficient sign, both projection formulas, the Gram argument on affiliated matrices and the distinct roles of fixed size, all markings and rational multipliers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank one classification, rationality at stabilized shifts, equivalent rank two tests for scalar and matrix kernel projections, and a single multiplier formulation of complete deletion. |
| argument | [Argument](#argument) | Use slices of a rank two tensor, express both splitting projections rationally from each other, and construct a selfadjoint commutator witness on the two complementary support vectors. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Full deletion and rationality of all kernel projections of elements of the division closure. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Matrix inversion over the division closure by Gram elimination. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | The three vector equivalence and the equivalence at all sizes with full deletion. |
| support | [C189](Yin_C_A0189_v1.md#decision-low-witness-ranks) | Comparison with the total rank restriction on marked generators. |
| dependency | [C1537](Yin_C_A1537_v1.md#decision-reviewed-drazin-equalizer) | The Drazin generators, splitting at stabilized shifts, tensor correspondence and cleared finite-rank witnesses. |
| review | [R1497](../audits/reviews/Yin_R_A1497_v1.md#finding) | Independent inspection of both rank bounds, all rationality equivalences and the cited interfaces, including invertible matrices of unbounded affiliated operators. |
