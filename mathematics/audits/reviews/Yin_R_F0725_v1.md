---
author: Yin
---

# Ordered recovery with two drift scales

## Finding

At 2026-12-27T09:04 UTC a separate agent for Yin independently reviewed the entire [fixed claim](../../claims/Yin_C_F0721_v1.md#statement) and its [proof](../../claims/Yin_C_F0721_v1.md#argument) at the candidate decision dated 2026-12-27T08:58 UTC.
The reviewer took no part in development and used the candidate, the specified Task scope and fixed inputs, with their necessary definitions and source facts.
No prior findings, development discussion or author defenses were used.

**Verdict.** The proof establishes (4), the operator consequence and the prescription and reverse estimates in the stated order of tolerances.
I found no mathematical gap or outstanding attribution issue in this extension.
The check uses the fixed underlying array estimates at the interfaces below and does not repeat the audits of their external sources.
The result concerns individual prescribed data under the real ordered array hypotheses.
The broader matrix and rational convergence questions in the Task remain outside this finding.

### Equality for one direction

Fix \(b\in\{0,1\}\) and write \(J_F z\) for the functional \(L\mapsto z(LF)\), from \(H^b\) to \(V^b\) for an ordinary terminal \(F\).
At equality the amplified substitution takes the amplification of \(E\) onto that of \(G(E)\), by injectivity and equal dimensions.
Its inverse blocks therefore send \(G(E)\) into \(E\).
Alternating inverse blocks and noise maps gives \(J_H G(E)\subset E\) for every ordinary terminal word \(H\).
For each sign separately the two sums
\[
  \sum_j B_{j,\pm}^b J_{L_j^\pm}=I_{H^b},\qquad
  \sum_j J_{K_j^\pm} B_{j,\pm}^b=I_{V^b}
\]
are identities on the corresponding terminal and input duals by (1).
The first proves that the single direction spans \(G(E)\).
The second gives the full preimage assertion and a uniform lower bound for each stack.
All the operators in the sums have bounded expansions on the lists, so both identities survive along converging subsequences with fixed dimensions.

For the scaled even drift the coefficients of the extra maps are \(\beta_{ih}\).
In the odd test, first combine the site coefficients as \(\sum_h v_{ih}\tau_{hj}^\pm\).
A second factor \(\tau\) comes from the odd word itself, and the commuting involutions cancel through the inverse blocks.
This gives a uniformly small even expansion even if some \(v_i\) diverge.
The quotient norms control every operation by a lift of minimum norm.
Thus the limits in (6) concern bounded maps, while the actual residual always uses the exact finite equations.

### Rank of the limiting covariance

For small support, each regular zero-plane site sees at least \(n/(2M^2)\) nonzero sites outside its interval once \(k\) is large.
The trace bound there yields one eigenvalue at a threshold of order \(M^{-2}\).
If the support has mass at most \(1/(4(d_*+1))\), these ranks exceed the total input rank by a fixed positive multiple of \(n\), independently of \(M\).

For larger support one may take both the proposed threshold and margin to zero along a failing sequence with \(k,n\to\infty\).
Sublinear deletion preserves the Lebesgue order marginal, the second moment bound and the observation mass up to a vanishing loss.
The ambiguity at an interval endpoint has vanishing mass, so the one-sided covariance sums converge along convergent receiving sites.
Counting eigenvalues above fixed open thresholds and then decreasing the thresholds gives integrated output rank at most integrated input dimension.
The input dimension is continuous on the compact space of orthogonal projections.
For each member of a countable base of projection neighborhoods, its restricted order measure is atomless.
Except on a null set its points have positive mass of that neighborhood on both sides.
Together with the kernel test for a positive integral this recovers both local directional images even for varying planes.

Project the receiving range onto the odd output.
Its dimension there is at least \(\dim K_\omega\), and at \(\alpha>0\) the kernel contains the even images of \(P_\omega\).
At observed sites with \(\alpha>0\) and \(P_\omega\ne0\), cyclicity gives strict gain on a nonzero intersection with \(\ker b_0\), to which one adds the rank of the observation.
For zero intersection a nonzero pure noise image supplies the extra dimension.
If \(P\ne0\) on positive mass, a site with \(P_\omega=0,\ \alpha>0\) receives a nonzero pure even image from that mass on at least one side.
The possible loss at \(\alpha=0\) is at most \(d_*\) per site and the mass there is at most \(\epsilon\), since regular sites have \(\alpha\ge1/\sqrt2\).
This gives at least \(\eta/2-(d_*+1)\epsilon>0\) in integrated gain, a contradiction.

With \(P=0\) almost everywhere, equality holds even at almost every site with \(\alpha=0\).
For almost every earlier and later pair, the plus images give containment of the later odd range in the earlier one, and the minus images give the reverse containment by (5).
The preimage identity then identifies the two odd planes.
Fixing a typical receiver with \(\alpha>0\) compares its graph with almost every other graph, using the appropriate direction on each side.
Injectivity of odd projection on the receiving range and injectivity of that even noise stack force a single graph \(A\).
These comparisons concern entire subspaces, so their exceptional sets need no dependence on the tested vector.

The local noises span the receiving range by odd projection, forcing \(b_0 A=0\) on the common plane \(K\).
Representing each odd drift image in that span with coefficients independent of the site leaves a linear relation in the real mask \(m\).
The second moment bound applied to the squared norm separates all coefficients, including \(C_h|_K=0\).
For the map \(T\) of the proof the amplified identity is
\[
     (T\otimes I)\widehat{\mathcal D}_1|_{K\otimes\mathbb C^a}
        =\widehat{\mathcal D}_0(A\otimes I),
\]
where \(a\) is the auxiliary order and \(\widehat{\mathcal D}_b\) denotes the substitution on the corresponding duals.
The odd substitution restricted here is onto the amplified odd range and the even substitution is invertible.
Hence \(\dim G(AK)=\operatorname{rank}T=\operatorname{rank}A\), forcing \(A=0\) by cyclicity.
Invariance of \(K\) under normalized odd actions extends annihilation of each \(H\Gamma_h\), for ordinary terminal \(H\), to all its right ordinary word multiples.
These include the entire odd generating list, whose coisometry identity survives the limit.
Thus \(K=0\), contrary to positive support mass.
This proves the margin with a threshold uniform for sufficiently large fixed \(k\).

### Rectangular estimate and recovery

For each fixed deletion the translations and menus use only auxiliary data and incident records.
Multiplication by the prescribed row scalars and taking the fixed coordinate copies preserve sublinear dimension.
In the cap argument both halves retain a positive fraction of regular rows.
There a common large component of the unscaled stack on the opposite half loses at most a factor \(\sqrt2\), and the copied inequalities remain real linear in the original parameters.
The support fraction can therefore be chosen from the rank margin before the cap \(M\).

For the old projection, a row-dependent multiplier sends a discarded scalar singular space tensored with \(V\) into a space of at most the same dimension.
The drift cancellation uses the actual finite maps, so no small coefficient is multiplied by an uncontrolled input error.
The weighted sum of squared Hilbert–Schmidt norms on the right of (10) in the ordered estimate still gives \(64\operatorname{Tr}(\mathcal P_R\Phi^I)\).
The within-interval bound \(O(n/k)\) can be absorbed after the threshold is fixed.
For the fresh rows each other interval has one direction at the receiving site, and deleting the within-interval summands in the covariance loses only positive terms.
Thus the same independent row comparison and net error estimates apply without conditioning on a successful choice of the sets.

Both exterior ranges can start with the regular output rows, since the copied tests use their count and the direction for each pair.
At a fixed stage the exceptional rows and positions are negligible compared with the support scale used after accumulating disjoint witnesses.
The independent Gaussian combination retains variance at least \(1/g\) in the required direction at each selected large site of its own witness.
The small range uses only the reserved rows and can determine the omission from their incident data.
The large range retains a fixed positive output fraction.
In the iteration \(l=\lceil |R|/2\rceil\), the small test misses the sparse support by reservation and the large test adds it to \(R\), keeping the support size at most \(4l\).
On the tested rows the unscaled drift is bounded and the known input contributes at most \(C n^3\) times its norm.
Both stacks control the whole unknown at every site, including irregular ones.
Halving for \(O(\log n)\) steps at polynomial cost gives (4) for all ordinary inputs and then for the forces on regular rows.

### Consequences and order of choices

Projection off the restriction of \(\mathcal E\) to regular rows has at least \(k+1\) unit singular values on the regular part of \(O_1\) under the stated dimension bound.
The maximal minor gives the prescribed least stretch there.
Testing a supported unit input in the given subspace bounds each site-independent force coefficient, so the resulting estimate applies to the residual on all sites.
The identity drives similarly use the projection bound on the full regular support, including missing sites.

Inserting \(\sum_j N_j^-L_j^-=I\) on the left of each target image gives bounded terminal coefficients, including the case of two extra factors by cancellation.
The minus-direction test can therefore use any observation set of size \(\beta n\).
Corrections at regular middle sites have bounded drift coefficients in this list.
All other drifts stay prescribed in the old equations.
The full nullity bound is used only as a necessary rank condition, and the old parameter saving in (7) of the response proof persists.
The reverse weights still cost a constant per selected row after summing choices, by distinct old marks and the common solution choice before exchanges.

For fixed tolerances the failing fraction and exponential cost can be chosen before the interpolation degree, then the initial interval fraction \(\lambda_0\), then \(\beta<\lambda_0/8\).
Smallness of \(\epsilon\) for both observation fractions can thus be imposed independently of \(c\).
The rank thresholds and recovery constants may depend on \(c\), with the resulting fixed \(O((\log n)^2)\) cost absorbed by \((\log n)^3\).
Summable failures at fixed tolerances allow sufficiently late deterministic stages with decreasing tolerances and corresponding exceptional fractions.
This gives no assertion at every tolerance for one fixed positive \(\epsilon\).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0721_v1.md#statement) | Both evaluations, operator estimate, prescription and reverse average under (1)–(3). |
| [Finding](#finding) | [Complete proof](../../claims/Yin_C_F0721_v1.md#argument) | Whole argument at the candidate revision. |
| [Finding](#finding) | [Actions](../../claims/Yin_C_F0721_v1.md#actions) | Quotient bounds, directional equalities, limit maps. |
| [Finding](#finding) | [Gain](../../claims/Yin_C_F0721_v1.md#gain) | Integrated rank, constant graph and mask separation. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0721_v1.md#rectangle) | Conditional tests, projection and comparison. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0721_v1.md#exterior) | Both regular ranges and recovery on every input site. |
| [Finding](#finding) | [Uses](../../claims/Yin_C_F0721_v1.md#use) | Sparse minor, response, tolerance order and reverse test. |
| [Finding](#finding) | [Task](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation context only. |
| [Finding](#finding) | [Ordered equation](../../claims/Yin_C_F0718_v1.md#statement) | Arrays, preparation, sparse sets, residual and uniformity. |
| [Finding](#finding) | [Lists](../../claims/Yin_C_F0695_v1.md#lists) | Finite polynomial generators and bounded lifts. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_F0695_v1.md#orbit) | Inverse blocks and limiting cyclicity. |
| [Finding](#finding) | [Exposed centers](../../claims/Yin_C_F0716_v1.md#menus) | Timing, dimension and count of predicted spaces. |
| [Finding](#finding) | [Common directions](../../claims/Yin_C_F0720_v1.md#statement) | Prescribed direction menus only. |
| [Finding](#finding) | [Interval comparison](../../claims/Yin_C_F0717_v1.md#argument) | Augmentation, cells and threshold order. |
| [Finding](#finding) | [Cap](../../claims/Yin_C_F0717_v1.md#cap) | Opposite regular rows and normalized remainder. |
| [Finding](#finding) | [Planes](../../claims/Yin_C_F0717_v1.md#planes) | Covariance selection, support mass and nets. |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0717_v1.md#old) | Rank costs and projected noise trace. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0717_v1.md#cross) | Fresh covariance and Gaussian comparison hypotheses. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_F0718_v1.md#first) | Incident records and deleted column ranges. |
| [Finding](#finding) | [Exterior](../../claims/Yin_C_F0718_v1.md#exterior) | Directional witnesses and summable stages. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0718_v1.md#iteration) | Sparse exclusions and polynomial cost per step. |
| [Finding](#finding) | [Operator](../../claims/Yin_C_F0718_v1.md#operator) | Minor and identity drive assumptions. |
| [Finding](#finding) | [Responses](../../claims/Yin_C_F0718_v1.md#responses) | Support rules, nullity, common equations and one-direction test. |
| [Finding](#finding) | [Initial interval](../../claims/Yin_C_F0718_v1.md#buffer) | Exact complementary equations, parameter count and precision. |
| [Finding](#finding) | [Reverse average](../../claims/Yin_C_F0718_v1.md#reverse) | Old marks, exchange weights and choice order. |
| [Finding](#finding) | [Array condition](../../tasks/Yin_T_F0013_v2.md#input-model) | Definition of (L-off). |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0680_v1.md#statement) | Preparation notation subject to the ordered conventions. |
| [Finding](#finding) | [Copied tests](../../claims/Yin_C_F0419_v1.md#direction) | Row counts, energy and parameter dimension. |
| [Finding](#finding) | [Disjoint supports](../../claims/Yin_C_F0419_v1.md#exterior) | Gaussian combination and the scale of the union. |
| [Finding](#finding) | [Cap count](../../claims/Yin_C_F0428_v1.md#rows) | Copied inequalities with linear parameters. |
| [Finding](#finding) | [Stages](../../claims/Yin_C_F0545_v1.md#sites) | Fixed fractions before deterministic stage selection. |
| [Finding](#finding) | [Drives](../../claims/Yin_C_F0695_v1.md#drives) | Least stretch and support projection. |
| [Finding](#finding) | [Sparse minor](../../claims/Yin_C_F0695_v1.md#operator) | Unit singular values and minor bound. |
| [Finding](#finding) | [Response conditions](../../claims/Yin_C_F0696_v1.md#statement) | Old data and admissible menus. |
| [Finding](#finding) | [Rank count](../../claims/Yin_C_F0696_v1.md#count) | Old parameters and complementary rank condition. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0696_v1.md#interpolation) | Degree and fresh variable costs. |
| [Finding](#finding) | [Exchange conditions](../../claims/Yin_C_F0696_v1.md#reverse) | Order of sampling and eligible weights. |
| [Finding](#finding) | [Fresh hypotheses](../../claims/Yin_C_F0626_v1.md#fresh) | Two linear tests on the projected list. |
| [Finding](#finding) | [Precision](../../claims/Yin_C_F0626_v1.md#precision) | Logarithmic exponents used in the response count. |
