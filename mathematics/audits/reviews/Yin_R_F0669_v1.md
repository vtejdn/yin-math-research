---
author: Yin
---

# Independent review of the two series terms for eventual exactness

## Finding

Review date 2026-12-26T20:44 UTC.
Yin is the record author.
A separate agent uninvolved in proof development reviewed the [fixed candidate](../../claims/Yin_C_F0665_v1.md#decision-series-candidate) of 2026-12-26T20:36, including its whole argument, the stated Task scope and the fixed inputs below.
The agent received no development discussion, author defenses or prior review conclusions and consulted no earlier review.

**Verdict.** I find the one-size estimate (1), the three universal criteria, the logarithmic endpoints and the stated implication for weak Brown convergence established.
I found no mathematical gap requiring repair.
The quantifiers are essential.
For each fixed model and pencil, the upper bound yields almost sure eventual exactness under every coupling when the relevant series converges.
Divergence permits a model with independent sizes and infinitely many failures almost surely.
This gives no converse for an individual model and no common event over all pencils.
The review covers this bounded free inverse result within Axis B of F0012 v4 and makes no Task completion judgment.

### Allowances in the deterministic results

I checked the larger border in the proofs of the affine and infinite product criteria.
In the first differential count, a zero surviving span would give a small nonempty support of the generic vector.
Expansion provides more than \(q\) times its size in distinct neighbors outside that support and the pivot set.
Choosing one nonzero crossing column per such neighbor gives independent columns even modulo \(\operatorname{im} F_0\), since \(F_0\) has full column rank on \(P_0\).
This exceeds the rank available from the differential on the support.
For a positive proper span the contradiction gains only the additive \(s=o(N)\).
Once the surviving span is full, the deficit outside \(P_0\) is at most \(a_0=c'-r\), since the equation defining \(X\) can be solved on \(P_0\).
The initial \(a_0<\beta N/4\) and \(|P_0|=o(N)\) suffice for the component and deficient-neighbor counts.
Expansion excludes \(P_0\) already, so the component estimate charges only \(a_0\) further missing sites and gives \(c\le h+a_0/2\), hence \(a_0,c\le2h\).
In particular the reference equations still have the required independent sites and enough neighbors at every omitted site.

In the gradient estimate the cost is at most \(a+c+2f+2s+q|T|\), with \(a=f+a_0\) and \(f\le s\).
For the left kernel comparison \(|T|=O((|P_0|+2h)\log N)\).
Even at \(s,|P_0|\le N^{3/5}\) this gives \(o(N^{2/3})\).
The comparison on a positive proportion of the sites requires only sublinear rank, and the recovery by the constant relations or by an existing family uses the same reference equations.

For varying slopes the lower and upper differential bounds both contain \(qN-f\).
Their difference leaves at most \(2c_{\rm lin}\) active curved positions, hence at most \(8qN/b<\beta N/4\) extra sites to omit initially.
The bounded count then gives \(c_{\rm lin}\le4h\), with at most \(q-1+12h+a_*\) incident curved positions per color, within budget.
Changing one frozen position costs at most \(4q\) additional rank, so \(2s+4q<N^{2/3}\) eventually.
This verifies the extension for a product of infinite sets with the stated projection hypotheses.
The later attachment arguments are checked separately below, since they use larger sets and allow coincidences.

### Sampling and conditioning

The strict flag is available by free injectivity, and the exclusion for odd blocks applies to the original boundedly invertible free pencil.
A union bound over the fixed factors suffices even though factors use the same entries.
The case \(\theta_n>\sqrt n\) is immediate.
Otherwise capping \(p_n\) at \(3\log n/n\) gives \(\log n/3\le np\le3\log n\) eventually and adds at most \(2n^{-2}\) to \(\theta_n\).
The atomless restriction can supply mass \(p\) at every position independently.
The determinant has degree at most \(2q\) in the two real coordinates of one entry.
The monomial cell test therefore gives equivalence up to a null set between singularity and a product identity, before fixing the potential values within cells.
The same draws work simultaneously for the finitely many masks at this size.
This order permits use of realized entries in moment bounds while keeping the full infinite sets for the algebraic tests.

The largest core is unique by closure under unions.
Given both internal graphs and the crossing counts, the existence of an enlargement by \(U\subseteq Z\) depends only on the counts plus degrees within \(U\).
Thus the crossing groups remain independent uniform samples of the given sizes, even after fixing all advance draws.
The distance, norm and rank successes enter by bounding subsets of these samples.
Conditioning further on success could invalidate the slot probabilities, and the proof avoids that conditioning.

For \(a=C_*n^\sigma\theta/n\), the estimate (5) follows by choosing \(d\log(4e/d)<\sigma\) with \(d\) sufficiently small.
The fixed shift of the binomial size by up to 110 and the rounding of \(k\) preserve the bound.
Then \(na=O(n^{0.51})\), giving the stated \(O(n^{-4})\) tail by the hundredth falling factorial.
The tests for the three degrees outside a connecting tree are independent, including for different colors at a repeated center.
The ratio of \(n(\log n)^{12}a^3\) to \(\theta^2/n\) is \(O(n^{3\sigma-1}\theta(\log n)^{12})=o(1)\).
Without such triples every deleted site has lost at most two previously low neighbors, so it too has a low color.
The same exclusion forces the graph on \(Z\) to be a matching with isolated vertices, and any site with two low crossing counts must be isolated within \(Z\).
Two zero counts there cost at most \(O(n(\theta/n)^2)\).

The labeling bound uses only the core degree bounds and the overlap of the label sets.
For the rank test the mark count is of order \(n\log n\), so \(bn\) deletions are eventually below one tenth of the count and the logarithm of the interpolation dimension is \(O(n\log\log n)\).
Extension by zero passes the test to every indicated induced graph.
After losses of at most \(6+a_*+b\) neighbors per part and color, a failed expansion on \(v\) vertices would force at least \(d_0 v\log n/4\) edges within \((L_{\rm exp}+1)v\) sites.
This contradicts the small-set bound, including on the overlaps.

### Drift errors and exceptional sites

In (7) the three contributions to the expected count on \(\mathcal D\) are bounded by constants times \(na^2\), \(n\Delta_n a\) and \(n^2a^2 n^{2\kappa-1}\).
The last estimate tests the two degrees away from their mutual edge before using its unconditional second moment.
Here \(2\sigma+2\kappa<1/5\).
For \(P_2\), the diagonal and off-diagonal failure costs are bounded by \(O(n\Delta_n a^2)\) and \(O(n^2a^3 n^{2\kappa-1})\), respectively.
The latter divided by \(\theta^2/n\) is \(O(n^{3\sigma+2\kappa-1}\theta)=o(1)\).

A zero crossing count at a site of \(I\) allows one internal neighbor.
Its extra cost relative to isolation is \(O(npa)=o(1)\).
For two sites of \(I\), ignoring the mutual edge leaves at most two distinct external exceptional neighbors by the matching property.
The tests away from the specified vertices, together with the required external edges, cost \(O((\theta/n)^2(1+npa+(npa)^2))\) independently of all entries on the mutual edge.
This proves (8) even if that edge is present in the mask.
It avoids the loss \(n^{2\kappa}\) for large entries on \(I\times I\).

For small entries, condition on the masks alone and use the whole residual matrix on \(Z\).
Its truncated mean has row sums \(O(t(\sqrt{p/n}+n^{\kappa-1}))=o(1)\) in absolute value.
In the centered trace moment of order 48 a contributing walk on \(l\) distinct edges uses at most \(l+1\) vertices, and each edge occurs at least twice.
The exponent of \(n\) in the resulting bound is at most \(11/20-9l/20-(24-l)/6<-3\) for \(l\ge1\).
The change to actual truncated entries on a matching costs at most \(2n^{-\kappa}\) per color in norm.
Only then is the matrix compressed to \(A\), allowing the choice of \(A\) to depend on the entries.
For (9) the full sample estimates remove at most \(n/8+n/5\) sites before omitting \(Z\), leaving at least \(m/3\) and a squared Hilbert–Schmidt bound \(O(m)\) except with exponentially small probability on the retained size range.
These bounds require no rate in diagonal truncation.

### The common family and usable slots

For \(t=0\) the unbordered criterion and a site close to the drift exclude an identity by the odd-block test.
Otherwise a positive designated count exists at every site of \(P\).
The distance exclusion allows only one other low center to compete for any candidate within distance two of a given center.
Each center accounts for boundedly many choices, while \(k\) tends to infinity.
Thus the three disjoint lists exist, each core site has at most two neighbors in \(V\), and the list bounds fit \(a_*=8(g+1)\).
The pivot and border sizes are \(O(t)=o(m^{3/5})\).

On the enlarged border the leading list equations kill the coordinates on \(V\) and test all high-count colors on \(Z\).
On this supported subspace each designated variable occurs in just one orientation.
Scaling the designated coefficients and dividing the rows on \(V\) by the same factor forces the additional noise constraints in the limit.
These kill the coordinates on \(P_1\) and leave only the \(U_i\) on \(A\).
The drift is injective there by strict expansion on a line, with the scalar single-color exception excluded by (4).
The same reasoning applies to the transpose.
There are finitely many omitted colors, so (6) suffices uniformly for both tests.
Conjugating the opposite minor gives simultaneous nonzero polynomial tests in the same oriented variables.
Distinct list rows and disjoint lists permit the same argument for all three lists.
An untouched list after removing any two regular sites gives both projections, including the case of empty lists and invertible within-border matrix.

When three disjoint designated sets cannot be found and \(P\ne\varnothing\), their maximal disjoint union meets every surviving choice and has size at most \(2|P|\).
Together with designated coincidences this costs \(O(|P|^2/m)\).
Otherwise three disjoint sets cover every core edge by their complements, or \(P\) is empty and the whole core is already available.
Comparison uses the same core lines and constants on each overlap.
Each of the three deleted sets costs at most two neighbors per vertex and color in the fixed core graph, even if the corresponding crossings differ.
The families agree after one normalization, and restoring one set costs at most \(2qt\) rank beyond \(4qt\).

Hermitian reflection transports each noise product by phases and yields its transpose sign.
The positive definite matrix \(\sum_j B_jB_j^*\) bounds the normalized site norms above and away from zero.
Compression of \(K\) to \(C_0\) and trace norm duality give a minimizing diagonal defect \(O(\sqrt{t/m})\).
Taking the drift tolerance to zero in the compactness argument yields an invertible signed limit, since every coefficient maps the transpose kernel into the kernel of equal dimension.
This excludes odd \(q\), forces even rank of \(D\), and bounds the inverse at the minimizing site uniformly for sufficiently small fixed tolerance.
The phase-invariant sum of the products times their adjoints transfers that bound to all sites.
This choice precedes the final choice of \(\eta\) in (6).

At fixed data the family can be chosen from the finite collection of all surviving choices before counting realized slots.
The same holds for \(R\) of rank at most \(8qt\).
For \(r\) slots within one group, all remaining slots would be usable if they missed the exposed endpoints and a basis on their complement, since sampling within that group forbids repeats.
On failure of all \(r\), one can therefore expose a hit and repeat with a new basis.
Counting the \(r!\) possible orders before applying the conditional probability bounds avoids a bias from choosing a hit.
This proves (12) even when other groups collide.
The low-count contribution, including coincidences, is \(O(n^{-9/20}\log n\,\mathbb E[\mathbf1_{\mathcal D}|P|])=O(e_n)\).
The high-count contribution is \(O(n^{-61/20}(\log n)^8)=O(n^{-2})\).
These estimates bound finite counts pointwise and require no measurable selection of a family.

### The two parities

For the full core, the usable endpoints give the two pivot ranks by the same scaling test, after excluding the default value at each chosen slot.
The previously obtained family satisfies the second affine alternative since \(6qt<m^{2/3}\).
Uniqueness therefore gives (15) for that family and generic nullity one.
With \(f=\dim\ker H\), row rank gives \(\dim X=qm-f\), and column rank and (15) give \(SF(\ker H)=X^\perp\).
Consequently a vector in the kernel of the alternating form on \(X\) lifts to the full kernel by cancellation in \(SF(\ker H)\), and the projection is injective.
Over the function field the form has nullity one, forcing odd \(f\).

Corrections outside every crossing endpoint ensure \(Kx=G^\circ x=(S F^\circ)^{\mathsf T}x=0\) without altering any crossing variable contribution.
The selected endpoints occur only once, giving the factor \(\overline{c_{ij}}/c_{ij}\) in \(J\) with the transpose pairing.
For (17) surjectivity modulo \(\operatorname{im}D\) follows by taking annihilators, and \(J^{(i)}\) is injective on \(\ker D\).
The two nonzero determinant polynomials in \(T_i\) can be met simultaneously.
Compactness gives a finite set of choices with uniformly bounded inverses, also allowing \(f_0=0\).
The second equations force \(y_{P_1}=0\), so the only perturbation needing a norm bound is on \(A\times A\).
With (6) the augmented map is invertible.
Its second output parametrizes the subspace with first output zero, on which (16) gives an alternating map to \(z\) of even order.
Its kernel corresponds bijectively to \(\ker H\), forcing even \(f\) for the very same \(H\).
This contradiction finishes (1) after summing over the fixed blocks and undoing the cap.

### Divergence, endpoints and the planar implication

For the lower examples \((\theta'_n)^2/n\asymp w_n=\min(1,\theta_n^2/n)\), and the omitted sizes \(p'_n>1/2\) contribute summable terms.
For the two-color example the creation and adjoint columns have lower norm \(\sqrt2\) and upper norm one respectively, giving the positive Schur complement bound.
Faithfulness transfers the bound from the free law.
Two distinct doubly isolated sites share two zero tests, giving the factor at most four in the second moment.

For \(x-3\) with zero diagonals, the normalized variance contributions are \((1-9\alpha_n)/n\) and \(9\alpha_n/n\).
The continuous part is uniformly small and the raw second moment in the large atoms tends to zero.
The increments of \(\sqrt{1+\sum_{l=2}^n w_l}\) are at most \(20\alpha_n w_n\).
The isolated-pair mean is comparable to \(\alpha_n w_n\) since \(r_n/(1-p'_n)=1-O(1/n)\).
Overlapping distinct pairs are incompatible, and four shared zero tests give a bounded factor for disjoint pairs.
Thus the failure probabilities have divergent sum whenever the quadratic series diverges.

If only the linear series diverges then \(\theta_n=o(\sqrt n)\), so no lower clipping is needed eventually.
On retained sizes the centered diagonal construction has total normalized second moment \(nu_n\), truncated average \(u_n/9\) and mean count \(\theta_n u_n/18\) for positive marks at isolated sites.
The second moment bound gives a constant times the minimum of this mean and one, still with divergent sum.
The unused sizes may have zero diagonals.
These constructions satisfy (L-off), including under the stronger diagonal hypothesis.
Independence across sizes makes the probability of avoiding all failures in a tail at most the exponential of minus the divergent tail sum.
Conversely the union bound on tails proves sufficiency under any coupling by (1).

The raw moment bound uses \(u_n=1/n\), and zero diagonals use \(u_n=0\).
The asymptotic \(\theta_n\sim(\log n)^{-c}\) in the claimed window gives the thresholds \(1\) and \(1/2\), with divergence at equality.
With (L-off), \(\Delta_n\to0\) supplies truncation in each color and bounded free invertibility supplies injectivity.
The fixed planar result on sizes of exact evaluation therefore gives the stated full-sequence weak limit.

**Source scope.** I checked the fixed project inputs at their cited uses, including the proof estimates changed by the larger border and the modified sampling and parity arguments.
The labeling step uses the [recorded local lemma application](../../claims/Yin_C_F0598_v1.md#sampling) with the same disjoint-variable independence and \(O(\log^2 n)\) overlap.
I found no unresolved source issue at these interfaces.
I relied on the unchanged project results, including the free exclusion and the planar theorem, without conducting new reviews of their full upstream proofs or of external source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0665_v1.md#statement) | All hypotheses and conclusions, including uniformity, coupling quantifiers and logarithmic endpoints. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0665_v1.md#argument) | Whole argument from the enlarged border through the sharpness examples and planar consequence. |
| [Finding](#finding) | [Core](../../claims/Yin_C_F0665_v1.md#graph) | Mask representation, deletion, exceptional graphs and conditional crossing law. |
| [Finding](#finding) | [Graph estimates](../../claims/Yin_C_F0665_v1.md#graph-tests) | Uniform rank, expansion, connectivity and allowed losses. |
| [Finding](#finding) | [Drift approximation](../../claims/Yin_C_F0665_v1.md#trim) | Equations (6)–(9), including two possibly adjacent sites and residual truncation. |
| [Finding](#finding) | [Common family](../../claims/Yin_C_F0665_v1.md#regular) | Designations, both pivot ranks, overlaps, phase transport and inverse bounds. |
| [Finding](#finding) | [Usable neighbors](../../claims/Yin_C_F0665_v1.md#selection) | Column span, exposure order and unconditional cost in (14). |
| [Finding](#finding) | [Parity](../../claims/Yin_C_F0665_v1.md#parity) | Fixed border, both alternating forms and uniform perturbation in (17). |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_F0665_v1.md#sharp) | All lower examples, variance normalization, summability and endpoints. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off) and diagonal conditions. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Bounded free inverse tier and weak limits for each fixed realization. |
| [Finding](#finding) | [Earlier estimate](../../claims/Yin_C_F0606_v1.md#statement) | Comparison of ranges and one-size bounds. |
| [Finding](#finding) | [Planar theorem](../../claims/Yin_C_F0592_v1.md#statement) | Weak Brown convergence along exactly defined sizes for fixed input and realization. |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0601_v1.md#statement) | Pivot hypotheses, alternative with an existing family and generic nullity. |
| [Finding](#finding) | [Infinite products](../../claims/Yin_C_F0602_v1.md#statement) | Projection, deletion tolerance, real lines and symmetric rank bound. |
| [Finding](#finding) | [First count](../../claims/Yin_C_F0601_v1.md#first) | Sublinear border and deficit outside the pivot set. |
| [Finding](#finding) | [Gradient](../../claims/Yin_C_F0601_v1.md#gradient) | Rank loss with a logarithmic degree bound and uniqueness on large subsets. |
| [Finding](#finding) | [Variable slopes](../../claims/Yin_C_F0602_v1.md#argument) | Cancellation of the border deficit and comparison after freezing. |
| [Finding](#finding) | [Strict flag](../../claims/Yin_C_F0385_v15.md#blocks) | No shrunk subspace and reduction to finitely many square factors. |
| [Finding](#finding) | [Component sampling](../../claims/Yin_C_F0603_v1.md#argument) | Thinning and independent residual and cell draws. |
| [Finding](#finding) | [Free exclusion](../../claims/Yin_C_F0598_v1.md#domain) | Odd-block obstruction under bounded free invertibility. |
| [Finding](#finding) | [Conditional identity](../../claims/Yin_C_F0606_v1.md#argument) | Order of cell testing and drawing potential values. |
| [Finding](#finding) | [Monomial cells](../../claims/Yin_C_F0600_v1.md#marginals) | Determinant degree and null sets for product identities. |
| [Finding](#finding) | [Low degrees](../../claims/Yin_C_F0603_v1.md#low) | Fixed deletions in the binomial tail. |
| [Finding](#finding) | [Uniform graph estimates](../../claims/Yin_C_F0603_v1.md#graphs) | Label counts, constants and small-set density. |
| [Finding](#finding) | [Unbordered graph hypotheses](../../claims/Yin_C_F0600_v1.md#argument) | Deterministic conditions and edge deletion budget. |
| [Finding](#finding) | [Labeling argument](../../claims/Yin_C_F0598_v1.md#sampling) | Recorded local lemma application, overlap and degree hypotheses. |
| [Finding](#finding) | [Two-sample count](../../claims/Yin_C_F0598_v1.md#sampling-rank) | Interpolation dimension versus number of marks. |
| [Finding](#finding) | [Graph conditions](../../claims/Yin_C_F0598_v1.md#graph) | Component bounds after omissions and nonbipartite colors. |
| [Finding](#finding) | [Core subset](../../claims/Yin_C_F0606_v1.md#bounds) | Squared Hilbert–Schmidt bound before relaxation and survival after deletions. |
| [Finding](#finding) | [Unbordered criterion](../../claims/Yin_C_F0600_v1.md#statement) | Identity exclusion for an empty border. |
| [Finding](#finding) | [Missing color](../../claims/Yin_C_F0605_v1.md#argument) | Injectivity on both common kernels. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#pairs) | Duality, joint noise kernels and image span. |
| [Finding](#finding) | [Pivot orientations](../../claims/Yin_C_F0602_v1.md#pairing) | Conjugated minors, independent infinite sets and projections. |
| [Finding](#finding) | [Overlaps](../../claims/Yin_C_F0602_v1.md#overlap) | Gluing and rank upon restoring sites. |
| [Finding](#finding) | [Drift comparison](../../claims/Yin_C_F0605_v1.md#family) | Compactness with the modified Hilbert–Schmidt estimate. |
| [Finding](#finding) | [Kernel argument](../../claims/Yin_C_F0598_v1.md#uniqueness) | Invertibility at zero defect and phase comparison. |
| [Finding](#finding) | [Core form](../../claims/Yin_C_F0605_v1.md#core) | Projected kernel and its nullity. |
| [Finding](#finding) | [Border equations](../../claims/Yin_C_F0605_v1.md#equations) | Default cancellation and reflected scalar differences. |
| [Finding](#finding) | [Border form](../../claims/Yin_C_F0605_v1.md#parity) | Augmentation on sites with one omitted color and even nullity. |
| [Finding](#finding) | [Creation operators](../../claims/Yin_C_F0376_v12.md#original) | Stacked lower bound for two free semicirculars. |
| [Finding](#finding) | [Marked isolation](../../claims/Yin_C_F0606_v1.md#consequences) | Single shared edge and adaptation to centered diagonals. |
