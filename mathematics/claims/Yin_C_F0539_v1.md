---
author: Yin
---

# Polynomial observations of several near-kernel vectors on ordinary sites

<a id="statement"></a>
## Local minors and homogeneous polynomials

Use the [ordinary sites, strict pencil and independent Hermitian arrays](Yin_C_F0502_v1.md#statement), under (L-off) and (D-trunc) with any coupling of sizes.
Use one fixed regular evaluation of the coefficients, where the \(q\)-square tuple \(A_0,\ldots,A_g\) is strictly expanding and the noise is active.
In particular the statement applies at almost every point on each regular sheet of an algebraic flag.
Write \(b=\log n\), \(O=T^c\),
\[
 \mathcal J=\sum_{j=1}^g\operatorname{ran} W_{j,O,T},\qquad
 L=I_O\otimes A_0+\sum_{j=1}^g W_{j,O,O}\otimes A_j-K_0,\qquad
                         \operatorname{ran}K_0\subseteq\mathcal J\otimes\mathbb C^q .
\]
No bound on the correction is required.

Fix integers \(h,D\ge1\), a nonnegative integer \(k\) and \(0<\eta<1\).
Almost surely eventually, for every ordinary isometry \(Z\) of width \(h\) with
\[
           \|(LZ)_{O\setminus J_0}\|\le e^{-b^4},
        \qquad J_0\subseteq O\setminus A,\quad |J_0|\le k              \tag{1}
\]
and every complex homogeneous polynomial \(f\) of degree \(D\) in the \(qh\) entries of a site block, with Euclidean coefficient norm one, we have
\[
                 \#\{i\in O: |f(Z_i)|\le e^{-b^3}\}<\eta n .            \tag{2}
\]
Here \(A\) is the initial interval in the ordinary site construction.
The conclusion is simultaneous over all corrections as above.
It holds for the transposed tuple on the transposed inputs with the corresponding range condition.
On any compact regular region one can impose these conclusions almost surely, except on base sets of area \(o(1)\), simultaneously on all sheets at the remaining points.
This last assertion has the exceptional area quantifier, without a uniform assertion at every point.

In particular for \(r\le q\) and \(h=r\) the determinant of the first \(r\) rows of \(Z_i\) exceeds \(e^{-b^3}\) in modulus off fewer than \(\eta n\) sites.
For \(h=r+1\) every unit linear combination of the \(r+1\) signed maximal minors of the first \(r\) rows has the same lower bound, with the exceptional sites allowed to depend on the combination.
Indeed the distinct deleted columns give disjoint monomials, and each determinant has coefficient norm \(\sqrt{r!}\).
The result supplies local tests for the [almost-sure planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
<a id="volume"></a>
## Complex images near a real Gaussian

We begin with a volume estimate in varying dimension.
Use \(s\) complex variables, \(u\) disjoint coordinate blocks among them, with one nonzero homogeneous polynomial of positive degree at most \(D\) on each block.
The other coordinates are free.
Let \(\mathcal Z\subset\mathbb C^s\) be the common zero set, \(l=s-u\), and \(F:\mathbb C^s\to\mathbb C^N\) any complex affine map.
For a standard real Gaussian \(G\) in \(\mathbb R^N\subset\mathbb C^N\), if
\[
                   s\le C N,\qquad l\le(1-\alpha)N,\qquad \alpha>0 ,
\]
then for each \(A_*>0\) there is \(\delta>0\) depending only on \(C,D,\alpha,A_*\) with
\[
            \mathbb P\{\operatorname{dist}(G,F(\mathcal Z))
                                  <\delta\sqrt N\}\le e^{-A_* N}       \tag{3}
\]
for all sufficiently large \(N\).
There is no bound on the coefficients, the affine translation or any preimages.

Fix \(R\ge2,\ 0<\delta<1\).
Consider real points of norm at most \(R\sqrt N\) within \(\delta\sqrt N\) of the image.
Take a finite maximal \(10\delta\sqrt N\)-separated set of those points.
Choose one preimage witness for each.
For each block polynomial \(p\) replace the equation \(p=0\) by \(p=\epsilon\) with a sufficiently small common nonzero scalar.
Each of the finitely many witnesses can be approximated arbitrarily closely by points of the new set.
Indeed through each zero take a complex line in a direction on which the homogeneous polynomial is nonzero.
The resulting one-variable polynomial is nonconstant and maps every neighborhood of that zero onto a set containing a neighborhood of zero.
The blocks are disjoint.
The new set is a closed smooth complex submanifold of dimension \(l\) by Euler's identity in each block.
Embed it in \(\mathbb C^{N+s}\) by
\[
                           z\longmapsto(F(z),\epsilon' z)
\]
for a sufficiently small \(\epsilon'>0\).
The resulting submanifold \(\mathcal V\) is closed, and by first choosing the approximation and then \(\epsilon'\), each selected real point padded by zeros has a point of \(\mathcal V\) within \(2\delta\sqrt N\).
This only uses finitely many finite witnesses.

A Euclidean ball of radius \(r\) about a point of \(\mathcal V\) contains intrinsic \(2l\)-volume of \(\mathcal V\) at least \(v_{2l}r^{2l}\), where \(v_j\) is the real unit ball volume in dimension \(j\) and \(v_0=1\).
This is the smooth integration case of [Dem82, §1, Theorem 3, (6), p. 44](../audits/literature/Dem82/readme.md#unaudited-discovery-overview), with squared distance as weight and its logarithm plurisubharmonic.
Here are details in this case.
For \(l>0\), translate the center to zero and write \(\phi=|z|^2\) in ambient coordinates, \(d^c=i(\bar\partial-\partial)/4\).
The Euclidean volume form on the manifold is \((dd^c\phi)^l/l!\), by using a unitary basis of each complex tangent plane.
For a regular radius \(r\), Stokes converts
\[
       r^{-2l}\int_{\mathcal V\cap B_r}(dd^c\phi)^l
            =\int_{\mathcal V\cap\partial B_r}
                         d^c\log\phi\wedge(dd^c\log\phi)^{l-1} .
\]
Indeed on the boundary \(d\phi\) restricts to zero and \(\phi=r^2\).
The change of the right side between two regular radii is the integral of the nonnegative form \((dd^c\log\phi)^l\) on the shell.
Positivity follows from the complex Hessian of \(\log|z|^2\) by Cauchy–Schwarz.
Regular radii are dense by Sard's theorem.
The small-radius volume ratio tends to the unit ball volume of the tangent plane by smoothness.
This proves the bound, also at other radii by approximation from below, and at \(l=0\) by counting.

We also need the upper volume in the region
\[
      \|\operatorname{Re}z\|\le (R+3)\sqrt N,\qquad
      \|\operatorname{Im}z\|\le 3\delta\sqrt N .
\]
The real Jacobians of all projections to \(l\) complex coordinate axes sum to one on each complex tangent plane.
Indeed they are squared absolute determinants of the corresponding minors of an orthonormal complex basis, so this is Cauchy–Binet.
For each projection its integral over the region counts preimages at points where the projection has full derivative rank, integrated over the projected region.
This follows by partitioning the regular locus into countably many disjoint measurable pieces inside inverse-function charts and using change of variables there.
The remaining Jacobian vanishes.

There are at most \((D+1)^u\) such preimages for each projected value.
If there is any regular preimage, the \(l\) projected affine equations in the original \(s\) variables are independent.
On their affine fiber of dimension \(u\) the \(u\) polynomial equations have nonsingular derivative at each regular preimage, since their common tangent intersects the fiber direction trivially.
In affine coordinates \(z_1,\ldots,z_u\) on the fiber perturb equation \(i\) by adding \(\lambda z_i^{D+1}\) for all \(i\).
Any finite set of nonsingular solutions persists at distinct points for small nonzero \(\lambda\) by the implicit function theorem.
Modulo the perturbed equations, powers \(z_i^{D+1}\) reduce to lower total degree, so the quotient ring is spanned by at most \((D+1)^u\) monomials.
Evaluation onto the functions on any finite set of distinct solutions is surjective by polynomial interpolation, proving the bound.
With \(u=0\) the affine fiber is just a point.

The disjoint balls of radius \(\delta\sqrt N\) about the chosen approximating points lie in the region in question.
If their number is \(M\), the two volume bounds give
\[
 M v_{2l}(\delta\sqrt N)^{2l}
 \le \binom{N+s}{l}(D+1)^u v_l^2
                      ((R+3)\sqrt N)^l(3\delta\sqrt N)^l .
\]
In particular \(M\le C_{R,C,D}^N\delta^{-l}\), since \(v_l^2\le2^l v_{2l}\) by containing a product of two unit balls in the ball of radius \(\sqrt2\).
The real points are covered by \(M\) real balls of radius \(10\delta\sqrt N\).
The Gaussian mass of each is at most \((C_0\delta)^N\) by the bounded density and \(v_N N^{N/2}\le(2\pi e)^{N/2}\), the latter by integrating the Gaussian on that ball of radius \(\sqrt N\).
Choose \(R\) so that \(\mathbb P(\|G\|>R\sqrt N)\le e^{-(A_*+1)N}\) by the exponential moment of the squared norm, then \(\delta\) so small that the covering bound is at most \(e^{-(A_*+1)N}\).
This proves (3).
The factor \(\delta^l\) in the **upper** volume estimate comes from the imaginary coordinate bound and is needed for real Gaussian inputs.

<a id="gaussian"></a>
## Real covariances of arbitrary rank

Suppose now that \(N=p m\), with fixed \(p\), and there are \(m\) independent centered complex Gaussian rows in \(\mathbb C^p\), meaning Gaussian after realification.
Assume their complex covariances are between \(c I_p\) and \(C' I_p\) for fixed \(c>0\).
Then (3) still holds with adjusted \(\delta\), uniformly without a lower bound on the real covariances.
Write a row as \(\sum_{i=1}^{2p} v_i g_i\) with \(v_i\in\mathbb C^p\) and \(g_i\) independent standard real Gaussians.
The complex covariance is \(\sum_i v_i v_i^*\).
By Cauchy–Binet some \(p\) of the columns have absolute determinant at least \(c^{p/2}/\sqrt{\binom{2p}p}\).
Their norms are bounded, so the resulting complex basis and its inverse are uniformly bounded in norm.
Condition on all remaining real coordinates and undo the block diagonal change of basis and translation.
This preserves the class of affine maps in (3) and increases distances by at most a fixed factor.
It leaves a standard real Gaussian, giving the assertion.

<a id="whitening"></a>
## A capped frame with full covariance

Write \(p=qh\) and vectorize site blocks in \(\mathbb C^p\), using the Hilbert–Schmidt norm.
Use the [ordinary exterior estimate](Yin_C_F0502_v1.md#ordinary) and [recurrence](Yin_C_F0502_v1.md#spread) for (1), with the fixed number of sources in that estimate.
Only representability of the output correction on \(O\) is used, by unrestricted inputs on \(T\).
In particular, off any set of at most \(\xi_* n\) ordinary sites, the minimum stretch of \(Z\) is at least \(e^{-C b^2}\) eventually, by applying the recurrence to every unit combination.
All coefficient constants in this part are fixed.

Let \(F\) consist of \(T,J_0\) and a further \(m_0=\lfloor\theta n\rfloor\) ordinary sites outside \(J_0\), for \(\theta>0\) sufficiently small.
Choose the further sites to minimize
\[
             \det R,\qquad R=\sum_{i\notin F}Z_i^* Z_i.
\]
Use the [Gram determinant argument](Yin_C_F0404_v1.md#choice) with the second range of the ordinary exterior estimate.
Specifically \(e^{-2C b^2}I_h\preceq R\preceq I_h\).
Put \(Y=Z R^{-1/2}\) on \(O\), with zero extension to \(T\).
Then \(\sum_{i\notin F}Y_i^*Y_i=I_h\).
For \(X_j=W_j^\circ\) with zero diagonal and \(\mathcal A_j\) denoting left multiplication by \(A_j\), off \(F\) we have
\[
       \mathcal A_0 Y+\sum_j X_j\mathcal A_j Y+\sum_j X_j V_j
                    +D_{\rm diag}Y=E,\qquad
                   \|E\|_{\rm HS}\le\sqrt h\,e^{-b^4+C b^2},           \tag{4}
\]
where \(X_j\) acts on sites and \(V_j\) is supported on \(T\).
Here \(D_{\rm diag}\) is the sitewise diagonal contribution from the \(W_j\), bounded on \(O\).
Apply (4) of the ordinary exterior estimate to the stacked inputs \(\mathcal A_jY+V_j\) with erased ordinary set \(F\setminus T\) and index \(m_0\).
The left side there is bounded in terms of \(h\) and the coefficients, by (4) and normalization off \(F\).
The index lies above the shrinking cutoff and below \(\xi_* n\).
The [joint noise margin](Yin_C_F0424_v1.md#pairs) and the \(m_0\)-th largest stacked norm bound give at least one of the \(m_0\) further sites \(l\) with \(\|Y_l\|_{\rm HS}^2\le C'/m_0\).
Swapping \(l\) with any \(i\notin F\) gives
\[
        1\le\det(I_h-Y_i^*Y_i+Y_l^*Y_l)
                             \le\exp(\|Y_l\|_{\rm HS}^2-\|Y_i\|_{\rm HS}^2).
\]
Thus \(\max_{i\notin F}\|Y_i\|_{\rm HS}\le L/\sqrt n\) for fixed \(L=L_\theta\).
The diagonal term in (4) now has norm \(o(1)\) off \(F\) by this cap and the vanishing normalized squared diagonal sum on \(O\).

Consequently, for some \(\kappa>0\), almost surely eventually
\[
       \kappa I_p\preceq
          \sum_{i\notin F}\operatorname{vec}(Y_i)\operatorname{vec}(Y_i)^*
                                             \preceq h I_p .           \tag{5}
\]
For the lower bound apply the [fixed-width rectangular estimate](Yin_C_F0404_v1.md#flat) with [unrestricted additional columns on the erased set](Yin_C_F0411_v1.md#flat) and the [arbitrary drift extension](Yin_C_F0417_v2.md#flat).
Use width \(h\), the additional output space zero, and absorb the \(o(1)\) diagonal error in the fixed tolerance of that estimate.
The erasure allowance and covariance margin precede the choice of cap, so \(\theta\) can be fixed small first.
For clarity on summability, the exponential estimate in the fixed-width argument survives both changes.
The additional erased column ranges have dimension at most \(pg|F|\), known on the old rows after fixing the erased and cross sets.
The arbitrary drift argument gives the same positive trace margin for the projected noise by the amplified expansion bound.
Thus the [Gaussian comparison and net costs](Yin_C_F0399_v1.md#cross) have exponentially small failure for fixed width, cap and coefficients, as in the fixed-width estimate.
The preliminary high singular counts used there can also be imposed eventually by the [almost-sure weak singular laws](Yin_C_F0397_v1.md#weak) for the separate inputs.
These are common events outside the union over nets.
The upper bound in (5) follows from the trace.

<a id="cross"></a>
## Excluding many polynomial zeros

Suppose (2) fails.
On the sites outside \(F\) put \(z_i=\sqrt n\,\operatorname{vec}(Y_i)\).
The polynomial obtained from \(f\) by substituting the right multiplication by \(R^{1/2}/\sqrt n\) has coefficient norm at least \(e^{-C_D b^2}\), since the inverse substitution on the fixed space of degree-\(D\) polynomials has norm at most \(C_{p,D}(\sqrt n\|R^{-1/2}\|)^D\).
Normalize the new polynomial to coefficient norm one and call it \(f_0\).
Taking \(\theta<\eta/20\), on at least \(4\eta n/5\) sites off \(F\) we have \(\|z_i\|\le L\) and
\[
                            |f_0(z_i)|\le e^{-b^3+C_D b^2}.            \tag{6}
\]

Hereafter take \(\theta\) small also compared with \(\eta/(p(g+1))\).
Choose a fixed small fraction \(\tau>0\) for further row erasures and a fixed small \(s_0>0\) for the following cross group.
There is a \(J\subseteq F^c\) with \(|J|\le 2s_0 n\) and
\[
     (s_0\kappa/2)I_p\preceq
         \sum_{i\in J}\operatorname{vec}(Y_i)\operatorname{vec}(Y_i)^*
                                              \preceq 2s_0 h I_p.     \tag{7}
\]
Indeed sample the sites independently with probability \(s_0\).
The expected covariance is \(s_0\) times (5), and the expected squared Hilbert–Schmidt deviation is \(O_{L,h}(1/n)\) by the cap.
We can thus keep a set \(S\) of \(\lfloor\eta n/2\rfloor\) sites satisfying (6) in \(I\setminus F\), where \(I=J^c\).

For prescribed \(F,J,S\) expose the old zero-diagonal inputs on \(I\) only.
On the rows in \(I\setminus F\) the scaled equation (4), after the negligible diagonal term, is the sum of an old linear map and the fresh rows
\[
                  \sqrt n\sum_{j=1}^g\sum_{l\in J}
                              (X_j)_{il}\mathcal A_j\,\operatorname{vec}(Y_l).
                                                                         \tag{8}
\]
The old map uses the \(p|I|\) variables \(z_i\) on all of \(I\), including arbitrary scaled entries on \(F\), and \(pg|F|\) free variables for the scaled \(V_j\) on \(F\).
It consists of the drift and old inputs in (4).
The two uses of the same symbol for a block and its vectorization leave all Euclidean norms unchanged.
The choices of \(T\), the correction and the sources impose no test on the law of (8), as the representation only requires \(T,J_0\subseteq F\).

Fix a small accuracy \(\epsilon>0\).
There is a finite list of unit homogeneous polynomials such that for one common member \(p_0\) we can move each \(z_i\), \(i\in S\), by at most \(\epsilon\) to a zero of \(p_0\).
Indeed take a sufficiently fine coefficient net.
For any member the maximum modulus on the unit sphere is at least \(c_{p,D}>0\) by compactness and injectivity of polynomial evaluation on the sphere for homogeneous polynomials.
On a line starting at \(z_i\) in such a maximizing unit direction the leading coefficient has modulus at least \(c_{p,D}\).
The value at zero in the line parameter has modulus at most \(c_{p,D}\epsilon^D\) by (6) and the net accuracy, for large \(n\).
The product of root moduli gives the required nearby zero.
All coefficients and moves may be complex.
The number of polynomials is independent of \(n\).

Replace the old variables on \(S\) by these zeros.
By the [uniform leakage estimate](Yin_C_F0399_v1.md#proof) this changes the old output in norm by at most \(C_\tau\epsilon\sqrt n\) off \(\tau n\) rows.
Use the same leakage estimate on the cross group when replacing \((Y_l)_{l\in J}\) by a center of a Euclidean \(\epsilon\)-net inside its cap and covariance conditions (7).
This costs another \(C_\tau\epsilon\sqrt n\) off at most \(\tau n\) rows.
By packing, the net has size at most \((C_h/\epsilon)^{2p|J|}\).
On the old side we have only required that the \(S\) blocks lie in the zero sets of the one chosen polynomial.
No net is taken over the unrestricted old inputs of the map.

For each fixed cross center the rows of (8) are centered independent under the old conditioning.
Their complex covariance is between \(c s_0 I_p\) and \(C s_0 I_p\) by (7), the identity of the strict upper variances and the invertible sum \(\sum_j\mathcal A_j\mathcal A_j^*\) from the joint noise margin.
Apply the [row coupling](Yin_C_F0399_v1.md#cross) to match their real covariances by independent realified Gaussian rows.
Each summand in (8) has norm at most a fixed multiple of \(L|(X_j)_{il}|\).
Thus (L-off) gives uniform comparison outside \(o(n)\) deterministic rows at every fixed accuracy, including for varying cross centers, by the subsequence argument there.
Use accuracy \(\epsilon\) per row.
For any prescribed \(B_*>0\) the probability of more than \(\tau n\) failed or discarded rows is at most \(e^{-B_* n}\) eventually by independence and the binomial bound.
This comparison is for each fixed test, with no conditioning on success of any input estimate.

Let \(H\subseteq I\setminus F\) omit at most \(3\tau n\) additional rows, allowing integer rounding.
The resulting complex output dimension is \(N=p|H|\).
The old parameter dimension and its dimension after imposing the equations satisfy
\[
       s=p|I|+pg|F|,\qquad
       l=s-|S|\le N-\eta n/4
\]
for sufficiently small \(\theta,\tau,s_0\), since \(|F|\le2\theta n\) eventually and \(p((g+1)|F|+3\tau n+O(1))<\eta n/5\).
Also \(N\ge pn/2\), and \(s/N\) is bounded.
If the witness exists, for one such \(H\) the Gaussian vector on these rows is within \(C'_\tau\epsilon\sqrt n\) of the negative old image with the imposed polynomial equations, by (4), both leakage bounds and the coupling.
Here we absorb the scaled \(o(\sqrt n)\) error at this fixed tolerance.
Divide the vector and map by \(\sqrt{s_0}\).
Now (3) and its real covariance extension apply with constants independent of \(s_0\), since the covariance bounds after division are fixed and \(l\le(1-\eta/(4p))N\).

Choose \(B_*\) large enough to pay for all set choices and an extra factor \(e^{2n}\), using at most \(2^{4n}\) choices of \(F,J,S,H\).
Use (3) with \(A_*=2B_*\), so the probability for a prescribed erasure is at most \(e^{-B_* n}\).
Set \(\epsilon=c_1 s_0\) with \(c_1>0\) sufficiently small for the tube radius, and take \(s_0\) so small that the log net cost is below \(n\), since it is \(O(s_0\log(1/s_0)n)\).
The earlier \(\theta,\tau\) are already fixed.
The polynomial net has fixed size.
Taking the union over all possible erasures and tests gives a summable failure bound.
This unions events on the original fresh rows by the separate couplings, using only the necessary small distances for each fixed test.
All common input estimates are imposed once outside that union.
This contradicts (6) almost surely eventually and proves (2).

<a id="area"></a>
## Quantifiers on the sheets

For fixed \(T,J_0\) the existence of an allowed correction in (1) is equivalent to a bound on the distance of the uncorrected residual off \(J_0\) to the restricted column space, in operator norm.
Indeed orthogonally project there and lift the projected columns within the allowed range.
Since \(Z\) is an isometry, any such correction columns extend to a map \(K_0\) by right multiplication by \(Z^*\).
The projection is Borel by rank strata.
The remaining tests use compact spheres of polynomials and frames with finitely many site subsets and weak inequalities.
Thus failure is measurable also with the level variable, by taking compact minima for each prescribed list of inequalities.
The fixed-point conclusion on each regular sheet, Fubini and dominated convergence of the failure indicators give the claimed area conclusion over the finitely many sheets.
Transpose uses the same argument with the conjugated inputs and transposed tuple, using the same exterior estimate.

## Current assessment

[Selected decision](#decision-polynomial-reviewed)

## Assessment history

### Decision polynomial-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:06 |
| status | open |
| reason | A dimension deficit in a complex polynomial image gives a uniform small probability for real Gaussian rows by restricting the imaginary volume. Applied to the ordinary equations this would give local polynomial visibility. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Polynomial observations](#statement) | All fixed degrees and widths, both orientations, fixed level and area conclusions. |
| argument | [Volume estimate](#argument) | Complex polynomial zero sets tested by real Gaussians, including singular zero sets. |
| support | [Complex covariance](#gaussian) | Uniform change of coordinates with possibly singular real covariance. |
| support | [Whitened columns](#whitening) | Trimming, full covariance and ordinary correction. |
| support | [Cross rows](#cross) | Fresh comparison, simultaneous nets and exponential bounds. |
| support | [Area conclusion](#area) | Measurability and sheet quantifiers. |
| support | [Volume monotonicity](../audits/literature/Dem82/readme.md#unaudited-discovery-overview) | Attribution to Dem82, Theorem 3, with the smooth case derived here. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original-law sufficiency problem. |
| dependency | [Model and ordinary sites](Yin_C_F0502_v1.md#statement) | Array, strict tuple and notation. |
| dependency | [Exterior estimate](Yin_C_F0502_v1.md#ordinary) | Two ranges including the constant range and diagonal bound. |
| dependency | [Ordinary recurrence](Yin_C_F0502_v1.md#spread) | Erasing a fixed fraction and retaining every unit combination. |
| dependency | [Gram determinant](Yin_C_F0404_v1.md#choice) | Site swap with normalization on the complement. |
| dependency | [Joint noise](Yin_C_F0424_v1.md#pairs) | Two margins by strict expansion. |
| dependency | [Rectangular estimate](Yin_C_F0404_v1.md#flat) | Repeated columns and exponential probability. |
| dependency | [Erased inputs](Yin_C_F0411_v1.md#flat) | Additional unrestricted values on erased sites. |
| dependency | [General drift](Yin_C_F0417_v2.md#flat) | Amplified expansion with arbitrary drift. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform clipped bounds. |
| dependency | [Gaussian coupling](Yin_C_F0399_v1.md#cross) | Real row comparison and net costs. |
| dependency | [Input laws](Yin_C_F0397_v1.md#weak) | High singular counts for single inputs. |

### Decision polynomial-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:11 |
| status | proved |
| reason | The independent verification covers the thin imaginary region in the volume estimate, the real Gaussian reduction, the covariance and erasure budgets and the transfer to all regular sheets in area. The result holds for fixed widths, degrees and source counts. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Polynomial observations](#statement) | All fixed degrees and widths, both orientations, fixed level and area conclusions. |
| argument | [Volume estimate](#argument) | Complex polynomial zero sets tested by real Gaussians, including singular zero sets. |
| support | [Complex covariance](#gaussian) | Uniform change of coordinates with possibly singular real covariance. |
| support | [Whitened columns](#whitening) | Trimming, full covariance and ordinary correction. |
| support | [Cross rows](#cross) | Fresh comparison, simultaneous nets and exponential bounds. |
| support | [Area conclusion](#area) | Measurability and sheet quantifiers. |
| support | [Volume monotonicity](../audits/literature/Dem82/readme.md#unaudited-discovery-overview) | Attribution to Dem82, Theorem 3, with the smooth case derived here. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original-law sufficiency problem. |
| dependency | [Model and ordinary sites](Yin_C_F0502_v1.md#statement) | Array, strict tuple and notation. |
| dependency | [Exterior estimate](Yin_C_F0502_v1.md#ordinary) | Two ranges including the constant range and diagonal bound. |
| dependency | [Ordinary recurrence](Yin_C_F0502_v1.md#spread) | Erasing a fixed fraction and retaining every unit combination. |
| dependency | [Gram determinant](Yin_C_F0404_v1.md#choice) | Site swap with normalization on the complement. |
| dependency | [Joint noise](Yin_C_F0424_v1.md#pairs) | Two margins by strict expansion. |
| dependency | [Rectangular estimate](Yin_C_F0404_v1.md#flat) | Repeated columns and exponential probability. |
| dependency | [Erased inputs](Yin_C_F0411_v1.md#flat) | Additional unrestricted values on erased sites. |
| dependency | [General drift](Yin_C_F0417_v2.md#flat) | Amplified expansion with arbitrary drift. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform clipped bounds. |
| dependency | [Gaussian coupling](Yin_C_F0399_v1.md#cross) | Real row comparison and net costs. |
| dependency | [Input laws](Yin_C_F0397_v1.md#weak) | High singular counts for single inputs. |
| review | [Independent review](../audits/reviews/Yin_R_F0542_v1.md#finding) | Independent review of polynomial observations on ordinary sites and the complex volume estimate for real Gaussian inputs. |
