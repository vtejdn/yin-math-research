---
author: Yin
---

# Ordered spectral comparison after adjoining two free generators

Given a positive matrix over a reduced group algebra, one can place nested coordinate spaces under prescribed upper spectral projections when the latter have one spare unit of summed trace and the thresholds can move down slightly.
The change of basis is in the reduced algebra after a free extension.
Applied to the truncated logarithmic loss of a contraction, this gives a scalar diagonal model up to conjugacy.
It dominates the squared modulus of the contraction after exponentiation with the negative sign and loses a controlled amount in the mean logarithm.

I obtained the comparison for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Write \(A(G)=C_r^*(G)\) for a discrete group \(G\), use \(G'=G*\mathbb F_2\), and distinguish the summed matrix trace \(\operatorname{Tr}\) from the normalized trace \(\tau\).
In size \(N\) let \(P_j\) be the projection onto the first \(j\) coordinates.
Take \(0\le H\le TI\) in \(M_N(A(G))\), \(T>0\), and \(T\ge t_1\ge\cdots\ge t_b>0\), \(0\le b<N\), with
\[
               \operatorname{Tr}\mathbf1_{[t_j,T]}(H)\ge j+1
                     \quad(1\le j\le b).                            \tag{1}
\]
For every \(\eta>0\) there is a unitary \(W\in M_N(A(G'))\) satisfying
\[
                    W P_j W^*\le\mathbf1_{(t_j-\eta,T]}(H)
                       \quad(1\le j\le b).                          \tag{2}
\]
All spectral projections are taken in the group von Neumann algebra with matrix coefficients.
In particular, with
\[
       H_0=W\operatorname{diag}\big((t_1-\eta)_+,\ldots,
                         (t_b-\eta)_+,0,\ldots,0\big)W^*,
\]
one has \(f(H_0)\le f(H)\) for every nondecreasing real continuous \(f\) on \([0,T]\).

For a contraction \(X\in M_k(A(G))\), define \(H_X=\min(TI,-\log |X|)\) by continuous functional calculus with value \(T\) at zero, and \(I_T(X)=\tau H_X\).
Write \(A^{(n)}=I_n\otimes A\) for any matrix \(A\).
For any integer \(n\ge1\) and \(\eta>0\) there are \(T\ge d'_1\ge\cdots\ge d'_n\ge0\) and a unitary \(W\in M_{nk}(A(G'))\) such that
\[
  \begin{split}
      Z&=W\big(\operatorname{diag}(e^{-d'_j})\otimes I_k\big)W^*,\\
      \big(|X|^2\big)^{(n)}
           &\le \big(\max(|X|,e^{-T}I)^2\big)^{(n)}\le Z^2,\\
      I_T(X)-2T/n-\eta&\le a:= n^{-1}\sum_j d'_j\le I_T(X).
  \end{split}                                                       \tag{3}
\]
Both constructions preserve the real form when the input has real coefficients.

## Argument

### Successive columns

First use as many fresh free generators as needed.
Start with the identity unitary and suppose \(U\) has been constructed through column \(j-1\).
Write \(Q=U P_{j-1}U^*\), with \(P_0=0\), and put \(R=\mathbf1_{(t_j-\eta,T]}(H)\).
Then \(Q\le R\) by the ordering of the thresholds.
Take \(h_j\) to be the continuous function which is zero up to \(t_j-\eta\), increases linearly to one at \(t_j\) and stays one thereafter.
Take the last \(m=N-j+1\) corner of \(U^*h_j(H)U\), denoted by \(h\).

The projection \(\mathbf1_{[t_j,T]}(H)\wedge(I-Q)\) has summed trace at least \(j+1-(j-1)=2\).
Indeed the map from the first range to \(Q\) by projection has image of trace at most \(j-1\), and its kernel is the intersection, by polar decomposition.
Transporting this intersection by \(U^*\) gives a subspace of the last \(m\) coordinates on which \(h\) equals the identity.
On those coordinates apply [C1684](Yin_C_A1684_v1.md#statement) with \(\beta=\sigma=1\).
Multiply \(U\) on the right by the resulting unitary extended by the identity on the earlier coordinates.
This preserves the preceding columns.
The new column lies in \(R\) because the support of \(h\) transported back by \(U\) is the support of
\[
                            (I-Q)h_j(H)(I-Q),
\]
and \(I-Q\) commutes with \(R\) while \(Rh_j(H)=h_j(H)\).
This proves (2) by induction, including the empty construction with \(W=I\).

At most \(\sum_{m=2}^N m(m+1)/2\) fresh letters are needed.
In the free group on \(a_0,b_0\) the elements \(a_0^i b_0 a_0^{-i}\) for distinct positive integers \(i\) are free generators of their subgroup.
After combining adjacent powers with equal index, the intervening powers of \(a_0\) are nontrivial, so a nonempty reduced word survives.
The embedding extends over \(G\) by free product normal form.
Restriction of the left regular representation to a subgroup is a sum of regular copies on right cosets, preserving norms and the trace on the subgroup algebra.
This puts the whole construction in the asserted extension, with equality of the functional calculi on the original subgroup.

For every \(s\in[0,T]\) the projection \(\mathbf1_{(s,T]}(H_0)\) is zero or one of the \(W P_j W^*\) with \(t_j-\eta>s\).
Thus it lies under \(\mathbf1_{(s,T]}(H)\).
Approximating \(f\) uniformly by constants plus positive combinations of these upper steps proves the functional inequality.
In particular \(e^{-2H}\le e^{-2H_0}\) by taking \(f(t)=-e^{-2t}\).
This use of the upper projections avoids any operator monotonicity assumption on the exponential.

### Truncated logarithms

For \(j=1,\ldots,n\) let \(d_j\) be the largest \(t\in[0,T]\) such that
\(\tau\mathbf1_{[t,T]}(H_X)\ge j/n\).
The maximum exists by continuity of the trace on decreasing projections.
Set \(d_0=T\), \(d_{n+1}=0\).
For \(s\in[0,T]\), the number of \(1\le j\le n\) with \(d_j\ge s\) is the integer part of \(n\tau\mathbf1_{[s,T]}(H_X)\).
Integrating in \(s\) gives
\[
             I_T(X)-T/n\le n^{-1}\sum_{j=1}^n d_j\le I_T(X).
\]
Use \(H=H_X^{(n)}\), \(N=nk\), and take the list \(d_{j+1}\) for \(j=1,\ldots,n\), each repeated \(k\) times, omitting all zeros.
At the last position \(jk\) of each nonzero block the available summed trace is at least \((j+1)k\), so (1) holds throughout.
With \(d'_j=(d_{j+1}-\eta)_+\), shifting the list costs at most \(T/n\) in the mean and lowering the entries costs at most \(\eta\).
The exponential comparison yields (3).
The cutoff functions are real and the preceding column selection preserves real coefficients by C1684.

## Current assessment

[Selected decision](#decision-reviewed-ordered-spectra)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:24 |
| status | open |
| reason | The support in the successive corners and the loss from the spectral quantiles await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous comparison of upper spectral spaces with coordinate projections and a one-sided scalar diagonal model of the clipped modulus. |
| argument | [Argument](#argument) | Use a new free family in each remaining corner, place the resulting columns in nested spectral spaces and integrate the resulting upper projection inequalities for a shifted quantile list. |
| dependency | [C1684](Yin_C_A1684_v1.md#decision-initial) | First column in a prescribed support, with real coefficients for real input. |

### Decision reviewed-ordered-spectra

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:28 |
| status | proved |
| reason | I accept the proof after verifying the spare trace in each corner, the commutation with the containing spectral projection and the exact tally for repeated quantiles. The column lemma C1684 is now established. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous comparison of upper spectral spaces with coordinate projections and a one-sided scalar diagonal model of the clipped modulus. |
| argument | [Argument](#argument) | Use a new free family in each remaining corner, place the resulting columns in nested spectral spaces and integrate the resulting upper projection inequalities for a shifted quantile list. |
| dependency | [C1684](Yin_C_A1684_v1.md#decision-reviewed-free-column) | First column in a prescribed support, with real coefficients for real input. |
| review | [R1645](../audits/reviews/Yin_R_A1645_v1.md#finding) | Full inspection including the column construction at the parameters used here. |
