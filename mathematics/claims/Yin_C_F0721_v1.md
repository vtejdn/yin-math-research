---
author: Yin
---

# Ordered recovery with diagonal variations on a second scale

<a id="statement"></a>
## Additional matrices in the site drifts

In the [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the ordered equation, conventions on bounded products and identities (1)](Yin_C_F0718_v1.md#statement).
In particular the real symmetric arrays \(X_j\) with zero diagonal have independent centered upper entries of variance \(1/n\) satisfying (L-off), with independent letters.
The fixed channel size is \(d\).
Write \(\mathscr R^0,\mathscr T^0\) for the input algebra and terminal space there from \(N_0,N_j^\pm\) and inverse blocks \(F_{ab}\).
All coefficients and substitutions have the stated uniform bounds.
For each direction separately require
\[
        I=\sum_j K_j^\pm N_j^\pm,\qquad
        I=\sum_j N_j^\pm L_j^\pm,\qquad K_j^\pm,L_j^\pm\in\mathscr T^0
                                                                         \tag{1}
\]
with bounded expressions.
We allow a further involution \(R\) on the channels with \(R^2=I\), of bounded norm and commuting with every coefficient.
With \(r\) fixed let
\[
    \Gamma_h=\left(\sum_{j,\pm}\tau_{hj}^\pm N_j^\pm\right)R,
                  \qquad 1\le h\le r,\qquad \max_{h,j,\pm}|\tau_{hj}^\pm|\to0 .
\]
Use the additional lists
\[
   \mathscr R^1=\sum_{a,b,h}\mathscr R^0 F_{ab}\Gamma_h\mathscr R^0,
              \qquad \mathscr T^1=\sum_{a,b}\mathscr R^1 F_{ab} .
\]
Use finite lists for all four spaces from [the polynomial module construction](Yin_C_F0695_v1.md#lists), adding \(I\) to the even input list.
We call the index \(0\) even and \(1\) odd, counting occurrences of the additional matrices.
These are separately normed spaces even if the numerical spans coincide.

Use the actual site drift
\[
        D_i=N_0+\sum_{j,\pm}t_{ij}^\pm N_j^\pm
                          +\sum_h v_{ih}\Gamma_h,\qquad
       \max_{i,j,\pm}\left(|t_{ij}^\pm|+
                        \left|\sum_h v_{ih}\tau_{hj}^\pm\right|\right)\to0 .
                                                                         \tag{2}
\]
There is no bound required on the real vectors \(v_i\).
Set \(\alpha_i=(1+\|v_i\|^2)^{-1/2},\ \beta_i=\alpha_i v_i,\ m_i=(\alpha_i,\beta_i)\).
Call a site regular if \(\|v_i\|\le1\).
Assume
\[
             n^{-1}\sum_i m_i m_i^{\mathsf T}\succeq c I,\qquad
          \#\{\text{sites not regular}\}\le\epsilon n                 \tag{3}
\]
for a fixed \(c>0\) and sufficiently small fixed \(\epsilon>0\) depending only on the list dimensions and the observation fraction.
All these data are specified before the random pairs.
In particular they may be chosen at one prescribed spectral level after fixing the diagonal data.

Use the ordinary preparation there with the reserved set taken from regular sites, still of size \(o(n)\), and let \(O_1\) be the remaining ordinary sites.
Use observation sets of size at least \(\eta n\) for any fixed \(0<\eta<1\), the same spaces \(\mathcal E\) and the [prescribed menus after exposing centers](Yin_C_F0716_v1.md#menus).
The [common direction menus](Yin_C_F0720_v1.md#statement) have the same size and exposure bounds.
Take the residual \(\Delta\) of (3) of the ordered equation with **both** terminal lists, using all sites in the force term.
The solutions are for (2) here, with the original two strict triangles.
Use the same notation \(\phi,\psi,b\) for the row evaluations on the corresponding lists.

Then, with the same probability and uniformity conventions as in that result,
\[
       \|\phi(L)\|+\|\pi_{\rm reg}\psi(H)\|
                               \le e^{C(\log n)^2}\Delta               \tag{4}
\]
for all bounded expressions from the indicated input and terminal lists, respectively.
The first norm uses **all** ordinary sites.
The second is restricted to regular ordinary sites.
In particular the following consequences hold.

* The [operator estimate (5)](Yin_C_F0718_v1.md#operator) holds on all \(O_1\), with the sparse minor chosen among regular sites.
  For this conclusion take \(k+1\le m_n\) as there, and at most the number of regular sites of \(O_1\) minus \(\dim\mathcal E\).
* Use [the same identity drives and response assumptions](Yin_C_F0718_v1.md#responses), including the sublinear full nullity schedule, the middle interval, additional homogeneous conditions, common rows and deletions.
  Require the sparse drives and missing sites to be regular and test the prescription at regular middle sites.
For the projection condition use the restriction of the translation space to the regular ordinary rows.
  Every bounded expression from the two terminal lists can be prescribed at the same cost \(e^{129(\log n)^3}\) off fewer than any fixed positive fraction of sites, with the same [reverse average](Yin_C_F0718_v1.md#reverse) on the corresponding exchanges.

For the second consequence fix the site and reverse average tolerances in advance and take \(\epsilon\) sufficiently small also for these tolerances and the fixed counts.
This is a fixed-tolerance probability bound with summable exceptions.
One can then use decreasing tolerances and decreasing \(\epsilon\) on sufficiently late deterministic stages.
In particular we do not require a fixed fraction of exceptional rows to work at every smaller tolerance.
The upper bound required on \(\epsilon\) is independent of \(c\) in (3).

<a id="argument"></a>
<a id="actions"></a>
## Two restrictions of the same evaluation

Use the quotient Euclidean norms and the complex duals
\(V^b=(\mathscr R^b)^*,\ H^b=(\mathscr T^b)^*\) for \(b=0,1\).
Write
\[
  (D^b y)(T)=y(TN_0),\qquad (B_{j,\pm}^b y)(T)=y(TN_j^\pm).
\]
These maps and right multiplication of rows by inverse blocks are bounded.
Indeed both input spaces are right modules over \(\mathscr R^0\), and \(F_{ab}N_0\) is a bounded sum of the identity and the ordinary normalized noises.
Thus on each pair of duals the [amplified substitution](Yin_C_F0695_v1.md#orbit) is invertible with uniformly bounded inverse given by the same right multiplication rule on rows.
This holds also in compact limits, taking orthonormal coordinates and subsequences of fixed dimensions.
In the even system the scalar row \(b_0(y)=y(I)\) is cyclic with the same uniform bounds, since the finite input word list spans by a coisometry.

Here are two useful consequences of (1) on either pair.
The stacks for the plus and minus directions are separately injective with a uniform lower bound by evaluating
\(y(L)=\sum_j(B_{j,\pm}^b y)(L K_j^\pm)\)
on the input list.
Also if \(E\subseteq V^b\) has
\[
        G(E)=D^b E+\sum_{j,\pm}B_{j,\pm}^b E,\qquad
                   \dim G(E)=\dim E ,
\]
then for **each** direction separately
\[
        G(E)=\sum_j B_{j,\pm}^b E,\qquad
          E=\{y:B_{j,\pm}^b y\in G(E)\text{ for every }j\}.             \tag{5}
\]
To see this, the substitution is onto the amplified \(G(E)\) from the amplified \(E\).
It follows by taking blocks of the inverse that for each \(z\in G(E)\) the functional \(L\mapsto z(LF_{ab})\) is in \(E\).
The same holds for \(L\mapsto z(LT')\) for any bounded ordinary terminal expression \(T'\), by alternating such steps and noise images.
For \(z\in G(E)\) use these functionals with \(T'=L_j^\pm\) and sum their \(B_{j,\pm}^b\) images to obtain \(z\), by the second identity of (1).
For the preimage assertion use the first identity on the assumed images with \(T'=K_j^\pm\).
These are operator identities between bounded maps from the fixed lists.
By taking limits of the scalar expansions of (1), the argument works also at every limit of the dual systems.
It does not assume continuity of the numerical spans.
In particular the lower dimension inequality \(\dim G(E)\ge\dim E\) follows always from the substitution.

Use as unknowns \(x_i=\phi_i|_{\mathscr R^0}\) and \(y_i=\phi_i|_{\mathscr R^1}\).
Test the equations on \(\mathscr T^0\) multiplied by \(\alpha_i\), and on \(\mathscr T^1\) without scaling.
Adjoin the observation \(b_0(x_i)\) on the set being tested, with a zero in that slot elsewhere.
In a limit of the bounded coefficients the row maps on the common input \(V=V^0\oplus V^1\), writing \(o_i\) for the observation indicator, are
\[
 \begin{split}
   D_i'(x,y)&=\left(\alpha_i D^0 x+\sum_h\beta_{ih} C_h y,\
                               D^1 y,\ o_i b_0(x)\right),\\
   B'_{ij,\pm}(x,y)&=\left(\alpha_i B_{j,\pm}^0 x,\
                                B_{j,\pm}^1 y,\ 0\right),
                     \qquad (C_h y)(T)=y(T\Gamma_h).                \tag{6}
 \end{split}
\]
The formulas describe limits of the maps on the lists, including \(C_h\), not evaluations on a possibly smaller limiting algebra.
Indeed \(T\Gamma_h\) for even \(T\) is in the odd input list space with a uniformly bounded expansion.
For odd \(T\) the extra unscaled drift \(T\sum_h v_{ih}\Gamma_h\) has even expansion of size \(o(1)\).
The involution commutes with the inverse blocks, so the two occurrences cancel and the coefficients have the small factors of (2) and of the one odd letter in \(T\).
The ordinary noise additions in (2) are uniformly small as well.
All bounds here follow by first expanding a unit vector on its defining list.
The exact maps at finite sizes include these small terms throughout the equations.
We use (6) only to prove a rank margin.

<a id="gain"></a>
## Rank with ordered planes and varying rows

Use the [interval comparison (5)–(6)](Yin_C_F0717_v1.md#argument) on the retained sites, deleting any prescribed \(o(n)\) sites.
Recall that for a partition into \(k\) consecutive nearly equal intervals, split by observation membership, the input projections \(\Pi_t\) can be arbitrary on the resulting cells.
Use the actual row maps above, the drift contribution from its own cell at each site and noise contributions from all cells in other intervals with weights \(|O_t|/n\), where \(O_t\) are the retained sites of cell \(t\).
Call the sum \(C_i^{\rm tot}\).
For every \(M\ge1\) the following estimate holds whenever nonzero planes occupy at least \(n/M^2\) sites,
\[
      \sum_i \#\{\text{eigenvalues of }C_i^{\rm tot}\ge\lambda\}
                \ge \sum_t |O_t|\operatorname{rank}\Pi_t+6\zeta n ,    \tag{7}
\]
with \(\zeta>0\) independent of \(M\), \(\lambda>0\) allowed to depend on \(M\), for all sufficiently large fixed \(k\) and then all sufficiently large \(n\).
The observation set after deletion has at least \(\eta n/2\) sites.

Write \(d_*= \dim V\), using its fixed upper bound in choices of constants.
If at most \(n/(4(d_*+1))\) sites have nonzero planes, every regular site sees a trace of noises at least \(c'/M^2\) for sufficiently large \(k\), by the separate lower bounds for the two directions and \(\alpha_i\ge1/\sqrt2\).
Thus the zero planes alone give (7) for sufficiently small \(\epsilon,\zeta\).
In the other case we prove a uniform positive margin without using \(M\).

Suppose such a margin fails, taking \(k,n\) tending to infinity, thresholds and desired margins tending to zero.
Take an empirical weak limit of the retained sites of mass \(1/n\) each on the compact set of order coordinate \(t=i/n\), masks, observation indicator and input planes, using converging subsequences of the dual maps.
The first marginal is Lebesgue measure.
At a limiting point \(\omega\) use \(E_\omega\) for its input plane.
The limiting covariance is the sum of the local drift term and the noise terms integrated over sites strictly to the right for the plus direction and strictly to the left for the minus direction, using the maps at \(\omega\).
Indeed the interval error tends to zero by boundedness and vanishing interval mass, and these integrals converge along any converging sequence of sites by the atomless first marginal.
Consequently the integral of the rank of the limiting covariance is at most the integral of \(\dim E_\omega\).
For example take the joint limit also with the covariance and count eigenvalues first above each fixed positive open threshold, then let it decrease to zero.

Write \(G_\omega\) for the range of this limiting covariance.
It contains the local drift image and the images of the corresponding noise maps on almost every input plane on each indicated side.
The latter assertion follows by testing the kernel of the positive integral on a basis.
Moreover almost every point has planes arbitrarily close to its own on sets of positive measure to **both** sides.
Indeed for each open set in a countable base of the space of projections the order distribution restricted to this set is atomless.
Almost every point of that set has positive mass of the set on both sides, by deleting its extreme order values.
Taking the countable intersection proves the assertion.
Thus \(G_\omega\) also contains the local noise images in both directions at almost every point.

Write \(P_\omega=E_\omega\cap V^0\), identifying the first summand, and \(K_\omega\) for the projection onto \(V^1\).
The projection of \(G_\omega\) onto its odd output has dimension at least \(\dim K_\omega\) by the odd substitution.
Where \(\alpha>0\), the kernel of this projection in \(G_\omega\) has dimension at least \(\dim P_\omega\) by the even substitution.
At observed points with \(\alpha>0,\ P_\omega\ne0\) the latter inequality is strict.
Indeed, for the drift with observation and the noises on \(P_\omega\), intersect first with the observation kernel and apply cyclicity there as in the augmented rank inequality (4) of the interval comparison.
When the intersection is zero, a nonzero noise image gives the extra dimension.
The nonzero scaling of the first output does not change this dimension.

If \(P_\omega\ne0\) on a set of positive measure, every point with \(\alpha>0,\ P_\omega=0\) also gains one almost everywhere.
It receives a nonzero pure even image from positive measure on at least one side, using the separate noise stack bounds.
Thus the integrated gain is at least
\[
                            \eta/2-(d_*+1)\epsilon ,
\]
since the limiting mass at \(\alpha=0\) is at most \(\epsilon\) by (3).
Choose \(\epsilon<\eta/(4(d_*+1))\).
This contradiction leaves \(P_\omega=0\) almost everywhere.

Every plane now has the form \(\{(A_\omega y,y):y\in K_\omega\}\) almost everywhere.
The odd dimension bound forces equality almost everywhere, including at \(\alpha=0\).
Projection of \(G_\omega\) onto the odd output is injective and its range equals the local odd image \(G(K_\omega)\) from (5).
For almost every ordered pair of points, the earlier point receives every plus image of the later odd plane, and the later receives every minus image of the earlier plane.
By (5) these two local odd images contain one another, and the preimage assertion there gives equality of the odd planes.
Hence both are constant almost everywhere, say \(G_1,K\).

Fix a receiving point with \(\alpha>0\) at which the preceding local and almost-everywhere properties hold.
For almost every other point the input with a prescribed \(y\in K\) gives the same odd noise images as the local input for that direction.
The full noise images agree since projection on \(G_1\) is injective on the receiving range.
Thus the even noise stack in that direction kills the difference of the two graph maps applied to \(y\).
The separate injection and positive scaling show that the graph map is constant as well, say \(A\).
All these comparisons are for subspaces and hence hold for all \(y\) on the same full measure sets.

At almost every site the range \(G_\omega\) is spanned by local noise images, since their odd projections already span \(G_1\).
It follows that \(b_0 A=0\) from the observed sites.
For \(y\in K\), express \(D^1 y\in G_1\) as \(\sum_{j,\pm}B_{j,\pm}^1 y_{j,\pm}\) with \(y_{j,\pm}\in K\), independently of the site.
The full local drift image belongs to the range too and hence equals this same combination of the full noises.
Taking its even component gives
\[
       \alpha\left(D^0 Ay-\sum_{j,\pm}B_{j,\pm}^0 A y_{j,\pm}\right)
                      +\sum_h\beta_h C_h y=0
\]
almost everywhere.
The full second moment in (3) passes to the limit, so all the displayed coefficients vanish separately.
In particular the even images of \(AK\) under drift and noises have dimension at most \(\dim(AK)\).
To verify this last assertion, at a point with positive \(\alpha\) identify \(G_\omega\) with \(G_1\) by its odd projection.
Projecting to its even component and dividing by \(\alpha\) gives a map \(T:G_1\to H^0\) with
\[
        T B_{j,\pm}^1 y=B_{j,\pm}^0 A y,\qquad
                       T D^1 y=D^0 A y\qquad (y\in K).
\]
The amplified odd substitution maps \(K\) onto \(G_1\) in amplification.
The two intertwining identities therefore identify the rank of the amplified \(T\) with that of the amplified \(A\), by composing with the invertible even substitution.
The dimension bound follows.
By cyclicity in the observation kernel, \(A=0\).

Finally \(K\) is invariant under every normalized odd-system action on its input, by the substitution on the equality plane.
Since \(C_h y=0\) on \(K\), every row from \(T'\Gamma_h\), \(T'\) an even terminal, annihilates \(K\).
Apply the invariance to obtain also all right ordinary word factors on these rows.
This kills the entire list defining \(\mathscr R^1\), which spans with a coisometry in the limit.
Thus \(K=0\), contradicting the lower bound on the mass of nonzero planes.
The argument proves (7).

<a id="rectangle"></a>
## Applying the rank estimate without bounding the input

We give details of passing (7) through the ordered rectangular proof.
The maps at fixed sites are prescribed.
When omitting the sparse inputs, the exposed centers and \(T\), use the same [directions of translation](Yin_C_F0718_v1.md#first) as in that proof, including both ordered column ranges for the deletions and the extra space for the predicted observations.
Use coordinate copies for both lists and multiply the even equation translations by the prescribed \(\alpha_i\).
The dimensions remain \(o(n)\).
All choices are tested first for fixed deleted sets, given only incident records and the independent data.
No remaining pair has been conditioned on a success event.
The number of possible tests after fixing any deleted set has the same exponential bound, with a possible change in the constant.

* In [the cap argument](Yin_C_F0717_v1.md#cap), each half of the ordered array still has a fixed positive fraction of regular rows.
  Use these rows opposite the half containing at least half the largest sites.
  On the chosen output rows the two separate stacks each have a uniform lower bound, even for inputs supported on sites that are not regular.
  In the first component the only row multiplier on the noise is the known \(\alpha_i\ge1/\sqrt2\).
  The large coefficients in the copied test can thus be selected on that half before the row count, using the unscaled stacks and decreasing the cutoff by the factor \(\sqrt2\).
  The real inequalities counted in the copied argument are still linear in exactly the same input and translation parameters.
  For the complementary inputs use the scalar marginal bounds before applying the bounded row maps and use the exact bounded drift at each site.
  This proves (7) there as a necessary condition on a violation, with its bounded maximum after removal and normalization.
  The permitted size of the removed fraction is fixed before \(M\), using \(\zeta\) in (7) here.
* Use [the same covariance selection](Yin_C_F0717_v1.md#planes) on the interval cells.
  The planes and nets are in the common input space.
  In [the old projection](Yin_C_F0717_v1.md#old) use the actual row maps of the finite system in all the block diagonal multipliers.
  The rank cost of each large singular space is still at most its dimension times the input dimension.
  The trace lower bound (9) there uses exactly (7) here and those dimensions.
  The cancellation on the old plane images is exact, with the site drift including the small cross terms in (2).
  The squared Hilbert–Schmidt cost inside intervals stays \(O(n/k)\) by the uniform upper bounds.
  The truncated norm estimate (10) there is unchanged for the block diagonal multiplier, and its right side times the cell fraction still sums to the projected noise trace times the same constant.
  This proves the positive lower bound on that trace, in the same order of choices of interval number, small cells and interpolation accuracy.
* For [the independent row comparison](Yin_C_F0717_v1.md#cross) the covariance lower bound uses the known noise maps at the receiving site.
  They are constant across each other input interval for that output.
  The within-interval contribution can again be discarded for this bound.
  The Gaussian comparison only uses the covariance and the uniform upper bounds, and the replacement by the net uses the scalar marginal bounds in the same order as in the cap step.
  Thus the exponential failure for the conditional tests can absorb the prescribed menus, with the common marginal tests imposed once.

The combined output error at the actual restricted input is bounded by \(C\Delta\) after these translations, by the list norms, (2) and the bounded scaling.
By homogeneity as in the first recovery of the ordered equation, both unknown functionals are bounded in norm by \(C\Delta/\sqrt n\) outside an arbitrarily small fixed fraction of sites, including the newly omitted sites in \(O\).

<a id="exterior"></a>
## Returning to the original equations

Use [the two ordered exterior ranges](Yin_C_F0718_v1.md#exterior) only on regular output rows, using as the reserved set the first prescribed number of regular sites.
The proof of those ranges does not require the tested output set to be consecutive.
At each stage the small range uses that prescribed set, and the large range uses the whole regular set.
Both have fixed positive proportions at the stage and the latter has proportion at least \(1-\epsilon\).
In the copied-row test use these rows from the start.
The number of terms allowed in the supports is a sufficiently small fixed fraction of the tested count, and at each selected large site the variance estimate works in whichever direction the output row requires.
Removing bad rows and their bad positions still costs a vanishing fraction at a fixed stage.
Thus the accumulation of disjoint witnesses and the single violation in the two ranges work as stated there with adjusted constants.
This gives a common omission using only auxiliary data and records incident to the reserved set, with the same permission to add independent columns vanishing on that set.
Use the same summable stages.

For [the successive recovery](Yin_C_F0718_v1.md#iteration) use the unscaled stacks on the two functionals simultaneously.
Both directions see their whole input by (1).
The drift is bounded on regular rows without scaling, since \(\|v_i\|\le1\) there and all finite expansion bounds apply.
The right sides projected off the ordinary translations are controlled by \(\Delta\) on tested rows missing the sparse sites.
In particular the sparse sites in this step are required to be outside the reserved set.
Every step recovers at least half the remaining sites with polynomial loss, regardless of where the unknown sites themselves lie.
After \(O(\log n)\) steps this proves the first part of (4).
Use the original equations on the regular rows with the polynomial triangular norm bound to obtain the second part.
This restores the exposed sites too, with no residual space on the left of (4).

<a id="use"></a>
## Operator inputs and the reverse test

In the sparse minor argument take the \(k+1\) sites among regular ordinary sites outside the reserved set.
The rank condition in the statement suffices for the identical minor bound.
On these sites (4) controls each terminal source row combination.
More precisely project the restricted source off the restriction of \(\mathcal E\) to the regular ordinary rows.
This space has dimension at most \(\dim\mathcal E\).
Choose the minor against this restricted space, and the known supported coefficients are bounded as in the operator estimate.
For arbitrary inputs their contribution to \(\Delta\) on **all** sites is then bounded, since the channel coefficients do not depend on the sites.
This gives the claimed operator result.
For the identity drives use the same projection convention, requiring its norm on the bounded support to be at most \(1/2\) for the restricted translation space.
This costs only \(o(n)\) regular sites by the trace bound.

For the prescription combine both terminal lists.
Every image of a listed target \(H\) under \(N_0,N_j^\pm,\Gamma_h\) is a bounded sum of \(N_j^- H'\) with \(H'\) in the two lists.
Indeed insert the second identity of (1) on the left.
The remaining products are bounded terminal expressions by the same multiplication rules, including cancellation of two additional factors.
The site drift on every corrected site therefore has the same property with bounded coefficients because the tested sites are regular.
Apply the identity drive estimate to each scalar row after composition with the corresponding minus coefficient on all axes.
This proves (6) of the ordered response result for the minus direction and the enlarged image list, on all but fewer than \(\beta n\) input sites, using (4) with observation fraction \(\beta\).
The sparse forces are supported on regular sites, while the observation set of small values in this argument can use arbitrary sites.

Use [the same initial interval and rank count (7)](Yin_C_F0718_v1.md#buffer).
All omitted output rows in that count, including any irregular ones there, are charged as before.
The remaining old equations are used exactly, with unscaled drifts also on irregular rows.
These are prescribed before the pairs, and the corrections occur only on regular middle sites.
Thus each image error is a combination of the enlarged list with the same scalar precision.
There are still only fixed numbers of targets, coefficients for their images and discrete choices per corrected site.
All old drift entries may simply be held fixed for the parameter count.
This proves the same rank gap and prescription estimate.
The reverse argument has the same distinct old edges and weights per row, with the optional regularity conditions only discarding exchanges.
As there, any reverse test is for the prescribed support and coefficient rules, including the common choice of solutions before selecting the exchange.

To make the tolerance dependence explicit, for fixed desired failure fractions in these assertions choose the selected fraction of failing rows, the desired exponential rate in the relaxed experiment and the fixed interpolation degree first.
The degree and the subsequent small size \(\lambda_0\) of the initial interval in the rank comparison use only those tolerances, fixed dimensions, support and menu bounds.
The required \(\beta<\lambda_0/8\) in the minus-direction test can therefore be fixed before (3) and before a lower covariance bound \(c\) there.
Take \(\epsilon\) sufficiently small for both \(\beta\) and \(\eta\).
The constants of the observation estimate can depend on \(c\) and the resulting fractions.
They enter the scalar precision only through a fixed multiple of \((\log n)^2\) in the exponent, absorbed by \((\log n)^3\) for large \(n\).
This gives the asserted order of choices.

## Current assessment

[Selected decision](#decision-ordered-drifts-reviewed)

## Assessment history

### Decision ordered-drifts-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:58 |
| status | open |
| reason | A candidate rank estimate splits the two product lists, forces a common plane across the order and separates the site masks at equality. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered equation with site variations](#statement) | Recover both types of evaluations on all sites, with regular rows for the force and a fixed order of the tolerance choices for the prescription. |
| argument | [Two dual systems](#actions) | Prove equality of the one-direction images at a plane with no dimension gain. |
| argument | [Integrated dimension gain](#gain) | Compare planes across the order, then separate a common graph by the moments of the site masks. |
| argument | [Rectangle](#rectangle) | Use the actual bounded equations in the ordered estimate. |
| argument | [Recovery](#exterior) | Restrict the exterior tests to regular output rows. |
| argument | [Applications](#use) | Verify the projection on regular rows, all-input estimate and prescription at the specified tolerances. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular evaluation problem. |
| dependency | [the ordered equation, conventions on bounded products and identities (1)](Yin_C_F0718_v1.md#statement) | Keep the two strict triangle inputs, array preparation and bounded products. |
| dependency | [the polynomial module construction](Yin_C_F0695_v1.md#lists) | Choose uniform generating lists separately for both kinds of products. |
| dependency | [prescribed menus after exposing centers](Yin_C_F0716_v1.md#menus) | Project off only prescribed spaces for each exposed set. |
| dependency | [common direction menus](Yin_C_F0720_v1.md#statement) | Permit common contractions with independently specified directions. |
| dependency | [operator estimate (5)](Yin_C_F0718_v1.md#operator) | Use the sparse minor and homogeneous operator estimate. |
| dependency | [the same identity drives and response assumptions](Yin_C_F0718_v1.md#responses) | Keep all support, nullity and old-data conditions. |
| dependency | [reverse average](Yin_C_F0718_v1.md#reverse) | Weight exchange assignments by the present old marks. |
| dependency | [amplified substitution](Yin_C_F0695_v1.md#orbit) | Intertwine the dual substitutions with right multiplication and use cyclicity of the first observation. |
| dependency | [interval comparison (5)–(6)](Yin_C_F0717_v1.md#argument) | Use projections on ordered cells and an observation appended to the drift. |
| dependency | [directions of translation](Yin_C_F0718_v1.md#first) | Specify the deleted columns and exposure order. |
| dependency | [the cap argument](Yin_C_F0717_v1.md#cap) | Take the large row tests on regular sites opposite the large inputs. |
| dependency | [the same covariance selection](Yin_C_F0717_v1.md#planes) | Choose an approximating plane and sample columns for each cell. |
| dependency | [the old projection](Yin_C_F0717_v1.md#old) | Estimate the projected old equation by the noise trace. |
| dependency | [the independent row comparison](Yin_C_F0717_v1.md#cross) | Use the actual receiving maps in the Gaussian comparison. |
| dependency | [the two ordered exterior ranges](Yin_C_F0718_v1.md#exterior) | Allow regular rows only in both exterior ranges. |
| dependency | [the successive recovery](Yin_C_F0718_v1.md#iteration) | Restore the initially exposed sites in the original equation. |
| dependency | [the same initial interval and rank count (7)](Yin_C_F0718_v1.md#buffer) | Use the one-direction rectangle with its full rank cost. |

### Decision ordered-drifts-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:05 |
| status | proved |
| reason | The independent review verifies direction by direction the equality spaces and the integrated rank estimate. The full inputs are recovered using only regular exterior rows. The force estimate uses regular rows, and the prescribed tolerances must precede the choice of the irregular fraction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered equation with site variations](#statement) | Recover both types of evaluations on all sites, with regular rows for the force and a fixed order of the tolerance choices for the prescription. |
| argument | [Two dual systems](#actions) | Prove equality of the one-direction images at a plane with no dimension gain. |
| argument | [Integrated dimension gain](#gain) | Compare planes across the order, then separate a common graph by the moments of the site masks. |
| argument | [Rectangle](#rectangle) | Use the actual bounded equations in the ordered estimate. |
| argument | [Recovery](#exterior) | Restrict the exterior tests to regular output rows. |
| argument | [Applications](#use) | Verify the projection on regular rows, all-input estimate and prescription at the specified tolerances. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular evaluation problem. |
| dependency | [the ordered equation, conventions on bounded products and identities (1)](Yin_C_F0718_v1.md#statement) | Keep the two strict triangle inputs, array preparation and bounded products. |
| dependency | [the polynomial module construction](Yin_C_F0695_v1.md#lists) | Choose uniform generating lists separately for both kinds of products. |
| dependency | [prescribed menus after exposing centers](Yin_C_F0716_v1.md#menus) | Project off only prescribed spaces for each exposed set. |
| dependency | [common direction menus](Yin_C_F0720_v1.md#statement) | Permit common contractions with independently specified directions. |
| dependency | [operator estimate (5)](Yin_C_F0718_v1.md#operator) | Use the sparse minor and homogeneous operator estimate. |
| dependency | [the same identity drives and response assumptions](Yin_C_F0718_v1.md#responses) | Keep all support, nullity and old-data conditions. |
| dependency | [reverse average](Yin_C_F0718_v1.md#reverse) | Weight exchange assignments by the present old marks. |
| dependency | [amplified substitution](Yin_C_F0695_v1.md#orbit) | Intertwine the dual substitutions with right multiplication and use cyclicity of the first observation. |
| dependency | [interval comparison (5)–(6)](Yin_C_F0717_v1.md#argument) | Use projections on ordered cells and an observation appended to the drift. |
| dependency | [directions of translation](Yin_C_F0718_v1.md#first) | Specify the deleted columns and exposure order. |
| dependency | [the cap argument](Yin_C_F0717_v1.md#cap) | Take the large row tests on regular sites opposite the large inputs. |
| dependency | [the same covariance selection](Yin_C_F0717_v1.md#planes) | Choose an approximating plane and sample columns for each cell. |
| dependency | [the old projection](Yin_C_F0717_v1.md#old) | Estimate the projected old equation by the noise trace. |
| dependency | [the independent row comparison](Yin_C_F0717_v1.md#cross) | Use the actual receiving maps in the Gaussian comparison. |
| dependency | [the two ordered exterior ranges](Yin_C_F0718_v1.md#exterior) | Allow regular rows only in both exterior ranges. |
| dependency | [the successive recovery](Yin_C_F0718_v1.md#iteration) | Restore the initially exposed sites in the original equation. |
| dependency | [the same initial interval and rank count (7)](Yin_C_F0718_v1.md#buffer) | Use the one-direction rectangle with its full rank cost. |
| review | [Independent review](../audits/reviews/Yin_R_F0725_v1.md#finding) | Independent review of the ordered drift system, its integrated rank inequality and the two uses of regular sites. |
