---
author: Yin
---

# Exact recursion for the cost of fixing a root value on the coset tree

For A0006 v2 on S49 and S110 we can use just two new free generators for every matrix size.
Instead of normalizing a whole column we prescribe one value at the identity.
Each further generation gives a scalar update using one resolvent of the original group.
The successive logarithmic gains are decreasing, and their square sum tests determinant class.

## Statement

### One scalar on the base group

Let \(H\) be any discrete group and \(0\le C\le I\) in its group von Neumann algebra, with \(C\ne0\).
Use left convolution and the regular probability trace \(\tau\).
On \(G=H*\mathbb F(a,b)\) take \(P=1+a-b\).
Use the tree of C2761 (1) with \(k=q=1\), rooted at the identity site.
Thus a move between sites has the form \(g\mapsto f^{-1}v e g\), \(v\in H,\ e,f\in\{1,a,b\}\), and depth is the minimum number of moves from the root.
The depth of a nonzero column is the largest depth in its support.

For integers \(n\ge0\), use the infimum
\[
           u_n=\frac13\inf\{\langle C P y,P y\rangle:
                    y\in\mathbb C G,\quad y(1)=1,\quad
                              \operatorname{depth}(y)\le n\} .        \tag{1}
\]
Put \(t_n=2u_n/3\), \(r(t)=\tau(t(C+tI)^{-1})\) for \(t>0\).
Then \(u_0=\tau C\), all \(u_n>0\) and
\[
            \boxed{\quad \frac{u_{n+1}}{u_n}
                     =\frac{1-r(t_n)}{1+r(t_n)/2}.\quad}              \tag{2}
\]
Write \(a_n=-\log u_n\), \(\Delta_n=a_{n+1}-a_n\), and
\[
                J(C)=a_0+\sum_{n\ge0}\Delta_n\min(1,\Delta_n).
\]
The increments are positive and nonincreasing.
With absolute effective comparison factors,
\[
                     1+J(C)\asymp 1-\tau\log C ,                      \tag{3}
\]
counting zero in the logarithm on this line.
Thus \(\sum_n\Delta_n^2<\infty\) exactly when \(C\) is injective and has finite logarithmic integral.
In that case \(a_n=o(\sqrt n)\).

### Finite integer comparisons for an arbitrary matrix

For any \(A\in M_k(\mathbb ZH)\), \(k\ge1\), use \(C_i\) for the last diagonal of the kernel projection of
\[
           L_i=\begin{pmatrix} A^*& I_k&-E_i\\0&A&0\end{pmatrix},
                \qquad E_i=[e_1,\ldots,e_i],\quad 1\le i\le k ,
\]
where the \(e_j\) are the standard coordinate columns.
These \(C_i\) are injective contractions by C2212.
With \(e\) denoting the last coordinate column of height \(2k+i\), their \(u_n\) are given by
\[
             u_n(C_i)=\frac13\inf
                    \frac{\|e P y-L_i^* w\|_2^2}{|y(1)|^2}.           \tag{4}
\]
Use \(y\in\mathbb ZG\) of depth at most \(n\), \(y(1)\ne0\), and \(w\in(\mathbb ZG)^{2k}\).
One can restrict \(w\) to the right \(H\)-cosets meeting the support of \(P y\).
Here each norm squared is an ordinary sum of squares of integers.

Set
\[
              B(A)=\sum_{i=1}^k\sum_{n\ge0}
                                \frac{a_n(C_i)^2}{(n+1)^2}.
\]
For \(\mathcal P_H(A)\) the logarithmic integral over positive singular values omitting zero, using the summed matrix trace \(\mathrm t\), we have
\[
 \begin{split}
       k+\sum_i J(C_i)&\asymp k+\mathrm t\log(I+A^*A)
                              -2\mathcal P_H(A)+\nu(A)\log2,          \tag{5}\\
       k+\sum_i J(C_i)&\le K_1(k+B(A)),\\
       k+B(A)&\le K_2\left(k+\sum_i J(C_i)\right)^2
 \end{split}
\]
with absolute effective constants and with \(\nu\) denoting kernel dimension.
Consequently individual finiteness of \(B(A)\), and a uniform bound at fixed size and bounded total absolute coefficient sum, are equivalent to the corresponding determinant assertions on any group or family.
For upper bounds on \(B(A)\) one need only test finite sums, taking one pair \(y,w\) per selected term of (4) and using the positive part of the resulting negative logarithm including the factor \(1/3\).
A zero numerator cannot occur.
This gives a sufficient refutation test using a single coordinate of the input.
If on one fixed matrix, at some \(i\) and arbitrarily large \(n\), the numerator in (4) is at most \(|y(1)|^2 e^{-c\sqrt n}\) for a fixed \(c>0\), then \(\mathcal P_H(A)=-\infty\).

