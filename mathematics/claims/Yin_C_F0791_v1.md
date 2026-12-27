---
author: Yin
---

# Readings of the corrected equation on most input columns

<a id="statement"></a>
## Physical and numerical data

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the finite silent correction](Yin_C_F0788_v1.md#statement) with either choice of centers.
Use its letters, site sets, inverse blocks \(F_{i,ab}\), terminal labels \(\beta\), auxiliary matrices \(U_j(i)\), reference \(o\) and numerical row weights \(a_i,b_i\).
Write \(E=e^-,\ C=I-E\) and \(F_s\) for the indicated silent inverse.
A hat denotes the limit after multiplying the receiving row by the last square root weight as in [the weighted identities](Yin_C_F0788_v1.md#weights).
We prove the preliminary column estimates needed for that equation.
The calculations of the pure factors and the initial costs were developed for Yin on 2026-12-27.

Use the observation of [the weighted physical comparison](Yin_C_F0772_v1.md#statement), including [rational predictions](Yin_C_F0774_v1.md#statement) and [the enlarged phase lists](Yin_C_F0785_v1.md#statement) when applicable, at one prescribed regular level.
Take the fixed finite bounds for the solution stacks.
Write \(\theta>0,\ h=(\log n)^3\) and call a scalar or norm small if bounded by \(\theta e^{C_1 h}\) with a fixed constant for the stipulated bounds and tolerances.
Let \(D_0\) be the regular sites used in the original path movements, with \(D\subset D_0\) the domain of the numerical recurrence.
The losses of \(D_0,D\) can be taken below the extension tolerances of the initial weighted profiles.
Take the further regular root domain where required by the enlarged phase estimate.
For incident phase lists with no prediction we use the conclusion with additional exceptional roots.

Use \(P_{ro}\) from input \(o\) to input \(r\) on the paired paths, with bounded count and length and at most fixed polynomial cost in the scalar coefficients.
Use the [original paired paths and flip](Yin_C_F0758_v1.md#paths) with all their intermediate occurrences in \(D_0\).
The [augmented input maps](Yin_C_F0779_v1.md#statement) are allowed when they meet the original path conversion hypothesis.
All prefix lengths and costs here are fixed beforehand.
In the following bounds \(P_{ro}\) multiplies the measured expressions on the left, so the two measuring rows are composed with \(P_{ro}^+,P_{ro}^-\), with scalar \(\xi=p_r\) on the second one.
We keep \(s_l,y'_l\) for the rows **before** this multiplication.
For the optional site-ratio center \(j_*\) assume that \((0,\omega_{j_*}P^-_{ro})\) has a paired expression of the same kind using a pure marker in each term.
This holds for example on a word containing an earlier ordinary occurrence of the marked noise, by [the individual pure generator (17)](Yin_C_F0758_v1.md#paths).
One can use the same hypothesis for any other designated letter in the conclusions for a site ratio.

For every sufficiently small prescribed fraction \(\epsilon>0\) the following estimates hold with probability tending to one.
Choose the output tolerances and then a sufficiently small fixed missed fraction in the scalar observation for the indicated lists.
The estimates apply off at most \(\epsilon n\) input columns \(l\) at each prescribed regular root, simultaneously for the stipulated tests in the sense of the weighted comparison.
In the incident-root version one must allow also \(\epsilon n\) exceptional roots for the given solution and observation.
The formulation at these roots follows by counting pairs as [specified below](#roots).

1. All the indicated [stable individual readings](#pure) are small on the typical inputs, including the individual summands ending in \(E\) in (11) of the physical equation at those inputs and after substitution by (12) in that equation.
   If a prefix has the stated pure companion for \(j_*\), then
   \[
        \omega_{j_*}|y'_l(P^-_{ro} E H)|\ \text{is small}             \tag{1}
   \]
   for every bounded individual input multiplier \(H\) in the fixed algebra.
   The same estimate holds with any smaller nonnegative weight.
2. Every direct list \(z_{\beta,l,j}\) in (7) of that construction for a projected letter is small in sup norm.
   At inputs on the regular domain of the fitted comparison, the direct site-ratio list for a letter with the companion hypothesis is small in the numerical diagonal norm \(v_{\rm d}\), where the norm denotes [the final diagonal seminorm](Yin_C_F0782_v1.md#statement) with the stated rescaling.
   We give also [the estimate for integrated direction costs](#direct).
3. Put
   \[
       \widehat G'_{\beta,ip}=
                  \widehat G_{\beta,ip}-\delta_{ip}\widehat\Theta_{\beta,i}.
   \]
   Use the separated raw matrix list \(\widetilde A\) from the physical calculation.
   For every \(j>0\) let \(c_l\) be the coefficient vector on that list in
   \[
         \big(\xi\, y'_l(P^-_{ro}\widehat G'_{\beta,ip}
                                      F_s B_j)\big)_{i,p}
                             =\widetilde A(c_l) .                    \tag{2}
   \]
   This coefficient gives the child column when (12) is used on the silent term, up to its overall sign.
   Then \(v(c_l)\) is small in the preceding matrix seminorm.
   This statement uses the singular count and the upper bound for the same numerical list as in (2).
   The coefficient matrices can use another auxiliary array having the original law when the same comparison is imposed on the physical solutions and all preliminary estimates are used on their original marginals.

These statements include preliminary bounds only.
We specify which estimates follow as well on all retained sites **conditional on the stable readings there**.
No lower bound is assumed for a nonzero fitted scale, or for a nonzero singular value of the unweighted channel coefficients.

<a id="argument"></a>
<a id="pure"></a>
## Pure continuations and the initial row profiles

Call a minus input matrix \(M\) admissible for the following calculation when \((0,M)\) has a paired path expression of the specified polynomial cost from an allowed input endpoint to the observed root, containing a pure marker in each term.
The marker can be a \(\Gamma_{\nu,ik}\) or the pure generator in (17).
After such a marker all further products may use individual minus factors at the current endpoint.
Indeed [individual substitution after a pure marker](Yin_C_F0775_v1.md#transfer) realizes those factors there with their prescribed minus values.
A later ordinary crossing can end at any given regular input by reciprocating its unit factor.
A bare terminal ending with an inverse may have a specified endpoint of its own.
We only change that endpoint in a product where a further ordinary noise gives the required crossing.

Use the stable power \(\mathscr I\) of the individual minus input noise ideal of [the normalized products](Yin_C_F0688_v1.md#algebra).
It contains \(E\).
Indeed \(E\) is a sum of individual terminal matrices followed by noises, hence lies in the first power, and \(E^t=E\) for every \(t\ge1\).
Thus its right and left multiples in the individual input algebra belong to the stable power.
For an admissible \(M\) the [physical last-noise movement](Yin_C_F0772_v1.md#move) with the weighted conclusion gives, on the typical inputs, smallness of
\[
        y'_l(M F B_j),\qquad y'_l(M C')\quad(C'\in\mathscr I),         \tag{3}
\]
where \(F\) is any bounded individual terminal in a fixed basis and the second list uses a bounded basis of the stable power.
To see the first assertion, use the pure prefix and end in the ordinary noise \(B_j\).
The unit at that last noise disappears in absolute value.
The last terminal occurrence in the weighted comparison may be selected at a good site for that word.
Use a fixed generating list for \(F\) and realize it from the site following the marker, with bounded local inverse conversions.
Here is the detail for moving the last terminal site if needed.

Write the last part of the prefix as a marker from input \(k\) to output \(i\), followed by an individual continuation.
For a marker \(\Gamma_{\nu,ik}\) its dependence on \(k\) uses only the functions \(\bar h_t(k)\), and a single-site pure generator has the same bounded expression at all \(k\).
One can first take the terminal at the variable \(k\) immediately after this marker, using local normalized products at \(k\) for the individual continuation.
For each fixed word the exceptional mass in the last direction comparison bounds the number of bad \(k\)'s, because the reading is pure and every last phase is a unit.
Use the [profile estimate for site occurrences](Yin_C_F0772_v1.md#profiles) at that occurrence, with the local denominator cleared, to obtain every \(k\in D_0\).
The required list with \(\bar h_t(k)\) times the shifted inverse profiles is finite and can be included in the original deterministic extension.
Alternatively change the local continuation to an unshifted one on the good \(k\)'s first and extend only these scalar phase functions.
The bounded number of words in each such conversion permits the union of their bad sets at the original smaller tolerances.
This proves the first assertion in (3).
The second follows because products in a basis of the stable power can end in a terminal followed by a noise, with all earlier individual actions absorbed into the continuation.
These arguments also apply to any polynomially bounded coefficients after the estimates on a fixed list, with an increase of the exponent constant.
This proves (1) by using \(M=\omega_{j_*}P^-_{ro}\) and \(C'=E H\).

For the first-profile calculation below use a maximum-volume row basis of the initial scalar profiles \(f\) of the minus terminals \(T^0_{\beta,i}\), with the weight \(b_i\) included as in [the scalar list rule](Yin_C_F0788_v1.md#profiles).
Take this row basis on \(D\) and denote its sites by \(i'\).
The interpolation functions \(\lambda_{i'}(i)\) have modulus at most one on \(D\) and lie in the initial scalar span.
They and the initial lists are uniformly bounded on the full sites.
In fact the initial span is contained in the space \(\mathscr L\) of [the weighted projection estimate](Yin_C_F0780_v1.md#projection), and the loss of \(D\) is smaller than the extension tolerance there.
Thus restriction to \(D\) preserves the dimension and bounds the sup norm on the full set.
The products of each interpolation function with \(h_j\) belong to \(\mathscr L\) by the choice of profiles.
In this basis each preceding common channel factor for a fixed label is the actual initial terminal \((T^0_{\beta,i'})^-\).
In particular its **paired** expression, before any marker, is available at \(i'\).
This fact avoids a separate paired realization of individual scalar monomials of an adjugate.

<a id="first"></a>
## The first pure factors

We now verify the expansions needed from (5), (6), (8) and (9) of [the physical identity](Yin_C_F0788_v1.md#equation).
For the first matrix step use the interpolation functions just obtained instead of the original initial profiles in the computation of the sums.
They are combinations in the given span.
For fixed weights all center and first diagonal maps are linear on the span, so this is just a new expression for the already specified answer.

For any one such \(f\) the matrix in (5) with \(B_j\) on the right, summed over \(j\), has channel entries in the span of
\[
           \Gamma_{\nu,i' k}^-=\sum_j P_{\nu j}\bar h_j(k) B_j
                          \quad(k\in D),\qquad \omega_j B_j .         \tag{4}
\]
Indeed use a maximum-volume basis of the rows \((\bar h_j(p))_j\) on \(D\) with interpolation coefficients \(\lambda_k'(p)\).
The first term uses the matrices \(\operatorname{diag}(f)Y_\nu\operatorname{diag}(\lambda_k')\) restricted to \(D\) on both sides.
They have bounded column norms in the square root of the expected squared norm.
The second term uses the scalar matrices
\[
                    -\delta_{ip,j}(f) V_j(i,p)/\omega_j
\]
on the same square, defined as zero at \(\omega_j=0\).
The [fitted comparison](Yin_C_F0780_v1.md#fit) and the bounded column energies give a bound \(O(n)\) on these column norms.
Thus the entries of all the scalar matrices here have polynomial magnitude with probability tending to one.
The statement holds simultaneously on the finite number of original and auxiliary arrays when their respective marginal estimates are imposed.

At the first step of [the numerical minimization](Yin_C_F0778_v1.md#mean-choice) the scalar diagonal on any column \(i\) uses the linear map
\[
                    D'\longmapsto
                       \mathbb E(e_i^* X D' e_i)/t_i .
\]
After multiplication by \(\sqrt{t_i}\) its modulus is bounded by the column bound for \(D'\) by Cauchy–Schwarz.
Use the same map on the auxiliary matrices just listed.
It follows by linearity that the first numerical diagonal, summed with the \(B_j\)'s as in (5), has the same expansion (4) with coefficients \(O(n)\) after the row weight.
For the finite approximations take the deterministic expansions in (5) on the approximated \(Y_\nu,V_j\) throughout.
No estimate on the inverse of \(\omega_j\) occurs in the resulting coefficients.
The scalar discrepancy in each of the two first subtractions of [the recursion (9)](Yin_C_F0788_v1.md#recursion) likewise has size at most \(C n\omega_j\), by the fitted comparison for the initial lists and by (4) of that recursion's terminal construction.
For the local term the site ratio is one, and for (8) it is \(h_k(o)\bar h_k(i)\).

In each of these expressions the channel before the marker is the original initial terminal at \(i'\), with its measuring prefix.
The marker in (4) can be placed with receiving site \(i'\) since its displayed matrix is independent of that site.
The first response of the recursion ends in \(F_s\) immediately after such terms.
Thus it is a sum of pure terminals with a specified marker, and each summand is left supported by \(E\) before the prefix.

<a id="later"></a>
## Subsequent matrix steps and stable terms

We explain why these expansions can be propagated even though the formal site lists in a numerical minimization were chosen before expanding the markers.
At each positive ridge first fix the original minimizers and the numerical profiles.
For the new auxiliary scalar coefficients one may extend each projection from its full current domain by [the same functional extension](Yin_C_F0780_v1.md#projection), retaining its previous values.
Only a bounded number of extra lists is needed.
One can make these extensions just for evaluating an identity, without changing any weights or original corrections.
For a list bounded by a fixed power of \(n\) after the preceding weights, its center is polynomially bounded by the extension estimate, by discarding the small fraction of weights below \(1/2\).
Use the trace loss small enough for these extra extensions from the outset.
For a designated site-ratio center the same bound holds with the preceding row weight still included.
In evaluating such terms at \(o\) use the positive lower bound there in [the anchor choice](Yin_C_F0788_v1.md#weights), also at sufficiently late approximations to this fixed-size limit.

For any additional scalar matrix \(D'\) at a step with
\[
           \sup_i\big(\mathbb E\|X_{\rm prev}^{1/2}D'e_i\|^2
                                                     \big)^{1/2}\le L
\]
apply the **fixed** projection on the earlier retained directions and numerical diagonals from [the successive normal equations](Yin_C_F0778_v1.md#successive-choice).
Its coefficient on the earlier directions has norm at most a fixed multiple of \(L\) and its numerical diagonal at \(i\), multiplied by the current square root weight, has modulus at most a fixed multiple of \(L\).
In fact the minimizing residual has expected normalized squared norm at most \(L^2\) after contraction.
Use (105) with the post-step contraction on the projected earlier directions plus diagonal to bound their coefficient vector.
Then the coordinate normal equation and the previous operator bound give the assertion for the diagonal.
This proof works for a new column since the projection on the fixed image is defined on the entire space and is linear.

Consequently, using the separated forms of (6), the extra scalar coefficients of a pure terminal give, at the next step, polynomial column bounds and polynomially bounded new numerical coefficients after the new row weights.
Their sums with the channel factors give exactly the old expressions by linearity, even when the new scalar columns are only auxiliary for the expansion.
The site multipliers and the evaluations in (8) and (9) have the same polynomial bounds.
Each new product after the first marker is an individual minus continuation.
The number of auxiliary scalar lists remains bounded since the basis indices \(i',k\) in (4), the matrix orders and the number of steps are bounded.
The exponents in the polynomial estimates can increase finitely many times.
Pass through the two limits at fixed size by compactness, including the weighted auxiliary coefficients.
For physical values use polynomial entry bounds on the actual arrays from their second moment estimates and the original uniform column estimates.
For instance on the event that the raw entries are bounded by \(n^3\), the quantized values can be taken bounded by \(n^3+1\) for the corresponding functions.
This construction gives simultaneous expansions with fixed polynomial cost after taking limits.
It requires no lower bound for the vanishing row weights.

In particular each \(\widehat G_{\beta,ip},\widehat\Theta_{\beta,i},\widehat H_{\beta,i}\) and \(\widehat R_{\beta,i}B_0\) after the prefix is a sum of the admissible first pure terms with individual continuations.
Here an expression ending in \(F_s\) followed by \(B_0\) can be kept as an individual input action at its current endpoint.
Terms with a further ordinary noise can realize that crossing at its prescribed input, since only its unit multiplier on the second component must be undone.
The terms ending in \(E\) in (11), and the terms with \(F_s B_0 E\) in (12) after multiplication by \(\widehat G'\), are therefore covered by (3) with the stable ideal.
These bounds and (1) hold also at every retained site if the corresponding stable basis estimates hold there, with the same polynomial cost.
This assertion is conditional on those basis estimates, including the required treatment of the omitted inputs and probes.

<a id="direct"></a>
## Direct sizes and integrated costs

For a fixed label \(\beta\) and a letter \(j>0\), consider the actual angular expression for \(T^0\),
\[
       s_l(P^+_{ro}(T^0_{\beta,i})^+ A_j)
                    +\xi q\,y'_l(P^-_{ro}(T^0_{\beta,i})^-B_j).       \tag{5}
\]
As a function of the last receiving site \(i\) its weighted bad mass above a small threshold is at most an arbitrarily small fixed multiple of \(n\), on typical inputs.
Indeed \(T^0\) uses the crossing \(N_{k,oi}\) and the [shifted local inverse](Yin_C_F0788_v1.md#substitution).
When using the original substitution at that occurrence, convert its blocks by the finite polynomial formula there.
Only a bounded number of words at \(i\) with fixed patterns are needed, with bounded coefficients which may depend on \(i\).
Apply (2) of the weighted comparison to each of those patterns and take the union of their bad sets in \((i,q)\) before multiplying by these coefficients and the scalar \(\gamma_i\).
This use of variable local coefficients needs no new comparison on an arbitrary site list.
Apply the same argument to the bounded number of terms in the prefix, with their polynomial coefficient bound.

For a projected letter the plus part lies in \(\mathscr L\).
Use [the projection implication for weighted angles](Yin_C_F0780_v1.md#statement) on the initial part to obtain the sup bound for its contribution to (7).
For the remaining increments after the first marker, each terminal multiplied by \(B_j\) is covered by (3) after the marker.
More explicitly their scalar coefficient functions in \(i\) are polynomially bounded after multiplication by the last weights, while the pure measurements of their fixed channel products are small.
This gives a small **weighted** sup bound for the actual continuation against \(B_j\).
On all but the small fraction with \(a_i<1/2\) it gives an ordinary bound.
Apply (1) of the angular projections to the scalar combination before multiplying its coordinates by \(a_i\), with the unit factors \(q^0_{il,j}\).
For passage through the limits use the same test on the approximating numerical functions, keeping the final physical measuring rows and solutions as fixed linear functionals at this size.
On the sites with limiting weights at least \(1/2\) the functions converge without weights, so an arbitrarily small increase of the threshold suffices.
The projection centers converge in the numerical construction.
This proves the assertion for the full projected list.

For a letter with the companion hypothesis, at the site ratio compare (5) with \(q^0_{il,j}\) first.
At every good pair the [disk comparison (4)](Yin_C_F0780_v1.md#direction) bounds the expression at \(q^0\) by six times its threshold unless the bad mass there is at least \(1/4\).
Outside the additional exceptional pairs of the fitted comparison the move to \(h_j(i)\bar h_j(l)\) costs at most \(C n\omega_j\) times the absolute minus reading before that unit.
This reading has left support \(E\) following \(P^-_{ro}\), so (1) absorbs the cost.
Here restrict this initial argument to columns \(l\) where the fitted comparison holds in the receiving variable, in particular \(l\in D\).
The initial list with this site ratio belongs to \(\mathscr L\).
Thus its bound off the allowed fraction of receiving sites gives the full sup bound by the profile estimate.
For the increments use the weighted bound after a pure marker just proved, now keeping the site ratio.
The normalized square norm of the resulting row-weighted list is exactly its diagonal seminorm \(v_{\rm d}\).
The same reasoning applies to direct site-ratio lists at exterior inputs in a larger regular set \(D_0\) where the fitted comparison holds, taking the formal diagonal list with all those letters as in the physical construction.

For any other specified inputs one can measure the whole row-weighted angular expression with \(T^-\) instead of \((T^0)^-\) in (5), using [the integrated direction seminorm (1)](Yin_C_F0786_v1.md#statement).
Use the prescribed product-coordinate list of all the formal scalar profiles on the retained rows, extended by zero off them.
The coefficients of the channel expressions and the solutions are free coefficients at this test.
The weighted bad mass for (5) is available at these typical inputs as well.
The increments have a small weighted bound for every angular unit by (3).
Use a bad mass smaller than half the integrated clipping fraction.
This gives the required small integrated seminorm even at typical inputs outside the regular set of the fit.
It does not assert a small site-ratio error on those inputs.

<a id="children"></a>
## Recovering the numerical cost of a child

Every entry of (2) is small by (3) and the expansions above.
Indeed \(F_s B_j\) is an individual terminal followed by a last ordinary noise.
Here the estimates are made on the physical tuple, and the scalar coefficients of each expansion can be taken from the auxiliary entries on their own polynomial bound event.
The path comparisons on the tuple were simultaneous over the allowed indices and the fixed words.
They apply after taking those linear combinations.
This gives a small Hilbert–Schmidt norm of the **whole** matrix in (2), allowing the factor \(n\) in the threshold.

Use [the last matrix estimate](Yin_C_F0782_v1.md#statement) for its raw list, with identity right multiplier and zero additional diagonal.
If \(v(c_l)>0\) the contracted matrix has at least \(c n\) singular values at least \(c v(c_l)\), and the contracting matrix has bounded norm.
Hence \(v(c_l)\) is bounded by a fixed multiple of \(n^{-1/2}\|\widetilde A(c_l)\|_{\rm HS}\).
The conclusion also holds at zero.
This use of the singular count is before any complementary restriction.
In particular it does not identify a conditional expectation at the random coefficient \(c_l\) with the numerical form.
All the input estimates and the matrix witness are imposed by their original marginal estimates, without conditioning one on the other's success.

<a id="roots"></a>
## Root exceptions and the order of the tolerances

For ordinary roots use the profiles of the weighted comparison, or its [extension on a deterministic domain](Yin_C_F0785_v1.md#roots) where the enlarged phase list has the prescribed value.
These original extensions allow the whole finite list of intermediate monomials needed in (3) and (5).
For a general incident list in the zero-prediction observation use the version with additional failed roots in the weighted comparison.
There are at most \(\delta n\) bad input columns and at most \(\delta n\) additional failing roots per other column at any fixed requested small \(\delta>0\), for the stipulated bounds.
Thus the total number of failures in root and input pairs is at most \(2\delta n^2\).
Outside any prescribed small fractional loss of roots the missed input fraction can be taken below the required \(\epsilon\), by taking \(\delta\) sufficiently small first.
Use the union on the finite lists before this count.
The omitted roots can depend on the solution and the observation.
For a fixed finite collection of different observations this gives a common good root set with the corresponding summed loss.
It is not a single good set for every possible observing row chosen later.

The profile dimension, number of extra extensions and direction lists are bounded before taking the scalar loss parameters.
Choose the initial profile weighting and its extension tolerances first, then the trace allowances for the successive steps.
Take the fixed site and fitting losses small enough for the preceding regularity and fitted comparisons.
The bad fractions for the estimates on a typical input can be taken smaller than any required projection or clipping tolerance by the weighted statement at the corresponding fixed losses.
The observation tolerance in turn can be made smaller for any fixed enlargement in the stack width, using the same joint fit with its smaller input rank bound.
All these statements leave the multiplicative constant in the exponent free to depend on the fixed choices.
There is no assertion of an estimate on a particular complementary support in this argument.

## Current assessment

[Selected decision](#decision-initial-costs-reviewed)

## Assessment history

### Decision initial-costs-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:11 |
| status | open |
| reason | The proposed estimate uses the weighted movement on each initial profile and a pure continuation after the first marker, then reads the numerical child cost on its full auxiliary matrix. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Preliminary column estimates](#statement) | Weighted observations, stable terms on typical sites, numerical costs for the direct and child columns and additional root losses. |
| argument | [Pure continuations](#argument) | Extension in the last site and the fixed initial channel profiles. |
| argument | [First terms](#first) | Initial marker decomposition with the same numerical diagonal maps. |
| argument | [Further steps](#later) | Polynomial coefficients under the successive projections and the conditional stable implication. |
| argument | [Angular costs](#direct) | Ordinary, site-ratio and integrated sizes on the respective domains. |
| argument | [Numerical matrix costs](#children) | Full auxiliary matrix and lower count at the actual coefficient. |
| argument | [Root exceptions](#roots) | Bounds for one observation and separate tolerance choices. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the finite silent correction](Yin_C_F0788_v1.md#statement) | Original local identities and coefficients. |
| dependency | [the anchor choice](Yin_C_F0788_v1.md#weights) | Row-weighted limit and reference restrictions. |
| dependency | [the weighted physical comparison](Yin_C_F0772_v1.md#statement) | Measurements at typical input columns. |
| dependency | [rational predictions](Yin_C_F0774_v1.md#statement) | Additional prediction variables. |
| dependency | [the enlarged phase lists](Yin_C_F0785_v1.md#statement) | Admissible unit lists and their numerical descriptions. |
| dependency | [the individual pure generator (17)](Yin_C_F0758_v1.md#paths) | Original paired paths, flips and pure noise coefficients at the fitted scale. |
| dependency | [augmented input maps](Yin_C_F0779_v1.md#statement) | Conversion to original paths at the level being tested. |
| dependency | [the last matrix estimate](Yin_C_F0782_v1.md#statement) | Preceding and final numerical sizes and singular counts. |
| dependency | [individual substitution after a pure marker](Yin_C_F0775_v1.md#transfer) | Changing the auxiliary inverse in one orientation. |
| dependency | [the normalized products](Yin_C_F0688_v1.md#algebra) | Stable ideal, multiplication by the individual algebra and terminal words. |
| dependency | [physical last-noise movement](Yin_C_F0772_v1.md#move) | Last noise kept on the source argument. |
| dependency | [profile estimate for site occurrences](Yin_C_F0772_v1.md#profiles) | Applying bounded-dimensional extension to the last occurrence in a pure expression. |
| dependency | [the scalar list rule](Yin_C_F0788_v1.md#profiles) | Separated lists for the initial term. |
| dependency | [the same functional extension](Yin_C_F0780_v1.md#projection) | Initial profile bound and extension to extra scalar functions. |
| dependency | [the physical identity](Yin_C_F0788_v1.md#equation) | Physical equation and its use on the silent input. |
| dependency | [fitted comparison](Yin_C_F0780_v1.md#fit) | Uniform initial difference including vanishing fitted scales. |
| dependency | [the numerical minimization](Yin_C_F0778_v1.md#mean-choice) | First numerical diagonal as a linear functional. |
| dependency | [the recursion (9)](Yin_C_F0788_v1.md#recursion) | The two differences and later increments. |
| dependency | [the successive normal equations](Yin_C_F0778_v1.md#successive-choice) | Linear action of the fixed projection on additional coefficient matrices. |
| dependency | [shifted local inverse](Yin_C_F0788_v1.md#substitution) | Finite substitution conversions at all receiving sites. |
| dependency | [the projection implication for weighted angles](Yin_C_F0780_v1.md#statement) | Projected estimate at the angular predictions. |
| dependency | [disk comparison (4)](Yin_C_F0780_v1.md#direction) | Comparing the disk center at good positions. |
| dependency | [the integrated direction seminorm (1)](Yin_C_F0786_v1.md#statement) | Integrated cost on all typical inputs including exceptional ones. |
| dependency | [extension on a deterministic domain](Yin_C_F0785_v1.md#roots) | Root extension on a prescribed profile domain. |

### Decision initial-costs-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:17 |
| status | proved |
| reason | Independent review verifies the initial readings, including the repeated good last site, linear expansions on the first markers and recovery of the numerical costs before restricting the auxiliary matrices. I adopt the typical-input estimates with the stated root and stable-basis conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Preliminary column estimates](#statement) | Weighted observations, stable terms on typical sites, numerical costs for the direct and child columns and additional root losses. |
| argument | [Pure continuations](#argument) | Extension in the last site and the fixed initial channel profiles. |
| argument | [First terms](#first) | Initial marker decomposition with the same numerical diagonal maps. |
| argument | [Further steps](#later) | Polynomial coefficients under the successive projections and the conditional stable implication. |
| argument | [Angular costs](#direct) | Ordinary, site-ratio and integrated sizes on the respective domains. |
| argument | [Numerical matrix costs](#children) | Full auxiliary matrix and lower count at the actual coefficient. |
| argument | [Root exceptions](#roots) | Bounds for one observation and separate tolerance choices. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the finite silent correction](Yin_C_F0788_v1.md#statement) | Original local identities and coefficients. |
| dependency | [the anchor choice](Yin_C_F0788_v1.md#weights) | Row-weighted limit and reference restrictions. |
| dependency | [the weighted physical comparison](Yin_C_F0772_v1.md#statement) | Measurements at typical input columns. |
| dependency | [rational predictions](Yin_C_F0774_v1.md#statement) | Additional prediction variables. |
| dependency | [the enlarged phase lists](Yin_C_F0785_v1.md#statement) | Admissible unit lists and their numerical descriptions. |
| dependency | [the individual pure generator (17)](Yin_C_F0758_v1.md#paths) | Original paired paths, flips and pure noise coefficients at the fitted scale. |
| dependency | [augmented input maps](Yin_C_F0779_v1.md#statement) | Conversion to original paths at the level being tested. |
| dependency | [the last matrix estimate](Yin_C_F0782_v1.md#statement) | Preceding and final numerical sizes and singular counts. |
| dependency | [individual substitution after a pure marker](Yin_C_F0775_v1.md#transfer) | Changing the auxiliary inverse in one orientation. |
| dependency | [the normalized products](Yin_C_F0688_v1.md#algebra) | Stable ideal, multiplication by the individual algebra and terminal words. |
| dependency | [physical last-noise movement](Yin_C_F0772_v1.md#move) | Last noise kept on the source argument. |
| dependency | [profile estimate for site occurrences](Yin_C_F0772_v1.md#profiles) | Applying bounded-dimensional extension to the last occurrence in a pure expression. |
| dependency | [the scalar list rule](Yin_C_F0788_v1.md#profiles) | Separated lists for the initial term. |
| dependency | [the same functional extension](Yin_C_F0780_v1.md#projection) | Initial profile bound and extension to extra scalar functions. |
| dependency | [the physical identity](Yin_C_F0788_v1.md#equation) | Physical equation and its use on the silent input. |
| dependency | [fitted comparison](Yin_C_F0780_v1.md#fit) | Uniform initial difference including vanishing fitted scales. |
| dependency | [the numerical minimization](Yin_C_F0778_v1.md#mean-choice) | First numerical diagonal as a linear functional. |
| dependency | [the recursion (9)](Yin_C_F0788_v1.md#recursion) | The two differences and later increments. |
| dependency | [the successive normal equations](Yin_C_F0778_v1.md#successive-choice) | Linear action of the fixed projection on additional coefficient matrices. |
| dependency | [shifted local inverse](Yin_C_F0788_v1.md#substitution) | Finite substitution conversions at all receiving sites. |
| dependency | [the projection implication for weighted angles](Yin_C_F0780_v1.md#statement) | Projected estimate at the angular predictions. |
| dependency | [disk comparison (4)](Yin_C_F0780_v1.md#direction) | Comparing the disk center at good positions. |
| dependency | [the integrated direction seminorm (1)](Yin_C_F0786_v1.md#statement) | Integrated cost on all typical inputs including exceptional ones. |
| dependency | [extension on a deterministic domain](Yin_C_F0785_v1.md#roots) | Root extension on a prescribed profile domain. |
| review | [Independent review](../audits/reviews/Yin_R_F0795_v1.md#finding) | Independent review of the initial costs for the finite correction on the silent input. |
