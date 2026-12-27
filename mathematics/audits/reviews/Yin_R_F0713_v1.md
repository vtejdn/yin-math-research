---
author: Yin
---

# Independent review of the Moore–Penrose limit for sums of signed arrays

<a id="finding"></a>
## Scope and verdict

At 2026-12-27T07:15 UTC a separate Codex reviewer for Yin checked the entire [candidate of 2026-12-27T07:09](../../claims/Yin_C_F0709_v1.md#decision-signed-sums-candidate), including the example.
The reviewer had no part in proof development and received the fixed candidate, its mathematical inputs and the review instructions in isolation.
No development discussion, author defense or prior review finding entered the check.

**Verdict.** The proof establishes the stated weak convergence in probability, convergence of the mean measures and all the stated centered potential limits.
I found no mathematical gap requiring repair.
The conclusion covers fixed finite summand counts, arbitrary deterministic real unit coefficient vectors varying with size, and singular finite denominators.
The broader Axis B questions concerning unrestricted arrays, almost sure convergence and eventual invertibility are outside this finding.

### Conditional laws and the reference choice

For a fixed edge let \(x_\ell\) be the summand entries in matrix normalization and \(w=\sum c_\ell x_\ell\).
Independence and centering cancel the mixed second moments, leaving \(1/n\) on each strict upper edge.
For \(b\) terms,
\[
 |w|^2{\mathbf{1}}_{|w|>\eta}
 \le b^2\sum_\ell |x_\ell|^2{\mathbf{1}}_{|x_\ell|>\eta/b},
 \qquad
 \min(|w|^2,1)\le b^2\sum_\ell\min(|x_\ell|^2,1).
\]
The first bound uses a largest summand and the second applies also on the diagonal.
Class selection from all the diagonal data preserves strict upper independence.
The conditional averages of the truncated diagonal squares vanish by the finite diagonal reduction, also for the shifted summands since their finitely many shifts tend uniformly to zero after reassignment.
Fixing signs, a maximizing index for each letter and positive limiting class proportions takes further subsequences on each admissible diagonal path.
The bound \(|c_{j1}|^{-2}\le b_j\) is uniform there and requires no convergence of the coefficients.
Unitary conjugation respects the Moore–Penrose inverse and gives similar finite outputs.

### Algebra and comparison

On each class the substitution with \(U_j/c_{j1}\) and zero extra auxiliary matrices reproduces the reference substitution exactly, also after flipping.
In particular its inverse blocks and the local positive words for \(e_s\) have bounded expressions in the enlarged list.
Even if the reference sign is positive, a nonzero drift from the other components is allowed because the selector argument only uses small drift perturbations of both orientations.
The corner identifications persist since their two compositions still equal the respective selectors and each additional noise accepts every source class.
For example \(h_{1s}Mg_{t1}\) transports a map \(M\) from the selected input of class \(t\) to the selected output of class \(s\) back to class 1, with inverse multiplication by \(h_{s1},g_{1t}\).

For a general enlarged direction the identity \(\mathsf D_\lambda\mathsf T_\lambda=p_\lambda\) inserts the reference direction on the left.
This leaves the new map inside \(R^0\mathsf T_\lambda h_{\lambda1}\widehat C_{11}g_{1t}\), so both marks can still use the same summand with cost \(c_{j1}^{-2}\).
The outer maps after the indicated flip begin with \(e_\lambda\), while the middle map and its flip have local expressions through \(e_\lambda\) ending in \(F_\lambda\).
For a terminal block \(T'\) in the forcing test, \(T'\mathsf D_{t\lambda}\) is an input path from \(\lambda\) to itself.
Thus \(T'p_t=(T'\mathsf D_{t\lambda})e_\lambda\mathsf T_{\lambda t}\) has the required expression even for bare inverse blocks at \(\lambda\).

The finite module argument applies before specialization to all the allowed words, including the unit in the corner.
It bounds the expansions of the finitely many products and flips needed for the comparison.
A maximum-volume sublist then bounds their numerical coordinates by replacement, without any estimate for inverse coordinates on arbitrary matrices.
This distinction permits vanishing generators and changes in dimension.
The representation on the doubled plus inputs and its transpose after the anti-involution recover both orientations through the invertible \(J_*\).
Both ball comparisons use only fixed numbers of subblocks, transposes and terms with bounded coefficients.

