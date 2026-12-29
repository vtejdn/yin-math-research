---
author: Yin
---

# Scaling with vanishing regular values at the exclusive cyclic poles

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The nested case in [C2271](Yin_C_A2271_v1.md#statement) leaves open two overlapping pole sets with a pole exclusive to each.
Here a condition on the coefficients supported on the cyclic subgroup itself suffices for exclusion.
The other coefficients can be arbitrary.
In the recurrence the only contribution that may survive one diagonal step passes between the two exclusive sets.
Two steps always give a contracting scalar factor.

## Statement

Let \(G\) be a countable discrete group with a malnormal infinite cyclic subgroup \(H=\langle g\rangle\), meaning \(H\cap xHx^{-1}=\{1\}\) for \(x\notin H\).
Let \(R=\mathbb C G\) act by left regular convolution and let \(U\) be the algebra of operators affiliated to the group von Neumann algebra.
Suppose
\[
                            P=a^{-1}b,\qquad Q=a^{-1}d
\]
are units in \(U\), with \(b,d\in R\) and \(a=a(g)\) a monic polynomial whose roots are roots of unity.
At each root \(\xi\) of multiplicity \(e\), require for each numerator that it either lie outside \((g-\xi)R\) or belong to \((g-\xi)^e R\).
At least one must lie outside \((g-\xi)R\).
Thus the maximum orders over cosets \(Hy\) agree at each shared pole.
Factor \(a=u v w\) into pairwise coprime monic polynomials on the poles exclusive to \(P\), shared by both, and exclusive to \(Q\), respectively.
Let \(b_H,d_H\) denote the parts supported on \(H\), regarded as Laurent polynomials in \(g\).

Suppose
\[
                       w^2\mid b_H,\qquad u^2\mid d_H .             \tag{1}
\]
For simple roots this just requires the regular value of \(b_H/a\) at each pole exclusive to \(Q\) and that of \(d_H/a\) at each pole exclusive to \(P\) to be zero.
In particular (1) holds if neither numerator uses a label on \(H\).

For every nonzero algebraic \(\lambda\) whose conjugates all have modulus greater than one or all have modulus less than one,
\[
                               PQ\ne\lambda QP .                    \tag{2}
\]
This covers \(1/64\).
For a squarefree common denominator with intersecting, nonnested actual pole sets, a scaling example at this multiplier must therefore have a nonzero regular value at some exclusive pole.
The test does not decide that case or the general determinant bounds.

## Argument

### Both sides of the common denominator

Assume \(PQ=\lambda QP\).
Interchange \(P,Q\) if necessary to put all conjugate moduli above one.
The hypotheses are symmetric under this exchange.

As in [C2262](Yin_C_A2262_v1.md#two-congruences-from-the-product), whenever both numerators have \(g-\xi\) as a right factor at a root of \(a\), divide them on the right and divide the common denominator by the same factor.
This conjugates both fractions by \(g-\xi\).
Full poles persist at the surviving multiplicities by the right ideal test there.
For a missing pole the argument in [C2271](Yin_C_A2271_v1.md#congruences-and-the-regular-part) applies to either numerator.
Indeed on the right module \(R/(g-\eta)^l R\) at a root of multiplicity \(l\), right \(g-\xi\) acts injectively off the coset \(H\) by malnormality and finite support on the infinite orbits.
On \(H\) one loses at most one order if \(\xi=\eta\), and none otherwise.
The Laurent polynomials on \(H\) divide by the same factor, so (1) persists for the shortened \(u,w\).
Repeat until at every surviving root some numerator has no such right factor.
Keep the notation for the reduced data.
If \(u\) or \(w\) is constant, C2271 already gives the contradiction, including the ordinary case treated there.

Write \(b=\sum_x x b_x=\sum_y b^y y\) with coefficients in \(\mathbb C H\) for representatives of \(G/H,H\backslash G\), respectively, and similarly for \(d\).
By the separated equations and formal lift of [C2262 (3)](Yin_C_A2262_v1.md#two-congruences-from-the-product),
\[
                         b_x d^y=\lambda d_x b^y\pmod a              \tag{3}
\]
for all \(x,y\), and the scaling identity holds in any representation inverting \(a\).
At every primary factor of \(u\) all \(d^y\) vanish and some \(b^y\) is a unit.
It follows that all \(d_x\) vanish there too.
Similarly \(b_x\) vanishes modulo \(w\).
Consequently \(d\in uR\cap Ru\) and \(b\in wR\cap Rw\).
Off \(H\) the double cosets are free on the two exponents by malnormality.
There the two divisibilities imply divisibility by the product in the Laurent polynomials on two variables.
On \(H\) use (1).
Thus
\[
                       b=w B w,\qquad d=u C u,\qquad B,C\in R .     \tag{4}
\]

At the shared poles (3) and the preliminary cancellations give a polynomial \(t\) invertible modulo \(v\) with \(d^y=t b^y,\ d_x=\lambda^{-1}b_x t\) modulo \(v\), as in C2262 (4).
Choose polynomials \(f,k\) with \(f=t^{-1},\ k=t\) modulo \(v\), with \(w\mid f,\ u\mid k\).
For \(v=1\) take both zero.
Writing \(\widehat P=b a^{-1},\ \widehat Q=d a^{-1}\), we have
\[
                    uP=f uQ+L,\qquad
                    \widehat P w k=\lambda\widehat Q w+M,
                    \qquad L,M\in R .                               \tag{5}
\]
For the first identity \(u(b-fd)\) is left divisible by \(a\), using (4) and the congruence on the \(Hy\) side.
For the second, \((bk-\lambda d)w\) is right divisible by \(a\) by the other congruence and (4).
These are formal identities as well.

### Two diagonal steps

Use the integral bimodules \(M_j\) of [C2262](Yin_C_A2262_v1.md#an-integral-module-for-adjoining-a-cyclic-inverse), complexified, with brackets for evaluation of a left expression on the vector \(1\).
An ordinary last factor acts by right multiplication.
In formulas with a hat on the right, the multiplication is inside the brackets before evaluation.
For example \(W\widehat P\) for \(W=[T]\) denotes \([T b a^{-1}]\) with the indicated expression for \(T\).
We use identities such as (5) to remove such inverses before any passage to a quotient.

For \(n\ge1\) set \(z=\lambda^{-n}\) and write
\[
 \begin{split}
 W_j&=[Q^j P^j a^{-1}],\qquad W=W_{n-1},\qquad D=W_n,\\
 I&=[Q^{n-1}P^n a^{-1}],\qquad J=[Q^n P^{n-1}a^{-1}].
 \end{split}
\]
The two orders give
\[
 \begin{aligned}
 I&=\lambda z P W=W\widehat P,&
 J&=Q W=\lambda z W\widehat Q,\\
 D&=Q I=z P J=J\widehat P,&
 Q J&=\lambda z J\widehat Q .                                      \tag{6}
 \end{aligned}
\]
In particular \(a I=\lambda z b W,\ I a=W b,\ aD=z b J,\ D a=J b\).

In this calculation call a vector regular if it is \(E(z)W\) for a finite sum of fixed left and right group-ring multiplications with scalar coefficients rational in \(z\) and regular at zero, evaluated for all sufficiently large \(n\).
Write \(\mathcal E\) for such vectors and \(z\mathcal E\) when the expression has an additional factor \(z\).
These descriptions refer to exact equalities.
We will use the implication
\[
 \begin{split}
    V-\gamma z^2 f V k\in z\mathcal E,\quad
    v w V,\ V u v\in\mathcal E
       \qquad\Longrightarrow\qquad V\in z\mathcal E                 \tag{7}
 \end{split}
\]
for a fixed scalar \(\gamma\).
Indeed in the polynomial quotient by \(v(x)w(x),u(y)v(y)\), with \(x,y\) left and right \(g\), the inverse of \(1-\gamma z^2 f(x)k(y)\) is regular at zero by cofactors.
Its reduced representative equals \(1\) modulo \(z^2\).
Divide the residual polynomial by the two monic polynomials successively to lift the inverse identity.
The coefficients multiplying both moduli are divisible by \(z^2\) in the ring of regular functions.
This proves (7).

First put \(A=u I w,\ N=u J w\).
By (5) and (6),
\[
                 A=\lambda z f N+\lambda z L W w,\qquad
                 N=z A k-z u W M .
\]
Thus \(A-\lambda z^2 f A k\in z\mathcal E\).
The other inputs to (7) are \(a I w\) and \(u I a\), both regular by (6).
It follows that
\[
                              A,N\in z\mathcal E .                  \tag{8}
\]

Choose polynomials \(p,r\) with \(p=1\) modulo \(u\) and \(v w\mid p\), and \(r=1\) modulo \(w\) and \(u v\mid r\).
By (4) there are \(T,T'\in R\) with
\[
                   p Q=T u,\qquad \widehat P r=w T'.
\]
Thus \(I r=W w T'\) and \(p J=T u W\).
Since \(1-r\) is a multiple of \(w\) and \(1-p\) of \(u\), (8) gives
\[
                        u I,\ J w,\ z f u J\in\mathcal E .           \tag{9}
\]
For the last assertion use \(u I=\lambda z(f u J+L W)\).

Now take \(V=u D w\).
Equations (5) and (6) give
\[
 \begin{aligned}
 V&=z f u Q J w+z L J w\\
  &=z^2 f u(D w k-J M)+z L J w .
 \end{aligned}
\]
Hence \(V-z^2 f V k\in z\mathcal E\) by (9).
The other two inputs to (7) are \(a D w=z b J w\) and \(u D a=u J b=N B w\).
Consequently \(u D w\in z\mathcal E\).

Finally \(p D=T u I\) and \(D r=J w T'\).
Thus \(pD(1-r)\) and \((1-p)Dr\) belong to \(z\mathcal E\) by (8), and so does \((1-p)D(1-r)\) by the estimate for \(V\).
The remaining piece is \(p D r=T u W w T'\).
We have proved, with regular maps of the specified form,
\[
 \begin{aligned}
  W_n &=T u W_{n-1} w T'+z E_1(z) W_{n-1},\\
  u W_n w&=z E_2(z) W_{n-1},\\
  W_n&=z E_3(z) W_{n-2}.                                           \tag{10}
 \end{aligned}
\]
For the last identity substitute the second at \(n-1\) in the first, and use the first at \(n-1\) in the error term.
The preceding argument never required regular expressions for \(I,J\) themselves.

### Arithmetic on one quotient

The last recurrence of (10) puts all sufficiently late \(W_n\) into one fixed \(M_j\), since each \(M_j\) is a bimodule.
Take the least such \(j\), with \(M_{-1}=0\).
On \(M_j/M_{j-1}\) both group actions permute a basis, and the coordinate vectors of the images of \(W_n\) are nonzero infinitely often by minimality and the map to \(U\).
Indeed each original expression maps to a unit there.

Use the arithmetic estimates of [C2265](Yin_C_A2265_v1.md#bounds-for-the-next-quotient) in this single quotient.
We give details of the rates.
Take the field generated by all fixed scalar data over \(K=\mathbb Q(\lambda)\), a transcendence basis \(s\) and a power basis over \(K(s)\).
At each embedding of \(K\) take a small closed polydisk in the parameters with all branches of the power basis generator defined and distinct, avoiding the fixed scalar denominators and zeros of the constant terms of the denominators of the regular maps.
With no variables use the point case.
The identities specialize on coordinates by reduction in the power basis.
We need no specialization of injectivity in \(U\).

There is \(0<\alpha<1\) bounding all conjugate moduli of \(\lambda^{-1}\).
Throughout the chosen polydisks the maps \(E_3(z)\) are bounded in supremum norm on quotient coordinates by a common constant for all sufficiently late indices, by regularity and the permutation actions.
The two-step recurrence therefore gives a bound \(C^{n+1}\alpha^{n^2/4}\) for the specialized coordinates on every branch, enlarging \(C\) to handle both parities.

On the other hand, using the original expression for \(W_n\), the multiplication matrices for its coordinates have a common denominator \(\Delta(s)^{2n+1}\) for a fixed nonzero polynomial \(\Delta\) over the integers of \(K\).
The cleared entries are polynomials over these integers of degree \(O(n+1)\), uniformly in the coordinate.
Indeed \(a^{-1}\) is a fixed polynomial multiple of a fixed power of \((1-g^l)^{-1}\) for a common multiple \(l\) of the root orders.
The latter inverse acts integrally in C2262, and the \(2n+1\) occurrences of \(P,Q,a^{-1}\) use only a fixed finite set of scalar multipliers.
Here each occurrence counts once, irrespective of how many integral coordinate terms it produces.

The bounded Vandermonde change of basis on the polydisks, denominator clearing and Cauchy estimates followed by translation of centers cost at most an exponential in \(n\), as in C2265.
Every cleared polynomial coefficient thus has absolute value less than one at every embedding for all sufficiently large \(n\).
Its integer norm forces it to vanish.
This contradicts the choice of \(j\) and proves (2).

## Current assessment

[Selected decision](#decision-reviewed-vanishing-regular-values)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:57 |
| status | open |
| reason | Independent verification is pending for the double divisibility, the two diagonal steps and the arithmetic contradiction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scaling obstruction with vanishing regular parts through the specified orders at the exclusive poles. |
| argument | [Argument](#argument) | Reduction, paired congruences, regular maps in two diagonal steps and arithmetic on one quotient. |
| dependency | [C2262](Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Right cancellation, Laurent separation, formal lift and integral module with permutation actions. |
| dependency | [C2271](Yin_C_A2271_v1.md#decision-reviewed-nested-poles) | Preservation of missing poles under cancellation and exclusion for nested sets. |
| dependency | [C2265](Yin_C_A2265_v1.md#decision-reviewed-cyclic-shifts) | Arithmetic of coordinates of the original expressions, specialization and coefficient recovery. |

### Decision reviewed-vanishing-regular-values

| Field | Value |
| --- | --- |
| date | 2026-12-29T07:00 |
| status | proved |
| reason | The two-step contraction and the arithmetic contradiction were independently verified with the stated square divisibilities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scaling obstruction with vanishing regular parts through the specified orders at the exclusive poles. |
| argument | [Argument](#argument) | Reduction, paired congruences, regular maps in two diagonal steps and arithmetic on one quotient. |
| dependency | [C2262](Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Right cancellation, Laurent separation, formal lift and integral module with permutation actions. |
| dependency | [C2271](Yin_C_A2271_v1.md#decision-reviewed-nested-poles) | Preservation of missing poles under cancellation and exclusion for nested sets. |
| dependency | [C2265](Yin_C_A2265_v1.md#decision-reviewed-cyclic-shifts) | Arithmetic of coordinates of the original expressions, specialization and coefficient recovery. |
| review | [R2243](../audits/reviews/Yin_R_A2243_v1.md#finding) | The entire result, including arbitrary allowed multiplicities, cancellation, both steps and the single quotient. |
