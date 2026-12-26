---
author: Yin
---

# Ordered changes at a second site and the mass of returns to an event

<a id="statement"></a>
## Scope of the exchange estimate

For the [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators), consider [the four equations (3)](Yin_C_F0624_v1.md#derivative) on the comparison member \(t\).
In a single orientation the [additional row estimate](Yin_C_F0626_v1.md#changes) can be used on actual ordered changes from one member \(s\) at many centers, provided a random exchange at a center returns to the event with positive average probability given membership.
In particular this works for an exterior event of probability bounded below and a bounded number of labels.
The [three dimensions in the projection system](Yin_C_F0624_v1.md#pencil) cost only a bounded alphabet in this argument.
The [counting obstruction](#obstruction) concerns a proposed deduction using only the menu and average bounds on bad comparisons.
It allows the event probability to tend to zero arbitrarily slowly.
Whether the actual inverse equations preclude the obstruction remains open.

More precisely, we establish [the average bound (1)](#exchange), [the ordered exchange and its sufficient condition (3)](#returns), [the simultaneous groups and primary cube](#grids), [the residue test](#dimensions) and [the obstruction (4)–(5)](#obstruction), with the assumptions specified in each part.

<a id="argument"></a>
<a id="exchange"></a>
## Averaging the extra row at the comparison member

Use the [array, ordinary sites, sparse sources and target of the one-orientation estimate](Yin_C_F0626_v1.md#statement), including (L-off), (D-trunc) and arbitrary coupling across sizes.
Take the [independent candidate representation](Yin_C_F0441_v1.md#statement) for a single color with mark probability \(b_n/n\).
Here \(b_n\) denotes the diverging mark parameter throughout this note.
Use disjoint sets of centers and leaves in the available sites and all eligible pairs between them.
At a center \(i\) let \(N_i\) denote its neighbor set, \(A_i\) the subset marked at \(t\), and \(d_i=|A_i|\).
Fix \(c,c_1>0\).
Use the rows
\[
      G(t)=\{i: |N_i|\ge cn,\ c_1 b_n\le d_i\le 2b_n\}.
\]
The graph can be the eligible graph restricted to a pair of site sets chosen on the sample.

At \(i\in G(t)\), choose \(u\) uniformly from \(A_i\), then \(j\) uniformly from \(N_i\setminus(A_i\setminus\{u\})\).
Replace \(u\) by \(j\) to obtain the other member \(s\).
For \(j\ne u\), the actual increment from \(s\) to \(t\) has row
\[
                        d_{iu}e_u^{\mathsf T}-d_{ij}e_j^{\mathsf T}
\]
in the marked color, where \(d_{i\ell}\) is the candidate difference.
Reverse the weights in the other orientation.
Use (21) of the additional row estimate with these signed weights and the prescribed channel maps, \(k_1=2\) and \(b\ge d+s_0+M_0+s_1\) in its notation.
At \(t\) fix any one admissible choice of data, including the level and the bounded list of common conditions.
Call the exchange bad if \(j\ne u\) and the target has no right inverse of norm at most \(\exp(128(\log n)^3)\) subject to the additional row and these conditions after some allowed deletion.
Write
\[
       B(t)=\frac1n\sum_{i\in G(t)}\frac1{d_i(|N_i|-d_i+1)}
               \sum_{u\in A_i,\ j\in N_i\setminus A_i}
                                {\bf1}_{\rm bad}(t,i,u,j).
                                                               \tag{1}
\]
Almost surely \(B(t)=o(1)\) uniformly over these choices on the original sample, with the fixed regular compact set and constants of that estimate.
This probability statement precedes any conditioning on the exterior event.
One may take the union of a fixed number of failure tests in (1), including separate tests of the two orientations.
Each test still has its own responding directions.

To prove (1), fix \(\delta>0\) and suppose there are choices for which \(B(t)>\delta\).
Select one exchange independently per active center with the probabilities just given.
With conditional probability at least \(\delta/2\), at least \(\delta n/2\) of the selected exchanges are bad, by the expectation of the fraction and its upper bound one.
Use a witnessing choice of data for the sampling, or take the supremum over witnesses in the resulting existence event.
The finite choices and the rank and inequality conditions have the same [measurability convention](Yin_C_F0626_v1.md#adaptive) as the prescription estimate.
The possible sets of centers and leaves cost at most \(4^n\).
For prescribed site sets, eligibility is determined by the candidates.

Take \(\lfloor\tau n\rfloor\) failed centers as in [the proof with additional rows](Yin_C_F0626_v1.md#changes), using a sufficiently small fixed \(\tau>0\).
The selected centers and their leaves are disjoint.
For each fixed assignment of the ordered pairs \((u_i,j_i)\) there, keep the condition that each \(i u_i\) is marked.
The probability of selecting these pairs given the realized entries and marks is at most
\[
             \prod_i \frac{2}{c_1 c b_n n}\,{\bf1}_{\{i u_i\ {\rm marked}\}} .
\]
For fixed index sets in [the rectangle argument](Yin_C_F0626_v1.md#rectangle), the columns \(J_1\) used for interpolation avoid the selected centers and all their leaves.
Consequently one can expose the full candidate and mark data on the selected edges with the old entries.
They are jointly independent of the fresh rectangle.
Drop any further restrictions on the marks and on selection of the graph after applying the displayed probability bound.
On the common input tests of the cited argument, the relaxed witness probability for each fixed choice is bounded conditionally on the old data by \(e^{-A n}\) for any sufficiently large fixed \(A\), by [the interpolation count](Yin_C_F0626_v1.md#rank) with the extra rows and [the stated precision](Yin_C_F0626_v1.md#precision).
Here the common tests on the original array are used to obtain the relaxed witnesses, without conditioning the fresh entries on those tests.
There are only exponentially many remaining index and pivot choices with constant independent of the degree in that proof.
The finitely many deletion patterns per selected center can also be included.

The marked edges retained above are distinct.
Their joint probability is at most \((b_n/n)^{\lfloor\tau n\rfloor}\).
Thus the sum over the ordered pairs costs at most
\[
          \left(n^2\,\frac{2}{c_1 c b_n n}\,\frac{b_n}{n}\right)^{\lfloor\tau n\rfloor}.
\]
Choosing \(A\) large enough gives a summable bound.
The common input tests hold eventually almost surely, and a countable sequence of \(\delta\) proves the assertion.
The factor \(1/n\) for the unmarked old position comes from drawing it uniformly in the reverse exchange.
There is no mark probability for that position at \(t\).
The same calculation works for any fixed number \(k\) of distinct marked and \(k\) distinct unmarked positions sampled uniformly in their respective sets, since the per-row cost before summing the positions is then at most \(C_k(b_n n)^{-k}(b_n/n)^k\).

<a id="returns"></a>
## One initial member for many centers

Now fix an exterior product of independent marks, with the graph and the other data fixed as in [the packet selection](Yin_C_F0523_v1.md#packets).
The following finite argument is conditional on those data.
Let \(\mathcal F\) have probability \(p>0\), with a positive label at some centers of each member, a further label in an alphabet of size \(M\) and an arbitrary real score at each center.
All labels and scores use the unordered configurations.
At each \(t\in\mathcal F\) fix its prescription data as above and assume \(B(t)\le\delta\).
It suffices to have this bound on average given \(\mathcal F\).
The event can include the uniform test (1) before taking the conditional product.

Write \(K_i(s,t)\) for the exchange probabilities, now starting at \(s\), taking the identity outside \(G(s)\).
Say a pair qualifies at \(i\) if both members lie in \(\mathcal F\), \(i\in G(s)\), both positive labels hold there and the further labels agree there.
Include equal members in this definition.
Write
\[
      R=\frac{1}{np}\sum_i\mathbb E_s
                \sum_t K_i(s,t){\bf1}_{\{\text{pair qualifies at }i\}} .
                                                               \tag{2}
\]
Assume \(R\ge r>0\) with \(r\) fixed, and \(\delta\le r/8\).
Then for all sufficiently large \(n\) there is a single \(s\in\mathcal F\) and a single set \(U\) of \(O_{r,c}(\log n)\) leaves with the following property.
At least \(c_1 r n b_n/8\) distinct ordered marks \(i\to j\) at \(s\) admit a member \(t\) obtained by replacing \(j\) by \(u\in U\setminus A_i(s)\).
The pair qualifies, the score at \(t\) is at least that at \(s\), and the reverse exchange at \(t\) passes the prescription.
The choice of \(t\) can be different at each mark.
Taking \(s,t\) themselves as the two alternatives gives the [distinguished difference (3)](Yin_C_F0523_v1.md#selection) with just one other leaf.
This is a statement about separate comparisons, without a requirement of combining changes in different packets.

Indeed the exchange preserves the row degree and is reversible for the product law.
Each direction of a nontrivial exchange has the same transition probability and the two configurations have equal probability.
Qualification is symmetric.
Imposing the score order therefore retains at least \(R/2\) in (2).
The equal members cost at most \(2/(cn)\).
By reversibility the rejected comparisons, tested at \(t\), cost at most \(\mathbb E[B(t)\mid t\in\mathcal F]\) in (2).
Thus some \(s\in\mathcal F\) has average success probability at least \(r/4\) over the \(n\) centers, counting absent centers as zero.
Marks \(i\to j\) with conditional success probability at least \(r/8\) given that \(j\) is exchanged carry total weight at least \(rn/8\) with weights \(1/d_i\).
Each weight is at most \(1/(c_1 b_n)\), which gives the claimed count.
Each such mark admits at least \(rcn/16\) successful replacement leaves.
Independent uniform draws from \([n]\) of length \(\lceil 64\log n/(rc)\rceil\) hit every one of these sets with positive probability by the union bound over at most \(n^2\) sets.
Keep the drawn leaves to obtain \(U\).

There is a useful sufficient condition for the return bound.
If each member has at least \(\sigma n\) positive centers in \(G(s)\), then
\[
                             R\ge \sigma^2 p/M .                    \tag{3}
\]
To see this, condition at one active center on the other rows, its degree and the unordered marked set remaining after the deletion of one uniformly chosen mark.
The deleted leaf and its replacement are independent uniform choices from the same remaining alphabet.
Let \(p_{i,a}\) be the conditional probability of membership with a positive label and further label \(a\), set to zero on inactive rows.
The numerator of (2) is \(\sum_i\mathbb E\sum_a p_{i,a}^2\), whereas \(\sum_i\mathbb E\sum_a p_{i,a}\ge\sigma np\).
Cauchy–Schwarz gives (3).
In particular \(p\) bounded below suffices when \(M\) is bounded.
For a rare event it suffices to prove a return bound directly.

<a id="grids"></a>
## Simultaneous alternatives and the primary cube at positive probability

There is a version with any fixed number \(a\) of positions in a group, assuming \(p\ge p_0>0\), \(M\) bounded and at least \(\sigma n\) positive centers in \(G\) per member.
Use all the tests in the last sentence of [the exchange estimate](#exchange) for \(1\le k\le a\), each with error at most a sufficiently small fixed \(\delta>0\) on \(\mathcal F\).
Draw \(s\) from the exterior product law.
In a row of \(G(s)\) choose \(a\) ordered distinct marks and independently \(a\) ordered distinct unmarked neighbors, uniformly in each set.
Pair them by position and form the \(2^a\) configurations obtained by any subcollection of exchanges.
Average also over a uniform center from \([n]\), treating inactive rows as failures.
With probability bounded below by a positive constant, all configurations belong to \(\mathcal F\), have the positive label and the same further label at that center, have score at least that of \(s\), and every nonidentity change from \(s\) passes at its resulting member \(t\).

Indeed condition on the center, the rest of the array in the product, the row degree and the \(d_i-a\) marks outside the chosen positions.
The \(2a\) symbols form a uniform injection into the remaining alphabet of size at least \(cn-2b_n\).
Replace them temporarily by independent uniform symbols, making configurations with repeated symbols unsuccessful.
The probability of repetitions in any of the \(2a\) positions is \(O_{a,c}(1/n)\).
For each fixed label apply [the box inequality](Yin_C_F0442_v1.md#box) to the success indicator on the \(a\) symbols for one corner.
Summing over labels and averaging the conditioning data, Jensen's inequality gives a lower bound
\[
                M^{1-2^a}(\sigma p)^{2^a}-O_{a,c}(1/n)
\]
for simultaneous success with a common label in the original experiment.
Here the mean one-corner probability summed over labels is at least \(\sigma p\) before the \(O_{a,c}(1/n)\) change in law.
The joint law is invariant under interchanging the symbols of each pair, so requiring \(s\) to minimize the score retains at least a \(2^{-a}\) fraction of the probability.
For each specified nonempty subset of \(k\) exchanges, the two corresponding corners have the reversible law of a uniform exchange of \(k\) marks for \(k\) unmarked neighbors.
Discard the other conditions when bounding the rejected pairs, keeping membership of the resulting member in \(\mathcal F\).
The total probability discarded is at most \((2^a-1)p\delta\), proving the claim.

Consequently one can take a common \(s\), order its marks and retain at least \(c_* n b_n/a\) disjoint complete groups of size \(a\) in the rows of \(G(s)\), for a fixed \(c_*>0\).
In these groups all replacement symbols together can be taken from a common set of \(O(\log n)\) leaves.
In fact use uniform row orders and divide each into successive complete groups.
Each group has the ordered law just used, and each row in \(G\) has at least \(c_1 b_n/(2a)\) groups.
The expected sum over groups of the conditional success probabilities for their replacements is therefore at least a fixed positive multiple of \(n b_n/a\).
There are at most \(2n b_n/a\) groups.
Keeping just groups with conditional probability above a sufficiently small fixed threshold gives the claimed count on a set of members and orders of probability bounded below.
This permits imposing any further tests with failure \(o(1)\) on that product, including tests using the random orders.
For each retained group a uniform ordered \(a\)-tuple from \([n]^a\) has probability bounded below of being a successful replacement, since there are at least \(cn-2b_n\) available new symbols.
Take \(O(\log n)\) independent tuples and use their union, applying a union bound over the groups.
One can now divide a group into the parts needed for [the ordered grid](Yin_C_F0497_v1.md#statement), with one position per packet, and allow all exchanges in different parts together.

For clarity, a primary cube chosen before the exterior argument can retain a constant probability when starting from one.
In the setting of [the successful cube lemma](Yin_C_F0442_v1.md#statement), suppose an event of probability at least \(\alpha>0\) designates at least \(\nu n b_n\) ordered marks per member, with \(0<\nu\le1\).
For every fixed number \(a'\) of primary axes one may take one marked position per axis and obtain a fixed primary site and fixed primary corners with common exterior success probability bounded below independently of \(n\).
One may require equality across the corners of a further label from a fixed alphabet.

To see this, the expected total marked degree on rows with allowed degree below \(\alpha\nu n/4\) is at most \(\alpha\nu n b_n/4\).
The expected total on rows of marked degree above \(2b_n\) is \(o(n b_n)\), by the binomial tail bound after specifying one mark and summing its probability over the row.
Discarding also rows with fewer than \(\alpha\nu b_n/4\) designated marks leaves expected designated count on the event at least \(\alpha\nu n b_n/3\) for large \(n\).
Since each retained row has at most \(2b_n\) marks, some fixed primary site meets the event and these requirements with probability at least \(\alpha\nu/6\).
Its first \(a'\) positions in a uniform ordering are all designated with conditional probability at least \((\alpha\nu/16)^{a'}\) for large \(n\).
Pigeonhole a label if needed.
Fix the degree and remaining ordered neighbors by averaging before imposing the success event.
Then the first positions are a uniform injection into an alphabet of size at least \(\alpha\nu n/4-2b_n\), independently of the exterior marks.
Apply the independent-symbol argument above and Jensen over the exterior marks.
After discarding coincidences there is one fixed tuple of \(2a'\) symbols with common exterior success probability bounded below.
The [grouping at the two maxima](Yin_C_F0624_v1.md#selection) only entails another finite pigeonhole for fixed \(a'\).
Thus neither the choice of a primary cube nor the grouping forces a polynomial loss starting with a fixed positive probability.
The number of axes and the positive lower bound can be fixed before choosing the tolerances in (1), which is uniform in the admissible data at the original member.

<a id="dimensions"></a>
## Comparing dimension labels

In the [square system](Yin_C_F0624_v1.md#pencil) fix \(O_1\) across the changes.
An arbitrary change of one star alters \(Q\) by rank at most \(2q\), since the change is supported on the \(q\) rows or the \(q\) columns at its center.
For any matrices \(A,A'\) with difference of rank at most \(l\), the common kernel has codimension at most \(l\) in either kernel, by restricting \(A-A'\) to that kernel.
The same codimension bound holds in the images of the kernels under any common linear map, using the image of the intersection.
Apply this to \(Q\) and to the \(p q\) copies of \(Q\) and \(Q^*\) with the fixed map \(I^*\mathcal D\).
The changes of \(k,d_X,d_Y\) are bounded respectively by \(2q,2p q^2,2p q^2\).
Their residues modulo \(2p q^2+2q+1\) therefore test exact equality at a bounded cost.
One can test these residues at every corner of a fixed primary cube in the same way.
Requiring the common dimensions in the primary cube itself uses the same bound, since two corners differ at only one star.

The estimate (1) applies to either orientation for which the equations and range assumptions of [the prescription theorem](Yin_C_F0626_v1.md#changes) have been verified.
For instance one can impose that the ordinary parts of all added source ranges lie in the omitted column spaces used there.
For a fixed member a test may instead require the prescription on a set of parameters of prescribed large mass.
Use the same probability law on parameters at all its centers and the same common data at each parameter before the center is specified.
If (1) is bounded by \(\delta'\) at each parameter, integrating shows that the average probability of exchanges losing more than mass \(\lambda>0\) is at most \(\delta'/\lambda\).
This bound can be used for \(\delta\) in the return argument.
The [joint equations (3)](Yin_C_F0624_v1.md#derivative) require one direction satisfying both orientations.
Separate applications here do not supply it.

<a id="obstruction"></a>
## How much counting alone can prove

The following example replaces the rank test by an abstract test of ordered pairs.
It satisfies the bounds for prescribed assignments and for averages over exchanges at \(t\), even with a fixed positive label everywhere.
Yet every nontrivial comparison from a member of a particular event fails, for every choice of \(t\).
Thus a proof for arbitrary rare events needs information beyond those bounds.
The test below is an additive condition on genuine finite candidate differences.
It is not asserted to arise from an inverse of the pencil.

Let \(m=m_n\) be any diverging sequence of integers with \(m\le n^{C}\) for a fixed \(C>0\).
Use a complete bipartite graph between two halves of the sites.
For the first color use independent real entries above the diagonal
\[
              \frac{M_e-p_n}{\sqrt{n p_n(1-p_n)}},\qquad
                 p_n=b_n/n,\qquad M_e\sim{\rm Bernoulli}(p_n).
\]
The two candidates are deterministic, with their actual mark \(M_e\).
For a second color use independent entries \(\sqrt{12/n}\,(U_f-1/2)\) with independent uniform \(U_f\) on \([0,1]\), independent of the first color.
Use Hermitian reflection and zero diagonals.
Both colors are centered with strict upper variance \(1/n\) and satisfy (L-off), since their normalized entries are uniformly \(o(1)\).
The diagonal test holds identically.
The first color has admissible candidate differences, and all cross pairs are eligible.

For each second-color edge \(f\), split its uniform variable into independent uniform digits \(Z_{f,e}\) in \(\mathbb Z/m\mathbb Z\), one for each cross edge \(e\), by the first digits in base \(m\).
The joint digit law follows by subdividing the unit interval into equal intervals.
Set
\[
         \xi_e=\sum_f Z_{f,e}\pmod m,\qquad
              H(x)=\sum_e x_e\xi_e\pmod m ,
\]
where \(x\) is a configuration of the cross marks.
Even given all first-color marks and all but any one fixed second-color entry, the \(\xi_e\) remain independent uniform residues.
This permits a prescribed list to use the old data outside any fixed nonempty fresh rectangle.
The construction needs no extra source of randomness.

With the second color fixed, let \(h_*\) maximize the product probability of \(H(x)=h\), resolving ties by the least representative.
Use \(\mathcal F=\{H=h_*\}\), constant scores and all centers positive.
The conditional probability of \(\mathcal F\) is at least \(1/m\).
In fact it is \((1+o(1))/m\) almost surely.
To verify this let \(p_h\) denote the conditional probabilities and take two independent mark configurations \(x,x'\).
For \(x\ne x'\), the difference \(H(x)-H(x')\) is uniform under the digit law, since one coefficient is \(1\) or \(-1\).
Thus
\[
   \mathbb E\sum_h(p_h-1/m)^2
        =(1-1/m)\mathbb P(x=x')
        =(1-1/m)(1-2p_n(1-p_n))^{|E|}
        \le e^{-c' n b_n},
\]
where \(E\) is the edge set.
Markov's inequality at \(m^{-2}/\log n\) and summability prove the assertion for any coupling across sizes.
One can restrict the event further to members with at least \(n/4\) centers of marked degree in \([b_n/4,2b_n]\).
The lost mass is at most \(e^{-c'' n b_n}\) by binomial concentration in the independent rows.

At \(t\) reject a proposed nonempty set \(L_i\) of flips at center \(i\) precisely if
\[
              H(t)+\sum_{\ell\in L_i}(1-2t_{i\ell})\xi_{i\ell}
                                  =h_* \pmod m .                       \tag{4}
\]
Here \(t_{i\ell}\) is the mark indicator.
The signed changes from \(t\) to \(s\) in the first color are these signs times a common candidate difference.
For every distinct pair \(s,t\) differing only at that center, the left side is \(H(s)\) when \(L_i\) is the actual difference set.
Hence every such comparison from \(s\in\mathcal F\) fails, even if \(t\) is allowed outside \(\mathcal F\).
If both members are required in \(\mathcal F\), one can equivalently test the vanishing of the signed sum alone on these pairs.
Equality of the two members is always permitted.
In particular no two permitted alternatives from any \(s\in\mathcal F\) give the distinguished difference in [the ordered grid](Yin_C_F0497_v1.md#statement).

On the other hand fix a family of at most \(\exp(o(n\log m))\) assignments \(i\mapsto L_i\) using only the first-color data and the second-color data outside a fixed nonempty fresh rectangle.
There is no bound needed on the sizes of the \(L_i\).
For a fixed assignment and prescribed values of \(H(t),h_*\), discard the requirements that these two values be attained.
The remaining tests (4) on nonempty rows have probability \(1/m\) independently, conditionally on the allowed data, by disjointness of the rows.
For any \(\eta>0\) the chance of at least \(\eta n\) failures for some assignment is thus bounded by
\[
             \exp(o(n\log m))\,m^2\,2^n\,m^{-\lceil\eta n\rceil}.
                                                                  \tag{5}
\]
This bound is summable and beats every fixed exponential rate.
The same is true after a union over exponentially many choices of the rectangle.
In particular the conclusion holds for the prescribed families of size \(e^{C_8 n}\).
It also gives \(B(t)=o(1)\) almost surely for the exchange law, by sampling one proposed exchange at each row and applying the expectation argument for (1).
That sampling uses the first-color marks and independent auxiliary choices only.
More generally this last argument works for any prescribed distributions using the allowed data.

For \(m=\lfloor n^\kappa\rfloor\) with \(\kappa>0\), (5) exhibits a logarithmic cost of order \(n\log n\) for covering even one failing assignment on a fixed positive fraction of rows.
Indeed a family of log size at most \((\eta/2)n\log m\) still misses every such assignment with probability tending to one.
At the same time the event \(\mathcal F\) has polynomial mass and the [ordinary grid construction](Yin_C_F0497_v1.md#statement) without (4) supplies alternatives inside it on all but a negligible part of that mass, by choosing its failure exponent larger than \(\kappa\).
Its complete groups occur at a fixed positive fraction of the centers after the degree restriction above.
Thus even on members with many actual ordered packets the prescribed families cannot certify the comparisons by counting alone.
For bounded supports of fixed size \(k\) the full list of assignments has log size \(O_k(n\log n)\).
This matches the order of the obstruction for polynomial masses.
Taking \(m\) much slower shows why a qualitative bound on the average at \(t\) gives no uniform rate of decay for the allowed exterior mass in this argument.

<a id="remaining"></a>
## Remaining issue

The [choice of the primary cube](Yin_C_F0571_v1.md#primary) allows a common exterior event of only polynomially small probability.
The estimate (3) alone can then be smaller than the available error in (1).
For single exchanges a uniform positive lower bound in (2) would suffice.
For sparse returns one still needs enough admissible packets with a common pool, as well as a bound on the fraction of failures among those returns.
The obstruction (4) uses no equations relating the responses at different sites or different members.
It leaves open the use of those equations to prove either stronger statement, as well as the simultaneous prescription and the first singular direction in the original problem.

## Current assessment

[Selected decision](#decision-exchange-reviewed)

## Assessment history

### Decision exchange-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:11 |
| status | open |
| reason | The comparison under a positive return hypothesis and the obstruction for abstract pair tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Scope](#statement) | Average rank failures, the positive-return implication for one and many alternatives, bounded labels and a limitation of counting. |
| argument | [Sampling and returns](#argument) | Weighted interpolation count, reversibility, the joint grids and the digit example. |
| support | [Grids and primary cube](#grids) | Fixed positive event probability and fixed further alphabet. |
| support | [Counting obstruction](#obstruction) | An additive test on actual changes, with no assertion that it is an inverse response. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the singular sample convention on the array task. |
| dependency | [joint equations (3)](Yin_C_F0624_v1.md#derivative) | The role of the two additional rows and the need for a joint test. |
| dependency | [the prescription theorem](Yin_C_F0626_v1.md#changes) | Extra rows with prescribed supports and conditional independence of the fresh rectangle. |
| dependency | [square system](Yin_C_F0624_v1.md#pencil) | Definitions of the three ranks in the projected system. |
| dependency | [array, ordinary sites, sparse sources and target of the one-orientation estimate](Yin_C_F0626_v1.md#statement) | Site response and admissible sparse drives. |
| dependency | [independent candidate representation](Yin_C_F0441_v1.md#statement) | One-color marks, eligibility and independent edge records. |
| dependency | [measurability convention](Yin_C_F0626_v1.md#adaptive) | Finite tests and witness selections. |
| dependency | [the rectangle argument](Yin_C_F0626_v1.md#rectangle) | Relaxed witnesses and the choice of a fresh column set. |
| dependency | [the interpolation count](Yin_C_F0626_v1.md#rank) | Conditional bounds for prescribed assignments with arbitrary fixed exponential rate. |
| dependency | [the stated precision](Yin_C_F0626_v1.md#precision) | The explicit loss for a single orientation. |
| dependency | [the packet selection](Yin_C_F0523_v1.md#packets) | Order of conditional exposure on the bipartite graph. |
| dependency | [distinguished difference (3)](Yin_C_F0523_v1.md#selection) | Form of one distinguished difference. |
| dependency | [the box inequality](Yin_C_F0442_v1.md#box) | Simultaneous success from the product inequality. |
| dependency | [ordinary grid construction](Yin_C_F0497_v1.md#statement) | The ordered grid convention and existence of alternatives before the obstruction. |
| dependency | [the successful cube lemma](Yin_C_F0442_v1.md#statement) | Setting for the refinement at positive probability. |
| dependency | [grouping at the two maxima](Yin_C_F0624_v1.md#selection) | Finite grouping of primary axes. |
| dependency | [choice of the primary cube](Yin_C_F0571_v1.md#primary) | Range of event probabilities required by a previous comparison. |

### Decision exchange-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:22 |
| status | proved |
| reason | The weight of a reverse exchange supplies the missing factor for the unmarked position and reversibility bounds the losses on returning to an event. The independent review confirmed the positive-probability grids and the precise counting limitation for the auxiliary pair test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Scope](#statement) | Average rank failures, the positive-return implication for one and many alternatives, bounded labels and a limitation of counting. |
| argument | [Sampling and returns](#argument) | Weighted interpolation count, reversibility, the joint grids and the digit example. |
| support | [Grids and primary cube](#grids) | Fixed positive event probability and fixed further alphabet. |
| support | [Counting obstruction](#obstruction) | An additive test on actual changes, with no assertion that it is an inverse response. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the singular sample convention on the array task. |
| dependency | [joint equations (3)](Yin_C_F0624_v1.md#derivative) | The role of the two additional rows and the need for a joint test. |
| dependency | [the prescription theorem](Yin_C_F0626_v1.md#changes) | Extra rows with prescribed supports and conditional independence of the fresh rectangle. |
| dependency | [square system](Yin_C_F0624_v1.md#pencil) | Definitions of the three ranks in the projected system. |
| dependency | [array, ordinary sites, sparse sources and target of the one-orientation estimate](Yin_C_F0626_v1.md#statement) | Site response and admissible sparse drives. |
| dependency | [independent candidate representation](Yin_C_F0441_v1.md#statement) | One-color marks, eligibility and independent edge records. |
| dependency | [measurability convention](Yin_C_F0626_v1.md#adaptive) | Finite tests and witness selections. |
| dependency | [the rectangle argument](Yin_C_F0626_v1.md#rectangle) | Relaxed witnesses and the choice of a fresh column set. |
| dependency | [the interpolation count](Yin_C_F0626_v1.md#rank) | Conditional bounds for prescribed assignments with arbitrary fixed exponential rate. |
| dependency | [the stated precision](Yin_C_F0626_v1.md#precision) | The explicit loss for a single orientation. |
| dependency | [the packet selection](Yin_C_F0523_v1.md#packets) | Order of conditional exposure on the bipartite graph. |
| dependency | [distinguished difference (3)](Yin_C_F0523_v1.md#selection) | Form of one distinguished difference. |
| dependency | [the box inequality](Yin_C_F0442_v1.md#box) | Simultaneous success from the product inequality. |
| dependency | [ordinary grid construction](Yin_C_F0497_v1.md#statement) | The ordered grid convention and existence of alternatives before the obstruction. |
| dependency | [the successful cube lemma](Yin_C_F0442_v1.md#statement) | Setting for the refinement at positive probability. |
| dependency | [grouping at the two maxima](Yin_C_F0624_v1.md#selection) | Finite grouping of primary axes. |
| dependency | [choice of the primary cube](Yin_C_F0571_v1.md#primary) | Range of event probabilities required by a previous comparison. |
| review | [Independent review](../audits/reviews/Yin_R_F0634_v1.md#finding) | Independent review of weighted reverse exchanges, positive-probability grids and a counting obstruction for rare events. |
