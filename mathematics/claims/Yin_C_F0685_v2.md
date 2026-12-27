---
author: Yin
---

# Convergence in probability on every size for a strictly expanding numerator

<a id="statement"></a>
## Arbitrary denominator factors

In [the singular denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take a fixed affine realization
\[
  M_z=\begin{pmatrix} D_{\rm out}-z & C\\ B& Q\end{pmatrix},\qquad
  R_n=D_{\rm out}(W)-C(W)Q(W)^\dagger B(W),\qquad
  R_\infty=D_{\rm out}(s)-C(s)Q(s)^{-1}B(s).
\]
Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc).
In particular strict upper entries in each letter are centered with second absolute moment \(1/n\).
Use any coupling across sizes and allow restriction to a deterministic subsequence.
Let \(s\) be a free standard semicircular family in a finite von Neumann algebra with faithful normal trace.
Suppose \(Q(s)\) is injective and \(M_z\) is [strictly expanding](Yin_C_F0424_v1.md#statement) off finitely many levels.

Use the Moore–Penrose inverse on every finite sample and the affiliated inverse at the free tuple.
With output order \(m\), algebraic eigenvalue multiplicities, individual masses \(1/(mn)\) and normalized free output trace, one has
\[
               \mu_{R_n}\Longrightarrow \mu^{\rm Br}_{R_\infty}
                                      \quad\text{in probability}.
\]
The mean measures converge weakly.
Logarithmic potentials centered by their respective unit disk means converge in probability in every finite local \(L^v,\ v\ge1\).
Every positive finite moment of each centered disk norm error tends to zero.
These conclusions require no condition on the strict factors of \(Q\), on entry phases or on the probability of exact invertibility.
They concern the original unconditioned array law.

This removes the outside noise hypothesis in [the earlier comparison](Yin_C_F0685_v1.md#statement).
For example the [silent triangular block together with an alternating singular block](Yin_C_F0688_v1.md#test) gives a strict numerator with two noiseless denominator factors and a singular denominator at every odd size.

<a id="argument"></a>
## Where the outside noise was needed

We use the earlier argument with two replacements.
We check the dependencies of the comparison because the two replacements use different sets for the original equations.

Use [the reduction by phase distances](Yin_C_F0685_v1.md#setup).
The constant-type result and the limit in the separated regime already permit every denominator with the stated free injectivity.
The nonconstant strictly expanding middle type has an active letter.
It remains to consider a subsequence with a fixed compatible signing of the middle noises and vanishing phase distance.
Keep its deterministic gauges, first ordinary set \(O_0\), marked letter, rational form \(K_j\), fitted output change, triangular selector changes and score
\[
                         \zeta=\min(1,e_*+h_*).
\]
Use the common channel changes on the two orientations with the signed transpose on the second.

On an alternative member use [the prescription for arbitrary denominator factors](Yin_C_F0688_v1.md#statement) in place of the noisy-factor prescription.
It gives exactly the ordered pair of middle targets \(K(L),\tau K(L)\), where \(K(L)\) is supported on the middle, and the two separate targets with scale \(\zeta\).
It also gives the two additional equations at the secondary leaves, the same deterministic subexponential cost and the [failure estimate averaged over reverse exchanges](Yin_C_F0688_v1.md#conclusion).
The matrix lists for this application are on \(O_0\), including the original omitted columns and Gaussian ranges.
Use [the order of the tests there](Yin_C_F0688_v1.md#order) before fixing the second preparation.
In particular its additional variation at a fixed column is an internal sampling with its own law.
Its success need not be imposed by conditioning the remaining marks or the fresh entries of another experiment.

On the base member use [the three observations with arbitrary constant factors](Yin_C_F0687_v1.md#statement).
They have the original conclusions (3) and (4) of the simultaneous site and operator estimates.
The [full forces in this application](Yin_C_F0687_v1.md#application) are important.
The test treats their original right sides by using the common row identity before relying on estimates after quotienting.
In particular the hypotheses require no bounds on the neglected coordinates or on the original kernel and cokernel contributions.

Use the smaller set \(O=T^c\subset O_0\) of [the second preparation](Yin_C_F0688_v1.md#exterior), with \(O_1=O\setminus A_{\rm res}\) off its reserved interval.
Take all allowed fitted translations and their conjugates, the two ranges of omitted columns, the failed endpoints and the transverse Gaussian prefixes.
These are the data required in [the preparation of both estimates](Yin_C_F0684_v1.md#statement).
The extra directions from the prescription lie in the same allowed families with sublinear dimensions.
Their independent spans can be added before the second site choice.
The available supports for the sparse drives avoid the second erasures and retain the projection bound onto this enlarged space.
Fix \(m_n\gg(\log n)^{10}\) by sufficiently late starts of its ordinary schedule, since the switching fraction at every fixed stage is positive.
Use the additional independent probes masked to vanish on the deterministic reserved interval only in the site test, as allowed in [the common ordinary construction](Yin_C_F0680_v1.md#statement).
The initial matrix \(X\) of (2) of the earlier comparison uses exactly this \(O_1\) for the actual member and all compared corners.
It is fixed before sampling these probes.
The identity drives still solve the larger equations on \(O_0\), with sources on the available sites.
Restricting the two physical columns for the base test to \(O\) requires only the additional omitted columns.
The arguments for the raw forces, compression of the three-group inverse and initial rank in the earlier setup require just the triangular changes, Gaussian transversality and sublinear kernel dimensions, which are unchanged.

<a id="return"></a>
## Applying the two estimates together

Use [the rows (4)–(5) and the site selection](Yin_C_F0685_v1.md#primary) on the base.
For the masked probe combinations the sparse site estimate on the base supplies precisely the bound on all three target functionals by the three measured ones on each fixed positive site fraction.
The denominator cleared for the minors remains of degree \(O(n)\) since the fitted channel changes have the same bounded degrees.
The score is fixed over levels.
The number of selected primary sites, polynomial occurrences and conditions in the Boolean derivative argument is fixed before the alternative tests.
The bound \(b\ge 2d^2+s_0+m_0+s_1\) of the new prescription, with physical order \(d\), can be met by the same choice of a sufficiently large fixed width.
Here \(s_1\) includes the rows of the two additional equations.
All comparisons use one residue class for the label \(\dim\ker Q(W)\).

Apply [the positive section argument](Yin_C_F0685_v1.md#exchange) through the Boolean derivative estimate.
The disjoint groups of changed leaves yield the scalar drives \(\bar d_{hl}\) and \(\sigma_*d_{hl}\) in the two ordered responses, with polynomial lower stretch.
Their discrepancy is at most \(n^C\varepsilon(t')\) on the alternative \(t'\), where \(\varepsilon=e_*+h_*\), by the retained pair estimate and the lower quantile requirement on that member.
Thus they meet the new alternative prescription.
The same old-data support convention permits the two additional leaf equations.
The reverse estimate is integrated on the covering disks before taking the positive section.
This uses the original unconditional probability law and the indicated uniformity over the lists.

For the passage to (7) of the earlier proof, apply [the two-leaf calculation (31)](Yin_C_F0683_v1.md#base) with this new prescription.
In that calculation the multiplication of the identity responses by the two marked coefficients uses just the support of \(K(L)\) and the transposed coefficient with its sign.
The two ordered resolvent identities use just the two additional equations, the common linear equations and equality of the labels.
The resulting actual weights in the first product are \(d,d'\), and in the second \(\bar d,\bar d'\).
The score order gives \(\zeta(t')\ge\zeta(s)\) for the retained base \(s\).
Replacing \(\bar d/d\) by \(\sigma_*\) uses the weighted second product at \(t'\), with an exact replacement if \(\zeta(t')=0\).
The common prediction space on the selected leaves is still the span of the ratios \(-d'/d\) and their conjugates, of dimension at most two.
No outside noise hypothesis enters this calculation after the response bounds.
This verifies the disk goal for the three observations, including the same number of choices and area and probability losses.

Finally in [the transfer (8)–(11)](Yin_C_F0685_v1.md#transfer) the linear family on the common tuple of independent probes has the same number of parameters.
The sitewise coefficient maps are still fixed across sites.
Use the second base estimate with \(k\le\lceil(\log n)^9\rceil+6\), the observation space of dimension at most two and the measured weights (8).
Its family of spaces is fixed before the probe draws at all menu indices.
Both the logarithmic loss \(O((\log n)^2+k\log(e n/k))\) and the number \(O((1+\log n)^2)\) of additional site dimensions per selected pair are unchanged.
The two one-sided changes of weights are thus still bounded linear operations on the same three recovered outputs, giving (11).
The [two coefficient estimates](Yin_C_F0685_v1.md#coefficients) give the full-ball derivative tests for the joint direction and the two separately weighted directions.

Use [the weighted determinant and subsequence argument](Yin_C_F0685_v1.md#comparison).
The rank estimates apply to the single middle type and use free injectivity of \(Q\) for the kernel count.
The outside groups are absent from the remaining square in the changed completion.
The bound for its transpose defect follows from the actual fit on \(M_z\) and the real compression, also at zero weight.
This gives the stated weak and centered limits on further subsequences and hence in probability, with the same boundedness argument for the mean measures and disk moments.
The proof uses no assertion of almost sure weak convergence under the general qualitative hypotheses.

## Current assessment

[Selected decision](#decision-arbitrary-denominator-reviewed)

## Assessment history

### Decision arbitrary-denominator-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:56 |
| status | open |
| reason | The new estimates treat the base and alternative without noise assumptions on the outer factors. Their simultaneous use with the original inverse, masks and determinant tests awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Strict numerator and arbitrary denominator factors](#statement) | All-size convergence in probability, weak convergence of the means and centered finite local powers and moments. |
| argument | [Substituting the two estimates](#argument) | Whole argument including the common preparations on the two ordinary sets and the passage to the conclusion. |
| support | [The return argument](#return) | Reverse exchanges at the same score, shared variables and determinant limit. |
| support | [the singular denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular denominator question and its full-sequence convention. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Upper-entry normalization, independence, qualitative tests and cross-size coupling. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion for the middle tuple. |
| support | [the earlier comparison](Yin_C_F0685_v1.md#statement) | Preceding conclusion with the stronger outside noise hypothesis, for comparison. |
| dependency | [silent triangular block together with an alternating singular block](Yin_C_F0688_v1.md#test) | Admissible example with two silent scalar factors. |
| dependency | [the reduction by phase distances](Yin_C_F0685_v1.md#setup) | Phase reduction, raw slots, transversality and rank. |
| dependency | [the prescription for arbitrary denominator factors](Yin_C_F0688_v1.md#statement) | Alternative-member prescription at all weights, without the outside noise hypothesis. |
| dependency | [failure estimate averaged over reverse exchanges](Yin_C_F0688_v1.md#conclusion) | Average failure estimate over the prescribed reverse exchanges. |
| dependency | [the order of the tests there](Yin_C_F0688_v1.md#order) | Order of the transfers, choices and marginal experiments. |
| dependency | [the three observations with arbitrary constant factors](Yin_C_F0687_v1.md#statement) | Base-member estimates without the outside noise hypothesis. |
| dependency | [full forces in this application](Yin_C_F0687_v1.md#application) | Original forces retained through the two quotient recoveries. |
| dependency | [the second preparation](Yin_C_F0688_v1.md#exterior) | Available sites, translations, supports, and joint preparations. |
| dependency | [the preparation of both estimates](Yin_C_F0684_v1.md#statement) | Original scope of the operator and site hypotheses for the extension. |
| dependency | [the common ordinary construction](Yin_C_F0680_v1.md#statement) | Adding masked Gaussian columns without changing the sites. |
| dependency | [the rows (4)–(5) and the site selection](Yin_C_F0685_v1.md#primary) | Use of the three base rows, deficits and joint representations. |
| dependency | [the positive section argument](Yin_C_F0685_v1.md#exchange) | Uniform section sizes, grouping and Boolean derivative estimate. |
| dependency | [the two-leaf calculation (31)](Yin_C_F0683_v1.md#base) | Algebra after the alternative-member prescriptions and common prediction space. |
| dependency | [the transfer (8)–(11)](Yin_C_F0685_v1.md#transfer) | Uniform filters and operator estimates on successful tuples. |
| dependency | [two coefficient estimates](Yin_C_F0685_v1.md#coefficients) | Coefficient estimates with the actual identifications. |
| dependency | [the weighted determinant and subsequence argument](Yin_C_F0685_v1.md#comparison) | Weighted determinant comparison, compact exhaustion and consequences. |

### Decision arbitrary-denominator-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:09 |
| status | proved |
| reason | The independent review verifies both replacements on the common schedule, with the original alternative equations and the smaller ordinary set for recovery at the base. The compression and weighted determinant argument therefore give the stated limits with no additional condition on the strict factors of the denominator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Strict numerator and arbitrary denominator factors](#statement) | All-size convergence in probability, weak convergence of the means and centered finite local powers and moments. |
| argument | [Substituting the two estimates](#argument) | Whole argument including the common preparations on the two ordinary sets and the passage to the conclusion. |
| support | [The return argument](#return) | Reverse exchanges at the same score, shared variables and determinant limit. |
| support | [the singular denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular denominator question and its full-sequence convention. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Upper-entry normalization, independence, qualitative tests and cross-size coupling. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion for the middle tuple. |
| support | [the earlier comparison](Yin_C_F0685_v1.md#statement) | Preceding conclusion with the stronger outside noise hypothesis, for comparison. |
| dependency | [silent triangular block together with an alternating singular block](Yin_C_F0688_v1.md#test) | Admissible example with two silent scalar factors. |
| dependency | [the reduction by phase distances](Yin_C_F0685_v1.md#setup) | Phase reduction, raw slots, transversality and rank. |
| dependency | [the prescription for arbitrary denominator factors](Yin_C_F0688_v1.md#statement) | Alternative-member prescription at all weights, without the outside noise hypothesis. |
| dependency | [failure estimate averaged over reverse exchanges](Yin_C_F0688_v1.md#conclusion) | Average failure estimate over the prescribed reverse exchanges. |
| dependency | [the order of the tests there](Yin_C_F0688_v1.md#order) | Order of the transfers, choices and marginal experiments. |
| dependency | [the three observations with arbitrary constant factors](Yin_C_F0687_v1.md#statement) | Base-member estimates without the outside noise hypothesis. |
| dependency | [full forces in this application](Yin_C_F0687_v1.md#application) | Original forces retained through the two quotient recoveries. |
| dependency | [the second preparation](Yin_C_F0688_v1.md#exterior) | Available sites, translations, supports, and joint preparations. |
| dependency | [the preparation of both estimates](Yin_C_F0684_v1.md#statement) | Original scope of the operator and site hypotheses for the extension. |
| dependency | [the common ordinary construction](Yin_C_F0680_v1.md#statement) | Adding masked Gaussian columns without changing the sites. |
| dependency | [the rows (4)–(5) and the site selection](Yin_C_F0685_v1.md#primary) | Use of the three base rows, deficits and joint representations. |
| dependency | [the positive section argument](Yin_C_F0685_v1.md#exchange) | Uniform section sizes, grouping and Boolean derivative estimate. |
| dependency | [the two-leaf calculation (31)](Yin_C_F0683_v1.md#base) | Algebra after the alternative-member prescriptions and common prediction space. |
| dependency | [the transfer (8)–(11)](Yin_C_F0685_v1.md#transfer) | Uniform filters and operator estimates on successful tuples. |
| dependency | [two coefficient estimates](Yin_C_F0685_v1.md#coefficients) | Coefficient estimates with the actual identifications. |
| dependency | [the weighted determinant and subsequence argument](Yin_C_F0685_v1.md#comparison) | Weighted determinant comparison, compact exhaustion and consequences. |
| review | [Independent review](../audits/reviews/Yin_R_F0689_v2.md#finding) | Independent review of convergence in probability for a strict numerator and arbitrary denominator factors. |
