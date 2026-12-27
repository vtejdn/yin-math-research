---
author: Yin
---

# Ordered recovery with varying real diagonals and noiseless strict layers

<a id="scope"></a>
## Scope and input conventions

For the [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the [common phase model](../claims/Yin_C_F0722_v1.md#statement) with arbitrary strict flags of \(Q^*,M_z,Q^*\).
The upper entries in letter \(j\) are \(\chi_j X_{j,il}\) for \(i<l\), where \(\chi_j\) is a deterministic unit scalar for that size.
The \(X_j\) are independent real symmetric arrays with independent centered upper entries of variance \(1/n\), zero diagonal and qualitative (L-off).
The actual lower entries are given by Hermitian reflection, and the independent real diagonal data satisfy (D-trunc).
There is no lower bound for either component of \(\chi_j\).
This is a working argument for one prescribed regular spectral level in the probability method.

The [source rank calculation](#rank) and [first transfer](#first) below allow the full range of diagonal masks.
The [return to every interior site](#ends) uses a further condition on the distribution of the normalized diagonal data near the ends of the order.
The [middle-third example](#limitation) shows why the condition is extra.
Other sufficient conditions use [one constant interval](#interior), [a weighted pair of observations](#weighted-pair) or [a small expansion of the drift variation](#ordinary-drift).
For the unrestricted problem the [three normalizations](#all-signs) recover both terminal signs off any prescribed small fraction of sites.
The [example on the physical coefficients](#bad-profile) shows a loss in trying to extend that result by the direct lower bound for each column of the masked equations.
The unrestricted recovery at individual sites and the unrestricted prescription are unresolved.
All the proposed estimates use the original order of the sites.
In particular a rearrangement interlacing the diagonal classes is unavailable here.

Condition on a diagonal path and use the [subsequence reduction](../claims/Yin_C_F0722_v1.md#diagonal).
The initial \(o(n)\) exceptional sites can have reassigned diagonal data for testing the equations.
Use the actual data in the inverse, including on these sites.
Use the [signed reference channels at a common shift](../claims/Yin_C_F0722_v1.md#coefficients).
Write \(N_j\) for \(N_j^{\rm ref}\), \(R=\operatorname{diag}(I,-I)\), and \(N(v)=\sum_j v_j N_j\).
With the reference sign chosen by the larger component, write the physical noises as
\[
           N_j^\sigma=a_j^\sigma(N_j+\sigma P_j),\qquad
           P_j=b_j N_j R,\qquad \sigma=+1,-1.                       \tag{1}
\]
For positive-reference letters \(a_j^\sigma=\Re\chi_j\), \(b_j={\rm i}\Im\chi_j/\Re\chi_j\).
For negative-reference letters \(a_j^\sigma=\sigma{\rm i}\Im\chi_j\), \(b_j=\Re\chi_j/({\rm i}\Im\chi_j)\).
Thus \(|a_j^\sigma|\ge1/\sqrt2,\ |b_j|\le1\).
The sign is positive for a column to the right of the receiving row.
All channel matrices here commute with \(R\).
In particular \(P_j\) in (1) is the phase difference coefficient, distinct from the repeated marker of the comparison.

Let \(t_i\) collect the negative-reference diagonals with the other coordinates zero.
Let \(d_i\) collect the remaining diagonals with zero negative-reference coordinates.
After the permitted reassignments \(\max_i(\|t_i\|+\|d_i\|)\to0\).
Take the [diagonal normalization (1)–(2)](../claims/Yin_C_F0723_v1.md#normalization) without its permutation, with reference \(c\), global directions \(\tau_h\to0\) and bounded masks \(m_i=(\alpha_i,\beta_i)\).
The global empirical second moment of the masks is bounded below by a positive multiple of the identity.
Use \(\alpha_i(t_i-c)=\sum_h\beta_{ih}\tau_h\), with at most a sufficiently small fixed fraction of irregular sites and \(\alpha_i\) bounded below on regular sites.
The coordinates \(\beta_i/\alpha_i\) are bounded on the regular sites.
A change to a regular reference \(s\) replaces \(\beta_i\) by \(\alpha_i M(t_i-s)\), an invertible bounded triangular change.
Here \(M\) is the normalizing map on the affine hull.
Use
\[
         D_i=D(s)+N(d_i)+N(t_i-s)R,\qquad
                         \Gamma_h=N(\tau_h)R .                        \tag{2}
\]
The changes of physical coordinates stay at \(c\).
Write \(D=D(s)\) and
\[
 \mathcal U=D\otimes I+\sum_j N_j\otimes U_j,\qquad
 F=\mathcal U^{-1},\qquad K_{uv,j}=F_{uv}N_j,\quad
      \Omega_{uv,j}=F_{uv}P_j,\quad \Lambda_{uv,h}=F_{uv}\Gamma_h .
\]
Use the usual reference substitution with bounded matrices and inverse on a regular compact, as in the [ordered comparison](../claims/Yin_C_F0726_v1.md#application).
Its inverse blocks carry auxiliary indices \(u,v\).
If all shifts are constant on the retained sites one can use the [one-shift comparison](../claims/Yin_C_F0726_v1.md#limit).
If only the negative-reference shifts are constant the [small variation argument](#ordinary-drift) suffices.

Use the notation \(\phi_i(L)=\sum_\ell\rho_\ell Lx_i^\ell,\ \psi_i(T)=\sum_\ell\rho_\ell T f_i^\ell,\ b_i^{\rm obs}=\phi_i(I)\) for finitely many solution columns and arbitrary rows.
The equations are the ordered ones with drift (2) and physical noises (1).
The first transfer allows the [ordinary sites and translations](../claims/Yin_C_F0726_v1.md#scope) with \(Z\) from the prescribed incident-record menus.
On \(O\) all forces are in the permitted translations plus a sparse support outside the reserve in every channel.
Thus we only need the residual
\(\Delta=\operatorname{dist}(b^{\rm obs}|_J,Z)\).
For the exterior argument use the actual full solutions, as specified [below](#full).
In particular the primary and secondary scalar observations can include the independent probes masked to \(O_1\) among the translations.
For identity drives keep the probes out and use the bounded sparse supports.
The output estimate with probes inside the translations will apply directly to the single sampled tuple.

<a id="lists"></a>
## Three systems of coordinates

For a fixed observation set \(J\) of at least \(\eta n\) sites take the [observed normalization](../claims/Yin_C_F0723_v1.md#words) on a set \(J_0\subseteq J\) of globally regular sites.
Use its masks \((\alpha_i',\beta_i')\) and directions \(\tau'_h\), with \(\Gamma'_h=N(\tau'_h)R\), \(\Lambda'_{uv,h}=F_{uv}\Gamma'_h\).
Keep the option of rebasing at a site \(s\in J_0\) regular also for this normalization, losing at most bounded factors in the mask matrices.
In particular \(\beta_i'/\alpha_i'\) is bounded at the doubly regular sites, and the global coordinates on \(J_0\) are a bounded linear function of the primed coordinates after rebasing.
All the masks on \(J_0\) are evaluated there even when \(\alpha_i'\to0\).
In a second use with nearly all sites observed we will simply take the original masks also for the extra observed equations and \(s=c\).

Use the following three input lists, with the convention that a product of lists denotes all products of their members.

* \(\mathscr B\) consists of the positive words in \(K\), and \(\mathscr R_0=\mathbb C I+\mathscr B\).
* \(\mathscr Y\) consists of words in \(K,\Omega\) with at least one \(\Omega\).
* \(\mathscr Z=\mathscr B\Lambda\mathscr B+\mathscr R_0\Lambda'\mathscr B\) uses only ordinary \(K\)'s besides the displayed marker.

Use spans and the [finite generating lists and quotient norms](../claims/Yin_C_F0695_v1.md#lists) separately for each form, taking blocks of \(F\) as terminal factors.
Thus even when the evaluated spaces intersect, we keep the three systems separate.
Use the complex duals and the restrictions \(x_i,y_i,z_i\) of the row evaluation \(\phi_i\) in this order.
The first system is padded by the [silent scalar](../claims/Yin_C_F0706_v1.md#compact) for the extra observed equations, so the extension of \(x_i\) on the identity is a separate scalar.
The map evaluating at an input word below refers to these quotient dual coordinates.
Right multiplication on rows by \(D,N_j\), following a terminal block, and by \(F_{uv}\) on inputs gives bounded maps on the indicated lists.
In particular each ordinary substitution with coefficients \(D,N_j\) identifies the amplified dual input and terminal spaces isomorphically with both bounds.
These identities and the uniform spanning of the coordinate rows persist in limits along fixed dimensions.
This follows as in the [cyclic dual construction](../claims/Yin_C_F0695_v1.md#orbit), since the coefficient map from each defining list is a coisometry and every further fixed product has bounded expansion.

Here is why it is useful to split off the second list.
Its own unscaled equations can use both \(N_j^\sigma\).
For its extra drift \(N(t_i-s)R\), commute the sign through the intervening factors to cancel one displayed \(\Omega\) sign.
The term becomes a bounded expansion in the first two systems with coefficients \(o(1)\), since it contains a coordinate of \(t_i-s\).
In the third system the same drift is small by cancellation with \(\Lambda\) or \(\Lambda'\).
The phase terms \(P_j\) in the third system are likewise small in the first system by cancellation with this marker, retaining a coefficient \(O(\max_h\|\tau_h\|+\max_h\|\tau'_h\|)\).
The drift \(N(d_i)\) is small in each original system.
All statements about small terms here refer to coefficients in the finite equations.
The terms themselves stay in the equations at finite size, without a bound on the inputs.

Use the [substitution of the last marked factor (9)](../claims/Yin_C_F0723_v1.md#system) in the first equations, multiplying their ordinary part by \(\alpha_i\) and the extra bare equations at observed sites by \(\alpha_i'\).
For \(T\in\mathscr B F\) write \(G_h=T\Gamma_h\), and for a bare terminal \(F_{uv}\) use the primed version.
We may use \(F_{aa}\) in that substitution or any linear combination of blocks with coefficient matrix of trace one and bounded entries.
The reason is that
\[
 F_{ab}D=\delta_{ab}I-\sum_{j,c}(U_j)_{cb}F_{ac}N_j .
\]
Thus using \(F_{aa}+F_{bc}\) for \(b\ne c\) as well permits later recovery of each block by subtraction.
For \(F_{aa}\) the exact formula is
\[
 \begin{split}
 \phi_i(G_h)={}&\psi_i(G_h F_{aa})+
    \sum_{j,b}(U_j)_{ba}\phi_i(G_h F_{ab}N_j)
   -\sum_{j,l\ne i}X_{j,il}\phi_l(G_h F_{aa}N_j^{[i,l]})\\
   &-\phi_i\big(G_h F_{aa}(D_i-D)\big).
 \end{split}                                                          \tag{3}
\]
The last term has small coefficients as above, using \(\mathscr Z\) for \(N(d_i)\).
The \(P_j\) part of each noise on its right has small coefficients in the first list, by the same cancellation.
Copying the translations with the indicated bounded masks and placing the known observed scalar on the right costs the same finite dimension factors as in that proof.
Use the prescribed \(Z\) as a translation there too.
If quotient coordinates are used, test first on linear combinations with bounded list coefficients from a fixed linear right inverse of the generating list.
For the additional bare equations use all bare blocks, whose scalar coordinate is set to zero on the left side.

Consequently, in a compact limit the ordinary systems in the last two components are independent of each other and of \(x\).
The \(y\) equations have the two ordered noises whereas the \(z\) equations have only \(a_j^\sigma N_j\).
After dividing a noise image by \(a_j^\sigma\), its coordinates on \(T\in\mathscr B F\) in the first component are
\[
 \alpha_i\big(x(TN_j)+\sigma y(TP_j)\big)
                 -\sum_h\beta_{ih} z(G_hF_{aa}N_j).                    \tag{4}
\]
The extra bare coordinates use the primed masks and markers.
For the other choice of trace-one combination replace \(F_{aa}\) accordingly.
In particular only one term in (4) changes sign.
The first component drift is the ordinary drift on \(x\) scaled by \(\alpha_i\), with the corresponding \(\beta\) contributions in (3), and likewise in the bare equations.
All of the following dimension arguments concern this limiting system.

<a id="rank"></a>
## A source separated from the observations in the site order

Take a positive fraction \(I\) of sites for additional scalar inputs \(f_i\), disjoint from the retained observations \(J_*\subset J_0\).
The retained observations are to the left or to the right of the interval containing \(I\).
On \(J_*\) assume the primed masks have second moment bounded below, and that on the doubly regular part of \(J_*\) the sign of the edge to \(I\) has squared distance at least \(c n\) from the span of the constant and the primed affine coordinates, for a fixed \(c>0\).
In the use of common masks replace the primed coordinates by the global ones.
The regular part in either case must have a fixed positive fraction, and the global fraction of sites with \(\alpha\) tending to zero must be sufficiently small compared with this fraction and the dimensions.
Assume the global second moment is positive definite with fixed lower bound.
Use the full ordered equation of the three systems, with the extra bare output on \(J_*\), and add \(u_i f_i\) to its ordinary output at each \(i\in I\), for unit vectors \(u_i\) in the joint output space.

For total ordinary input dimension \(d\), the proposed estimate is a lower bound of \(dn+\gamma n\) singular values above \(c_*>0\) for this extended matrix, with fixed constants.
It holds with probability tending to one uniformly for the prescribed data, simultaneously over fixed exponential lists of admissible choices.
The source directions may be specified in advance or be the pointwise normalizations of \(L_i u\) for any common vector \(u\) of fixed dimension and prescribed \(L_i\).
Only nonzero values are normalized on the source sites.
The coefficients and diagonal data of the tests here are given independently of the upper entries.
The predictions and deletions will enter only in using the conclusion.

We prove the rank margin of [the augmented rank argument (4)](../claims/Yin_C_F0726_v1.md#transfer).
In its limiting plane proof use the actual capped mask coordinates, observation and source indicators and, at the sources, the unit vectors as additional compact labels.
The drift includes the source column there.
All row coefficients are uniformly bounded, including at the extra observed output.
Suppose the margin fails.
As in that argument, at almost every limiting point \(i\) the covariance range \(\mathcal G_i\) contains the drift image of its plane \(E_i\), the applicable noise images from almost every other point and both local noise images.
For a noise, the extra input coordinate is ignored.
The integrated range dimension is at most the integral of the input dimensions minus the mass of \(I\).
Write \(E_i^0\) for the part with the extra input zero.
Put \(P_i=E_i^0\cap\{(x,0,0)\}\).

First \(P_i=0\) almost everywhere.
In fact the projection of \(\mathcal G_i\) onto the last two outputs has dimension at least that of the corresponding projection of \(E_i^0\), by their ordinary invertible substitutions.
For this use and below, take the half-sum of the normalized local noise images for the two directions to recover the ordinary substitution on both components.
Where \(\alpha_i>0\), the pure first outputs give at least \(\dim P_i\) additional dimensions.
At a doubly regular observed row, \(P_i\ne0\) gives strict gain.
Indeed equality would make the amplified ordinary substitution onto the amplified first image for this plane.
The inverse on any local noise image then also solves the extra bare equations with scalar zero.
By the extended substitution, its scalar reads every first normalized generator on \(P_i\).
Further actions preserve \(P_i\) and thus all the positive words kill it, a contradiction.
This uses the uniform spanning of the first list, as in the [bare output argument](../claims/Yin_C_F0723_v1.md#gain).
If \(P_i=0\) there but a positive measure of other points have \(P_l\ne0\), an incoming pure first noise image is nonzero.
The two signs in this component are proportional on pure first inputs and the bare and ordinary noise rows together see every positive word.
There is again strict gain.
These gains on the doubly regular observed part exceed the possible loss, at most \(d\) times the small mass at \(\alpha=0\).
This proves the assertion.

It follows that \(\dim\mathcal G_i=\dim E_i^0\) almost everywhere, and the extra projection of \(E_i\) is onto at almost every source site.
Projection from \(\mathcal G_i\) to the last two output components is injective.
Let \(K_i\) be the projection of \(E_i^0\) onto the third input.
The third output image is exactly the joint image of \(K_i\) under its ordinary tuple, of dimension \(\dim K_i\).
Indeed the substitution gives that lower bound and also the complementary lower bound on the part with \(z=0\), by the second substitution and \(P_i=0\).
The same reasoning applies to the joint projection onto the last two components.
Thus their ordinary amplified substitution maps the projected \(E_i^0\) onto the projection of the amplified \(\mathcal G_i\).
Consequently one can apply its inverse to an incoming noise image in any auxiliary position and lift back to \(E_i^0\).
This solves the whole set of amplified equations including the first outputs and any bare coordinates, because the projection on the last two outputs is injective.
For the substitution on the first component use the drift and the half-sums of the normalized noises as above.
The first output rows are evaluated on the lifted inputs, with no division by \(\alpha_i\).

At a doubly regular observation the projection onto the third input alone is injective on \(E_i^0\).
To see this take the part with \(z=0\).
In the first and second systems together the ordinary and difference noises are obtained by sum and difference in (1), with the ordinary first equations and bare equations scaled by their respective nonzero weights.
The same inverse argument with scalar zero gives the rows evaluating \(K,\Omega\) in the first position of a word.
Further normalized actions give all the ordinary positive words and every word containing \(\Omega\), with the latter read in the second system from the first \(\Omega\) onward.
These span the first two lists, so this part vanishes.
In particular projection on the third output alone is injective on the range there.

In fact \(y=0\) on this whole observed plane.
For a local input compare its two normalized noise images.
They agree on the third output and hence agree on all outputs.
This kills the evaluations of each \(T P_j\) on \(y\), for \(T\) in \(\mathscr Y F\), in \(\mathscr B F\) and among the bare blocks.
Apply the ordinary normalized actions repeatedly on this same plane.
On the second input they append \(F_{uv}N_j\) to the evaluation rows.
Taking the last occurrence of \(\Omega\) in a word shows that the entire second list vanishes on \(y\).
The spanning assertion remains true at a limit, by finite expansions.
This conclusion so far is local to the doubly regular observed points.

Now take a source point \(l\) with extra input one and write its other components as \(x,y,z\).
For a letter \(j\) and an auxiliary input position \(v\), send its normalized noise image to almost every point \(i\).
The third component is independent of the direction.
After the substitution just described, the resulting third input columns at auxiliary positions \(u\) are the same at every receiver,
\[
                 z_u(H)=z(H F_{uv}N_j),\qquad z_u\in K_i .             \tag{5}
\]
On the doubly regular observed receivers their second components vanish.
The first components there are common too, say \(x_u^*\).
Indeed the lifts of the same \(z_u\) at any two such points have zero second component.
On sending them to a common doubly regular observed receiver, the normalized noise images have equal third output and hence agree in all coordinates.
Formula (4) and its bare version now show equality of the first coordinates by the positive word spanning test, using both the ordinary and the bare rows.
Here and in these comparisons the full-measure sets can be taken simultaneously for the spaces by testing bases and using Fubini.
The relation for a lift is an equality of linear maps on its allowed image.

At the doubly regular receivers the second equations therefore give \(y(TN_j^\sigma)=0\) for \(T\in\mathscr Y F\) and both signs, since the assumed sign distance ensures two positive sides.
In the ordinary first and extra bare equations divide by the respective nonzero weights.
Every term on substitution of the common columns \((x_u^*,0,z_u)\) is affine in the primed affine coordinates there.
On the incoming side only the term \(\sigma y(TP_j)\) in (4) and its bare counterpart uses the sign.
The sign separation thus gives zero for \(y(TP_j)\) with every ordinary or bare terminal \(T\) too.
Together these tests read every word in the second list by its last factor.
Thus \(y=0\).

It follows that the same columns \((x_u^*,0,z_u)\) solve the amplified equation at almost every receiver, including the unobserved ones.
The second component is zero by invertibility of its substitution on the zero incoming second image.
The first component agrees with the observed one by sending these lifts to a common doubly regular observed receiver as before.
On \(J_*\), the first and bare equations now hold even at zero limiting primed weight.
For the ordinary equations multiply by \(\alpha_i'/\alpha_i\) on \(J_*\) and express the global coordinates relative to \(s\) using the primed ones.
This operation is bounded at the globally regular sites of \(J_*\).
For the common-mask case just retain the ordinary equations as written.
Full second moment separates the constant and marked coefficients.
The constant coefficients in the first and bare equations are the unperturbed extended substitution for \(x\) on the incoming noise, with the scalar set to zero.
Thus \(x(K_{uv,j})=0\) and
\[
                        x_u^*(L)=x(L F_{uv}N_j)
\]
on the ordinary list.
The coefficients of the primed variations in the bare equations give
\(z(F_{ab}\Gamma'_h F_{uv}N_j)=0\).
On the whole set of receivers separate the global mask coefficients in the ordinary equations by their full second moment.
This gives \(z(T\Gamma_h F_{uv}N_j)=0\) for all \(T\in\mathscr B F\).
The cancellation here is exactly the [three-term substitution after (9)](../claims/Yin_C_F0723_v1.md#gain), since both the ordinary substitution and the third noise after normalization use \(N_j\).
For other trace-one combinations take the linear combination of that identity before passing to the limit.
The formulas hold for the evaluated rows with the stated list bounds.

For completeness the same argument applies to each of the common lifted inputs \((x_u^*,0,z_u)\) to append further ordinary factors.
They lie in \(E_i^0\) at almost every point.
One may send such an input from almost any one point to all other points, since its second component vanishes and the normalized images are independent of sign.
The lifted columns again have second component zero, and the first components agree at every receiver by the same comparison on the observed portion.
Consequently the two constant and marked conclusions just obtained iterate for all fixed word lengths.
They annihilate the full positive list on \(x\) and the full third list on \(z\).
For the terms with a nonempty prefix before \(\Lambda'\), use the bounded change from primed to global directions.
We have proved \(x=y=z=0\) for the source input with extra coordinate one.

The same proof applied to any member of \(E_l^0\) at a source point \(l\) gives the same conclusion.
It uses only the incoming images from \(l\) on the other points and their signs.
Thus \(E_l^0=0\) and \(\mathcal G_l=0\) almost everywhere in \(I\).
The nonzero unit column of the extra drift on that set is impossible.
This proves the required rank margin.

<a id="rectangle"></a>
## Passing the margin to the matrix and selecting the cut

The [Gaussian rows and old projection](../claims/Yin_C_F0726_v1.md#transfer) now prove the stated singular count.
Use input cells split by source membership, and prescribed drift and receiving noise maps at each row.
In the covariance lower bound these maps are constant for that receiving site over each other input interval.
The factors on the old scalar triangles are bounded block diagonal receiving maps, so the truncation dimensions and projected norm bounds are unchanged as in the [ordered variation proof](../claims/Yin_C_F0721_v1.md#rectangle).
The within-interval squared Hilbert–Schmidt cost after deletion of large entries is still \(O(n/k)\) for \(k\) intervals.
The conditional count uses the same clipped near-kernel vector from the surplus dimension after adjoining the independent Gaussian rows.
Only the full-sample common bounds on the letters and the Gaussian matrix are imposed outside that conditional count.

A fixed-accuracy net over the profiles \(L_i u/\|L_i u\|\) costs only a polynomial for the full list of sites.
Indeed use a fixed finite fine net of unit vectors in the realification of the common target space.
Select a nearest net point on the sphere by comparing real scalar products with \(L_i u\).
Over all sites this uses \(O(n)\) real linear forms in the fixed dimension of \(u\).
Their sign patterns, ties included, are polynomially many by the [hyperplane argument](../claims/Yin_C_F0401_v1.md#linear), or by counting the faces in each intersection of an independent sublist.
Choose one admissible profile per pattern.
The operator error is bounded by the maximum pointwise error and the required accuracy is chosen after the singular threshold.
This proves the simultaneous assertion without introducing an independent vector parameter at each site.

Here is a cut satisfying the hypotheses used in the proof.
Choose \(J_0\) as above, still with a fixed positive fraction of doubly regular points.
Use more than \(r+2\) gaps separating successive groups of doubly regular points of fixed positive fractions in their site order, keeping a further fixed positive fraction in each gap.
The vectors which are \(+1\) on the groups before a gap and \(-1\) on the groups after it have a Gram matrix divided by \(n\) bounded below uniformly.
Indeed restrictions to the successive groups give independent columns by differences, with each group having a positive lower weight.
Projection off the span of the constant and the primed coordinates leaves squared norm at least \(c n\) for at least one such vector, by summing squared norms.
Within that gap choose a short interval containing a fixed positive fraction of the doubly regular points, by subdividing into boundedly many intervals.
The interval length as a fraction of \(n\) can be taken arbitrarily small at this step.
Delete it from \(J_0\) to form \(J_*\), preserving its primed moment bound by boundedness.
Use the doubly regular points within the interval as the candidate source set.
Any fixed positive subfraction still has the prescribed sign separation on the observed groups.
Rebasing at any of its doubly regular sites preserves the affine span used for that separation.

<a id="first"></a>
## First transfer with arbitrary masks

For the three systems let the fresh profile of a column site \(l\) outside the source interval, for one color, be the vector of all its actual noise contributions at row \(i\) of the interval, without the scalar \(X_{j,il}\).
Use all the terms of (3) including the small ones.
It has form \(L_i u_{jl}\), where \(u_{jl}\) has fixed dimension and the maps \(L_i\) are prescribed.
In particular one can stack the unweighted channel values and all coefficients of their mask products.
There is just one sign on these rows for this column.
Use \((\log n)^{3/2}=h\).

Choose a candidate source site in the interval with the following property.
For every affine linear functional of the global mask coordinates evaluated at the chosen site, at least \(\kappa n\) of the candidate rows have evaluation of modulus at least a constant times that modulus, for some \(\kappa>0\).
Such a site is supplied by the [selection argument for (2)](../claims/Yin_C_F0726_v1.md#interpolation) on the vectors \((1,\alpha_i,\beta_i)\), with a single vector per site.
The property also controls vector norms by composing with a norming functional.
It is preserved by the change of reference.
Use its shift as \(s\) in the preceding proof.
For \(i\) in this interval the noise profiles on the ordinary rows are affine in these masks.
At the chosen site the \(\beta\)'s are zero and \(\alpha\) is bounded below.

Outside fewer than any prescribed fixed positive fraction of column sites, the value of every such fresh profile at the chosen site is bounded by \(e^{80h}\Delta\), with probability tending to one.
The exceptions can include the \(o(n)\) exposed centers.
To prove this, if there are too many violations on one side, rescale so that a fixed positive fraction exceed one and \(\Delta\le e^{-80h}\).
Choose one color if necessary, retaining that property.
Apply the [row interpolation selection](../claims/Yin_C_F0726_v1.md#interpolation) to the lists \(u_{jl}\) on this side with the seminorm of the profile at the chosen site.
This gives a small positive fraction \(U\) of fresh columns and a direction \(u\) satisfying the two counts, with normalized profile seminorm one.
Retain as \(I\) the subset of at least \(\kappa n\) rows where \(\|L_i u\|\) is bounded below by the indicated constant.
The singular count just proved applies with the individual unit profiles \(L_i u/\|L_i u\|\).

Exactly as in the [ordered old variable argument](../claims/Yin_C_F0726_v1.md#most), give the inputs on \(U\) their own variables on rows outside \(I\), and use the fresh vector lists with their common lift on \(I\).
Fix all the discrete sets, including \(I,U,T\), the observation and the exposed centers before conditioning on the old data.
Give the incident columns of deletions, translations, sparse forces and prediction space their prescribed slots, retaining the sparse sites in the domain.
Their dimensions and the cost of the old rows and columns deleted for this test are \(O(|U|+|T|+|S|)+o(n)\).
All choices are taken without conditioning on a successful selection or on the omission rule.
By choosing these fractions small, the independent corrected row count exceeds the old variable count by at least \(\gamma n/2\).
A scalar correction in the normalized source direction is implemented by division by \(\|L_i u\|\), costing a bounded factor.
Thus the [coordinate correction and interpolation proof](../claims/Yin_C_F0726_v1.md#interpolation) gives a contradiction.
The normalized profiles themselves are only used to guarantee such corrections.
The equations for the final pivot count still use the original \(L_i\), and the lift from a coordinate projection on the fresh span is a common matrix of parameters.
Their pivot determinants have degree \(O(n)\) in those parameters.
This also gives the zero-error assertion by rescaling.
The same proof works with any seminorm which guarantees the indicated positive fraction of rows with profile norm bounded below.
All count and rank requirements are imposed for the first transfer with the source fraction fixed before the exceptional fraction is chosen.

We obtain in particular the following conclusion with the original arbitrary mask data.
Outside the short source interval, for a word using only \(K,\Omega\) with at least two letters whose last noise has the sign from the interval to the column, the observation of that word is bounded by \(C e^{80h}\Delta\) with the same exceptional fraction.
More precisely the last factor is \(F_{ab}N_j^\sigma\) and the prefix is any positive word.
Use the first component of the profile at the chosen site if the prefix is ordinary, and the second component if it contains \(\Omega\).
Convert the earlier ordered noises by (1).

If the final color has already appeared in an ordered word of this kind, either sign of its last occurrence is available.
When the two signs agree use the [two-occurrence identity (6)](../claims/Yin_C_F0726_v1.md#most) switching the last in both terms.
For opposite signs exchange the signs of those occurrences, leaving the product unchanged by the commuting phase multipliers.
Thus for any fixed sufficiently long positive word, a prefix ending at its first repeated color is controlled on nearly all sites, on both sides of the short interval.
Earlier normalized letters in a reference word can be expanded as bounded linear combinations of the two ordered letters before this operation.
One can prescribe the missed fraction in advance, choosing the short interval sufficiently small.
In particular expand \(e_s=e_s^{g+2}\) in its positive ordinary expression at \(s\), where \(e_s\) is the transported [moving active selector](../claims/Yin_C_F0694_v1.md#selectors).
For each term use the prefix ending at its first repeated color.
Write these prefixes as \(A\).
With the original rows multiplied by \(A\) the same physical equations have a small observation on nearly all the sites.
There is no new dependence of any of the physical forces on the random columns.
Their permitted supports and translations in each channel are unchanged.
This is the first transfer even when the global second moment is obtained mostly at sites with very large normalized shifts.

<a id="ends"></a>
## Additional hypothesis for the return to individual sites

For the remaining argument assume a deterministic normalization of the retained shifts on the conditional path with
\[
           t_i-c=\sum_h v_{ih}\tau_h,\qquad
           \sup_i\|v_i\|\le C,\qquad \max_h\|\tau_h\|\to0 .
\]
Use \(m_i=(1,v_i)\), so the global scale has \(\alpha_i=1\).
Assume that on each fixed positive-length subinterval of some fixed small left and right end neighborhoods the sum of \(m_i m_i^{\mathsf T}\), divided by \(n\), is bounded below by a positive multiple of the identity for all sufficiently large \(n\).
The constant can depend on the subinterval.
It suffices to have this condition on the finitely many subdivisions used at each stage of the argument.
There is no lower bound for the sizes of the individual shift directions in physical coordinates.
The positive-reference diagonals have only the original smallness requirement.
In particular they do not have to occur at a comparable scale.

Use two reserved intervals \(A_L,A_R\) at the ends as in [the one-shift proof](../claims/Yin_C_F0726_v1.md#scope).
Fix their common relative length \(a>0\) temporarily.
At this stage take the small missed fraction in the first transfer sufficiently small compared with the moment bounds in the needed subdivisions of these intervals.
For a row multiplied by one prefix \(A\), use the nearly full observation in the rank and transfer proof with \(s=c\) and the common masks also on the extra observed rows.
The same test applies directly with the original row if the original observation is already nearly full.
On either end use an inner subinterval for the candidate source rows.
There are observed subintervals on both sides of it in this same end, each retaining a lower covariance bound after the allowed omissions.
This gives the sign separation directly, since a single affine functional cannot approximate opposite constants with small error on two sets with these bounds.
Keep the lower covariance also on the candidate interval.
For the seminorm of a profile take the norm of its entire vector of affine coefficients in \(m_i\).
The lower moment bound and boundedness of the masks give the required positive fraction for each vector-valued profile.
There is no need to change the reference in this second use.

Use \(\mathscr R\) for the unital algebra of the two ordered lists at \(c\), \(e=e_c\), and let \(K_j^\sigma=F(N_j^\sigma\otimes I)\), \(\Lambda_h=F(\Gamma_h\otimes I)\) at amplified order.
In expressions with a single \(\Lambda\) between two spaces use individual blocks of that matrix with free auxiliary indices.
Use the list
\[
 \mathcal L=
      \mathscr R e\mathscr R+
      \mathscr R\Lambda\mathscr R e\mathscr R+
      \sum_{j,h,\sigma,u,v}\mathscr R e\mathscr R
                         [\Lambda_h K_j^\sigma]_{uv}\mathscr R .      \tag{6}
\]
Only the last type uses a contraction, retaining the sum of internal indices.
For all \(L\) on this list take the coordinates
\[
  \phi_l(L[K_j^\sigma]_{uv}),\qquad
  \phi_l(L[\Lambda_h K_j^\sigma]_{uv}).                                \tag{7}
\]
Here and below the notation for the observation uses whichever row is in this second test.
Use finite generating lists in all these forms and include every needed bounded expression by the uniform polynomial expansions.
The list is closed with bounded coefficients under right multiplication by either kind of block in (7).
When there are two \(\Gamma\)'s their signs cancel, retaining \(e\).

For each fixed small fraction the second transfer gives (7) off fewer than that fraction of sites, for \(\sigma=+\) on the complement of \(A_L\) and \(\sigma=-\) on the complement of \(A_R\).
The bound is \(e^{C h}\) times the original observation residual, absorbing the first transfer and the factor \(\sqrt n\) for the new observation.
To verify this, an ordinary positive prefix in the first component gives its terminal ordered noise value and the \(G_h F_{aa}N_j^\sigma\) values separately by the affine coefficients of (3).
Use also \(F_{aa}+F_{bc}\) there to obtain all required inverse blocks with independent indices after \(G_h\).
A prefix containing \(\Omega\) gives the terminal value by the second component.
An additional \(\Gamma\) paired with an \(\Omega\) reduces to ordinary or phase words, keeping the terminal ordered noise unchanged.
A single \(\Gamma\) with at least one ordinary generator after it in the prefix gives the third component, since the primed and global directions now coincide.
The remaining possibility of a single \(\Gamma\) just before the terminal inverse block uses the affine coefficients just obtained.
Expanding a spare copy of \(e\) gives positive prefixes whenever needed.
These cases also show why one need not invert a family of numerical word values.
All small terms at finite size in the coefficient matrices of (3) have been retained, so the affine coefficients give the actual ordered products.

<a id="full"></a>
## Elimination on a reserved interval with bounded coordinates

For this step use the physical equations on all sites, with translations independent of the upper entries, the probe columns masked on both reserved intervals, and sparse forces supported away from them.
In particular the unbounded inputs on subsequently omitted sites are the same actual solution columns as elsewhere.
On initial exceptional sites one may have completely untested equations.
There is no arbitrary independent selection of a different omitted-column coefficient for every tested word.
This distinction is important in the accumulation below.
On restriction to \(O\) all these data satisfy the first-transfer hypotheses because both triangular column ranges of the omissions are admitted there.

Use the maximum \(v_l^*\) of the absolute values in (7) for the applicable signs at site \(l\), including on omissions.
For the left end let \(E=A_L^c\).
Use the auxiliary substitution at \(c\) with minus noises alone, as in the [end equations for a single shift](../claims/Yin_C_F0726_v1.md#ends), with inverse \(F^-\) and auxiliary matrices \(U_j^-\).
The list (6) and its coordinates (7) have bounded conversions in both directions under this change, preserving the last sign in (7).
Indeed for a contracted block expand
\[
 F^-(\Gamma_h\otimes I)F^-(N_j^\sigma\otimes I)
\]
using the ordinary change of substitution on the first inverse.
For the second use the inverse difference formula with a first inverse \(F\) on the left of the difference.
This gives either the original contracted product or a contracted product followed by further ordinary factors, the last still with the prescribed sign.
The reverse conversion uses the same argument.
For the list through \(e\) keep the same \(e\) and its bounded positive expression in either substitution.
The marked but uncontracted term before \(e\) admits the ordinary change of blocks directly.
Products containing two markers have ordinary expansions as above.

In this paragraph use the minus substitution in every block, suppressing the superscript on \(F^-\).
Put \(B_i=F(N(t_i-c)R\otimes I)\).
Test the physical equation at \(i\in A_L\) by \(L[(I-B_i)F]_{bc}\).
Using [the squared drift cancellation (12)](../claims/Yin_C_F0723_v1.md#exterior), its drift is the sum of
\[
 \delta_{bc}\phi_i(L),\qquad
 -\sum_{j,t}(U_j^-)_{tc}\phi_i(L[(I-B_i)K_j^-]_{bt}),\qquad
 -\phi_i(L[B_i^2]_{bc})+\phi_i(L[(I-B_i)F(N(d_i)\otimes I)]_{bc}).
                                                                         \tag{8}
\]
The middle term is controlled on the left end by the minus values of (7).
The final two terms are sums of appended blocks with coefficients tending to zero.
For \(B_i^2\) commute the two signs together and express both remaining noises in the ordered alphabet.
For \(N(d_i)\) the same ordinary expansion applies, retaining the possible contracted marker in front of the noise.
The last appended noise in each term can be taken to be a single ordered letter, either in an ordinary block or as the last letter of a contracted block.
All intervening prefixes still belong to (6).
The off-diagonal terms going to a column \(l\) are
\[
       X_{j,il}\left(\phi_l(L[K_j^\sigma]_{bc})
              -\sum_h v_{ih}\phi_l(L[\Lambda_h K_j^\sigma]_{bc})\right),
                              \qquad \sigma=[i,l].                      \tag{9}
\]

Start with a root for which the first term of (8) vanishes or \(L\) ends in a minus after its retained \(e\), possibly in a contracted block.
In (9) retain the contributions of all \(l\in E\) as coefficients times the exterior entries and put the minus terms on the left end among the controlled values.
For every remaining plus child on the left end solve recursively by (8)–(9) on its own site, choosing a diagonal inverse block for that step.
Use the same rule for a plus child coming from a small term of (8).
If the last plus color has already occurred among the appended plus children on that branch, switch that last occurrence to minus by [the two-occurrence relation](../claims/Yin_C_F0726_v1.md#most).
The intermediate contracted sums create no problem because the same phase multiplier commutes through all their summands.
Even on a branch which uses small terms, each further elimination records one more distinct plus color or terminates.
Thus at most \(g\) successive internal edges precede an exterior entry.
At the initial exceptional sites equations may be used with arbitrary row errors supported there.

Here is the leading part of the resulting exterior coefficient map.
For this description omit just the last two small terms of (8).
Write \(U_j\) for the strict upper triangle of \(X_j\) on \(A_L\), \(D_0=I\) and \(D_h\) for multiplication there by \(-v_{ih}\) for \(h>0\), using \(D_h\) only in this description of scalar operators.
A term ending at exterior color \(j\) has the scalar matrix before \(X_{j,A_L,E}\) of the form
\[
            D_{h_0}U_{j_1}D_{h_1}U_{j_2}\cdots U_{j_k}D_{h_k},
                         \qquad 0\le k\le g,                           \tag{10}
\]
with a possible overall sign.
The indices \(h=0\) and \(h>0\) correspond to the ordinary and contracted alternatives in (9).
Given these indices and the color sequence for a fixed equation, there is only one contribution for that exterior color since one diagonal block is chosen per branch.

Take a finite collection of roots and choices sufficient to express all the exterior plus values of (7) by the leading coefficients in (10), with bounded expansions.
To verify this, work first with a word in the allowed block alphabet.
Insert enough extra positive copies of the retained \(e\) that at least \(g+1\) terminal letters of ordinary or contracted blocks follow it before the very last letter.
For a marker before that selector the whole earlier product can be left unchanged.
Choose the last minus after the selector as the possible root ending, making one if necessary by the two-occurrence relation before the last letter.
If the subsequent plus run before the last has a repeated color, move the last minus to the right by switching the later repeat, alone or with the earlier one.
In every term the final letter keeps its sign and the run preceding it eventually has distinct colors.
In that run including the final block start the root at the last off-diagonal block index if one exists, so \(\delta_{bc}=0\).
Otherwise start at the first block after the last minus.
Follow the indicated diagonal blocks thereafter, retaining the chosen contracted or ordinary branch at each step.
The required term occurs in (10) even if the final color is itself repeated.
This proves the assertion, including when a minus at the end of the root product is in a contracted block.

Restore the two small terms of (8).
Every additional exterior term has a product of the form (10) with further bounded diagonal multipliers inserted, at least one of which tends uniformly to zero.
For example \(B_i^2\) uses two entries of \(t_i-c\), and the \(N(d_i)\) term uses an entry of \(d_i\), possibly with an additional \(v_{ih}\).
Use these actual scalar entries as the small diagonal multipliers.
All remaining channel coefficients have bounded expansions independent of the row and can be placed in the exterior input coefficients.
The resulting finite list of scalar operators is prescribed by the diagonal data and the end triangles alone, independently of the level, the row tests and any chosen prefixes.
It can be enlarged to cover all branch choices of the bounded depths.
At each exterior site the norm of the vector of all additional coefficients over the root collection is bounded by a fixed constant times the norm of the vector of all leading coefficients.
Indeed the additional coefficients use only (7) with the same final plus sign, and the leading collection recovers every such term on the finite lists.
This is a pointwise inequality for the actual solution columns, even at sites which will be omitted.

<a id="weights"></a>
## The rank test for the scalar operators

For a fixed end width \(a\), any unit linear combination of the distinct matrices (10) has at least \(c_a n\) singular values above \(c_a>0\), simultaneously with probability tending to one.
Use the [truncation and path proof of (8)](../claims/Yin_C_F0726_v1.md#polynomial).
For equal lengths and equal colors the expected Gram form before normalization by \(n\) is, up to \(o(n)\),
\[
 n^{-k}\!\sum_{i_0<\cdots<i_k\ \text{in }A_L}
        \left|\sum_{h_0,\ldots,h_k}
              c_{h_0\ldots h_k}
               \prod_{b=0}^k m'_{i_b,h_b}\right|^2,\qquad
                            m'_i=(1,-v_i).
\]
Here the prime denotes a sign change for this formula only.
The reason is that two increasing paths without singleton colored edges must coincide, and each lost variance at one edge has at most \(n^{k-1}\) completions.
For \(k=0\) this is the diagonal Gram form with no variance factors.
Restrict to \(k+1\) fixed disjoint consecutive subintervals of the end, one per vertex.
The resulting tensor product of the second moment matrices gives a lower bound \(c n\sum |c_{h_0\ldots h_k}|^2\) by the hypothesis.
All other pairs of lengths or color sequences have zero expectation.
The variance and fourth product counts in that proof still apply by boundedness of the deterministic multipliers.
For the extra terms with a uniformly small multiplier the normalized squared Hilbert–Schmidt norm tends to zero on the truncated letters.
Returning to the original letters in all these finitely many products costs an arbitrarily small fixed rank fraction and a norm error tending to zero by the same rank decomposition.
Consequently the same rank conclusion, with decreased constants, holds for a combination whose leading vector has norm one and whose additional coefficient vector has any fixed norm bound.

Apply [the exterior interpolation proof (9)](../claims/Yin_C_F0726_v1.md#polynomial) to this enlarged list.
For fixed supports of size \(O(m)\), \(m=\lfloor\theta n\rfloor\) with sufficiently small fixed \(\theta\), use all the rows in \(A_L\).
Allow arbitrary inputs on those exterior supports and an old translation space of dimension \(O(m)+o(n)\).
If at least \(c' m\) exterior sites have some color with leading norm at least \(c'>0\) and additional norm bounded by a fixed multiple of its leading norm, then the scalar output norm exceeds \(e^{-60h}\) simultaneously with probability tending to one.
In the selection of a direction for the [two counts (2)](../claims/Yin_C_F0726_v1.md#interpolation), designate just those vectors at those sites.
The dimension-drop and diagonal-dominance arguments on the whole lists preserve a designated vector with both bounds.
Normalize by its leading norm.
This gives the required rank for correcting the output along that direction.
All the other variables have the same order of count and degrees as there since the scalar matrices are old.
For several root equations use the test on each one separately.
The relative bound on the joint vector implies such a bound in at least one root and color having a largest leading norm, changing the constant by at most a fixed dimension factor.

Use this argument also on the right, reversing the order and using the other substitution.
For each support \(F_0\) extend the old spaces \(D_{F_0}\) of [the nested omission construction](../claims/Yin_C_F0726_v1.md#omission) as follows.
On an end include the independent translations there and the coordinates on \(F_0\) in that end, with their images by all products of the scalar end triangles and diagonal multipliers occurring in the recursion, including the final controlled terms of (8)–(9).
These lists have fixed length, the dimensions are \(O(|F_0|)+o(n)\) and the spaces are nested.
They use no exterior entries.
In particular arbitrary errors on omitted rows in the end can be included.
The exterior coefficients on omitted columns keep their actual pointwise leading and additional bounds.

The order-statistic conclusion of that construction now holds for the joint leading vector in the finitely many equations, on exterior sites outside the current omissions, requiring the pointwise relative inequality above on all exterior coefficients including the omitted ones.
Here are the changes in the accumulation.
Use the disjoint violating supports up to the same first crossing, retain one end with a fixed multiple of \(m\) in total order, and combine the violations by independent circular Gaussian weights after normalization.
At each selected site let \(s^2\) be the total leading variance in all equations and colors.
It is at least one, and the total additional variance is at most \(C s^2\) by the pointwise inequalities and independence of the weights.
A coordinate of the leading vector has variance at least a fixed multiple of \(s^2\).
Consequently with probability at least a fixed positive constant the leading norm is at least \(c s\) and the additional norm is at most \(C' s\), by the scalar Gaussian law and Markov's inequality.
By the deterministic linear upper count on the union of supports and expectation, a fixed positive fraction of the selected sites satisfy both bounds with positive probability.
On some fixed root and color a fixed fraction therefore satisfies the conditions of the preceding interpolation test.
The expected squared norm of the combined output is \(O(m)e^{-140h}\), contradicting that test.
The joint spatial test can be defined measurably by feasibility of the finite real polynomial equalities and inequalities with coefficients determined by the reserved records, or by compact exhaustion of bounded coefficient domains with the strict failure margin bounded away from zero.
Select the first admissible \(T\) in fixed order.
Its construction must keep the indicated relative bound also on former violating sites which are now omitted.
Using the full physical columns supplies exactly that property.

Take the initially unrecovered set of size at most \(m\) in the second transfer and iterate this joint exterior bound as in [the one-shift iteration](../claims/Yin_C_F0726_v1.md#omission).
For clarity, at each step leave all omitted and unrecovered exterior coefficients in the joint test and include the controlled but unknown contributions on the end in the nested space.
The rest is bounded by a polynomial times the previous error using bounded degree, \(\|X_{j,\pm}\|\le n^3\) and the coordinate expansions.
For each of the two ends take order \(\lceil |B|/4\rceil\) on the remaining set \(B\), with the usual support allowance \(4l\) at order \(l\).
Outside the union of the two exceptions the leading coefficients bound the entire applicable list (7).
Thus at least half the sites are recovered, with cost \(n^C e^{70h}\) per step.
This yields
\[
          \|v^*|_O\|\le e^{C(\log n)^{5/2}}\Delta .                    \tag{11}
\]
The bound does not require the omitted sites themselves to satisfy (11).

<a id="comparison"></a>
## The two exterior factors and the starred comparison

On \(O_1=O\setminus(A_L\cup A_R)\), (11) controls every \(L\) in (6).
Expand one spare copy of the active selector into positive factors and remove the last ordinary factor as in the [last noise argument](../claims/Yin_C_F0695_v1.md#lists).
For a final contracted marker use the second coordinate of (7) itself.
Testing the original equation on \(O_1\) by the blocks of \(L(I-B_i)F\), now with the reference substitution, gives the same estimate up to a polynomial for these terminal forces modulo the enlarged translations.
Indeed the drift in (8) uses the bounded coordinates on \(O_1\), and the noises from the two ends seen there have precisely the retained signs.
The actual omitted columns contribute only their triangular column ranges and their multiples by the bounded masks.
Use the space on \(O_1\) spanned by the independent translations and omitted ranges with these multipliers, of dimension \(o(n)\).

Use the [paired algebra at the comparison center](../claims/Yin_C_F0722_v1.md#algebra) with noises \(N_j^\pm,\Gamma_h\), writing \(\mathscr A_c\) for the normalized input corner on \(e\).
Its elements have bounded expansions using at most one marker \(\Lambda\) between two selectors, by cancellation of pairs of signs.
For a first observation on \(J\), the exterior factor recovered on \(O_1\) is
\[
                       e_s e A',\qquad A'\in\mathscr A_c              \tag{12}
\]
with a common choice of the site value \(s\) for all terms.
Indeed in each term of \(e_s\) keep its first repeated prefix as the new row in the second transfer.
All its remaining factors are ordinary \(s\)-words.
Convert these to \(c\)-words by the [inverse substitution expansion](../claims/Yin_C_F0723_v1.md#independent).
Every surviving single marker from that tail is before the next retained \(e\).
A marker in \(A'\) is also before the final selector.
Two markers cancel in pairs.
This gives a sum of the forms (6) after the repeated prefix and proves (12).
There are at most \(n\) possible factors \(e_s e\), prescribed from the diagonal data before the probes, even if the choice of the observation group uses the probes.
All are \(e+o(1)\), and \(e e_s e\) has bounded expansion in \(\mathscr A_c\).
Use for the latter assertion the same inverse expansion and the bounded coordinates of \(s-c\).
This replaces the initial multiplier (15) in the signed calculation.

For identity drives take observations on nearly all sites directly in the second transfer.
The terminal-force estimate after (11) reads the constant coefficient of \(L F_{ab}\) for each primary axis with the [tuple of primary leaves](../claims/Yin_C_F0723_v1.md#identity).
Indeed the displayed terminal forces there are affine in \(v_i\) with the actual scalar drive weights.
Use \(r+1\) pools of primary leaves so that any tuple has uniformly invertible mask matrix.
They can be chosen in a fixed positive-length interval of the right neighborhood by its moment bound and the [pool argument](../claims/Yin_C_F0723_v1.md#normalization).
Keep the primary centers before those leaves.
Also reserve disjoint positive intervals for secondary centers and leaves in the increasing order of that cut.
All four groups stay at fixed positive distances from both endpoints.
This last property, rather than the specific middle half, is all that the two small buffers in the response count require.
The projection off the enlarged translations on bounded supports in these pools has the required stretch after losing only \(o(n)\) further available sites, by the coordinate trace bound.
The group weights on the two orientations are the same \(\bar d_l\) from the [common-phase drive calculation](../claims/Yin_C_F0722_v1.md#prescription) with modulus at least \(1/(3n)\).
Using disjoint supports including one full tuple per axis gives the identity test on \(\mathcal L F\) with cost \(e^{C(\log n)^{5/2}}\).

For interpolation of the prescribed response there is a further distinction concerning the size of the observation set.
The second transfer, used alone, requires a nearly full observation and gives a directional count on some fixed positive fraction of sites.
The two ordered buffers instead require the count separately inside each short interval carrying the appropriate sign.
This is available as follows.
One needs to see every target image on an appropriate side without imposing an extra left factor on that image.

For each required middle map \(K\) of the [two-marker expansion](../claims/Yin_C_F0722_v1.md#algebra) use the affine target \(K(i)\) of the [signed drift correction (16)](../claims/Yin_C_F0723_v1.md#identity) at the secondary center.
In the present formulas choose its auxiliary block convention so that
\[
 K(i)=[(I-B_i)\mathcal P]_{uv},
              \qquad \mathcal P_{rs}\in e\mathscr R e\mathscr R F ,
\]
taking a separate term per needed block, with \(\mathcal P\) supported on one block if desired.
All coefficient images \(D_i K(i),N_j^\sigma K(i)\) are bounded sums of positive noise images of \(\mathcal L F\).
This follows from the same calculation using \(I-B_i^2\), the first noise calculation for ordinary products through \(e\), and the ordinary expansion of \(N(d_i)\).
The term with a single initial \(\Lambda\) before \(e\) is included in (6).
This image expansion uses the full list with its original left end.
We obtain the directional count for it on the needed sides as follows.

<a id="buffers"></a>
## Counting on the buffers by selecting the leaf shifts

To force a count on the **left** buffer alone, let the observed set be that buffer minus fewer than a fixed small fraction of its sites.
Choose the buffer as a fixed interval adjacent to the left endpoint before choosing the smaller reserved width \(a\).
It has the full mask moment, and in the rank proof the bare masks can thus be taken equal to the global ones with \(s=c\).
A source subinterval inside the buffer with observed groups on both sides gives (5) there and reads the full affine coefficients of (3).
For the direction from the buffer to its complement this first use gives all plus coordinates (7) with an arbitrary prefix in (6), on all but a small fraction of the sites to its right.
It also gives both signs on words ending with a repeated color, including to the left of the source interval.
To obtain the second source near the other endpoint without changing the product requested at the drive, one must retain the leading part of each word.

In detail, for any target in (6) whose marker, if any, is after a sufficiently long ordinary prefix, take the first repeated prefix and use the nearly global observation as before, now at \(s=c\).
For a single marker before that prefix, expand spare copies of the subsequent selector, and choose a first repeated **ordinary** color after the marker.
The long prefix through this repeat is likewise tested in the first use at \(c\).
Indeed the third system now uses the common masks, hence allows a marker in the very first slot.
When the prefix also contains \(\Omega\), cancel its sign with the marker, retaining the final ordered noise and using the first two systems.
The two-occurrence relation may be applied before this cancellation.
Consequently every target containing a selector can use a first repeated prefix including any earlier marker.
Keep another copy of that selector for (6) after the cut in the word.
This proves the terminal-force test for the full \(\mathcal L F\) on this observation group.
Use the same argument for the right buffer.
No site-dependent leading multiplier is used in either identity test.

The apparent dependence of the buffer width on the interpolation tolerance is resolved by the following order.
Use the three fixed pools other than the tuple leaves and the fixed tuple pools first.
Choose the successful count tolerance, the failing fraction, degree and then the two small buffer widths as in the [ordered count with two buffers](../claims/Yin_C_F0726_v1.md#uses).
Fix finitely many positive subintervals inside each buffer, leaving room on either side of the source and retaining the moment bounds there.
Now take a sufficiently small fixed missing fraction in each buffer.
One can choose the source interval in the buffer as short as needed for a nearly global observation for each repeated prefix.
For this last use it suffices to leave the needed observation sets on either side of each subsequent source interval.
In particular place the first buffer source a positive distance from its endpoint, so it avoids both much smaller reserved intervals.
The second sources are inside those smaller ends.
Thus the almost-everywhere bound for the repeated prefix need only supply observations on the two reserved intervals for this use.
At each stage the exceptions and the removed sites can be made smaller than their required moment bounds by taking the switching fraction small after the interval choices.

The contradiction on a buffer with too few large sites now gives that buffer's own positive fraction of large values for the tested noise.
For a row testing the prescribed coefficient images choose a maximizing sign and letter by their bounded expansions on the noise images.
Use the left buffer for a maximizing minus and the right buffer for a maximizing plus.
The fraction can depend on the previously fixed buffer widths, as permitted by the [uniform table test](../claims/Yin_C_F0626_v1.md#adaptive).
Discard sparse functionals on the **combined** column span with a proportion smaller than this lower count divided by twice the stacked dimension.
The same exact complementary equations, interpolation rank gap and reverse average as in the two-buffer argument apply.
The old targets depend affinely on the bounded diagonal data and the two extra rows at the leaves remain old.
The image and error lists have fixed length.
The simultaneous full nullity bound follows as in the [ordered coefficient calculation](../claims/Yin_C_F0722_v1.md#coefficients) on the original letters, using triangularity for the noiseless factors too.
The prescription cost is \(e^{129(\log n)^3}\).

<a id="probe"></a>
## One point and the resulting directions

For the primary and secondary row observations use one Gaussian probe tuple, masked on the reserved sets and included among the translations.
In the primary selection the full selected rows bound every tested scalar on a fixed positive fraction as in the [one-level selection](../claims/Yin_C_F0723_v1.md#incidence).
Formula (12) thus supplies the primary row representations on \(O_1\) for all the required actions at one common index \(s_R\).
For the secondary leaf prediction take the common direction index \(i_0\) of the [common contraction estimate](../claims/Yin_C_F0720_v1.md#statement), using the affine target \(K(i)\) and the [two weights of the oblique resolvent identity](../claims/Yin_C_F0711_v1.md#phase).
The prediction is for all the labels at the same member.
For every row \(\Theta\) in the [probe argument](../claims/Yin_C_F0720_v1.md#probe), at that tuple the physical force lies in our translations.
Formula (12) therefore bounds the transformed scalar directly by \(e^{C(\log n)^{5/2}}\) times the distance of its observed vector to the predicted space.
This is exactly the bound on \(\mathcal Y_{\Theta,H}\omega\) needed after (7) there, now obtained without a singular-value filter for arbitrary inputs.
Only the multiplication on the left by the selected row and the multilinear coefficient test remain there.
All \(s_L,s_R,i_0\) use site values from polynomial lists fixed independently of the Gaussian probes.
Thus the conditional test of the multilinear polynomials still applies, imposing its success on the original samples before positive sections.
The identity drives and their projection conditions did not require these probes.

In the notation of the [signed incidence and comparison](../claims/Yin_C_F0723_v1.md#incidence), the available contractions use \(H_s=e_s e\), with the repeated oblique marker of the [reference factorization](../claims/Yin_C_F0711_v1.md#reference) in place of its signed noise.
For each letter and multilinear test the three indices are common across the terms.
The modified sum differs by \(o(1)\) from the invertible active map at \(c\).
Between the two selectors each shifted multiplier has a bounded expansion in the augmented algebra at \(c\), by the change of substitution and cancellation of pairs of signs.
The same holds for the middle correction at \(i_0\).
The corner inverse of the composition with the unmodified reverse thus has a bounded expansion by its characteristic polynomial.
This gives the same right multiplication recovering each prescribed direction, including the separate expansion of the flipped direction.
All estimates use the original unit balls and the indicated exponents are absorbed by \(e^{o(n/(\log n)^6)}\).
This provides candidate inputs for the physical comparison under the additional end hypothesis.
The positive sections, area argument and final passage to centered limits would still have to be checked as one application.

<a id="limitation"></a>
## Boundary of this argument

The extra hypothesis at the ends is substantive.
For example choose a negative-reference letter with a fixed oblique phase, and take its deterministic diagonal equal to \(1/\sqrt n\) on the middle third and zero elsewhere.
Use any independent centered real upper law of variance \(1/n\) under (L-off), with that phase, and zero diagonals for the other letters.
This satisfies (D-trunc).
One can include a separate purely imaginary skew-symmetric letter of odd sizes as a direct denominator summand, with zero diagonal and semicircular free value, and a scalar identity summand for a noiseless strict factor.
For instance use the direct sum of those two summands as \(Q\), with a nonconstant affine output block involving the oblique letter.
The alternating summand is singular at every odd size and its free value is injective.
The variation can also enter the realization through an upper off-diagonal block of \(Q\), preserving its diagonal factors and odd singularity.
Every affine normalization retaining the two diagonal values has rank-one mask moment on each short end interval, whereas the mask space has dimension two.
Even the \(k=0\) test in (10) fails on a nonzero mask combination there.
This refutes the extra end requirement as a consequence of the array assumptions.
It gives no failure of the actual spectral conclusion.
For the unrestricted problem one still needs to return from order-separated observations to the individual sites and to prescribe the needed response with the actual locations of the diagonal variations.

<a id="interior"></a>
## A second choice of the observed interval

The middle-third example defeats the end moment condition but can itself be treated by a different localization.
In this part assume only that some consecutive interval \(B\) of at least \(\delta n\) sites has a common value \(c\) of the negative-reference shift vector outside \(o(n)\) exceptional sites.
These sites can be reassigned in the equations with their original data kept in the inverse.
Use an interval of fixed positive lower fraction along a conditional subsequence.
The positive-reference diagonals and all diagonals outside \(B\) can be arbitrary under (D-trunc).
In particular no bounded global normalization or moment bound on either end of the original order is used.
The [global normalization](../claims/Yin_C_F0723_v1.md#normalization) can use \(c\) as regular reference, since its atom has macroscopic size and the irregular fraction can be chosen smaller.
Keep the global scale small enough for each required first rank test, later passing to decreasing tolerances as in the [signed comparison](../claims/Yin_C_F0723_v1.md#limits).

The problem is that an exterior site before \(B\) sends only minus coefficients into \(B\) and a site after \(B\) only plus coefficients.
The following choice of the active selector permits either direction at the last position.

<a id="selector"></a>
### Ending every selector word with a repeated color

Use the ordinary signed reference generators at zero shift in the [fixed channels](../claims/Yin_C_F0694_v1.md#selectors).
There exists a sum \(W\) of input words, each ending in a normalized noise with its color also occurring earlier, whose active diagonal blocks are all identities.
To see this take simple representatives of the active strict types, counting equivalent copies only once.
On a representative the stacked normalized positive generators \(G_j\) are injective, including the auxiliary indices in the letter label here.
For every \(G_j\) choose a matrix \(C_j\) with \(G_j C_j G_j=G_j\) and choose \(L_j\) with \(\sum_j L_j G_j=I\).
Use the [simultaneous density and left multiplication argument](../claims/Yin_C_F0643_v1.md#actions) on these representatives for the two sets of matrices, lifting them by normalized words.
This gives \(W=\sum_j L_j G_j C_j G_j\) with the required diagonal blocks.
At amplified order the used auxiliary units can be retained between factors and individual blocks taken at the end.
The normalized generators may equivalently be taken as all \(F_{uv}N_j\) on channels, by the auxiliary matrix units in the [substitution spaces](../claims/Yin_C_F0653_v1.md#flip).
If a simultaneous calculation uses the algebraic closure, the prescription of the diagonal identities is a linear system in coefficients of the resulting words with the repeated last color, so it descends to the fixed field.
All choices use the usual regular compact exclusions.

Let \(e_0(s)\) be the original moving selector at a small shift \(s\) and evaluate the word \(W\) at that shift.
In the corner of \(e_0(s)\) the matrix \(e_0(s)W(s)e_0(s)\) is invertible with bounded polynomial inverse there, since the diagonal blocks on the active positions tend to identity.
Set
\[
 e_s=(e_0(s)W(s)e_0(s))^{-1}_{e_0(s)}\,e_0(s)W(s).                     \tag{13}
\]
Then \(e_s e_0(s)=e_0(s)\), \(e_0(s)e_s=e_s\), and \(e_s^2=e_s\).
Its diagonal blocks are the original ones.
It has the required terminal representation because its final factor is \(W(s)\).
The pure-channel change at \(c\) is the same formula
\(S=e_c P+(I-e_c)(I-P)\), \(B'=\Phi(S)\), with \(P\) the original numerical active projection.
Both changes are triangular with identity diagonal blocks even though their limits need not themselves be identity.
Use these fixed changes on every site and transport \(e_s\) to these coordinates, writing \(e=e_c\).
Input words transform by similarity, so the repeated-color property persists.
Also \(e_s=e+o(1)\) uniformly as both shifts tend to zero.
The individual corner memberships in the [fixed space calculation](../claims/Yin_C_F0694_v1.md#fixed) use only the individual algebra memberships and triangular changes.
For the [marked sum and reverse](../claims/Yin_C_F0694_v1.md#words), lift the original multipliers between the new selectors in their respective spaces.
The joint diagonal blocks of the marked products and of the reverse are unchanged at zero by triangularity and the identical selector blocks.
Thus the resulting two maps are invertible on the corners and the inverse correction still uses the characteristic polynomial there.
The oblique scalar on the reverse orientation is unchanged on each designated class, as in the [oblique factorization](../claims/Yin_C_F0711_v1.md#reference).
All these changes are given by bounded rational formulas of fixed degree.
This records the change in the initial selector rather than assuming a prescribed projection already has such a word expression.

<a id="local"></a>
### Restoration from two small intervals within the constant part

Put both reserved intervals inside \(B\), taking the first and last \(\lfloor a n\rfloor\) sites of \(B\), with \(a\) small.
Primary and secondary pools are in the part of \(B\) strictly between them, with a fixed positive margin for the two buffers below.
As before \(O_1=O\setminus(A_L\cup A_R)\) still includes the sites outside \(B\).
Use the first transfer with general observations and the new \(e_s\).
Now the whole of \(\phi_i(e_s)\) is bounded off the short source interval and an arbitrarily small further fraction by the final repeated color of each word.
Take these missed fractions sufficiently small to permit the two subsequent tests on the reserved intervals.
Use \(\rho_\ell e_s\) as the new rows.
For the ordinary choice \(s=c\) on \(B\), the additional observed directions have dimension zero, with \(\alpha'=1\).
The global masks still have positive moment on the full array.
The third list in the rank proof is \(\mathscr B\Lambda\mathscr B\).
There is only the constant coordinate on the observed portion of \(B\), so two positive groups in \(B\) either side of the source interval suffice for the sign separation.
On the candidates in \(B\), \(\beta_i=0\) and \(\alpha_i\) is bounded below.

Use the rank transfer separately within the two reserved intervals, using a middle subinterval of each as additional sources.
For
\[
          L\in\mathcal L_B=\mathscr R e\mathscr R
                         +\mathscr B\Lambda\mathscr R e\mathscr R,
\]
enlarge the second term to allow a positive ordered prefix in place of the ordinary positive prefix.
When that prefix contains \(\Omega\), the signs cancel and the word is already ordinary or in the phase list.
Use as coordinates just \(\phi_l(L[K_j^\sigma]_{uv})\) for the applicable last sign.
The preceding rank tests control them outside an arbitrarily small fixed fraction on each side exterior to the respective interval.
Indeed the third system sees every term with an internal marker from this list, expanding a spare selector after that marker if needed.
All receiving weights \(\beta_i\) in these two tests are zero.
The two transfer signs are the actual signs to each interval.
The desired maximum at a site \(l\) includes plus if \(l\) is after \(A_L\), and minus if \(l\) is before \(A_R\).
Inside \(A_L\) it includes minus and inside \(A_R\) plus.
Thus both are included between the intervals.

Use the same exterior elimination as in (8)–(11) on \(A_L\), now with \(B_i=0\), retaining \(N(d_i)\) as a small term.
There are no contracted children.
The list \(\mathcal L_B\) is closed under appending ordinary ordered factors and has the bounded conversions under the change to the minus substitution.
Each occurrence of a marker before \(e\) keeps its positive prefix.
For exterior columns after \(A_L\) use the plus values in (9) and for exterior columns before it use the minus values.
The scalar arrays on the exterior rectangle are independent real entries in either order, and the inputs incorporate the applicable sign.
In obtaining each leading coefficient in (10), the very last exterior letter can now have either prescribed sign.
Indeed the root and the preceding distinct run of plus letters were chosen using only the positions **before** the last letter.
Thus all coefficients needed on either exterior side are recovered by the same finite collection of roots, with the appropriate sign for that side.
The polynomial estimate now uses just the unweighted increasing paths and the small terms from \(N(d_i)\).
The joint omission and iteration apply verbatim, using the true omitted values as before.
Reverse the construction on \(A_R\).
This gives (11) for this maximum.

Every desired input multiplier \(A'\) supported on the active corner in the enlarged algebra has an ordinary expansion or a single marker between selectors, hence belongs to \(\mathcal L_B\).
Its final factor \(e\) has the repeated terminal representation just proved.
In using the two-occurrence relation keep a preceding separate selector, available by idempotence.
Thus the last noise can be arranged with whichever of the two signs is measured at \(l\), including points outside \(B\).
This gives (12) throughout \(O_1\).
For a terminal force estimate one needs the original equation only at the sites of \(B\) between the two intervals.
There every input from outside \(B\) uses the sign just recovered.
The drift is the common one plus an ordinary small term, and omitted columns are admitted as translations.
The resulting norm bound modulo those translations holds for \(\mathscr R e\mathscr R F\) on these central sites in \(B\).

<a id="local-response"></a>
### Different fresh spans on the three row sets

The identity drives can now be single grouped exchanges inside \(B\) with the usual reciprocal scalar weights.
Use the terminal-force estimate on their supports with the projection condition there.
For a row small on a positive fraction of either buffer inside \(B\), first use the rank transfer on that observation with \(s=c\) and no primed directions.
In a product through \(e\) keep two copies of \(e\), using the first copy and its entire preceding ordinary word as a repeated prefix.
It has the same repeated final color.
Consequently the second observation is available on essentially all sites, by the same short-interval choice as before.
Keep the second copy for the restoration.
This gives the identity-drive test for all of \(\mathscr R e\mathscr R F\) on either buffer, with no change of the leading factor and no tuple of additional leaf shifts.
The targets are the constant reference middle maps \(K\) of the oblique factorization.
At a corrected secondary site the drift images are bounded sums of the two kinds of noise images of that ordinary through list, including the positive-reference additions \(N(d_i)\).
On a row before the left buffer the correction uses just plus images, and on a row after the right buffer just minus images.

For clarity take the left and right buffers of the [two-buffer count](../claims/Yin_C_F0726_v1.md#uses) **inside** \(B\), one on each side of all the marked pools and with widths fixed before the smaller end intervals.
Use both buffers as omitted rows in that count, retaining all other rows of \(O\).
The rows split into those before, between and after the buffers.
A row before them sees only plus images of the cross columns in both buffers.
A row between them sees minus on the left and plus on the right, and a row after them sees only minus.
Use separate spans \(W_b\) of the indicated noise images in the three cases.
Keep one common column set by discarding a sparse functional on any of the three spans whenever available.
Each such step drops at least one of the dimensions and none increases.
Use the bound \(3D'\) on the total number of drops and the respective lower counts from the two buffer tests.
The first fresh count applies on each surviving span, and the second applies to all correction images needed on that row set, since the directions tested there are available on at least one entire buffer.
For example on the first row set only the plus images of the correction targets are needed, because every corrected site is between the buffers.

If the three dimensions are \(r_b\) and the old row counts \(n_b\), use the complementary projection with kernel \(W_b\) row by row.
The projection is onto its chosen output space.
The [full nullity calculation](../claims/Yin_C_F0696_v1.md#count) now gives the lower rank
\[
               \sum_b (D'-r_b)n_b -D'(|T|+|U|)-o(n)
\]
for the complementary equations in the old variables, where \(U\) is the union of the retained cross columns.
All designated target directions disappear exactly.
The corrected-site count therefore leaves at most \(\sum_b r_b n_b-\gamma n\) old variables for a fixed positive gap after paying for both omitted row intervals.
In [the interpolation argument](../claims/Yin_C_F0696_v1.md#interpolation) use \(M_b=\binom{L+r_b}{r_b}\) copies on row set \(b\), using one copy for dimension zero.
Take a common good set and count Hamming-separated words as there, losing at most \(3\delta' n\max_b\log M_b+O(n)\) in logarithmic count.
The leading lower term is \(\sum_b n_b\log M_b\), whereas the old parameters cost at most \((\sum_b r_b n_b-\gamma n)\log L+O(n)\).
Choose \(3\delta'D'<\gamma/2\), then the degree, then the small buffer widths.
The separate coordinate projections, fresh parameters and table tests incur only the fixed threefold factor.
The remaining choice of observation fractions and stages is unchanged.
Both extra leaves lie on old rows and all the marked positions are inside the buffers' common middle region, so the reverse average has the same proof.
This gives the single-level prescription in this second regime.

The resulting pointwise contraction uses (12), the constant targets at \(c\) and the same probe argument as above.
The normalization and cut choices are compatible for each fixed probability tolerance.
Take the fixed positive pools within \(B\) first, then the section and reverse counts, buffer widths and the observation tolerances.
Use the global normalization with sufficiently small irregular fraction for the original rank test and the buffer tests.
For the subsequent very short reserved source rows in \(B\), take the extra bare observations also on the rest of the nearly full observed part of \(B\).
Its positive mass for the rank proof can be fixed independently of the reserved widths.
The sign separation only needs a positive mass on both sides at that stage.
Take the switching fraction and initial omissions after the rank thresholds.
On the ultimate compression exclude the irregular sites for the global scale, as in the [diagonal center argument](../claims/Yin_C_F0723_v1.md#comparison).
This excludes a vanishing fraction on a sufficiently slow sequence of tolerances and keeps the global normalized diagonal factors bounded there.
The common-shift comparison on the chosen interval still uses the actual inverse on all sites.
This second candidate covers the middle-third example above and leaves open deterministic diagonal paths with no such interval and no suitable end moments.

<a id="weighted-pair"></a>
## An alternative using a weighted pair of observations

There is another regime with no location hypothesis on the diagonal variations.
Use the global normalization of (2) with arbitrarily small fixed irregular-fraction allowances, without any control on the arrangement of the masks.
Put
\[
           p_*=\max\big(\max_j |b_j|,\ \max_h\|\tau_h\|\big).
\]
If this is zero use the [small variation argument](#ordinary-drift).
Suppose along a conditional subsequence at each required tolerance the normalized data have limits, and on every active simple representative some matrix in the list
\[
       (b_j/p_*)N_j,\qquad N(\tau_h/p_*)                                \tag{14}
\]
has nonzero limiting diagonal block at generic level.
Use the signed reference classes and the bounded field charts away from the finite additional exclusions for these nonzero entries.
Here the channels at zero shifts are used for the limiting test.
The choice may vary with the type and the positive lower bounds may depend on the fixed tolerance.
This condition requires no lower bound for \(p_*\) itself.
For example if each active simple type sees an oblique color with phase bounded away from both axes, it applies with arbitrary diagonals on all the letters.
It also allows \(p_*\to0\) when the dominant normalized variation is seen in (14).
Only the nonconstant types in the middle are tested.
This is a sufficient condition for the estimates below, distinct from an assumption of noise on every layer.

### Obtaining two observations

Use the construction of the [selector with a repeated final color](#selector) with the following modification to \(W\).
Require in addition that each summand has an earlier normalized generator made from (14), separate from the repeated final pair.
Indeed on a fixed simple representative a nonzero matrix in (14) has some nonzero normalized generator by the invertible substitution.
The full matrix algebra is spanned by left and right multiples of that generator, by using its nonzero entry and matrix units.
Use this to prescribe the \(L_j\)'s in the construction of \(W\).
Lift the multipliers by the same simultaneous density argument, setting unwanted types to zero.
Use the limiting prescriptions as words on the current system with the current coefficients in (14).
The active diagonal blocks tend to identity, giving the same bounded corner inverse.
Represent any \(N(v)\) in (14) as the corresponding linear combination of ordinary coefficients.
The earlier carrier remains a specified factor in each expression before that expansion.
Call the resulting selector \(e_s^\sharp\) and for the moment keep the usual active selector \(e=e_c\) in the physical coordinates of the comparison.

Both \(e_s^\sharp\) and \(p_* R e_s^\sharp\) have bounded expressions usable in the first transfer with a repeated final letter.
For the latter move \(p_*R\) to the specified earlier factor in the final \(W\).
For a phase coefficient this gives \(P_j\), and for a diagonal direction it gives \(\Gamma_h\).
In the latter case the marker has an ordinary positive prefix from the selector and an ordinary positive suffix before the last noise.
The third system in the first transfer therefore reads the marked expression.
To change the last sign, first apply the two-occurrence relation to the repeated pair at the end.
If this introduces a phase difference term in an earlier ordinary factor, cancel its sign with that of the marker, keeping the terminal ordered noise.
This is also valid when the earlier coefficient is \(P_j\), by the second system.
Consequently, for any ordinary input word \(L_s\) at \(s\), on nearly all sites we have the two bounds
\[
   \left|\phi_i(L_s e_s^\sharp)\right|
       +p_*\left|\phi_i(R L_s e_s^\sharp)\right|
                       \le e^{C h}\Delta .                            \tag{15}
\]
Choose the same \(s\) for the finite lists in this argument.
Use \(s\) regular at the global scale.
The threshold of the first observation and all support allowances are as in [the first transfer](#first).
No inverse on the small factor \(p_*\) has been taken.

<a id="pair-rank"></a>
### The rank test for a pair

Apply the following second test to the rows multiplied by \(L_s e_s^\sharp\), suppressing that multiplier in the notation.
We now have both the original observation and its companion, with rows multiplied by \(p_* R\), small on nearly all sites.
Choose \(s=c\) in this second test, using \(\Lambda'=\Lambda\).
If \(p_*\) stays bounded below, the two observations immediately separate the two physical orientations by adding and subtracting the second divided by \(p_*\).
Then the [one-orientation product estimate](../claims/Yin_C_F0695_v1.md#statement) applies on each of \(W,\bar W\), using the [common preparation](../claims/Yin_C_F0680_v1.md#statement).
On either orientation individually the drift shifts are ordinary combinations of its noises, so all input and terminal expressions used below are bounded in its original lists by the substitution change.
The two probe observations have no remaining predicted space after (15).
The identity drives also use the zero extra-space case there.

Consider the remaining subsequences \(p_*\to0\).
Use the positive ordinary and third systems above, replacing the phase system \(y\) by a second copy of the positive ordinary system,
\[
                     y_i(L)=p_*\phi_i(RL)\qquad(L\in\mathscr B).
\]
Include its bare equations with scalar prescribed by the second observation.
Keep this copy unscaled, and use the original global masks for the first ordinary and first bare equations.
Use the same third system \(\mathscr R_0\Lambda\mathscr B\) and (3) on the first equations.
The second system has additional drift \(p_*R N(t_i-c)R\), giving small coefficients on the first system by (2).
Its ordinary diagonal correction is small too.
The normalized pair of ordinary noise images before the first mask is applied is given by the scalar matrix
\[
          S_j^\sigma=
          \begin{pmatrix}1&\sigma b_j/p_*\\
                          \sigma p_* b_j&1\end{pmatrix} .              \tag{16}
\]
Both it and its inverse are uniformly bounded, since \(b_j\) is purely imaginary.
In the compact limit the second system therefore has ordinary signed noises alone, independently of the first and third systems.
In (4) replace \(y(TP_j)\) by \((b_j/p_*)y(TN_j)\).
The same rule applies in the bare outputs.
The third equations and all the remaining terms of the first equations have the earlier limits.

The source rank test now works for **any** disjoint source set of a prescribed positive lower fraction, with no sign separation or order condition relative to the observations.
Keep a sufficiently large fraction of regular observations and the full global mask moment for the first system.
To verify this, use the [plane argument](#rank).
The pure first part vanishes by exactly the same projection gain on regular observations, since the lower left entry of (16) tends to zero.
At equality the projection onto the last two outputs is injective on the range and the projected substitution is an isomorphism as before.
At an observed point, the second bare outputs apply also to that projected substitution.
Indeed the second system is independent and its bare rows are unscaled.
Apply the inverse to a normalized local noise image and recover all ordinary generators on \(y\) from its forced zero scalar.
Further applications give the whole positive list there.
Thus \(y=0\) on the observed planes, and sending any other input to one such observation gives \(y=0\) everywhere, including at the extra source inputs.
For the latter implication use both the ordinary and bare second rows on the receiver, whose joint action on the positive list is injective for either sign.
Now the normalized images of the other components have no sign dependence.
The common lifts in (5), the first scalar calculation and the separation of constant and marked coefficients work with the common masks on the nearly full observed set.
They force \(x=z=0\) on every source input, giving the same contradiction to its unit drift column.
This proves the rank test by the same Gaussian augmentation.

### All signs of the second transfer

Partition the sites into sufficiently short consecutive intervals of fixed positive lengths.
For sites \(l\) in one interval, test fresh profiles on its complement.
The complement has the full mask moment with a fixed lower bound.
Each row of the complement sees the same sign for all the fresh columns in this interval.
The direction can change from row to row, as allowed in [the normalized profile argument](#first).
For the interpolation one needs to reserve observations outside the actual chosen source rows.
The full moment and bounded masks give a positive fraction of rows with signal at least a fixed multiple of its tested size, as shown next.
After choosing a witness direction keep just a sufficiently small fixed positive fraction of these rows as the source set \(I\) and remove them from the nearly full observations.
The remaining moment bound and the regular count persist.
All set choices can be made in the exponential menu.

For the bounded generating tests \(T\in\mathscr B F\) write
\[
 x_{Tj}=\phi_l(TN_j),\qquad y_{Tj}=p_*\phi_l(RTN_j),\qquad
 z_{Thj}=\phi_l(T\Gamma_h F_{aa}N_j).
\]
Include the other trace-one combinations separately.
Also use \(z_{T'j}=\phi_l(T'N_j)\) for \(T'\in\mathscr Z F\).
In the first two outputs the normalized profiles at row \(i\) are
\[
 \begin{split}
  &\alpha_i(x_{Tj}+\sigma(b_j/p_*) y_{Tj})
        -\sum_h\beta_{ih} z_{Thj}+o(1)\,\mathcal O_l,\\
  &y_{Tj}+\sigma p_* b_j x_{Tj},
 \end{split}
\]
and the third output gives \(z_{T'j}+o(1)\,\mathcal O_l\).
Here \(\mathcal O_l\) denotes the maximum of the ordinary \(x_{Tj}\) over the lists.
In these estimates \(o(1)\,\mathcal O_l\) bounds actual linear combinations with small coefficients on that same finite list.
Indeed each extra phase term in a product containing \(\Gamma_h\) cancels the sign, producing an ordinary positive prefix followed by \(N_j\) with coefficients \(O(|b_j|\|\tau_h\|)\).
The ordinary terminal expansions on this list preserve the indicated bounds.
The exact expressions, with all such terms, are used in the test.

Normalize the maximum of the displayed input coordinates to one.
If the second coefficients are bounded below for any letter, their image is large on the entire complement for large \(n\).
The same holds for the third outputs.
Otherwise their sizes can be made as small as a prescribed fixed tolerance in arguing by contradiction, and the moment lower bound on \((\alpha,\beta)\) gives a positive fraction of large first images for some \(T,j\).
All constants can be fixed in this order since the normalized weights are bounded.
In the selection for (2) of the row interpolation take the seminorm of the entire finite coordinate list **per color**, using a maximizing color on each designated site.
All error terms above are bounded using ordinary coordinates of that same final color.
Thus for the designated vector in the fresh list we have a positive fraction of large rows, also when the first and third terms use different tests chosen in advance.
Equivalently one may use all finitely many trace-one substitutions as separate rank tests with the same argument for their respective coordinates.
The positive fractions depend on the fixed tolerance and not on the number of large sites needed for the selection.
This gives simultaneous bounds off any small fixed fraction by the first transfer for every displayed coordinate.

Apply this to (6)–(7) with the ordinary alphabet \(K\) alone, using both the original and weighted rows.
Use the constant coefficient and the recovered marked coefficients for a last marker followed by one generator.
An earlier marker with a positive suffix is in \(\mathscr Z\).
On multiplying a marked term by \(p_* R\) its sign cancels, leaving bounded ordinary products.
Consequently the entire list (7) for **ordinary** terminal noises and its companion are controlled off the small fraction.
This conclusion includes the products starting with a marker before an active selector, using the common masks in the additional equations.

<a id="pair-exterior"></a>
### Exterior recovery and prescribed responses without any order hypothesis on the masks

Use the two [masked terminal equations (10)–(12)](../claims/Yin_C_F0723_v1.md#exterior), one for each of the two row evaluations, based on \(F\) at \(c\).
The deterministic drift terms have bounded expressions in the just described coordinates by that calculation and the ordinary expansion of \(N(d_i)\).
For a fixed letter and terminal row let \(w_{jh}(l)\) be the column pair of the quantities in (7) and their weighted companions, with ordinary terminal noise and with the minus sign on marked entries absorbed.
The scalar noise contributions at row \(i\) are exactly
\[
      \sum_{j,l\ne i}X_{j,il}\, a_j^{[i,l]} S_j^{[i,l]}
                                     \sum_{h=0}^r m_{ih}w_{jh}(l).      \tag{17}
\]
The bounded inverse of (16) is the reason that the site order does not cost a direction.

Take a deterministic reserve with positive mask covariance at each fixed stage, by sampling the finitely many pools in the [mask construction](../claims/Yin_C_F0723_v1.md#normalization) in their given proportions.
Use the original site order in (17) regardless of the positions of those sampled rows.
The [exterior estimate with masks](../claims/Yin_C_F0723_v1.md#iteration) applies to (17).
Indeed one input site with stacked squared norm at least one has, on a positive fraction of those reserve rows, a coefficient with norm bounded below.
The moment bound proves this before (16), and the uniformly bounded inverses and \(|a_j^\sigma|\ge1/\sqrt2\) give it afterwards.
The copied-row tests use fixed linear forms on the pair coordinates, with the appropriate sign for each site.
Use the larger of the two output components when selecting the scalar test at each row, keeping the test support and the choice of component fixed before copying that row.
The simultaneous count costs at most an extra fixed exponential by the choices of these components.
Equivalently keep a fixed positive fraction using one of the two components and apply the scalar count there.
The [clipped marginal estimates on each triangle](../claims/Yin_C_F0717_v1.md#cap) control the leakage term there, since (16) and the bounded masks use only finitely many diagonal multiples of each triangle.
The omitted columns in both orders with the mask multiples are allowed, and the exteriors and their sums of witnesses use the same coefficient maps (16) independent of the level.
For different supports the prescribed stack is the same.
The variable sign does not double an entry because each unordered pair meets a copied row in just one orientation.
This gives a common \(T\) and the all-site estimate by the same iteration, still with cost at most \(e^{C(\log n)^{5/2}}\) including the first transfers.
No placement of the masks near the ends was used.

It remains to identify the resulting actions and the source coefficients.
The single and weighted estimates are both available after the prefix \(L_s e_s^\sharp\) in (15) and through an ordinary selector at \(c\).
Changing an ordinary input word at \(c\) to one at \(s\) gives a bounded sum of ordinary \(s\)-words and \(p_*R\) times such words.
Indeed the displacement \(s-c\) is \(O(p_*)\) at these regular sites by (14) and the normalization.
Use the characteristic polynomial expansion of the substitution ratio, moving the signs together.
In each odd term retain one factor \(p_*\).
The same conversion works for an already weighted word since \((p_*R)^2=p_*^2 I\).
It follows that in place of \(L_s\) one may take every ordinary word at \(c\), or its weighted version.
Between two \(e\)'s the factor \(e_s^\sharp\) can be removed by right multiplication with \((e e_s^\sharp e)^{-1}_e\).
This inverse is bounded by the characteristic polynomial since the active diagonal blocks are identities and the matrices are uniformly bounded triangular matrices there.
Its expansion uses the same ordinary and weighted algebra at \(c\).
More explicitly for any ordinary input words \(L,G\),
\[
             L e G=(L e)e_s^\sharp e (e e_s^\sharp e)^{-1}_e e G .
\]
The prefix on the right is covered by (15) and the part after \(e_s^\sharp\) is through the ordinary selector, with bounded ordinary and weighted terms.
This applies also with an extra terminal \(F_{ab}\), and to bounded weighted versions.
Every direction of the augmented active algebra lies in these lists since \(b_j/p_*\) and \(\tau_h/p_*\) are bounded.
In particular the full desired actions at the comparison center are recovered on the masked probe tuple.

For the alternative member take \(r+1\) primary leaf pools meeting the [mask tuple condition](../claims/Yin_C_F0723_v1.md#identity).
They can be required to lie after a fixed positive fraction of initial sites by discarding a sufficiently short initial segment compared with their sizes.
Reserve primary centers in that segment and further positive disjoint sets for the secondary center and leaf cut with centers before leaves.
Use only regular secondary centers, as in the two-scale choice below.
The small reserve and the projection exclusions do not deplete any of these fixed pools.
The masked force estimate on the actual disjoint drives gives the constant terminal row coefficients for both members of the pair by the same tuple inversion.
It works for observations on any prescribed positive fraction after applying the first transfer and (15), with the original first normalization chosen sufficiently small for that fraction.

In this argument use the unmodified middle map \(K\) of the oblique factorization at \(c\).
For a regular center the images \(D_i K\) and the two ordered noise images of \(K\) all have bounded expansions in **minus** images of ordinary and weighted terminal products through the selector.
Indeed the drift at \(c\) uses the [ordinary first-noise inclusion](../claims/Yin_C_F0695_v1.md#lists), the positive diagonal part uses ordinary noises and the negative variation uses coefficients \(O(p_*)\) on the reversed-sign noises.
The conversion to minus alone follows from (16), also for simultaneous ordinary and weighted outputs.
The argument gives the same inclusion with plus alone.
Use the finite lists of all such images on the two signs, keeping all entries even if some are dependent or zero.
More precisely let \(\mathcal U^\sigma\) be the images by the \(\mathbb N_j^\sigma\) of ordinary and weighted terminal products through the selector in individual axes, with the repeated left actions of [the response calculation](../claims/Yin_C_F0718_v1.md#responses).
The required correction images belong to each of their spans separately with bounded coefficients.
The identity estimate gives, for each sign, every scalar row \(\lambda\), and all but fewer than \(n/32\) sites,
\[
      \max_j|\lambda\mathbb N_j^\sigma x_l|\ge
              e^{-2(\log n)^3}\max_{u\in\mathcal U^\sigma}|\lambda u|.
                                                                         \tag{18}
\]
Indeed use the small sites as observations with the row composed with a maximizing noise, arguing as in (6) there.
For a positive maximum, at least \(n/32\) small sites would bound that maximum by itself times
\(C\sqrt n\exp(C(\log n)^{5/2}-2(\log n)^3)\).
This is a contradiction for large \(n\).
The fixed observation fraction in (18) can be used before choosing the preliminary masks.

<a id="pair-response"></a>
### Two small sets of cross columns

The use of a fixed fraction in (18) allows primary tuple pools of arbitrarily small fixed sizes and avoids a dependence of their sizes on the later interpolation degree.
Fix a preliminary irregular-fraction allowance small enough for (18), in particular for the observed rank argument on \(n/32\) sites, and use that normalization in the identity test.
The first missed fraction in (15) may be taken arbitrarily small after this choice.
For its second transfer use the same preliminary normalization.
Choose the preliminary tuple pools and the primary and secondary cuts as above.
The secondary centers can use a fixed part of the middle half, since the total irregular fraction is small and the other pools can be thinned.
Use the common reference at the two scales as in the [choice of \(c\)](../claims/Yin_C_F0723_v1.md#limits), with secondary centers regular at both scales.
The final scale may be chosen later.
No lower bound on the preliminary scale relative to the final one is needed.

For a fixed tolerance of failures use a sufficiently small fixed \(\tau>0\) in the [selection and correction at failing sites](../claims/Yin_C_F0696_v1.md#rectangle).
Take \(\lfloor\tau n\rfloor\) such sites and remove them with all their extra supports from eligibility as cross columns, at a total cost less than \(n/32\).
Also remove the sparse supports and the omitted sites.
Use the candidate columns in the first quarter for minus, and in the last quarter for plus.
For a fixed sufficiently small \(\lambda_0>0\) the [sampling and dimension drops](../claims/Yin_C_F0626_v1.md#rectangle) give two sets \(U_-,U_+\), one per quarter of size at most \(\lambda_0 n\) each.
Indeed before sampling, for each nonzero target maximum in (18), at least \(n/8\) eligible sites in its quarter still meet that test.
The polynomial count of patterns after scaling the right side to one applies separately to the two signs.
After sampling use the sparse functional deletion on each span.
Thus each remaining span contains the corresponding image list and satisfies both fresh conditions with threshold \(e^{-2(\log n)^3}/2\) and fixed lower counts, in its isomorphic coordinate projection.
Write these spans as \(W_-,W_+\) and their dimensions as \(r_-,r_+\).

On \(O\setminus (U_-\cup U_+)\) keep **all** the rows.
For the rows in the first half take as fresh only their entries into \(U_+\), and for the rows in the second half take only their entries into \(U_-\).
The rectangles are disjoint even as unordered pairs, with the indicated signs.
Expose all other records for the fixed sets.
The same-side contributions from the two removed column sets are old in their scalar coefficients.
Use the inputs on these two sets among the old variables, costing at most \(2D'\lambda_0 n\).
In the fresh lists one may separately allow their projected noise images as parameters as before.
For the row counts \(n_+\) and \(n_-\) on these two halves use the complementary projections with kernels \(W_+\) and \(W_-\) respectively.
On the input columns outside both cross sets the old matrix is a restriction of the full matrix with no fresh entries.
Thus the [full nullity calculation](../claims/Yin_C_F0696_v1.md#count) gives rank at least
\[
           \sum_{\sigma=\pm}(D'-r_\sigma)n_\sigma
                       -D'(|T|+2\lambda_0 n)-o(n).
\]
Here the full matrix uses the actual drift up to the initial reassignment.
Its nullity is sublinear by the same full unbordered square and transpose estimate as above.

Every coefficient image of the target at a corrected center belongs to both spans.
The complementary equations therefore contain none of its designated coordinates, even on the opposite half.
The remaining old variable count after both eliminations is at most
\[
                r_+ n_+ + r_- n_- - \tau n/2
\]
for sufficiently small \(\lambda_0\), since even two overheads of \(2D'\lambda_0 n\) suffice.
Use the two interpolation degrees of freedom \(r_+,r_-\) as in the [row-wise count](#local-response), choosing the separation tolerance and the common interpolation degree before \(\lambda_0\).
The fresh lists and their conjugates use at most \(C\lambda_0 n\) variables and the two projections still require only a fixed number.
The correction errors in each projected row use the corresponding image list with bounded coefficients.
The independent table test and the logarithmic rank comparison give the same cost \(e^{129(\log n)^3}\).
In the [reverse average](../claims/Yin_C_F0696_v1.md#reverse), the selected additional leaf edges are old because the selected centers and their leaves were excluded from both cross sets.
One need not exclude all possible marked positions in advance.
For each fixed assignment the conditions selecting these cross sets are dropped before conditioning, as usual.
Consequently the weighted failure average tends to zero in probability at every fixed tolerance.

For the determinant tests use the eventual finer scale in (14) with the required primary and leaf observation fractions, as in the [pointwise contraction](#probe).
The two uses of exterior recovery can use one omitted set by recording which scale a violating witness uses and retaining a common one on a fixed fraction of the total order.
For a scale on which \(p_*\) stays bounded below one may use the same construction for the individual orientations after separation.
Their scalar maps on omitted columns are sums of the two triangular maps, with bounded unit phases.
The two tests of an individual orientation have the same energy bound since each receiving entry has phase of modulus one.
Equivalently, for the common omission include their violations in the same fixed finite menu, adding both triangular ranges on earlier omissions.
The lower bound from a selected site in its own witness is unchanged.
Use a balanced reserve for the two scales by the common refinement of the pool partitions, with the prescribed size in each cell up to rounding.
Only the set of rows to be reserved uses that partition.
The incident records and the signs of all entries still use their original indices.
An arbitrarily small fixed reserve fraction can be used prior to passage to the slow schedule.

The primary and secondary probe conclusions now give the actual \(A,A'\in\mathscr A_c\) in the [oblique contraction](../claims/Yin_C_F0722_v1.md#prescription) without the additional left factors in (12).
The secondary centers use the same constant \(K\) on both changed leaves.
Thus the contraction uses precisely the ordinary marked middle factor, and no coefficient at the preliminary scale must be expressed at the finer scale.
Use the paired center with the latter directions, excluding its irregular sites.
The choice of this scale is after the fixed probabilities and leaf fraction of the retained section.
As above these are proposed prescribed-point inputs, with the quantitative cost \(e^{o(n/(\log n)^6)}\) prior to the derivative calculation.

Condition (14) can fail even in a physical example with an active strict factor.
For instance use a scalar middle output \(W_1\) with real phase, take an independent purely imaginary letter with zero diagonal as a denominator summand and include also an identity summand there.
A third letter with oblique phase can occur strictly above these diagonal denominator blocks.
With zero coupling of this denominator to the output, the only nonconstant type sees just the first letter.
Allow negative-reference diagonal variations on the third letter with a phase closer to the imaginary axis.
The whole list in (14) is zero on that active type.
This is a failure of a sufficient condition and makes no assertion about the need for the condition in that example.
The argument so far does not give the unrestricted prescription for arbitrary variations when all three extra hypotheses fail.

<a id="all-signs"></a>
## Both terminal signs off an arbitrarily small fraction for the unrestricted masks

The first transfer can be strengthened to recover the full list (7) for **both** signs off any prescribed small fraction.
This assertion uses a nearly full observation in the second test, as furnished by the first transfer with a repeated prefix.
It applies with arbitrary prescribed arrangements and unbounded normalized coordinates as in (2).
It does not require the end moments, a constant interval or (14).

More precisely fix one normalization as in (2), called the original normalization below, and a reference \(c\) regular for it.
Use the lists at \(c\) with this normalization, including (6)–(7) with the unmodified selector.
For every fixed \(\delta>0\), there is \(\xi>0\) such that observations of \(\phi_i(I)\) on all but at most \(\xi n\) sites with norm at most \(\Delta'\) give
\[
        \max_{(7),\ \sigma=\pm}|\text{coordinate at }l|
                              \le e^{C h}\Delta'
                   \quad\text{off fewer than }\delta n\text{ sites}. \tag{19}
\]
As before \(h=(\log n)^{3/2}\).
Here the equations use all actual solution columns and the allowed translations with sparse forces and exceptional equations on prescribed sublinear schedules.
In particular one may test the forces on the full physical square before any later choices of exterior omissions.
It suffices to have the orders of deletion and the translation dimensions bounded by sufficiently small fixed fractions chosen **after** the margins below.
The usual simultaneous probability tending to one and fixed exponential menus apply.
There is no predicted space in this second test.
Use the first transfer for a general initial observation, absorbing the prescribed prediction in that first test.

<a id="three-scales"></a>
### A comparison of the normalizations

Write \(M_0\) for the original normalizing map.
At any sufficiently small further fixed irregular-fraction allowance, take \(M_1\) from the same minimization on the same affine hull.
All maps here use the same coordinates on the direction space, and one can work along the same conditional subsequences.
Then \(M_1 M_0^{-1}\) is bounded by a constant depending on the original lower moment bound.
To see this take a point \(t_*\) regular for both maps and rebase the original masks there.
Their covariance still has a fixed positive lower bound.
Deleting the sites irregular for \(M_1\) preserves half this lower bound, by boundedness and the small choice of its irregular fraction.
On the remaining sites
\[
   \left\|M_1 M_0^{-1}\alpha_i^0 M_0(t_i-t_*)\right\|\le2 .
\]
Apply the resulting squared norm sum to the variation block of the original covariance.
This proves the bound, and also \(\|M_1(c-t_*)\|=O(1)\).
So all the later masks can be rebased at the same \(c\) with bounded changes.
The original directions are bounded linear combinations of those for \(M_1\), by the identity \(M_0^{-1}=M_1^{-1}(M_1 M_0^{-1})\).
The same reasoning applies for any ordered pair among the three normalizations used below, with the later irregular fraction sufficiently small.
In particular it allows the fixed preliminary center of an application.

### Signs as an additional column of the mask matrix

Use \(M_1\) for the profiles to be detected.
Choose its irregular fraction sufficiently small compared with \(\delta\) and \(1/(r+3)\).
For this paragraph denote its masks by \((\alpha_i,\beta_i)\).
For site \(l\) consider the matrix with rows
\[
                     (\alpha_i,\beta_i,\alpha_i [i,l]),              \tag{20}
\]
where the last sign is \(+1\) for \(i<l\), \(-1\) for \(i>l\) and zero at \(i=l\).
Except for fewer than \(\delta n/4\) choices of \(l\), the least singular value of (20) is bounded below by \(c_\delta\sqrt n\) with a fixed positive \(c_\delta\).

Indeed if at least \(\delta n/4\) of the last columns have squared distance at most \(\epsilon_1 n\) from the first \(r+1\) columns, choose \(r+2\) of their indices separated from one another and the endpoints by at least \(c'_\delta n\).
One can do this by successive deletions with a sufficiently small fixed \(c'_\delta>0\).
On each successive interval between these indices and the two boundary intervals a fixed positive fraction of the full size consists of regular sites.
On them \(\alpha_i\) is bounded below.
The \(r+2\) sign columns with the \(\alpha_i\) weights therefore have joint Gram matrix bounded below by \(c''_\delta n I\), by the same difference argument as in [the cut selection](#rectangle).
Projection off \(r+1\) columns leaves total squared norm at least \(c''_\delta n\), contradicting the choice for small enough \(\epsilon_1\).
The first \(r+1\) columns have the given moment bound.
Their operator norm and that of the last column are \(O(\sqrt n)\).
This proves the assertion by first estimating the last coefficient by the projected norm and then the others by the original lower bound.
The proof also covers any fixed smaller tolerance in place of \(\delta/4\).

Divide the site order into small intervals of fixed positive lengths such that deleting the rows of any one interval preserves the bound in (20), up to a fixed factor, for the good indices just found.
For each interval and all its column sites \(l\) the signs on the rows outside the interval agree.
Thus if there is any good index in that interval, the same lower bound holds on this complement for the whole interval.
It also implies a fixed positive fraction of sites on each side.

<a id="profile-both"></a>
### Detecting the full coordinate list from both signs together

Use the unprimed and extra observed lists at \(M_1\) with common masks.
Fix an interval with a good index, one color \(j\) and the complementary rows.
Use the physical equations of the three systems on these rows.
Include all the block choices of (3) and their trace-one combinations used earlier.
For \(T\in\mathscr B F\) denote by \(x_T^\sigma\) the terminal value \(\phi_l(TN_j^\sigma)/a_j^\sigma\).
For the same \(T\) use
\[
                 z_{T,h,uv}^\sigma
                      =\phi_l(T\Gamma_h F_{uv}N_j^\sigma)/a_j^\sigma
\]
with directions for \(M_1\).
For this color take the maximum seminorm over the two signs of these full lists, also including the normalized terminal products for \(\mathscr Y F\) and \(\mathscr Z F\).
Use the finite generating lists.
In particular a fixed positive ordinary prefix followed by an inverse block has a bounded expansion in the list of \(T\)'s.
All these coordinates are part of the unweighted finite vector of the column, before applying the receiving maps.
Take the seminorm also on linear combinations of the vectors with the same final color.

For every such vector with seminorm one the profile has norm bounded below on at least \(\kappa n\) complementary rows for some fixed \(\kappa>0\).
The last two unscaled systems directly see the corresponding coordinates for the sign of the row.
There are a positive fraction of each sign and the factors \(a_j^\sigma\) are bounded below in modulus.
For the remaining coordinates we have
\[
           z_{T,h,uv}^+-z_{T,h,uv}^-
             =2 b_j\phi_l(T N(\tau_h)F_{uv}N_j)=o(1) .                \tag{21}
\]
The right side has this bound for the normalized seminorm because \(N_j\) is a bounded combination of the two ordered noises and the ordinary prefix has coefficients \(O(\|\tau_h\|)\).
The same identity and estimate apply on the whole indicated span.
For a trace-one choice \(G\) in (3) the corresponding first profile divided by \(a_j^{[i,l]}\) is **exactly**
\[
       \alpha_i x_T^{[i,l]}-\sum_h\beta_{ih} z_{T,h,G}^{[i,l]} .
\]
Write \(x_T^\sigma=x_T^0+\sigma x_T^1\).
By (21) the two \(z\)'s can be replaced in estimating the norm by their common average up to \(o(1)\), uniformly on the rows.
Thus (20) supplies the lower bound on the squared sum divided by \(n\) whenever the constant, sign or one of the marked coefficients has a fixed positive size.
The trace-one choices and their differences recover every indicated block.
Together with the unscaled tests this gives the claimed count by boundedness of these profile components.
No small term is discarded in the actual linear equations.

### Retaining a rank test on the signal rows

These signal rows might lie almost entirely among the irregular sites for \(M_1\).
One cannot simply assume regular sites on both sides of their interval in that normalization.
Take a third normalization \(M_2\) with irregular fraction sufficiently small compared with \(\kappa/(r+3)\) and with the preceding comparison constants.
Use its rank system at the common \(c\), with its masks also on the extra observed equations.
Append as **extra outputs** the equations required for the \(M_1\) profiles.

Here is the boundedness and rank check for this use of two systems.
The first two input lists of the two systems are identical and every marked input for \(M_1\) has bounded expansion in the \(M_2\) marked list by [the normalization comparison](#three-scales).
Use just the \(M_2\) inputs.
For the additional equations substitute these expansions on the \(M_1\) rows.
There are only a fixed number of extra output slots, and all their maps have bounded coefficients including the drift corrections in (3).
They use fixed mask copies of the translations as before.
One can also append the direct equations on the finite generating lists besides any equations using quotient coordinates.
On the sources allow the unit column to be **any** direction in the enlarged ordinary output.

In [the source argument](#rank), project the output onto the original \(M_2\) rows.
At a putative failure the dimension inequality still holds.
All steps through \(E_l^0=0\) and \(x=y=z=0\) on the extra inputs at the sources apply to this projection.
Indeed they use the noise images there and the drift on the planes with zero additional coordinate, with no hypothesis on the projected size of the new column.
At almost every source site the entire output range now has dimension zero, by equality in the integrated dimension comparison.
The full additional unit column is impossible.
Thus the margin holds in the enlarged system, and the same projection, Gaussian and net arguments apply.

Among any \(\kappa n\) signal rows one can choose a fixed positive fraction in a source interval with the required sign separation on the observed complement for \(M_2\).
To see this first split their ordered list into more than \(r+2\) gaps with intervening groups, each containing a fixed positive fraction.
There are enough observed regular rows in every group by the choice of \(M_2\) and by choosing \(\xi\) sufficiently small.
Use the step vectors on the groups to choose a gap with separation as before.
Subdivide that gap so the source interval is short enough to preserve the mask moment on the nearly full observed set.
It can be kept disjoint from the column interval by using just one side of that interval, retaining at least half the signal count before this construction.
There is a subinterval containing a fixed positive fraction of the signal rows.
All constants can be fixed independently of the chosen signal vector.
Take the observed and source sets and all the interval choices in the fixed exponential menu.

Apply [the profile interpolation](#first) on each column interval with a good index.
The direction selected with the full seminorm has the count just proved, and the profile for the enlarged system has at least the contribution of the appended rows.
The normalized source directions are formed using the **whole** profile.
The rank proof permits them even if the fine components are much larger than the tested profile.
Correction still costs a bounded amount by the lower bound on the appended components on the chosen rows.
As in that argument the common lift is on the unweighted vector, and no new parameter is used at each row.
Take sufficiently small fixed missed fractions for the finitely many intervals and colors.
The remaining intervals contain fewer than \(\delta n/4\) sites altogether.
The recovered terminal values thus include both signs and each marked coefficient with independent auxiliary indices.

Finally return from \(M_1\) to \(M_0\) by bounded linear combinations of the directions, at the same \(c\).
The conversion of these coordinates to (7) is the one at [the end of the second transfer](#ends), now without restricting the terminal signs to opposite exteriors.
This proves (19).
After the first repeated prefix in the original transfer the estimate therefore supplies (12) off any prescribed small fraction, by the same product expansion at the original normalization when its \(s\) is regular there.
One can use the original normalization in that first transfer when its irregular fraction was chosen sufficiently small for the initial observation size.
The subsequent choices \(M_1,M_2\) can be made after that size and the desired missed fraction for (19), before choosing how many observations the repeated prefix must supply.
There is no resulting choice of an omitted set common to all the tests in (19).

<a id="bad-profile"></a>
## A loss of the uniform lower bound for the full exterior stack on a physical flag

There is a reason for distinguishing (19) from an exterior estimate for these same coordinates.
Even with bounded normalized variations, a column can have a bounded nonzero terminal stack but normalized incoming squared energy tending to zero.
Here the failure is for the linear map used to test a single column by the masked equations.
It occurs on the physical coefficients of a realization with silent layers, without using arbitrary auxiliary noise matrices.

Let the scalar output block be \(W_1\) and label this channel \(a\).
Use six other channels, ordered together with it as
\[
                     b_-,d_-,c_-,a,b_+,c_+,d_+ .
\]
On each of the six other diagonal positions put the scalar identity.
Besides the entry at \(a,a\), take the entries of the middle pencil to be
\[
 \begin{array}{c|c}
       \text{row and column}&\text{entry}\\ \hline
       (a,b_+),(c_+,d_+),(b_-,a),(d_-,c_-)& W_2\\
       (a,c_+)& W_3\\
       (c_-,a)&-W_3 .
 \end{array}
\]
All unspecified off-diagonal entries are zero.
Use the six other channels as the denominator, adjoining an independent summand \(W_4\) there with zero off-block entries to the others.
This is a fixed affine realization by taking the indicated row and column of \(a\) as \(C,B\).
The denominator has an invertible unipotent part and a part with injective free value.
Take the fourth phase purely imaginary with zero diagonal, so this last summand is singular at every odd size.
All four real upper arrays can use independent Rademacher variables divided by \(\sqrt n\).

Use \(\chi_1=1,\ \chi_3={\rm i}\) and choose \(\chi_2\) near the real axis with
\[
       b_2={\rm i}e^{-n^2},\qquad \chi_2=(1+b_2)/|1+b_2|.
\]
For \(\tau=n^{-1/2}\) use just one nonzero diagonal vector, that of the third letter,
\[
           t_i=\tau\,{\bf1}_{i\le\lfloor n/2\rfloor}
                            +(n-i)e^{-n^2}.
\]
It satisfies (D-trunc).
Use \(c=t_n=0,\ v_i=t_i/\tau,\ m_i=(1,v_i)\), with bounded masks and a positive lower moment bound.
Bounded rescaling of the rows, for instance by \((1+v_i^2)^{-1/2}\), gives the same loss below.
These are explicit coordinates for the exterior test.
The tiny differences of the shifts avoid a constant subinterval.

In the doubled system use the signed reference with signs \(+,+,-,-\).
Take auxiliary order one with the substitution one on the fourth letter and zero on the others, at any fixed \(z\ne0\).
The substitution is invertible by the triangular groups.
In the middle on the seven displayed channels its inverse is diagonal with entry \(-1/z\) at \(a\) and entry one elsewhere.
The active input selector can be chosen with middle block the coordinate projection at \(a\) in each orientation.
Indeed \(-z F N_1\) has these diagonal blocks and zero blocks on all other strict factors, and the full selector can be formed by the bounded polynomial spectral projection at one.
All tests take place before the final pure-channel change, or can be transported by it.
Row and input columns supported on the middle see only these middle blocks in products, by triangularity on each orientation.

Choose a row reading \(a\) on both orientations, with coefficient \(-z\) on each.
For one tested column use input supported in the middle on \(b_+,d_+\) in the forward orientation, \(b_-,d_-\) in the reverse.
Its four entries, in paired notation, are
\[
        x_{b_\pm}=\tfrac14\pm\tfrac{1}{4b_2},\qquad
        x_{d_\pm}=\pm\tfrac{1}{2\tau}.
\]
The two signed matrices acting from the row \(a\) into \(c_\pm\) in the third reference coefficient are equal, because of the minus sign in the realization.
The two matrices in \(\Gamma=\tau N_3 R\) have opposite signs there.
Consequently for \(L=e\), writing \(\phi\) for this row and column, the two normalized terminal values for color \(2\) are
\[
 \begin{split}
       \phi(L F N_2^\sigma)/a_2^\sigma
            &= x_{b_+}+x_{b_-}+\sigma b_2(x_{b_+}-x_{b_-})
                         ={\bf1}_{\sigma=+},\\
       \phi(L F\Gamma F N_2^\sigma)/a_2^\sigma
            &=\tau(x_{d_+}-x_{d_-}+\sigma b_2(x_{d_+}+x_{d_-}))=1 .
 \end{split}                                                          \tag{22}
\]
Every other row of the bank (6) has one of the following effects.
A row still at \(a\) has a common scalar on the two orientations, and hence gives a multiple of (22).
A row at \(c_\pm\) is likewise common and the only nonzero test is the unmarked one for color \(2\), of order \(|b_2|/\tau\).
Rows at \(b_\pm,d_\pm\) have no further outgoing noise on these inputs.
In particular no separate sign at \(c_\pm\) can be produced by the extra list terms.
A marker before the retained \(e\) kills the row, while a contracted marker after it is followed by a noise and can only end at \(d_\pm\).
These conclusions use bounded generating words and remain uniform for their bounded expansions.
They apply also to the unscaled phase system and the third system with the positive suffix, since those prefixes from this row are zero or have already ended on \(b_\pm,d_\pm\).

For any column site \(l\) with \(l/n\to1/2\), (22) contributes at row \(i\) of the physical masked equation precisely
\[
              a_2^{[i,l]}({\bf1}_{i<l}-v_i)
\]
before the random entry.
Its squared sum divided by \(n\) tends to zero, since there are only \(o(n)\) mismatches of the two steps.
The other rows have the same vanishing bound.
On the other hand the full coordinate list has maximum bounded above and separated from zero.
For every omission of \(o(n)\) sites one can still take such an \(l\) outside it, by taking a closest remaining site to the middle.
This disproves the direct uniform lower bound by a fixed multiple of \(n\) for the stacked coefficient energy of each normalized column on these equations.
It does not give a violating solution of the physical equations with prescribed forces.
In particular an argument using the drift equations at the bad columns or only a smaller list of necessary products is not excluded.
The example makes no assertion of spectral failure.

<a id="ordinary-drift"></a>
## Variations already small in the ordered noise span

One further sufficient condition is independent of the locations of the shifts and does not require the nonzero blocks of (14).
Suppose after the initial sublinear omissions there are common real shifts \(c_j\to0\) on the negative-reference letters with
\[
   \max_{i,\ j:\,\sigma_j=-1,\ b_j\ne0}
               |t_{ij}-c_j|/|b_j|\longrightarrow0,\qquad
   t_{ij}=c_j\quad(\sigma_j=-1,\ b_j=0).
                                                                        \tag{23}
\]
Here \(\sigma_j\) denotes the reference sign, independent of the order of the edge, and an empty maximum is taken to be zero.
For example (23) is automatic for completely arbitrary (D-trunc) diagonals if the phases of all negative-reference letters are bounded away from the imaginary axis.
The positive-reference letters have no further restriction, and the active types can see only these latter letters.

Then \(D_i-D(c)\) has an expression in the ordered noise coefficients with coefficients uniformly \(o(1)\).
Indeed the positive-reference part is a small ordinary sum, and on a negative-reference letter the variation is \((t_{ij}-c_j)P_j/b_j\) when the denominator is nonzero.
The paired algebra can use the two original orders alone.
On the retained sites each extra diagonal term in the center has the same bounded expression with bounded diagonal factors on sites.
After compression those factors remain bounded, and the [paired algebra and coefficients](../claims/Yin_C_F0722_v1.md#algebra) still have the stated degree bounds.

Here one can use the [one-shift two transfers](../claims/Yin_C_F0726_v1.md#most) with the fixed \(D(c)\), without any further masks or change of center.
In its positive word equations each added drift term is an \(o(1)\) coefficient times an ordinary ordered image on that same list.
The rank limit, augmented source proof and interpolation are therefore unchanged.
Use the original equations including those terms at finite size.
At the two ends use the [full-column elimination](#full) with \(B_i=0\), replacing its small drift \(N(d_i)\) by the displayed small sum.
The ordered list here is just \(\mathscr R e\mathscr R\), with no marker.
Every extra term is a same-site step with an appended ordered letter and a uniformly small prescribed multiplier.
The repetition rule terminates these steps as in (8)–(10).
All leading paths are unweighted, so the [rank test for the scalar operators](#weights) needs no moment hypothesis.
The remaining terms with a small multiplier obey the joint pointwise estimate there on all physical columns.
Thus (11) applies with the original two-order list.

On the interior the true drift images of the identity targets are bounded sums of the two noise images, by the first-noise inclusion at the center and the same small sum.
Use the [two-buffer prescription](../claims/Yin_C_F0726_v1.md#uses) with single primary leaf pools, the constant middle maps and the actual site drifts.
The extra variable coefficients are prescribed, the complementary equations still kill every target image, and the full nullity schedule again uses the original unbordered square up to sublinear changes.
The primary and leaf probe estimates and their [pointwise contraction](#probe) now require only the unmodified active products.
This gives the prescribed-point inputs under (23).
For arbitrary mixed phases and unrestricted variations the passage from (19) to all the needed sites and forces remains open in this draft.
