---
author: Yin
---

# The exact logarithmic determinant at critical two-factor data

At spectral radius one in the two-factor test the inverse of the sum always fails to be square integrable.
The same determinant formula continues to hold there.
The inverse has an explicit tail bound and the exponent can be attained by integral matrices on a torsion-free free product.

I derived the endpoint result for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
It complements the [strict test in C1709](Yin_C_A1709_v1.md#statement).

## Statement

Take \(T=A+B\), \(A\in M_n(LG),\ B\in M_n(LH)\) on a free product \(\Gamma=G*H\) of discrete groups, \(n\ge1\).
Use the entrywise trace \(E\), the trace \(\mathrm t\) summed on diagonals and \(\ell(T)=\mathrm t\log |T|\).
Suppose constant matrices \(X,Y,Z,W\in M_n(\mathbb C)\) give
\[
           P=\begin{pmatrix}X&Z\\Y&-W\end{pmatrix}\ \text{invertible},
           \qquad M=AX+Y,\quad N=BZ+W\ \text{both injective}.
\]
Suppose the following matrices are square integrable in their respective factors and centered, meaning \(Ea=Eb=0\).
\[
                a=M^{-1}(W-AZ),\qquad b=N^{-1}(Y-BX).
\]
Assume
\[
           \rho(\Phi_b\Phi_a)=1,\qquad
           \Phi_a(c)=E(a^*ca),\quad\Phi_b(c)=E(b^*cb).
\]
Then \(M^{-1},N^{-1}\) are square integrable, \(T\) is injective, and all logarithmic determinants below are finite with
\[
                        \ell(T)=\ell(M)+\ell(N)-\log|\det P|.        \tag{1}
\]
The inverse of \(T\) is not square integrable, but
\[
                 \mathrm t\mathbf1_{[0,s]}(|T|)\le C s^{1/n}
                             \qquad(0<s\le1).                        \tag{2}
\]
In particular every inverse moment of order \(0<p<1/n\) is finite.
The exponent in (2) is optimal for every \(n\).

## Argument

### Both alternating directions

Put
\[
           F=\begin{pmatrix}I&-a\\-b&I\end{pmatrix},\qquad
           K=\begin{pmatrix}A&I\\B&-I\end{pmatrix}.
\]
In the affiliated ring,
\[
      \operatorname{diag}(M,N) F=K P,\quad
      M^{-1}=[I\ \ -a]P^{-1}\binom0I,\quad
      N^{-1}=[-b\ \ I]P^{-1}\binom0{-I}.                            \tag{3}
\]
These follow by multiplying out as in [C1709 (4)–(5)](Yin_C_A1709_v1.md#inverting-the-block-equations) and prove the first integrability assertions.

The Fourier letters of \(ab\) are the products \(gh\) with \(g\in G\setminus\{e\}\), \(h\in H\setminus\{e\}\), with coefficients \(a_g b_h\).
Use only the countable supports involved.
The coefficients are square summable by the Hilbert–Schmidt inequality and yield the product by finite approximation in square norm and continuity in measure.
The positive words are distinct including the empty word, and appending a single nonidentity syllable in \(G\) still gives distinct products of pairs of a word and a final syllable, by free product normal form.
The map in [C1710](Yin_C_A1710_v1.md#statement) for these letters is \(\Phi_b\Phi_a\) by summing first over \(g\).
For \(ba\) it is \(\Phi_a\Phi_b\), also of radius one since the products have the same nonzero eigenvalues.

C1710 with the terminal matrices \(a,b\), respectively, gives affiliated inverses \(S=(I-ab)^{-1}\), \(U=(I-ba)^{-1}\) and
\[
             F^{-1}=\begin{pmatrix}S&Sa\\Ub&U\end{pmatrix},
             \qquad \mathrm t\mathbf1_{(t,\infty)}(|F^{-1}|)
                                      =O(t^{-1/n})\quad(t\to\infty).
\]
Indeed direct multiplication on the right gives the identity, and the sum estimate [C1710 (3)](Yin_C_A1710_v1.md#elementary-tail-comparisons) combines the four block bounds.
Moreover \(S\) is not square integrable and \(\ell(I-ab)=0\).

### Transfer to the sum

Equation (3) makes \(K\) invertible in the affiliated ring and elimination of its lower right block gives invertibility of \(T\) there.
For the logarithms use the [HS07 ring and product formula](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), restoring the trace mass after normalization.
The shears eliminating the last blocks of \(K,F\) have square integrable entries and so do their inverses.
Conjugacy to the inverse by a sign change gives logarithm zero for each shear.
Thus \(\ell(K)=\ell(T)\) and \(\ell(F)=\ell(I-ab)=0\), proving (1) by (3).

For the upper tail write \([V\ \ V']=[X\ \ Z]F^{-1}\) and \(\binom u{-v}=P^{-1}\binom0I\).
Addition of the two rows in (3) after right multiplication by \(F^{-1}\) gives \(T[V\ \ V']=[M\ \ N]\).
Thus
\[
                        T^{-1}=Vu+V'v-Xu ,
\]
since \(Xu=Zv\) and \(Yu+Wv=I\).
Only bounded constant multipliers enter this expression for the inverse in terms of \(F^{-1}\).
The same tail estimate as for \(F^{-1}\) follows by C1710 (3), and polar decomposition with the threshold \(1/(2s)\) gives (2).
Integration of the tail proves the moment bound.

If \(T^{-1}\) were square integrable, the same would hold for \(K^{-1}\), by the bounded shears eliminating the last block of \(K\).
But \(F^{-1}=P^{-1}K^{-1}\operatorname{diag}(M,N)\) would then be square integrable, contradicting the result for \(S\).

### Sharpness

Take infinite cyclic groups generated by \(g,h\), and set \(a=J_n(1)g,\ b=Ih,\ A=a^{-1},\ B=-b\), with \(J_n(1)\) the upper Jordan block.
These choices have integral coefficients and arise from \(X=W=I,\ Z=Y=0\).
The product \(ab=J_n(1)gh\) is the example in [C1710](Yin_C_A1710_v1.md#failure-of-the-second-moment-and-sharpness) with infinite order generator \(gh\).
Since \(T=a^{-1}(I-ab)\) and \(a^{-1}\) is bounded, spectral comparison transfers the matching lower count to \(T\) at a constant change of scale.

## Current assessment

[Selected decision](#decision-reviewed-critical-factors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:37 |
| status | open |
| reason | The endpoint and the transfer between the two inverse problems await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Critical logarithmic formula, sharp power bound and failure of the inverse second moment. |
| argument | [Argument](#argument) | Alternating letters with one terminal syllable, block inversion and a Jordan example. |
| dependency | [C1710](Yin_C_A1710_v1.md#decision-initial) | The critical inverse, logarithm and terminal bound for distinct words, including sharpness. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring and multiplicativity. |

### Decision reviewed-critical-factors

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:40 |
| status | proved |
| reason | Both terminal products satisfy the critical bound, and the block equations transfer it to the sum while precluding a finite second inverse moment. R1671 checks this application and R1670 verifies its analytic input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Critical logarithmic formula, sharp power bound and failure of the inverse second moment. |
| argument | [Argument](#argument) | Alternating letters with one terminal syllable, block inversion and a Jordan example. |
| dependency | [C1710](Yin_C_A1710_v1.md#decision-reviewed-critical-words) | The critical inverse, logarithm and terminal bound for distinct words, including sharpness. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring and multiplicativity. |
| review | [R1671](../audits/reviews/Yin_R_A1671_v1.md#finding) | Independent inspection of the full transfer and sharpness, conditional on C1710. |
