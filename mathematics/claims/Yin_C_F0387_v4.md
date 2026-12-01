---
author: Yin
---

# All Hermitian upper supports for a family of Wigner products at every prescribed point

<a id="statement"></a>
## Finite-variance original inputs and signed commuting divisors

Use independent original Hermitian Wigner colors \(T,X,Y,Z_1,\ldots,Z_k\) at the [fixed raw laws and normalization of F0014](../tasks/Yin_T_F0014_v1.md#contract), \(k\ge1\).
Each strict-upper law is centered of absolute variance one, each real diagonal law is centered with finite second moment and may vanish, and every cross-size coupling is allowed.
No surplus moment is required of any color, and the supports of different upper laws may have *any combination* of phases, axes or full real plane.
Fix nonzero real \(\alpha_\ell\), real \(c_0,d_0,d_x,d_\ell\), and put
\[
 h=d_0+d_x x+\sum_\ell d_\ell z_\ell,\qquad
 B=h(X,Z)+XY+YX+\sum_\ell\alpha_\ell Z_\ell Y Z_\ell,\qquad
 P_N=(c_0+T)B.
\]
If \(c_0,d_0,d_1,\ldots,d_k\) are all nonzero, then for **every** fixed \(\omega\in\mathbb C\),
\[
   \limsup_N N^{-1}\log|\det(P_N-\omega)|=\tau\log|P_{\rm f}-\omega|
                      \quad\text{almost surely under every allowed coupling}.
\]
The right hand side is finite, and a deterministic increasing sequence of dyadic dimensions depending only on the laws, coefficients and point witnesses ordinary convergence almost surely under every such coupling.
For example \( (1+T)\{1+Z_1+Z_2+XY+YX+Z_1YZ_1-Z_2YZ_2\}\) has this conclusion for five arbitrarily chosen original upper supports and bare second moments, including a mixture of pure-imaginary atomic zero-diagonal, real, oblique and two-dimensional laws.

The following fixed-point test also works for other constants in the displayed family.
At \(\omega\ne0\) put \(D_\omega=(c_0+t)(h+yq)-\omega,\ q=2x+\sum\alpha_\ell z_\ell^2\); at zero omit \(t\), and write \(D_0=h+yq\) for the factor \(B\).
Use the active colors \(t,x,y,z_\ell\), omitting \(t\) at zero.
A permitted sign for each active standard real upper is \(+1\), and for each standard purely imaginary upper it is \(-1\), irrespective of its real diagonal.
For an oblique line or a nonsingular plane either sign is permitted in the *formal companion substitution* below.
In addition to the prior [all-real and all-plane bare-variance cases](Yin_C_F0387_v3.md#statement), it suffices that \(D_\omega\) be irreducible and that a permitted sign assignment make \(D_\omega\) nonassociate to every \(D_{\omega'}(\sigma\cdot)\) for \(\omega'\in\{\omega,\bar\omega\}\), using the single divisor at zero.
All-real active inputs at zero are also allowed irrespective of the independent first factor's upper support.
The test is algebraic on the given data and point and is used only as a sufficient condition.

<a id="argument"></a>
<a id="divisors"></a>
## Irreducibility and a uniform choice for the displayed family

The nonzero-center \(D_\omega\) is primitive and linear in \(y\).
Indeed \(q\), monic up to a constant in \(x\), is irreducible; the only factors of the leading coefficient in \(y\) are \(c_0+t\) and \(q\).
Neither divides \((c_0+t)h-\omega\); substitution at \(t=-c_0\) makes that coefficient the constant \(-\omega\).
For \(q\) this substitution leaves \(q\) unchanged and nonconstant, while for \(c_0+t\) it directly tests the remainder.
Consequently \(D_\omega\) is irreducible over the complex polynomial ring.
At zero, \(D_0=h+yq\) is irreducible whenever \(h\) is nonzero affine, since \(q\) has genuine quadratic monomials and cannot divide such \(h\).
At two different nonzero nominal levels direct and ordinary adjoint divisors cannot be associates: their nonconstant coefficients agree and their constant difference is nonzero.

When \(c_0d_0\prod d_\ell\ne0\), suppose \(D_{\omega'}(\sigma\cdot)=\delta D_\omega\) at nonzero levels.
Comparison of the coefficients of \(yz_\ell^2\) and \(tyz_\ell^2\) gives \(\sigma_y=\delta\) and then \(\sigma_t=1\).
The \(xy\) coefficient forces \(\sigma_x=1\).
The \(t\) coefficient is nonzero and forces \(\delta=1\); the \(tz_\ell\) coefficients force every \(\sigma_{z_\ell}=1\).
The constant then forces \(\omega'=\omega\).
At zero, \(D_0(\sigma\cdot)=\delta D_0\) likewise gives \(\delta=1\) from \(d_0\), then \(\sigma_y=\sigma_x=1\) from \(yz_\ell^2,xy\), and every \(\sigma_{z_\ell}=1\) from \(d_\ell z_\ell\).
Thus if an active color is purely imaginary its compulsory minus suffices, and if an active color is nonstandard we may choose a minus there when none has already been forced.
The remaining branch has only real active upper laws.

<a id="true-frames"></a>
## Genuine low frames for mixed supports

The [independent tail masks, sparse-site word compression and bounded-base defect equations](Yin_C_F0387_v3.md#sparse-moments) depend only on full finite variance of the original Hermitian colors.
Their matrix moments use actual conjugate reflection, not a phase-line identity.
The true unbounded amplitudes alter the affine old equations only on the union of flagged sites.
The fixed independent columns \((c_0+t)\{1,x,y,z_\ell,z_\ell y\},1\), or \(\{1,x,y,z_\ell,z_\ell y\}\) at zero, have the same strictly positive free sparse-site Gram for any combination of supports.
Consequently both old low frames retain a fixed root norm and the conditional base test can reveal the original small entries of \(Y\) meeting the flags before sampling its remaining genuine rectangle.
The [bounded-base projected norm test and punctures](Yin_C_F0387_v3.md#hidden-middle) already have the arbitrary-law support inequality as input: the conditional-small laws on each true line or full plane have uniformly positive covariance on their supports, with uniform bounded truncation and squared tail control.
Thus the two long principal products and adjacent loss hold on the same favorable-size schedule for all the mixed laws.
Full original norm is required only at its second-moment polynomial scale.
The remaining question concerns the terminal real linear combinations of physical matched inverse kernels.

<a id="companion"></a>
## An isolated simple pole for each actual matched source

For each used original source \(j\) use the same fixed unit phase of the real support at its two matched sites (one permitted phase suffices in a plane).
The reflected phases cancel in a same-color quadratic.
Its symmetrized matched output is on the physical auxiliary space, with one probe in each of two disjoint macroscopic site panels.
At a real level the old pencil and its full inverse are Hermitian, including on the true complex arrays; use a Hermitian real-dual matrix \(C\).
At the initial gap we may use the signed old top inverse by Hermitian diagonalization at these levels.
At a nonreal level \(C\) is an arbitrary complex real-dual test, pairing by \(\Re\operatorname{Tr}(C^*Q)\).
The [real supported finite kernel formula](Yin_C_F0385_v5.md#panels) becomes, up to fixed scalar normalization, the sum on the two original/entrywise-conjugated tuples of
\[
 F_j=\operatorname{Tr}(C^* C_j G_\omega C_j)
                         +\operatorname{Tr}(C C_j G_\omega^* C_j)
 \quad\hbox{and its entrywise conjugate},
\]
where the actual \(C_j\) are the real symmetric variable coefficient matrices and \(G_\omega=\mathcal L_\omega^{-1}\).
In this formula the trace is over channels, each entry retaining its ordered raw operator.
At real \(\omega\) the two ordinary summands coincide.

If the actual limiting real test kernel vanished between the specified distinct fast panels, all such ordered off-diagonal fast-label kernels would vanish by permutation.
The [common-field implication](Yin_C_F0385_v5.md#panels) then makes the sum scalar, and its two terms can share only the standard real/imaginary axis field.
This argument applies to the present fixed-coefficient scalar rational contractions before any coefficient-frame or ideal step in that reference.
In the free affiliated identity one can therefore replace every nonstandard letter in the second tuple by an independent copy fixing the common standard letters, as in the [free-copy justification](Yin_C_F0385_v5.md#ideal).
Consequently there is an identity of free rational expressions and its commuting specializations may set those independent copies to \(\sigma_j x_j\).
The standard axes use their required signs.
The actual diagonal entries need not obey these substitutions on a finite sample.

On the ordinary commuting smooth locus \(D_\omega=0\), with nonzero \(q\) and where used nonzero \(c_0+t\), the \(y\) derivative is nonzero.
The scalar-valued old pencil is symmetric there, of rank exactly \(m-1\).
Its simple residue under a pure incoming source \(j\) gives a nonzero multiple of \(h_jh_j^\mathsf T\), with the [explicit source vectors](Yin_C_F0387_v1.md#fiber)
\[
 \begin{split}
 h_x&=(d_x+y)e_0+e_u,&
 h_y&=x e_0+e_v+\sum_\ell\alpha_\ell z_\ell e_{r_\ell},\\
 h_{z_\ell}&=(d_\ell+\alpha_\ell y z_\ell)e_0+e_{p_\ell},&
 h_t&=-\lambda e_a/(c_0+t)
 \end{split}
\]
and no \(h_t\) at zero.
Here the displayed \(m\) denotes the pencil's number of channels, as in the preceding construction.
For nonreal \(\omega\), the other original-field summand has denominator at \(\bar\omega\); the two companion summands have denominators \(D_{\omega'}(\sigma\cdot)\).
By the signed-divisor hypothesis none has a pole on a Zariski dense open subset of this irreducible ordinary divisor.
Multiplication by the ordinary determinant and evaluation there thus gives \(h_j^\mathsf T\bar C h_j=0\) for every \(C\) whose matched kernel in this pure source vanished.
At a real level the identical two ordinary terms add and the same vanishing follows, now on the real smooth parameter locus for \(h_j\) and the real pairing on Hermitian matrices.
The vanishing extends throughout the regular part of the ordinary divisor used above by its rational parametrization in the remaining variables and continuity.
In particular it holds at the fixed choices used to build the targets, even if a companion denominator also vanishes at one of those isolated choices.
At a nonreal level any complex multiple of \(h_jh_j^\mathsf T\) therefore pairs to zero with the real annihilator; at a real level real multiples at the stated real parameter points suffice.

<a id="approximate"></a>
## Positive complement with an exact missing active channel

Use only the late pure colors \(y,z_1,\ldots,z_k,t\), omitting \(t\) at zero, for the initial target.
Their fixed physical variable matrices each have **exactly zero row and column \(u\)**.
Consequently every actual matched matrix in these sources vanishes on the active row and column for *any* old inverse, with arbitrary original real diagonals and any complex upper phases.
The ordinary-fiber squares supply the [positive complementary target](Yin_C_F0387_v1.md#fiber) on the other channels: choose \(t=1-c_0\) when present and \(x_0=1+\sum|\alpha_\ell|\); the \(h_y\) at \((x_0,0),(x_0+1,0),(x_0,e_\ell)\) span the \(0,v,r_\ell\) directions, the \(h_{z_\ell}\) at \((x_0,0)\) add the \(p_\ell\)'s, and \(h_t\) supplies the remaining \(a\).
For a nonreal level a complex multiple of \(h_t h_t^\mathsf T\) gives the real square \(e_ae_a^\mathsf T\); for a real level a real multiple suffices.
All selected residues are tested using real linear functionals on the physical output space and their vanishing established above.
Thus the real orthogonal complement of the common vanishing limiting functionals contains this target.
For a regular site allow the \(x\) source and add \(h_xh_x^\mathsf T\), using \((h_x)_u=1\), to get an invertible full target, whether or not it is Hermitian at a nonreal level.

Only a small *fixed* approximation of these two targets in their structural output spaces is required.
Here are the physical details that avoid interpreting the limiting standard-axis signs as exact identities on the true diagonals.
For the chosen sources let \(\mathcal K\) be the subspace of real functionals having zero genuine limiting distinct-panel kernel on every one of them.
Periodic fast-label permutation makes this the same nullspace on the finitely many ordered pairs required for the terminal setup.
Fixed-height true panel comparisons use the [ordered old moment model](Yin_C_F0385_v5.md#panels) with the actual covariance on each raw upper pair and its true conjugate.
Bound and match the original raw inputs first, obtain the anchored mixed moments with the deterministic panels, remove that raw truncation by rank or normalized Hilbert--Schmidt error at fixed height, then approximate the true old inverse in measure using the free no-atom condition and original fractional-rank concentration.
The old truncated top at the first gap and the padded inverse on later successful old histories differ by only \(O(H)\) additional ranks in each fixed channel entry.
For the full original common \(n\)-site minor, its exact inverse may fail at the stipulated point.
In that case use its Moore--Penrose inverse compared to fixed-height regularization: the zero modes contribute zero to both and at most their old rank to any comparison.
For a larger successful prefix its upper-left compressed inverse differs from this old pseudoinverse by rank \(O(\#\text{new channels}+\dim\ker\mathcal L_n)\): multiplying the compression by the old matrix gives identity plus a correction of rank at most the new channel count, and projection to the kernel adds at most its dimension.
On the initial successful trimmed products \(\dim\ker\mathcal L_n\le2H\).
Deleting specified panels or zero-extending the omitted sites preserves these bounds. At a real level use the signed top inverse; its values on the retained true singular ranges are exactly the Hermitian reciprocal values.

For each unit real functional in \(\mathcal K^\perp\) some permitted pure source has a fixed positive fractional singular surplus at fixed width on the limiting corner.
To obtain uniformity one may first place all finitely many physical source kernels below a sufficiently large fixed norm outside arbitrarily small fractional rank.
The distribution-in-measure continuity of these fixed-dimensional linear combinations, compactness of the dual unit sphere and then a finite mesh give positive common width and fraction, under the preceding physical comparisons.
The surplus survives all further \(o(N)\) exact ordered mixed constraints and punctures.
Conversely for any fixed basis functional of \(\mathcal K\) every true source corner has arbitrarily small operator norm after excluding arbitrarily small fractional rank: its limiting corner is zero, so its singular mass above every fixed positive tolerance vanishes.
Choose this rank budget smaller than the positive surplus, at a tolerance set below.
This uses upper singular counts and finite rank exclusions on the actual old tests, not exactly zero finite scalar identities for imaginary-axis variables.
The source evaluations may now be required to respect all these subspaces along with any prescribed linear constraints of size \(o(N)\).

Bounded real convex duality on \(\mathcal K^\perp\) supplies bounded-weight sums of signed true unit-probe pairs with projected output exactly the projected target (the lower support bound on that sphere persists after the constraints).
The target lies in \(\mathcal K^\perp\) by the residue argument.
The full actual sum differs from it only in its \(\mathcal K\) component, of norm bounded by the fixed representation-weight bound times the chosen small null-kernel tolerance and a fixed basis constant.
Since the surplus controlling the weights was fixed before that tolerance, choose the latter so every produced matrix is within a sufficiently small desired error \(\varepsilon_0\) of the target.
For the initial target its active row and column are still *exactly* zero by the source matrices themselves. For the regular target invertibility persists in a fixed neighborhood.
The bounds on the actual matched entries and their two ordered mixed directions with previously selected slots can be imposed and preserved in sparse replacements as in the [original terminal comparison](Yin_C_F0387_v1.md#return).

<a id="return"></a>
## Original active direction and the ordinary probability

At the largest old gap \(r\le2H\), the actual left and right singular frames each obey the true \(x\)-source punctured root bound on the unreserved old sites by the preceding bare-variance proof.
In this source the first early matched pair uses one allowed *real line* in the original support even when it is a full plane.
The relative phase or conjugate phase in the incoming and returning observations has modulus one for each and is fixed by the order of the old indices before the new site.
Indeed the variable coefficient \(C_x\) at the active column \(u\) is the pure root coordinate alone. At a regular old singular frame the two relative phase choices can differ; each new perpendicular test has a real or imaginary component of fixed Euclidean size on the original real probe variables by its respective old puncture.
A common real Gaussian auxiliary vector on the allowed sites attains both complex observations at an inverse-polynomial scale after normalization, by a union of their one-dimensional Gaussian upper small-ball bounds.
This selects a deterministic real-supported probe on the old history. Reproduce *both* of its linear observation lists on two disjoint early bases using whole-site maximum-volume replacement.
Sequential perpendicular tests in both frames yield two actual active determinants of modulus at least \(N^{-Cr}\).
No assumption relates the two old frames by transpose when the physical inputs have mixed support types.

For each new initial site take \(m-1\) matched pairs of the late colors; the corresponding bounded sums represent matrices within \(\varepsilon_0\) of the same positive complementary target.
At a regular site take \(m\) such pairs including the \(x\) source to approximate the same invertible full target.
Choose and sparsify each pair after setting its two ordered mixed values with earlier unmatched probes exactly to zero, and, for the initial group, its two old linear observations to zero.
There are only \(O(HK)\) fixed-channel constraints per slot at \(K=\lfloor N^{1/25}\rfloor\), and \(O((HK)^2)<\sqrt N\) whole sites are excluded.
The exact structure of the physical late sources forces the two early slots into the active row and column at zero old bottom.
After bounded-weight summation the remaining polarized coefficient is the product of the two active determinants, times one mixed determinant on the fixed complement per site.
The latter is continuous in all its \(m-1\) matrix arguments and at the repeated target equals a fixed nonzero multiple of the complementary determinant.
Accordingly for \(\varepsilon_0\) sufficiently small its modulus is uniformly bounded below by a positive constant, including for different approximations at the different slots and sites.
The upper bounds on all restored small-bottom terms remain as in the bare proof: each restored bottom entry forces another early--early quadratic with size at most \(N^C\max(1,s_{r+1}^{-1})\); large fixed \(A_*\) in \(s_r<N^{-A_*H}s_{r+1}\) suppresses them all.
At a regular site the mixed determinant of the \(m\) full approximants likewise stays away from zero.
Thus the same lower bounds on actual coefficient tensors of \(2m\) disjoint physical sites survive with the normalization \(N^{-mr}\) for the initial group and \(N^{-m}\) per regular site.
These tensor estimates use a chosen permitted line only for a deterministic test of its coefficient.
When drawing the true pair, use its *whole actual real support*, which contains that line and has a positive covariance on its span.
Differences of two independent copies on different physical sites have a uniformly integrable squared product norm at the fixed per-group degree.
The original reverse-column and fair-selector costs in the [bare second-moment terminal](Yin_C_F0387_v3.md#ordinary) therefore apply with exactly the same chronology, normalization and favorable-size scope.
Approximation of the complementary target has no cumulative loss beyond a fixed multiplicative constant per one of \(O(H)\) sites, whose normalized log cost vanishes.
At zero combine the proved second-factor result with the [arbitrary scalar affine even-size probability theorem](Yin_C_F0186_v11.md#scalar-affine-statement) on these same dyadics, including an imaginary-axis upper color with an arbitrary true real diagonal in the first factor.
For real-only active \(B\) this also justifies the branch declared in the statement.
Taking a common deterministic more rapidly increasing dyadic subsequence makes the fixed-point lower failures summable; the universal upper comparison gives the required full limsup for each coupling.

## Current assessment
[Selected decision](#decision-all-support-divisor-reviewed)

## Assessment history

### Decision all-support-divisor-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:26 |
| status | open |
| reason | A signed irreducible scalar divisor isolates each actual matched source in the common-field comparison. The missing active channel in all initial late sources is an exact physical identity, so bounded approximations of the complementary targets suffice even for imaginary upper colors with arbitrary diagonals. Independent whole-proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All original Hermitian supports](#statement) | Explicit affine coefficients giving all fixed spectral points, plus a sufficient signed-divisor test for other parameter choices. |
| argument | [Commuting divisors](#argument) | Irreducible factor and nonassociation after allowed standard-axis or companion signs. |
| support | [Original low frames](#true-frames) | Genuine mixed bare-variance physical coordinates, flagged-site defect and hidden middle array. |
| support | [Actual-field residues](#companion) | Standard-axis intersection, arbitrary physical support phase, real Hermitian branch and nonreal adjoint poles. |
| support | [Physical matched targets](#approximate) | Null-kernel norm bounds after small rank removal and structural exactness at the active channel. |
| support | [Actual ordinary terminal](#return) | Two original real-supported active observations, fixed error in mixed determinants and favorable dyadic return. |
| dependency | [All-color finite-variance product](Yin_C_F0387_v3.md#statement) | Genuine tail masks and low-space transversality; previous all-real or all-planar ordinary terminal. |
| dependency | [Source vectors on the simple fiber](Yin_C_F0387_v1.md#fiber) | Positive complementary and invertible full matrices at the fixed level. |
| dependency | [Physical phase and field identity](Yin_C_F0385_v5.md#panels) | Original-versus-conjugate ordered tests on periodic panels and standard-axis common algebra. |
| dependency | [Duplicate free color](Yin_C_F0385_v5.md#ideal) | Rational substitution in each nonstandard letter while preserving the common fields. |
| dependency | [Real-supported joint active volumes](Yin_C_F0362_v24.md#physical) | A single phase-line direction can satisfy both old linear observations with a polynomial loss. |
| dependency | [Scalar affine real or complex inputs](Yin_C_F0186_v11.md#scalar-affine-statement) | Common even-size ordinary probability at the first factor for the specified zero spectral point. |
| dependency | [True clipped upper comparison](Yin_C_F0186_v4.md#statement) | Full-dimensional upper bound at every fixed center. |

### Decision all-support-divisor-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:33 |
| status | proved |
| reason | Independent review verified the signed-divisor sufficient test and its explicit all-support family, including the actual finite null-direction tolerance, exact inactive row and column, original paired early probes and common dyadic ordinary lower comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All original support classes](#statement) | Explicit affine family at every individually prescribed point and sufficient divisor test, input second moments and arbitrary coupling. |
| argument | [Commuting comparison](#argument) | Irreducible direct divisor, signed and adjoint denominators, and branch at zero. |
| support | [Physical kernels and positive targets](#approximate) | Arbitrary true diagonals, small null errors and exact structural active row and column. |
| support | [Ordinary transfer](#return) | Same pulse in both old frames, mixed determinant control and common even dimensions at zero. |
| review | [Independent complete review](../audits/reviews/Yin_R_F0390_v4.md#all-support-divisor) | Full claimed scope, terminal probability quantifiers and supported-coordinate bounds. |
