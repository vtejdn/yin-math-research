---
author: Yin
---

# Independent review of the reduction from a triangular system to one signed pair

## Finding

An isolated agent outside proof development reviewed [the statement](../../claims/Yin_C_F0674_v1.md#statement) and [the entire argument](../../claims/Yin_C_F0674_v1.md#argument) of the 2026-12-26T21:51 candidate on 2026-12-26T21:58 UTC.
The initial review used the fixed candidate, the indicated Task scope and the fixed inputs below, without development discussions, author defenses or other review findings.

**Verdict.** The implication from (3) to (4) holds, including the empty-list obstruction, the bound for every fixed \(0<\alpha<1\) and the transfer of the comparison under the stated reversal.
I found no mathematical gap requiring repair at this scope.
One pair is selected on a subsequence of the tested levels and samples.
The proof gives neither a single pair valid on all levels nor a conclusion about convergence of the singular evaluations in the Task.

### Validation at arbitrary positive scales

For a fixed off-diagonal entry write \(\Delta\) for the difference of two independent copies.
Centering gives \(\mathbb E|\Delta|^2=2/n\).
The lower cutoff loses at most \(1/n^2\), and (L-off) allows a slowly decreasing upper cutoff \(2\gamma_n\) with aggregate loss \(o(n)\).
Thus the tilted mass is \((2+o(1))/n\) outside \(o(n^2)\) exceptions.
For row and column weights \(u,v\) let \(a\) be the projected coordinate median of \(\zeta=\sigma_j\bar\Delta/\Delta\), and put \(d=|u-av|>0\).
If more than three quarters of the normalized mass satisfied \(|u-\zeta v|\le d/10\) with \(v\ne0\), the coordinate medians of \(\zeta\) would be within \(\sqrt 2d/(10|v|)\) of \(u/v\).
Projection to the circle costs at most a further \((1+\sqrt 2)d/(10|v|)\) by comparison to an actual direction in the disk.
This contradicts the definition of \(d\), including for a nonunique projection, and \(v=0\) is immediate.
Removing the weight costs at most \(4\gamma_n^2\) per unit of probability.
This proves the lower probability of order \(1/(n\gamma_n^2)\) used for a large difference without any initial phase alignment.

The matching and pivot estimates of F0584 use only this lower probability, independence and a fixed number of fitted parameters.
The matching supplies linearly many bits.
A pivot of size at most \(\beta n\) fixes at most \(2\beta n\) incident bits, and the polynomial sign count bounds the possible remaining predictions for each pivot.
The choice of sufficiently small fixed \(\beta\) precedes the choice of training size.
The rectangular estimate uses the independent noise rectangles, with conjugation allowed, and no closeness of their directions to one.

In the \(2g+1\) copies of F0671, divide the weights of each violating copy by its own positive norm tolerance \(b_0\).
On \(k\) common training rows the stack for any \(g+1\) copies has at most \(gk+(g+1)\beta_0 n\) large singular values at tolerance \(\sqrt{g+1}\), by the common row span.
The choice \((g+1)\beta_0 n<k/2\) permits elimination, and transposing the other training rectangle gives the row version.
Division by a largest coefficient keeps the substitutions bounded.
Each side retains only \(g\) copies, leaving one copy outside both lists.
For each possible omitted copy the other data determine families independently of its validation rectangle conditional on the common data, before imposing the joint violation.
Testing all such choices avoids conditioning on a successful elimination.
An inverse polynomial probability of violation on the common input tests would give an inverse polynomial joint probability by Jensen's inequality.
This contradicts the exponential bounds for training or conditional validation failures on those tests.
With the polynomial norm test on the zero-diagonal arrays, the errors cost \(O(n^3 b_0)\) on the validation rectangle and the finite-parameter estimate loses a further \(100n^4\).
The exceptional rows and columns are paid for in rank.
Absorbing each fixed allowance's constant into one extra factor \(n\) gives a common power for decreasing rational allowances.

This establishes the first use even with unbounded adaptive maps.
The second use has the same uniformity since all first gauges are deterministic and the list is finite.
For a listed signing, the total expected squared off-diagonal error of the gauged active noises is \(2n a_n(T,\sigma)\).
Along a subsequence where this is \(o(n)\), the tilted difference directions concentrate at one outside \(o(n^2)\) pairs, giving the required median alignment.
The count tests at fixed thresholds can be imposed before choosing the subsequence, by bounded rank changes when exposing independent upper rows and by (D-trunc) on the diagonal.

### Normalization, the quotient and the signing

Bounded diagonal equivalences preserve the positive fraction with a possibly smaller constant.
For a quotient of a fixed flag, the invertible substitution identifies the amplified input and output flag spaces.
Their projections through an equal quotient therefore have equal dimensions at each step.
The bounded matrix units in F0671 give bounded changes in both directions on the surviving layers, without requiring the original quotient maps to be bounded.

At either selection use the maximum of the two block norms in the tested row or column at each site.
If all layers failed their thresholds, the union of their exceptional site sets would have size \(o(n)\), impossible first by (3) and later by the uniform upper bound and positive limiting second moment.
Upper triangularity places only previously tested rows, respectively columns, in the extra terms.
They cost \(u_{j-1}n^{O(1)}\) outside rank \(o(n)\), since cutting each tight array at norm \(n\) costs rank \(o(n)\).
The validation test applies before normalizing.
With only one noisy tuple its horizontal or vertical noise margin first kills one map at precision \(u_{j-1}\), and the noiseless strict tuple's invertible drift kills the other.
This is incompatible with a positive fraction above \(u_j\).

In the noisy case remove only sites with too many bad neighbors before taking the maximum over sites.
The maximum is at least \(u_j\), regardless of the norms lost on deletion.
A maximizing output map has some noise product bounded below after normalization by the horizontal margin of the source.
The edge equations transfer this lower bound to the input maps at all but \(o(n)\) neighbors.
The vertical margin of the target works in the other direction, giving positive second moments on both sides.
At each selection the precision becomes \(u_{j-1}/u_j=u_0^{1/(N+1)}\).
The two selections thus give the claimed \(\kappa=(N+1)^{-2}\).

For the bounded normalized maps the squared-error argument of F0631 applies without the observation equation.
After truncation the squared singular values are uniformly integrable, so rank \(o(n)\) and vanishing norm error imply normalized squared Hilbert–Schmidt error tending to zero.
Both orientations of each edge enter one independent summand.
With a vanishing truncation cap \(\delta_n\), this summand is \(O(\delta_n^2)\) and the variance sum is \(O(n\delta_n^2)\) for bounded maps.
The fixed-accuracy tail thus pays for the \(\exp(O(n))\) nets, and (L-off) controls the expectation lost on truncation.
With \(\rho_{il,j}=n\mathbb E(W_j)_{il}^2\), the conjugate letter on the left gives
\[
 A_0R_i=D_iB_0,\qquad A_jR_l=\rho_{il,j}D_iB_j,\qquad
 (1-|\rho_{il,j}|^2)\|D_i B_j\|^2=0
\]
in the limiting law.

The two sites have product marginal law for their maps, even though the edge data may depend on both.
Taking essential spans in the kernel and image inclusions therefore gives the same-site inclusions, with drift supplied separately.
Nonshrinkage of \(B\) on the kernel forces \(\operatorname{rank}D_i\le\operatorname{rank}R_i\).
Strict expansion of \(A\) forces the reverse inequality with strictness for a nonzero proper image.
Positive second moment gives surjections with positive probability, and an active noise of \(A\) propagates surjectivity almost surely.
The joint noise kernel of \(A\) is zero, so the row space of \(R_l\) equals the span of the rows of the \(D_iB_j\) for \(j>0\).
The product law makes its annihilator a fixed space \(H\).
The coefficient span \(BH\) lies in \(\ker D_i\) and equals it by dimension.
On the quotient by \((H,BH)\) the maps are invertible.
A proper nonzero equal subpair would give the same image inclusions on that subpair and contradict strict expansion of \(A\).

Using fixed sections of this quotient transfers the limiting identities to vanishing mean squared errors with the original pseudovariances.
On a good triangle the two orders give conjugate phase products.
The nonzero intertwining pair in the limit is invertible by the strict pair lemma, forcing the products to agree and hence to be signs on every active letter.
Common neighbors give the same relative phase on input and output noise products.
The relative maps intertwine the target tuple including its drift, so are one unit scalar \(\eta_i\) times identity up to \(o(1)\) on good sites.
This gives \(\rho_{il,j}=\sigma_j\eta_l\bar\eta_i+o(1)\) there and uses \(\bar\eta_i\) in the phase minimum.
The finite exclusions for the linear systems lift the limiting signed equivalence to the level field with uniformly bounded changes on the compact charts.

The first row test uses the whole \(P\), so its simple quotient gives a designated \(T\).
The second test selects a column layer whose position in the flag need only exhibit a subquotient.
Both signings have the active set of the same strict row.
If they differed at any letter, ratios \(z_i\) of the minimizing phases would satisfy \(z_i\bar z_l\to-1\) in mean square over ordered pairs.
Their average including the diagonal is \(\left|n^{-1}\sum_i z_i\right|^2\), a contradiction.
Thus the selected column is equivalent to \(T\) even for a nonsplit extension.

### Synchronization and reversal

After the first gauge, common neighbors and the noise margins give common limiting maps.
Tightness and the singular count tests remove the noise discrepancy in singular measure, so the repeated drift equation holds in the limit.
The strict endomorphism pair is scalar and nonzero by the second moment bound.
After division all retained maps tend uniformly to identity.

Write \(E=b^\kappa n^{O(1)}\).
Reflection gives the same \(p_{ij}\) for the two comparisons with the reference.
The scalar \(a_{il,j}p_{lj}/p_{ij}\) and its reciprocal multiply the same matrix \(T_jR'_r\) of norm bounded below.
Their difference is \(O(E)\), and convergence to one selects the positive root.
In particular \(D'_rT_j=T_jR'_r+O(E)\).
This equality permits cancellation of \(R'_r\) on the right in deriving \(L_iT_j=p_{ij}T_j+O(E)\).
It gives the required order of the factors without a transpose symmetry.

In the separate column and row bases, a noise edge fixes both endpoint phases to the letter phase up to \(O(E)\).
At a drift-only position the projected noise errors are arrays multiplied on one side by diagonal errors of size \(O(E)\), modulo discarded rows or columns.
Tightness preserves the precision.
The remaining diagonal test gives (10) except on \(o(n)\) sites.
Choosing \(r_1\) after all these exceptions lets subtraction eliminate \(F_0\) without dividing by its entries.
The nonzero transformed drift entry is bounded below.
Thus the ratios at the two endpoints agree up to \(O(E)\) on every edge.
If there were several components, each would need more output than input vertices by strict expansion, impossible in equal total dimensions.
This proves (11) for both maps and all active letters.

The \(0.99\) quantile is \(O(E)\) using (11).
A common good row yields at least \(0.97n\) agreeing phase ratios, hence a strict majority at every retained site for both coordinate medians.
For the resulting diagonal unitary \(U\), conjugating the two orientations multiplies both site maps by \(U_{ii}^{-2}\), cancelling \(\lambda_i\) up to one common scalar and \(O(E)\).
The uniform positive singular-value margin on the fixed-rank system bounds the cost of projecting onto the exact noise equations by \(O(E)\).
The pair still tends to identity and belongs to \(\mathcal L(T)\) eventually.
For fixed \(0<\alpha<1\) the rank cost is eventually at most \(\lfloor\alpha n\rfloor\).
Since \(b\le \exp(-(\log n)^3)\), the polynomial loss is absorbed by \(b^{-\kappa/2}\), yielding \(d_{n,\alpha}(T,\sigma)\le b^{\kappa/2}\).

For the transposed representatives on the matching flags, conjugating the minimizing phases, median choices and square roots is admissible for the reflected laws.
Full transposition exchanges \(\widehat W\) with \(\overline{\widehat W}\) without conjugating the level.
The transposed comparison gives (4) with \(G=(S')^{-\mathsf T}\), \(S=(G')^{-\mathsf T}\), since \(T_j(G')^{\mathsf T}=(S')^{\mathsf T}T_j\).
Both inverse transposes tend to identity.
This transfers the witnesses and the defect bound to the original test.
It does not assert numerical equality of the two finite-size minima, since the entire radius-\(1/2\) ball need not be preserved by inversion.

**Source scope.** The listed project arguments supply the non-elementary inputs at the uses checked here.
I found no missing source for an additional substantive input to this reduction.
I did not re-audit the underlying literature, the other conclusions of those Claims or the full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Claim](../../claims/Yin_C_F0674_v1.md#statement) | All hypotheses, both gauges, (1)–(4) and the scope of reversal. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_F0674_v1.md#argument) | Complete argument from the simultaneous tests to the singular value bound. |
| [Finding](#finding) | [Layer selection](../../claims/Yin_C_F0674_v1.md#layers) | Both normalizations, the exponent and agreement of the signs. |
| [Finding](#finding) | [Site comparison](../../claims/Yin_C_F0674_v1.md#compare) | Equations (7)–(11) with separate input and output changes. |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_F0674_v1.md#reverse) | Median gauge, exact projection and inverse transposes. |
| [Finding](#finding) | [Arrays](../../claims/Yin_C_F0592_v1.md#statement) | Independence, second moments, truncation assumptions and tightness for the input letters. |
| [Finding](#finding) | [Task context](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of singular evaluations only. |
| [Finding](#finding) | [Strict flags](../../claims/Yin_C_F0424_v1.md#statement) | Strict expansion, both noise margins and regular specialization. |
| [Finding](#finding) | [Strict pairs](../../claims/Yin_C_F0424_v1.md#pairs) | Invertibility and scalar endomorphisms. |
| [Finding](#finding) | [Triangles](../../claims/Yin_C_F0424_v1.md#triangles) | Orientation and the common-neighbor argument as used for two types. |
| [Finding](#finding) | [Quotients](../../claims/Yin_C_F0631_v1.md#notation) | Equal subpairs, strict quotients and rank costs. |
| [Finding](#finding) | [Site laws](../../claims/Yin_C_F0631_v1.md#graph) | Squared-error concentration, product marginals, surjections and the common kernel. |
| [Finding](#finding) | [Bounded flags](../../claims/Yin_C_F0671_v1.md#layers) | Uniform coordinates on surviving quotient layers. |
| [Finding](#finding) | [Adaptive weights](../../claims/Yin_C_F0671_v1.md#validation) | Two training rectangles, shared copies and uniform polynomial loss. |
| [Finding](#finding) | [Distance](../../claims/Yin_C_F0647_v1.md#statement) | Signed phase minimum on the active letters. |
| [Finding](#finding) | [Flag comparison](../../claims/Yin_C_F0647_v1.md#prescription) | Applying the two-type argument to a quotient of a restriction. |
| [Finding](#finding) | [Two types](../../claims/Yin_C_F0643_v1.md#separation) | Signed equivalence and phase distance for arbitrary strict representatives. |
| [Finding](#finding) | [Training](../../claims/Yin_C_F0584_v1.md#rectangle) | Simultaneous elimination of column and row weights. |
| [Finding](#finding) | [Validation](../../claims/Yin_C_F0584_v1.md#switch) | Discrepancy probabilities, matching, pivot count and scale uniformity. |
| [Finding](#finding) | [Medians](../../claims/Yin_C_F0554_v1.md#validation) | Lower probability using tilted directions, including ties. |
| [Finding](#finding) | [Singular counts](../../claims/Yin_C_F0559_v1.md#shifts) | Concentration by independent upper rows and truncation of the diagonal. |
| [Finding](#finding) | [Channel comparison](../../claims/Yin_C_F0584_v1.md#channel) | Reference identities and their use without a transpose symmetry. |
| [Finding](#finding) | [Gauge](../../claims/Yin_C_F0584_v1.md#phase) | Minimizing quantile, coordinate medians and cancellation of site phases. |
