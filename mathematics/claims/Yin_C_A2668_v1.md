---
author: Yin
---

# The exact denominator after sorting the formal determinant by the number of sites

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), an exponent of a step variable counts occurrences, whereas the following test counts distinct partial products together with their matrix indices.
It gives a sequence of rationality conditions stronger than formal Taylor integrality at the level of the individual functions.
The same separation gives a positive series for the question about the logarithm.
We use retention of sites as in [C1414](Yin_C_A1414_v1.md#distances) and finite restrictions as in [C1909](Yin_C_A1909_v1.md#statement).

## Statement

### Trace polynomials and rationality

Let \(G\) be any discrete group.
A site is a pair in \(G\times\{1,\ldots,k\}\), where \(k\) is the order of the square matrix \(H\) acting by left convolution.
Use the group trace summed on matrix diagonals.
For the formal calculation take entries in \(D G\) for any unital subring \(D\) of a commutative rational algebra, allowing independent commuting variables.
Put
\[
 a_n(p)=\mathbb E\sum_{j=1}^k[(P_p H P_p)^n]_{(1,j),(1,j)}
           =\sum_{m=1}^n b_{m,n}p^m\qquad (n\ge1)
\]
where \(P_p\) keeps each site independently with probability \(p\).
For formal entries this means weighting each closed walk by \(p\) once for each distinct site it visits.
In particular its initial and terminal positions together count just once.
Set
\[
        R_m(z)=\exp\left(-\sum_{n\ge m}b_{m,n}z^n/n\right)
                         \quad(m\ge1).
\]
At \(p=1\) the formal determinant of \(I-zH\) is \(\prod_{m\ge1}R_m(z)\) by power traces.

For a finite set \(S\) of sites write \(G_S\) for its stabilizer under simultaneous right translation and \(d_S(z)=\det(I-zH_S)\) for its principal submatrix determinant, with \(d_\varnothing=1\).
Join different sites if either entry of \(H\) between them is nonzero.
Then
\[
    R_m(z)=
      \prod_{\substack{[S]\ {\rm connected}\\ |S|=m}}
       \left(\prod_{T\subseteq S} d_T(z)^{(-1)^{m-|T|}}\right)^{1/|G_S|}
                                                                         \tag{1}
\]
over right translation classes, with formal powers at constant term one.

Let
\[
          d_m(G)=\operatorname{lcm}\{|F|:F\le G\text{ finite},\ |F|\mid m\}.
\]
This is finite and divides \(m\).
The power \(R_m^{d_m(G)}\) is a quotient of polynomials over \(D\) with constant terms one.
Moreover \(d_m(G)\) is the **least** positive exponent giving rational functions even if one asks only for all positive boundedly invertible integral Gram matrices, of arbitrary orders, with coefficients in \(\mathbb ZG\).
Rationality in this necessity assertion can even be tested over \(\mathbb C\).
In particular simultaneous rationality of the \(R_m\) for all these inputs and all \(m\) is equivalent to torsion-freeness.

### A series with nonnegative terms

Take any \(k\)-square matrix \(B\) over \(\mathbb ZG\).
Now use
\[
        c=\max(2,\|B\|_{\ell^1}^2),\qquad H=cI-B^*B,\qquad
                   \nu=\dim_G\ker B ,
\]
where the norm is the sum of absolute coefficients over all entries.
Write \(\mathcal P(B)\) for the integral of the logarithm on the strictly positive singular spectrum.
Use any positive real sequence \(\lambda_n\), and put
\[
      L_\lambda=
       \sum_{n\ge1}\frac1n
       \left(c^{-n}\sum_{m=1}^n\frac{\lambda_n}{\lambda_n+m}b_{m,n}
                                                 -\nu\right)_+ .
\]
Then
\[
  L_\lambda\ \le\ (k-\nu)\log c-2\mathcal P(B)
       \ \le\ L_\lambda+k\sum_{n\ge1}\frac1{n(1+\lambda_n)} .           \tag{2}
\]
For \(\lambda_n=n\) the error is at most \(k\).
In particular for injective \(B\) this gives a sum
\[
                        \sum_{n\ge1}c^{-n}
                            \sum_{m=1}^n\frac{b_{m,n}}{n+m}            \tag{3}
\]
with each inner sum nonnegative.
The individual entries \(b_{m,n}\) may be signed.
For example on the trivial group take the identity of order three with two extra ones in the first row.
All three off-diagonal pairs in \(H\) then have entry \(-1\), giving \(b_{3,3}=-6\).

For injective \(B\) the total absolute contribution to \(L_\lambda\) from
\[
           n\ge2,\qquad 1\le m\le n,\qquad n c^{-m}\ge6\log n          \tag{4}
\]
is bounded by \(k\sum_{n\ge2}n^{-2}\), for all choices of the sequence.
Here we omit the redundant positive part and take absolute values separately in \(m,n\).
On torsion-free groups the remaining signed sums can be written by (1) with integer multiplicities of powers of actual eigenvalues of finite sections.
Their required bound in (2) is not proved here.

## Argument

### Visiting exactly a prescribed set

Every translation class of finite nonempty sets has a representative meeting the identity fiber.
The graph is locally finite, so only finitely many classes of connected sets of any given size occur.
Every \(G_S\) acts freely on individual sites, hence is finite with order dividing \(|S|\).

Inclusion and exclusion in the traces of \(H_T^n\), \(T\subseteq S\), selects exactly the closed walks with visited set \(S\), each with its starting site specified.
The visited set is connected even if some steps stay at a site.
Each translation class of based walks contributes once to \(b_{m,n}\) when its support has size \(m\), since the starting site can be moved to the identity fiber in exactly one way.
Among walks with a specified representative \(S\) as visited set, the same class occurs \(|G_S|\) times.
The weights are unchanged by simultaneous translation.
This proves (1) by formal logarithms, using the ordinary finite determinant identity from differentiating the determinant and expanding \((I-zH_T)^{-1}\).
The divisibility by \(d_m(G)\) for the denominators follows at once.

For sharpness let \(F\) have order \(h\mid m\), and take \(k=m/h\).
Let \(A\) have every entry equal to \(\sum_{g\in F} g\).
It acts on every component \(Fg\times\{1,\ldots,k\}\) as the all-ones matrix of order \(m\).
Take
\[
                        H=(I+A)^*(I+A).
\]
It is positive and bounded below by the identity.
On \(j\ge1\) sites in one component the section is \(I_j+(m+2)\mathbf J_j\), with \(\mathbf J_j\) the all-ones matrix.
Its largest eigenvalue \(1+(m+2)j\) is simple and strictly increasing in \(j\).
There is just one class of connected \(m\)-sets, represented by the component over \(F\), with stabilizer \(F\).
Thus the order at \(z=(m+1)^{-2}\) in (1) is \(1/h\), meaning that the \(h\)-th power has a simple zero there.
If \(R_m^a\) is rational, then its \(h\)-th power has order \(a\), so \(h\mid a\).
This also covers \(m=1\).
Taking all \(F\) proves minimality.

### The loss on deleting sites

Only the subgroup generated by the labels is needed.
Right cosets preserve the regular laws, and all walks from the identity fiber stay in this countable subgroup.
Let \(Q=H/c\), a positive contraction since \(\|B\|\le\|B\|_{\ell^1}\).
We verify
\[
          0\le c^{-n}\big(a_n(1)-a_n(p)\big)\le k(1-p).              \tag{5}
\]
For stationary random operators on the sites use the expected sum of the diagonal entries over the identity fiber as trace.
Indeed the trace identity for two bounded equivariant fields follows by expanding the diagonal of the product, translating the intermediate site to the identity fiber and using invariance of the probability law.
Cauchy–Schwarz bounds the sum of absolute values over the intermediate positions by the product of the norm bounds per initial site.
Spectral projections and polar decompositions are equivariant by uniqueness.
This is the trace setting of [C1901](Yin_C_A1901_v1.md#statement).

For \(0\le u\le1\) take the upper spectral projections \(E,F\) on \((u,1]\) of \(Q\) and \(P_p Q P_p\).
The range of \(F\) lies in the retained space.
Projection by \(E\) is injective there on \(\operatorname{ran}F\), since a nonzero vector in that space has quadratic form for \(Q\) strictly above \(u\) times its squared norm.
Conversely the map
\[
             \xi\longmapsto (F\xi,(I-P_p)\xi)
\]
is injective on \(\operatorname{ran}E\), by the same strict inequality on retained vectors.
Polar decomposition now bounds the difference of the upper counts between zero and \(k(1-p)\).
Integration against \(nu^{n-1}\,du\) proves (5).

Integrate (5) with density \(\lambda_n p^{\lambda_n-1}\) on \(0<p<1\).
This gives exactly the weighted moment in \(L_\lambda\), with error at most \(k/(1+\lambda_n)\).
The full normalized moment \(c^{-n}a_n(1)\) is at least \(\nu\), the mass at one of \(Q\).
Thus subtracting \(\nu\) and taking the positive part preserves both comparisons with the full moment corrected by \(\nu\).
Sum with weights \(1/n\).
The expansion of \(-\log(1-x)\) on \(0\le x<1\) gives the middle expression of (2) by monotone convergence, since on the complement of the kernel \(I-Q=B^*B/c\).
For injective \(B\) the normalized retained moments are nonnegative, giving (3).

### The small visited sets

For any nonempty \(T\) on at most \(m\) sites, the principal section of \(B^*B\) is positive definite by injectivity and has integral entries.
Its determinant is at least one.
All its eigenvalues are at most \(c\), so the least is at least \(c^{1-m}\).
Hence \(Q_T\) has norm at most \(1-c^{-m}\).
The graph degree is at most \(c\), since the coefficient sum of \(B^*B\) is at most \(c\) and nonzero entries are integral.
At most \(k c^{2(m-1)}\) classes of connected \(m\)-sets occur, by rooting in the identity fiber and taking a walk along every edge of a spanning tree twice.
The trace calculation for (1) gives
\[
           c^{-n}|b_{m,n}|
                 \le k c^{2(m-1)} 2^m m \exp(-n c^{-m}).
\]
In (4) we have \(c^m\le n\), \(2^m\le n\) and the exponential is at most \(n^{-6}\).
Divide by \(n\), bound \(m/n\) and the remaining weight by one, and sum over at most \(n\) values of \(m\).
The result is at most \(k/n^2\) as required.
This last estimate uses no torsion assumption.

## Current assessment

[Selected decision](#decision-reviewed-site-denominators)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:18 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact denominator at each number of distinct sites, the torsion-free characterization, the positive series with kernel correction and all weights, and the absolutely bounded range. |
| argument | [Argument](#argument) | Visited sets by inclusion and exclusion, stabilizers and their detection, compression counts, integrated retention probabilities and the determinant estimate on small sections. |
| support | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Stationary retention and trace convention for comparison. |
| support | [C1909](Yin_C_A1909_v1.md#decision-reviewed-small-retention) | Finite-site expansions for small retention, for comparison. |
| dependency | [C1901](Yin_C_A1901_v1.md#decision-reviewed-sparse-concentration) | Trace on the equivariant random fields and the finite restriction setting. |

### Decision reviewed-site-denominators

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:22 |
| status | proved |
| reason | R2650 verifies the exact exponent, all nonnegative series estimates with kernel correction and the absolutely bounded range. Integer multiplicity refers to each power sum before the external real weights. The two-site example in the review separates a Taylor series with integer coefficients from a rational function. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact denominator at each number of distinct sites, the torsion-free characterization, the positive series with kernel correction and all weights, and the absolutely bounded range. |
| argument | [Argument](#argument) | Visited sets by inclusion and exclusion, stabilizers and their detection, compression counts, integrated retention probabilities and the determinant estimate on small sections. |
| support | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Stationary retention and trace convention for comparison. |
| support | [C1909](Yin_C_A1909_v1.md#decision-reviewed-small-retention) | Finite-site expansions for small retention, for comparison. |
| dependency | [C1901](Yin_C_A1901_v1.md#decision-reviewed-sparse-concentration) | Trace on the equivariant random fields and the finite restriction setting. |
| review | [R2650](../audits/reviews/Yin_R_A2650_v1.md#finding) | Independent full review including all support and trace conventions, both directions of the denominator claim and the series estimates. |
