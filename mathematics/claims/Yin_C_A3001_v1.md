---
author: Yin
---

# Separating a tracial fourth moment polynomial with two copies of a projection list

On 2 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I sought an obstruction to the single-position test left open by [C3000](Yin_C_A3000_v1.md#simultaneous-tests).
A scalar fourth moment detects when the product of two self-adjoint linear combinations vanishes.
The list below uses these zero products to force a multiplication table even when most of the trace comes from summands with just one nonzero entry.

## Statement

### Projections from a finite presentation

Let \(V=\langle a,b\mid R_1,\ldots,R_h\rangle\) be the [torsion-free group of C2964](Yin_C_A2964_v1.md#a-single-presentation).
In \(V\) take the finite set \(S\) of the identity \(e\), the generators and their inverses, and all prefixes of the relators.
Use every pair \(g,h\in S\) with \(gh\in S\).
In \(M_3(\mathbb Q V)\) write \(p_i=e_{ii}\) in matrix units and
\[
           H_{ij}(g)=e_{ij}g+e_{ji}g^{-1}\qquad(1\le i<j\le3).
\]
Form the following list \(\mathcal E\) of projections, using separate labels even in case of repetition.

* Include \(I,p_1,p_2,p_3\).
* For each \(i<j,\ g\in S\), include
  \[
      P^\pm_{ij}(g)=\frac{p_i+p_j\pm H_{ij}(g)}{2},\qquad
      L_{ij}(g)=\frac{4p_i+p_j+2H_{ij}(g)}5 .
  \]
* For each pair \(g,h\) as above include
  \[
       Q(g,h)=\frac{I+H_{12}(g)+H_{23}(h)+H_{13}(gh)}3 .
  \]

Every assignment of projections in a tracial matrix ultraproduct to this list which preserves the identity and all real linear relations must identify \(P^+_{12}(a)\) and \(P^+_{12}(e)\).

### Allowing other summands

For each \(P\in\mathcal E\) and \(i=1,2\) take two self-adjoint variables \(S_{P,i}, B_{P,i}\).
Consider a bounded tuple of these variables in a finite tracial direct sum with probability trace.
Assume the following.

1. On a distinguished summand of positive trace, with its own probability trace, the variables are
   \[
        S_{P,i}=\lambda J\otimes P,\qquad
        B_{P,i}=\lambda J\otimes(I-P),                               \tag{1}
   \]
   with a fixed \(\lambda>0\), \(J\) a self-adjoint unitary in a finite tracial algebra, and the product trace using the regular trace on \(M_3(\mathcal N(V))\) divided by three.
2. On each other summand at most one variable in the entire tuple is nonzero.

Write \(Z=(Z_1,\ldots,Z_R)\) for the resulting tuple in any fixed order.
The real homogeneous polynomial
\[
                       \mathcal Q_Z(t)=\tau\left(\left(\sum_i t_i Z_i\right)^4\right)
                                                                        \tag{2}
\]
cannot be the coefficientwise limit of the corresponding polynomials of ordinary self-adjoint matrices with a common operator norm bound.
In particular for each fixed norm bound there is a positive gap in the maximum absolute coefficient difference, independent of matrix size.
No assertion is made for arbitrary unbounded approximants.

## Argument

### Recovering the multiplication table

The pair projections are outer products of columns supported on two coordinates with entries \(g,\pm I\) or \(2g,I\), divided by their squared lengths.
For \(Q(g,h)\) use the column \((g,I,h^{-1})^{\mathsf T}\), of squared length three.
All descriptions use \(g^*=g^{-1}\).

In the proposed assignment keep the notation \(p_i\) for the images.
They are mutually orthogonal since they are projections summing to the identity.
Indeed compressing the sum to any one of them gives a zero sum of the remaining positive compressions.
For each pair \(i,j\) and \(g\) use \(H\) for the image of \(H_{ij}(g)\) defined by the difference of the two assigned projections \(P^\pm_{ij}(g)\).
Their sum is \(p_i+p_j\), so they are supported on \(p_i+p_j\) by positivity.
They are orthogonal by the preceding calculation in that corner.
Therefore \(H^*=H\), \(H^2=p_i+p_j\), and \(H\) is supported on that sum.
The linear relation defining \(L_{ij}(g)\) and the projection equation give
\[
                (4p_i+p_j+2H)^2=5(4p_i+p_j+2H).
\]
Expanding, the terms without a linear occurrence of \(H\) give \(20p_i+5p_j\) on both sides.
Hence
\[
          8(p_i H+Hp_i)+2(p_j H+Hp_j)=10H.
\]
Since the two parenthesized sums add to \(2H\), the first equals \(H\).
This gives zero on both diagonal corners.
Thus, writing \(u_{ij}(g)=p_i H p_j\),
\[
        H=u_{ij}(g)+u_{ij}(g)^*,\qquad
   u_{ij}(g)u_{ij}(g)^*=p_i,\qquad u_{ij}(g)^*u_{ij}(g)=p_j .
\]
In the projection equation for \(Q(g,h)\) the corner from \(p_3\) to \(p_1\) gives
\[
                2u_{13}(gh)+u_{12}(g)u_{23}(h)=3u_{13}(gh).
\]
Consequently \(u_{12}(g)u_{23}(h)=u_{13}(gh)\).

Write \(v_{ij}=u_{ij}(e)\), so \(v_{12}v_{23}=v_{13}\).
The products by \(e\) give
\[
           u_{13}(g)=u_{12}(g)v_{23}=v_{12}u_{23}(g).
\]
In the \(p_1\)-corner the unitaries \(W_g=u_{12}(g)v_{12}^*=u_{13}(g)v_{13}^*\) satisfy
\[
 W_e=p_1,\qquad W_gW_h=u_{12}(g)u_{23}(h)v_{13}^*=W_{gh}
\]
for the prescribed pairs.
This argument also gives equality of the desired projections immediately if \(p_1=0\), since then all \(p_i=0\).
Extend the unitaries by the identity off \(p_1\).
The inverse pairs and prefix relations give a representation of \(V\), as in [C2964's table argument](Yin_C_A2964_v1.md#a-table-instead-of-relators).
Every such representation in a tracial matrix ultraproduct is trivial by C2964.
In particular \(u_{12}(a)=v_{12}\), which forces the claimed equality of projections.

### What scalar fourth moments detect

For self-adjoint \(A,B\), the coefficient of \(z^2 w^2\) in the trace of \((zA+wB)^4\) is
\[
             4\tau(A^2B^2)+2\tau(ABAB).
\]
Here \(\tau(A^2B^2)=\|AB\|_2^2\) and \(|\tau(ABAB)|\le\|AB\|_2^2\) by traciality and Cauchy–Schwarz.
With faithful trace this coefficient vanishes exactly when \(AB=0\).
The same test applies to any two real linear combinations of the variables by substitution in (2).

Suppose ordinary tuples with a fixed norm bound approach (2).
Take their tracial matrix ultraproduct along a free ultrafilter on the sequence.
For this use I accept the tracial construction in [Anantharaman and Popa, Proposition 5.4.1, pp. 75–76](../literature/pdf/AP18.pdf#page=81).
I checked the bounded sequence quotient, the trace and the unit ball completeness argument against the [existing inspection](../audits/literature/AP18/readme.md#tracial-ultraproducts).
The quotient by sequences vanishing in trace \(L^2\) along the ultrafilter is a von Neumann algebra with faithful trace given by the ultralimit.
No conclusion on factoriality is needed.
The resulting self-adjoint elements have exactly the prescribed fourth polynomial.
For products of two real linear combinations the model preserves vanishing and preserves positivity of the squared trace \(L^2\)-norm.
Both nonzero products used below have positive squared norm on the distinguished summand.
Every zero and every nonzero product of two real linear combinations is preserved by the preceding test.

### A common corner for the two copies

For a label \(r=(P,i)\) put \(T_r=S_{P,i}+B_{P,i}\).
There are at least three labels since the list has at least four entries.
For distinct labels \(r,t,v\) we have
\[
                    T_r(T_t-T_v)=0,\qquad
                    S_{P,i} B_{P,i}=0 .                              \tag{3}
\]
Indeed on the distinguished summand the \(T\)'s agree and the factors in the second product use complementary projections.
On the other summands disjoint variables have zero product.
Thus (3) holds in the ultraproduct.

All \(T_r T_t\) with \(r\ne t\) equal one self-adjoint operator \(Z_*\).
For fixed first label the product is independent of the second, and taking adjoints gives the same assertion with the roles interchanged.
Using a third distinct label therefore gives \(T_rT_t=T_rT_v=T_tT_v=T_tT_r\).
These equalities connect all ordered distinct pairs.
This product is nonzero by (1) on the distinguished summand and the fourth moment test.

Let \(p\) be the support of \(Z_*\), and \(e_r\) the support of \(T_r\).
The \(T_r\) commute, so \(e_r e_t=p\) whenever \(r\ne t\), by spectral calculus.
They agree on \(p\) by (3), since \(p\le e_r\) for any third label \(r\).
Denote the common restriction by \(T\), which is injective on \(p\).
For a fixed \(P\), the two \(S_{P,i}\) have the same restriction **as maps on** \(p\).
Indeed \((S_{P,i}-S_{P,j})T_r=0\) holds when \(r\) is distinct from both labels, by (1) and the other summands.
The closure of the range of \(T_r\) contains the range of \(p\).

By the second identity of (3) and its adjoint, \(S_{P,i}\) commutes with \(T_{(P,i)}\) and is supported on \(e_{(P,i)}\).
For the support assertion, \(T_{(P,i)}^2=S_{P,i}^2+B_{P,i}^2\), so its kernel is contained in the kernel of \(S_{P,i}\).
The common image of \(p\) under the two \(S_{P,i}\) is therefore contained in the range of \(e_{(P,1)}e_{(P,2)}=p\).
By self-adjointness \(p\) reduces each \(S_{P,i}\).
Let \(S_P\) denote their common restriction in this corner.
We get
\[
                        S_P^2=T S_P=S_P T .
\]
Thus for \(q_P\) the support projection of \(S_P\) in the corner we have \(S_P=T q_P\), since \(S_P-T\) vanishes on the range of \(S_P\) and hence on its closure.

Every real relation \(\sum c_P P=0\) yields \((\sum c_P S_{P,1})T_{(I,2)}=0\) in the modeled tuple.
Again the product is zero on the distinguished summand and involves disjoint labels elsewhere.
On \(p\) this gives \(T(\sum c_P q_P)T=0\).
The injectivity and dense range of \(T\) on \(p\) give the relation for the \(q_P\).
Also \(B_{I,1}T_{(I,2)}=0\), so \(q_I=p\).

Finally write \(P=P^+_{12}(a)\), \(P'=P^+_{12}(e)\).
The test for
\[
                      (S_{P,1}-S_{P',1})T_{(I,2)}
\]
gives a nonzero product, since on the distinguished summand it is \(\lambda^2 I\otimes(P-P')\) and \(a\ne e\).
It is supported in the corner in the model.
In fact for each of the two terms we can insert \(e_{(P,1)}e_{(I,2)}=p\) or \(e_{(P',1)}e_{(I,2)}=p\) between its factors, and both factors reduce \(p\).
Thus \(q_P\ne q_{P'}\).
The multiplication table argument in the \(p\)-corner extends its unitaries by the identity on the complement of the first vertex in the whole ultraproduct.
It therefore forces equality of these two projections also for this corner, a contradiction.

If the claimed coefficient gap at a fixed norm bound were zero, a sequence with errors tending to zero would have supplied exactly the prohibited ultraproduct.
The proof uses only coefficients of degree four and their restrictions to planes.

## Current assessment

[Selected decision](#decision-reviewed-fourth-table)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:00 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rational projections recording a multiplication table and a fourth moment gap for bounded ordinary tuples, even with arbitrary summands containing at most one nonzero entry. |
| argument | [Argument](#argument) | Use three vertices to encode products, test vanishing by a fourth coefficient, then recover projections on the common support of products of distinct sums of complementary variables. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Finite group presentation with both generators nonidentity and no nontrivial representation in a tracial matrix ultraproduct. |
| dependency | [AP18, Proposition 5.4.1](../literature/pdf/AP18.pdf#page=81) | The tracial quotient of bounded matrix sequences is a von Neumann algebra with faithful trace given by the ultralimit. |
| support | [C3000](Yin_C_A3000_v1.md#decision-reviewed-three-translates) | Motivation for testing one tensor position with a longer list. |

### Decision reviewed-fourth-table

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:06 |
| status | proved |
| reason | The three vertices enforce the relator prefixes. The two copies agree as maps on the common corner, so its support reduces the variables. I made explicit that each required nonzero product has positive squared norm already on the summand of positive trace. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rational projections recording a multiplication table and a fourth moment gap for bounded ordinary tuples, even with arbitrary summands containing at most one nonzero entry. |
| argument | [Argument](#argument) | Use three vertices to encode products, test vanishing by a fourth coefficient, then recover projections on the common support of products of distinct sums of complementary variables. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Finite group presentation with both generators nonidentity and no nontrivial representation in a tracial matrix ultraproduct. |
| dependency | [AP18, Proposition 5.4.1](../literature/pdf/AP18.pdf#page=81) | The tracial quotient of bounded matrix sequences is a von Neumann algebra with faithful trace given by the ultralimit. |
| support | [C3000](Yin_C_A3000_v1.md#decision-reviewed-three-translates) | Motivation for testing one tensor position with a longer list. |
| review | [R2994](../audits/reviews/Yin_R_A2994_v1.md#finding) | Independent check of all identities, the common corner, the exact tracial ultraproduct input and the uniform gap at each norm bound. |
