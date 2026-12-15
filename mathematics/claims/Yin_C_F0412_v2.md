---
author: Yin
---

# A common physical space for a transpose defect at a sample-dependent threshold

<a id="statement"></a>
## Preparing before the elimination and the actual gauge

Use [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) \(W_j\) with (L-off), (D-trunc) and centered off-diagonal entries of second absolute moment \(1/n\).
Retain a fixed nonempty active set \(1\le j\le g\) with fixed signs \(\sigma_j\).
Take complex \(q\)-square matrices \(K_j\) jointly independent of these arrays, with \(q,g\) fixed and \(c\le\|K_j\|\le C\) for fixed positive bounds.
A deterministic diagonal unitary \(U\) on the sites gives
\[
            W_j'=U^*W_j U,\qquad E'_j=W_j'-\sigma_j W_j'{}^{\mathsf T}.
\]
Hats denote the same operations in a deterministic gauge \(\widehat U\) chosen **only from the entry laws and signs**.
Fix \(a>0\) and a positive random threshold \(\theta\), possibly depending on the inputs, coefficients or other data.
All these laws can depend on \(n\).
Use \(\nu_t\) for the number of singular values strictly above \(t\).

From every size subsequence one can extract a further one and choose in advance the following data.

* There are deterministic sets \(I_0\) of \(o(n)\) sites, deterministic Hermitian matrices \(A_j\) with zero diagonal and \(A_j^{\mathsf T}=-\sigma_j A_j\), and a deterministic positive cutoff \(b_n\).
  In \(O_0=I_0^c\) mark the edges where any \(|(\widehat E_j-A_j)_{ih}|>b_n\), and let \(P\) contain precisely their endpoints.
  Then \(\mathbb E|P|=o(n)\), and \(\sum_j\|A_j\|_{\rm HS}^2=o(n)\).
* There is a conjugation-invariant physical subspace \(\mathcal L\subset\mathbb C^{O_0}\) of dimension \(o(n)\) and real shifts \(d_j\to0\) in probability, chosen from the diagonals and deterministic data alone.
  We may take \(d_j=0\) when \(\sigma_j=1\).

