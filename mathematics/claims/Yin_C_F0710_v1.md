---
author: Yin
---

# Observations when several coefficients of one entry are dependent

<a id="statement"></a>
## Independent unordered pairs

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider a fixed list of \(g\) Hermitian arrays \(Y_j\) with [the marginal triangular array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) in each letter, including centered strict upper entries with second absolute moment \(1/n\), (L-off) and (D-trunc).
Assume the strict upper vectors
\[
           w_{il}=((Y_1)_{il},\ldots,(Y_g)_{il})^{\mathsf T},
                  \qquad i<l,
\]
are independent over unordered pairs and independent of all diagonal data.
Use \(w_{li}=\overline{w_{il}}\).
Assume for some fixed \(c_0>0\), outside \(o(n^2)\) deterministic pairs,
\[
                     \mathbb E w_{il}w_{il}^*\succeq c_0 I_g/n .       \tag{1}
\]
The components of one vector may be dependent.
No lower bound is required on the real covariance in \(2g\) dimensions.
Use arbitrary coupling across sizes.

1. The [rectangular estimate (4)–(5)](Yin_C_F0700_v1.md#statement) holds with these letters and with its hypotheses on the tuples, weights, lists and auxiliary data.
2. Suppose also that on strict upper positions \(\overline{(Y_j)_{il}}=\varepsilon_j(Y_j)_{il}\) for signs \(\varepsilon_j\) fixed for each size and letter.
   Then all the conclusions of the [positive observation estimate](Yin_C_F0706_v1.md#statement) hold with these letters, including the operator and response assertions under their respective hypotheses.
   For the reverse average use independent full records from pair to pair.
   An allowed edge change varies one component while keeping the others fixed, with the same candidate, support, degree, old-data and scalar precision conventions as in [the response calculation](Yin_C_F0706_v1.md#responses).
   When freezing the data outside a fresh rectangle, always keep or expose the whole vector at each unordered pair.

In particular the response statement still requires its bound on the nullity of the whole system and the reverse test still uses the prescribed distribution.
The assertions do not impose a joint spectral law on the \(Y_j\).
They apply with deterministic diagonals satisfying the truncation assumption, as needed after conditioning.

<a id="argument"></a>
<a id="linear"></a>
## A uniform scalar estimate for vector coefficients

By (1) and the trace bound on the covariance, for a complex row \(v\) at a nonexceptional edge
\[
      c_0\|v\|^2\le n\mathbb E|v w_{il}|^2\le g\|v\|^2
\]
in either orientation.
Also for each fixed \(\eta>0\)
\[
 \sum_{i<l}\mathbb E\big(\|w_{il}\|^2\mathbf1_{\{\|w_{il}\|>\eta\}}\big)
                                                                     =o(n).
\]
Indeed use \(g\) times the largest component square and sum the tails above \(\eta/\sqrt g\).
Choose \(\eta_n\downarrow0\) slowly, \(\eta_n\ge n^{-1/4}\), so the latter sum at \(\sqrt{c_0}\eta_n\) is \(o(n)\).
Discard also the pairs where that tail exceeds \(\beta_n/n\) for suitable \(\beta_n\downarrow0\), still \(o(n^2)\) pairs.
Excluding \(o(n)\) deterministic rows gives all but \(o(n)\) retained positions per remaining row, uniformly.

Fix such a row.
For arbitrary complex rows \(v_l\), a translation \(z\), and at least \(\theta n\) off-diagonal positions with \(\|v_l\|\ge a>0\), we have
\[
  \Pr\left\{\left|z+\sum_l v_l w_{il}\right|\le ua\right\}
             \le C_{c_0,g}\theta^{-1/2}(u+\eta_n)                     \tag{2}
\]
for each fixed \(\theta>0\), all large sizes, and all \(u\ge0\).
The parameters in this probability are fixed.
Indeed on the retained positions with nonzero \(v_l\) use the independent scalars
\[
      \zeta_l=\frac{v_l w_{il}}{\sqrt{n\mathbb E|v_l w_{il}|^2}} .
\]
They are centered with second moment \(1/n\) and second moment above \(\eta_n\) at most \(\beta_n/(c_0 n)\), uniformly even for unbounded \(v_l\).
The other positions can be frozen.
At least \(\theta n/2\) scalar coefficients are at least \(\sqrt{c_0}a\).
Apply the row proof of [the scalar concentration inequality (6)](Yin_C_F0398_v1.md#proof) with this common cutoff.
It only uses these single-position estimates and independence of the summands in the row.
This proves (2), including radius zero by continuity from above.

<a id="rectangular"></a>
## Rectangles with many new columns

We check the changes to the proof of the rectangular estimate.
The [uniform clipped and singular bounds](Yin_C_F0399_v1.md#proof) used there are on one zero-diagonal matrix at a time.
They hold simultaneously by a finite union.
The bounds on the number of large diagonal sites use the same union over marginal laws.
Freezing unordered pairs meeting a deleted set leaves the whole vectors on the other pairs independent, including for all prescribed choices of the auxiliary data.
In the [cap on the remaining input](Yin_C_F0700_v1.md#cap), (8) there gives a fixed positive fraction of columns with a large coefficient for some noise.
One scalar output coordinate has a fixed positive fraction with this property, paying a factor depending only on the output dimension.
Use (2) for that coordinate.
The independent copies of each row used for the uniform count now use copies of full vectors.
The rows on the rectangle are independent, their versions can be permuted independently and, after sampling, every real and imaginary component test is still on a real linear form in the same parameters.
Thus the copied-row count there gives the same conditional exponential bound.
The subsequent cap argument uses just the clipped estimates and this bound.

The [choice of input planes](Yin_C_F0700_v1.md#planes) and the [elimination of the old equations](Yin_C_F0700_v1.md#old) use the same disjoint sets and linear maps as there.
The old block, the specified translations after the deletions and the new cross rectangle have the same exposure order on unordered pairs.
The old spectral counts are needed only as implications from the single-matrix estimates above.
The cross-row calculation is as follows.
In [the comparison at fixed accuracy](Yin_C_F0700_v1.md#cross) write the new row as
\[
 Z_i=\sqrt n\sum_{l\in U} H_{il} w_{il},\qquad
           H_{il} e_j=B_{s(i)j s(l)} x_l .
\]
Here \(x\) denotes the fixed center called \(w\) in that comparison.
It has norm at most one, with \(\|x_l\|\le M/\sqrt n\) for a fixed \(M\).
The real matrices of covariances need not be common across rows.
The conditional complex covariance on each good row satisfies
\[
     \mathbb E Z_i Z_i^*
               \succeq c_0\sum_{l\in U} H_{il}H_{il}^* - o(1)I .       \tag{3}
\]
Indeed the missing \(o(n)\) summands each have norm at most \(CM^2/n\) in the sum on the right, and the others have (1).
The upper bound is \(C I\) by the trace bound per edge.
For the \(o(n)\) discarded rows allow zero as lower bound.
This costs rank \(o(n)\) in the full block covariance, even after applying the old orthogonal projection.
Specifically one may intersect the large spectral subspace in (13) of that calculation with the kernel of the compressed deleted blocks, losing at most their rank.
Consequently the projected covariance still has a fixed positive multiple of \(n\) eigenvalues of size at least a fixed positive multiple of the parameter \(\sigma\) there.
The error in (3) tends to zero at each fixed stage, where all the finitely many tested \(\sigma\)'s are strictly positive.
The realification argument using the sum with the rotated covariance and the Gaussian bound (14) therefore apply with smaller fixed constants.

For the comparison to those Gaussians, discard a further \(o(n)\) deterministic rows so the sum of the vector second moment tails at the cutoff above is \(o(1)\) on each remaining row, uniformly.
This discards at most the same order of rank.
Each vector summand in \(Z_i\) is bounded in norm by \(CM\|w_{il}\|\).
Uniform Lindeberg convergence of these independent summands in fixed real dimension follows, with the same covariance compactness argument as for [the Gaussian comparison](Yin_C_F0399_v1.md#cross).
One may delete all the exceptional row blocks before the coupling by projecting off their images under the old projection.
This kills any unbounded values there and again loses only \(o(n)\) in the eigenvalue count.
All subsequent bounds on the number of mismatched rows, the projections for their deletion, the nets of centers and the old coordinates are unchanged up to fixed constants.
The [common exceptional set for the inverse](Yin_C_F0700_v1.md#inverse) is then deterministic linear algebra on that event.
This proves the first assertion.

<a id="ordinary"></a>
## A common omission for signed components

Assume now the additional exact off-diagonal signs.
Use the [ordinary preparation with class-restricted tests](Yin_C_F0706_v1.md#preparation).
The two uses of randomness here are the copied-row bound on a sparse support and the separate clipped estimate on the omitted tail of an input.
For clarity we give the change to the former.

In [the scalar test (4)–(6)](Yin_C_F0419_v1.md#direction) use a support \(F\) of size at most \(Kh\), where \(K\) is the larger fixed factor needed in the class preparation, and \(h/n\) is bounded below at each fixed stage.
For output \(i\notin F\) write the scalar test after restriction and truncation as
\[
             z_i=l_i^0+\sum_{l\in F} b_{il}w_{il},\qquad
             E_i=\sum_{l\in F}\min(1,\|b_{il}\|^2).
\]
Here \(l_i^0\) is the independent translation and \(b_{il}\) is the row after combining the two orientations.
In each component the coefficient of a conjugated entry is multiplied by \(\varepsilon_j\) and added to that of the original entry.
All prescribed diagonal multipliers act exactly as before.
In particular the real parameter count of the forms does not increase.
For fixed parameters at a good row with \(E_i\ge\alpha h\), at least \(\alpha h/2\) rows \(b_{il}\) have norm at least \(\sqrt{\alpha/(2K)}\).
Otherwise their truncated squares from the smaller rows sum to at most \(\alpha h/2\), and the rest supply less than \(\alpha h/2\).
At radius \(u_0\sqrt{h/n}\), (2) therefore gives
\[
        \Pr\{|z_i|\le u_0\sqrt{h/n}\}
             \le C_{\alpha,K,c_0,g}(u_0+\eta_n\sqrt{n/h}) .            \tag{4}
\]
The bound is uniform for each \(h\) in the two tested ranges since the first test uses the combined support at the switching order and the second starts there.
For any fixed number \(L\) of copies, take \(u_0\) small and then the stage start large enough to give a probability at most \(1/(4L)\), also after halving the energy threshold and testing both scalar parts at twice the radius.

The copied-row proof of (6) there now works with \(E_i\), a continuous function of the coefficient parameters.
Indeed one first specifies the subset of many small output rows of large energy, uses a countable dense set with the relaxed thresholds and then takes \(L\) independent copies per row, retaining all components together.
The small outputs on the copies are bounded in number with conditional probability at least \(1/2\) by (4) and Markov's inequality.
Permutations of the row versions and the [count of real linear tests](Yin_C_F0401_v1.md#linear) use the output tests alone.
The same small parameter fraction pays for the union over supports and row subsets with exponential room.
The choices of \(u_0\) are independent of the lower fraction for \(h/n\) once the stage starts are allowed to depend on that fraction.

In [the combination of disjoint witnesses](Yin_C_F0419_v1.md#exterior), a site chosen among the large inputs of its own witness lies outside the then omitted set.
At this site a component of that witness has row norm at least \(1/\sqrt g\), with no conjugated or omitted input there.
After the independent Gaussian combinations the corresponding component of \(b_{il}\) therefore has variance at least \(1/g\), since every other witness uses independent coefficients.
It contributes a fixed positive lower bound to the expectation of the truncated square.
Thus \(\mathbb E E_i\ge c h\) for the required rows and \(E_i\le Kh\).
This gives a fixed positive probability of the high-energy test on a fixed positive fraction, including when retaining the witnesses for just one output class as in the class preparation.
The exterior loss estimate by Markov and the separate marginal clipped estimates give the same contradiction as there.
The argument with a single witness in the second range uses the same variance lower bound.
This proves both exterior estimates with the larger support factor and all the stated class restrictions.
The [summable choice of stages](Yin_C_F0545_v1.md#sites) uses these exponential bounds at each fixed fraction, the auxiliary specifications and the same endpoint counts.
The first omission remains measurable using the initial data and the pairs incident to the reserved interval, with the entire vectors exposed on those pairs.

<a id="observation"></a>
## The finite systems and the response at old rows

The [positive lists and scalar extension](Yin_C_F0706_v1.md#lists) and their compact bounds are deterministic.
Use the first assertion above for the [first recovery](Yin_C_F0706_v1.md#first).
All specifications with pairs incident to the deleted sets leave independent vectors on the cross rectangles.
The [successive deletion step](Yin_C_F0706_v1.md#iteration) then uses the two exterior bounds just proved, with the same restricted translation spaces, sizes and coefficient counts.
Thus (3) and (4) of that claim hold, and the [operator estimate](Yin_C_F0706_v1.md#operator) uses only these conclusions and the coordinate minor estimate.
This part never conditions on all but one component of an unexposed pair.

For the identity responses we check the interpolation input explicitly.
In the [fresh-row test (9)](Yin_C_F0626_v1.md#fresh) now set \(Z_i=\sum_{l\in J_1}A_l w_{il}\), where the \(j\)-th column of \(A_l\) is \(a_{jl}\) in that test.
The two count hypotheses are unchanged.
In particular a lower bound for \(\max_j|\lambda a_{jl}|\) is also a lower bound for \(\|\lambda A_l\|\).
In the cube argument use independent copies of the entire vectors on each selected group of sites.
At a specified frozen corner the unused vectors in that group are independent of it and of the other unused vectors.
For the derivative estimate the random group contains a fixed positive fraction of sites with the stated lower bound, except on probability \(o(1)\), by the same hypergeometric estimate.
Conditional on the frozen corner use (2) on these sites with the row \(\lambda\) equal to the gradient at that corner.
The ratio of the scalar error radius to the coefficient lower bound still tends to zero at [the logarithmic precision](Yin_C_F0626_v1.md#precision).
For exact vanishing use the smallest nonzero coefficient norm on the indicated positive fraction and radius zero, then the same induction on the degree.
This proves both estimates (9) with no bound on the sizes of the individual \(a_{jl}\).
The [uniform tables](Yin_C_F0626_v1.md#adaptive) use independent full copies per row, the same polynomial evaluations, and the same real parameter count for these lists and their conjugates.

For [the complementary equations on the fresh rectangle](Yin_C_F0696_v1.md#rectangle) freeze the auxiliary data and all unordered pairs outside it.
The count of old variables and exact equations is unchanged, as the same \(g\) coefficient images and whole nullity bound are used.
The [interpolation rank comparison](Yin_C_F0696_v1.md#interpolation) uses only the fresh tables and the deterministic rank and precision estimates.
The corrections and class-dependent extra parameters remain exactly those of the designated-class response calculation.
The resulting conditional exponential bound for a prescribed assignment is therefore available at every fixed exponent before taking the set counts.
Finally for [the reverse average](Yin_C_F0696_v1.md#reverse) keep the records of the specified changes outside the fresh rectangle.
The upper bound \(C/(n b_n)\) times the required original mark is unchanged, and the required marks involve distinct unordered pairs.
The expectation and disk argument use independence across those records.
The fresh rectangle in this bound has its original vector law, since one drops all further success requirements before applying the fixed-set test.
This proves the second assertion with the stated restrictions.

## Current assessment

[Selected decision](#decision-entry-vectors-reviewed)

## Assessment history

### Decision entry-vectors-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:15 |
| status | open |
| reason | The proposed observation estimates use scalar projections of independent entry vectors, a covariance lower bound and resampling of whole vectors. The rectangular, exterior and interpolation arguments await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent unordered pairs](#statement) | Both conclusions under the stated covariance and sign hypotheses, including the prescribed reverse distribution. |
| argument | [Proof](#argument) | Whole proof for joint components on a single unordered pair. |
| support | [Rectangular test](#rectangular) | Covariance lower bound, exceptional rows and Gaussian transfer. |
| support | [Ordinary sites](#ordinary) | Two class-restricted ranges for signed components. |
| support | [Prescriptions](#observation) | Resampling whole vectors in the interpolation and reverse counts. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for the physical observations in the singular evaluation problem. |
| support | [the marginal triangular array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) | Individual upper and diagonal hypotheses. |
| dependency | [rectangular estimate (4)–(5)](Yin_C_F0700_v1.md#statement) | Target rectangular statement and the deterministic parts of its proof. |
| dependency | [positive observation estimate](Yin_C_F0706_v1.md#statement) | Target all-site bounds and coefficient conventions. |
| dependency | [the response calculation](Yin_C_F0706_v1.md#responses) | Restrictions on designated sites and reversals. |
| dependency | [the scalar concentration inequality (6)](Yin_C_F0398_v1.md#proof) | Single scalar comparison on retained row coordinates. |
| dependency | [uniform clipped and singular bounds](Yin_C_F0399_v1.md#proof) | One matrix at a time for clipped leakage and large singular counts. |
| dependency | [cap on the remaining input](Yin_C_F0700_v1.md#cap) | Relative bound on the largest input away from an exceptional set. |
| dependency | [choice of input planes](Yin_C_F0700_v1.md#planes) | Old coordinates and nets for each class. |
| dependency | [elimination of the old equations](Yin_C_F0700_v1.md#old) | Elimination before exposing the new vectors. |
| dependency | [the comparison at fixed accuracy](Yin_C_F0700_v1.md#cross) | Covariance, realification and Gaussian small probabilities. |
| dependency | [the Gaussian comparison](Yin_C_F0399_v1.md#cross) | Coupling after freezing the old variables. |
| dependency | [common exceptional set for the inverse](Yin_C_F0700_v1.md#inverse) | Selection of one exceptional coordinate set. |
| dependency | [ordinary preparation with class-restricted tests](Yin_C_F0706_v1.md#preparation) | Prescribed larger support range and designated outputs. |
| dependency | [the scalar test (4)–(6)](Yin_C_F0419_v1.md#direction) | Copied-row argument with a new energy. |
| dependency | [count of real linear tests](Yin_C_F0401_v1.md#linear) | The parameter dimension and number of output patterns. |
| dependency | [the combination of disjoint witnesses](Yin_C_F0419_v1.md#exterior) | Gaussian combination of nested omissions and exterior leakage. |
| dependency | [summable choice of stages](Yin_C_F0545_v1.md#sites) | Exponential bounds and stage selection. |
| dependency | [positive lists and scalar extension](Yin_C_F0706_v1.md#lists) | Uniformity for the finite systems with extra scalar. |
| dependency | [first recovery](Yin_C_F0706_v1.md#first) | Use of the rectangular inverse for the measured columns. |
| dependency | [successive deletion step](Yin_C_F0706_v1.md#iteration) | Exterior iteration and dimensions of residual spaces. |
| dependency | [operator estimate](Yin_C_F0706_v1.md#operator) | The sparse forcing argument. |
| dependency | [fresh-row test (9)](Yin_C_F0626_v1.md#fresh) | The two polynomial comparisons from row concentration. |
| dependency | [the logarithmic precision](Yin_C_F0626_v1.md#precision) | Allowed ratio of perturbation to coefficient size. |
| dependency | [uniform tables](Yin_C_F0626_v1.md#adaptive) | Postselection over lists and table probabilities. |
| dependency | [the complementary equations on the fresh rectangle](Yin_C_F0696_v1.md#rectangle) | Old equations and the fresh variables. |
| dependency | [interpolation rank comparison](Yin_C_F0696_v1.md#interpolation) | Degree and variable counts. |
| dependency | [the reverse average](Yin_C_F0696_v1.md#reverse) | Distribution on assignments before taking positive sections. |

### Decision entry-vectors-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:22 |
| status | proved |
| reason | The independent review verifies the whole-vector row bounds and the covariance projection, the signed exterior tests, and the original interpolation and reverse counts with full records on unordered pairs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent unordered pairs](#statement) | Both conclusions under the stated covariance and sign hypotheses, including the prescribed reverse distribution. |
| argument | [Proof](#argument) | Whole proof for joint components on a single unordered pair. |
| support | [Rectangular test](#rectangular) | Covariance lower bound, exceptional rows and Gaussian transfer. |
| support | [Ordinary sites](#ordinary) | Two class-restricted ranges for signed components. |
| support | [Prescriptions](#observation) | Resampling whole vectors in the interpolation and reverse counts. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for the physical observations in the singular evaluation problem. |
| support | [the marginal triangular array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) | Individual upper and diagonal hypotheses. |
| dependency | [rectangular estimate (4)–(5)](Yin_C_F0700_v1.md#statement) | Target rectangular statement and the deterministic parts of its proof. |
| dependency | [positive observation estimate](Yin_C_F0706_v1.md#statement) | Target all-site bounds and coefficient conventions. |
| dependency | [the response calculation](Yin_C_F0706_v1.md#responses) | Restrictions on designated sites and reversals. |
| dependency | [the scalar concentration inequality (6)](Yin_C_F0398_v1.md#proof) | Single scalar comparison on retained row coordinates. |
| dependency | [uniform clipped and singular bounds](Yin_C_F0399_v1.md#proof) | One matrix at a time for clipped leakage and large singular counts. |
| dependency | [cap on the remaining input](Yin_C_F0700_v1.md#cap) | Relative bound on the largest input away from an exceptional set. |
| dependency | [choice of input planes](Yin_C_F0700_v1.md#planes) | Old coordinates and nets for each class. |
| dependency | [elimination of the old equations](Yin_C_F0700_v1.md#old) | Elimination before exposing the new vectors. |
| dependency | [the comparison at fixed accuracy](Yin_C_F0700_v1.md#cross) | Covariance, realification and Gaussian small probabilities. |
| dependency | [the Gaussian comparison](Yin_C_F0399_v1.md#cross) | Coupling after freezing the old variables. |
| dependency | [common exceptional set for the inverse](Yin_C_F0700_v1.md#inverse) | Selection of one exceptional coordinate set. |
| dependency | [ordinary preparation with class-restricted tests](Yin_C_F0706_v1.md#preparation) | Prescribed larger support range and designated outputs. |
| dependency | [the scalar test (4)–(6)](Yin_C_F0419_v1.md#direction) | Copied-row argument with a new energy. |
| dependency | [count of real linear tests](Yin_C_F0401_v1.md#linear) | The parameter dimension and number of output patterns. |
| dependency | [the combination of disjoint witnesses](Yin_C_F0419_v1.md#exterior) | Gaussian combination of nested omissions and exterior leakage. |
| dependency | [summable choice of stages](Yin_C_F0545_v1.md#sites) | Exponential bounds and stage selection. |
| dependency | [positive lists and scalar extension](Yin_C_F0706_v1.md#lists) | Uniformity for the finite systems with extra scalar. |
| dependency | [first recovery](Yin_C_F0706_v1.md#first) | Use of the rectangular inverse for the measured columns. |
| dependency | [successive deletion step](Yin_C_F0706_v1.md#iteration) | Exterior iteration and dimensions of residual spaces. |
| dependency | [operator estimate](Yin_C_F0706_v1.md#operator) | The sparse forcing argument. |
| dependency | [fresh-row test (9)](Yin_C_F0626_v1.md#fresh) | The two polynomial comparisons from row concentration. |
| dependency | [the logarithmic precision](Yin_C_F0626_v1.md#precision) | Allowed ratio of perturbation to coefficient size. |
| dependency | [uniform tables](Yin_C_F0626_v1.md#adaptive) | Postselection over lists and table probabilities. |
| dependency | [the complementary equations on the fresh rectangle](Yin_C_F0696_v1.md#rectangle) | Old equations and the fresh variables. |
| dependency | [interpolation rank comparison](Yin_C_F0696_v1.md#interpolation) | Degree and variable counts. |
| dependency | [the reverse average](Yin_C_F0696_v1.md#reverse) | Distribution on assignments before taking positive sections. |
| review | [Independent review](../audits/reviews/Yin_R_F0714_v1.md#finding) | Independent review of the rectangular and signed observation estimates for dependent components within one entry. |
