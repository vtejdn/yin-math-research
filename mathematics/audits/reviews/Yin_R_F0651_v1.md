---
author: Yin
---

# Independent review of the weighted column estimate for a joint determinant

## Finding

At 2026-12-26T18:42 UTC I completed an initial isolated review for Yin of the whole statement and argument of [Yin_C_F0647_v1](../../claims/Yin_C_F0647_v1.md#statement), including both examples.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed candidate, its [declared inputs](../../claims/Yin_C_F0647_v1.md#decision-columns-candidate), the indicated [Axis B question](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) and the applicable rules.
I formed the finding without prior reviews, development discussions or author defenses.
I checked the cited fixed Claims at their stated uses, including the underlying arguments where the candidate changes the hypotheses.
I used the remaining results of those Claims as established inputs without reauditing all their earlier dependencies.

**I find the proof sufficient** for (4), for the extension from (1) to (6), and for (2) with single occurrences or under (5).
The deterministic subsequence option gives the conclusions along the same subsequence on which separation holds.
The evaluation uses the Moore–Penrose inverse of the specified realization, with eigenvalue weights \(1/(mn)\) and the affiliated free inverse with normalized channel trace.
The almost sure assertion permits arbitrary coupling across sizes.
I found one local equation reference to correct below and no unresolved mathematical step or missing substantive source at the reviewed scope.
This finding leaves open the availability of the prescribed directions for unrestricted repetitions and makes no Task completion assessment.

### The border, the inverse and the selected ideal

There is a row-number slip just after (3).
In the order \((u',c,r')\) of the [three groups](../../claims/Yin_C_F0628_v1.md#actions), undoing the channel changes in the [bordered equations](../../claims/Yin_C_F0621_v1.md#border) gives
\[
 Q^*u'-P_0c=f_1,\qquad M_zc-J_0r'=f_2,\qquad UV^*u'+Q^*r'=0 .
\]
Here \(f_1\perp K\) because each physical component of the projected source is orthogonal to the corresponding kernel images.
The first equation gives \(P_0c\perp K\).
It is the **last** equation in this order that gives \(V^*u'=0\) by applying \(\pi_K\) and using invertibility of \(\pi_K U\).
It then gives \(r'\in L_0\).
The border was in the first equation before the permutation.
Changing this reference alone preserves the proof.
The [middle solution](../../claims/Yin_C_F0628_v1.md#middle) now applies, and the final auxiliary component and the inverse filling both disappear under the stated test and source maps.
The [oblique projections](../../claims/Yin_C_F0639_v1.md#probes) have the prescribed ranges and polynomial norms by the [square Gaussian estimate](../../claims/Yin_C_F0624_v1.md#pencil), including the identity when the omitted dimension is zero.

The constant principal submatrix has nullity \(o(n)\) by summing diagonal nullities in triangular order and allowing the rank \(O(k)\) completion.
Here the [free criterion](../../claims/Yin_C_F0385_v15.md#statement) is used only for the constant strict tuples, and [singular convergence](../../claims/Yin_C_F0397_v1.md#weak) applies to the actual arrays.
The inverse sends the kernel of its active compression injectively into the kernel of that complementary submatrix.
All masks and oblique projections lose \(o(n)\) further dimensions by the [site schedule](../../claims/Yin_C_F0632_v1.md#sources).
If \(T_av=0\) for \(v\ne0\), the entire space \(v\otimes\mathscr F_a\) is lost, a contradiction.

Conjugation by the substitution sends the input algebra to the output algebra.
The conjugated selector and the output selector have strictly upper triangular difference, so killing either in the algebra makes the other a nilpotent idempotent.
This proves equality of the generated ideals after conjugation.
Both auxiliary matrix actions preserve the resulting space of maps from output to input, giving the factorization defining \(\mathscr W\).
Between two selected coordinates the reverse block obtained from the inverse substitution has nonzero scalar diagonal on the copies.
The [common units](../../claims/Yin_C_F0628_v1.md#units) permit multiplication by the forward block \(C_0=cI\) and inversion of the product in its input corner.
This gives \(C_0^{-1}\) in the reverse space, hence every pure common reverse unit without separating copies.

For (1) let \(G_{\rm diag}\) be the block diagonal of the selected minor \(G_1\).
The map \(C_1G_{\rm diag}^{-1}D_1\) belongs to \(\mathscr W\).
Its product with \(A\), restricted by the selected input projector, has matrix \(G_{\rm diag}^{-1}G_1\) there.
Its inverse is a finite sum in that corner, yielding \(W_0\) as claimed.
The columns of \(AC_1\) then span \(\operatorname{ran} A\) by the rank equality, so \(AW_0A=A\).
The subsequent matching uses only the ideal memberships and the two identities of (6).

### The two simultaneous prescriptions

For the stacked target \(\mathscr T=\mathscr W A\), idempotence of \(\mathscr I\) gives \(\mathscr I\mathscr T=\mathscr T\).
The normalized generators preserve this space, and the invertible substitution identifies it after amplification with the span of all coefficient images.
For a row killing all noise images, its drift action vanishes on the image of each normalized noise generator.
Preceding normalized drift factors only multiply the auxiliary row by matrix units, by the [drift identity](../../claims/Yin_C_F0626_v1.md#algebra).
The generating selectors lie in every power of the noise ideal, so the drift contributes no further image.
Transposition exchanges the two ideals and gives the second target of (7).

In the [one-sided scalar estimate](../../claims/Yin_C_F0626_v1.md#linear), the surviving input rows on the trace copies include those for \(\mathscr I\otimes M_l\).
The output rows are obtained by further multiplication by \(U_0^{-1}\).
Taking one auxiliary block and separating each sparse source by the least stretch therefore tests precisely \(\sum_\alpha\rho_{t\alpha}WAe_\alpha\).
A fixed basis controls the row on the entire target.
The [Gaussian enlargement](../../claims/Yin_C_F0631_v1.md#gaussian) preserves the separation from the omitted ranges, with the \(U\) columns on one side and the conjugated \(V\) columns on the other.

The extension of the [joint prescription](../../claims/Yin_C_F0631_v1.md#statement) requires identifying simple **quotients** of this restriction.
Some selected idempotent acts nontrivially on each such quotient by generation.
The [faithful representation argument](../../claims/Yin_C_F0631_v1.md#notation) therefore places it among the selected types, even when the restriction has other composition factors.
On the opposite side the [balanced observation](../../claims/Yin_C_F0631_v1.md#balanced) retains a spanning row orbit in every limit.
This gives strict expansion on its row kernel and the joint lower bound with the noises needed by the [localized inverse estimate](../../claims/Yin_C_F0631_v1.md#observability).
Here the possible factors come from the full transposed flag.
The restricted first system and the balanced second system have invertible substitutions, as required for the inverse repairs.

In [source transport](../../claims/Yin_C_F0631_v1.md#transport) the first-system variations on the exposed block have outputs in the noise image span just proved.
The annihilator of the sampled span thus kills those outputs, leaving the same independent equations and variable count.
The second observation still permits all solutions on the old rows.
In [input transport](../../claims/Yin_C_F0631_v1.md#inputs) the observation row supplements the noises on a disjoint cut, so no injectivity of the second noise stack alone is needed.
The [limiting equations](../../claims/Yin_C_F0631_v1.md#graph) give zero or surjective component maps by the dimension inequality on the first kernel and strict expansion on the second image.
The full span of the first noise images rules out a surviving noiseless factor.
On a surviving factor the pair law forces the first kernel to be fixed, and a proper equal subpair of the resulting quotient would violate strict expansion on its image.

For this strict quotient the [three-site comparison](../../claims/Yin_C_F0643_v1.md#separation) applies to possibly different types.
Reversal conjugates the product of the three phases, forcing signs since the limiting intertwiners are invertible.
A constant opposite factor would now make the quotient equivalent to constants away from the finite rank exceptions.
For the other factors, comparing through a common neighbor gives the same phase on the two noise products by reflection.
The two ratios of site maps thus intertwine the target tuple with itself, including its drift, so they are scalar.
The resulting phases contradict the stated pairwise separation, conjugating the minimizing phases on reversal.
For a single type this is precisely the [strict tuple test](../../claims/Yin_C_F0424_v1.md#statement) for the [original separation](../../claims/Yin_C_F0561_v1.md#statement).

The [fresh directions](../../claims/Yin_C_F0631_v1.md#fresh) consequently see both bases with their drift images.
The [common sample](../../claims/Yin_C_F0631_v1.md#pilot) and [derivative tables](../../claims/Yin_C_F0631_v1.md#tables) keep just the fixed sample parameters in the graph denominators.
Adjoining finitely many field generators and conjugates to this list costs \(O(\log n)\) in logarithmic monomial count.
After the [complementary equations](../../claims/Yin_C_F0631_v1.md#rank), solving one coordinate per axis introduces at most \(2d^2-1+r_0+m_0\) variables per changed site, leaving a gain of at least one.
Triangularity gives the needed \(o(n)\) nullity, and the [precision](../../claims/Yin_C_F0631_v1.md#precision) absorbs the fixed basis costs.
For (8) the sparse drives in the two systems have conjugate edge weights, while the coefficients of the axes are the same complex scalars.
Transposing the second target gives \(AW'\), with no conjugation of the level.

### Site lists, primary sampling and cancellation

The multiplier \(C_bB_b^{-1}D_bA\) fixes \(D_bA\) on the right, and \(C_bB_b^{-1}C_{b,k}^{\mathsf T}R'\) recovers \(C_{b,k}^{\mathsf T}R'\).
The output multipliers give the corresponding identities for \(AC_b\).
Membership in every noise power gives these rows on the [last quotient](../../claims/Yin_C_F0632_v1.md#observations) of the [minimal system](../../claims/Yin_C_F0622_v1.md#statement).
For the minus sign the inserted vector in each trace copy is a sum over all left probes with the specified weights.
Applying the same word in every copy therefore keeps their coefficients together.
The [two ranges](../../claims/Yin_C_F0623_v1.md#spread) give (10) as in the [relative estimate](../../claims/Yin_C_F0637_v1.md#relative).
The masked columns vanish on the first range, cost \(o(n)\) lost rows in the second and fit the initial omitted interval for the upper vector test.
The recurrence loss \(e^{O((\log n)^2)}\) and the polynomial projection cost are smaller than the gain in (10).

For (11) the net costs \(\exp(4m_bw+O(1))\), while all \(u\) misses cost \(\exp(-2uw+O(\log n))\).
The chosen \(u\) leaves a summable margin.
At each primary site the new normalized row has distance at least \(e^{-(\log n)^3}\) from its predecessors until rank is attained.
This proves the isometry determinant bound also for deficient ranks, with empty selection at rank zero.
One good site per column in (10) bounds the extra rows through that isometry.
Separating the probe components of the ordinary rows only after this step and using (11) controls all \(T_b\) rows by (12).
For disk continuation the maximum of the whole vector of minors has the [dimension-independent oscillation bound](../../claims/Yin_C_F0500_v1.md#oscillation).
The selected full minor is within \(e^{O(w)}\) of the disk maximum at the chosen point.
Submean and row replacement give the indicated costs off relative area \(O(w/g)\).
The [height deficit](../../claims/Yin_C_F0637_v1.md#heights) divided by \(w\) saves \(n^{-3/2000}\), sufficient for the polylogarithmic probe count.

The [ordinary omission](../../claims/Yin_C_F0502_v1.md#ordinary) uses diagonals and edges touching the reserved interval.
The [two cuts](../../claims/Yin_C_F0633_v1.md#primary) consequently retain the [product marks](../../claims/Yin_C_F0441_v1.md#statement) after exposing the exterior, Gaussian lists and candidates.
Absence of the letter from \(Q\) fixes the kernel projections, and the prescribed vector is fixed before exposing any marked off-diagonal entries.
At each step at most \(2|\mathcal A|2^{m'H_*}\eta_0 n<n/100\) centers are lost to the rank tests on earlier corners.
The [one-block degree bounds](../../claims/Yin_C_F0637_v1.md#cube) leave at least \(n/5\) centers of degree at least \(b_n/50\) before that loss.
Avoiding prior neighbors costs only \(O((\log n)^4)\) marks by the maximum degree bound, leaving more than \(10^{-3}n b_n\) designations.
The [cube theorem](../../claims/Yin_C_F0442_v1.md#statement) gives exactly the exponent \(B_j\) on the remaining product.
Each earlier rank test concerned the entire configuration, so every final corner inherits its own successful choices.
The simultaneous primary change has rank at most \(2dH_*\).
The [grouping estimate](../../claims/Yin_C_F0624_v1.md#selection) thus applies to the same cofactor list on all corners.
Pigeonholing the grouping and base costs a fixed factor before using the secondary product.

Restrict all first equations and the extra row to each site's axes.
Recovery in \(\widetilde S_b^+\) gives \(Mx_i=\sum_jW_jAx_{h_j}\), and recovery in the concatenated minus rows gives \(y_{r,i}N=\sum_j y_{r,h_j}AW'_j\) with the same \(W'_j\) for every \(r\).
Multiplication by \(A\) on the indicated sides gives (13).
The resulting \((1,X)\) costs at most \(e^{g/100}\) and evaluates to one on the prescribed row, proving (14) with exceptions allowed to vary with that row.
In the [mixed derivative](../../claims/Yin_C_F0636_v1.md#statement) the second prescription makes the factors \(AC_aD_aA\) in block \(j\) and zero.
The two leaf terms cancel by (13), leaving the leading row at the original member.
The [polynomial choices](../../claims/Yin_C_F0636_v1.md#choices) use bounded products after clearing denominators, so one finite list works for every change at the center.

Label each alternative by its own second-axis tests before proposing a change.
All permitted deletions form a fixed finite union.
The [ordered packets](../../claims/Yin_C_F0497_v1.md#statement) and [prescribed-coordinate estimate](../../claims/Yin_C_F0635_v1.md#statement) have combined exceptional probability smaller than the retained mass.
Subtracting the two tests uses the same kernel and costs at most \(6n\) after division.
The \(4\vartheta n b_n\) distinguished marks leave at least half successful off additional relative area \(4\epsilon_2\).
The common denominator is \(\Delta^3\), and the real parameter \(-t-9g\) gives \(e^{t+19g}\) with no sign constraint.
In the [grouped spaces](../../claims/Yin_C_F0635_v1.md#fixed) only the discrete coefficients enter the span, giving \(\exp(O(n\log n))\) possibilities per pair before the right probes.

### Transfer, moving projections and convergence

Integrating the \(n^{-6}\) bound with goodness imposed and using the eventual simultaneous tests discards disks of total area tending to zero.
Counting failures over probes on each remaining disk loses at most \(2\epsilon\) relative area for a successful half.
At a fixed level the small-ball cost \((ne^{-36g})^{h_n}\) proves (18) uniformly over all individual pairs and rows.
This uses independence before choosing a successful list.

In (20) the observation on the \(m_a\) copies is fixed by a multiplier in every power of the noise ideal.
It annihilates the common noise kernel of the minimal system, on which the observation must be injective by minimality.
Thus this kernel is zero and there is no polynomial contribution from eliminated coordinates.
For the [sparse forcing test](../../claims/Yin_C_F0639_v1.md#forcing), killing the projection onto \(V'\) costs at most \(\dim V'\) additional conditions.
Supports in \(O_1\) of size \(H_n+1=o(m_n)\) miss the reserved rows in the first range and fit with the largest sites in the second.
The recurrence gives \(e^{41g}\) on these inputs.
The logarithm of the Cauchy–Binet loss is \(O((H_n+1)\log n)=o(g)\).
In each channel the selected coordinate span meets the subspace of codimension at most \(H_n\) in a unit vector.
Projecting its equation off \(\mathcal J\) and using the [ordinary norm](../../claims/Yin_C_F0495_v1.md#exterior) bounds the corresponding column of \(C'\) by \(e^{42g}\) independently of \(\|\theta\|/\sigma\).
The [reconstruction](../../claims/Yin_C_F0622_v1.md#reconstruct) uses independent Gaussian columns at the initial omitted indices and none of the tested right probes.
Keeping all channel matrix units before applying \(P_X^*\) gives (19) with the stated level-independent dimensions.

The [recovery choices](../../claims/Yin_C_F0639_v1.md#return) can be frozen for each possible pair.
Intersecting at most \(m_a\) small singular subspaces and expanding the remaining \(T_a\) rows gives (22), since the common physical projection commutes with the multiplicity Gram identity.
The extra dimension in (21) is \(O(k_n n^{0.16})\).
For the [many-probe step](../../claims/Yin_C_F0639_v1.md#many) the logarithmic costs of the frames, meshes and subsets are \(O(n\log n+h_ng+k_n)\), negligible against \(k_ng\).
Match the leading coordinates for just one successful \(E_j\) and bound the residual in its tail.
Every matched probe is bounded after the final projection because its own space is contained in \(E_*\).
No independence of \(E_*\) from these probes is used.
The two levelwise failures are summable after area integration and Markov's inequality, so [exhaustion](../../claims/Yin_C_F0507_v1.md#columns) gives (4).

Expanding a unit multiplicity vector in (5) now costs \(e^{o(n)}\), giving the same bound on \(\|PZP^{-1}\|\).
The [fixed cutoff](../../claims/Yin_C_F0639_v1.md#statement) survives summing both exceptional spaces.
The perturbations commute with \(P\), and only boundedly many eigenvalue factors can contribute.
The [logarithmic cutoff](../../claims/Yin_C_F0632_v1.md#statement) instead costs \(O(\log n)\) factors under the stronger hypothesis.
In either case the normalized log maximum tends to zero in area.
Its [centered bounds](../../claims/Yin_C_F0506_v1.md#limit) first bound the unit disk means by tightness and then give uniform integrability, so those means tend to zero as well.
The [joint comparison](../../claims/Yin_C_F0628_v1.md#statement) yields (2), including the empty maximum convention.

### Examples

In the triangular example a coordinate line gains a transverse drift image and every other line has both coordinate images under the noises.
The two unit noises sum to identity, so the drift trace after normalization excludes constant equivalence.
The different active sets exclude a cross signing, and letter 3 supplies rank two and a full unit deficit per ordered pair on each self test.
The isolated-axis count has mean asymptotic to \(n/\log n\) and total conditional variance at most \(2nb_n\).
The displayed exponential estimate therefore gives a summable lower tail.
Compression of \(W_2\) to \(K_1\) is almost surely invertible conditionally, forcing \(y=0\) in the kernel equation and \(y\ne0\) for the stated source.
This verifies the coupling through \(Q^\dagger\).

In the [rotating example](../../claims/Yin_C_F0627_v1.md#repetition), the substituted middle inverse restricts to \(-I_2/z\) on the active block.
The two idempotents already have the required middle coordinates.
In the [active inverse](../../claims/Yin_C_F0628_v1.md#example), \(v_tu_t=0\) leaves just the first-order spike of rank at most \(\lfloor\sqrt n\rfloor\) in the physical factor.
Subtracting any multiple of \(Tw\) from \(Tu\) leaves a first component differing from \(H_1\) by at most that rank.
On a bounded disk, \(n-o(n)\) singular values of \(H_1\) stay bounded below by the semicircle count and rank comparison.
Off the strip \(|\operatorname{Im}z|<1/n\) its Hilbert–Schmidt norm has polynomial growth.
The resulting inverse sine bound controls the inverse norm in (5) up to a factor \(\sqrt2\), since \(T^*T=P_a^2\).
The strip has vanishing area, and the argument is independent of the spike amplitude.
In the final two-dimensional test the standard columns both have norm \(\sqrt{(1+H^2)/2}\) while the indicated eigenvector has image of norm one.
This only exhibits the conditioning issue for a general metric.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0647_v1.md#statement) | All hypotheses, (1)–(6), both examples and the stated limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0647_v1.md#argument) | Whole argument including the preliminary inverse, criteria, selected ideal, subsequent estimates and final compression. |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_F0647_v1.md#probes) | Border orientation, rank and oblique compression. |
| [Finding](#finding) | [Input lists](../../claims/Yin_C_F0647_v1.md#frames) | Prescribed data, allowable selections and both cutoff inferences. |
| [Finding](#finding) | [Selected action](../../claims/Yin_C_F0647_v1.md#support) | Reverse common units and sufficiency of (1) for (6). |
| [Finding](#finding) | [Two orientations](../../claims/Yin_C_F0647_v1.md#prescription) | Target modules, transports, pairwise signs and interpolation. |
| [Finding](#finding) | [Site observations](../../claims/Yin_C_F0647_v1.md#pivots) | Arbitrary linear combinations, quotient rows and masked probes. |
| [Finding](#finding) | [Primary sites](../../claims/Yin_C_F0647_v1.md#sampling) | Simultaneous row spans, Gaussian lower bound and minor comparison. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0647_v1.md#mixed) | Common first equations, prescribed second responses and cancellation. |
| [Finding](#finding) | [Disk](../../claims/Yin_C_F0647_v1.md#disk) | Heights, measurable menus and the probability with goodness imposed. |
| [Finding](#finding) | [Cubes](../../claims/Yin_C_F0647_v1.md#cubes) | Repeated designation, retained mass and fixed cofactor list. |
| [Finding](#finding) | [Secondary cut](../../claims/Yin_C_F0647_v1.md#secondary) | Alternative labels, kernels, common pool and prescribed coordinate. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0647_v1.md#transfer) | Area losses, fixed-level small-ball bound and scope of (19). |
| [Finding](#finding) | [Forcing](../../claims/Yin_C_F0647_v1.md#forcing) | Survival of the observation, sparse channel estimate and recovery. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0647_v1.md#assembly) | Moving projections, Gram identity, many probes and exhaustion. |
| [Finding](#finding) | [Triangular example](../../claims/Yin_C_F0647_v1.md#example) | Strict types, growing nullity and off-diagonal coupling. |
| [Finding](#finding) | [Repeated example](../../claims/Yin_C_F0647_v1.md#spike) | Coordinate choice, spike rank and conditioning of the frame. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_F0647_v1.md#limits) | Fixed-list restriction and the two-dimensional conditioning example. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope and normalization of the rational-expression question only. |