On the real class-invariant complement the transpose of \(\Pi_s^0 V_{j\ell}^0\Pi_t^0\) exchanges the endpoints and contributes exactly \(\sigma_{j\ell}\).
The kernel exclusions kill the completion terms there.
The center therefore uses every summand, with positive logarithmic tails controlled separately for each.
Identity diagonal changes leave the active diagonal copies evaluated on \(W\) and leave the constant diagonal blocks independent of level.
The retained lower tails and volume thus use fixed pencils on the sums.
The complementary permutation count still permits only \(O(1+\dim E)\) level-dependent complementary entries and inverse factors.
Pairing the sites costs the same volume factor on both sides.
The numerical basis never enters the level formulas, and the extra scalar denominators are level independent.
Consequently the inverse polynomial admits the stated sublinear clearing degree, while the cleared physical determinants and cofactors have degree \(O(n)\).
With no active channels the empty comparison already gives the required scalar ambiguity.

### The two sampling arguments

The actual transposed system differs from the auxiliary one by (4), with the sign shown there since the diagonal shifts were already included in the drift.
Each difference has sublinear rank and its range on the ordinary square lies in the median and endpoint translations.
Using the omitted columns of every summand and their conjugates covers the remaining terms, regardless of the norms of the solutions.
The uniform nullity estimate for the actual pencil on \(W\) thus suffices for the doubled system as well.
The transverse border uses the true kernel width throughout.

On a changed edge write \(u\) for the increment of \(X_{j1}\).
Then \(\bar u=\sigma_{j1}u\) and the two blocks in the physical variation are \(uA_{j1},\bar u A_{j1}\).
The scalar lower bound and the least stretch of the grouped drives concern \(u\).
The prescribed responses give \(A_{j1}K^+ A_{j1}\) and \(A_{j1}^{\mathsf T}K^- A_{j1}^{\mathsf T}\) in the two blocks of \(N_{j1}K N_{j1}\).
Both carry \(c_{j1}^2\), as required by the reference factorization.
The remaining sign in the leaf scalar cancels on multiplication by \(\sigma_{j1}\).
This also checks negative reference coefficients.

Both cuts can use only the selected summand because the other summands have independent records.
The diagonal partition stays fixed, and the median test of both candidates is local to the changed edge.
The reverse estimate is used under the original product law before selecting successful sections.
In particular the fresh rectangle retains all its independent entries when the extra selection conditions are dropped for the upper bound.
The changed records lie outside it and the bound \(C/(n b_n)\) per prescribed pair with its old mark is unchanged.
The full list of scalar arrays enters the positive observation theorem, which assumes bounded substitutions, inverses and expressions and permits zero noise matrices.
The source projection identity above is what permits the operator estimate without the probes in the translations.

The class maps and the direction coefficients are fixed throughout equal-width exchanges.
Only the primary rows and columns vary, so each cofactor term meets at most \(2d h_2\) affected positions for channel order \(d\).
The height and Gaussian arguments retain their degree bounds.
The two exterior maps preserve the orientation groups, so the opposite group appears in each differentiated weight, including for shared variables.
The resulting relative derivative bound on \(X^{\rm act}\) applies to both endpoint choices by reversal.

Individually, the additional matrices are scalar multiples of the original noises and every drift addition is in their span.
The reference noises already recover the full individual list.
This gives the fixed corner inclusions for both slots, taking the flip before the minus transpose.
The stack theorem therefore applies on \(W\) with its own preparation and simultaneously over the enlarged bounded lists.
No independence between this preparation and the first one is needed.

### Compression, limits and example

Taking class projections and conjugates costs at most a fixed dimension factor.
The final isometry preserves both the class decomposition and real transpose, and the physical source calculation gives the compression of \(X^{\rm act}\) as \(Z\).
The constant complementary square has sublinear nullity, giving the initial rank hypotheses since the initial site count is \(n-o(n)\).
The rank-\(2a\) bound transfers by the rectangular determinant identity with both slots halved.
The stack estimate pays \(o(n)\) down to logarithmic rank and the remaining cost is \(O((1+n/(\log n)^6)\log n)=o(n)\).

