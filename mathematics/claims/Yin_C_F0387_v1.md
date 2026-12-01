---
author: Yin
---

# Original projection bounds for matrix polynomials linear in one color and ordinary determinants of independent-factor products

<a id="statement"></a>
## A conditional test for rectangular polynomial matrices

Let the background consist of finitely many independent real symmetric Wigner colors with fixed centered unit-variance real strict-upper laws and fixed centered real diagonal laws of finite second moment, at normalization \(N^{-1/2}\).
Let \(Y\) be another independent original real symmetric Wigner color with the same moment assumptions; its diagonal may be identically zero.
Fix real polynomial columns \(U_\nu\) of size \(m\)-by-one and real polynomial rows \(V_\nu\) of size one-by-\(q\) in the background colors, \(1\le\nu\le d\), with all of \(m,q,d\) fixed.
Thus their physical evaluations have sizes \(mN\)-by-\(N\) and \(N\)-by-\(qN\), respectively.
Assume the columns \(U_\nu\) are linearly independent over the real *scalars* as formal noncommutative polynomial columns.
This finite test may be performed on the coefficients of their words.
For any background \(mN\)-by-\(qN\) shift \(D\) put \(M=D+\sum_\nu U_\nu Y V_\nu\).
There are fixed \(\delta,b,c,C>0\) such that, on background events of probability at least \(1-Ce^{-cN}\) for all sufficiently large \(N\), the following holds simultaneously as a conditional probability statement.
For every fixed \(w\in\mathbb C^{qN}\) with \(\Gamma(w)=\max_\nu\|V_\nu w\|>0\), every complex orthogonal output projection \(\Pi\) of codimension at most \(\delta N\) and every \(h\in\mathbb C^{mN}\),
\[
 \Pr\bigl\{\|\Pi M w-h\|\le b\,\Gamma(w)
       \,\bigm|\,\text{background},\operatorname{diag}Y\bigr\}\le C e^{-cN}.       \tag{1}
\]
The tested objects and shift may depend measurably on the conditioning data; they must be fixed before the independent strict-upper entries of \(Y\) are drawn.
A bound for a \(Y\)-dependent candidate follows if it lies close to a sufficiently small measurable net of such fixed tests and the norm cost of this approximation is paid.
If one row \(V_\nu\) is the identity in the scalar-channel case, \(\Gamma(w)\ge\|w\|\).

<a id="application"></a>
## A multi-color ordinary determinant including atomic original laws

