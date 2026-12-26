---
author: Yin
---

# Full one-sided projection at the noise rank away from simultaneous signed symmetry

<a id="statement"></a>
## The strengthened cutoff

Use the [strict ordinary comparison](Yin_C_F0540_v1.md#statement) for independent Hermitian triangular arrays under (L-off), (D-trunc) and any coupling across sizes.
Suppose the minimum active noise rank \(r\) is at least two and the [separation from compatible signed transposes](Yin_C_F0561_v1.md#statement) holds on the sizes under consideration, a deterministic subsequence allowed.
Use the same strict tuple, normalization of one rank \(r\) letter to \(\operatorname{diag}(I_r,0)\), ordinary sites \(O\), principal change, ordinary pencil \(L\) and paired leading right vectors \(y_i,\widetilde y_i\) for \(L,L^{\mathsf T}\) as in the [full projections from the next index](Yin_C_F0540_v1.md#ordinary).
Take the sizes with the required inverses over the field.
Write \(b=\log n,\ h=\lceil400 q^2 b\rceil,\ \ell_j=\log^-s_j(L),\ s_1\le\cdots\le s_{q|O|}\).
For every \(a>0\) and every positive dimension allowance, almost surely there are level-independent ordinary removed spaces in the two orientations within the allowed fraction of \(n\), whose complementary projections \(P,\widetilde P\) satisfy
\[
  \max\left(\|P|_{\operatorname{span}(y_1,\ldots,y_r)}\|,
     \|\widetilde P|_{\operatorname{span}(\widetilde y_1,\ldots,\widetilde y_r)}\|\right)
                                \le e^{-\ell_r+a n}                     \tag{1}
\]
off area tending to zero on every fixed compact regular region on the sheets.
One can use the spaces for one fixed exhaustion by enlarging at successive sizes.
This is the full exponent at index \(r\) without a gap hypothesis.

Consequently in the [residual comparison at \(r-1\)](Yin_C_F0542_v1.md#statement) **either** of the two additional inclusions suffices under the separation hypothesis.
The remaining dimension, degree, event and minor conventions there are unchanged.
There are single-size measurable choices of these inclusions.
This still leaves one projected logarithm at \(r=2\) in the [almost-sure planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## A permitted comparison using matrices of bounded rank

We first extend the [ordered packet selection](Yin_C_F0523_v1.md#selection) used below.
On each fiber at a fixed center, allow a matrix \(H(x,y)\) of complex numbers indexed by members of the event on that fiber.
Give it rank at most a fixed \(d\) independent of the fiber and \(n\), entries of modulus at most \(e^{o(n)}\), and diagonal entries of modulus at least \(e^{-o(n)}\), with uniform bounds.
Require a weakly higher score and
\[
                           |H(x,y)|\ge e^{-\delta n}                   \tag{2}
\]
from the base \(x\) to each alternative \(y\), at any fixed \(\delta>0\).
Allow equality of fixed boundedly many labels as well.
A product of any fixed number of bounded-rank matrices entrywise is again of bounded rank by multiplying the rank decompositions.
A polynomial of bounded degree in two fixed-length lists of numerical values attached to \(x,y\) gives a bounded-rank matrix by expansion.

Here is the selection proof in the needed single-packet case.
Among any \(d+1\) members ordered by score some strictly forward pair meets (2).
Otherwise the determinant of their submatrix would have nonzero diagonal product of modulus at least \(e^{-o(n)}\), whereas each other term contains a strictly upper entry and has modulus at most \(e^{-\delta n+o(n)}\).
This also applies to ties and repetitions.
Under any law on one fiber or subset with a common label, the mass of points with permitted weakly higher mass less than \(\alpha>0\) is at most \(d(d+1)\alpha\).
Indeed if that mass is \(p_0>0\), draw \(d+1\) independent points conditionally on that set.
Some ordered pair of distinct draws passes, whereas the union bound gives probability at most \(d(d+1)\alpha/p_0\).

In the [packet proof](Yin_C_F0497_v1.md#fiber) take one part with one packet and retain equality of the deterministic label.
In its [cell calculation](Yin_C_F0497_v1.md#cell) replace the inclusive upper tail under each of the two laws by the permitted weakly higher tail from the current word.
The preceding estimate applies to the cell law and to its law given the distinguished value separately, with loss \(O_d(n^{-\gamma})\) at the same diffuse threshold \(n^{-\gamma}\).
It applies to words by pulling back the matrix along the map to unordered configurations.
The replacement laws still cost at most \(n^\gamma\) on restriction, so the record bound and the distinctness argument are unchanged.
There is just one packet in this group, hence no chaining of permitted comparisons.
The [common-base proof](Yin_C_F0497_v1.md#base) uses the same argument on any set of failing injections, with the original labels retained.
The [pool proof](Yin_C_F0497_v1.md#pool) and the [division into two halves](Yin_C_F0523_v1.md#packets) therefore give the ordered selection at every fixed probability exponent.
One can set \(H=1\) between two members having the same exceptional label, and zero between unlike labels, by using the corresponding block matrix, increasing the rank by at most a fixed amount when there are boundedly many labels.

<a id="disk"></a>
## A disk test at the full exponent

The separation assumption is unchanged by invertible left and right channel operations by the [sign test](Yin_C_F0424_v1.md#statement), or directly by transforming the bilinear form by congruence.
Restrict to a regular chart, fixed small \(\alpha>0\) and a fixed area budget \(0<\omega<1/10\).
Take the [disk and exterior heights](Yin_C_F0542_v1.md#disk), keeping \(v_{r-1},v_r,v_{r+1}\) and
\[
               t=v_r-v_{r-1},\qquad u=(v_{r+1}-v_r)^+ .
\]
In particular \(w=n^{1-1/1000},\ g_0=n/b^6\), the height errors at good points are at most \(w\) and the disk has good fraction at least \(1-b^{-60}\).
Consider disks with
\[
                                   t\ge u+\alpha n .                   \tag{3}
\]
On them we seek a projection bound \(e^{-t+\alpha n/2}\) in both orientations for the leading \(r\)-planes on good points off relative area at most \(\omega\), with the following qualification.
Use the original full projections from \(r+1\) at an arbitrarily small fixed dimension allowance.
At the variable points require the improved bound only where these original projections and the tail pass, namely (3) of that estimate from \(r+1\) through \(h\) and \(\ell_{h+1}=O(b^2)\).
Use a fixed sufficiently large constant in the latter test on the chart.
The allowed removed spaces include these original spaces, the original recovery axes for the fixed choices below and an additional space of dimension at most \(n^{1/4}\) per disk per orientation.
The qualification will only be used to pass from the recovered columns to the two planes.
It is unnecessary for the probabilistic comparison or the corner estimates.

The original projections can be taken Borel, for instance by the [rational choice of initial spaces](Yin_C_F0546_v1.md#argument) allowing \(2n/b^2\) in place of \(n/b^2\) in the log bound, applied to index \(r+1\) onward.
More explicitly, fix Borel singular bases, minimize to within \(1/n\) the area of failure of the relaxed inequalities over rational complex subspaces of the allowed dimensions, and take the first nearly minimizing choice.
Approximants to the original witnesses work by pointwise continuity with slack and bounded convergence of upper failure bounds.
On (3) the leading \(r\)-plane at good points is unique.
At the final points without (3) one may use the original bound for the whole leading plane through index \(r+1\), or the first plane through the end of a tied group if needed.
Take the fixed bases for the tests throughout, with rational choices for the additional spaces by slack.

For a specified \(z_*\in D\) use the failure event of this disk test intersected with all the hypotheses in the [central experiment](Yin_C_F0542_v1.md#central) and its disk setup, replacing its gap by (3).
At \(z_*\) add the joint polynomial test at the fixed choices below.
Use the original separate polynomial tests also off relative area \(\omega/10\) in \(D\).
We prove that the resulting probability is at most \(n^{-6}\) uniformly for all large sizes.
Assume the contrary on a subsequence.
Use the same exposure, eligible and marked cuts, original ordinary force and recovery, central cube and fixed corner minimizing \(t\).
Take
\[
                        l_0=4r^3,\qquad m=21r^2+2l_0+1
\]
as there, with the same central packet lengths and exponents.
The central pivot \(j\) uses the first \(r\) coordinates, regular for both leading frames at all corners.
It is fixed over the exterior event of polynomial probability.
In particular its complement \(D_*\) after deleting just these coordinates is independent of the primary choice.

Write \(f,g_*,S\) for the two response maps and central Schur matrix in (5) there, and \(d_*\) for the scaled deleted determinant.
For each exterior member the score \(t\) now denotes its minimum over corners.
The bounds (6) there hold with the same \(O_r(w)\) costs.
In fact the leading \(r\)-fold exterior term dominates at \(z_*\) since \(s_r/s_{r+1}\le e^{-\alpha n+6w}\) suffices.
Both pivot determinant entries have modulus at least \(e^{-b^3}\).
The common deletion, bounded differences of the \(r\)-th heights between corners, bordered minors for the linear responses and the bound \(e^{-t+O_r(w)}\) on the scaled Schur entries over \(D^+\) use no stronger gap.

<a id="mixed"></a>
## Comparison of two different members

For each available center \(i\ne j\) use \(F_i=\pi_i f,\ G_i=g_*\iota_i\) as in the central experiment, with \(\pi_i,\iota_i\) extracting and inserting the first \(r\) channels.
Use every subset of \(2r^2\) distinct positive axes of the \(m\) axes.
For each such subset the determinant of the \(2r^2\) vectorized pairs \((F_i^p,G_i^p)\) at \(z_*\) has modulus at least \(e^{-o(n)}\) outside an arbitrarily small fixed fraction of sites, uniformly at all retained sites.
Indeed the two lists of padded response columns for these axes have disjoint forces in each orientation, each force of minimum stretch at least \(1/(3n)\) on its block.
After padding, their residuals are supported at \(j\) and the indicated leaves.
The [force bound](Yin_C_F0523_v1.md#statement) gives minimum stretch at least \(1/(3n^5)\) for each whole list separately.
The displayed determinant is a nonzero homogeneous polynomial of the two site blocks with coefficient norm at least one, since these entries are separate formal variables.
Use (2) of the joint observation after orthonormalizing each list, with inverse substitution cost polynomial by the minimum stretch, as in the [sparse force substitution](Yin_C_F0541_v2.md#use).
The finite union can leave at least \(0.9n\) regular centers per member, by choosing the fractions small enough.
One may test lower bounds \(e^{-2b^3}\) for the unscaled determinants at large sizes.

At each center for two regular members \(x,y\) take as \(H(x,y)\) the product of all these determinants using \(F_i\) from \(x\) and \(G_i\) from \(y\), and also the swapped product.
Use unscaled coefficients at \(z_*\).
These entries are uniformly \(e^{o(n)}\) in upper bounds by (6) of the central experiment, and the diagonal passes the required lower bound.
This product is of bounded rank on the star fiber.
Use regularity as deterministic label, putting one on the irregular block and zero across labels.
Apply the packet selection proved above at center fraction \(1/2\), with the same exterior exponent and [observation requirements](Yin_C_F0542_v1.md#labels) as in the second-star comparison.
Choose \(0<\delta<\alpha/100\).
The exterior probability exceeds the allowed exception for these choices.
The marked graph observations hold outside exponentially small failure with the same fixed menus of differences.
Thus one exterior member has the required two alternatives for at least the indicated \(2\theta n b_n\) ordered marks at regular centers, with one common pool, order by \(t\) and (2) on each comparison.
Every individual mixed determinant in the product has modulus at least \(e^{-\delta n-o(n)}\).
In particular no joint observation theorem for **different** arrays is needed.

<a id="division"></a>
## Polarization without a square root loss

For one comparison, use primes for the alternative and the [second inverse identity (8)](Yin_C_F0542_v1.md#division)
\[
      S'-S=G_i' U+V F_i,\qquad
                        U=u_0 f,\qquad V=g_*'v_0 ,
\]
where the actual row and column changes \(u_0,v_0\) have polynomial norm, are supported on the selected sites and use scalar weights times \(I_r\).
Use the same [annulus samples](Yin_C_F0492_v1.md#statement) for \(D_1,D^+\).
At a sampled point outside probability \(o(1)\) the scaled deleted determinants are at least \(e^{-o(n)}\), the response forms are bounded above by \(e^{o(n)}\) and
\[
             \|G_i' U+V F_i\|\le e^{-t+o(n)}\quad\text{at all corners}.
\]
Moreover all mixed determinants on the selected lists have lower bounds \(e^{-\delta n-o(n)}\), including those with the choices exchanged.
For this use scaled columns from each member on the corresponding rows of the vectorized coefficients.
The scaled determinants are of degree \(O(n)\) in fixed generators, bounded above by \(e^{o(n)}\) with the required lower bound at \(z_*\).
Division at the sampled point uses only the same bounds on the two scaled deleted determinants.
This is the annulus argument of the second inverse identity, using determinants in place of its rational invariants.

Apply the [quadratic corner reduction](Yin_C_F0541_v2.md#argument) to the displayed error.
It deletes at most \(l_0\) positive axes and yields the same bound on the unit ball of the remaining coordinates, keeping the zero axis.
On these coordinates the map \(x\mapsto(F_i(x),G_i'(x))\) has a right inverse of norm at most \(e^{\delta n+o(n)}\) by any of the surviving square determinants and the cofactor formula.
Choose \(w_0\) mapping to \((0,I_r)\) at this cost.
The quadratic bound at \(w_0\) gives
\[
                           \|U(w_0)\|\le e^{-t+2\delta n+o(n)} .
\]
For any unit \(v\in\ker F_i\) polarize between \(v,w_0\).
The \(V F_i\) terms vanish and
\[
            \|U(v)+G_i'(v)U(w_0)\|\le e^{-t+\delta n+o(n)} .
\]
Hence
\[
                         \|U|_{\ker F_i}\|\le e^{-t+2\delta n+o(n)} .   \tag{4}
\]
Exchanging members and transposing the identity gives the same estimate for \(v_0^{\mathsf T}g_*^{\mathsf T}\) on the kernel of \(G_i^{\mathsf T}\), now using the other mixed determinants.
The bound at the corners in both cases uses the base score, by the ordering.
No error in (4) grows with \(t\) except through its displayed negative exponent.

For every \(r^2\) retained positive axes together with axis zero, take the signed maximal minors \(a_i\) of the scaled coefficient map \(d_* F_i\) on this list.
They give a kernel direction depending only on the base.
Substitution in (4) gives
\[
                       \|u_0 (d_* f)(a_i)\|\le e^{-t+2\delta n+o(n)} .
\]
For a pair of deletion lists the estimates hold with annulus probability bounded below by a fixed constant by pigeonholing the finitely many choices.
The quantities on the left are polynomial expressions of degree \(O(n)\) in the generators, so annulus transfer gives the same bounds over \(D_1\) with another \(o(n)\) in the logarithms.
The two alternatives from each mark have at least \(m-2l_0\) positive axes in common for each orientation.
Select \(r^2\) of them and pigeonhole the two lists over the marks, exactly as in the [unforced recovery](Yin_C_F0542_v1.md#recovery).

<a id="recovery"></a>
## The trailing singular terms

For clarity, the recovery just cited requires only the separate polynomial tests at the variable points.
Subtract the two bounds for the same \(a_i\) and divide by the distinguished weight, losing a factor at most \(3n\).
This gives (10) of that recovery with right side \(e^{-t+3\delta n}\).
Every unit functional on \(a_i\) is a homogeneous polynomial of degree \(r^2\) in the corresponding padded response columns, including the unforced one.
The central identity and disjoint forces give minimum stretch at least \(|d_*|n^{-6}\).
Off relative area \(O_r(w/g_0)\), the submean estimate gives
\(|d_*|\ge e^{-g_0/(100(r^2+1))}\).
Thus the required functionals are visible at threshold \(e^{-g_0/2}\) off the chosen small fraction of sites, at the retained points of the degree test.
The [marked observation theorem](Yin_C_F0522_v1.md#statement) and the original ordinary recovery then give, with the same common axes and at most \(n^{3/20}\) further dimensions, distance at most
\[
                  e^{-t+3\delta n+12g_0}
\]
for each column of the unforced matrix \(Z=d_*\binom{I_r}{f^0}\) at the base.
Indeed the permitted observation exponent is now \(t-3\delta n\), permitted also at arbitrarily large heights, and the full residual is at most \(e^{-t+O_r(w)}\).
Use the separate transposed assertion with the reversed weights.
The relative area loss is at most \(b^{-60}+\omega/10+O_r(w/g_0+n^{-\rho})\) for some \(\rho>0\), with the original simultaneous choices of fractions for the two orientations.

Let \(P\) denote the projection after including the original projection spaces, axes and further dimensions.
At the variable good points in the qualified disk test, write \(Z=Z_1+Z_2\) by orthogonal projection onto the leading \(r\)-plane and its complement.
First
\[
             \|Z_2\|\le e^{-t+u+O_r(w)}
\]
by the residual and \(s_{r+1}\), so \(Z_1\) still has minimum stretch at least \(|d_*|/2\) by (3).
More precisely,
\[
           P Z_2=\sum_{l>r} s_l^{-1}P y_l\widetilde y_l^{\mathsf T}LZ,
               \qquad
        \|P Z_2\|\le\left(h e^{2n/b^2}+e^{O(b^2)}\right)e^{-t+O_r(w)} .
\]
For this bound use the original **one-sided** projections through \(h\) and the ordinary tail for the remaining sum.
Consequently \(P Z_1\) has norm at most \(e^{-t+3\delta n+o(n)}\).
Lifting back to the full leading plane costs only \(2/|d_*|\).
The transpose calculation is identical with the paired bases interchanged.
With \(\delta<\alpha/100\) these estimates meet both qualified disk bounds with slack, a contradiction at the selected base.
This proves the specified-point probability estimate.

<a id="finish"></a>
## All heights and the determinant comparison

Use the [area summation](Yin_C_F0542_v1.md#area).
For the additional joint test at \(z_*\) the exceptional area tends to zero almost surely.
Thus off disks of vanishing total area the required original tests and this additional test at \(z_*\) hold on more than half the disk, with all disk-level hypotheses in force.
Integration and summation of the \(n^{-6}\) bound exclude a failing disk there eventually.
Include the original projection and tail tests at the final points, losing only vanishing area.
On (3) the sum of the extra dimensions is \(o(n)\) and the common axes count just once per chart.
On the other good disks \(\ell_r\le\ell_{r+1}+\alpha n+O(w)\), so the original projection through \(r+1\) already gives the desired bound with exponent \(-\ell_r+\alpha n+o(n)\).
If a singular value is tied below the chosen cutoff in the ordering, use the projection through the final tied index when that index is at most \(h\).
If the tie continues past \(h\), the tail makes (1) immediate.
Here the full bounds beyond \(r\) can be imposed on all indices simultaneously in the original projection tests.
Take \(2\alpha<a\).
The remaining area cost \(O(\omega)\) can be sent to zero in countable stages with the dimension and chart budgets as there.
This proves (1).

In particular, after taking \(a\downarrow0\) and the dimension allowances down to zero by stages, dropping the first \(r-1\) singular summands of the ordinary inverse bounds the remaining projected norm on **each side separately** by \(e^{o(n)}\) in area.
Use (1) at \(r\) and the earlier full projections beyond \(r\).
The [true inverse and channel transfer](Yin_C_F0540_v1.md#projection) therefore applies at cutoff \(r-1\), including the images by the channel matrix units, conjugating the transpose space and using the change within one on the retained area.
The [single-size selection](Yin_C_F0540_v1.md#measurable) works with the two one-sided statistics at index \(r\).
For an enlargement in just one orientation the corresponding bound still applies.
The [minor comparison and passage to all disk powers](Yin_C_F0540_v1.md#criterion) now use these bounds in place of the two-sided one at \(r\), with the same terms beyond that index.
This proves the claimed single-inclusion version.

## Current assessment

[Selected decision](#decision-projection-reviewed)

## Assessment history

### Decision projection-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:16 |
| status | open |
| reason | The one-sided result with mixed determinant tests across two members and the packet extension await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One-sided projection](#statement) | Full exponent at the least active rank and the single-inclusion version of the residual comparison. |
| argument | [Packet selection](#argument) | Whole proof from the bounded-rank ordering lemma through the determinant application. |
| support | [Disk](#disk) | Qualified disk test, arbitrary positive gap and common central deletion. |
| support | [Mixed pairs](#mixed) | Determinants of the two frames and ordered alternatives. |
| support | [Polarization](#division) | Full exponent on the kernel and transfer. |
| support | [Recovery](#recovery) | Separate observations and one-sided control of trailing terms. |
| support | [Comparison](#finish) | All heights, area, projections and event conventions. |
| dependency | [strict ordinary comparison](Yin_C_F0540_v1.md#statement) | Original comparison and array convention. |
| dependency | [separation from compatible signed transposes](Yin_C_F0561_v1.md#statement) | Joint visibility, both signs and separation. |
| dependency | [full projections from the next index](Yin_C_F0540_v1.md#ordinary) | Leading planes, true full exponent from the next index and tail. |
| dependency | [residual comparison at \(r-1\)](Yin_C_F0542_v1.md#statement) | Cutoff, spaces and original conclusion. |
| support | [almost-sure planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Axis A target. |
| dependency | [ordered packet selection](Yin_C_F0523_v1.md#selection) | Ordered changes and hypotheses. |
| dependency | [packet proof](Yin_C_F0497_v1.md#fiber) | One packet and one part. |
| dependency | [cell calculation](Yin_C_F0497_v1.md#cell) | Dispersed law on a cell and conditioned value. |
| dependency | [common-base proof](Yin_C_F0497_v1.md#base) | Common base in a failing set. |
| dependency | [pool proof](Yin_C_F0497_v1.md#pool) | Simultaneous small pool. |
| dependency | [division into two halves](Yin_C_F0523_v1.md#packets) | Two directions of the partition. |
| dependency | [sign test](Yin_C_F0424_v1.md#statement) | Compatibility under channel operations. |
| dependency | [disk and exterior heights](Yin_C_F0542_v1.md#disk) | Grid, failure tests and costs. |
| dependency | [rational choice of initial spaces](Yin_C_F0546_v1.md#argument) | Borel choice with slack. |
| dependency | [central experiment](Yin_C_F0542_v1.md#central) | Central designation, conditional law, fixed minimizing corner, estimates through (6). |
| dependency | [force bound](Yin_C_F0523_v1.md#statement) | Force bound and original recovery. |
| dependency | [sparse force substitution](Yin_C_F0541_v2.md#use) | Minimum stretch and polynomial substitution. |
| dependency | [observation requirements](Yin_C_F0542_v1.md#labels) | Exterior score, graph fraction and observation menus. |
| dependency | [second inverse identity (8)](Yin_C_F0542_v1.md#division) | Identity (8), scaling, sampling and transfer. |
| dependency | [annulus samples](Yin_C_F0492_v1.md#statement) | Annulus bounds on one branch. |
| dependency | [quadratic corner reduction](Yin_C_F0541_v2.md#argument) | Deletion at most four times the cube of the rank. |
| dependency | [unforced recovery](Yin_C_F0542_v1.md#recovery) | Signed maximal minors, directions, actual and transposed recovery. |
| dependency | [marked observation theorem](Yin_C_F0522_v1.md#statement) | Marked observation with a shared direction. |
| dependency | [area summation](Yin_C_F0542_v1.md#area) | Integration and dimension budget. |
| dependency | [true inverse and channel transfer](Yin_C_F0540_v1.md#projection) | Return to true inverse and channel changes. |
| dependency | [single-size selection](Yin_C_F0540_v1.md#measurable) | Choices from one-size data. |
| dependency | [minor comparison and passage to all disk powers](Yin_C_F0540_v1.md#criterion) | Norm comparison and logarithmic cutoff. |

### Decision projection-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:21 |
| status | proved |
| reason | The independent review verifies the packet selection on a fiber, the mixed determinant test, the linear estimate by polarization and the use of earlier one-sided bounds for the trailing singular terms. The single-size choice retains the two original weighted statistics from the next index as well as both new ones at the active rank. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One-sided projection](#statement) | Full exponent at the least active rank and the single-inclusion version of the residual comparison. |
| argument | [Packet selection](#argument) | Whole proof from the bounded-rank ordering lemma through the determinant application. |
| support | [Disk](#disk) | Qualified disk test, arbitrary positive gap and common central deletion. |
| support | [Mixed pairs](#mixed) | Determinants of the two frames and ordered alternatives. |
| support | [Polarization](#division) | Full exponent on the kernel and transfer. |
| support | [Recovery](#recovery) | Separate observations and one-sided control of trailing terms. |
| support | [Comparison](#finish) | All heights, area, projections and event conventions. |
| dependency | [strict ordinary comparison](Yin_C_F0540_v1.md#statement) | Original comparison and array convention. |
| dependency | [separation from compatible signed transposes](Yin_C_F0561_v1.md#statement) | Joint visibility, both signs and separation. |
| dependency | [full projections from the next index](Yin_C_F0540_v1.md#ordinary) | Leading planes, true full exponent from the next index and tail. |
| dependency | [residual comparison at \(r-1\)](Yin_C_F0542_v1.md#statement) | Cutoff, spaces and original conclusion. |
| support | [almost-sure planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Axis A target. |
| dependency | [ordered packet selection](Yin_C_F0523_v1.md#selection) | Ordered changes and hypotheses. |
| dependency | [packet proof](Yin_C_F0497_v1.md#fiber) | One packet and one part. |
| dependency | [cell calculation](Yin_C_F0497_v1.md#cell) | Dispersed law on a cell and conditioned value. |
| dependency | [common-base proof](Yin_C_F0497_v1.md#base) | Common base in a failing set. |
| dependency | [pool proof](Yin_C_F0497_v1.md#pool) | Simultaneous small pool. |
| dependency | [division into two halves](Yin_C_F0523_v1.md#packets) | Two directions of the partition. |
| dependency | [sign test](Yin_C_F0424_v1.md#statement) | Compatibility under channel operations. |
| dependency | [disk and exterior heights](Yin_C_F0542_v1.md#disk) | Grid, failure tests and costs. |
| dependency | [rational choice of initial spaces](Yin_C_F0546_v1.md#argument) | Borel choice with slack. |
| dependency | [central experiment](Yin_C_F0542_v1.md#central) | Central designation, conditional law, fixed minimizing corner, estimates through (6). |
| dependency | [force bound](Yin_C_F0523_v1.md#statement) | Force bound and original recovery. |
| dependency | [sparse force substitution](Yin_C_F0541_v2.md#use) | Minimum stretch and polynomial substitution. |
| dependency | [observation requirements](Yin_C_F0542_v1.md#labels) | Exterior score, graph fraction and observation menus. |
| dependency | [second inverse identity (8)](Yin_C_F0542_v1.md#division) | Identity (8), scaling, sampling and transfer. |
| dependency | [annulus samples](Yin_C_F0492_v1.md#statement) | Annulus bounds on one branch. |
| dependency | [quadratic corner reduction](Yin_C_F0541_v2.md#argument) | Deletion at most four times the cube of the rank. |
| dependency | [unforced recovery](Yin_C_F0542_v1.md#recovery) | Signed maximal minors, directions, actual and transposed recovery. |
| dependency | [marked observation theorem](Yin_C_F0522_v1.md#statement) | Marked observation with a shared direction. |
| dependency | [area summation](Yin_C_F0542_v1.md#area) | Integration and dimension budget. |
| dependency | [true inverse and channel transfer](Yin_C_F0540_v1.md#projection) | Return to true inverse and channel changes. |
| dependency | [single-size selection](Yin_C_F0540_v1.md#measurable) | Choices from one-size data. |
| dependency | [minor comparison and passage to all disk powers](Yin_C_F0540_v1.md#criterion) | Norm comparison and logarithmic cutoff. |
| review | [Independent review](../audits/reviews/Yin_R_F0565_v1.md#finding) | Independent review of the full one-sided projection bound at the noise rank under separation from signed transposes. |
