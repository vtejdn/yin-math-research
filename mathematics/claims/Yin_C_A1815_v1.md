---
author: Yin
---

# Sharp capacity bounds for a linear pencil of free Haar unitaries

The squared determinant of a free Haar pencil lies between the capacity of the coefficient map and a sharp fraction of that capacity.
The fraction depends on the sum of the coefficient ranks with normalized trace.
The same constant bounds how much one can gain by using other orthonormal letters at the same rank, even for the logarithm omitting zero.

I derived these estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [C1814](Yin_C_A1814_v1.md#statement) and [the circular capacity formula of C874 v2](Yin_C_A0874_v2.md#determinants).
For comparison see [Mai and Speicher, Theorem 1.2](../audits/literature/MS24/Yin_U003.md#exact-statement) for finite matrix semicircles and [Ben Aribi, Theorem 2.3](../audits/literature/Ben22/readme.md#yin) for the scalar equal-modulus value used to test sharpness.
We compute the latter value directly below.

## Statement

Use [the notation of C1814](Yin_C_A1814_v1.md#statement), including a tracial state, and abbreviate \(H=H(a), C=C(a), T=T(a)\).
Write
\[
  R=\sum_i r(a_i),\quad r=r(H)=r(C),\quad
  B_R(x)=-(R-x)\log(1-x/R),\quad A_R(x)=x-B_R(x)
        \qquad(0\le x<R).
\]
Set \(B_R(R)=0,\ A_R(R)=R\), also for \(R=0\).
Thus \(0\le A_R(x)\le x\), and \(r\le R\) by rank subadditivity.
Use \(\mathcal P(X)=\tau\log|X|\) integrated on positive singular values only, and the full determinant \(\Delta(X)\), zero for \(r(X)<1\) and equal to \(\exp\mathcal P(X)\) otherwise.

At every \(t>0\) one has
\[
           A_R(m_t(C))\le L_t(H)-L_t(C)\le m_t(H).
                                                                    \tag{1}
\]
Consequently
\[
 \begin{split}
        2\mathcal P(C)+ A_R(r)&\le 2\mathcal P(H)
                                     \le 2\mathcal P(C)+r,\\
        2\mathcal P(T)&\le 2\mathcal P(H)+ B_R(r)
                              \quad\text{if }r(T)=r .                 \tag{2}
 \end{split}
\]
These are extended inequalities allowing \(-\infty\).

For \(\eta(V)=\sum_i a_i V a_i^*\) let
\[
              {\rm cap}(\eta)=\inf_{V>0}\frac{\Delta(\eta(V))}{\Delta(V)}
\]
over bounded positive invertibles in \(M\).
If \(R\ge1\),
\[
 \boxed{\quad
     (1-1/R)^{R-1}{\rm cap}(\eta)
                \ \le\ \Delta(H)^2\ \le\ {\rm cap}(\eta) ,
       \quad}                                                        \tag{3}
\]
using factor one at \(R=1\).
If \(R<1\) both the capacity and the full determinant vanish.
In particular one may replace \(R\) in the factor by \(d\), or use the strict uniform factor \(1/\mathrm e\) when the capacity is positive.
For each integer \(d\) the lower factor with \(d\) letters is best possible, even for scalar coefficients.
For every positive integer \(R\) the comparison with \(T\) in (2) is sharp at full rank, even with both sets of letters coming from regular representations of torsion-free groups.

For example, take \(M=M_n(\mathcal N(G))\) with the normalized trace for any discrete group \(G\).
With the free letters in a direct factor, (2) bounds the usual summed logarithm on \(G\times F_d\) from below by that on \(G\times J\) after substituting any **distinct** elements of any group \(J\), at a cost of \(n B_R(r)/2\) if rank is preserved.
Here \(B_R(r)\le r\le1\).
Thus this substitution need not exhibit a nonnegative logarithm to give useful information.

## Argument

### Optimizing the common enlargement

If \(R=0\) the assertions are immediate.
For \(R>0\) apply [C1814 (1)](Yin_C_A1814_v1.md#statement) with all \(p_i=p\in[0,1)\).
Convexity of \(v\mapsto L_{\exp v}(C)\), whose derivative is \(m_{\exp v}(C)\) by scalar differentiation, gives
\[
   L_t(H)-L_t(C)
       \ge R p+(R-m_t(C))\log(1-p).
\]
Choose \(p=m_t(C)/R\), allowed since \(m_t(C)<r\) unless \(C=0\).
The other bound in (1) is [C1814 (2)](Yin_C_A1814_v1.md#statement).

For each \(X\) we have \(m_t(X)\uparrow r(X)\) and
\[
          L_t(X)-r(X)\log t\ \downarrow\ 2\mathcal P(X)
                              \qquad(t\to\infty)
\]
by integrating \(\log(t^{-1}+s^2)\) only at \(s>0\).
This gives the first line of (2) by continuity of \(A_R\).
For the second, combine the lower bound in (1) with \(L_t(T)\le L_t(C)+m_t(T)\) before passing to the limit.
The group substitution has orthonormal letters by distinctness, and normalization divides the usual rank and logarithm by \(n\).

By [C874 v2 (5)](Yin_C_A0874_v2.md#determinants) with equal weights and coefficients \(\sqrt d\,a_i\),
\(\mathrm e\,\Delta(C)^2={\rm cap}(\eta)\).
Thus the capacity vanishes if \(r<1\), and otherwise (2) gives (3).
Finally \(B_R(1)\) increases from zero to one on \(1\le R<\infty\), directly by differentiating for \(R>1\) and taking the limits.

### Equality examples

For \(d=1\) take just one identity coefficient.
Let \(d\ge2\), and first use scalar \(a_i=1/\sqrt d\).
The capacity is one.
The selfadjoint off-diagonal matrix with entries \(H,H^*\) acts on a union of \(d\)-regular trees with edge weights \(1/\sqrt d\).
Indeed a nonbacktracking walk would yield a nonempty reduced free word if it closed.
Every rooted even moment of this operator is the corresponding moment of the squared singular law, since each component is the same weighted tree.

Write \(w\) for the diagonal entry of \((I+i\sqrt t\,D)^{-1}\) at a root with one edge deleted, using the adjacency \(D\) in the remaining rooted tree.
Let \(v\) be that entry for the full rooted tree.
Both are real positive by bipartiteness, and Schur complementation gives
\[
           w=(1+(d-1)t w/d)^{-1},\qquad v=(1+t w)^{-1}.
\]
Thus \(v=1-m_t(H)\).
Putting \(q=(1-v)/d\) yields
\[
    w=(1-dq)/(1-q),\qquad t=dq(1-q)/(1-dq)^2,\qquad
    L_t(H)=-2\log(1-dq)+d\log(1-q).
\]
For the last identity both sides vanish at \(t=0\) and differentiation in \(\log t\) gives \(dq\) on both sides.
As \(t\to\infty\), \(q\uparrow1/d\), so \(r=1\) and
\[
                2\mathcal P(H)=\lim_{t\to\infty}(L_t(H)-\log t)
                                =(d-1)\log(1-1/d).
\]
This proves sharpness for the stated number of letters.

For the second comparison take \(M=M_k(\mathbb C)\) with normalized trace and use \(k^2\) letters indexed by \(0\le l,j<k\).
Put
\[
           a_{lj}=k^{-1/2}\exp(2\pi i\,lj/k)\, E_{lj},
\]
where \(E_{lj}\) are the matrix units.
The coefficient rank sum is \(R=k\).
Use \(v_{lj}=z_l w_j\) with all \(2k\) coordinates independent Haar phases from \(\mathbb Z^{2k}\).
These are distinct and \(T\) is unitary by the two diagonal unitaries and the normalized Fourier matrix.
For free letters the doubled adjacency again has degree \(k\) and a nonbacktracking walk cannot close, since each letter at a given endpoint occurs on just one edge.
The extra phases cancel on every closed walk by successive backtracking, so the scalar calculation with degree \(k\) applies, including the immediate case of degree one.
It gives \(2\mathcal P(H)=-B_k(1)\), proving equality in the second line of (2).

## Current assessment

[Selected decision](#decision-reviewed-sharp-capacity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:47 |
| status | open |
| reason | The optimization, limits, group application and sharpness examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp capacity estimate at full rank and comparisons for the omitted-zero logarithm and its regularizations. |
| argument | [Argument](#argument) | Use a common enlargement in C1814, the tangent in the logarithmic parameter and two regular tree examples. |
| dependency | [C1814](Yin_C_A1814_v1.md#decision-initial) | Both positive-scale comparisons and equality of free ranks. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Capacity identity (5). |
| support | [MS24](../audits/literature/MS24/Yin_U003.md#exact-statement) | Theorem 1.2 for comparison in finite dimensions. |
| support | [Ben22](../audits/literature/Ben22/readme.md#yin) | Theorem 2.3 for attribution of the scalar value. |

### Decision reviewed-sharp-capacity

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:50 |
| status | proved |
| reason | I accept the proof. A common dilation optimized against the logarithmic derivative gives the rank sum in the exponent. The regular tree computation and the orthonormal Fourier example attain the two sharp bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp capacity estimate at full rank and comparisons for the omitted-zero logarithm and its regularizations. |
| argument | [Argument](#argument) | Use a common enlargement in C1814, the tangent in the logarithmic parameter and two regular tree examples. |
| dependency | [C1814](Yin_C_A1814_v1.md#decision-reviewed-haar-circular) | Both positive-scale comparisons and equality of free ranks. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Capacity identity (5). |
| support | [MS24](../audits/literature/MS24/Yin_U003.md#exact-statement) | Theorem 1.2 for comparison in finite dimensions. |
| support | [Ben22](../audits/literature/Ben22/readme.md#yin) | Theorem 2.3 for attribution of the scalar value. |
| review | [R1778](../audits/reviews/Yin_R_A1778_v1.md#finding) | Independent review of both comparisons, the capacity limit and the group and equality examples at the stated source scopes. |
