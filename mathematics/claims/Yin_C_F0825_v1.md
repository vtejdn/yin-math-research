---
author: Yin
---

# A finite per-letter converse for a class of selfadjoint matrix quadratics

<a id="statement"></a>
## Reduction to deleting square terms together with their letters

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) take any selfadjoint matrix polynomial of order \(m\) and degree at most two,
\[
       P=C+\sum_j A_j x_j+\sum_{j,k} B_{jk}x_jx_k,
       \quad C=C^*,\quad A_j=A_j^*,\quad B_{jk}^*=B_{kj}.
\]
A letter is active if it occurs with a nonzero coefficient.
Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\) in matrix units, any pseudovariances, and independent real diagonals satisfying (D-trunc).
Use free standard semicirculars \(s\) with normalized matrix trace for the target.
Fix an active letter \(j_*\).

Use the [finite condition (1)](#condition) below on the coefficients of \(P\).
Under that condition the following criterion is necessary and sufficient for weak convergence of the mean empirical probabilities to the target to force (L-off) on \(j_*\), universally over these arrays.

* For every subset \(J\) of the letters with \(B_{jj}\ne0\), substitute zero for all letters in \(J\) to obtain \(P_J\).
  Whenever \(P_J(s)\) and \(P(s)\) have the same spectral law, \(j_*\) must be active in \(P_J\).

The comparison of laws is finite by the [moment order bound](Yin_C_F0824_v1.md#statement) with one site class.
The criterion also answers the necessity question for weak convergence in probability, almost sure weak convergence, and ordinary or centered local \(L^q\) convergence of potentials in probability or almost surely, \(1\le q<\infty\), or convergence in any positive finite moment of the disk norm errors on every disk.
For almost sure convergence one may require one coupling or every coupling.
When the criterion fails, a single counterexample with zero diagonals works in all these modes under every coupling.
In particular the answers to these necessity questions remain the same under the additional bound on average raw diagonal second moments.
These are tests for necessity on a given letter, with no assertion that (L-off) on that letter alone suffices.
Outside (1) the general [unbounded family of finite systems](Yin_C_F0538_v1.md#statement) remains available.

<a id="condition"></a>
## A test on the matrix coefficients

Write \(\langle U,V\rangle=\operatorname{Re}\operatorname{tr}_m(U^*V)\) with normalized trace and norm \(\|\cdot\|_2\).
Use \(S=\{j:H_j=B_{jj}\ne0\}\), \(M=C+\sum_j H_j\), \(H_J=\sum_{j\in J}H_j\) and \(s_J=\operatorname{tr}_m H_J\).
As in the [scalar coefficient test](Yin_C_F0823_v1.md#statement), start \(g_j\) at \(2\|A_j\|_2^2\) and distribute the weight \(2\|B_{jk}\|_2^2\) of each ordered mixed pair between its two indices in fixed nonnegative proportions.
For a probability distribution \(\lambda\) on subsets of \(S\) put \(a_j=\sum_{J\ni j}\lambda_J\), \(H(a)=\sum_{j\in S}a_jH_j\).
Require
\[
 \begin{split}
 \mathcal B(\lambda)={}&
 \sum_{J\subseteq S}\lambda_J
   \left(\sum_{j\in J}(3\|H_j\|_2^2+g_j)-\|H_J\|_2^2\right)\\
 &-\sum_{j\in S}a_j^2\|H_j\|_2^2-\|H(a)\|_2^2
                         +4\langle M,H(a)\rangle\ \ge0 .             \tag{1}
 \end{split}
\]
Test just the point masses with \(s_J=0\) and the two-point distributions on opposite signs \(s_J>0>s_K\) with \(\lambda_J=-s_K/(s_J-s_K)\).
It suffices that one choice of the splits works for this whole list.
The function is concave in \(\lambda\), so the same elementary removal of opposite pairs as in the [scalar proof](Yin_C_F0823_v1.md#argument) gives (1) for every \(\lambda\) with \(\sum_J\lambda_Js_J=0\).
Here the balance is on the scalar trace alone.
It need not imply \(H(a)=0\).

<a id="argument"></a>
## Reducing to zero or full row variances

Suppose first that the mean empirical probabilities tend weakly to the free spectral law.
Erase the diagonals by the [rank and norm comparison](Yin_C_F0397_v2.md#weak).
Here and below the same argument works for matrices of coefficients.
Cut off singular directions of the inputs above a large bound using their bounded expected normalized squares.
The rank cost after evaluating the finitely many words is at most a fixed multiple of the sum of input rank changes.
On bounded inputs telescope each word in operator norm.
A perturbation small in normalized Hilbert–Schmidt norm in probability can itself be split into a part of arbitrarily small norm and a part of vanishing rank fraction in probability.
These comparisons pass to the mean weak limit by bounded testing and Hermitian eigenvalue comparison.

For each \(j\in S\) use the [large-entry band argument](Yin_C_F0537_v1.md#tails).
If some positive second moment persists between fixed positive amplitudes, for each fixed large \(L\) the spectral subspace \(|W_j|>L\) has strictly positive lower expected rank fraction along the indicated subsequence.
Choose a unit channel vector \(u\) with \(u^* H_j u\ne0\).
The [variational argument for a square term](Yin_C_F0537_v1.md#squares) applies on the tensor product of \(u\) with the subspace found there, using the scalar coefficients obtained by compression against \(u\).
Indeed conditionally with probability at least \(1/2\) it retains at least half the dimension of that spectral subspace, and the sum of the other squared input norms on unit vectors is bounded there.
With the sign of \(u^*H_j u\) the quadratic form grows at least as
\[
           |u^*H_j u|\|W_j v\|^2-C'(1+\|W_jv\|).
\]
The output normalization loses only a factor \(m\) in the rank fraction.
For large \(L\) this contradicts the compact target.
We may therefore truncate and center just these square letters at a common matrix threshold tending slowly to zero, with the same rank and norm costs as in that proof.

Write \(X_j\) for the resulting inputs, leaving the other off-diagonals unchanged.
Put \(v_j(i)=\sum_l\mathbb E|(X_j)_{il}|^2\), \(d_j(i)=1-v_j(i)\), \(a_j=\mathbb E_i d_j(i)\), with uniform averaging over sites.
The notation \(a_j\) agrees on \(S\) with the probabilities of membership in the random subset below.
For \(j\notin S\), \(d_j(i)=1/n\).
Use \(H(d(i))=\sum_jH_jd_j(i)\).
The expected normalized trace of \(P(X)\) is \(\operatorname{tr}_m(M-H(a))\), and its expected normalized second moment equals
\[
    \mathbb E_i\|M-H(d(i))\|_2^2+
       \sum_j\|A_j\|_2^2\mathbb E_i v_j(i)+
       \sum_{j,k}\|B_{jk}\|_2^2\mathbb E_i v_j(i)v_k(i)+o(1).          \tag{2}
\]
To see this take a real orthonormal basis of the Hermitian channel matrices in the indicated inner product.
It is also a complex orthonormal basis of all channel matrices for \(\operatorname{tr}_m(U^*V)\).
Every component of \(P\) in that basis is a selfadjoint scalar polynomial.
Apply the [scalar second moment expansion](Yin_C_F0537_v1.md#moments) to the components, adding back their respective means to obtain raw moments.
The expansion only needs small entries for colors with a nonzero square in the component.
All its mixed pair calculations allow the truncated inputs even on a color with no square in that component.
Sum by channel orthogonality to obtain (2).
The free second moment is the expression there at \(v_j=1\) without the error term, by the semicircular pairings.

The second moments are bounded, so \(\operatorname{tr}_m H(a)\to0\) by first moment convergence.
Write \(F_n\) for the free second moment minus the expected second moment on \(X\).
Then \(\limsup F_n\le0\).
Use the symmetric tables \(D_j(i,l)=1-n\mathbb E|(X_j)_{il}|^2\), including the diagonal.
At a uniform pair of sites include the letters in \(S\) independently with probabilities \(D_j(i,l)\), denoting the unconditional law by \(\lambda^{(n)}\).
Use the two endpoint identity of the scalar proof in each real coordinate of \(\sum_jH_jD_j\).
This gives
\[
  2\mathbb E_i\|H(d(i))\|_2^2
       \le \mathbb E_{il}\|\textstyle\sum_j H_j D_j(i,l)\|_2^2+
                  \|H(a)\|_2^2
       \le \sum_J\lambda^{(n)}_J\|H_J\|_2^2+\|H(a)\|_2^2
\]
by conditional Jensen.
The scalar slack \(r_j=a_j+a_j^2-2\mathbb E_i d_j(i)^2\) is again nonnegative.
Using \(1-v_jv_k\ge \max(d_j,d_k)\) for the mixed terms gives
\[
        2F_n\ge \mathcal B(\lambda^{(n)})
                       +\sum_{j\in S}\|H_j\|_2^2 r_j+o(1).
\]
In particular the linear term in \(H(a)\) in (1) results from using the ordinary second moment.
Every limit of the subset distributions is balanced, so \(F_n\to0\) and \(r_j\to0\) for \(j\in S\).
The [independent two-site argument after (4)](Yin_C_F0823_v1.md#argument) now gives on a further subsequence of every subsequence a fixed \(J\subseteq S\) with \(d_j\to1\) on \(J\) and \(d_j\to0\) off \(J\), in averaged absolute distance.
For \(j\in S\setminus J\) the vanishing deficit forces (L-off) on the original letter by the truncation.
For \(j\in J\) one has \(\mathbb E\operatorname{tr}_n X_j^2\to0\), so dropping these letters does not change the weak limit.
We still need to control the letters outside \(S\).

<a id="mixed"></a>
## Which remaining letters are forced

Use the full \(P(X)\) in this step.
Since the second moments converge, for \(R>\|P(s)\|\) we have
\[
             \mathbb E\operatorname{tr}_{mn}(P(X)^2-R^2 I)_+\to0
\]
by subtracting the bounded continuous truncation.
For any deterministic unit channel vector \(u\) let \(P_u(X)\) be the compression to \(u\).
For every random orthogonal projection \(Q\) on site space we get, uniformly in \(Q\),
\[
             \mathbb E\operatorname{tr}_n Q P_u(X)^2
                  \le R^2\mathbb E\operatorname{tr}_n Q+o(1).          \tag{3}
\]
Indeed the square of a compression is bounded above by the compression of the square, by inserting the orthogonal projection between the factors.
Compress \(P(X)^2\le R^2 I+(P(X)^2-R^2I)_+\) and bound the normalized trace of the positive remainder by \(m\) times its full normalized trace.

If \(j\notin S\) is active in \(P_J\), either \(A_j\ne0\) or some \(B_{jk}\ne0\) with \(k\notin J\), \(k\ne j\).
In the first case choose \(u\) with \(u^*A_j u\ne0\).
In the second we can take \(u^*B_{jk}u\ne0\) by complex polarization even if \(B_{jk}\) is not Hermitian.
Use the [conditional projection estimate (8)](Yin_C_F0537_v1.md#mixed) for the resulting scalar polynomial and projections \(Q\) determined by \(X_j\).
It gives
\[
       c'\mathbb E\operatorname{tr}_n QX_j^2
           \le \mathbb E\operatorname{tr}_n QP_u(X)^2+
                        C'\mathbb E\operatorname{tr}_n Q+o(1)
\]
with \(c'>0\).
The use of an uncentered scalar polynomial just adds a bounded constant to the deterministic conditional mean.
For the mixed term the only mean variance needed near one is that of its partner \(k\), for the square from \(X_kX_j Q\).
It holds by \(k\notin J\).
The other inputs still have upper variances at most \(1/n\), with bounded fourth moment matrices on all square colors by their truncations.
This estimate does not require the spectral law of the channel compression to converge to its free law.

Take \(Q=\mathbf1_{\{|X_j|>L\}}\) with \(c'L^2>2(C'+R^2)\).
The last estimate and (3) force \(\mathbb E\operatorname{tr}_n QX_j^2\to0\).
The band and large-amplitude conclusions following (8) in the same proof yield (L-off) on \(j\).
Consequently every letter still active in \(P_J\) satisfies (L-off) on this subsequence.

<a id="finish"></a>
## The finite comparison and the converse construction

Apply the [selfadjoint polynomial comparison](Yin_C_F0397_v1.md#weak) to \(P_J\) on the original letters still used.
For matrix coefficients the argument applies entrywise in the channel trace expansion of each fixed power, and the rank comparisons still cost only fixed factors.
Truncation and diagonal erasure on these remaining letters have vanishing comparison cost as above.
The mean weak limit must therefore be the law of \(P_J(s)\), giving the equality of laws in the criterion.
If \(j_*\) violated (L-off), we could start with a subsequence on which its tail is bounded below at some fixed threshold.
The further subsequence just obtained would then have \(j_*\) absent from \(P_J\).
This proves necessity when the criterion holds.

If instead a listed deletion gives equality with \(j_*\) absent, use the [one-class realization](Yin_C_F0824_v1.md#realization) on the original polynomial.
Give variance parameter zero to every letter in \(J\) and to \(j_*\), and one to the others.
Substituting this additional zero changes nothing in \(P_J\).
This gives a limiting Lindeberg tail one on \(j_*\) together with the asserted convergence modes and free target.
Finally all the convergence modes in the statement imply mean weak convergence.
For potentials, take the distributional Laplacian against compactly supported smooth tests as in the [scalar comparison](Yin_C_F0537_v1.md#modes).
Testing the resulting probabilities gives bounded random variables converging in probability, hence convergence of expectations, and the limit has mass one.
This also covers the centered case.

<a id="examples"></a>
## Matrix examples

If all nonzero \(H_j\) are real multiples \(\beta_j H\) of one Hermitian matrix of nonzero trace, balance gives \(H(a)=0\).
With at most four such squares the [scalar sign count](Yin_C_F0823_v1.md#four) times \(\|H\|_2^2\) gives (1).
Every nonempty deletion with balanced trace changes the second moment.
Indeed it keeps \(M\) fixed but loses at least one strictly positive square contribution in (2) at the free inputs.
Thus every active letter is necessary, with arbitrary matrix coefficients in the linear and mixed terms.

For a case where even the first two free moments cannot detect any deletion, let \(H_1,\ldots,H_g\) be traceless Hermitian unitaries anticommuting in pairs.
Take
\[
                        P=\sum_{j=1}^g H_j(x_j^2-1).
\]
There are such families of any prescribed length, for example on \(g\) tensor factors of dimension two.
Take the diagonal matrix with entries \(1,-1\) on the factors before \(j\), the coordinate interchange at \(j\), and identity afterward.
The one differing order of these two matrices gives the minus sign, and the interchange has trace zero.
Cyclicity and anticommutation give \(\operatorname{tr}_m H_iH_j=0\) for distinct indices.
Here \(M=0\), and (1) equals \(2\sum_j a_j(1-a_j)\) for every distribution.

For a deletion of \(k\) letters put \(h=g-k\).
The remaining random part \(T\) is the sum over \(h\) letters at the free inputs, with each square centered.
The deleted part is the constant \(-H_J\), whose square is \(k I_m\) and which anticommutes with \(T\).
Thus \(P_J(s)^2=T^2+k I_m\).
The normalized trace of \(T^2\) is \(h\) with the free trace included, and that of \(T^4\) is \(3h+2h(h-1)\).
Indeed each centered square has second moment one and fourth moment three by the semicircular moments.
With two distinct letters there are two noncrossing pair patterns for each ordered pair, each contributing one since the channel factors cancel in adjacent pairs after cyclic permutation.
The alternating pattern vanishes by freeness, and every singleton letter gives zero.
The scalar first moment of every deletion is zero and the second is \(g\).
The fourth is \(g^2+h^2+h\), strictly below \(2g^2+g\) for every nonempty deletion.
This forces (L-off) on all \(g\) letters for this family.

## Current assessment

[Selected decision](#decision-matrix-deletions-reviewed)

## Assessment history

### Decision matrix-deletions-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:11 |
| status | open |
| reason | The matrix coefficient test, finite deletion criterion and examples await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | Finite per-letter test for every matrix quadratic satisfying (1), with weak and potential modes. |
| argument | [Coefficient test](#condition) | Trace balance, mixed weights and the matrix deficit. |
| argument | [Proof](#argument) | Further subsequences, erasure, second moments and reduction to deleting letters. |
| argument | [Remaining letters](#mixed) | Compression and recovery of active letters without a square. |
| argument | [Law comparison](#finish) | Equivalence and exact counterexample when a deletion preserves the law. |
| support | [Examples](#examples) | A common trace direction and an arbitrary number of traceless anticommuting coefficients. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter converse. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent input laws, variance scale and diagonal hypothesis. |
| dependency | [moment order bound](Yin_C_F0824_v1.md#statement) | Explicit cutoff for comparing a deletion to the original law. |
| support | [unbounded family of finite systems](Yin_C_F0538_v1.md#statement) | Scope of the unrestricted test. |
| dependency | [scalar coefficient test](Yin_C_F0823_v1.md#statement) | Splitting the mixed weights. |
| dependency | [independent two-site argument after (4)](Yin_C_F0823_v1.md#argument) | Balance argument, endpoint identity and concentration of the degree profile at zero or one. |
| dependency | [rank and norm comparison](Yin_C_F0397_v2.md#weak) | Preservation of mean weak limits by small norm and small rank changes. |
| dependency | [large-entry band argument](Yin_C_F0537_v1.md#tails) | Positive mass above fixed input thresholds. |
| dependency | [variational argument for a square term](Yin_C_F0537_v1.md#squares) | Conditional subspace argument and truncation of square letters. |
| dependency | [scalar second moment expansion](Yin_C_F0537_v1.md#moments) | Scalar component expansion before the subset test. |
| dependency | [conditional projection estimate (8)](Yin_C_F0537_v1.md#mixed) | Recovery without a square from a conditional projection and spectral absorption. |
| dependency | [selfadjoint polynomial comparison](Yin_C_F0397_v1.md#weak) | Sufficiency after deleting the indicated letters. |
| dependency | [one-class realization](Yin_C_F0824_v1.md#realization) | Rare replacements on all removed letters. |
| dependency | [scalar comparison](Yin_C_F0537_v1.md#modes) | Implications for centered and ordinary potential convergence. |
| dependency | [scalar sign count](Yin_C_F0823_v1.md#four) | All cases with at most four scalar square coefficients. |

### Decision matrix-deletions-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:16 |
| status | proved |
| reason | The independent review confirms the scalar trace constraint, the matrix second moment and conditional projection estimates, and the deletion and realization in both directions. The finite per-letter criterion is accepted under (1), including both examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | Finite per-letter test for every matrix quadratic satisfying (1), with weak and potential modes. |
| argument | [Coefficient test](#condition) | Trace balance, mixed weights and the matrix deficit. |
| argument | [Proof](#argument) | Further subsequences, erasure, second moments and reduction to deleting letters. |
| argument | [Remaining letters](#mixed) | Compression and recovery of active letters without a square. |
| argument | [Law comparison](#finish) | Equivalence and exact counterexample when a deletion preserves the law. |
| support | [Examples](#examples) | A common trace direction and an arbitrary number of traceless anticommuting coefficients. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter converse. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent input laws, variance scale and diagonal hypothesis. |
| dependency | [moment order bound](Yin_C_F0824_v1.md#statement) | Explicit cutoff for comparing a deletion to the original law. |
| support | [unbounded family of finite systems](Yin_C_F0538_v1.md#statement) | Scope of the unrestricted test. |
| dependency | [scalar coefficient test](Yin_C_F0823_v1.md#statement) | Splitting the mixed weights. |
| dependency | [independent two-site argument after (4)](Yin_C_F0823_v1.md#argument) | Balance argument, endpoint identity and concentration of the degree profile at zero or one. |
| dependency | [rank and norm comparison](Yin_C_F0397_v2.md#weak) | Preservation of mean weak limits by small norm and small rank changes. |
| dependency | [large-entry band argument](Yin_C_F0537_v1.md#tails) | Positive mass above fixed input thresholds. |
| dependency | [variational argument for a square term](Yin_C_F0537_v1.md#squares) | Conditional subspace argument and truncation of square letters. |
| dependency | [scalar second moment expansion](Yin_C_F0537_v1.md#moments) | Scalar component expansion before the subset test. |
| dependency | [conditional projection estimate (8)](Yin_C_F0537_v1.md#mixed) | Recovery without a square from a conditional projection and spectral absorption. |
| dependency | [selfadjoint polynomial comparison](Yin_C_F0397_v1.md#weak) | Sufficiency after deleting the indicated letters. |
| dependency | [one-class realization](Yin_C_F0824_v1.md#realization) | Rare replacements on all removed letters. |
| dependency | [scalar comparison](Yin_C_F0537_v1.md#modes) | Implications for centered and ordinary potential convergence. |
| dependency | [scalar sign count](Yin_C_F0823_v1.md#four) | All cases with at most four scalar square coefficients. |
| review | [Independent review](../audits/reviews/Yin_R_F0829_v1.md#finding) | Independent review of the finite deletion test and matrix examples under the trace balance condition. |
