---
author: Yin
---

# Recovering ordered products on almost all sites with arbitrary diagonal variations

<a id="statement"></a>
<a id="scope"></a>
## Scope and input conventions

For the [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the [common phase model](Yin_C_F0722_v1.md#statement) with arbitrary strict flags of \(Q^*,M_z,Q^*\).
The upper entries in letter \(j\) are \(\chi_j X_{j,il}\) for \(i<l\), where \(\chi_j\) is a deterministic unit scalar for that size.
The \(X_j\) are independent real symmetric arrays with independent centered upper entries of variance \(1/n\), zero diagonal and qualitative (L-off).
The actual lower entries are given by Hermitian reflection, and the independent real diagonal data satisfy (D-trunc).
Write \(g\) for the fixed number of letters.
There is no lower bound for either component of \(\chi_j\).

A development agent prepared the three systems and the rank argument for Yin on 2026-12-27.
Use one prescribed regular spectral level.
The result is a simultaneous first estimate for the row equations, with probability tending to one.
It permits noiseless factors without any assumption on the arrangement of the diagonal data.
There is no assertion of an estimate on every individual site or of a spectral limit.

Condition on a diagonal path and use the [subsequence reduction](Yin_C_F0722_v1.md#diagonal).
The initial \(o(n)\) exceptional sites can have reassigned diagonal data for testing the equations.
Use the actual data in the inverse, including on these sites.
Use the [signed reference channels at a common shift](Yin_C_F0722_v1.md#coefficients).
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
Take the [diagonal normalization (1)–(2)](Yin_C_F0723_v1.md#normalization) without its permutation, with reference \(c\), global directions \(\tau_h\to0\) and bounded masks \(m_i=(\alpha_i,\beta_i)\).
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
Use the usual reference substitution with bounded matrices and inverse on a regular compact, as in the [ordered comparison](Yin_C_F0726_v1.md#application).
Its inverse blocks carry auxiliary indices \(u,v\).
Use the notation \(\phi_i(L)=\sum_\ell\rho_\ell Lx_i^\ell,\ \psi_i(T)=\sum_\ell\rho_\ell T f_i^\ell,\ b_i^{\rm obs}=\phi_i(I)\) for finitely many solution columns and arbitrary rows.
The equations are the ordered ones with drift (2) and physical noises (1).
The first transfer allows the [ordinary sites and translations](Yin_C_F0726_v1.md#scope) with \(Z\) from the prescribed incident-record menus.
On \(O\) all forces are in the permitted translations plus a sparse support outside the reserve in every channel.
Thus we only need the residual
\(\Delta=\operatorname{dist}(b^{\rm obs}|_J,Z)\).

In these equations write \(O\) for the ordinary sites and
\[
        f_i^\ell=D_i x_i^\ell+\sum_{j>0,\,l\in O,\,l\ne i}
                          X_{j,il}N_j^{[i,l]}x_l^\ell,\qquad i\in O.
\]
Use any fixed finite number of columns.
Use [the prescribed prediction convention](Yin_C_F0716_v1.md#menus).
All assertions use the simultaneous choices of sets, sparse supports, prescribed translations and predictions in the ordered equations.
In particular at a fixed deletion and fixed exposed centers, the allowed spaces are prescribed by independent data and the incident records, with at most a fixed exponential number of choices.
They have dimension \(o(n)\).
This permits both signs of the omitted columns and the independent Gaussian lists, and the observation space \(Z\) can be given on the retained indices after removing the exposed prediction centers as there.
In that case take the observation residual only on those retained indices.
All observations and masks used in the proof refer to the current sets.
No arbitrary space extracted from the unexposed rectangle is included.

Take any fixed \(\eta,\delta>0\), \(|J|\ge\eta n\).
Use the global normalization with sufficiently small irregular allowance in terms of \(\eta\) and fixed orders.
The following hold on the conditional arrays with probability tending to one.

* For each observation set one can choose a reference site value \(s\) in its regular part as specified in [the cut choice](#rectangle) and [the first transfer](#first).
  Outside fewer than \(\delta n\) sites, every tested ordered positive word at \(s\) of bounded length whose last color occurs also earlier has absolute scalar evaluation at most \(\exp(C(\log n)^{3/2})\Delta\).
  The length bound is fixed in advance.
  The result also holds with the internal marker described at the end of the first transfer.
  Use the same \(s\) for those tests.
* For every sufficiently long ordinary or ordered product, a prefix ending at a repeated color therefore supplies a new observation on almost all sites.
  Its row is the original row multiplied on the right by that prefix.
  Its forces remain in the permitted spaces.
  The new missing fraction can be made arbitrarily small at the fixed initial normalization, taking the set and support schedules sufficiently small.
* The [augmented rank estimate](#rank) and the [profile estimate](#first) apply also with the specified source and observed sets under their stated rank and distribution hypotheses, including the common-mask case.

In each conclusion take the small omission and parameter fractions after the required fixed gains and observed counts.
The bounds apply along conditional subsequences with fixed available dimensions and regular data, including further subsequences used to choose the normalizations.
The subsequence argument for the mask on an observed set can always be made with uniform fixed constants by the finite dimension procedure for the observed normalization.
All exceptional sites can depend on the solution.
For multiplier tests use finite lists and uniformly bounded expansions in those lists.
In particular the bound for a positive word concerns the actual value \(\phi_i(L)\).

<a id="argument"></a>
<a id="lists"></a>
## Three systems of coordinates

For a fixed observation set \(J\) of at least \(\eta n\) sites take the [observed normalization](Yin_C_F0723_v1.md#words) on a set \(J_0\subseteq J\) of globally regular sites.
Use its masks \((\alpha_i',\beta_i')\) and directions \(\tau'_h\), with \(\Gamma'_h=N(\tau'_h)R\), \(\Lambda'_{uv,h}=F_{uv}\Gamma'_h\).
Keep the option of rebasing at a site \(s\in J_0\) regular also for this normalization, losing at most bounded factors in the mask matrices.
In particular \(\beta_i'/\alpha_i'\) is bounded at the doubly regular sites, and the global coordinates on \(J_0\) are a bounded linear function of the primed coordinates after rebasing.
All the masks on \(J_0\) are evaluated there even when \(\alpha_i'\to0\).
In a second use with nearly all sites observed we will simply take the original masks also for the extra observed equations and \(s=c\).

Use the following three input lists, with the convention that a product of lists denotes all products of their members.

* \(\mathscr B\) consists of the positive words in \(K\), and \(\mathscr R_0=\mathbb C I+\mathscr B\).
* \(\mathscr Y\) consists of words in \(K,\Omega\) with at least one \(\Omega\).
* \(\mathscr Z=\mathscr B\Lambda\mathscr B+\mathscr R_0\Lambda'\mathscr B\) uses only ordinary \(K\)'s besides the displayed marker.

Use spans and the [finite generating lists and quotient norms](Yin_C_F0695_v1.md#lists) separately for each form, taking blocks of \(F\) as terminal factors.
Thus even when the evaluated spaces intersect, we keep the three systems separate.
Use the complex duals and the restrictions \(x_i,y_i,z_i\) of the row evaluation \(\phi_i\) in this order.
The first system is padded by the [silent scalar](Yin_C_F0706_v1.md#compact) for the extra observed equations, so the extension of \(x_i\) on the identity is a separate scalar.
The map evaluating at an input word below refers to these quotient dual coordinates.
Right multiplication on rows by \(D,N_j\), following a terminal block, and by \(F_{uv}\) on inputs gives bounded maps on the indicated lists.
In particular each ordinary substitution with coefficients \(D,N_j\) identifies the amplified dual input and terminal spaces isomorphically with both bounds.
These identities and the uniform spanning of the coordinate rows persist in limits along fixed dimensions.
This follows as in the [cyclic dual construction](Yin_C_F0695_v1.md#orbit), since the coefficient map from each defining list is a coisometry and every further fixed product has bounded expansion.

Here is why it is useful to split off the second list.
Its own unscaled equations can use both \(N_j^\sigma\).
For its extra drift \(N(t_i-s)R\), commute the sign through the intervening factors to cancel one displayed \(\Omega\) sign.
The term becomes a bounded expansion in the first two systems with coefficients \(o(1)\), since it contains a coordinate of \(t_i-s\).
In the third system the same drift is small by cancellation with \(\Lambda\) or \(\Lambda'\).
The phase terms \(P_j\) in the third system are likewise small in the first system by cancellation with this marker, retaining a coefficient \(O(\max_h\|\tau_h\|+\max_h\|\tau'_h\|)\).
The drift \(N(d_i)\) is small in each original system.
All statements about small terms here refer to coefficients in the finite equations.
The terms themselves stay in the equations at finite size, without a bound on the inputs.

Use the [substitution of the last marked factor (9)](Yin_C_F0723_v1.md#system) in the first equations, multiplying their ordinary part by \(\alpha_i\) and the extra bare equations at observed sites by \(\alpha_i'\).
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

For total ordinary input dimension \(d\) per site, the estimate is a lower bound of \(dn+\gamma n\) singular values above \(c_*>0\) for this extended matrix, with fixed constants.
It holds with probability tending to one uniformly for the prescribed data, simultaneously over fixed exponential lists of admissible choices.
The source directions may be specified in advance or be the pointwise normalizations of \(L_i u\) for any common vector \(u\) of fixed dimension and prescribed \(L_i\).
Only nonzero values are normalized on the source sites.
The coefficients and diagonal data of the tests here are given independently of the upper entries.
The predictions and deletions will enter only in using the conclusion.

We prove the rank margin of [the augmented rank argument (4)](Yin_C_F0726_v1.md#transfer).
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
This uses the uniform spanning of the first list, as in the [bare output argument](Yin_C_F0723_v1.md#gain).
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
The cancellation here is exactly the [three-term substitution after (9)](Yin_C_F0723_v1.md#gain), since both the ordinary substitution and the third noise after normalization use \(N_j\).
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

The [Gaussian rows and old projection](Yin_C_F0726_v1.md#transfer) now prove the stated singular count.
Use input cells split by source membership, and prescribed drift and receiving noise maps at each row.
In the covariance lower bound these maps are constant for that receiving site over each other input interval.
The factors on the old scalar triangles are bounded block diagonal receiving maps, so the truncation dimensions and projected norm bounds are unchanged as in the [ordered variation proof](Yin_C_F0721_v1.md#rectangle).
The within-interval squared Hilbert–Schmidt cost after deletion of large entries is still \(O(n/k)\) for \(k\) intervals.
The conditional count uses the same clipped near-kernel vector from the surplus dimension after adjoining the independent Gaussian rows.
Only the full-sample common bounds on the letters and the Gaussian matrix are imposed outside that conditional count.

A fixed-accuracy net over the profiles \(L_i u/\|L_i u\|\) costs only a polynomial for the full list of sites.
Indeed use a fixed finite fine net of unit vectors in the realification of the common target space.
Select a nearest net point on the sphere by comparing real scalar products with \(L_i u\).
Over all sites this uses \(O(n)\) real linear forms in the fixed dimension of \(u\).
Their sign patterns, ties included, are polynomially many by the [hyperplane argument](Yin_C_F0401_v1.md#linear), or by counting the faces in each intersection of an independent sublist.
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
Such a site is supplied by the [selection argument for (2)](Yin_C_F0726_v1.md#interpolation) on the vectors \((1,\alpha_i,\beta_i)\), with a single vector per site.
The property also controls vector norms by composing with a norming functional.
It is preserved by the change of reference.
Use its shift as \(s\) in the preceding proof.
For \(i\) in this interval the noise profiles on the ordinary rows are affine in these masks.
At the chosen site the \(\beta\)'s are zero and \(\alpha\) is bounded below.

Outside fewer than any prescribed fixed positive fraction of column sites, the value of every such fresh profile at the chosen site is bounded by \(e^{80h}\Delta\), with probability tending to one.
The exceptions can include the \(o(n)\) exposed centers.
To prove this, if there are too many violations on one side, rescale so that a fixed positive fraction exceed one and \(\Delta\le e^{-80h}\).
Choose one color if necessary, retaining that property.
Apply the [row interpolation selection](Yin_C_F0726_v1.md#interpolation) to the lists \(u_{jl}\) on this side with the seminorm of the profile at the chosen site.
This gives a small positive fraction \(U\) of fresh columns and a direction \(u\) satisfying the two counts, with normalized profile seminorm one.
Retain as \(I\) the subset of at least \(\kappa n\) rows where \(\|L_i u\|\) is bounded below by the indicated constant.
The singular count just proved applies with the individual unit profiles \(L_i u/\|L_i u\|\).

Exactly as in the [ordered old variable argument](Yin_C_F0726_v1.md#most), give the inputs on \(U\) their own variables on rows outside \(I\), and use the fresh vector lists with their common lift on \(I\).
Fix all the discrete sets, including \(I,U,T\), the observation and the exposed centers before conditioning on the old data.
Give the incident columns of deletions, translations, sparse forces and prediction space their prescribed slots, retaining the sparse sites in the domain.
Their dimensions and the cost of the old rows and columns deleted for this test are \(O(|U|+|T|+|S|)+o(n)\).
All choices are taken without conditioning on a successful selection or on the omission rule.
By choosing these fractions small, the independent corrected row count exceeds the old variable count by at least \(\gamma n/2\).
A scalar correction in the normalized source direction is implemented by division by \(\|L_i u\|\), costing a bounded factor.
Thus the [coordinate correction and interpolation proof](Yin_C_F0726_v1.md#interpolation) gives a contradiction.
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
When the two signs agree use the [two-occurrence identity (6)](Yin_C_F0726_v1.md#most) switching the last in both terms.
For opposite signs exchange the signs of those occurrences, leaving the product unchanged by the commuting phase multipliers.
Thus for any fixed sufficiently long positive word, a prefix ending at its first repeated color is controlled on nearly all sites, on both sides of the short interval.
Earlier normalized letters in a reference word can be expanded as bounded linear combinations of the two ordered letters before this operation.
One can prescribe the missed fraction in advance, choosing the short interval sufficiently small.
Here it suffices to take the length greater than \(g\) for the first repetition.
In particular expand \(e_s=e_s^{g+2}\) in its positive ordinary expression at \(s\), where \(e_s\) is the transported [moving active selector](Yin_C_F0694_v1.md#selectors).
For each term use the prefix ending at its first repeated color.
Write these prefixes as \(A\).
With the original rows multiplied by \(A\) the same physical equations have a small observation on nearly all the sites.
There is no new dependence of any of the physical forces on the random columns.
Their permitted supports and translations in each channel are unchanged.
This is the first transfer even when the global second moment is obtained mostly at sites with very large normalized shifts.

The same estimate holds for ordered words with a single internal marker \(\Lambda\) with at least one ordinary positive generator before it and an ordinary positive generator between it and the final noise.
Require the last color to have already occurred in an ordered letter distinct from that marker.
Indeed switch the sign by the same two-occurrence relation before expanding the prefix.
For every resulting term the prefix belongs to the third list or contains an \(\Omega\) as well as a marker.
In the latter case commute the signs together and cancel them, retaining the final ordered letter.
All coefficients of the resulting first two lists are bounded.
In the former case the third component of the **actual** profile gives the requested value, including any term whose coefficient vanishes only in the limit.
The same reasoning permits a primed marker in the first position when that list is used.
Thus the internal-marker use in the statement has the same site counts and cost.
On taking a bounded sum of such prefixes one may split the required exceptional fraction by the fixed number of terms.
This conclusion uses only the ordered rank and scalar estimates above and has no implication about the last exceptional columns.

## Current assessment

[Selected decision](#decision-profile-transfer-reviewed)

## Assessment history

### Decision profile-transfer-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:58 |
| status | open |
| reason | The proposed first recovery separates the ordinary, phase and diagonal variations, then uses a source interval with a sign pattern outside the observed affine span. It controls products up to small fixed exceptional fractions. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered products and site masks](#statement) | First recovery outside arbitrarily small fixed fractions on the conditional arrays with arbitrary placement of the shifts. |
| argument | [Three coordinate systems](#argument) | Exact equations and their limiting coefficients under the two normalizations. |
| support | [Augmented rank](#rank) | Gain at a separated set of source rows, including all three input projections. |
| support | [Choosing the cut](#rectangle) | Uniform rank estimate for the matrix and a short interval separating shifts and order signs. |
| support | [First transfer](#first) | Scalar interpolation and repeated prefixes, with fixed internal or initial marked factors as indicated. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention. |
| dependency | [common phase model](Yin_C_F0722_v1.md#statement) | Real scalar upper entries with common phase on each letter and independent real diagonals, allowing arbitrary flags here. |
| dependency | [subsequence reduction](Yin_C_F0722_v1.md#diagonal) | Conditional treatment of the reassignments on vanishing sets. |
| dependency | [signed reference channels at a common shift](Yin_C_F0722_v1.md#coefficients) | Signed and ordered coefficients, two orientations and the shifted coordinates. |
| dependency | [diagonal normalization (1)–(2)](Yin_C_F0723_v1.md#normalization) | Affine hull, bounded global masks, shift directions and regular positions, without permuting the site order. |
| dependency | [ordered comparison](Yin_C_F0726_v1.md#application) | Reference substitution with noise-free factors. |
| dependency | [ordinary sites and translations](Yin_C_F0726_v1.md#scope) | Allowed translations, omitted coordinates and initial support restrictions. |
| dependency | [the prescribed prediction convention](Yin_C_F0716_v1.md#menus) | Prescribed spaces from incident records on a bounded exponential menu. |
| dependency | [observed normalization](Yin_C_F0723_v1.md#words) | The smaller affine hull and bounded coordinates in the observed set. |
| dependency | [finite generating lists and quotient norms](Yin_C_F0695_v1.md#lists) | List generation, through products and norms even at a change of rank. |
| dependency | [silent scalar](Yin_C_F0706_v1.md#compact) | Separate scalar coordinate for the observation. |
| dependency | [cyclic dual construction](Yin_C_F0695_v1.md#orbit) | Uniform boundedness of the inverse and spanning of evaluated products. |
| dependency | [substitution of the last marked factor (9)](Yin_C_F0723_v1.md#system) | Exact substitution for one orientation marker in the ordinary equations. |
| dependency | [Gaussian rows and old projection](Yin_C_F0726_v1.md#transfer) | Source rank argument by limiting planes, followed by Gaussian rows and projection. |
| dependency | [three-term substitution after (9)](Yin_C_F0723_v1.md#gain) | Reading the marked coefficients and canceling the other terms on lifted inputs. |
| dependency | [ordered variation proof](Yin_C_F0721_v1.md#rectangle) | Ordered rectangular counting with prescribed row drifts and masks. |
| dependency | [hyperplane argument](Yin_C_F0401_v1.md#linear) | Net cost for the normalized directions of the source. |
| dependency | [coordinate correction and interpolation proof](Yin_C_F0726_v1.md#interpolation) | Choice of the column direction, correction on independent rows and interpolation. |
| dependency | [two-occurrence identity (6)](Yin_C_F0726_v1.md#most) | Switching the final order at a repeated component. |
| dependency | [moving active selector](Yin_C_F0694_v1.md#selectors) | Choice of active idempotent and repeated positive expansion. |

### Decision profile-transfer-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:06 |
| status | proved |
| reason | The independent review checks the finite drift corrections, the dimension equality at the sources and the common interpolation for the repeated products, including the marked prefixes. The exceptional set can depend on the solution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered products and site masks](#statement) | First recovery outside arbitrarily small fixed fractions on the conditional arrays with arbitrary placement of the shifts. |
| argument | [Three coordinate systems](#argument) | Exact equations and their limiting coefficients under the two normalizations. |
| support | [Augmented rank](#rank) | Gain at a separated set of source rows, including all three input projections. |
| support | [Choosing the cut](#rectangle) | Uniform rank estimate for the matrix and a short interval separating shifts and order signs. |
| support | [First transfer](#first) | Scalar interpolation and repeated prefixes, with fixed internal or initial marked factors as indicated. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention. |
| dependency | [common phase model](Yin_C_F0722_v1.md#statement) | Real scalar upper entries with common phase on each letter and independent real diagonals, allowing arbitrary flags here. |
| dependency | [subsequence reduction](Yin_C_F0722_v1.md#diagonal) | Conditional treatment of the reassignments on vanishing sets. |
| dependency | [signed reference channels at a common shift](Yin_C_F0722_v1.md#coefficients) | Signed and ordered coefficients, two orientations and the shifted coordinates. |
| dependency | [diagonal normalization (1)–(2)](Yin_C_F0723_v1.md#normalization) | Affine hull, bounded global masks, shift directions and regular positions, without permuting the site order. |
| dependency | [ordered comparison](Yin_C_F0726_v1.md#application) | Reference substitution with noise-free factors. |
| dependency | [ordinary sites and translations](Yin_C_F0726_v1.md#scope) | Allowed translations, omitted coordinates and initial support restrictions. |
| dependency | [the prescribed prediction convention](Yin_C_F0716_v1.md#menus) | Prescribed spaces from incident records on a bounded exponential menu. |
| dependency | [observed normalization](Yin_C_F0723_v1.md#words) | The smaller affine hull and bounded coordinates in the observed set. |
| dependency | [finite generating lists and quotient norms](Yin_C_F0695_v1.md#lists) | List generation, through products and norms even at a change of rank. |
| dependency | [silent scalar](Yin_C_F0706_v1.md#compact) | Separate scalar coordinate for the observation. |
| dependency | [cyclic dual construction](Yin_C_F0695_v1.md#orbit) | Uniform boundedness of the inverse and spanning of evaluated products. |
| dependency | [substitution of the last marked factor (9)](Yin_C_F0723_v1.md#system) | Exact substitution for one orientation marker in the ordinary equations. |
| dependency | [Gaussian rows and old projection](Yin_C_F0726_v1.md#transfer) | Source rank argument by limiting planes, followed by Gaussian rows and projection. |
| dependency | [three-term substitution after (9)](Yin_C_F0723_v1.md#gain) | Reading the marked coefficients and canceling the other terms on lifted inputs. |
| dependency | [ordered variation proof](Yin_C_F0721_v1.md#rectangle) | Ordered rectangular counting with prescribed row drifts and masks. |
| dependency | [hyperplane argument](Yin_C_F0401_v1.md#linear) | Net cost for the normalized directions of the source. |
| dependency | [coordinate correction and interpolation proof](Yin_C_F0726_v1.md#interpolation) | Choice of the column direction, correction on independent rows and interpolation. |
| dependency | [two-occurrence identity (6)](Yin_C_F0726_v1.md#most) | Switching the final order at a repeated component. |
| dependency | [moving active selector](Yin_C_F0694_v1.md#selectors) | Choice of active idempotent and repeated positive expansion. |
| review | [Independent review](../audits/reviews/Yin_R_F0748_v1.md#finding) | Independent review of the three ordered systems and first recovery on almost all sites. |
