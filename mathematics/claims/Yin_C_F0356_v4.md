---
author: Yin
---

# The two critical real shifts of a product of correlated sign Wigner forms

<a id="statement"></a>
## The fixed pencil

Let \(A_N,B_N\) be independent real symmetric matrices whose entries on and above the diagonal are independent fair signs divided by \(\sqrt N\).
Take \(U=A_N+2B_N\), \(V=3A_N+B_N\), and \(\nu=5\sqrt2\).
For each \(\sigma\in\{+1,-1\}\) put \(k=5\sigma\), \(t=(\nu+k)/\sqrt\nu\), and \(z_\sigma=\sigma t^2\).
These are the two omitted critical real parameters of the [two-form theorem](Yin_C_F0356_v3.md#example) for this input to the [matrix-pencil problem](../tasks/Yin_T_F0013_v1.md#contract).
Write \(r=(\sqrt{10}/\sqrt5)^{1/2}\), \(X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), \(D_1=\operatorname{diag}(r,3\sigma/r)\), \(D_2=\operatorname{diag}(2r,\sigma/r)\) and \(H=tX\otimes I_N+D_1\otimes A_N+D_2\otimes B_N\).
For all sufficiently large \(N\) there is a constant independent of \(N\) in the estimates
\[
  \Pr\{s_{\min}(H)\le N^{-3}\}\le C N^{-1/4},\qquad
  \Pr\{s_{\min}(UV-z_\sigma I)\le tN^{-3}\}\le C N^{-1/4}.
\]
For two free standard semicirculars \(s_1,s_2\) put \(u=s_1+2s_2,\ v=3s_1+s_2\).
At each of the two shifts \(N^{-1}\log|\det(UV-z_\sigma I)|\) converges in probability through all dimensions to \(\tau\log|uv-z_\sigma|\).
Under every cross-size coupling it converges almost surely to the same value along \(N=2^j\), and its full-sequence almost-sure limsup equals this value.
The pencil statistic \((2N)^{-1}\log|\det H|\) has the corresponding half-sized target.
Together with the [noncritical and zero-shift conclusions](Yin_C_F0356_v3.md#statement), these logarithmic assertions for this pair of sign forms hold at each prescribed real shift, with the event allowed to depend on that shift.

<a id="argument"></a>

<a id="cusp"></a>
## The unique unstable direction

Put \(\mathcal S(T)=\sum_j D_jTD_j\).
This map multiplies diagonal entries by \(\nu\) and off-diagonal entries by \(k\).
In the [explicit Dyson solution](Yin_C_F0356_v3.md#stability) write \(M(i\eta)=ihI+nX\), \(d=R-\nu\) and \(a_0=(\nu^2-k^2)/\nu\).
Subtracting \(Rt^2/(R+k)^2\) from one gives \(d(a_0+d)/(\nu+k+d)^2\).
The critical equation and its asymptotic solution are therefore
\[
 d^3(a_0+d)=(\nu+d)(\nu+k+d)^2\eta^2,\qquad
 d=c_0\eta^{2/3}(1+O(\eta^{2/3})),\qquad
 c_0^3=\frac{\nu^2(\nu+k)}{\nu-k}.
\]
Here \(d\to0\) by the original positive-branch equation.
Hence \(h=\eta/d=c_0^{-1}\eta^{1/3}(1+O(\eta^{2/3}))\) and \(n=t/(\nu+k+d)=\nu^{-1/2}(1-d/(\nu+k)+O(d^2))\).
For \(w=-iz\) in the right half-plane, the germ \(d=w^{2/3}g(w^{2/3})\) has \(g(0)=c_0\).
Indeed the displayed equation with \(\eta=w\), after division by \(w^2\), has derivative \(3a_0c_0^2\ne0\) with respect to \(g\) at zero.
Analytic uniqueness on the positive \(w\)-axis continues this germ to the physical Stieltjes transform in the upper half-plane, with the principal powers of \(w\).
Its normalized trace is \(iw/d\), so continuous boundary values and Stieltjes inversion give the free density \(\rho(E)\sim\sqrt3\,|E|^{1/3}/(2\pi c_0)\) at zero.
In particular its integrated mass on \([-a,a]\) is of order \(a^{4/3}\).

The determinant of the stability operator on the \(I,X\) plane equals
\((1-\nu/R)(1-k/R)+2(\nu+k)h^2=3(\nu-k)d/\nu^2+O(d^2)\).
The other eigenvalue on this plane tends to \(1-k/\nu\), and the two anticommuting directions have limiting eigenvalues \(2\) and \(1+k/\nu\).
The only small eigenvalue is \(3d/\nu+O(d^2)\).
Its right eigenvector tends to \(I\) with \(X\)-coordinate \(O(h)\) after normalization to unit \(I\)-coordinate.
The inverse norm is of order \(\eta^{-2/3}\), since the limiting zero eigenvalue is simple.
The [bounded-block input to diagonal sign flow](Yin_C_F0356_v2.md#negative-sites) requires less than a quantitative inverse stability estimate.

<a id="isolation"></a>
## Isolation of the zero-height root

Every diagonal physical resolvent block of the real symmetric matrix \(H\) is complex symmetric.
Set \(M_0=X/\sqrt\nu\).
Consider the zero-height equation \(-T^{-1}=-tX+\mathcal S(T)\) on complex symmetric \(T=\left(\begin{smallmatrix}p&u\\u&q\end{smallmatrix}\right)\) in a neighborhood of \(M_0\), and put \(D=pq-u^2\).
Since \(D\) is close to \(-1/\nu\), it is nonzero and \(1/D-\nu\ne0\).
The diagonal equations \(-q/D=\nu p\) and \(-p/D=\nu q\) imply \(p=q\).
If \(p\ne0\), they give \(D=-1/\nu\), and the off-diagonal equation \(u/D=-t+ku\) gives \(u=t/(\nu+k)=1/\sqrt\nu\), so \(p^2=D+u^2=0\).
Thus \(p=q=0\).
The remaining equation is \(ku^2-tu+1=0\), with simple root \(1/\sqrt\nu\) since \(k<\nu\).
Consequently \(M_0\) is isolated among the complex symmetric roots, including nonphysical ones.

<a id="weak-law"></a>
## A uniform bound on the physical diagonal resolvent blocks

Let \(G=(H-i\eta)^{-1}\), indexed by physical sites with two-dimensional blocks, and \(\overline G=N^{-1}\sum_iG_{ii}\).
We prove that with probability \(1-O_D(N^{-D})\) for each fixed \(D>0\),
\[
  \sup_{N^{-31/32}\le\eta\le 2}\ \max_i\|G_{ii}(i\eta)\|\le C .
  \tag{1}
\]
All constants below can depend on the fixed pencil.
For site \(i\), let \(G^{(i)}\) be the resolvent of its principal deletion and \(h_i=(H_{ji})_{j\ne i}\).
The fresh upper signs are independent of this minor and of each other.
Schur complementation gives
\[
 G_{ii}^{-1}=tX-i\eta I+O(N^{-1/2})- h_i^*G^{(i)}h_i,\qquad
 \mathbb E_i h_i^*G^{(i)}h_i=N^{-1}\sum_{j\ne i}\mathcal S(G^{(i)}_{jj}),
 \tag{2}
\]
where \(\mathbb E_i\) averages the fresh off-diagonal signs.
For \(p\ge2\) each entry of the centered quadratic form has conditional \(L^p\) norm at most \(Cp\|G^{(i)}\|_{\rm HS}/N\).
Indeed it is a centered quadratic form in the independent row signs, with matrix of coefficients of Hilbert--Schmidt norm bounded by \(C\|G^{(i)}\|_{\rm HS}/N\), by the fixed diagonal matrices \(D_1,D_2\).
The squared-sign diagonal terms are constant.
For the remaining ordered pairs, split indices independently into two sets with fair probabilities and multiply the averaged cross sum from the first set to the second by four.
Jensen's inequality for this splitting, two applications of the scalar sign moment bound \(\|\sum c_j\epsilon_j\|_p\le C\sqrt p\,\|c\|_2\), and the triangle inequality in \(L^{p/2}\) applied to the sum of squared inner linear forms give the claimed bound, also for complex coefficients.
The scalar bound follows by the exponential moment inequality \(\prod_j\cosh(sc_j)\le\exp(s^2\sum c_j^2/2)\) for real coefficients and separation of real and imaginary parts.
With \(p\) a sufficiently large multiple of \(\log N\), Markov's inequality controls all centered entries by \(C_D\log N\,\|G^{(i)}\|_{\rm HS}/N\) outside \(O_D(N^{-D})\), simultaneously over sites and any fixed polynomial-size deterministic grid of heights.
This unconditional simultaneous event follows by using the minor norm as the conditional threshold before averaging.

On any grid height where all \(G_{ii}\) have norm bounded by a fixed constant, \(\operatorname{Tr}\operatorname{Im}G=O(N)\).
The zero extension of \(G^{(i)}\) differs from \(G\) by an operator of bounded rank and norm at most \(2/\eta\).
Indeed decoupling the site including its diagonal block changes the Hermitian matrix by rank at most four, and removing the decoupled site's resolvent adds rank at most two.
Thus the trace norm of this resolvent difference is \(O(1/\eta)\).
Testing it against each fixed channel matrix tensored with \(I_N\) bounds the difference of the normalized channel partial traces by \(O((N\eta)^{-1})\).
The Ward identity then yields
\[
  \|G^{(i)}\|_{\rm HS}^2
  =\eta^{-1}\operatorname{Tr}\operatorname{Im}G^{(i)}
  \le C(N+\eta^{-1})/\eta\le C'N/\eta .
\]
Equations (2) give, simultaneously at all such guarded grid heights,
\[
  G_{ii}^{-1}=tX-i\eta I-\mathcal S(\overline G)+o(1)
  \tag{3}
\]
uniformly in \(i\), since \(N\eta\ge N^{1/32}\).

Here are the initialization and continuity details.
At any fixed positive height \(\eta_0\) the bound \(1/\eta_0\) is deterministic.
The matrix \(tX-i\eta_0 I-\mathcal S(\overline G)\) has imaginary part at most \(-\eta_0 I\), so (3) and \(\|G_{ii}\|\le1/\eta_0\) allow uniform inversion and averaging.
Every subsequential limit of \(\overline G\) on this error event has nonnegative imaginary part and solves the exact Dyson equation.
The equation makes the imaginary part strictly positive, since \(\eta_0 I+\mathcal S(\operatorname{Im}\overline G)\ge\eta_0 I\) in the limit.
Uniqueness of the [positive-imaginary-part Dyson solution](Yin_C_F0356_v3.md#stability) identifies the limit as \(M(i\eta_0)\).
This compactness argument, applied to all matrices satisfying the deterministic error bounds, gives uniform convergence of each \(G_{ii}\) at \(\eta_0\) on the same event.

Choose a fixed small radius \(s>0\) about \(M_0\) on which \(tX-\mathcal S(T)\) is invertible with uniformly bounded inverse and the only symmetric zero-height solution is \(M_0\).
The continuous residual \(F(T)=T-(tX-\mathcal S(T))^{-1}\) has a positive minimum in norm on the compact symmetric annulus \(s/4\le\|T-M_0\|\le s\).
Take \(\eta_0>0\) sufficiently small that \(\|M(i\eta_0)-M_0\|<s/8\) and the uniform change in this residual after adding \(-i\eta I\) inside the inverse for \(0\le\eta\le\eta_0\) is less than half that minimum.
For all \(T\) in this ball and all sufficiently small heights, let \(K\) be a common fixed upper bound on the norms of the inverses of \(tX-i\eta I-\mathcal S(T)\), enlarged to exceed \(\|M_0\|+s+1\).

Starting at \(\eta_0\), move down to \(N^{-31/32}\) on a grid of mesh at most \(N^{-4}\).
The resolvent identity gives variation at most \(N^{-4}N^{62/32}=o(1)\) between adjacent heights for each block and its average.
At the first point, \(\|\overline G-M_0\|<s/4\) and \(\max_i\|G_{ii}\|<2K\).
If these bounds hold after one grid step has been processed, at the next point the average is within \(s/2\) and the individual norms are bounded by \(3K\).
Equation (3) now applies, and boundedness of \((tX-i\eta I-\mathcal S(\overline G))^{-1}\) allows inversion with uniform \(o(1)\) error.
It returns \(\max_i\|G_{ii}\|\le K+o(1)<2K\) and gives an \(o(1)\) residual after averaging.
The annulus excludes \(s/4\le\|\overline G-M_0\|\le s/2\), so the average returns to the inner ball.
Induction closes on the single simultaneous event; interpolation gives (1) off the grid, and the deterministic bound \(1/\eta_0\) covers the higher heights.
The proof gives a bounded-block estimate without an optimal local approximation on the cusp scale.

<a id="spectral-flow"></a>
## The original-law floor and the logarithmic limit

For \(\sigma=+1\), the sign-word difference \(2d=2(1,0)\) has coefficient \(D_1=\operatorname{diag}(r,3/r)>0\) after division by two.
For \(\sigma=-1\), use \(d=(-1,1)\); the corresponding coefficient is \(D_2-D_1=\operatorname{diag}(r,2/r)>0\).
Use the [diagonal sign flow argument](Yin_C_F0356_v2.md#negative-sites) with its two-word conditioning and \(b=N^{-1/3}\), \(a=N^{-31/32}\), \(\ell=\lceil N^{1/8}\rceil\).
Equation (1) supplies the sole probabilistic local-law input in that argument, namely constant bounds on the physical diagonal blocks at \(b,2a\) and the dyadic heights between \(a\) and one.
The deleted-diagonal projection bound there follows from the same resolvent comparison at \(b\), since the removed diagonals have norm \(O(N^{-1/2})=o(b)\).
The arbitrary polynomial failure in (1) permits the original central-count conditioning and union over the polynomially many states.
The [endpoint crossing bound](Yin_C_F0356_v2.md#crossings) then gives \(O(Na+(\log N)^{3/2})\) eligible indices in expectation and at most \(\ell\) visits per eligible index on the simultaneous guards.
The binomial maximal atom \(O(N^{-1/2})\), together with the exceptional estimates there, gives \(\Pr\{s_{\min}(H)\le N^{-3}\}\le CN^{-1/4}\).
The [finite and free Schur identities](Yin_C_F0356_v3.md#argument) give the asserted scalar floor and the factor of two for the normalized ordinary and free logarithms.
The pencil has an invertible constant term and hence is full.
By the [polynomially clipped logarithm theorem](Yin_C_F0186_v40.md#determinant) its normalized logarithm with singular values clipped below \(N^{-3}\) converges almost surely to the finite free logarithm under every cross-size coupling.
The ordinary normalized logarithm equals this clipped value outside the floor event.
Its deviations thus tend to zero in probability, and on \(N=2^j\) the floor failures are summable.
The ordinary value is bounded above by the clipped one in every dimension, so the resulting dyadic convergence yields the every-coupling almost-sure dimension-limsup equality.

## Current assessment
[Selected decision](#decision-critical-shifts-reviewed)

## Assessment history

### Decision critical-shifts-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:39 |
| status | open |
| reason | Isolation of the zero-height root and concentration of the physical Schur complement give a candidate bounded-block estimate sufficient for the two omitted critical real parameters. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Both critical real parameters](#statement) | The two specified original sign forms and their Hermitian pencils, with the stated dimension and coupling quantifiers. |
| argument | [Critical calculation and original-law proof](#argument) | The explicit cusp asymptotics, isolated root, weak diagonal-block estimate, positive sign-word differences and the ordinary logarithms. |
| dependency | [Balanced two-form calculation](Yin_C_F0356_v3.md#stability) | The positive Dyson solution and the four channel stability directions. |
| dependency | [Finite and free corner formulas](Yin_C_F0356_v3.md#argument) | Transfer of the floor and of normalized logarithms for each sign of the shift. |
| dependency | [Two-word conditioning](Yin_C_F0356_v2.md#argument) | Binomial endpoint counts and original-law conditioning with polynomial cost. |
| dependency | [Uniform projected site mass](Yin_C_F0356_v2.md#negative-sites) | The removal of random diagonals, sampling after the two-word conditioning and near-eigenspace estimates from bounded physical resolvent blocks. |
| dependency | [Eligible indices and crossings](Yin_C_F0356_v2.md#crossings) | Inertia comparison, expected count of indices and scalar binomial anti-concentration. |
| dependency | [Polynomial clipping](Yin_C_F0186_v40.md#determinant) | The finite-target almost-sure limit of each polynomially clipped logarithm before removing the cutoff. |
| dependency | [Noncritical and zero shifts](Yin_C_F0356_v3.md#statement) | The other prescribed real parameters of the same original sign model. |

### Decision critical-shifts-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:44 |
| status | proved |
| reason | The isolated zero-height Dyson solution controls physical diagonal blocks at both critical shifts. Diagonal sign flow then proves the floor on the original sign law and the prescribed-shift logarithmic limits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Both critical shifts](#statement) | Both original sign forms, their two Hermitian companions and every permitted cross-size coupling. |
| argument | [Critical shift proof](#argument) | Cusp expansion, isolation, conditional concentration, continuity in the imaginary part, sign flow and logarithmic assembly. |
| dependency | [Noncritical shifts and zero](Yin_C_F0356_v3.md#statement) | The remaining prescribed real shifts for the same forms. |
| dependency | [Original-law sign flow](Yin_C_F0356_v2.md#crossings) | Conditional central states and the crossing count using bounded physical resolvent blocks. |
| dependency | [Clipped determinant](Yin_C_F0186_v40.md#determinant) | Almost-sure clipped logarithm at the full finite target. |
| review | [Independent whole-proof finding](../audits/reviews/Yin_R_F0364_v4.md#critical-shifts-whole-proof) | Both critical shifts, constants, exceptional probabilities, dyadic convergence and the all-size limsup. |
