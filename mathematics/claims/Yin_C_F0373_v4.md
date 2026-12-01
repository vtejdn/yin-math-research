---
author: Yin
---

# Restoring large first-color entries and localizing the ordinary logarithmic loss at \(i\)

<a id="statement"></a>
## Power-law first color and the original determinant

Use the [shared Wigner product](Yin_C_F0373_v1.md#statement) for the [fixed-shift scalar Task](../tasks/Yin_T_F0014_v1.md#contract).
The real symmetric \(X\) has zero diagonal and independent strict upper entries \(\pi M_{ab}/\sqrt{15N}\), where the independent symmetric integers have magnitude probabilities \(k^{-4}/\zeta(4)\), \(k\ge1\).
The independent symmetric \(Y,Z\) have independent signs divided by \(\sqrt N\) on and above the diagonals.
Let \(A=2+X\), \(B=XY+YX+ZYZ\), \(S=|A|^{1/2}\), \(Q=\mathbf1_{(-\infty,0)}(A)\), \(r=\operatorname{rank}Q\), \(J=I-2Q\), \(C=SBS\) and \(M=C-iJ\).
Write \(U_N=N^{-1}\log|\det(AB-i)|\).
For \(T\ge1\), let \(U_N^{[T]}\) be the statistic in which all integer magnitudes above \(T\) in \(X\) are set to zero.
The coupling between the two statistics uses the same sample, and \(J_T\) counts the censored strict upper edges.
For all sufficiently large \(N\),
\[
 \Pr\{\,U_N<U_N^{[T]}-48 J_T\log N/N\,\}
 \le C_0 N^2T^{-3}(N^{-4}+T^{-1})
 \qquad(T\ge1).
\]
In particular the positive part of \(U_N^{[\sqrt N\log^2(N+2)]}-U_N\) tends to zero almost surely along all dyadics, under every cross-size coupling.
The modified first-color norm is \(O(\log^2(N+2))\) eventually on these dyadics almost surely.
At each fixed \(b\ge1\), \(T=b\sqrt N\) instead gives \(\limsup_N\Pr\{U_N<U_N^{[T]}-\varepsilon\}\le C_0' b^{-4}\) for each fixed \(\varepsilon>0\).

On the original unmodified matrices, \(\mathbb E(r/N)\le C_1N^{-1/6}\).
Let \(s_j(M)\) be the singular values and \(L_N=N^{-1}\sum_j\log^+(N^{-3}/s_j(M))\).
For every \(0<\varepsilon<1/6\), replacing its clip \(N^{-3}\) by \(N^{-3}\exp(-N^{1/6-\varepsilon})\) changes \(L_N\) by a quantity tending to zero in probability in all dimensions and almost surely along the dyadics under every coupling.
For the [free logarithm](Yin_C_F0358_v3.md#comparison) \(u(i)=\tau\log|(2+s_x)(s_xs_y+s_ys_x+s_zs_ys_z)-i|\), the ordinary deficit \(u(i)-U_N\) equals this remaining excess up to errors converging to zero in the same senses.
The excess beyond the stated depth and the equality of the ordinary limsup remain open.

<a id="argument"></a>

<a id="raw-tail-restore"></a>
## Restoring large original first-color integers

Write the ordinary statistic as \(V_N=U_N\) for the entry restoration calculation below.
In size \(N\) let \(V_N=N^{-1}\log|\det((2+X)(XY+YX+ZYZ)-i)|\).
In \(V_N^{[T]}\) set both reflected entries to zero whenever their strict upper raw integer \(M_{ab}\) satisfies \(|M_{ab}|>T\); keep every other entry and both other colors unchanged.
For \(T\ge1\) and all sufficiently large \(N\), let \(J_T\) be the number of such edges.
There is an absolute constant \(C\) such that
\[
 \Pr\{\,V_N<V_N^{[T]}-48 J_T\log N/N\,\}
       \le C N^2T^{-3}(N^{-4}+T^{-1}).
 \tag{1}
\]
Both logarithms here are finite in every configuration by the [algebraic exclusion](Yin_C_F0373_v1.md#exact), whose proof allows arbitrary integer entries, including the added zeros.

Condition on \(Y,Z\), the exceedance indicators and the nonexceeding values of the first-color entries.
Order the flagged edges lexicographically, independently of their still-hidden values.
Their independent conditional laws are the symmetric integer law conditional on \(|M_{ab}|>T\).
At each step let \(M_{ab}=t\) be the signed integer parameter being restored, with later edges still zero.
Its normalized matrix perturbation is \(tH\) with \(H=\pi(e_ae_b^{\mathsf T}+e_be_a^{\mathsf T})/\sqrt{15N}\).
At the zero value of this entry write \(A_0=2+X_0,\ B_0=X_0Y+YX_0+ZYZ\).
The polynomial matrix in the determinant changes from \(A_0B_0-i\) by
\[
   t\{H B_0+A_0(HY+YH)\}+t^2H(HY+YH).
\]
Every changed column lies in the sum of the ranges of \(H,A_0H,A_0YH\), of dimension at most six.
Consequently \(f(t)=\det((A_0+tH)(B_0+t(HY+YH))-i)\) has degree at most twelve: after a constant invertible row operation only at most six rows change, with degree at most two each.
At each intermediate configuration \(f(0)\ne0\) by the same transcendental normalization.
Factoring over complex roots gives \(|f(t)/f(0)|=\prod_{j=1}^d |1-t/z_j|\) for \(d\le12\).
If this is below \(N^{-48}\), some \(|t-z_j|<N^{-4}|z_j|\); a nonzero constant polynomial cannot give the event.

For \(0<\delta<1/2\) and any complex \(z\), the conditional tail law satisfies
\[
   \Pr\{|t-z|\le\delta|z|\,\big|\,|t|>T\}\le C(\delta+T^{-1}).
\]
Indeed an occupied disk requires \(|z|\ge T/(1+\delta)\).
It contains at most \(2\delta|z|+2\) integers, each with \(|t|\ge(1-\delta)|z|\) and each conditional atom of mass at most \(C T^3 |z|^{-4}\), using the lower bound \(cT^{-3}\) for the conditioning probability.
Taking \(\delta=N^{-4}\) and including all roots gives a per-step conditional failure bound uniform in every previously exposed value.
Outside any step failure, the sum of the negative increments of the unnormalized logarithm is at most \(48J_T\log N\).
The conditional union bound and \(\mathbb E J_T\le C N^2T^{-3}\) prove (1).

For \(T_N=\sqrt N\,b_N\) with \(b_N\to\infty\), (1) and Markov imply \((V_N^{[T_N]}-V_N)_+\to0\) in probability.
Taking \(b_N=\log^2(N+2)\), both the exceptional bounds and the Markov probabilities for \(J_T\log N/N\) are summable on all dyadic dimensions.
Thus \((V_N^{[T_N]}-V_N)_+\to0\) almost surely along the dyadics for every coupling.
By the [truncated norm and maximum-degree argument](Yin_C_F0373_v2.md#thin-mask), \(\|X^{[T_N]}\|=O(\log^2(N+2))\) outside probabilities summable along dyadic sizes: the normalized entries below one have norm \(O(\log N)\), those above one have maximum degree at most two, and each remaining entry has magnitude at most \(\pi b_N/\sqrt{15}\).
The first norm guard can have failure \(O(N^{-2})\), by increasing the fixed constants in the row exponential and sign-moment bounds.
For fixed \(b\ge1\), the same comparison at \(T=b\sqrt N\) gives a \(\limsup_N\) exceptional probability bounded by \(Cb^{-4}\) for any fixed positive normalized loss.
In particular it suffices to obtain the prescribed-point lower limit on favorable dimensions for these truncated integer models with \(b\) tending to infinity.
For fixed \(b\) the raw law depends on \(N\), and the all-dimension bounded-raw-law theorem does not apply to it.

<a id="power-edge"></a>
## Depth of a possible logarithmic loss

The symmetric \(k^{-4}\) mass improves the quantitative bound on \(r=\operatorname{rank}\mathbf1_{\{X<-2\}}\) to
\[
                  \mathbb E(r/N)\le C N^{-1/6}.
 \tag{2}
\]
Write \(T=N^{7/18}\) for a raw magnitude cutoff (constant variance normalizations only change constants), and let \(\delta=N^{-1/9}\).
Choose a smooth nonincreasing \(f_\delta\) equal to one on \((-\infty,-2]\), zero on \([-2+\delta,\infty)\), with \(f'_\delta(x)=\delta^{-1}\psi((x+2)/\delta)\) for one fixed compactly supported smooth \(\psi\).
The expected change of its normalized trace upon truncating the raw strict upper variables by setting magnitudes above \(T\) to zero is \(O(N T^{-3})\) by interlacing and monotonicity.
The centered symmetric truncated variables have third moment zero, fourth moment \(O(T)\), and a variance deficit \(O(T^{-1})\).

For a one-coordinate direction \(D\) of rank at most two and norm one, the \(j\)-th derivative of \(\operatorname{tr}_N f_\delta(H+tD/\sqrt N)\) has absolute value at most \(C_jN^{-1-j/2}\delta^{-j}\), \(1\le j\le4\), uniformly in \(H,t\).
For the first derivative use \(N^{-3/2}\operatorname{Tr}(D f'_\delta(H+tD/\sqrt N))\), by the trace derivative formula.
Using Fourier inversion of \(f'_\delta\), each additional Duhamel differentiation of the unitary exponential contributes at most \(|u|/\sqrt N\) to the operator norm times a constant depending on \(j\).
The trace norm of \(D\) is at most two, and \(\int|\widehat {f'_\delta}(u)||u|^{j-1}du\le C_j\delta^{-j}\).
This proves the derivative bound.
Taylor comparison through degree three against standard real GOE raw entries now costs
\[
 C\bigl(N T^{-3}+T^{-1}\delta^{-2}+(T/N)\delta^{-4}
                +N^{-1}\delta^{-2}\bigr)=O(N^{-1/6}).
\]
Here the first term includes the initial deletion, the last allows for comparison of the zero diagonal to Gaussian raw variance two, and odd Taylor terms cancel by symmetry.
The comparison uses independent entries and the rank bound for each of the \(O(N^2)\) steps.

For the GOE it suffices to bound its expected normalized count to the left of \(-2+\delta\).
At height \(\eta=N^{-1/6}\), its [direct transform comparison to the semicircle](Yin_C_F0373_v2.md#edge-count) is uniform in the real energy and costs \(C/(N\eta^3)\).
Truncate the integration range on the left at \(-2R\), \(R=N^{1/12}\).
The expected normalized count below \(-R\) is \(O(R^{-2})\) by the trace second moment.
Each eigenvalue in \([-R,-2+\delta]\) contributes at least \(\pi/2\) in the integrated Lorentz kernel over \([-2R,-2+\delta+\eta]\).
The transform comparison on this interval costs \(O(R/(N\eta^3))\).
The corresponding semicircle integral is \(O(\delta^{3/2}+\eta)\): its points \(-2+s\) with \(s\le 4\delta\) weigh \(O(\delta^{3/2})\) in total, and the integrated kernel of the others is at most \(C\eta/s\), integrable against \(C\sqrt s\,ds\).
All terms are \(O(N^{-1/6})\), proving (2).

For any deterministic \(b_N=o(N^{1/6})\), the contribution of the first \(b_N\) logarithmic units below the clip \(N^{-3}\) has expectation tending to zero:
\[
  \mathbb E\frac1N\sum_j
       \min\{\log^+(N^{-3}/s_j(M)),b_N\}
    \le b_N\,\mathbb E(r/N)\longrightarrow0 .
\]
For \(b_N=N^{1/6-\varepsilon}\) with fixed \(0<\varepsilon<1/6\) the Markov bounds are summable on dyadic sizes.
Consequently all loss of fixed positive normalized size must come from the remaining excess
\[
      \frac1N\sum_j
          \log^+\!\left(\frac{N^{-3}e^{-N^{1/6-\varepsilon}}}{s_j(M)}\right)
\]
up to an error tending to zero in probability and almost surely along all dyadics.
This estimate is on the unmodified original matrices and counts every singular vector without imposing a fixed cluster size.
It does not bound the excess beyond this threshold.

<a id="ordinary-deficit"></a>
## Returning to the free target

The [exact determinant factorization](Yin_C_F0358_v3.md#argument) gives \(|\det M|=|\det(AB-i)|\).
The Hermitian reference \(M'=C-iI\) has every singular value at least one, and \(M-M'=2iQ\) has rank \(r\).
Outside summable probabilities the norms of both matrices are at most \(N^K\) for some fixed \(K\), by the second moment and the physical Hilbert--Schmidt norm bound applied to each fixed input before multiplying the finitely many factors.
Rank interlacing for the nondecreasing log test clipped to \([-3\log N,K\log N]\) gives discrepancy of the two normalized clipped logs at most \((K+3)r\log N/N\).
This tends to zero in probability, and along all dyadics almost surely by (2) and Markov.
The reference needs no lower clip because its singular values are at least one, and the upper clip is inactive on the guard.
Its ordinary normalized log tends almost surely to \(u(i)\) by the [Hermitian comparison potential](Yin_C_F0358_v3.md#comparison).
Adding back the entire lower excess for \(M\), and using the depth bound just proved, gives the two asserted error modes for the original deficit.

## Current assessment
[Selected decision](#decision-raw-restoration-depth-reviewed)

## Assessment history

### Decision raw-entries-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:38 |
| status | open |
| reason | A candidate ordinary-log comparison restores each flagged integer through a bounded-degree polynomial, and a symmetric fourth-order spectral comparison localizes the possible remaining logarithmic loss at the fixed point. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original quantitative claims](#statement) | Finite-size paired truncation, dyadic one-sided comparison, negative index and remaining log depth. |
| argument | [Full proof](#argument) | Ordinary entry restoration, edge count and original logarithmic deficit. |
| support | [Raw integer restoration](#raw-tail-restore) | Degree, finiteness at intermediate tuples, relative-root cells, predictable partial exposure and summable dyadic bounds. |
| support | [Negative index and depth](#power-edge) | Rank surgery, four-derivative comparison, semicircle edge mass and truncated logarithmic loss. |
| support | [Original deficit](#ordinary-deficit) | Rank comparison to the Hermitian potential with the exact normalization. |
| dependency | [Exact algebraic exclusion](Yin_C_F0373_v1.md#exact) | Nonreal algebraic shift at integer first-color completions, including zeroed coordinates. |
| dependency | [Dyadic truncated norm bound](Yin_C_F0373_v2.md#thin-mask) | Small-entry sign moment bound and maximum degree of the large entries. |
| dependency | [GOE transform estimate](Yin_C_F0373_v2.md#edge-count) | Uniform expected GOE comparison to the semicircle and the Lorentz smoothing method. |
| dependency | [Finite determinant identity](Yin_C_F0358_v3.md#argument) | Equality of absolute determinants on the full physical space. |
| dependency | [Hermitian comparison](Yin_C_F0358_v3.md#comparison) | Almost-sure ordinary logarithmic limit at \(i\) for \(C-iI\). |

### Decision raw-restoration-depth-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:43 |
| status | proved |
| reason | One-edge polynomial restoration controls the downward change of the ordinary fixed-point logarithm, and the negative-index estimate localizes a possible deficit to deeper than stretched-exponential scales in the specified model. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original power-law model](#statement) | One-sided tail restoration, the sharper negative-index rate and the deep normalized deficit at the prescribed point i. |
| argument | [Raw entry restoration and singular logarithms](#argument) | Finite-configuration nonvanishing, conditional tail probabilities, fourth-order comparison, and the logarithmic-depth bound. |
| dependency | [Normalization and exact nonreal algebraic root exclusion](Yin_C_F0373_v1.md#exact) | The variance normalizer and the nonvanishing required at the restored and censored integer configurations. |
| review | [Independent raw-restoration and depth review](../audits/reviews/Yin_R_F0380_v4.md#raw-restoration-depth-whole-proof) | All entry-tail, negative-index and ordinary-deficit conclusions with their one-sided and dyadic restrictions. |
