---
author: Yin
---

# A fixed coefficient distinguishes bounded lifting, approximate solvability and positive distance

For a family of finite group matrices, the coefficient of a single translated pair in each positive power distinguishes three alternatives for a specified right side.
A summable sequence gives a bounded convolution solution.
Decay without summability gives approximate solutions but no square-summable solution.
A positive limit detects a component orthogonal to the range.
At the two transition ranks a harmonic weight separates the effect of small positive spectrum from the dimension of the kernel.

I derived this project deduction on 29 December 2026 UTC for Yin's [A0009 v4](../tasks/Yin_T_A0009_v4.md#contract) along [S110](../strategies/Yin_S_A0110.md#route) and [S111](../strategies/Yin_S_A0111.md#route).
It uses [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) at the corrected signs.
The actual ranges in [C1950](Yin_C_A1950_v1.md#statement) motivate retaining the middle case.

## Statement

### A finite system and one coefficient

Take the [columns of C2254 v2](Yin_C_A2254_v2.md#a-rational-choice-of-columns) for any contraction \(T\in M_{p,n}(\mathbb CG)\) with \(p,n\ge1\).
Use \(m\ge4n\) dyadic, \(0\le j<m,\ N=j+1,\ Z=[Y\ x]\), \(e\) the last coordinate column of size \(N\) and \(\Gamma=G*\mathbb F(\alpha,\beta)\).
Write \(r=\operatorname{rk}T\) for the trace of the support of \(T^*T\), using the group trace **summed** on matrix diagonals.
Use \(\mathrm t\) for that trace in varying sizes and \(\tau\) for the scalar group trace.
Put
\[
 \mathcal J(T)=\int_{(0,1]}-\log s\,d\mu_{T^*T}(s),
\]
where the spectral measure uses the summed trace and the integral omits zero.

Use either \(g=\beta\) or \(g=\alpha\beta\alpha^{-1}\), once for all times.
Write \(Q,D,R_l,B_l,L_l,p_l,b_l,\mu\) as in [C2254 v2 (1)–(5)](Yin_C_A2254_v2.md#group-coefficients-and-the-two-walks) and put
\[
       a_l=-(R_{l+1})_g,\qquad v_l=(B_l)_g,\qquad u_l=a_l v_l
                      \qquad(l\ge0).                               \tag{1}
\]
All three numbers are nonnegative.
Over \(\Gamma\times\Gamma\), putting the two factors on the two indicated groups, form
\[
 \begin{split}
       M&=Q\otimes D,\qquad V=e\otimes x,\\
       F&=[\,Z^*\otimes I_p\quad I_N\otimes Y\,],\qquad
       f=V\delta_{(1,1)} .
 \end{split}                                                       \tag{2}
\]
In particular \(u_l\) is minus the coefficient of \((g,g)\) in
\(V^*(Q\otimes I_p) M^l V\).
Everything in (1)–(2) at finite \(l\) uses only finite products and coefficient arithmetic.

### Three alternatives

The following three rows are exact, with \(F\) acting on columns of square-summable functions.
A bounded convolution solution means a matrix column \(H\) over \(\mathcal N(\Gamma\times\Gamma)\) with \(FH=V\).

| Input rank | Fixed coefficient | Range conclusion |
| --- | --- | --- |
| \(r=0\) or \(r<j\) or \(r>N\) | \(\sum_l u_l<\infty\) | There is a bounded convolution solution. |
| \(0<r=j\) or \(r=N\) | \(u_l\rightarrow0\) and \(\sum_l u_l=\infty\) | \(f\) belongs to the closure of the range of \(F\) but not to the range. |
| \(j<r<N\) | \(u_l\) has strictly positive limit | The distance of \(f\) from the range is positive. |

In the first row the positive partial sums \(\sum_{l=0}^k V^*M^l V\) are bounded in operator norm.
For every row we have
\[
 \boxed{\quad
 \sum_{l\ge0}\frac{u_l}{l+1}<\infty
 \quad\Longleftrightarrow\quad
 r\notin(j,N)\quad\text{and}\quad
                 \big(r\ne N\ \text{or}\ \mathcal J(T)<\infty\big).
 \quad}                                                            \tag{3}
\]
For \(T\ne0\), for each \(l\), the regular lower bound of \(L_l\) and its \(\ell^1\) norm are comparable to \(u_l\), with constants depending only on \(m,\mu\).
Thus the same convergence tests work with **any** sequence of states of \(C_r^*(\Gamma)\) evaluated at \(L_l\).
For a positive limit the corresponding assertion for arbitrary states is a strictly positive lower limit.
For \(T=0\) the Laplacians vanish.
In particular, testing (3) at all \(0\le j<m\) is equivalent to integral rank and \(\mathcal J(T)<\infty\) together, with no prior rank supplied.

### Quantitative bounds

For \(j>0\),
\[
 \boxed{\quad
    \sum_{l\ge0}v_l=
    \begin{cases}
       r/((m-r)(j-r)),&r<j,\\
       \infty,&r\ge j .
    \end{cases}
 \quad}                                                            \tag{4}
\]
For every \(j\),
\[
           a_l\ \ge\ \frac{\mu}{m}\left(1-\frac rN\right)_+ .
                                                                    \tag{5}
\]
If \(r>N\) then \(\|Q\|<1\), so \(a_l\le\|Q\|^{l+1}\).
If \(r>j\) then \(\lim v_l>0\).

For \(N>1\) the best nonnegative constant \(w\) in \(xx^*\le w ZZ^*\) is
\[
 w=
 \begin{cases}
 0,&r=0,\\
 \big(\sqrt{r(N-1)}+\sqrt{N-r}\big)^2/N^2,&0<r<j,\\
 1,&r\ge j.
 \end{cases}                                                       \tag{6}
\]
The same best constant results by testing on finitely supported vectors.
For \(r<j\), the best constant in \(xx^*\le CYY^*\) is \(C=w/(1-w)\), also equal to \(\sup_k\|\sum_{l=0}^k B_l\|\).
In particular
\[
                     r\le j-1\quad\Longrightarrow\quad
                     xx^*\le 6N YY^*.                              \tag{7}
\]

## Argument

### Rank, spectral gap and domination

Write \(A=X^*X,\ \pi=\operatorname{supp}A\), in the full size \(m\), with \(X=T_0W\) as in C2254 v2 (2).
Use a constant projection \(E_k\) onto \(k\) of the columns, \(1\le k\le m\), and set \(A_k=E_k A E_k\) on this block.
At \(k=j,N\) use the columns of \(Y,Z\) respectively whenever present.
The positive spectral measure of \(A\) in summed trace is that of \(T^*T\).
The freeness from constant matrices in [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) includes all spectral projections of \(A\).
We will use the two free projection law of [Collins and Kemp (1.6), pp. 3–4](../literature/pdf/CK14--arxiv-v3.pdf#page=3), with [the retained conventions](../audits/literature/CK14/Yin_U001.md#ck14-u001).
I checked (1.6) and its endpoints in that edition for this application.
I use the law as an established input without rechecking its original proof.

For free projections of normalized traces \(a,b\) strictly between zero and one, the positive spectrum of the compression of one by the other has a continuous part with endpoints
\[
  \lambda_\pm=(\sqrt{a(1-b)}\pm\sqrt{b(1-a)})^2
\]
and density \(\sqrt{(\lambda_+-s)(s-\lambda_-)}/(2\pi s(1-s))\) on the open interval in the full trace.
The mass at one is \((a+b-1)_+\), the total positive mass is \(\min(a,b)\).
The formula depends only on the free joint moments, so it applies in any of our faithful normalized traces.
Trivial projections are evaluated directly.

Since \(\ker A_k\) in the block equals \(\ker(\pi E_k)\) there, the rank of \(A_k\) is \(\min(r,k)\).
If \(r>k\), take a positive spectral cutoff of \(A\) of summed trace strictly above \(k\).
Its compression is bounded below on the block by the lower endpoint and the absence of a kernel there.
The same is true of \(A_k\).
This gives the assertion about \(\|Q\|\).
The diagonal traces of functions of \(A_k\) coincide with their normalized block trace by [C2254 v2 (10)](Yin_C_A2254_v2.md#from-a-block-trace-to-the-marked-column).
This extends from polynomials to the support by bounded trace-square approximation.
Thus \(p_l\) decreases to \((1-r/N)_+\), proving (5) by C2254 v2 (3).

For (6), the order inequality on a vector \(\xi\) is
\(\|e^*Z^*\xi\|^2\le w\|Z^*\xi\|^2\).
Finitely supported vectors suffice by continuity.
The closure of the range of \(Z^*\) is the range of \(\pi_Z=\operatorname{supp}(Z^*Z)\), so the optimum is \(\|e^*\pi_Z e\|\).
By the block freeness proved for (10) of C2254 v2, the projections \(\pi_Z,ee^*\) are free in size \(N\), with probabilities \(\min(r/N,1)\) and \(1/N\).
Freeness passes to this support by the same bounded approximation, one factor at a time.
The upper endpoint or the atom at one yields (6), including the continuous endpoint one at \(r=j>0\).

Since \(ZZ^*=xx^*+YY^*\), the asserted optimum \(C\) follows.
For \(0<r\le j-1=N-2\),
\[
  1-w=\frac{(\sqrt{(N-1)(N-r)}-\sqrt r)^2}{N^2}
       \ge\frac{1}{(\sqrt{2(N-1)}+\sqrt{N-2})^2}>\frac1{6N}.
\]
This proves (7), with \(r=0\) immediate.

When \(r<j\), a bounded convolution column \(h\) with \(Yh=x\) and \(\|h\|^2=C\) follows directly.
This is the bounded factorization in [Douglas, Theorem 1, pp. 413–414](../literature/pdf/Dou66--institutional.pdf#page=1), with \(A=x,\ B=Y,\ \lambda^2=C\) in the source notation.
We give the [majorization argument](../audits/literature/Dou66/readme.md) for these rectangular maps and check translation equivariance.
Define \(h^*\) on the range of \(Y^*\) by \(Y^*\xi\mapsto x^*\xi\), extend by continuity and set it to zero on the orthogonal complement.
The inequality makes the definition well defined, and this extension commutes with right translations since the two spaces are invariant and the defining operators intertwine them.
Thus \(h\) lies over the group von Neumann algebra, with range in the support of \(Y^*Y\).
Now
\[
 \sum_{l=0}^k B_l=h^*\big(I-(I-Y^*Y)^{k+1}\big)h
                      \ \uparrow\ h^*h
\]
strongly, giving the norm assertion.

### The two coefficient sequences

All time limits of individual coefficients in (1) exist by strong convergence of the two decreasing positive powers.
The trace \(b_l\) decreases to \(\tau(x^*\pi_{\ker Y^*}x)\).
This is positive exactly when adjoining \(x\) increases the closed range of \(Y\), by faithfulness of the trace.
The summed ranks of \(Z,Y\) give the difference \(\min(r,N)-\min(r,j)\), so \(b_\infty>0\) exactly for \(r>j\).
Consequently \(v_\infty>0\) in that case by C2254 v2 (3).

For \(j>0\) and \(0<z<1\), put \(t=(1-z)/z\) and
\[
 d=d_j(z)=\frac{1}{j}\mathrm t\big(A_j(A_j+tI)^{-1}\big).
\]
By [C2254 v2 (9), (12)–(14)](Yin_C_A2254_v2.md#two-trace-identities),
\[
   \sum_{l\ge0} b_l z^l=\frac{d}{z(1-d)},\qquad
   \sum_{l\ge0} v_l z^l=\frac{d}{z(1-d)(m-jd)}.                    \tag{8}
\]
Indeed \((1-z)\sum b_l z^l=t d/(1-d)\).
Since \(d\uparrow\min(r/j,1)\) as \(z\uparrow1\), positivity proves (4), and \(\sum b_l=r/(j-r)\) for \(r<j\).
At \(r=j>0\), \(\sum b_l=\infty\).

### Upper and lower endpoints

Suppose \(r=k\) is a positive integer, \(k=j\) or \(N\), and put \(C_k=E_k\pi E_k\) in that block.
Here \(k/m\le1/4\).
The free projection law at equal traces makes \(C_k\) injective in its corner with density comparable to \(s^{-1/2}\) near zero.
In particular its inverse has infinite trace and its logarithm is integrable.

When \(r=N\), \(0<A_N\le C_N\) with zero kernel, where no lower gap is implicit.
Let \(F_D(s)=\mathrm t\mathbf1_{(0,s]}(D)\) for positive contractions.
For \(0<s<1\),
\[
              F_A(s)\le F_{A_N}(s),\qquad
              F_{A_N}(s^2)\le F_A(s)+F_{C_N}(s).                   \tag{9}
\]
Indeed a subspace on which the compression is strictly above \(s\) has dimension at most that of \(\mathbf1_{(s,1]}(A)\), by projecting onto that space.
Here dimensions are the summed traces of invariant-subspace projections, and an equivariant projection injective on the given subspace maps it into a target of at least its dimension, by polar decomposition.
Both positive masses are \(N\).
For the other direction start with \(\mathbf1_{(s,1]}(C_N)\).
Requiring \(\pi\xi\) to be orthogonal to the spectral subspace of \(A\) on \((0,s]\) costs dimension at most \(F_A(s)\) by the same polar decomposition.
On the remaining subspace every nonzero vector satisfies
\[
          \langle A_N\xi,\xi\rangle
             \ge s\|\pi\xi\|^2>s^2\|\xi\|^2 .
\]
This proves (9).
Integrating against \(ds/s\) proves finiteness of the negative log integral of \(A_N\) exactly when \(\mathcal J(T)<\infty\).
Also \(\mathrm t(A_N^{-1})=\infty\) by inverse order after adding a positive scalar and then using monotone convergence.
Consequently
\[
 \sum_l p_l=\infty,\qquad
 \sum_l \frac{p_l}{l+1}<\infty\quad\Longleftrightarrow\quad
                          \mathcal J(T)<\infty .                    \tag{10}
\]
Indeed the respective sums of the powers \((1-s)^l\) with these weights are \(1/s\) and \(-\log(s)/(1-s)\), interpreted by continuity at one.

When \(r=j>0\), \(A_j\le C_j\) gives
\[
       1-d\ \ge\ j^{-1}\mathrm t\big(t(C_j+tI)^{-1}\big)
                  \ \ge\ c\sqrt t
\]
for some \(c>0\) and all small \(t>0\), by the mass below \(t\).
Thus the first series of (8) is \(O((1-z)^{-1/2})\) at one.
Integration from zero to one gives \(\sum_l b_l/(l+1)<\infty\), despite the divergent unweighted sum.

### Reading the range

If \(T\ne0\), [C2254 v2 (4)–(5)](Yin_C_A2254_v2.md#a-rational-choice-of-columns) compares \(u_l\) to \(p_l b_l\), and gives the asserted two-sided comparison for \(L_l\).
For \(r<j\) use the summability of \(b_l\), and for \(r>N\) the exponential decay of \(p_l\).
For \(r=j>0\), \(p_l\) has strictly positive limit and the lower endpoint calculation applies to \(b_l\).
For \(r=N\), \(b_l\) has strictly positive limit and (10) applies to \(p_l\).
Between the endpoints both limiting traces are positive.
This proves all coefficient assertions including (3), since the zero input vanishes in (1).
A fractional rank lies between exactly one pair of consecutive integers and a positive integer rank is the upper endpoint of exactly one such interval in the list.

We have \(V^*M^l V=R_l\otimes B_l\).
The partial sums are bounded in norm in the first row since \(R_l\le I\) and \(\sum_{l=0}^k B_l\) is uniformly bounded for \(r<j\), while \(\|R_l\|\le\|Q\|^l\) and \(B_l\le I\) for \(r>N\).
For \(r<j\) use only the second block of \(F\), with solution \(e\otimes h\).
For \(r>N\) the first block suffices, with solution \(Z(Z^*Z)^{-1}e\otimes x\).
The zero input has \(V=0\).

For the other rows, writing \(U=Z^*Z,\ W'=YY^*\) gives
\[
  FF^*=U\otimes I+I\otimes W',\qquad
  I-M=FF^*-U\otimes W',\qquad
             I-M\le FF^*\le 2(I-M).
\]
The inequalities hold by scalar comparison on the commuting tensor factors, since \(U,W'\) are positive contractions.
Thus \(M^l\) converges strongly to the projection onto \(\ker F^*\).
The distance squared from \(f\) to the range is \(\lim_l\langle M^l f,f\rangle=\lim_l p_l b_l\).
If \(F\xi=f\), then for every \(k\)
\[
 \sum_{l=0}^k p_l b_l
   \le \|\xi\|^2
       \left\|\left(\sum_{l=0}^k M^l\right)^{1/2} F\right\|^2
   \le 2\|\xi\|^2 ,
\]
using \(FF^*\le2(I-M)\) and telescoping.
The endpoint sums diverge, so no such solution exists there.
This proves the three alternatives.

## Current assessment

[Selected decision](#decision-reviewed-three-ranges)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:30 |
| status | open |
| reason | The exact endpoints, the optimal domination constant and the actual range implications await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One coefficient, three exact range cases, logarithmic endpoint and operator and finite-sum thresholds. |
| argument | [Argument](#argument) | Compressed supports, sharp projection norm, resolvent series, spectral counting at both endpoints and the tensor equation. |
| dependency | [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) | The two walks and their signs, block freeness, generating functions and operator bounds, for the marked column of any finite contraction. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Freeness with the full constant matrix algebra, including spectral cutoffs of the input. |
| dependency | [CK14 U001](../audits/literature/CK14/Yin_U001.md#ck14-u001) | Product law of two free projections, atoms and both continuous endpoints. |
| dependency | [CK14 (1.6)](../literature/pdf/CK14--arxiv-v3.pdf#page=3) | Density at equal traces used to bound the logarithm and the residual at the two critical ranks. |

### Decision reviewed-three-ranges

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:34 |
| status | proved |
| reason | I accept the range classification and the quantitative estimates. The equal-trace density yields both endpoint effects, and the lift estimates distinguish a bounded solution from membership of the right side in the range closure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One coefficient, three exact range cases, logarithmic endpoint and operator and finite-sum thresholds. |
| argument | [Argument](#argument) | Compressed supports, sharp projection norm, resolvent series, spectral counting at both endpoints and the tensor equation. |
| dependency | [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) | The two walks and their signs, block freeness, generating functions and operator bounds, for the marked column of any finite contraction. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Freeness with the full constant matrix algebra, including spectral cutoffs of the input. |
| dependency | [CK14 U001](../audits/literature/CK14/Yin_U001.md#ck14-u001) | Product law of two free projections, atoms and both continuous endpoints. |
| dependency | [CK14 (1.6)](../literature/pdf/CK14--arxiv-v3.pdf#page=3) | Density at equal traces used to bound the logarithm and the residual at the two critical ranks. |
| support | [Douglas, Theorem 1](../audits/literature/Dou66/readme.md) | Attribution of the bounded reduced factor construction proved here, with equivariance checked separately. |
| review | [R2224](../audits/reviews/Yin_R_A2224_v1.md#finding) | Independent inspection of the full statement and proof, including both critical ranks, source interfaces and the Douglas attribution. |
