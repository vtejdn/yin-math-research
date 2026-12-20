---
author: Yin
---

# The field of a regular representation from finite lists of vectors

A test on a finite list in \(\ell^2(G)\) uses only linear relations, equality under translation and proportionality of two vectors.
It recovers the algebraic closure of the minimal rank field.
In one direction, even individual solutions of a pencil can be approximated.
In the other direction, a single coordinate of one solution suffices to witness failure with a positive distance.

## Statement

### A vector test

Let \(G\) be any discrete group with any generating set \(S\).
Use \(H=\ell^2(G)=L^2(M)\), \(M=\mathcal N(G)\) with group trace \(\tau\).
Use left translation.
Let \(k\subseteq\mathbb C\) be algebraically closed and stable under conjugation.
Write \(F(G)\) for the field of [C1025](Yin_C_A1025_v1.md#statement) and \(R_k(G)\) for the actual star-regular closure of \(kG\) in \(L^0(M)\).

The following are equivalent.

1. \(F(G)\subseteq k\).
2. For every finite list \(u_1,\ldots,u_l\in H\) and every \(\epsilon>0\) there is a list \(u'_1,\ldots,u'_l\in H\) with \(\|u_i-u'_i\|_2<\epsilon\) and the following properties.
   - Every linear relation on the list over \(k\) still holds with the same coefficients.
   - Every equality \(s u_i=u_j\), \(s\in S\), still holds.
   - Every pair dependent over \(\mathbb C\) becomes dependent over \(k\).
3. For every affine pencil \(A(z)\) in finitely many complex scalar parameters with matrix coefficients over \(kG\), every \(x\) and every \(\xi\in\ker A(x)\), there are \(x_n\in k^s\) tending to \(x\in\mathbb C^s\) and \(\xi_n\in\ker A(x_n)\) tending to \(\xi\) in Hilbert norm.
   Here \(s\) denotes the number of parameters.

In 2 one can in fact choose the vectors in \(M\cap R_k(G)\) with every sublist of unchanged complex dimension and all the complex linear dependencies of the new list spanned by dependencies over \(k\).
In 3 polynomial matrices are allowed.
The same sequence of parameters works for any prescribed finite collection of matrices at \(x\), with simultaneous approximation of finite lists of kernel vectors by vectors with entries in \(M\cap R_k(G)\).
Every polynomial over \(k\) vanishing at \(x\) may be required to vanish at each \(x_n\).

If 1 fails, a pencil in 3 can be chosen with a kernel vector whose **one specified coordinate** stays at a positive distance from that coordinate of every kernel vector at every \(k\)-point in some neighborhood of \(x\).
Thus the smallest such \(k\) is the relative algebraic closure in \(\mathbb C\) of the real field \(F(G)\).

## Argument

### Approaching a scalar tuple inside its locus

Write \(V_x\) for the common zero set of the polynomials over \(k\) vanishing at \(x\).
We explain the ordinary metric approximation needed in addition to the Zariski specialization in [C1024](Yin_C_A1024_v1.md#constant-and-varying-coefficients).
Choose a maximal algebraically independent subtuple \(t\) of \(x\) over \(k\).
Adjoin the other coordinates \(b_1,\dots,b_h\) successively to \(k(t)\), using at each step their monic minimal polynomial with coefficients expressed in the preceding coordinates.
One may use polynomial expressions in the earlier \(b_i\) with coefficients rational in \(t\), by the successive power bases.
The relations defining \(V_x\) have a finite generating list by [Noetherianity](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras).
Reduce those generators successively, starting with the last \(b_h\), by the monic equations.
All remainders vanish by the power bases and independence of \(t\).
Only finitely many nonzero denominators in \(t\) occur, all nonzero at the original point.

Approximate \(t\) by tuples in \(k\) avoiding these denominators, possible since \(k\) contains the Gaussian rationals.
At each successive step choose a root tending to \(b_i\).
Indeed the monic polynomial evaluated at \(b_i\) tends to zero, so at least one of the finitely many distances to its roots tends to zero when the closest root is used.
The roots belong to \(k\).
This gives \(x_n\in V_x\cap k^s\) tending to \(x\), also when \(t\) is empty.

### All the kernels at once

Assume 1.
For any polynomial matrix \(A\) over \(kG\), [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) gives
\[
                        r(A(x_n))\le r(A(x))
\]
since the sublevel at the right side is defined over \(k\) and contains \(x\).
Here \(r\) is the canonical rank with summed traces.
Let \(P_n,P\) denote the two kernel projections.
Then \({\rm t}(P_n)\ge{\rm t}(P)\) with \({\rm t}\) the summed trace, and \(\|A(x)P_n\|\to0\) by norm convergence of the polynomial matrices.
For \(a>0\), use \(Q_a=1_{[a,\infty)}(|A(x)|)\).
We have
\[
             \|Q_a P_n\|_2^2\le a^{-2}\|A(x)P_n\|_2^2\longrightarrow0 .
\]
The remaining projection \(I-P-Q_a\) has trace tending to zero as \(a\downarrow0\).
Thus \({\rm t}((I-P)P_n)\to0\) and
\[
         \|P_n-P\|_2^2={\rm t}(P)-{\rm t}(P_n)+2{\rm t}((I-P)P_n)\to0
\]
by nonnegativity and the trace inequality.
This gives strong convergence on Hilbert columns, first on bounded columns by the \(L^2\) bound, then by density and contractivity.
The projections \(P_n\) have entries in \(M\cap R_k(G)\) by [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Applying \(P_n\) to \(kG\)-columns converging to \(\xi\) gives the asserted approximants, since \(kG\) is dense in \(H\).
This proves the strengthened 3.

### Realizing a finite list

Choose a basis \(b\) from the list \(u\) for its complex span, as a column of vectors, and write \(u=C b\).
For an all-zero list take zero approximants.
Use the entries of \(C\) as parameters.
Impose on the unknown column \(b\) all the equations \(s(Cb)_i=(Cb)_j\) in 2.
Only finitely many are needed even with infinitely many generators.
Indeed the stabilizer in \(G\) of a nonzero vector in \(H\) is finite, since its translates of a site with nonzero coefficient all have that coefficient.
For fixed \(i,j\) and nonzero \(u_i\), the possible translating elements form a coset of this stabilizer if any exist.
Zero vectors have zero coefficient rows, which stay zero on the scalar locus.

Apply the preceding construction with \(x=C\) and this pencil, using a zero equation if needed.
All relations over \(k\) on the list are relations on the rows of \(C\), so persist on its locus.
Every vanishing minor still vanishes and nonvanishing minors stay nonzero eventually.
The approximating basis stays independent by norm convergence and the Gram determinant.
Thus every sublist has unchanged dimension.
The new coefficient matrix is over \(k\), so elimination gives all its dependencies over \(k\) after scalar extension.
This proves the strengthened 2.

### Proportionality forces shared coefficients

Assume just 2.
If \(G\) is trivial, 1 holds since ordinary matrix rank is tested by minors over the ground field, using minimality in C1025.
Otherwise \(\dim_{\mathbb C}H\ge2\).
For a pencil \(A(z)=A_0+\sum_{a=1}^s z_a A_a\) and \(\xi\in\ker A(x)\), take a list containing the entries \(\xi_j\), the vectors \(x_a\xi_j\), and all intermediate translates needed to express the equations by \(k\)-linear relations.
An inverse translation is an equality with the forward mark in reverse order.
For every nonzero \(\xi_j\) use the same auxiliary vector \(h\) independent of that entry, possible by avoiding a finite union of lines over an infinite field.
Include \(h,x_a h,\xi_j+h,x_a(\xi_j+h)\) for the needed indices.
The zero column requires no construction.

Use 2 with errors tending to zero.
Independence of \(h'\) and each indicated \(\xi'_j\) persists eventually.
Since \(h'\ne0\), the vector approximating \(x_a h\) equals \(x_{n,a}h'\) for some \(x_{n,a}\in k\), and convergence forces \(x_{n,a}\to x_a\).
The three proportionalities involving \(h,\xi_j,\xi_j+h\) and the retained addition relations force the same multiplier on \(\xi'_j\), by independence.
Zeros stay zero by the first condition.
The translated equations and the \(k\)-linear relations now give \(A(x_n)\xi'=0\).
Thus 2 implies 3 without assuming the stronger basis or boundedness conclusions.

### One coordinate separated from all nearby solutions

Suppose \(F(G)\not\subseteq k\).
Among polynomial matrices \(X\) over \(kG\) having some rank sublevel not defined over \(k\), choose one of smallest column number.
Such a matrix exists by minimality in C1025, and the column number is positive.
Fix such a sublevel \(V=\{y:r(X(y))\le b\}\), Zariski closed by [C1022](Yin_C_A1022_v1.md#polynomial-sublevels).
The Zariski closure of \(V\cap k^s\) is defined over \(k\).
Indeed in each bounded degree the vanishing conditions are linear equations with entries in \(k\) and are spanned as equations by finitely many of them.
Thus some \(x\in V\) lies outside that closure.
Choose an ordinary open neighborhood of \(x\) missing the closure.
All \(k\)-points \(y\) there have
\[
                      r(X(y))\ge r(X(x))+\delta
\]
for a fixed \(\delta>0\).
In fact the descending closed sets at levels \(b+1/n\) stabilize by Noetherianity and their intersection is \(V\).

Delete the first column to give \(Y\).
Its sublevel at \(r(Y(x))\) is defined over \(k\) by minimality, including the empty matrix case, so
\(r(Y(y))\le r(Y(x))\) for all \(y\in V_x\).
Let \(p_y\) be the range projection onto the **closure** of the first coordinates of \(\ker X(y)\) in \(H\).
The map to this coordinate on the kernel has kernel exactly the copy of \(\ker Y(y)\).
Polar decomposition, comparing its initial and final projections, gives
\[
        \tau(p_y)=1-r(X(y))+r(Y(y)).
\]
In particular \(\tau(p_y)\le\tau(p_x)-\delta\) for nearby \(k\)-points in \(V_x\).
Such points exist by the scalar approximation above, so \(\tau(p_x)\ge\delta\).

View \(p_x\) itself as a vector in \(H\).
Choose \(\xi\in\ker X(x)\) with \(\|\xi_1-p_x\|_2<\sqrt{\delta}/3\).
For any nearby \(k\)-point in \(V_x\),
\[
      \operatorname{dist}(p_x,p_y H)^2
            =\|(I-p_y)p_x\|_2^2
            =\tau(p_x)-\tau(p_y p_x)\ge\delta .
\]
Append to \(X(z)\xi=0\) the equations \(f(z)\xi_1=0\) for a finite set of defining polynomials over \(k\) for \(V_x\).
At points outside \(V_x\) the first coordinate must now vanish and has the same distance bound from \(p_x\).
Thus every solution at a nearby \(k\)-point differs from the chosen first coordinate by at least \(2\sqrt\delta/3\).
Convert the enlarged polynomial system to a pencil by assigning successive auxiliary variables \(w=z_i v\) for the scalar multiplications in each monomial.
Every original solution extends by those assignments and every new solution restricts to an original one.
The first coordinate and its gap remain unchanged, contradicting 3.
This proves the equivalences and the last assertion, since \(F(G)\subseteq\mathbb R\) makes its algebraic closure in \(\mathbb C\) stable under conjugation.

## Current assessment

[Selected decision](#decision-reviewed-vector-incidence)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T23:00 |
| status | open |
| reason | Check the incidence test for shared parameters and the uniform one-coordinate gap when the rank field is not contained in the prescribed field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three equivalences and strengthenings, all discrete groups, exact preservation of relations, simultaneous bounded approximants in the actual closure and a separated coordinate. |
| argument | [Argument](#argument) | Specialization of finite systems, convergence of kernel projections, shared multipliers by linear dependence and a minimal column argument with closed projected ranges. |
| dependency | [C1025](Yin_C_A1025_v1.md#statement) | Simultaneous minimal field of the sublevels, its reality and the upper bound over any coefficient field. |
| dependency | [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) | Closed rank sublevels for polynomial matrices. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Matrix relative inverses and kernel projections in the actual closure. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity of a polynomial ring in finitely many variables over a field. |
| support | [C1024](Yin_C_A1024_v1.md#constant-and-varying-coefficients) | Comparison with simultaneous scalar rank specialization. |

### Decision reviewed-vector-incidence

| Field | Value |
| --- | --- |
| date | 2026-12-20T23:03 |
| status | proved |
| reason | The common multiplier is forced by two independent vectors and their sum. Minimality of the column number controls the deleted matrix and gives a uniform gap on the remaining coordinate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three equivalences and strengthenings, all discrete groups, exact preservation of relations, simultaneous bounded approximants in the actual closure and a separated coordinate. |
| argument | [Argument](#argument) | Specialization of finite systems, convergence of kernel projections, shared multipliers by linear dependence and a minimal column argument with closed projected ranges. |
| dependency | [C1025](Yin_C_A1025_v1.md#statement) | Simultaneous minimal field of the sublevels, its reality and the upper bound over any coefficient field. |
| dependency | [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) | Closed rank sublevels for polynomial matrices. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Matrix relative inverses and kernel projections in the actual closure. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity of a polynomial ring in finitely many variables over a field. |
| support | [C1024](Yin_C_A1024_v1.md#constant-and-varying-coefficients) | Comparison with simultaneous scalar rank specialization. |
| review | [R1014](../audits/reviews/Yin_R_A1014_v1.md#finding) | All equivalences, both strengthenings, the uniform single-coordinate obstruction and every cited input at its use. |
