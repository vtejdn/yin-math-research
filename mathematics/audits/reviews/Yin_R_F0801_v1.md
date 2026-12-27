---
author: Yin
---

# All-size convergence in probability for a fixed Moore–Penrose realization

## Finding

At 2026-12-27T18:38 UTC an isolated Codex reviewer for Yin checked the whole statement, argument and example of [Yin_C_F0797_v1](../../claims/Yin_C_F0797_v1.md#statement), at the [candidate decision](../../claims/Yin_C_F0797_v1.md#decision-full-probability-limit-candidate) of 2026-12-27T18:29.
The reviewer had no part in developing the proof and received the fixed candidate, its specified mathematical inputs and the scope of the review, without development discussions, author defenses or prior review findings.

**Verdict**

The proof establishes (1), weak convergence of the means and (2) for the stated arrays and each fixed realization.
The example establishes divergence of the ordinary unit disk averages along odd sizes.
I found no unresolved mathematical or source issue in these uses and no repair requiring a further check.
I checked the cited results at their applications, including the constructions responsible for uniformity.
I used the proved inputs at those scopes without re-auditing every earlier proof or the original proofs of external theorems.
This finding leaves open the almost-sure and realization-independence questions and does not assess completion of either Task.

### The two evaluations and the diagonal path

The strict upper expression in the claim is \((n-1)/(2n)\) times (L-off) in the input model for \(n>1\).
Independence within each size includes the real diagonal entries.
For a fixed tolerance, the probability of a weak-metric error uses just one size since the limit is deterministic.
We can therefore put the sizes on a product space.
From any size subsequence take a deterministic further subsequence with summably small expected truncated diagonal averages.
Then \(t_n=n^{-1}\sum_{i,j}\min(1,|W_{j,ii}|^2)\) tends to zero almost surely.
Omitting sites with some diagonal larger in modulus than \(t_n^{1/4}\) costs at most \(n\sqrt{t_n}\) sites eventually, with none needed at zero.
Along such a fixed path the original diagonal data themselves satisfy the deterministic version of (D-trunc).
All conditional upper laws are unchanged.

The inverse of \(Q(W)+F_0\) is \(Q(W)^\dagger+F_0^*\).
The two projections kill the extra summand and leave the Moore–Penrose term unchanged, proving the characteristic determinant identity for the original sample.
The [singular limit](../../claims/Yin_C_F0477_v1.md#arrays) at the injective free denominator gives equal kernel dimensions \(o(n)\).
At the free point, a shrunk coefficient subspace of \(Q\) would give a kernel by trace dimension.
Thus the [finite free logarithm criterion](../../claims/Yin_C_F0385_v15.md#statement) and [affiliated Schur identity](../../claims/Yin_C_F0394_v1.md#proof) apply.
In particular the affiliated output lies in the logarithmic class and its Brown probability has finite positive logarithmic moment, using the [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [Haagerup–Schultz, Theorem 2.7 as cited in the Schur argument](../../claims/Yin_C_F0394_v1.md#proof).
The [free flag identity](../../claims/Yin_C_F0418_v6.md#generic) uses fixed-level auxiliary evaluations and entails no invertibility assumption on a physical principal restriction.
With no active copies the sum of inverse terms in the separate-factor comparison is empty, giving the required area conclusion up to constants already.

### Bounds as the deleted fraction decreases

For the fit, put \(H_j=\operatorname{diag} h_j\) and \(F_j=\sigma_j(W_j^\circ)^{\mathsf T}H_j-H_jW_j^\circ\).
The [complex-entry fit](../../claims/Yin_C_F0762_v1.md#fit) justifies using the coefficient construction beyond line-supported laws.
Subtracting the fitted diagonal gives exactly
\[
 H_j V_j H_j^{-1}+
    (F_j-(\sigma_j-1)H_j C_j)H_j^{-1}
       =\sigma_j(W_j^\circ)^{\mathsf T}-\sigma_j C_j .
\]
The shifted drift then restores the reassigned diagonal in both orientations, since \(B_j=\sigma_j A_j^{\mathsf T}\).
The level-independent coefficients here are the scalar site data in (4), including the scalar remainders.
The channel factors in (3) can depend on the level.
For fit cutoffs above \(n^{-2}\) the \(Y\)'s are the original differences with expected squared column norms at most four.
For the other cutoffs the residual of norm at most one plus entries bounded by the sign-group size divided by \(n\) gives a uniform operator bound.
The rows of \(P\) are identity rows or have norm bounded by the maximum-volume estimate \(O(1/B_n)\) with \(B_n\to\infty\) at each fixed allowance.
The fixed-fraction argument gives vanishing fitted shifts and ranks within the specified fraction, without requiring the failed endpoint count itself to be sublinear at a fixed stage.

The [order of choices](../../claims/Yin_C_F0792_v1.md#order) allows the profile extension constants to be fixed before the trace losses, and these before the domain and fit losses.
For a profile with \(\sqrt{T_{ii}}\,|f_i|\le C\) the unweighted bound \(2C\) holds outside the sites with \(T_{ii}<1/4\).
The trace loss makes their fraction smaller than the extension tolerance, so the projected center is bounded everywhere.
In the notation of the successive matrix estimate, its column bound uses \(\|X_{l-1}^{1/2}T_{l-1}^{-1/2}\|\) and the preceding column energies on separated terms.
Grouping all pair records with the same smaller endpoint changes only its row and column in each raw matrix.
The [limit for arbitrary laws](../../claims/Yin_C_F0782_v1.md#laws) applies to these boundedly many separated terms by joint quantization of the pair functions and convergence of the rescaled lists at each fixed size.
The silent correction terminates after at most one more increment than the number of flag layers, and at the common anchor the last weights are bounded below.
The ordinary correction therefore stays bounded in its original formula, even when conversion to individual paths has polynomial cost.
Its right factor \(I-e^-\) and left support \(e^-\) make its diagonal blocks zero.
The resulting inverse correction is a finite triangular sum.

The ordinary mask omits the prescribed \(D_0^c\), the two prospective pools and the sublinear omission.
A small profile weight alone does not remove a site from it.
The [two-pool estimate](../../claims/Yin_C_F0789_v1.md#statement) allows the eligibility fraction to depend just on the bounded row dimension and the small-pool target loss.
On \(|D_2|\ge 3n/4\), a set of at most \(\chi_0n\) unavailable sites has density at most \(4\chi_0/3\).
For each fixed positive prospective fraction, sampling therefore costs at most \(3\chi_0\) of each pool with high probability, also over the linearly many possible anchors by the exponential bound.
This uses the sparse sets defined without the pools for each anchor.
Thus the trace and profile bounds need no dependence on the decreasing pool size.
The terminal indices, fixed lists and their products precede the choices of packet and response sizes.

On a fixed regular compact the least weighted monomial in each substitution determinant dominates uniformly over the unit phases.
The small shifts preserve that margin.
The finitely many sign patterns allow common regular exclusions or passage to a constant pattern.
Maximum-volume interpolation on scalar rows, including rows indexed by site pairs, has coefficients of modulus at most one.
The actual algebra dimension can drop.
The bounded product and flip expansions still hold by polynomial generation and use only boundedly many selected local denominators.
No inverse of an ill-conditioned list of channel values enters the estimates.
These facts give fixed norm, length and degree bounds for the determinant at all stages.
For each fixed stage, finite-dimensional measurable choices and integration over the finitely many sheets give vanishing exceptional area in probability from the prescribed-level result.
One can start stage \(j\) late enough that its shifts, rank and area errors beyond the prescribed losses exceed \(1/j\) with probability at most \(1/j\).
This use of the subsequence criterion needs no rate in (L-off).

### The same inverse in both rank estimates

Use the full bordered three-group inverse in the ordered estimate.
In the [border equations](../../claims/Yin_C_F0621_v1.md#border) the Gaussian tests are on two spaces of the actual kernel dimension.
Transversality holds conditionally almost surely, including the vacuous zero-width case.
The last source vanishes in the upper triangular order.
In the unbordered equations the last unknown lies in \(L\), and the first source is perpendicular to \(K\) on the retained inputs.
Indeed for each scalar multiplier \(D_t\), the inclusion \(D_t^*(\mathcal K+\mathcal L)\subset E\) puts \(D_t E^\perp\) perpendicular to both site images.
Conversely the extraction sends kernel terms into \(E\).
Thus the [middle solution](../../claims/Yin_C_F0628_v1.md#middle) differs from the completed inverse only by the kernel term, which vanishes after extraction and projection.
This proves (5) with no invariance assumption on \(E\).

The same argument with the full direct profiles removes all completion corrections from the free square, including its constant rows and columns.
For a scalar rank remainder \(L_0\) it suffices to include the ranges \(D_t\operatorname{ran}L_0\) from the output profiles.
Right multiplication cannot enlarge them.
The number of profiles stays bounded, so conjugation closure and adjustment of the codimension modulo four still leave \(\dim E=o(n)\) in probability.
The complementary square has sublinear nullity by triangularity on the constant layers, the rank of the completion correction and the added \(O(\dim E)\) coordinates.
On \(\ker Z\), \(A^{-1}\kappa\) is injective with image in that complementary kernel.

For the ordered test the site dimension is \(n\), the channel order is \(a_*\) and the rank bound is \(2a_*\) per summand.
Each tested compression has rank at least \(\operatorname{rank}Z=a_*n-o(n)\) since \(E^\perp\) is contained in every domain.
This gives both rank hypotheses, even for one active coordinate.
Both new endpoints use their own current mask and older endpoints keep theirs.
The estimate with \(H=\exp(400g_0)\) applies before tying the site variables together, including at zero polynomial norm.
Substituting \(UF_\tau U^{\mathsf T}\) for each constituent of the same direction preserves transpose, norm and rank.
The rectangular determinant identity then bounds the summed maximum on \(Z\).

For the [stack statistic](../../claims/Yin_C_F0705_v1.md#statement) the site dimension is now \(N=n-\dim E\), still with \(a_*\) channels.
Use both half-weighted slots per summed direction, with the same channel similarity acting after multiplication into \(Z\).
Their individual memberships follow by the active selectors and by flipping before taking the transposed minus component.
Conditional on diagonal data and prospective pools the scalar unit profiles are deterministic, with bounded count and coefficients.
The exterior argument uses only zero-diagonal columns and the original bounded diagonal terms on the unexcluded rows.
The stack's initial omission precedes its Gaussian tests.
The simultaneous further-compression conclusion therefore allows the later masks and range exclusions.
For \(0<k=o(n)\), the dyadic costs down to logarithmic rank are \(O(k\log(en/k)+C_n m_n)=o(n)\).
The last cost is \(O((1+g_0)\log n)=o(n)\), using the bound at \(2a_*\).
At \(k=0\) the maximum is one.
This proves (6) at the sublinear ranks needed below.

### The determinant comparison

The center expansion uses the original regular square first, then the common real compression.
The formula \(S'_k\Pi=R'_k S^a\Pi\) and its flip give (7).
The scalar remainder ranges were excluded after the output change, so the two components are exactly \(D^0\) and \((D^0)^{\mathsf T}\).
The separated factors stay on the appropriate sides of each site matrix.

For the zero-diagonal letters one can choose \(\epsilon_n\downarrow0\) with vanishing normalized tail expectation by (L-off).
The variance of the normalized sum of truncated upper squares is \(O(\epsilon_n^2/n)\) by independence.
Thus the squared Hilbert–Schmidt norms divided by \(n\) tend in probability to one and are bounded along a further almost surely successful subsequence.
The same boundedness holds for the site coefficients by the fit estimates and bounded separated factors.
For \(s=o(n)\) positive, concavity gives the bound \((s/2)\log(1+O(n)/s)=o(n)\) for their leading positive logarithms.

The ordinary cutoff in a copy of order \(p_i\) is \(u_i+\lceil400p_i^2\log n\rceil\) on the ordinary compression with \(u_i=o(n)\) deleted directions per side.
That compression can include the reassigned axes among its deletions.
The decreasing singular values \(s_j\) on the full reassigned copy and \(t_j\) on the compression satisfy \(s_j\ge t_j\ge s_{j+2u_i}\).
The lower comparison retains the negative tail bound and the upper one costs only leading positive logs and a sublinear number of retained logs.
This gives the same log product up to \(o(n)\) after enlarging the cutoff.
On the plus diagonal layer the input change is identity, and the output has bounded inverse and determinant of modulus one by the complementary idempotents and unit phases.
After singular-value replacement, multiplication by these changes preserves the volume and both tails.
Zero extension of the final compression costs at most \(2p_i\dim E\) in rank.
The upper entries still have the positive tail bound, so the finite triangular inverse of the repaired matrix has it too.
This justifies applying the two interlacing estimates to the represented center.

With \(N'=N/2\) the comparison uses even site order \(N'=\lfloor n/2\rfloor-o(n)\) and representation order \(2a_*\).
It can use \(\lfloor n/2\rfloor\) as size parameter on each parity subsequence.
The input algebra tensored with \(M_2\) has bounded dimension and bounded structure constants, unit, representation and anti-involution in a maximum-volume basis.
The plus representation and its transpose after the anti-involution detect both orientations.
Both the paired center and \(J_*\) are fixed by the flip, so left multiplication of the center by \(J_*^{-1}\) gives the required symmetric element for the induced anti-involution.
The polynomial identity on units is applicable because represented forward matrices remain upper triangular in the original flag order.
The evaluated determinant at the center is nonzero off the spectral exceptional set.

Completing an inserted matching to a permutation costs at most \(2p\dim E\) entries meeting exceptional axes.
The total downward displacement bounds the number of strictly upward steps by \(2(d_0-1)p\dim E\).
The remaining complementary entries are on constant diagonal layers because the free active square was subtracted.
Consequently the inverse minor degree and number of level-dependent complementary entries are each at most \(2d_0(1+p\dim E)\).
The determinant line degree is \(O(k)\) for rank \(k\) per coefficient by fixed channel order and bounded list size.
Both ball conversions cost only fixed rank and radius factors, hence \(o(n)\) in logarithms by these degree bounds.
The retained represented log volume is \(\log\Sigma-N'\log|\det J_*^+|+o(n)\), and the same factor with the opposite sign comes from undoing the polynomial normalization.
The uniform comparison therefore gives (8) at a rank covered by (6).
The argument uses the tail bounds uniformly on the good sets and requires no fixed numerical algebra basis across levels.

### Removing the scalar

The inverse polynomial uses the original reverse list ball, fixed as a domain of coefficient variables across levels and sheets.
The basis chosen only for the comparison is absent from it.
The preceding count gives common clearing and numerator degrees \(O(1+\dim E)\) for its coefficient vector.
The [algebraic norm bound](../../claims/Yin_C_F0506_v1.md#statement) allows the vector space, its norm and the coefficients to vary with size.
Applying it to numerator and denominator gives one scalar \(b_n\) for \(n^{-1}\log B_*\) on this compact.
The \(O(1+k)\) clearing for the perturbed completed determinant concerns the original \(N_z\) with the increment pulled back, after factoring out the changes.
There are at most \(O(k)\) increment entries per contributing minor, with the other entries affine in the level.
The extra site determinants have modulus one, which suffices for the absolute logarithms.

Write \(\beta=-\log|\det U_M^f|-\log|\det V_M^f|\) for the fixed one-site changes and \(\ell\) for a free log determinant with normalized trace in its own order.
Then \(n^{-1}\log|\det A|=-\beta+n^{-1}\log|\det(Q(W)+F_0)|+mU_{\mu_n}\), while \(mU_\mu+q\ell(Q(s))=\beta+\sum_i p_i\ell(M_i(s))\).
Since only active copies contribute to \(\log\Sigma\), the scalar in (9) is
\[
 b'_n=\frac1m\left(b_n+q\ell(Q(s))
     -\sum_{i\ {\rm constant}}p_i\ell(M_i(s))
     -\frac1n\log|\det(Q(W)+F_0)|\right).
\]
Its terms need no individual moment control.

On the countable exhaustion the auxiliary draws can share the original arrays.
A further subsequence gives almost sure convergence of all the area and rank errors for each fixed compact.
On the common set of positive area the difference of any two resulting constants tends to zero by the triangle inequality in measure.
One sequence of constants thus works in local area.
The kernel \(\log|z-y|-\log^+|y|\) is continuous into each finite disk \(L^v\) by local translation continuity and tends uniformly to zero there at infinity.
Subtracting the unit disk mean preserves this boundedness and continuity by using a disk containing both disks.
The uniform centered \(L^2\) bound forces the remaining means after subtraction of \(b'_n\) to stay bounded, since divergence in modulus would contradict convergence in measure to the finite almost everywhere potential.
Local uniform integrability gives \(L^1_{\rm loc}\) convergence.
The Laplacian divided by \(2\pi\) gives vague convergence with the correct mass, hence weak convergence.

Only the original spectral measures enter the weak-metric error.
The conditional subsequence conclusion therefore descends from the enlarged experiment, and bounded convergence of the conditional error probabilities gives the assertion for the original marginal laws.
The auxiliary schedules need only be chosen on each fixed diagonal path.
Bounded tests give convergence of the means.
Continuity and boundedness of the centered kernel give convergence in probability of each indicated norm error and convergence of every fixed positive finite moment.

### The odd sizes

The third upper magnitudes are bounded by \(d_n^{-1/2}\) since \(p_n\le1/2\).
All three letters have the required independence, variances and tail limits.
The two first-letter directions are distinct even as unoriented lines.
On the first half neither choice of sign gives unit ratio one.
A triangle of successful pairs would force the common ratio to equal its square, so each failed pair can cover at most \(\lfloor n/2\rfloor-2\) triangles and a positive fraction of pairs must fail.

In odd order the real skew matrix has determinant zero, and each order \(n-1\) principal reduction modulo two is identity plus the all-ones matrix, invertible since the latter squares to zero in even order.
The kernel is therefore one-dimensional with a real unit generator \(u\).
The real off-diagonal row sums in absolute value are at most \(\sqrt n e^{-2n^2}\), giving the two bounds on \(u^{\mathsf T}W_1u=\alpha\).
Testing the first equation against \(u\) fixes \(y_3=\alpha^{-1}uu^{\mathsf T}f\), and the second fixes \(y_2=W_3(f-y_3)\).
The remaining equation is solvable in \(u^\perp\), so the minimum norm solution gives these components as well.
At the free input the third component vanishes by injectivity of \(s_2\).
In the finite output the trace correction has magnitude at least \(e^{n^2}/4\), dominating the polynomially bounded remainder.
The resulting eigenvalue lower bound gives a normalized disk average at least \((n^2-\log(8n))/n-(n-1)/(2n)\), since every other eigenvalue contributes at least \(-1/2\) before normalization.
This proves the claimed divergence independently of the centered conclusions.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [All dimensions](../../claims/Yin_C_F0797_v1.md#statement) | Fixed affine realization, both evaluations, all one-size limits and quantifiers. |
| [Finding](#finding) | [Original completion](../../claims/Yin_C_F0797_v1.md#argument) | Conditional subsequences, exact Schur complement and paired expansion. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_F0797_v1.md#uniform) | Variation of the losses on a fixed compact and measurable passage to area. |
| [Finding](#finding) | [Common compression](../../claims/Yin_C_F0797_v1.md#compression) | Kernel and residual ranges, physical source equations and complementary dimensions. |
| [Finding](#finding) | [Rank estimates](../../claims/Yin_C_F0797_v1.md#rank) | Ordered endpoints and the two reductions with summed directions. |
| [Finding](#finding) | [Paired determinant](../../claims/Yin_C_F0797_v1.md#center) | Coefficient and represented tails, grouping, polynomial degrees and comparison. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0797_v1.md#area) | Field degrees, scalar, exhaustion, descent and centered moments. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0797_v1.md#example) | Entry laws, triangle obstruction, odd kernels, finite solution and disk average. |
| [Finding](#finding) | [Operator scope](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed realization and normalized traces only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, Lindeberg and diagonal conditions only. |
| [Finding](#finding) | [Diagonal selection](../../claims/Yin_C_F0722_v1.md#diagonal) | Initial conditional subsequence and exceptional axes. |
| [Finding](#finding) | [Physical flags](../../claims/Yin_C_F0628_v1.md#statement) | Three groups, active copies and original completion. |
| [Finding](#finding) | [Volume identities](../../claims/Yin_C_F0627_v1.md#assembly) | Free and finite normalizations and the empty list. |
| [Finding](#finding) | [Ordered estimate](../../claims/Yin_C_F0796_v1.md#statement) | Original inverse, split directions and derivative domains. |
| [Finding](#finding) | [Paired identity](../../claims/Yin_C_F0788_v1.md#statement) | Signed transpose, drift and residual terms. |
| [Finding](#finding) | [Fit losses](../../claims/Yin_C_F0772_v1.md#allowance) | Prescribed rank fraction and vanishing shifts. |
| [Finding](#finding) | [Fit coordinates](../../claims/Yin_C_F0756_v1.md#coordinates) | Bounded coefficients, residuals and entire differences. |
| [Finding](#finding) | [Preparation](../../claims/Yin_C_F0796_v1.md#parameters) | Fixed dimensions before decreasing losses. |
| [Finding](#finding) | [Local inverses](../../claims/Yin_C_F0788_v1.md#substitution) | Uniform compact margin and anchor formulas. |
| [Finding](#finding) | [Projections](../../claims/Yin_C_F0780_v1.md#projection) | Trace loss and sup norm extension. |
| [Finding](#finding) | [Matrix bounds](../../claims/Yin_C_F0778_v1.md#statement) | Rank changes, column energies and fixed trace allowances. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0796_v1.md#pools) | Relative losses and independence of prospective draws. |
| [Finding](#finding) | [Weighted lists](../../claims/Yin_C_F0788_v1.md#limit) | Bounded separated terms and limiting numerical choices. |
| [Finding](#finding) | [Ordinary correction](../../claims/Yin_C_F0793_v1.md#ordinary) | Deterministic bounded formula before path conversion. |
| [Finding](#finding) | [Adjusted maps](../../claims/Yin_C_F0779_v1.md#statement) | Inversion, memberships, bounds and degree. |
| [Finding](#finding) | [Generation](../../claims/Yin_C_F0779_v1.md#lists) | Bounded products, flip and separated center coefficients. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0583_v1.md#convention) | Finite-dimensional selections on rank strata. |
| [Finding](#finding) | [Stack assumptions](../../claims/Yin_C_F0757_v1.md#statement) | Fixed deterministic profiles and simultaneous scope. |
| [Finding](#finding) | [Actual diagonals](../../claims/Yin_C_F0762_v1.md#volume) | Exterior estimate and transfer of singular logs. |
| [Finding](#finding) | [Scalar profiles](../../claims/Yin_C_F0779_v1.md#profiles) | Bounded unit expansions and direct multipliers. |
| [Finding](#finding) | [Slots](../../claims/Yin_C_F0707_v1.md#observations) | Individual membership and stable ideal inclusions. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_F0757_v1.md#sources) | Compression with profile images of both kernels. |
| [Finding](#finding) | [Complement](../../claims/Yin_C_F0698_v1.md#inverse) | Nullity bound on the compressed inverse. |
| [Finding](#finding) | [Ordered criterion](../../claims/Yin_C_F0781_v1.md#statement) | Two endpoints, earlier domains and fixed-rank bound. |
| [Finding](#finding) | [Tied variables](../../claims/Yin_C_F0781_v1.md#compression) | Real isometry and equality after summing. |
| [Finding](#finding) | [Coupled ranks](../../claims/Yin_C_F0690_v1.md#statement) | Stack statistic and fixed-rank estimate. |
| [Finding](#finding) | [Stack transfer](../../claims/Yin_C_F0757_v1.md#transfer) | Both slots after arbitrary further common compression. |
| [Finding](#finding) | [Dyadic sum](../../claims/Yin_C_F0690_v1.md#sequence) | Costs above and below logarithmic rank. |
| [Finding](#finding) | [Cutoffs](../../claims/Yin_C_F0627_v1.md#ordinary) | Ordinary active products and both retained tails. |
| [Finding](#finding) | [Active layers](../../claims/Yin_C_F0767_v1.md#active) | Diagonal actions and determinant moduli. |
| [Finding](#finding) | [Interlacing](../../claims/Yin_C_F0694_v1.md#tails) | Triangular inverse and represented log volume. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_F0707_v1.md#determinant) | Doubled channels, half the sites and symmetric center. |
| [Finding](#finding) | [Minor degrees](../../claims/Yin_C_F0707_v1.md#minors) | Free square and inverse polynomial on units. |
| [Finding](#finding) | [Algebra estimate](../../claims/Yin_C_F0692_v1.md#statement) | Dimension, representation, coefficients, tails and degrees. |
| [Finding](#finding) | [Removing the grouping](../../claims/Yin_C_F0694_v1.md#comparison) | Two balls and auxiliary determinant cancellation. |
| [Finding](#finding) | [Common rank](../../claims/Yin_C_F0692_v1.md#uniform) | Uniform choices over successful levels. |
| [Finding](#finding) | [Level dependence](../../claims/Yin_C_F0707_v1.md#levels) | Original increment and extraction of the fixed volume. |
| [Finding](#finding) | [Level estimate](../../claims/Yin_C_F0694_v1.md#degree) | One scalar across sheets and denominator contribution. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_F0510_v1.md#centering) | Disk norm continuity, boundedness and Laplacian. |
| [Finding](#finding) | [Original laws](../../claims/Yin_C_F0703_v2.md#limit) | Passage from the extended experiment to one-size probabilities. |
| [Finding](#finding) | [Triangular model](../../claims/Yin_C_F0777_v1.md#example) | Finite and free solution formulas only. |
