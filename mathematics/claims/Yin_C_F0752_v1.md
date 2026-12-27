---
author: Yin
---

# Ordered observations for two correlated real components with a common rotation

<a id="statement"></a>
## The array and the ordered component alphabet

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use the [ordered equations with arbitrary small diagonal entries](Yin_C_F0744_v1.md#statement) at a prescribed regular level, including the conditional subsequences, arbitrary strict flags and the two orientations.
Use independent letters and the same diagonal hypotheses.
Extend the physical upper entries to
\[
       W_{j,il}=\chi_j(a_j X_{j0,il}+{\rm i} b_j X_{j1,il}),\qquad i<l,
       \quad |\chi_j|=1,\quad
          a_j^2+b_j^2=1,\quad |a_j|\ge1/\sqrt2 .                      \tag{1}
\]
Take deterministic real weights \(a_j,b_j\) and a common phase per letter at each size, all possibly varying with size.
The second component can be absent, with \(b_j=0\).
Use centered real symmetric zero-diagonal \(X_{jp}\) of variance \(1/n\) off the diagonal, with qualitative (L-off) on each component.
The vectors of all present components are independent across unordered pairs.
Their covariance multiplied by \(n\) is at least \(c_* I\) off \(o(n^2)\) pairs for a fixed \(c_*>0\).
No independence within one letter at one pair is required.
One can pass to subsequences with fixed present components.
Use the full pair records in all exposures.
In particular the number of observations is still counted in sites and the known edge records never reveal only one component of a fresh pair.

Use the same reference signs determined by the larger component of \(\chi_j\), writing \(N_j\) for the corresponding reference noises, \(R\) for the orientation sign and
\[
                 D_i=D(c)+N(d_i)+N(t_i-c)R,\qquad
                   N(v)=\sum_j v_j N_j
\]
for the drift in the common coordinates.
Keep the reference substitution with inverse \(F\) and the mask conventions of the ordered equations.
For a positive reference sign put
\[
  \gamma_j^\sigma=a_j\Re\chi_j,\qquad
                   \omega_j={\rm i}\Im\chi_j/\Re\chi_j,
\]
and for a negative one put
\[
  \gamma_j^\sigma=\sigma {\rm i}a_j\Im\chi_j,\qquad
                   \omega_j=\Re\chi_j/({\rm i}\Im\chi_j).
\]
Here \(\sigma=+1,-1\) is the edge order.
Use labels \(\lambda=(j,p)\) with \(p=0,1\) present in (1), and write
\[
\begin{array}{c|cc}
     &\delta_\lambda&\kappa_\lambda\\ \hline
   (j,0)&1&\omega_j\\
   (j,1)&{\rm i}(b_j/a_j)\omega_j&{\rm i} b_j/a_j
\end{array}
\qquad
  P_\lambda=\kappa_\lambda N_j R,\qquad
  N_\lambda^\sigma=\gamma_j^\sigma
                   (\delta_\lambda N_j+\sigma P_\lambda).             \tag{2}
\]
Indeed the second coefficient is \({\rm i}\sigma (b_j/a_j)R\) times the first, by the two orientations and the Hermitian lower entry.
In particular \(|\gamma_j^\sigma|\ge1/2\), and \(|\delta_\lambda|,|\kappa_\lambda|\le1\).
We call \((j,0)\) the primary component of letter \(j\), independently of any choice of star sites.
The labeled alphabet is used for noises and all its primary components alone suffice for the reference substitution by the normalized half-sums.

We claim the following estimates.

* The [first transfer](Yin_C_F0744_v1.md#first) holds with the component alphabet in the ordered products, with the same prediction, exceptional fractions and cost \(e^{C(\log n)^{3/2}}\).
  For the repetition condition use the same component label, and for a forced repetition take length greater than the number of such labels.
* The [two-sign estimate (8)](Yin_C_F0745_v1.md#all-signs) holds for the entire [terminal list (6)–(7)](Yin_C_F0745_v1.md#statement), using every \(N_\lambda^\sigma\) in the ordered alphabet.
  The identity, additive diagonal directions and variation markers still refer to the original letters.
  This permits a coefficient \(\delta_{j1}\) or \(\kappa_{j1}\) to vanish, with no division by either one.
* The [weighted triangle estimate (3)](Yin_C_F0748_v1.md#statement) holds with the component letters for all paths including their first edge and the exterior inputs, now with full pair records.
  Thus in the finite family of tests use the number of present component labels in place of \(g\).

These are simultaneous estimates in probability under the same menu, dimension and independence rules as in their respective statements.
In particular the first two permit missed sites depending on the solution.
For clarity we prove the changed rank and selection assertions needed in the presence of the second component.

<a id="argument"></a>
<a id="systems"></a>
## Three systems when a second coefficient may vanish

Use the [ordinary, phase and variation lists](Yin_C_F0744_v1.md#lists).
In \(\mathscr B\) and \(\mathscr Z\) keep exactly the ordinary generators \(K_{uv,j}=F_{uv}N_j\), along with the same markers at global and observed scales in \(\mathscr Z\).
In \(\mathscr Y\) use every \(\Omega_{uv,\lambda}=F_{uv}P_\lambda\) in place of the earlier phase letters, still requiring at least one.
All generators have bounded expansions from the normalized orders by (2), and conversely.
Use the separate finite lists, even if numerical relations develop, and the same three dual coordinates \(x,y,z\).
The exact equations of the three systems use the physical noises on their respective \(X_\lambda\).
The trace-one substitutions for \(G_h=T\Gamma_h\), including the bare primed substitutions, use only \(N_j\) in the reference inverse.
Any occurrence of \(P_\lambda\) in the third system cancels an \(R\) on the marker and has coefficients \(O(\|\tau_h\|)\) or \(O(\|\tau'_h\|)\) in ordinary words.
For the additional drift \(N(t_i-s)R\), cancel one phase or marker sign as in those equations.
The resulting coefficients are \(O(\|t_i-s\|)\) on the second and third systems.
Thus all these terms have the same finite bounds and limiting zero coefficients, irrespective of how small the new weights are.
They are retained at finite size.

In the limit the third noise divided by \(\gamma_j^\sigma\) on label \(\lambda=(j,p)\) is its ordinary \(N_j\) action times \(\delta_\lambda\).
The second noise uses \(\delta_\lambda N_j+\sigma P_\lambda\) in the normalized list coordinates.
On the first component the normalized incoming value for \(T\in\mathscr B F\) with the diagonal block choice is
\[
        \delta_\lambda\left(\alpha_i x(T N_j)
                 -\sum_h\beta_{ih} z(T\Gamma_h F_{aa}N_j)\right)
                           +\sigma\alpha_i y(TP_\lambda).            \tag{3}
\]
The extra bare rows have the corresponding primed version.
This follows by (2) in the trace-one substitution, with the term carrying both \(\Gamma_h\) and \(P_\lambda\) already accounted for.
In particular the sign-dependent term in (3) has no prefactor \(\delta_\lambda\).

<a id="gain"></a>
## The gain at the source

Use the [limiting plane argument](Yin_C_F0744_v1.md#rank) with precisely its source and observed sets.
The local range contains both ordered noises of every label.
Here and below the limiting actions are on the lifted lists, even when some numerical phase coefficients tend to zero.
We check the implications from an assumed failure of the dimension margin.
Write \(E_i^0\) for the part of the limiting input plane with zero extra source coordinate and \(\mathcal G_i\) for the output range.
The dimension inequality, the possible loss at \(\alpha_i=0\) and its bound by the irregular fraction use only fixed dimensions.
In the local invertible substitutions use the drift and the normalized half-sums **only on primary components**.
This gives the same ordinary tuple on every list.
The projection to the last two outputs therefore gives at least the dimension of that projection of \(E_i^0\).
The pure first plane again vanishes almost everywhere.
In fact local primary noises and bare words give strict gain from any nonzero pure first plane on the doubly regular observed set, and an incoming primary noise gives that gain there if the nonzero planes are elsewhere.
On pure first inputs the two normalized primary orders agree.
The positive fraction of doubly regular observations dominates the possible dimension loss by choosing the irregular allowance sufficiently small.

It follows as in the dimension comparison that \(\dim\mathcal G_i=\dim E_i^0\) almost everywhere, projection of this range onto the last two outputs is injective, and the extra input projects onto its scalar at almost every source site.
The third output has dimension equal to that of the projection of \(E_i^0\) on the third input.
These deductions use just the ordinary substitution on the last two lists.
The inverse of that substitution lifts every incoming noise image in each auxiliary position to \(E_i^0\), solving all the rows including the first and extra bare outputs.

On a doubly regular observed plane consider the part with third coordinate zero.
From the differences of the two normalized local noise images obtain each phase action, including those of the second component by (3).
The normalized primary half-sums supply the ordinary actions.
The inverse substitution lifts these actions on that part, which is invariant since the incoming third image is zero.
The bare equations impose the zero scalar on the lifted inputs.
Thus every positive generator is killed on that part, and iteration with the lifted actions kills every positive word in the first two lists.
Consequently the third output alone is injective on the range there.
The two normalized local noise images for any one component agree on the third output, hence agree on the whole output.
This kills \(y(TP_\lambda)\) also for the full observed plane, for all bare, ordinary and phase prefixes.
Applying the lifted primary half-sums appends any ordinary generators.
Reading at the last phase letter proves \(y=0\) on this plane.

At a source point now send the normalized incoming images of any one component to almost all receivers.
The third lifted columns on the doubly regular observed set are common, since the incoming third part is the same \(\delta_\lambda\) times the ordinary action in both directions.
The second part of the lift is zero there.
The first parts agree by sending these lifts to a common observed receiver and comparing their primary noises and bare equations as in (5) of the source proof.
In this comparison the third parts are identical, and the primary noises together with the bare rows on a pure first input separate the first coordinates.
This works also when the common third part is zero.

In the second equations the incoming \(y\) therefore kills \(T(\delta_\lambda N_j+\sigma P_\lambda)\) for every \(T\in\mathscr Y F\) on both sides of the source.
In the first and extra bare equations the lifts are common and the only term involving the order, after dividing by the respective nonzero mask weights, is \(\sigma y(TP_\lambda)\).
The remaining terms are affine in the primed coordinates.
The same separation of the step gives \(y(TP_\lambda)=0\) for the other prefixes.
These conclusions for every \(\lambda\), using primary sums and all differences, read every second-list word by its last factor.
Thus \(y=0\) on the source.

For the rest of the source proof take **only** the primary noises.
Their lifted second columns at all receivers are zero, and their third and first columns are common by the same comparisons.
The normalized primary equations are then exactly those after removal of \(y\) in the source proof.
Separate the constant and variation coefficients by the primed and global mask moments, using the same trace-one substitutions.
This reads the initial ordinary generator of \(x\), all the \(T\Gamma_h F_{uv}N_j\) on \(z\) for ordinary positive \(T\) followed by an inverse, and all the bare primed counterparts.
The common columns lift the ordinary right actions, so repetition reads all of \(x,z\) by the same calculation with the two sets of directions.
Thus the whole input at a source with extra coordinate zero vanishes.
The other components of a lift of extra coordinate one vanish too, since the argument used only its outgoing noise images.
This contradicts the additional unit column and the equality of dimensions.
The same reasoning applies to the enlarged outputs in [the three-scale test](Yin_C_F0745_v1.md#profile-both), since projection onto the finer system suffices until this last contradiction.

<a id="records"></a>
## Passing to vectors of entries

For the [augmented matrix and cut argument](Yin_C_F0744_v1.md#rectangle), the input plane covariance uses a sum over all component labels.
Here is the comparison with the actual covariance.
Use the [vector rectangular proof](Yin_C_F0710_v1.md#rectangular) with its clipped estimates for the marginal letters and the same independence of entire unordered pairs.
For each fixed interval partition and each receiving site, the bounded maps on a different input interval are constant in its column index.
Use the matrices of all component images as the columns of \(H_{il}\) in that proof.
On rows with \(o(n)\) exceptional pairs the conditional covariance on the cross columns dominates \(c_*\sum_l H_{il}H_{il}^*\) up to \(o(1)\) in norm, since the clipped input has entries bounded by \(C/\sqrt n\) at this stage.
There are only \(o(n)\) other rows, costing \(o(n)\) rank after the old projection.
The bounded second moments give the required upper bound.
For each fixed threshold the sum of the vector tail second moments on all unordered pairs is \(o(n)\) by the finite number of components and marginal (L-off).
The sum on each retained row is therefore uniformly \(o(1)\) after discarding \(o(n)\) rows as in the vector proof.
The [vector concentration estimate](Yin_C_F0710_v1.md#linear) uses lower bounds on a positive fraction of the full vector coefficients, which follow already from any one tested component there.
These are exactly the inputs to the augmented rank and conditional row arguments.
The disjoint intervals, bounded multipliers, cost of the same-interval block and polynomial net on the normalized source profiles use no further independence.
Take all estimates on the full array before imposing any success event in a fixed-set experiment.

For interpolation use the [full-vector row tests](Yin_C_F0710_v1.md#observation).
They give both fresh counts' consequences at the stated logarithmic precisions with the maximum now taken over labels.
When the chosen direction is a vector for just one label of a column, keep **all** its component vectors for the dimension drops, the two counts and the common lift.
The proof of [direction selection and correction](Yin_C_F0726_v1.md#interpolation) permits designating one such vector at each site.
Use the same support for all the component columns of that site.
The fresh row variable is the sum of the independent whole-pair contributions.
A direction in the common span is used for correcting its output in the polynomial test.
There is no requirement that this correction be made by modifying an entry along an independent component.
All copied rows, corners and tables use whole vectors.
This keeps the degree and count bounds with the new fixed dimension and any prescribed exponential rate before taking the set counts.

Apply these changes to the first transfer with \(u_{\lambda l}\) the full profile coefficients for the contribution of the single label \(\lambda\).
The source site is selected by the affine mask test independently of those vectors.
If the asserted estimate fails at a positive fraction of sites, designate the offending vectors, using the seminorm at the selected site as there.
After the vector interpolation the ordinary, phase and marked lists give exactly the same recovered products with the final noise \(N_\lambda^\sigma\).
For a repeated label use [the two-occurrence relation](Yin_C_F0726_v1.md#most) with the actual phase of the component.
Indeed the two physical occurrences each have the same real weight \(a_j\) or \(b_j\).
This gives a common factor equal to its square in the relation, with phase \(\chi_j\) or \({\rm i}\chi_j\).
The identity is valid also at zero weight and never divides by it.
An ordinary \(N_j\) can be taken from primary orders alone.
If an internal marker occurs, any paired phase sign is canceled after the switch, retaining the actual final noise.
Thus all parts of the stated first assertion follow, including common reference selection for a fixed finite list of tests.

<a id="both"></a>
## Detecting the two signs together

Use the [three normalizations and separated signs (9)](Yin_C_F0745_v1.md#three-scales).
Use a **single** maximum over all component labels for the unweighted seminorm in that proof, including both directions, the marked terminal entries and both unscaled systems.
For the normalized values on a column with a fixed final label \(\lambda=(j,p)\), set
\[
   x_T^\sigma=\phi_l(TN_\lambda^\sigma)/\gamma_j^\sigma,\qquad
   z_{T,h,uv}^\sigma
       =\phi_l(T\Gamma_h F_{uv}N_\lambda^\sigma)/\gamma_j^\sigma ,
                 \qquad T\in\mathscr B F .
\]
Then
\[
         z_{T,h,uv}^+-z_{T,h,uv}^-
             =2\kappa_\lambda\phi_l(T N(\tau_h)F_{uv}N_j).             \tag{4}
\]
The right side is bounded by \(C\|\tau_h\|\) times the joint seminorm, since the rightmost \(N_j\) is a bounded combination of **primary** orders.
In particular the bound need not hold with a maximum limited to \(\lambda\).
At a violating column site normalize by this joint maximum.
If it is attained in an unscaled system the corresponding label gives a signal on a positive fraction on the required side.
Otherwise take a label attaining it in the displayed first or marked values.
By (4) the two marked terms agree up to \(o(1)\) after normalization.
By the affine lower bound with the sign column, the actual receiving profile of **that label** has norm bounded below on a fixed positive fraction of rows.
This uses the trace-one and difference tests separately, as in [the joint sign calculation](Yin_C_F0745_v1.md#profile-both).
Append the coarser rows to the finer system as there.
The selection of a short source interval among these rows uses only the profile count, and the gain holds in the enlarged system by the projection already checked.

Here is a detail about applying interpolation when the maximum involves several labels.
Choose the short interval and signal rows for the ultimately selected direction, as in the two-sign proof.
Before this choice, use one designated vector at each violating column with the signal just proved outside the common column interval.
Use full lists of unweighted coefficients, with slots for the different labels as necessary to write the common linear receiving map.
Select the direction by the two-count argument on the full span, keeping a small positive fraction of columns and dropping sparse functionals.
The final direction can be taken to be one of the designated vectors divided by **its site's** joint maximum.
Indeed the diagonally dominant selection at the end of that argument first gives the second count for the selected unnormalized vector itself, and the site maximum is at least one after the common rescaling of the violations.
Dividing by it preserves that count.
The normalized vector is still in the span and has the positive fraction of signal rows by construction.
There is no use of (4) on a linear combination of independently selected labels.
For the resulting short source interval and signal rows use the interpolation argument with fixed sets as before.
The uniform estimates permit all of these sets simultaneously.
The same trace-one substitutions and the finite expansions now give both signs for the enlarged alphabet in the original coordinates.
Two \(\Gamma\)'s still cancel to ordinary factors, and a \(\Gamma\) paired with a \(P_\lambda\) uses only a bounded \(\kappa_\lambda\).
This verifies the second assertion.

<a id="triangles"></a>
## Weighted triangles with vector entries

In [the path proof](Yin_C_F0748_v1.md#rank) the coefficient collection and downward induction use the separate labels.
The simple-path lower bound now requires summing the colors on each fixed geometric path together.
Here are the changes.

Truncate and recenter the vector on each unordered pair at once.
One can choose a deterministic \(\epsilon_n\downarrow0\) sufficiently slowly that
\[
  \sum_{i<l}\mathbb E\big[\|X_{il}\|^2
             {\bf1}_{\{\|X_{il}\|>\epsilon_n\}}\big]=o(n\epsilon_n^2)
\]
for the full real vector \(X_{il}\).
This follows from the fixed-threshold bound in the rectangular calculation.
The deletion has rank \(o(n)\) in probability for every triangle and the centering change has squared Hilbert–Schmidt norm \(o(n)\).
The covariances after truncation and centering still dominate \(c_* I/(2n)\) outside \(o(n^2)\) pairs.
Indeed the covariance lost is the second moment matrix on the deleted event plus the outer product of its mean.
Its total trace loss is \(o(n)\).
All second moment upper bounds remain \(O(1/n)\).

For the longest nonnegligible length \(k>0\) and a simple path of that length, group together all contributions in a fixed output entry using the same ordered vertices.
With endpoints prescribed, every term of length at most \(k\) not in this group misses at least one of the \(k\) distinct unordered pairs, since a simple path admits only this traversal with those endpoints.
Centering and independence of pairs give orthogonality in expectation to that term.
On a path with no covariance exception, the expected squared norm of the group is its coefficient tensor evaluated in the tensor product of the pair covariances.
This is at least \((c_*/(2n))^k\) times the squared Euclidean norm of that tensor, also for complex coefficients.
One entry of the tensor has a fixed positive lower bound on the positive fraction of initial rows used in the path proof for a chosen ordered word.
The oriented simple paths with such initial rows number at least \(c n^{k+1}\) as there.
The covariance exceptions remove only \(o(n^{k+1})\) paths in total by counting completions of one fixed edge.
This proves the same normalized mean square lower bound.
Length zero needs no change.

In every moment and variance count use the number of distinct **unordered pairs**, ignoring component labels.
Each such pair in a nonzero expected product occurs at least twice and contributes at most \(C/n\) in absolute expectation, by the bounded truncation and the second moment bound.
For the covariance of two walks the union must share a pair and be connected, and the same bound holds also for the product of the two expectations.
The fixed length and finite number of labels leave the powers of \(n\) unchanged.
Thus the uniform lower bound on the sum of squares, fourth power bound, control of the extra small multipliers and return to the original triangles all follow as in that proof.

In [the exterior interpolation](Yin_C_F0748_v1.md#interpolation) use the vector row estimate above, retaining every component at every chosen exterior column.
The singular count using one designated direction gives the same correction by linearity in the coefficient vectors.
The old parameters, rank gap, independent rows and support costs are unchanged with the new fixed dimension.
In particular that gap can be fixed before decreasing the positive fraction of designated sites, as in [the sublinear choice](Yin_C_F0750_v1.md#small).
The final [combination of violations](Yin_C_F0748_v1.md#omission) uses independent Gaussian weights on a fixed sample and is independent of the laws within the pairs.
This proves the last assertion.

## Current assessment

[Selected decision](#decision-component-observation-reviewed)

## Assessment history

### Decision component-observation-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:51 |
| status | open |
| reason | The proposed estimate uses the primary components for the ordinary lifts and a joint maximum for the ordered terminal images. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered observations](#statement) | Two correlated components with a common rotation, the first transfer, both terminal signs and the weighted exterior test. |
| argument | [Systems](#argument) | Coefficients in the three lists, including vanishing weights. |
| argument | [Gain](#gain) | Lifting the ordinary actions and each individual difference. |
| argument | [Entries](#records) | Whole-vector exposures, concentration, rectangular and table estimates. |
| argument | [Joint maximum](#both) | The actual profile direction with a lower count, selected from all labels. |
| argument | [Paths](#triangles) | Tensor covariance on simple paths and simultaneous omissions. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The singular sample question. |
| dependency | [ordered equations with arbitrary small diagonal entries](Yin_C_F0744_v1.md#statement) | The equations, diagonal and conditional paths at a prescribed level. |
| dependency | [first transfer](Yin_C_F0744_v1.md#first) | Scope of the first observation with an internal marker. |
| dependency | [two-sign estimate (8)](Yin_C_F0745_v1.md#all-signs) | Quantifiers for the second observation. |
| dependency | [terminal list (6)–(7)](Yin_C_F0745_v1.md#statement) | Ordered terminal lists in the original coordinates. |
| dependency | [weighted triangle estimate (3)](Yin_C_F0748_v1.md#statement) | Shape and conditions for the weighted maps on a fixed family of row sets. |
| dependency | [ordinary, phase and variation lists](Yin_C_F0744_v1.md#lists) | The three systems and the substitution at an observed row. |
| dependency | [limiting plane argument](Yin_C_F0744_v1.md#rank) | Dimension equality, the primary lifts and the source contradiction. |
| dependency | [the joint sign calculation](Yin_C_F0745_v1.md#profile-both) | Projecting the enlarged system and reading the separate phase components. |
| dependency | [augmented matrix and cut argument](Yin_C_F0744_v1.md#rectangle) | Capped inputs, singular count and the choice of a short interval. |
| dependency | [vector rectangular proof](Yin_C_F0710_v1.md#rectangular) | Array comparison allowing dependent components, with a negligible set of exceptional pairs. |
| dependency | [vector concentration estimate](Yin_C_F0710_v1.md#linear) | Uniform scalar concentration on whole vectors. |
| dependency | [full-vector row tests](Yin_C_F0710_v1.md#observation) | Interpolation, arbitrary coefficients and independent copies of the vector laws. |
| dependency | [direction selection and correction](Yin_C_F0726_v1.md#interpolation) | Retaining all vectors at each chosen site and correcting in one direction. |
| dependency | [the two-occurrence relation](Yin_C_F0726_v1.md#most) | Switching an earlier occurrence before expanding a marked prefix. |
| dependency | [three normalizations and separated signs (9)](Yin_C_F0745_v1.md#three-scales) | Ordered step and three successive normalizations. |
| dependency | [the path proof](Yin_C_F0748_v1.md#rank) | Singular count on weighted words including the possible reversal. |
| dependency | [the exterior interpolation](Yin_C_F0748_v1.md#interpolation) | Interpolating the exterior rows with prescribed coefficient spaces. |
| dependency | [the sublinear choice](Yin_C_F0750_v1.md#small) | Parameter order for retaining the initial recovery fraction. |
| dependency | [combination of violations](Yin_C_F0748_v1.md#omission) | A common omission with fixed enlarged bounds. |

### Decision component-observation-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:58 |
| status | proved |
| reason | The independent review verifies the extended source gain, joint direction selection and tensor covariance bound for paths. The marginal tail consequence is stated explicitly per retained row and for the entire array. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered observations](#statement) | Two correlated components with a common rotation, the first transfer, both terminal signs and the weighted exterior test. |
| argument | [Systems](#argument) | Coefficients in the three lists, including vanishing weights. |
| argument | [Gain](#gain) | Lifting the ordinary actions and each individual difference. |
| argument | [Entries](#records) | Whole-vector exposures, concentration, rectangular and table estimates. |
| argument | [Joint maximum](#both) | The actual profile direction with a lower count, selected from all labels. |
| argument | [Paths](#triangles) | Tensor covariance on simple paths and simultaneous omissions. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The singular sample question. |
| dependency | [ordered equations with arbitrary small diagonal entries](Yin_C_F0744_v1.md#statement) | The equations, diagonal and conditional paths at a prescribed level. |
| dependency | [first transfer](Yin_C_F0744_v1.md#first) | Scope of the first observation with an internal marker. |
| dependency | [two-sign estimate (8)](Yin_C_F0745_v1.md#all-signs) | Quantifiers for the second observation. |
| dependency | [terminal list (6)–(7)](Yin_C_F0745_v1.md#statement) | Ordered terminal lists in the original coordinates. |
| dependency | [weighted triangle estimate (3)](Yin_C_F0748_v1.md#statement) | Shape and conditions for the weighted maps on a fixed family of row sets. |
| dependency | [ordinary, phase and variation lists](Yin_C_F0744_v1.md#lists) | The three systems and the substitution at an observed row. |
| dependency | [limiting plane argument](Yin_C_F0744_v1.md#rank) | Dimension equality, the primary lifts and the source contradiction. |
| dependency | [the joint sign calculation](Yin_C_F0745_v1.md#profile-both) | Projecting the enlarged system and reading the separate phase components. |
| dependency | [augmented matrix and cut argument](Yin_C_F0744_v1.md#rectangle) | Capped inputs, singular count and the choice of a short interval. |
| dependency | [vector rectangular proof](Yin_C_F0710_v1.md#rectangular) | Array comparison allowing dependent components, with a negligible set of exceptional pairs. |
| dependency | [vector concentration estimate](Yin_C_F0710_v1.md#linear) | Uniform scalar concentration on whole vectors. |
| dependency | [full-vector row tests](Yin_C_F0710_v1.md#observation) | Interpolation, arbitrary coefficients and independent copies of the vector laws. |
| dependency | [direction selection and correction](Yin_C_F0726_v1.md#interpolation) | Retaining all vectors at each chosen site and correcting in one direction. |
| dependency | [the two-occurrence relation](Yin_C_F0726_v1.md#most) | Switching an earlier occurrence before expanding a marked prefix. |
| dependency | [three normalizations and separated signs (9)](Yin_C_F0745_v1.md#three-scales) | Ordered step and three successive normalizations. |
| dependency | [the path proof](Yin_C_F0748_v1.md#rank) | Singular count on weighted words including the possible reversal. |
| dependency | [the exterior interpolation](Yin_C_F0748_v1.md#interpolation) | Interpolating the exterior rows with prescribed coefficient spaces. |
| dependency | [the sublinear choice](Yin_C_F0750_v1.md#small) | Parameter order for retaining the initial recovery fraction. |
| dependency | [combination of violations](Yin_C_F0748_v1.md#omission) | A common omission with fixed enlarged bounds. |
| review | [Independent review](../audits/reviews/Yin_R_F0756_v1.md#finding) | Independent review of the ordered observations and exterior tests for correlated components. |
