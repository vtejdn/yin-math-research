---
author: Yin
---

# Angular representations with a fixed loss at each exceptional input

<a id="statement"></a>
## Separate accuracies on the two pools

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider [the sparse sampling of actual differences](Yin_C_F0783_v2.md#sampling) with selection probability \(b/n\).
We allow an additional test for eligibility on pairs at exceptional inputs.
In particular the number of lost pairs need not be subquadratic.
The argument using separate small-pool and large-pool tolerances was developed for Yin on 2026-12-27.

Use disjoint pools \(I,J\subset[n]\) of sizes at least \(c_0 n\) for a fixed positive \(c_0\).
The small pool \(I\) has size \(M\).
The name refers to its role as a pool of primary leaves or of secondary centers.
Partition \(J\) into ordinary and exceptional inputs.
Take a fixed integer \(d\) and a small fixed loss parameter \(\tau>0\).
Use the following hypotheses.

* On an exceptional input \(k\in J\) allow a prescribed additional eligibility event on the individual candidate record at \(i,k\).
  These events are specified by numerical data independently of the records, and are tested before the final bits.
  Off at most \(\kappa M\) positions in \(I\) for each such \(k\), good positions have conditional probability of acceptance at least \(a>0\) given selection.
  Here \(\kappa>0\) is sufficiently small depending **only** on \(d,\tau\).
  One may exclude an additional \(o(n^2)\) original bad pairs and later discard \(o(nb)\) incidences under [the original sampling conventions](Yin_C_F0783_v2.md#statement).
  On ordinary inputs use the good selections up to such losses.
* Use any prescribed unit lists \(h_i,\eta_k\) on the two pools.
  A list \(Y_i\in\mathbb C^d\), \(i\in I\), is common across the inputs, and can be chosen from the preliminary records before the remaining bits.
  Use the following rows on eligible incidences, where \(q_{ik}\) denotes the actual signed ratio from the candidate record:
  \[
               \begin{cases}
                   (1,h_i\eta_k Y_i),& k\text{ ordinary},\\
                   (1,q_{ik} Y_i),& k\text{ exceptional}.
               \end{cases}                                         \tag{1}
  \]
  The whole convention may use conjugate ratios instead.
  The ordinary row in (1) is the **prescribed** one.
  If a physical comparison produces the actual ratio also on ordinary sites it must justify the replacement, as [discussed below](#physical).
* On the secondary product use [the event, label, score and reverse hypotheses](Yin_C_F0773_v2.md#returns) at the eventual large-pool accuracy.
  On the primary product use [the positive box and packet hypotheses](Yin_C_F0783_v2.md#packets).
  All common rows \(Y_i\) relevant to a given product are fixed before its surviving bits.
  The incidence event below is uniform in the allowed pool choices and common rows, with separate bad inputs for each common choice.

There is a common subset \(I_*\) missing at most \(\tau M\) sites in \(I\).
For each \(i_0\in I_*\) there is a unit list \(p_k\) with \(p_k=\eta_k\) at ordinary inputs, such that the target
\[
                            (1,h_{i_0}p_k Y_{i_0})                    \tag{2}
\]
has the following properties.
The choices of \(I_*\) and of the list in (2) use the ordinary profiles, the common rows \(Y\) and the given direction laws with the prescribed eligibility events, before using any of the surviving fair bits.

1. For the primary product the packet representations of the sparse comparison hold for that **same** \(i_0\), at the selected rows of the positive box, using (1) to represent (2) with bounded coefficients.
   One may choose \(i_0\) before selecting the primary rows, with a row test depending on the targets, provided the uniform positive fraction of row tuples is available as there.
2. On the secondary product, for any prescribed \(\epsilon>0\) sufficiently small compared with \(c_0\), on a fixed positive conditional fraction of the event one has simultaneous representations of (2) for all but \(\epsilon n\) inputs \(k\) by independent lists from (1).
   The same set of covered inputs works for every \(i_0\in I_*\).
   Each used row has a successful exchange from \(k\) to some replacement.
   As in the original comparison at most \(O(n/b)\) centers and replacements in their respective pools are used in total.
   The [predictions](#menu) are permitted with the additional phase list in the observation.

These assertions use a sufficiently small reverse tolerance in the second product and sufficiently long fixed packets in the first product.
Neither the preliminary fraction \(\kappa\) nor the allowed loss \(\tau\) on \(I\) has to decrease with the required \(\epsilon\), the lower box probability or the reverse tolerance.
This assertion is for each fixed product and all sufficiently large sizes.
It does not supply the reverse test on the physical solutions.

<a id="argument"></a>
## Completing the targets before the changes

On exceptional inputs choose a unit \(q^c_{ik}\) by the minimum disk rule for the candidate ratio conditional on selection and on the additional acceptance event, using arbitrary units on pairs where the bound \(a\) is unavailable.
These are prescribed numbers.
For the ordinary inputs keep the first line of (1) as the corresponding row of target data.
For the exceptional inputs use \((1,q^c_{ik}Y_i)\) as that row.
Write \(H(B)\) for the combinations of an independent list \(B\) with coefficient moduli at most one.

Apply [the common completion (2)](Yin_C_F0787_v1.md#statement) to the exceptional lists \(i\mapsto\bar q^c_{ik}\).
Use first the rows \((\bar q^c_{ik},Y_i)\), which differ from \((1,q^c_{ik}Y_i)\) only by a unit factor per row.
Take its \(\epsilon_1\) small enough to lose at most \(\tau M/2\) ordinary indices in \(I\).
Denote the corresponding smaller allowance there by \(\epsilon_0\).
For a completed value at \(i_0\) take its conjugate divided by \(h_{i_0}\) for \(p_k\) at each exceptional input.
Thus (2) is in a fixed multiple of \(H(B)\) whenever the exceptional target data at all but \(\epsilon_0 M\) values of \(i\) are in \(6H(B)\).
Here and below hypotheses about the target data are on the entire pool \(I\).

For the ordinary inputs use the [ordinary profile extension](Yin_C_F0757_v1.md#profiles) on \(1\) and the entries of \(h_iY_i\).
Decrease \(\epsilon_0\) if necessary to lose at most another \(\tau M/2\) sites using allowance \(\lfloor\epsilon_0 M\rfloor\).
A functional on the rows now has the prescribed scalar form in \(i\), with \(\eta_k\) just a coefficient.
Thus a bound off at most \(\epsilon_0 M\) points gives a fixed multiple of that bound everywhere in the retained set.
Test first the annihilator of \(B\) and then each coordinate functional extended from its span.
This gives the same conclusion for ordinary targets.
Use the intersection of the two retained sets for \(I_*\).
These choices work for all covering lists with the stated accuracy.
Take \(\kappa<\epsilon_0/4\).

<a id="incidences"></a>
## An incidence estimate with two distinct losses

For every fixed \(\delta>0\) sufficiently small we use the following property.
On one preliminary event of probability tending to one, for each allowed cut and each common family \(Y\), except at most \(\delta n\) inputs \(k\) for that family, **every** independent list \(B_k\) of at most \(d+1\) rows satisfies this implication.
If more than \(\epsilon_0 M\) of its target data are outside \(6H(B_k)\), then at least \(c b\) eligible actual neighbors have their row (1) outside \(H(B_k)\).
Here \(c>0\) can depend on \(\delta,\epsilon_0,c_0,a,d\).
The same degree implication with no row test holds by using the empty list.

To prove this use [the two-sample incidence proof](Yin_C_F0783_v2.md#incidence) with these losses.
For a fixed choice at an exceptional input, if the target data at an allowed position are outside \(6H(B_k)\), conditional on selection and acceptance the actual vector is outside \(H(B_k)\) with probability at least \(1/4\).
This follows by the same separating coordinate functional and [the disk comparison](Yin_C_F0780_v1.md#direction), now for the conditional probability of its direction.
Before imposing acceptance the lower bound is \(a/4\) given selection.
The ordinary implication is direct with the first line of (1).
If a family violates the asserted property, restrict \(J\) to \(\delta n\) such inputs up to rounding and choose one violating list at each.
With the numerical witnesses fixed, the expected number of actual eligible misses on a fresh sample is at least a fixed positive multiple of
\[
                        a\epsilon_0 M\delta b ,
\]
since the additional position losses cost at most \(\kappa M\) at each such input and the original bad pairs have size \(o(n^2)\).
Use a smaller \(\delta\) to absorb any later \(o(nb)\) deletions.

The event of a low count on the first sample and the independent second count are compared exactly as in the two-sample proof.
On swapping records, the additional acceptance indicators are already attached to the records.
The patterns of actual misses on \(t\) selected records have bound \(\exp(O_d(n\log(2+t/n)))\) by [the sign bound (S)](Yin_C_F0773_v2.md#signs) and the independent-list parameterization there.
In particular the rows \(Y_i\) are shared over \(k\), whereas the lists \(B_k\) can be different.
Include the cut choices at exponential cost.
The upper count \(O(nb)\) of the combined selections and the gap of order \(nb\) give the required uniform event.
The formal comparison with the target data is used for picking a witness and bounding the fresh expectation.
It does not have to be counted on the full array in the swap.
This proves the stated property, with the bad inputs chosen separately for each common family.

<a id="returns"></a>
## Using the completed row

On the secondary product use [the covered marks and center sampling](Yin_C_F0783_v2.md#returns).
Take \(\delta\) so small that fewer than \(\epsilon n\) large-pool inputs in total are lost in the leaf steps of that proof.
Here are the changes in those steps.

* Except at \(\delta n\) inputs the incidence assertion applies to every independent list from the neighbors.
  There are at most \(\sum_{t=0}^{d+1}(4b)^t\) lists at an input.
  With high probability off at most a further \(\delta n\) inputs, every list violating the required coverage of its target data has at least \(c b/4\) actual misses marked, by the fair mark tail and counting over inputs.
  This calculation is made before conditioning on the positive event in that product.
* Choose the lost mark tolerance below \(c\delta/8\) in units of \(nb\).
  We account for small degrees directly in the lost mark tolerance below.
  After the lost marks are charged, at most another \(\delta n\) inputs lose as many as \(c b/8\) marks.
* For every remaining \(k\) and a basis missing more than \(\epsilon_0 M\) targets, at least \(c b/8\) covered actual misses remain.
  Sample \(\lceil K n/b\rceil\) centers as there.
  For \(K\) sufficiently large the same binomial sum in the proof of that assertion is below \(\delta\) with \(c\) in place of its incidence constant.
  Some draw therefore leaves at most a further \(\delta n\) inputs without the required basis.
  At each successful input the coverage of the target data implies representation of (2) for **every** \(i_0\in I_*\), by the completion above.

For the good row conditions use the number of lost **marks**, not the number of centers with small degree.
Rows of eligible degree below \(a' b\) have at most \(a' nb\) marked positions in total, so choose \(a'\) below a small fraction of the allowed lost mark tolerance.
At the other rows the fair mark count is between \(1/4\) and \(3/4\) of the eligible degree except with an exponentially small probability in \(b\) for each row.
There are at most \(4b\) marks per row.
By expectation and Markov's inequality their additional cost can be made arbitrarily small in units of \(nb\), also conditional on an event of fixed positive probability.
The [quantile and reverse calculation](Yin_C_F0773_v2.md#returns) then applies with \(a'\), choosing the return quantile, reverse tolerance and first replacement set bound for this threshold.
In detail the lost marks from the quantile term are bounded in conditional expectation by
\(4nbM_0(\gamma+4/(a'b))/p_0\) for label count \(M_0\), event probability at least \(p_0\) and quantile \(\gamma\).
Those from the reverse term cost at most \(8\delta_{\rm rev}nb/\gamma\) for conditional average \(\delta_{\rm rev}\).
The number of replacement draws is then a sufficiently large fixed multiple of \(n/b\), and the cap on retained neighbors in this pool is another sufficiently large constant.
Thus the same coverage bound holds without a lower degree at every small-pool center.
Use the reverse hypothesis with this threshold and the corresponding relaxed good rows if boundedly many partners have been deleted, as in [the reverse weight bound](Yin_C_F0773_v2.md#primary).
The weight calculation itself can only decrease in its selection indicators under the extra eligibility rule.

On the primary product the incidence property applies at the large-pool **rows**.
Use the ordered injection at such a row as in the primary packet assertion.
The same hypergeometric estimate gives at least \(c' b\) actual misses in the remaining alphabet of every independent neighbor list failing the target coverage, except on the allowed small fraction of rows.
Thus for a packet of length \(k_1\) failure costs at most
\[
           \sum_{t=0}^{d+1}\binom{k_1}{t}(1-c'/4)^{k_1-t}+O(1/b)
\]
by the maximum-volume basis of the drawn actual vectors.
This covers also any bounded-degree partner exclusions after adjusting the fixed constants.
The fixed target loss is \(\epsilon_0 M\), while the bad row loss \(\delta n\) and the packet failure probability can be made as small as needed for the positive box.
Every successful packet represents (2) at the previously selected \(i_0\) with the fixed coefficient bound.
Use the ordinary box bound with these targets kept fixed throughout the cube.
Since coverage gives **all** of \(I_*\) on a packet, one may select a single \(i_0\) from the preliminary data before the row test.
There is no conditioning of the packet draw on success of that test.
The row-tuple choices and injections use their original averaging before discarding packet failures.

<a id="menu"></a>
## Description in a scalar prediction

Use scalar observations of the [successful exchange form (3)](Yin_C_F0783_v2.md#menu) for the rows (1), with the same incident dependence and bounded-degree conditions.
Assume the conditional centers and the prescribed units are given by deterministic data.
The [short description of the completed units](Yin_C_F0787_v1.md#code) has \(O(\log n)\) numerical row coordinates shared by the target values and an exponential discrete cost.
The coefficients of a representation at a successful leaf are determined by a nonsingular minor of the successful basis and (2).
Its old parameters are the selected center rows, the common target row and the replacement values, \(O(n/b)+O(\log n)=o(n)\) coordinates in all.
Include the logarithmic group separately for all the phases.
The minor and vector calculations have bounded local degree in the remaining prediction variables and are rational in the logarithmic group and their conjugates.
The discrete choices of the incidence menu have the same \(\exp(O(n))\) count.
In particular numerical knowledge of the entire adaptive \(Y\) is unnecessary for specifying the coefficients in the menu.
The measured common target is therefore covered by [the phase and prediction estimate](Yin_C_F0785_v1.md#statement).
Prescribe \(\eta_k\) also on any unused ordinary sites where an original root profile is needed.
The error on a represented leaf is at most a fixed multiple of the original exchange error by the bounded number and size of the coefficients.
The corresponding Euclidean error over leaves costs at most another \(\sqrt n\).

<a id="physical"></a>
## Two uses of the same convention

For primary lists \((T^+,q_{ik}T_i^-)\) with \(T^+\) constant in \(i\), take all entries of \(T_i^-\) as \(Y_i\) and apply a fixed linear map to the first coordinate in (1).
For secondary lists \((q_{ik}K^+,K_i^-)\) with \(K^+\) constant divide the entire row by \(q_{ik}\) first, and use the conjugated ratio convention.
Multiplying back by the chosen target unit is permitted.
This gives the same representations with the corresponding actual or prescribed units.
At a replacement position use only its actual scalar coefficients under that normalization.

Suppose on an ordinary pair the actual and prescribed multipliers on \(Y_i\) differ by at most \(A\omega\), with \(\omega\ge0\).
If, in addition to the actual row measurement, one has the same bound on the measurement of the pure row \((0,\omega Y_i)\), the bound on the prescribed row follows with cost \(1+A\).
Indeed subtract the discrepancy times the pure measurement divided by \(\omega\) for \(\omega>0\), using no such term at zero.
For an exchange with predictions perform this linear combination on the entire scalar relation at the same exchange, keeping the replacement contributions as predictions.
The factors therefore use only the two actual records and the specified data when the discrepancy has that dependence.
The representation assertion is conditional on the supplied measurements.
No bound on an unobserved scalar functional is inferred by division by a small number.

## Current assessment

[Selected decision](#decision-fixed-loss-reviewed)

## Assessment history

### Decision fixed-loss-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:58 |
| status | open |
| reason | The common completed target on the small pool is chosen independently of successful covering lists. The treatment of low degrees in the secondary product and the separate losses await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Separate accuracies](#statement) | Fixed losses on the small pool and arbitrarily small losses at the large inputs, before the indicated represented measurements. |
| argument | [Simultaneous target](#argument) | Completion on exceptional inputs and extension on ordinary ones. |
| argument | [Two losses](#incidences) | Conditional acceptance and one common vector family for every tested set of large inputs. |
| argument | [Representations](#returns) | Lost marks at low-degree centers and the primary and secondary selections. |
| argument | [Numerical phase list](#menu) | Degrees, incident records and discrete cost of the new predictions. |
| argument | [Conversions](#physical) | A constant first block and a separately measured correction on ordinary pairs. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the sparse sampling of actual differences](Yin_C_F0783_v2.md#sampling) | Candidate records, weighting and the original law. |
| dependency | [the original sampling conventions](Yin_C_F0783_v2.md#statement) | Order of exposure, initial losses and available pools. |
| dependency | [quantile and reverse calculation](Yin_C_F0773_v2.md#returns) | Event and label assumptions, reverse tolerances and the first coverage calculation. |
| dependency | [the positive box and packet hypotheses](Yin_C_F0783_v2.md#packets) | Uniform tuple rule and primary symbols. |
| dependency | [the common completion (2)](Yin_C_F0787_v1.md#statement) | A common target on all covering lists. |
| dependency | [ordinary profile extension](Yin_C_F0757_v1.md#profiles) | Extension from ordinary profiles. |
| dependency | [the two-sample incidence proof](Yin_C_F0783_v2.md#incidence) | Uniformity by swapping candidate records. |
| dependency | [the disk comparison](Yin_C_F0780_v1.md#direction) | One direction conditional on a successful test. |
| dependency | [the sign bound (S)](Yin_C_F0773_v2.md#signs) | Pattern counts with the parameter divisor. |
| dependency | [the covered marks and center sampling](Yin_C_F0783_v2.md#returns) | Sampling a bounded multiple of the reciprocal marking density of centers. |
| dependency | [the reverse weight bound](Yin_C_F0773_v2.md#primary) | Reversal on the same pair of records. |
| dependency | [successful exchange form (3)](Yin_C_F0783_v2.md#menu) | Dependence of predictions at a successful exchange. |
| dependency | [short description of the completed units](Yin_C_F0787_v1.md#code) | Number and degree of data for the targets. |
| dependency | [the phase and prediction estimate](Yin_C_F0785_v1.md#statement) | Permitted phase group and additional numerical coordinates. |

### Decision fixed-loss-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:04 |
| status | proved |
| reason | Independent review verifies the losses on the two pools separately, the treatment of small degrees by counting marks and the common numerical targets. I adopt the representations conditional on their physical and positive event hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Separate accuracies](#statement) | Fixed losses on the small pool and arbitrarily small losses at the large inputs, before the indicated represented measurements. |
| argument | [Simultaneous target](#argument) | Completion on exceptional inputs and extension on ordinary ones. |
| argument | [Two losses](#incidences) | Conditional acceptance and one common vector family for every tested set of large inputs. |
| argument | [Representations](#returns) | Lost marks at low-degree centers and the primary and secondary selections. |
| argument | [Numerical phase list](#menu) | Degrees, incident records and discrete cost of the new predictions. |
| argument | [Conversions](#physical) | A constant first block and a separately measured correction on ordinary pairs. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the sparse sampling of actual differences](Yin_C_F0783_v2.md#sampling) | Candidate records, weighting and the original law. |
| dependency | [the original sampling conventions](Yin_C_F0783_v2.md#statement) | Order of exposure, initial losses and available pools. |
| dependency | [quantile and reverse calculation](Yin_C_F0773_v2.md#returns) | Event and label assumptions, reverse tolerances and the first coverage calculation. |
| dependency | [the positive box and packet hypotheses](Yin_C_F0783_v2.md#packets) | Uniform tuple rule and primary symbols. |
| dependency | [the common completion (2)](Yin_C_F0787_v1.md#statement) | A common target on all covering lists. |
| dependency | [ordinary profile extension](Yin_C_F0757_v1.md#profiles) | Extension from ordinary profiles. |
| dependency | [the two-sample incidence proof](Yin_C_F0783_v2.md#incidence) | Uniformity by swapping candidate records. |
| dependency | [the disk comparison](Yin_C_F0780_v1.md#direction) | One direction conditional on a successful test. |
| dependency | [the sign bound (S)](Yin_C_F0773_v2.md#signs) | Pattern counts with the parameter divisor. |
| dependency | [the covered marks and center sampling](Yin_C_F0783_v2.md#returns) | Sampling a bounded multiple of the reciprocal marking density of centers. |
| dependency | [the reverse weight bound](Yin_C_F0773_v2.md#primary) | Reversal on the same pair of records. |
| dependency | [successful exchange form (3)](Yin_C_F0783_v2.md#menu) | Dependence of predictions at a successful exchange. |
| dependency | [short description of the completed units](Yin_C_F0787_v1.md#code) | Number and degree of data for the targets. |
| dependency | [the phase and prediction estimate](Yin_C_F0785_v1.md#statement) | Permitted phase group and additional numerical coordinates. |
| review | [Independent review](../audits/reviews/Yin_R_F0793_v1.md#finding) | Independent review of angular representations with a fixed loss at each exceptional input. |
