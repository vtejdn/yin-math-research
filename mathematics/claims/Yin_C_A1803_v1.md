---
author: Yin
---

# Conditional drift of sparse logarithms at the reciprocal relation scale

Suppose two connected subgroups of a fixed torus have the same short character relations.
There is one coupling of their Haar laws such that a sparse logarithm has both small conditional drift and a small probability of large jumps.
The drift, the second moment and even the cost of large jumps with a small exponential weight are bounded by the reciprocal of the relation length.
In particular the bound for the difference of the means has no logarithmic loss.

I obtained the estimates on 24 December 2026 UTC along [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The conditional test of [C1798](Yin_C_A1798_v1.md#a-coupling-by-short-characters) now transfers a symmetric second difference.
The gain comes from [the relative translation tails of C1802](Yin_C_A1802_v1.md#statement).

## Statement

Let \(G_1,G_2\) be closed connected subgroups of \(\mathbb T^r\), \(r\ge1\), \(\mathbb T=\mathbb R/\mathbb Z\).
Suppose they agree on which characters of \(\ell^1\) length at most \(N\ge2\) are trivial.
Write
\[
           f(y)=c_0+\sum_{a=1}^r c_a e^{2\pi i y_a},
                     \qquad F=\log|f|.
\]
Combine equal characters and normalize the largest resulting coefficient modulus to one.
The grouping is common by the tests of length two.

There is a coupling of the Haar laws, independent of \(f\), such that for \(Y_i\) the two points and \(\Delta=F(Y_2)-F(Y_1)\),
\[
            \sum_{i=1,2}\mathbb E\big|\mathbb E(\Delta\mid Y_i)\big|
                +\mathbb E\big(e^{a_r|\Delta|}-1-a_r|\Delta|\big)
                              \le C_r/N                             \tag{1}
\]
for some \(a_r>0\).
In particular \(|\mathbb E\Delta|\le C_r/N\).
We also have
\[
             \mathbb E|\Delta|^p\le C_{r,p}/N\quad (1<p<\infty),
                 \qquad \mathbb E|\Delta|\le C_r\log(2N)/N.          \tag{2}
\]
One real trigonometric polynomial \(P\) supported on length at most \(N\) satisfies simultaneously
\[
             \max_i\|P\|_{L^\infty(G_i)}\le C_r\log(2N),\qquad
             \max_i\|P-F\|_{L^p(G_i)}^p\le C_{r,p}/N
                                       \quad(1\le p<\infty).          \tag{3}
\]
The assertions include the case \(G_1=G_2\).

## Argument

Keep a single representative of each combined class, using the constant where available.
A monomial presents no difficulty.
The uniform sublevel estimate [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) gives
\[
              |f|\le r+1,\qquad \Pr(F<-t)\le C_r e^{-t/r}
                                  \quad(t\ge0)                       \tag{4}
\]
on either group, since each has torsion-free character group.
We will use
\[
                      \gamma=1/(4r),\qquad \eta=\gamma/2 .
\]
For \(N\) bounded in terms of \(r\) take independent sampling and \(P=0\), using (4) and taking \(a_r=\eta\).
Henceforth take \(N\) sufficiently large depending only on \(r\).

### A fixed kernel and two conditional moments

Choose an integer \(q\) depending only on \(r\) with \((2q-r)\eta>2\).
Set \(m=\lfloor N/(2rq)\rfloor\) and
\[
          K(v)=\prod_{a=1}^r
               \left|\frac1m\sum_{j=0}^{m-1}e^{2\pi i jv_a}\right|^{2q}.
\]
It is nonnegative, even, bounded by one and supported in Fourier length at most \(N/2\).
Let \(G,G'\) be either ordered pair of the two groups, allowing repetitions.
Use the joint law \(K(y'-y)\,dy\,dy'/Z\) on \(G\times G'\), with \(Z=\int_G K\) and Haar probabilities.
By [C1798 (5)](Yin_C_A1798_v1.md#a-coupling-by-short-characters) the normalization is common and positive, both marginals are Haar, and for each fixed \(y\in G\) the conditional expectation of any trigonometric polynomial of length at most four in \(y'-y\) equals its integral against \(K(v)\,dv/Z\) on \(G\).
Indeed multiplying by \(K\) uses only the common character tests.

Put \(A=|f|^2\) and for \(A(y)>0\) write
\[
       D(v)=\frac{A(y+v)-A(y)}{A(y)},\qquad S(v)=D(v)+D(-v),
                  \qquad U=D(y'-y).
\]
The dependence of these polynomials on \(y\) causes no restriction.
Using the first and second conditional moments and evenness on the original group gives
\[
        |\mathbb E(U\mid y)|+\mathbb E(U^2\mid y)
          \le H(y):=Z^{-1}\int_G K(v)
                      \big(\tfrac12 |S(v)|+D(v)^2\big)\,dv.           \tag{5}
\]
The square has length at most four.

Here conditional integrals involving \(U\) are taken at fixed \(y\) with \(A(y)>0\).
They are finite there, and we will not need integrability of \(H\) itself.

### Distribution of the conditional bound

With \(\delta(v)\) the maximum coordinate distance to zero let \(B(t)=\{v\in G:\delta(v)\le t\}\).
The kernel is bounded below by \(c_r>0\) on \(B(1/(10m))\) and above by \(C_r(1+m\delta(v))^{-2q}\).
The lower bound uses the real parts of the summands, and the upper bound follows from the geometric sum in a largest coordinate.
By covering the ambient cube by smaller cubes, as in [C1801](Yin_C_A1801_v1.md#approximation-on-one-group),
\[
                  |B(2^j/m)|\le C_r 2^{jr}|B(1/(10m))|
                           \qquad(j\ge0)
\]
for Haar measure on \(G\).
In particular, writing \(\kappa=2q-r\), the mass under the normalized kernel of the annulus \(2^{j-1}/m<\delta(v)\le2^j/m\) is at most \(C_r 2^{-\kappa j}\) for \(j\ge1\).
Use \(B(1/m)\) for \(j=0\).

On \(B(2^j/m)\) choose a set \(V_j\) of at most \(C_r\) points, independent of \(y\), such that the supremum of any trigonometric polynomial of length at most two on this ball is at most \(C_r\) times its largest modulus on \(V_j\).
This is the maximal evaluation determinant construction of [C1798 (6)](Yin_C_A1798_v1.md#controlling-the-change-by-a-fixed-finite-set-of-translations).
Applying it to \(S,D\) gives
\[
           H(y)\le C_r\sum_{j\ge0}2^{-\kappa j} H_j(y),\qquad
           H_j(y)=\max_{v\in V_j}(|S(v)|+D(v)^2).
\]
For each point of \(V_j\) the translation length on the retained characters is at most \(2^j/m\).
Thus [C1802 (2)](Yin_C_A1802_v1.md#statement) and a union bound give
\[
       \Pr(H_j>t)\le C_r (2^j/m)\max(t^{-1/2},t^{-\gamma})
                                                 \qquad(t>0).
\]
If there are fewer than \(r+1\) terms, we may weaken the exponent for \(t\ge1\) to \(\gamma\).
If \(H>t\), some \(H_j\) exceeds \(c_r 2^{(\kappa-1)j}t\), with \(c_r>0\) chosen small since \(\sum_j 2^{-j}=2\).
Summing the last estimate yields
\[
                   \Pr(H>t)\le \frac{C_r}{N}
                                 \max(t^{-1/2},t^{-\gamma})           \tag{6}
\]
because \((\kappa-1)\gamma>1\) and \(m\) is comparable to \(N\) for fixed \(r\).

### Conditional drift and the jump costs

Write \(W=F(y')-F(y)\), so \(2W=\log(1+U)\) almost surely.
By concavity and (5),
\[
                    (\mathbb E(W\mid y))_+
                                     \le\tfrac12\log(1+H(y)).
\]
The right side has mean at most \(C_r/N\) by integrating (6) against \(dt/(1+t)\).
Taking the two orders of the same coupling bounds \(|\mathbb E W|\) by \(C_r/N\).
Using \(|b|=2b_+-b\) for each conditional mean proves the drift bound in (1).

The conditional probability of \(W>x>0\) is at most
\(\min(1,H(y)/(e^{2x}-1)^2)\) by (5).
For \(a>0\), (6) gives
\[
       \mathbb E\min(1,H/a)=a^{-1}\int_0^a\Pr(H>t)\,dt
                            \le (C_r/N)\max(a^{-1/2},a^{-\gamma}).
\]
Thus using both orders again we have
\[
              \Pr(|W|>x)\le \frac{C_r}{N}
                        \begin{cases}
                                x^{-1},&0<x\le1,\\
                                e^{-4\gamma x},&x\ge1 .
                        \end{cases}                                 \tag{7}
\]
Integration against the derivative of \(e^{\eta x}-1-\eta x\), which vanishes at zero, gives the exponential estimate in (1).
Integration against \(p x^{p-1}\) gives (2) for \(p>1\).
For \(p=1\) use probability at most one below \(1/N\).

### A common approximation

Use the real polynomial
\[
                       P(y)= Z^{-1}\int_{G_1}K(y'-y) F(y')\,dy'.
\]
For \(y\) on either group, \(P(y)-F(y)\) is a conditional drift just estimated, giving the \(L^1\) assertion in (3).
Conditional Jensen and (2) give all the higher moment assertions.
The Fourier length follows from the kernel.
Finally the conditional density is at most \(1/Z\le(2N+1)^r\), since the nonnegative Fourier coefficients of \(K\) sum to one, its constant coefficient is a largest one and is included in \(Z\).
Together with (4), integration of the conditional lower tail, bounded by \(\min(1,C_r(2N+1)^r e^{-t/r})\), gives the asserted supremum bound.

## Current assessment

[Selected decision](#decision-reviewed-conditional-drift)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:46 |
| status | open |
| reason | The signed cancellation, uniformity of the distribution bound and conditional estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform conditional drift, exponential jump cost and common approximation at reciprocal relation length. |
| argument | [Argument](#argument) | Transfer a signed first moment and a second moment, control symmetric differences on successive balls and sum their relative distribution bounds. |
| dependency | [C1802](Yin_C_A1802_v1.md#decision-initial) | Relative tail (2) at each of a bounded number of fixed translations per ball. |
| dependency | [C1798](Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Conditional test (5) and the finite norming construction (6). |
| dependency | [C1801](Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Haar measure comparison for two concentric balls in the image subgroup. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4) on the two restrictions after the common grouping. |

### Decision reviewed-conditional-drift

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:49 |
| status | proved |
| reason | I accept the proof. A signed first moment uses the even kernel after transfer to the original group, and the relative tails then sum over the annuli without an extra logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform conditional drift, exponential jump cost and common approximation at reciprocal relation length. |
| argument | [Argument](#argument) | Transfer a signed first moment and a second moment, control symmetric differences on successive balls and sum their relative distribution bounds. |
| dependency | [C1802](Yin_C_A1802_v1.md#decision-reviewed-relative-translations) | Relative tail (2) at each of a bounded number of fixed translations per ball. |
| dependency | [C1798](Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Conditional test (5) and the finite norming construction (6). |
| dependency | [C1801](Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Haar measure comparison for two concentric balls in the image subgroup. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4) on the two restrictions after the common grouping. |
| review | [R1765](../audits/reviews/Yin_R_A1765_v1.md#finding) | Independent inspection of the full statement and all conditional and distributional estimates, including the invoked initial relative translation bound. |