## Argument

### Cost of one branch

The right cosets give orthogonal input and output summands for \(C\).
At a site of prescribed value \(z_0\), consider just one child coset and its descendants.
With no further generation of sites the contribution there is \(|z_0|^2\tau C\).
At every site other than the root there are two child cosets, and the root has three.
The tree verified in C2761 ensures that the descendants of distinct child cosets are disjoint.
In an outgoing coset use coordinates on \(H\) with the incoming point as identity, which leaves the action of \(C\) unchanged.

Suppose that with \(n\) more generations the cost on any one branch at a site is \(u_n\) times squared modulus of the value at the site.
For the next step start with the parent contribution of modulus one in a child coset, taking its sign to be positive by homogeneity.
To achieve total column \(z\) in the coset after applying \(P\), the two child sites at the incoming point must have signed sum \(z(1)-1\).
At every other \(v\in H\) three child sites must have signed sum \(z(v)\).
Each child site of value \(x\) costs \(2u_n|x|^2\) on its own two branches.
The least sum of squared moduli with prescribed signed sum is the squared modulus of that sum divided by the number of terms.
It is attained by equal signed shares.
Thus the branch cost for \(n+1\) is the infimum over \(z\in\ell^2(H)\) of
\[
           \langle C z,z\rangle+
                   u_n |z(1)-1|^2+t_n\sum_{v\ne1}|z(v)|^2.            \tag{6}
\]
The lower bound applies to each finitely supported choice.
Conversely for finite \(z\) the nonzero shares are finite in number, so each further cost can be approximated independently by finite columns with the prescribed values.
One can then use density for arbitrary \(z\) in (6).
This also proves the same branch formula regardless of the incoming edge type.
The three root branches therefore give (1) with the stated normalization.

### The scalar iteration

For \(t=t_n>0\) the minimum of \(\langle(C+tI)z,z\rangle\) with \(z(1)=x\) equals
\[
                        \frac{t}{r(t)}|x|^2
\]
by Cauchy–Schwarz with equality on a multiple of \((C+tI)^{-1}\delta_1\).
Thus the last minimization in (6) is of
\[
                   t(r(t)^{-1}-1)|x|^2+u_n|x-1|^2 .
\]
Since \(C\ne0\), \(0<r(t)<1\).
The minimum is the product of the two weights divided by their sum.
Substituting \(t=2u_n/3\) proves (2) and positivity inductively.
The decreasing \(u_n\) have limit zero since any positive limit contradicts (2) and continuity of \(r\).
Since \(r(t)\) increases with \(t\), the \(\Delta_n\) are nonincreasing.

Let \(r_n=r(t_n)\).
Solving (2) for \(r_n\) gives
\[
       r_n=\frac{2(1-e^{-\Delta_n})}{2+e^{-\Delta_n}},\qquad
       \tfrac23(1-e^{-1})\min(1,\Delta_n)\le r_n\le \min(1,\Delta_n).
\]
Using \(dt/t\) on the successive intervals between \(t_{n+1}\) and \(t_n\),
\[
   \sum_n \Delta_n r_{n+1}
       \le I=\int_0^{t_0} r(t)\,\frac{dt}{t}
       \le \sum_n \Delta_n r_n .
\]
The two sums on a finite initial segment differ by at most \(\Delta_0\), by monotonicity of the increments and telescoping of \(r_n-r_{n+1}\).
Also
\[
           1-r_0=\tau(C(C+t_0 I)^{-1})\ge u_0/(1+t_0),\qquad
           \Delta_0\le a_0+\log(5/2).
\]
By spectral integration \(I=\tau\log(C+t_0 I)-\tau\log C\), with the first term between \(\log t_0\) and \(\log(u_0+t_0)\) by positivity and Jensen.
Therefore \(I+a_0\) differs from \(-\tau\log C\) by at most an absolute additive constant in the finite case, and the two are infinite together.
Since \(a_0\ge0\), these estimates prove (3).
The square sum equivalence follows since the increments are bounded by \(\Delta_0\) on this fixed input.
If the sum of their squares is finite, split \(a_n=a_0+\sum_{j<n}\Delta_j\) at any fixed index and apply Cauchy–Schwarz on the tail.
After division by \(\sqrt n\) its upper limit is bounded by the square root of the corresponding tail sum of squares, proving the little-oh estimate.

