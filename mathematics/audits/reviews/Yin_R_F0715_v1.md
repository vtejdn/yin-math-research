---
author: Yin
---

# Oblique changes of two dependent coordinates at one upper entry

## Finding

At 2026-12-27T07:27 UTC an isolated agent for Yin independently checked the entire statement and argument of [the oblique direction claim](../../claims/Yin_C_F0711_v1.md#statement) as fixed in the [candidate decision](../../claims/Yin_C_F0711_v1.md#decision-oblique-candidate).
I had no part in development and received the fixed candidate, its input scope and the requested checks without proposer discussion, defenses or prior review conclusions.
I read the listed inputs and followed the relevant definitions and estimates at the interfaces below.

**Verdict.** The proof establishes the stated convergence in probability, convergence of the mean measures, centered potential assertions, discrete consequence and separation from the independent summand hypothesis.
I found no outstanding mathematical gap.
This finding uses the underlying fixed estimates at their stated scopes and does not independently reprove their full ancestry or settle the general rational problem in Axis B.
I found no missing substantive source for the changes made here.
The proof draws on the linked project arguments and direct calculations.

### Conditional laws and the marks

The real and purely imaginary parts give a pointwise sum of squares in the upper variance calculation.
The vector covariance is conjugated by the diagonal unitary of the phases, and reflection preserves the lower bound.
The tail of the squared vector norm is bounded by the sum of the marginal tails with a fixed factor and a reduced cutoff.
These checks require no independence between coordinates.

The assertion at the start of the proof about independent arrays is valid for all its uses on the conditional paths of the reference construction.
If independence on distinct unordered pairs is read as applying only to the strict upper vectors, independence between the diagonal entries of the sums before conditioning need not follow from independence within each marginal.
In either reading, the minimum uncovered fraction for a negative component and the empirical truncated diagonal mean change by at most \(1/n\) per diagonal coordinate.
Concentration within that component gives summable deviations at each fixed tolerance, and a finite intersection suffices.
Conditioning on all diagonals then gives deterministic diagonals satisfying the truncation bound for each sum as well.
After selecting convergent joint proportions, a value bounded away from zero on a surviving class would contradict this bound.
Only \(o(n)\) exceptional axes remain, and the independent strict upper vectors retain their laws.

On the good fibers of \(H\), conditional differencing gives twice the conditional variance even with a nonzero conditional mean.
Uniformly there the two deletions cost at most \(n^{-2}+8\mathbb E[T^2\mathbf1_{\{|T|>u_n\}}\mid H]=o(1/n)\).
Such fibers have probability at least \(c/2\) by Markov's inequality at a slowly vanishing threshold for the scaled tail.
The density bound \(4nu_n^2/c\) permits a common diverging \(b_n\le\min(\log n,c/(4u_n^2))\).
Mixing the residual law and the weighted endpoint law recovers the conditional law exactly.
At most one endpoint is in any interval of radius \(1/(3n)\), and both candidate tail probabilities beyond \(n^2\) are \(o(1)\) by the density bounds.
This yields the claimed \(c/5\) eligibility probability.
The fixed-proportion cut bound survives the union over cuts.
In both disjoint cuts each center precedes every leaf in its pool, so even removals use the same \(\bar d/d\).
The omissions, availability, candidates and discarded marks can be fixed before the retained product, with realized degrees tested on its members.

### The interpolation and the two inverse identities

The one-component change in the statement of the entry vector estimate alone would not justify these exchanges.
Its proof up to the prescribed-assignment estimate uses whole independent vectors on the fresh rectangle.
The cross columns can avoid the bounded primary supports and centers and the two leaves per selected secondary row, choosing the row fraction small first.
All records of the specified changes are then old data.
The two extra matrix equations use only responses on those leaves and record coefficients, so the elimination saving in the old variables persists.
The disjoint groups have least stretch at least \(c/(3n)\) on the conjugated drives.
The nullity bound comes from the actual physical pencil and the exceptional diagonal axes, whose images are allowed translations even on unbounded solutions.

For the reverse distribution one drops the remaining success and degree tests before applying the conditional exponential estimate.
The required present marks are on distinct old edges, even when two centers share a leaf.
The cost per row after summing assignments is at most \(n^2 C(b_n/n)/(n b_n)=C\).
This permits the same exponential union and relative area estimate without conditioning fresh vectors on eligibility or on their other coordinate.

Write \(G\) for the base inverse and \(G'\) for the alternative at equal actual border width.
With \(D=(G')^{-1}-G^{-1}=I_i u_0+v_0\pi_i\), the two identities are
\[
             G-G'=G'DG=GDG'.
\]
For an occurrence with source \(f\) and row \(b\), the common annihilations and the two extra equations leave
\[
 \alpha_0 G f=\alpha_0 G'I_i u_0G f,\qquad
 bG\beta_0=bGv_0\pi_i G'\beta_0 .
\]
The drive \(\bar d_l\) on the transpose gives \(\alpha_0G'I_i=\rho^{-1}A(K^-)^{\mathsf T}\), since \(d_l=\rho^{-1}\bar d_l\) and the parameters are extended complex linearly.
The other target is \(\pi_iG'\beta_0=K^+A\).
At a secondary leaf the row of \(u_0\) carries \(d_{il}\) and the column of \(v_0\) carries \(\rho d_{il}\).
Thus after dividing by the forward weight the two terms are exactly the expansion of
\[
 \rho z_l^{\mathsf T}\mathcal J
   \operatorname{diag}(AK^+A,\rho^{-2}A^{\mathsf T}K^-A^{\mathsf T})z_h.
\]
This checks both orders with a single choice of axes.

### Factorization, endpoints and the limit

In (4) the unsigned and signed coefficient sums are \(1\) and \(\zeta_j/\bar\zeta_j\).
The expression remains bounded at a vanishing summand coefficient.
The reference substitutions only divide by a largest coefficient of modulus at least \(1/\sqrt2\).
In the [combined coordinates](../../claims/Yin_C_F0653_v1.md#signed) the three multipliers in the reference product preserve each orientation and select only the indicated copies.
On the minus copies both markers together multiply the entire class block by \((\rho_j^{-1}/\tau_j)^2\), common to every coordinate of that class.
The triangular diagonal stays invertible, including for self-paired types or a missing partner.
Uniformity follows by compactness of the phases and regular level sets.
The lifted reverse times this direction is uniformly invertible in the input corner for small shifts.
Its characteristic polynomial with corner unit gives a bounded inverse of fixed degree, and equal corner dimensions give the other inverse identity.

Inserting \(\mathsf D_\lambda\mathsf T_\lambda=p_\lambda\) as in the class calculation leaves the full transported input word on the right.
The exterior maps \(R_{\lambda t},\Phi(L_{s\lambda})\) start through \(e_\lambda\), the middle map is local through \(e_\lambda\), and the force identity still covers the bare inverse blocks.
These are the [three required observation spaces](../../claims/Yin_C_F0706_v1.md#statement).
For an endpoint exchange one has \(\mathcal V_C(u,w)=\mathcal V_{\Phi(C)}(w,u)\).
The flip preserves bounded paths in the full signed alphabet.
Compose the resulting whole map with \(T_*\), expand in the finite input list and multiply back by \(D_*\).
This gives a bounded expansion before using the same two-marker factorization again, even when \(\Phi(P_j)\) is not proportional to \(P_j\).

The forward weight ratios are fixed by the candidates, and the extra scalar phases have modulus one and no level dependence.
Consequently the disk estimates retain their degree bounds and the full primary row can be used before multiplying by the marker product.
The exchange matrix pairs opposite probe groups, so the two coefficient recoveries still apply with shared variables.
Removing \(\rho\) separately in each contraction yields the [physical insertion](../../claims/Yin_C_F0707_v1.md#observations) on the initial unit balls for either permitted endpoint.

The enlarged algebra gives the center by exact component signs on the final real class-invariant complement.
All new denominators have fixed degree and are uniformly nonzero there on regular compacts.
Only marginal positive tails are needed for the compressed components.
The retained factors, transverse completion and [stack estimate](../../claims/Yin_C_F0705_v1.md#statement) use the actual \(W\).
Each orientation separately has unchanged individual spaces, so both half-slots enter the [coupled rank test](../../claims/Yin_C_F0690_v1.md#statement).
Its fixed-rank cost times \(\log n\) is \(O((1+n/(\log n)^6)\log n)=o(n)\), and the stack bound supplies the larger ranks.
The empty active corner requires no derivative test.
The resulting area limit up to a scalar uses \(1/n\) on the characteristic log and hence \(m\) times the output potential.
The [centered kernel](../../claims/Yin_C_F0510_v1.md#centering) removes the scalar and gives the uniform local norm bounds.
The Laplacian with factor \(1/(2\pi m)\) recovers a full probability.
Conditional subsequences and bounded convergence return the one-size conclusions, including every fixed positive finite moment of the centered disk error, under arbitrary coupling.

### Discrete laws

Independent differencing yields an image separation of at least \(n^{-1/2}\).
The moment and mass bounds give distance at most \(2\sqrt{2/(\kappa n)}\), so the normalized difference has the required nonvanishing image.
The two atoms lie in one fiber and contribute at least \(\kappa^2/n\) to its conditional variance.
In the example the scaled covariance has diagonal entries one and off-diagonal entry \(-3\sqrt3/14\).
The second letter is skew symmetric at every size and singular at odd sizes, while its free semicircular denominator is injective.

For any proposed fixed number of independent summands, the median estimate supplies a common edge where the union of failures has probability \(o(1)\).
Freezing the constrained coordinates there produces a product law because the coefficients are real and the two remaining groups of summands are independent.
A phase rotation preserves noncollinearity for every nonzero small coefficient.
The three atoms omit at least one pair of marginal values of product mass at least \(1/9\).
If the law is within \(\delta\) of a product, its distance to its own marginal product is at most \(3\delta\) by marginal contraction.
The uniform lower bound \(1/27\) contradicts the coupling to the modified sum even along subsequences.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0711_v1.md#statement) | All hypotheses and probability, mean and centered assertions, including the discrete case and separation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0711_v1.md#argument) | Whole proof, including all changes to the fixed inputs below. |
| [Finding](#finding) | [Record](../../claims/Yin_C_F0711_v1.md#record) | Conditional disintegration, tail bounds, eligibility and cuts. |
| [Finding](#finding) | [Reference](../../claims/Yin_C_F0711_v1.md#reference) | Both markers, transported corners, whole flip and center. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0711_v1.md#sample) | Full-vector changes, exposure and reverse average. |
| [Finding](#finding) | [Phase](../../claims/Yin_C_F0711_v1.md#phase) | Ordered responses, derivative and convergence. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0711_v1.md#example) | Finite-support implication, singular sizes and separation. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Evaluation and normalized rational target only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Marginal independence and two truncation conditions. |
| [Finding](#finding) | [Summand theorem](../../claims/Yin_C_F0709_v1.md#statement) | Realization, trace and exact scope of the comparison hypothesis. |
| [Finding](#finding) | [Reference tuple](../../claims/Yin_C_F0709_v1.md#reference) | Large coefficient, drift and transpose error. |
| [Finding](#finding) | [Weighted pair](../../claims/Yin_C_F0441_v1.md#sampling) | Construction and cut estimates on conditional fibers. |
| [Finding](#finding) | [Classes](../../claims/Yin_C_F0701_v1.md#choice) | Marginal labels and vanishing shifts. |
| [Finding](#finding) | [Conditional paths](../../claims/Yin_C_F0701_v1.md#reduction) | Joint proportions, diagonal conditioning and subsequences. |
| [Finding](#finding) | [Full list](../../claims/Yin_C_F0709_v1.md#algebra) | Selectors and bounded expansions through the enlarged alphabet. |
| [Finding](#finding) | [Two markers](../../claims/Yin_C_F0694_v1.md#words) | Copy supports and inverse correction. |
| [Finding](#finding) | [Class maps](../../claims/Yin_C_F0707_v1.md#directions) | Factorization and force identity with the changed direction. |
| [Finding](#finding) | [Center](../../claims/Yin_C_F0709_v1.md#center) | Paired algebra, volume, tails and degrees. |
| [Finding](#finding) | [Physical inverse](../../claims/Yin_C_F0709_v1.md#sample) | Actual border, nullity and error translations. |
| [Finding](#finding) | [Vector estimates](../../claims/Yin_C_F0710_v1.md#statement) | Covariance and scope of the single-component provision. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0710_v1.md#ordinary) | Exterior tests and whole records. |
| [Finding](#finding) | [Observation](../../claims/Yin_C_F0710_v1.md#observation) | Full-vector recovery and prescribed interpolation before averaging. |
| [Finding](#finding) | [Cut pools](../../claims/Yin_C_F0703_v2.md#sites) | Within-class order, availability and degrees. |
| [Finding](#finding) | [Old variables](../../claims/Yin_C_F0696_v1.md#count) | Additional rows and rank saving. |
| [Finding](#finding) | [Reverse law](../../claims/Yin_C_F0696_v1.md#reverse) | Required present-mark weights and area transfer. |
| [Finding](#finding) | [Resolvent](../../claims/Yin_C_F0698_v1.md#observation) | Both orders at the same alternative. |
| [Finding](#finding) | [Disks](../../claims/Yin_C_F0703_v2.md#disk) | Positive sections, ratio menus and probe transfer. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_F0703_v2.md#derivative) | Multilinearity and both endpoints. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_F0709_v1.md#limit) | Stack and rank tests, compression and probability conclusions. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0709_v1.md#example) | Repeated factors and odd-size denominator. |
| [Finding](#finding) | [Median test](../../claims/Yin_C_F0701_v1.md#off) | Necessary deterministic signs and mismatch bound. |
