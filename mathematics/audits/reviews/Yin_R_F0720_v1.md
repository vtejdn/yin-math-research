---
author: Yin
---

# Independent review of prediction from few centers and recovery modulo the predicted space

<a id="finding"></a>
## Positive returns and the conditional rectangular estimate

On 2026-12-27T08:23 UTC an isolated agent outside proof development reviewed the full statement and argument of [Yin_C_F0716_v1](../../claims/Yin_C_F0716_v1.md#statement), candidate dated 2026-12-27T08:19.
The initial review used the candidate, its fixed mathematical inputs, the indicated Task scope and applicable rules, without development discussions, defenses or prior findings.

**Verdict.** The proof establishes the claim under its stated product, exposure and uniform compact family hypotheses.
I found no mathematical gap requiring repair.
The result gives an initial recovery at a prescribed level and leaves the exterior equations and any comparison across levels to separate arguments.

### Probability and counting

Write \(a n\) and \(a_1 b_n\) for the lower neighbor and degree bounds.
For the incidence tests the expected number of marks at leaves of degree above \(4b_n\) is at most \(n b_n e^{1-(5-e)b_n}\), by conditioning on each mark separately.
For the other test the mean for a fixed center set is at most \(n+b_n\le 2n\).
The union costs at most \(\exp((\log 2+2(e-1)-8)n)\) in failure probability.
Both bounds work on the original independent unordered pairs with probabilities at most \(b_n/n\).
Deleting edges only decreases the counts.
When the graph is selected later, the original incidence test must be charged before passing to the section.
A bound on its unconditional cost need not hold on every conditioned section.

In the prescribed product one can reduce the probability floor to \(p_0/2\) after the incidence tests.
This increases the conditional average rejection by at most a factor two, so take \(r=\sigma^2 p_0/(2M_0)\) and initial tolerance at most \(r/16\).
Conditional on the degree, the other rows and the surviving marks after a uniform deletion, the old leaf and its replacement are independent uniform choices from the same alphabet.
Thus the sum of squares of the conditional positive label probabilities gives the return mass after normalization, with lower bound \(r\) by Cauchy–Schwarz.
The degree cut is invariant, so reversibility retains at least half the mass for weak score order and charges reverse failures to the conditional average at the alternative.
The identity costs at most \(2/(an)\) since \(K b_n=o(n)\).
This leaves mean success mass at least \(r/4\).
The mass is bounded by one, hence at least \(r/8\) on a conditional fraction at least \(r/(8-r)\).

Each ordered exchange has weight at most \(2/(a a_1 n^2 b_n)\).
Consequently one can take \(c=r a a_1/16\) in the count \(c n^2 b_n\), independently of the incidence tolerance.
Fixing a most frequent replacement leaves at least \(c n b_n\) different marked edges, since an old edge and the replacement determine the exchange.
After taking \(\xi<c/2\), the retained counts \(d_l\) sum to at least \(c n b_n/2\) and satisfy \(d_l/b_n\le4\).
The chord bound for \(1-e^{-x}\) on \([0,4]\) gives the claimed expected coverage \(c(1-e^{-4})n/8\) in \(\lceil n/b_n\rceil\) draws.
Dropping repeated and unused draws leaves only centers.

### Exposure and the size of the list

At a fixed \(C,u\) the full incident records supply both the marked edge and the unmarked candidate at \(u\) for each successful choice.
Subsets of the at most \(8n\) marked edges with distinct leaves already specify the assignment of centers.
No additional permutation is needed.
Ignoring all tests using other pairs can only enlarge the enumeration.
The bound \(2^{9n}n^{O(1)}\) includes all \(C,u\) and common alternatives.
For each selection, the span of the \(d\) coefficient columns contains the vector predicted by the common replacement values, so the distance is at most \(\sqrt{|J|}M\).
A bounded list of monomials enlarges the column count by at most its length.

For a fixed partition with \(C\subseteq P\), the list and the maps can be fixed using the incident records and the independent auxiliary data.
The auxiliary independence here is with respect to the full records, so conditioning jointly leaves the interior pairs unchanged.
The success event, the selected section and the common input tests are never included in this conditioning.
This distinction permits sample selection from the lists after the simultaneous estimate.
The size of \(C\) is \(o(n)\), and a restriction of the observed sites can only decrease the dimension of the restricted space.
The retained class proportions must still satisfy the rectangular hypotheses.

### Dimension and recovery

Let \(I'_s=D'_sE_s+\sum_{j,t}B'_{sjt}E_t\) and \(E_t^0=E_t\cap\ker T_t\).
Projection onto the added output has image \(T_sE_s\), and its kernel in \(I'_s\) has first coordinates exactly \(D_sE_s^0+\sum_{j,t}B_{sjt}E_t\).
Rank-nullity therefore gives
\[
  \dim I'_s-\dim E_s
     =\dim\left(D_sE_s^0+\sum_{j,t}B_{sjt}E_t\right)-\dim E_s^0 .
\]
When some \(E_t^0\ne0\), restricting the noise inputs to \(E_t^0\) yields the old weighted lower bound \(\mu\).
Otherwise a nonzero family has a nonzero noise image by joint injectivity of the noise maps alone.
Its gain is at least \(\min_s v_s\), uniformly positive on the compact family.
This same injectivity supplies the cap estimate with the new observation maps zero.
Joint injectivity only after adding the observation would be insufficient.
For example, with one scalar class, \(D=B=0,\ T=I\) and \(Z\) the constant vectors, a constant input can disappear entirely in the quotient.

Allocate the small translation dimension allowance to \(\dim\mathcal E+\dim Z\), shrinking the separate fractions first.
In the cap proof the row copy count can be increased for the new rate before shrinking the parameter fraction and choosing the single-row threshold.
In the cross rectangle the projection discards the augmented translations within this same dimension allowance.
The positive fraction of Gaussian covariance eigenvalues survives, so decreasing the fixed radius in (14) gives the increased rate.
The coupling error probability can then be reduced at fixed accuracy for each fixed mesh, and the mesh count still costs at most \(e^n\) eventually by choosing the grouping parameter large.
The increase \(C_1+2\) absorbs the additional \(e^{C_1 n}\) tests.
Only the marginal common input failures are paid separately, once.
For dependent components the copies are whole rows of vectors and the \(o(n)\) exceptional row losses in the projected covariance preserve a positive linear count.
None of these conditional bounds requires independence between tests.

Taking \(z=-\Pi_Z(Tx)\) as the extra translation realizes the orthogonal representative of the quotient observation.
Its insertion in the augmented output is isometric, so restricting the resulting recovery map preserves the \(n^2\) bound in (5).
For (4) divide by the \(\lceil\theta n\rceil\)-th largest site norm when positive, discarding at most \(\lceil\theta n\rceil-1\) sites.
A zero order statistic or fewer than \(\lceil\theta n\rceil\) sites gives the bound directly.

### Applications and source scope

For the two measured terms the first row of \(-H_l^{-1}H_u\) uses the two signed candidate changes and the known component coefficients.
The common values are \(L_u,T_u\), with no division by the small component coefficient.
For an oblique direction the common phase leaves the single coefficient \(-d_{iu}/d_{il}\) in the prescribed orientation.
These examples verify the predictor form only.
Any use of the rectangular conclusion still requires the separate noise injectivity test.
In particular an added scalar invisible to every noise, as in the [observed extension](../../claims/Yin_C_F0706_v1.md#lists), cannot simply be retained as an independent input to this argument.
Restoring omitted center columns in the original equations also remains necessary.

I checked the cited project inputs at the uses below and found no missing substantive external attribution in this deduction.
This review takes the underlying array estimates as inputs and does not re-audit their source proofs, the full convergence arguments or completion of the Task.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0716_v1.md#statement) | Positive probability, incidence tests, success fraction, distinct leaves and prediction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0716_v1.md#argument) | Whole proof, including tolerances, weights, single replacement and coverage. |
| [Finding](#finding) | [Menus](../../claims/Yin_C_F0716_v1.md#menus) | Full incident records, enumeration and order of conditioning. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0716_v1.md#rectangle) | Augmented weighted gain, conditional list, quotient norm and linear recovery. |
| [Finding](#finding) | [One level](../../claims/Yin_C_F0716_v1.md#consequence) | Order statistic, measurement examples and limits on later use. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations and finite inverse context only. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_F0630_v1.md#returns) | Product kernel, labels, score order and reverse tolerance in (2)–(3). |
| [Finding](#finding) | [Replacement](../../claims/Yin_C_F0683_v1.md#base) | Conditional weights and common replacement count. |
| [Finding](#finding) | [Records](../../claims/Yin_C_F0441_v1.md#sampling) | Pair independence, candidate data and mark law. |
| [Finding](#finding) | [Rectangular hypotheses](../../claims/Yin_C_F0700_v1.md#statement) | Maps, weighted inequality, dimension allowances and conclusions (4)–(5). |
| [Finding](#finding) | [Entry vectors](../../claims/Yin_C_F0710_v1.md#statement) | First assertion, whole-vector copies and covariance losses. |
| [Finding](#finding) | [Margin](../../claims/Yin_C_F0700_v1.md#margin) | Compactness, marginal input events and conditioning. |
| [Finding](#finding) | [Cap](../../claims/Yin_C_F0700_v1.md#cap) | Adjustable exponent and order of parameter choices. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0700_v1.md#cross) | Projected covariance, Gaussian exponent, coupling and net costs. |
| [Finding](#finding) | [Exterior equations](../../claims/Yin_C_F0706_v1.md#iteration) | Original columns still needed for omitted sites. |
| [Finding](#finding) | [Two terms](../../claims/Yin_C_F0713_v1.md#equations) | Coefficients and common predictor values in (7). |
| [Finding](#finding) | [Oblique changes](../../claims/Yin_C_F0711_v1.md#phase) | Common phase and ratio of ordered changes. |
