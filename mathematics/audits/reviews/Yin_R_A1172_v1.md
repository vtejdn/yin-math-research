---
author: Yin
---
# Independent review of logarithmic spectral tails under a wreath product

## Finding

At 2026-12-22T04:11 UTC I found that the [argument of C1220 v1](../../claims/Yin_C_A1220_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1220_v1.md#statement), including (1)–(7), at Git blob `87a45e50307cad1c10c279c1177faf652e61f39c`.
This finding concerns the stated lamp laws and fixed depths only and makes no Task completion assessment.
I reviewed the proof for Yin in a separate Codex context with no role in development or repair.
I received the fixed input, scope and applicable requirements without development discussions or defenses.
I formed initial findings from the statement, proof, cited calculations and comparison source before reading the assessment decisions and the relevant findings of [R1157](Yin_R_A1157_v1.md#finding) and [R1167](Yin_R_A1167_v1.md#finding).
Removing the appended decisions and restoring the initial selectors reproduced both earlier reviewed blobs.

### Reduction and clipping

With the superdiagonal convention a path starting at a different interior site translates every visited lamp by the same amount.
The product trace is invariant under this translation and the group trace discards nonzero height.
At fixed regularization the bounded spectra therefore justify polynomial approximation after the boundary terms vanish.
In the finite algebra the isometry in each polar decomposition is unitary.
Since \(D_j=V_jD_{j+1}\) and \(D_{j+1}\) commutes with \(|A_j|\), conjugation leaves precisely \(|A_j|\) on each weighted edge, even for nonnormal \(Y\).
The product trace gives the independent scalar laws.

Transposing the [minor calculation](../../claims/Yin_C_A1206_v1.md#disjoint-intervals-in-a-triangular-inverse) exchanges row and column choices and preserves the strict gap between successive intervals.
Empty intervals cost a penalty and adjacent ones merge profitably.
Reserving \(u\) per interval bounds the count using two independent choices of index sets, giving the factor \((1+e^{-u})^{2(N+1)}\).
In the [recursion](../../claims/Yin_C_A1216_v1.md#reflection-at-the-two-endpoints) the difference \(O_j-C_j\) updates by clipping, and the closed optimum gains exactly the upper overshoot.
Centering and nondegeneracy ensure a positive chance of increments above a fixed positive level.
Runs of such increments reset the position, and in the monotone coupling the sum of the two overshoot differences in absolute value equals the drop in the distance between positions.
This yields the \(t\) bound on the cumulative discrepancy and (8) with the normalization \(N/(N+1)\to1\).

### Estimates and moments

Truncation at \(-t\) removes exactly \((W-t)_+\) from the lower overshoot and preserves the upper one.
The two corrections to the square are \(D^2\) and \(2tU+U^2\), which gives (9) with drift \(R(t)\).
On \(W>t\), independence gives the contribution \(h(t)\mathbb E(1-Q)\) to \(\mathbb E D\).
Combining it with \(D^2\le tD\) gives the second line of (4), also when \(h(t)=0\).
The bound \(M(t)/t\to0\) needs only integrability of \(W\) and boundedness of \(Z_+\).
Thus the regularized log tends to zero, excluding kernel mass and giving an integrable log of mean zero.
Splitting the residual exponential at \(W_X=t/2\) costs at most \(e^{-t}/2+D_1(X)/t\), giving the final comparison in (4).

For (5) the derivative of the positive-part power vanishes at zero.
Reversing the nonnegative integrations over the negative increment gives \(L_a\) with the displayed factor \(a\).
The upper clipping cost is bounded by the extreme derivatives on \([t,t+B]\) times \(U\).
For (6) the integral of \(3h+2R\) with weight \(t^{p-2}\) is \((3p-1)I\) when \(I\) is finite.
This gives the stated Cauchy–Schwarz gain.
The smoothing error has a bound depending only on \(p\) after integration, since the weight is integrable near zero and at most one above one, where the translated exponential has uniformly bounded integral.
Hence \(k_t\ge R(t)\) also settles infinite \(I\).
Splitting the truncated second moment integral at \(W\) gives \(1/p+1/(2-p)\), proving the converse for the full open range \(1<p<2\).

### Tail limits

Monotonicity and the two dyadic bounds give (10), with the lower power bound on \(P(t)\) covering small \(tz\).
For exponent two, \([t/c,t]\) contributes asymptotically \(2\log c\) in units of \(t^2P(t)\).
This makes \(M\) slowly varying and renders the portion of the truncated second moment above \(\epsilon t\) negligible for fixed \(\epsilon>0\).
For finite variance the same negligibility follows by integrability.
The remaining error in \(\mathbb E D^2\) is at most \(\epsilon t k_t\) and \(\mathbb E U^2\le Bk_t\).
The integrable tail of \(W_X\) improves the smoothing bound to \(o(1/t)\), as needed even when \(M\) stays bounded.

For exponent \(1+a\), the bound \(\min(z^b,1)\) controls the error in (12) simultaneously for \(0\le Q\le1\) if \(\epsilon<\min(b-a,a)\).
Integration by parts gives \(C_{a,b}\), with the zero position contributing zero.
One fixed \(b>a\) suffices for the bound on \(\Pr(Q\le\eta)\) through \(R(\eta t)\).
Its constant can therefore be kept fixed as \(b\downarrow a\), followed by \(\eta\downarrow0\).
The limiting ratio is \(G_a/a\) in units of \(tP(t)\).
In both cases monotonicity and fixed scaling limits give the same leading term after the shift by \(\sqrt t\), and the forward and backward averages recover the tail from the integrated tail.

At exponent one the truncated square estimate forces \(Q\to1\) in mean.
For each fixed \(b>0\) below one the integral on \((0,1)\) after scaling has a majorant proportional to \(z^{b-1-\epsilon}\) for \(0<\epsilon<b\).
After the limit in \(t\), the integrand \((1-(1-z)^b)/z\) is bounded by one and tends to zero as \(b\downarrow0\).
This gives the required additive error \(o(tP(t))\), which survives the shift by \(\sqrt t\).
The forward and backward averages then give limiting bounds \(\log c/(c-1)\) and \(\log c/(1-1/c)\) for \(F_X(t)/P(t)\).
In all three regimes the averaging inequalities also bound the mass with the endpoint included.

### Iteration and sources

The [Haar calculation](../../claims/Yin_C_A1216_v1.md#an-independent-weight-with-small-drift) uses the opposite sign of the log, preserving its zero mean and variance \(\frac12\sum_{k\ge1}k^{-2}=\pi^2/12\).
The finite variance case of (1) starts the iteration with \(\pi^2/24\).
Each subsequent application integrates the logarithmic power and divides by its new degree.
Each Gram square doubles the negative logarithm, multiplying the leading coefficient by four.
These give (7) and divergence from \(p=2\) onward.
The previous generators and the shift generate each wreath product, and the direct sums have bounded derived length at each fixed stage.
The extension by the integers preserves torsion-freeness and solvability.
Realizing a bounded-above log law by a measurable function of a Haar variable makes no integral group-ring assertion.

I checked the [block convention](../../claims/Yin_C_A1216_v1.md#comparison-with-random-hopping-operators) and the [KB21 comparison](../literature/KB21/readme.md#unaudited-discovery-overview) against Krishna and Bhatt, arXiv v1, [pp. 2–3](../../literature/pdf/KB21--arxiv-v1.pdf#page=2), [p. 5](../../literature/pdf/KB21--arxiv-v1.pdf#page=5) and [p. 7](../../literature/pdf/KB21--arxiv-v1.pdf#page=7).
The two diagonal blocks of the absolute value have the same spectral law, so their normalized trace average gives the singular law of \(X\).
Interleaving places one constant and one random edge in each pair.
Their (1)–(3) and (16) use two independent random edges, (11) counts both signs and (22) omits equality at exponent two.
This verifies the comparison only, without auditing their continuum calculation.
The dyadic estimates, tail integrals and monotone averages are proved locally.
Separate bibliographic attribution for the related Potter bounds, Karamata integration and monotone density results remains unchecked in this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1220_v1.md#statement) | All hypotheses and conclusions, including injectivity, logarithmic means, (1)–(7), endpoint conventions and fixed-depth examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1220_v1.md#argument) | Whole argument from the nonnormal reduction through stationary estimates, both moment directions, all tail regimes, iteration and comparison. |
| [Finding](#finding) | [C1206](../../claims/Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | Transposition, separated intervals, squared minors and counting before (6). |
| [Finding](#finding) | [C1216](../../claims/Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Clipped interval recursion, initial Haar mean and variance, block trace and interleaving. |
| [Finding](#finding) | [KB21](../literature/KB21/readme.md#unaudited-discovery-overview) | Comparison only with the bond laws, two-sided convention, increments and exponents in arXiv v1 (1)–(3), (11), (16) and (22). |
