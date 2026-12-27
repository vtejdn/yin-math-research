---
author: Yin
---

# Every compact spectral limit of a selfadjoint quadratic comes from bounded variance tables

<a id="statement"></a>
## Reduction including letters without any square term

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) take any fixed selfadjoint matrix quadratic
\[
           P=C+\sum_j L_jx_j+\sum_{j,k}B_{jk}x_jx_k,
                \qquad C=C^*,\quad L_j=L_j^*,\quad B_{jk}^*=B_{kj}
\]
of output order \(m\).
Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with all within-size independence, centered strict upper entries with second absolute moment \(1/n\) in matrix units, any pseudovariances, independent real diagonals satisfying (D-trunc), and any coupling over sizes.
Let the **mean** empirical probabilities of \(P(W)\), with normalized trace on the \(mn\) coordinates, tend weakly to a compactly supported real-line probability \(\nu\).
One can work along any subsequence satisfying this assumption.

After erasing diagonals, one can truncate **every** letter at a common matrix threshold \(\eta_n\downarrow0\) and center the retained entries, obtaining \(X_j\) with the same mean weak output limit.
In fact the output difference has singular probabilities tending weakly to \(\delta_0\) in probability.
With
\[
                S_j(i,l)=n\mathbb E |X_{j,il}|^2,\qquad
                m_j=1-n^{-2}\sum_{i,l} S_j(i,l)
\]
we therefore have symmetric tables with entries in \([0,1]\) and
\[
                  M_k(P;S)\longrightarrow\int x^k\,d\nu(x)
                          \quad(k=1,2,\ldots) .                        \tag{1}
\]
Use the [paired tree moments](Yin_C_F0840_v1.md#uniform), including normalized matrix trace for all products of word coefficients.
For every \(\epsilon>0\) and each letter the Lindeberg tail satisfies eventually
\[
      \frac1{n-1}\sum_{i\ne l}\mathbb E |W_{j,il}|^2
                  \mathbf1_{\{|W_{j,il}|>\epsilon\}}
                       \le \frac{n}{n-1}m_j .                         \tag{2}
\]
In particular a uniform implication from the table moments to vanishing missing variance suffices for necessity on the original arrays, without a prior assumption about fixed bands even when \(B_{jj}=0\).

Conversely, given **any sequence** of finite symmetric tables in \([0,1]\) with (1) for a compactly supported \(\nu\), and with \(m_j\to e_j\) in their own site counts, there are arrays in this model with zero diagonals, at most four values per strict upper entry, and the same weak limit almost surely for every coupling.
Their Lindeberg tails tend to \(e_j\) for every fixed positive threshold.
Ordinary and centered potentials converge in all finite local \(L^q,\ q\ge1\), almost surely and in every positive finite moment of the disk norm errors.

Thus for any fixed letter the [general coefficient criterion](Yin_C_F0538_v1.md#statement) for the converse at the free law has a reduction in degree at most two to symmetric variance tables and tree polynomials alone.
A [bounded table size at each tolerance](#finite) will also be given.

<a id="resampling"></a>
## Two independent changes isolate a rectangular product

Erase the diagonals by the [rank and norm comparison](Yin_C_F0825_v1.md#argument).
In particular the output difference is a sum of a change of vanishing relative rank and a change of vanishing norm in probability by truncating the other factors at large singular values and using a diagonal choice of bounds.
All matrices below have zero diagonals.
Let \(K\) be greater than the largest absolute value on the support of \(\nu\).
The expected fraction of singular values above \(K\) in the output tends to zero by selfadjointness.
The same is true above \(rK\) in any signed sum of \(r\) copies with these marginal laws, without independence between copies, even after compression between two coordinate spaces.
Indeed intersect the subspaces on which the summands have norm at most \(K\), and use the singular value variational principle.
All counts for rectangular matrices below are divided by \(n\), equivalent here to padding by zeros to size \(n\).

For fixed \(0<\alpha<R<\infty\), \(M>0\), use the uncentered row energies
\[
    u_j(i)=\sum_l\mathbb E|W_{j,il}|^2
                             \mathbf1_{\{\alpha\le|W_{j,il}|\le R\}},
   \qquad
    v_k(i)=\sum_l\mathbb E|W_{k,il}|^2\mathbf1_{\{|W_{k,il}|\le M\}} .
\]
They are in \([0,1]\).
We claim
\[
                 B_{jk}\ne0\quad\Longrightarrow\quad
                    n^{-1}\sum_i u_j(i)v_k(i)\longrightarrow0 ,       \tag{3}
\]
including \(j=k\).
Suppose the left average of products stays bounded below by \(c>0\) on a subsequence.
There are disjoint site sets \(I,J,L\) so that restricting the sum to centers \(i\in I\), the first row energy to columns in \(J\), and the second to columns in \(L\) keeps the average above \(c/54\) for large \(n\).
Indeed give each site an independent uniform label among the three.
The terms with distinct column sites survive with probability \(1/27\), and the contribution from coincident columns before labeling is at most \(1/n\).
Hence on a fixed positive fraction of all \(n\) sites in \(I\) both restricted energies are bounded below by a fixed positive number.

On the pairs across \(I,J\) of letter \(j\) use fresh independent copies \(w'\) of the physical entries \(w\).
Replace \(w\) by \(w'\) if both moduli are at most \(R\), otherwise keep \(w\).
Keep the Hermitian reflections.
The symmetric rule preserves the marginal law by exchangeability.
Use an independent such operation at cutoff \(M\) across \(I,L\) in letter \(k\).
This gives four versions of the entire array, according to which operations are used.
Even when \(j=k\) the sets of unordered pairs are disjoint.
The rectangular differences on the two cuts are matrices \(A\) on \(I,J\) and \(B\) on \(I,L\), independent with independent centered entries and bounds \(2R,2M\), respectively.
Each variance is at most \(2/n\).
In the alternating sum of the four polynomial evaluations, the block from \(L\) to \(J\) is exactly
\[
                               B_{jk}\otimes A^* B .
\]
Indeed only products using both increments survive.
The reversed order vanishes in this block.
In the one-letter case the two cross products of the square give the same rule.
Consequently the expected fraction of singular values of \(A^*B\) above \(K_0=4K/\|B_{jk}\|\) tends to zero, by keeping one singular direction of the coefficient.

For a fixed cutoff \(M\) the variance of the difference entry is
\[
      2\Pr(|w|\le M)\,\mathbb E|w|^2\mathbf1_{\{|w|\le M\}}
                         -2|\mathbb E w\mathbf1_{\{|w|\le M\}}|^2 .
\]
The two error bounds \(\Pr(|w|>M)\le1/(nM^2)\) and
\(|\mathbb E w\mathbf1_{\{|w|\le M\}}|\le1/(nM)\) follow from the second moment and centering.
Thus the variance sum \(b_i=\sum_{l\in L}\mathbb E|B_{il}|^2\) is bounded below by some \(b_0>0\) on the selected fraction of centers.
On those same rows of \(A\), the probabilities of differences of modulus at least \(\alpha/2\) have a sum bounded below by \(a_0>0\).
Indeed take the first entry in the band and the second of modulus below \(\alpha/2\), using the lower bound on the band second moment divided by \(R^2\).
The individual probabilities are \(O(1/n)\).
For every fixed integer \(H>0\), each of these rows has probability at least \(\pi_H>0\) of at least \(H\) such differences eventually.
Partition its columns greedily into \(H\) disjoint sets of probability sums at least \(a_0/(2H)\), possible because the overshoot per set is \(O(1/n)\), and require one success in each.
In particular \(\sum_l |A_{il}|^2\ge H\alpha^2/4\) on that event.

<a id="powers"></a>
## Power traces exclude this overlap

At every fixed integer \(r\ge1\) the traces divided by \(n\) of \((A^* B B^* A)^{2r}\) have bounded expectation.
Indeed the closed walks of length \(8r\) have independent centered entries indexed by their respective cut and unordered edge, with bounded moduli and variances at most \(2/n\).
Every distinct edge has to occur at least twice.
A connected pattern with \(v\) vertices and \(l\) edges therefore costs \(O_r(n^{v-l-1})=O_r(1)\), and there are only finitely many patterns.
The expected singular count estimate then gives by Cauchy–Schwarz
\[
       \limsup_n n^{-1}\mathbb E\operatorname{Tr}(A^*B B^*A)^r
                                              \le K_0^{2r}.            \tag{4}
\]
On the other hand, condition first on \(A\).
With \(D_b=\operatorname{diag}(b_i)\), the conditional mean of \(A^*B B^* A\) is \(A^*D_b A\).
Apply scalar Jensen to the diagonal in an eigenbasis of that mean, using that for a positive matrix the sum of the \(r\)-th powers of its diagonal entries is at most the trace of its \(r\)-th power by spectral decomposition.
This bounds the conditional expected trace below by \(\operatorname{Tr}(A^*D_b A)^r\).
Transfer to \(D_b^{1/2}AA^*D_b^{1/2}\) by the common nonzero eigenvalues and apply the same diagonal inequality.
The unconditional lower bound after division by \(n\) is therefore
\[
      \frac1n\sum_{i\in I}\mathbb E\left(b_i\sum_l|A_{il}|^2\right)^r
                    \ \ge\ c_1\pi_H (b_0 H\alpha^2/4)^r
\]
for a fixed fraction \(c_1>0\).
Choose \(H\) so the base exceeds \(K_0^2\), then choose \(r\) large at that fixed \(H\).
This contradicts (4) and proves (3).

<a id="linear"></a>
## Linear terms and removal of every fixed band

Call a matrix sequence negligible here if the expected number of singular values above each fixed positive level divided by \(n\) tends to zero.
This is equivalent to weak singular convergence to \(\delta_0\) in probability with zero padding to a fixed multiple of \(n\).
Negligibility is preserved by finite sums, fixed channel factors and multiplication on either side by matrices whose singular laws are tight in mean.
For the product, split the latter factor into norm at most a fixed large \(M\) and a part with small expected rank fraction, then increase \(M\).
The original letters and entries restricted to arbitrary modulus sets have tight singular laws by the bounded expected normalized squared Hilbert–Schmidt norms.

If \(B_{jj}\ne0\), use \(M=R,\ k=j\) in (3).
Since \(v_j(i)\ge u_j(i)\), the mean band energy \(E_i u_j(i)\) tends to zero.
For \(j\ne k,\ B_{jk}\ne0\), a centered restriction of letter \(j\) to the band times letter \(k\) restricted and centered at \(|w|\le M\) has vanishing expected normalized squared Hilbert–Schmidt norm.
Indeed for independent centered Hermitian factors \(X,Y\) with independent upper entries this expectation for \(XY\) is
\[
        n^{-1}\operatorname{Tr}\big((\mathbb E X^2)(\mathbb E Y^2)\big),
\]
where the trace is of the product of the two matrices.
The matrices are diagonal with the row variance sums, so (3) applies.
The same is true with the factors reversed or with the second restriction to any fixed subinterval of \([0,M]\) in modulus.
For the cutoffs used below one can omit centering up to negligible terms.
The entry means on a band or below a positive fixed upper cutoff have modulus \(O(1/n)\), by the lower cutoff in the first case and original centering and the upper tail bound in the second.
Thus their mean matrices have vanishing normalized squared Hilbert–Schmidt norm.
The same estimates apply with strict endpoints.

We claim that \(E_i u_j(i)\to0\) also if \(L_j\ne0,\ B_{jj}=0\).
Otherwise resample all pairs of this letter by the previous independent exchange, now making the exchange only when both entries are bounded by \(R\) and at least one lies in the band.
The difference \(Z\) is centered with independent upper entries, modulus at most \(2R\), and row variance sum bounded by \(4u_j(i)+4u_j(i)/(n\alpha^2)\).
Indeed on the union of the two band events use \(|w'-w|^2\le2(|w|^2+|w'|^2)\), independence and the variance \(1/n\).
Consequently \(Z W_k\) and \(W_k Z\) are negligible for every \(B_{jk}\ne0\), by the same centered product argument for each fixed upper cutoff \(M\) on \(k\), then removing that cutoff.
The omitted parts have expected rank fraction at most \(1/M^2\) by counting the entries above \(M\).
In the difference of the two outputs the only remaining term is \(L_j\otimes Z\).

By the two-copy count at threshold \(2K\), the expected fraction of singular values of \(Z\) above \(3K/\|L_j\|\) tends to zero.
But if the mean band energy stays positive along a subsequence, a fixed fraction of rows have a positive lower bound for their band energy.
The same event of one band entry and one entry below \(\alpha/2\) still gives a large difference.
The preceding row argument makes the sum of squares in such a row exceed \(H\alpha^2/4\) or equal it with probability bounded below for any fixed \(H\).
For \(Z\), closed walks again give bounded expected normalized traces of \(Z^{4r}\) for fixed \(r\), since the individual variances are \(O(1/n)\).
The lower bound from the diagonal of \(Z^2\) and upper bound by truncation exactly as in (4) now contradict each other.
This proves the claim on linear terms.

Fix \(0<\alpha<M\) and first erase entries above \(M\).
This changes the output by expected rank fraction \(O(1/M^2)\), where the constant depends only on the polynomial.
In comparing this cutoff with the cutoff at \(\alpha\), every linear difference and every difference of squares with nonzero coefficient is negligible by the band conclusions, the product rule and bounded second moments.
For a mixed term with different letters, telescope the two factors and apply (3) and the product estimate to the band factor with the other factor cut at \(M\) or \(\alpha\).
Thus the two cutoff outputs differ negligibly.
This works for each \(M>\alpha\).
Letting \(M\to\infty\) shows that the original output and the output cut at any fixed \(\alpha\) differ negligibly.
Centering at \(\alpha\) preserves the conclusion by the bound on entry means.
Choose \(\eta_n\downarrow0\) sufficiently slowly by diagonal selection over the levels \(1,1/2,1/3,\ldots\) in the definition of negligibility.
The selfadjoint rank and small norm comparison gives the same mean weak limit.
All the truncated letters now have moduli bounded by \(2\eta_n\).
The [tree count and moment passage](Yin_C_F0840_v1.md#transfer) apply with the compact target \(\nu\), giving (1).
The variance removed gives (2) by centering.

<a id="realization"></a>
## Realizing a varying sequence of tables

Let a sequence of finite models have the stated moment limits and limiting deficits.
At array size \(n\), use one model of size \(r\) on \(r\) almost equally sized site classes and take independent fair signs of modulus \(\sqrt{S_j(a,b)/n}\) between classes \(a,b\), including distinct sites of the same class.
Use zero diagonals.
Let the index of the chosen model tend to infinity so slowly that \(r/n\to0\).
For example choose successive thresholds for the first use of model number \(s\) at least \(s r_s\).

In the [bounded sign proof](Yin_C_F0824_v1.md#argument) the tree count and the variance \(O_k(n^{-2})\) of each normalized word trace are uniform in the variance tables.
Indeed each scaled weight is at most one, the counting bounds sum over actual sites, and the number of equality patterns is bounded at each fixed length.
In a pairing the vertex classes sampled with the actual class proportions differ from independent uniform classes in total variation by \(O_k(r/n)\), by summing the errors at each vertex.
Distinct sites and the deletion of loops cost \(O_k(1/n)\).
Thus each output moment tends almost surely to the stated moment by Chebyshev and summation.
The common eventual norm bound follows from the same real sign net estimate there, with an exponentially small failure probability since the moduli are at most \(1/\sqrt n\).
Now approximate continuous functions on a common compact interval containing the limiting support and the eventual spectra to obtain weak convergence.

Use the [variance filling operation](Yin_C_F0824_v1.md#realization) with probability \(n^{-5}\) per entry.
It applies without any regularity of the changing model.
The replacement modulus is
\(\sqrt{(1-(1-n^{-5})S_j(a,b))/(n\,n^{-5})}\).
Even when this modulus does not exceed a fixed threshold \(\epsilon\), the variance it contributes at such an entry is at most \(n^{-5}\epsilon^2\).
Thus the omitted contribution after Lindeberg normalization is \(O_\epsilon(n^{-4})\).
The full replacement variance gives the normalized deficit up to \(O(r/n+1/n+n^{-5})\), and the unchanged bounded signs are below threshold eventually.
The tails therefore tend to \(e_j\).
The replacement probability anywhere in a size is \(O(n^{-3})\).
The same conditional enlargement, summability and polynomial norm bounds on the replacement event as in that proof give all the almost sure and potential conclusions, including all positive finite moments of the local norm errors.

<a id="finite"></a>
## A test on finitely many sites at each tolerance

For a fixed letter \(j_*\) and target the free spectral law, failure of universal necessity in any of the stated modes is equivalent to the following condition.

There exists a rational \(0<e<1\) such that, for every integer \(k\ge1\), some symmetric tables in \([0,1]\) of the common size \(r_{k,e}\) below satisfy
\[
        m_{j_*}\ge e,\qquad
                  |M_i(P;S)-M_i(P;J)|\le 1/k\quad(1\le i\le k).       \tag{5}
\]
To specify \(r_{k,e}\), list the scalar tree averages in the paired expansions of the first \(k\) moments, including a separate single-edge average for \(S_{j_*}\).
Let \(N_k\) be the number of entries on the list and \(C_k\ge1\) one plus the sum of absolute values of all the scalar coefficients of the tree averages in those moments after taking the normalized matrix traces.
Set
\[
       D_k=k+1,\quad \epsilon_k=\min(e/2,1/(4k C_k)),\qquad
         r_{k,e}=1+\left\lceil 8N_k D_k^2/\epsilon_k^2\right\rceil .
\]
Each listed tree has at most \(D_k\) vertices by the degree bound on the polynomial.
For given coefficients, (5) is a finite real polynomial test with these integer sizes.
No uniform stopping order is asserted for this test.

Indeed, failure of necessity for the means gives (1) and along a subsequence a limiting deficit strictly positive by (2).
Take \(e\) less than half that limiting deficit.
For each fixed \(k\), take a sufficiently late model with errors below \(1/(2k)\) and deficit above \(2e\).
Sample \(r_{k,e}\) sites independently and uniformly with replacement from that model, taking the induced tables including the sampled diagonal values.
For a listed tree let \(Z\) be its average on the sample and \(z\) the original average.
The product of two copies for \(Z^2\) uses at most \(2D_k\) sampled positions.
Off collisions of their indices in the sample the underlying sites are independent, with repeats of the underlying sites permitted as in the original average.
Thus \(|\mathbb E Z^2-z^2|\le 2D_k^2/r_{k,e}\), and likewise \(|\mathbb E Z-z|\le D_k^2/r_{k,e}\).
Since the weights are in \([0,1]\), this gives \(\mathbb E|Z-z|^2\le4D_k^2/r_{k,e}\).
By a union bound there is a sample with every error at most \(\epsilon_k\).
It satisfies (5), using also the single-edge average for the deficit.
Conversely feasible tables at all \(k\) have a subsequence with convergent deficits for all letters and \(e_{j_*}\ge e\).
The realization gives failure under every coupling even for ordinary potentials with all the stated moment conclusions.
Necessity for weak means implies necessity in the other modes by bounded testing and the distributional Laplacian as in the general coefficient criterion.

## Current assessment

[Selected decision](#decision-compact-profiles-reviewed)

## Assessment history

### Decision compact-profiles-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:57 |
| status | open |
| reason | Two independent changes isolate a rectangular product. Its high trace moments suggest a reduction of all compact quadratic limits to bounded variance tables. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Compact limits](#statement) | All matrix quadratics including letters without squares, variance table construction, sharp realization and converse. |
| argument | [Two changes](#resampling) | Disjoint rectangular resampling in one or two letters and a count for the isolated product. |
| argument | [Power traces](#powers) | Incompatibility of band energy and overlapping retained energy. |
| argument | [Removing bands](#linear) | A single exchange for a linear term and truncation of every letter while preserving the output in singular probability. |
| argument | [Realization](#realization) | A changing sequence of finite profiles, exact entry variances and all stated modes. |
| argument | [Finite tests](#finite) | Sampling small tables with an explicit size at each tolerance. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent input laws, normalization and diagonal condition. |
| dependency | [paired tree moments](Yin_C_F0840_v1.md#uniform) | Definition of the tree moments. |
| dependency | [general coefficient criterion](Yin_C_F0538_v1.md#statement) | Earlier general hierarchy, modes and necessity implications. |
| dependency | [rank and norm comparison](Yin_C_F0825_v1.md#argument) | Erasure of the diagonal by rank and norm estimates. |
| dependency | [tree count and moment passage](Yin_C_F0840_v1.md#transfer) | Bounded truncation tree count and moment convergence. |
| dependency | [bounded sign proof](Yin_C_F0824_v1.md#argument) | Uniform sign estimates and walk count. |
| dependency | [variance filling operation](Yin_C_F0824_v1.md#realization) | Filling variance, coupling and moment comparison. |

### Decision compact-profiles-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:01 |
| status | proved |
| reason | Independent review verifies the two independent exchanges, high conditional moments and removal of every fixed band without a square hypothesis. The realization and explicit finite tests use compactly supported real spectral probabilities in both directions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Compact limits](#statement) | All matrix quadratics including letters without squares, variance table construction, sharp realization and converse. |
| argument | [Two changes](#resampling) | Disjoint rectangular resampling in one or two letters and a count for the isolated product. |
| argument | [Power traces](#powers) | Incompatibility of band energy and overlapping retained energy. |
| argument | [Removing bands](#linear) | A single exchange for a linear term and truncation of every letter while preserving the output in singular probability. |
| argument | [Realization](#realization) | A changing sequence of finite profiles, exact entry variances and all stated modes. |
| argument | [Finite tests](#finite) | Sampling small tables with an explicit size at each tolerance. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent input laws, normalization and diagonal condition. |
| dependency | [paired tree moments](Yin_C_F0840_v1.md#uniform) | Definition of the tree moments. |
| dependency | [general coefficient criterion](Yin_C_F0538_v1.md#statement) | Earlier general hierarchy, modes and necessity implications. |
| dependency | [rank and norm comparison](Yin_C_F0825_v1.md#argument) | Erasure of the diagonal by rank and norm estimates. |
| dependency | [tree count and moment passage](Yin_C_F0840_v1.md#transfer) | Bounded truncation tree count and moment convergence. |
| dependency | [bounded sign proof](Yin_C_F0824_v1.md#argument) | Uniform sign estimates and walk count. |
| dependency | [variance filling operation](Yin_C_F0824_v1.md#realization) | Filling variance, coupling and moment comparison. |
| review | [Independent review](../audits/reviews/Yin_R_F0847_v1.md#finding) | Independent review of the variance table reduction, mixed product isolation, truncation, varying-table realization and size bounds at each tolerance. |