### The integer matrices

For the displayed \(L_i\), C2212 gives \(b_\infty=0\) for the positive contraction \(1-C_i\).
Thus \(C_i\) is injective by the spectral theorem.
The norm squared of the projection of \(e P y\) onto \(\ker L_i\) is \(\langle C_i P y,P y\rangle\) by this diagonal entry.
Its other component lies in \(\overline{\operatorname{ran} L_i^*}\), giving the infimum of squared residuals in (4).
All terms of \(L_i\) are over \(H\), so the calculation is separate on each right coset.
In particular one can drop \(w\) on the other cosets.
Finite support approximation is valid by boundedness.
With root value one the real part of any test has the same root value and cannot increase the squared residual, since the maps are real.
Rational approximation followed by clearing a common denominator of both columns proves (4).
Injectivity of \(C_i\) and positivity of (1) at every finite depth rule out zero residual.
By C2212 (3),
\[
         \sum_i -\tau\log C_i=
                 \mathrm t\log(I+A^*A)-2\mathcal P_H(A)+\nu(A)\log2 .
\]
This proves the first line of (5) with (3).

For a single \(C\) put \(a_{-1}=0,\ b_n=a_n-a_{n-1}\).
We have
\[
             \sum_{n\ge0}\frac{a_n^2}{(n+1)^2}
                      \le 6\sum_{n\ge0} b_n^2 .
\]
Indeed \(a_n^2\le2\sqrt{n+1}\sum_{j=0}^n\sqrt{j+1}\,b_j^2\) by Cauchy–Schwarz and \(\sum_{n\ge j}(n+1)^{-3/2}\le3/\sqrt{j+1}\).
The right side is at most \(6(J(C)+J(C)^2)\) by separating the increments below one from the larger ones, including \(a_0\) in the squared part.
Conversely \(a_n\ge n\Delta_n\) for \(n\ge1\).
Thus all the terms of \(J(C)\) from \(n=1\) on are bounded by four times the corresponding terms on the left.
The initial \(a_0+\Delta_0\) is bounded by \(2a_0+\log(5/2)\).
Summing these bounds proves (5).

Since \(\mathrm t\log(I+A^*A)\le k\log(1+\|A\|_{\ell^1}^2)\), both tests have the stated scope and preserve explicit bounds.
The infima in (4) are positive and can be approached separately on any finite set of pairs \((i,n)\).
Hence the finite sum version follows by monotone convergence.
Finally the proposed exponential accuracy would contradict \(a_n(C_i)=o(\sqrt n)\) if the logarithmic integral of \(A\) were finite.

## Current assessment

[Selected decision](#decision-reviewed-root-recursion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:18 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact scalar iteration, determinant criterion (3) and finite integral comparisons (4)–(5) for arbitrary square inputs including singular ones. |
| argument | [Argument](#argument) | Branch minimization, weighted resolvent integral, control of the first logarithmic decrement, conversion to the kernel diagonals and estimates of the two square sums. |
| dependency | [C2761](Yin_C_A2761_v1.md#decision-reviewed-depth-test) | The tree and the list of all children (5) with two free letters and three signed terms. |
| dependency | [C2212](Yin_C_A2212_v1.md#decision-reviewed-loss-entropy) | Identity (3) for the kernel diagonals and vanishing limiting power trace for their complements. |

### Decision reviewed-root-recursion

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:22 |
| status | proved |
| reason | The independent review verifies the branch counts, exact iteration, the integral comparison and both square sum estimates. I wrote the closure of the range explicitly in the residual calculation. Only an infimum is used. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact scalar iteration, determinant criterion (3) and finite integral comparisons (4)–(5) for arbitrary square inputs including singular ones. |
| argument | [Argument](#argument) | Branch minimization, weighted resolvent integral, control of the first logarithmic decrement, conversion to the kernel diagonals and estimates of the two square sums. |
| dependency | [C2761](Yin_C_A2761_v1.md#decision-reviewed-depth-test) | The tree and the list of all children (5) with two free letters and three signed terms. |
| dependency | [C2212](Yin_C_A2212_v1.md#decision-reviewed-loss-entropy) | Identity (3) for the kernel diagonals and vanishing limiting power trace for their complements. |
| review | [R2749](../audits/reviews/Yin_R_A2749_v1.md#finding) | Full independent verification of (1)–(6), including the use of the closure of the range and the sufficient failure criterion. |
