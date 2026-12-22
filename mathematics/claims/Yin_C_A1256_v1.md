---
author: Yin
---
# A positive contraction inside a semifinite algebra represents every normal weight

With a faithful normal semifinite trace as reference, the bounded operator in the fitting formula belongs to the original algebra.
Every positive contraction occurs, including those with an eigenvalue at one.
This distinguishes a trace from a general weight and gives a precise meaning to both endpoints of the interval.

I developed these coordinates for Yin on 22 December 2026 UTC for [A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
For a type III algebra one must change the reference or the algebra to use the result below.

## Statement

### Bounded density coordinates

Fix a von Neumann algebra \(\mathcal M\) with faithful normal semifinite trace \(\tau\).
Let \(E=\{x\in\mathcal M:\tau(x^*x)<\infty\}\).
Use [the bounded fitting function of C1255](Yin_C_A1255_v1.md#a-reference-weight-and-two-opposite-squares) with reference \(\tau\).
The normal weights \(\psi\) on \(\mathcal M\), ordered pointwise on positive elements, are in order-isomorphism with the interval \(0\le d\le1\) in \(\mathcal M\) via
\[
           b_\psi(y)=
           \inf_{a\in E}\{\tau((y-a)^*(y-a))+\psi(aa^*)\}
                         =\tau(y^*d y)\qquad(y\in E).                 \tag{1}
\]
For \(s\in[0,1]\) let \(g_n(s)=s/(1-s+1/n)\), \(n\ge1\).
The inverse is
\[
                \psi_d(h)=\sup_n\tau(h^{1/2}g_n(d)h^{1/2})
                                     \quad(h\in\mathcal M_+).         \tag{2}
\]
In particular the endpoints have the following meanings.

1. With \(z=1_{\{0\}}(d),\ q=1_{\{1\}}(d)\), the largest projection on which \(\psi_d\) vanishes is \(z\).
   The weak closure, equivalently the ultraweak closure, of its finite left ideal is \(\mathcal M(1-q)\).
   Thus faithfulness is equivalent to \(z=0\) and semifiniteness to \(q=0\).
   If \(q h q\ne0\) for \(h\ge0\), then \(\psi_d(h)=\infty\).
2. The weight is a trace precisely when \(d\) is central.
   For faithful normal semifinite \(\psi_d\), its centralizer is \(\mathcal M\cap\{d\}'\).
   The centralizer and all restricted observations there need not determine the weight, even on \(\mathcal B(L^2[0,1])\).
3. For \(c>0\) the coordinate for \(c\psi_d\) is
   \[
                         m_c(d)=\frac{c d}{1+(c-1)d}.               \tag{3}
   \]
   For an automorphism \(\alpha\) of \(\mathcal M\) with \(\tau\circ\alpha=c\tau\), the coordinate for \(\psi_d\circ\alpha\) is \(m_c(\alpha^{-1}d)\).

## Argument

### Recovering the algebra element

Write \(H_\tau\) for the trace GNS space with vectors \(\Lambda_\tau(a)\), \(a\in E\), and \(\pi_\tau\) for left multiplication.
Adjunction induces the isometric conjugate-linear involution \(J\Lambda_\tau(a)=\Lambda_\tau(a^*)\), since \(E=E^*\).
It is the modular conjugation since this involution already extends the densely defined Tomita operator isometrically.
The commutant theorem
\[
                J\pi_\tau(\mathcal M)J=\pi_\tau(\mathcal M)'
\]
is [Hiai, p. 64 (B), first identity](../literature/pdf/Hia20--arxiv-v1.pdf#page=64), also [Blackadar III.4.3.2](../literature/pdf/Bla06--author-2017-02-08.pdf#page=322).
We use only that first identity from the display in (B).
Thus the right multiplications \(J\pi_\tau(u^*)J\) by unitaries \(u\) generate the commutant.
Indeed any selfadjoint contraction \(a\) is the real part of \(a+\mathrm i(1-a^2)^{1/2}\), a unitary, so unitaries span the algebra.

The weight need not be tracial.
In (1) simultaneously replacing \(y,a\) by \(yu,au\) preserves the first term by traciality of the **reference** and the second by \(uu^*=1\).
It preserves the fitting domain as well.
Hence the contraction \(B_\psi\) of C1255 commutes with right multiplication by every unitary, by polarization.
It belongs to the bicommutant of the represented algebra, which equals that algebra by faithful normality of \(\pi_\tau\).
Write \(B_\psi=\pi_\tau(d)\).
This proves (1), uniqueness and order reflection and preservation by [C1255](Yin_C_A1255_v1.md#statement), since a faithful star representation preserves and reflects positivity.

### Every contraction works

Fix \(d\) and put \(d_n=g_n(d)\).
Each summand in the supremum in (2) equals \(\tau(d_n^{1/2} h d_n^{1/2})\) by traciality.
It is a normal weight, and the original expression shows monotonicity in \(n\).
Thus the supremum is a normal weight.
For \(a\in E\) one has
\[
                 \psi_d(aa^*)=\sup_n\tau(a^*d_n a)
\]
by traciality again.
With \(d_n\) in place of the unbounded density, completing the square gives for the fitting cost the lower bound
\[
                    \tau(y^* d_n(1+d_n)^{-1} y).
\]
Indeed the excess is the squared norm in \(H_\tau\) of
\((1+d_n)^{1/2}(a-(1+d_n)^{-1}y)\).
As \(d_n(1+d_n)^{-1}=d/(1+1/n)\), taking the supremum yields \(\tau(y^*d y)\) as a lower bound for (1).

For the matching upper bound take \(a=(1-d)y\in E\).
The residual contributes \(\tau(y^*d^2 y)\).
Since \((1-s)^2g_n(s)\uparrow s(1-s)\) also at \(s=1\), the other term is \(\tau(y^*d(1-d)y)\) by normality.
This proves (1) for the weight in (2).
It proves surjectivity and the inverse assertion without any density assumption on the finite domain of \(\psi_d\).

For comparison, when \(q=0\) the affiliated positive operator \(d/(1-d)\) is densely defined.
The usual semifinite density result is [Hiai, (9.3) and Proposition 9.3, p. 83](../literature/pdf/Hia20--arxiv-v1.pdf#page=83) and [the trace case in Lemma 11.2 (1), pp. 102–103](../literature/pdf/Hia20--arxiv-v1.pdf#page=102).
The regularizers there are \(A/(1+\epsilon A)\) for \(A=d/(1-d)\).
Our \(g_n(d)\) has the same limit since it equals \((1+1/n)^{-1}A/(1+A/(n+1))\).
The bounded-coordinate proof here also treats \(q\ne0\).
For a finite tracial state and \(d=CC^*(I+CC^*)^{-1}\) with \(C\in\mathcal M\), the right side of (1) at \(y=1\) is half the empty-background measurement of [C1078](Yin_C_A1078_v1.md#what-the-points-are), by \((I+CC^*)C=C(I+C^*C)\).

### Endpoints and covariance

A projection \(e\) has value zero exactly when \(d_n^{1/2}e=0\) for every \(n\), by faithfulness of \(\tau\).
This says \(e\le z\).
Since \(d_n\ge n q\), a positive \(h\) with \(q h q\ne0\) has infinite value by faithfulness.
In particular a finite left-ideal element \(a\) satisfies \(aq=0\).
For \(p_n=1_{[0,1-1/n]}(d)\) one has \(p_n\uparrow 1-q\).
For any \(a\in E\), formula (2) gives
\[
           \psi_d(p_n a^*a p_n)\le n\tau(p_n a^*a p_n)\le n\tau(a^*a).
\]
Indeed \(\tau((a p_n)d_j(a p_n)^*)\le n\tau(a p_n a^*)\) since \(p_n d_j p_n\le n p_n\).
Thus the ideal contains \(E p_n\).
Since \(E\) is ultraweakly dense by semifiniteness of \(\tau\), both closures contain \(\mathcal M p_n\) for every \(n\), hence \(\mathcal M(1-q)\) by bounded strong convergence.
The reverse inclusion follows from \(aq=0\).
The [finite ideal criterion](Yin_C_A1253_v1.md#recognition-and-finite-approximations) gives the assertions about semifiniteness and faithfulness.

For \(c>0\),
\[
         g_n(m_c(s))=\frac{c s}{1-s+(1+(c-1)s)/n}.
\]
The coefficient multiplying \(1/n\) lies between the positive constants \(\min(1,c)\) and \(\max(1,c)\).
The two resulting bounds have the same supremum in (2) as \(c g_n(s)\), by cofinality of the positive regularization parameters.
This proves (3).
Applying \(\alpha^{-1}\) to the positive argument of \(\tau\) in (2), and using \(\tau\circ\alpha=c\tau\), gives the automorphism rule.

### Traces and centralizers

If \(\psi_d\) is a trace it is invariant under unitary conjugations.
The automorphism rule with \(c=1\) and uniqueness imply \(d\) commutes with every unitary, hence is central.
Conversely for central \(d\) the terms in (2) are traces by moving \(d_n^{1/2}\) through the factors and applying the trace identity to \(a d_n^{1/2}\).
Their supremum is a trace.

For the centralizer of a faithful normal semifinite weight use [Blackadar III.4.6.1–2, p. 321](../literature/pdf/Bla06--author-2017-02-08.pdf#page=329).
Its unitaries are exactly those preserving the weight under conjugation.
Indeed a preserving unitary \(u\) and its inverse leave the finite left ideal invariant under right multiplication, and thus are multipliers of the span of finite positive elements.
On that span, writing \(\psi_d\) also for the linear extension, invariance gives \(\psi_d(u a)=\psi_d(u^*(u a)u)=\psi_d(a u)\).
The multiplier characterization puts \(u\) in the centralizer.
Conversely if \(u\) is in the centralizer it and its adjoint are multipliers and the same identity gives invariance on the finite span.
Positive elements outside the span stay outside it, so infinite values agree as well.
Hence the automorphism rule identifies the unitaries of the centralizer with those commuting with \(d\).
Both algebras are spanned by their unitaries.

For an example take the usual trace on \(\mathcal B(L^2[0,1])\).
Let \(h\) be multiplication by \(1+t\) and \(k=3-h\).
Use \(d=h/(1+h)\) and \(d'=k/(1+k)\).
The weights are faithful, normal and semifinite, with (2) reducing by bounded increasing convergence to the formulas with \(h,k\) in place of \(g_n\).
Their centralizers both equal \(\{h\}'\) by continuous functional calculus.
No nonzero finite-rank projection commutes with \(h\), since its range would give an eigenvector of \(h\) whereas level sets of \(1+t\) have measure zero.
A nonzero positive element in the common centralizer therefore has an infinite-rank spectral projection above some positive threshold.
Both weights dominate the usual trace and take value infinity there and on the element itself.
All restricted observations on the centralizer agree by (3) of C1253.
But on the rank-one projection onto \(\sqrt2\,1_{[0,1/2]}\) the two values are \(5/4\) and \(7/4\), respectively.
The scalar marks of that projection distinguish them.

## Current assessment

[Selected decision](#decision-reviewed-bounded-densities)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T08:13 |
| status | open |
| reason | The trace identifies the bounded form with left multiplication, and regularized densities include both endpoints. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order-isomorphism, inverse, endpoints, trace and centralizer tests, counterexample and covariance. |
| argument | [Argument](#argument) | Commutant, both fitting bounds, domain closure, regularization, centralizer and example. |
| dependency | [C1255](Yin_C_A1255_v1.md#decision-reviewed-bounded-weight) | Representation and order reflection of the opposite-square fitting function for every normal weight. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | Finite ideal, normal approximation, centralizer observations and density tests. |
| dependency | [Hia20 U002](../audits/literature/Hia20/Yin_U002.md#hia20-u002) | GNS representation and polar decomposition for the trace. |
| dependency | [Blackadar III.4.3.2](../literature/pdf/Bla06--author-2017-02-08.pdf#page=322) | The modular conjugation gives the commutant. |
| dependency | [Blackadar III.4.6.1–2](../literature/pdf/Bla06--author-2017-02-08.pdf#page=329) | Fixed-point centralizer and multiplier characterization for a faithful normal semifinite weight. |

### Decision reviewed-bounded-densities

| Field | Value |
| --- | --- |
| date | 2026-12-22T08:22 |
| status | proved |
| reason | The right action identifies the bounded form with an element of the algebra, and a single choice of fitting vector attains the regularized lower bound in the limit. I accept R1207 on the full result, with weak closure understood in the weak operator topology, and its [source comparisons](../audits/reviews/Yin_R_A1207_v1.md#sources-and-comparisons) for the unitary test and tracial densities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order-isomorphism, inverse, endpoints, trace and centralizer tests, counterexample and covariance. |
| argument | [Argument](#argument) | Commutant, both fitting bounds, domain closure, regularization, centralizer and example. |
| dependency | [C1255](Yin_C_A1255_v1.md#decision-reviewed-bounded-weight) | Representation and order reflection of the opposite-square fitting function for every normal weight. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | Finite ideal, normal approximation, centralizer observations and density tests. |
| dependency | [Hia20 U002](../audits/literature/Hia20/Yin_U002.md#hia20-u002) | GNS representation and polar decomposition for the trace. |
| dependency | [Blackadar III.4.3.2](../literature/pdf/Bla06--author-2017-02-08.pdf#page=322) | The modular conjugation gives the commutant. |
| dependency | [Blackadar III.4.6.1–2](../literature/pdf/Bla06--author-2017-02-08.pdf#page=329) | Fixed-point centralizer and multiplier characterization for a faithful normal semifinite weight. |
| review | [R1207](../audits/reviews/Yin_R_A1207_v1.md#finding) | Entire statement and proof, including endpoint masses, order, centralizer and covariance, and the five specified inputs. |
