---
author: Yin
---

# Independent review of complex critical upper entries at prescribed free-resolvent points

<a id="complex-radii-whole-proof"></a>
## Finding on the genuine complex input and every dyadic size

Review performed on 2026-12-01T21:50 UTC for Yin.
The reviewer had developed the earlier fixed-cutoff covariance application in C0376v14, which was independently reviewed in R0382v14.
The reviewer did not develop the present shrinking normalized cutoff, summable true spectral-edge argument, complete flag erasure or conditional line-radius restoration.
The inspection used the fixed v9, its necessary fixed predecessors and the original source statement; no working draft or developer explanations were used.
For every tested fixed point the original normalized ordinary determinant has the stated all-size probability limit, whole-dyadic almost-sure limit and full almost-sure limsup under each coupling.
The exact spectral test and exterior algebraic container retain their v8 scopes.
A bounded centered complex upper input may have arbitrary reflected covariance, and an unbounded input needs both the stated cubic magnitude tail and the uniform conditional signed-radius small-ball estimate on its genuine unoriented line.

### A triangular complex core with a summable physical spectral gap

I checked [Brailovskaya and van Handel, Theorem 3.29, p. 29](../../literature/pdf/BvH24--author-20240625.pdf#page=29) against its use here.
The source is accepted at this theorem and the previously checked size and covariance definitions; this review does not audit its entire proof.
Use one independent centered Hermitian summand per unordered edge of each independent color, including both reflections in that same summand.
For the conditional-small core bounded at \(T_0=\sqrt N/\log^3(N+3)\) the summand norm is deterministically \(O(\log^{-3}N)\), and a bounded color has the better \(O(N^{-1/2})\) bound.
Thus \(\bar R=(\mathbb E\max_i\|Z_i\|^2)^{1/2}\to0\) and \((\log N)^2\max_i\|Z_i\|\to0\) almost surely for these arrays.
The mean is zero, the mean square is the scalar \((1-1/N)\) times the centered truncated squared-modulus variance tending to one.
The vectorized covariance is a direct sum of reflected \(2\)-by-\(2\) blocks whose positive traces are \(O(1/N)\), so \(v(H)=O(N^{-1/2})\) and \((\log N)^{3/2}v(H)\to0\).
Dependence of real and imaginary parts on a given edge changes none of these bounds.
The matrix dimension equals the array index as the source requires.

On the product coupling independent over sizes, the theorem gives almost-sure joint scalar polynomial traces and norms.
A countable dense family of scalar star-polynomials and eventual generator norm bounds embed the generated free \(C^*\) algebra isometrically by evaluation in the bounded sequence algebra modulo norm-null sequences.
This unital star embedding is completely isometric.
For any subsequence on this same scalar convergence event the quotient argument applies again.
The quotient norm of each bounded matrix sequence is its limsup, hence a discrepant convergent subsequence of matrix norms is impossible.
This gives simultaneous fixed matrix-polynomial norm convergence on the required event.
Choose \(b\) above the limiting squared norm and evaluate \(I-(P-z)^*(P-z)/b\).
For a free resolvent point its limiting norm is strictly below one, giving a fixed true lower singular floor and uniform upper bound eventually almost surely on that product coupling.
Failures of a slightly weakened fixed floor are independent between sizes there; the converse Borel--Cantelli implication makes their one-dimensional marginal probabilities summable.
The same reasoning applies to the norm ceilings.
These marginal estimates transfer to arbitrary cross-size couplings without transferring any assumed size independence to the original task.

For unbounded colors the intermediate graph between \(T_0\) and \(K\sqrt N\) has maximal degree at most two outside \(O_K(N^{-1/2}\log^{27}(N+3))\), since the count of triples of incident such edges has that order.
Its operator norm is then at most \(2K\) by its absolute row sums.
The true complex truncated mean has modulus \(O(T_0^{-2})\) by the integrated cubic tail, so even the oriented deterministic matrix has norm at most \(C\sqrt N T_0^{-2}=o(1)\).
The original real diagonal has finite second moment and its maximal normalized magnitude tends to zero with dyadically summable failure at each fixed tolerance.
Taking \(K>0\) sufficiently small relative to the already fixed free gap and the norm-Lipschitz bound for the fixed polynomial gives the guarded true conditional-small product and affine inverses.
The free limiting matrices themselves do not depend on this fixed positive \(K\).

### Fixed coherent geometry before erasure

For the growing polynomial degree \(O(1+\log\log N)\) used at logarithmic inverse tolerance, center the additional upper truncation at \(N^{1/8}\) and put the diagonal to zero.
The upper raw missing second moment is \(O(N^{-1/8})\), the additional mean has modulus \(O(N^{-1/4})\), and the normalized squared Hilbert--Schmidt diagonal removal costs \(O(1/N)\).
These more strongly bounded centered colors also meet the same strong-convergence conditions and summable fixed-norm guards.
On such guards word telescoping at size \(d\) costs \(dC^d=N^{o(1)}\); the diagonal-site comparison in mean square at a uniform sampled vertex retains a fixed power.
For growing bounded words, every color singleton still vanishes, and absolute moments of any orientation obey the same upper estimates.
In each leading closed tree the other traversal is conjugated and contributes its centered absolute variance.
In a two-walk variance the surviving shared-edge graphs lose the same positive counting exponent as in v6; conjugating the second walk causes no new leading graph.
These facts justify the retained polynomial site-error probabilities at any fixed log-power accuracy, separately from the already summable global failures.

Geometric suppression and the two-site feature tests are made at the complete conditional-small background independently of the flag graph.
The expected count of true flags is \(O_K(\sqrt N)\), and at one such flag the independent conditional-small alternative exceeds raw \(N^{1/4}\) with probability \(O(N^{-3/4})\).
The resulting full exception costs \(O_K(N^{-1/4})\).
Erasing all alternatives at flagged sites therefore changes the physical inputs by \(O_K(N^{-1/4})\) on the combined bounded-degree guards, using both Hermitian orientations and the fixed number of colors.
The same order bounds the affine-inverse difference by the resolvent identity and the starting floor.
The normalized log change tends to zero on the fixed compact singular interval.
Contractivity of principal compression transfers that operator perturbation to any matching chosen at the independent base, even though the erased reference is no longer independent of the graph.
Erasing every flagged alternative, including later suppressed ones, supplies a true zero anchor in the line of any subsequent draw.

### Real amplitudes on the true reflected complex edge

On a physical pair the orientation factor \(D_\phi\) is the selfadjoint unitary with off-diagonal entries \(e^{i\phi},e^{-i\phi}\).
It is unitarily equivalent to \(\operatorname{diag}(1,-1)\) on that pair and commutes tensorially with the homogeneous vacuum factor \(M\otimes I_2\).
Consequently the ideal ratio at signed radius \(t\) is \(p_{j,z}(t)p_{j,z}(-t)\) for every genuine conditional angle, independently of any symmetry of the signed amplitudes.
At the prescribed nonresonant point this polynomial has a fixed positive real-axis modulus lower bound and yields the \(2m\)-dimensional physical-block singular floor \(c(1+\log N)^{-(2m-1)}\) under the temporary amplitude cap.
The errors \(\log N\cdot O(N^{-1/32}+N^{-1/4})\) and \(O(\log^{-(2m+1)}N)\) preserve the floor.
The ordinary normalized downward cost of the combined matching is \(O_K(\log\log N/\sqrt N)\).

For suppressed pairs defer the angle and signed radius and use their full conditional tail above \(K\sqrt N\), revealing the angle just before the radius.
Retained far pairs are later tested above \(\sqrt N\log(N+3)\), where the same conditional hypothesis applies at that threshold.
The current edge is zero before either test, and the degree at most \(2m\) actual ratio in its signed real coordinate has constant one whenever no previous failure occurred.
A modulus below \(N^{-4m}\) forces one of at most \(2m\) complex roots into the stated relative-disk test at width \(N^{-2}\).
Conditioning on the actual angle, previous values and the allowed magnitude category fixes those roots before the current original radius is sampled.
The assumption on regular conditional probabilities may exclude a null set of angles at a given threshold; the sequence uses only countably many thresholds.
No independence of angle and signed radius is assumed by the conditional estimate.
The expected suppressed and far counts give aggregate first-failure \(O(N^{-c'})+O(\log^{-4}N)\) besides the already charged global events, summable at \(N=2^j\).
No future successful determinant path or genuine unbounded magnitude guard is used to condition these probabilities.
The moderate aggregate log losses vanish after physical normalization, and the regularized upper bound for the original pencil yields the three statistical conclusions at each fixed tested point.
The spectral and algebraic conclusions refer to the unchanged free semicircular model and the real one-color pulse detector; as in v8 the algebraic container is proved on the exterior free resolvent component.

## Review relationships

| Review | Relationship |
| --- | --- |
| [True complex radii](#complex-radii-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [True complex radii](#complex-radii-whole-proof) | [Exact v9 claim](../../claims/Yin_C_F0380_v9.md#statement) | Bounded original complex laws and critical signed radii given their line, prescribed free-resolvent tests and genuine cross-size probability modes. |
| [True complex radii](#complex-radii-whole-proof) | [Triangular core and spectral edge](../../claims/Yin_C_F0380_v9.md#argument) | Whole complex edge summands, all logarithmic source hypotheses, complete isometry, product-coupling summability, mean and intermediate strips. |
| [True complex radii](#complex-radii-whole-proof) | [Site geometry and every flag set to zero](../../claims/Yin_C_F0380_v9.md#sites) | Opposite orientations in word bounds, original finite diagonal cost and contractive transfer from the independent base. |
| [True complex radii](#complex-radii-whole-proof) | [Actual signed radius return](../../claims/Yin_C_F0380_v9.md#radii) | Hermitian phase exchange, angle-independent ideal tests and correctly anchored conditional original restoration at both thresholds. |
| [True complex radii](#complex-radii-whole-proof) | [Earlier independent whole-entry source check](Yin_R_F0382_v14.md#two-plane-commutator) | Previously independently verified fixed-amplitude covariance convention and source hypothesis interpretation. |
| [True complex radii](#complex-radii-whole-proof) | [Growing site moments](../../claims/Yin_C_F0380_v6.md#moments) | Polynomial rooted-word precision at low logarithmic degree, true positive diagonal tails and the retained marginal exponent. |
| [True complex radii](#complex-radii-whole-proof) | [Two-stage whole-dyadic return](../../claims/Yin_C_F0380_v6.md#return) | Fixed channels, moderate cap, count-weighted far costs and within-size stopped comparison. |
| [True complex radii](#complex-radii-whole-proof) | [Spectral test and exterior curve](../../claims/Yin_C_F0380_v8.md#exterior) | Exact free test and domain of the algebraic exceptional curve. |
