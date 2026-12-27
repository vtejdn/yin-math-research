---
author: Yin
---

# Independent review of the common phase limit on singular samples

<a id="finding"></a>
## Scope and verdict

A separate Codex agent for Yin reviewed the complete statement, argument and example of [F0722 v1](../../claims/Yin_C_F0722_v1.md#statement) on 2026-12-27T09:12 UTC.
This was an initial independent review with no role in the proof development.
The inputs were the fixed candidate dated 2026-12-27T09:06, its specified mathematical inputs and the governing rules.
No development discussion, author defense or prior review finding entered the check.

**Mathematical verdict.** The proof establishes the stated result, including the singular sizes, under the common phase and noisy strict factor hypotheses.
I found no mathematical gap requiring repair.
I checked the cited results as inputs at the interfaces below, without independently reauditing their entire proofs.
This finding gives no completion verdict for the general rational problem in Axis B.
In particular it establishes convergence in probability for arbitrary couplings, with the indicated centering for the potential conclusions.

**Sources.** The fixed inputs identify the nontrivial estimates used in the argument.
I found no unresolved source use in the new steps.
I did not inspect the original literature behind the fixed inputs or assess novelty.

### Diagonal data and both directional identities

The joint site conjugation preserves the Moore–Penrose formula by unitary equivariance.
One can couple the sizes independently for these single-size laws before conditioning on all diagonal entries.
Summability of the expected truncated averages along a sufficiently fast further subsequence gives almost sure convergence there.
The affine dimension drops at each removal of a hyperplane complement of vanishing relative size.
Reassigning the removed coordinates within the final retained cloud preserves its lower bound on the number of misses.

For positive dimension, compactness of the hull and unit sphere bounds the relevant order statistic of absolute projections away from zero at each fixed size.
The leading singular value therefore contributes at least \(2(\delta-r\epsilon')\log\|M\|-O_n(1)\) to the lower bound on the objective as \(\|M\|\to\infty\).
At bounded norm the determinant penalty precludes degeneration.
Projection of the transformed center gives a global minimizer free to vary in the affine hull.
The center derivative and the left matrix variations give (2), including the cross term zero in the moment of \((\alpha_i,\alpha_i v_i)\).
The least eigenvalue is \(\min(1-r\epsilon',\epsilon')\), and \(\epsilon'\|M^{-1}\|^2\) is bounded by the squared diameter.
For \(r=0\) the only moment is one.
Thus the extra coefficients tend to zero at a fixed tolerance and the unscaled combinations in (4) are uniformly small even before irregular sites are excluded.

The two strict triangles produce exactly the conjugate phases interchanged in the transposed block.
The factor \(R\) changes the second sign on every negative-reference diagonal, so that its drift has the required ordinary transpose.
The reference noises are bounded combinations since the chosen real or imaginary component has modulus at least \(1/\sqrt2\).
In each fixed direction separately, multiplication by nonzero scalars preserves strictness and the nonzero noise on each diagonal layer.
A common noise kernel on a layer of order greater than one would violate strict expansion on a line, and the scalar case follows directly.
The same reasoning applies to the transposed tuple by duality.
Amplification and intersection of the open invertibility conditions give one substitution for both orientations of that direction.
Prescribing left multiples on the simple types works also on equivalent copies, and inverting their triangular sum gives the left identity.
Transposition with exchanged auxiliary indices gives the right identity, with the order of the alternating products reversed.

For a directional substitution \(U_d\) and reference substitution \(U_r\) of common amplified order, \(U_r^{-1}U_d\) is identity plus normalized noise terms.
The characteristic polynomial gives its inverse with bounded coefficients near each limiting tuple.
Consequently \(U_d^{-1}=(U_r^{-1}U_d)^{-1}U_r^{-1}\) has the required terminal expansion.
The two near-identities are corrected on their respective sides in the same way.
A finite cover suffices on each regular compact, independently of any collapse of the evaluated spans.
Commuting pairs of \(R\) together reduces every word to a sum of ordinary words and words with just one additional diagonal factor.
Those lists therefore cover every multiplier used in recovery.

### Directions, samples and responses

The flip exchanges the two ordered coefficients and fixes every extra diagonal coefficient.
The reference selectors remain available in the enlarged spaces.
At zero shift the repeated marker multiplies the reverse block by the same unit scalar on each designated class, preserving the uniform inverse bound.
Small shifts retain it by continuity.
Composing with the corner inverse absorbs all extra input words in the last factor of (5), also after flipping the entire direction.
This uses no inversion of a small phase component or diagonal distance.

The modified unbordered system changes the original nullity by at most a fixed multiple of the initially omitted count.
The strict diagonal singular laws and triangularity give the sublinear bound for both orientations.
The transverse borders use the actual kernel width and the physical inverses throughout.
Fubini excludes the finite spectra at almost every prescribed point, also for the finite compared configurations by the product law.
The omitted columns in both orders and the border columns supply translations, and the masked probes are needed only for the full-row representations.
The regular-row projection trace discards a sublinear number of sites for bounded supports.
Exposing the reserved and then omitted pairs leaves the two interior products independent after eligibility and discarded marks are resolved.
All selected edges are oriented from the smaller to the larger site.
The mark rate and the lower bound on the difference pertain to the real candidate, hence also to its rotation.

Disjoint nonempty groups give least stretch at least \(1/(3n)\) on the conjugated drives.
Both physical solution lists have the same scalar input in every channel.
At the alternative, the two extra leaf equations cost at most \(2d^2\) scalar constraints, with their records outside the fresh rectangle.
The common Boolean conditions precede selection of the secondary row.
After those cancellations the two resolvent orders give, per occurrence and per forward weight,
\[
 \rho_j^{-1}y_h^{\mathsf T}A_j(K^-)^{\mathsf T}A_j x_l
   +\rho_j y_l^{\mathsf T} A_j K^+ A_j x_h .
\]
The first factor comes from \(d_l=\rho_j^{-1}\bar d_l\) on the primary drive and the second from the reversed secondary weight.
The second block of \(P_j K P_j\) has factor \(\rho_j^{-2}\), which gives precisely (7).
The reverse weight per prescribed row is at most \(C/(n b_n)\) times the indicator of its required distinct old mark.
Summing over the at most \(n^2\) choices after the factor \(b_n/n\) costs only a constant per row.

### The fixed level and the order of choices

In the successive distance selection, every later row has each preceding orthogonal coordinate bounded by the corresponding selected pivot.
Backward substitution gives a constant depending only on the width for the representation on the retained fraction, including early stops after discarding the remaining positive distances.
Every scalar combination of the full rows has its force in the enlarged translations.
Applying (4) of F0721 on the represented fraction bounds the right action on all of \(O_1\) by the selected row norm times \(e^{O((\log n)^2)}\) and a polynomial factor.
Extension of the resulting functional on the finite row image yields one coefficient vector for all occurrences at each site.

The bound \(2q(h_2+1)\) on the change of kernel dimension makes the residue selection sufficient for identical borders on every comparison.
The injection argument at each selected primary row uses a diverging degree and a linear-size available alphabet.
Only finitely many rows and positions are used, so the common exterior probability retains a fixed lower bound.
The rank bound on the primary stars controls the cleared degrees independently of the number of axes.
The coefficient grouping followed by maximizing the determinant bounds both corner lists relative to the common base.
When the coefficient maximum is zero the second list vanishes on the selected cube.
Fixing the grouping and base costs a finite section before the secondary return.

The positive return bound with the joint reverse test gives one replacement for a positive multiple of \(n b_n\) distinct marks.
The inverse edge cost is polynomial and the prescription costs \(e^{129(\log n)^3}=e^{o(g_0)}\).
Thus the relative bound fits \(e^{10g_0}\sigma_p\).
For constant direction one, the prediction coefficients use only the two indicated records.
The resulting menu can be enumerated before probing, regardless of which exchanges succeed.
For the operator estimate the force coefficients on arbitrary inputs are common across sites, with probe translations removed.
The codimension \(k=l_n+\dim Z\) fits the regular sites and switching bound, and \(\log\binom n{k+1}=O((\log n)^{10})=o(g_0)\).
This gives (4) of F0720 for \(\Phi(L)\).
Its conditional probe event is imposed before any section.
With \(D=\rho_j P_j K P_j\) and right multiplier \(R_0\), the implication gives the derivative for \(\rho_j L P_j K P_j R_0\), and the phase has modulus one.
At zero norm the same event works with every positive normalization tending to zero.
Finite summation and polarization leave room in (8).

For a putative positive failure lower bound, take the cut sizes, primary fractions, axis counts, cube sizes and section lower bounds using only fixed dimensions and the uniform available fractions.
These fix the reverse rejection tolerance and a positive observation fraction.
The smaller fraction for the independent rectangle in F0721 can also be chosen before the moment lower bound.
Choose \(\epsilon'\) so that \(2r\epsilon'\) meets all these irregular-site allowances and \(r\epsilon'<\delta\).
The resulting moment bound can affect the constants and starting size of the estimates.
It need not be uniform as the target tolerance decreases.
Reverse Fatou on each finite-area compact and Markov's inequality then allow sufficiently late stages with decreasing tolerances and \(\epsilon'\), keeping \(\tau_h\to0\) and both losses vanishing in probability.
This avoids interchanging a vanishing moment bound with a fixed-parameter estimate.

### The determinant comparison and the example

In each individual orientation the enlarged noises are combinations of the original coefficients and contain their span.
The center shift is also in this span.
The two slots therefore have the fixed individual memberships for the simultaneous stack estimate on \(W\).
On the common real complement the two kernel spaces and their conjugates remove the completion corrections, so the physical source calculation gives the compression of the original inverse.
The complementary constant square has sublinear nullity by triangularity and the singular laws before excluding irregular sites.
The kernel injection into this complementary square gives the required initial rank.

On the doubled center the diagonal masks are symmetric and bounded on the retained sites, and the compressed strict triangles are transposes with flipped channel coefficients.
Each coefficient has a bounded expansion in the enlarged space, including every \(\Gamma_h\).
The two Hermitian combinations of the triangles separately satisfy the positive tail bound, which suffices by the singular value inequality for sums.
The active diagonal copies use \(W\), since the moving triangular changes have identity diagonal layers.
Thus the paired basis and complementary minor comparison applies with the original retained tails.
The new scalar data and the exclusion are independent of level.
Neither the numerical basis nor the local directional substitutions enter the cleared lists, preserving the degree bounds.

The real compression preserves the paired transpose and the initial rank-\(2a\) estimate transfers by the rectangular determinant identity.
With both slots halved, the stack bound costs \(o(n)\) down to logarithmic rank and the residual cost is \(O((1+g_0)\log n)=o(n)\).
The empty active list uses the ordinary comparison directly.
The finite and free determinant identities yield the common additive scalar and the factor \(m\) before the Brown potential in the normalization by \(n\).
Taking differences removes that scalar.
The uniform local \(L^2\) bound on the centered kernel gives local \(L^1\) convergence after centering, and the Laplacian gives the probability limit with normalization \(2\pi m\).
Continuity and boundedness of the centered kernel in each finite disk norm give all the asserted moments.
The subsequence argument applies to conditional error probabilities on each diagonal path, so integration and bounded testing give the unconditional and mean conclusions.

In the example the scalar determinant \((x_1-z)x_2-{\rm i}\) on commuting variables has a coefficient ratio \(-z\) unchanged by two-sided equivalence.
This verifies nonconstancy of each repeated strict factor.
The even principal minor modulo two gives nullity exactly one in odd order.
For its real unit kernel vector the imaginary skew part vanishes in the quadratic form, and the real off-diagonal error is \(o(e^{-n^2/2})\).
The solvable system fixes the second component at \(a_n^{-1}u\) for every solution, including the minimum-norm one.
The adjoint pseudoinverse kills \((u,0)^{\mathsf T}\), so the unequal norms on this vector prove nonnormality for all sufficiently large odd sizes.
The triple obstruction to a common axis holds from size three, and an invertible real rescaling cannot raise the rank-one covariance to rank two.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C722 statement](../../claims/Yin_C_F0722_v1.md#statement) | Common phase assumptions, singular evaluation and all conclusions. |
| [Finding](#finding) | [C722 argument](../../claims/Yin_C_F0722_v1.md#argument) | Entire argument from diagonal conditioning to the limit. |
| [Finding](#finding) | [C722 diagonal](../../claims/Yin_C_F0722_v1.md#diagonal) | Affine reduction, minimization, moment identity and small inverse columns. |
| [Finding](#finding) | [C722 coefficients](../../claims/Yin_C_F0722_v1.md#coefficients) | Ordered system, both directional identities and terminal conversions. |
| [Finding](#finding) | [C722 algebra](../../claims/Yin_C_F0722_v1.md#algebra) | Both lists, flip and repeated marker factorization. |
| [Finding](#finding) | [C722 sites](../../claims/Yin_C_F0722_v1.md#sites) | Physical width, exclusions, probes and two retained products. |
| [Finding](#finding) | [C722 prescription](../../claims/Yin_C_F0722_v1.md#prescription) | Identity drives, additional constraints and both phases in (7). |
| [Finding](#finding) | [C722 point](../../claims/Yin_C_F0722_v1.md#point) | Selection, positive sections, pointwise implication and fixed tolerances. |
| [Finding](#finding) | [C722 limit](../../claims/Yin_C_F0722_v1.md#limit) | Paired center, rank estimates, area passage and probability conclusions. |
| [Finding](#finding) | [C722 example](../../claims/Yin_C_F0722_v1.md#example) | Strict factors, odd kernel, actual lower block and covariance. |
| [Finding](#finding) | [T12 axis-b-operators](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular rational evaluation and output normalization. |
| [Finding](#finding) | [T13 input-model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, variance, (L-off) and (D-trunc). |
| [Finding](#finding) | [C628 actions](../../claims/Yin_C_F0628_v1.md#actions) | Three groups and fixed triangular flags. |
| [Finding](#finding) | [C701 reduction](../../claims/Yin_C_F0701_v1.md#reduction) | Conditioning while preserving single-size laws. |
| [Finding](#finding) | [C694 selectors](../../claims/Yin_C_F0694_v1.md#selectors) | Moving changes and the pure active projection. |
| [Finding](#finding) | [C627 assembly](../../claims/Yin_C_F0627_v1.md#assembly) | Determinant comparison with no active layers. |
| [Finding](#finding) | [C626 variables](../../claims/Yin_C_F0626_v1.md#variables) | Nullity bound on strict diagonal pencils. |
| [Finding](#finding) | [C721 statement](../../claims/Yin_C_F0721_v1.md#statement) | Both ordered identities, drift, moment and recovery hypotheses. |
| [Finding](#finding) | [C623 active](../../claims/Yin_C_F0623_v1.md#active) | Common amplification for invertible substitutions. |
| [Finding](#finding) | [C643 actions](../../claims/Yin_C_F0643_v1.md#actions) | Simultaneous left multiples of the directional noises. |
| [Finding](#finding) | [C702 words](../../claims/Yin_C_F0702_v1.md#words) | Transposed identity, near-identity corrections and bounded words. |
| [Finding](#finding) | [C709 algebra](../../claims/Yin_C_F0709_v1.md#algebra) | Enlarging the paired spaces at one class. |
| [Finding](#finding) | [C707 paths](../../claims/Yin_C_F0707_v1.md#paths) | Flip, substitution ratio and product conversions. |
| [Finding](#finding) | [C711 reference](../../claims/Yin_C_F0711_v1.md#reference) | Repeating the actual marker in each designated class. |
| [Finding](#finding) | [C698 inverse](../../claims/Yin_C_F0698_v1.md#inverse) | Transverse border, actual inverse and complementary rank. |
| [Finding](#finding) | [C694 sources](../../claims/Yin_C_F0694_v1.md#sources) | Insertion, extraction and equality on the common compression. |
| [Finding](#finding) | [C441 sampling](../../claims/Yin_C_F0441_v1.md#sampling) | Two real candidates, edge costs and mark rates. |
| [Finding](#finding) | [C711 sample](../../claims/Yin_C_F0711_v1.md#sample) | Two disjoint ordered cuts and eligibility. |
| [Finding](#finding) | [C720 derivative](../../claims/Yin_C_F0720_v1.md#derivative) | Multilinear groups, full rows and hypotheses of the derivative implication. |
| [Finding](#finding) | [C711 phase](../../claims/Yin_C_F0711_v1.md#phase) | Drive convention and both terms of the response. |
| [Finding](#finding) | [C721 use](../../claims/Yin_C_F0721_v1.md#use) | Operator estimate, prescription and order of tolerances. |
| [Finding](#finding) | [C698 observation](../../claims/Yin_C_F0698_v1.md#observation) | Two leaf constraints and the Boolean derivative comparison. |
| [Finding](#finding) | [C718 reverse](../../claims/Yin_C_F0718_v1.md#reverse) | Required old mark and reverse averaging. |
| [Finding](#finding) | [C698 primary](../../claims/Yin_C_F0698_v1.md#primary) | Simultaneous representations from full rows. |
| [Finding](#finding) | [C643 sites](../../claims/Yin_C_F0643_v1.md#sites) | Distance selection at one point. |
| [Finding](#finding) | [C664 positive](../../claims/Yin_C_F0664_v1.md#positive) | Common tuple and fixed exterior sections. |
| [Finding](#finding) | [C630 dimensions](../../claims/Yin_C_F0630_v1.md#dimensions) | Bound on changing the border width. |
| [Finding](#finding) | [C630 grids](../../claims/Yin_C_F0630_v1.md#grids) | Positive probability cube on selected rows. |
| [Finding](#finding) | [C720 corner](../../claims/Yin_C_F0720_v1.md#corner) | Relative bounds for both lists at the point. |
| [Finding](#finding) | [C716 argument](../../claims/Yin_C_F0716_v1.md#argument) | Single insertion leaf with a positive fraction of successful marks. |
| [Finding](#finding) | [C720 statement](../../claims/Yin_C_F0720_v1.md#statement) | Common direction one and observation menus. |
| [Finding](#finding) | [C720 probe](../../claims/Yin_C_F0720_v1.md#probe) | Conditional Gaussian implication including vanishing coefficients. |
| [Finding](#finding) | [C705 statement](../../claims/Yin_C_F0705_v1.md#statement) | Simultaneous estimate on the actual letters and both slots. |
| [Finding](#finding) | [C694 fixed](../../claims/Yin_C_F0694_v1.md#fixed) | Individual active corner and fixed ideal memberships. |
| [Finding](#finding) | [C703 limit](../../claims/Yin_C_F0703_v2.md#limit) | Common real compression and rank transfer. |
| [Finding](#finding) | [C709 center](../../claims/Yin_C_F0709_v1.md#center) | Enlarged center, complementary minors and paired volume comparison. |
| [Finding](#finding) | [C627 ordinary](../../claims/Yin_C_F0627_v1.md#ordinary) | Upper tails on each combination and retained tails on original copies. |
| [Finding](#finding) | [C707 levels](../../claims/Yin_C_F0707_v1.md#levels) | Clearing degrees and common scalar across sheets. |
| [Finding](#finding) | [C709 limit](../../claims/Yin_C_F0709_v1.md#limit) | Two rank reductions, determinant identities and limit normalization. |
| [Finding](#finding) | [C510 centering](../../claims/Yin_C_F0510_v1.md#centering) | Centered kernel, Laplacian and finite disk norms. |
| [Finding](#finding) | [C713 statement](../../claims/Yin_C_F0713_v1.md#statement) | Covariance requirement compared with the example. |
