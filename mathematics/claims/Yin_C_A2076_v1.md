---
author: Yin
---

# Intersections of conjugates forced at every depth by successive Gram identities

In [C2074](Yin_C_A2074_v1.md#statement) an infinite string forces a strictly descending sequence \(H_j\) by [C2075](Yin_C_A2075_v1.md#statement).
Here \(H_m\) must have **at least \(2^m\) distinct cosets** with a common infinite intersection of the associated conjugates.
A particular pairwise intersection carries an integral counterexample, with a bound on size and coefficients independent of the depth.

I obtained the result for Yin on 27 December 2026 UTC for the torsion-free part of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The calculation follows the Fourier coefficients of a single small spectral projection through a sequence of translations.
For the stronger conclusion about a pair we compress a positive matrix to a finite union of cosets, using double cosets as in [C1333](Yin_C_A1333_v1.md#selecting-parts-of-either-factor).

## Statement

Assume a single infinite string as in [C2074 (1)](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step).
Use the notation of [C2075 (3)–(5)](Yin_C_A2075_v1.md#the-iteration).
In particular \(A_j=I-T_j,\ P_j=A_j^*A_j,\ C_j=I-T_j^2=A_{j+1}^*D_j A_{j+1}\) and \(H_{j+1}\le H_j\cap\ker\chi_j\).
Use the regular trace summed on matrix diagonals, denoted by \(\mathrm t\).
For \(t>0\) put
\[
  p=p(t)=\mathbf1_{[0,e^{-t}]}(|A_0|),\qquad \delta=\mathrm t(p),
       \qquad
  \mu_t(E)=\frac{\sum_{g\in E}\|p_g\|_{\rm HS}^2}{\delta}
                                             \quad(E\subseteq G).    \tag{1}
\]
Here \(p_g\) are the matrix Fourier coefficients.
The measures \(\mu_t\) are probabilities by orthogonal expansion.
We have \(\delta\asymp 1/t\) for large \(t\) by C2074.

For every \(m\ge1\) there exist \(2^m\) distinct right cosets \(H_m w\), including the identity coset, such that for
\[
                 J=\bigcap_w w^{-1}H_m w
\]
one has
\[
 \limsup_{t\to\infty}\mu_t(J)>0,\qquad
          [J\cap H_j:J\cap H_{j+1}]\ge2
                         \quad\text{for all sufficiently large }j. \tag{2}
\]
In particular \(J\) is infinite.
All representatives can be taken in \(H_0\).
The same assertion holds with every \(H_j\) replaced by \(R(P_j)\) from C2075, for the same \(p\).
We assert existence of a family separately for each \(m\) and each of the two chains.

There is also a label \(x\) of \(T_{m-1}\) in \(H_{m-1}\), odd under \(\chi_{m-1}\), such that
\[
                 J_1=H_m\cap x^{-1}H_m x                            \tag{3}
\]
has both properties in (2) and carries a **positive injective integral** matrix \(B\) with
\[
 \begin{split}
   &\operatorname{size}(B)\le kK,\qquad
      \|B\|_{\ell^1}\le K^2(kq^2+K^2),\\
   &\limsup_{v\to\infty} v\,\mathrm t\mathbf1_{[0,e^{-v}]}(B)>0,
                   \qquad \mathcal P_{J_1}(B)=-\infty .             \tag{4}
 \end{split}
\]
In particular this pairwise intersection cannot be sofic by the [integral determinant bound used in C451](Yin_C_A0451_v1.md#statement).
This holds for the second chain as well.
A common right translate of the pair \(H_m,H_m x\) can be included in the family of (2).
We do not claim (4) on the full intersection of that family.

## Argument

### Fixed levels seen from the first small projection

Use either chain throughout, writing \(H_i\) for its subgroups.
Set \(X_j=E_{H_j}T_j\), retaining just the labels in \(H_j\).
By [C2075 (1)–(5)](Yin_C_A2075_v1.md#the-iteration),
\[
  \frac1{1+K}P_j\le E_{H_j}P_j\le c_j P_j,\qquad
                   (I-X_j)^*(I-X_j)\le E_{H_j}P_j .
\]
Here \(c_j<\infty\), and no uniformity in \(j\) is needed.
Since \(C_j^2\le L^2 P_j\) and \(a P_{j+1}\le C_j\), for each fixed \(j\)
\[
 \|A_j p\|=O_j(e^{-t/2^j}),\qquad
 \|(I-X_j)p\|=O_j(e^{-t/2^j}).                                    \tag{5}
\]
Indeed \(a\|A_{j+1}p\|^2\le\|p C_j p\|\le L\|A_jp\|\), starting with \(\|A_0p\|\le e^{-t}\).
For the rest of the proof fix \(m\) and put \(H=H_m\).
The projection
\[
               r=\mathbf1_{[0,e^{-t/2^m}]}(E_H P_m)
                                    \in M_k(\mathcal N(H))
\]
satisfies
\[
             \mathrm t(r)=O_m(\delta),\qquad
             \|(I-r)p\|_2=o(\sqrt\delta).                           \tag{6}
\]
The trace bound follows by C2075 and the ratio to \(1/t\) in C2074.
For the norm, \(I-r\le e^{t/2^m}E_H P_m\), so use \(\mathrm t(pP_m p)\le\delta\|A_mp\|^2\) and (5).
Throughout, \(\|\cdot\|_2\) is from the summed trace.

### Passing between intersections

We first show that for any subgroup \(V\) and any group label \(x\),
\[
 \limsup_{t\to\infty}\mu_t(x^{-1}V)>0
 \quad\Longrightarrow\quad
 \limsup_{t\to\infty}\mu_t(H\cap x^{-1}V x)>0 .                      \tag{7}
\]
The proof works along any subsequence realizing a positive lower bound.
Set \(u=E_V(xp)\).
By (1), \(\|u\|_2^2\ge c\delta\) there for some \(c>0\).
Writing \(r'=xrx^{-1}\), we have
\[
     \|u\|_2^2=\mathrm t(u^*xp)=\mathrm t(u^* r' xp)+o(\delta)
\]
by (6).
Cauchy–Schwarz gives \(\|r'u\|_2^2\ge c^2\delta/4\) for large \(t\).
Let \(W=V\cap x H x^{-1}\).
Compression gives \(uu^*\le E_V(xp x^{-1})\), and \(E_V r'=E_W r'\).
Thus
\[
  \frac{c^2}4\delta
    \le\mathrm t((E_V r')uu^*)
    \le\mathrm t(r' E_W(xp x^{-1}))
    \le \sqrt{\mathrm t(r)}\,\|E_{H\cap x^{-1}Vx}p\|_2 .
\]
This proves (7).
Taking \(V=G,x=1\) gives the positive limsup for \(H\) itself.

If a subgroup \(V\) has positive limsup in (1), fix a sequence with \(\mu_t(V)\ge c>0\).
For any fixed \(j\), (5) gives
\[
 \sqrt c\sqrt\delta\le\|E_V p\|_2
    \le\sum_{x\in\operatorname{supp}X_j}
                 \|(X_j)_x\|\,\|E_V(xp)\|_2+o_j(\sqrt\delta).
\]
Since the sum of coefficient norms is at most \(K/q\), one of the labels satisfies
\[
        \mu_t(x^{-1}V)\ge c/(4L^2)                                  \tag{8}
\]
along a subsequence.
By (7) we can therefore replace \(V\) by \(H\cap x^{-1}Vx\) with a label chosen at any prescribed level.

The second part of (2) holds for **every** \(V\) in place of \(J\) with positive limsup.
Indeed, use the same starting sequence with \(\mu_t(V)\ge c\) and pass to a diagonal subsequence on which the masses of all the countably many cosets from the \(X_j\) converge.
For each \(j\) choose a label \(x_j\) as in (8) with limiting mass at least \(c/(4L^2)\).
Only finitely many distinct cosets \(x_j^{-1}V\) are possible since they are disjoint when different.
Apart from finitely many last occurrences, there is some \(l>j\) with \(x_j^{-1}V=x_l^{-1}V\).
Then \(x_j x_l^{-1}\in V\cap H_j\) is odd under \(\chi_j\) since \(x_l\in H_{j+1}\).
This proves the index assertion.

### Selecting distinct cosets

Use the list of indices formed recursively by starting with the empty list and, for \(j=m-1,m-2,\ldots,0\), replacing the current list by itself, then \(j\), then itself again.
It has length \(2^m-1\).
Every nonempty contiguous sublist has a unique occurrence of its least index, by induction.

Start with \(V=H\) and apply (7)–(8) in this order.
The new subgroup at each step is \(H\cap x^{-1}Vx\).
Thus the representatives for its conjugates of \(H\) are the identity and the former list of representatives each multiplied by \(x\) on the right.
The final representatives are exactly the successive suffix products of the chosen labels, including the empty product.
Any two determine different right cosets of \(H\), since after canceling their common suffix the intervening product is odd for the character at its least index, whereas \(H\) lies in the kernel of that character.
This proves (2).
It remains to show that the very first label can be selected to give (4).

### A large term in a double coset

Write \(T=T_{m-1}, C=C_{m-1}, Z=E_H C\).
The inequalities \(aP_m\le C\le dP_m\) and (5) with the restriction estimates give
\[
  \frac{a}{(1+K)d}C\le Z\le \frac{d c_m}a C,\qquad
           \mathrm t(Zp)=O_m(\delta e^{-2t/2^m}).                   \tag{9}
\]
Take \(u=E_H p\), a positive contraction of trace \(\delta\).
On a sequence tending to infinity we have \(\|u\|_2^2\ge c\delta\) by (7).
Since \(X_{m-1}p\) approximates \(p\) by (5),
\[
                 \mathrm t(u X_{m-1}p)=\|u\|_2^2+o(\delta).
\]
Group the labels of \(X_{m-1}\) into double cosets of \(H\).
Each is a full part \(T_D\) of \(T\) on such a double coset \(D\), since \(H\le H_{m-1}\).
After passing to a subsequence some such \(D\) satisfies
\[
                  |\mathrm t(u T_D p)|\ge c'\delta
\]
for a fixed \(c'>0\).
In particular \(\|T_D^* u\|_2\ge c'\sqrt\delta\).
Also some label \(x\) of \(T_D\) has \(\mu_t(x^{-1}H)\) bounded below by a positive constant on a further subsequence.
Indeed insert \(E_H\) on \(T_Dp\) in the pairing with \(u\) and bound each term by the coefficient norm times \(\sqrt\delta\,\|E_H(xp)\|_2\).
Use this \(x\) for the first step of the construction of (2), where its index is \(m-1\).
Thus \(J_1\) satisfies (2) by (7) and the eventual index argument.
The first two representatives \(1,x\) acquire the same right multiplier in all later steps.

Since \(T^*\) commutes with the selfadjoint \(C\), we have
\[
  \|Z^{1/2}T_D^* u\|_2^2
       \le \|Z^{1/2}T^*u\|_2^2
       \le O_m(1)\,\mathrm t(Cu^2)
       \le O_m(1)\,\mathrm t(Zp)
       =O_m(\delta e^{-2t/2^m}).                                    \tag{10}
\]
The first inequality uses orthogonality of different inverse double cosets since \(Z^{1/2},u\) are over \(H\).
The second uses (9) and the norm bound on \(T^*\).
For the third, \(u^2\le u\) gives \(\mathrm t(Cu^2)=\mathrm t(Zu^2)\le\mathrm t(Zu)=\mathrm t(Zp)\).

### Compression to the pairwise intersection

The inverse double coset is \(Hx^{-1}H\).
Write
\[
        T_D^*=\sum_{i=1}^{l} h_i x^{-1} a_i
\]
using just the occupied distinct left cosets \(h_i x^{-1}H\), with \(h_i\in H\), \(a_i\in M_k(\mathbb Q H)\), \(1\le l\le K\).
These \(h_i\) represent distinct left cosets of \(J_1\) in \(H\).
Set
\[
            W=\big(E_{J_1}(h_i^{-1} Z h_s)\big)_{i,s=1}^{l},
                          \qquad B=q^2 W .                          \tag{11}
\]
Here \(W\) is the compression of \(Z\) to the disjoint sets \(h_i J_1\) with the coordinates carried back by \(h_i^{-1}\).
It is positive injective since \(Z\) is positive injective.
The matrix \(q^2 C=q^2 I-(qT)^2\) is integral of coefficient sum at most \(kq^2+K^2\).
Consequently (11) gives both bounds in (4).

Let \(b_t\) be the column of blocks \(a_i u\).
Its operator norm is bounded independently of \(t\), and \(\|b_t\|_2^2=\|T_D^*u\|_2^2\ge(c')^2\delta\) by the left coset decomposition.
Write \(\widetilde W\) for \(W\) conjugated entrywise by \(x\), now over \(xJ_1x^{-1}\le H\).
We have
\[
           \mathrm t(b_t^*\widetilde W b_t)
                       = \|Z^{1/2}T_D^*u\|_2^2 .
\]
Indeed the intervening factors \(x h_i^{-1}Z h_s x^{-1}\) in the expansion on the right can be restricted to \(H\) inside the trace because the exterior factors are over \(H\).
As \(h_i^{-1}Z h_s\) is over \(H\), this selects exactly its coefficients in \(H\cap x^{-1}H x\) before conjugation.

Take \(e_t=\mathbf1_{[0,e^{-t/2^m}]}(\widetilde W)\).
By (10), \(\|(I-e_t)b_t\|_2^2=O_m(\delta e^{-t/2^m})\).
But \(\|e_t b_t\|_2^2\le\|b_t\|^2\,\mathrm t(e_t)\), so \(\mathrm t(e_t)\) is at least a positive multiple of \(1/t\) on the chosen sequence.
Conjugation and restriction to the subgroup preserve the summed trace law.
Multiplication by \(q^2\) now gives the limsup in (4), at \(v=t/2^m-2\log q\).
A decreasing integrable tail \(f(v)\) would have \(v f(v)\to0\) by integration on \([v/2,v]\).
The positive logarithm is bounded and there is no atom at zero, proving (4).
These are necessary conditions for a string, and the existence question is still open.

## Current assessment

[Selected decision](#decision-reviewed-conjugate-intersections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:48 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence at every fixed depth of the specified coset families with (2) for both subgroup chains, and a pair with (2)–(4) included up to a common right translation. |
| argument | [Argument](#argument) | Propagation of Fourier mass, selection of indices and double coset, exact compression in (11), estimates on individual spectral subspaces and divergence. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | The infinite string, injectivity, and two-sided bounds for the singular mass on the logarithmic scale. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | The two descending chains, the sign restrictions, coset and subgroup comparisons for both choices, and injectivity of the positive compressions. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | The integral determinant bound on a sofic group, applied only to the pairwise intersection. |
| support | [C1333](Yin_C_A1333_v1.md#selecting-parts-of-either-factor) | Motivation for using double cosets. The compression and trace formulas are derived here. |

### Decision reviewed-conjugate-intersections

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:54 |
| status | proved |
| reason | I accept the exponential number of cosets with a common infinite intersection in both chains and the separate integral obstruction on a pair. The first property does not imply the second on the full intersection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence at every fixed depth of the specified coset families with (2) for both subgroup chains, and a pair with (2)–(4) included up to a common right translation. |
| argument | [Argument](#argument) | Propagation of Fourier mass, selection of indices and double coset, exact compression in (11), estimates on individual spectral subspaces and divergence. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | The infinite string, injectivity, and two-sided bounds for the singular mass on the logarithmic scale. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | The two descending chains, the sign restrictions, coset and subgroup comparisons for both choices, and injectivity of the positive compressions. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | The integral determinant bound on a sofic group, applied only to the pairwise intersection. |
| support | [C1333](Yin_C_A1333_v1.md#selecting-parts-of-either-factor) | Motivation for using double cosets. The compression and trace formulas are derived here. |
| review | [R2043](../audits/reviews/Yin_R_A2043_v1.md#finding) | Independent verification of (1)–(11), the subsequence argument, coset orientations and the integral compression on a pair. |
