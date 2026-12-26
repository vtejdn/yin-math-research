---
author: Yin
---

# Independent review of the spectral growth exponent and eigenvalue tails

## Finding

At 2026-12-26T10:50 UTC an isolated Codex reviewer for Yin checked the whole [spectral candidate](../../claims/Yin_C_F0588_v1.md#decision-spectral-candidate) dated 2026-12-26T10:44.
The reviewer had no role in its development and received the fixed claim, its specified inputs and the review instructions, without development discussions or earlier review findings.

**Verdict.** The argument proves the statement, including (6) for the Hermitian tuples in the claim and necessity under (3).
I found no mathematical gap requiring repair.
The almost-sure array implication assumes weak convergence in the tested coupling, and its common event is for the given envelope and all tests it bounds.
This result leaves necessity outside (3) open in general and gives no completion finding for F0012.

### Finite sizes and the determinant estimate

All intermediate vectors in a word applied from the right belong to the chosen span, including the original components and the final images.
Compression thus keeps a nonzero eigenvector, even for a defective eigenvalue, with dimension at most \(m|\mathcal S|\).
At these sizes taking \(|\lambda|>C T^\gamma\) with \(C>1+C_0\) makes the sum of absolute nonconstant terms in \(z\) at \(1/\lambda\) less than one.
Conversely the coefficient bound at a fixed size has a harmless factor \(\binom{md}{j}\) from the elementary symmetric sum.
Scaling a real direction detecting the top homogeneous term forces the degree bound at that size.
This proves minimality and the all-size maximum, with \(\gamma\le b\) for every nonnegative integer bound \(b\) on the entry degrees by determinant expansion.
When \(\gamma=0\) the determinant equals \(\det(I_m-zP(0))^n\), also fixing the multiplicity at zero by the matrix size.
This covers the zero polynomial.
The weak limit for one admissible input law then identifies the same Brown probability.
Both displayed cubic examples square to two copies of a cubic with norm at most \(3T^3\), and both have scalar-line determinant \(1-z^2 t^3\), giving \(\gamma=3/2\) and \(2/\gamma=4/3\).

For total perturbation rank \(k\), one can take the integer \(L=\max(1,bm\sum_w |w|)\).
Terms using more than \(km\sum_w|w|\) difference columns in the segment expansion vanish identically by the rank bound at each parameter value, and each selected column has degree at most \(b\).
On compact subdisks the determinant stays away from zero uniformly along the segment for each given pair, so the integrated logarithmic derivative is holomorphic.
Each linear factor in the real parameter changes argument by at most \(\pi\), including roots repeated with multiplicity.
Writing \(a=\pi Lk>0\), the map \(\mathrm i f/(2a+\mathrm i f)\) has modulus at most one and vanishes at the center.
Dividing by the disk coordinate and applying the maximum modulus bound on circles tending to the boundary gives modulus at most \(1/2\) on the half disk.
Hence \(2|f|\le 2a+|f|\), as required in (4).
Rank zero gives the identity ratio.

The orthogonal projections within each color keep the whole parameter cube in the required norm ball.
Changing just one coordinate costs rank at most one, even with other coordinates fixed arbitrarily.
At \(|v|>1\) every Lagrange numerator factor is bounded by \(2|v|\), with all node denominators fixed.
The sum of absolute tensor weights is the product of the separate sums, giving \(C_3=2\pi L+\log C_L\) in (5) with \(C_L\ge1\).
The circular average of \(\log|1-r e^{\mathrm i\theta}|\) is zero for \(0\le r<1\) by its power series and \(\log r\) for \(r>1\) by factoring out \(r\).
For \(r\uparrow1\) the integrable logarithmic singularity of \(|\sin(\theta/2)|\) dominates the negative part up to a constant.
Thus zeros on the circle cause no loss, and the denominator contributes zero by the spectral bound.
Setting \(T=e u\) gives (2) with \(C=2 C_2 e^\gamma\) and \(D=\max(C_3,L)\), since every removed eigenvalue costs at least one unit of the input logarithm.

### Input estimates, test classes and modes

A word of length \(h\) is the upper right block of the inverse of an identity minus a strictly upper block shift on \(h+1\) slots carrying its letters in order.
Taking direct sums and placing the signed coefficients and selectors in the outer blocks realizes the polynomial as \(D-CQ^{-1}B\) with everywhere invertible denominator and bounded free inverse.
Thus the exact events are certain, and the fixed-law theorem uses all sizes.
The normalized diagonal truncation average is \(O(1/n)\) under the raw bound, and the strict upper condition is (L-off) up to the factor \((n-1)/(2n)\) in the probability theorem.
The free polynomial is bounded, so its Brown measure has compact support.

The hinge inequality has factor \(D/\gamma\) because the output logarithm in (2) is \(\gamma(y-t)_+\).
Piecewise linear interpolation uses the nonnegative initial slope and nonnegative slope increments, also for the positive part of the excess over a level.
For \(p>0\) it yields
\[
 \frac{1}{mn}\sum_{|\lambda|>C e^{\gamma(t+1)}}|\lambda|^{p/\gamma}
 \le
 \frac{C^{p/\gamma}D}{m\gamma(1-e^{-p})}
 \frac1n\sum_{j,l:\ s_l(X_j)>e^t}s_l(X_j)^p .
\]
The two input endpoints apply before any output weak convergence is used.
For the mean square tails the centered small matrix has bounded expected normalized fourth moment by the repeated-edge count, and the remainder has vanishing expected normalized square by (L-off) and the diagonal bound.
For first powers with fixed laws the discarded probabilities sum by \(\sum_{n<x^{2/3}}n^2=O(x^2)\).
The truncated fourth moment contribution sums by \(x^4\sum_{n\ge\max(1,x^{2/3})}n^{-4}=O(x^2)\), and the paired contribution is \(O(n^{-2})\).
Together with the bounded small-entry estimate these give the asserted pathwise tails with no independence across sizes.

For any \(a>0\), substitution gives
\[
 \int_1^\infty B(a u^\gamma)^2u^{-3}\,du
 =\frac{a^{2/\gamma}}{\gamma}\int_a^\infty B(v)^2v^{-1-2/\gamma}\,dv .
\]
The finite lower endpoint shift preserves both finiteness and divergence.
With \(a=C\) the degree-one majorant has \(2^{-l}A(2^l)\) square summable by convolution with \(2^{-|j|/2}\).
The resulting \(A(u)=O(u)\) at infinity controls the mean large-entry sum by (L-off) and the diagonal bound.
For dyadic caps \(A_j=2A(2^{j+1})\), the probabilities of any discard and the fourth moment contributions from single indices are summable by
\(\sum_{n<A_j}n+\sum_n n^{-3}\min(n,A_j)^4=O(A_j^2)\).
The paired terms are summable as above.
Concavity and subadditivity of \(v\mapsto A(\sqrt v)\) transfer the large entries to singular values, and pairing the descending singular values costs only a fixed dilation by two.
The two scaling inequalities give \(G(y)\le2A(e^y)\) and \(G(y)-G(t)\ge e^{-3/2}A(e^y)\) for \(y\ge t+1\).
Consequently the output \(B\)-tails vanish on one event for the given envelope.
Continuous cutoffs handle the bounded part on the weak convergence event, including bounded envelopes.
For the other modes the bounded cutoffs converge in probability and hence in every finite positive error moment.
The power estimate at \(p=2\) controls the tail in absolute mean, or by Jensen applied to \(|f|^r\) on the tail when \(r\ge1\) under the corresponding growth hypothesis.
For \(0<r<1\) concavity gives the result from absolute mean.

### Uniform stability of the finite witness

On any sequence with \(A\to\infty\) and \(\max_j\|Y_j\|=o(A)\), the background spectral radius divided by \(A^\gamma\) tends to zero.
The denominator therefore has no zero on a given fixed disk for all sufficiently large indices.
The denominator can be small in absolute value, so the estimate on the ratio itself matters.
At the argument \(zA^{-\gamma}\), condition \(2C_2 R\delta^\gamma<1\) puts the whole disk in (4) for \(T=\delta A\).
The segment with \(0\le t\le t_0\) has total perturbation rank at most \(gd\).
Interpolation from that fixed interval to one costs a constant depending on the disk and witness, since the degree is at most \(Lgd\).
This proves local boundedness independently of the enlarged dimension.

The factor \(mn\) in the trace bound is used only to force the vanishing of homogeneous parts of degree above \(\gamma l\) at each size before expanding the difference.
For a remaining word of length \(q\le\gamma l\) with at least one witness factor and \(s\ge1\) background factors, the scaled trace is bounded by
\[
 C_{P,H,l}\,md\, A^{q-\gamma l}
       \left(\max_j\|Y_j\|/A\right)^s=o(1).
\]
Indeed a witness factor bounds the product rank by \(md\), and the number of words at fixed \(l\) is independent of \(n\).
The pure positive-length terms live on the original witness, with the constant part canceled by subtraction even when \(n\) grows arbitrarily fast.
Simultaneous unitary changes preserve all these bounds.
The logarithmic coefficients at zero therefore converge to those of \(\log F_H\), taking logarithms vanishing at zero.
Exponentiation gives coefficient convergence of the ratios since each coefficient uses only finitely many of the logarithmic coefficients.
The larger-disk bounds give geometric Taylor remainders on each smaller disk.
The limiting polynomial has a nonzero root since it is nonconstant and equals one at the origin.
On a small surrounding circle the uniform error is eventually below the minimum boundary modulus.
Root persistence also follows because a zero-free ratio inside would have bounded reciprocal there by the boundary bound, contradicting convergence to zero at the center.
The reciprocal of the largest modulus in that disk bounds the scaled spectral radius below.
Negating (6) would give a sequence with \(A\ge l\), relative background at most \(1/l\) and scaled radius below \(1/l\), which is impossible.

### Necessity and the weak premise

The signed interchange has eigenvalues \(1,-1\) in the marked color and all other colors are zero.
The two limiting determinant factors have constant term one and their degrees add, so (3) gives a two-site witness without a cancellation between signs.
For the array example the substitution above with \(a=c\) gives divergence.
Integrating \(\sum_{n\le F(A)/C_0} n\) against \(2A^{-3}\,dA\) gives \(\sum_n n/t_n^2\).
For \(a_l=\max(t_l,l^{3/4})\), if \(t_n<n^{3/4}\) infinitely often then \(\sum_{n/2\le l\le n}l/a_l^2\) is at least a constant times \(\sqrt n\) along those indices by monotonicity.
Otherwise clipping changes only finitely many terms.
The slowly decreasing \(\eta_n\) hence leaves a divergent sum of isolation probabilities of order \(\eta_n n/a_n^2\) per size, with spike contribution \(\eta_n\to0\) to the raw second moment.
Conditional on isolation and position, the remaining symmetric bounded entries retain independence.
The quadratic-form estimate with squared bounds summing to at most \(2K^2/n\) absorbs the net of size \(9^{2n}\) at a sufficiently large multiple of \(K\).
For these arrays \(K\) is bounded and \(a_n\to\infty\), so the good events still occur infinitely often under independent sizes and give \(\int B(|z|)\,d\nu_n(z)\ge C_0/m\).

For fixed laws, replacing \(c\) by \(c2^{-\gamma/2}\) in the envelope exactly accounts for the smallest normalized spike over \([n_i,2n_i]\).
The conditional background is \(O(A_i/i)\) on the norm events.
Geometric separation and \(p_i\le n_i^{-2}\) give \(\sum_{l\ge i}p_l=O(n_i^{-2})\), leaving probability at least a constant times \(n_i^2p_i\) for the good event.
The three unbounded ratios permit the recursive choices in the cited construction since \(A\mapsto c2^{-\gamma/2}A^\gamma\) covers a full tail interval.
The respective variance costs are \((A_i/n_i)^2\), \(A_i^2/n_i\) and \(2^{-i-5}\), all summably small.
The first choice gives a divergent sum of good-event probabilities over the disjoint size intervals and a fixed excess over the limit.
The second gives a diverging radial statistic on events of probability bounded below, which also defeats the mean and every positive error moment.
In the third, \(n_i^2p_i(F_0(A_i)/n_i)^r\ge i\) and \(n_i^2p_i\le1\), so subtracting the finite limiting integral preserves divergence of the moment lower bound.
In every example the raw strict upper entries are centered with unit variance and the diagonals vanish.
The four phases have zero pseudovariance, leaving modulus at most \(1/2\) in every color.
For every choice of signs and site phases each active color contributes at least \((1-1/n)/2\) to the separation test.
This verifies the almost-sure weak premise for the array examples through the everywhere exact realization.

The source checks cover the fixed project inputs below, including the entry and example arguments and the precise hypotheses of the weak convergence theorems.
I used those proved weak limits at their stated scopes without re-auditing their underlying proofs.
The elementary analytic and probability estimates were checked directly, with no additional specialized external theorem or bibliographic priority claim identified.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0588_v1.md#statement) | Entire exponent, zero case, uniform tail bound, stability and probabilistic conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0588_v1.md#argument) | Whole proof from eigenvector compression through all examples. |
| [Finding](#finding) | [Arrays](../../claims/Yin_C_F0588_v1.md#arrays) | Input classes, quantifiers, thresholds, examples and restriction (3). |
| [Finding](#finding) | [Segment](../../claims/Yin_C_F0588_v1.md#strip) | Degree, argument variation and half-disk ratio bound. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0588_v1.md#interpolation) | Rank-one interpolation, angular average and constants in (2). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0588_v1.md#transfer) | Convex comparison, all modes and the integral criterion. |
| [Finding](#finding) | [Stability](../../claims/Yin_C_F0588_v1.md#spike) | Entire proof of (6), including arbitrary increases in dimension. |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_F0588_v1.md#necessity) | Signed edge and sharpness for every row under (3). |
| [Finding](#finding) | [Growth setting](../../claims/Yin_C_F0581_v1.md#statement) | Models, normalizations, couplings and degree comparison. |
| [Finding](#finding) | [Weak limit in probability](../../claims/Yin_C_F0418_v6.md#statement) | Exact affine realization with bounded free inverse and negligible diagonal. |
| [Finding](#finding) | [Fixed-law weak limit](../../claims/Yin_C_F0394_v3.md#statement) | Bounded inverse and all-size almost-sure weak convergence. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Unbounded continuous tests and mean measures for polynomials only. |
| [Finding](#finding) | [First-power tails](../../claims/Yin_C_F0393_v1.md#paths) | Fixed-law path endpoint and bounded small entries. |
| [Finding](#finding) | [Second-power tails](../../claims/Yin_C_F0393_v1.md#mean) | Mean input endpoint for both models. |
| [Finding](#finding) | [Majorant](../../claims/Yin_C_F0581_v1.md#argument) | Degree-one construction for the rescaled envelope. |
| [Finding](#finding) | [Entries](../../claims/Yin_C_F0581_v1.md#entries) | Summability, singular tails and coupling independence. |
| [Finding](#finding) | [Edge](../../claims/Yin_C_F0581_v1.md#edge) | Background law and conditional norm estimate, with the spectral lower bound supplied by (6). |
| [Finding](#finding) | [Triangular construction](../../claims/Yin_C_F0581_v1.md#triangular) | Inverse thresholds, clipping, variance and isolation. |
| [Finding](#finding) | [Fixed constructions](../../claims/Yin_C_F0581_v1.md#fixed) | Three recursive laws and failure probabilities with the rescaled envelope. |
| [Finding](#finding) | [Separated weak limit](../../claims/Yin_C_F0571_v1.md#assembly) | Exact polynomial consequence for all active blocks of the examples. |
| [Finding](#finding) | [Array definition](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and (L-off) only. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0385_v17.md#statement) | Raw entry laws and normalization only. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0561_v1.md#statement) | Definition of the phase distance in (1) only. |
