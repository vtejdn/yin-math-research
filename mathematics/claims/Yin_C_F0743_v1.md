---
author: Yin
---

# Almost sure convergence for rotating components at subpower degrees

<a id="statement"></a>
## Conditions on the upper entries

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take [the rotating realization](Yin_C_F0732_v1.md#statement), including all the fixed strict flags, repeated factors, extensions and noiseless layers, independent physical letters, zero diagonals, real component normalizations, full covariance and marginal (L-off) assumptions there.
Keep the fixed affine realization
\[
 R_n=D_{\rm out}(W)-C(W)Q(W)^\dagger B(W),\qquad
 R_\infty=D_{\rm out}(s_{\rm free})
       -C(s_{\rm free})Q(s_{\rm free})^{-1}B(s_{\rm free})
\]
with \(Q(s_{\rm free})\) injective at the free standard semicirculars.
The inverse in the free model may be unbounded and affiliated.
Use the Moore–Penrose convention on the specified realization even on singular samples.
After a possible common deterministic diagonal unitary change at each size the strict upper positions have the form
\[
   W_{j,il}=\frac{\chi_j}{\sqrt n}
               (a_j\xi_{j1,il}+{\rm i} b_j\xi_{j2,il}),
       \quad |\chi_j|=1,\quad a_j^2+b_j^2=1,\quad
                                    |a_j|\ge 1/\sqrt2\quad(i<l)
\]
with deterministic phases and real weights common within each letter and size.
One component is allowed with \(b_j=0\) and the other variable omitted.
There is no lower bound for \(|b_j|\) or the distance of \(\chi_j\) from the axes.
Take independent real vectors on different pairs, with every coordinate centered of variance one and the covariance of the full retained vector \(\xi\) at least \(c I\) on every pair.
No independence between coordinates within a letter is required.

Replace the fluctuation bound there by the following one.
Use the [conditional records](Yin_C_F0739_v1.md#statement) for the normalized real coordinates.
Thus with
\[
   \ell=\log n,\quad v=\log\ell,\quad
       0<s\le\ell,\quad a_n'\ge0,\quad
                       (v+a_n')\ell/s^2\longrightarrow0
\]
require independent records at different pairs with
\[
     \xi=b+Z',\quad b=\mathbb E(\xi\mid\mathcal D),\quad
      \mathbb E Z'(Z')^{\mathsf T}\succeq c e^{-2a_n'}I,\qquad
                     \|Z'\|\le C\sqrt n e^{-s/2} .                     \tag{1}
\]
The offset \(b\) and the sequence \(a_n'\) are unrelated to the weights \(a_j,b_j\).
Also assume that on the given coupling, almost surely eventually,
\[
                     \max_{i<l}\|\xi_{il}\|\le\sqrt n\,\ell^{C_0}        \tag{2}
\]
for a fixed \(C_0\ge1\).
In particular the statement holds for every coupling when the size bound holds in the individual laws or the probabilities of its failure are summable.

Then the eigenvalue probabilities of \(R_n\) converge weakly almost surely on the full sequence to the Brown probability of \(R_\infty\), with masses \(1/(mn)\), algebraic multiplicity and normalized free output trace for output order \(m\).
The mean probabilities converge weakly.
The log potentials centered by their respective unit disk averages converge almost surely in all local \(L^p\), \(1\le p<\infty\), with convergence to zero in every positive finite moment of the centered norm errors on fixed disks.

For example, one can take standardized Bernoulli variables of parameter between \(e^s/n\) and \(1/2\) for each upper coordinate, independent within each size, with \(s=(\log n)^\alpha,\ 1/2<\alpha<1\).
Use the zero offset record.
The common phases can tend to the imaginary axis at any rate, and the second weight can be zero or as small as \(e^{-n^2}\).
The bound (2) is met by the laws since each standardization is bounded by \(\sqrt n e^{-s/2}\).
This does not assert an uncentered limit.
The [zero-diagonal divergence example](Yin_C_F0732_v1.md#example) also meets (1)–(2).

<a id="argument"></a>
<a id="ordered"></a>
## The ordered estimate on this coupling

Use independent pair records in law, extending the given samples by conditional distributions as in [the comparison with offsets](Yin_C_F0739_v1.md#inputs).
Use \(\rho=\sqrt{(v+a_n')/\ell}\), so \(\rho\ell/s\to0\).
For a retained component \(\lambda\) take the real symmetric site array \(X_\lambda\) with upper entries \(\xi_{il,\lambda}/\sqrt n\) and zero diagonal.
We first explain the use of [the ordered estimate](Yin_C_F0741_v1.md#statement) and [the recovery estimate (2)](Yin_C_F0742_v1.md#statement) when the size bound (2) holds only eventually.

The triangle norm estimate in their proofs holds on this coupling.
To see it, temporarily replace by zero every upper vector violating (2), and its reflection.
The lost means of the raw entries are \(O(1/(\sqrt n\ell^{C_0}))\) by the second moment.
Use the moment proof after centering and division by \(2\ell^{C_0}\) on the matrix scale as in [the clipping argument](Yin_C_F0738_v1.md#clip).
In more detail the resulting strict triangle has centered entries bounded by one and of variance at most \(C'/n\).
The trace estimate for the power \(\lceil\ell\rceil\) bounds its norm by \(\ell^2/4\) eventually with summable exceptions since the extra constant has no effect on summability.
Thus the centered unscaled norm plus the norm of the matrix of means is at most \(\ell^{C_0+2}\) eventually.
By (2) these triangles agree with the original ones almost surely eventually after restoring their means.

All remaining probability tests in the [ordered Fourier bound](Yin_C_F0741_v1.md#fourier) and [lower bound in squared norm](Yin_C_F0742_v1.md#squares) use the original vectors.
The former uses conditional copies sharing an offset, and the latter uses the fourth moment of the difference from such a copy, so both need only (1) at fixed data.
The [uniform net count](Yin_C_F0741_v1.md#nets) and the nets for the squared norm control violations **on** the triangle norm test, without conditioning on it.
The Gaussian projections can be tested independently of this restriction, conditional on the arrays.
This proves the same estimates on the given coupling.
All applications to the selected samples below are on these simultaneous tests.
They impose no bound on a record drawn conditionally after selecting a rare section of the marks.

<a id="substitution"></a>
## Substitutions and the individual levels

Use the [paired algebra with the marked occurrence](Yin_C_F0732_v1.md#directions) on deterministic subsequences with fixed component counts and reference signs.
The actual coefficients for the two orders are \(N_\lambda^+,N_\lambda^-\), with phases \(\chi_j\) or \({\rm i}\chi_j\) on the component in the physical first orientation.
Their second blocks are paired by the exact flip.
In particular they have the commuting sign multipliers required in the recovery estimate.
Use the fixed real reference substitution on the signed reference generators as in [the fixed-order calculation](Yin_C_F0737_v1.md#bounds), with the reference phase already in the coefficient.
Use all the original regular chart and sheet exclusions and the actual unbordered square and transpose.

We detail how to take the real auxiliary matrices needed for the estimate.
In the first component write \(A_j\) for the unweighted channel matrix of letter \(j\) in the reference coordinates.
The positive-reference coefficient \(\operatorname{diag}(A_j,A_j^{\mathsf T})\) is the sum of its two orders divided by \(2a_j\Re\chi_j\).
The phased negative reference \({\rm i}\operatorname{diag}(A_j,-A_j^{\mathsf T})\) is their difference divided by \(2a_j\Im\chi_j\).
The denominators in use have modulus at least one.
Thus the reference substitution uses real bounded multiples of its original real matrices on the two orders.

Add one auxiliary summand with plus alone and one with minus alone.
For either sign, use the larger component only.
On each individual orientation the nonzero scalar multiples of the original letters preserve existence of an invertible complex substitution at a common order.
The finite determinant open sets for the two orientations and the fixed groups intersect and admit a real point, as in the fixed-order calculation.
This gives a single choice working in a neighborhood of the regular level, phases and larger weights.
Use compact subsets and finitely many such neighborhoods with bounded inverse norms.
One can first take a further deterministic subsequence with convergent phases and weights and work near the limits.
Equivalently one can work simultaneously on the finite cover, subdividing the regular charts and the size subsequences as needed.
Use a bounded common order \(r\) for the direct sum.
This order, the number of components \(g\) and the bound \(d=m+3q\) on the physical block sizes are fixed before the level count.
The auxiliary data for the additional two summands enter only the estimates and are independent of the selected probes and changes.

By the second part of [the ordered kernel calculation](Yin_C_F0741_v1.md#nets), the kernel dimensions of \(Q(W)\), the unbordered system and its transpose are \(O(\rho n)\) almost surely eventually on these charts.
For the denominator take its own real reference substitution if needed.
Indeed the sufficient amplified test applies in realification with both signs as formal generators.
Use this before taking the growing direct sum.
The total deterministic prefix width of the Gaussian lists for the full equations can be taken \(O(\rho n)\).
Keep the actual inverse with its actual width.

Use \(h=\lceil A\ell/s\rceil\) levels, with the fixed \(A\) chosen below.
Use the [positive polynomial and two-level selectors](Yin_C_F0737_v1.md#separate) on the reference summand.
Their positive expressions and terminal representations are still available in the larger substitution.
Indeed the inverse blocks on the reference summand are unchanged, and the conversion to the ordered generators above has fixed bounded cost per occurrence.
Every physical generator vanishes on noiseless diagonal factors and the reference polynomial acts with bounded inverse on the noisy ones on a sufficiently small chart.
The weighted product spaces of the enlarged substitution have dimension \(O(h)\), since they still preserve the bounded individual blocks at each level, with identical repetitions on the matrix columns.
The hypotheses on the flags and order in the recovery estimate follow.
The two auxiliary orders added to the reference one do not affect the minors used in the two-level argument.
Thus outside deterministic product area \(o(n^{-h})\), each required reference terminal generator at its own level and zero on the others has a representation by words of positive length at most \(C'h\) before the final inverse block with sum of absolute coefficients at most \(\exp(C'h^2\ell)\).

<a id="columns"></a>
## A quotient for the two pools

Use [the assigned targets and widths](Yin_C_F0731_v1.md#statement) for the rotating directions, with the full unmasked Gaussian lists and all equations on every site.
Take centers, primary sites and all the assigned leaves inside the middle half, retaining the conditions on the source least stretch and one parameter on each axis as there.
The response list \(x_l\) of dimension \(D=h b_0 d_*\) stacks the matrix entries of both orientations, with \(b_0\) the width and \(d_*\) the per-axis dimension per level.
Write \(\mathbb N_\lambda^\sigma,\mathbb N_0\) for the corresponding repeated left actions.
Take \(\mathcal U\) to be the finite list of the individual drift and both noise images of the prescribed targets in their separate axis, drive and level slots, including the enlargement in [the two-pool construction](Yin_C_F0731_v1.md#columns).
As in [the scalar test at growing order](Yin_C_F0737_v1.md#scalar) each drift image is a bounded sum of actual noise images on this list by the reference conversion.
Whenever the targets are nonzero its span has dimension at least \(h b_0\), by the same individual placements.
Zero targets need no test.

Use [the short-product quotient (16)](Yin_C_F0742_v1.md#quotient) for the full input, with
\[
  U=\operatorname{span}_{\mathbb C}
       \{\mathbb N_\lambda^\sigma T_w x_l:
                  l\in P,\ 0\le|w|<d,\ \lambda,\sigma\},\qquad
       \dim U\le K=2g|P|_{\max}\sum_{j=0}^{d-1}(2gr^2)^j .             \tag{3}
\]
Here \(P\) is the common bounded support.
There is just one vector per combination in (3), with all levels present together.
Take the initial and final \(\lfloor\lambda_0 n\rfloor\) sites as a pool \(E\) with \(0<\lambda_0<1/8\) fixed.
Use
\[
        w_{l\lambda}=\mathbb N_\lambda^{\sigma(l)}x_l,\qquad
                 \sigma(l)=-\text{ on the left},\quad
                 \sigma(l)=+\text{ on the right}.
\]
Thus every row of \(I=[n]\setminus E\) sees the same indicated sign at each column in the pool.

For any row \(f\) annihilating \(U\), suppose \(\max_\lambda|f w_{l\lambda}|\le1\) off at most \(\lambda_0 n/4\) sites of \(E\).
For a fixed \(\lambda\) and either sign apply (2) of the recovery estimate to the row \(f\mathbb N_\lambda^\sigma\) in the full equations.
Its empty-word observation is bounded on at least \(\lambda_0 n/2\) sites of the respective end and all additional measurements vanish by (3).
Consequently we have the following two bounds.
\[
    \max_{l\in E,\lambda}|f w_{l\lambda}|\le n^2,\qquad
                   \max_{u\in\mathcal U}|f u|\le \exp(\ell^{C_1}).      \tag{4}
\]
For the second, apply the terminal estimate to the individual-level representations just verified.
The factors from the weights cost at most \(\omega^{-C'h}\), the coefficients at most \(\exp(C'h^2\ell)\).
Subtract the Gaussian part using its coefficient bound and use the polynomial least stretch of the primary source matrix to read each individual coefficient on the two drives.
This is valid at \(P\) since all terminal representations start with positive words.
Apply the drift inclusion to finish (4).

Use [the incidence test for failed pairs](Yin_C_F0736_v1.md#choices) at fixed tolerances, so that \(c_*>0\) is the width surplus, \(\theta,\tau\) are the fixed failure and selection fractions, and \(\gamma=c_*\theta\tau/4\).
Take the same sampling exponent \(a=1/20\).
The input order bound is \(D=B_* h\), \(B_*=b_0 d_*\).
Take \(\delta_1,\lambda_0\) sufficiently small for
\[
             B_*[\delta_1+(4+4g)\lambda_0]<\gamma/8 .
\]
Then choose \(A\) large enough for (2) of the incidence test with the \(K\) of (3).
In particular \(A b_0>K\).
All widths, support sizes and tolerances precede this choice.

Use [the quantile and Gram argument](Yin_C_F0736_v1.md#columns) **in the quotient by \(U\)** on this entire pool, with \(m'=\lfloor\lambda_0 n/(8(D+1))\rfloor\) for the deletion and quantile count.
Lifting any row on the quotient gives a row to which (4) applies under the quantile bound, since after at most \(D\) deletions the missing count including the quantile exceptions is at most \((D+1)m'\).
This applies also to arbitrary multiples of a row annihilating the surviving columns.
Consequently the surviving span in the quotient contains the images of \(\mathcal U\), with dimension at least \(h b_0-K\).
Lift to its full preimage \(B\).
Taking determinant-maximizing rows on the quotient as in that proof now gives the lower Gram bound \(m' I/(2D)\) after any \(m'/2\) more deletions.
By (4) its columns have norms at most \(\sqrt D\,n^2\).
Use the same leverage deletion at threshold \(e^{s/2}/n\).
The initial regularized Gram log determinant is \(O(h\ell)\), so only \(O(nh\ell e^{-s/2})=o(m')\) more sites need be discarded.
Take all surviving sites of the pool for \(J_1\) without a further random subsample.
Normalizing by their Gram sum to covariance identity gives (3) of the quantile and Gram argument with
\[
        \Lambda:B\longrightarrow\mathbb C^{r_0},\qquad
                  \ker\Lambda=U,\qquad 1\le r_0\le D ,
\]
where the listed target image bound is \(\exp(\ell^{C_2})\) for a fixed \(C_2\).
The inverse square root costs only a polynomial after the normalization by \(n\), by the stated Gram bound.
All primary and secondary sites are off the discarded row set \(E\).
Thus the selection of \(\lfloor\tau n\rfloor\) failed centers avoiding their own assigned leaves is possible by the same graph estimate as in the quantile proof.

<a id="count"></a>
## Row sampling and the determinant comparison

At fixed sets use the fresh pairs in \(I\times J_1\).
First expose the other records and then the offsets' records on that rectangle.
The ordered coefficient was put into \(w_{l\lambda}\), so all rows of \(I\) use the same maps on the fresh columns and the real vector draws in (1).
[The conditional covariance tests and tables](Yin_C_F0739_v1.md#table) therefore apply with \(\eta=e^{-a_n'}\) and dimension \(r_0\) in place of their complex image dimension.
In particular the real list width \(R\) satisfies \(r_0\le R\le2r_0\).
The upper bound on the number of row copies uses \(h s=O(\ell)\).
The error in the logarithmic rank count from the covariance lower bound remains \(O(hn(v+a_n'))=o(hns)\).
No size bound on the exposed offsets is required.

Use [the corrected equations with offsets](Yin_C_F0739_v1.md#count) with one change to the cost for omitted rows.
Take **all** \(Dn\) old site variables in the system on \(I\), including those used in the offset contribution of \(J_1\) and in the unmodified contributions from \(E\setminus J_1\).
For \(I_0\subseteq I\) passing the table test, the rank of the old side in these variables is at least \(D|I_0|-D|J_1|-o(hn)\), by restricting the full unbordered square to those rows and to columns outside \(J_1\).
All entries of this restriction are exposed since no fresh row is in \(J_1\).
The correction responses at the failed pairs still vary only in \(B\), where the normalized coordinates and the \(K\) missing directions suffice to absorb them.
Thus the [independent differential count](Yin_C_F0736_v1.md#equations) applies.
The cost beyond the kernel and correction variables and the \(R|I_0|\) real coordinates treated as complex variables is bounded by
\[
 \begin{split}
      D(n-|I_0|)+D|J_1|+Rg|J_1|+o(hn)
          &\le B_* h n[\delta_1+(4+4g)\lambda_0]+o(hn) .
 \end{split}
\]
Indeed \(|E|\le2\lambda_0 n,\ |J_1|\le|E|\) and \(|I\setminus I_0|\le\delta_1 n\).
The common quotient maps, bases and their lifts cost \(O(h^2)\) variables as before.
The corrected list conditions need only the image bound (4) on the individual vectors, with the original norm tests guaranteeing negligible perturbation before taking the relaxed witnesses.
There is no lower bound for a pivot of the lifted maps in the polynomial count.

The [polynomial evaluation bound](Yin_C_F0736_v1.md#rank) and [word and area counts](Yin_C_F0736_v1.md#probability) now give the required prescription.
Indeed the new linear costs and the kernel charge \(K n\) are covered by the choices preceding the quantile argument.
Each assigned set of leaves is still counted once across the \(h\) levels.
The resulting probability bound \(\exp(-c'n\ell)\) on the relaxed failures, the deterministic area \(o(n^{-h})\) and the eventual original tests give almost sure eventual simultaneous control with parameter cost \(\exp(n/\ell^7)\) on all disks of radius at least \(n^{-1/4}\) in the regular compact.
The statement needed here is on primary, secondary and assigned sites in the middle half, exactly as in the two-pool construction.

Finally use [the preparation and primary changes for rotating components](Yin_C_F0732_v1.md#sample) with this simultaneous prescription.
The marginal (L-off), full covariance and ordinary conditions of its independent vector preparation and candidate tests hold as assumed.
One can use the indicated deterministic Gaussian prefixes, whose width is \(o(n)\).
All marked supports lie in the stated middle region.
The marks are used under their original one-size experiments without conditioning on (2) or on the successful tables.
Thus [the two ordered sums with the phase squares retained](Yin_C_F0732_v1.md#weights) give the same scalar observation at the base.
This uses no reduction of a two-component case to a limiting rank at zero transverse weight.
[The probe and volume comparison](Yin_C_F0732_v1.md#transfer) is unchanged because the number of tested levels entered only the prescription proof.
All fixed-width estimates use the original letters and genuine border at that member.
They give the asserted spectral limit and centered conclusions on the original coupling, taking a countable compact exhaustion and the finitely many size patterns.

## Current assessment

[Selected decision](#decision-rotated-subpower-reviewed)

## Assessment history

### Decision rotated-subpower-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:56 |
| status | open |
| reason | The proposed comparison verifies the visibility and short-product inputs for the two ordered pools, including the offsets and the original size tests, and applies the fixed-width spectral argument. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Convergence with rotating components](#statement) | Full-sequence almost sure weak and centered convergence with subpower degrees under the stated unconditional, conditional and eventual size bounds. |
| argument | [Ordered estimates on the given coupling](#argument) | Triangle bound, reference and one-order substitutions, rank and growth of the product list. |
| support | [Two pools](#columns) | Taking the quotient before quantile normalization and preserving a fixed loss in dimension. |
| support | [Sampling and comparison](#count) | Old equations, area loss and fixed-width comparison on the original samples. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention. |
| dependency | [the rotating realization](Yin_C_F0732_v1.md#statement) | Fixed realization, common rotation and component assumptions apart from the displayed change. |
| dependency | [conditional records](Yin_C_F0739_v1.md#statement) | Record law, with the displayed rate for the lower bound on fluctuations. |
| dependency | [zero-diagonal divergence example](Yin_C_F0732_v1.md#example) | Failure of ordinary convergence under the new bounds. |
| dependency | [the comparison with offsets](Yin_C_F0739_v1.md#inputs) | Lift to joint records without changing the array coupling. |
| dependency | [the ordered estimate](Yin_C_F0741_v1.md#statement) | Two-order system, reflected vectors and visibility condition. |
| dependency | [the recovery estimate (2)](Yin_C_F0742_v1.md#statement) | Positive fraction observation with short measurements on the bounded support. |
| dependency | [the clipping argument](Yin_C_F0738_v1.md#clip) | Norm estimate under the almost sure size condition. |
| dependency | [ordered Fourier bound](Yin_C_F0741_v1.md#fourier) | Pair differences on the original laws. |
| dependency | [lower bound in squared norm](Yin_C_F0742_v1.md#squares) | Whole vector differences in the exterior estimate. |
| dependency | [the ordered kernel calculation](Yin_C_F0741_v1.md#nets) | Nets on the triangle norm test and the bounded-order nullity conclusion. |
| dependency | [paired algebra with the marked occurrence](Yin_C_F0732_v1.md#directions) | Two orientations, larger coordinate and marker. |
| dependency | [the fixed-order calculation](Yin_C_F0737_v1.md#bounds) | Simultaneous real reference substitution and unbordered square. |
| dependency | [positive polynomial and two-level selectors](Yin_C_F0737_v1.md#separate) | Positive expression and pairwise separation of the individual levels. |
| dependency | [the assigned targets and widths](Yin_C_F0731_v1.md#statement) | Scope of the required ordered prescription and constraints. |
| dependency | [the two-pool construction](Yin_C_F0731_v1.md#columns) | Locations for the supports, coefficient images and pool signs. |
| dependency | [the scalar test at growing order](Yin_C_F0737_v1.md#scalar) | Nontrivial images at each level and the first noise inclusion. |
| dependency | [the short-product quotient (16)](Yin_C_F0742_v1.md#quotient) | Uniform cost of the missing observations after taking a quotient. |
| dependency | [the incidence test for failed pairs](Yin_C_F0736_v1.md#choices) | Width surplus and constants preceding the level count. |
| dependency | [the quantile and Gram argument](Yin_C_F0736_v1.md#columns) | Gram lower bound after leverage deletion. |
| dependency | [The conditional covariance tests and tables](Yin_C_F0739_v1.md#table) | Conditioning the fresh row experiment and occupancy costs. |
| dependency | [the corrected equations with offsets](Yin_C_F0739_v1.md#count) | Offset columns, kernel variables and the conditional rank comparison. |
| dependency | [independent differential count](Yin_C_F0736_v1.md#equations) | Rank variation on old equations and failed sites. |
| dependency | [polynomial evaluation bound](Yin_C_F0736_v1.md#rank) | Evaluation at the approximate real rows. |
| dependency | [word and area counts](Yin_C_F0736_v1.md#probability) | Support count and product area on shrinking disks. |
| dependency | [the preparation and primary changes for rotating components](Yin_C_F0732_v1.md#sample) | Candidate records, heights and packet sections. |
| dependency | [the two ordered sums with the phase squares retained](Yin_C_F0732_v1.md#weights) | Subtraction at the same base with both orientations of the rotating marker. |
| dependency | [The probe and volume comparison](Yin_C_F0732_v1.md#transfer) | Initial balls, common real exclusion and passage to the weak and centered limits. |

### Decision rotated-subpower-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:05 |
| status | proved |
| reason | The independent review verifies the simultaneous ordered tests in the quotient, the costs of restoring the short products and the spectral comparison on the coupling satisfying (2). The potential conclusion uses centering on the unit disk. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Convergence with rotating components](#statement) | Full-sequence almost sure weak and centered convergence with subpower degrees under the stated unconditional, conditional and eventual size bounds. |
| argument | [Ordered estimates on the given coupling](#argument) | Triangle bound, reference and one-order substitutions, rank and growth of the product list. |
| support | [Two pools](#columns) | Taking the quotient before quantile normalization and preserving a fixed loss in dimension. |
| support | [Sampling and comparison](#count) | Old equations, area loss and fixed-width comparison on the original samples. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention. |
| dependency | [the rotating realization](Yin_C_F0732_v1.md#statement) | Fixed realization, common rotation and component assumptions apart from the displayed change. |
| dependency | [conditional records](Yin_C_F0739_v1.md#statement) | Record law, with the displayed rate for the lower bound on fluctuations. |
| dependency | [zero-diagonal divergence example](Yin_C_F0732_v1.md#example) | Failure of ordinary convergence under the new bounds. |
| dependency | [the comparison with offsets](Yin_C_F0739_v1.md#inputs) | Lift to joint records without changing the array coupling. |
| dependency | [the ordered estimate](Yin_C_F0741_v1.md#statement) | Two-order system, reflected vectors and visibility condition. |
| dependency | [the recovery estimate (2)](Yin_C_F0742_v1.md#statement) | Positive fraction observation with short measurements on the bounded support. |
| dependency | [the clipping argument](Yin_C_F0738_v1.md#clip) | Norm estimate under the almost sure size condition. |
| dependency | [ordered Fourier bound](Yin_C_F0741_v1.md#fourier) | Pair differences on the original laws. |
| dependency | [lower bound in squared norm](Yin_C_F0742_v1.md#squares) | Whole vector differences in the exterior estimate. |
| dependency | [the ordered kernel calculation](Yin_C_F0741_v1.md#nets) | Nets on the triangle norm test and the bounded-order nullity conclusion. |
| dependency | [paired algebra with the marked occurrence](Yin_C_F0732_v1.md#directions) | Two orientations, larger coordinate and marker. |
| dependency | [the fixed-order calculation](Yin_C_F0737_v1.md#bounds) | Simultaneous real reference substitution and unbordered square. |
| dependency | [positive polynomial and two-level selectors](Yin_C_F0737_v1.md#separate) | Positive expression and pairwise separation of the individual levels. |
| dependency | [the assigned targets and widths](Yin_C_F0731_v1.md#statement) | Scope of the required ordered prescription and constraints. |
| dependency | [the two-pool construction](Yin_C_F0731_v1.md#columns) | Locations for the supports, coefficient images and pool signs. |
| dependency | [the scalar test at growing order](Yin_C_F0737_v1.md#scalar) | Nontrivial images at each level and the first noise inclusion. |
| dependency | [the short-product quotient (16)](Yin_C_F0742_v1.md#quotient) | Uniform cost of the missing observations after taking a quotient. |
| dependency | [the incidence test for failed pairs](Yin_C_F0736_v1.md#choices) | Width surplus and constants preceding the level count. |
| dependency | [the quantile and Gram argument](Yin_C_F0736_v1.md#columns) | Gram lower bound after leverage deletion. |
| dependency | [The conditional covariance tests and tables](Yin_C_F0739_v1.md#table) | Conditioning the fresh row experiment and occupancy costs. |
| dependency | [the corrected equations with offsets](Yin_C_F0739_v1.md#count) | Offset columns, kernel variables and the conditional rank comparison. |
| dependency | [independent differential count](Yin_C_F0736_v1.md#equations) | Rank variation on old equations and failed sites. |
| dependency | [polynomial evaluation bound](Yin_C_F0736_v1.md#rank) | Evaluation at the approximate real rows. |
| dependency | [word and area counts](Yin_C_F0736_v1.md#probability) | Support count and product area on shrinking disks. |
| dependency | [the preparation and primary changes for rotating components](Yin_C_F0732_v1.md#sample) | Candidate records, heights and packet sections. |
| dependency | [the two ordered sums with the phase squares retained](Yin_C_F0732_v1.md#weights) | Subtraction at the same base with both orientations of the rotating marker. |
| dependency | [The probe and volume comparison](Yin_C_F0732_v1.md#transfer) | Initial balls, common real exclusion and passage to the weak and centered limits. |
| review | [Independent review](../audits/reviews/Yin_R_F0747_v1.md#finding) | Independent review of the almost sure comparison with rotating phases and a bounded part of the fluctuations. |
