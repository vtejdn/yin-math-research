---
author: Yin
---

# Almost sure convergence at some degrees below every fixed power

<a id="statement"></a>
## Bounded entries at a scale depending on size

For the [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the [fixed affine realization and signed components](Yin_C_F0728_v1.md#statement), including the one-component case.
Keep zero diagonals, arbitrary coupling across sizes and injectivity of \(Q(s_{\rm free})\) at the free standard semicirculars \(s_{\rm free}\).
Use any strict flags with arbitrary multiplicities, extensions and noiseless factors.
Thus
\[
 R_n=D_{\rm out}(W)-C(W)Q(W)^\dagger B(W),\qquad
 R_\infty=D_{\rm out}(s_{\rm free})
     -C(s_{\rm free})Q(s_{\rm free})^{-1}B(s_{\rm free}) .
\]
Use the specified realization on singular samples and the affiliated inverse at the free input.

We replace the fluctuation assumptions by the following direct entry conditions.
After a possible common deterministic diagonal unitary change at each size, take independent Hermitian letters of the form
\[
             W_{j,il}=\frac1{\sqrt n}\sum_{\epsilon\in I_j}
                           c_{j\epsilon}\theta_\epsilon Z_{j\epsilon,il},
   \quad \theta_+=1,\quad \theta_-={\rm i},\quad
                \sum_{\epsilon\in I_j}c_{j\epsilon}^2=1\quad (i<l).
\]
Here \(I_j\subseteq\{+,-\}\) and the weights are real and deterministic, common over the strict upper positions of each letter, and may vary with size without any lower bound on their nonzero moduli.
Omit unused components.
The full real vectors \(Z_{il}\) are independent at different pairs, centered with every coordinate of variance one.
At **each** pair require
\[
 \mathbb E Z_{il} Z_{il}^{\mathsf T}\succeq c I,\qquad
   \|Z_{il}\|\le C\sqrt{n/d_n},\qquad
     d_n=e^{s_n},\quad 0<s_n\le \log n,\quad
          \frac{s_n^2}{\log n\,\log\log n}\longrightarrow\infty .       \tag{1}
\]
The components on one pair may be dependent.
Then almost surely on the whole sequence the eigenvalue probabilities of \(R_n\) converge weakly to the Brown probability of \(R_\infty\), using algebraic multiplicity, output order \(m\), masses \(1/(mn)\) and the normalized free output trace.
The logarithmic potentials after subtracting their respective unit disk averages converge almost surely in all local \(L^v\), \(1\le v<\infty\).
The mean eigenvalue probabilities converge weakly and the centered norm errors on fixed disks tend to zero in every positive finite moment.

For example, use independent standardized Bernoulli variables with parameters \(p_{j,il}\in[d_n/n,1/2]\) that can vary with the position and letter, with a single real or imaginary component per letter.
Their absolute values are bounded by \(\sqrt{n/d_n}\).
One can take \(d_n=\exp((\log n)^\alpha)\) for any \(1/2<\alpha<1\).
Thus the expected number of nonzero indicators per row can be of this order, below every positive power of \(n\).
The indicators here are before centering.
This result leaves open general bounds at logarithmic degrees and general phase variation.

<a id="argument"></a>
<a id="bounds"></a>
## Uniform nullity bounds and auxiliary substitutions

Take \(\ell=\log n,\ v_0=\log\ell,\ \rho=\sqrt{v_0/\ell}\).
Use \(g\) for the total number of retained components.
Take a deterministic subsequence for each of the finitely many component patterns and choices of largest components, including the reference signs.
Each physical entry has variance \(1/n\) by the perpendicular directions.
All retained real components obey (L-off), since \(d_n\to\infty\), and the physical letters do also.
Use the [signed reference, full equations and identity drives](Yin_C_F0727_v1.md#statement).
On the compact regular charts and sheets there, use their fixed strict groups \(Q^*,M_z,Q^*\) of total order \(d=m+3q\), where \(q\) is the order of the denominator.
Only the [simultaneous disk prescription](Yin_C_F0728_v1.md#input) in the spectral argument will be replaced.

Write \(X_\lambda\) for a real matrix with upper entries \(Z_{\lambda,il}/\sqrt n\) and lower entries given by sign \(+1\) or \(-1\) according to its real or imaginary component.
Use \(\mathbb H_\lambda\) for the doubled channel action as in the identity drives and put
\[
            N_\lambda=\theta_\lambda\mathbb H_\lambda,\qquad
            N_0=\mathbb H_0 .
\]
Thus the full scalar noise is \(X_\lambda\) with coefficient \(N_\lambda\), since the imaginary component has a real skew symmetric site matrix times \({\rm i}\).
The second channel orientation is exactly the transposed pencil with these conventions.
All fixed repetitions on drives and columns use the same maps on the left of the matrices being vectorized.

In the algebra calculation use the reference noises \(\theta_{\epsilon_*}N_j^{\rm ref}\), where \(N_j^{\rm ref}\) is the doubled coefficient of the signed reference and \(\epsilon_*\) is the largest component in modulus for that letter.
This normalization absorbs the fixed phase into each channel matrix.
It does not change the normalized algebra or the terminal spaces, as one can absorb the nonzero phase into the corresponding complex substitution variable.
Use a single real auxiliary substitution of bounded order for these phased reference noises, invertible on a neighborhood of each chart center.
Indeed [the simultaneous substitution](Yin_C_F0681_v1.md#levels) can be taken in the noises including their phases.
A nonzero complex polynomial determinant on the auxiliary matrix entries is nonzero somewhere on their real points, by the univariate polynomial identity applied successively.
By [generic invertible substitution](Yin_C_F0418_v6.md#generic), for separate orientations, fixed groups and their transposes and also the isolated denominator \(Q\), take a common multiple of the needed orders and the product of their nonzero determinant polynomials.
At a regular point this gives simultaneous invertibility, after which continuity gives bounded inverses on a smaller compact neighborhood.
Use the finite covers on the compact exhaustions, restricting the disk arguments to neighborhoods with room for their dilates.
If the paired active order is zero, use the [empty comparison](Yin_C_F0627_v1.md#assembly) and there is no need for the subsequent prescription.
A choice for \(Q\) alone can also be fixed separately.
In the physical system distribute the auxiliary matrices to the largest component of each letter, dividing by its **real** coefficient and using zero on the others.
Indeed the reference already contains the phase \(1\) or \({\rm i}\) of that component.
That real coefficient has absolute value at least \(1/\sqrt2\), so the substituted matrices agree with the reference and the auxiliary bounds remain uniform.

By the [fixed-order kernel estimate (6)](Yin_C_F0733_v1.md#nullity) we have
\[
                 \dim\ker Q(W)=O(\rho n),\qquad
            \operatorname{nullity}(\text{unbordered system})
                                                  =O(\rho n)            \tag{2}
\]
almost surely eventually, uniformly on the fixed compact charts.
In fact the vector law (1) gives both covariance bounds there since the sum of variances is \(g\).
The substitutions after realification are invertible with bounded inverses because their auxiliary entries are real.
The sufficient amplified test applies on every real subspace, and the real nullity is twice the complex nullity.
Use this argument on the individual fixed-order systems before stacking the levels.
All Gaussian lists for the full forces may therefore be taken from deterministic prefixes of total width \(O(\rho n)\).
Any ordinary preparation can include these prefixes, whose width is \(o(n)\).
The estimates for the enlarged list of observed drives use the same original independent, unmasked lists.
No omission is made in those full equations.

<a id="separate"></a>
## Isolating one level by products for pairs of levels

For the fixed tolerances, support and width parameters of [the growing level count](Yin_C_F0736_v1.md#statement), use \(h=\lceil A\ell/s_n\rceil\) with \(A\) fixed sufficiently large as in that count, also taking \(A\ge2\).
Use the same bounded number of axes over the levels.
Apply the [weighted product spaces](Yin_C_F0734_v1.md#statement) to the direct sum of the \(h\) tuples with the same auxiliary choice, repeated as necessary on the vectorized columns.
Their complex dimension is \(O(h)\) since each individual orientation at one level has bounded order and the list is block diagonal.
Use the separate padded scalar as there.
The dimension condition for [recovery on the full square](Yin_C_F0735_v1.md#statement) therefore holds.

The flag hypothesis of that recovery holds on small regular neighborhoods.
Indeed in the reference generators choose at the center a positive polynomial acting invertibly on each noisy strict diagonal factor, as in [the simultaneous positive expression](Yin_C_F0727_v1.md#actions).
This uses the invertible substitution above, for which the same noise ideal is available by the change of substitution in the simultaneous substitution argument.
On a neighborhood all the indicated diagonal inverses stay bounded.
Each reference generator can be used in the physical tuple by division by the largest real coefficient of its letter, with the phases already included.
On a noiseless factor all physical noises vanish.
Thus a fixed length and uniform coefficient and inverse bounds work on the entire stack for each such chart, with the physical size \(d\) for the length in recovery.
The additional padding satisfies the same hypothesis.

For the target lists use [the directional test for the actual images](Yin_C_F0727_v1.md#images).
Include its fixed additional reference terminal generators in the ideal of the nonconstant selectors.
All expressions in this paragraph use the normalized reference input algebra and its terminal space, with the common substitution just chosen.
Use the [products through an idempotent and first-noise inclusion](Yin_C_F0695_v1.md#lists).
We may take finite bounded lists at a single level with each terminal generator of the form
\[
                            L_0 e_a R_0 F_{bc} ,                       \tag{3}
\]
where \(L_0,R_0\) are reference words and \(e_a\) is a reference input idempotent for a nonconstant orbit.
The two orientations are used together in the signed algebra.
Indeed the reference middle maps are bounded sums of these by [the single-level ideal calculation](Yin_C_F0727_v1.md#levels).
Use the fixed regular exclusions for these expressions.
A change of the common auxiliary substitution of the same or repeated order preserves the spaces, and a fixed expression can be converted by the inverse of the substitution ratio, expanded by its characteristic polynomial on the compact.
All single-level lengths and sums of coefficient moduli here are bounded independently of \(n\) and \(h\).
The idempotents have positive expressions in the reference generators, since their selected diagonal types are noisy and their action on noiseless factors vanishes.
In detail the construction at a selected type uses the positive noise ideal, as in [the simultaneous selector construction](Yin_C_F0628_v1.md#actions).
Equivalently in the quotient by that ideal each selected idempotent is zero, since there is a positive element acting as identity on all noisy diagonal factors and multiplying the idempotent by one minus this element gives a strictly triangular matrix.

We need to represent the single-level targets on the entire tuple without a size-dependent bound for the order of vanishing of a determinant in \(h\) variables.
Use **only pairs** of levels for this purpose.
For almost every pair \((z_i,z_j)\) the joint normalized input algebra contains \(e_a(z_i)\) on the first level and zero on the second, by the simultaneous substitution and separation argument above.
In that argument the idempotent for the chosen nonconstant type on the pair vanishes identically on the other summand by triangularity.
It generates on the first summand the ideal of the original selector, by equality of the diagonal actions and nilpotence modulo either ideal.
Surjectivity of restriction gives the asserted element.
This uses no independent prescription on a constant type.

At these two levels the element \((e_a(z_i),0)\) belongs to every positive power of the joint noise ideal by idempotence.
Indeed if the selector was first obtained in the unital algebra, the argument using a positive element on the noisy factors also works on the pair.
Use words of length at least \(d\) and bounded above by \(d\) plus the dimension bound for the algebra on two levels.
Their span contains this power at order \(d\) by stabilization of the unital word spans.
At these lengths every word vanishes on the padded component.
The matrix of these words is fixed in the two sheet variables and is holomorphic on the regular chart, without the changing component weights.
Take a maximal nonidentically zero minor on the connected chart.
Consistency minors vanish identically, since the representation holds almost everywhere.
When the selector is nonzero, the chosen minor is of positive order.
By [the fixed-dimensional sublevel estimate](Yin_C_F0727_v1.md#levels) there are constants \(C',\zeta>0\) such that at threshold \(t\in(0,1)\) the area in the pair of variables with minor modulus below \(t\) is at most \(C't^\zeta\).
One can use the least exponent on the finitely many relevant pairs of sheet charts and lists.

Take \(t=n^{-C_1 h}\) with \(C_1\zeta>3\).
For a compact chart of area \(V_0\), the union over all ordered pairs of levels and the fixed lists costs at most
\[
               C'' h^2 \max(1,V_0)^h n^{-C_1\zeta h}=o(n^{-h}).        \tag{4}
\]
On every remaining tuple, solve by the fixed minor on each pair.
Use the resulting polynomial in the reference generators on **all** levels with the same coefficients.
Its value is \(e_a(z_i)\) at \(i\) and zero at \(j\), with no requirement on the other summands.
Multiply these \(h-1\) expressions over \(j\ne i\).
Idempotence gives \(e_a(z_i)\) at \(i\), and every other level has a zero factor.
Insert this product for \(e_a\) in (3).
After converting the reference noises to physical ones, the resulting terminal expression for the single-level generator uses lengths between \(d\) and \(C_2 h\) before the final inverse block and has sum of coefficient moduli at most
\[
                          \exp(C_3 h^2\ell).                           \tag{5}
\]
This follows from Cramer's rule with bounded cofactors on each pair, the bounded single-level words and the bounded conversion per symbol.
In particular the exponent remains at most a fixed power of \(\log n\).
No estimate for a minor selected separately in growing dimension was used.

<a id="scalar"></a>
## Scalar hypotheses for the row sampling argument

Use the full response equations and scalar and vectorization conventions in the growing level count, including \(D_*=h b_0 d_*\) stacked entries at each site.
If \(x_i\) is the corresponding input column, set \(w_{i\lambda}=N_\lambda x_i\).
Write \(\mathcal U\) for the finite list of images of the individual targets by all \(N_\lambda\) and \(N_0\), on each level and axis with the appropriate placement on the drives.
Include the enlarged terminal list (3).
Each drift image is a bounded sum of actual noise images of that enlarged list by the first-noise inclusion and the reference conversion.
Whenever a nonzero target occurs, choose a reference generator with a nonzero noise image at each level.
This is possible off the regular exclusions by the same inclusion and the invertible substitution.
The nonzero images in distinct level and axis slots have disjoint support, so
\[
                            \dim\operatorname{span}\mathcal U\ge h b_0 .
\]
If all targets are zero, zero parameters suffice throughout.

Let \(f\) be any complex row such that
\(\max_\lambda |f w_{i\lambda}|\le1\) off \(n/\ell^3\) sites.
For each fixed \(\lambda\) apply full-square recovery with
\[
                   y_i(L)= f N_\lambda L x_i,\qquad
                   \psi_i(H)= f N_\lambda H F_i^{\rm full},
\]
where \(F_i^{\rm full}\) denotes the force on the entire stack.
The products here always use left actions on the response matrices.
These are functionals on the corresponding input and terminal spaces, as follows also by padding and evaluation with zero extra input and force.
The equations of recovery hold by right multiplication in the functionals and the full equations on \(x_i\).
The supported parts are on the common bounded support \(P\), and the rest uses the unmasked lists in (2).
Indeed the row \(f N_\lambda\) is common to all sites, so each Gaussian column still has a single functional for its coefficient.
The assumption on \(f\) is the empty-word observation for these systems.
The first conclusion and (4) of full-square recovery show that
\[
        f w_{i\lambda}=t_{f\lambda}Y_i^\circ+e_{i\lambda}',\qquad
               |e_{i\lambda}'|\le e^{C_4\ell^2} \quad(i\in[n]).        \tag{6}
\]
The common columns \(Y_i^\circ\) use the real site matrices \(X_\lambda\), have length at most \(|P|\sum_{j=0}^d g^j\), and do not depend on \(f,\lambda\) or the number of levels.

For each of (3) placed on an individual level, use (5) in the terminal conclusion of full-square recovery.
The weight factor is at most \(\omega^{-C_2 h}\).
The full terminal force evaluations on the corresponding single-level matrix are consequently bounded by \(\exp(C_5(h^2\ell+\ell^2))\) on every site.
The same is true of their Gaussian parts by (3) of full-square recovery and the weighted terminal norm, since the Gaussian list has bounded operator norm eventually.
Subtract to recover the supported parts.
At the sites of \(P\) these scalar values are linear combinations of the fixed scalar drives, with coefficients the evaluations by \(fN_\lambda\) on the corresponding single-drive and single-axis matrix placements.
This follows because the source on each drive is the identity on the two diagonal channel blocks.
All placements at other levels give zero by construction.
The common scalar source matrix has least stretch at least \(n^{-C}\) on this fixed number of coordinates.
Applying its left inverse gives
\[
                     \max_{u\in\mathcal U}|f u|
                                \le \exp(C_6(h^2\ell+\ell^2)),         \tag{7}
\]
where the drift images are included by the first-noise inclusion.
These estimates use the actual individual targets, without selecting a well-conditioned basis of their span.
They give (1) of the growing level count with \(C_0=3\) and a sufficiently large fixed \(C_1\) there.

<a id="limit"></a>
## From the simultaneous prescription to the actual spectra

Choose the primary width and all packet, site and area parameters of [the signed component disk test](Yin_C_F0728_v1.md#counts) first.
They use only the fixed lists and the fixed positive tolerances.
After the size \(k_0\) of each leaf assignment has been specified, fix \(A\) in the growing level count.
The length in (6) is bounded before this choice.
All the hypotheses for [its probability and relative area conclusion](Yin_C_F0736_v1.md#probability) hold by (2), (4), (6), (7) and the target dimension estimate.
In particular the prefix dimension and per-level nullity are \(o(n)\).
All estimates used for the scalar hypotheses were simultaneous on the original samples.
They require no conditioning on success of any changed member.
We obtain the prescription almost surely eventually on every coarse disk of radius \(n^{-1/200}\), since this radius exceeds \(n^{-1/4}\).
Its cost is \(\exp(n/\ell^7)\) with one common scalar parameter for the two drives on an axis.
The possible exceptional area can depend on the assignment as required.

We check the other probabilistic uses of the entry assumptions in the signed component comparison.
For its ordinary preparation the [vector observation estimate](Yin_C_F0710_v1.md#statement) uses the covariance of the normalized coordinates with their fixed unit phases, independence on distinct pairs and their marginal (L-off).
The covariance lower bound is retained by those phases.
The ordinary schedules may be slow apart from the indicated deterministic Gaussian prefixes and the required switching sizes, all sublinear.
The full inverse is always the original bordered inverse, with width determined by the actual denominator.
For the [candidate records and primary pools](Yin_C_F0713_v1.md#records) the normalized two real coordinates have the stipulated lower covariance, and each individual component has (L-off).
The [single-coordinate experiment](Yin_C_F0441_v1.md#sampling) has its scalar marginal assumptions as well.
These arguments allow thinning to the same slowly diverging mark parameter at most \(\ell\).
They do not require a fixed power lower bound on the average degree.

Consequently [the primary cube comparison](Yin_C_F0728_v1.md#primary) works with the original fixed widths and heights.
The [two replacements](Yin_C_F0728_v1.md#secondary) use the prescription just proved at the actual alternatives, with the same primary list fixed over the disk.
The first-coordinate lower bound in the two-component calculation uses the larger physical weight.
The smaller weight can still tend to zero arbitrarily fast.
Neither the number of replacements nor the sizes of their supports depend on \(h\).
The [subdisk argument](Yin_C_F0728_v1.md#subdisks) therefore applies to the same numerators of degree \(O(n)\).
The growth of the number of levels was used only to establish the simultaneous prescription.
No new dimensions or coefficients involving that number occur in the probes, the exclusions on the sites or the level comparison.

Finally [the almost sure transfer and determinant limit](Yin_C_F0728_v1.md#transfer) use these fixed-width estimates on the actual physical letters, the original scaling \(n/\ell^6\), and the signed component bounds for each individual Hermitian array.
The latter only use the marginal conditions already checked.
Thus the argument gives local convergence in area up to one scalar per size for the potentials of the output probabilities.
The centered kernel bounds and the Laplacian in that transfer give all the asserted conclusions.
A countable exhaustion by regular compact sets and tolerances and the finitely many size patterns give the full sequence under the original coupling.
The free identification is for the original affine realization and no modification of the singular sample inverse was used.

## Current assessment

[Selected decision](#decision-subpower-degree-reviewed)

## Assessment history

### Decision subpower-degree-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:06 |
| status | open |
| reason | The proposed proof uses an explicit real nullity bound, two-level selectors to separate the growing tuple and the full weighted product estimates to verify the prescription on the original samples. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Below fixed positive powers](#statement) | Almost sure weak and centered convergence for signed components at the stated entry scales and zero diagonals, with the original realization on singular samples. |
| argument | [Fixed orders](#argument) | Auxiliary substitutions, uniform nullity, quantitative separation of levels and the full scalar inputs. |
| support | [Separating the levels](#separate) | A two-level matrix minor and a product over the other levels with a deterministic exceptional area. |
| support | [Scalar hypotheses](#scalar) | Single-drive force test, actual target images and the list of site words of fixed physical length. |
| support | [Comparison](#limit) | Order of choices and passage from the growing prescription to the fixed disk, probe and determinant estimates. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention and operator contract. |
| dependency | [fixed affine realization and signed components](Yin_C_F0728_v1.md#statement) | Physical realization, one or two real components per letter and output normalization. |
| dependency | [signed reference, full equations and identity drives](Yin_C_F0727_v1.md#statement) | Channel coefficients, both orientations and identity drives with one change of scale. |
| dependency | [simultaneous disk prescription](Yin_C_F0728_v1.md#input) | Sufficient simultaneous prescription at the alternative and its order of quantifiers. |
| dependency | [the simultaneous substitution](Yin_C_F0681_v1.md#levels) | Separation and joint ideals on a pair of different levels, and compatibility under changes of substitution. |
| dependency | [generic invertible substitution](Yin_C_F0418_v6.md#generic) | Existence before choosing the common real auxiliary matrices. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | The case without active copies. |
| dependency | [fixed-order kernel estimate (6)](Yin_C_F0733_v1.md#nullity) | Uniform bound on the denominator and unbordered nullities using realification. |
| dependency | [the growing level count](Yin_C_F0736_v1.md#statement) | Dimension, width, scalar and rate assumptions for the conditional prescription. |
| dependency | [weighted product spaces](Yin_C_F0734_v1.md#statement) | Input and terminal functional norms, real auxiliary blocks and padding. |
| dependency | [recovery on the full square](Yin_C_F0735_v1.md#statement) | All-site response estimates and Gaussian coefficients after an almost full set of observations. |
| dependency | [the simultaneous positive expression](Yin_C_F0727_v1.md#actions) | Physical length and a polynomial acting invertibly on noisy diagonal factors. |
| dependency | [the directional test for the actual images](Yin_C_F0727_v1.md#images) | Actual listed targets and their first noise images. |
| dependency | [products through an idempotent and first-noise inclusion](Yin_C_F0695_v1.md#lists) | Fixed generators and the drift inclusion with bounded coefficients. |
| dependency | [the fixed-dimensional sublevel estimate](Yin_C_F0727_v1.md#levels) | Single-level target ideals and polynomial area of the two-variable sublevel set. |
| dependency | [the simultaneous selector construction](Yin_C_F0628_v1.md#actions) | Realization of the reference idempotents in the simultaneous input algebra. |
| dependency | [the signed component disk test](Yin_C_F0728_v1.md#counts) | Counts, exponents, degree tests and two-cut disk argument. |
| dependency | [its probability and relative area conclusion](Yin_C_F0736_v1.md#probability) | Row experiment and simultaneous prescription with relative area at the required radius. |
| dependency | [vector observation estimate](Yin_C_F0710_v1.md#statement) | Ordinary preparation on the signed real components. |
| dependency | [candidate records and primary pools](Yin_C_F0713_v1.md#records) | Two-coordinate candidate selection and physical changes. |
| dependency | [single-coordinate experiment](Yin_C_F0441_v1.md#sampling) | One-coordinate mark experiment. |
| dependency | [the primary cube comparison](Yin_C_F0728_v1.md#primary) | Simultaneous maxima and fixed grouped widths. |
| dependency | [two replacements](Yin_C_F0728_v1.md#secondary) | Both oriented sums and the first-coordinate estimate. |
| dependency | [subdisk argument](Yin_C_F0728_v1.md#subdisks) | Control after choosing the changed leaves. |
| dependency | [the almost sure transfer and determinant limit](Yin_C_F0728_v1.md#transfer) | Common exclusion, coefficient and volume comparisons, then the centered and weak conclusions. |

### Decision subpower-degree-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:13 |
| status | proved |
| reason | The independent review verifies real auxiliary substitutions, pairwise separation and its product area cost, uniform scalar and rank inputs for the selected number of levels, and the unchanged spectral comparison. These conclusions require the stated component covariance and size bounds at every pair and zero diagonals. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Below fixed positive powers](#statement) | Almost sure weak and centered convergence for signed components at the stated entry scales and zero diagonals, with the original realization on singular samples. |
| argument | [Fixed orders](#argument) | Auxiliary substitutions, uniform nullity, quantitative separation of levels and the full scalar inputs. |
| support | [Separating the levels](#separate) | A two-level matrix minor and a product over the other levels with a deterministic exceptional area. |
| support | [Scalar hypotheses](#scalar) | Single-drive force test, actual target images and the list of site words of fixed physical length. |
| support | [Comparison](#limit) | Order of choices and passage from the growing prescription to the fixed disk, probe and determinant estimates. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention and operator contract. |
| dependency | [fixed affine realization and signed components](Yin_C_F0728_v1.md#statement) | Physical realization, one or two real components per letter and output normalization. |
| dependency | [signed reference, full equations and identity drives](Yin_C_F0727_v1.md#statement) | Channel coefficients, both orientations and identity drives with one change of scale. |
| dependency | [simultaneous disk prescription](Yin_C_F0728_v1.md#input) | Sufficient simultaneous prescription at the alternative and its order of quantifiers. |
| dependency | [the simultaneous substitution](Yin_C_F0681_v1.md#levels) | Separation and joint ideals on a pair of different levels, and compatibility under changes of substitution. |
| dependency | [generic invertible substitution](Yin_C_F0418_v6.md#generic) | Existence before choosing the common real auxiliary matrices. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | The case without active copies. |
| dependency | [fixed-order kernel estimate (6)](Yin_C_F0733_v1.md#nullity) | Uniform bound on the denominator and unbordered nullities using realification. |
| dependency | [the growing level count](Yin_C_F0736_v1.md#statement) | Dimension, width, scalar and rate assumptions for the conditional prescription. |
| dependency | [weighted product spaces](Yin_C_F0734_v1.md#statement) | Input and terminal functional norms, real auxiliary blocks and padding. |
| dependency | [recovery on the full square](Yin_C_F0735_v1.md#statement) | All-site response estimates and Gaussian coefficients after an almost full set of observations. |
| dependency | [the simultaneous positive expression](Yin_C_F0727_v1.md#actions) | Physical length and a polynomial acting invertibly on noisy diagonal factors. |
| dependency | [the directional test for the actual images](Yin_C_F0727_v1.md#images) | Actual listed targets and their first noise images. |
| dependency | [products through an idempotent and first-noise inclusion](Yin_C_F0695_v1.md#lists) | Fixed generators and the drift inclusion with bounded coefficients. |
| dependency | [the fixed-dimensional sublevel estimate](Yin_C_F0727_v1.md#levels) | Single-level target ideals and polynomial area of the two-variable sublevel set. |
| dependency | [the simultaneous selector construction](Yin_C_F0628_v1.md#actions) | Realization of the reference idempotents in the simultaneous input algebra. |
| dependency | [the signed component disk test](Yin_C_F0728_v1.md#counts) | Counts, exponents, degree tests and two-cut disk argument. |
| dependency | [its probability and relative area conclusion](Yin_C_F0736_v1.md#probability) | Row experiment and simultaneous prescription with relative area at the required radius. |
| dependency | [vector observation estimate](Yin_C_F0710_v1.md#statement) | Ordinary preparation on the signed real components. |
| dependency | [candidate records and primary pools](Yin_C_F0713_v1.md#records) | Two-coordinate candidate selection and physical changes. |
| dependency | [single-coordinate experiment](Yin_C_F0441_v1.md#sampling) | One-coordinate mark experiment. |
| dependency | [the primary cube comparison](Yin_C_F0728_v1.md#primary) | Simultaneous maxima and fixed grouped widths. |
| dependency | [two replacements](Yin_C_F0728_v1.md#secondary) | Both oriented sums and the first-coordinate estimate. |
| dependency | [subdisk argument](Yin_C_F0728_v1.md#subdisks) | Control after choosing the changed leaves. |
| dependency | [the almost sure transfer and determinant limit](Yin_C_F0728_v1.md#transfer) | Common exclusion, coefficient and volume comparisons, then the centered and weak conclusions. |
| review | [Independent review](../audits/reviews/Yin_R_F0741_v1.md#finding) | Independent review of the almost sure comparison with some degrees below every positive power. |
