---
author: Yin
---

# Independent review of determinant loss on a short interval of character ratios

## Finding

At 2026-12-15T19:23 UTC I independently reviewed for Yin the [C672 v1 candidate](../../claims/Yin_C_A0672_v1.md#decision-initial) dated 2026-12-15T19:13 UTC, unfiltered Git blob `22840d4ac3fd78c5cb2879f7099c5dc5dd431994`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input and scope without drafts, development discussion, author defenses or prior verdicts.
I formed and reported my initial conclusions from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the necessary arguments and the cited sources before consulting earlier independent findings.
I then checked the relevant bindings and reused the unchanged inputs specified below.

The [argument](../../claims/Yin_C_A0672_v1.md#argument) establishes the whole [statement](../../claims/Yin_C_A0672_v1.md#statement), including the two comparisons in (4), the exact value (3) and the conditional transfer to an injective integral Gram matrix.
The constants \(c,C\) are fixed throughout the sequence.
The existence of a single expression for the required \(F\) remains open, and the conclusion allows torsion.
This finding addresses neither Task completion nor the existence of torsion-free examples.

### The two bounds and the common shift

The rows \(1-P_i\) satisfy [C7 v13 (4)](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) over any subgroup, with the joint kernel \(P_1\wedge P_2\).
I checked the use of [R20 v13](Yin_R_A0020_v13.md#whole-finding), including the [BBL21 hypothesis](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface).
The spectral cuts in C7 supply the bounded inverse required there even when the expected kernel has no gap on its support.
The meet lies under \(W\) by faithfulness, so the two restricted kernels \(P_i\wedge W\) still have the original meet.
Their traces sum to \(\tau W+\tau(P_1\wedge P_2)\) by the row ranks.
The projection dimension formula therefore makes their join all of \(W\), also for \(W=0\).

Permuting the copies fixes the edge algebra and preserves its conditional expectation, giving the same \(S\) under both joins of length \(2M\).
The second application to those joins gives \(R\le U\le J_{4M}\).
The closure of the image of a join under \(1-Q\) is the closed span of the individual images, so the off-\(Q\) rank is subadditive even for a noncommuting \(Q\).
This gives both upper bounds.
For the smaller copies \(F\wedge Q\), nested pairs give \(e_m\le e_M\).
Iterating \(r_{2m}=2r_m-e_m\) along the powers of two yields \(M\theta-(M-1)e_M\le r_M\le\tau Q\).
The meet of the two smaller length-\(M\) joins lies under \(S\wedge Q\), giving the lower bound.

There are \(k\) allowed characters at each of the \(p-1\) nontrivial values of \(z\), with weight \(p^{-2}\) each.
With \(Mc\ge4\), (4) gives the claimed lower mass even using \(\tau Q\le k/p\).
The endpoint \(c=1\) is impossible in (1) because \(\tau Q<k/p\).
The lower sum of \(2akp\) forces at least \(ap\) indices with mass at least \(ak\) in the interval, and at most \(Kp/B\le ap/2\) indices violate the upper bound.
For each remaining index the \(2k-1\) shifts count each ordered pair in \(E^2\) once.
The bound by \(k\) and mean at least \(2bk\) give success probability at least \(b\).
The translated intersections inside \(I+jk\) are disjoint by \(lk\le p\), providing at least \(lbk\ge Bk\) rows.
A cyclic run of \(2k-1\) residues meets at most five partition pieces even across the short final piece.
The expected count of light points is thus at most \(5e_0Bk\), giving failure probability at most \(b/4\) by the choice of \(d_0\).
The \(l\) translates leave at most \(ld_0k=ak/16\) exceptions and use at most \(J\) intervals.
Averaging the simultaneous successes gives one \(h\) and at least \(abp/4\) indices before \(r\) is chosen.

### The Fourier blocks and the omitted kernel

The unipotent matrices distinguish the \(p^3\) normal forms and give both injective edge maps.
The summand for \(t\ne0\) has at most \(p^2\) spanning monomials.
The diagonal generator has distinct entries and the shift by \(r\) is transitive, so they generate all matrix units.
The central trace \(1/p\) therefore gives weight \(p^{-2}\) per rank.
The shift acts on the vector with entries \(p^{-1/2}\omega^{-tji/r}\) by \(\omega^{tj}\), giving the positive sign in (9) after taking adjoints.
Conjugating \(y\) to \(yz^{-j}\) translates its spectral index sets by \(+j\).
These calculations also apply at \(p=2\) for the full interval formula.

For \(Q_yQ_x\) the positive singular values in each such block are precisely those of the square interval minor.
The Vandermonde product is nonzero for \(k<p\).
For a fixed pair of columns the exponent runs through every nonzero residue as \(t\) varies, so its factors contribute \(\log p\) in total by evaluating \((u^p-1)/(u-1)\) at \(1\).
Thus the loss is \(p^{-2}((p-1)k/2-\binom{k}{2})\log p\), including the empty product for \(k=1\).
The trivial central summand contributes nothing.

For (7) and \(t\in\mathcal G\), the rows \(V_t\) are at least as numerous as the columns \(U_t\), and multiplying distinct row indices by \(t/r\ne0\) preserves distinctness.
Every square submatrix on all these columns is invertible, including after normalization.
Right cosets replicate the same injectivity in the overgroup.
If \(Tv=0\), then \(Xv\) belongs to the range of \(U_x\) and is killed by \(Y_-\).
These two bounds preserve the central summands, so the good components of \(Xv\) vanish.
As \(P_t\le X\), this implies \(P_tv=P_tXv=0\).
This argument establishes orthogonality to the whole kernel without decomposing \(X\) or \(Y\).

### The simultaneous singular value estimate

The bounds on the reduced fractions give \(M_1N_1<p\), so equal residues imply equal integer cross products and hence identical pairs.
On each interval piece and column residue the truncated degrees separate into row and column factors, including the phase from the initial row.
Since \(nv/p\le\varepsilon\), \(q\le k/m\) and \(L_0\ge\alpha k/(2m)\), the binomial tail is at most \(\exp(-4k/m)\) before normalization.
Including the exceptional rows exactly gives an approximation of rank at most \(ak/64+ak/16\).
Normalization and the \(p\)-row bound give squared Hilbert–Schmidt error at most \(k\exp(-8k/m)\).
At threshold \(\exp(-k/m)\) the additional dimension cost is at most \(k\exp(-6k/m)\le ak/16\), since \(k/m\ge128J/a\).
This leaves at least \(ak/2\) dimensions on the indicated columns.

Their projections are in the full matrix summands and lie below \(P_t\).
On any sum selected by a threshold \(u\), \(X\) acts identically and \(Y_+\) bounds the norm of \(Y\) by projection order.
Orthogonality of the output blocks for \(Y_+\) gives the simultaneous estimate even when the corresponding outputs for \(Y\) mix.
Within the support of \(|T|\), the sum has trivial intersection with the spectral space above \(u\), where the strict reverse norm inequality holds.
The dimension comparison thus counts only \((0,u]\), including an atom at \(u\).
Integrating the counts against \(du/u\) gives \(k/m\) per selected singular direction with the weight \(p^{-2}\), proving (11).

The union bound over divisors loses at most \(3jN_1/4\) pairs in each initial rectangle.
Summation by parts therefore gives at least \(N_1H_{M_1}/4\) for the reciprocal sum, where \(H_s=\sum_{j=1}^s1/j\).
Each good \(t\) sees the same uniform distribution of \(t/r\), without needing independence across \(t\).
Using \(H_{M_1}\ge(\log k)/2\) for large \(k\) and \(N_1\ge\varepsilon p/(2k)\), the average in (11) is at least
\[
  \frac{ak^2}{2p^2}\frac{abp}{4(p-1)}
                 \frac{\varepsilon p}{16k}\log k .
\]
This permits \(\gamma=a^2b\varepsilon/128\).
All lower bounds on \(k\) and upper bounds on \(k/p\) can be met using only \(c,C\).

### The fixed expression and the single group

The numbers of copies, amalgamations and translations are bounded in terms of \(c,C\).
The powers in the conjugations can vary as single labels, and (7) uses none of the spectral cuts in the proof.
The support of a positive sum of projections is their join, and taking complements gives the meet.
Multiplication by the relative inverse realizes the support even for nonclosed range.
The sequence hypotheses force \(k\to\infty\), and the correction \((k/p)\log(k/p)\) tends to zero, so (2) diverges.

I checked the [C516 graph](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) with [R459](Yin_R_A0459_v1.md#finding) and the [C649 application](../../claims/Yin_C_A0649_v1.md#the-two-amalgamations-and-one-integral-matrix) with [R600](Yin_R_A0600_v1.md#finding).
By the [relative inverse identities](../literature/JZ19/Yin_U001.md#regular-closure-definitions), the graph equations put the solution on the initial support and prescribe its image as the projection of the input onto the range support.
The syntax fixes the system and clearing its denominators preserves its kernel before the output selector is added.
Restriction to the system kernel retains the whole stacked kernel, so the comparison at \(u/\sqrt{1+u^2}\le u\) survives subtraction of the zero masses.
Zero padding preserves the positive spectral law in the sum trace, and the fixed size and coefficient sum bound the positive logarithmic part uniformly.
The earlier small leakage hypothesis of C649 is unnecessary for this transfer.

I checked [C448 (7)](../../claims/Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) with [R390](Yin_R_A0390_v1.md#injective-determinants) and the [unrestricted C461 construction](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) with [R403](Yin_R_A0403_v1.md#uniform-nullities).
The [pair embeddings](../../claims/Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) use free lists and retractions regardless of torsion.
The order-two average supplies fair bits, and summing the possible origin positions counts each full interval trace with weight \(2^{-j-2}\).
The fixed threshold scale costs only a finite constant since the weights sum to \(1/2\).
Thus the subsequence with losses at least \(4^j\) gives one infinite loss even for singular matrices.
For that matrix, or one already of infinite loss, let \(N\) be its input size and \(d\) its nullity.
For \(N-d>0\), the [interval formula of C248 v2](../../claims/Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions) with kernel probability \(\delta=2^{-s}\) realizes a supplement of nullity \(N-d\) by sums of blocks with nullities in \([4\delta,5\delta]\).
Indeed, for \(q=(N-d)/(5\delta)\ge4\) one has \(q\le\lceil q\rceil\le5q/4\), so \(\lceil q\rceil\) blocks suffice.
The identity realizes nullity zero.
The [free rows](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) remove exactly \(N\) kernel dimensions and cost at most \(N\) dimensions on the enlarged low spectral space.
The resulting injective Gram matrix retains at least the original positive counts up to \(u\le1\) since \(u^2\le u\).
Restriction to each finitely generated marked subgroup preserves spectral measures by right cosets, and the interval and supplement constructions preserve finite generation.
No algorithmic selection or nullity jump assumption is needed.

### Sources and limits

I found the substantive proof inputs supported at the scopes used.
I checked [Robinson, second edition, 6.4.1–2, pp. 186–187](../../literature/pdf/Rob96.pdf#page=203) for the normal form and embedded factors under the indicated subgroup injections and accept these statements without a new audit of the proof.
I verified [Tao, arXiv v6, Lemmas 1.2–1.3, pp. 3–4](../../literature/pdf/Tao05--arxiv-v6.pdf#page=3) for prime order, including the differentiation and Vandermonde calculation.
With the order of factors in (2) there, the displayed factorial multiple of \(P(1,\ldots,1)\) on p. 4 requires the sign \((-1)^{\binom n2}\), since each surviving factor is differentiated in its larger index.
This unit does not change nonvanishing modulo \(p\).

[Ershov and Jaikin-Zapirain, arXiv v2, §4.1, p. 15](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=15) give the diagonal and shift model of the finite Heisenberg representation computed directly here.
Taking the \(r\)-th power of their first generator and relabeling \(i=rj\) gives the convention here, with the fixed index \(0\) modulo \(p\) as noted in [R600](Yin_R_A0600_v1.md#sources-and-limits).
I reused [R390](Yin_R_A0390_v1.md#sources-and-limits) for the attribution of the group spectral dimension comparison to Lück.
[Barnett, arXiv v3, §4, pp. 17–18](../../literature/pdf/Bar20--arxiv-v3.pdf#page=17) uses a Bessel–Chebyshev approximation for contiguous submatrices.
The grids after (4.2) there need indices starting at zero to stay within the stated intervals, a shift changing only diagonal phases.
No estimate from that paper enters (11).
I did not audit the complete external works or reopen the analytic foundations of the reused findings.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0672_v1.md#decision-initial) | Fixed input, selected dependencies and comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0672_v1.md#statement) | All quantifiers, (1)–(4), bounded expression size, conditional integral template and individual divergence allowing torsion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0672_v1.md#argument) | Whole proof through (11), including arbitrary subgroup bounds, shift selection, kernel exclusion, frequency average and both transfer steps. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero and the scope of the conditional implication only. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) on the support of the expected meet for arbitrary vertex projections. |
| [Finding](#finding) | [Robinson](../../literature/pdf/Rob96.pdf#page=203) | Normal forms and vertex injections in successive amalgams. |
| [Finding](#finding) | [Tao](../../literature/pdf/Tao05--arxiv-v6.pdf#page=3) | Prime Fourier minors, distinct scaled indices and the Vandermonde determinant. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One graph, rational clearing, selector and punctured comparison. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Interval weights and the fixed scale cost in (7) using C461. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Unrestricted embeddings, order-two projection, exact supplement and injective Gram matrix. |
| [Finding](#finding) | [C649](../../claims/Yin_C_A0649_v1.md#the-two-amalgamations-and-one-integral-matrix) | Prior detector and transfer for singular inputs. |
| [Finding](#finding) | [Barnett](../../literature/pdf/Bar20--arxiv-v3.pdf#page=17) | Comparison only with approximation on contiguous Fourier submatrices. |
| [Finding](#finding) | [Finite Heisenberg model](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=15) | Attribution and reindexing of the directly verified diagonal and shift representation. |
