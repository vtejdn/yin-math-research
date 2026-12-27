---
author: Yin
---

# Positive returns and observations on almost all leaves

<a id="statement"></a>
<a id="returns"></a>
## Returns covering almost all leaves

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider one secondary product of candidate marks.
A development agent for Yin obtained the following argument on 2026-12-27.
The [positive section argument](Yin_C_F0664_v1.md#positive) normally gives observations on a positive fraction of the leaves.
For the [transport on the first noise power](Yin_C_F0688_v1.md#first) it is useful to observe all but an arbitrarily small fraction.
This can be achieved with separate exchanges on one member and a fixed number of replacement leaves at each tolerance.
The number of simultaneous equations at the alternative does not increase.

Fix disjoint pools \(I,J\subset[n]\) of centers and leaves, each of size at least \(c n\) for fixed \(c>0\).
Use a graph with neighbor sets \(N_i\subseteq J\), and independent marks of probability \(b_n/n\) on this graph, with \(b_n\to\infty\), \(b_n\le\log n\).
For a fixed \(a>0\) assume that every cut between subsets of \(I,J\) of sizes at least \(\lambda n\) has at least \(a\) times the product of those sizes in eligible edges.
Here \(\lambda>0\) is sufficiently small in terms of the accuracy, the dimensions, the pool and density bounds and the lower probability and label bounds below.
One can first impose this at any fixed \(\lambda\) by [the candidate cut bound](Yin_C_F0441_v1.md#statement), even after discarding \(o(n^2)\) edges.
We work at a fixed exposure with the graph and any other data of the experiment fixed.

All center and leaf labels here are just indices of the indicated disjoint sets.
For a member \(s\) write \(A_i(s)\subset N_i\) for the marked set and \(d_i=|A_i(s)|\).
Take good centers to be those with
\[
 |N_i|\ge a c n/2,\qquad a c b_n/4\le d_i\le 2 b_n .
\]
Let \(\mathcal F\) be an arbitrary event of probability \(p\ge p_0>0\) in this product.
Use any label in an alphabet of size at most \(M\) and any real score, each allowed to depend on the center and on the whole member.
All good centers are used.
The same argument permits additional disqualifications when the consequent loss of starting marks is sufficiently small as quantified below.
Use the normalization of [the reverse test (1)](Yin_C_F0630_v1.md#exchange) on the good centers, with failure indicator for the union of the prescribed tests.
Require \(\mathbb E[B(t)\mid t\in\mathcal F]\le\delta\) for a sufficiently small fixed \(\delta>0\).
This is the only average on the reverse prescriptions needed here.
At a good center \(i\) of \(s\in\mathcal F\) an exchange replaces \(l\in A_i(s)\) by \(u\in N_i\setminus A_i(s)\).
It succeeds if the resulting \(t\) belongs to \(\mathcal F\), has the same label at \(i\), has at least the score at \(s\) there, and passes the reverse test at \(t\) for this exchange.

The following assertions hold for any fixed \(0<\epsilon<c/4\).
In addition to the scalar case we allow vectors \(v_i\in\mathbb C^d\), \(i\in I\), of fixed dimension, prescribed before marking.
There is a fixed positive fraction in conditional probability of members of \(\mathcal F\) on which we can choose a set \(U\subset J\) of at most \(K_0\) replacement leaves and a set \(C\subset I\) of at most \(\lceil K n/b_n\rceil\) centers.
For all but at most \(\epsilon n\) of the centers \(i_0\in I\), we have a set \(J_{i_0}\subset J\) missing at most \(\epsilon n\) leaves.
For each \(l\in J_{i_0}\) the vector \(v_{i_0}\) is a linear combination of an independent list of at most \(d\) vectors \(v_i\) with coefficients of modulus at most one, where each listed \(i\in C\) has a successful exchange at \(l\) with a replacement in \(U\).
The empty list represents zero.
With \(v_i=1\) every represented leaf has an actual successful exchange.
The constants \(K_0,K\) are independent of \(n\).
The assertion is for all sufficiently large sizes under the stated uniform hypotheses.

Suppose that, for fixed numbers of labels \(r\) and indices \(b\), each of the successful exchanges gives
\[
 \left|v_i^{\mathsf T}Y_{r,l}
               -\sum_b h_{rb}(i,l,u)V_{b,u}\right|\le L .                \tag{1}
\]
Here \(V_{b,u}\) are common for the same \(b,u\) on this member, and \(L\ge0\).
On each \(J_{i_0}\) above the vector \((v_{i_0}^{\mathsf T}Y_{r,l})_l\) has distance at most \(d\sqrt n\,L\) to a common space \(Z\) of dimension at most \(K_0\) times the number of pairs \((r,b)\).
The coefficients in (1) use the [incident record convention](Yin_C_F0716_v1.md#menus).
For the menu assertion require also that the \(v_i\) be given by independent auxiliary data, even if the eligible graph uses further data.
As in that convention we can count marks on the full original graph and test the incidence bound before taking the positive section.
The menu of possibilities for \(C,i_0,J_{i_0},Z\) then has size \(\exp(O(n))\).
For each fixed \(C\) its portion is available given just those auxiliary data and records incident to \(C\).

<a id="argument"></a>
<a id="quantile"></a>
## The lower quantile of the number of replacements

Fix an arbitrarily small \(\omega>0\).
First choose a small \(\gamma>0\) in terms of \(\omega,p_0,M\).
For a single row condition on all other rows, its degree and the set of marks left after deleting a uniformly chosen mark of the row.
Take zero contribution from rows of degree zero.
The deleted symbol is uniform on the \(m_i=|N_i|-d_i+1\) remaining symbols, by the common mark probability.
On a good row \(m_i\ge a c n/3\) for large \(n\).
Among the symbols giving membership in \(\mathcal F\) with one particular label, at most \(\gamma m_i+1\) have fewer than \(\gamma m_i\) *other* symbols giving that membership and label with at least as large a score.
Indeed, order the symbols by decreasing score, breaking ties arbitrarily.
Every earlier symbol qualifies.
Multiplying by the degree to count deleted marks, then summing and conditioning on \(\mathcal F\), bounds the expected number of marks on good rows failing this test by
\[
                  2 n b_n M(\gamma+3/(acn))/p_0 .
\]
In particular there is no need to identify the maximizing symbols of a member before the row is exposed.

For a mark at a good row let \(r_{il}(s)\) be the number of its nontrivial exchanges ending in \(\mathcal F\) that fail the reverse test, divided by \(m_i\).
Reversibility and preservation of row degree give
\[
 \mathbb E\left[\left.
    \frac1n\sum_{i\ {\rm good}}\frac1{d_i}
                    \sum_{l\in A_i(s)}r_{il}(s)\ \right|\ s\in\mathcal F\right]
                  \le\delta .
\]
We can drop membership of the starting member when bounding the sum after reversal.
Thus the conditional expected number with \(r_{il}(s)>\gamma/2\) is at most \(4\delta n b_n/\gamma\).
Choose \(\delta\) after \(\gamma\).
The cut assumption leaves fewer than \(\lambda n\) centers of insufficient eligible degree.
Their expected total degree is at most \(\lambda n b_n\) before conditioning.
On every other row, the probability of falling below the good range is \(o(1)\) uniformly by the binomial lower tail, and the expected degree above the range is \(o(b_n)\) by specifying one mark first and applying the upper tail to the remaining binomial.
The conditional expectation of all these losses is at most \((\lambda+o(1))n b_n/p_0\).
Take \(\lambda\) small enough.
Additional positive-label requirements can be included in the ordering by using only positive symbols.
In that case also charge the marks at nonpositive centers on the starting member itself.

Outside these losses every remaining mark admits at least \(\gamma a c n/6\) successful replacements.
The conditional expected total loss can be made below \(\omega n b_n/8\) by the preceding choices, with room for an additional disqualification cost of the same order.
Thus on a conditional fraction at least \(1/2\) the loss is at most \(\omega n b_n/2\), by Markov's inequality.
For such a member choose \(K_0\) independent uniform draws from \(J\).
The expected number of surviving marks missed by their replacement pool is at most \(2n b_n\exp(-\gamma a c K_0/6)\), since the good rows have degree at most \(2b_n\).
Taking \(K_0\) sufficiently large gives a choice leaving at most \(\omega n b_n\) marks uncovered in total.
All these uses of the reverse test concern individual exchanges.
They do not require a prescription simultaneously at several alternative members on the same axis parameter.

<a id="centers"></a>
## Recovering the center directions at almost every leaf

For each independent list \(B\) of at most \(d\) vectors in the center pool, write \(H_B\subset I\) for the centers whose vectors it represents with all coefficient moduli at most one.
For the empty list use the zero vectors.
Put \(\zeta=\epsilon^2/10\).
We first show that outside fewer than \(\zeta n\) leaves, each such list with \(|I\setminus H_B|\ge\zeta n\) has at least \(a\zeta n/4\) eligible centers outside \(H_B\) at this leaf.
This step needs only the cut hypothesis.

Indeed the family \(I\setminus H_B\) has at most \(C(1+t)^C\) distinct restrictions on any \(t\) specified center indices.
For fixed list length use the real and imaginary parts of the basis vectors as parameters.
An independent list has a nonsingular coordinate minor, with finitely many choices of its rows.
Representability and the coefficient bounds are equalities and inequalities of bounded degree by Cramer's rule with this minor, so the [polynomial sign bound](Yin_C_F0409_v2.md#signs) applies.
For three signs use strict signs of the original polynomials plus and minus one additional positive variable taken sufficiently small.
The empty list contributes one pattern.

For each fixed \(\eta>0\) a maximal subfamily with pairwise symmetric differences of size at least \(\eta n\) therefore has bounded size \(P_\eta\).
If its size is \(P>0\), sample \(t=\lceil 3\eta^{-1}\log(2P)\rceil\) indices independently from \(I\).
With positive probability all \(P\) restrictions are distinct, by the pair union bound.
Then \(P\le C(1+t)^C\), bounding \(P\) in terms of \(\eta,d\).
Apply this to sets of size at least \(\zeta n\) with \(\eta=a\zeta/8\), taking \(0<a\le1\).
Each representative has at least \(a\zeta n/2\) eligible indices on every leaf except fewer than \(\lambda n\), by the cut assumption with \(\lambda<\zeta\).
Choose \(\lambda\) also below \(\zeta/(2P_\eta)\).
Approximating every other set by a representative proves the claimed eligible counts.

At any of the remaining leaves and for a fixed independent \(B\) of length \(j\) with \(|I\setminus H_B|\ge\zeta n\), its own marks cost at most \((b_n/n)^j\).
These marks are disjoint from all the edges to \(I\setminus H_B\).
The probability of fewer than \(\kappa b_n\) marks there is at most \(e^{-\kappa' b_n}\), with \(\kappa=a\zeta/8\) and fixed \(\kappa'>0\), by the binomial lower tail.
Summing over lists costs at most \(\sum_{j=0}^d b_n^j e^{-\kappa'b_n}=o(1)\).
The probability that the degree at this leaf exceeds \(4b_n\) is also \(o(1)\).
Consequently, except on a product event of probability \(o(1)\), at most a further \(\zeta n\) leaves fail either bound.
These estimates are uniform for each prescribed graph and its vector data and are applied before restriction to \(\mathcal F\).
Since \(p\ge p_0\), conditioning on \(\mathcal F\) still gives failure \(o(1)\).

Use the preceding replacement pool with \(\omega<\kappa\zeta/2\).
At most \(\zeta n\) leaves lose at least \(\kappa b_n/2\) marks.
At each remaining leaf with the preceding tests every independent list of marked centers missing \(\zeta n\) directions in the sense \(|I\setminus H_B|\ge\zeta n\) has at least \(\kappa b_n/2\) *covered* marks outside \(H_B\).
Here a covered mark has a successful exchange to the pool.

Take \(\lceil K n/b_n\rceil\) uniform draws from \(I\) with replacement and let \(C\) be their set.
At any such leaf, the probability of some list \(B\) of covered centers from the draws with \(|I\setminus H_B|\ge\zeta n\) containing all the drawn covered vectors in its coefficient bounds is at most
\[
 \sum_{j=0}^d \binom{\lceil K n/b_n\rceil}{j}
     \left(\frac{4b_n}{c n}\right)^j
     \exp\left(-\frac{\kappa b_n}{2n}
                     (\lceil K n/b_n\rceil-j)\right).
\]
Choose the basis draw positions first, require their coverage and then avoid all covered marks outside their \(H_B\) on the other draws.
The displayed sum is below \(\zeta\) for large fixed \(K\) and then all large \(n\).
For the drawn covered vectors take a basis of maximum volume from them in their own span.
Replacement of each basis vector shows that all those vectors satisfy its coefficient bounds.
This includes rank zero.
Averaging over the draws, some \(C\) therefore gives lists \(B_l\) missing fewer than \(\zeta n\) centers each except on at most \(4\zeta n\) leaves in all.
Charge all centers at an exceptional leaf.
There are at most \(5\zeta n^2\) missed pairs, so fewer than \(\epsilon n\) centers miss more than \(\epsilon n\) leaves.
This proves the assertion, on a conditional fraction at least \(1/2-o(1)\).

<a id="menu"></a>
## Prediction space and number of choices

At each retained leaf represent \(v_{i_0}\) on \(B_l\) and select one successful replacement from \(U\) for each listed vector.
Sum (1) with these coefficients and group the right sides by \(r,b,u\).
The span of the resulting coefficient columns has the stated dimension and gives the estimate by the triangle inequality.
For an original graph with independent unordered marks of probabilities at most \(b_n/n\), with probability \(1-o(1)\) every set of size at most \(\lceil K n/b_n\rceil\) meets at most \(C_K n\) marked pairs.
Indeed the mean for a fixed set is at most \((K+1)n\), and the exponential moment at one gives a summable failure after the \(2^n\) set choices for sufficiently large \(C_K\).
Use this test on the original records before choosing either cut or section.

For fixed \(C\) expose its incident records and use an empty menu if the count exceeds the cap.
List possible \(U\)'s at cost at most \((n+1)^{K_0}\).
At every marked pair meeting \(C\), record omission or one of at most \(K_0\) replacements.
The resulting cost is at most \((K_0+1)^{C_K n}\).
The center and leaf roles can be recorded by subsets of sites, and the observations can be restricted to an arbitrary subset at another cost at most \(2^n\).
Independence of each list and representability can be decided on the supplied data.
Use any fixed order of the listed vectors, with their unique coefficients.
The empty list is permitted and the set of retained leaves is recorded separately.
One can discard choices with undefined coefficients.
No record of whether the prescriptions actually succeeded is required.
Together with \(2^n\) choices for \(C\), \(n\) choices for \(i_0\) and any polynomially many common alternatives this gives \(\exp(O(n))\).
For a fixed \(C\), the observation test must discard those centers before using fresh pairs, at cost \(o(n)\) sites for every fixed \(K\).
The contraction identity for \(v_{i_0}^{\mathsf T}Y_{r,l}\) must hold also at the represented pairs that were never marked, as in the [common direction implication](Yin_C_F0720_v1.md#derivative).

<a id="pools"></a>
## Using two cuts without losing most of the sites

Suppose the spectra are sampled by the [two changes of a fixed letter](Yin_C_F0664_v1.md#derivative).
The following arrangement applies when this letter permits either site order and all but \(o(n)\) sites are available.
Fix a small \(\alpha>0\), take two disjoint pools \(P,S\) of \(\lfloor\alpha n\rfloor\) sites each, and let \(H\) be the remaining sites.
Use primary centers in \(H\) with leaves in \(P\) and secondary centers in \(S\) with leaves in \(H\), restricting to the available sites.
These two products have disjoint unordered pairs.
The entries in the center row use the upper increments in increasing order and their conjugates in decreasing order, since the increments here are in an individual Hermitian letter.
The construction needs no permutation converting an arbitrary order to an upper cut.

At fixed \(\alpha\), all but any sufficiently small prescribed fraction of primary rows have eligible degree at least a fixed positive multiple of \(n\) and marked degree between a fixed positive multiple of \(b_n\) and \(2b_n\) with probability tending to one.
This follows from the same cut and binomial estimates, or from the [uniform cut bounds](Yin_C_F0441_v1.md#statement) for the lower bound and the original upper tail before availability.
For a fixed primary width \(h_2\), the [successive row selection](Yin_C_F0722_v1.md#point) can leave all but a prescribed small fraction of \(H\) represented with coefficients bounded by a fixed constant.
At each step use the top \(\xi n\) distances in the remaining pool and discard that many, stopping when fewer than \(\xi n\) distances are positive and then discarding just the remaining positive distances.
Use \(h_2\xi\) below the tolerated fraction.
Each retained row has distance to the previous span at most the selected distance at each step.
In the orthogonalized coordinates back substitution gives the bound since later selected rows also obey all earlier distance bounds.
Padding by arbitrary unused rows gives a fixed positive fraction of ordered \(h_2\)-tuples, depending on \(\xi\).

First use the [bounded rank change](Yin_C_F0630_v1.md#dimensions) and a residue modulus larger than \(2q(h_2+1)\) for denominator order \(q\), then fix the tuple by averaging and take the [positive probability primary cube](Yin_C_F0630_v1.md#grids).
Its alphabets have a fixed positive fraction at the new cut sizes.
The [grouping at one level](Yin_C_F0720_v1.md#corner) thus still gives some lower bound \(p_0>0\) on the exterior probability at fixed widths, fractions and initial event probability.
Remove the \(h_2\) selected centers from the secondary leaves by exposing the secondary pairs meeting them and taking a section by averaging.
This loses at most \(h_2\) sites, makes all four sets of used endpoints disjoint and leaves a positive event on the remaining product.
If the reverse test was imposed on the old graph, the removed leaves change the row degrees by at most \(h_2\).
Use the preliminary reverse test with half the lower thresholds on the eligible and marked degrees and upper bound \(3b_n\).
Its weights dominate the restricted weights up to a constant for all large \(n\), since the good degrees diverge and the replacement alphabets have linear size.
The new union of failures therefore has the required bound after decreasing the preliminary tolerance.

For this argument the width of the primary cube, its grouping, the number of primary rows and the number of extra equations in a single alternative test must be fixed before computing \(p_0\).
The selection of one of \(K_0\) replacements is made after obtaining \(p_0\).
It adds no equations to the two extra leaf equations for a given exchange.
With a fixed number of labels the new space dimension is constant at each tolerance and thus does not change the order \((\log n)^9\) of the codimension in the [single probe argument](Yin_C_F0720_v1.md#probe).
One can impose the required incidence, degree, cut and reverse tests on the original members before the sections by using, for instance, half the initial probability when computing \(p_0\).
Indeed the primary selection fraction and the cube alphabet lower bounds use only the initial fixed fractions, so one can compute a positive lower bound without the later return estimates.
This conditioning is for counting marks only.
Every fresh rectangle estimate still has to hold on the original law before the sections, with its own fixed assignment and exposure requirements.

Taking \(\alpha,\epsilon,\xi\) small gives representations and predicted observations off any prescribed small fraction of all \(n\) sites.
This improvement by itself gives neither a bound on every ordinary site nor a spectral assertion.
In particular (1) still requires a common observation across the successful exchanges.

## Current assessment

[Selected decision](#decision-many-leaves-reviewed)

## Assessment history

### Decision many-leaves-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:09 |
| status | open |
| reason | The proposed conditional count keeps almost all leaves using a fixed set of possible replacements without increasing the number of equations for an exchange. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Near-full observations](#statement) | Boundedly many replacement leaves, a sublinear set of exposed centers and observations for almost all directions and leaves. |
| argument | [Conditional quantile](#argument) | Counts of alternatives within a label and the reverse weight test. |
| argument | [Spans](#centers) | Eligible direction sets, thinning of marked centers and maximum-volume coefficients. |
| argument | [Menu](#menu) | Bounded-dimensional predictions from incident records. |
| argument | [Two cuts](#pools) | Keeping most sites in both observations under the stated prior tests. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the singular sample convention. |
| dependency | [positive section argument](Yin_C_F0664_v1.md#positive) | Positive probability sections of the two products. |
| dependency | [transport on the first noise power](Yin_C_F0688_v1.md#first) | Why a large observation set is useful. |
| dependency | [uniform cut bounds](Yin_C_F0441_v1.md#statement) | Candidate cut bounds in the stated application. |
| dependency | [the reverse test (1)](Yin_C_F0630_v1.md#exchange) | Sampling normalization of failures at an alternative. |
| dependency | [incident record convention](Yin_C_F0716_v1.md#menus) | Allowed exposed records and prediction spaces. |
| dependency | [polynomial sign bound](Yin_C_F0409_v2.md#signs) | Bounded-degree pattern count for a fixed number of parameters. |
| dependency | [common direction implication](Yin_C_F0720_v1.md#derivative) | Form of the linear observations at unmarked pairs. |
| dependency | [two changes of a fixed letter](Yin_C_F0664_v1.md#derivative) | The two products of changes in the prescribed application. |
| dependency | [successive row selection](Yin_C_F0722_v1.md#point) | Bounded representations on selected primary rows. |
| dependency | [bounded rank change](Yin_C_F0630_v1.md#dimensions) | The residue bound for changes of the denominator. |
| dependency | [positive probability primary cube](Yin_C_F0630_v1.md#grids) | Cube selection at fixed cut sizes. |
| dependency | [grouping at one level](Yin_C_F0720_v1.md#corner) | Fixed widths and loss of section probability. |
| dependency | [single probe argument](Yin_C_F0720_v1.md#probe) | Codimension budget in the Gaussian implication. |

### Decision many-leaves-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:17 |
| status | proved |
| reason | The independent review verifies the conditional quantile, near-full incidence, maximum-volume coefficients and incident-record menus. When the two cuts share sites one must keep disjoint pairs, both orders and the product law after exposure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Near-full observations](#statement) | Boundedly many replacement leaves, a sublinear set of exposed centers and observations for almost all directions and leaves. |
| argument | [Conditional quantile](#argument) | Counts of alternatives within a label and the reverse weight test. |
| argument | [Spans](#centers) | Eligible direction sets, thinning of marked centers and maximum-volume coefficients. |
| argument | [Menu](#menu) | Bounded-dimensional predictions from incident records. |
| argument | [Two cuts](#pools) | Keeping most sites in both observations under the stated prior tests. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the singular sample convention. |
| dependency | [positive section argument](Yin_C_F0664_v1.md#positive) | Positive probability sections of the two products. |
| dependency | [transport on the first noise power](Yin_C_F0688_v1.md#first) | Why a large observation set is useful. |
| dependency | [uniform cut bounds](Yin_C_F0441_v1.md#statement) | Candidate cut bounds in the stated application. |
| dependency | [the reverse test (1)](Yin_C_F0630_v1.md#exchange) | Sampling normalization of failures at an alternative. |
| dependency | [incident record convention](Yin_C_F0716_v1.md#menus) | Allowed exposed records and prediction spaces. |
| dependency | [polynomial sign bound](Yin_C_F0409_v2.md#signs) | Bounded-degree pattern count for a fixed number of parameters. |
| dependency | [common direction implication](Yin_C_F0720_v1.md#derivative) | Form of the linear observations at unmarked pairs. |
| dependency | [two changes of a fixed letter](Yin_C_F0664_v1.md#derivative) | The two products of changes in the prescribed application. |
| dependency | [successive row selection](Yin_C_F0722_v1.md#point) | Bounded representations on selected primary rows. |
| dependency | [bounded rank change](Yin_C_F0630_v1.md#dimensions) | The residue bound for changes of the denominator. |
| dependency | [positive probability primary cube](Yin_C_F0630_v1.md#grids) | Cube selection at fixed cut sizes. |
| dependency | [grouping at one level](Yin_C_F0720_v1.md#corner) | Fixed widths and loss of section probability. |
| dependency | [single probe argument](Yin_C_F0720_v1.md#probe) | Codimension budget in the Gaussian implication. |
| review | [Independent review](../audits/reviews/Yin_R_F0759_v1.md#finding) | Independent review of positive returns covering almost all leaves and center directions. |
