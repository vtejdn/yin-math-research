---
author: Yin
---

# Independent review of sharp logarithmic envelopes and the two product tests

## Finding

At 2026-12-26T09:29 UTC an isolated Codex reviewer for Yin checked the entire statement and proof of the [revised candidate](../../claims/Yin_C_F0578_v2.md#decision-envelope-revised).
The reviewer participated in neither development nor repair.
The initial inspection used the fixed candidate, the two cited Claims, the specified Task and model, and the linked definitions and theorem hypotheses needed for those inputs.
Only after forming independent findings did the reviewer compare the two versions and the [earlier objections](Yin_R_F0581_v1.md#finding).

**Verdict.** The argument establishes all stated equivalences at their indicated scopes.
Both objections are resolved.
The singular count gives the required implication in the direction now stated.
The exceptional diagonal in the last example has no expectation, as now correctly specified, and the full model admits it.
No further mathematical correction is required for this Claim.

### Diagonal tails and the common event

For \(B_j=B(2^{j+1})\), integrating on the dyadic intervals on either side of \(2^{j+1}\) proves the equivalence of (2) and (4), including for envelopes with flat portions.
In particular \(B(t)^2+B(t)\le C t^p\) on \(t\ge1\).
The expected number of sites with \(2^j\le Y_i<2^{j+1}\) is at most \(Cn2^{-jp}\) for all sufficiently large \(n\).
Each interval thus costs at most \(C2^{-jp}B_j^2\) in the sum of exceedance probabilities over \(n<B_j\).
For the capped variables the total second moment is \(o(n)\).
Independence across sites bounds the paired terms in the fourth centered moment of their sum by three times the square of this total.
The single-site terms after division by \(n^4\) cost at most
\[
 C\sum_{j\ge0}2^{-jp}n^{-3}\min(n,B_j)^4 .
\]
Summation first over \(n\le B_j\) and then over \(n>B_j\) gives \(O(B_j^2)\) for the inner weight, also when \(B_j<1\).
The capped means sum to \(o(n)\), so Borel–Cantelli at countably many tolerances proves the asserted limit for any coupling.

For \(p>2\), the nondecreasing slope of \(G\) makes it convex, and integrating on \([t/2,t]\) gives \(G(t)\ge b(t)\) for \(t\ge2\).
On \(2^i\le s<2^{i+1}\) the slope candidate is at most \(2^{-i}b(2^{i+2})\).
Consequently the weighted dyadic values of \(G\) are bounded by the convolution in the proof, with an \(\ell^2\) input and an \(\ell^1\) kernel precisely in the range used.
The resulting integral bound persists under \(t\mapsto C(1+t)\).
For the zero-diagonal inputs the half-power bound suffices since any fixed log power is \(o(s^{1/2})\) at infinity.
For each projected diagonal the entries are bounded in modulus by \(\|\pi y_i\|\), so the capped estimate applies simultaneously at integer \(C\).

In the revised count argument put \(u=\max(s_i(A),s_i(B))\) for the two summands.
At most \(2(i-1)\) singular values of their sum exceed \(2u\), also for \(u=0\) by rank.
This proves the pair bound and uses no converse.
Truncating each input at its \(i\)-th singular value changes any word of length \(k\) by rank at most \(k(i-1)\) before channel multiplicities.
The polynomial therefore introduces only fixed multiplicities and a fixed affine upper bound on the positive logarithms in terms of the largest corresponding input logarithm.
These estimates give vanishing normalized tails of \(G\) on the singular list.
For each eigenvalue prefix use exterior powers on just its terms of modulus greater than one.
Maximization including the empty prefix gives the hinge inequalities.
The interpolants of \((G-G(K))_+\) start at zero and have nonnegative initial slope and slope increments, so these inequalities give the claimed bound at \(K'\).
Weak convergence handles the constant in the growth bound and all continuous cutoffs on the same event for a fixed envelope.

Projection preserves the characteristic polynomial across all sites.
For the weak limit one first sets entirely invisible coordinates to zero and then translates by deterministic vectors in the invisible subspace, preserving independence across colors and obtaining (D-trunc).
The polynomial realization has a unit upper triangular denominator.
For a normal representative the finite probabilities determine the same invisible directions, and its selfadjoint real projections at rational pairs supply the almost-sure weak limit by tightness and uniqueness.
Its singular list already gives the absolute eigenvalue list with the representative's normalization, so the diagonal argument works directly with \(b\) for every \(p>0\).
For \(\pi=0\) removing the inputs gives the constant law, identified with \(\mu\) by the weak limit.
For \(p\ge1\), or every \(p>0\) in the normal case, the cited power bounds apply with exponent \(p\) for probability and mean measures and \(p/\max(1,r)\) for absolute errors of order \(r\).

### Sharpness over laws

For each \(\pi\ne0\) some color direction \(\pi e_j\ne0\) gives a nonconstant one-site characteristic determinant at a finite tuple.
The formal logarithm of the determinant then gives a trace of a fixed power \(h\) depending nontrivially on the spike variable.
Write \(d\) for the largest degree in that variable over the padded sizes.
The coefficient of degree \(d\) is either a fixed nonzero constant or a polynomial in the Gaussian coordinates with a persistent highest-degree term.
In the latter case the cited conditioning on orthogonal coordinates gives a one-variable polynomial with a fixed nonzero leading coefficient up to the normalization, bounding the small-value probability by \(O(n^{-2})\).
The other coefficients are polynomially bounded eventually, so for \(T_n/\log n\to\infty\) both signs give a trace of modulus at least \(e^{dT_n/2}\) on the good event.
Dividing by \(mn\) before taking the \(h\)-th root gives a log spectral radius at least \(dT_n/(4h)\) eventually.
The good event is independent of the spike choice.
The fixed diagonal centering corrections are summably rare, and the circular Gaussian pairs give the separation bound for each noisy block, hence the requisite almost-sure weak limit.

When (2) fails, monotonicity and continuity give \(s_n\le t\) exactly for \(An\le b(t)\), \(t\ge1\).
Tonelli's theorem then gives the series test, since \(\sum_{n\le b(t)/A}n\) grows as a positive constant times \(b(t)^2\).
Raising \(s_n\) to at least \(\log^2 n\) either changes finitely many terms or leaves infinitely many terms \(n/(\log n)^{2p}\) tending to infinity.
Scaling by \(1/c\) and capping the weights at one preserve divergence.
The block factors \(1/j\) force \(q_nT_n^p/n\to0\) while retaining a divergent probability sum.
Independent sizes give infinitely many spikes almost surely, and \(A/m\) exceeds the limiting integral by more than one.
This defeats a guarantee over arbitrary couplings.
For the logarithmically corrected power in the statement, (2) reduces at infinity to integrating \(1/(t(\log t)^{2\lambda})\), giving precisely \(\lambda>1/2\).

For \(R_j=b(t_j)/t_j^p\to\infty\), the chosen sizes satisfy \(t_j^p=o(n_j)\), \(n_j\le t_j^{p+1}\) and \(b(t_j)/n_j\ge\sqrt{R_j}\).
Thus the probability obstruction yields divergence also for nonnegative means and positive error moments along the subsequence.
In the remaining case \(r>1\), the prescribed ratio gives a lower bound of order at least \(n^r\) on the expected error moment, with diagonal cost \(O(1/n)\).
The optional Gaussian replacement keeps both first and second moments by symmetry and conditional mean square.
The probability of changing any coordinate is summable over sizes, and the replaced tails have vanishing raw second moment, giving the finite-expectation radial examples.

### Individual tests and signed means

For Hermitian \(A,B\), the adjoint of \(AB\) is \(BA\), which has the same characteristic polynomial as \(AB\).
This gives conjugation symmetry with multiplicities for \(x_1x_2\), inherited by the deterministic weak limit even under convergence in probability.
Thus the random integral uses \(F\) even if \(|f|\) is large on a conjugate pair.
For \(x_1(x_2+\mathrm i x_3)\) the two prescribed roots coincide.
Both products have full visibility in their used colors, already by testing translations of scalar inputs.
The disk maximum defining \(b_F\) is attained and is continuous by radial rescaling and uniform continuity on compact disks.

With one leaf and \(t=e^{6T}\), the node value fixes the squared edge up to sign and the trace fixes the center entry of the second factor.
The edge and center entries have moduli at most \((1+e^T)e^{-3T}\) and \((1+2e^T)e^{-6T}\), respectively.
These permit the independent \(n^{-6}\) corrections to exact upper variance \(1/n\).
For the almost-sure and \(r>1\) tests the desired sign costs a factor of two in probability.
For the probability obstruction the rare negative correction costs \(O((T+\log n)^p/n)=o(1)\).
The prescribed block contributes \(2F(w_n)/n\), of magnitude at least \(2A\) for the divergent integral test and tending to infinity on the indicated events for the other two choices.
The independent Gaussian complement stays in a fixed disk eventually by the summable net bound, so its contribution cannot cancel this excess for sufficiently large \(A\).
Scaling it back from its own dimension \(m_n\) multiplies the product eigenvalues by \(m_n/n\to1\), and the exceptional block has vanishing relative size.

For the lower orders the growing block gives the stated obstruction for every unbounded \(F\), since \(M_n/h_n\to\infty\).
Its signed spikes have diagonal second log cost \(O((\log n)^{-1/2})\), which suffices also at smaller orders.
For \(p<1\) the high-probability spike has cost \(O((nL+\log n)^p/n)=o(1)\).
One real product and the nonnegative radial test suffice for the low-order necessity over all polynomials collectively.
Bounded tests use weak convergence, in probability when no pathwise premise is imposed.

Under the growth bound on \(|f|\), finite diagonal log moments at every sufficiently large size and upper second moments give \(\mathbb E(\log^+\|P(W)\|)^p<\infty\) at that size.
This justifies integration against the mean probabilities, and the probability criterion gives absolute mean convergence of the random integral by the \(r=1\) case.
If \(p<1\) and \(F\) is unbounded within that growth bound, the growing block on the prescribed event contributes a deterministic quantity of diverging modulus.
The Gaussian net estimate integrates to uniformly bounded positive log moments of the complementary norms.
Independence from the corrections and the deterministic entry bound on the rest give expected absolute contribution \(O(n^{-4}(1+(nL)^p))=o(1)\) on correction events.
Hence cancellation cannot keep the signed means bounded.

### The corrected exceptional diagonal

For the countable mixture, \(e^{6T}T^{-p}\ge e^{5T}\) eventually, so \(T_j\ge n+j\) forces both one-sided expectations of \(X\) to diverge.
Meanwhile the logarithmic moment is \(6^p/2\), and only two sites contribute to (1).
Every other prescribed diagonal is bounded and symmetrized.
The small internal upper targets use at most \(n^{-20}\) of the second moment and leave half the mass for the symmetric variance adjustment.
The exceptional pairs have density \(O(1/n)\), and the probability that any link to the complement is nonzero is \(O(n^{-5})\).
This gives (L-off), eventual isolation and the same weak limit.

At a fixed large size the center distinguishes the matching events, and only its label costs the extra factor \(T_j^{-p}\) among at most nine independent labels.
One prescribed root suffices to give
\[
 \mathbb E\int |f|\,d\nu_n
 \ \ge\ \frac{c_n}{n}\sum_{j\ge1}2^{-9j}T_j^{-p}|f(w_j)|
 \ \ge\ \frac{c_n}{n}\sum_{j\ge1}2^{21j}=\infty .
\]
Thus the additional absolute growth condition is necessary for ordinary Lebesgue testing of the mean measures over the stated diagonal laws.
The added example correctly delineates this scope.
With integrable diagonals the two independent operator norms \(\|W_1\|,\|W_2\|\) have finite first moments at each size, so their product is integrable and \(f(z)=\operatorname{Im}z\) has zero signed mean despite failing the growth bound.
The separate centered radial witnesses are unaffected.

### Source scope

I found no missing substantive source for the claimed implications.
I checked the cited power and product arguments at the interfaces below and used the linked weak convergence theorems at their stated hypotheses without re-auditing their full proofs.
This review covers the fixed Claim only and leaves the broader Task completion question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0578_v2.md#statement) | All envelope and individual-test criteria, quantifiers and weak premises. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0578_v2.md#argument) | Whole proof, including the dyadic criterion and summable capped deviations. |
| [Finding](#finding) | [Majorant](../../claims/Yin_C_F0578_v2.md#majorant) | Convex domination, corrected count implication, singular and eigenvalue tails and common event. |
| [Finding](#finding) | [Radial witnesses](../../claims/Yin_C_F0578_v2.md#necessity) | All three probability choices, growth conditions and optional truncation. |
| [Finding](#finding) | [Individual products](../../claims/Yin_C_F0578_v2.md#individual) | Full table, one-leaf construction and random-integral estimates. |
| [Finding](#finding) | [Mean measures](../../claims/Yin_C_F0578_v2.md#mean) | Signed divergence, absolute integrability, corrected mixture and finite-first-moment comparison. |
| [Finding](#finding) | [Growth question](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Unbounded tests and mean probabilities in the matrix polynomial subproblem. |
| [Finding](#finding) | [Input laws](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, upper Lindeberg condition and relaxed diagonals. |
| [Finding](#finding) | [Power bounds](../../claims/Yin_C_F0575_v1.md#statement) | Projection, normal representatives and sufficient powers for each mode used. |
| [Finding](#finding) | [Projected truncation](../../claims/Yin_C_F0575_v1.md#weak) | Weak limits, invisible directions and Gaussian separation. |
| [Finding](#finding) | [Tail transfer](../../claims/Yin_C_F0575_v1.md#transfer) | Zero-diagonal bound, ranks, exterior powers and moment estimates. |
| [Finding](#finding) | [One-site trace](../../claims/Yin_C_F0575_v1.md#spike) | Visible direction, Gaussian coefficient bound, centering and both signs. |
| [Finding](#finding) | [Product tests](../../claims/Yin_C_F0577_v1.md#statement) | Exact low-order pathwise obstruction for the two products. |
| [Finding](#finding) | [Symmetry](../../claims/Yin_C_F0577_v1.md#argument) | Real product and its limiting measure. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0577_v1.md#interpolation) | Characteristic polynomial at one leaf and on the growing block. |
| [Finding](#finding) | [Entry laws](../../claims/Yin_C_F0577_v1.md#laws) | Independent centering, exact variance and negligible exceptional pairs. |
| [Finding](#finding) | [Gaussian complement](../../claims/Yin_C_F0577_v1.md#weak) | Scaling, weak limit, norm tails and choice of growing block. |
| [Finding](#finding) | [Lower moments](../../claims/Yin_C_F0577_v1.md#lower) | Probability and absolute errors below order one and the high-probability event for signed means. |
| [Finding](#finding) | [Earlier count comparison](../../claims/Yin_C_F0578_v1.md#majorant) | Comparison of the direction used in the transfer. |
| [Finding](#finding) | [Earlier mixture](../../claims/Yin_C_F0578_v1.md#mean) | Comparison of the diagonal assertion and the unchanged law. |
| [Finding](#finding) | [Prior finding](Yin_R_F0581_v1.md#finding) | Closure of the two objections after independent inspection of the full revised proof. |
