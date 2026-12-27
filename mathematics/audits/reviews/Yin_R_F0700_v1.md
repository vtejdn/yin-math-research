---
author: Yin
---

# Identity responses with varying channel data and reverse exchanges

## Finding

On 2026-12-27T05:58 UTC I independently checked for Yin the complete statement and argument of [F0696 v1](../../claims/Yin_C_F0696_v1.md#statement) at its [candidate decision](../../claims/Yin_C_F0696_v1.md#decision-varying-responses-candidate).
I worked in a separate agent context with no role in the development, starting with the fixed candidate, then checking its declared inputs and the directly needed definitions and estimates.
I received no development discussion, author defense or earlier review.
**The proof passes at the stated scope, including the reverse average.**
I found no remaining mathematical gap for this claim.

The dimensions, complexity bounds, ordinary preparation and prescribed menu are fixed as in the cited hypotheses.
In particular the common conditions are complex linear rows, and for each assignment the old data include the prescribed coefficients of the rational formulas in (1).
The simultaneous quantifier permits the common parameters, channel data, sources, solutions, common rows and deletions to vary with the sample.
It does not permit a new arbitrary table of old coefficients selected from the observed responses.
That distinction matters even with bounded supports, as [the adaptive weights example](../../claims/Yin_C_F0626_v1.md#limits) shows.

### The listed targets and the correction

Apply (8) of F0695 to the row obtained from \(\lambda\) by composing on every axis with a single noise coefficient.
The bounded drift expansion there gives a noise image with value at least a fixed multiple of the maximum over \(\mathcal U_0\) whenever the maximum is positive.
An observation fraction on which all these values are smaller than the threshold in (3) would give a factor at most \(\sqrt n\exp(C\log^2 n-2h)=o(1)\) in (8).
A zero maximum needs no estimate.
This uses the least stretch of the drives and the projection test on the entire sparse support, including the missing sites.
The bounded product expansions in F0695 are polynomial identities before specialization, so loss of dimension of the evaluated span causes no loss here.

For \(K=\ker C_0\cap\ker Y_i\), the map sending \(\rho\operatorname{vec}(X_i)|_K\) to \(\rho v_i\) is well defined and bounded by \(e^{128h}\) if the dual inequality holds.
Extending this functional gives the required vector in \(K\), also when the restricted map has deficient rank.
Failure thus gives (4), since the annihilator of \(K\) is precisely the combined row space.
Zero targets cannot fail.
Subtracting the residual times \(v_i\) gives (5) with scalar errors below \(e^{-128h}\), even for arbitrarily small nonzero \(v_i\).
A basis containing that target can be indexed by a sublist and coordinate vectors, from a finite menu common to all sites.
One may keep a common deletion pattern among a positive fraction of failures.
Consequently all allowed deletions are covered on the good sites, and a bounded sum can use a single deletion pattern throughout, absorbing its fixed coefficient cost in \(e^h\).

### The fresh rows and the dimensions

The bounded outdegree of the additional supports gives an independent subset of the failing sites of positive density.
Choosing \(\tau\) small leaves a positive fraction of the witnesses to each nontrivial inequality in (3) outside the selected sites, leaves and sparse sources.
The fixed-dimensional threshold patterns and successive span drops in F0626 therefore give both counts with threshold \(e^{-2h}/2\) and a positive fraction chosen after \(\lambda_0\).
The resulting span contains every target image, including the drift, by testing its annihilator.
Invertibility of the substitution rules out a nonzero target killed by every coefficient, so \(r\ge1\).

For each fixed rectangle, the omitted columns in both orientations, their prescribed multipliers, independent spaces and selected edge records are old.
The possible \(P_*\) have total log count \(o(n)\) by the sublinear size bound.
Fixing their indices for the union does not condition the rectangle on the endpoint tests.
Neither nullity nor existence of solutions nor success of the ordinary preparation is conditioned upon.
On the original sample, a failure at sufficiently many sites together with these tests implies existence of the relaxed witness.

The full repeated operator has nullity \(bd\dim\ker N(W)=o(n)\).
Deleting input columns costs at most \(D(|T|+|J_1|)\) in codimension, and the surjective output restriction followed by \(N'\) cannot increase that codimension.
This gives \(k_0\), including the empty minor when \(r=D\).
In the complementary equations the columns for the designated coordinates vanish identically by \(N'\mathcal U_0=0\).
This annihilation is retained in the relaxed witness before freeing the interpolation lists for the monomial count.
Thus the pivot expressions and the uncorrected leaves in (1) are independent of those coordinates.
Equation (5) eliminates \(b\) coordinates for \(q-1+s_0+m_0+s_1\) new complex parameters per corrected site.
Translations and sparse right sides cost \(o(n)\) more.
Taking \(D\lambda_0+\delta_1<\tau/4\) with strict slack gives (6).

### Stability and rank

Only the old scalar letter entries and the drift weights multiply the correction coefficients in the projected equations.
The polynomial norm bound and summation over at most \(n\) sites give errors at most \(e^{-64h}\) along the listed directions.
No inverse of a target basis or of the coordinate projection enters that bound.
The half exponent in the fresh derivative test gives a radius ratio \(O(e^{-4h}/e^{-2h})=o(1)\).
The test concerns independent unordered pairs with the required row orientation, so the two counts suffice even with atoms and dependent real and imaginary parts.
Repeated or zero directions add only finitely many tests.
The simultaneous table argument allows the witness lists to depend on the sampled rows.
Its finite polynomial tests admit the [real quantifier elimination convention](../../claims/Yin_C_F0583_v1.md#convention).

The mixed determinant derivative estimates bound the principal minors used in the path weights of F0626.
The resulting comparison (11) applies since \(e^{-64h}<e^{-32h}\).
At a fixed witness all word polynomials use the same nodes and weights, giving nonzero diagonal and off-diagonal ratios at most \(e^{-32\delta n h}\) after separation.
Their sum in each row tends to zero since \(M\) is fixed.
The complex square in (12) leaves the old variables unconjugated.

Cramer's rule is affine in the remaining input and right side variables for fixed common parameters.
The extra row substitution multiplies these by site multipliers only once.
The minor and product of old rational denominators have total degree \(O(n)\) in the fixed parameters.
Clearing a common power across all words costs \(O_L(n^2)\) degree there and leaves \(O(Ln)\) total degree in the old variables with constant independent of \(L\).
The cross lists and their conjugates contribute \(O(\lambda_0 n)+O(1)\) variables of degree \(O_L(n)\).
After the fixed exponential costs of discrete choices, bad rows and separation, the lower log rank exceeds the upper by at least
\[
  (3\tau/4-3\delta D)n\log L-O(n)-O_L(\log n).
\]
Here the cross monomial cost is below \(n\) by shrinking \(\lambda_0\) after \(L\).
The simultaneous table estimate permits this order, with the count fraction chosen last.
The positive gap thus gives the required arbitrary fixed conditional exponent.

### Reverse assignments and limits

At the actual member, fix the common witness before sampling exchanges.
A mean failure fraction above \(\epsilon\) gives probability at least \(\epsilon/2\) of detecting at least \(\epsilon n/2\) failures by boundedness.
Counting trivial exchanges separately changes the fraction by \(O(1/n)\).
For a prescribed ordered pair the conditional weight is bounded by the present-mark indicator times
\[
  \frac{50}{b_n(n/20-2b_n+1)}\le \frac{C}{n b_n}.
\]
The two leaf blocks use exposed weights and common channel maps, acting complex linearly on the axis variables.
The cross columns avoid the selected leaves, so the full selected records, including the indicators, are jointly old under the independence hypothesis.
All other degree, eligibility and selection restrictions can be dropped for the conditional estimate.
Disjoint center and leaf sets make the required edges distinct even for shared leaves.
Their indicators cost at most \((b_n/n)^{|S_1|}\) in expectation.
The \(n^2\) ordered possibilities per row therefore leave only a fixed exponential cost.
This weighted calculation requires no simultaneous assertion over arbitrary response-dependent assignments.

Summability and the first Borel–Cantelli lemma suffice for arbitrary cross-size coupling.
For a fixed disk and fixed exchange law, integration of the uniform estimate followed by Markov's inequality gives the asserted relative-area version on measurable admissible levels.
The same bound works on every disk.
The proof gives neither a bound on inverses on singular samples nor a convergence result for the full Task.

I checked the cited mathematical interfaces at their indicated scopes and found no missing substantive source input.
This finding takes the established recovery and fresh-row results as inputs and does not repeat independent reviews of their full upstream proofs or assess priority.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0696_v1.md#statement) | All quantifiers, costs, varying lists and prescribed additional rows. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0696_v1.md#argument) | Whole proof including both probability assertions. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0696_v1.md#correction) | Duality, scalar errors and changing bases. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0696_v1.md#rectangle) | Selection, independence, containment and exact equations. |
| [Finding](#finding) | [Parameter count](../../claims/Yin_C_F0696_v1.md#count) | Rank, elimination and rational dependence. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0696_v1.md#interpolation) | Uniform weighted comparison and rank contradiction. |
| [Finding](#finding) | [Reverse exchanges](../../claims/Yin_C_F0696_v1.md#reverse) | Actual member, weighted union and measurable disk averages. |
| [Finding](#finding) | [F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the singular evaluation problem only. |
| [Finding](#finding) | [F0695](../../claims/Yin_C_F0695_v1.md#statement) | Bounded tuples, fixed complexity and simultaneous recovery. |
| [Finding](#finding) | [F0680](../../claims/Yin_C_F0680_v1.md#statement) | Array law, ordinary preparation and translation spaces. |
| [Finding](#finding) | [F0631](../../claims/Yin_C_F0631_v1.md#gaussian) | Independent supplementary columns and projection condition. |
| [Finding](#finding) | [F0695 drives](../../claims/Yin_C_F0695_v1.md#drives) | Sparse identity sources, projection and directional observation. |
| [Finding](#finding) | [F0626 changes](../../claims/Yin_C_F0626_v1.md#changes) | Prescribed supports, old data and site equations. |
| [Finding](#finding) | [F0695 lists](../../claims/Yin_C_F0695_v1.md#lists) | Bounded expansions and left drift inclusion. |
| [Finding](#finding) | [F0643](../../claims/Yin_C_F0643_v1.md#prescription) | One-list construction and its required changes. |
| [Finding](#finding) | [F0626 rectangle](../../claims/Yin_C_F0626_v1.md#rectangle) | Sampling and sparse-functional deletion. |
| [Finding](#finding) | [F0626 fresh rows](../../claims/Yin_C_F0626_v1.md#fresh) | Two counts, independence and determinant derivative bounds. |
| [Finding](#finding) | [F0626 variables](../../claims/Yin_C_F0626_v1.md#variables) | Complementary rank and pivot calculation. |
| [Finding](#finding) | [F0626 precision](../../claims/Yin_C_F0626_v1.md#precision) | Logarithmic thresholds and half-exponent test. |
| [Finding](#finding) | [F0626 weights](../../claims/Yin_C_F0626_v1.md#weights) | Stability along listed directions and complex square. |
| [Finding](#finding) | [F0626 uniformity](../../claims/Yin_C_F0626_v1.md#adaptive) | Variable lists and order of choices. |
| [Finding](#finding) | [F0626 rank](../../claims/Yin_C_F0626_v1.md#rank) | Word count, monomial costs and arbitrary exponent. |
| [Finding](#finding) | [F0664 exchanges](../../claims/Yin_C_F0664_v1.md#exchange) | Reverse law, disjoint cuts and marked edge costs. |
| [Finding](#finding) | [F0664 directions](../../claims/Yin_C_F0664_v1.md#axes) | Two leaf equations and common axis parameters. |
| [Finding](#finding) | [F0013 v2](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization and array conditions. |
| [Finding](#finding) | [F0419](../../claims/Yin_C_F0419_v1.md#statement) | Endpoint exposure convention for the auxiliary coordinate set. |
| [Finding](#finding) | [F0398](../../claims/Yin_C_F0398_v1.md#proof) | Linear concentration (6) on a positive fraction of coefficients. |
| [Finding](#finding) | [F0570](../../claims/Yin_C_F0570_v1.md#statement) | Derivative test with no quadratic forms and no prior deletions. |
| [Finding](#finding) | [F0583](../../claims/Yin_C_F0583_v1.md#convention) | Measurability of finite polynomial conditions. |
| [Finding](#finding) | [Coste](../literature/Cos00/readme.md#ordered-real-field) | Recorded source statement for real quantifier elimination. |
| [Finding](#finding) | [F0626 limits](../../claims/Yin_C_F0626_v1.md#limits) | Boundary for unrestricted response-dependent weights. |
| [Finding](#finding) | [F0630](../../claims/Yin_C_F0630_v1.md#exchange) | Ordered positions, deletion and reverse sampling weights. |
| [Finding](#finding) | [F0441](../../claims/Yin_C_F0441_v1.md#statement) | Independent entry and candidate records and conditional mark law. |
