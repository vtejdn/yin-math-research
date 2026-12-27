---
author: Yin
---

# A second normalization for sparse Bernoulli rows

<a id="scope"></a>
## Quantiles of the full response

In [the singular problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators), the [full-equation comparison](../claims/Yin_C_F0724_v1.md#statement) includes pure Bernoulli laws with common \(p=d_n/n,\ n^\delta\le d_n\le n/2\) for any fixed \(0<\delta<1\).
The following calculation developed for Yin on 2026-12-27 retains a different normalization from the construction of that comparison.
Its additional order statistic bound (6) below could matter when the sampling scale is reduced.
It has not received independent review.

Use the [stack, sources and scalar estimate (2)](../claims/Yin_C_F0724_v1.md#system) and [the restoration (5)](../claims/Yin_C_F0724_v1.md#integer), with \(\nu=0\) and a bounded alphabet.
Write \(Y_i\) for \(Y_i^\circ\) there.
There are at most \(K\) integer coordinates for a fixed \(K\), each bounded by \(n^{t_0}\).
Indeed for a common parameter decompose the letters into their indicator matrices, the deterministic sign matrices for centering and the scalar coefficients, and use products of these integer matrices on the bounded support of the sources.
The error bound in (5) is a fixed power of \(n\).
The [paired rows](../claims/Yin_C_F0724_v1.md#pairs) give the direct shrinking argument in this case.

<a id="normalization"></a>
## Comparing two order statistics before taking a fresh rectangle

We now derive [the normalization (J)](../claims/Yin_C_F0719_v1.md#normalize) for any fixed \(0<\kappa'<\delta\), without an augmented Gram determinant.
Fix the failure support bound \(k_0\).
Remove from \(O'\) the set \(S\) of \(\lfloor\tau n\rfloor\) failed centers used in [the exact correction](../claims/Yin_C_F0715_v1.md#levels) and all their assigned leaves.
Choose \(\tau,\epsilon>0\) small enough that
\[
                (1+k_0)\tau+(D+K+2)\epsilon<\min(\Delta/8,\beta/2).
\]
Whenever deleting at most \(\lfloor\epsilon n\rfloor\) sites reduces the span of the remaining \(Y_i\) or that of the remaining \(w_{ij}\), do so.
At most \(K+D\) deletions of sets are possible.
Write \(E\) for the survivors and \(B\) for the resulting complex span of the \(w_{ij}\).
It contains \(\mathscr U\) by (2) and annihilators.
Write \(r=\dim B\), positive for a nonzero target as in the stacked test.

For \(1\le k\le\lfloor\epsilon n\rfloor\) let \(Q_k(\lambda)\) be the \(k\)-th largest value of \(\max_j|\lambda w_{ij}|\) over \(i\in E\), on rows of \(B\).
It is continuous, homogeneous in modulus and positive on nonzero rows by the stopping rule.
For every such \(k\),
\[
  e^{-3(\log n)^3}\|\lambda|_{\mathscr U}\|\le Q_k(\lambda),
                 \qquad Q_1(\lambda)\le n^{C_6} Q_k(\lambda).          \tag{6}
\]
The first inequality follows from (2) after the deletions.
For the second, normalize \(Q_k=1\) and extend the row arbitrarily to the full space.
At all but fewer than \(k\) sites in \(E\) every \(|\lambda w_{ij}|\) is at most one.
Including the previous deletions still gives the premise of (5).
The good sites span every \(Y_i\) on \(E\) by the stopping rule.
Choose a basis among their integer columns.
Each other column on \(E\) has coefficients in this basis bounded by \(n^{O(1)}\) by Cramer's rule on a nonsingular integer minor of order at most \(K\).
Hence for each letter the term \(tY_i\) from (5) is polynomially bounded everywhere on \(E\), since it is so on the basis.
The zero span is immediate.
This proves (6).

In fixed orthonormal coordinates on \(B\) let \(D_k\) be the maximum absolute determinant of \(r\) rows with \(Q_k\le1\) on each row.
Compactness gives the maximum, and (6) gives \(D_1\le D_k\le n^{r C_6}D_1\), with \(D_1>0\).
Starting at \(k=\lceil n^{1-\kappa'/2}\rceil\), multiply successive indices by \(2r\) while they remain at most \(\lfloor\epsilon n\rfloor\).
There are at least \(c\log n\) steps eventually.
Some adjacent indices \(k,2rk\) therefore satisfy \(D_{2rk}/D_k\le C\) with \(C\) independent of \(n\).

Take the maximizing matrix \(A_0\) for \(D_k\).
Replacing any row by \(z A_0/Q_{2rk}(z A_0)\) for \(z\ne0\) gives
\[
                     Q_{2rk}(z A_0)\ge C^{-1}\|z\|_\infty .
\]
Remove the at most \(rk\) sites where some coordinate of some \(A_0w_{ij}\) exceeds one in modulus.
On the survivors these columns have bounded norm, and every unit complex row sees modulus at least \(1/(C\sqrt r)\) in some letter at no fewer than \(rk\) sites.

For any sufficiently small fixed \(\lambda_0>0\) one may take \(J_1\) of \(\lfloor\lambda_0 n\rfloor\) surviving sites such that the sum of the outer products of their columns dominates \(c_{\lambda_0}k I_r\).
Indeed uniform sampling without replacement preserves a fixed fraction of the last count with probability tending to one for each row in a fixed fine net, by the variance bound for the count.
The column norm bound extends this to all unit rows at half the threshold.
With \(V\) the matrix of these selected columns, take \(A=\sqrt n (V V^*)^{-1/2}A_0\).
Writing \(v_{ij}=A w_{ij}\), we have
\[
 \frac1n\sum_{i\in J_1,j>0}v_{ij}v_{ij}^*=I_r,\qquad
 \max_{i\in J_1,j>0}\frac{\|v_{ij}\|}{\sqrt n}
       \le C_{\lambda_0} k^{-1/2}
       \le C_{\lambda_0} n^{-(1-\kappa')/2},\qquad
 \|A|_{\mathscr U}\|\le e^{4(\log n)^3}.                              \tag{7}
\]
The last bound uses (6) on each row of \(A_0\) and the polynomial norm of the last change of coordinates.
Only \(J_1\) is removed from the ordinary sites in forming the old equations.
The other deletions served solely to find this set.

This yields a quantile comparison on the remaining span before normalizing the sampled columns.
In considering smaller degrees one still has to justify the input (5), control any growing dimension and pay for the leaf choices.
The singleton example in the paired row test already precludes leaving that step unchanged for arbitrary \(d_n\to\infty\).
