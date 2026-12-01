---
author: Yin
---

# Independent proof review of the unweighted fourth-moment physical resolvent and determinant theorem

<a id="fourth-moment-whole-proof"></a>
## Finding for the original upper and diagonal moments

Review performed on 2026-12-01T19:03 UTC for Yin.
A separately assigned reviewer outside v2 development checked the fixed [statement](../../claims/Yin_C_F0374_v2.md#statement), complete [argument](../../claims/Yin_C_F0374_v2.md#argument) and necessary mathematical inputs.
The reviewer had independently inspected the preceding v1 weighted local theorem and the fixed diagonal-support determinant arguments, without receiving the v2 development discussion, working draft, author explanations or previous v2 review.
The argument establishes the stated physical resolvent block bounds under just the original fourth upper and second diagonal moments.
Under the additional blockwise positive diagonal support difference it gives the prescribed-energy ordinary determinant limits at the specified finite-exception scope and isolated exceptional energies.
The arbitrary polynomial probability is for the higher-cutoff arrays; returning to the original input has the separate vanishing, dyadically summable modification cost.

### Exact mixture and base concentration

At a fixed raw multiplier \(b>0\), the fourth-moment tail beyond \(b\sqrt N\) pays the \(N^2\) upper-entry count in all dimensions asymptotically and summably on dyadics, by the truncated moment and the geometric sum through the last qualifying dyadic index.
The analogous exponent for second-moment diagonals pays their \(N\) count.
A single sufficiently slow sequence of multipliers covers all finitely many colors and both kinds of coordinates; enlarging to at least \(1/\log(N+3)\) preserves all tail bounds and makes the raw cutoff diverge.
This argument imposes no integrable logarithmic weight.

Sampling each base upper entry from its conditional law below \(\sqrt N/\log^3(N+3)\) and sampling the rare larger-tail flag independently restores the original distribution by total probability when the flagged base value is replaced.
Applying the higher cutoff to the tail draw gives its exact censored image.
The auxiliary base copy exists even on flagged sites, so the entire low-cutoff base, including its diagonal variables, is independent of every flag.
Complex conjugate reflections are retained as a single draw.
For the conditional base entry the discarded raw mean is bounded by the fourth moment times \(T^{-3}/(1-\rho)\); its centered raw variance tends to one.
The normalized centered coordinate bound \(2/q\) and variance bound \(2/N\) preserve the fixed Bernstein, random-split and squared-modulus estimates.
The base conditional law is triangular, but the only required errors in the isolated-root descent are those explicit bounds, the vanishing mean/variance corrections and the deterministic normalized diagonal size.
Thus both the base and the separate zero-diagonal base have the v1 arbitrary-polynomial estimates before any flags are sampled.
An empty conditional tail is never used.

### Sampling both endpoints at all sites and heights

The expected flag count is \(O(\log^{12}N)\), and a fixed site's count has mean \(O(\log^{12}N/N)\).
The factorial-moment bound gives the polylogarithmic total and a constant \(k_D\) maximum incident count outside the required polynomial error.
Now condition on one good base matrix, keeping all flags independent.
Ward's identity gives a row sum of squared block norms, and also a column sum, each \(O(1/\eta)\) at a tested height.
Thresholding at \(L^{-16}\) therefore produces at most \(CL^{32}/\eta\) large positions in that row or column, including any large diagonal entry.
The number of *unordered physical strict-upper edges* touching that fixed large set is at most \(N\) times its size per color.
The expected number flagged is at most \(CL^{44}/(N\eta)\le CL^{44}N^{-1/32}\).
Independence is between edge flags, not between their two endpoints.
Each flagged edge supplies at most two sites, so bounding the number of such edges by a fixed sufficiently large integer yields the claimed site count.
The exponent from its factorial moment dominates the union over both orientations, all physical rows, and \(O(N^4)\) grid heights after choosing that integer in terms of \(D\).
This use of the already fixed base sets is valid even though the same random flags are retained across every test.
No probability is conditioned on a good event of the restored matrix.

The small sampled entries contribute at most \(2L^{14}L^{-16}\) per row or column.
The large ones contribute \(O_D(1)\), giving all three norm bounds on \(G_{SS},G_{iS},G_{Sj}\) by the block Schur and triangle inequalities.
The edge replacements have normalized coefficient norm \(O(\epsilon_N+q^{-1})\) and the site incidence bound therefore gives \(\|V\|=o_D(1)\).
This is a deterministic statement on the flag and magnitude guards and does not assume independence of \(V\) from \(G\).
The resolvent update uses \((I+G_{SS}V)^{-1}\), which is bounded on these events even for singular \(V\).
The correction to every block is uniformly \(o_D(1)\).
A mesh change costs at most \(N^{-4+62/32}\) for the actual restored resolvent.
The final block bound may be fixed independently of \(D\) because the \(D\)-dependent corrections vanish as \(N\to\infty\) for each fixed \(D\).
The identical argument applies to the zero-diagonal version.

### Determinant at the true physical support difference

For each reducing block the physical matrix Dyson solution supplies the local hypothesis outside the earlier finite coefficient-dependent set, and the explicit isolated-root condition suffices at an individual exceptional energy.
The higher cutoff preserves the original two bounded diagonal endpoint neighborhoods, their uniform positive difference and the augmented binary path law.
Only the two higher-cutoff full and zero-diagonal arbitrary-polynomial block bounds are transferred through the probabilities of the two central counts.
The energy budget for all candidate diagonal tuples costs \(O(N^{-1/4})\) once before averaging; the original upper/diagonal tail modifications are paid once after the censored floor proof.
The predictable path and bounded positive increments give \(O_E(N^{-1/4})\) censored floor failure.
The original floor has vanishing all-dimension failure and summable dyadic failure, even when the reducing blocks are driven by shared inputs.
Their free targets are finite by the positive evaluation witness, and the original centered model has its polynomially clipped almost-sure limit.
This proves all-dimension convergence in probability, dyadic almost-sure convergence and the almost-sure full-sequence limsup at the prescribed real energy under each cross-size coupling.
The free and finite block logs use the channel-dimension fractions in the total normalized trace.
Neither the fourth moment by itself nor the isolated-root estimate without the support hypothesis is asserted to give this ordinary determinant conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Fourth-moment finding](#fourth-moment-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Exact v2 statement](../../claims/Yin_C_F0374_v2.md#statement) | Unweighted upper fourth moment, diagonal second moment, two local models, positive-support class and all limiting modes. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Complete v2 argument](../../claims/Yin_C_F0374_v2.md#argument) | Base construction, independent random edge selection, restoration and original determinants. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Conditional base](../../claims/Yin_C_F0374_v2.md#replacement) | Exact conditional laws and independence of the full base, mean bounds and triangular-array local descent. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Sampled endpoints](../../claims/Yin_C_F0374_v2.md#sample) | Total and incident flag tails, conditional Ward counts, all rows, columns and grid heights. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Resolvent restoration](../../claims/Yin_C_F0374_v2.md#schur) | Restricted block norms, small perturbation, singular-update formula and interpolation. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Ordinary floor and limits](../../claims/Yin_C_F0374_v2.md#floor) | Preserved endpoint distribution, admissible conditioning, original tail cost, finite block union and trace. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Original isolated-root hypotheses](../../claims/Yin_C_F0374_v1.md#statement) | Positive-height uniqueness and finite invertible isolated boundary root. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Cutoff construction](../../claims/Yin_C_F0374_v1.md#censor) | Successive thresholds applied to the two power-tail union bounds. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Bernstein rows](../../claims/Yin_C_F0374_v1.md#row) | Complex upper coordinates, diagonal quadratic fluctuations and conditional mean restoration. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Base bootstrap](../../claims/Yin_C_F0374_v1.md#continuation) | Fixed-height initialization, deleted-block guard and mesh descent under the triangular entry law. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Exceptional energies](../../claims/Yin_C_F0356_v8.md#algebraic) | Algebraic continuation and full-algebra isolation on coefficient blocks. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Positive-support transfer](../../claims/Yin_C_F0356_v8.md#floor) | Supported positive increments, original-law restoration and free finiteness. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Diagonal leakage](../../claims/Yin_C_F0356_v7.md#energy-leakage) | Unconditional all-path energy and conditional local/selector guards. |
| [Fourth-moment finding](#fourth-moment-whole-proof) | [Clipped logarithmic limit](../../claims/Yin_C_F0186_v40.md#determinant) | Original two-moment centered model before removing the floor. |
