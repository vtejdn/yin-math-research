---
author: Yin
---

# A single projection for a pencil of letters transporting subalgebras

A pencil can use the same input at many loops of a tracial graph.
For one vertex the rank is an optimization over a single projection in that vertex.
The other projections are fixed by taking the smallest subspaces over the individual edge algebras.
Both extreme optimizers and the greatest Sylvester extension can be read from this calculation.

## Statement

### Several transport relations

Let \(M\) have a faithful normal tracial state, put \(U=L^0(M)\), and let \(\theta_i:B_i\to A_i\) be trace-preserving normal isomorphisms between unital von Neumann subalgebras of \(M\), \(1\le i\le g<\infty\).
Let \(u_i\) be the stable unitaries in the [reduced tracial graph of C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) with this one vertex and the relations
\[
                        u_i d u_i^*=\theta_i(d)\qquad(d\in B_i).
\]
Write \(\mathcal N\) for the resulting tracial algebra.
All matrix traces are summed.
Use the diagonal amplification of a unitary whenever needed.

For a matrix \(Z\) affiliated to \(\mathcal N\), with range projection \(\operatorname{lp}Z\), put
\[
                         [Z]_D=s(E_D(\operatorname{lp}Z)),
\]
using entrywise conditional expectation and support, for \(D\) a von Neumann subalgebra.
This is the smallest projection over \(D\) containing its range.
Let \(Y_0,\ldots,Y_g\in M_{a,b}(U)\), \(a,b\ge1\).
Set
\[
            T=Y_0+\sum_{i=1}^g Y_i u_i,\qquad
            W(p)=\operatorname{lp}(Y_0p)
                  \vee\bigvee_{i=1}^g
                         \operatorname{lp}(Y_i\theta_i([p]_{B_i}))
\]
for a projection \(p\) in \(M_b(M)\).
Then
\[
                  \operatorname{rk}T
                     =\min_p\big\{b-\dim p+\dim W(p)\big\}.          \tag{1}
\]
The following give the least and greatest minimizing projections, respectively.
Write \(P=\pi_{\ker T}\), \(Q=\pi_{\ker T^*}\), \(q=[Q]_M\), and set
\[
 \begin{split}
    p^-&=[P]_M,\\
    h&=\operatorname{lp}(Y_0^*q)
                 \vee\bigvee_{i=1}^g\theta_i^{-1}([Y_i^*q]_{A_i}),
            \qquad p^+=I-h .
 \end{split}                                                       \tag{2}
\]
We have
\[
    \operatorname{lp}(T p^-)=W(p^-),\qquad
    \operatorname{lp}(T^*q)=h,\qquad W(p^+)=I-q.                     \tag{3}
\]

When all \(B_i=A_i=D\) and \(\theta_i\) are the identity, the formula simplifies to
\[
       \operatorname{rk}T
          =\min_{p\in\operatorname{Proj}M_b(D)}
              \big\{ b-\dim p+
                     \operatorname{rk}[\,Y_0p\ \cdots\ Y_gp\,]\big\}. \tag{4}
\]
In this case the least minimizer among the \(D\)-projections is \([P]_D\).

### The ambient rank comparison

Consider the complex unital ring obtained from \(U\) by adjoining formal units \(x_i\) with \(x_i d=\theta_i(d)x_i\) for \(d\in B_i\).
The rank at the \(u_i\) is the **greatest** normalized Sylvester matrix rank on this ring restricting to the given rank on \(U\).
Every normalized rank in this comparison may be arbitrary on the new units subject to its axioms and the relations.
No involution invariance is imposed on the rank.
In particular evaluation on any tuple of transporting unitaries in any finite tracial extension cannot give a higher rank on any matrix of words with affiliated coefficients and inverse letters.

## Argument

### The common domain and restricted variations