In the comparison up to a common scalar the logarithm is divided by \(n\), giving \(m U_{\mu^{\rm Br}_{R_\infty}}\).
The kernel estimate gives uniform local \(L^2\) bounds after subtracting the unit disk averages.
Convergence in area to a finite function therefore forces the residual scalars to be bounded and yields local \(L^1\) convergence after the same scalar adjustment.
Applying the Laplacian and dividing by \(2\pi m\) recovers the empirical probabilities with full limiting mass.
The conditional subsequence argument and dominated convergence of conditional error probabilities return the conclusion to the one-size laws under every coupling.
Bounded continuous tests give the claim for means.
Continuity and boundedness of the centered kernel in each disk norm then give convergence in probability and every stated positive moment.

In the example either defect map \(z\mapsto\sigma\bar z-z\) has real kernel dimension one.
A diagonal phase leaves two nonzero perpendicular directions, so conditioning on one fair sign leaves distinct defect values for a suitable choice of the other sign.
The mismatch sum outside any sublinear deletion is at least half the number of surviving edges.
This excludes the finite diagonal criterion even though the original negative-sign defect has Hilbert–Schmidt norm \(2e^{-n^2}\sqrt{n-1}\).
Odd skew-symmetric matrices are singular and the free semicircular denominator has zero kernel by atomlessness.

