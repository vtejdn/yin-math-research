---
author: Yin
---

# Oblique changes on a positive fraction of the entries

<a id="statement"></a>
## Different classes of centers and leaves

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use (1) and the component, independence and diagonal hypotheses of [the conditional variance comparison](Yin_C_F0711_v1.md#statement).
Keep the first inequality of (2) there outside \(o(n^2)\) strict upper positions of each letter.
With \(y=y_{il}^j\) in the real component coordinates, this says \(\mathbb E yy^{\mathsf T}\succeq(c/n)I\) for some fixed \(c>0\).

Fix a set of marked letters such that each nonconstant strict type in the [flag of the middle pencil](Yin_C_F0628_v1.md#statement) has a nonzero noise coefficient on at least one of these letters.
For every marked \(j\) require a deterministic unit vector \(v=v_{j,n}\in\mathbb R^{I_j}\) and a deterministic set \(G_{j,n}\) of at least \(\delta n^2\) strict upper positions, for some \(\delta>0\), such that
\[
  \zeta_j=\sum_{\varepsilon\in I_j}
                c_{j\varepsilon}\chi_\varepsilon v_\varepsilon,\qquad
  |\zeta_j|\ge c,\qquad
  \Pr\big\{\operatorname{Var}(v^{\mathsf T}y\mid
               (I-vv^{\mathsf T})y)\ge c/n\big\}\ge c
                           \quad ((i,l)\in G_{j,n}).                   \tag{1}
\]
Here \(\chi_+=1,\ \chi_-={\rm i}\).
The sets for different letters may be disjoint.
There is no directional assumption on the other letters.

The full probability, mean and centered conclusions of the conditional variance comparison still hold.
In particular, for the fixed realization with \(Q(s)\) injective at the free standard semicirculars, the empirical probabilities of \(D(W)-C(W)Q(W)^\dagger B(W)\) with normalized algebraic multiplicities converge weakly in probability under any coupling to the Brown probability of \(D(s)-C(s)Q(s)^{-1}B(s)\) with affiliated inverse.
This includes all singular sizes and the centered potential errors on each disk converge to zero in every positive finite moment of every \(L^p\) norm, \(1\le p<\infty\), with unit disk centering.
The [example below](#example) needs a common direction only across two classes and has no direction satisfying the previous requirement in any deterministic diagonal basis.

<a id="argument"></a>
<a id="pairs"></a>
## Locating two disjoint cuts

Use the [conditional partition and fixed reference signs](Yin_C_F0711_v1.md#reference), including the scalar shifts on the components, the ordinary and transposed physical equations, and the empty case.
In that step the fixed sign of largest coefficient modulus in each letter is chosen without any conditional variance requirement.
Take a conditional path with the finitely many retained classes of positive lower proportion, and a subsequence as there.
All classes are fixed before the strict upper vectors.
Let \(r(i)\) denote the site class.
For each marked letter use [the two-candidate construction](Yin_C_F0711_v1.md#record) just on \(G_{j,n}\).
After the deterministic cutoff losses at least \(\delta n^2/2\) pairs remain for large \(n\), each with eligibility probability at least \(c/5\).
We can reduce \(c\) if necessary.
Take no marks elsewhere.

Among ordered pairs of classes choose a pair \(s,t\) for which at least \(\delta' n^2\) of those positions have \(r(i)=s,\ r(l)=t,\ i<l\), where \(\delta'>0\) is fixed.
Take further subsequences if needed to keep the pair for each marked letter fixed.
They can differ from letter to letter.
There are two vertex-disjoint bipartite graphs within this directed graph each having at least \(\delta' n^2/32\) edges.
In fact assign each vertex independently to one of four roles with equal probabilities and keep edges from role one to two, or three to four.
Each count has expectation at least \(\delta'n^2/16\) and variance \(O(n^3)\) by disjointness of independent pairs of roles on four different vertices.
Chebyshev's inequality gives a simultaneous choice, which we fix before the entry records.
Every retained edge in either cut is still oriented from the smaller original index to the larger index, even if the order used in the ordinary preparation is different.
Use the original indices when defining the forward entry records.

By independence of the full records, each cut has at least a fixed positive multiple of \(n^2\) eligible edges with probability tending to one.
Removing unavailable sites, initial omissions and the reserved interval loses only \(o(n^2)\) edges.
In particular the bound survives without any independence of these removals from the graph.
Require the sparse projection bound separately on both classes as in [the common preparation](Yin_C_F0706_v1.md#preparation).
From at least \(b n^2\) eligible edges we get at least \(bn/2\) centers with at least \(bn/2\) eligible neighbors, for a fixed sufficiently small \(b>0\).
Conditional on the exposed data before the marks, each such center has mean degree in \([bb_n/2,b_n]\) with mark probability \(b_n/n\).
Thus the degree interval \([bb_n/4,2b_n]\) holds on at least \(bn/4\) centers on each cut with probability tending to one.
This is by the variance bound per center and Markov on their number of failures.
The full records on the changing pairs have the same exposure order as before.
No lower bound on eligibility inside any other cut is used.

<a id="response"></a>
## Corrections on the center class from identity drives on the leaf class

Use the [positive observation spaces (1)–(4)](Yin_C_F0706_v1.md#statement) for the enlarged tuple, with the [entry vector extension](Yin_C_F0710_v1.md#observation).
The notation \(F_t\) means the list of blocks of the inverse substitution with drift of class \(t\), and \(\mathscr R_s,\mathscr R\) denote the unital input algebras generated by the normalized noises at class \(s\) and at all classes respectively.
With \(e_s\) the active idempotent on input, prescribe maps in
\[
                      \mathscr D_{st}=\mathscr R_s e_s\mathscr R F_t .  \tag{2}
\]
The designated observation class is \(s\), the class of **both** center pools.
The two leaf pools are in \(t\).
We verify the [response argument](Yin_C_F0706_v1.md#responses) for (2) with the same precision under the same conditions on nullity, old data, axes and deletions.
For \(s=t\) this is the local space already used there.

Use finite product lists with bounded expansions as in [the construction of the lists](Yin_C_F0706_v1.md#lists), appending the inverse blocks of \(t\).
For \(K\) on this list, \(N_{s0}K\) is a bounded sum of terms \(N_{j\varepsilon}K'\) for positive noise indices and \(K'\) on the list.
Indeed split \(e_s=e_s^2\) and expand the first copy in positive local words.
Removing the first normalized noise by the drift identity at \(s\) leaves only local factors before the retained \(e_s\) and keeps the terminal \(F_t\) in place.
This is exactly the first-noise step there.
There is no need to remove \(N_{t0}\) on the left of \(K\).

Place the sparse identity drives on the primary leaves in \(t\).
In (4) of the positive observation estimate with both extra spaces zero, the force estimate is on **every** terminal class.
In particular it applies on class \(t\) to \(K\) in (2), since \(\mathscr R_s\subset\mathbb C I+\mathscr B_s\) and the force space there is \((\mathbb C I+\mathscr B_s)e_s\mathscr R F_t\), with positive words starting at \(s\) in \(\mathscr B_s\).
Use the sparse projection bound on the restriction of the translations to \(t\) and the least stretch there.
This gives the [fixed-row bound for the identity drive](Yin_C_F0695_v1.md#drives) from any prescribed positive fraction of the sites of \(s\), at the original cost.
In the error (2) of the positive observation estimate the force terms have zero distance to the indicated spans, using the sparse exceptions in \(t\) and the ordinary translations elsewhere.
The observed scalar error is retained.

Consequently the [directional count and correction](Yin_C_F0696_v1.md#correction) use only the centers' class \(s\) for the observation, with the positive coefficient images dominating the drift image as just proved.
The corrected variables are at failing secondary centers in \(s\).
Their two additional leaf rows are in \(t\), away from the corrected sites.
The [selection of cross columns](Yin_C_F0696_v1.md#rectangle) may stay within \(s\), since the directional count holds there.
The [old-parameter count](Yin_C_F0696_v1.md#count) already retains all other classes of sites.
In particular the sparse identity rows are still old rows and all their records can be frozen off the selected rectangle, by avoiding the primary centers and leaves in the cross columns.
Avoid also the selected additional leaves using the same fixed small fraction of failing rows as in that proof.
The full nullity bound concerns the same whole physical equations on all classes.
Thus the [interpolation rank comparison](Yin_C_F0696_v1.md#interpolation) gives the same cost \(e^{129(\log n)^3}\).
The [reverse test for a change of a vector record](Yin_C_F0711_v1.md#sample) uses only the two lower bounds on degree and alphabet size in the secondary cut, the upper degree and the distinct old records.
Replacing the constants by the ones in our two graphs therefore gives precisely that average and area version.

<a id="directions"></a>
## A single list with different endpoints for different letters

Use the [active coordinate identifications (3)](Yin_C_F0707_v1.md#selectors) on the component tuple with the fixed reference signs.
Denote by \(g_{uv}\) the input maps and \(h_{uv}\) the output maps from class \(v\) to \(u\) on their active subspaces.
They have bounded path expressions, with supports \(e_u,e_v\) or \(p_u,p_v\) at the endpoints, where \(p_u=\Phi(e_u)\).
They tend to the original active projection \(P\) as all shifts tend to zero.
Use class 1 as the reference for the common four active spaces.
For the marked coefficients write
\[
  P_j=\operatorname{diag}(A_j,\rho_j^{-1}A_j^{\mathsf T}),
           \qquad \rho_j=\bar\zeta_j/\zeta_j,
\]
as in (4) of the conditional variance comparison.
This combination of positive coefficients acts from any input class to any output class.
Its expansion is bounded by (1).

In each combined class of the [reference marker construction](Yin_C_F0694_v1.md#words), choose an available marked letter on its nonconstant type.
This is possible since the set of nonzero noise indices is invariant under equivalence, signed transpose and the fixed reference coordinates.
For that combined class use the same \(j\) in each term, exactly as in the oblique phase calculation.
Fix a term with its lifted local multipliers \(L_1,K_1,R_1\) on the active positions of class 1.
For the site classes \(s=s_j,t=t_j\) chosen above, replace the term by
\[
       (L_1 h_{1t})\,P_j\,(g_{s1} K_1 h_{1t})\,P_j\,(g_{s1}R_1).       \tag{3}
\]
The rightmost marked coefficient takes input from \(s\) to output in \(t\).
The middle map takes output from \(t\) to input in \(s\), so the left marked coefficient has the same order of endpoints.
This expression belongs to the active space from input of class 1 to output of class 1, with bounded products.
At zero shifts the four inserted transports equal \(P\), which changes nothing because the adjacent local multipliers are already supported there.
The sum over all coordinates and combined classes is therefore invertible at zero shifts by the [oblique marker calculation](Yin_C_F0711_v1.md#reference), uniformly over all permitted phases.
Continuity as the shifts vanish preserves the bound on its inverse.
As there, compose with the original lifted reverse, invert the input corner product by its characteristic polynomial and obtain the reverse for this new sum.
This uses a fixed number of classes and bounded inverse denominators on regular compacts.

Write \(D_*\) for the sum in the common active coordinates.
Take the full input list \(R_\nu\) from [the enlarged algebra](Yin_C_F0709_v1.md#algebra), identifying it with its supported physical expressions at class 1 when forming a path.
The direction \(C_\nu=D_*R_\nu\), placed between input class \(v\) and output class \(u\), is now a sum of
\[
   \underbrace{h_{u1}L_1h_{1t}}_{L_{ut}}\ P_j\
   \underbrace{g_{s1}K_1h_{1t}}_{K_{st}}\ P_j\
   \underbrace{g_{s1}R_1R_\nu g_{1v}}_{R_{sv}} .                        \tag{4}
\]
All endpoint-dependent factors use only their own endpoint and the fixed classes of this summand.
By [the path reduction (2)](Yin_C_F0707_v1.md#paths), \(K_{st}\) has a bounded expansion in \(\mathscr R F_t\), and keeping its left selector \(e_s\) places it in (2).
Likewise \(R_{sv}\in e_s\mathscr R\) and \(\Phi(L_{ut})\in e_t\mathscr R\), with bounded expressions.
The [force identity (7)](Yin_C_F0707_v1.md#directions) can use the original unmodified reference directions on each class separately.
It is an algebraic identity, requiring no sampling on that class.
Thus all force conditions hold both with observation in \(s\) and with observation in \(t\).
For the opposite order of endpoints first expand the flipped whole direction in the common finite list and then use (4) on each term, as in the conditional variance comparison.

<a id="transfer"></a>
## Two observations using different classes

Use [the two resolvent identities and phases](Yin_C_F0711_v1.md#phase) with the response (2) at the secondary center.
In both cuts the forward difference is an actual change in a strict upper position, hence \(\bar d=\rho_j d\).
At a primary center \(h\) and a secondary leaf \(l\) the resulting scalar is exactly
\[
        \rho_j \sum_\alpha p_\alpha z_{\alpha,l}^{\mathsf T}
                                \mathcal J P_j K_{st} P_j z_{\alpha,h}.
\]
The two target blocks for the response are taken from the **same** \(K_{st}\) on both orientations, since the two physical identity drives both start at the primary leaves and are read at the secondary center.
For [the primary row selection](Yin_C_F0703_v2.md#primary) use \(s\) as the observation class.
Represent the target row with \(R_{s,r(\mu)}z_{\alpha,\mu}\) from the full rows on the good primary centers, with the masked probe groups included.
For [the operator on the secondary leaves](Yin_C_F0703_v2.md#disk) use \(t\) as the observation class, the left factor \(\Phi(L_{r(i),t})\) and the translations without those probes.
All predicted leaf sets are in \(t\).
The observation estimates for the finitely many classes have the common ordinary preparation above, by the class-restricted tests.
The extra site spaces remain independent of the level, weights and probes for each menu pair.

The positive section calculation uses only fixed positive proportions of centers, eligible neighbors and degrees at the two cuts.
One uses the [common return at positive probability](Yin_C_F0630_v1.md#returns) with the resulting positive fractions and the [incidence estimate on any given graph](Yin_C_F0635_v1.md#statement).
Changing the two graphs with the marked letter costs only a finite number of tests.
The separate probe estimates add only finitely many excluded spaces, and the degree bounds are unchanged, since the finite products in (3) and (4) have the same bounded-degree convention.
Contraction and addition over (4) now give the actual derivative by [the physical identity (11)](Yin_C_F0707_v1.md#observations), using the phase \(\rho_j^{-1}\) on each recovered summand.
The identity uses the numerical matrix between any two endpoints, so its verification is just substitution of (4) in the first line there.
This gives the same bound for the full initial polynomial tests, in both endpoint orders.

Finally (3) and its reverse are inverse on the common active spaces and the lists use the same whole input algebra.
Thus the [center and volume calculation](Yin_C_F0709_v1.md#center) is unchanged, with the same signed components on the final complement.
The [rank bounds and limiting step](Yin_C_F0709_v1.md#limit) apply on the original letters, using the derivative just obtained, the conditional comparison on the components and the common real compression.
This proves all the stated conclusions.

<a id="example"></a>
## Three-point supports with no common direction on most positions

Divide the sites into two consecutive groups of sizes \(\lfloor n/2\rfloor,\lceil n/2\rceil\).
Use \(I_1=\{+1,-1\}\) and put \(\alpha=e^{-n^2},\ \beta=\sqrt{1-\alpha^2}\), the two coefficients of \(W_1\) in (1).
At each position \(i<l\) choose a uniform \(k\in\{0,1,2\}\) independently and put
\[
 y_{il}^1=\sqrt{2/n}\,(\cos(\theta_{il}+2\pi k/3),
                                   \sin(\theta_{il}+2\pi k/3)).
\]
These vectors are centered with covariance \(I_2/n\), and their coordinates are bounded by \(\sqrt{2/n}\).
Use zero diagonal on the positive component and values \(1/n,-1/n\) on the first and second groups respectively on the negative component.
Both classes have positive lower proportions.
On all edges from the first to the second group take \(\theta_{il}=0\).
The direction \(v=(0,1)^{\mathsf T}\) has \(|\zeta_1|=\beta\) and on the two atoms with first coordinate \(-1/\sqrt{2n}\) its conditional variance is \(3/(2n)\).
Thus (1) holds on this positive proportion of the edges.
Use a second independent single negative component with fair strict upper entries \(\pm{\rm i}/\sqrt n\) and zero diagonal and take [the realization on the singular odd sizes](Yin_C_F0709_v1.md#example).
Both letters may be marked.
This example obeys the required variance normalizations and both truncation conditions whatever the remaining deterministic angles.

For positions inside the first group choose the angles to exclude a common line of motion after any deterministic diagonal unitary conjugation.
Label the three directions of differences of two distinct support points of \((W_1)_{il}\) by \(d_{il,k}\) for \(k=1,2,3\), viewed as angles modulo \(\pi\).
For every \(i<j<l<r\) inside the group require
\[
                d_{il,k_1}+d_{jr,k_2}-d_{ir,k_3}-d_{jl,k_4}
                           \ne0\pmod\pi                               \tag{5}
\]
for every assignment of the four labels.
These requirements are feasible separately at each size.
Order the edges and impose each of the finitely many inequalities at its last edge.
Before the real coordinate scaling by \(\alpha,\beta\), each direction at a new edge rotates with its angle.
The scaling acts bijectively on the projective line since both coefficients are positive.
Thus every inequality forbids only a single angle modulo \(\pi\) at that step.
Take any angles within the second group.

Under diagonal unitary conjugation each of the three directions on an edge gains the same difference of endpoint phases.
These gains cancel in (5).
If a single direction could be chosen on all but \(o(n^2)\) upper positions, there would be a quadruple inside the first group with all four indicated positions admitting that direction.
Indeed there are order \(n^4\) quadruples and each missing pair can discard only \(O(n^2)\).
This contradicts (5).
The previous conditional variance requirement needs at least two support points differing in a common direction on all but \(o(n^2)\) positions.
For a finite support this follows from a perpendicular fiber with positive variance and the nonzero image \(\zeta_1\) of its direction, including for any other admissible representation of the same entries.
Thus no deterministic diagonal conjugation can give that earlier requirement along any subsequence.
The [product-law obstruction](Yin_C_F0711_v1.md#example) also applies since every support here consists of three equiprobable noncollinear points.
The separation concerns only the stated hypotheses.

## Current assessment

[Selected decision](#decision-cross-classes-reviewed)

## Assessment history

### Decision cross-classes-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:29 |
| status | open |
| reason | The proposed restriction to positive density uses different classes for the center and the leaves and transports the active channel coordinates across these classes. The response and separation example await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Positive density](#statement) | All stated limits and separation under any diagonal unitary choices. |
| argument | [Proof](#argument) | Whole argument allowing different endpoint classes for every marked letter. |
| support | [Drives](#response) | Corrected centers and terminal inverse blocks on potentially different classes. |
| support | [Transports](#directions) | The four active transports in (3) and their use in (4). |
| support | [Derivative](#transfer) | Both endpoint tests and the common list. |
| support | [Four-edge test](#example) | The changing three-point supports and the phase obstruction. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-size evaluation including singular denominators. |
| dependency | [the conditional variance comparison](Yin_C_F0711_v1.md#statement) | Realization, entry laws, first covariance inequality and limiting conclusions. |
| dependency | [flag of the middle pencil](Yin_C_F0628_v1.md#statement) | The strict flag and nonconstant types. |
| dependency | [oblique marker calculation](Yin_C_F0711_v1.md#reference) | Reference signs, conditional partition, shifts and nonvanishing directional sum. |
| dependency | [the two-candidate construction](Yin_C_F0711_v1.md#record) | Construction restricted to each prescribed graph. |
| dependency | [the common preparation](Yin_C_F0706_v1.md#preparation) | Class-restricted projection bounds. |
| dependency | [positive observation spaces (1)–(4)](Yin_C_F0706_v1.md#statement) | All-site recovery and force bounds separately for each terminal class. |
| dependency | [entry vector extension](Yin_C_F0710_v1.md#observation) | Observation and interpolation with the entire entry vector. |
| dependency | [response argument](Yin_C_F0706_v1.md#responses) | The local response proof extended to a different source class. |
| dependency | [the construction of the lists](Yin_C_F0706_v1.md#lists) | Finite product expressions with specified terminal inverse blocks. |
| dependency | [fixed-row bound for the identity drive](Yin_C_F0695_v1.md#drives) | Least stretch and scalar force recovery on identity drives. |
| dependency | [directional count and correction](Yin_C_F0696_v1.md#correction) | Correction on an observed class. |
| dependency | [selection of cross columns](Yin_C_F0696_v1.md#rectangle) | Containment of the coefficient images before interpolation. |
| dependency | [old-parameter count](Yin_C_F0696_v1.md#count) | Use of the whole system and disjoint extra rows. |
| dependency | [interpolation rank comparison](Yin_C_F0696_v1.md#interpolation) | Uniform conditional exponential bounds. |
| dependency | [reverse test for a change of a vector record](Yin_C_F0711_v1.md#sample) | Reverse averages with fixed lower fractions of eligible neighbors and degrees. |
| dependency | [active coordinate identifications (3)](Yin_C_F0707_v1.md#selectors) | The two active changes of class. |
| dependency | [reference marker construction](Yin_C_F0694_v1.md#words) | Choice of the marker, supported factors and active invertibility. |
| dependency | [the enlarged algebra](Yin_C_F0709_v1.md#algebra) | All component generators in the finite word lists. |
| dependency | [the path reduction (2)](Yin_C_F0707_v1.md#paths) | Spaces with specified initial and final classes. |
| dependency | [force identity (7)](Yin_C_F0707_v1.md#directions) | The force map at either endpoint from the original reference direction. |
| dependency | [the two resolvent identities and phases](Yin_C_F0711_v1.md#phase) | Oblique phase factors at the alternative and base. |
| dependency | [the primary row selection](Yin_C_F0703_v2.md#primary) | Representation of all right terms by the full primary row. |
| dependency | [the operator on the secondary leaves](Yin_C_F0703_v2.md#disk) | Use of the second observation class and the weighted operator. |
| dependency | [common return at positive probability](Yin_C_F0630_v1.md#returns) | Common secondary member with degree counts. |
| dependency | [incidence estimate on any given graph](Yin_C_F0635_v1.md#statement) | Arbitrary bipartite graph before observing the marks. |
| dependency | [the physical identity (11)](Yin_C_F0707_v1.md#observations) | Bilinear insertion after contraction on both classes. |
| dependency | [center and volume calculation](Yin_C_F0709_v1.md#center) | Center, volume and field degrees. |
| dependency | [rank bounds and limiting step](Yin_C_F0709_v1.md#limit) | Actual array estimates, compression and convergence. |
| dependency | [the realization on the singular odd sizes](Yin_C_F0709_v1.md#example) | Fixed example of the denominator and output. |
| dependency | [product-law obstruction](Yin_C_F0711_v1.md#example) | Distance from product laws for rotated three-point supports. |

### Decision cross-classes-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:36 |
| status | proved |
| reason | The independent review verifies recovery on the terminal class with a different observation class, the two ordered responses, the transported direction and the obstruction on four edges under every permitted diagonal basis change. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Positive density](#statement) | All stated limits and separation under any diagonal unitary choices. |
| argument | [Proof](#argument) | Whole argument allowing different endpoint classes for every marked letter. |
| support | [Drives](#response) | Corrected centers and terminal inverse blocks on potentially different classes. |
| support | [Transports](#directions) | The four active transports in (3) and their use in (4). |
| support | [Derivative](#transfer) | Both endpoint tests and the common list. |
| support | [Four-edge test](#example) | The changing three-point supports and the phase obstruction. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-size evaluation including singular denominators. |
| dependency | [the conditional variance comparison](Yin_C_F0711_v1.md#statement) | Realization, entry laws, first covariance inequality and limiting conclusions. |
| dependency | [flag of the middle pencil](Yin_C_F0628_v1.md#statement) | The strict flag and nonconstant types. |
| dependency | [oblique marker calculation](Yin_C_F0711_v1.md#reference) | Reference signs, conditional partition, shifts and nonvanishing directional sum. |
| dependency | [the two-candidate construction](Yin_C_F0711_v1.md#record) | Construction restricted to each prescribed graph. |
| dependency | [the common preparation](Yin_C_F0706_v1.md#preparation) | Class-restricted projection bounds. |
| dependency | [positive observation spaces (1)–(4)](Yin_C_F0706_v1.md#statement) | All-site recovery and force bounds separately for each terminal class. |
| dependency | [entry vector extension](Yin_C_F0710_v1.md#observation) | Observation and interpolation with the entire entry vector. |
| dependency | [response argument](Yin_C_F0706_v1.md#responses) | The local response proof extended to a different source class. |
| dependency | [the construction of the lists](Yin_C_F0706_v1.md#lists) | Finite product expressions with specified terminal inverse blocks. |
| dependency | [fixed-row bound for the identity drive](Yin_C_F0695_v1.md#drives) | Least stretch and scalar force recovery on identity drives. |
| dependency | [directional count and correction](Yin_C_F0696_v1.md#correction) | Correction on an observed class. |
| dependency | [selection of cross columns](Yin_C_F0696_v1.md#rectangle) | Containment of the coefficient images before interpolation. |
| dependency | [old-parameter count](Yin_C_F0696_v1.md#count) | Use of the whole system and disjoint extra rows. |
| dependency | [interpolation rank comparison](Yin_C_F0696_v1.md#interpolation) | Uniform conditional exponential bounds. |
| dependency | [reverse test for a change of a vector record](Yin_C_F0711_v1.md#sample) | Reverse averages with fixed lower fractions of eligible neighbors and degrees. |
| dependency | [active coordinate identifications (3)](Yin_C_F0707_v1.md#selectors) | The two active changes of class. |
| dependency | [reference marker construction](Yin_C_F0694_v1.md#words) | Choice of the marker, supported factors and active invertibility. |
| dependency | [the enlarged algebra](Yin_C_F0709_v1.md#algebra) | All component generators in the finite word lists. |
| dependency | [the path reduction (2)](Yin_C_F0707_v1.md#paths) | Spaces with specified initial and final classes. |
| dependency | [force identity (7)](Yin_C_F0707_v1.md#directions) | The force map at either endpoint from the original reference direction. |
| dependency | [the two resolvent identities and phases](Yin_C_F0711_v1.md#phase) | Oblique phase factors at the alternative and base. |
| dependency | [the primary row selection](Yin_C_F0703_v2.md#primary) | Representation of all right terms by the full primary row. |
| dependency | [the operator on the secondary leaves](Yin_C_F0703_v2.md#disk) | Use of the second observation class and the weighted operator. |
| dependency | [common return at positive probability](Yin_C_F0630_v1.md#returns) | Common secondary member with degree counts. |
| dependency | [incidence estimate on any given graph](Yin_C_F0635_v1.md#statement) | Arbitrary bipartite graph before observing the marks. |
| dependency | [the physical identity (11)](Yin_C_F0707_v1.md#observations) | Bilinear insertion after contraction on both classes. |
| dependency | [center and volume calculation](Yin_C_F0709_v1.md#center) | Center, volume and field degrees. |
| dependency | [rank bounds and limiting step](Yin_C_F0709_v1.md#limit) | Actual array estimates, compression and convergence. |
| dependency | [the realization on the singular odd sizes](Yin_C_F0709_v1.md#example) | Fixed example of the denominator and output. |
| dependency | [product-law obstruction](Yin_C_F0711_v1.md#example) | Distance from product laws for rotated three-point supports. |
| review | [Independent review](../audits/reviews/Yin_R_F0716_v1.md#finding) | Independent review of oblique changes on a positive fraction of the entries with different center and leaf classes. |
