---
author: Yin
---

# Independent review of Moore–Penrose evaluation on all dimensions

<a id="finding"></a>
## Scope and verdict

On 2026-12-26T12:27 UTC an isolated agent for Yin independently checked the whole [statement](../../claims/Yin_C_F0599_v1.md#statement) and [argument](../../claims/Yin_C_F0599_v1.md#argument) of the [candidate dated 2026-12-26T12:21](../../claims/Yin_C_F0599_v1.md#decision-mp-candidate).
The reviewer had no role in developing the proof.
The initial inputs were this fixed candidate, its listed mathematical dependencies, the indicated part of the Task and the applicable rules.
The reviewer checked the source facts needed for those uses without consulting development discussions, author defenses or other review reports.

The proof establishes the claimed limits, including the additional assertions about positive singular values, the two projections and prescribed levels.
I found no mathematical gap requiring repair.
This conclusion concerns a fixed affine realization, the stated fixed line or plane laws with zero diagonals, and each coupling separately.
It supplies a restricted answer to [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).
It leaves the other laws and the other Task requirements outside this review.

### Even principal matrices

I checked (3) as a change in the proof of the even-dimensional determinant theorem.
The old theorem at size \(b=N-d\) alone would give a different matrix.
On the actual first \(l\) sites, dividing the pencil by \(\rho_l=\sqrt{l/N}\) gives native noise and drift \(A_0/\rho_l\) exactly.
For \(\rho_l\to\rho>0\) the drift error is \(o(1)\) in norm, even with arbitrarily large noise.
At fixed lower clip the weak singular comparison and the input power tails at exponent \(1/2\), transferred to affine pencils, allow the drift change and multiplication back by \(\rho_l\).
Fixed second moments give the required off-diagonal Lindeberg condition by dominated convergence and the diagonal condition is automatic.
The sizes \(b,a_0,a_0-h_N\) are within bounded errors of functions with derivatives eventually bounded below by a positive constant for each fixed small \(u\).
Bounded multiplicity therefore suffices to transfer these pathwise assertions by splitting into injective sequences and extending each coupling on missing sizes.

The tight-subspace construction preserves nonshrinking on both diagonal factors since a shrunk quotient would lift to a shrunk subspace.
Finite products use the same colors and the free weights are the channel dimensions divided by the full channel order.
The fixed invertible channel changes in each noisy block shift finite and free normalized logs by the same constant.
Positive noise dilations preserve all the relevant image dimensions, so the divided drifts form a compact semialgebraic segment of injective free pencils.
Only the free part of the uniform mass estimate is needed.
It gives \(O(u^\kappa)\) mass below \(2u\) and \(O(u^\kappa)\) lower clipping error, also after restoring the bounded positive dilation.
At \(a_0-h_N\) this mass is \(o(\beta)\) as \(u\downarrow0\).
The discarded \(rh_N+h\) values therefore cover all values below \(u\) eventually at each sufficiently small fixed cut.
A bounded bulk quantile controls the other discarded values, and the factor \((a_0-h_N)/a_0\) tends to \(1-\beta\), which tends to one with the cut.

The mixed-domain bound includes the actual ambient scale on all these prefixes.
Strict expansion and its adjoint version supply the required planes and trivial joint noise kernels when \(r>1\).
The resulting low-space estimates supply the two projection bounds used in the principal-volume argument, whose earlier sufficient dimension and scalar-substitution conditions are unnecessary here.
At \(r=1\) a nonzero coefficient gives positive projected variance.
In the sparse-vector test off-support rows have no drift, and \(a_0/N\to1\) keeps the variance comparable to \(1/a_0\).
After the permitted row erasures the fixed lower norm absorbs a sufficiently small residual as well as the sparse net error.
One ambient row restriction at half the requested deletion fraction also works on every restriction with at least \(N/2\) sites.

At deficit \(t\ge H\) each added site gains \(2r\) retained values while adding \(r\) coordinates.
If fewer than \(t/2\) old values are below \(u\), the next \(2r\) fit above the cut for large \(N\).
Otherwise the two projected volumes can use disjoint sets of low singular indices, so the old compression between the chosen left and right tails vanishes.
Each side gives a floor of order \((t/N)^{r/2}\) off conditional failure \(O(e^{-ct})\).
A union bound uses the same reflected edges on both sides.
Summing with deficits spaced by \(r\) gives \(O(e^{-cH})\) failure on the old tests and normalized loss \(O_r(\beta(1+|\log u|+\log(1/\beta)))\) in the limit.
Taking countably many cuts and using continuity of the free log proves both trimmed limits.
Their difference bounds \(H\log^-s_{2H+1}\) when \(s_{2H+1}<1\).
For the count, the omitted \(2H\) clipped logs cost \(o(N)\) at each fixed clip \(v>0\), while each retained value below \(a_0^{-\nu}\) costs at least \(\nu\log a_0+\log v\).
The limiting normalized discrepancy tends to zero with \(v\), giving the count \(o(a_0/\log a_0)\).

### The last \(K\) sites

Every deterministic incoming subset in natural order has the original ordered law at normalization \(N^{-1/2}\).
The first \(a_0\) sites precede every new site, including in an order that permutes the last \(K\) sites.
For a fixed height \(w>0\), the regularized inverse \(G_w(X)=X^*(XX^*+w^2I)^{-1}\) obeys \(G_w(\rho X)=\rho^{-1}G_{w/\rho}(X)\).
The dilation resolvent identity controls both the divided drift and height changes by \(o(1)\) for \(m'/N\to1\).
Thus the ordered panel tests have their same fixed-height limits.
Choosing a small singular cutoff first leaves arbitrarily few low directions by free injectivity, and the approximation error above that cutoff \(\lambda\) is at most \(w^2/\lambda^3\).
The fixed-accuracy row concentration survives a union over the \(O(K)\) deterministic prefixes.
Panel omissions cost \(O(K+d)\) ranks up to fixed channel factors.
This argument never compares unbounded inverses in norm on the whole space.

The line and plane assumptions give positive definite covariance on each \(V_j\), since neither a bounded planar density nor two independent atomless coordinates can be supported on a line.
An active oblique line or plane gives the nonaxial test.
Otherwise the signed reflection identities are exact because the diagonals vanish.
The one-site complementary target omits both coordinates of a quaternionic pair.
For the alternating two-site target the cross block and its negative transpose cover the two sites, with one coordinate omitted on each in the initial comparison.
Both \(ra_0\) and \(rb\) are even, and each pair preserves that parity.
The alternating and quaternionic gaps consequently have even index, including any zero modes.
The scalar cases allow an empty complementary target.

Above the largest strict gap, at most \(2H\) values each lose at most \(2AH^2\log N\) relative to \(s_{2H+1}\).
Below the gap all modes are low on the \(N^2\) norm guard, whose failure is \(O(N^{-3})\) by the Frobenius second moment.
With no gap the retained product is the whole determinant.
The initial construction needs at most \(2H\) physical sites in each group, and \(O_r(H^2 a_0^{1/4})\) exclusions fit the puncture estimates.
The degree \(2r\) per physical site gives \(N^{-r}\), also for a two-site package of degree \(4r\).
The old data and preobserved internal links leave forty independent sets of cross edges.
The individual \(a_0^{-1/16+o(1)}\) failure estimates thus give \(a_0^{-5/2+o(1)}\) jointly, with log cost \(O(H^2\log N)\) on success.

For regular steps, padding and then adding sites changes the singular count by \(O_r(K)\), negligible compared with \(m'/\log m'\).
Using half the prescribed exponent covers the threshold change.
The ambient row bound has the required inverse dependence on the deletion fraction, and all raw diagonals vanish.
The earlier panel differences at this step span a bounded-dimensional source independent of the incoming matrix, supported on at most \(\alpha m'\) sites.
The last periodic panel loses only \(O(K)\) labels.
Projection off the earlier images is used only for the lower norm.
The unprojected real coefficient has columns in the required span of inverse blocks and their reflected forms, since the incoming edges have one fixed orientation.
With \(e\) new channel coordinates the top difference has factor \(2^eN^{-e}\) from the \(e\) quadratic polarizations.
The projected lower norm is at least a fixed multiple of \(N^{-d_{h-1}}\) since \(\sqrt{a_0/N}\to1\).
Thus \(d_h-d_{h-1}=P+4\) ensures that \(N^{-d_h}\) fits within the last-draw radius \((m')^{-P-2}\|Z\|_{\rm HS}\) in the cited recursion.
The exponent \(P=4\cdot2^{2e}\) yields failure of order \(N^{-4}\) after taking the \(2^{2e}\)-th root.
The resulting \(O(N^{-4})\) probability is joint with the incoming tests, so the union over all steps and orders precedes any choice of successful group.
Together the summable failures, the adjacent loss and \(H^3\log N+K\log N=o(N)\) give the lower bound in (3).

### Conditional polynomial comparison and the odd block

The scalar sublevel estimate applies with finite first moments and a power bound on concentration.
For a dependent planar edge with bounded density, the box of radius \(T=e^{\delta u}\) costs \(O(T^{-2})\) outside and a factor \(O(T^2)\) against the scaled uniform product law inside.
Dilation multiplies every coefficient by \(T\) to its monomial degree, so the new maximum is at least the old one.
Choosing \(2\delta<c\) leaves exponential decay.
In the induction a positive multi-index on one edge reduces the remaining degree by at least one, and the threshold \(e^{-u/2}\) is at most \(e^{-u/4}\) times the selected coefficient polynomial's maximum.
In the constant-dominant case \(O(n^{D_0})\) terms of size at most \(e^{-u/8}\) suffice at a large multiple of \(\log n\).
These bounds are uniform in the exposed coefficients and also imply zero probability of a polynomial zero at any fixed finite size by letting \(u\to\infty\).

For channel order \(r\), a permutation term uses at most \(rd\) affected rows and \(rd\) affected columns.
The degree bound \(2rd\) therefore applies to the actual affine determinants even with the added fixed border.
The substitution has raw coordinates \(O(\sqrt n)\), so (6) follows at polynomial cost, including the trivial case of an identically zero conditional determinant.
There is no support requirement on the evaluation point beyond the specified coordinate spaces.

An odd witness for the minimum \(k\) exists by well-ordering.
Even eventual invertibility supplies algebraic witnesses in every sufficiently large even dimension.
Direct sum keeps the diagonal and upper-coordinate restrictions and attains \(k\) at all large odd sizes.
For \(Q=P\Sigma S^*\) the cubic map is \(S\Sigma^3P^*\), with kernel \(L\) and range \(K^\perp\).
At the witness the border maps \(L\) isometrically onto \(K\).
Thus the bordered determinant is a nonzero polynomial in every such size, and almost surely its invertibility forces the actual nullity to be \(k\).
Projection onto \(K\) gives surjectivity of \(\pi_K U\), and restriction to \(L\) gives injectivity of \(V^*|_L\).
Both maps are square in the indicated spaces.
For right side \(Q^*b\) this forces \(V^*v=0\), and then \(Q^*v\in K^\perp\) solves \(Q(Q^*v)=\pi_{L^\perp}b\), exactly the Moore–Penrose solution.

The row cycle in (7) has sign \((-1)^{2(qn)^2}=1\), and the two pivots \(-I\) contribute \((-1)^{2qn}=1\).
In (8) the row and column swaps each have sign \((-1)^{mn\,qn}\).
The equations \(r=Bx+Qy\) and \(y=Q^*v\) give the negative right side \(-Q^*Bx\) for the cubic map with its border.
Consequently \(y=-Q^\dagger Bx\) and the remaining block is \(D-z-CQ^\dagger B\).
These identities include \(k=0\) and use the empty determinant convention.

### Logarithms and exceptional levels

At any invertible substitution for \(Q\), the leading coefficient in the determinant of \(M_z\) is \((-1)^{mn}\det Q\) at that size.
Shrinking therefore occurs at most at finitely many levels, and the fixed witness excludes only its finite spectrum in addition.
On the remaining levels the common even-size products identify the channel-weighted free logs in (9).
The bordered upper comparisons preserve weak singular laws by bounded rank and positive log tails by the norm-one perturbation bound.
On odd sizes the two disconnected values contain respectively three copies of the denominator modulus and two copies together with the numerator modulus, times fixed nonzero factors.
The failure probabilities \(2n^{-4}\) are summable, and \(b/n\to1\) gives exactly the same weights in the lower bounds.
Subtracting leaves \((m+q)\lambda_z-q\lambda_Q\) before division by \(m\).

In the singular bases the bottom border block is \(U_K^*U V^*U_L\).
Its Schur complement cancels the top border contribution because both square factors are invertible.
Each determinant modulus is at most one, so (7) and (9) bound the sum of the logarithms of strictly positive singular values from below after division by three.
At a fixed lower clip the omitted zeros cost \(k|\log t|/n\), giving the matching upper bound in the limit.
The sum of the two nonpositive projection logs is consequently \(o(n)\), as is each one.

For a prescribed nonshrinking \(M_z\), a different odd minimizer avoiding \(z\) gives the same output by (8).
Without such a minimizer every large odd sample of nullity \(k\) has that eigenvalue, while the even limit is finite.
For example, take one purely imaginary Gaussian upper law with unit second absolute moment, \(Q=x,\ D=0,\ C=-1,\ B=1\) and \(z=0\).
The skew matrices have minimum odd nullity one, every odd pseudoinverse is singular, and \(M_0\) is invertible even at the zero substitution.
This verifies the need for the distinction.
When \(M_z\) shrinks, its rank deficit is at least \(n\), and deleting the first column group and last row group of \(H_0\) leaves only \(M_z\) and zeros.
The border restores at most \(k\) dimensions, so (8) forces the extended value \(-\infty\) for large sizes of either parity.

The prescribed-level events give the planar statement by Fubini using rank-stratum measurability and clipped free logs.
The characteristic polynomial is nonzero for every sample, and (8) gives the same nonvanishing as a polynomial for the bordered numerator eventually.
The centered exponential estimate applies with degree \(O(n)\) and arbitrary sample coefficients.
Convergence in area on one disk to a finite almost-everywhere limit bounds the centering constants there.
Uniform exponential integrability then gives all finite local exponents on the same event using integer disks.
The distributional Laplacian gives vague convergence with weights \(1/(mn)\), full mass gives weak convergence, and bounded convergence gives the mean probability limit.
No uniform event over prescribed complex levels or different couplings is required.

### Source scope

The cited fixed results supply the needed inputs at the scopes below.
In particular the [sitewise decision](../../claims/Yin_C_F0385_v12.md#decision-sitewise-drift-reviewed) explicitly addresses the mixed-domain result in version 11.
For the affiliated identity I used the [recorded logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the checked statement of Haagerup and Schultz, Theorem 2.7, author edition pp. 7–8, in the cited Schur argument.
Injectivity excludes a shrunk subspace and gives finite denominator log by the affine theorem.
The logarithmic class therefore contains the inverse and the realization in the normalized matrix amplifications.
Each triangular shear is conjugate to its inverse, so multiplicativity makes its determinant one even when the middle factor has zero determinant.
The direct-sum trace gives (2) also at the extended value.
I found no missing source input in the candidate.
I checked the cited applications and the changes of scale, without re-auditing the original external proofs or every underlying theorem of the fixed Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0599_v1.md#statement) | All stated laws, fixed affine realization, trace, full sequence, coupling and level quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0599_v1.md#argument) | Entire proof of (1)–(9), including the auxiliary and individual-level assertions. |
| [Finding](#finding) | [Even prefixes](../../claims/Yin_C_F0599_v1.md#prefix) | Clipped comparisons at inherited scales and ordinary determinant law for fixed deletion count. |
| [Finding](#finding) | [Two trims](../../claims/Yin_C_F0599_v1.md#trims) | Starting scales, counts, losses and simultaneous almost-sure bounds. |
| [Finding](#finding) | [Even completion](../../claims/Yin_C_F0599_v1.md#completion) | All symmetry cases, panel and gap estimates, conditional tests and endpoint parity. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_F0599_v1.md#substitution) | Polynomial estimates for mixed edge laws, degree, conditioning and raw scaling. |
| [Finding](#finding) | [Odd border](../../claims/Yin_C_F0599_v1.md#border) | Minimum nullity, transversality, inverse, determinant signs and exact output. |
| [Finding](#finding) | [Two limits](../../claims/Yin_C_F0599_v1.md#limits) | Upper and lower bounds, weights, positive singular values and projection volumes. |
| [Finding](#finding) | [Levels](../../claims/Yin_C_F0599_v1.md#planar) | Prescribed levels, planar convergence, mean measures and coupling limits. |
| [Finding](#finding) | [Task scope](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Realization and pseudoinverse question only, without Task completion. |
| [Finding](#finding) | [Affiliated identity](../../claims/Yin_C_F0394_v1.md#proof) | Logarithmic class, Brown probability and normalized Schur weights. |
| [Finding](#finding) | [Affine theorem](../../claims/Yin_C_F0385_v17.md#statement) | Even dimensions, finite free log and injectivity in the nonshrinking case. |
| [Finding](#finding) | [Weak law](../../claims/Yin_C_F0397_v1.md#weak) | Fixed-polynomial weak singular law under the off-diagonal and diagonal hypotheses. |
| [Finding](#finding) | [Input powers](../../claims/Yin_C_F0393_v1.md#paths) | Sample singular tails at exponent one half. |
| [Finding](#finding) | [Singular transfer](../../claims/Yin_C_F0393_v1.md#proof) | Affine estimates for positive log tails. |
| [Finding](#finding) | [Block decomposition](../../claims/Yin_C_F0385_v15.md#blocks) | Shrunk rank loss, tight restriction and quotient, strict factors. |
| [Finding](#finding) | [Block weights](../../claims/Yin_C_F0385_v15.md#coupling) | Channel weighting and equality of free logs. |
| [Finding](#finding) | [Block proof](../../claims/Yin_C_F0385_v17.md#proof) | Fixed basis changes, trim hypotheses and thresholds. |
| [Finding](#finding) | [Old products](../../claims/Yin_C_F0186_v46.md#trims) | Two trim indices and bounded-multiplicity argument at ambient scale. |
| [Finding](#finding) | [Uniform free estimate](../../claims/Yin_C_F0195_v2.md#argument) | Small mass and log continuity on the compact segment of drifts. |
| [Finding](#finding) | [Mixed domain](../../claims/Yin_C_F0385_v11.md#statement) | Comparable prefixes, sitewise drift, input exceptions and output erasures. |
| [Finding](#finding) | [Low spaces](../../claims/Yin_C_F0385_v12.md#low) | Two-sided observations on the strictly expanding blocks. |
| [Finding](#finding) | [Sparse exclusion](../../claims/Yin_C_F0396_v1.md#spread) | Scalar off-support rows, sparse nets and small fixed residual. |
| [Finding](#finding) | [Row restrictions](../../claims/Yin_C_F0385_v11.md#regularization) | Ambient norm guard and deletion fraction. |
| [Finding](#finding) | [Principal volumes](../../claims/Yin_C_F0385_v9.md#trim) | Paired projected volume step given the two low-space margins. |
| [Finding](#finding) | [Border tests](../../claims/Yin_C_F0385_v17.md#targets) | Real supported outputs and one-site or two-site targets. |
| [Finding](#finding) | [Initial groups](../../claims/Yin_C_F0385_v17.md#start) | Strict gap, alternatives, scales and conditional independence. |
| [Finding](#finding) | [Regular ratios](../../claims/Yin_C_F0385_v17.md#regular) | True differences, projection, unprojected span and Cartesian resampling exponent. |
| [Finding](#finding) | [Nonaxial test](../../claims/Yin_C_F0385_v12.md#terminal) | Matrix-base detection with an active plane or oblique line. |
| [Finding](#finding) | [Ordered panels](../../claims/Yin_C_F0385_v5.md#return) | Fixed-height comparison, ordered law and small rank deletions. |
| [Finding](#finding) | [Axial forms](../../claims/Yin_C_F0385_v14.md#forms) | Exact signed forms and fixed changes of bases. |
| [Finding](#finding) | [One-site test](../../claims/Yin_C_F0385_v14.md#one-site) | Real output spaces and quaternionic pairs. |
| [Finding](#finding) | [Two-site test](../../claims/Yin_C_F0385_v14.md#two-sites) | Alternating dimensions, multiplicities and cross targets. |
| [Finding](#finding) | [Inverse blocks](../../claims/Yin_C_F0396_v1.md#statement) | Native-to-ambient ratio, count and row hypotheses, sparse independent sources and last panel. |
| [Finding](#finding) | [Terminal bound](../../claims/Yin_C_F0385_v17.md#return) | Summability, successful initial group and remaining log cost. |
| [Finding](#finding) | [Scalar sublevels](../../claims/Yin_C_F0186_v31.md#product-polynomial-sublevel) | Product bound, including the uniform pair used for the density case. |
| [Finding](#finding) | [Centered exponentials](../../claims/Yin_C_F0506_v1.md#statement) | Determinant polynomials of linear degree growth with arbitrary coefficients. |
| [Finding](#finding) | [Area criterion](../../claims/Yin_C_F0506_v1.md#limit) | Convergence in area to every finite local exponent. |
| [Finding](#finding) | [Compact cutoffs](../../claims/Yin_C_F0510_v1.md#centering) | Distributional Laplacian and full-mass weak convergence. |
