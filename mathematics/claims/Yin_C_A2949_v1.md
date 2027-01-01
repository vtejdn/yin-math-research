---
author: Yin
---

# Splitting a row bounds the excess of the conditional spectral count

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route) on 1 January 2027 UTC, I tested whether a large central factor could escape all the reversed ratios of C2946.
A row split as in C1311 bounds the part of the small spectral count above a fixed fraction of one.
To keep the fraction I integrate the error from the low spectral space instead of replacing its threshold by a fixed smaller one.
The estimate on the count works even in the presence of a kernel.

## Statement

### Conditional counts

Use left convolution of any discrete group \(G\), the regular trace \(\tau\) and its sum \(\mathrm t\) on matrix diagonals.
Use the relative inverse \(Y^\dagger\) between the supports, extended by zero, and
\[
           J_T(Y)=\mathrm t\min(\log^+|Y|,T),\qquad J=J_\infty,
                  \qquad 0\le T\le\infty
\]
with zero contribution at the kernel.
Take a subgroup \(H\le G\) and a unital von Neumann subalgebra
\(\mathcal Z\subseteq\mathcal N(H)\cap Z(\mathcal N(G))\).
Use \(E_{\mathcal Z}\) for the trace preserving expectation, \(T_{\mathcal Z}=E_{\mathcal Z}\operatorname{Tr}\) on matrices and \(r_{\mathcal Z}(Y)=T_{\mathcal Z}\mathbf1_{(0,\infty)}(|Y|)\).

