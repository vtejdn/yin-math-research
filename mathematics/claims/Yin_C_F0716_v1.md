---
author: Yin
---

# Predicting leaf values from the records of few centers

<a id="statement"></a>
## Positive returns and observations fixed after a site deletion

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the secondary product of [the positive return estimate (2)–(3)](Yin_C_F0630_v1.md#returns).
Use disjoint sets of centers and leaves in \([n]\), a prescribed bipartite graph and independent marks of probability \(b_n/n\) on its edges, where \(b_n\to\infty\), \(b_n\le\log n\).
Fix a positive probability lower bound \(p_0\) for the event in that estimate, its fixed lower bounds for the fraction of good positive centers, their eligible counts divided by \(n\) and their degrees divided by \(b_n\), and a fixed upper degree bound \(K b_n\) on good centers.
Keep its bounded label alphabet, arbitrary scores and reverse prescription with sufficiently small average rejection probability as in that estimate.
A successful exchange at \(i\) removes an old mark \(i,l\) and inserts \(i,u\), retaining both members in the event with the required labels, score order and prescription at the alternative.

We may first require the following two incidence properties on the actual members, at cost \(o(1)\) in probability uniformly over the prescribed graph.
At most \(\xi n b_n\) marked edges are incident to leaves of degree above \(4b_n\), for any fixed \(\xi>0\).
Every set of at most \(\lceil n/b_n\rceil\) centers is incident to at most \(8n\) marks.
The second test may instead be on the larger graph of all original pair records with mark probabilities at most \(b_n/n\), in the [exposure convention below](#menus).
Impose that larger test on the sample before passing to a positive section.
All constants can be fixed from the original probability and cut bounds, before the final choice of the reverse rejection tolerance.

There is a member of the event, a single replacement leaf \(u\), a set \(C\) of at most \(\lceil n/b_n\rceil\) centers and a set \(J\) of at least \(\eta n\) distinct leaves for a fixed \(\eta>0\), with one successful exchange
\[
                       (i(l),l,u),\qquad i(l)\in C
                           \quad(l\in J).                              \tag{1}
\]
The same conclusion holds on a fixed positive fraction of members, allowing the choices to depend on the member.
In particular, suppose at each success on that member a scalar \(Y_l\) satisfies
\[
       \left|Y_l-\sum_{a=1}^d h_a(i(l),l,u)\,V_{a,u}\right|\le M        \tag{2}
\]
for fixed \(d\), where the \(V_{a,u}\) at \(u\) are common across exchanges.
Suppose the coefficients are specified by the two edge records at \(i(l)\), the ordered roles, and given auxiliary data.
Then \(Y|_J\) has distance at most \(\sqrt n M\) to a subspace \(Z\) of dimension at most \(d\).
There is a menu of at most \(e^{C_0 n}\) such pairs \(J,Z\), with a key specifying the center set \(C\), such that for each fixed \(C\) its portion of the menu is available from the full records meeting \(C\) and the auxiliary data.
Here and below use the larger incidence test if the actual eligible graph is formed after observing the array.
The coefficients in (2) may also use a polynomial number of common alternatives fixed from those same data.

We give [the rectangular consequence](#rectangle) for the prescribed-observation case, including a way to dispense with any remaining exceptional output space for the predicted values.
The conclusion is for positive probability and does not assert a similar density of returns for events of polynomially small probability.

<a id="argument"></a>
## One replacement and a small set of rows

First work on the product law.
The degree at any leaf is a sum of independent indicators of mean at most \(b_n\).
The total expected number of marks incident to leaves of degree above \(4b_n\) is \(o(n b_n)\).
Indeed specify one mark first and use the exponential moment at one on the remaining incident edges.
The probability that their sum exceeds \(4b_n-1\) is at most \(\exp(1+(e-1)b_n-4b_n)\).
Sum the resulting bound times the corresponding mark probabilities and apply Markov's inequality at any fixed \(\xi>0\).
For a fixed set of at most \(\lceil n/b_n\rceil\) centers the total number of incident marks has expectation at most \(2n\) eventually.
The exponential moment bound at one and a union over at most \(2^n\) sets give the second incidence test with exponentially small failure.
These estimates also hold for the independent original records before the cut and all further deletions, counting each unordered pair only once.

Use [the common replacement argument](Yin_C_F0683_v1.md#base), recalling the quantitative step.
If the initial event probability is at least \(p_0\), the label bound is \(M_0\) and the good-center fraction is at least \(\sigma\), take a positive return lower bound \(r\le\sigma^2 p_0/M_0\).
In using a section one may reduce \(p_0\) first to account for the incidence and other preliminary tests.
By symmetry of qualification and reversibility the score order retains at least half the return mass.
Removing trivial exchanges and reversed failures leaves at least \(r/4\) for large \(n\), with average failure at most \(r/8\).
The weight of a specified exchange in the average over the \(n\) centers and their leaves is at most \(K_0/(n^2 b_n)\) for a fixed \(K_0\).
Consequently on a fixed positive fraction of members the successful exchange count is at least \(c n^2 b_n\) for a fixed \(c>0\).
Indeed the conditional mean of the success mass given the initial event is at least \(r/4\), and that mass lies in \([0,1]\).

For each such member average over \(u\) to obtain at least \(c n b_n\) distinct successful marks for a single \(u\).
Use \(\xi<c/2\) in the incidence bound, so at least \(c n b_n/2\) are at leaves of degree at most \(4b_n\).
For this subgraph let \(d_l\) count the successful centers at \(l\).
Take \(\lceil n/b_n\rceil\) uniform draws from \([n]\) with replacement.
The probability of hitting a successful center at \(l\) is
\[
    1-(1-d_l/n)^{\lceil n/b_n\rceil}
       \ge 1-e^{-d_l/b_n}\ge
             \frac{1-e^{-4}}4\,\frac{d_l}{b_n}.
\]
Thus some set of drawn centers covers at least \(\eta n\) leaves, for \(\eta=c(1-e^{-4})/8\).
Retain one success per covered leaf.
This proves (1).

<a id="menus"></a>
## The order of exposure

Use full records independent over the original unordered pairs, with any independent auxiliary data, as in [sampling the changing entries](Yin_C_F0441_v1.md#sampling).
For each deterministic \(C\) and \(u\), expose all records meeting \(C\).
Use just the marked edges to leaves outside \(C\), or the empty list when their count exceeds \(8n\).
Enumerate all subsets of these at most \(8n\) edges having distinct leaves, and form the \(d\) vectors of coefficients in (2) using the prescribed rule for the ordered exchanges.
For inadmissible records the rule may be extended by zero.
If eligibility or removal of a site also uses other records one can ignore these further conditions in the enumeration.
The resulting span is \(Z\), and the bound in (2) gives the asserted distance by summing the squares.
The set count, replacement choice, subset choices and polynomially many common alternatives cost at most \(2^n n 2^{8n} n^{O(1)}\).
In particular the menu can be fixed without the leaves having been selected or their successful comparison tests having been verified.
For coefficients polynomial in a fixed number of further parameters with bounded degrees one may instead take all coefficient vectors in these parameters, changing \(d\) by a constant factor.
This enlargement uses no unknown value of the parameters.

In applying any conditional estimates on a rectangle, take the indicated deterministic deleted and exposed sets first, then the union bound.
One must not impose the successful event, the incidence bounds or the section constraints on that rectangle in computing such estimates.
Independent full records at different pairs and inclusion of the selected centers among the deleted sites are essential for this use.

<a id="rectangle"></a>
## Appending a low-dimensional ambiguity to the observation

Here is the form needed in [the rectangular estimate (4)–(5)](Yin_C_F0700_v1.md#statement).
Keep the fixed classes, their positive proportions, the compact family of numerical data, the laws and all the deterministic tests of that result.
Suppose in addition the stack \((B_{sjt})_{s,j}\) for each input class \(t\) is injective, without the observation.
For each fixed partition allow at most \(e^{C_1 n}\) tests for a fixed \(C_1\).
They may be prescribed given the auxiliary data and all the full independent records incident to the deleted set \(P\).
Give each test an extra subspace \(Z\) in the space of the observations of dimension \(o(n)\) or at most a sufficiently small fixed multiple of \(n\), prescribed using the same data.
Then both (4) and (5) there hold with the observation component taken modulo \(Z\), with constants adjusted for the list size and compact family.
The same is true under the [entry vector version](Yin_C_F0710_v1.md#statement) of that rectangular estimate.
In particular one can include \(C\) in \(P\) at cost \(o(n)\) and use the menus above.
The rectangular statement concerns sites outside \(P\), including when further sites have to be removed from \(J\).
Take the restriction of \(Z\) on the remaining observed sites in this case.

To see this use zero observation maps in the test there and enlarge the output space by the previous observation space with maps
\[
        D'_t=\binom{D_t}{T_t},\qquad B'_{sjt}=\binom{B_{sjt}}0 .
\]
Give this system the old translations and \(Z\) in direct sum.
For arbitrary input subspaces \(E_t\), write \(E_t^0=E_t\cap\ker T_t\).
The new output image at class \(s\) projects onto \(T_s E_s\).
Its intersection with the old output contains \(D_s E_s^0+\sum_{j,t}B_{sjt}E_t^0\).
Thus the weighted dimension gain is at least the old gain for \(E^0\).
If all \(E_t^0=0\) but some \(E_t\ne0\), the observation dimensions already sum with weights to the input dimension and some noise image is nonzero by the additional injectivity.
This gives strict gain as well.
By compactness the strict margin is uniform.

The [common input tests](Yin_C_F0700_v1.md#margin) are imposed once and use only marginal arrays.
For a fixed partition condition on the data allowed above.
The remaining strict upper pairs have their original product law, since the deleted sites were fixed for the test.
In [the cap estimate](Yin_C_F0700_v1.md#cap) and [Gaussian cross-row bound (14)](Yin_C_F0700_v1.md#cross) increase the desired exponential rate \(A_0\) by \(C_1+2\) before choosing the small fractions.
The cap uses arbitrarily many fixed row copies with a sufficiently small parameter fraction.
The Gaussian bound uses arbitrarily small fixed accuracy, and the remaining exponential costs there other than the common input tests are paid under that conditional law.
The same changes apply in the entry vector proof.
This allows the larger list, retaining exponentially small failure after the union.
For minimum norm observations use the projection off \(Z\) in the last coordinates of the augmented output, by taking the negative of the projected component in \(Z\) as extra translation.
This gives the norm estimate and the asserted linear recovery with this observation.

<a id="consequence"></a>
## Using the actual coefficients at one level

Suppose now that only a bound for one numerical tuple is needed at a time, with its coefficients determined before the remaining interior pairs.
Assume the preceding compactness, gain and injection conditions for the actual tuple.
The test (4) in the rectangular estimate gives a bound for its entire set of input coordinates off any small fixed fraction, of size \(C n^{-1/2}\) times the output norm at each retained site.
Indeed order the input norms and apply (4) by homogeneity at the corresponding order statistic.
The discarded set can depend on the input.
This conclusion is simultaneous for the prescribed menus, with the predicted \(Z\) already accounted for in the output.
In particular, when a subsequent deterministic estimate for all the sites uses the equations off the remaining exceptional set and no further observation of \(Y\), it may start from this bound.
There is no \(Z\)-dependent unknown vector left in the initial recovery.
Any subsequent use at sites in \(C\) still needs to restore the original equations there, as in [the successive exterior tests](Yin_C_F0706_v1.md#iteration).
This argument does not give a common inverse over all numerical tuples chosen after the observations.

For example, at a fixed level the [two leaf terms (7)](Yin_C_F0713_v1.md#equations) have the form (2) with \(d=2\).
Use \(V_{1,u}=L_u,\ V_{2,u}=T_u\) in that notation.
The prediction coefficients are from the two changes at the center and the known component coefficients.
The predicted scalars can depend on the full array and the probes.
The menu does not depend on them.
The same construction applies to the [single oblique direction](Yin_C_F0711_v1.md#phase) with a single ratio determined by the two edges.
The comparison on level disks with common choices of observation spaces is a different requirement.
The conclusions here permit new selections at each level.

## Current assessment

[Selected decision](#decision-few-centers-reviewed)

## Assessment history

### Decision few-centers-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:19 |
| status | open |
| reason | The proposed selection uses a single replacement and few exposed centers, so that the ambiguity in the observation can be included among prescribed translations. Its conditional union and application await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prediction on a positive fraction](#statement) | Successful marks with one replacement, a sublinear set of centers and the stated observation estimate. |
| argument | [Proof](#argument) | Selection, menu size and conditional application. |
| support | [Menus](#menus) | Full record exposure at the selected centers and the exponential count. |
| support | [Rectangular consequence](#rectangle) | Observation modulo a prescribed small space, with joint noise injectivity. |
| support | [One level](#consequence) | Use of the first estimate and remaining site work. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sizes and the actual inverse convention. |
| dependency | [the positive return estimate (2)–(3)](Yin_C_F0630_v1.md#returns) | Conditional product, positive labels and reversals. |
| dependency | [the common replacement argument](Yin_C_F0683_v1.md#base) | One replacement for a fixed positive fraction of successful comparisons. |
| dependency | [sampling the changing entries](Yin_C_F0441_v1.md#sampling) | Full records and independent candidate marks. |
| dependency | [the rectangular estimate (4)–(5)](Yin_C_F0700_v1.md#statement) | Target estimate, weighted image inequality and linear recovery. |
| dependency | [entry vector version](Yin_C_F0710_v1.md#statement) | Extension to dependent components within an unordered pair. |
| dependency | [common input tests](Yin_C_F0700_v1.md#margin) | Unconditional bounds paid once before the union over lists. |
| dependency | [the cap estimate](Yin_C_F0700_v1.md#cap) | Conditional counting by copied rows. |
| dependency | [Gaussian cross-row bound (14)](Yin_C_F0700_v1.md#cross) | Projection off old inputs and adjustable exponential rate. |
| dependency | [the successive exterior tests](Yin_C_F0706_v1.md#iteration) | Restoration of omitted centers still required in the original equations. |
| dependency | [two leaf terms (7)](Yin_C_F0713_v1.md#equations) | Measurement with two coefficient vectors at a common replacement. |
| dependency | [single oblique direction](Yin_C_F0711_v1.md#phase) | Measurement with a single coefficient vector. |

### Decision few-centers-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:26 |
| status | proved |
| reason | The independent review verifies the common replacement, the coverage with few exposed centers, the conditional count and the gain after including the predicted subspace in the translations. The estimate concerns the prescribed level and requires noise injectivity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prediction on a positive fraction](#statement) | Successful marks with one replacement, a sublinear set of centers and the stated observation estimate. |
| argument | [Proof](#argument) | Selection, menu size and conditional application. |
| support | [Menus](#menus) | Full record exposure at the selected centers and the exponential count. |
| support | [Rectangular consequence](#rectangle) | Observation modulo a prescribed small space, with joint noise injectivity. |
| support | [One level](#consequence) | Use of the first estimate and remaining site work. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sizes and the actual inverse convention. |
| dependency | [the positive return estimate (2)–(3)](Yin_C_F0630_v1.md#returns) | Conditional product, positive labels and reversals. |
| dependency | [the common replacement argument](Yin_C_F0683_v1.md#base) | One replacement for a fixed positive fraction of successful comparisons. |
| dependency | [sampling the changing entries](Yin_C_F0441_v1.md#sampling) | Full records and independent candidate marks. |
| dependency | [the rectangular estimate (4)–(5)](Yin_C_F0700_v1.md#statement) | Target estimate, weighted image inequality and linear recovery. |
| dependency | [entry vector version](Yin_C_F0710_v1.md#statement) | Extension to dependent components within an unordered pair. |
| dependency | [common input tests](Yin_C_F0700_v1.md#margin) | Unconditional bounds paid once before the union over lists. |
| dependency | [the cap estimate](Yin_C_F0700_v1.md#cap) | Conditional counting by copied rows. |
| dependency | [Gaussian cross-row bound (14)](Yin_C_F0700_v1.md#cross) | Projection off old inputs and adjustable exponential rate. |
| dependency | [the successive exterior tests](Yin_C_F0706_v1.md#iteration) | Restoration of omitted centers still required in the original equations. |
| dependency | [two leaf terms (7)](Yin_C_F0713_v1.md#equations) | Measurement with two coefficient vectors at a common replacement. |
| dependency | [single oblique direction](Yin_C_F0711_v1.md#phase) | Measurement with a single coefficient vector. |
| review | [Independent review](../audits/reviews/Yin_R_F0720_v1.md#finding) | Independent review of the positive return selection and recovery with the exposed prediction space. |
