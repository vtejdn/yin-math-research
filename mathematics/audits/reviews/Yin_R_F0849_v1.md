---
author: Yin
---

# Independent review of the Lindeberg converse for five quadratic letters

## Finding

At 2026-12-27T23:13 UTC an isolated agent outside proof development reviewed the entire [candidate](../../claims/Yin_C_F0845_v1.md#decision-five-letters-candidate) of 2026-12-27T23:10 for Yin.
The reviewer received the fixed mathematics, the relevant Task scope and the applicable rules, then checked the dependencies below without development discussion or prior review findings.
The statement and proof pass at the stated scope.
There is one local misdescription of a probability after (4), detailed below.
The needed inequality already appears in the argument and no mathematical obligation remains open for this Claim.

### The two moment tests

In a noncrossing pairing the interior of a paired quadratic letter contains an even number of quadratic positions because the two lists are disjoint.
The ends have opposite parity among the quadratic positions, so innermost removal cancels the unitary factors, including the paired selfadjoint unitaries on the linear list.
Translation by the fixed constant gives an invertible triangular transformation on each finite list of moment differences.
Thus a failure of the uniform estimate gives scalar models with errors \(o(\delta)\) at each fixed order, even if the original channel orders vary.
The total deficit is bounded by the fixed number of letters and a violating model must have \(\delta>0\).

Centering at the full mean leaves the within-word pairing contribution \(E T^2\) in the tested second moment.
The nested pairing has coefficients \(\mathcal B_{jk}\mathcal B_{kj}=|\mathcal B_{jk}|^2\) and its two edges have independent outer sites conditional on the middle site.
This gives precisely (2), with a minus sign on \(E T^2\) in the full minus tested difference.
If no nonzero diagonal has a positive limiting share, then \(E T^2\le g\sum_j\beta_j^2m_j=o(\delta)\).
Each remaining quadratic row has a nonzero weight multiplying a quantity at least \(m_j\), and each separate linear weight is positive.
All shares would vanish, also excluding failure for a purely linear list.
An empty active list gives \(\delta=0\).
The first moment now forces both diagonal signs among the positive shares.

In the three-positive and two-negative case, including smaller counts, a positive limiting total deficit gives convergent individual deficits, at least one of them positive.
The realization in C0843 gives zero diagonals, convergence to the compact free target and a nonvanishing Lindeberg tail on an active letter.
Almost sure weak convergence implies mean weak convergence by bounded testing, contradicting C0839 with the separate linear letters included.
For vanishing deficit the orthogonal decomposition in C0823 gives \(R_j\ge0\) and the upper bound on \(2E T^2\).
Jensen's inequality conditional on the pair of sites bounds the squared weighted table by the second moment of \(s_A\).
The diagonal contribution to \(2F\) before subtraction is \(\beta_j^2(3m_j-m_j^2+R_j)\).
The two sign counts bound the positive and negative contributions to \(\mathbb E_A s_A^2\) by three and two times their respective expected sums of squares.
Since \(\sum_jm_j^2+\bar T^2=O(\delta^2)\), division by \(\delta\) gives a strictly positive lower limit for \(2F/\delta\) from the indices with \(\beta_j<0\), contradicting (2).

### The mixed weights and the four-positive case

The sentence following (4) should use the marginal bound already given after (2).
For distinct \(j,k\), choose a positive index \(i\in\{j,k\}\), which exists since there is just one negative index.
Then
\[
 E(d_j+d_k-d_jd_k)\ \ge\ m_i=\Pr(i\in A)\ \ge\ \pi .
\]
The left side need not equal the probability that \(A\) meets \(\{j,k\}\).
For example, on two uniform sites let \(D_j\) be the indicator of equal endpoints and \(D_k\) its complement.
The left side is \(3/4\) and the union probability is one.
The product of row means uses two independent outer sites, whereas \(A\) uses the same pair for both indices.
Replacing the probability description by the displayed marginal bound clarifies (4) without changing the estimate, the construction of \(A\) or any subsequent step.

The ordered mixed terms therefore give at least \(2W\pi\).
The positive sum needs the excess \((s^2-3u)_+\) only when all four indices occur.
The negative square costs at most \(b^2m_5\).
Even with a positive limiting deficit the first moment gives
\[
 \sum_{i\le4}\alpha_i^2m_i^2\le (b m_5+\bar T)^2=b^2m_5^2+o(\delta).
\]
This yields (4).
If the coefficient of \(\pi\) is nonnegative or \(\pi=o(\delta)\), divide by \(\delta\).
Since \(m_5/\delta\) has a positive limit, this forces \(m_5\to1\) and \(R_j/\delta\to0\) for all five letters.
In particular \(R_j\to0\).
The two-endpoint residual and Bernoulli variance then vanish, forcing each subsequential degree law to be a point mass at zero or one, as two different support points would give three distinct pair sums.
Along a common subsequence \(T\) tends in mean square to its limiting mean zero, while the fifth diagonal cost tends to \(b^2\).
This contradicts (2).
Since \(\pi\le m_i\) for each positive index, the only case left has all five shares positive and \(2W<s^2-3u\).

### The actual spectrum and passage to the arrays

The trace of the square counts the ordered mixed sum once.
Using \(u\ge s^2/4\) gives (6), and testing the fifth coordinate gives \(M\ge b\).
The positive eigenvalues sum to at least \(s\), so two or fewer would cost at least \(s^2/2\) in addition to \(M^2\).
One negative eigenvalue gives strictness even if a zero eigenvalue occurs.
With two negatives there are exactly three positives.
Writing \(r=M-b+N\), the square trace bound gives \(2sr/3<s^2/24\) after dropping \(M^2-b^2,N^2,r^2/3\).
For \(b\le s\), \(N<s/16\) and \(M<17s/16\), so \(MN<a^2\), precisely strictness after clearing positive denominators.
For \(b>s\) the reversed orientation gives the upper bound \(L/(M+L/3)<1\) by concavity and \(L<3M/2\).

The constrained proof is applied after extraction.
Every nonzero eigenspace is retained because the five coordinate vectors span the whole space.
For the top projection \(\Pi\) of the chosen orientation, \(\sum_j\Pi_{jj}m_j/\delta\) has a strictly positive limit, including for a multiple eigenvalue.
The strict inequality keeps \(1-\sum_l tb_l/(1+tb_l)\) bounded below by a positive constant up to the pole.
The separate linear terms contribute a nonnegative weighted square to the constrained derivative and \(+t^2 E[h(D'h)]\) to the averaged equation for \(-\eta\).
On compact continuation disks their averaged term is \(O(\delta)\) using the total deficit of both lists.
The bounded inverse on the mean-zero space and continuation on overlapping disks thus give \(\eta/\delta\to0\) at each fixed \(0<t<1/a\).
After division by \(\delta\), the negative trace difference stays bounded uniformly as \(t\uparrow1/a\), since \(E\|D(h)\|\le\delta\|h\|_\infty\) and strictness bounds \(h\) for late models at each fixed \(t\).
The positive lower bound contains \(p(1+p)/(M_t+p)\) times the positive limiting projection weight, with \(p=ta/(1-ta)\) and \(M_t=O(1+p)\) even after the linear addition.
This diverges when \(t\) tends to the pole after taking the model limit.
No different subset enters this contradiction.

Coefficient telescoping changes the moment differences by \(O_K(\epsilon\delta)\) with the fixed scalar list, uniformly in the channel order by normalized trace.
Taking the radius small preserves every active letter and a positive lower bound.
The compact-limit truncation in C0843 applies to the actual perturbed selfadjoint polynomial, even to mixed terms without squares.
Its tail bound \(nm_j/(n-1)\) agrees with (L-off) in matrix units.
The mode implications used in C0844 require the same diagonal hypotheses here, including bounded average raw diagonal second moments for the ordinary potential equivalences.
The assertion concerns fixed polynomials and channel orders in the array limit and permits arbitrary coupling across sizes.

The direct project inputs cover the non-elementary steps.
I found no missing source for the new argument.
This review checks the cited interfaces and the use of the constrained proof on this sequence, without a fresh audit of every earlier source proof.
It establishes neither Task completion nor the unrestricted case of linear terms on the same quadratic letters.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0845_v1.md#statement) | All scalar and matrix conclusions, finite estimate, perturbations and modes. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_F0845_v1.md#reduction) | Contradicting sequence, both moments and limiting shares. |
| [Finding](#finding) | [Three and two](../../claims/Yin_C_F0845_v1.md#signs) | Both limiting deficit regimes and estimate (3). |
| [Finding](#finding) | [Four and one](../../claims/Yin_C_F0845_v1.md#four) | Estimates (4) and (5), including the probability clarification above. |
| [Finding](#finding) | [Spectrum](../../claims/Yin_C_F0845_v1.md#spectrum) | Full spectrum, one-subset use of strictness and transfer. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity for the specified class. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (D-trunc) and (L-off). |
| [Finding](#finding) | [Coefficient class](../../claims/Yin_C_F0844_v1.md#statement) | Separate lists, fixed channels and precise modes. |
| [Finding](#finding) | [Tree moments](../../claims/Yin_C_F0840_v1.md#uniform) | Independent site averages, normalized trace and total loss. |
| [Finding](#finding) | [Paired words](../../claims/Yin_C_F0844_v1.md#words) | Unitary cancellation and constant translation. |
| [Finding](#finding) | [Sign counts](../../claims/Yin_C_F0839_v1.md#statement) | Qualitative converse with both mixed and linear terms. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0843_v1.md#realization) | Varying tables with positive limiting deficit and compact free target. |
| [Finding](#finding) | [Endpoint decomposition](../../claims/Yin_C_F0823_v1.md#argument) | Squared degree inequality, marginal bound and equality limit. |
| [Finding](#finding) | [Constraint](../../claims/Yin_C_F0844_v1.md#constraint) | Total normalization and additional linear term. |
| [Finding](#finding) | [Retained spaces](../../claims/Yin_C_F0842_v1.md#reduction) | Scope of sign choice after extraction and full multiplicities. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0844_v1.md#derivative) | Sign of the additional quadratic form and averaged term. |
| [Finding](#finding) | [Continuation](../../claims/Yin_C_F0842_v1.md#continuation) | Fixed-interval bounds and normalized continuation. |
| [Finding](#finding) | [Pole](../../claims/Yin_C_F0842_v1.md#obstruction) | Positive projection weight, negative trace bound and order of limits. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0844_v1.md#transfer) | Uniform perturbation, compact truncation and mode implications. |
| [Finding](#finding) | [Compact limit](../../claims/Yin_C_F0843_v1.md#statement) | Tree convergence and the per-letter tail bound for all active letters. |