**Source scope.** I checked the fixed project inputs at their uses and found no missing source dependency for this extension.
The underlying results are accepted at the scopes below, with the linked definitions of the varying algebra and observation tests checked where needed.
This review does not repeat the underlying literature audits or establish completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Independent sums](../../claims/Yin_C_F0709_v1.md#statement) | All limits under the stated deterministic unit vectors and signed summand hypotheses. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_F0709_v1.md#argument) | Complete deduction including reduction to reference coordinates and actual finite inverses. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0709_v1.md#algebra) | Bounded word lists, reversal and both reference marks. |
| [Finding](#finding) | [Center](../../claims/Yin_C_F0709_v1.md#center) | Two orientations, determinant maximum, volume and spectral degrees. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0709_v1.md#sample) | Both cuts, positive products and the derivative estimate. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0709_v1.md#limit) | Common exclusions, rank transfer and all limit modes asserted. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0709_v1.md#example) | Four-point law, obstruction after phases, defect size and odd denominators. |
| [Finding](#finding) | [singular evaluations](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Axis B conventions for singular finite evaluations and the narrower conclusion here. |
| [Finding](#finding) | [fixed affine realization](../../claims/Yin_C_F0698_v1.md#statement) | Fixed output size, free injectivity, and the two inverse conventions. |
| [Finding](#finding) | [independent Hermitian triangular arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Mutual independence within size, variance and both truncation conditions. |
| [Finding](#finding) | [finite diagonal criterion](../../claims/Yin_C_F0701_v1.md#statement) | Exact rank hypothesis and deterministic sign selection for the summands. |
| [Finding](#finding) | [probability and centered conclusions](../../claims/Yin_C_F0703_v2.md#statement) | Precise modes and normalizations carried over from the finite-label statement. |
| [Finding](#finding) | [conditional partition reduction](../../claims/Yin_C_F0701_v1.md#reduction) | Diagonal conditioning, reassigned classes, signed increments and return to one-size laws. |
| [Finding](#finding) | [single-class selector construction](../../claims/Yin_C_F0694_v1.md#selectors) | Reference idempotents with arbitrary small drifts and bounded substitution blocks. |
| [Finding](#finding) | [empty comparison](../../claims/Yin_C_F0627_v1.md#assembly) | Determinant comparison without any active copy. |
| [Finding](#finding) | [determinant comparison with site classes](../../claims/Yin_C_F0707_v1.md#statement) | Objects and hypotheses in the comparison to be extended. |
| [Finding](#finding) | [identifications (3)–(4) between active coordinates](../../claims/Yin_C_F0707_v1.md#selectors) | Identifications by the reference inverse pairs on the enlarged corners. |
| [Finding](#finding) | [paths with assigned endpoints](../../claims/Yin_C_F0707_v1.md#paths) | Changing the noise alphabet and retaining composability and reversal. |
| [Finding](#finding) | [invertible direction and reverse](../../claims/Yin_C_F0694_v1.md#words) | Local reference construction and inverse on the selected spaces. |
| [Finding](#finding) | [class factorization](../../claims/Yin_C_F0707_v1.md#directions) | Factorization through one designated class and the terminal source identity. |
| [Finding](#finding) | [finite word argument](../../claims/Yin_C_F0694_v1.md#lists) | Polynomial expansions for a fixed alphabet despite numerical rank losses. |
| [Finding](#finding) | [common site comparison](../../claims/Yin_C_F0703_v2.md#limit) | Combining two preparations and passing back through conditional laws. |
| [Finding](#finding) | [two orientations of the center](../../claims/Yin_C_F0707_v1.md#determinant) | Auxiliary doubling, faithful pair of representations and ball conversions. |
| [Finding](#finding) | [complementary counts](../../claims/Yin_C_F0707_v1.md#minors) | Constant diagonal levels and the exceptional row count. |
| [Finding](#finding) | [tail and volume calculation](../../claims/Yin_C_F0707_v1.md#tails) | Separate coefficient and diagonal tails and the cancellation of volume factors. |
| [Finding](#finding) | [level bounds](../../claims/Yin_C_F0707_v1.md#levels) | Degree of the inverse polynomial and the level-independent scalar ambiguity. |
| [Finding](#finding) | [physical equations (10)–(11)](../../claims/Yin_C_F0707_v1.md#observations) | Compression of the actual inverse, transpose error and order of the bilinear factors. |
| [Finding](#finding) | [ordinary sites and both cuts](../../claims/Yin_C_F0703_v2.md#sites) | Exposure and eligibility on a single reference entry law. |
| [Finding](#finding) | [ordinary nullity estimate](../../claims/Yin_C_F0626_v1.md#variables) | Uniform sublinear nullity on the fixed factors before adding the transpose error. |
| [Finding](#finding) | [initial inverse and source calculation](../../claims/Yin_C_F0703_v2.md#directions) | Class sources, omitted ranges and allowed translations. |
| [Finding](#finding) | [positive observation estimate](../../claims/Yin_C_F0706_v1.md#statement) | Varying coefficient hypotheses and observation on bounded products. |
| [Finding](#finding) | [two-leaf prescription](../../claims/Yin_C_F0706_v1.md#responses) | Local identity responses and unconditioned reverse averaging. |
| [Finding](#finding) | [two-order observation](../../claims/Yin_C_F0703_v2.md#primary) | Both ordered responses with the scaled channel matrix and normalized edge drive. |
| [Finding](#finding) | [operator test on the leaves](../../claims/Yin_C_F0706_v1.md#operator) | Source projection condition including the bare inverse blocks. |
| [Finding](#finding) | [the disk and probe transfer](../../claims/Yin_C_F0703_v2.md#disk) | Degree controls, width, positive sections and the two choices of translations. |
| [Finding](#finding) | [coefficient calculation](../../claims/Yin_C_F0703_v2.md#derivative) | Relative estimates including the flip and either choice of endpoint. |
| [Finding](#finding) | [stack estimate](../../claims/Yin_C_F0705_v1.md#statement) | Simultaneous stack bound for the fixed realization evaluated on the sums. |
| [Finding](#finding) | [unchanged individual algebra argument](../../claims/Yin_C_F0694_v1.md#fixed) | Individual stable corner for both slots, including the transposed minus component. |
| [Finding](#finding) | [the ordinary estimates](../../claims/Yin_C_F0627_v1.md#ordinary) | Positive tails of the separate arrays and retained singular products on the sums. |
| [Finding](#finding) | [two rank reductions](../../claims/Yin_C_F0690_v1.md#statement) | Derivative test, transfer at fixed rank and reduction of the sublinear ranks. |
| [Finding](#finding) | [centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Local integrability, recovery of the probability and local norm convergence. |
| [Finding](#finding) | [off-diagonal median condition](../../claims/Yin_C_F0701_v1.md#off) | Necessity of a sublinear total mismatch outside omitted sites. |
