---
author: Yin
---

# Sparse candidate positions before choosing the common omission

<a id="statement"></a>
## Sampling, exchanges and observations

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off).
This argument concerns the strict upper data, on the matrix scale.
Take a fixed letter for the exchange experiment, with eligibility based on changes of that letter only.
Choose \(b=b_n\to\infty\), \(b\le\log n\), sufficiently slowly as specified below.
We give a way to expose candidate pairs of maximum degree \(O(b)\) before choosing an omission of size \(o(n)\).
After the omission the remaining marks can still be used for [the positive returns and the predictions](Yin_C_F0755_v1.md#statement), with a larger replacement pool and a sublinear prediction dimension.
This separates the selection using [the short exterior test](Yin_C_F0764_v1.md#statement) from the actual changes of the retained marks.

Here are the assertions, including the conventions on conditioning.

* The [sampling below](#sampling) realizes the original array law.
  On the positions left for changes the marks are independent fair bits.
  Each possible change has modulus at least \(1/(3n)\), and every simultaneous choice has operator norm \(o(1)\) for its difference from the array with those bits at zero.
  The possible changes meet at most \(4b\) positions in each row or column of this letter.
  Before choosing the omission, the unexposed entries for the exterior test obey the conditional variance and difference requirements of that test.
  Fixed data from an additional deterministic set of \(o(n^2)\) pairs are allowed.
* For every fixed lower bound \(c n\) on the sizes of two disjoint pools and every sufficiently small fixed \(\epsilon>0\), [the return assertion](#returns) holds with the same label, score, success and reverse average conventions as for positive returns.
  The event in a remaining product has probability at least a given \(p_0>0\), and the number of labels at each center is bounded by a fixed \(M\).
  The reverse average conditional on this event must be sufficiently small in terms of these constants, \(\epsilon\) and the dimension bounds.
  The product can be taken on the cut of any two such pools after the indicated exposures, including removal of \(o(n)\) sites and boundedly many additional partners per vertex.
  There is a fixed positive conditional fraction of members with the stated representations below.
* The [prediction spaces](#menu) now have dimension \(O(n/b)\) with \(\exp(O(n))\) choices, under the stated incident data conditions.
  Both orders of the changed pair are allowed.
  The [primary choices and reverse counting](#primary) use probabilities at the new degree scale.
  These conclusions do not assert any particular response estimate at a prescribed pair.

The preliminary random graph properties used in these assertions hold with probability tending to one.
They will be imposed before conditioning on a positive section, with the precise distinction between the candidate graph and the realized marks below.

<a id="argument"></a>
<a id="sampling"></a>
## Exposing the possible changes

Choose \(u_n\to0\) slowly, \(u_n\ge n^{-1/4}\), and good positions from the [squared difference sampling](Yin_C_F0441_v1.md#sampling) with the uniform tail estimate there for every letter.
Exclude also the prescribed \(o(n^2)\) exceptional unordered pairs from the good positions for differentiation.
On each remaining pair in the chosen letter let \(\mu^1\) be the endpoint law in that construction and take
\[
           s=b/n,\qquad
           \mu=(1-s/2)\mu^0+(s/2)\mu^1 .
\]
Thus \(\mu^1\le C n u_n^2\mu\) and
\[
          (1-C b u_n^2)\mu\le\mu^0\le (1-s/2)^{-1}\mu
\]
for a fixed large \(C\).
Take \(b\) slowly enough that \(b u_n\to0\).
Select the pair with probability \(s\).
If selected draw independent candidates of laws \(\mu^0,\mu^1\) and a fair bit to choose between them.
If unselected use \(\mu^0\).
All draws at different pairs are independent, and all other entries use their original laws independently.
This gives the exact original product law, since the total probability of the second choice is \(s/2\).
Every observation using a separate auxiliary construction at the same member can use conditional draws from that other experiment given the original entries.

Require both candidates to have modulus at most \(4u_n\) and their difference at least \(1/(3n)\) in modulus for eligibility.
Given selection, the lower bound on eligibility is at least \(0.4\) for large \(n\), uniformly.
Indeed the endpoint law assigns at most half its probability to any open disk of radius \(1/(3n)\) since at most one of the two squared-difference endpoints lies there.
The uniform second moments and \(\mu^0\le2\mu\) give the first candidate cutoff with high probability.
For \(\mu^1\), one endpoint above \(4u_n\) implies both above \(2u_n\) on its defining event.
The expected squared difference on this part is \(o(1/n)\) by the tail estimate and independence, so this cutoff too fails with probability \(o(1)\).

Expose all selections and their candidates.
Freeze the bits on ineligible selections and at every vertex of selected degree greater than \(4b\), using the degree before the eligibility test.
These vertices meet \(o(nb)\) selected edges in probability, since conditional on any one selection its remaining incident count at either endpoint is bounded by a binomial of mean at most \(b\).
Apply the exponential moment bound for the upper tail and sum over all selected edges in expectation.
The remaining changes are supported on the selected graph of degree at most \(4b\).
They have modulus at most \(8u_n\) in each order.
Thus the operator bound for any choice of changes follows from the maximum absolute row and column sums, at most \(32b u_n\).

Now the letters at unselected positions are still independent.
At their good positions the lower bound for \(\mu^0\) gives the difference estimate (2) of the short exterior test at \(2u_n\), for instance with \(\alpha=1/2\).
This also holds for letters with their original law.
All selected entries of the first letter can be prescribed in the base array with the remaining bits at zero.
Exposed exceptional positions and the other original failed cutoffs cost \(o(n^2)\) bad entries.
Selections cost \(O(nb)\) bad entries with probability tending to one by the same independent count.
Choose a deterministic \(m\to\infty,\ m=o(n)\) large enough for \(u_n^2 n=o(m)\), the total number of bad positions \(o(m n)\) and the given sublinear initial omission at most \(m/2\), yet with \(bm=o(n)\).
This is possible when the initial sublinear schedules and \(u_n\) are specified first and \(b\) is taken sufficiently slowly.
Use deterministic upper bounds for the counts on the stated high probability events.
The changes meet (2a) of the short exterior test for a fixed common coefficient space per letter as there.
When that space depends on the column it is still necessary to verify (2a).
The Hilbert–Schmidt condition (4) there holds for the base for a large fixed bound with probability tending to one.
For the original letters with diagonal zero the normalized squared Hilbert–Schmidt norms converge in probability to one by truncating at a fixed threshold, bounding the variance of the normalized truncated sum by \(O(1/n)\), and using (L-off) on its expectation remainder.
For the base use the operator bound on the changes.
Take a zero diagonal in that test, keeping any physical diagonal separately.

Use the short test with the unselected entries and the base.
One may prescribe its spaces and initial omission using the exposed candidate data and independent old specifications before the unselected entries are used.
The omission obtained there can use all of the unselected entries.
Expose the bits on any remaining edges touching that omission.
The short range estimate still holds for all the surviving choices.
The long range and its additional probe statement are taken on the actual member under the original sampling before restricting to positive sections.
Other later restrictions of the product may use the revealed data, with all unused bits integrated or fixed by taking sections.
The remaining bit law is a product when the revealed information only fixes the other bits and the restriction uses no remaining bit.

One may run this preparation on all of a fixed number of letters at once, independently over letters before any sections.
Use the union of the bounds on the selected counts and the common slowly growing parameter.
The difference tests hold on the unselected positions in each letter and the short range allows joint changes by its stated hypothesis, giving a common omission.
The incidence bounds below are required separately in each letter, and a particular positive section uses the indicated letter after fixing or averaging all other products.

<a id="signs"></a>
## Dependence on the number of real parameters

We need the divisor supplied by the dimension in the sign count.
The following direct proof uses [the rank estimate for independent polynomial equations](Yin_C_F0765_v1.md#jacobian).
For \(s\) real polynomials of degree at most \(D\ge1\) on \(\mathbb R^a\), \(a\ge1\), the number of distinct strict sign lists is at most
\[
                 \sum_{j=0}^{\min(a,s)}
                       \binom{s}{j}2^j D^{a+j}.                       \tag{S}
\]
In particular for \(s\ge a\) this is at most \((2eD^2 s/a)^a\).
Indeed \(\sum_{j=0}^a\binom{s}{j}\le(e s/a)^a\) by evaluating the binomial at \(a/s\).
For \(s<a\) use the trivial \(2^s\).

Choose one point for each strict sign list, with no case to prove when none occurs.
Perturb each polynomial \(f_j\) to \(g_j(x)=f_j(x)+v_j^{\mathsf T}x+c_j\) by so little that every chosen point retains its signs.
Take all coordinates of the perturbations and of a point \(y\in\mathbb R^a\) algebraically independent over the field \(K\) generated by the original coefficients over the rationals.
Such choices can be made in any product of open intervals, by avoiding countable sets of algebraic numbers over successive countable fields.
We use the elementary parameter count that more than \(r\) rational functions in \(r\) variables over \(K\) obey a nontrivial polynomial relation.
For example clear denominators in all monomials of degree at most \(L\) in the functions using the product of the fixed denominators to power \(L\).
The resulting polynomials have degree \(O(L)\) in \(r\) variables, and their dimension \(O((1+L)^r)\) is eventually smaller than the monomial count.

At any point \(x\) let \(J\) be the vanishing indices of the perturbed polynomials and \(j=|J|\).
Then \(j\le a\), since the \(j\) constants on that set are prescribed by \(x\) once their linear perturbations are given.
Also the \(j\) gradients are independent.
Otherwise fix a dependence and normalize one nonzero coefficient to one.
The corresponding \(v_k\) is determined by the other \(j-1\) linear perturbations, the \(j-1\) coefficients in the dependence and \(x\).
All \(j\) constants are determined by these same data.
This would express \(j(a+1)\) independent coordinates using at most \((j-1)a+j-1+a=j(a+1)-1\) real variables in polynomial expressions over \(K\).

For each realized strict sign list take a minimizer of \(\|x-y\|^2\) on the nonempty closed set of the corresponding weak inequalities for the \(g_j\)'s.
A minimizer exists by coercivity.
It satisfies for some real \(\lambda_i\)
\[
      g_i(x)=0\quad(i\in J),\qquad
                   y=x+\sum_{i\in J}\lambda_i\nabla g_i(x).           \tag{T}
\]
Indeed if \(y-x\) had a nonzero component perpendicular to the active gradients, take that component as direction of descent.
By independence one can add an arbitrarily small direction pointing strictly into every active inequality and still have descent.
For a small positive step all inactive inequalities persist, a contradiction.

For fixed \(J\), over the field generated by \(K\) and its linear perturbations, the \(a+j\) values consisting of \(y\) and the \(c_i\) for \(i\in J\) are algebraically independent.
They are polynomial expressions in \(x,\lambda\) by (T).
Consequently these \(a+j\) coordinates of \(x,\lambda\) are algebraically independent over that field as well.
To justify the last implication directly, one polynomial relation among \(a+j\) variables would bound the dimension of restrictions of degree \(O(L)\) to its zero set by \(O((1+L)^{a+j-1})\).
Use a leading monomial in graded order and reduce all its multiples by the relation.
Only monomials not divisible by it are needed, giving this bound by counting.
Applying the bound to the monomials in \(y,c_i\) gives a contradiction as above.

The Jacobian determinant of (T) in \(x,\lambda\) is a polynomial over that field independent of the constants and \(y\).
It is a nonzero polynomial since at the same \(x\) with \(\lambda=0\) the differential has kernel given by
\[
       Dg_J(x)u=0,\qquad u+Dg_J(x)^{\mathsf T} w=0 ,
\]
which is trivial by independence of the real gradients.
Thus the determinant is nonzero at the actual \(x,\lambda\) as well.
The equations in (T) have degree at most \(D\), including the multiplier terms.
Their differentials over \(\mathbb C\) are independent at the selected real solutions.

Any finite collection of distinct selected solutions for that \(J\) therefore has at most \(D^{a+j}\) points.
In fact take polynomial degree \(L_0\) large enough for arbitrary interpolation on this finite collection, using a separating linear functional and one-variable polynomials.
Apply (48) of the quoted rank estimate with one group of \(a+j\) variables, the same number of equations and power cutoff \(L\).
The upper bound
\[
              \binom{a+j+L_0+LD}{a+j}\bigg/
                          \binom{a+j+L}{a+j}
\]
tends to \(D^{a+j}\).
A chosen point can represent at most \(2^j\) lists since all inactive signs there are fixed.
Summing over \(J\) proves (S).
For three signs use strict signs of each polynomial plus and minus one additional positive variable, taken sufficiently small at the tested point.

<a id="incidences"></a>
## Incidences at degree of order \(b\)

For disjoint pools \(I,J\) of centers and leaves the graph of eligible selections will be used before fixing the fair bits.
We give uniform incidence bounds that allow the pools to be chosen after the preliminary exposures.
Write \(v_i\in\mathbb C^d\) for any prescribed center vectors of bounded dimension.
For each leaf \(l\) allow an independent list \(B_l\) of at most \(d\) vectors in that space and write \(H_{B_l}\) for the centers represented with coefficient moduli at most one.
The empty list represents just the zero vector.
For any fixed small \(\omega>0\), except at fewer than \(\omega n\) leaves, **every** list \(B_l\) missing at least \(\omega n\) of the centers has at least \(c_\omega b\) eligible neighbors among its misses.
This holds with high probability simultaneously for all the pools and vectors and in either choice of roles.
One can also take the missed set to be the entire pool.
The bound persists with a smaller \(c_\omega>0\) on deletion of \(o(nb)\) edges, by starting with smaller tolerances.
In particular it applies after the fixed deletions above.

Here is a justification of the required uniformity.
For any fixed \(\lambda>0\) consider the sets of pairs on these cuts with \(i\notin H_{B_l}\), of cardinality at least \(\lambda n^2\).
A choice of list length at each leaf and of pools costs \(\exp(O(n))\).
On any \(t\) specified pairs the other decisions are described by \(O(t)\) polynomial signs of bounded degree in \(O_d(n)\) real parameters.
Indeed for an independent list use a nonsingular coordinate minor and Cramer's rule, checking the remaining coordinates and the modulus bounds as in [the center representation test](Yin_C_F0755_v1.md#centers).
Include the minor choices in the exponential cost.
The [parameter count (S)](#signs) then gives at most
\[
                     \exp\big(C_d n\log(2+t/n)\big)
\]
patterns, using the trivial bound for \(t=O(n)\).
For weak signs take both strict signs after adding and subtracting one common sufficiently small threshold.
This uses the growth estimate in the number of signs **divided by the parameter dimension**.
One can pad to a fixed multiple of \(n\) parameters before applying it.

For a fixed set in this family the mean number of eligible selections is at least \(c\lambda nb\) by the eligibility bound off \(o(n^2)\) pairs.
If a member has fewer than \(c\lambda nb/4\) such edges choose a witness among the finitely many sets on the full array.
An independent second sample has at least \(c\lambda nb/2\) there with probability at least \(1/2\), for large sizes by the independent lower tail.
The combined set of eligible selections has size \(O(nb)\) except with probability \(e^{-c'nb}\) by the exponential moment at one.
Given the unordered pairs of indicators from the two samples, the two lists can be swapped independently at each original unordered position.
For each pattern on the combined set the difference of counts is a sum of at most \(O(nb)\) independent fair signs and zeros.
A gap of \(c\lambda nb/4\) therefore costs \(\exp(-c_\lambda nb)\).
The displayed growth estimate on the combined set costs only \(\exp(O_d(n\log(2+b)))\).
Thus the lower count holds simultaneously with high probability.
If the asserted incidence property failed on \(\omega n\) leaves, select a violating list on each, restrict the leaf pool to those leaves and use this lower count at \(\lambda=\omega^2\).
Taking \(c_\omega\) sufficiently small yields a contradiction.
This proves the assertion, including the version with no list test by the same count.

<a id="returns"></a>
## Representing a center at almost all leaves of a common member

Work on a graph with the preceding incidence property at the finitely many required tolerances and maximum degree at most \(4b\).
Use the fair bits on the remaining eligible pairs of a cut.
Write \(N_i\) for the neighbor set and \(A_i\) for its marked subset.
Call a row good if
\[
              |N_i|\ge a b,\qquad
                  |N_i|/4\le d_i=|A_i|\le3|N_i|/4 ,
\]
where \(a>0\) is taken small enough using the preliminary degree test.
All but an arbitrarily small prescribed fraction of rows meet the first condition.
With unconditioned probability tending to one, all but an arbitrarily small extra fraction meet the fair degree conditions among these rows.
The same is true conditional on an event \(\mathcal F\) of probability at least \(p_0\).
Use [the reverse average](Yin_C_F0630_v1.md#exchange) on these good rows, with uniform choice of a marked and an unmarked neighbor and the normalization dividing the sum over centers by \(n\).
As in the positive return assertion take the reverse test at the exchanged member, and call an exchange successful if it returns to \(\mathcal F\), preserves the label at the center, does not decrease its score and passes that reverse test.

On a fixed positive fraction of members conditional on \(\mathcal F\), there are sets
\[
                     C\subset I,\quad U\subset J,\qquad
                      |C|,|U|\le K n/b                              \tag{1}
\]
such that the following holds for all but \(\epsilon n\) centers \(i_0\) and for each such center all but \(\epsilon n\) leaves \(l\).
The vector \(v_{i_0}\) is represented with coefficient moduli at most one by an independent list of at most \(d\) of the \(v_i,\ i\in C\), each with a successful exchange from \(l\) to some \(u\in U\).
The center vectors can be prescribed after selecting the graph but before using the remaining bits.
For a zero vector one may use the empty list.
The constant \(K\) depends on the fixed tolerances, probability bound, dimension and label count.

To see this take a small loss tolerance \(\omega'>0\).
Use the [lower quantile proof](Yin_C_F0755_v1.md#quantile) with \(m_i=|N_i|-d_i+1\ge a b/4\).
The conditional expected number of marks on good rows missing the score and membership test for \(\gamma m_i\) alternatives is at most \(4nbM(\gamma+4/(ab))/p_0\).
This follows from the uniform deleted symbol on fixing the row degree, the other marks in the row and all other rows.
The total conditional expected number of such marks with more than \(\gamma m_i/2\) alternatives returning to the event but failing the reverse test is at most \(8\delta nb/\gamma\) if its conditional mean is at most \(\delta\).
This uses reversibility at fixed degree and \(d_i\le4b\).
Thus by taking the preliminary bad row fraction sufficiently small, \(\gamma\) small and then \(\delta\) small, the total expected number of lost marks is at most \(\omega' nb/8\), including marks on bad rows.
For this use the score bound at each row depends on its own \(m_i\), and the reverse weight uses the same \(m_i\) on reversing.
The constants can be chosen by first taking the desired number of lost marks, then a lower degree \(a b\) valid away from the prescribed small fraction.
The terms involving \(1/(ab)\) vanish for fixed choices.

On a conditional fraction at least \(1/2\) the total loss is then at most \(\omega' nb/2\).
At each surviving marked position there are at least \(\gamma a b/8\) successful choices.
Draw \(\lceil K_0 n/b\rceil\) leaves uniformly and independently with replacement.
The probability of missing those choices is at most \(e^{-K_0\gamma a/8}\).
Take \(K_0\) sufficiently large.
One can require also that at all but an arbitrarily small fixed fraction of rows the set \(U\) of drawn leaves contains at most a fixed number \(M_0\) of their neighbors.
Indeed the expected number of draws hitting a given row is at most \(4(K_0+1)/c\).
By choosing \(M_0\) large the expected number of marks at rows exceeding this bound is arbitrarily small in units of \(nb\), since each row has at most \(4b\) marks.
Averaging the sum of uncovered and thus discarded marks gives one pool with at most \(\omega' nb\) lost marks in all.
Keep only the covered marks at the rows with at most \(M_0\) neighbors in \(U\).

To finish set \(\zeta=\epsilon^2/20\).
Use the incidence bound with tolerance \(\zeta\).
At a leaf where the count holds, every independent list of at most \(d\) *neighbor* vectors missing \(\zeta n\) of the centers has at least \(c_\zeta b\) eligible neighbors among its misses.
There are at most \(\sum_{j=0}^d(4b)^j\) such lists.
For each fixed list the probability of fewer than \(c_\zeta b/4\) marks on those misses is exponentially small in \(b\).
The vectors were fixed before this product.
By expectation and Markov's inequality, with probability tending to one at most \(\zeta n\) further leaves fail the simultaneous test.
This survives conditioning on \(\mathcal F\).
Choose \(\omega'\) smaller than \(c_\zeta\zeta/8\), before the preceding quantile steps.
Then at most \(\zeta n\) further leaves lose as many as \(c_\zeta b/8\) marks.
At every remaining leaf such a list has at least \(c_\zeta b/8\) covered marks among its misses.

Now draw \(\lceil K_1 n/b\rceil\) centers independently with replacement.
On a remaining leaf the probability of a list of drawn covered centers that misses \(\zeta n\) centers and represents all the drawn covered vectors is at most
\[
  \sum_{j=0}^d\binom{\lceil K_1 n/b\rceil}{j}
        \left(\frac{4b}{cn}\right)^j
        \exp\left(-\frac{c_\zeta b}{8n}
                         \big(\lceil K_1 n/b\rceil-j\big)\right).
\]
Choose its draw positions first, and then avoid all covered marks on the missed set as in the center representation test.
The sum is at most \(\zeta\) for large \(K_1\) and then all sufficiently large sizes.
A maximum-volume basis of the drawn covered vectors represents all of them with coefficient moduli at most one.
Consequently some draw gives a set \(C\) and such bases missing fewer than \(\zeta n\) centers except at most \(4\zeta n\) leaves in all.
There are at most \(5\zeta n^2\) missing pairs.
This proves (1) and the representation assertion by counting pairs once more, with \(K>1+\max(K_0,K_1)\).

<a id="menu"></a>
## Size and exposure of the predictions

For the [linear observations (1)](Yin_C_F0755_v1.md#statement) of successful exchanges, the same summation of coefficients gives error at most \(d\sqrt n\) times the bound at one exchange.
The resulting common prediction space on the covered leaves has dimension at most \(|U|\) times the fixed number of label and coordinate pairs.
The values multiplying its columns, including unbounded values, remain unrestricted.

The number of possible spaces is at most \(\exp(O(n))\) under the following exposure convention.
Use center vectors given by independent specifications, with the [incident record dependence](Yin_C_F0755_v1.md#menu) for the other coefficients.
For each choice of \(C,U\) expose the records at \(C\) and use only rows of selected degree at most \(4b\) and at most \(M_0\) retained eligible neighbors in \(U\).
If some edges were later removed by the omission or by other restrictions, include these choices as follows.
On rows in \(C\) meeting the degree bound record one bit per selected edge for retention in the graph and use the count bound \(M_0\) on the retained neighbors in \(U\).
These choices cost \(\exp(O(n))\), since \(4b|C|=O(n)\).
Rows failing the degree bound give no usable marks.
Record omission or one of at most \(M_0\) replacements for each remaining marked incidence.
There are again \(\exp(O(n))\) choices.
Choose \(C,U\), the pools, the represented center and all subsets of leaves at cost at most \(n 2^{O(n)}\).
Representability by a selected independent list and its coefficients are then determined at each represented leaf.
The table need not include the outcomes of any reverse prescription.
In particular for a prescribed \(C,U\) this larger family uses only the independent specifications and incident records at \(o(n)\) centers.
This count does not apply directly to arbitrary adaptive choices of the center vectors.

<a id="primary"></a>
## Primary packets and the reverse weight

For use with the [two disjoint cuts](Yin_C_F0755_v1.md#pools), let the large set contain primary centers and secondary leaves.
Take the two other pools for primary leaves and secondary centers, disjoint from each other and the large set, each of size at least \(cn\).
Freezing the bits that do not belong to these products leaves independent fair bits on the two cuts.
One can impose the incidence property in either role on both cuts, including when their determination used the exposed candidates.
In this assertion the cuts and vector choices precede the surviving bits.
At all but an arbitrarily small fraction of primary rows the eligible and the two symbol counts have a positive fixed lower bound times \(b\), with probability tending to one.
The [successive selection of primary rows](Yin_C_F0722_v1.md#point) uses a fixed positive fraction of ordered tuples of rows, unchanged at these counts.

For a prescribed primary row use leaf vectors of bounded dimension, prescribed before the surviving bits.
On a row with the incidence bound in this orientation every independent list missing a fixed positive fraction of its leaf pool within the unit coefficient bounds has at least \(c' b\) misses among the neighbors.
Condition on a good degree and use an ordered uniform injection of that many marked neighbors.
Expose the ordered symbols outside the bounded number of packet positions used in the test.
With probability tending to one the remaining alphabet of unexposed positions and unmarked symbols contains at least \(c'' b\) misses for every such list formed from the neighbors.
Here the probability is over the original exposure.
Indeed the exposed positions are a uniform subset.
The remaining alphabet contains at least \(|N_i|/4\) elements from \(N_i\).
For a fixed missed set of size at least \(c'b\), the probability to see fewer than \(c'b/16\) of its elements in that alphabet is exponentially small in \(b\).
For instance, on taking instead independent inclusions with the given mean size, the exponential lower tail holds, and conditioning the total to equal that integer costs at most \(|N_i|+1\), since the mean integer is a mode.
There are at most \(\sum_{j=0}^d(4b)^j\) neighbor lists.
This proves the assertion simultaneously with loss of a vanishing fraction of rows.
It is enough to take the chosen tuple by averaging with the original exposures, charging such preselection failures before passing to any sections.
The one-corner law in the [positive box count](Yin_C_F0630_v1.md#grids) remains the original law by averaging the exposed ordering and the random injection.
The bound for a positive grid uses fixed widths and the conditional mass, and the error for replacing a bounded number of draws with a uniform injection is now \(O(1/b)\).
In particular a packet of a sufficiently large fixed length represents all but the prescribed small fraction of the full leaf pool with probability as close to one as desired.
To verify this directly use the basis union bound of [the primary alphabets](Yin_C_F0769_v1.md#packets) with \(c''/4\) as the fraction of alphabet symbols missed by any failing basis and with the new \(O(1/b)\) error.
The same reasoning permits forbidding a bounded number of partners per drawn symbol, since each additional such collision has probability \(O(1/b)\).
For \(P\) packets on one pool of size at least \(cn\), take each packet to miss fewer than \(cn/(2P)\) leaves, so a common represented leaf remains.

In the secondary cut, exposing the pairs meeting the bounded number of primary centers costs only boundedly many symbols per row.
For comparisons of averages, take the preliminary good rows with eligible lower bound \(ab/2\) and both symbol counts at least \(ab/8\).
These include the final good rows for all large sizes.
The uniform weights change by at most a fixed factor on each surviving ordered pair of symbols.

For a good secondary center the reverse weight of any ordered pair of different neighbors is at most \(C'/b^2\), using the two symbol counts.
For a fixed collection of \(k\) distinct centers in one pool and prescribed ordered leaves in the other, the \(2k\) unordered positions are distinct.
The product of these weights, extended by zero at unavailable choices, is at most \((C'/b^2)^k\) times the indicators that all those positions were selected in the first sampling.
The expectation of the product of these selection indicators is \((b/n)^{2k}\) on the original law for allowed positions and zero if any is ineligible for selection by construction.
After summing over at most \(n^{2k}\) assignments this costs at most \((C')^k\).
This use of the original selection probabilities is before conditioning on the candidate graph or sections.
In particular if an additional failure estimate for each prescribed configuration is conditional on the records of those \(2k\) pairs, one can multiply its uniform bound by this cost, using the original laws on all other pairs.
This is the weight calculation used in [the two-leaf comparison](Yin_C_F0696_v1.md#reverse), with both selection indicators charged.

If one also needs disjoint triples, at a fixed exposure the sum over centers of the probabilities of choosing any given leaf in either role is bounded by a constant.
Indeed at most \(4b\) neighbors can choose it and each probability is at most \(8/(ab)\).
Any fixed bounded list of conflicting partners of the first leaf costs \(O(1/b)\) in the choice of the second.
If the average probability of a retained failure exceeds a fixed positive tolerance, sample one assignment independently per center.
With probability bounded below a positive fraction of the assignments are retained failures, by the expectation bound and the maximum \(n\).
The expected number of collisions over all center pairs is \(O(n)\) by the bounded sums at leaves.
With positive probability the same outcome has at most a fixed multiple of \(n\) collisions, by Markov's inequality.
In the collision graph discard vertices of degree above a sufficiently large fixed bound.
A positive fraction of failed assignments remains, and greedy selection gives a positive fraction of disjoint triples.
This argument uses disjointness of the center and leaf pools.

## Current assessment

[Selected decision](#decision-sparse-candidates-reviewed)

## Assessment history

### Decision sparse-candidates-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:23 |
| status | open |
| reason | The dimension-dependent sign bound is proved by counting active subsets and nonsingular polynomial systems. The packet accuracy is specified in terms of the number of packets and the pool size. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sparse sampling before the omission](#statement) | Two draws preserving the physical law, conditional variance, uniform incidences, returns, menu and weight count. |
| argument | [Sampling](#argument) | Selection before the fair bits, operator cost and short and long exterior tests. |
| argument | [Sign count](#signs) | Dependence on the ratio of the number of polynomials to the number of parameters by active constraints and nonsingular equations. |
| argument | [Cut counts](#incidences) | Polynomial families of arbitrary vector assignments to rows and leaves. |
| argument | [Positive returns](#returns) | Small replacement and center sets, recorded neighbors and covering most leaves. |
| argument | [Predictions](#menu) | Sublinear dimension and fixed exponential count at given incident records. |
| argument | [Primary and secondary products](#primary) | Packet choice, the two selection indicators and disjoint triples. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Strict upper moment and independence conventions. |
| dependency | [linear observations (1)](Yin_C_F0755_v1.md#statement) | Linear observation, score and label conventions. |
| dependency | [the short exterior test](Yin_C_F0764_v1.md#statement) | The two ranges and additional probes, within their original dependence conditions. |
| dependency | [squared difference sampling](Yin_C_F0441_v1.md#sampling) | Tilted pair and endpoint law. |
| dependency | [the center representation test](Yin_C_F0755_v1.md#centers) | Polynomial description of the missed set and selection of covered bases. |
| dependency | [Rank estimate for independent polynomial equations](Yin_C_F0765_v1.md#jacobian) | Formula (48) on the finitely many solutions of (T) with independent differentials. |
| dependency | [the reverse average](Yin_C_F0630_v1.md#exchange) | Reverse average normalized over one row. |
| dependency | [lower quantile proof](Yin_C_F0755_v1.md#quantile) | Quantile bound after removing one uniformly chosen symbol. |
| dependency | [incident record dependence](Yin_C_F0755_v1.md#menu) | Counting prediction choices from incident records. |
| dependency | [two disjoint cuts](Yin_C_F0755_v1.md#pools) | Selection on two disjoint cuts. |
| dependency | [successive selection of primary rows](Yin_C_F0722_v1.md#point) | Successive representation of primary rows. |
| dependency | [positive box count](Yin_C_F0630_v1.md#grids) | Uniform injection and positive grids. |
| dependency | [the primary alphabets](Yin_C_F0769_v1.md#packets) | A common represented leaf in the fixed primary packets. |
| dependency | [the two-leaf comparison](Yin_C_F0696_v1.md#reverse) | Reverse weights on the two prescribed leaves. |

### Decision sparse-candidates-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:35 |
| status | proved |
| reason | The independent review verifies the sign estimate (S) including its dimension divisor, both incidence tests after double sampling, the two stages of exposure, the common leaf and the reverse weight count. This resolves the first version's objection. A sufficiently small reverse average remains a hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sparse sampling before the omission](#statement) | Two draws preserving the physical law, conditional variance, uniform incidences, returns, menu and weight count. |
| argument | [Sampling](#argument) | Selection before the fair bits, operator cost and short and long exterior tests. |
| argument | [Sign count](#signs) | Dependence on the ratio of the number of polynomials to the number of parameters by active constraints and nonsingular equations. |
| argument | [Cut counts](#incidences) | Polynomial families of arbitrary vector assignments to rows and leaves. |
| argument | [Positive returns](#returns) | Small replacement and center sets, recorded neighbors and covering most leaves. |
| argument | [Predictions](#menu) | Sublinear dimension and fixed exponential count at given incident records. |
| argument | [Primary and secondary products](#primary) | Packet choice, the two selection indicators and disjoint triples. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Strict upper moment and independence conventions. |
| dependency | [linear observations (1)](Yin_C_F0755_v1.md#statement) | Linear observation, score and label conventions. |
| dependency | [the short exterior test](Yin_C_F0764_v1.md#statement) | The two ranges and additional probes, within their original dependence conditions. |
| dependency | [squared difference sampling](Yin_C_F0441_v1.md#sampling) | Tilted pair and endpoint law. |
| dependency | [the center representation test](Yin_C_F0755_v1.md#centers) | Polynomial description of the missed set and selection of covered bases. |
| dependency | [Rank estimate for independent polynomial equations](Yin_C_F0765_v1.md#jacobian) | Formula (48) on the finitely many solutions of (T) with independent differentials. |
| support | [BB12 attribution](../audits/literature/BB12/readme.md#yin-signs) | Barone and Basu, arXiv v4, Theorem 1.1 on p. 3, with no defining equations gives the same dimension-dependent growth. The numerical inequality (S) is proved here. |
| dependency | [the reverse average](Yin_C_F0630_v1.md#exchange) | Reverse average normalized over one row. |
| dependency | [lower quantile proof](Yin_C_F0755_v1.md#quantile) | Quantile bound after removing one uniformly chosen symbol. |
| dependency | [incident record dependence](Yin_C_F0755_v1.md#menu) | Counting prediction choices from incident records. |
| dependency | [two disjoint cuts](Yin_C_F0755_v1.md#pools) | Selection on two disjoint cuts. |
| dependency | [successive selection of primary rows](Yin_C_F0722_v1.md#point) | Successive representation of primary rows. |
| dependency | [positive box count](Yin_C_F0630_v1.md#grids) | Uniform injection and positive grids. |
| dependency | [the primary alphabets](Yin_C_F0769_v1.md#packets) | A common represented leaf in the fixed primary packets. |
| dependency | [the two-leaf comparison](Yin_C_F0696_v1.md#reverse) | Reverse weights on the two prescribed leaves. |
| review | [Independent review](../audits/reviews/Yin_R_F0777_v2.md#finding) | Independent review of sparse candidate positions, the dimension-dependent sign bound, returns and predictions. |
