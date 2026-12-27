---
author: Yin
---

# A Lindeberg converse for four square terms and unrestricted mixed terms

<a id="statement"></a>
## A test on pairs of subsets

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) of [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
In matrix units the strict upper entries are centered and have second absolute moment \(1/n\).
Assume independent real diagonal entries with
\[
             \frac1n\sum_i\mathbb E\min(1,|(W_j)_{ii}|^2)\longrightarrow0
\]
for each letter.
Keep all within-size independence, with arbitrary pseudovariances and arbitrary couplings over sizes.
Consider any nonconstant selfadjoint scalar polynomial
\[
         P=c+\sum_j a_j x_j+\sum_{j,k} b_{jk}x_j x_k,\qquad
                  c,a_j\in\mathbb R,\qquad b=b^* .
\]
Keep only active letters, those with \(a_j\ne0\) or a nonzero row of \(b\).
Let \(\beta_j=b_{jj}\).
The free target is the spectral probability of \(P(s)\) for free standard semicirculars, equivalently its Brown probability.

**If at most four \(\beta_j\) are nonzero, weak convergence of the mean empirical probabilities to the target forces (L-off) on every active letter.**
There is no bound on the number of linear or mixed terms.
For these polynomials and for all those passing the more general test below the full [mode equivalences for quadratics](Yin_C_F0537_v1.md#statement) hold.
In particular necessity and sufficiency are the same for weak convergence in probability and for almost sure weak convergence under every coupling.
Necessity already follows under one coupling for almost sure convergence.
Convergence in probability of ordinary potentials in local \(L^1\) also implies (L-off).
With just the displayed diagonal assumption the full equivalence applies to the centered potentials, and with bounded average raw diagonal second moments it applies to the ordinary potentials, including almost sure convergence in every finite local \(L^q\), \(q\ge1\), and convergence in every positive finite moment of the disk norm errors.
The statements hold along deterministic subsequences.

For a finite test on the coefficients, put \(B=\{j:\beta_j\ne0\}\).
Start with weights \(g_j=2a_j^2\).
For each **ordered** pair \(j\ne k\), distribute \(2|b_{jk}|^2\) in any nonnegative proportions between \(g_j\) and \(g_k\), adding the indicated amounts.
Use just the resulting \(g_j\) for \(j\in B\).
For \(J\subseteq B\) put \(s_J=\sum_{j\in J}\beta_j\), and write \(e_J\) for the subset indicator vector on \(B\).
Use the following finite list of probability distributions \(\lambda\) on the subsets.

* Include each point mass at a subset with \(s_J=0\).
* For every pair with \(s_J>0>s_K\) include the distribution giving mass \(-s_K/(s_J-s_K)\) to \(J\) and the remaining mass to \(K\).

With \(m=\sum_J\lambda_J e_J\), require for each listed distribution
\[
    \mathcal B(\lambda)=
     \sum_J\lambda_J\left(\sum_{j\in J}(3\beta_j^2+g_j)-s_J^2\right)
                    -\sum_{j\in B}\beta_j^2 m_j^2\ \ge 0 .            \tag{1}
\]
It suffices that some fixed distribution of the mixed weights passes these tests.
Their dependence on the splits is linear.
This test also works for an empty \(B\).
We give a [five-square example](#five) showing the limitation of the first two moments of the weak limit even with an exact match of both.
The example does not give a failure of the Lindeberg converse.

<a id="argument"></a>
## Using both ends of each unordered edge

Suppose the mean empirical probabilities converge weakly to the target.
Use the [large-entry argument](Yin_C_F0537_v1.md#tails) and [truncation for square colors](Yin_C_F0537_v1.md#squares).
These steps precede any use of the subset hypothesis there.
Thus we may erase the diagonals and truncate and center just the letters in \(B\) at a common threshold \(\eta_n\downarrow0\).
The resulting inputs \(X_j\) still give the same weak limit of the means, their strict upper variances are at most \(1/n\), and the letters off \(B\) still have variance \(1/n\) on every strict upper pair.

For this proof use \(\mathbb E_i,\mathbb E_{il}\) for averaging over a uniform site or two independent uniform sites, including the coinciding pairs.
Use \(\mathbb E\) for the expectation on the matrix entries.
Set
\[
       D_j(i,l)=1-n\mathbb E|(X_j)_{il}|^2,\qquad
       d_j(i)=\mathbb E_l D_j(i,l),\qquad m_j=\mathbb E_i d_j(i).
\]
Thus \(D_j\) is symmetric with values in \([0,1]\), and \(d_j=1/n\) off \(B\).
Let \(T_i=\sum_{j\in B}\beta_jd_j(i)\), \(\bar T=\sum_{j\in B}\beta_jm_j\).
By the [two moment identities (5)](Yin_C_F0537_v1.md#moments) and lower semicontinuity,
\[
 \begin{split}
        &\bar T\to0,\qquad \limsup_n F_n\le0,\\
 F_n={}&\sum_j a_j^2m_j+
    \sum_{j,k}|b_{jk}|^2\mathbb E_i
              (d_j(i)+d_k(i)-d_j(i)d_k(i))-\mathbb E_i T_i^2 .
 \end{split}                                                         \tag{2}
\]
Indeed \(F_n\) is the target centered second moment minus the expected second moment about the target mean, up to \(o(1)\).
Boundedness of these second moments suffices to pass the first moments.
Mixed terms need no fourth moment of a letter off \(B\).

For a real symmetric table \(D\) with row averages \(d\) and mean \(m\), let
\[
                R(i,l)=D(i,l)-d(i)-d(l)+m .
\]
Both row and column averages of \(R\) vanish.
Squaring the decomposition of \(D\) as the sum of its mean, both centered row values and \(R\) gives
\[
       2\mathbb E_i d(i)^2=\mathbb E_{il}D(i,l)^2+m^2
                                                 -\mathbb E_{il}R(i,l)^2.
\]
The two centered row values are orthogonal by independence of \(i,l\), and \(R\) is orthogonal to functions of either one by averaging the other.
For each square color put
\[
     r_j=m_j+m_j^2-2\mathbb E_i d_j(i)^2
            =\mathbb E_{il}\left[D_j(1-D_j)+R_j^2\right]\ge0 .         \tag{3}
\]
For \(D=\sum_{j\in B}\beta_j D_j\) the identity gives \(2\mathbb E_i T_i^2\le\mathbb E_{il}D^2+\bar T^2\).

At the random ordered pair \(i,l\) independently include each \(j\in B\) in a set \(J\) with probability \(D_j(i,l)\), conditionally on that pair.
Write \(\lambda^{(n)}\) for its unconditional law.
Then \(m_j=\mathbb P(j\in J)\) on \(B\), and Jensen gives \(\mathbb E_{il}D^2\le\sum_J\lambda^{(n)}_J s_J^2\).
Also \(d_j+d_k-d_jd_k\ge \max(d_j,d_k)\), so any fixed split as in the test gives the indicated lower bound from the mixed terms.
Using \(2(2m_j-\mathbb E_i d_j^2)=3m_j-m_j^2+r_j\) on the square terms yields
\[
             2F_n\ \ge\ \mathcal B(\lambda^{(n)})-\bar T^2
                                    +\sum_{j\in B}\beta_j^2 r_j .      \tag{4}
\]

Every subsequential limit \(\lambda\) satisfies \(\sum_J\lambda_Js_J=0\) by (2).
It is a convex combination of the listed distributions.
Indeed if two or more different support points occur, discard the zero-sum singletons with their own weights and pair any two remaining opposite signs.
Subtract the largest nonnegative multiple of their listed distribution that keeps every mass nonnegative.
This removes a support point, preserving zero mean, and iteration proves the claim.
The function in (1) is concave in the distribution, so \(\liminf_n\mathcal B(\lambda^{(n)})\ge0\).
Thus \(F_n\to0\) and \(r_j\to0\) on every square color.

To see why equality here suffices, take any subsequence along which the distributions of \(d_j(i)\) converge for each \(j\in B\), possible after extraction by compactness.
For a single \(j\), let \(U,V\) be independent copies with this limiting distribution and write \(m=\mathbb E U\).
By (3), \(D_j\) has vanishing mean squared distance to \(\{0,1\}\) and differs in mean square by \(o(1)\) from \(d_j(i)+d_j(l)-m_j\).
Hence \(U+V-m\) is supported on \(\{0,1\}\), using convergence of the two independent draws on the compact interval.
Two distinct support points of \(U\) would give at least three support points in their pairwise sums.
Thus \(U\) is constant and its value is zero or one.
Consequently the site profiles converge in averaged absolute distance to a vertex \(e_{J_0}\), extended by zeros on the other letters.
By (2), \(s_{J_0}=0\).
A nonempty \(J_0\) now contradicts \(F_n\to0\), since the negative term tends to zero and the square terms contribute at least \(\sum_{j\in J_0}\beta_j^2\) in the limit.
This proves \(m_j\to0\) for all colors through the full sequence.

The missing variances of the truncated letters bound their average second moments above \(\eta_n\), since centering after truncation can only decrease each retained second moment.
Thus they satisfy (L-off).
For all remaining letters apply the [conditional projection estimate (7)–(8)](Yin_C_F0537_v1.md#mixed).
Its inputs are exactly convergence of the second moments about the target mean, now given by \(F_n\to0\), the vanishing mean deficits just proved, and the same centered and bounded truncations on the square colors.
It excludes every remaining Lindeberg failure, including variance escaping to infinity.
The [weak and potential comparisons](Yin_C_F0537_v1.md#modes) now give all the asserted equivalences without further coefficient restrictions.

<a id="four"></a>
## Four square terms

It suffices to check (1) with zero additional weights \(g_j\), since any admissible weights are nonnegative.
If all \(\beta_j\) have the same strict sign, only the empty subset can occur in a zero-mean distribution.
If each sign occurs at most twice then \(s_J^2\le2\sum_{j\in J}\beta_j^2\), by dropping the smaller sign sum in absolute value and using Cauchy–Schwarz on the other.
This gives \(\mathcal B(\lambda)\ge\sum_j\beta_j^2 m_j(1-m_j)\ge0\).

For three of one sign and one of the opposite sign, reverse all signs if necessary so the single negative index is \(j_0\).
Then
\[
             s_J^2\le 3\sum_{j\in J\setminus\{j_0\}}\beta_j^2
                         +\mathbf1_{\{j_0\in J\}}\beta_{j_0}^2 .
\]
For a balanced distribution one has \(\sum_{j\ne j_0}\beta_jm_j=-\beta_{j_0}m_{j_0}\), with every summand nonnegative on the left.
Consequently
\[
 \mathcal B(\lambda)\ge2\beta_{j_0}^2m_{j_0}-\sum_j\beta_j^2m_j^2
            \ge 2\beta_{j_0}^2m_{j_0}(1-m_{j_0})\ge0 .
\]
This covers all cases.
For instance \(x_1^2+x_2^2+x_3^2-x_4^2\) violates the earlier subset test, since its three positive squares require the multiplier there to be at most \(-2\) and the negative square requires it to be nonnegative.

<a id="five"></a>
## An exact match of two moments with five square terms

Let \(r\in(0.95,0.96)\) be the root of
\[
                        8r^3+3r^2-5r-5=0
\]
in this interval, using opposite endpoint signs and a positive derivative there.
Set \(u=1-r^2\), \(\beta=4u\) and
\[
              P=x_1^2+x_2^2+x_3^2+x_4^2-\beta x_5^2 .
\]
Keep a common set of \(k=\lfloor rn\rfloor\) sites.
On its internal pairs take independent fair signs divided by \(\sqrt n\) in the first four letters.
On every other pair in those letters and on every pair in the fifth take the value zero with probability \(1-n^{-5}\), and a fair sign times \(n^2\) otherwise.
Keep independence on strict upper pairs and between letters, real symmetric reflection and zero diagonal.
Every strict upper second moment is \(1/n\).
At every fixed positive matrix threshold the limiting fractions of second moment in the Lindeberg tails are \(u\) on the first four letters and one on the fifth.
With probability one under any coupling, eventually none of the rare entries occurs, since their total probability per size is \(O(n^{-3})\).

Writing \(T=\sum_{j=1}^4s_j^2\), the weak limit is
\[
                       (1-r)\delta_0+r\,\operatorname{law}(rT)
\]
almost surely under every coupling.
Indeed the surviving block is a sum of squares in size \(k\) with factor \(k/n\), to which the [selfadjoint polynomial limit](Yin_C_F0397_v1.md#weak) applies after normalizing the signs by \(\sqrt{k}\).
Split into the odd and even subsequences of \(n\), on each of which \(k\) is strictly increasing, and fill unused dimensions by independent copies if needed.
Weak convergence of the mean probabilities follows as well.

For real \(c_j\) put \(p_a=\sum_j c_j^a\).
The first three moments of \(\sum_jc_js_j^2\) are
\[
                      p_1,\qquad p_1^2+p_2,\qquad p_1^3+3p_1p_2+p_3.
\]
Indeed in the second and third products distinct colors contribute the product of their means.
A repeated pair contributes a factor two by cyclicity and freeness, and for three equal colors the sixth semicircular moment is five.
These are exactly the indicated multiplicities.
Both the constructed limit and the target have mean \(4r^2\).
Their centered second moments are respectively
\[
                           20r^3-16r^4,\qquad 4+16(1-r^2)^2 .
\]
Their difference equals \(4(1-r)(8r^3+3r^2-5r-5)=0\).
Their raw third moments differ, since the first is \(116r^4\) and subtracting the second gives
\[
                              u(8-268u+320u^2)<0
\]
for \(0.0784<u<0.0975\).
These are the moments of the two limiting probabilities.
Rare entries can dominate the original untruncated moments.
The example explains why equality of the two moments in the truncation argument cannot by itself give the unrestricted converse at five square terms.

## Current assessment

[Selected decision](#decision-four-squares-reviewed)

## Assessment history

### Decision four-squares-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:02 |
| status | open |
| reason | The new coefficient test, all cases with at most four squares and the five-square moment comparison await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Four squares and a finite sufficient test](#statement) | All active letters, no restrictions on mixed terms, and the indicated weak and potential modes. |
| argument | [Variance accounting](#argument) | Symmetric tables, finite balance, equality cases and recovery of each active color. |
| argument | [Sign counts](#four) | All cases with at most four nonzero diagonal coefficients. |
| support | [Five squares](#five) | Different weak limit with the same first two moments despite failure of all five Lindeberg tests. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input laws and normalization. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | The converse question for active letters. |
| dependency | [mode equivalences for quadratics](Yin_C_F0537_v1.md#statement) | Baseline statement and comparison with the former sufficient test. |
| dependency | [large-entry argument](Yin_C_F0537_v1.md#tails) | Erasure and spectral tails. |
| dependency | [truncation for square colors](Yin_C_F0537_v1.md#squares) | Truncating the square colors before the subset test. |
| dependency | [two moment identities (5)](Yin_C_F0537_v1.md#moments) | Mean and second moment about the target mean, up to the application of the earlier subset test. |
| dependency | [conditional projection estimate (7)–(8)](Yin_C_F0537_v1.md#mixed) | Remaining letters after the second moments and square deficits are recovered. |
| dependency | [weak and potential comparisons](Yin_C_F0537_v1.md#modes) | Equivalences and scope for ordinary potentials. |
| dependency | [selfadjoint polynomial limit](Yin_C_F0397_v1.md#weak) | Normalized surviving principal block on two subsequences. |

### Decision four-squares-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:07 |
| status | proved |
| reason | The independent review verifies the two endpoint calculation, minimization on balanced pairs, equality cases, and recovery of the remaining letters. The five-square construction distinguishes the limiting laws at order three and limits only the inference from two moments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Four squares and a finite sufficient test](#statement) | All active letters, no restrictions on mixed terms, and the indicated weak and potential modes. |
| argument | [Variance accounting](#argument) | Symmetric tables, finite balance, equality cases and recovery of each active color. |
| argument | [Sign counts](#four) | All cases with at most four nonzero diagonal coefficients. |
| support | [Five squares](#five) | Different weak limit with the same first two moments despite failure of all five Lindeberg tests. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input laws and normalization. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | The converse question for active letters. |
| dependency | [mode equivalences for quadratics](Yin_C_F0537_v1.md#statement) | Baseline statement and comparison with the former sufficient test. |
| dependency | [large-entry argument](Yin_C_F0537_v1.md#tails) | Erasure and spectral tails. |
| dependency | [truncation for square colors](Yin_C_F0537_v1.md#squares) | Truncating the square colors before the subset test. |
| dependency | [two moment identities (5)](Yin_C_F0537_v1.md#moments) | Mean and second moment about the target mean, up to the application of the earlier subset test. |
| dependency | [conditional projection estimate (7)–(8)](Yin_C_F0537_v1.md#mixed) | Remaining letters after the second moments and square deficits are recovered. |
| dependency | [weak and potential comparisons](Yin_C_F0537_v1.md#modes) | Equivalences and scope for ordinary potentials. |
| dependency | [selfadjoint polynomial limit](Yin_C_F0397_v1.md#weak) | Normalized surviving principal block on two subsequences. |
| review | [Independent review](../audits/reviews/Yin_R_F0827_v1.md#finding) | Independent review of the quadratic converse with four squares and the five-square moment comparison. |