These choices may use the prescribed joint law of the threshold, without observing its value or the coefficient draws.
They work on any further subsequence with **any** deterministic sequence of gauges \(U\) and deterministic \(r_n=o(n)\).
Test
\[
        \theta\le e^{-an},\qquad
           \nu_\theta\left(H\otimes 1_n+\sum_j K_j\otimes E_j'\right)
                                                              \le r_n    \tag{1}
\]
for any \(q\)-square \(H\).
Outside probability tending to zero the following hold whenever (1) holds, simultaneously in its witnesses.
Here and below the exceptional counts may use deterministic rates depending on the test sequence.
Write \(\Gamma=\widehat U^*U\).
For some unit scalar \(\lambda\),
\[
               |\Gamma_{ii}^2-\lambda|\le n^3\theta
                                  \quad\text{off }o(n)\text{ sites}.     \tag{2}
\]
Also \(b_n\le n^{12}\theta\) and, on putting
\[
             F_j=(A_j)_{O_0,O_0}+
                         (1-\sigma_j)\operatorname{diag}_{i\in O_0} W_{j,ii},
\]
we have
\[
 \begin{split}
        \left\|H+\sum_j(1-\sigma_j)d_j K_j\right\|&\le n^{16}\theta,\\
        \left\|(1_q\otimes\pi_{\mathcal L^\perp})
             \sum_j K_j\otimes(F_j-(1-\sigma_j)d_j 1_{O_0})\right\|
                                                      &\le n^{16}\theta. \tag{3}
 \end{split}
\]
No norm bound on \(H\) or the diagonals is used.
The construction permits countably many specifications by a common diagonal extraction, with the conclusions for each fixed one.
The gauge depends only on the first active color with its sign, using a fixed ordering, even if the threshold laws differ.

<a id="matching"></a>
## The matching argument at deterministic cutoffs

First suppose (1) with a deterministic rank threshold \(t>0\) in place of \(\theta\) and rank allowance \(o(n)\) has probability bounded below positively.
Here we only need the singular count, with \(t\le e^{-an/2}\).
There are deterministic sets of \(o(n)\) vertices off which, in each color, the sum over edges of the two-copy marking probabilities
\[
             \mathbb P\{|(E_j')_{ih}-(E_j'{}^{\rm copy})_{ih}|>4t/c\}
\]
is \(o(n)\).
Indeed the [matching switch](Yin_C_F0412_v1.md#matching) uses just that each changed matching block has norm greater than twice the deterministic threshold.
The success test quantifies over all \(H\), as in that argument.
It is measurable by countable unions of compact balls and the continuity of singular values.
No random threshold remains when switching.

In particular the sum of expected squared Hilbert--Schmidt norms of the off-diagonal defects is \(o(n)\).
The exceptional rows and columns cost \(o(n)\) by the second moments.
On the rest use centeredness and independent copies to test the squared differences, which have twice the original second moments.
Below the marking threshold their sum is negligible.
On marks with both copies bounded by one use the probability sum and boundedness.
Where one exceeds one the total is \(o(n)\) by (L-off) and independence, since the squared differences are bounded by a constant times the sum of the two squared moduli, and the other copy contributes its second moment times the tail probability.

<a id="gauge"></a>
## A gauge that does not use the threshold

For the first color use the [weighted direction law](Yin_C_F0419_v1.md#direction) of \(\omega=\Delta/|\Delta|\) for the difference of the original entries.
On good ordered pairs take \(a_{ih}\) to be the nearest unit complex number to the coordinatewise medians of \(\sigma_1\omega^2\), using fixed tie choices.
On bad pairs and the diagonal take one.
For a list of \(k\) nonnegative numbers use the entry of increasing order \(\lceil0.99 k\rceil\) as its quantile.
Choose unit scalars \(\alpha_i\) minimizing the quantile over all ordered pairs of
\[
                                |\alpha_i-a_{ih}\alpha_h| .
\]
This is a continuous minimization on a compact set.
For each \(i\) take \(\widehat U_{ii}^2\) to be the nearest unit number to the two coordinate medians of \(a_{ih}\alpha_h\) as \(h\) varies uniformly.
Fix the choices once and for all.

Under the deterministic hypothesis of the preceding paragraph, put \(\beta_i=U_{ii}^2\).
Then on all but \(o(n^2)\) pairs
\[
                            |\beta_i-a_{ih}\beta_h|=O(nt).              \tag{4}
\]
In fact the weighted direction probability of the marks tends uniformly to zero off \(o(n^2)\) pairs by the probability sum, the weight upper bound and the normalization at least \(1/n\).
On the remaining differences \(|\Delta|\ge1/n\) on the cutoff and
\(|\sigma_1\bar\beta_i\beta_h\omega^2-1|\le4nt/c\).
The medians in the original coordinates are within the corresponding rectangle about \(\beta_i\bar\beta_h\), and projection to the circle costs at most a factor two.
This proves (4).
The minimizing quantile is at most the bound in (4).
On at least \(0.98 n^2\) pairs for large \(n\), the ratios \(\alpha_i/\beta_i\) at the two ends thus differ by \(O(nt)\).
Taking one row of at least that density shows that these ratios are within \(O(nt)\) of one unit scalar \(z\) on at least \(0.98n\) sites.
For all but \(o(n)\) sites \(i\), (4) now gives \(a_{ih}\alpha_h=z\beta_i+O(nt)\) for at least \(0.9n\) sites \(h\).
The second median step proves
\[
                     |\Gamma_{ii}^2-\bar z|=O(nt)
                                  \quad\text{off }o(n)\text{ sites}.    \tag{5}
\]

For random \(\theta\) this implies (2) on (1).
If for a fixed positive fraction of exceptions there were a positive lower probability of failure on (1) along a subsequence, take a deterministic median \(t\) of \(\theta\) conditional on that joint event.
On at least half its probability the threshold is at most \(t\), giving the deterministic rank hypothesis with \(t\).
Thus (5) holds, contradicting the failures on the other half with \(\theta\ge t\).
This median argument also works with atoms.
Apply it at each fixed fraction and take a slowly decreasing fraction.

On (1), (2), and the event \(\max_j\|X_j\|_{\rm HS}\le n^2\) for the zero-diagonal parts, we have
\[
           \nu_{n^8\theta}\left(H\otimes 1_n+
                        \sum_j K_j\otimes\widehat E_j\right)=o(n).       \tag{6}
\]
Indeed \(\widehat W_j=\Gamma W'_j\Gamma^*\) and conjugating the primed defect gives the exact hatted diagonal.
On the good square the coefficient of the off-diagonal discrepancy is \(O(n^3\theta)\) by (2), and the rest costs \(o(n)\) in rank from exceptional rows and columns.
The norm event costs vanishing probability by the second moments.
This proves (6) with deterministic rank bounds.

<a id="quantile"></a>
## Fixing a deterministic tolerance for the edge records

Set \(v_n=1\) when \(\theta>e^{-an}\) and otherwise take
\[
         v_n=\min\left(1,\frac1n\min_{B\in M_q(\mathbb C)}
             \nu_{n^8\theta}\left(B\otimes 1_n+
                                  \sum_j K_j\otimes\widehat E_j\right)\right).
\]
The minimum exists by discreteness and is measurable by the compact ball tests.
Extract a subsequence so that all \(\mathbb P(v_n\le1/k)\), \(k\ge2\), converge.
Write \(p\) for the infimum of these limits.
For deterministic \(m_n=o(n)\) chosen by taking \(\lfloor n/k\rfloor\) with \(k\) increasing sufficiently slowly, \(\mathcal B_n=\{v_n\le m_n/n\}\) has probability tending to \(p\).
For every deterministic \(s_n=o(n)\), also on any further subsequence,
\[
                   \mathbb P(v_n\le s_n/n,\ \mathcal B_n^c)\to0         \tag{7}
\]
by comparison first with \(1/k\), then taking the infimum.
Thus (6) implies that (1) outside \(\mathcal B_n\) has vanishing probability.
If \(p=0\) all assertions on (1) are vacuous up to this error.
In this case use empty \(I_0,\mathcal L\) (zero space), zero medians and shifts, and \(b_n=n^3\) so the endpoint bound holds by second moments.

For \(p>0\) and fixed \(0<\delta<p/2\) take the lower quantile \(t_\delta\) with
\[
       \mathbb P(\mathcal B_n,\theta\le t_\delta)\ge\delta,\qquad
       \mathbb P(\mathcal B_n,\theta<t_\delta)\le\delta .
\]
This is possible for large \(n\) with \(0<t_\delta\le e^{-an}\).
Apply the deterministic matching assertion to the hatted gauge with threshold \(n^8t_\delta\), rank \(m_n\).
It gives deterministic exceptional sites \(I_0\) of size \(o(n)\).
Choose the [coordinate medians of the hatted defects](Yin_C_F0412_v1.md#matching) as \(A_j\).
The defects are either real or purely imaginary according to the sign.
Use Hermitian completion and zero diagonal.
The squared median bound there and the mean estimate after matching give \(\sum_j\|A_j\|_{\rm HS}^2=o(n)\).
With \(b_n=4n^8t_\delta/c\), the median tail bound and the probability sum give \(\mathbb E|P|=o(n)\).
Let \(\delta\) tend to zero sufficiently slowly so these conclusions all persist.
Thus on \(\mathcal B_n\) except for vanishing probability we have \(\theta\ge t_\delta\) and \(b_n\le n^{12}\theta\).
All of \(I_0,A_j,b_n\) were selected deterministically before any choice of \(U,r_n\).

<a id="space"></a>
## One space after scaling the coefficient combinations

Choose deterministic \(m_n'=o(n)\) bounding \(|P|\) with probability tending to one.
On \(\mathcal B_n\) with \(\theta\ge t_\delta\) and this endpoint bound, let \(B\) be a witness at rank \(m_n\).
Restrict the hatted test to \(O_0\) and replace the defects by \(F_j\).
The change costs at most \(q m_n'\) in rank plus norm at most \(Cgn b_n\).
Thus each scalar channel entry of
\[
                            B\otimes 1_{O_0}+\sum_j K_j\otimes F_j
\]
has a rank \(r'=m_n+qm_n'\) approximation at error at most \(u=n^{14}\theta\).
This estimate uses the deterministic median matrices also on the marked positions, accounting for their actual values by the rank cost.

Apply [the common range argument](Yin_C_F0412_v1.md#space) to the countable set of rational complex parameters
\[
                  M(h,z)=h1_{O_0}+\sum_j z_jF_j,\qquad
          |z_j|\le(C+1)/t_\delta,\qquad \nu_2(M(h,z))\le r' .
\]
For fixed data this set is bounded since \(r'<|O_0|\) for large \(n\), which bounds
\(|h|\le2+(C+1)t_\delta^{-1}\sum_j\|F_j\|\).
Each of the scalar channel parameters just considered, **divided by \(u\)**, belongs to its closure by the strict extra room in both tests.
Choose a basis from the rational set with complex volume at least half the supremum in its span, and let \(\mathcal L\) be the span of the first \(r'\) leading left singular directions per chosen matrix and their conjugates.
Use the empty choice for the zero space and measurable coordinate choices as in the cited proof.
Thus \(\dim\mathcal L\le2(g+1)r'\).
By replacing one column in the volume, the expansion coefficients for every parameter in the closure have modulus at most two, independently of \(t_\delta\).
It follows that each scalar channel entry before division has left projection outside \(\mathcal L\) of norm at most \(4(g+1)u\).

Choose [the common real vector and shifts](Yin_C_F0412_v1.md#shift) for \(\mathcal L,F_j\).
Indeed each \(F_j\) has \(o(n)\) singular values above a sufficiently slowly vanishing cutoff in probability by (D-trunc) and the median norm bound.
A real unit vector \(v\) can be chosen perpendicular to \(\mathcal L\) and all the large right directions, including their conjugates, with probability tending to one.
Set \(d_j=v^{\mathsf T}F_jv/2\) for \(\sigma_j=-1\), zero otherwise and on failed choices.
The shifts are real and tend to zero, and \(v^{\mathsf T}F_jv=(1-\sigma_j)d_j\) on the successful choices by the transpose signs.
Testing the scalar entries against \(v\) on both sides gives
\[
     \left\|B+\sum_j(1-\sigma_j)d_jK_j\right\|\le4q(g+1)u .
\]
Subtracting this contribution in the left projection gives the second estimate in (3) with bound \(8q(g+1)u\).

Finally the witness \(H\) of (1) satisfies (6) with a deterministic rank bound \(o(n)\) outside vanishing probability.
On \(\mathcal B_n\) subtract the rank test for \(B\) at the same threshold to get
\[
                    \nu_{2n^8\theta}((H-B)\otimes 1_n)<n
\]
for large \(n\).
Hence \(\|H-B\|\le2n^8\theta\).
Together with (7) this proves (3), including all witnesses and the stated powers of \(n\).
For countably many specifications extract at once for the countably many probabilities preceding (7) and make the other choices for each specification separately.

## Current assessment

[Selected decision](#decision-relative-reviewed)

## Assessment history

### Decision relative-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:00 |
| status | open |
| reason | A median synchronization uses only the first active color. Lower quantiles and scaled coefficient combinations give deterministic edge records and a diagonal space at a sample-dependent precision. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Adaptive threshold](#statement) | Arbitrary positive random scales, simultaneous witnesses and advance choices. |
| argument | [Deterministic switch](#matching) | Full proof from the two-copy comparison and mean bound. |
| support | [Gauge](#gauge) | Entry laws, two medians and comparison on rank successes. |
| support | [Quantile](#quantile) | Capturing all vanishing rank fractions and selecting the record tolerance. |
| support | [Space](#space) | Scaling the coefficient parameters, real shift and actual witnesses. |
| dependency | [Inputs](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and normalization, (L-off) and (D-trunc). |
| dependency | [Switch](Yin_C_F0412_v1.md#matching) | Greedy matching, two-copy probability and real or imaginary medians. |
| dependency | [Directions](Yin_C_F0419_v1.md#direction) | Truncated weights and their normalization on good pairs. |
| dependency | [Range](Yin_C_F0412_v1.md#space) | Measurable basis with bounded expansion coefficients. |
| dependency | [Shift](Yin_C_F0412_v1.md#shift) | Common real vector and vanishing shifts. |

### Decision relative-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:03 |
| status | proved |
| reason | The deterministic cutoffs for matching depend only on a joint law. Independent inspection verifies that the scaled range and phase recovery work for arbitrary positive sample thresholds and every later deterministic gauge sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Adaptive threshold](#statement) | Arbitrary positive random scales, simultaneous witnesses and advance choices. |
| argument | [Deterministic switch](#matching) | Full proof from the two-copy comparison and mean bound. |
| support | [Gauge](#gauge) | Entry laws, two medians and comparison on rank successes. |
| support | [Quantile](#quantile) | Capturing all vanishing rank fractions and selecting the record tolerance. |
| support | [Space](#space) | Scaling the coefficient parameters, real shift and actual witnesses. |
| dependency | [Inputs](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and normalization, (L-off) and (D-trunc). |
| dependency | [Switch](Yin_C_F0412_v1.md#matching) | Greedy matching, two-copy probability and real or imaginary medians. |
| dependency | [Directions](Yin_C_F0419_v1.md#direction) | Truncated weights and their normalization on good pairs. |
| dependency | [Range](Yin_C_F0412_v1.md#space) | Measurable basis with bounded expansion coefficients. |
| dependency | [Shift](Yin_C_F0412_v1.md#shift) | Common real vector and vanishing shifts. |
| review | [Independent review](../audits/reviews/Yin_R_F0416_v2.md#finding) | The entire adaptive construction, probability quantifiers, deterministic rates and all constant witnesses. |
