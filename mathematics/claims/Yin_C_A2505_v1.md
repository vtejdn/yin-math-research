---
author: Yin
---

# Recovering an integral polynomial from one path and a near-minimal norm

I studied the remaining cancellations in [S49](../strategies/Yin_S_A0049.md#route) for Yin on 30 December 2026 UTC.
The all-pairs conditions in [C2500](Yin_C_A2500_v1.md#statement) lead to a periodic graph.
For the determinant problem it suffices to obtain a polynomial with integral value and norm at most two.
One long segment now suffices, with a threshold independent of the dimension.
There is also a spectral conclusion requiring no path hypothesis.

## Statement

Take a bounded real symmetric operator \(A\) with integer entries in an orthonormal basis of arbitrary positive dimension.
Let \(K=\sigma(A)\), \(H\ge\max(1,\|A\|)\), and let \(P\) be a real monic polynomial of degree \(d\ge1\) satisfying
\[
                        \|P(A)\|\le2+\eta,\qquad \eta\ge0.            \tag{1}
\]

### The full inverse image

Suppose \(K\) is infinite.
Then \(\|P(A)\|\ge2\).
Put \(r=1+\eta/2\) and \(L=\operatorname{diam}K\).
The full complex inverse image \(E=P^{-1}([-2r,2r])\) contains \(K\).
For every \(z\in E\) and integer \(n\ge2\),
\[
 \operatorname{dist}(z,K)\le
             \frac{(1+v)D+v L}{1-v},\qquad
       v=\sqrt{1-r^{-n}},\quad D=(4\pi r/n)^{1/d}.                     \tag{2}
\]
In particular the Hausdorff distance is \(O_{d,H}(\eta^{1/(d+2)})\) as \(\eta\downarrow0\).
At \(\eta=0\) the spectrum is exactly \(P^{-1}([-2,2])\), with all preimages real.

If a real monic polynomial \(Q\) of the same degree satisfies \(\|Q(A)\|\le2\), then
\[
                         \|P(A)-Q(A)\|\le (2d-1)\eta.                 \tag{3}
\]
Thus at equality such a monic polynomial is unique.
The coefficient \(2d-1\) is best possible even on the two-sided line.

### Recovering integer coefficients

There is no infinitude assumption in the following test.
In the graph of nonzero off-diagonal entries suppose there are sites \(x_i\), \(-2m\le i\le2m\), with integer \(m\ge1\) and
\[
  \operatorname{dist}(x_i,x_j)=d|i-j|,\qquad
                   (A^d)_{x_i,x_{i+1}}\ne0\quad (-2m\le i<2m).       \tag{4}
\]
Define
\[
  \Delta=(4\eta+\eta^2)\frac{2m^2+1}{3m}+\frac2m,\qquad
                          M=(1+H^d)^d-1.
\]
If
\[
                            \eta+M\sqrt{\Delta}<0.006,                \tag{5}
\]
then one can construct a monic \(Q\in\mathbb Z[t]\) of degree \(d\) such that, writing \(p_j,q_j\) for the corresponding coefficients,
\[
                 \|Q(A)\|\le2,\qquad
            \sum_{j<d}H^j|p_j-q_j|\le M\sqrt{\Delta}.                 \tag{6}
\]
Only the sites \(x_0,x_1\) and entries within distance \(d\) of those sites are needed to construct \(Q\).
If \(K\) is infinite then (3) applies, giving \(P=Q\) at \(\eta=0\).

For every \(H,d\) one can choose \(m\) and then a positive tolerance \(\eta\) so (5) holds.
The test (4) follows if a single entry of \(A^N\) at distance \(N=4md\) is nonzero.
Consequently, if (1) and (5) hold but no monic integral polynomial as in the norm bound of (6) exists, every nonzero entry of \(A^l\) lies at distance at most
\[
                             l-\lfloor l/N\rfloor                    \tag{7}
\]
for every \(l\ge1\).

For commuting selfadjoint matrices in \(M_k(\mathbb ZG)\) over any discrete group \(G\), impose (1), (4) and (5) separately on each, with possibly different parameters.
Then the determinant sign with independent sofic coefficients, division closure with independent free letters and, for torsion-free \(G\), integer ranks and uniform power bounds of [C2503](Yin_C_A2503_v1.md#group-matrices) hold.
For one such matrix \(A\), the entire law and logarithmic lower bound of [C2498 (4)–(6)](Yin_C_A2498_v1.md#one-polynomial) hold with \(Q\) from (6).

## Argument

For the classical background on real sets see [Christiansen, Simon and Zinchenko](../audits/literature/CSZ20/readme.md#yin), (1.4) and Theorem 1.1 on p. 2 and (2.10) on p. 5.
At capacity one these give the norm lower bound and the full inverse image in the exact case.
For the interval constant in (3) see [Kroó and Pinkus](../audits/literature/KP10/readme.md#yin), Theorem 1.4 and p. 29 citing Cline.
I use both references for attribution and give direct arguments below, including the integer operator step, the quantitative approximation in (2) and the uniform constant over all the inverse images here.

### A lower bound from new positions

For infinite \(K\), no monic real polynomial \(f\) of degree \(h>0\) can have \(\|f(A)\|<2\).
Indeed choose \(0<s<1\) with \(\|f(A)\|\le2s\).
Write \(C_j(z+z^{-1})=z^j+z^{-j}\) for the monic cosine polynomials for \(j\ge1\), obtained by the recurrence starting at \(C_0=2,C_1(t)=t\).
Then
\[
              t^i s^j C_j(f(t)/s),\qquad 0\le i<h,\quad j\ge1,
\]
is monic of degree \(l=i+hj\) and has norm at most \(2H^i s^j\) on \(K\).
This is less than one for all large \(l\).
At an entry where all lower powers of \(A\), starting with \(I\), vanish, the value there at \(A\) is the integer entry of \(A^l\), which must therefore vanish as well.
Hence every column of all powers is supported within a fixed graph radius of its initial site.
The vertex degrees are bounded by \(H^2\).
Each cyclic subspace generated by a basis vector is thus contained in a coordinate subspace of uniformly bounded dimension and is invariant for the corresponding compression.
The finite compressions are symmetric integral matrices with entries bounded by \(H\), so have just finitely many possible eigenvalues in total.
A polynomial annihilating them all annihilates \(A\) on the basis, contradicting infinitude.

### Missing roots

On \(K\), \(F=r^n C_n(P/r)\) is monic of degree \(dn\) and has norm at most \(2r^n\).
The \(n\) levels \(2r\cos((2j-1)\pi/(2n))\), \(1\le j\le n\), have two distinct members within \(4\pi r/n\) of \(P(z)\).
Indeed the angles form a mesh of width \(\pi/n\), with a half step at each end.
For either such level \(s\), the product of the distances from \(z\) to the \(d\) roots over \(s\) is \(|P(z)-s|\).
Thus \(F\) has two different roots within \(D\) of \(z\).

Write \(\delta=\operatorname{dist}(z,K)\) and suppose \(\delta>D\), as otherwise (2) holds already.
If either root is nonreal, take that root and its conjugate.
Otherwise use both real roots.
The monic quadratic \(g\) with those roots divides \(F\), and on \(K\)
\[
                     (\delta-D)^2\le g\le(L+\delta+D)^2 .
\]
For conjugate roots this follows by equal distances to real points.
For two real roots no point of \(K\) can be between them since the disk is convex.
The monic polynomial \(F-(\delta-D)^2 F/g\) must have norm at least two on \(K\).
Hence
\[
           2\le2r^n\left(1-\frac{(\delta-D)^2}{(L+\delta+D)^2}\right).
\]
Solving for \(\delta\) gives (2).
For small positive \(\eta\) choose \(n=\lceil\eta^{-d/(d+2)}\rceil\) and use \(1-r^{-n}\le n\eta/2\).
For \(\eta=0\) let \(n\) tend to infinity.

### A sharp error bound on the spectrum

Suppose now that \(Q\) is as in (3).
By the preceding argument its full inverse image of \([-2,2]\) equals \(K\).
Write \(h=P-Q\) of degree at most \(d-1\).
Over \(s\in[-2,2]\) list the \(d\) roots \(t_i\) of \(Q(t)=s\) with multiplicity.
Then
\[
         a=\frac1d\sum_i h(t_i)\quad\text{is constant in }s,
    \qquad V(s)=\sum_i(h(t_i)-a)^2\quad\text{is affine in }s .
\]
Indeed the power sum of order \(j\) in the roots is polynomial in the elementary symmetric functions and weighted homogeneous of weight \(j\) by scaling the roots.
Only the elementary symmetric function of weight \(d\) involves \(s\), and only linearly.
Here the powers in the mean have order below \(d\) and those in the second moment have order below \(2d\).

At \(s=2\) all \(h(t_i)\le\eta\), and at \(s=-2\) all \(h(t_i)\ge-\eta\), so \(|a|\le\eta\).
At the first endpoint the numbers \(\eta-h(t_i)\) are nonnegative and sum to \(d(\eta-a)\).
Bounding their sum of squares by the square of this sum gives
\[
          V(2)\le d(d-1)(\eta-a)^2,\qquad
          V(-2)\le d(d-1)(\eta+a)^2
\]
where the second bound follows by negation.
It follows that \(V(s)\le d(d-1)(\eta+|a|)^2\) throughout.
Since the deviations sum to zero, each squared deviation is at most \((d-1)V(s)/d\) by Cauchy–Schwarz, also true for \(d=1\).
This gives (3) and uniqueness since \(K\) is infinite.

For sharpness take \(A\) equal to the adjacency operator of the two-sided line, so \(K=[-2,2]\), and set
\[
      Q=C_d,\qquad h=-1-\sum_{j=1}^{d-1} C_j,\qquad P=Q+\epsilon h
                           \quad(\epsilon>0).
\]
Here \(\|h\|_K=2d-1\), attained at \(2\) with negative sign.
At the other extremal points \(t_l=2\cos(l\pi/d)\), \(1\le l\le d\), one has \(h(t_l)=(-1)^l\) by summing the powers of \(e^{il\pi/d}\) from zero to \(2d-1\).
Hence \(\|P\|_K=2+\epsilon+o(\epsilon)\).
Indeed these points give the lower bound and every limit of maximizing points is extremal for \(Q\), with \(\operatorname{sgn}(Q)h\le1\) at all such points.
Taking \(\eta=\|P\|_K-2\) proves sharpness.

### Determining the integer coefficients

Set \(B=P(A)\).
Along (4) its consecutive entries equal those of \(A^d\), hence have absolute value at least one.
All more distant entries on the segment vanish.
Switch signs on these sites so the consecutive entries become positive.
Using \(u_j=(1-|j|/m)_+\), apply \(B\) to the vector with entries \(u_j\) on the switched vectors at \(x_{2j}\).
At each intermediate site \(x_{2j+1}\) the output has absolute value at least \(u_j+u_{j+1}\).
Throughout the open ball of radius \(d\) at \(x_0\) the only contribution comes from \(x_0\), by the triangle inequality and propagation of at most \(d\).
Let \(D_0\) be the coordinate projection onto this ball.
As in [C2503 (4)](Yin_C_A2503_v1.md#detecting-the-center),
\[
 \begin{split}
   (2+\eta)^2 N &\ge 4N-2/m+\|D_0 B e_{x_0}\|^2,\\
                          N&=(2m^2+1)/(3m).
 \end{split}
\]
If \(c=(A^d)_{x_1,x_0}\) in the original basis has absolute value at least two, the square at \(x_1\) alone adds at least three above the comparison, since \(u_0=1\).
By (5) we have \(\Delta<1\), forcing
\[
                            |c|=1,\qquad
                   \|D_0 B e_{x_0}\|\le\sqrt{\Delta}.
\]

Return to the original basis.
For \(0\le j<d\), let \(E_j\) select the sites at distances \(j,d-j\) from \(x_0,x_1\), respectively.
Put \(a_{ji}=(A^{d-j} E_j A^i)_{x_1,x_0}\).
These integers are zero for \(i<j\), equal to \(c\) for \(i=j\) since all contributing walks are shortest, and bounded in modulus by \(H^{d-j+i}\).
Moreover
\[
       \left|\sum_{i=j}^d a_{ji}p_i\right|
          =|(A^{d-j}E_j B)_{x_1,x_0}|\le H^{d-j}\sqrt\Delta .
\]
Starting with \(q_d=1\), solve \(\sum_{i=j}^d a_{ji}q_i=0\) in descending order.
This uses only entries in the indicated balls and gives integers since \(c=\pm1\).
Subtraction yields
\[
       H^j|p_j-q_j|\le H^d\left(\sqrt\Delta+
                               \sum_{j<i<d}H^i|p_i-q_i|\right).
\]
Adding the tail on both sides, or iterating with \(\sqrt\Delta\) included, gives the coefficient estimate in (6).
Now \(\|Q(A)\|<2.006\) by (1) and (5).
It is a symmetric integral operator, so the separate norm assertion of [C2503](Yin_C_A2503_v1.md#diameter) gives (6).

### Propagation and applications

For \(\eta=0\) the left side in (5) tends to zero as \(m\to\infty\).
Fix a sufficiently large \(m\) and use continuity for small positive tolerance.
At distance \(4md\), a nonzero entry of \(A^{4md}\) has a surviving product when factored into \(4m\) copies of \(A^d\).
Distances of consecutive sites are at most \(d\), so equality in the full distance forces (4) throughout.
If (6) is impossible the propagation of \(A^N\) thus drops to at most \(N-1\).
Writing \(l\) in blocks of \(N\) and a remainder proves (7) by the triangle inequality.

For a group matrix the entries on the standard basis are the collected group coefficients, so \(Q(A)\in M_k(\mathbb ZG)\).
This gives the exact input of [C2498](Yin_C_A2498_v1.md#one-polynomial) for the single law.
Each commuting input also meets [C2503 (2)](Yin_C_A2503_v1.md#group-matrices) with integer center zero, so all of the stated conclusions apply with the same uniformity.

## Current assessment

[Selected decision](#decision-reviewed-one-segment)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:32 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All spectral, polynomial, path and group matrix conclusions, including the sharp factor and propagation. |
| argument | [Argument](#argument) | Whole proof including the new-position argument, two roots, affine variance, local coefficients and propagation. |
| dependency | [C2503](Yin_C_A2503_v1.md#decision-reviewed-diameter) | Norm gap for the recovered integer matrix and group conclusions for the commuting family. |
| dependency | [C2498](Yin_C_A2498_v1.md#decision-reviewed-branch-weights) | Single law, arithmetic and logarithmic lower bound with the recovered polynomial. |
| support | [C2500](Yin_C_A2500_v1.md#statement) | Comparison with the all-pairs assumptions for a graph classification. |
| support | [CSZ20](../audits/literature/CSZ20/readme.md#yin) | Schiefermayr inequality and Totik equality theorem in the capacity-one case, proved here at the needed scope. |
| support | [KP10](../audits/literature/KP10/readme.md#yin) | Secondary attribution of the sharp constant on the interval, proved here. |

### Decision reviewed-one-segment

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:35 |
| status | proved |
| reason | A missing pair of roots would lower the monic norm. The sums on the fibers give the sharp stability factor, and the triangular system on one path gives integer coefficients within the norm gap. R2479 verifies the proof and both attributions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All spectral, polynomial, path and group matrix conclusions, including the sharp factor and propagation. |
| argument | [Argument](#argument) | Whole proof including the new-position argument, two roots, affine variance, local coefficients and propagation. |
| dependency | [C2503](Yin_C_A2503_v1.md#decision-reviewed-diameter) | Norm gap for the recovered integer matrix and group conclusions for the commuting family. |
| dependency | [C2498](Yin_C_A2498_v1.md#decision-reviewed-branch-weights) | Single law, arithmetic and logarithmic lower bound with the recovered polynomial. |
| support | [C2500](Yin_C_A2500_v1.md#statement) | Comparison with the all-pairs assumptions for a graph classification. |
| support | [CSZ20](../audits/literature/CSZ20/readme.md#yin) | Schiefermayr inequality and Totik equality theorem in the capacity-one case, proved here at the needed scope. |
| support | [KP10](../audits/literature/KP10/readme.md#yin) | Secondary attribution of the sharp constant on the interval, proved here. |
| review | [R2479](../audits/reviews/Yin_R_A2479_v1.md#finding) | Independent inspection of the full statement and argument, mathematical input interfaces and exact attribution passages. |
