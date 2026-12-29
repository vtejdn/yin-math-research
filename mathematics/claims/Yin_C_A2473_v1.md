---
author: Yin
---

# Finite lists at paired cyclic poles and a scaling obstruction

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For distinct conjugate cyclic subgroups [C2305](Yin_C_A2305_v1.md#statement) bounds the number of inverses used by all diagonal products.
The extra row at a paired pole can still be multiplied into the last inverse at every step.
Here a finite list of columns at those poles suffices to exclude scaling without any growth condition on cyclic exponents.
In particular the product must have a nonzero row at an unpaired pole.

## Statement

Take a countable discrete group \(G\) with \(H=\langle g\rangle\) malnormal infinite cyclic and \(h=xgx^{-1}\) for \(x\notin H\), with \(\langle g,h\rangle\) torsion-free.
As in [C2283](Yin_C_A2283_v1.md#statement), use \(R=\mathbb C G\) and units
\[
             P=a(g)^{-1}b,\qquad Q=c(h)^{-1}d,\qquad b,d\in R
\]
in the affiliated algebra of the left group von Neumann algebra, with nonzero polynomial denominators having simple roots, all roots of unity.
Suppose
\[
                  S=P Q=\lambda Q P,\qquad
           \lambda\ \text{algebraic},\qquad |\sigma(\lambda)|>1       \tag{1}
\]
at every embedding.
Interchange the members and use the reciprocal multiplier if the conjugate moduli are all below one, including for \(1/64\).

Remove unused poles as in C2283.
Use a common multiple \(l\) of the root orders and work in the formal ring adjoining the inverse of \(1-g^l\) to \(R\).
The ordinary cases are excluded and (1) lifts by C2283.
Use \(a,c\) also for their values at \(g,h\), and put \(A=a^{-1}, B=c^{-1}\).

At each phase \(\xi\), the arrays of principal parts on \(G/H,H\backslash G\) are written using \((g-\xi)^{-1}\) as in C2283 (2).
A paired phase has nonzero proportional rows for \(P,Q\) at \(H,xH\), respectively.
Let \(\Gamma\) contain all phases at which the array of \(S\) has any row outside \(H,xH\), and only paired phases.
In particular one can take all paired phases.
Use the data of [C2305 (3)–(5)](Yin_C_A2305_v1.md#three-inputs),
\[
 \begin{aligned}
 S&=uP+(v+F)Q+T=(u+L)P+vQ+T',\\
 C&=F B,\qquad L A=C K+T_0,\\
 P B&=A X+B v+C,\qquad \lambda Q A=B Y+A u+C K+T_0 .               \tag{2}
 \end{aligned}
\]
Here \(u=u(g),v=v(h)\) interpolate the two scalar row multipliers off \(\Gamma\), using zero for a missing pole and zero on \(\Gamma\).
Use the zero polynomial if all the respective values vanish.
All \(F,L,T,T',K,T_0,X,Y\) belong to \(R\).
The construction in C2305 uses the choice of a first vector for the array of \(S\) at each paired phase in \(\Gamma\).
It works unchanged when that vector is supported on the two indicated cosets or is zero.
In particular
\[
             L u\in R a,\qquad C\gamma(h)\in R,\qquad
                     \gamma(t)=\prod_{\xi\in\Gamma}(t-\xi),          \tag{3}
\]
since \(L\) on the first coordinate of \(A\) is zero at its poles off \(\Gamma\), and \(F\) has the corresponding property for \(B\).

Under (1), **no** finite row \(E=(E_1,\ldots,E_s)\) in the formal ring with \(C=E e\) for a column \(e\) over \(R\) satisfies the following applicable conditions.

* If \(u\ne0\), require \(P E=A X_1+E M\).
* If \(v\ne0\), require \(Q E=B Y_1+E N\).

Here the rows \(X_1,Y_1\) and square matrices \(M,N\) are over \(R\).
When \(v=0\) require \(M\) to be a complex matrix if it is used.
The identities are in the formal ring.
For instance one can test \(E=(C)\) directly.
When \(v=0,\ u\ne0\), the lists \(C,P C,\ldots,P^{s-1} C\) rule out every relation
\[
                         P^s C=A X_2+\sum_{i<s}m_i P^i C
                         \quad (X_2\in R,\ m_i\in\mathbb C).         \tag{4}
\]
The case \(u=v=0\) imposes no conditions on the list beyond including \(C\) in its right span.
This proves the assertion about an unpaired pole by taking all paired phases for \(\Gamma\).

There is no assertion that a list satisfying these conditions always exists for nonzero \(u\) or \(v\).
General conjugate directions and the determinant bounds remain open.

## Argument

### Regular expressions

Assume a list exists.
In the case \(u=v=0\) choose just \(E=(C)\).
Use
\[
 \begin{aligned}
   \delta&=\lambda^{-1},\quad z=\delta^n,\quad Z_n=Q^n P^n,\quad
          \mathcal W_n=(Z_n A,Z_n B,Z_n E),\\
   W&=Z_{n-1},\quad D=Z_n,\qquad I=W P=\lambda z P W,\qquad
        J=Q W=\lambda z W Q,\qquad
   D=J P=z I Q=z P J=z S W .
 \end{aligned}
\]
Write \([W]\) for expressions obtained from \(\mathcal W_{n-1}\) by finite sums of fixed left and right group translations with scalar coefficients rational in \(z\) and regular at zero.
Membership is an exact identity for all sufficiently large \(n\), with a fixed map.
Use \(O(z[W])\) for an unspecified such expression times \(z\).
Shifting an index multiplies the argument of a map by a fixed scalar.
For quantities computed at the given step, (2) gives
\[
 \begin{aligned}
    I&=W A b,\qquad I B=W A X+W B v+W C,\\
    J&=\lambda z W B d,\qquad J A=z(W B Y+W A u+W C K+W T_0),\\
    D&=\delta u I+z(v+F)J+z T W
      =\delta(u+L)I+z vJ+zT' W .                                  \tag{5}
 \end{aligned}
\]
Thus \(W,I,I B\in[W]\) and \(J,J A\in z[W]\).
If \(u\ne0\), we have \(I E=W A X_1+W E M\in[W]\), hence \(I C\in[W]\).
If \(v\ne0\), we have \(J E=\lambda z(W B Y_1+W E N)\in z[W]\), hence \(J C\in z[W]\).

In all cases
\[
                              D A\in z[W].                            \tag{6}
\]
For \(u=0\) use the first formula for \(D\) in (5) with \(A\) on the right.
Otherwise put \(U=I A\).
Compare that formula with \(D A=z I(Q A)\).
We obtain
\[
     u U-z U u\in z[W],\qquad a U=\lambda z b W A,\qquad U a=I .
\]
It follows that \(u U\in z[W]\).
Indeed in the quotient by \(a(s),a(t)\) in two commuting variables represent \(u(s)\) as a multiple of \(u(s)-z u(t)\).
Take the multiplier zero at roots with \(u(s)=0\), and \(u(s)/(u(s)-z u(t))\) elsewhere.
It is regular at zero and at zero depends only on \(s\).
Interpolate in both variables in degrees below the two moduli.
In lifting the resulting identity by division first in \(s\) and then in \(t\), the coefficient of \(a(t)\) can therefore be taken divisible by \(z\).
Apply it to \(U\) with left and right \(g\).
Now (5) gives (6).
In particular \(D=(D A)a\in z[W]\).

### A nonzero second multiplier

Suppose \(v\ne0\).
Let \(r=r(h)\) be the polynomial selector modulo \(c\) for the roots at which \(v\) is nonzero.
Put \(V=J B\).
By \(D B=J(P B)\) and the second formula for \(D\) in (5),
\[
 \begin{aligned}
    D B&=J A X+V v+J C=\delta(u+L) I B+z v V+zT'W B,\\
    V v-z v V&\in[W],\qquad c V=d W B,\qquad V c=J .
 \end{aligned}
\]
Thus \(V r\in[W]\) by the same polynomial division, using \(v(t)-z v(s)\) on the factors selected by \(r(t)\) modulo \(c(s),c(t)\), with the two \(h\) actions.
Here no factor \(z\) is needed in lifting the identity.
Since \(c\) divides \(v(1-r)\), we have \(D B(1-r)\in z[W]\).
The first expression for \(D\) in (5) gives
\[
 \begin{aligned}
       D B &=\delta u (W A X+W B v+W C)r+O(z[W]),\\
       a D B,\ D B c&\in z[W].                                      \tag{7}
 \end{aligned}
\]
For \(a D B r\) use \(z b V r\), and \(D B c=D\).

Also \(D E\in z[W]\).
If \(u=0\) use (5) with \(J E\in z[W]\).
Otherwise \(D E=z I(Q E)=z(I B Y_1+I E N)\).
Consequently \(\mathcal W_n\in[W]\).
On putting \(B_n=Z_n B\) and \(H_0(U)=\delta u U v r\), (6)–(7) and the estimate on \(D E\) give, for each fixed \(j\ge0\),
\[
                       B_{n+j}=H_0^j(B_n)+O(z[W]).
\]
Indeed at the next step \(D A,D C\) already have the required small factor, and all later maps can be composed by regularity.
A nonzero scalar polynomial annihilating multiplication by \(\delta u(s)v(t)r(t)\) modulo \(a(s),c(t)\) therefore gives
\[
                 \mathcal W_n\in[W],\qquad
                     (f(\mathcal S)\mathcal W)_n\in z[W]             \tag{8}
\]
with this polynomial \(f\) and the forward index shift \(\mathcal S\).
For \(B_n\) use the two small terms of (7), with left \(g\) and right \(h\).
The other components already have a factor \(z\).

### A zero second multiplier

Suppose \(v=0\).
Then
\[
        D B=\delta(u+L)(W A X+W C)+zT' W B .                         \tag{9}
\]
If also \(u=0\), use \(J C=D B-J A X\) to obtain
\[
               D C=z F(D B-J A X)+zT W C\in z[W].
\]
This gives (8) with \(f(t)=t\) by (6) and (9) at the next step.

Suppose \(u\ne0\) instead.
Write \(V_n=Z_n E\).
By (5),
\[
                         V_n=\delta(u+L)I E+zT' W E\in[W].
\]
The important comparison is on the image of the **constant** matrix \(M\).
We have
\[
                J E M=J(P E-A X_1)=V_n-J A X_1\in[W].
\]
The first formula for \(D\) in (5) now gives
\[
                    V_n M=\delta u I E M+O(z[W]),\qquad
                    a V_n M,\ L V_n M\in z[W].                       \tag{10}
\]
Indeed \(a I E=\lambda z b W E\), and (3) applies.
The use of \(J E M\) avoids any hypothesis on \(Q E\).
At the next step (6) and (10) give
\[
             V_{n+1}=\delta(u+L)(D A X_1+V_n M)+O(z[W])
                     =\delta u V_n M+O(z[W]).                       \tag{11}
\]
Here (6), (9) and the displayed expression for \(V_n\) have given \(\mathcal W_n\in[W]\).

On rows of length \(s\) over \(\mathbb C[t]/(a(t))\), choose a nonzero polynomial \(p\) annihilating the linear map \(Y\mapsto\delta u(t)Y M\).
By (10), (11) and iteration at fixed shifts, \(p(\mathcal S)\) applied to \(V_n M\) gives an element of \(z[W]\).
The left action is by \(g\), and the matrix entries of \(M\) are scalars.
Thus \(p(\mathcal S)V_{n+1}\in z[W]\) by (11).
Equation (9) at the following step uses only \(V_{n+1}e\) and a term with (6) apart from the error.
Consequently (8) holds with \(f(t)=t^2p(t)\).

### From the recurrence to the contradiction

We specify the inputs to [C2268, iterated differences and arithmetic](Yin_C_A2268_v1.md#iterated-differences-on-the-diagonal).
The maps in (8) are of exactly the type used there.
All sufficiently late vectors lie in a fixed level of the integral basis of [C2281 (9)](Yin_C_A2281_v1.md#an-integral-basis-and-the-lengths-of-its-labels), by starting the regular recurrence at one index.
Indeed each component is a finite sum of words in group labels and \((1-g^l)^{-1}\), and group translations preserve each level and permute the quotient bases.
For the original expression of \(\mathcal W_n\), each component has \(2n\) fixed factors followed by one of a fixed finite list.
Thus the integral coefficient reduction and linear denominator and degree bounds of C2268 hold also for the new components, even if they initially use many inverses.

Explicitly, C2268 (7)–(8) applied to (8) gives
\[
          \left(\prod_{i=0}^{k-1}f(\delta^{-i}\mathcal S)
                 \mathcal W\right)_n\in z^k[\mathcal W_{n-k}]
\]
for each fixed \(k\), with regular maps depending on \(k\).
In the [descent of C2268](Yin_C_A2268_v1.md#arithmetic-and-finite-support), all embeddings have \(|\sigma(\delta)|\le\alpha<1\).
At each level, once the higher levels have fixed finite supports and at most exponential growth, the estimate for a coordinate of this difference is \(C_k C_0^n\alpha^{kn}\) on the specialization disks, with \(C_0\) independent of \(k\).
The original expressions clear with a fixed polynomial denominator to power \(2n+O_k(1)\), including the scalar shift coefficients, over the enlarged finitely generated field of all the fixed data.
Thus the same integer norm argument there gives eventual vanishing on that level for sufficiently large fixed \(k\), and finite support for the next descent.
Taking the largest required \(k\) gives an eventual scalar recurrence in the formal ring.
Its first component, multiplied on the right by \(a\) and evaluated in the affiliated algebra, is an eventual scalar recurrence for
\[
                         Z_n=\delta^{n(n+1)/2}(P Q)^n .
\]
This yields a nonzero polynomial relation on the unit \(P Q\).
Its minimal polynomial would have a nonempty finite set of nonzero roots invariant under multiplication by \(\lambda\), since conjugation by \(P\) scales \(P Q\) by \(\lambda\).
This contradicts (1).

## Current assessment

[Selected decision](#decision-reviewed-finite-paired-lists)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:41 |
| status | open |
| reason | Independent verification is pending for the additional columns, the two cases of the recurrence and the arithmetic descent. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite list exclusion, one-sided consequences and the required nonzero unpaired row. |
| argument | [Argument](#argument) | Regular maps with extra columns, scalar differences in both cases and descent on the integral levels. |
| dependency | [C2283](Yin_C_A2283_v1.md#decision-reviewed-conjugate-residues) | Ordinary case, formal lift and classification of paired and unpaired principal parts. |
| dependency | [C2305](Yin_C_A2305_v1.md#decision-reviewed-conjugate-inverse-counts) | Construction of (2) and the support of the interpolants and the two extra coefficients, with the indicated choice of paired phases. |
| dependency | [C2268](Yin_C_A2268_v1.md#decision-reviewed-diagonal-cyclic-poles) | Iteration of regular differences, specialization, integral coordinate descent and the polynomial obstruction. |
| dependency | [C2281](Yin_C_A2281_v1.md#decision-reviewed-double-coset-lengths) | Integral basis of the formal ring and permutation action on the quotients. |

### Decision reviewed-finite-paired-lists

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:46 |
| status | proved |
| reason | Independent review confirms the finite list exclusion and the necessity of a nonzero product row at an unpaired phase, including the case when one multiplier vanishes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite list exclusion, one-sided consequences and the required nonzero unpaired row. |
| argument | [Argument](#argument) | Regular maps with extra columns, scalar differences in both cases and descent on the integral levels. |
| dependency | [C2283](Yin_C_A2283_v1.md#decision-reviewed-conjugate-residues) | Ordinary case, formal lift and classification of paired and unpaired principal parts. |
| dependency | [C2305](Yin_C_A2305_v1.md#decision-reviewed-conjugate-inverse-counts) | Construction of (2) and the support of the interpolants and the two extra coefficients, with the indicated choice of paired phases. |
| dependency | [C2268](Yin_C_A2268_v1.md#decision-reviewed-diagonal-cyclic-poles) | Iteration of regular differences, specialization, integral coordinate descent and the polynomial obstruction. |
| dependency | [C2281](Yin_C_A2281_v1.md#decision-reviewed-double-coset-lengths) | Integral basis of the formal ring and permutation action on the quotients. |
| review | [R2444](../audits/reviews/Yin_R_A2444_v1.md#finding) | Both multiplier cases, extra columns, scalar differences and arithmetic descent. |
