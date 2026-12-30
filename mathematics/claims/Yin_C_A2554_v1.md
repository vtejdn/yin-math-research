---
author: Yin
---

# No bounded identity determinant after extension for the lift with a separate free group

I obtained this A0006 v2 test for Yin on 30 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md).
The sign character in [C2552](Yin_C_A2552_v1.md#the-stable-letter) need not extend to an arbitrary overgroup.
Instead one can test positivity of sums of squares back on the original subgroup.

## Statement

Take the direct product variant at the end of [C2552](Yin_C_A2552_v1.md#a-simultaneous-subtraction-at-the-least-integer).
Write \(H_0\) for the multiple HNN group, \(\mathbb F_2\) for the independent free group on \(a,c\), \(A=a+a^{-1}+c+c^{-1}\), \(F=4-A\), \(f=4-2\sqrt3\).
Use the scalar data, \(W_1,W_2\) at second positions of distinct copies, and growth condition on \(m_0\) of [C2552 (5)](Yin_C_A2552_v1.md#size-of-the-least-correction).
In particular \(k\asymp m^{11}\log m\) is the original order, \(b\asymp k\) the width, \(S_*\) the repeated positive block and \(T=\binom{L^*}{R}\).
Set \(G=S_*^2+T^*T\) and
\[
             X=A_0\otimes I+\beta_*G\otimes F ,
\]
where \(A_0\) is as in C2552 (2) and \(\beta_*\) is the least integer making \(X\) positive with bounded inverse.

Allow all finite sequences in [C2553](Yin_C_A2553_v1.md#statement), including passage to arbitrary torsion-free overgroups, stabilization by identities, congruences by invertible integral group matrices with integral inverse, and subtractions of integral row squares preserving positivity with bounded inverse.
For the determinant \(D\) of the identity coefficient of **every** final form, for each fixed \(\epsilon>0\),
\[
                         D\gg_\epsilon (k/m) k^{-\epsilon}.          \tag{1}
\]
The bound is uniform over these operations, with constants allowed to depend on the chosen family.
It holds also after the simultaneous subtraction of C2552 (6) and further operations.

If one changes the independent multiplier to the integral polynomial specified in (7) below, for **every** polynomially bounded integer coefficient \(\beta\) making the starting matrix positive with bounded inverse one has
\[
                         D\gg k/(\log k)^{O(1)} .                     \tag{2}
\]
Such coefficients exist and include the new least integer.
Both choices have zero augmentation for the multiplier, polynomial coefficient sum for the starting matrix and eigenvalue \(2^{-m}\) on the prescribed subspace of trace at least \(3k/4\).
Neither assertion requires a representation of the final group extending a given representation of the initial one.

## Argument

### Positive definite functions at the free group spectral edge

Put \(\varphi_r(g)=r^{|g|}\), where \(0<r<1\) and the length is reduced word length.
This is the positive definite function of [Haagerup, Lemma 1.2, p. 281](../literature/pdf/Haa79.pdf#page=3), with parameter \(-\log r\).
Indeed take the finite subtree spanned by any finite list of vertices of the Cayley tree.
At each edge use two unit vectors with inner product \(r\), choosing one for each of the two sides.
The tensor over the edges at a vertex then has inner product \(r^{|g^{-1}h|}\) with the tensor at the other vertex, since precisely the separating edges contribute \(r\).
This proves all the required Gram inequalities.

Given \(p>2\), fix \(3^{-1/2}<r<3^{-1/p}\).
Then \(\varphi_r\in\ell^p\) by counting the \(n_j=4\cdot3^{j-1}\) words of length \(j\ge1\).
Extend the function linearly on the group ring.
For the average \(U_j\) on the sphere of radius \(j\), with \(U_0=1\), put
\[
               \psi_n(x)=\frac{\varphi_r(U_n^* x U_n)}
                                  {\varphi_r(U_n^*U_n)} .
\]
This is again normalized positive definite and in \(\ell^p\), by positivity on squares, strict positivity of the denominator and finite translation sums.
We have \(A U_n=3U_{n+1}+U_{n-1}\) for \(n\ge1\), counting the three noncancelling choices and one cancellation.
For two independent uniform words of lengths \(j,l\) let \(B_0\) be their common prefix length.
Then
\[
       r^{-j-l}\varphi_r(U_j^* U_l)=\mathbb E r^{-2B_0},\qquad
       \Pr(B_0\ge i)=1/n_i\quad (1\le i\le\min(j,l)).
\]
The expectation tends to the same finite positive limit as \(\min(j,l)\to\infty\), by summing the increments of \(r^{-2i}\) against these probabilities and using \(3r^2>1\).
Consequently \(\psi_n(A)\to3r+r^{-1}>2\sqrt3\).
Fixing \(n\) large gives \(\psi=\psi_n\) with
\[
                  0\le \psi(F)=(1-\eta) f<f                        \tag{3}
\]
for a constant \(\eta>0\), since \(F=(1-a)^*(1-a)+(1-c)^*(1-c)\).
The regular lower endpoint \(f\) is the normalization in C2552 and [Kesten, Theorem 3, p. 347](../literature/pdf/Kes59.pdf#page=12).

### The leading coefficient of the regular threshold

Let \(\pi\) be the range projection of a single \(16\)-square block \(S\) of \(S_*\), and \(\Pi\) its repetition.
The entry \(B=\pi_{22}\) is positive invertible.
Indeed projection onto the second coordinate maps the range of \(S\) onto the full coordinate with bounded right inverse by invertibility of \(S_{21}\), and \(B\) is the product of that coordinate map with its adjoint.
Let \(s=\|B\|>0\).
Use the length \(m+1\) digit chains, the shift \(N\) and the matrices of C2552 to write
\[
  D_1=(I+N^m)(2I-N),\qquad
  K_m=-\Pi\operatorname{sym}(W_1^* D_1 W_2)\Pi,\qquad
  \Lambda_m=s\|D_1\| .
\]
Here \(\operatorname{sym}(Z)=Z+Z^*\), and \(\Lambda_m\) is bounded above and away from zero since \(\|D_1\|\le6\), \(\|D_1^{-1}\|\le2\).

The maximum of the spectrum of \(K_m\) equals \(\Lambda_m\).
For \(Q_i=W_i\Pi\) we have \(Q_iQ_j^*=\delta_{ij}(I_b\otimes B)\) by the choice of distinct copies.
Thus \(Q_i^*(I_b\otimes B^{-1/2})\) are isometries with orthogonal ranges in \(\Pi\).
On their sum \(K_m\) identifies with
\[
                \begin{pmatrix}
                 0&-D_1\otimes B\\ -D_1^*\otimes B&0
                \end{pmatrix}
\]
and it vanishes on the orthogonal complement.
The largest singular value of the scalar \(D_1\) occurs at least \(b/(m+1)\) times because all the chains are identical.
After taking the scalar singular value decomposition and diagonalizing the two by two pairs, there are at least that many positive blocks \(\|D_1\|B\).
For each fixed \(\xi>0\), faithfulness gives strictly positive trace for the spectral projection of the fixed \(B\) on \([s-\xi/6,s]\).
Hence inside \(\Pi\) we have
\[
  K_m\ge(\Lambda_m-\xi)I\quad\text{on a subspace of trace }
                               \gg_\xi k/m .                         \tag{4}
\]

There is a uniformly bounded matrix \(J_0\) over \(\mathcal N(H_0)\) such that
\[
                     S_* J_0=\Pi,\qquad T J_0=0 .
\]
First solve \(S_*x=y\) for \(y\in\Pi\) by using only the first positions.
In [C2495 (6)](Yin_C_A2495_v1.md#a-large-kernel-with-an-invertible-coordinate-map), apply the inverse of the pivot to the first coordinate in each copy.
This gives a bounded equivariant linear section of norm independent of \(m\).
Both \(W_i x\) vanish, so \(\|Tx\|=o(m_0)\|y\|\) in view of the condition on \(m_0\).
Use the rescaled inverse on \(\ker S_*\) in C2552 at (5) with the remaining coordinates set to zero.
It gives an equivariant correction \(u\in\ker S_*\) with \(Tu=-Tx\) and \(\|u\|=O(\|Tx\|/m_0)\).
Define \(J_0\) by this corrected section after \(\Pi\).

We obtain, in operator norm,
\[
  J_0^*GJ_0=\Pi,\qquad
             -m_0^{-2}J_0^*A_0 J_0=K_m+o(1).                       \tag{5}
\]
Indeed the term with \(LMR\) vanishes by \(TJ_0=0\), the terms of order one are bounded, and the final term of C2552 (2) uses
\(\bar L M\bar R=m_0^2 W_1^* D_1 W_2+o(m_0^2)\).
Conversely on the full space C2552 (2) gives
\[
                -A_0\le m_0^2(\Lambda_m+o(1))S_*^2+2T^*T .
\]
Here the outside \(S_*\) has range in \(\Pi\), and the connector with \(M\) has absolute quadratic form bounded by \(2T^*T\).

For the supremum of \(-\langle v,A_0v\rangle/\langle v,Gv\rangle\) on the orthogonal complement of \(\ker G\), the last bound gives at most \(m_0^2(\Lambda_m+o(1))\).
Equation (5) gives the matching lower estimate by taking unit data in \(\Pi\) approaching the upper endpoint of \(K_m\).
Projecting the test vector \(J_0 y\) off \(\ker G\) cannot lower the quotient, since \(A_0\) acts by \(2^{-m}\) on this reducing subspace and the denominator is unchanged.
By the exact threshold formula of C2552 and \(m_0\to\infty\),
\[
                       \beta_* f/m_0^2=\Lambda_m+o(1).             \tag{6}
\]

### The obstruction for the usual multiplier

Apply \(\Phi\) of C2553 with \(\psi\) of (3).
By (5)–(6),
\[
        m_0^{-2}J_0^*\Phi(X)J_0=-K_m+(1-\eta)\Lambda_m\Pi+o(1),
        \qquad \|J_0^* X J_0\|=O(m_0^2).
\]
Choose \(\xi\) in (4) less than one quarter of \(\eta\inf_m\Lambda_m\).
The first displayed operator is then at most a fixed strictly negative constant in form on a subspace of trace \(\gg_p k/m\) for all large \(m\).
The squared norm in the summed trace of its negative part is \(\gg_p k/m\).
Indeed the compression of the negative part dominates the corresponding positive multiple of the projection, and compression does not increase that norm.

There is a fixed \(u>0\) with \(\|X\|\le k^u\) for large \(m\), by the polynomial coefficient bounds and (6).
We can assume \(D\le k\).
Use C2553 (4) with \(J_0\), \(d\le D\), \(h\le4D\), dividing by \(m_0^4\).
The case \(h=0\) is excluded by the negative part.
It follows that
\[
                       k/m\ll_p k^{(3+2u)(1-2/p)} D .
\]
Choosing \(p>2\) sufficiently close to two gives (1).
All test parameters in this argument are fixed before sending \(m\) to infinity.

### A multiplier varying with the length

For the second assertion take an even \(l\asymp\log m\), set \(D_j'=n_j U_j\) and \(c_l=l^2 3^{l/2}\).
Replace \(F\) by
\[
                 F_l=n_{2l}(c_l-D_l')+(n_l-c_l)D_{2l}' .             \tag{7}
\]
This is an integral selfadjoint polynomial in \(A\) by the sphere recurrence, with zero augmentation.
We have \(\|D_j'\|\le(j+1)\sqrt{n_j}\) by [Haagerup's inequality](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain).
Thus
\[
      \|F_l-n_{2l}c_l I\|=o(n_{2l}c_l),\qquad \|F_l\|\asymp n_{2l}c_l .
\]
Indeed the two errors relative to \(n_{2l}c_l\) are \(O(1/l)\) and \(O(1/(l\,3^{l/2}))\).
In particular \(F_l\ge I\) eventually and its coefficient sum is polynomial in \(m\).
Take
\[
        r=3^{-1/2}\exp(4\log l/l),\qquad p=2+32\log l/l .
\]
Then \(r<1\) for large \(l\), \(\log(3r^p)\le-4\log l/l\), and summing the geometric series gives \(\|\varphi_r\|_p\ll l\).
Furthermore
\[
         \varphi_r(F_l)/n_{2l}=(1-r^l)\big(c_l-(n_l-c_l)r^l\big).
\]
Since \((n_l-c_l)r^l/c_l\asymp l^2\), this gives \(\varphi_r(F_l)\le-\|F_l\|\) for large \(l\).

Write \(X_l=A_0\otimes I+\beta G\otimes F_l\).
The negative direction in (5) requires \(\beta\ge1\) for positivity, and an integer of order \(m_0^2\) suffices by the bound on \(-A_0\), or directly by C2552 (2) retaining \(2^{-m}I\).
The coefficient sum of \(X_l\) is polynomial for the stipulated \(\beta\).
We have \(\|A_0\|,\|G\|\ll m_0^2\) and \(G\ge c m_0^2 I\) in form on the \(b\)-coordinate range of \(W_1^*\), with \(c>0\) independent of \(m\).
Indeed \(L^*W_1^*=m_0P^*+o(m_0)\) and \(\|P^{-1}\|\le1\).
Consequently \(\|X_l\|\ll\beta m_0^2\|F_l\|\), whereas evaluation by \(\varphi_r\) gives on this range
\[
             \Phi(X_l)\le -c'\beta m_0^2\|F_l\| I
\]
for a constant \(c'>0\) and large \(m\).
C2553 (4) with the identity compression and \(b\asymp k\) now gives for \(D\le k\)
\[
                     k\ll l^2 k^{O(1-2/p)}D
                         \le (\log k)^{O(1)}D
\]
since \(\log k\asymp l\).
This proves (2).

In both constructions \(G\) vanishes on \(E_J\) of [C2495 (10)](Yin_C_A2495_v1.md#gaps-for-a-nested-family-of-kernels), where \(A_0\) acts by \(2^{-m}\).
The trace there is at least \(3k/4\).
The estimates prevent the proposed bounded reduction even though these small eigenvalues give a logarithm tending to minus infinity at growing order.
The test uses the separate free group coordinate.
It leaves the original placement of \(F\) inside the group of the pivot and both torsion-free questions of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) open.

## Current assessment

[Selected decision](#decision-reviewed-free-factor)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T14:01 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The uniform obstructions (1)–(2) for the two separate-factor multipliers, allowed operations, parameter choices, polynomial sizes and eigenvalue assertion. |
| argument | [Argument](#argument) | Positive definite tests, repeated top singular values, two-sided asymptotic threshold (6), and the varying sphere polynomial (7). |
| dependency | [C2552](Yin_C_A2552_v1.md#decision-reviewed-character) | Definitions, polynomial bounds, the rescaled inverse and leading expansion at (5), and the least integer formula for the separate multiplier. |
| dependency | [C2553](Yin_C_A2553_v1.md#decision-reviewed-extension) | The test (4) after arbitrary torsion-free extensions and operations, with arbitrary bounded first-factor compression. |
| dependency | [C2495](Yin_C_A2495_v1.md#decision-reviewed-low-spectra) | Pivot factorization, dimension of the kernel and action of the lift at (6), (10)–(11). |
| dependency | [Haa79, Lemma 1.4](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Homogeneous norm estimate for the two sphere sums in (7). |
| support | [Haa79, Lemma 1.2](../literature/pdf/Haa79.pdf#page=3) | Attribution of positive definiteness of the radial exponential on a free group, here proved directly. |
| support | [Kes59, Theorem 3](../literature/pdf/Kes59.pdf#page=12) | The normalization of the regular endpoint, also proved directly in C2552. |

### Decision reviewed-free-factor

| Field | Value |
| --- | --- |
| date | 2026-12-30T14:06 |
| status | proved |
| reason | I verified the two-sided leading threshold by the bounded section, the use of (4) in C2553 before any extension and the sphere estimates. I accept R2533. In (2) the exponent is allowed to depend on the polynomial growth bound for the chosen coefficient family. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The uniform obstructions (1)–(2) for the two separate-factor multipliers, allowed operations, parameter choices, polynomial sizes and eigenvalue assertion. |
| argument | [Argument](#argument) | Positive definite tests, repeated top singular values, two-sided asymptotic threshold (6), and the varying sphere polynomial (7). |
| dependency | [C2552](Yin_C_A2552_v1.md#decision-reviewed-character) | Definitions, polynomial bounds, the rescaled inverse and leading expansion at (5), and the least integer formula for the separate multiplier. |
| dependency | [C2553](Yin_C_A2553_v1.md#decision-reviewed-extension) | The test (4) after arbitrary torsion-free extensions and operations, with arbitrary bounded first-factor compression. |
| dependency | [C2495](Yin_C_A2495_v1.md#decision-reviewed-low-spectra) | Pivot factorization, dimension of the kernel and action of the lift at (6), (10)–(11). |
| dependency | [Haa79, Lemma 1.4](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Homogeneous norm estimate for the two sphere sums in (7). |
| support | [Haa79, Lemma 1.2](../literature/pdf/Haa79.pdf#page=3) | Attribution of positive definiteness of the radial exponential on a free group, here proved directly. |
| support | [Kes59, Theorem 3](../literature/pdf/Kes59.pdf#page=12) | The normalization of the regular endpoint, also proved directly in C2552. |
| review | [R2533](../audits/reviews/Yin_R_A2533_v1.md#finding) | Independent review of both multipliers, allowed sequences, eigenvalue and norm estimates and the direct source uses. |