Use the [support calculation of C981](Yin_C_A0981_v1.md#subspaces-and-the-upper-bound) and the [affiliated columns of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
For any input projection \(p\) the image of \(Tp\) lies in \(W(p)\) because \(u_i p\) has range contained in \(\theta_i([p]_{B_i})\).
The kernel on \(p\) has dimension \(\dim p-\operatorname{rk}(Tp)\).
Thus the trial expression in (1) is an upper bound and equality holds exactly when
\[
                              P\le p,\qquad
                        \operatorname{lp}(Tp)=W(p).                 \tag{5}
\]
In particular every minimizing trial attaining the rank contains \(p^-\).

Vary only \(u_i\), replacing it by \(e^{its}u_i\) with the auxiliary symmetry \(s\) of [C981](Yin_C_A0981_v1.md#a-variation-of-one-edge-including-a-tree-edge) for \(D=A_i\).
That argument gives the same trace for all words in the unitaries and bounded coefficients from \(M\), since every such word is a closed path at this vertex.
Consequently the ranks of \(dT(t)p\) are constant for every fixed pair of projections \(p,d\) over \(M\) of the appropriate sizes.
For bounded coefficients this follows from moments of the Gram matrix and polynomial approximation.
For affiliated coefficients one can first multiply the row \([dY_0\ \cdots\ dY_g]\) on the left by the affiliated invertible \((I+\sum_j dY_jY_j^*d)^{-1}\), which makes all coefficients bounded.
The same input projection \(p\) now occurs after each stable letter, but it is a bounded vertex coefficient, so the trace argument still applies.
This uses the word conclusion of C981 before its special incidence calculation.

In the enlarged algebra use the rule
\[
                    LsZ=0\quad\Longrightarrow\quad L[Z]_{A_i}=0    \tag{6}
\]
from [C981, (10)](Yin_C_A0981_v1.md#saturation-of-the-restricted-image).
It applies to any compatible affiliated matrices from \(\mathcal N\).
Indeed after multiplying by the relative inverses on the two sides, the rule follows from \(E_{\mathcal N}(s z s)=E_{A_i}(z)\) on bounded entries and positivity.

Let \(Q_1=\pi_{\ker(Tp^-)^*}\).
The kernel of \(T p^-\) contains \(P\).
The [first variation of C976](Yin_C_A0976_v1.md#a-first-variation) gives
\[
                             Q_1 Y_i s u_i P=0 .
\]
The derivative is in measure as in C981, since only the exponential varies.
The smallest projection over \(A_i\) containing the range of \(u_i P\) is \(\theta_i([P]_{B_i})=\theta_i([p^-]_{B_i})\), by transport and minimality for nested algebras.
Thus (6) kills every \(Q_1Y_i\theta_i([p^-]_{B_i})\).
Using \(Q_1Tp^-=0\) now gives \(Q_1Y_0p^-=0\).
This proves the first equality of (3) and hence (1) and minimality in (2).

### The other extreme

Let \(P_1=\pi_{\ker(qT)}\).
Apply the same rank invariance to \(T(t)^*q\), whose kernel at zero contains \(Q\).
The derivative now gives
\[
                        P_1 u_i^* s Y_i^* Q=0 .
\]
For every projection \(c\) over \(A_i\), the kernel of \((I-c)Y_i^*\) is over \(M\).
It contains \(Q\) exactly when it contains \(q\), so
\([Y_i^*Q]_{A_i}=[Y_i^*q]_{A_i}\).
By (6) we obtain \(P_1 u_i^*[Y_i^*q]_{A_i}=0\).
Transport shows that \(P_1\) annihilates each \(\theta_i^{-1}([Y_i^*q]_{A_i})\).
Since \(P_1T^*q=0\) it also annihilates \(Y_0^*q\).
Thus \(h\le I-P_1\).
The range of \(T^*q\) lies in \(h\) by its definition, proving the second equality of (3).

In particular \(p^+=P_1\) is over \(M\) and contains \(P\).
By (2), \(W(p^+)\le I-q\).
For \(i>0\), this uses that \(\theta_i([p^+]_{B_i})\) is orthogonal to \([Y_i^*q]_{A_i}\), since \(p^+\) is bounded by the pullback of its complement.
Conversely \(I-q\le I-Q=\operatorname{lp}T\), and every affiliated column in \(I-q\) has a preimage under \(T\) in \(\ker(qT)\).
This proves the last equality of (3) and optimality by (5).
For any optimum, (5) gives \(W(p)\le I-Q\), hence \(W(p)\le I-q\) since it is over \(M\).
So \(p\le \pi_{\ker(qT)}=p^+\), as asserted.

For (4) enlarge any \(p\) to \(p'=[p]_D\).
Only the term \(Y_0p\) in the image sum can grow, by dimension at most \(\dim p'-\dim p\).
The trial expression cannot increase.
Enlarging \(p^-\) gives \([P]_D\), necessarily the least of the restricted optima.

### Comparison on the presented ring

For any competing Sylvester rank, \(T(x)(I-p)\) has rank at most \(b-\dim p\).
Since the entries of \([p]_{B_i}\) are in the prescribed subalgebra, the transport relations imply
\[
                      T(x)p=W(p)T(x)p
\]
over the presented ring itself.
The rank of this term is at most \(\dim W(p)\) since \(W(p)\) belongs to the coefficient algebra.
Subadditivity proves the upper bound in (1) for the competitor, while the tracial evaluation attains it.

For an arbitrary matrix of words use the [linearization of C977](Yin_C_A0977_v1.md#reduction-over-the-coproduct).
Each auxiliary output is introduced with an identity pivot, or with a letter as invertible pivot when solving for an inverse letter.
These operations and the resulting rank shift by the number of auxiliary coordinates hold on passing to the indicated quotient, since all pivots remain invertible there.
The resulting matrix is a pencil of the form just compared, so the same comparison holds before linearization.
This proves the greatest rank assertion.

## Current assessment

[Selected decision](#decision-reviewed-transports)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:15 |
| status | open |
| reason | Identify the two optimizing input projections for an arbitrary common-domain pencil with different transport relations, and compare the resulting rank on the whole presented ring. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The single-projection formula and both extreme minimizers for arbitrary transporting letters, the common commutation case and the greatest extension to all matrices. |
| argument | [Argument](#argument) | The two restricted variations, transport of support projections, saturation of the adjoint, the common algebra reduction and invertible-pivot linearization. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced stable letters, trace-preserving inclusion and the closed-path relation. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Smallest projection, trace invariance of closed paths, auxiliary symmetry, support implication (10) and the two restricted variations, adapted here to a common input. |
| dependency | [C976](Yin_C_A0976_v1.md#a-first-variation) | The derivative between kernel and adjoint kernel for constant or locally maximal rank. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Projective images, kernels and rank addition in the affiliated algebra. |
| dependency | [C977](Yin_C_A0977_v1.md#reduction-over-the-coproduct) | Invertible-pivot linearization of words in units and inverse letters with a common rank shift. |

### Decision reviewed-transports

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:20 |
| status | proved |
| reason | Closed-path invariance permits both vertex cutoffs before differentiation. The smallest containing subspaces on the individual edges give the required saturation and the Sylvester bound over the common coefficient algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The single-projection formula and both extreme minimizers for arbitrary transporting letters, the common commutation case and the greatest extension to all matrices. |
| argument | [Argument](#argument) | The two restricted variations, transport of support projections, saturation of the adjoint, the common algebra reduction and invertible-pivot linearization. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced stable letters, trace-preserving inclusion and the closed-path relation. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Smallest projection, trace invariance of closed paths, auxiliary symmetry, support implication (10) and the two restricted variations, adapted here to a common input. |
| dependency | [C976](Yin_C_A0976_v1.md#a-first-variation) | The derivative between kernel and adjoint kernel for constant or locally maximal rank. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Projective images, kernels and rank addition in the affiliated algebra. |
| dependency | [C977](Yin_C_A0977_v1.md#reduction-over-the-coproduct) | Invertible-pivot linearization of words in units and inverse letters with a common rank shift. |
| review | [R961](../audits/reviews/Yin_R_A0961_v1.md#finding) | Both projection formulas, the common commutation case, and the greatest rank after the transport relations, including inverse words. |
