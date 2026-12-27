---
author: Yin
---

# Grouped changes and responses with pair-dependent phases

<a id="statement"></a>
## Prescribing a pair of matrices at a secondary center

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the paired comparison with noise on every layer](Yin_C_F0758_v1.md#statement), including the two ordinary sets, regular levels, zero physical diagonal, arbitrary fixed phases per pair and size and original singular samples.
Fix a letter \(j\) for the actual exchanges and use [the deterministic site phases and thresholds](Yin_C_F0756_v1.md#statement) for all letters.
Use the [ordinary preparations](Yin_C_F0758_v1.md#regular) and [the reference identifications](Yin_C_F0759_v1.md#statement) on the paired channels.
Write \(d\) for the order of the single physical pencil \(Q^*,M_z,Q^*\) and \(h=(\log n)^3\).
Use \(A_v,B_v=\sigma_v A_v^{\mathsf T}\) on the two orientations and the fixed reference \(o\in D_{\rm reg}\).
In this proof the following equation numbers refer to the indicated fixed constructions.

* Use (2)–(4) of the deterministic fit and its [edge error test](Yin_C_F0756_v1.md#matching).
* Use [the observation (9)](Yin_C_F0758_v1.md#transport), [the path maps (16)–(19)](Yin_C_F0758_v1.md#paths) and the [site and sparse bounds (22)](Yin_C_F0758_v1.md#full).
* Use [the idempotents and reference changes (23)–(26)](Yin_C_F0759_v1.md#frames) for the terminal products, with a fixed finite generating list at \(o\).

A development agent for Yin obtained the following argument on 2026-12-27.
We claim the [selection of grouped primary positions](#packets) with a common leaf profile represented on every changed group, and [the response (31)](#response) for these drives at one prescribed regular level, including the averaged reverse test in probability.
The measurement uses the full solution and actual pair records.
The representation condition suffices without a numerical lower bound on the smallest nonzero singular value of the leaf profiles.
A supported change may depend on the sample subject to the indicated projection and record requirements.
For the reverse average the common rows and solutions on the member being tested precede the choice of secondary row and exchange.
This result is an input to a derivative calculation and makes no spectral assertion.

<a id="argument"></a>
<a id="roots"></a>
## A fixed set of roots

Write \(O_0=T_0^c\) for the first ordinary set, \(O=T^c\subset O_0\) for the second and \(O_1=O\setminus A\) off the second reserve.
In (9) allow one of the prescribed incident-record prediction lists, or zero.
Fix a small \(0<\epsilon_1<\eta_0\) in (9).
Use the prescribed column widths and fixed bounds on the number, lengths and coefficients of the words, allowing all the bounded actions below.
Fix the deterministic reference \(o\in D_{\rm reg}\) used in (23) before restricting the other possible roots.
We do not need \(o\) itself to be among those remaining roots.
Apply the [deterministic profile estimate](Yin_C_F0757_v1.md#profiles) separately to the profile functions needed in replacing a root \(r\) in (22).
Take the fixed list of monomials of bounded degree in the \(h_j(r)\) and their inverses occurring in (24), (26) and their products below, including multiplication by any one \(h_j(r)\) or its inverse.
One can take, for instance, degree ten for this use.
Use a failure allowance \(3\epsilon_1 n\), including integer rounding, and denote the resulting regular set inside \(D_{\rm reg}\) by \(D_1\).
It misses at most \(C_g\epsilon_1 n+o(n)\) sites.
It is determined without any marks and independently of the level.
We will take (9) with fewer than \(\epsilon_1 n\) missing sites.
Whenever the left side in (22) before absolute values is given by these profile functions in \(r\), the estimate holds on **all** of \(D_1\).
Indeed its initial failures among all \(n\) sites number at most \(\epsilon_1 n+o(n)\).
The coefficient multiplying any profile function in this inference is unrestricted.
In the alternative test we will first replace \(p_r=q_{ir,v}\) by a profile at an absolute cost obtained from (17).
The regularity of \(D_1\) is only needed for roots and for the alternative centers.
The sites \(l\) in (22) range over all of \(O\), independently of \(D_1\).

<a id="packets"></a>
## Choosing the primary changes

Take the two cuts in [the pool construction](Yin_C_F0755_v1.md#pools) on the available sites.
Choose \(\epsilon_1\) small enough that \(D_1\) has at least half the sites, take \(\alpha\) small compared to \(\epsilon_1\) and fix both small pools inside \(D_1\) before the availability exclusions.
Use as few further losses as needed to leave more than \((1-\epsilon_1)n\) represented primary sites and later as many secondary leaves.
The large pool used for primary centers and secondary leaves need not be contained in \(D_1\).
We describe how to make every grouped primary axis see one and the same value of the profile at its leaves.

Fix a mark \(j\) and a finite list of terminal words at the reference.
For a chosen primary center \(h_0\) and leaf \(l\), the expressions needed on the two orientations are
\[
        \left(T^+_{rl},\,\frac{h_j(l)}{h_j(h_0)} T^-_{rl}\right),
            \qquad T_{rl}=L_r^{-1}\widetilde T\,\Phi(L_l)^{-1}.       \tag{27}
\]
The entries in (27) are linear in the row
\(m_l=(h_1(l),\ldots,h_g(l),1)\).
Indeed \(\Phi(L_l)^{-1}\) acts only on the first orientation and its entries are linear in the \(h_k(l)\).
Representability of \(m_\lambda\) on a set of indices consequently suffices simultaneously for all these expressions, independent of \(r,\widetilde T,h_0\).

For the actual marks use the [two-candidate construction](Yin_C_F0441_v1.md#sampling) at the marked letter, in both possible orders of each pair.
Keep the lower magnitude \(1/(3n)\), upper bound \(2n^2\), the edge tests of the two preparations and (4) for that letter on both candidates, with common mark probability \(b_n/n,\ b_n\to\infty,\ b_n\le\log n\).
The eligibility, cut and degree requirements can be imposed on the original members as in the two-cut argument.
The bounded number of extra omissions of selected rows from the other pool can be resolved as there.
All changes are within the available sites of \(O_1\), disjoint from the two reserves.
For example \(q_{l h_0,j}\) equals \(\sigma_j d_{h_0l}/\overline{d_{h_0l}}\) on every nonzero candidate change at center \(h_0\).
The representation below concerns a fixed positive lower probability for the event before the primary cube, imposing the preliminary tests before that section.

The primary alphabet for each Boolean position will be an ordered packet of \(b_0\) distinct neighbors, with all positions in a row disjoint.
One exchange replaces the entire packet by another packet.
This keeps the degree and changes only the star.
We require that every packet used in the two words at every selected row have a basis from its \(m_l\)'s representing all but \(\epsilon_2 n\) of the \(m_\lambda\)'s in the primary leaf pool with coefficient moduli at most one.
Take \(\epsilon_2\) small enough compared with the pool fraction divided by twice the total number of Boolean positions in all the primary rows before grouping.
The common \(\lambda\) in that pool will thus belong to \(D_1\).

Here are the order and cost of these requirements.
Choose first the number of grouped axes and the number \(h_2\) of primary rows, then the fixed number of Boolean positions needed for [the maximum grouping](Yin_C_F0720_v1.md#corner).
The rank and polynomial degrees in that argument use just the number of stars and pairing degree, independently of packet lengths.
For all but a prescribed small fraction of primary rows, every independent sublist of \(m_l\)'s whose coefficient bounds miss \(\epsilon_2 n\) leaves of the pool has a fixed positive multiple of \(n\) eligible neighbors among its misses.
This follows from the [packing and cut argument](Yin_C_F0755_v1.md#centers) with the two sets interchanged and with \(\epsilon_2\) replacing \(\zeta\).
Include this requirement in the good primary rows.
It costs an arbitrarily small prescribed fraction by taking \(\lambda\) in the cut bound there sufficiently small.
Here this last \(\lambda\) denotes the cut tolerance only.

Having fixed a row by the positive section, expose its degree and the remaining ordered marks except for its packet positions by averaging before imposing the event.
Every required alphabet still contains all but \(O(b_n)\) of the eligible neighbors of that row.
As \(b_n\to\infty\), any fixed packet length and number of positions fit the lower degree bound eventually.
For a packet of \(b_0\) independent symbols, the probability of missing the desired representation is at most
\[
                  \sum_{j'=0}^{g+1}\binom{b_0}{j'}
                                    (1-c_2)^{b_0-j'}
\]
for some \(c_2>0\).
Indeed take a basis of maximum volume from the symbols, and condition on any proposed basis positions.
If the basis fails the representation requirement, all other draws must avoid a set of relative size at least \(c_2\).
The [box inequality for the primary cube](Yin_C_F0630_v1.md#grids) now uses one independent packet as one symbol per position.
Before discarding bad packets it gives the same positive lower bound as for single symbols, since the one-corner probability is unchanged up to the injection collision cost \(O_{b_0}(1/n)\).
For this statement one averages the degree and leftover positions under the original sampling with a uniform row ordering, using the required degree range in the event.
For each fixed exposure in that range the law on the remaining packet entries is a uniform injection, and Jensen's inequality applies to the conditional one-corner probabilities.
The constants in the product lower bound before the collision loss depend only on the number of positions and the previous event lower bound.
Take \(b_0\) large enough for the union of packet failures to cost less than half this lower bound, allowing for the fixed number of row steps.
Equivalently one can allocate half the lower bound at each successive step first and use their minimum to choose \(b_0\).
All symbols in a row can be distinct since the number drawn is fixed.

There is thus a common \(\lambda\in D_1\) represented by every packet, by counting their exceptional leaves.
It can be fixed from the chosen words before the last secondary section.
Each grouped axis after maximum grouping changes at least one full packet, since its two strings differ.
Its changed leaves have disjoint support from those of every other axis at that center.
This proves the same representation of \(m_\lambda\) on the changed leaves of **each** axis.
The number of sparse sites is still bounded, with the corresponding larger fixed size used in the availability test.
Different primary centers can use overlapping leaf sets since their changed unordered pairs are distinct.

<a id="response"></a>
## Response at the alternative

For the fixed mark \(j\) use the reference terminal list of all products
\[
                           \widetilde K=U N_j V                       \tag{28}
\]
with \(U,V\) from the full terminal list in (25).
Thus we require one *internal* occurrence of the chosen mark in the middle map.
The list is closed with bounded expansions under further bounded input actions on the left and output actions on the right, by expanding those actions into the two terminal lists.
Adjoin the extra targets \((0,\omega_j\widetilde K^-)\) obtained from (17) at \(o\), taking as family
\[
 \mathcal K_j=\left\{
 U N_j V,\quad U\operatorname{diag}(0,\omega_j B_j)V:
                           U,V\text{ from the terminal list}\right\}. \tag{29}
\]
Both kinds are bounded path expressions by (17), and each has its separately weighted minus part in (29) up to a bounded scalar.
Below, when replacing an erroneous phase on a primary leaf, we need a pure minus path with the *same* terminal dependence on that leaf.
This follows from (29), since (22) applies directly to the pure path for each \(\widetilde K\) of (28).
We use (29) throughout for the response estimate and the unweighted part (28) for producing directions.

At the alternative member take \(b\) primary axes at center \(h_0\), the common parameter \(y\in\mathbb C^b\) and identity drives as in [the two ordered responses](Yin_C_F0711_v1.md#phase).
For every signed primary change \(d=d_{h_0l}\) use scalar drives
\[
                       a_l^+=\bar d,\qquad a_l^-=\sigma_j d ,
                           \qquad a_l^-/a_l^+=q_{l h_0,j}.            \tag{30}
\]
On each axis sum these over its changed leaves in the corresponding positions.
The solution matrices are the two physical identity responses for \(G\) and \(G^{\mathsf T}\), in the fixed channel coordinates.
All their ordinary force corrections lie in the omitted and border spaces.
Let \(X_i^\pm y\) be the linear combinations of those responses at \(i\).
For \(\widetilde K\in\mathcal K_j\) use (26) to form \(K_{i\lambda}\).
The desired pair at center \(i\in D_1\) is
\[
          (X_i^+ y,X_i^- y)=
          \left(K_{i\lambda}^+,
                   \frac{h_j(\lambda)}{h_j(h_0)}K_{i\lambda}^-\right).
                                                                        \tag{31}
\]
We claim a cost \(e^{C h}\) off any prescribed fixed positive fraction of sites, and the same [reverse average](Yin_C_F0683_v1.md#rank) for the two extra leaf equations on the actual changes.
The failure counts are over eligible sites in \(D_1\cap O_1\), with at most \(o(n)\) further unavailable sites, and the prescribed exceptional fraction can be arbitrarily small at this fixed \(\epsilon_1\).
The full unbordered nullity and polynomial norm bounds can be imposed on the actual sample before the tests.
The former is \(o(n)\) in probability under a deterministic sublinear schedule by [the ordinary singular estimate and flag bound](Yin_C_F0626_v1.md#variables) applied to the three groups on the physical tuple.
The latter follows by Markov's inequality and the entry second moments.
The sparse projections are on the joint bounded support of the drives at one primary center as in the paired comparison.
Take \(b\ge 2d^2+s_0+m_0+s_1\) for the physical order \(d\), where \(s_0,m_0,s_1\) bound the common homogeneous equations, deleted axes and additional equations, respectively.
For the application \(s_1=2d^2\).
The argument is simultaneous on the prescribed supports and assignments in the [two-list additional row test](Yin_C_F0631_v1.md#changes).

<a id="count"></a>
### The fresh directions, before the correction

Use the [internal row interpolation](Yin_C_F0683_v1.md#fresh).
Write \(x_l,y_l\) for the full stacks on the axes as above.
At row \(i\), column \(l\) and letter \(v\), the fresh vectors are
\[
          b_{il,v}=\big(d_{il,v} A_v x_l,\,
                   \sigma_v\bar d_{il,v} B_v y_l\big).
\]
The \(d_{il,v}\) here come from the [independent internal experiments](Yin_C_F0631_v1.md#fresh), including the actual reversal when \(i>l\).
Use the finite menu of intensities in that construction on top of a sufficiently large fixed upper intensity, independently over colors and pairs in the auxiliary law.
The outer candidate data needed on the sparse supports and extra equations are kept old in each fixed experiment.
Joint extensions by conditional laws at the original realized entries are allowed because the preliminary and exterior tests are imposed only on the original samples.
For the conditional interpolation bound we retain only the relaxed witness on the required fresh rectangle.
Use rows \(i\in D_{\rm reg}\) on which all the candidate lower bounds \(|d_{il,v}|\ge1/(2n)\) and (4) hold off fewer than \(\epsilon_1 n/4\) columns, using the constants of that internal experiment.
This loses \(o(n)\) rows for fixed \(\epsilon_1\).

Suppose that, for a row \(\lambda'=(\lambda_+,\lambda_-)\) on the paired stacks,
\[
                \max_v|\lambda' b_{il,v}|\le\theta/(2n)
                          \quad\text{off fewer than }\epsilon_1 n/4
                          \text{ columns}.                           \tag{32}
\]
Apply (9) with \(Z_0=0,\ \rho=\lambda_+ A_v,\ \upsilon=\lambda_- B_v\) and \(p_r=q_{ir,v}\), separately for all \(v\).
The magnitude cutoff gives a pointwise threshold \(\theta\), so use \(\sqrt n\,\theta\) in (9) and absorb this factor in \(e^{C h}\).
They have a common observation set missing fewer than \(\epsilon_1 n\) sites for large sizes.
Consequently the second conclusion of (22) holds simultaneously at those roots except \(o(n)\) more.
Divide by \(a_l^+\) on a changed primary leaf of a given axis using \(|a_l^+|\ge1/(3n)\).
Disjoint supports and (30) give, with the rows now restricted to that axis,
\[
 |\lambda_+ A_v T^+_{rl}
                  + q_{ir,v} q_{l h_0,j}\lambda_- B_v T^-_{rl}|
                                            \le\theta e^{C h}         \tag{33}
\]
for every bounded terminal path.
This is a scalar evaluation on the matrix of the identity drive.
The inequality is simultaneous in each path, even if its bounded expression is selected using the data.

Use \(T_{rl}=K_{rl}\) from (29), and use also its separately weighted minus path.
The latter bounds \(\omega_j|\lambda_-B_v K^-_{rl}|\) at the same precision because both scalar phases have modulus one.
Equation (4) and the trivial bound two for unit phase differences give
\[
                 |q_{l h_0,j}-h_j(l)/h_j(h_0)|\le C n\omega_j.
\]
Thus in (33) we can replace the second phase by this ratio.
In this replacement, the minus-only path for a weighted target in (29) is just its scalar multiple.
For an unweighted target it is the second target in (29), with the same left and right multipliers.
Thus both can be tested without dividing by the cutoff.
Use the packet representation of (27) on this axis.
It gives
\[
 |\lambda_+ A_v K^+_{r\lambda}
     +q_{ir,v}\,\frac{h_j(\lambda)}{h_j(h_0)}
                                  \lambda_- B_v K^-_{r\lambda}|
                                               \le\theta e^{C h}      \tag{34}
\]
on the stated roots and every map in (29), including bounded left multiples.

We also need to replace the first phase.
At the same root \(r\), use a bounded expression for the output identity \(\sum_{w>0}N_w T'_{w,r}=I\) at that site, obtained by flipping the input identity (23) constructed at \(r\).
For a fixed \(v\), apply (34) for \(w\) with the terminal path
\[
       T'_{w,r}\operatorname{diag}(0,\omega_v B_v)K_{r\lambda}.
\]
It is a bounded left multiple of the transported list by (17), (25)–(26).
Its first component is zero, so the phase in (34) has no effect on the modulus.
Summing on \(w\) gives \(\omega_v|\lambda_- B_v K^-_{r\lambda}|\le\theta e^{C h}\).
This argument uses *all* colors in (32).
It does not assume that \(v\) acts on the same simple layer as \(j\).
The internal candidate bound (4) and the lower bound on \(|d_{ir,v}|\) permit replacing \(q_{ir,v}\) in (34) by \(h_v(i)/h_v(r)\).

For each fixed reference list member the resulting scalar in (34) is a linear combination of the profiles used to define \(D_1\).
It thus obeys the bound for every \(r\in D_1\), by the deterministic profile estimate above.
This conclusion holds for **every** receiving row \(i\) passing the internal candidate bounds, whether \(i\in D_1\) or not.
Indeed \(h_v(i)\) is just a scalar coefficient, so in (32)–(34) impose no additional membership requirement on \(i\).
Only \(r\in D_1\) is required in the conclusion.
Write \(K^*_{r\lambda}\) for the pair on the right side of (31).
We have bounded evaluations by \(\lambda'\) of all
\[
               N_{v,ir} K^*_{r\lambda},\qquad
               \Gamma_{b',ir} K^*_{r\lambda},\qquad
               \mathbf1_{i=r}N_0(i)K^*_{i\lambda},
                    \qquad r\in D_1 .                               \tag{35}
\]
For the third kind use the local output identity at \(i\) and the bound of the first kind at \(r=i\) when \(i\in D_1\).
If \(i\notin D_1\) the drift term is absent.
For the second kind we need the sum with the full row of \(P\).
On each of the original good roots before replacing \(q_{ir,w}\) take in (34) for \(w\) the bounded left multiple
\[
                         T'_{w,r}\Gamma_{b',rr}K_{r\lambda}.
\]
Its first component vanishes.
Summation gives the required bound for \(\lambda_-\sum_v P_{b'v}h_v(r)^{-1}B_v K^-_{r\lambda}\).
Extend this scalar by the same profile test to all \(r\in D_1\).
This proves the second kind for every tested \(i\) without any inverse on cross-site noises.
The scalar multiplier from (31) always commutes with the paired actions.

For each receiving row include in the direction list the values (35) padded on each individual axis.
It suffices to retain the entries indexed by a fixed number of \(r\)'s in the first two kinds, since their dependence on \(r\) is through the fixed bounded list of profiles.
Use a maximum volume basis of these profiles on \(D_1\) independent of \(i\), as after (26).
The drift entry uses the given \(i\) only.
Every omitted choice has a bounded expansion in this list.
We have proved the fresh directional lower count by contraposition of (32), taking \(\theta\) equal to the maximum absolute evaluation on the list times \(e^{-C' h}\) for sufficiently large \(C'\).
The surviving fraction can be any sufficiently small fixed multiple of \(\epsilon_1\) at this stage.
The zero maximum is harmless.

<a id="correction"></a>
### The rank cost in the interpolation

We detail the application of [the correction on the old variables](Yin_C_F0683_v1.md#rank).
Suppose (31) fails at cost \(e^{C_2 h}\) on a prescribed positive fraction of sites for one target index.
Fix deletions by a finite union and keep a small positive fraction \(S_1\) of the failing sites away from all chosen additional leaves, as there.
The targets \(v_i=K^*_{i\lambda}\) at these sites can differ.
On the paired matrix coordinates of one axis there are rows \(\ell_i\) with \(\ell_i v_i=1\) and row errors at most \(e^{-C_2h}\) after subtracting combinations of the common equations and extra rows.
This follows by [the single target duality argument](Yin_C_F0696_v1.md#correction) even if \(\|v_i\|\) is arbitrarily small.
Changing only in direction \(v_i\) in each of the \(b\) axes at \(i\) corrects the errors exactly.
The change is bounded in the scalar coefficients of \(v_i\).

Use the [common sample for the fresh row spaces](Yin_C_F0631_v1.md#pilot) with (35).
The fresh column set avoids \(S_1\), its additional leaves and all drive supports.
For each fixed \(\epsilon_1\) one may take \(S_1\) sufficiently small compared with the qualifying column fraction first.
The subsequent small fresh fraction is chosen after the interpolation degree.
As in the common sample proof the actual spans may vary by row.
The stabilized spans contain the listed directions by the lower counts, and supply both required counts after sampling.
They have positive dimension when the prescribed list is nonzero.
Indeed the first kind in (35) detects any nonzero (31) on one of its orientations by the vertical noise margin on that individual tuple.
Rows failing the preliminary counts cost \(o(n)\).
For clarity use the unknowns on \(O_0\), restricted to \(D_{\rm reg}\) or to smaller ordinary sets for the old equations as necessary.
Removing the full complement of \(O\cap D_{\rm reg}\) costs \(o(n)\) rows and columns, and the same is true on further restricting to \(O_1\).
Deleted inputs from these sites may instead be counted among the old parameters.
Keep the rows outside \(D_1\) which pass the counts.
Their number is not being charged against the arbitrarily small failure fraction.
For the common sample calculation choose the cross columns in \(O_1\) disjoint from all the selected rows, their leaves and the drive supports.
As in that calculation delete sparse functional supports in each row at two consecutive proportional thresholds with equal remaining dimension for all but a small fixed fraction of rows.
Sampling a fixed number of the cross columns produces the stabilized span for all but another such fraction by the uniform probability of increasing dimension.
The graph formula then uses just these sampled columns and their conjugates as common parameters and the prescribed per-row coefficients.
The scalar changes in (35) have bounded expansions from the fixed lists, so the count over these lists supplies the threshold at every prescribed correction without a numerical conditioning assumption on the span.

In the old system each column correction at \(r\in S_1\) has all its terms from (19) in the span of (35) on every retained row \(i\), except for the last term of (19).
The first terms have polynomially bounded coefficients there by the bounded expansions, (3) and the ordinary norm bound.
The last term defines a linear map on the \(b|S_1|\) scalar changes with rank \(o(n)\).
Indeed each term factors through the corresponding \(L_j\) on sites after applying the bounded site factors \(h_j(r)^{-1}B_jK_{r\lambda}^{*,-}\) in each fixed channel and axis.
This rank argument uses the full actual tuple even if the last terms have unbounded norm.
Choose independent columns of the exceptional map of maximum volume.
Discard the scalar equations involving \(\ell_i\) on sites accounting for these columns, at cost \(o(n)\) sites.
Use the prescribed corrections on the other sites and cancel their entire exceptional image by the chosen columns.
Each new coefficient is bounded by \(bn e^{-C_2h}\), by the volume choice.
The prescribed additional leaves still see no changes.

The [adaptive interpolation test](Yin_C_F0631_v1.md#tables) uses a derivative exponent which is a sufficiently large fixed multiple of \(h\) compared with the one in (32)–(35).
Use \(C_2\) sufficiently large compared with that derivative exponent, as in [the explicit precision calculation](Yin_C_F0626_v1.md#precision).
Thus the exact changes are allowable errors on the nodes, with the complementary equations unchanged.
To count the old variables take the graph annihilator equations on the good interpolation rows.
Their rank is at least the sum of their row ranks minus \(2bd^2\) times the number of omitted and fresh columns, minus \(o(n)\), by the physical nullity bound.
On changing coordinates \(v_i\) at \(i\in S_1\) the rank of these equations is \(o(n)\) by the same exceptional map.
Eliminate that rank by row operations before imposing the scalar equations.
The [count of independent variables](Yin_C_F0696_v1.md#count) now saves at least
\[
              (b-2d^2+1-s_0-m_0-s_1)(|S_1|-o(n))
\]
before charging the small fresh fraction, discarded interpolation rows and sublinear losses.
The changing basis can use \(v_i\) and a subset of the coordinate vectors, with the finite index choices counted at each site.
The graph, basis and pivot formulas are rational of polynomial degree in a fixed number of common parameters with old coefficients.
In particular (24)–(26), (31), (35) use only the global matrices and fixed site data.
The exceptional map need never be parameterized in the counting experiment.
One imposes the ranks and existence of the small changes with these node and complementary properties on the witness, without conditioning on (19).
The [logarithmic rank count](Yin_C_F0631_v1.md#rank) thus applies unchanged, with the logarithmic precision above.
Its degree is chosen after the desired positive rank saving and arbitrary fixed exponential rate, then the fresh fraction is decreased.
This proves (31) for each fixed failure fraction with probability tending to one.

For the [averaged reverse prescription](Yin_C_F0630_v1.md#exchange) the required present mark has probability \(b_n/n\).
In the reverse law an ordered pair at a good site has weight at most \(C/(n b_n)\) times its present indicator for the degree and pool bounds in use.
The product of these weights on the selected sites costs at most
\((n^2 C (b_n/n)/(n b_n))^{|S_1|}\) after summing assignments.
The two records of the extra leaves are old when testing the specified assignment.
The common choices of \(\lambda,h_0\), the primary supports and grouped axes cost only \(n^{O(1)}\) at fixed widths.
This estimate on the graph assignments concerns the specified reverse distribution.
Dropping other success requirements on the fresh rectangle and increasing the fixed exponent gives precisely the averaged assertion used in the return argument.
This proves the claim of (31).

## Current assessment

[Selected decision](#decision-grouped-phases-reviewed)

## Assessment history

### Decision grouped-phases-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:32 |
| status | open |
| reason | The proposed construction selects a common profile represented on every group and tests the actual paired changes with a low rank correction. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Paired responses](#statement) | Grouped support with a common representable profile and the response at a secondary center at each fixed tolerance. |
| support | [Support and targets](#response) | Actual scalar drives, full physical solutions, affine pair (31), deletions and additional rows. |
| argument | [Root set](#argument) | Uniform profile comparison after allowing a small fraction of missing observations. |
| argument | [Packet choices](#packets) | Almost full primary representation and positive sections of the cube. |
| argument | [Directions](#count) | Phase changes, pure orientation tests and all necessary images in the fresh spans. |
| argument | [Interpolation](#correction) | Corrections of small rank on the original letters, parameter saving and reverse average. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the singular sample convention. |
| dependency | [the paired comparison with noise on every layer](Yin_C_F0758_v1.md#statement) | Noisy layers, actual letters and the two orientations. |
| dependency | [the deterministic site phases and thresholds](Yin_C_F0756_v1.md#statement) | Joint fit of every combination including the deterministic thresholds. |
| dependency | [ordinary preparations](Yin_C_F0758_v1.md#regular) | Rank schedules, available supports, masks and record exposures. |
| dependency | [the reference identifications](Yin_C_F0759_v1.md#statement) | One fixed list of terminal directions. |
| dependency | [edge error test](Yin_C_F0756_v1.md#matching) | Loss of unusable records and the cutoff for changes. |
| dependency | [the observation (9)](Yin_C_F0758_v1.md#transport) | Root observation and phases before marking. |
| dependency | [the path maps (16)–(19)](Yin_C_F0758_v1.md#paths) | Formula (19) and bounded path identities. |
| dependency | [site and sparse bounds (22)](Yin_C_F0758_v1.md#full) | Actual observations and the sparse tests at every retained site. |
| dependency | [the idempotents and reference changes (23)–(26)](Yin_C_F0759_v1.md#frames) | Changing endpoints and terminal words. |
| dependency | [deterministic profile estimate](Yin_C_F0757_v1.md#profiles) | A common deterministic set for combinations with a few exceptional positions. |
| dependency | [the pool construction](Yin_C_F0755_v1.md#pools) | Two disjoint products of marks and common members. |
| dependency | [two-candidate construction](Yin_C_F0441_v1.md#sampling) | Actual increments, magnitude and probability of the two marks. |
| dependency | [the maximum grouping](Yin_C_F0720_v1.md#corner) | Fixed number of positions before grouping. |
| dependency | [packing and cut argument](Yin_C_F0755_v1.md#centers) | Coverage by eligible leaves for every relevant profile span. |
| dependency | [box inequality for the primary cube](Yin_C_F0630_v1.md#grids) | Positive probability and uniform injections. |
| dependency | [the two ordered responses](Yin_C_F0711_v1.md#phase) | The two orientations of the row and column of a star. |
| dependency | [the correction on the old variables](Yin_C_F0683_v1.md#rank) | Variable responses and cancellation of a low-rank exception. |
| dependency | [the ordinary singular estimate and flag bound](Yin_C_F0626_v1.md#variables) | Sublinear nullity on the full physical tuple. |
| dependency | [two-list additional row test](Yin_C_F0631_v1.md#changes) | Allowed domains, homogeneous conditions and two extra equations. |
| dependency | [internal row interpolation](Yin_C_F0683_v1.md#fresh) | Fresh tests at logarithmic precision. |
| dependency | [independent internal experiments](Yin_C_F0631_v1.md#fresh) | The displaced candidates and finite intensities on each pair. |
| dependency | [the single target duality argument](Yin_C_F0696_v1.md#correction) | Exact equations under a small scalar change. |
| dependency | [common sample for the fresh row spaces](Yin_C_F0631_v1.md#pilot) | Stabilized spans with a common short sample. |
| dependency | [adaptive interpolation test](Yin_C_F0631_v1.md#tables) | Weights and derivative tests on the fresh tables. |
| dependency | [the explicit precision calculation](Yin_C_F0626_v1.md#precision) | Precision relative to the directional threshold. |
| dependency | [count of independent variables](Yin_C_F0696_v1.md#count) | Saving at the corrected sites after elimination. |
| dependency | [logarithmic rank count](Yin_C_F0631_v1.md#rank) | Upper and lower interpolation ranks. |
| dependency | [averaged reverse prescription](Yin_C_F0630_v1.md#exchange) | Sampling normalization at the actual alternative. |

### Decision grouped-phases-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:39 |
| status | proved |
| reason | The independent review verifies the packet selection for a fixed positive probability threshold, both phase corrections and the count with a low rank exception. Each response is prescribed on eligible sites and the reverse test uses fixed common conditions before the secondary selection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Paired responses](#statement) | Grouped support with a common representable profile and the response at a secondary center at each fixed tolerance. |
| support | [Support and targets](#response) | Actual scalar drives, full physical solutions, affine pair (31), deletions and additional rows. |
| argument | [Root set](#argument) | Uniform profile comparison after allowing a small fraction of missing observations. |
| argument | [Packet choices](#packets) | Almost full primary representation and positive sections of the cube. |
| argument | [Directions](#count) | Phase changes, pure orientation tests and all necessary images in the fresh spans. |
| argument | [Interpolation](#correction) | Corrections of small rank on the original letters, parameter saving and reverse average. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the singular sample convention. |
| dependency | [the paired comparison with noise on every layer](Yin_C_F0758_v1.md#statement) | Noisy layers, actual letters and the two orientations. |
| dependency | [the deterministic site phases and thresholds](Yin_C_F0756_v1.md#statement) | Joint fit of every combination including the deterministic thresholds. |
| dependency | [ordinary preparations](Yin_C_F0758_v1.md#regular) | Rank schedules, available supports, masks and record exposures. |
| dependency | [the reference identifications](Yin_C_F0759_v1.md#statement) | One fixed list of terminal directions. |
| dependency | [edge error test](Yin_C_F0756_v1.md#matching) | Loss of unusable records and the cutoff for changes. |
| dependency | [the observation (9)](Yin_C_F0758_v1.md#transport) | Root observation and phases before marking. |
| dependency | [the path maps (16)–(19)](Yin_C_F0758_v1.md#paths) | Formula (19) and bounded path identities. |
| dependency | [site and sparse bounds (22)](Yin_C_F0758_v1.md#full) | Actual observations and the sparse tests at every retained site. |
| dependency | [the idempotents and reference changes (23)–(26)](Yin_C_F0759_v1.md#frames) | Changing endpoints and terminal words. |
| dependency | [deterministic profile estimate](Yin_C_F0757_v1.md#profiles) | A common deterministic set for combinations with a few exceptional positions. |
| dependency | [the pool construction](Yin_C_F0755_v1.md#pools) | Two disjoint products of marks and common members. |
| dependency | [two-candidate construction](Yin_C_F0441_v1.md#sampling) | Actual increments, magnitude and probability of the two marks. |
| dependency | [the maximum grouping](Yin_C_F0720_v1.md#corner) | Fixed number of positions before grouping. |
| dependency | [packing and cut argument](Yin_C_F0755_v1.md#centers) | Coverage by eligible leaves for every relevant profile span. |
| dependency | [box inequality for the primary cube](Yin_C_F0630_v1.md#grids) | Positive probability and uniform injections. |
| dependency | [the two ordered responses](Yin_C_F0711_v1.md#phase) | The two orientations of the row and column of a star. |
| dependency | [the correction on the old variables](Yin_C_F0683_v1.md#rank) | Variable responses and cancellation of a low-rank exception. |
| dependency | [the ordinary singular estimate and flag bound](Yin_C_F0626_v1.md#variables) | Sublinear nullity on the full physical tuple. |
| dependency | [two-list additional row test](Yin_C_F0631_v1.md#changes) | Allowed domains, homogeneous conditions and two extra equations. |
| dependency | [internal row interpolation](Yin_C_F0683_v1.md#fresh) | Fresh tests at logarithmic precision. |
| dependency | [independent internal experiments](Yin_C_F0631_v1.md#fresh) | The displaced candidates and finite intensities on each pair. |
| dependency | [the single target duality argument](Yin_C_F0696_v1.md#correction) | Exact equations under a small scalar change. |
| dependency | [common sample for the fresh row spaces](Yin_C_F0631_v1.md#pilot) | Stabilized spans with a common short sample. |
| dependency | [adaptive interpolation test](Yin_C_F0631_v1.md#tables) | Weights and derivative tests on the fresh tables. |
| dependency | [the explicit precision calculation](Yin_C_F0626_v1.md#precision) | Precision relative to the directional threshold. |
| dependency | [count of independent variables](Yin_C_F0696_v1.md#count) | Saving at the corrected sites after elimination. |
| dependency | [logarithmic rank count](Yin_C_F0631_v1.md#rank) | Upper and lower interpolation ranks. |
| dependency | [averaged reverse prescription](Yin_C_F0630_v1.md#exchange) | Sampling normalization at the actual alternative. |
| review | [Independent review](../audits/reviews/Yin_R_F0764_v1.md#finding) | Independent review of common primary profiles and prescribed responses with arbitrary pair phases. |
