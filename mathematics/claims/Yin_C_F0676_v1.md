---
author: Yin
---

# A criterion on the laws for a positive fraction of singular values in a transpose defect

<a id="statement"></a>
## Separate tests on entry differences and their medians

Use one [signed strict pair test (1)](Yin_C_F0674_v1.md#statement) for [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The following proof works also for a noisy constant strict type.
Fix the first tuple \(T\) of order \(p\), signs \(\sigma\) and its deterministically gauged arrays \(\widehat W\).
Keep only its active letters.
Write
\[
 F_j=\sigma_j\overline{\widehat W_j}-\widehat W_j,\qquad
 B(z;G,S)=T_0-GT_0S^{-1},\qquad (G,S)\in\mathcal L(T).
\]
Any deterministic diagonal site unitary is allowed.
Within a size the unordered entries including the diagonals are independent across positions and colors.
The proof of the criterion needs neither Lindeberg decay nor a bound on the diagonal entries.
Work on regular compact chart sets where the coefficient norms are bounded and each active coefficient has a matrix entry bounded below in modulus, allowing the choice of entry to vary.

Write \(\nu_t(Y)=\#\{i:s_i(Y)>t\}\).
Let \(F'_j\) use independent copies.
Each entry of \(F_j\) is real or purely imaginary according to the sign.
Choose \(C_{j,il}\) for \(i\le l\) as a deterministic median on this line for that entry, and use Hermitian reflection for the rest.
For \(t>0\) put
\[
\begin{split}
 r_{j,il}(t)&=\Pr\{|F_{j,il}-F'_{j,il}|>t\},\\
 m_n(t)&=\frac1n\min_{E\subset[n]}
       \left(|E|+\sum_j\sum_{i\le l,\,i,l\notin E}r_{j,il}(t)\right),\\
 J_n(t,z)&=\frac1n\min_{(G,S)\in\mathcal L(T)}
        \nu_t\left(I_n\otimes B(z;G,S)+\sum_j C_j\otimes T_j\right).
\end{split}                                                          \tag{1}
\]
The first term \(m_n\) counts the cost of deleting all positions meeting a set of sites and then counting the remaining difference probabilities.
The second term tests the matrix built from the deterministic medians, allowing a single common drift change.
Let \(J_n^F(t,z)\) be the same minimum using the actual \(F_j\) in place of \(C_j\).
All three quantities use the physical size \(n\) in the normalization.
The minima exist since the singular counts take finitely many integer values and the admissible sets are nonempty.

At each fixed regular level the following are equivalent, with any deterministic subsequence allowed.

1. For every \(a>0\),
   \[
             \liminf_n\big(m_n(e^{-an})+J_n(e^{-an},z)\big)>0.          \tag{2}
   \]
2. For every \(a>0\),
   \[
            \lim_{\alpha\downarrow0}\limsup_n
               \Pr\{d_{n,\alpha}(T,\sigma)<e^{-an}\}=0.                \tag{3}
   \]
3. For each \(a>0\) there are deterministic \(\alpha>0,\ c>0\), with \(\alpha<1\), such that for all large \(n\),
   \[
               \Pr\{d_{n,\alpha}(T,\sigma)<e^{-an}\}\le e^{-cn}.        \tag{4}
   \]
4. For every \(a>0\) there is a deterministic \(0<\alpha<1\) for which \(d_{n,\alpha}(T,\sigma)\ge e^{-an}\) eventually almost surely in some coupling over sizes.

Under any of them the last assertion holds in **every** coupling.
If (2) fails there are a deterministic subsequence and \(a'>0\) such that, in every coupling, almost surely for every fixed \(0<\alpha<1\) eventually on this subsequence
\[
                         d_{n,\alpha}(T,\sigma)<e^{-a'n}.
\]
The same equivalences hold for a fixed finite minimum over pairs, testing (2) separately on each pair.
If the deterministic tests hold at almost every regular level, in each coupling the last lower bounds in item 4 hold on one event at almost every level, with the choice of \(\alpha\) allowed to depend on the level and the exponent.
The exceptional area conclusion uses no uniformity of (2) over a disk.

We also give [uniform estimates at a finite size](#finite), [automatic cases](#phase) of the test and [an example](#example) in which it is the deterministic drift and median calculation that gives (2).

<a id="argument"></a>
<a id="finite"></a>
## Uniform bounds independent of the entry scale

For a fixed \(0<\epsilon<1\) and large enough \(K\) depending on the compact set and the tuple, at each deterministic \(t>0\) the following estimates hold simultaneously in \(z\) with probability at least \(1-e^{-c_\epsilon n}\) for all sufficiently large \(n\),
\[
\begin{split}
 J_n^F(Knt,z)&\le J_n(t,z)+K m_n(t)+\epsilon,\\
 m_n(t)+J_n(t,z)\ge\epsilon
       &\quad\Longrightarrow\quad
                  J_n^F(t/(K n^2),z)\ge c_\epsilon .                  \tag{5}
\end{split}
\]
The constants are independent of \(t\), and \(c_\epsilon>0\) can be decreased at finitely many steps.

### Removing a few sites and isolated entries

For any real or line-valued random variable \(Y\) with median \(c\) on that line,
\[
           \Pr\{|Y-c|>t\}\le 2\Pr\{|Y-Y'|>t\}
\]
by taking the independent copy on the opposite side of the median, including equality.
Use a minimizing \(E\) in (1).
The number of entries outside its rows and columns differing from the respective medians by more than \(t\) has mean at most \(2n m_n(t)\).
For every fixed \(r>0\), except with probability at most \(e^{-c_r n}\), this number is at most \(4n m_n(t)+rn\).
Indeed the exponential moment at \(\log 2\) of the sum of independent indicators is at most the exponential of its mean.

The block matrix \(\sum_j(F_j-C_j)\otimes T_j\) is then the sum of a matrix of rank at most \(2p|E|+2p(4nm_n(t)+rn)\) and one of norm at most \(C n t\).
Each removed entry costs at most two site rows including its reflection, and the norm estimate follows from the Hilbert–Schmidt norm on the remaining scalar entries.
Hence for \(K_0\) sufficiently large independent of \(r,t\), and every \(s>0\), both
\[
 \begin{split}
   J_n^F(s+K_0 n t,z)&\le J_n(s,z)+K_0 m_n(t)+2pr,\\
   J_n(s+K_0 n t,z)&\le J_n^F(s,z)+K_0 m_n(t)+2pr                     \tag{6}
 \end{split}
\]
hold, by the singular value inequalities for a rank and norm change, followed by minimizing over the same channel pairs.
This gives the first assertion of (5).

<a id="matching"></a>
### A matching outside every small deletion

Suppose \(m_n(t)\ge\eta>0\).
We show that, except with probability at most \(e^{-c_\eta n}\),
\[
                         J_n^F(t/(K_1 n),z)\ge c_\eta                 \tag{7}
\]
simultaneously on the compact set, for \(K_1\) independent of \(\eta,t\).

Draw two copies per position of each color independently, and call an edge successful if the corresponding difference exceeds \(t\) in modulus.
Include loops for the diagonals.
After removing at most \(2\gamma n\) vertices, the total success probability on the remaining positions is at least \((\eta-2\gamma)n\) by (1).
The chance that all these positions fail is at most \(e^{-(\eta-2\gamma)n}\).
The number of such vertex sets is at most \(\exp(O(\gamma\log(1/\gamma))n+o(n))\).
Choose \(\gamma>0\) sufficiently small.
Except with exponentially small probability there is a matching of at least \(\gamma n\) successes, since the endpoints of a shorter maximal matching would give an excluded vertex set.
Keep at least \(\gamma' n\) successes in one color \(j_*\) and of one kind, either loops or ordinary edges, with \(\gamma'>0\) fixed.

Choose the actual entries independently by fair bits between the two copies.
Expose the copies and all bits except those retained in this matching, choosing it using just the copies.
For ordinary edges take one endpoint as row and the other as column.
Restrict to the square on these two lists in matching order.
The two lists are disjoint, so the reflected entries of the matching are outside that square.
For loops take the principal square on their vertices.
In both cases the unseen bits change only the matching diagonal of this square, with differences greater than \(t\).

Use [the diagonal bit argument for a fixed number of coefficients](Yin_C_F0671_v1.md#laws) on
\[
                            x_0 I_n+\sum_j x_j F_j,\qquad x_{j_*}=1
\]
restricted to this square.
Here is the count.
Set \(s=t/(10(n+1))\).
If at most \(\beta n\) singular values exceed \(s\), maximize the absolute value of a minor of order \(k\) times \(((n+1)s)^{-k}\), allowing the empty minor.
For a nonempty maximizing pivot its inverse entries are bounded by \(1/((n+1)s)\) by deletion of a row and column.
Thus all its singular values exceed \(s\) and \(k\le\beta n\).
At every matching position outside the pivot rows and columns the Schur residual is at most \((n+1)s\) by adjoining it.
It determines the bit uniquely by comparison with the two possibilities.
The predictions use at most \(2k\) pivot bits and the free coefficients.
Clearing denominators in the strict distance comparisons gives real polynomials of degree \(O(n)\) in boundedly many variables.
Hence [the polynomial sign bound](Yin_C_F0409_v2.md#signs) bounds the number of possible assignments by
\[
                     n^{O(1)}\sum_{k\le\beta n}\binom nk^2 2^{2k}.
\]
It is exponentially small relative to \(2^{\gamma'n}\) for small enough \(\beta>0\).
The empty pivot uses zero predictions.
This proof is uniform over all the complex coefficients, including the unknown drift.

Choose a scalar channel entry of \(T_{j_*}\) attaining the given lower bound and divide the same channel of the matrix defining \(J_n^F\) by this entry.
It is of exactly the displayed form for all admissible \(G,S\).
The channel and site restrictions do not increase singular values, and the divisor is bounded below.
This proves (7).

For the second assertion of (5), take \(t'=t/(2K_0 n)\) and first suppose \(m_n(t')\ge\eta\) for a sufficiently small fixed \(\eta>0\).
Apply (7) at \(t'\), taking \(K\ge2K_0 K_1\).
Otherwise \(m_n(t)\le m_n(t')<\eta\).
In the premise of (5) we have \(J_n(t,z)>\epsilon-\eta\).
Use the second estimate of (6) at tolerance \(t'\) with \(s=t/2\), choosing \((1+K_0)\eta+2pr<\epsilon/2\).
It gives \(J_n^F(t/2,z)>\epsilon/2\), as needed.
This proves (5).

<a id="equivalence"></a>
## From the counts to the sample criterion

For fixed \(G,S\) the matrix in the definition of \(J_n^F\) is the corresponding defect multiplied on the right by \(S^{-1}\), by [the drift identity (2)](Yin_C_F0674_v1.md#statement).
Both \(\|S\|\) and \(\|S^{-1}\|\) are at most two.
Thus \(J_n^F(t,z)>\alpha\) implies \(d_{n,\alpha}(T,\sigma)\ge \min(1,t/2)\).
If \(J_n^F(t,z)<\alpha\), then \(d_{n,\alpha}(T,\sigma)\le2t\).
The strict inequalities account for rounding the allowed rank.

Assume (2).
For given \(a>0\) use the second estimate of (5) at \(t=e^{-an/2}\) with a fixed sufficiently small \(\epsilon>0\).
Since \(t/(2Kn^2)>e^{-an}\) eventually, this gives (4) with any sufficiently small fixed \(\alpha>0\).
Then (3) follows by monotonicity of the singular count test in \(\alpha\), and summability gives item 4 in every coupling.
If (2) fails, take \(t=e^{-an}\) along a deterministic subsequence for which \(m_n(t)+J_n(t,z)\to0\).
By the first estimate in (5) at countably many fixed \(\epsilon\downarrow0\), \(J_n^F(Knt,z)\to0\) almost surely along that subsequence in any coupling.
As \(2Knt<e^{-an/2}\) eventually, this proves the failure assertion with \(a'=a/2\) and contradicts both (3) and item 4.

A finite minimum uses a union bound and a common smaller \(\alpha\) for the lower estimate, and for failure it suffices to use one pair.
All conditions may be tested with positive rational exponents and rational \(\alpha\) by monotonicity.
The numerical tests are measurable by [real quantifier elimination on regular patches](Yin_C_F0583_v1.md#convention).
If (2) holds at almost every level, integrate the failure indicator for the assertion with **some** rational \(\alpha\) for each rational exponent, then take the countable intersection.
More explicitly, the failure event is that for at least one exponent every rational \(\alpha\) fails infinitely often.
Its probability is zero at each such level.
Tonelli's theorem gives the one-event assertion on a countable compact exhaustion.
To keep the rank fraction deterministic at each level, intersect the eventual events of (5) over this exhaustion, positive rational exponents \(b\) for \(t=e^{-bn}\) and rational tolerances.
At a level satisfying (2) choose \(0<b<a\), a tolerance below its deterministic lower limit at \(b\) and a rational fraction below \(c_\epsilon\) and one.
These choices can all precede sampling and give the lower bound for \(a\) on this same event.

<a id="phase"></a>
## Automatic cases of the criterion

The [active letter law tests](Yin_C_F0671_v1.md#laws) each imply (2) for the corresponding signing.
In the first test at least a fixed positive multiple of \(n^2\) unordered pairs have difference probability at least a fixed positive multiple of \(1/n\) for any smaller exponential threshold.
Deleting a sufficiently small fraction of vertices still leaves a fixed positive multiple of \(n^2\) such pairs.
The second test works the same way with a linear number of diagonal sites and fixed positive probabilities.
The estimate by \(m_n\) also permits a matching of just \(c n\) ordinary edges with probabilities bounded below by \(c>0\).

Under (L-off) and (D-trunc) the test (2) holds if the [phase distance for the signs](Yin_C_F0647_v1.md#statement) has positive lower limit.
To see this suppose (2) fails.
At the fixed level the failure assertion gives almost surely along a subsequence matrices \(B_n\) of uniformly bounded norm such that
\[
                        I_n\otimes B_n+\sum_j F_j\otimes T_j
\]
tends to zero in singular measure, meaning a vanishing fraction of singular values above each fixed positive threshold.
Indeed one can take the minimizers in \(J_n^F(Kne^{-an},z)\) in the preceding proof.
Use [the truncation and squared error comparison](Yin_C_F0631_v1.md#graph) on the deterministically gauged letters.
After sublinear rank changes the diagonal terms have squared Hilbert–Schmidt norm \(o(n)\) by (D-trunc) and bounded concentration.
The truncated off-diagonal inputs have uniformly integrable squared singular values since their normalized second moments and their weak singular limits agree at the second moment.
This property passes to the displayed sum with its bounded drift, so its squared Hilbert–Schmidt norm after truncation is \(o(n)\).
In particular the off-diagonal part has this bound.
Its normalized squared norm differs by \(o(1)\) from the untruncated expectation by the same concentration and (L-off), using independence between unordered pairs and centering across letters.
The latter expectation is
\[
           \frac{2}{n^2}\sum_{i\ne l,j}
             \big(1-\operatorname{Re}(\sigma_j n\mathbb E
                                 [(\widehat W_j)_{il}^{\,2}])\big)
                                                \|T_j\|_{\rm HS}^2 .
\]
Every active coefficient has a positive norm and one common deterministic gauge was used.
This contradicts the positive lower limit.
The argument applies also on any deterministic subsequence with that separation.

<a id="example"></a>
## Different deterministic diagonal values on an alternating factor

Use the [three-channel example](Yin_C_F0642_v1.md#example) with \(Q=W_4\), the same strict upper laws there and zero diagonals except in the fourth letter.
Put \(t_n=e^{-\sqrt n}\).
Set half the diagonal entries of \(W_4\), rounded down, equal to \(t_n\), and all others to zero.
The arrays retain (L-off) and (D-trunc).
For the signs \(+,+,+,-\) the strict uppers have exactly these reflection signs.
The minimizing phases of the first gauge are constant since the distance is zero and every ordered pair is tested.
The first gauge therefore preserves the lines.
For the second use the first letter.
Its weighted phases are one, and the zero quantile implies the coordinate medians give the same phase at all sites.
Indeed all the rows in the median calculation use the same list of minimizing phases, with a majority at one unit value by the zero quantile.
Thus all \(F_j\) here are deterministic and zero off the diagonal.
In (1) every \(r_{j,il}(t)\) is zero.
The matrix defining \(J_n\) has at least \(\lfloor n/2\rfloor\) copies each of
\[
                             B,\qquad B-2t_n T_4 .
\]
One of the two norms is at least \(t_n\|T_4\|\) by subtraction.
Thus (2) holds at each regular level, independent of the admissible drift changes.
Any other signing has positive limiting lower phase distance, since a mismatched letter would require mean squared approximation of \(-1\) by \(\lambda_i\bar\lambda_l\), which is impossible by averaging including the diagonal.
This verifies the whole pair criterion.

The number of isolated sites on the zero-diagonal half has expectation asymptotic to \(\sqrt n/2\) since the strict upper support probability in the fourth letter is \((\log n)/(2n)\).
Two such isolation events share precisely one edge.
The variance divided by the squared mean is bounded by the reciprocal mean plus \((1-(\log n)/(2n))^{-1}-1\), tending to zero.
Thus \(Q\) is still singular with probability tending to one.
The sign with vanishing phase distance fails the exact diagonal restriction on a positive fraction, and neither of its difference tests detects the deterministic part of the defect.

## Current assessment

[Selected decision](#decision-laws-reviewed)

## Assessment history

### Decision laws-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T22:00 |
| status | open |
| reason | The proposed equivalence uses deterministic median matrices and sparse matchings of entries. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion on entry laws](#statement) | Equivalence of the four conditions for each pair, the subsequence on failure and the coupling and area conclusions. |
| argument | [Upper and lower bounds](#argument) | Whole proof for arbitrary scales, including the automatic cases and example. |
| support | [Uniform estimates](#finite) | The two finite-size bounds (5) with constants independent of the entry scale. |
| support | [Matching](#matching) | Sparse disjoint entries, the bit comparisons and uniformity over the drift. |
| support | [Equivalences](#equivalence) | Strict counts, rank rounding and the almost sure alternatives. |
| support | [Automatic cases](#phase) | Sufficient conditions on the difference probabilities or the phase distance. |
| support | [Example](#example) | Deterministic diagonal displacement and singularity on the zero-diagonal half. |
| dependency | [the drift identity (2)](Yin_C_F0674_v1.md#statement) | Definition of the sample defect, two gauges, admissible pairs and the bounded drift change. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations in Axis B. |
| dependency | [active letter law tests](Yin_C_F0671_v1.md#laws) | Bit and pivot proof and two sufficient tests on a marked color. |
| dependency | [the polynomial sign bound](Yin_C_F0409_v2.md#signs) | Counting possible assignments after clearing pivot determinants. |
| dependency | [real quantifier elimination on regular patches](Yin_C_F0583_v1.md#convention) | Measurability of the numerical tests. |
| dependency | [phase distance for the signs](Yin_C_F0647_v1.md#statement) | Compatible sign distance at the active letters. |
| dependency | [the truncation and squared error comparison](Yin_C_F0631_v1.md#graph) | Tightness, uniform integrability after truncation and concentration of squared errors. |
| dependency | [three-channel example](Yin_C_F0642_v1.md#example) | Alternating coefficient tuple, singular denominator and support probabilities. |

### Decision laws-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T22:16 |
| status | proved |
| reason | The independent review verifies the finite-size estimates, equivalences, deterministic rank fractions and examples. The countable use of (5) for the deterministic choice of a fraction is now explicit as checked in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion on entry laws](#statement) | Equivalence of the four conditions for each pair, the subsequence on failure and the coupling and area conclusions. |
| argument | [Upper and lower bounds](#argument) | Whole proof for arbitrary scales, including the automatic cases and example. |
| support | [Uniform estimates](#finite) | The two finite-size bounds (5) with constants independent of the entry scale. |
| support | [Matching](#matching) | Sparse disjoint entries, the bit comparisons and uniformity over the drift. |
| support | [Equivalences](#equivalence) | Strict counts, rank rounding and the almost sure alternatives. |
| support | [Automatic cases](#phase) | Sufficient conditions on the difference probabilities or the phase distance. |
| support | [Example](#example) | Deterministic diagonal displacement and singularity on the zero-diagonal half. |
| dependency | [the drift identity (2)](Yin_C_F0674_v1.md#statement) | Definition of the sample defect, two gauges, admissible pairs and the bounded drift change. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations in Axis B. |
| dependency | [active letter law tests](Yin_C_F0671_v1.md#laws) | Bit and pivot proof and two sufficient tests on a marked color. |
| dependency | [the polynomial sign bound](Yin_C_F0409_v2.md#signs) | Counting possible assignments after clearing pivot determinants. |
| dependency | [real quantifier elimination on regular patches](Yin_C_F0583_v1.md#convention) | Measurability of the numerical tests. |
| dependency | [phase distance for the signs](Yin_C_F0647_v1.md#statement) | Compatible sign distance at the active letters. |
| dependency | [the truncation and squared error comparison](Yin_C_F0631_v1.md#graph) | Tightness, uniform integrability after truncation and concentration of squared errors. |
| dependency | [three-channel example](Yin_C_F0642_v1.md#example) | Alternating coefficient tuple, singular denominator and support probabilities. |
| review | [Independent review](../audits/reviews/Yin_R_F0680_v1.md#finding) | Independent review of the distributional criterion, rank thresholds and coupling quantifiers. |