Let \(B\) be a bounded rectangular group von Neumann algebra matrix with \(n\ge1\) columns, and write \(B_0\) for the result of removing one row \(w\).
Put \(X=B^\dagger,\ p=\pi_{\ker B_0}\).
Write \(w=\sum_{i=1}^m w_i\) with \(m\ge2\) bounded rows, such that the rows \(w_i p\) are supported in distinct left cosets \(g_iH\), one coset per row.
Allow a part to vanish.
Write
\[
      Z=w p,\qquad S=(w_i p)_{i=1}^m,\qquad B'=\binom{B_0}{(w_i)_{i=1}^m},
\]
using vertical lists.
Suppose
\[
                 J(B_0^\dagger)+J((B')^\dagger)<\infty .
\]
Use constants depending only on the sizes, \(m\), a bound for \(\|B\|\) and a bound for this last sum.

For \(r\ge0\) put \(N(r)=T_{\mathcal Z}\mathbf1_{(0,e^{-r})}(|B|)\).
Then
\[
       \int_0^\infty \tau\left(\left(
            N(r)-r_{\mathcal Z}(Z)+\frac{r_{\mathcal Z}(S)}m
                                      \right)_+\right)\,dr=O(1),       \tag{1}
\]
\[
       \int_0^\infty \tau\big((N(r)-(1-1/m))_+\big)\,dr=O(1).          \tag{2}
\]
In (1) the positive part is taken in \(\mathcal Z\) before applying \(\tau\).
Indeed \(r_{\mathcal Z}(Z)=T_{\mathcal Z}(p-\pi_{\ker B})\le1\) and \(r_{\mathcal Z}(S)\ge r_{\mathcal Z}(Z)\).
Both estimates hold with columns in place of rows by passing to the adjoint, using the corresponding right cosets.

Use the conditional quantiles and \(D_T(B)\) of [C2946 (2)](Yin_C_A2946_v1.md#a-test-on-the-original-matrix) with this \(\mathcal Z\), using \(N(r)\) above, even for rectangular \(B\).
Then
\[
            J_T(X)/(m-1)-O(1)\le D_T(B)\le J_T(X)                     \tag{3}
\]
at every cutoff.
In particular \(m=2\) determines the whole loss up to bounded additive error.

### Conjugations in the group

Now let \(\mathcal Z\) be the entire center, still contained in \(\mathcal N(H)\).
For a scalar affiliated unit \(y\) put \(h=|y^*|\).
Suppose
\[
     n_y(r)= E_{\mathcal Z}\mathbf1_{(e^r,\infty)}(h)
                  \le N(r) \qquad(r\ge0),\qquad
                  J_T(y)\ge J_T(X)-O(1)
\]
with a common finite constant at finite cutoffs.
Then
\[
    \frac{J_T(X)}m-O(1)\ \le\ \sup_{s\in G}J_T(y^{-1}s y)
                              \ \le\ J_T(X)+J_T(y^{-1}).             \tag{4}
\]
The lower constant also uses the additive error just allowed.
There is always such a choice with \(J(y^{-1})=0\), namely the scalar
\[
                      y=\max(I,|Z^\dagger|).                         \tag{5}
\]
All additive comparisons at \(T=\infty\) use the increasing limits, without subtraction of infinities.

### Smallest failures

Take either minimum in [C1311](Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure) for torsion-free groups, with the normalization, generated group and sequence conventions there.
Let \(\Delta\) be the subgroup of elements with finite conjugacy class.
If deleting a row leaves labels generating \(H_0\) with
\[
                         H_0\Delta\ne G,                              \tag{6}
\]
use \(H=H_0\Delta\) and take \(m\) to be the number of left cosets of \(H\) occupied by this row.
Then \(m\ge2\) and (1)–(5) apply over the entire center with uniform constants on the inputs satisfying (6).
The same holds for deletion of a column, using \(B^*\).
Under integral ranks, (4) holds for **every** inverse entry \(y=X_{ji}\) of the original matrix with \(J(y^{-1})=O(1)\), even when (6) holds at a different vertex.

In particular, on any sequence of these minimal inputs and cutoffs for which \(J_T(X)\to\infty\) and \(D_T(B)=o(J_T(X))\) over the center, every single row or column deletion must eventually leave labels generating the whole group modulo \(\Delta\).
We make no claim that some deletion satisfies (6).
This leaves the determinant bounds open.

## Argument

### Restriction of the last row to the kernel

All spectral comparisons for \(T_{\mathcal Z}\) use the ordinary ones after multiplying throughout by each projection of \(\mathcal Z\), as in [C1590](Yin_C_A1590_v1.md#testing-on-smaller-central-projections).
In particular polar decomposition preserves these support traces and singular measures off zero.
A compression by contractions decreases singular counts by the contraction argument in C1312 (4).
For unbounded positive functions use increasing truncations.
The scalar forms of the conditional counts can be chosen simultaneously at all positive thresholds as in C2946, first at rational thresholds and then by normality and one-sided limits.

Put the deleted row last and write \(q=\pi_{\ker B}\le p\).
The initial support of \(Z\) is \(p-q\), since the kernel within \(p\) consists exactly of the vectors killed by \(B\).
Likewise the initial support of \(S\) is \(p-\pi_{\ker B'}\ge p-q\), proving the rank assertions.
The range of \(Z^\dagger\) is in \(p-q\), so
\[
             Z^\dagger=X B Z^\dagger
                       =X\binom{0}{Z Z^\dagger}.
\]
Applying the same argument to the split gives
\[
              S^\dagger=(B')^\dagger\binom{0}{S S^\dagger},
                         \qquad J(S^\dagger)\le J((B')^\dagger).      \tag{7}
\]
As in [C1311 (5)](Yin_C_A1311_v1.md#deleting-a-row),
\[
           (I-p)X=B_0^\dagger B_0 X,\qquad
                   pX=Z^\dagger Z X,\qquad
                   Z X=wX-w(I-p)X .
\]
Here \(B_0 X,wX\) are contractions.
Thus \((I-p)X\) and \(Z X\) have bounded \(J\).
The directed area estimate C1312 (5) applied to
\(X=Z^\dagger(Z X)+(I-p)X\) bounds the integrated excess of the upper tail of \(X\) over that of \(Z^\dagger\).

Consequently, putting \(n_Z(r)=T_{\mathcal Z}\mathbf1_{(0,e^{-r})}(|Z|)\), we have
\[
          0\le N(r)-n_Z(r),\qquad
            \int_0^\infty \tau(N(r)-n_Z(r))\,dr=O(1).                 \tag{8}
\]
The first inequality uses the factorization of \(Z^\dagger\) through \(X\) by a contraction and the reciprocal spectral laws with zero omitted.
Thus after applying the trace the positive difference already equals the directed excess used above.
In particular (5) has the claimed lower bound at every cutoff, since the nonzero singular values of \(Z^\dagger\) above one give precisely the positive logarithms in (5).

### Keeping the coefficient in the coset estimate

Adapt [C1311 (7)](Yin_C_A1311_v1.md#recovering-a-stack-of-coefficients).
For \(t=e^{-r}\), set
\[
        E=\mathbf1_{[t,\infty)}(|Z^*|),\qquad
        P=\mathbf1_{(t,\infty)}(|S|),\qquad
        A=Z |S|^\dagger P .
\]
Since \(S^*S=\sum_i (w_i p)^*w_i p\) is over \(\mathcal N(H)\), so are \(|S|,P\) and \(|S|^\dagger P\).
The \(m\) rows of \(S|S|^\dagger P\) remain on the respective left cosets.
They add to \(A\) and their stack is a partial isometry with initial projection \(P\).
Hence \(\|A\|\le\sqrt m\) and
\[
                     T_{\mathcal Z}(A^*A)=T_{\mathcal Z}(P).
\]
For the latter equality, distinct rows in the sum are orthogonal after every central cut from \(\mathcal Z\), since the cut belongs to \(\mathcal N(H)\).

Now \(EA\) has squared norm at most \(m\) and final support at most \(E\).
For the rest use \(\|(I-E)Z\|\le t\).
Taking the traces on the two orthogonal output spaces gives
\[
        T_{\mathcal Z}(P)
          \le m T_{\mathcal Z}(E)
              + t^2 T_{\mathcal Z}\big((|S|^\dagger)^2 P\big).          \tag{9}
\]
The last term has trace integral in \(dr\) at most \(n/2\).
Indeed each singular value \(a>0\) contributes
\(\int_0^\infty e^{-2r} a^{-2}\mathbf1_{\{a>e^{-r}\}}\,dr\le1/2\).
Also the trace integral of \(r_{\mathcal Z}(S)-T_{\mathcal Z}(P)\) is \(J(S^\dagger)\), with endpoints irrelevant.
As \(T_{\mathcal Z}(E)=r_{\mathcal Z}(Z)-n_Z(r)\), (9), (7) and (8) prove (1).
The rank inequalities now give (2).

### Comparing quantiles at all cutoffs

Put \(\sigma=1-1/m\ge1/2\).
Layer integration in (2) gives
\[
     \tau\int_\sigma^1 Q(u)\,du=O(1),\qquad
          \int_0^\infty\tau((N(r)-1)_+)\,dr=O(1).
\]
Indeed the first quantity integrates \((\min(N,1)-\sigma)_+\).
Thus
\[
             \tau\int_0^\sigma\min(Q(u),T)\,du
                         \ge J_T(X)-O(1).
\]
For \(D_T(B)\) keep only \(0<u<1/m\).
Subtracting \(Q(1-u)\) costs a bounded integral on this interval.
The integral of the nonincreasing truncated quantile up to \(1/m\) is at least \(1/(m-1)\) of the integral up to \(\sigma\), which proves the lower bound in (3).
Dropping the subtracted quantile and using the first unit of mass gives the upper bound.

### Selecting the lowest fraction in a conditional law

To prove (4) take \(y\) as in its hypotheses and \(L=\log^+h\).
There is a positive contraction \(b\) commuting with \(h\) such that
\[
           E_{\mathcal Z} b=1/m,\qquad \tau(b L)=O(1).              \tag{10}
\]
To see this take \(\lambda=Q_y(\sigma)\), the conditional quantile of \(L\) defined as in C2946 using \(n_y\) in place of \(N\).
The conditional mass of \(L<\lambda\) is at most \(1/m\) and that of \(L\le\lambda\) is at least \(1/m\), by the two one-sided limits of the conditional distribution, including at zero.
Choose
\[
          b=\mathbf1_{\{L<\lambda\}}+a\,\mathbf1_{\{L=\lambda\}},
\]
where the central \(a\in[0,1]\) fills the remaining mass by division by the mass of the equality set, using zero where that mass is zero.
In particular
\[
        E_{\mathcal Z}(b\mathbf1_{\{L>r\}})=(n_y(r)-\sigma)_+.
\]
At points where \(r\ge\lambda\) both sides are zero, and where \(r<\lambda\) one subtracts the entire mass of \(L\le r\) from \(1/m\).
This gives \(\tau(b L)=O(1)\) by (2).

Use the [integration in C2946 (7)](Yin_C_A2946_v1.md#passing-to-the-median) with an arbitrary projection \(f\) commuting with \(h\) in place of its low projection.
For \(A_s=h^{-1}s h,\ p_r=\mathbf1_{(e^r,\infty)}(h)\) we have
\[
                       f s p_r=(f h A_s)h^{-1}p_r.
\]
Thus for \(0<x<1\) the trace above \(x\) of \(|f s p_r|\) is at most that above \(xe^r\) of \(|f h A_s|\) by contraction on the right after rescaling.
Integrating in \(0<r<T\) costs at most \(J_T(f h A_s)+\log(1/x)\) by shifting the logarithmic interval and using scalar mass one.
Integrate next against \(2x\,dx\) on \((0,1)\) to obtain the squared Hilbert norm of the contraction on the left before integration in \(r\).
Since \(J_T(f h A_s)\le J(f h)+J_T(A_s)\) by the common cutoff product bound of C2946, this gives
\[
         \tau\big(\min(L,T)s^* f s\big)
                    \le \tau(f L)+J_T(A_s)+1/2 .
\]
Use finite \(T\) first.
Integrate this inequality over \(f=\mathbf1_{(v,1]}(b)\), \(0<v<1\).
Thus the same inequality holds with \(b\) replacing \(f\), including the **weighted** cost \(\tau(b L)\) at the atom.

By C125 v2 the closed convex hull in trace Hilbert norm of all \(s^* b s\) contains \(E_{\mathcal Z} b=I/m\), since here \(\mathcal Z\) is the entire center.
Taking the supremum and using (10) gives
\[
                J_T(y)/m\le \sup_s J_T(A_s)+O(1).
\]
The product \(A_s\) is unitarily conjugate to \(y^{-1}s y\) by polar decomposition.
The upper bound follows from the same product inequality and \(n_y\le N\).
This proves (4).

### Applying the deletion test

For the normalized matrix in C1311, \(H_0\) carries \(B_0\), hence also \(p\) by spectral calculus.
The center is contained in \(\mathcal N(\Delta)\) by constancy of square-summable Fourier coefficients on conjugacy classes, as in C399 v4.
The subgroup \(\Delta\) is characteristic, so \(H=H_0\Delta\) is a subgroup.
When (6) holds the deleted row has a label outside \(H\), since the labels generate \(G\).
It also has an identity label by the tree normalization.
Its parts on the distinct occupied cosets therefore give \(m\ge2\), and multiplication by \(p\) on the right preserves their cosets.
Deletion and splitting both strictly decrease the pair of C1311.
There are only finitely many partitions of the fixed edge list, so the two relative inverse bounds hold with precisely the uniformity required.

On applying this to \(B^*\), the conditional counts \(N\) agree by the conditional polar decomposition comparison.
Under integral ranks C1312 (1)–(2) and the [conditional comparison of C2946](Yin_C_A2946_v1.md#comparing-the-two-conditional-distributions) give the entry hypotheses of (4), with \(J(y^{-1})=O(1)\), for every entry of the original inverse, using that same \(N\).
Finally a bounded number of edges gives a bound for \(m\) in (3).
Thus the asserted negligible ratio on a sequence precludes (6) at every vertex eventually.

## Current assessment

[Selected decision](#decision-reviewed-conditional-row-split)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T19:56 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional spectral count above the rank threshold for a split row, cutoff quantiles, scalar conjugations and applications to each choice of a smallest failure. |
| argument | [Argument](#argument) | Relative inverse after deletion, orthogonal cosets conditional on the center, integration of the discarded squared norm, filling a conditional atom by spectral projections and conjugation averaging. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Minimal pair, row deletion, splitting by cosets and the orthogonality argument for recovering a stack. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Directed area comparison and estimates for individual entries under integral ranks. |
| dependency | [C2946](Yin_C_A2946_v1.md#decision-reviewed-reversed-ratios) | Conditional quantiles, ordered counts at an entry, the product comparison at a common cutoff and the projection integral. |
| dependency | [C125 v2](Yin_C_A0125_v2.md#decision-half-kernel-mixing) | Conjugation averaging to the center by the least norm argument. |
| support | [C1590](Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Spectral comparisons on arbitrary central projections. |
| support | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Central Fourier support on the subgroup of finite conjugacy classes. |

### Decision reviewed-conditional-row-split

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:01 |
| status | proved |
| reason | The coset estimate controls the conditional rank excess after integration of the discarded squared norm. Averaging the spectral cuts of the fractional choice at an atom gives the coefficient \(1/m\) in (4). The estimates use the deletion and split bounds, independently of integral ranks except for the conclusion about every inverse entry. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional spectral count above the rank threshold for a split row, cutoff quantiles, scalar conjugations and applications to each choice of a smallest failure. |
| argument | [Argument](#argument) | Relative inverse after deletion, orthogonal cosets conditional on the center, integration of the discarded squared norm, filling a conditional atom by spectral projections and conjugation averaging. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Minimal pair, row deletion, splitting by cosets and the orthogonality argument for recovering a stack. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Directed area comparison and estimates for individual entries under integral ranks. |
| dependency | [C2946](Yin_C_A2946_v1.md#decision-reviewed-reversed-ratios) | Conditional quantiles, ordered counts at an entry, the product comparison at a common cutoff and the projection integral. |
| dependency | [C125 v2](Yin_C_A0125_v2.md#decision-half-kernel-mixing) | Conjugation averaging to the center by the least norm argument. |
| support | [C1590](Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Spectral comparisons on arbitrary central projections. |
| support | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Central Fourier support on the subgroup of finite conjugacy classes. |
| review | [R2939](../audits/reviews/Yin_R_A2939_v1.md#finding) | Independent review of the entire result, including the conditional counts, the finite cutoff constants and the application to each minimum. |
