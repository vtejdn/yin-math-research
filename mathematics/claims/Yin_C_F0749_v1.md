---
author: Yin
---

# Disjoint observations and drive sites at two scales of the diagonal data

<a id="statement"></a>
## Selection in the original site order

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the conditional small diagonal data](Yin_C_F0744_v1.md#statement) and [the normalized masks (1)–(2)](Yin_C_F0723_v1.md#normalization) on the negative-reference shifts \(t_i\).
The remaining shifts are \(d_i\).
Assume the fixed affine dimension and hyperplane condition of that normalization, after the allowed \(o(n)\) initial omissions.
Use the reassigned data to compute the masks.
Let \(r\) be the affine dimension and \(m_i=(\alpha_i,\beta_i)\), with \(\beta_i=\alpha_i M(t_i-c)\), where \(c\) is the shift at a regular site, and \(M\) is the normalizing map.
Regularity means the normalized coordinates at the minimizing center have norm at most one.
The case \(r=0\) uses \(\alpha_i=1\) and no variation columns.
Write \([i,l]=1\) for \(i<l\), \(-1\) for \(i>l\) and zero at equality.

At a preliminary sufficiently small fixed irregular allowance, there is a preparation with the four properties below.
It provides \(r+2\) disjoint pools for primary leaves, one pool of primary centers earlier than all those leaves, and disjoint pools of secondary centers followed by secondary leaves.
All have fixed positive fractions.
The secondary centers can be required regular at the preliminary scale.
Every primary change joins a primary center to a primary leaf, and every secondary change joins a secondary center to a secondary leaf.
No change is incident to a reserved row or internal to any block with a primary pool, including the central interval.

At an arbitrarily small further fixed allowance we can add a second preparation without its own primary leaves, requiring properties 1 and 3 and the reference part of property 2.
The two preparations have the **same** \(c\).
The preliminary pools may be narrowed so every change avoids both reserves and the secondary centers are regular for both scales.
Their positive lower fractions can be chosen **before** the further allowance.
The smaller allowance may depend on those fractions.
This holds along the conditional subsequences, passing to further subsequences and making additional initial omissions of \(o(n)\) sites as necessary.
All choices use the diagonal data alone.
There is no uniformity in the constants of the second preparation as its allowance goes to zero.

<a id="geometry"></a>
## Reserved rows and their normalizations

Here are the required properties at a fixed stage.
All positive fractions and bounds in this construction are fixed at that stage.
They may change on a slower sequence of stages.
Make the choices independently of all off-diagonal entries.

Use one central interval \(G\) with a reserved part \(A_0\) of positive fraction.
There is an additional primary leaf pool in \(G\setminus A_0\) in the identity test.
Each of finitely many disjoint intervals \(B\) outside \(G\) has one or two reserved subintervals \(A\subset B\) of positive fraction, called its strips.
For a primary leaf pool in \(B\) use two strips, separated by the gap containing that pool.
Only one such pool is needed in any \(B\).
Leave space away from all the intervals for the other marked positions.
Sites in gaps and outside the intervals are still present in the equations.
We allow deletion of \(o(n)\) sites from a strip in forming the reserved set, putting them in the **initial** omissions and treating them as old in that strip.
In particular no nonomitted exterior column can be interspersed among its rows.

On the reserved sites take deterministic weights \(0<\omega_i\le1\).
Let \(\mathcal A\) be their union including \(A_0\).
Use the following properties, with all Gram sums divided by \(n\).

1. On the strips outside \(G\), for every \(l\in G\) the matrix with rows
   \[
                   \omega_i(\alpha_i,\beta_i,\alpha_i [i,l])         \tag{1}
   \]
   has Gram matrix bounded below by a fixed positive multiple of the identity.
   The sign is constant on each of the two sides of \(G\).
   The covariance of \(\omega_i m_i\) is bounded below also on \(\mathcal A\setminus B\) for each other interval \(B\).
2. The point \(c\) is the shift at a regular site in \(A_0\) with \(\omega_i\) bounded below.
   In particular the variation coordinates there vanish.
   The \(r+1\) primary leaf pools outside \(G\) yield an invertible matrix of masks \(m_i\) with uniformly bounded inverse on taking any one from each pool.
3. On \(A_0\) and on each strip \(A\) separately, the functions \(i\mapsto\omega_i p_i\) for \(p\) in the following deterministic space have the sup norm bounded by a constant times their normalized Euclidean norm.
   Use the span of \(1,\alpha_i,\beta_{ih}\) and their products with the entries of \(d_i,t_i\) of total extra degree at most two.
   Thus a unit sup norm has a positive fraction of values bounded below.
   The costs are uniform for all linear combinations, even those with arbitrarily large coefficients.
   In particular a function in this space is represented by a fixed number of coordinates with norm equivalent to its sup norm, by choosing an orthonormal basis for the normalized Euclidean norm.
4. For a primary pool in the gap of \(B\), every \(p\) in the same space satisfies
   \[
        \max_{i\text{ in that pool}} |p_i|
                         \le C\max_{i\text{ in the two strips}}|\omega_i p_i|.
                                                                         \tag{2}
   \]
   The test on the left has **no** weight.
   The same inequality holds after restricting the pool to any subset.
   The local regularity used in (2) is distinct from a lower bound for \(\alpha_i\).

Here and throughout the term interval refers to the original site order.
No ordering by diagonal size is used.

<a id="argument"></a>
<a id="weights"></a>
## Local weights for an arbitrary finite dimensional list

A development agent for Yin obtained this selection on 2026-12-27.

For clarity take bounded real vectors \(v_i\) in fixed dimension on any such interval of positive fraction.
By passing to further subsequences and dropping \(o(n)\) sites one may assume they span a linear space of fixed dimension and every proper hyperplane therein misses a fixed positive fraction of the interval.
If the latter assertion fails, take a subsequence and remove the vanishing fraction outside a hyperplane, decreasing dimension.
Use orthonormal coordinates in the resulting span.
For a sufficiently small fixed \(\epsilon>0\) minimize
\[
           \operatorname{avg}_i\log(1+\|M v_i\|^2)
                                     -2\epsilon\log|\det M|
\]
on invertible real matrices on this space.
This is the [diagonal normalization](Yin_C_F0723_v1.md#normalization) without translation.
Its coercivity follows by the same leading singular direction bound at fixed size.
For each fixed size compactness of the unit sphere gives a positive threshold seen on a fixed positive fraction by every direction, using the hyperplane condition with a smaller fraction.
With \(\lambda_i=(1+\|Mv_i\|^2)^{-1/2}\), differentiation gives
\[
          \operatorname{avg}_i\lambda_i^2(Mv_i)(Mv_i)^{\mathsf T}
                    =\epsilon I,\qquad
           \operatorname{avg}_i(1-\lambda_i^2)=\epsilon\dim\operatorname{span}(v_i).
\]
In particular only an arbitrarily small fixed fraction needs \(\lambda_i<1/\sqrt 2\).
A linear combination of the \(\lambda_i v_i\)'s coordinate functions has the required sup bound by the first identity and \(\|\lambda_i Mv_i\|\le1\).
Use these arguments on the real list of all the indicated monomials, permitting complex coefficients afterwards.
An earlier bounded positive weight on this list is allowed by using the previously weighted vectors for \(v_i\).
The zero-dimensional case needs no change of weights.

Apply the procedure first on a whole \(B\) with a proposed primary pool.
Use weights \(\lambda_i\) and its normalized coordinates there.
Choose the allowance small enough that among a proposed positive fraction of eligible mask values in \(B\) there is still a positive fraction with \(\lambda_i\ge1/\sqrt2\).
Choose an interior gap containing a fixed positive fraction of these sites, short enough that removing it leaves a lower bound on the moment of the normalized coordinates.
For example discard two sufficiently short end pieces in this selection and subdivide the remaining interval into sufficiently many pieces of a fixed positive length up to rounding.
Use one such piece for the gap and the two pieces on either side extending to the ends of \(B\) for the strips.
The unweighted readings on the proposed pool of locally regular sites now cost a bounded factor in the normalized coordinates.
Run the procedure again on each strip on the previously weighted list, taking \(\omega_i\) the product of the two weights.
Choose the second allowance small enough that a further weight at least \(1/\sqrt2\) except on its small irregular sets preserves a fixed lower bound for the joint Gram matrix of the first normalized coordinates on the two strips.
This is possible since the first normalized coordinates have norm at most one.
It proves (2) and the separate strip bounds in property 3.
Only the exceptional \(o(n)\) sites actually dropped in the hyperplane reductions need be removed from consideration and put among the initial omissions.
Apply the one-stage version for all other strips and for \(A_0\).

<a id="one"></a>
## Arranging the intervals

Before the small local changes of weights, choose a central position with the lower bound (1) on the full sample.
One may use the [step argument for (9)](Yin_C_F0745_v1.md#three-scales), choosing the global irregular fraction sufficiently small in terms of \(r\).
Equivalently divide a central part with many regular sites into more than \(r+1\) gaps with intervening groups, all with fixed positive fractions of regular sites.
The step columns \(\alpha_i[i,l]\) restricted to the groups for cuts \(l\) in the gaps have Gram bounded below by differences.
Thus in at least one gap the residual off the mask columns on the groups has a fixed positive lower bound.
This works for all cuts there.
Use the full moment of the masks as well to obtain (1) on the whole array.
Take a sufficiently small positive subinterval \(G\) of that gap still with a fixed positive fraction of regular sites.
Removing \(G\) preserves the bounds by boundedness.
One can keep two disjoint positive parts for \(A_0\) and the extra primary leaves, taking the former with enough regular sites.

Reserve an initial segment for primary centers, short enough that its removal preserves the Gram bounds outside \(G\).
The central gap can be taken away from both ends of the full order by retaining regular groups on either side.
Choose two further disjoint short gaps, in order, for secondary centers and leaves away from that segment and \(G\).
Take the first of these two with a fixed positive fraction of regular sites.
Indeed the rest of the array still has a positive fraction of regular sites, so one can take a subinterval containing a positive fraction and leave room for the second gap after it.
For example discard a short final part of each remaining interval and subdivide the rest into sufficiently many pieces, fixing those lengths before choosing the subinterval.
The total gap lengths can be small enough to preserve the Gram bounds.
Subdivide the rest outside \(G\) into finitely many small intervals \(B\).
Take the widths small enough that the removal of any one of these intervals preserves a fixed lower bound for the mask covariance.
Use the [pool selection by the mask moment](Yin_C_F0723_v1.md#normalization) on these sites, successively avoiding the at most \(r+1\) previously chosen intervals.
This is allowed by choosing all the widths sufficiently small relative to the moment lower bound.
At each step a fixed positive fraction of sites lies in a small ball about a common mask whose projection off the earlier rows has norm bounded below, and a fixed positive fraction of the full size with this property lies in one remaining interval.
The tuple bound persists on the smaller local pools chosen above.
The total further width of the primary gaps and the total loss for the products of weights can be arbitrarily small fixed fractions compared with the Gram bounds, by the order of choices above.
Use the other intervals themselves as single strips.
This proves all four properties.
Select \(c\) finally at a site satisfying property 2, using the weights on \(A_0\).
All prior mask conclusions can first be imposed at any regular reference.
A bounded triangular change of the variation columns on replacing the reference preserves the assertions, including the spaces of scalar monomials in property 3.

<a id="compatibility"></a>
## Protecting the positive fractions for all roles

Consider the later global normalization.
The issue is that an arbitrarily small but fixed preliminary gap could carry the whole of a new direction at the later scale.
First take the preliminary geometry above.
Within each proposed primary gap a fixed positive fraction of the full size consists of eligible sites before the final trace exclusions.
Retain the whole larger gap for the projection estimates and (2).
Set aside the central reserved part \(A_0\) as an interval containing a fixed positive fraction of globally regular sites at which its local weight is bounded below.
The central extra leaf pool may be in a separate subinterval of \(G\).
Allow finitely many other candidate intervals for the remaining roles, each containing a positive fraction of available sites.
In particular the sites which need to be regular at the preliminary scale can already be chosen among those regular sites.
These roles and fractions are chosen before the final observation tolerances.

At the later normalization take its irregular fraction sufficiently small relative to those counts.
Choose a central interval \(G'\) within the preliminary \(A_0\) using the step argument on sites eligible for the common reference at **both** scales.
Indeed one can split the eligible sites into enough positive groups and gaps and choose the residual step on those groups as before.
By taking a sufficiently small positive subinterval in the indicated gap, the Gram matrix of the later mask and sign columns on \((G')^c\) has a positive lower bound for cuts anywhere in \(G'\).
This bound may depend on the later tolerance.
For the moment use all rows outside \(G'\) in that matrix and write \(V\) for the matrix of these \(r+2\) columns.
The central interval \(G'\) need not have primary leaves since this preparation is for the probes only.

In each candidate gap for marks divide the interval into a sufficiently large **fixed** number \(K\) of subintervals of equal size up to rounding.
There are a positive multiple of \(K\) subintervals each with at least a fixed multiple of \(n/K\) eligible sites.
This follows by the lower fraction in the gap and the bound on each subinterval's size.
The additional losses by later irregular sites where relevant need only be small relative to the original lower fraction.
The sum over all rows of the squared row norms of \(V(V^*V)^{-1/2}\) is \(r+2\).
Hence for \(K\) large in terms only of the initial counts, the number of gaps and \(r\), one of the indicated subintervals in each gap can be chosen with squared row norm sum below the reciprocal of twice the number of gaps.
Removing these smaller intervals together leaves at least half the Gram matrix of \(V\) in quadratic form.
In particular \(K\) is independent of the lower singular threshold at the later scale.
Use only these smaller intervals for the actual marked positions.
A constant lower fraction for each role is thus available before choosing the final observation fractions.
All these choices concern the diagonal data alone.
The same reasoning allows any fixed finite number of candidate role intervals with their specified lower counts.

Use the remaining sites for the final strips, dividing into sufficiently small blocks and making the local changes of weight with sufficiently small losses.
Only single strips are needed outside \(G'\) for this probe test.
Take the final central reserve inside \(G'\) still containing a positive fraction eligible for both reference choices, and choose a site there where the final local weight too is bounded below.
This uses the small allowance in property 3.
Rebase both masks there and use the same physical channel coordinates.
The two preparations may overlap on reserved sites.
If a new hyperplane reduction removes \(o(n)\) rows of a previous strip, restriction preserves every needed lower bound.
Indeed the rows of each of the earlier normalized weighted spaces are uniformly bounded on its unit sphere, so the loss in each normalized squared norm tends uniformly to zero.
Use the union of the initial omissions, keeping the conventions on holes.
Choosing the common reference at the end again uses bounded triangular changes on both scales.
The calculation only needed a fixed number of candidate role intervals and their lower fractions in the choice of \(K\).
Hence these lower fractions after narrowing are available before specifying how small the further allowance must be.

## Current assessment

[Selected decision](#decision-two-reserves-reviewed)

## Assessment history

### Decision two-reserves-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:30 |
| status | open |
| reason | The proposed selection uses local normalization and the trace of the projection onto the later mask and sign columns. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Positions at two scales](#statement) | A common shift and fixed positive fractions of drive sites before the final choice of normalization. |
| support | [Four properties](#geometry) | The signs, mask matrices, local profile bounds and control in a gap. |
| argument | [Local normalization](#weights) | Weighted functions on an interval and two surrounding strips. |
| argument | [First scale](#one) | Reserved sets, disjoint ordered cuts and the mask tuples. |
| argument | [Second scale](#compatibility) | Fixed losses independent of the later moment bound and a common reference. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The singular sample question. |
| dependency | [the conditional small diagonal data](Yin_C_F0744_v1.md#statement) | The diagonal variables and their conditioning. |
| dependency | [pool selection by the mask moment](Yin_C_F0723_v1.md#normalization) | Global normalization and selection of tuples by the second moment. |
| dependency | [step argument for (9)](Yin_C_F0745_v1.md#three-scales) | Independence of separated order steps from finitely many columns. |

### Decision two-reserves-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:34 |
| status | proved |
| reason | The independent review verifies the local weighted estimates, the unweighted readings in each gap and the two-scale choice. The lower fractions precede the second allowance, while the actual positions and reference follow both normalizations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Positions at two scales](#statement) | A common shift and fixed positive fractions of drive sites before the final choice of normalization. |
| support | [Four properties](#geometry) | The signs, mask matrices, local profile bounds and control in a gap. |
| argument | [Local normalization](#weights) | Weighted functions on an interval and two surrounding strips. |
| argument | [First scale](#one) | Reserved sets, disjoint ordered cuts and the mask tuples. |
| argument | [Second scale](#compatibility) | Fixed losses independent of the later moment bound and a common reference. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The singular sample question. |
| dependency | [the conditional small diagonal data](Yin_C_F0744_v1.md#statement) | The diagonal variables and their conditioning. |
| dependency | [pool selection by the mask moment](Yin_C_F0723_v1.md#normalization) | Global normalization and selection of tuples by the second moment. |
| dependency | [step argument for (9)](Yin_C_F0745_v1.md#three-scales) | Independence of separated order steps from finitely many columns. |
| review | [Independent review](../audits/reviews/Yin_R_F0753_v1.md#finding) | Independent review of the simultaneous selection of the drive pools, reserved intervals and reference. |
