---
author: Yin
---

# Independent review of the growth envelopes for Wigner polynomials

## Finding

On 2026-12-26T09:44 UTC an isolated Codex reviewer for Yin checked the full statement and argument of the [growth candidate](../../claims/Yin_C_F0581_v1.md#decision-growth-candidate) dated 2026-12-26T09:31.
The reviewer had no part in development and received the fixed candidate, its specified mathematical inputs and the review instructions, without development discussions or earlier findings.

**Verdict.** The proof establishes all three rows for the stated classes, including sharpness for each fixed polynomial whose coefficient of some \(x_j^k\) has a nonzero eigenvalue.
Only the almost-sure row for triangular arrays assumes almost-sure weak convergence.
No mathematical gap or further condition for acceptance was found in this scope.
The event is for fixed \(P,B\) and a given coupling, simultaneously for all the indicated tests.
Failure of a guarantee requires just one admissible coupling.
The examples may depend on the failed condition, including the prescribed moment order.
This finding does not decide the weak premise for general arrays, classify the other individual polynomials or establish Task completion.

### Weak limits and powers

For each word of length at least two, place the negatives of its interior letters on the first superdiagonal of a unit upper triangular denominator.
Use the first letter with its coefficient in the first block of the left outer row and the negative last letter in the last block of the right outer column.
Taking direct sums and keeping the affine part in the drift and linear terms gives an everywhere exact Schur complement with bounded free inverse.
The fixed-law theorem therefore uses all sizes.
The triangular probability theorem applies because the average in (D-trunc) is \(O(n^{-1})\), and its exact event has probability one.
The free polynomial is bounded, so its Brown measure has compact support.

The mean singular and eigenvalue tail estimates in the power argument precede any use of almost-sure weak convergence.
In particular the expected normalized trace of the fourth power of the centered truncation stays bounded, and the discarded part has vanishing expected normalized squared Hilbert–Schmidt norm.
The rank and exterior power inequalities thus give vanishing mean tails of order \(2/k\) under the array hypotheses alone.
Bounded continuous cutoffs converge in every positive absolute moment by weak convergence in probability and boundedness.
For \(r\ge1\), Jensen bounds the \(r\)-th power of the discarded integral by the integral of the discarded absolute \(r\)-th power, controlled by those mean tails.
The case \(r=1\) also gives the mean measures, probability and all lower moments.
For the fixed-law pathwise bound the first-power input tails give degree exponent \(1/k\).
Smaller positive degrees only improve these estimates, and constant polynomials have identical empirical and limit measures.
The comparison with the characteristic exponent is valid, for example for a matrix with off-diagonal entries \(t,1\) and zero diagonal, whose characteristic polynomial is \(w^2-t\).

### Integral and transfer

The substitution contributes the factor \(k\), and the upper and lower dyadic sums differ by an index shift and a constant factor apart from one finite term.
Writing \(b_j=2^{-j}B(2^{k(j+1)})\), the majorant converges uniformly on compact intervals by summability of \(b_j2^{-j/2}\).
The term indexed by \(j\) dominates \(B(u^k)\) throughout \([2^j,2^{j+1}]\), and both bounds in (2) hold term by term.
At dyadic points the normalized values are the convolution of the zero-extended \(\ell^2\) sequence with \(2^{-|\cdot|/2}\in\ell^1\).
This proves (3) by monotonicity.
The two exponents after taking the square root are \(1/4,3/4\), so their scaled minimum is concave, and subadditivity follows from the value zero at the origin.
The logarithmic example reduces at infinity to integrating \(1/(t(\log t)^{2\lambda})\).

The expected number of entries in bin \(j\) is at most \(Cn2^{-2j}\), including the diagonals whose total expected square is bounded.
This yields both the summable discard bound and the single-index term of the capped fourth moment, since centering costs at most a factor sixteen there.
Independence within the size leaves only pairs in addition, bounded after normalization by \(O(n^{-2})\).
For \(a<1\) the sum of \(n^{-3}\min(n,a)^4\) is \(O(a^4)\), and for \(a\ge1\) splitting at \(a\) gives \(O(a^2)\).
The normalized sum of capped means vanishes by the large-entry second-moment estimate.
Thus the first Borel–Cantelli lemma suffices regardless of cross-size dependence.

The coordinate diagonal of \(HH^*\) is a doubly stochastic average of the squared singular values, giving the displayed direction of Jensen's inequality.
The small part contributes at most \(O(1/R)\) to the normalized \(A\)-tail beyond \(R\).
Pairing singular values uses \(A(u+v)\le 2^{3/2}A(\max(u,v))\), with the larger term above half the cutoff.
For integer degree bound \(k\), telescoping after rank-\((i-1)\) removal costs at most \(m(i-1)\sum_w |w|\) in rank over the words.
Groups of size \(m\max(1,\sum_w |w|)\) therefore cover all \(mn\) singular values, with \(s^{1/k}\le C^{1/k}t_i\) in each group.
The scaling bound (2) absorbs the fixed constant even for irregular \(B\).

For the positive logarithms, take exterior powers only up to the number of eigenvalue moduli above one and pad the lists with zeros.
The convex increasing function \((G-G(K))_+\) vanishes at zero and admits interpolation on the two lists by nonnegative sums of hinges, including the hinge at zero.
For \(y\ge1\), (2) bounds \(G(y)/A(e^{y/k})\) between \(e^{-3/(2k)}\) and \(2k\) when \(B\) is nonzero.
Above \(K'\) the hinge comparison thus controls the eigenvalue tail by a constant times the singular tail beyond \(e^K\).
Weak convergence controls the constant part of the envelope, including \(B=0\).
The same event works for every test.

### Sharpness

The scaled leading edge is a fixed two-site block plus zero even for defective \(D\).
The isolating circle has bounded resolvent uniformly in the size and both signs, and the word expansion bounds the perturbation by \(C_P(\delta+A^{-1})\).
This preserves a nonzero enclosed eigenvalue count without an eigenvector conditioning assumption.
The conditional norm estimate follows from a quadratic-form tail at \(u>0\) bounded by \(2\exp(-nu^2/(4K^2))\) and the stated net.
All spike mixtures are centered with unit second absolute moment.
Their pseudovariance is exactly the raw second moment contributed by real spikes, so every active color contributes at least \((1-1/n)/2\) to the phase distance for every choice of signs and phases.
Consequently the separated-block result applies to the polynomial realization in the examples.

In the divergent integral case continuity and monotonicity give \(\{A\ge1:F(A)\ge C_0n\}=[t_n,\infty)\), including plateaus.
Tonelli gives the claimed sum, with inner sum comparable to \(F(A)^2\) at infinity.
Each exceptional half-interval in the replacement by \(a_n\) contributes at least a constant times \(\sqrt n\), so overlap cannot prevent divergence.
Since \(n/a_n^2\le n^{-1/2}\), the raw spike variance is exactly \(\eta_n\to0\), ensuring (L-off) with the bounded remainder.
The good one-spike probabilities have divergent sum by the block choice of \(\eta_n\).
Independence across sizes gives infinitely many radial averages above the target by more than one.

For each fixed-law construction all labels belong to one distribution used at every size.
The three choices give \(p_i\le n_i^{-2}\) and variance costs at most \(2^{-2i-8},2^{-i-5},2^{-i-5}\), respectively.
Hence \(q_i=\sum_{\ell\ge i}p_\ell=O(n_i^{-2})\) and the four-phase remainder can restore variance one.
Finite variance implies (L-off).
With \(M=n(n-1)/2\) edges and \(n_i\le n\le2n_i\), the exact event probability is
\[
        M p_i(1-q_i)^{M-1}\ge c_1 n_i^2p_i .
\]
Conditional on this event and the position, the other edges in the marked color remain independent with a symmetric truncated law.
Their raw bound is at most \(A_i/i\), so the conditional norm estimate retains a uniform fraction of this probability even when \(p_i\) is very small.
The normalized spike is at least \(A_i/\sqrt2\).

Constant rescaling of the argument preserves each unbounded ratio at infinity, allowing the recursive size and amplitude constraints even on sparse scales.
In the first case each disjoint size interval contributes a positive constant to the sum of probabilities, and the radial average there is at least \(2C_0/m\) on the good events.
In the second case the events have uniformly positive probability and the lower bound grows at least as \(i/(2m)\), sufficient for every stated failure even allowing infinite means.
In the last case the imposed ratio bound and \(A_i^2\ge n_i\) give \((F_0(A_i)/n_i)^r\ge i2^{i+5}\).
Subtracting the finite Brown integral thus costs at most a factor two eventually in the lower bound for the absolute error.
At \(n_i\) its \(r\)-th moment is at least a positive constant times
\[
       n_i^2 p_i (F_0(A_i)/n_i)^r
       =2^{-i-5} n_i^{1-r}F_0(A_i)^r/A_i^2\ge i .
\]
Subsequence divergence suffices.

**Source scope.** The cited fixed project results supply the substantive inputs at the interfaces checked below.
I found no missing substantive source for the local argument.
This review uses the established weak-limit theorems without re-auditing their full upstream proofs or making a priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0581_v1.md#statement) | All models, classes, modes, coupling quantifiers, degree qualifications, examples and power deductions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0581_v1.md#argument) | Whole proof including the dyadic integral, majorant and all subsequent sections. |
| [Finding](#finding) | [Entries](../../claims/Yin_C_F0581_v1.md#entries) | Capping, summability and input singular tails. |
| [Finding](#finding) | [Eigenvalues](../../claims/Yin_C_F0581_v1.md#eigenvalues) | Degree transfer, convex logarithmic comparison and simultaneous tests. |
| [Finding](#finding) | [Edge](../../claims/Yin_C_F0581_v1.md#edge) | Spectral detection, norm bound and separation. |
| [Finding](#finding) | [Triangular examples](../../claims/Yin_C_F0581_v1.md#triangular) | Divergence, variance and infinite occurrence. |
| [Finding](#finding) | [Fixed examples](../../claims/Yin_C_F0581_v1.md#fixed) | All three fixed laws, recursive constraints, event probabilities and lower bounds. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0394_v3.md#statement) | Exact polynomial realization and all-size weak convergence. |
| [Finding](#finding) | [Fixed input definition](../../claims/Yin_C_F0385_v17.md#statement) | Raw laws, normalization and independence. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, (L-off), diagonal bounds and coupling. |
| [Finding](#finding) | [Probability theorem](../../claims/Yin_C_F0418_v6.md#statement) | Exact event of probability one and weak convergence in probability. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Polynomial test classes and mean measures only. |
| [Finding](#finding) | [Characteristic exponent](../../claims/Yin_C_F0467_v1.md#statement) | Comparison for a polynomial of one affine form. |
| [Finding](#finding) | [Power estimates](../../claims/Yin_C_F0393_v1.md#statement) | Endpoint powers and modes used here. |
| [Finding](#finding) | [Entry decomposition](../../claims/Yin_C_F0393_v1.md#paths) | Bounded part and fixed-law pathwise bound. |
| [Finding](#finding) | [Mean tails](../../claims/Yin_C_F0393_v1.md#mean) | Second-power input tails independent of the weak premise. |
| [Finding](#finding) | [Rank truncation](../../claims/Yin_C_F0393_v1.md#proof) | Rank grouping and exterior powers for polynomial outputs. |
| [Finding](#finding) | [Separated blocks](../../claims/Yin_C_F0571_v1.md#assembly) | Almost-sure weak limit in the examples. |
| [Finding](#finding) | [Phase distance](../../claims/Yin_C_F0561_v1.md#statement) | Uniform lower bound over signs and phases. |