Fix \(k\ge1\), nonzero real \(\alpha_1,\ldots,\alpha_k\), a real constant \(c_0\) and an arbitrary real scalar affine polynomial \(h(x,z_1,\ldots,z_k)\).
Let \(T,X,Y,Z_1,\ldots,Z_k\) be independent original **real** symmetric Wigner colors with fixed centered unit-variance strict upper laws of finite **fourth** moment and arbitrary fixed centered real diagonal laws of finite second moment.
They may have different laws, zero diagonals or only atoms.
Use
\[
  B=h(X,Z_1,\ldots,Z_k)+XY+YX+\sum_{\ell=1}^k\alpha_\ell Z_\ell Y Z_\ell ,
                      \qquad P_N=(c_0+T)B .
\]
Each of the \(k+2\) appearances in the linear map on \(Y\) uses the same original matrix and every reflected input is sampled only once.
The first factor has its own independent color \(T\); no positivity is imposed on it.
For every prescribed \(\omega\in\mathbb C\), with \(P_{\rm f}\) the same polynomial evaluated at independent standard semicirculars, the ordinary normalized logarithm satisfies
\[
             N^{-1}\log|\det(P_N-\omega I)|\ \longrightarrow\
                                \tau\log|P_{\rm f}-\omega|
\]
in probability through all dimensions and almost surely along the whole dyadic sequence under each coupling.
The free value is finite and the full almost-sure limsup equals it under every such coupling.
These are fixed-center conclusions, with no free-resolvent, pulse or regular-bulk assumption.
They give classes of the [scalar prescribed-point problem](../tasks/Yin_T_F0014_v1.md#contract) and of the corresponding word-chain pencils.
The conditional test (1) itself has only second-moment hypotheses.

<a id="argument"></a>
<a id="large-rank"></a>
## Large singular ranges from polynomial columns

At a free real semicircular tuple the scalar-polynomial identities are faithful.
Thus \(\|\sum_\nu\theta_\nu U_\nu\|_{L^2}^2\), using the trace on the right scalar coordinate, is a positive definite quadratic form on \(\mathbb R^d\), by the formal independence.
The free operator norms of these finite polynomial columns are bounded uniformly on the unit coefficient sphere.
Consequently every unit combination has a fixed positive fraction of its \(N\)-normalized singular mass above a fixed positive threshold, uniformly on that compact sphere.
For the original physical matrices the [finite-variance weak polynomial law](Yin_C_F0186_v4.md#statement) applies to each of their fixed Hermitian dilations, including the rectangular columns by appending the other channel coordinates.
Choose a fixed \(H\) greater than all individual free norms.
With arbitrarily small prescribed fractional rank loss all individual \(U_\nu\)'s can be truncated at singular value \(H\) for large \(N\).
Changing one whole independent upper-row group in the original inputs changes the fixed-degree polynomial arrays and their Hermitian dilations by bounded rank, so each fixed-tolerance fractional count has exponentially small deviation from its expectation.
In particular we can require every norm truncation to have rank loss at most \(\varepsilon N\) with such failure.
At a sufficiently fine *fixed* net of combinations the original arrays have at least \(cN\) singular values above \(b_0>0\) by the same convergence and concentration.
On the truncated matrices a fixed net extends this with slack to the entire sphere in norm.
Restoring the original large singular ranges costs at most \(d\varepsilon N\) ranks in any combination.
Choose \(\varepsilon\) small compared to the rank surplus.
We thus have simultaneously the uniform macro-scale lower count for all \(\sum\theta_\nu U_\nu\) and enough bounded left singular ranges for each separate \(U_\nu\).
This construction does not bound the full norms of the untruncated original polynomial matrices.

<a id="strict-upper"></a>
## The spread is already on genuinely independent strict-upper values

First take real \(w\) and a real output projection.
Divide \(v_\nu=V_\nu w\) by \(\Gamma(w)\) so that \(\max_\nu\|v_\nu\|=1\).
Choose \(a=v_{\nu_*}\) for a maximizing index, and set \(\theta_\nu=\langle v_\nu,a\rangle\); its Euclidean coefficient norm lies in \([1,\sqrt d]\).
On a real output test \(u\) the transpose of the linear map from the raw strict-upper variables to \(\Pi\sum U_\nu Y V_\nu w/\Gamma(w)\) has, up to \(N^{-1/2}\), off-diagonal coefficients \(F_{ij}+F_{ji}\), where
\[
                      F=\sum_\nu (U_\nu^\mathsf T u)v_\nu^\mathsf T .
\]
Choose \(u\) in the macroscopic left singular range of \(\sum_\nu\theta_\nu U_\nu\) on which the transpose has floor \(b_0\), intersected with the range of \(\Pi\).
Also remove the left singular spaces above \(H\) for each \(U_\nu\), and require every \(U_\nu^\mathsf T u\) to be orthogonal to the span of the \(v_\mu\)'s.
The latter costs at most \(d^2\) real dimensions.
Then \(\|F\|_{\rm HS}\ge\|F a\|\ge b_0\|u\|\), and the column spaces of \(F,F^\mathsf T\) are orthogonal; in particular \(\|F+F^\mathsf T\|_{\rm HS}^2=2\|F\|_{\rm HS}^2\).

It remains to remove the diagonal coefficients, which may have no independent randomness.
Choose a set \(S\) of at most \(\varepsilon N\) sites containing the largest values of \(\sum_\nu |(v_\nu)_i|^2\); outside \(S\) these sums are at most \(C_d/(\varepsilon N)\).
Impose \(P_S U_\nu^\mathsf T u=0\) for all \(\nu\), losing at most \(d\varepsilon N\) more dimensions.
Then
\[
 \|\operatorname{diag}F\|_2^2
       \le \frac{C_d}{\varepsilon N}\sum_\nu\|U_\nu^\mathsf T u\|^2
       \le \frac{C_d H^2}{\varepsilon N}\|u\|^2 .
\]
With the earlier \(\varepsilon,\delta\) sufficiently small this leaves a real subspace of dimension at least \(c'N\).
Its strict-upper coefficient norm is bounded below by \(c' N^{-1/2}\|u\|\) for all sufficiently large \(N\).
Min-max and the [original translated projection inequality](Yin_C_F0367_v7.md#support) for the independent fixed real upper law yield (1), with the diagonal and all other shifts frozen.
No lower bound on a sum of correlated reflected copies was used.

For a complex \(w\), either its real or imaginary part gives \(\max_\nu\|V_\nu(\cdot)\|\ge \Gamma(w)/\sqrt2\), as all the background polynomial coefficients and matrices are real.
For a complex projection use the conjugation-invariant subspace \(\operatorname{ran}\Pi\cap\overline{\operatorname{ran}\Pi}\), whose complex codimension is at most \(2\delta N\).
Its real orthogonal projection tests the chosen real or imaginary part of the shifted output with no larger norm.
Use the real proof with the doubled codimension budget.
This also allows an arbitrary complex inhomogeneous shift, since its corresponding projected component is fixed.

In particular, suppose after revealing background data a candidate unit vector is approximable by one of \(e^{o(N)}\) such unit vectors, each with \(\Gamma\ge b_1>0\), at a mesh whose product by the physical tested-map norm is \(o(1)\).
Then its tested residual cannot tend to zero on that event except with probability \(e^{-\Omega(N)}\), along with any separately paid norm exceptional event.
The same reasoning permits \(e^{\varepsilon N}\) tests when \(\varepsilon<c\) and a fixed sufficiently small norm approximation error.
This is the use of (1) for the true old singular spaces below.

<a id="pencil"></a>
## A real or complex symmetric pencil with fixed channel dimension

First let \(\omega\ne0\).
For real \(\omega\) put \(\epsilon=\operatorname{sgn}\omega,\ \lambda=\sqrt{|\omega|}\); for nonreal \(\omega\) put \(\epsilon=1\) and choose either \(\lambda\in\mathbb C\) with \(\lambda^2=\omega\).
In both conventions \(\lambda^2/\epsilon=\omega\).
Use \(m=4+2k\) channels in the order root \(0\), \(u,v\), pairs \(p_\ell,r_\ell\) and final channel \(a\).
The diagonal at root \(0\) is \(h\).
The root couples to \(u,v,p_\ell,a\) by \(X,Y,Z_\ell,\lambda I\), respectively.
The auxiliary \(uv\) pivot is the negative exchange.
Each \(p_\ell r_\ell\) pivot is \(\left(\begin{smallmatrix}0&-I\\-I&\alpha_\ell Y\end{smallmatrix}\right)\), and channel \(a\) has diagonal \(\epsilon(c_0+T)\).
All unlisted blocks vanish; all couplings are repeated by ordinary transpose.
Thus the pencil \(\mathcal L\) is real symmetric at real \(\omega\) and complex symmetric at nonreal \(\omega\), with the same real variable coefficient matrices and original real Hermitian input matrices.
Eliminating the auxiliary exchanges gives \(B\) at the root and leaves the constant crossing \(\lambda I\) against the last channel.
Eliminating after a block interchange gives determinant modulus \(|\det(P_N-\omega I)|\).
The \(|\lambda|\) factors introduced by the chosen constant pivot cancel exactly, just as in the [six-channel gauge](Yin_C_F0373_v24.md#genuine-cut).
The unit triangular and constant pivot factors give the identical free determinant relation, with the channel log normalized by \(1/m\).
At \(\omega=0\) drop channel \(a\) and the crossing and apply the construction to \(B\) alone; this uses \(m=3+2k\).
The first scalar factor \(c_0+T\) then has the [ordinary real affine limit](Yin_C_F0353_v2.md#statement) in probability and along all dyadics almost surely, on the same sizes as the conclusion below.

All original physical generator norms have a fixed upper bound with vanishing probability of failure and summable dyadic failure under the stated fourth upper moments.
For detail, cut each raw strict-upper variable at \(\sqrt N/\log^3(N+3)\) and center the bounded part.
Symmetrization against an independent copy and the [even-walk comparison](Yin_C_F0373_v5.md#core-norm) give a fixed norm bound for this part: signed even edge moments of the symmetric difference are bounded by its variance times the maximum amplitude to the remaining powers, at \(\ell=\lceil\log^2(N+3)\rceil\).
The resulting GOE bound is \(O(1)+O(\log^{-3}N\sqrt\ell)\) in norm moment root, and Markov gives summable fixed-bound failures.
The omitted mean has physical norm \(o(1)\) since \(\sqrt N|\mathbb E[\xi\mathbf1_{|\xi|>T}]|\le C\sqrt N T^{-3}\) at that threshold.
Up to raw size \(\sqrt N\) the larger graph has degree at most one with failure \(O(N^{-1}\log^{24}(N+3))\) by the fourth moment and the union over two incident edges.
Beyond \(\sqrt N\) no edge occurs outside vanishing and dyadically summable failure, since \(\sum_j 2^{2j}\Pr(|\xi|>2^{j/2})<\infty\).
For each true diagonal the bound uses \(\sum_j2^j\Pr(|d|>2^{j/2})<\infty\) by its second moment.
This proves the claimed common norm guard and it passes to every prefix.
In particular testing nets for (1) may use a fixed physical norm tolerance.

<a id="slice-test"></a>
## Thin spaces measurable in the remaining colors

For \(M=N-o(N)\) old sites divide the full pencil by \(\rho=\sqrt{M/N}\) to pass to native scaling with drift \(D_0/\rho\) and fixed variable coefficients.
For every \(\rho\) in a compact interval about one the free native pencil has no zero kernel.
Indeed after multiplication by \(\rho\) the nonzero scalar polynomial at the independent free generators scaled by \(\rho\) is \(B(\rho s)\) at zero, or \(P(\rho s)-\omega I\) in the other case, with precisely the boundedly invertible auxiliary pivot used above.
Alternatively choose commuting scalars with \(2x+\sum\alpha_\ell z_\ell^2\ne0\), and \(c_0+t\ne0\) if needed, and vary \(y\) to produce a nonzero original determinant.
The free scalar-field realization then gives the full affiliated inverse.
The [uniform third-moment affine count](Yin_C_F0195_v2.md#statement) therefore applies to this compact drift family, for either a real or a nonselfadjoint complex pencil.
There are \(0<\beta\le1,\ \gamma>0\) so at \(a_N=C_0 N^{-\gamma}\), \(\#\{s(\mathcal L_M)\le t\}\le C N t^\beta\) simultaneously for \(a_N\le t\le1\) and the near-full prefixes below.
The fixed net, expectation estimate and independent-row bounded differences in that proof give exponentially small failures \(N^{C}\exp(-cN^{1-2\gamma\beta})\) before the union over at most \(N\) prefixes; take \(\gamma\) sufficiently small.
Fixed-height weak clipped convergence and positive-log tail control hold for the same original finite-variance affine matrices.

Apply (1) with \(m=q=1\), \(U=(X,I,Z_1,\ldots,Z_k)\), \(V=(I,X,\alpha_1Z_1,\ldots,\alpha_k Z_k)^\mathsf T\), and background shift \(h\).
These columns are formally linearly independent; \(\Gamma(w)\ge\|w\|\).
At \(\omega\ne0\) choose a small fixed \(\eta_0>0\) and \(\Pi=\mathbf1_{|c_0+T|>\eta_0}\).
This is a real projection measurable before the strict-upper middle color, omitting a small fixed fraction of output sites in dimension by the one-color semicircle law and independent-row count concentration.
If \(-c_0\) is outside the semicircle this fraction can still be taken arbitrarily small.
At \(\omega=0\) use \(\Pi=I\).
For fixed unit \(w\) the translated test is
\[
        \|\Pi B w -\omega (A|_{\operatorname{ran}\Pi})^{-1}\Pi w\|,
                 \qquad A=c_0+T,                                   \tag{2}
\]
where the second term is simply absent at zero.
It has conditional probability \(Ce^{-cN}\) of falling below a fixed positive number.
The capped norm in the sense of the preceding full-size bounds is used only to control approximation over nets; (2) samples the true upper coordinates without imposing their norm guard.
Native prefix scales differing by \(1+o(1)\) do not change the margins in (1), since the individual tested column polynomials here are just \(I\) and the original single colors.
The same conditioning is valid on each true old prefix.

Consider all normalized complex linear forms
\[
         F_{\theta,b}=\theta_0 X+\sum_{\ell=1}^k\theta_\ell Z_\ell+bI,
                   \qquad \sum_{\ell=0}^k|\theta_\ell|^2=1 .
\]
On every fixed compact set of \(b\)'s the fraction of right singular values below a sufficiently small fixed window is uniformly as small as prescribed.
In the free comparison each affine scalar expression has no kernel by the embedded free field, since the nonzero linear coefficients occur on distinct free variables.
Compactness and continuity in measure of these bounded free operators give uniform convergence of their small singular masses to zero (equivalently use their continuous positive-height trace kernels).
On the physical arrays a fixed finite parameter net, bounded-generator norm and fixed-clip weak singular convergence give the same cut with slack.
Independent upper-row replacement gives exponential fixed-tolerance failures on the finite net and all deterministic prefixes, along with the already paid physical norm event.
Centers outside a fixed large disk cannot have small singular values on that norm guard by the reverse triangle inequality.
No independence of \(\Re\theta,\Im\theta\) or normality of \(F_{\theta,b}\) is involved.

Consequently, conditional on \(T,X,Z_1,\ldots,Z_k\) and the middle diagonal, the test (2) excludes a unit \(w\) lying close to the small right singular spaces of a fixed sufficiently fine net of those affine forms and giving vanishing residual.
More explicitly, on the full norm guard the tested map in (2) has a fixed upper norm.
Choose a fixed small approximation tolerance \(a'>0\) for which the cost is below one quarter of the translated-ball radius.
Choose the rank fractions of the candidate spaces so small that their unit \(a'\)-nets in real or complex coordinates cost at most \(e^{cN/4}\).
Then choose the fixed width of the affine small-value windows to achieve those fractions.
For any needed prescribed lower coefficient size, take a finite parameter mesh small relative to width times \(a'\).
The union costs \(e^{-c'N}\) in (2), and also allows nets over all coordinate subspaces with at most \(\sqrt N\) deleted or retained sites, since those choices use only \(e^{o(N)}\) vectors.
These sets were chosen without using the true strict-upper \(Y\) entries; its high-probability norm event is paid after taking this union.

Write \(f\) for any unit right low vector of the true symmetric pencil, \(\|\mathcal L_M f\|\le a_N\), \(w=f_0\) and \(q=f_a\) when the latter channel occurs.
Its auxiliary rows give, up to \(O(a_N)\) in norm, the graph
\[
 f_u=Yw,\qquad f_v=Xw,\qquad
           f_{p_\ell}=\alpha_\ell Y Z_\ell w,\qquad f_{r_\ell}=Z_\ell w .
\]
For \(\omega\ne0\), the two other rows yield \(Bw+\lambda q=O(a_N)\), \(\epsilon A q+\lambda w=O(a_N)\).
Bounded generators imply both \(\|w\|,\|q\|\ge c_\omega>0\); at zero \(Bw=O(a_N)\) and \(\|w\|\ge c>0\).
Thus the unit root vector \(w/\|w\|\) has residual \(o(1)\) in (2).
It stays a fixed distance from every coordinate subspace of at most \(\sqrt N\) sites by the preceding union.
In particular arbitrary deletion of that many sites preserves a fixed positive root-channel norm throughout the true low subspace.

For the projected border fix a real or complex unit channel \(e\).
Use the actual complex **bilinear** coefficient tests \(e^\mathsf T C_\nu f\) for every raw color, with no conjugation of the real physical variables.
Write \(h=d_0+d_x x+\sum d_\ell z_\ell\).
On the above graph those tests are, up to \(O(a_N)\),
\[
 \begin{split}
 &(e_0Y+d_x e_0+e_u)w,\qquad
          (e_0 X+e_v+\sum_\ell\alpha_\ell e_{r_\ell}Z_\ell)w,\\
 &(\alpha_\ell e_0 YZ_\ell+d_\ell e_0+e_{p_\ell})w
                         \quad(1\le\ell\le k),\qquad \epsilon e_a q .
 \end{split}
\]
The last test is absent at zero.
There is a uniform positive lower bound for the concatenated norm.
To see this first choose a sufficiently small fixed \(d'>0\).
If \((|e_0|^2+\sum_\ell|\alpha_\ell e_{r_\ell}|^2)^{1/2}<d'\), then \(e_0,e_{r_\ell}\) are all small.
The displayed \(x,y,z_\ell,t\) tests could all be small only if \(e_u,e_v,e_{p_\ell},e_a\) too were bounded by \(C d'\) plus arbitrarily small errors, by the root and last-channel lower norms.
Choose \(d'\) so this contradicts \(\|e\|=1\).
Otherwise a small \(y\) test makes \(w/\|w\|\) have small residual for one \(F_{\theta,b}\), with unit complex coefficient vector and scalar \(b\) bounded in terms of \(d'\).
Choose the test tolerance sufficiently small after the preceding mesh and window choices.
By the spectral theorem for \(|F_{\theta,b}|\) and rounding its parameters at the specified mesh, \(w/\|w\|\) would then be within the forbidden fixed distance of one of those background-measurable right singular spaces.
This contradicts (2).
The lower bound holds on the entire true right low space and also on the corresponding left space by complex conjugating its vectors and channels, since \(\mathcal L_M^\mathsf T=\mathcal L_M\) and its variable coefficient matrices are real symmetric.
This reasoning applies without positive bulk density of a matrix Dyson equation.

<a id="fiber"></a>
## Matched terminal matrices and true original columns

For \(\omega\ne0\), work on the scalar commuting fiber \(c_0+t\ne0,\ 2x+\sum\alpha_\ell\zeta_\ell^2\ne0\) with
\[
              y=\frac{\omega/(c_0+t)-h(x,\zeta)}
                                 {\,2x+\sum_\ell\alpha_\ell\zeta_\ell^2\,}.
\]
At zero use \(y=-h(x,\zeta)/(2x+\sum\alpha_\ell\zeta_\ell^2)\).
These are simple points in the \(y\)-direction.
The scalar root-channel component of its kernel representative is one; the other coordinates are given by the graph above and the final one is \(-\lambda/(\epsilon(c_0+t))\).
The rank-one adjugate at a simple pole, tested on a single pure raw source, therefore has the following source vectors on the new channel space:
\[
 \begin{split}
 h_x&=(y+d_x)e_0+e_u,\qquad
 h_y=xe_0+e_v+\sum_\ell \alpha_\ell\zeta_\ell e_{r_\ell},\\
 h_{z_\ell}&=(d_\ell+\alpha_\ell y\zeta_\ell)e_0+e_{p_\ell},\qquad
 h_t=-\lambda/(c_0+t)\,e_a .
 \end{split}
\]
Again omit \(h_t\) and the last channel at zero.

At real \(\omega\) use the ordinary real symmetric kernel duality of the [real terminal construction](Yin_C_F0373_v24.md#six-targets).
For a nonreal \(\omega\) the physical outputs of matched real probes are complex symmetric.
A real functional \(Q\mapsto\Re\operatorname{Tr}(C^*Q)\) on that space has \(C=C^\mathsf T\).
In a single-color matched pair between distinct panels its real raw kernel is the entrywise real part of the corresponding symmetric rational row, or half its sum with its entrywise conjugate.
Both use exactly the same old real Wigner matrices; the original row's level is \(\omega\) and its conjugate row's level is \(\bar\omega\).
A formal scalar relation for the real kernel, multiplied by the original scalar denominator and evaluated on the displayed smooth commuting fiber, leaves only \(h_j^\mathsf T\bar C h_j=0\) times a nonzero scalar; the conjugated denominator is regular there because the two levels differ.
The formal identity at these possibly complex substitutions follows from the genuine single-tuple real-field realization before the residue is taken.
Thus every complex multiple of \(h_j h_j^\mathsf T\) belongs to the orthogonal complement of these real scalar relations.
For a real center the same conclusion is needed only for real multiples, and the original and conjugated real kernels agree.

Choose \(t=1-c_0\) when needed.
At \((x,\zeta)=(x_0,0),(x_0+1,0),(x_0,e_\ell)\), where \(x_0=1+\sum_\ell|\alpha_\ell|\), all denominators are nonzero and the \(h_y\)'s are real, spanning \(e_0,e_v,e_{r_1},\ldots,e_{r_k}\).
At \((x_0,0)\), \(h_{z_\ell}=d_\ell e_0+e_{p_\ell}\), real also for complex \(\omega\).
Sum the corresponding outer squares, adding \(e_a e_a^\mathsf T\) from a nonzero multiple of \(h_t h_t^\mathsf T\) when this channel is present.
This gives a fixed real positive definite matrix on the whole complement of the active \(u\) coordinate, with its active row and column zero.
Adding \(h_x h_x^\mathsf T\) at any one of these points gives an invertible full target, since \((h_x)_u=1\) and its determinant is the nonzero complementary determinant.
This remains true for complex \(h_x\) at a nonreal level.

The bounded regularized and true old-panel transfer of [the exact finite corner argument](Yin_C_F0373_v23.md#zero-residues) applies in the real output space of symmetric matrices or complex symmetric matrices as just described.
In the complex case use the Takagi top inverse \(U_{\rm top}\Sigma_{\rm top}^{-1}U_{\rm top}^\mathsf T\), or its bounded singular regularization; its entrywise conjugate uses the same sample.
The joint weak tests with the deterministic panels use the one original real tuple and the conjugated scalar coefficient matrices, hence ordinary bounded trace words suffice after fixed-height and raw truncation.
Each nonscalar free real raw kernel has a nonzero distinct-panel corner and a positive singular surplus at a fixed threshold; the finitely many basis tests and compactness give the same true margins after fractional rank errors.
The auxiliary outside source maps are constant here.
Exact formal scalar relations hold on every regular true finite sample, including the entrywise conjugation relation at a nonreal \(\omega\).
On a truncated initial top, approximate any singular fixed sample by generic real symmetric input tuples of that size with invertible pencil (a scalar tuple witnesses that its determinant polynomial is not zero), retain the old gap, and pass to the closed finite-rank bound for the omitted modes.
Thus after removing the finitely many such rank ranges the actual matched outputs lie exactly in the complement of the scalar identities.
Convex duality of genuine real unit probes gives bounded-weight representations of the two targets there, still after any of the prescribed \(o(N)\) constraints and punctures.
Later sparse replacements preserve every actual matched and ordered mixed value.

<a id="return"></a>
## Original principal products and the ordinary determinant

Put \(H=\lceil\log^2(N+3)\rceil,\ n=N-4H,\ B_0=\lceil N^{1-\gamma\beta/2}\rceil,\ n_0=n-B_0\).
For \(j_0=H,2H\) start at \(n_0\) with deficit \(mB_0+j_0\) from full rank.
The actual counts above give \(CN a_N^\beta=o(B_0)\), so all retained singular values exceed \(a_N\).
The retained negative logs below a fixed clip \(\delta'>0\) cost \(O((\delta')^\beta)\) after normalization by \(mN\), by integration of \(C t^{\beta-1}\).
Removing \(O(B_0+H)\) fixed-clipped terms, padding the prefix, and applying fixed-height weak convergence and positive-log tail control identify the same finite free channel log at either starting product, with the corresponding clipped upper estimate at the target prefix.

At each long addition let \(d\) be the current old deficit and gain \(2m\) retained factors while adding \(m\) new dimensions.
If fewer than \(d/2\) old values are \(a_N\)-low, the old compression supplies the additional factors at floor \(a_N\).
Otherwise both complementary old singular spaces in the [paired border volume inequality](Yin_C_F0366_v1.md#statement) contain at least \(d/4\) actual low directions, as \(d\ge H\gg m\).
For each unit new complex channel the transpose coefficient calculation above gives at least \(d/4\) complex singular values of the formal observation on independent input coordinates bounded below by a fixed constant.
Restriction to the actual real inputs preserves at least \(c d\) real singular values at a fixed lower bound.
Indeed the real part of the leading complex input projection of rank \(d'\ge d/4\) is a real positive contraction of trace \(d'\) and rank at most \(2d'\); it has at least \(c d'\) eigenvalues above \(1/4\).
The [true projected norm bound](Yin_C_F0367_v7.md#support) gives a normalized floor \(c\sqrt{d/N}\) with conditional failure \(Ce^{-cd}\) at both projected sides, with the shared reflected values used in each.
A polynomially fine net over the fixed-dimensional unit channel sphere costs \(N^C\); the conditional probability of a fresh physical column norm exceeding \(N^2\) is \(O(N^{-3})\) by the second moment.
Each successful addition thus costs \(O(\log N)\) in logarithms, and \(B_0\log N=o(N)\).
All failure costs \(B_0[N^C e^{-cH}+O(N^{-3})]\) vanish through all sizes and are dyadically summable.
Together with the old guards this proves that both normalized products of the largest \(mn-H,mn-2H\) values converge to the free channel log at \(n\), as in the [two-endpoint subtraction](Yin_C_F0373_v23.md#trim).
Writing \(s_i\) in ascending order at that prefix gives \(H\log^-s_{2H+1}/(mN)\to0\) in the two claimed modes.

Choose the largest \(r\le2H\) with \(s_r<N^{-A_*H}s_{r+1}\) for a sufficiently large fixed \(A_*\), taking \(r=0\) in the absence of a gap.
The product of the old top \(mn-r\) values is bounded below by the \(mn-2H\) product times \(\min(1,s_{2H+1})^{2H}\exp(-C A_* H^3\log N)\).
When \(r>0\) every omitted bottom mode is \(a_N\)-low by the gap and the norm guard.
At a real level use signed orthonormal eigenvectors and the signed small diagonal; in the complex symmetric case use a unitary congruence \(U^\mathsf T\mathcal L_nU=\Sigma\) with bottom diagonal \(D_r\) and top inverse \(G=U_{\rm top}\Sigma_{\rm top}^{-1}U_{\rm top}^\mathsf T\).
In both cases the old complementary ordinary product divides out in modulus.
Reveal the original diagonals and all links internal to the last \(4H\) sites, then use \(l=r\) new physical sites simultaneously, or the old ordinary determinant if \(r=0\).
The conditional variables to the old \(n\) sites have their original independent raw-vector laws.
For the old-to-new block \(\mathcal Z(g)\) without its common normalization the two off-diagonal blocks of the remaining determinant are \(N^{-1/2} U_0^\mathsf T\mathcal Z(g)\) and its ordinary transpose.
Its new diagonal block is \(D_{\rm int}-N^{-1}\mathcal Z(g)^\mathsf T G\mathcal Z(g)\).
Consequently group degree is at most \(2m\) and at this degree all occurrences meet external entries, giving a common factor \(N^{-ml}\) when every group is at its own top degree.

Use \(K=\lfloor N^{1/25}\rfloor\) disjoint alternatives per new group and the [single-active-column sparse construction](Yin_C_F0373_v23.md#terminal) with \(2m\) physical slots per group.
Its pure \(x\)-source column at the active channel \(u\) is the old root component alone.
For any complex unit normal to the columns selected so far in the \(r\)-dimensional old coordinate space, the induced combination of old bottom vectors is a true unit low vector (with the conjugate coefficient if necessary).
After any of \(O((HK)^2)<\sqrt N\) previously forbidden sites, its root still has norm at least \(c\).
One of its real or imaginary parts then has real norm at least \(c/\sqrt2\); a real unit \(x\)-probe on permitted sites realizes this lower bound in modulus.
Gram--Schmidt gives an \(r\)-column active volume of modulus at least \((c/\sqrt2)^r\).
Copy the entire list of complex linear observations on two disjoint early coordinate bases per alternative by ordinary maximum-volume replacement of the realified list.
The dense witnesses are chosen after reserving those bases, so the real coefficients have the polynomial size bound given by the replacement formula.

For each of \(m-1\) late pairs realize the real positive complementary target from the preceding section in bounded weighted matched sums, imposing zero bottom linear observations and zero ordered mixed terms against previous probes of other pairs.
Use two successive real maximum-volume replacements on the matched pair, preserving the actual complex matched entries and both orders of the previous mixed entries through their real and imaginary parts.
There are \(O(HK)\) scalar real constraints per slot, so the distinct macroscopically split panels and \(O((HK)^2)\) actual punctures still admit the needed witnesses.
At \(D_r=0\) every early slot must enter a bottom linear occurrence.
Mixed quadratic terms with any late slot therefore vanish except for its designated match; the polarized coefficient after summing the representations is the square of the *same* active determinant times the nonzero complementary determinants, up to fixed per-site factors.
This holds for the ordinary transpose at nonreal \(\omega\) since the modulus of that square is the squared volume.
Restoring \(j>0\) entries of \(D_r\) forces \(j\) additional early--early quadratics of size at most \(N^C\max(1,s_{r+1}^{-1})\) each.
All other matched factors, combinatorial counts and sparse coefficient costs are bounded by \(N^{C'H}\) independently of the gap constant.
The gap gives \(s_r\max(1,s_{r+1}^{-1})\le N^{-A_*H}\max(1,\|\mathcal L_n\|)\).
Thus large enough fixed \(A_*\) suppresses all restored terms and for every combination of alternatives there is an actual magnitude-\(N^{-C''H}\) coefficient on products of \(2m\) distinct physical sites per new group, including the normalization.

For each regular later addition use \(m\) matched pairs realizing the invertible full target, imposing all earlier mixed zeros.
At full degree the preobserved internal links cannot occur.
All free-to-finite panel bounds are imposed on the genuine current old matrix, on the old guard measurable before the new original-to-first-\(n\) column, and the same reserve of macroscopic panels inside the first \(n\) sites is available after the additional \(O(H)\) sites.
On a successful old prefix the ratio is its ordinary \(m\)-by-\(m\) Schur determinant, with \(K\) alternatives of coefficients at inverse-polynomial scale.

Finally apply the [reverse independent-column comparison](Yin_C_F0376_v15.md#return) at the fixed per-group degree \(2m\).
Each physical raw vector consists of the permitted independent real coordinates at a single site.
The difference of two independent copies has positive definite real covariance, and independent differences at \(2m\) distinct sites have uniformly integrable squared product norm.
A tensor coefficient tested against these differences therefore has a fixed chance of reaching a fixed fraction of its Euclidean scale, by the second-moment identity followed by truncation of the squared product.
For a complex coefficient use the real or imaginary part carrying at least half the squared coefficient norm, retaining a fixed fraction of the alternatives with the same projection.
Condition on the two endpoint values and take independent fair selectors per physical site; disjoint surviving alternatives supply the required matching for the [fixed-degree interval estimate](../audits/literature/MNV16/Yin_U001.md#matching-rank).
Exposing one true column at a time in the reverse coefficient induction yields conditional initial failure \(O(l)(K/(l+1))^{-1/2+o(1)}\) at width \(N^{-C H^2}\), and at most \(K^{-1/2+o(1)}\) per successful regular old history at inverse-polynomial width.
The \(O(H)\) additions, with the measurable choice \(r\le2H\), have vanishing total failure through all sizes and summable total failure on the dyadics, including branches where a prefix is exactly singular.
The overall normalized additional lower loss is \(O((H^3+H)\log N/N)\) plus the vanishing adjacent loss.
The [original fixed-point upper estimate](Yin_C_F0186_v4.md#statement), the determinant identity and at zero the ordinary log of \(c_0+T\) on the same dimensions complete the asserted conclusions.
For example \(T(XY+YX+Z_1 Y Z_1-Z_2 Y Z_2)\) with five independent real sign colors and zero original diagonals satisfies all the assertions.

## Current assessment
[Selected decision](#decision-middle-linear-reviewed)

## Assessment history

### Decision middle-linear-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:56 |
| status | open |
| reason | Formal column independence supplies a projection estimate on the genuine strict-upper entries. The old pencil frames and scalar-fiber residues give an ordinary return for a multi-color family with fourth upper moments. Independent whole-proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One-color conditional test](#statement) | Rectangular real polynomial columns, second moments, original symmetric reflection and translated projection on fixed conditional vectors. |
| support | [The multi-color product](#application) | Each prescribed complex point, all-size probability and whole-dyadic almost sure convergence under arbitrary coupling. |
| argument | [Raw conditional proof](#argument) | Coefficient-word test, positive singular ranges and rank concentration. |
| support | [Strict-upper coordinates](#strict-upper) | True reflected observations and removal of every diagonal, including zero diagonals. |
| support | [Real or complex symmetric pencil](#pencil) | Exact determinant and dyadic uniform norm under fourth and second raw moments. |
| support | [Actual low singular space](#slice-test) | Middle-color entropy test on background right singular slices and punctured root frame. |
| support | [Matched Schur targets](#fiber) | Simple commuting fibers separate conjugate levels, positive complementary matrix and invertible full target. |
| support | [True prefix comparison](#return) | Projected real border volume, complex symmetric terminal and original raw selectors. |
| dependency | [Original weak and upper laws](Yin_C_F0186_v4.md#statement) | Original physical comparison and universal upper limsup. |
| dependency | [Positive-height small counts](Yin_C_F0195_v2.md#statement) | Uniform small singular counts for native affine drifts in a compact full family. |
| dependency | [Scalar field realization](Yin_C_F0011_v1.md#yin_c_f0011) | No kernel for nonzero scalar polynomial, genuine relations and affiliated inverses. |
| dependency | [Supported projections](Yin_C_F0367_v7.md#support) | Original translated norm tests at real high singular rank. |
| dependency | [Bounded core moments](Yin_C_F0373_v5.md#core-norm) | Normalized even-walk comparison for the bounded symmetric difference. |
| dependency | [Real affine factor](Yin_C_F0353_v2.md#statement) | Ordinary all-size probability and dyadic convergence of the other zero-point factor. |
| dependency | [Real zero-fiber proof](Yin_C_F0373_v23.md#zero-residues) | Dual kernels, distinct macroscopic panels, finite singular histories and exact sparse constraints. |
| dependency | [Physical root-coordinate test](Yin_C_F0373_v24.md#ordinary-real) | Prior genuine single-middle-color six-channel comparison. |
| dependency | [Paired principal border](Yin_C_F0366_v1.md#statement) | Gain from original new rows and columns. |
| dependency | [Original independent-column return](Yin_C_F0376_v15.md#return) | Simultaneous raw groups, realified tensor contractions, reverse conditioning and fair selectors. |
| dependency | [MNV16 verified input](../audits/literature/MNV16/Yin_U001.md#mnv16-u001) | Degree-fixed interval bound from disjoint top selector coefficients. |

### Decision middle-linear-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:01 |
| status | proved |
| reason | Macroscopic rank of the true conditional real map supplies the terminal comparison for the independent first-factor multicolor products and verifies their original all-point limits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original model and scope](#statement) | The second-moment conditional projection statement and the prescribed-complex-point applications under their own fourth upper moments and second diagonal moments. |
| argument | [Physical comparison](#argument) | The second-moment conditional projection statement and the prescribed-complex-point applications under their own fourth upper moments and second diagonal moments. |
| support | [Multicolor product](#application) | Independent left color, genuine common middle color and the stated ordinary all-point conclusion. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0390_v1.md#middle-linear-whole-proof) | The second-moment conditional projection statement and the prescribed-complex-point applications under their own fourth upper moments and second diagonal moments. |
