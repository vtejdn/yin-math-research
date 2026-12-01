---
author: Yin
---

# Ordinary determinants of multi-color Wigner products with no moments above two

<a id="statement"></a>
## A full-dimensional upper limit at every prescribed point

Fix \(k\ge1,\ c_0\in\mathbb R,\ \alpha_\ell\in\mathbb R\setminus\{0\}\) and a real affine scalar polynomial \(h(x,z_1,\ldots,z_k)\).
Use the independent original Hermitian Wigner colors \(T,X,Y,Z_1,\ldots,Z_k\) at \(N^{-1/2}\) normalization in the [scalar determinant contract](../tasks/Yin_T_F0014_v1.md#contract).
All raw strict-upper laws are fixed, centered with \(\mathbb E|\xi|^2=1\), and all original diagonal laws are fixed, centered, real and have finite second moments, including identically zero laws.
Assume either all strict-upper laws are real or each has positive definite real covariance in \(\mathbb C\).
No color needs an upper or diagonal moment above two.
In particular a genuinely two-dimensional law may have atoms and arbitrarily dependent real components within a site.
Put
\[
 A=c_0+T,\qquad
 B=h(X,Z_1,\ldots,Z_k)+XY+YX+\sum_{\ell=1}^k\alpha_\ell Z_\ell Y Z_\ell,
                 \qquad P_N=AB .
\]
For every fixed \(\omega\in\mathbb C\), \(u=\tau\log|P_{\rm f}-\omega|\) is finite for the corresponding free semicircular product, and
\[
         \limsup_N N^{-1}\log|\det(P_N-\omega)|=u
\]
almost surely under every allowed cross-size coupling.
For the fixed laws, coefficients and point there is a deterministic increasing sequence of dyadic dimensions along which the ordinary normalized logarithm converges almost surely to \(u\) under every such coupling.
At the level of one-size probabilities, for every \(\delta,\varepsilon>0\) arbitrarily large dyadic dimensions have lower-deviation probability below \(\varepsilon\) at log tolerance \(\delta\).
The [fourth-moment all-size and whole-dyadic convergence](Yin_C_F0387_v1.md#application) and its [planar analogue](Yin_C_F0387_v2.md#planar-product) retain their stronger schedules.
The arbitrary-support conditional projection itself has its broader [two-moment formulation](Yin_C_F0387_v2.md#rectangle).

<a id="argument"></a>
<a id="schedule"></a>
## An independent set of exceptional sites on favorable dimensions

Fix a small required log tolerance and failure probability.
Use the bounded-dimension [physical affine pencil](Yin_C_F0387_v1.md#pencil) with channels \(0,u,v,p_\ell,r_\ell,a\), normalized on the original \(N\) sites, and the same \(\epsilon,\lambda\) conventions \(\lambda^2/\epsilon=\omega\).
For a nonreal \(\omega\) use the conjugated crossing for the left old equations.
At zero omit the last channel and work with \(B\) first.
Write \(m\) for the corresponding number of channels.
Throughout the proof \(\rho=\sqrt{M/N}\) is the scale of a tested \(M\)-site prefix.

For each required fixed precision, choose a large fixed \(C_*\) and use the raw threshold \(T_N=\sqrt N/(C_*\sqrt{\log(N+3)})\).
The [finite-variance favorable-size argument](Yin_C_F0376_v10.md#sizes) applies to the moduli of all our finitely many original strict-upper laws.
Indeed both \(\sum_m2^m\Pr(|\xi|>b2^{m/2})\) and \(\sum_m2^{m/2}\mathbb E[|\xi|\mathbf1_{|\xi|>b2^{m/2}}]\) converge for every fixed \(b>0\).
At \(m=\lfloor j-\log_2(j+1)\rfloor\) the sum of those summands has bounded multiplicity, so for arbitrarily large \(j\) its product by \(j\) tends to zero.
Thus along deterministic dyadics \(N=2^j\) we have \(N\Pr(|\xi|>T_N)\to0\) and \(\sqrt N\mathbb E[|\xi|\mathbf1_{|\xi|>T_N}]\to0\) simultaneously.

At each such size generate all colors by an independent conditional-small array \(W^0\) with raw uppers from \(\xi\mid |\xi|\le T_N\), independent Bernoulli flags for the tail probabilities, and independent true conditional tail values substituted at the flags.
Keep the same original independent diagonals.
This has exactly the original joint law even for complex mirror pairs.
The union \(S\) of the physical endpoints of all flagged edges has \(|S|\le s_N=o(N)\) except with probability \(o(1)\), for a deterministic \(s_N\), by the expected number of flags.
For every prefix the difference \(\mathcal L-\mathcal L^0\) is supported on the square of its flagged physical sites on all channels, with no bound on its amplitudes.
One may use the relevant prefix's own flag endpoints \(S_M\) instead of the full \(S\).
They are independent of its entire conditional-small base and diagonals.
A uniform full-size bound on the number of endpoints applies to all of them, and all old assertions used before a new raw border can be tested using only old inputs or their old auxiliaries.

The conditional-small array has bounded norm with probability tending to one.
More precisely let \(W^R\) have centered bounded raw entries \(\xi^0\mathbf1_{|\xi^0|\le R}\) in each original upper for fixed \(R\) and zero diagonal (subtracting the actual mean of the displayed raw variable).
For any sufficiently small prescribed fixed tolerance \(\varepsilon_0\), first choosing \(R\) and then \(C_*\) sufficiently large gives
\[
       \max_{W}\|W^0-W^R\|\le\varepsilon_0,\qquad
                         \max_{W}\|W^R\|\le C
       \tag{2}
\]
outside \(o(1)\) along the favorable dimensions; \(C\) may be fixed, independent of the requested small tolerance.
The centered middle terms have variance at most \(2\max_\xi\mathbb E[|\xi|^2\mathbf1_{|\xi|>R}]\), maximum normalized size \(O((C_*\sqrt{\log N})^{-1})\), and the uncentered means cost \(o(1)\) in norm by the favorable-size condition.
The true diagonal maximum divided by \(\sqrt N\) tends to zero in probability by the fixed second moment.
Jensen symmetrization against an independent copy and the [even closed-walk comparison](Yin_C_F0373_v5.md#core-norm) at \(\ell=\lceil 10\log(N+3)\rceil\) bound the norm moment root of the middle by \(C(\sqrt{v_R}+1/C_*)\), apart from the harmless dimension prefactor in the unnormalized trace.
Odd edge multiplicities vanish under the whole-edge sign symmetry; absolute values of even mixed moments with conjugates have the same variance-times-maximum bound.
The identical comparison on the bounded centered core supplies a uniform fixed norm bound for large \(N\) at each fixed \(R\).
Markov gives (2) with the stated order of choices, and operator-norm inequalities for these principal arrays hold simultaneously on their prefixes.

<a id="sparse-moments"></a>
## Compression of finitely many words to independent sparse sites

Fix finitely many complex polynomials \(p\) in the Hermitian colors, a small testing error, and a compact interval for \(\rho\) sufficiently close to one.
For any deterministic \(D\) of at most \(s_N=o(N)\) sites in one of these prefixes, the centered bounded core obeys
\[
 \left\|\,\iota_D^*p(W^R_M)\iota_D-
       \tau\bigl(p(\rho\,\sigma_j s_j)\bigr)I_D\,\right\|
                        <\varepsilon_1
 \tag{3}
\]
outside \(O_R(N^{-4})+\exp(-c_RN+o(N))\) for sufficiently large \(N\), with constants depending on the fixed precision.
Here \(\iota_D\) inserts those sites and \(\sigma_j^2\) is the limiting variance of the centered bounded truncation of color \(j\); the conditional-small core variances converge to these at fixed \(R\).
The claim remains true for random \(D\) independent of the centered bounded core by conditioning, with the same bound uniform in \(D\).
Only the deterministic prefixes actually tested are unioned, at most \(N\) of them.

For detail, first take a fixed selfadjoint matrix pencil \(H=\sum_j A_j\otimes W_j^R\) and a fixed spectral argument \(z\) in the upper half-plane.
Remove \(D\) and consider \(G_*=(H_{D^cD^c}-z)^{-1}\), of norm at most \(1/\Im z\).
The average diagonal channel block of \(G_*\) approaches the operator-valued mean \(M(z)\) for \(\sum_j A_j\otimes\rho\sigma_j s_j\).
This holds uniformly over the allowed \(M,D\) in the sense of comparison to the corresponding \(\rho\): take subsequential limits of \(\rho\), use the centered bounded independent moment expansion and \(|D|=o(N)\); normalized traces concentrate to fixed precision exponentially in \(N\) by independent-row bounded differences.
For \(Z=H_{D^cD}\), conditional on the old minor, the mean of \(Z^*G_*Z\) on the \(D\)-coordinates is the site identity tensored with \(\sum_j (M-|D|)\sigma_{j,N}^2 A_j(\mathrm{tr}_{D^c}G_*) A_j/N\), where \(\mathrm{tr}_{D^c}\) is the normalized physical partial trace.
The ordering of conjugate lower entries does not affect the variance of a single upper number, and different sites have independent centered raw vectors.

For any fixed unit channel-site vector \(v\), control the four positive Hermitian parts of \(G_*\) obtained from the positive and negative parts of its real and imaginary Hermitian components.
For each such part \(K\), \(\|K^{1/2}Zv\|\) is a convex \(O_z(N^{-1/2})\)-Lipschitz function of the independent bounded upper vectors on this rectangle (regarded in their actual real supports).
The bounded-product convex-distance inequality as in the [fixed-site Schur concentration](Yin_C_F0376_v10.md#fixed-sites) gives exponential \(e^{-c_{z,R}N}\) fixed-tolerance tails.
Its applicability to two possibly dependent real coordinates in a single site follows by treating that site as one independent block of fixed bounded diameter: for a subgradient the contribution on changing block \(b\) is bounded by the diameter times the Euclidean norm of the subgradient on that block, and these squared norms sum to the squared Lipschitz bound in the convex-distance proof.
The squared mean is uniformly bounded, and integrating these tails compares the squared median to the squared-norm expectation up to \(o(1)\).
A fixed sufficiently fine net of size \(\exp(O(|D|))\) and Hermitian polarization yield norm closeness of \(Z^*G_*Z\) to its mean to any prescribed fixed precision.
The core \(H_{DD}\) is itself \(o(1)\) in norm to fixed precision except with the same exponential type of failure: for each unit vector its scalar quadratic form is centered with bounded independent summands and sum of squared bounded-difference lengths \(O_R(1/N)\); use the net again.
The Schur inverse then approximates \(I_D\otimes M(z)\), both inverse norms bounded at fixed \(\Im z\) by the negative imaginary margins and the free Dyson identity.
No uniform bound as \(z\) approaches zero is involved.

To obtain (3) for a word \(w_1\cdots w_d\), use auxiliary channels \(0,\ldots,d\) and take the selfadjoint path pencil with entry \(W_{w_i}^R\) between \(i-1\) and \(i\) in both directions.
The \((0,d)\) block of its \(d\)th power is exactly that word, since the only length-\(d\) walk between those channels is the direct path.
On the bounded-core norm event, a finite expansion of \((H-z)^{-1}\) through degree \(d\) has error \(O_d(|z|^{-d-2})\) for sufficiently large \(|z|\), uniformly over these subspaces.
Use \(d+1\) distinct fixed points \(z=iL b_j\) with fixed distinct \(b_j>0\); the Vandermonde inverse extracting the \(d\)th moment costs \(O(L^{d+1})\).
Choose \(L\) large first, leaving \(O(1/L)\), and only then the fixed precision of the resolvent comparisons.
The free moments admit exactly the same extraction.
The bounded-core norm event can be chosen with polynomially small failure of any fixed degree by the even-moment comparison above; the full-size norm bounds suffice simultaneously over all prefixes.
This proves (3) for the required finite list and sums.
By (2), choosing \(\varepsilon_0\) sufficiently small transfers all the tested fixed-degree compressions to \(W^0\).
Taking \(R\) large brings \(\sigma_j\) close to one, so the resulting margins may be computed at the standard free tuple with \(\rho\) close to one.
In what follows it suffices to attain a *fixed* compression accuracy preserving a positive Gram margin; no infinite collection of words or uniformity over unconditioned choices of \(D\) is asserted.

<a id="defects"></a>
## The bounded base equations with all exceptional amplitudes retained

Take a true unit right low vector \(f\) with \(\|\mathcal L f\|\le a_N\) for any inverse-polynomial \(a_N\to0\) as required below, and write \(w=f_0,\ q=f_a\) when the latter channel occurs.
Use \(S_M\) for this old prefix's exceptional sites and suppress \(M\) on the base arrays.
There are vectors \(g_b\) in \(\mathbb C^{S_M}\), one per channel, such that \(\mathcal L^0 f=\iota_{S_M}g+e\) with \(\|e\|\le a_N\): take \(g\) from \((\mathcal L^0-\mathcal L)f\), supported there since the pencil is affine.
Absorb the insertion into the notation and identify every \(g_b\) as physically supported there.
Its magnitude is not controlled by an entrywise estimate on any discarded value.
Writing \(A^0=c_0+T^0,\ B^0=h(X^0,Z^0)+X^0Y^0+Y^0X^0+\sum\alpha_\ell Z_\ell^0 Y^0 Z_\ell^0\), the auxiliary rows give, with total error \(O(a_N)\) below on (2),
\[
 \begin{split}
 f_v&=X^0w-g_u,\qquad f_u=Y^0w-g_v,\\
 f_{r_\ell}&=Z_\ell^0 w-g_{p_\ell},\qquad
 f_{p_\ell}=\alpha_\ell Y^0 Z_\ell^0 w-\alpha_\ell Y^0g_{p_\ell}-g_{r_\ell}.
 \end{split}
\]
The root row and the last row yield
\[
  B^0w+\lambda q=J_0g+O(a_N),\qquad
    \epsilon A^0 q+\lambda w=g_a+O(a_N),\qquad
  J_0g=g_0+X^0g_v+Y^0g_u+\sum_\ell
           \bigl(Z_\ell^0g_{r_\ell}+\alpha_\ell Z_\ell^0Y^0g_{p_\ell}\bigr).
\]
Thus \((A^0B^0-\omega)w=Jg+O(a_N)\) with \(Jg=A^0J_0g-(\lambda/\epsilon)g_a\).
At zero retain only \(B^0w=J_0g+O(a_N)\) and the auxiliary graph.
For the left frame the identical computation at \(\bar\lambda,\bar\omega\) uses \(\mathcal L^*\) with the same genuine Hermitian bases.

The scalar polynomials forming the columns of \(J_0\) are the distinct monomials \(1,x,y,z_\ell,\alpha_\ell z_\ell y\).
At nonzero \(\omega\) the columns of \(J\) are their left products by \(c_0+t\), and the additional nonzero constant \(-\lambda/\epsilon\).
These sets are complex-scalar linearly independent: the leading initial letter \(t\) appears in no old monomial or the additional constant; its coefficient forces each corresponding coefficient to vanish.
The \(L^2\) Gram of each set at the free semicircular tuple has a strictly positive least eigenvalue by faithfulness.
The same is true near scale \(\rho=1\) and for the sufficiently small variance perturbations at large \(R\).
Apply (3) to all scalar products \(p_i^*p_j\) of these finitely many columns and both adjoint levels.
It gives \(\|\sum p_i(W^0)g_i\|\ge b\|g\|\) for all vectors supported on \(S_M\) simultaneously, by the finite block Gram and (2).
It follows that \(\|g\|\le C(\|w\|+a_N)\).
The displayed graph and, where used, the root equation give \(\|f\|\le C(\|w\|+a_N)\).
Thus every true low unit vector on either side has \(\|w\|\ge c>0\), irrespective of all the original tail values.

A second application of the same sparse Gram to the two columns \(1,x\) ensures
\[
   \|P_{S_M^c}X^0 \iota_{S_M} v\|
        =\inf_{h\in\mathbb C^{S_M}}\|X^0\iota_{S_M}v+\iota_{S_M}h\|
                                                   \ge b'\|v\| .
\]
Consequently on (2), for *every* unit \(v\), either \(\|P_{S_M^c}v\|\) or \(\|P_{S_M^c}X^0 v\|\) is bounded below by a fixed positive number.
For the second alternative when the complement part of \(v\) is small, use this inequality on \(P_{S_M}v\) and subtract \(C\|P_{S_M^c}v\|\).
These statements require no control on a tail singular value or on a tail-dependent direction of the true pencil itself.

<a id="hidden-middle"></a>
## Conditioning the genuine middle rectangle after the defect space is known

In this prefix reveal the flag locations, all the other base colors and the middle base diagonal and the *entire base \(Y^0\) entries meeting \(S_M\)*.
The range \(\mathcal E=J(\mathbb C^{m|S_M|})\), or \(\mathcal E=J_0(\mathbb C^{m|S_M|})\) at zero, is then known: the only occurrences of \(Y^0\) in the column list above are \(Y^0\iota_{S_M}\) and \(Z_\ell^0Y^0\iota_{S_M}\).
Its dimension is at most \(m|S_M|\).
Use the projection \(\Pi\) onto its orthogonal complement.
For each normalized true low root the bounded-base tested map
\[
  \Pi(A^0 B^0-\omega),\qquad\text{or at zero }\Pi B^0
\]
has residual \(O(a_N)\).
Its norm as a map on \(w\) is bounded on (2). The projection includes the entire tail-defect range before any unseen middle base entry is used.

For each frozen tested unit vector apply the [genuine rectangle estimate](Yin_C_F0387_v2.md#rectangle) only inside \(S_M^c\).
At nonzero \(\omega\) its left polynomial columns are \(A^0X^0,A^0,A^0 Z_\ell^0\), while at zero they are \(X^0,I,Z_\ell^0\).
Their complex-scalar independence follows from the distinct monomials, and in the former case the independent \(t\)-letter.
All combinations retain their macroscopic singular lower counts on the favorable native bases: the free positive \(L^2\) Gram and the bounded free norms give the uniform fixed-threshold free counts, and the original weak law and row-rank concentration transfer a fixed mesh to the true arrays.
Passing from the true inputs to the base changes fixed polynomial ranks by at most \(C|S_M|\) and (2) extends the mesh to the sphere, with uniform slack.
These are guards on the non-middle base colors only.
The right features are \(v,X^0v,\alpha_\ell Z_\ell^0 v\); one of their restrictions to \(S_M^c\) has norm bounded below by the preceding two-column compression.
The proof of the rectangular inequality therefore chooses its small panel wholly within \(S_M^c\) (partition that complement into a fixed number of comparable panels) and imposes all the old left adjoint images to vanish both on that panel and on \(S_M\), costing only \(O(|S_M|)\) extra dimensions.
The rectangle of the remaining cross edges has its independent original *conditional-small* law, with any permitted reflection and with its mean treated as an additional known shift.
The real support covariance and the constants in the original translated norm inequality are uniform for these triangular small laws: their centered variances, or the positive covariance eigenvalues on the plane, converge to those of the fixed law, their squared moduli are uniformly integrable, and a fixed bounded nondegenerate truncation of the original draws supplies the separated projections used in that inequality.
Thus the conditional fixed-unit test has failure \(C e^{-cN}\) at fixed positive width, uniformly over admitted shifts.
We charge the favorable full-base norm and compression events separately; none of them is imposed on the still hidden middle entries in the actual conditional probability.

For the projected border consider the small singular spaces of
\[
        P_{S_M^c}\left(\theta_x X^0+\sum_\ell\theta_\ell Z_\ell^0+bI\right),
                         \qquad |\theta_x|^2+\sum|\theta_\ell|^2=1 .
\]
For \(b\) in any fixed compact disk and on a fixed coefficient mesh the dimensions of the right singular spaces below a sufficiently small fixed width are an arbitrarily small fraction of \(N\).
The free affine form in distinct letters has no zero kernel; compactness, original fixed-height weak comparison and exponential count concentration apply on the actual arrays.
The differences to the favorable bases, and the extra output projection onto the complement of \(S_M\), cost \(O(|S_M|)\) ranks.
The bounded base norms transfer fixed coefficient meshes to all the needed nearby forms with slack.
Adjoin the sparse space on \(S_M\) and all coordinate spaces on at most \(\sqrt N\) sites to the net candidates.
They are measurable before sampling the remaining middle entries.
All these candidate unit spheres have fixed fine nets costing at most \(e^{cN/3}\) in total if the affine windows are sufficiently narrow, by the same rank fraction choice and support entropy as in the [old slice proof](Yin_C_F0387_v1.md#slice-test).
The fixed bounds on the full tested-map norm under (2) allow a fixed approximation tolerance.
Taking the union of the conditional failures at both prescribed levels excludes true normalized roots close to any of these spaces outside the old guards and \(C e^{-c'N}\).

In particular \(\|w\|\) stays bounded below after any of the required \(\sqrt N\) punctures. At \(\omega\ne0\) the last channel equation \(\epsilon A^0 q+\lambda w=g_a+O(a_N)\) shows \(\|q\|\ge c_\omega>0\), since a sufficiently small \(q\) would force \(w/\|w\|\) close to the already excluded \(\mathbb C^{S_M}\).
For a unit complex auxiliary direction \(e\), the \(x,z_\ell,t\) observations have the respective exact forms \(e_u w+e_0 f_u+d_xe_0w,\ e_{p_\ell} w+e_0 f_{p_\ell}+d_\ell e_0w,\ \epsilon e_a q\).
The \(y\) observation is \(e_v w+e_0 f_v+\sum_\ell\alpha_\ell e_{r_\ell} f_{r_\ell}\).
When \(e_0\) and all \(e_{r_\ell}\) are sufficiently small, these cannot all be arbitrarily small since the other components of \(e\) would then also be small, using \(\|f_b\|\le1\) and the root and last lower bounds.
Otherwise the \(y\) observation, after projecting off \(S_M\) and substituting the graph above, is the tested affine form on \(w\) with coefficients \((e_0,\alpha_\ell e_{r_\ell})\) of norm bounded below and bounded constant shift \(e_v\).
A sufficiently small value forces a near-vector in its excluded right singular space by the fixed mesh and singular threshold.
This gives a fixed positive full coefficient lower bound on both true low frames.
All the input and candidate guards just used hold simultaneously on the at most \(N\) deterministic near-full prefixes: the full-size flag-count and norm events are paid once, and the remaining fixed-precision conditional exceptions and fixed-polynomial rank deviations are exponential or have an arbitrarily high fixed power.
For an old property the use of these auxiliary flags establishes its actual marginal failure bound, without conditioning later independent borders on their own flags.

<a id="ordinary"></a>
## Bare-variance initialization and the actual last columns

Take \(H=\lceil\log^2(N+3)\rceil,\ n=N-4H,\ B_0=\lfloor n/\log^3(n+3)\rfloor,\ n_0=n-B_0\).
The relevant prefix scales \(\rho\) tend uniformly to one.
The old compact affine family at native scaling is full: its fixed auxiliary triangular reduction gives \(B(\rho x)\) at zero, or \(P(\rho x)-\omega\) otherwise, neither a zero free polynomial by varying the independent scalar \(y\) on a commuting specialization where the other factors are nonzero.
The [compact full affine deterministic estimate](Yin_C_F0352_v1.md#statement) for free semicircular perturbations with bounded deterministic backgrounds and the [physical finite-variance frozen-background replacement](Yin_C_F0195_v4.md#free-background) apply to this pencil exactly as in the [bare two-moment principal initialization](Yin_C_F0367_v4.md#assembly).
For clarity the first estimate is uniform over this compact full family and bounds the free small mass by a power times a power of the normalized second-moment bound of the frozen background.
In the physical comparison discard the background above a norm cutoff that is a sufficiently small inverse power of the spectral window, at its fractional rank cost \(C/M_0^2\); the truncated free power estimate then still has a positive window exponent.
Conditional bounded noise replacement and Gaussian comparison have inverse-polynomial-in-\(N\) error times fixed inverse powers of the window, uniformly over our compact drift and fixed coefficients.
Thus at \(t\ge N^{-\gamma}\) with \(\gamma>0\) sufficiently small we have a positive-power small-count bound in expectation, uniformly on these original arrays.
Original bounded-rank independent-row concentration makes the initial count below \(N^{-\gamma}\) less than \(o(n/\log^3 n)\) outside summable failure, for example using a fixed upper inverse power of \(N\) for the normalized count.
No third absolute moment of a true edge has been used at this initialization.
The same estimates and integration above \(N^{-\gamma}\), fixed-height true weak convergence and the affine positive-log tail give the finite free channel log for the initial product with deficit \(mB_0+j,\ j=H,2H\), normalized by \(mN\).
The \(O(B_0+H)\) omitted fixed-clipped factors and endpoint upper comparison have the [same vanishing costs](Yin_C_F0367_v1.md#trim).

Use the true low frames proved above at width \(a_N=N^{-10}\), decreasing it if desired.
At current deficit \(d\ge H\), if fewer than \(d/2\) old values lie below that width the old compression supplies \(2m\) extra factors at that inverse-polynomial floor.
Otherwise both complementary old projections retain at least \(d/4\) low directions.
For each fixed new unit channel their true raw maps have a fixed positive complex singular floor on this many old dimensions.
Real-support restriction preserves a fixed fractional rank, also on the real-law branch at nonreal \(\omega\).
The projected column norm test gives floor \(c\sqrt{d/N}\) with conditional failure \(Ce^{-cd}\) at both sides; a fixed-dimensional polynomial mesh and the original fresh column norm bound with conditional failure \(O(N^{-3})\) give the simultaneous channel test.
These are tests of the unconditional *original* fresh entries against their own past, since the low frames and resulting puncture and transversality estimates concern the genuine matrix alone.
The [paired physical border](Yin_C_F0366_v1.md#statement) thus gains \(2m\) factors per \(m\)-channel addition with \(O(\log N)\) log cost.
In total \(B_0\log N=o(N)\) and \(B_0(N^Ce^{-cH}+O(N^{-3}))\to0\).
Together with the full-size favorable-base old guards, the two trimmed principal logarithms approach the same finite free channel log in probability along the favorable sizes.
The \(H\log^-s_{2H+1}/(mN)\) adjacent loss tends to zero by subtracting them on their common genuine terminal prefix.

For the final \(4H\) original sites use the [real-law terminal](Yin_C_F0387_v1.md#return) or the [full-plane ordered terminal](Yin_C_F0387_v2.md#terminal), with \(K=\lfloor N^{1/25}\rfloor\) and fixed group degree \(2m\).
We detail why the change in moments preserves every input to that comparison.
The pole fibers and the constant coefficient source matrices are identical to the fixed free ones in those statements.
The positive fractional ranks of the regularized genuine distinct-panel inverse tests use only fixed-height bounded truncation and the original Hermitian weak mixed law with deterministic site panels; the real branch uses its genuine common transpose tuple and the planar branch its separate ordered row and column modes.
Restoration on the true old singular spaces removes small *fractional rank* by the original weak no-atom law, with bounded row-rank fixed-tolerance concentration. The ratio tests are evaluated only on already successful old histories, with arbitrary old amplitudes.
At the first gap, approximate singular finite original inputs by regular tuples on the full real or Hermitian coefficient domain as appropriate and remove only \(O(H)\) additional ranks in each fixed channel block as in those proofs.
Consequently the finite matched complementary and full targets, and all their ordered mixed zeros, have their original margin on the old physical data.
Only the punctured root estimates at the first gap required new work for bare variance, and they have been proved above on both sides.
They survive deletion of the \(O((HK)^2)<\sqrt N\) whole sites used by the true boxes.
The full genuine pencil has norm \(\le C N^2\) except with \(O(N^{-3})\) failure by the actual second moments, so its largest gap \(s_r<N^{-A_*H}s_{r+1}\) places the old bottom in the actual \(a_N\) layer when \(r>0\) and controls each restored small-mode term as before.
Fix all diagonals and edges internal to the new sites, then use \(r\le2H\) actual groups simultaneously, or the old ordinary determinant at \(r=0\).
The early linear slots select the original \(x\) color, and the late ordered pairs are actual original colors in both law classes.
The per-site difference tensor test uses the positive covariance of the raw input on its fixed real support and uniform integrability of the product of \(2m\) independent squared vector norms, valid with only second moments.
The [reverse column estimate](Yin_C_F0376_v15.md#return) then costs \(O(H)(K/(2H+1))^{-1/2+o(1)}\) altogether for the start and the later actual regular sites.
The additional normalized log cost \(O(H^3\log N/N)\) and the adjacent loss vanish.
All failures of old guards, including the favorable base approximation, tend to zero in marginal probability along the chosen dimensions; the original probability bounds do not condition the future tail flags or values.

The exact finite and free determinant identities now give the required ordinary lower comparison for nonzero \(\omega\).
At zero combine the \(B\) ordinary lower bound and \(c_0+T\) on the *same* favorable sizes, using [the real scalar affine theorem](Yin_C_F0353_v2.md#statement) or, in the planar case, [the strictly positive mirror covariance theorem](Yin_C_F0186_v15.md#statement), since \(|\mathbb E\xi_T^2|<1\).
For each \(j\) choose a strictly larger favorable dyadic dimension where the one-size lower failure at precision \(1/j\) is at most \(2^{-j}\).
These choices use only one-dimensional-in-size marginal laws.
Borel--Cantelli gives an almost-sure lower comparison on this deterministic subsequence for every admissible coupling, and the [true clipped upper bound](Yin_C_F0186_v4.md#statement) gives the full-size upper limit in each such coupling.
This proves the claimed ordinary limsup for the actual unbounded inputs with no moment surplus and with no exclusion of any prescribed real or complex center.

## Current assessment
[Selected decision](#decision-all-colors-bare-reviewed)

## Assessment history

### Decision all-colors-bare-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:18 |
| status | open |
| reason | On favorable original sizes every tail amplitude appears in a defect on a sparse physical set. A positive polynomial Gram on that set controls the whole old singular frame, and the remaining unobserved middle rectangle excludes its small candidate spaces. Independent whole-proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bare original laws](#statement) | Every color only needs its second moment; all-real or all full-plane, fixed center and polynomial, arbitrary coupling and a deterministic dyadic witness. |
| argument | [Raw sizes and conditioning](#argument) | Favorable dyadics, independent conditional-small arrays and arbitrary true original tail amplitudes on a sparse union. |
| support | [Entire sparse-site polynomial Gram](#sparse-moments) | Complex finite-dimensional Schur concentration, fixed positive heights, bounded-core word recovery and the norm approximation regime. |
| support | [True old defect](#defects) | Row-by-row elimination, independent free word columns, true root lower bound for left and right low vectors. |
| support | [Hidden middle rectangle](#hidden-middle) | Exact set of disclosed original base entries, affine right-space entropy, both true low frames and punctures. |
| support | [Ordinary transfer](#ordinary) | Bare two-moment principal initialization and borders, original phase-dependent terminal, shared zero factors and limsup quantifiers. |
| dependency | [Real original family](Yin_C_F0387_v1.md#return) | Genuine common transpose kernel, complementary target and raw real terminal. |
| dependency | [General Hermitian rectangle and planar terminal](Yin_C_F0387_v2.md#statement) | One-sided physical rectangle for the low-space test and separated ordered true full-plane return. |
| dependency | [Bare tail schedule and sparse Schur comparison](Yin_C_F0376_v10.md#sizes) | Favorable second-moment scales, bounded small background and fixed sparse-site Schur concentration. |
| dependency | [Even-walk moments](Yin_C_F0373_v5.md#core-norm) | Dimension-explicit operator norm bound on the centered small core and middle layer. |
| dependency | [Uniform compact full affine estimates](Yin_C_F0352_v1.md#statement) | Free power bound with tracial second-moment control of the deterministic background. |
| dependency | [Bare physical comparison](Yin_C_F0195_v4.md#free-background) | Actual bounded block replacement and Gaussian comparison at a polynomial lower window. |
| dependency | [True initialization](Yin_C_F0367_v4.md#assembly) | Ordinary retained log at an inverse-polynomial clip with original finite variance. |
| dependency | [Original supported norm bound](Yin_C_F0367_v7.md#support) | Actual rectangular upper or conjugate coordinate sampling and conditional translated norm. |
| dependency | [True paired border](Yin_C_F0366_v1.md#statement) | Two original \(m\)-channel rows and columns per addition. |
| dependency | [Whole-site reverse coefficient](Yin_C_F0376_v15.md#return) | Original two-copy tensor test and independent new column histories. |
| dependency | [Zero real factor](Yin_C_F0353_v2.md#statement) | Bare second moment and original scalar affine dyadic convergence. |
| dependency | [Zero planar factor](Yin_C_F0186_v15.md#statement) | Positive mirror-pair covariance and its ordinary logarithm. |
| dependency | [Full-dimensional upper bound](Yin_C_F0186_v4.md#statement) | All-size ordinary upper inequality at the stipulated center and true positive-log control. |

### Decision all-colors-bare-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:25 |
| status | proved |
| reason | The independent original-law review verified the sparse-site word Gram, all-channel tail defect equations, remaining middle entries and terminal on the two stated support classes. The favorable dyadic witness and ordinary full-dimensional limsup hold with only second moments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All-color bare-variance product](#statement) | Each prescribed complex point, every coupling, a deterministic favorable dyadic witness and the full ordinary limsup for all-real or all full-plane upper laws. |
| argument | [Conditional-small base](#argument) | Genuine flags and original arbitrary tail amplitudes with favorable-size second-moment control. |
| support | [Sparse-site moment comparison](#sparse-moments) | Fixed-height Schur comparison and finite-word Grams on the independent sparse sites. |
| support | [Low-space defect equations](#defects) | Uniform root-channel control on both true old frames. |
| support | [Unexposed middle entries](#hidden-middle) | Tail-column measurability and the genuine conditional rectangle after revealing only the needed base coordinates. |
| support | [Ordinary original return](#ordinary) | Bare two-moment principal trim and terminal recovery on common sizes. |
| review | [Independent complete review](../audits/reviews/Yin_R_F0390_v3.md#bare-middle-product) | Whole claim, all original moments, genuine joint data, fixed support restrictions and two precise dimension quantifiers. |
