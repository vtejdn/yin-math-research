---
author: Yin
---

# Representing prescribed angular values by actual changes at sparse positions

<a id="statement"></a>
## Two probability experiments on one letter

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider one letter of the [Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), with either order of the endpoints.
Use the [weighted difference laws](Yin_C_F0772_v1.md#statement) with cutoff \(1/n\le |d|\le2\gamma_n\) and the [disk centers and scalar comparison (4)](Yin_C_F0780_v1.md#direction).
Write \(\pi_{il}\) for the law of \(q=\sigma\bar d/d\) and \(q^0_{il}\) for the unit center.
Take conjugates on reversal and arbitrary unit choices with the same symmetry at excluded positions.
The weighted denominators are at least \(c/n\) off \(o(n^2)\) pairs.
The sign \(\sigma\) is fixed at this size.
The issue is that measurements made by exchanging a mark use the phase of the **actual** difference at that pair.

We give a modification of [the sparse product experiment](Yin_C_F0773_v2.md#statement).
There are candidate records at pairs independently selected with probability \(b/n\), with \(b=b_n\to\infty\) sufficiently slowly and \(b\le\log n\).
At good selected positions the actual ratio \(q_{il}\) has law \(\pi_{il}\) before further restrictions.
The sampled member has the original entry law.
All the stated sampling, degree, magnitude, unselected lower bounds and reverse weight assertions of that experiment hold with adjusted constants.
Keep the same conventions on subsequent removal of \(o(nb)\) incidences, the prescribed omissions and the fair bits.
The following assertions hold with probability tending to one for the preliminary incidence estimates and then with the specified section and packet probabilities.

Take disjoint pools \(I,J\) of sites, each of size at least \(c_0 n\) with \(c_0>0\) fixed.
Fix an ambient dimension \(d_*\) and arbitrary vectors \(a_i,b_i\in\mathbb C^{d_*}\), \(i\in I\).
They may be chosen after the candidate graph and records but before the remaining fair bits in this product.
Use
\[
           v_{il}=a_i+q_{il} b_i,\qquad
                  v^0_{il}=a_i+q^0_{il} b_i,\qquad i\in I,\ l\in J.
\]
We will only use \(v_{il}\) on the candidate edges.
The target \(v^0_{il}\) is defined on **all** pairs of the cut.

1. For the [secondary returns](Yin_C_F0773_v2.md#returns) with centers \(I\) and leaves \(J\), use the same event, label and score conventions and sufficiently small conditional reverse failure average, at any fixed accuracy \(0<\epsilon<c_0/4\).
   On a fixed positive fraction of the event there are sets \(C\subset I,\ U\subset J\), each of size \(O(n/b)\), with the following property.
   For all but \(\epsilon n\) centers \(i_0\) and for each such center all but \(\epsilon n\) leaves \(l\), the vector \(v^0_{i_0 l}\) is represented by an independent list of at most \(d_*\) actual vectors \(v_{il}\), \(i\in C\), with coefficients of modulus at most six.
   Each listed center has a successful exchange from \(l\) to some \(u\in U\).
   The conclusion includes [a prediction bound](#menu) for numerical vectors with the given dependence.
2. For [the primary packets](Yin_C_F0773_v2.md#primary) use \(I\) as the leaf pool and \(J\) as the row pool.
   At sufficiently long fixed packet length, each packet on a selected good row \(l\) represents all but any prescribed small fraction of the targets \(v^0_{\lambda l}\), \(\lambda\in I\), with coefficients of modulus at most six on at most \(d_*\) independent actual vectors \(v_{il}\) drawn on that packet.
   The probability of packet failure in the original averaged construction can be made arbitrarily small at the fixed dimensions and number of packets.
   The [primary row test may depend on the target leaf](#packets) under the stated uniform lower bound on row tuple fractions.

For example, the two nonzero blocks of the vector can carry separate lists of terminal or response matrices, with only one list multiplied by the entry ratio.
No approximation of \(q_{il}\) by a prescribed site ratio is assumed in either assertion.

<a id="argument"></a>
<a id="sampling"></a>
## Recording both endpoints of a weighted difference

Use the good pairs and the choice of \(m,b\) from [the sparse sampling rule](Yin_C_F0773_v2.md#sampling), using \(\gamma_n\) also for the uniform upper tail cutoff.
At an upper position with law \(\mu\), when selected sample two endpoints with the joint law
\[
    \frac{|v-u|^2 {\bf1}_{1/n\le |v-u|\le2\gamma_n}}
         {\iint |v'-u'|^2 {\bf1}_{1/n\le|v'-u'|\le2\gamma_n}
                                       \,d\mu(u')d\mu(v')}
                              \,d\mu(u)d\mu(v).
\]
Use either endpoint according to an independent fair bit.
The two marginals agree, say with law \(\nu\), and \(\nu\le C n\gamma_n^2\mu\).
At unselected positions use \(\mu_0=(\mu-(b/n)\nu)/(1-b/n)\).
This is a probability dominating \((1-C b\gamma_n^2)\mu\) for large \(n\), since \(b\gamma_n\to0\).
At bad positions use the original law and no change.
All draws on different unordered pairs are independent.
Averaging restores the original product law, including if auxiliary fair bits at the selected pairs give a separate member before using the bits in the sections.
The ratio of a nonzero increment is unchanged by reversing its sign and is conjugated by reversal of the sites.
Thus before any further tests the ratio has exactly the desired weighted law conditional on selection.

If needed freeze the positions with either endpoint above \(4\gamma_n\) in modulus.
Both endpoints are then above \(2\gamma_n\) by the upper difference cutoff.
The conditional probability of this event on selection is \(o(1)\) uniformly, by the upper second moment tails and the denominator bound.
The loss is \(o(nb)\) edges in probability.
Freeze also all selections at sites of selected degree above \(4b\).
The same degree argument as in the sparse sampling rule gives another \(o(nb)\) loss.
All changes at the remaining positions have modulus between \(1/n\) and \(2\gamma_n\) and operator norm at most \(8 b\gamma_n\) even if made simultaneously.
The independent unselected entries have the original lower difference bound up to fixed constants by domination of both copies.
The density argument for a conditional rectangle in [the two-orientation estimate](Yin_C_F0780_v1.md#rectangle) therefore applies as well.
All preliminary selection indicator weights for fixed assignments are unchanged.
The rows of the two cuts use disjoint unordered positions.
In particular the reverse calculation uses both initial selection probabilities per prescribed exchange, even when the proof of another estimate conditions on the full records at these positions.
This sampling does not supply an operator bound on a sum with arbitrary column-dependent matrix multipliers.

<a id="incidence"></a>
## Incidences for the target and the actual vector

For an independent list \(B\) of at most \(d_*\) vectors write \(H(B)\) for its combinations with coefficient moduli at most one.
Allow the empty list with \(H(B)=\{0\}\).
For every good pair and each fixed list,
\[
   v^0_{il}\notin 6H(B)
       \quad\Longrightarrow\quad
           \Pr\{v_{il}\notin H(B)\mid\text{selected}\}\ge 1/4 .       \tag{1}
\]
Indeed if the target is outside the complex span take a complex linear functional zero on that span and nonzero on the target.
Otherwise take a coordinate functional in the list giving a coefficient of modulus greater than six, extended linearly to the full space.
In both cases its absolute value on the target exceeds six times its supremum on \(H(B)\).
Apply (4) of the disk comparison to the scalar evaluation of \(a_i+q b_i\).
In (1) the data are fixed at the comparison, before testing uniformity.

Fix a small \(\omega>0\).
On one event of probability tending to one the following is true for every allowed cut in both orders and every **common family** \((a_i,b_i)_{i\in I}\).
For this cut and family there is a set of fewer than \(\omega n\) exceptional leaves in \(J\).
At each remaining leaf \(l\), for every independent list \(B_l\) as above, one has
\[
 \#\{i\in I:v^0_{il}\notin 6 H(B_l)\}\ge\omega n
     \ \Longrightarrow\
 \#\{i\in I:\{i,l\}\text{ eligible},\ v_{il}\notin H(B_l)\}
                              \ge c_\omega b .                       \tag{2}
\]
The exceptional set can depend on the cut, the retained records and the entire family.
For instance one cannot choose the set before the family.
In dimension one a chosen leaf can have \(a_i=0\) at its neighbors and \(a_i=1\) elsewhere, with all \(b_i=0\).
The empty list then misses all nonneighbor targets and none of the eligible actual vectors at that leaf.
The assertion above permits the selected leaf among that family's exceptions.
For proving it use the initial good selections without subsequent deletions.

Consider choices for which at least \(\lambda n^2\) targets on the cut are missed, for fixed \(\lambda>0\).
For a fixed choice (1) gives expected count of selected actual misses at least \(\lambda nb/5\) for large \(n\), since only \(o(n^2)\) pairs are bad.
The indicators are independent at fixed parameters.
If some choice has count below \(\lambda nb/20\), take such a witness using the [finite-dimensional selection convention](Yin_C_F0583_v1.md#convention).
An independent second sample has count at least \(\lambda nb/10\) at this witness with probability at least \(1/2\), for large \(n\) by the independent lower tail.
The combined list has \(O(nb)\) selected records except with probability exponentially small in \(nb\).

Condition on the two records in unordered order at each position, including nonselection as a record.
They can be swapped independently across the positions.
Use the [incidence count](Yin_C_F0773_v2.md#incidences) on the combined selected records with **both** vectors \(a_i,b_i\) free at each center.
The ratios are now fixed numbers on the records.
On any \(t\) selected records, the actual miss indicators therefore have at most
\[
                        \exp(C n\log(2+t/n))
\]
patterns.
Indeed membership in \(H(B_l)\) uses Cramer's rule with the chosen independent minor, the remaining equality tests and the coefficient disk tests.
Substitution of \(a_i+q_{il}b_i\) uses polynomial signs of bounded degree in \(O(n)\) real parameters.
The choices of pools, lengths and minors cost \(\exp(O(n))\).
Use [the sign bound (S)](Yin_C_F0773_v2.md#signs) including zero signs as there.
The target pattern on the full array is not needed in this count.
For each actual pattern the gap between the two sample counts is a sum of independent signs and zeros in the swaps.
A gap of \(\lambda nb/20\) costs \(\exp(-c_\lambda nb)\).
The simultaneous count costs only \(\exp(O(n\log(2+b)))\), proving the lower bound for all the stated choices.

For (2) restrict the pool \(J\) to \(\omega n\) violating leaves, up to rounding, and take \(\lambda=\omega^2/2\).
The vectors at each center remain the same on this whole restricted pool.
Only the list \(B_l\) used to witness a violation can vary independently with \(l\).
A choice of such violating lists would contradict this lower bound with \(c_\omega\) sufficiently small.
Starting with smaller tolerances absorbs deletions of \(o(nb)\) incidences.
The same proof with constant nonzero vector and empty lists gives the ordinary degree lower bounds off the prescribed fractions.
Thus the count permits adaptive numerical vectors, even though (1) was proved only at fixed vectors.

<a id="returns"></a>
## Secondary representations and the replacement set

Keep the good row and success conditions of the secondary returns, using a fixed positive lower bound on the event probability, bounded labels, arbitrary real scores, and the reverse test on the exchanged member.
The degrees and numbers of each symbol on good rows are bounded above and below by fixed positive multiples of \(b\).
For any sufficiently small fixed \(\omega'>0\), on a fixed positive conditional fraction of the event there is a set \(U\) of at most \(\lceil K_0 n/b\rceil\) replacements such that at most \(\omega' nb\) marked positions fail one of the following two tests.

* Their row has at most \(M_0\) retained neighbors in \(U\).
* They have a successful exchange to a leaf in \(U\).

This is the quantile, reversibility and first sampling calculation in the secondary returns.
It uses only the good degrees, conditional event probability, fixed label bound and sufficiently small average reverse failure.
It requires no center vector to have the same value at two leaves.

Take \(\zeta=\epsilon^2/20\).
Use (2) with a tolerance at most \(\zeta\).
Choose the common family for this cut before the fair bits.
Use its own exception set in (2), dropping those leaves in the next estimate.
This is valid even for a choice from the candidate records since the preliminary event applies to every such family with its own exception set.
At a leaf where (2) holds there are at most \(\sum_{t=0}^{d_*}(4b)^t\) independent lists from its neighbors.
For every such list missing \(\zeta n\) targets, at least \(c_\zeta b/4\) actual misses are marked except with probability exponentially small in \(b\) after adjusting the rate.
This follows from the fair mark lower tail and the polynomial list count.
By expectation and Markov's inequality at most \(\zeta n\) additional leaves fail, with probability tending to one.
This still holds on an event with the prescribed positive lower probability.
Choose \(\omega'<c_\zeta\zeta/8\) in the preceding coverage calculation.
After discarding another at most \(\zeta n\) leaves, every such list has at least \(c_\zeta b/8\) actual misses with successful exchanges among the covered marks.

Draw \(k=\lceil K_1 n/b\rceil\) centers independently and uniformly with replacement.
At each remaining leaf the probability of some independent list of the drawn covered vectors representing all drawn covered actual vectors within its unit coefficient bounds but missing \(\zeta n\) targets within the sixfold bounds is at most
\[
        \sum_{t=0}^{d_*}\binom{k}{t}
          \left(\frac{4b}{c_0 n}\right)^t
          \exp\left(-\frac{c_\zeta b}{8n}(k-t)\right).
\]
Choose the list positions, require them to be neighbors and then avoid all the covered actual misses of that list.
For fixed tolerances the last bound is below \(\zeta\) for large \(K_1\) and sufficiently large \(n\).
A maximum-volume basis of the drawn covered vectors represents every one of them within the unit bounds.
Thus some draw gives a set \(C\) and representations missing fewer than \(\zeta n\) targets except at most \(4\zeta n\) leaves.
Counting the missed pairs gives the first assertion.

<a id="menu"></a>
### Prediction on a chosen center

For example suppose the successful exchanges satisfy, for a bounded list of labels \(r\),
\[
             |v_{il}^{\mathsf T}Y_{r,l}
                      -\sum_k h_{rk}(i,l,u)V_{k,u}|\le L ,           \tag{3}
\]
with a bounded number of terms.
Here the \(V_{k,u}\) are common for the same \(k,u\), and the coefficients use independent specifications and the incident records of the selected centers, allowing also bounded-degree polynomials in their numerical vector coordinates.
At each represented leaf use its coefficients to estimate \((v^0_{i_0 l})^{\mathsf T}Y_{r,l}\) by the corresponding combination of the right-hand predictions.
The Euclidean error over all represented leaves is at most \(6d_*\sqrt n L\).
Use [the incidence menu](Yin_C_F0773_v2.md#menu).
There are at most \(\exp(O(n))\) discrete choices since the selected centers have at most \(4b|C|=O(n)\) candidate incidences and each retained incidence uses at most \(M_0\) possible replacements.
Choose the pools, centers, event restrictions on these incidences, \(U\), represented center \(i_0\) and subsets of leaves with the same bound.
The ratios for the vectors at the selected centers are in the incident records, and the **target** ratios are deterministic.
Use one common maximum-volume basis of covered centers at each leaf.
Its choice may be recorded by at most one bit per selected incidence, plus the choice of a nonsingular coordinate minor of fixed size per leaf.

The numerical values of the center vectors, of \(a_{i_0},b_{i_0}\) and of the common replacement list are \(O(n/b)\) free parameters.
By [the rational prediction calculation](Yin_C_F0774_v1.md#application), each predicted coordinate is a rational function of bounded degree with its own nonzero denominator.
This applies also if an extra bounded number of local rational factors with nonzero denominators is used.
The [prediction hypotheses](Yin_C_F0774_v1.md#statement) therefore hold even with numerical vectors depending on nonincident records.
No table of the successful exchanges elsewhere has been included.

<a id="packets"></a>
## Primary packets with a prescribed target index

With \(I\) now the leaf pool use (2) in this orientation.
For the given common family on \(I\), discard its own exceptional rows in \(J\) before the good row and packet tests.
The family used here must be shared across the rows, even when it depends on the candidate records.
The index drawn below does not change this family.
On the prescribed good rows \(l\) the last uniform alphabet of unexposed positions and unmarked symbols has order \(b\).
For every independent list from the neighbors missing \(\epsilon_1 n\) targets, it contains at least \(c' b\) actual misses, with arbitrarily small fractional row loss in the preliminary tests.
Indeed apply the ordered injection and hypergeometric estimate from the primary packets with (2) at tolerance below \(\epsilon_1\).
The number of possible neighbor lists is still polynomial in \(b\).
The exceptional fraction of rows can be taken below any required fixed margin.
The good degree bounds there hold in either role.

For a packet of length \(k_1\) use the maximum-volume basis of the drawn actual vectors.
If the basis fails to represent all but \(\epsilon_1 n\) targets within the sixfold bounds, every other draw in the packet avoided the actual misses for that list.
With independent draws this costs at most
\[
           \sum_{t=0}^{d_*}\binom{k_1}{t}(1-c'/4)^{k_1-t}.
\]
Replacing independent draws by injections at a fixed number of positions costs \(O(1/b)\).
Forbidding a bounded number of conflict partners per drawn symbol costs \(O(1/b)\) as well, at the fixed lengths.
This proves the packet assertion, with each fixed \(k_1\) used only once the good degree is sufficiently large.

Here is the useful dependence on a target index \(\lambda\).
Draw \(\lambda\) independently and uniformly on \(I\) before selecting primary rows.
Suppose that, for each such index and on a common event of probability at least \(p>0\), a fraction at least \(p'>0\) of the ordered row tuples of prescribed length passes a row test that may depend on \(\lambda\) and on the member.
The same reasoning applies to a joint event on the member and \(\lambda\) of probability at least \(p\) with this tuple fraction on the event.
Take all eligibility tests preceding the packet draw independent of \(\lambda\), with preliminary bad row losses sufficiently small in terms of these lower bounds.
Averaging a uniform row tuple gives a positive joint probability for the chosen test.
Use [the positive box count](Yin_C_F0630_v1.md#grids) with this extra index held fixed in each box.
Jensen's inequality after averaging gives a fixed positive box probability depending only on the joint lower bound and the fixed number of packet positions.
The one-corner marginal is the original by the ordered injection, and the error for replacing product draws by distinct symbols is \(O(1/b)\).
The packet length does not enter the exponent of the box bound.

Before restricting to successful boxes the sampled index is independent of the graph, vector lists, tuple and packet symbols conditional on the fixed pools and preceding data.
For this application require that all vector lists and packet sampling choices themselves be specified without \(\lambda\), with the row tuple drawn uniformly before imposing the row test.
Thus on every packet satisfying the count above, at most \(\epsilon_1/c_0\) of the possible indices are missed.
Choose \(\epsilon_1\) small relative to the box probability divided by the fixed total number of packets and then \(k_1\) sufficiently large for the union of all preliminary packet failures.
Intersect with simultaneous representation of the **sampled** \(\lambda\) on every packet at a loss below half the box probability.
One can now take a section and keep that index throughout grouping and the secondary product.
This argument uses the index as an independent variable before taking the positive section.
It does not condition a fresh rectangle on the later success of any packet.

## Current assessment

[Selected decision](#decision-angular-returns-reviewed)

## Assessment history

### Decision angular-returns-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:37 |
| status | open |
| reason | The exceptional leaves are chosen separately for each common family of vectors on a cut. Both the return argument and the primary packet argument use precisely this order. A fresh independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Angular representations](#statement) | Actual weighted records, fixed targets, secondary returns and the primary target index. |
| argument | [Sampling](#argument) | Joint law of the two endpoints, unselected lower bounds and retained degrees. |
| argument | [Incidence test](#incidence) | One high-probability event with exceptional leaves chosen for each common family, using two samples of records. |
| argument | [Secondary coverage](#returns) | Successful exchanges representing the target at almost all leaves. |
| argument | [Prediction](#menu) | Bounded local degree and a sublinear family of numerical parameters. |
| argument | [Primary tuples](#packets) | A common index drawn before a row test depending on it. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| support | [Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array assumptions and scaling. |
| dependency | [weighted difference laws](Yin_C_F0772_v1.md#statement) | Magnitude cutoffs and weighted normalization. |
| dependency | [disk centers and scalar comparison (4)](Yin_C_F0780_v1.md#direction) | Comparison of a target scalar to physical differences. |
| dependency | [the sparse product experiment](Yin_C_F0773_v2.md#statement) | Sampling and choice conventions. |
| dependency | [secondary returns](Yin_C_F0773_v2.md#returns) | Quantile and first coverage calculation at the original degree, label, event and reverse tests. |
| dependency | [the primary packets](Yin_C_F0773_v2.md#primary) | Sampling and reverse weights. |
| dependency | [the sparse sampling rule](Yin_C_F0773_v2.md#sampling) | Short and long scales, preliminary exposures and the permissible degree loss. |
| dependency | [the two-orientation estimate](Yin_C_F0780_v1.md#rectangle) | Domination of the two copies under the unselected law. |
| dependency | [finite-dimensional selection convention](Yin_C_F0583_v1.md#convention) | Choice of witnesses in real coordinates. |
| dependency | [incidence count](Yin_C_F0773_v2.md#incidences) | Counting with continuous adaptive parameters. |
| dependency | [the sign bound (S)](Yin_C_F0773_v2.md#signs) | Sign pattern growth including equality tests. |
| dependency | [the incidence menu](Yin_C_F0773_v2.md#menu) | Number of discrete choices after the incident exposure. |
| dependency | [the rational prediction calculation](Yin_C_F0774_v1.md#application) | Coefficients for representing a center. |
| dependency | [prediction hypotheses](Yin_C_F0774_v1.md#statement) | Numerical terms and local denominator convention. |
| dependency | [the positive box count](Yin_C_F0630_v1.md#grids) | Positive primary cube over ordered packet positions. |

### Decision angular-returns-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:43 |
| status | proved |
| reason | Independent review verifies exactly one exceptional set per common assignment, the exclusion of a universal exceptional set, and both uses with that order. The earlier objection is resolved in this version. I adopt the weighted sampling, representations and prediction bound only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Angular representations](#statement) | Actual weighted records, fixed targets, secondary returns and the primary target index. |
| argument | [Sampling](#argument) | Joint law of the two endpoints, unselected lower bounds and retained degrees. |
| argument | [Incidence test](#incidence) | One high-probability event with exceptional leaves chosen for each common family, using two samples of records. |
| argument | [Secondary coverage](#returns) | Successful exchanges representing the target at almost all leaves. |
| argument | [Prediction](#menu) | Bounded local degree and a sublinear family of numerical parameters. |
| argument | [Primary tuples](#packets) | A common index drawn before a row test depending on it. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| support | [Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array assumptions and scaling. |
| dependency | [weighted difference laws](Yin_C_F0772_v1.md#statement) | Magnitude cutoffs and weighted normalization. |
| dependency | [disk centers and scalar comparison (4)](Yin_C_F0780_v1.md#direction) | Comparison of a target scalar to physical differences. |
| dependency | [the sparse product experiment](Yin_C_F0773_v2.md#statement) | Sampling and choice conventions. |
| dependency | [secondary returns](Yin_C_F0773_v2.md#returns) | Quantile and first coverage calculation at the original degree, label, event and reverse tests. |
| dependency | [the primary packets](Yin_C_F0773_v2.md#primary) | Sampling and reverse weights. |
| dependency | [the sparse sampling rule](Yin_C_F0773_v2.md#sampling) | Short and long scales, preliminary exposures and the permissible degree loss. |
| dependency | [the two-orientation estimate](Yin_C_F0780_v1.md#rectangle) | Domination of the two copies under the unselected law. |
| dependency | [finite-dimensional selection convention](Yin_C_F0583_v1.md#convention) | Choice of witnesses in real coordinates. |
| dependency | [incidence count](Yin_C_F0773_v2.md#incidences) | Counting with continuous adaptive parameters. |
| dependency | [the sign bound (S)](Yin_C_F0773_v2.md#signs) | Sign pattern growth including equality tests. |
| dependency | [the incidence menu](Yin_C_F0773_v2.md#menu) | Number of discrete choices after the incident exposure. |
| dependency | [the rational prediction calculation](Yin_C_F0774_v1.md#application) | Coefficients for representing a center. |
| dependency | [prediction hypotheses](Yin_C_F0774_v1.md#statement) | Numerical terms and local denominator convention. |
| dependency | [the positive box count](Yin_C_F0630_v1.md#grids) | Positive primary cube over ordered packet positions. |
| review | [Independent review](../audits/reviews/Yin_R_F0787_v2.md#finding) | Independent review of sparse angular representations with the exceptional leaves selected for each common family. |
