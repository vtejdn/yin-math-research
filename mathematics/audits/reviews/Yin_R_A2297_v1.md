---
author: Yin
---

# Independent review of logarithmic moments for individual restrictions of a free pair

## Finding

At 2026-12-29T12:43 UTC an isolated Codex reviewer for Yin checked the full [statement](../../claims/Yin_C_A2329_v1.md#statement) and [argument](../../claims/Yin_C_A2329_v1.md#argument) through the initial decision, Git blob `289d4d75682a4c8b8ec1d912ccfdedde1f058ee5`.
The reviewer had no part in developing the proof and received the proposal and its designated inputs without proposer discussions, defenses or prior review findings.
The proof establishes (1) and (2), including the complementary pair and uniformity for a trial that may change at each threshold.
The examples use measurable coefficients and do not decide either integral group-ring question in the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract).

**Ranks and products.**
The radial change of variables preserves absolute continuity, also after deleting coordinates.
A matching term determines its variable entries and then all remaining diagonal edges uniquely.
Thus no cancellation destroys the matching rank almost surely.
The nested row sets give the prefix recursion by taking the lesser of the current capacity and the preceding rank plus one.
At a doubled site the cut before the diagonal costs at least the cut after it, and vacant sites give valid upper bounds, proving (3).
In a rank gain all minimizing sites force their diagonals.
After deleting them, the endpoint counts are at least \(r-p\), and the new strict cuts \(s_j-p+\mathbf1_L(j)\) attain \(r-p\) on \(L\).
Extension by the forced edges gives the reverse bound for the perturbed remainder.
Expansion of every maximal minor therefore gives the same absolute factor \(t^p\), and summing squares yields (4), including \(r=p\).

**Minimum visits.**
The walk after subtracting its first value has increments equal to fixed offsets minus the new independent counts \(m_j\).
For a fixed prefix ending at a mark, all earlier marks and previously successful transitions are determined by the prefix and its terminal level once the suffix stays above or at that level.
Call a transition successful when there is another mark and some count among the first \(d\) subsequent steps equals 2.
Among those equally likely suffixes, changing the first such 2 to 1 takes a successful transition into the disjoint set with no later mark and has at most \(d\) preimages.
This proves the conditional bound \(d/(d+1)\) without conditioning on a rank gain.
At least \(k^6\) visits require at least \(k^4-1\) transitions, all successful unless a run of \(d\) ones occurs.
The unconditional run bound and iteration give (5), which therefore also controls the joint event of rank gain and large \(p\).

**Conditioning.**
The two shears remove the range of the left child and the orthogonal complement of the right kernel from the cross block, leaving three maps with orthogonal initial and final supports.
The shear norm bounds give (6), also when a support is empty.
Given the bits and children, the compression of the unscaled independent Gaussian rectangle has standard Gaussian entries in real orthonormal coordinates.
The column distance bound contributes at most \(C a_0^{3/2}e^{-y/2}\) per nonempty compression.
The first moment of the full normalizing denominator contributes \(Cn e^{-y/2}\) separately, so summing over the three trees gives (7).
On \(Y\le k^2\) each unperturbed induction step loses at most \((1+\eta)^2\) from a minimum at least \(\eta^{3l+1}\).
Since \(t<g\) eventually, perturbation preserves the stated lower bound \(g\) for the old ranks.
Deletion interlacing cancels \(\max(0,r-1-2p)\) factors in (4).
Of the singular values left in the quotient, at most \(p+1\) occur in the numerator and each is at least \(g\), while at most \(2p\) occur in the denominator and each is at most two.
Thus the exceptional logarithm is at most \(ph+O((p+1)k^3)\), as required outside the two exceptional events.
Without truncating \(Y\), iteration from the leaf bound \(h\) gives \(C3^k(h+k^3+Y)\), so for \(v\ge e^{C_0k}\) a cost at least \(v\) implies \(Y>\sqrt v\) for large absolute \(C_0\).

**Realization and thresholds.**
The semidirect product description, reduced words and ergodic matchings in C2104 apply to the stated embeddings.
The two sets of matrix units give trace weight \(1/(3N)\) and leave a nonatomic second coordinate independent of each base selection.
The \(N-1\) nonzero shift columns and the first diagonal column at site \(N\) give a minor of absolute determinant \(t\).
Together with \(\|X\|\le2\), this bounds the row normalization at fixed \(N,k\) and gives the lower bound \(I/2\) for its multiplier.
The selected shift gives all but at most one required dimension, and the column at the end of the first run restores it with singular value at least \(t/4\) after normalization.
This exceeds \(e^{-h-3}\).
The commuting second projection contributes \(2\tau W/3\), giving the desired deficit by monotonicity of \(\psi\).
The normalized corner has free projection Grams over its unital base, so the general kernel limit in C1613 gives zero kernel on each part.

Clearing the shift rows costs at most three and preserves rank, so the remaining positive count uses the threshold \(6e^{-v}\).
For each fixed first coordinate the remaining row and column selections are deterministic.
Linearity of integration suffices even for repeated copies of one random block, with at most \(1/(3n)\) normalized mass from the single exception per block.
This gives (8) without a factor depending on the path length.
In its first range the weighted tail is \(O(e^{-c v^{1/6}})\).
In the middle range \(k\ge(\log v)/C_2\), and wherever the exceptional term occurs one also has \(k\ge c(\log v)^2\).
These bounds and the last range imply (2) with absolute constants.
Both the layer integral and its endpoint \(v^p b_{RW}(e^{-v})\) tend uniformly to zero on tails for each \(p>0\).

**Logarithmic loss and complements.**
The trial \(Q\) is boundedly invertible on each part, where the left inequality of C1616 (1) applies before the regularizer decreases to zero.
Injectivity and the bounded positive logarithm justify that limit even at infinite loss.
In the determinant ratio the denominator is at least \(t^2\) and the numerator at most \(\prod_j6e^{2a_j-2h}\) by the row bounds.
After adding the second contribution the \(2a_j\) terms cancel against \(\ell(Q)\), leaving \(2\mathcal P(Z)\le-2(1-1/N)h/3+O(1)\).
The reducing parts have summable weights proportional to \(1/h\), so their negative integrals diverge in sum while their positive integrals remain bounded.
The rank identity in C2104 (6) at \(q\) and zero transfers the positive tails and the complementary trials transfer the deficits.
The sign of \(P_1-P_2\) reverses \(P_1+P_2-I\) on the interior spectrum.
The trace sum forces equal masses at the endpoints of the latter operator, giving identical stack laws.

**Source scope.**
The three fixed inputs below supply the claimed interfaces at their stated scopes.
I found no missing substantive source input in the new argument.
This review uses the established kernel and logarithmic comparisons and does not re-audit their upstream proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2329_v1.md#statement) | Fixed group, all positive nonincreasing deficit bounds, both stacks and all moving-trial moments in (1)–(2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2329_v1.md#argument) | Whole proof, including matching ranks, products of minors, conditional counts, singular estimates, realization, loss and summation. |
| [Finding](#finding) | [C2104](../../claims/Yin_C_A2104_v1.md#decision-reviewed-diffuse-restrictions) | Group structure, torus matchings, corner trace, freeness, complementary trials and symmetry of the two laws. |
| [Finding](#finding) | [C1613](../../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Kernel limit in (1) for the free projection Grams over each normalized diffuse corner. |
| [Finding](#finding) | [C1616](../../claims/Yin_C_A1616_v1.md#decision-reviewed-fixed-integrals) | Left inequality of (1) for the bounded invertible trial on each part and passage to the injective limit. |
