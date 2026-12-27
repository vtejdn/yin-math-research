---
author: Yin
---

# Almost sure convergence on the original samples from the geometry of the free support

<a id="statement"></a>
## Thin support and a comparison of the two upper tails

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take any fixed [nested matrix expression](Yin_C_F0799_v1.md#statement) of square output order \(m\), with genuine finite Moore–Penrose inverses and arbitrary rectangular intermediate nodes.
Use independent Hermitian arrays under (L-off) and (D-trunc) and any coupling over sizes.
Write \(N=mn\), \(F_n=F(W)\), \(\nu_n\) for the eigenvalue probability with algebraic multiplicities, and \(\mu\) for the Brown probability of \(F(s)\) with normalized matrix trace at the free standard semicirculars.
Write \(\sigma_{n,z}\) for the singular probability of \(zI-F_n\) and \(\sigma_z\) for its free counterpart.
Put
\[
  H_T(\gamma)=\int\log^+(|x|/T)\,d\gamma(x),\qquad
  D_n(T)=H_T(\sigma_{n,0})-H_T(\nu_n),\qquad T\ge1 ,
\]
where \(\log^+0=0\).
Thus \(H_T\) ignores the part inside radius \(T\), and \(D_n(T)\ge0\) by exterior powers.
Assume almost surely
\[
                    \limsup_{T\to\infty}\limsup_n D_n(T)=0 .          \tag{1}
\]
Uniform integrability of the positive singular logarithms on each path suffices.
Condition (1) also permits arbitrarily large common tails, for example on normal matrices.

Here are two sufficient geometric hypotheses on the closed support \(K\) of \(\mu\).

* \(K\) is compact of planar area zero and its complement is connected.
* \(K\) has planar area zero and each component of its complement contains a sector
  \[
               \{r e^{i\theta}: r>R_0,\ \beta<\theta<\beta+\Theta\},
                     \qquad 0<\Theta\le2\pi,
  \]
  with
  \[
                 \liminf_{R\to\infty} R^{\pi/\Theta} H_R(\mu)=0 .      \tag{2}
  \]
  The sector and the radii in the lower limit may depend on the component.
  One may translate the origin by the same fixed amount throughout this geometric hypothesis and the test (2).
  In particular for \(K\subseteq\mathbb R\) it suffices to have a finite first absolute moment, and for \(K\subseteq[0,\infty)\) a finite moment of order \(1/2\) suffices.
  A line or ray with another direction is allowed as well.

Under either hypothesis, \(\nu_n\Rightarrow\mu\) almost surely through all sizes.
The result uses no change to the original finite evaluations.
In fact the pathwise conclusion holds on the event in (1), up to a null set.
The centered potentials converge almost surely in all finite local \(L^q\), \(q\ge1\).
When (1) holds almost surely, their disk norm errors tend to zero in every positive finite moment.
Ordinary convergence in the local norms also holds almost surely under the stronger pathwise uniform integrability of the positive singular logarithms.
The [bounded-size test below](#bounded) gives a sufficient condition directly on the expression.

<a id="argument"></a>
## A scalar inequality for every weak subsequential limit

We use only the [weak singular convergence](Yin_C_F0477_v1.md#arrays) at zero and at almost every complex shift on one event of probability one.
The free positive logarithmic moments \(H_1(\mu)\), \(H_1(\sigma_0)\) are finite and the [Brown identity](Yin_C_F0394_v1.md#proof) reads
\[
          U_\mu(z)=\int\log|z-y|\,d\mu(y)=\int\log x\,d\sigma_z(x)
\]
for almost every level.
Thus the argument also applies deterministically given these singular limits, logarithmic hypotheses and identity.
It extends the logarithmic upper comparison familiar from [Śniady, Lemma 2](../audits/literature/Sni02/readme.md) to the tail assumption (1) by removing the common scalar explicitly.

Fix such a path.
The product of the largest \(j\) eigenvalue moduli of a matrix is the spectral radius on its \(j\)-th exterior power, at most the product of the largest \(j\) singular values.
Taking the maximum over orders after dividing each factor by \(T\) gives the claimed sign of \(D_n(T)\).
For \(T>1\) we have
\[
  (\log T)\nu_n(\{|y|>T^2\})
    \le H_T(\nu_n)-H_{T^2}(\nu_n)
    \le H_T(\sigma_{n,0})-H_{T^2}(\sigma_{n,0})+D_n(T^2).
\]
The integrand of the difference on the right is bounded continuous for fixed \(T\).
Thus the laws are tight by weak singular convergence, \(H_T(\sigma_0)\to0\) and (1).

Along any weakly converging subsequence let \(\nu\) be its limit.
For \(L_T=H_1-H_T\), an integral of a bounded continuous function, we have
\[
           D_n(1)=L_T(\sigma_{n,0})-L_T(\nu_n)+D_n(T).
\]
Since \(D_n(1)\ge0\), passing to the limit at fixed \(T\) with the upper limit on the last term and then increasing \(T\) shows \(H_1(\nu)\le H_1(\sigma_0)<\infty\).
By the same equality and (1),
\[
                         D_n(1)\to H_1(\sigma_0)-H_1(\nu).             \tag{3}
\]

On this subsequence, for almost every \(z\),
\[
       H_1(\sigma_{n,z})-H_1(\sigma_{n,0})
                       \longrightarrow H_1(\sigma_z)-H_1(\sigma_0).
\]
Indeed individual singular values change by at most \(|z|\), and the function \(\log^+(x/T)\) on nonnegative arguments is \(1/T\)-Lipschitz.
This bounds the difference of the two discarded tails by \(|z|/T\).
Passing first with \(L_T\) shows finiteness of \(H_1(\sigma_z)\) by the same comparison at \(T=1\) for the clipped logarithm, and then the claimed convergence by letting \(T\) increase.
Lower semicontinuity of the integral of \(\log^-x\), extended by infinity at zero, gives
\[
 \limsup_n (U_{\nu_n}(z)-H_1(\nu_n))
  \le H_1(\sigma_z)-H_1(\sigma_0)+H_1(\sigma_0)-H_1(\nu)
                              -\int\log^-x\,d\sigma_z(x)
  = U_\mu(z)-H_1(\nu).
\]
Here we used (3) and the finite determinant identity for the shifted matrix.
On every disk the [centered kernel comparison](Yin_C_F0510_v1.md#centering) gives convergence on the left in \(L^1\) to \(U_\nu-H_1(\nu)\).
Passing to a further subsequence converging almost everywhere on all integer disks proves
\[
                               U_\nu\le U_\mu\quad\text{a.e.}           \tag{4}
\]

<a id="sectors"></a>
## Positive superharmonic differences

On each component of the complement of \(K\), \(U_\mu\) is finite and harmonic.
Indeed one can average the harmonic kernel on small closed disks disjoint from \(K\), using the positive log moment at infinity.
The potential \(U_\nu\) is upper semicontinuous by the local integrable upper bound and subharmonic by the submean inequality for the logarithmic kernel.
Thus \(w=U_\mu-U_\nu\) is lower semicontinuous and superharmonic there.
By (4) and the disk mean inequality it is nonnegative everywhere there.
A zero in the component forces \(w=0\) on every sufficiently small disk at the zero, by the mean inequality and lower semicontinuity.
Hence on each component it either vanishes or is strictly positive.
We will use the same minimum principle on bounded domains with nonnegative lower limits at the boundary, obtained by applying this zero argument at a putative negative minimum after subtracting the minimum.

At every radius \(R>0\) the circle mean of \(U_\gamma\) for a probability with finite positive log moment is \(\log R+H_R(\gamma)\).
This follows by integrating the circle mean of a single logarithmic factor.
Fubini is valid because the positive part is bounded in average by \(\log(1+R)+H_1(\gamma)\), and truncation of the negative part followed by the single-factor identity gives a finite integral of that part as well.
Consequently the mean of \(w\) on the circle, interpreted by potential differences, is at most \(H_R(\mu)\).
For almost every radius \(w\ge0\) almost everywhere on that circle by (4).

If \(K\) is compact, at radii containing \(K\) strictly inside one has \(H_R(\mu)=0\).
Thus the unbounded component has a zero and \(w\) vanishes there.
Connectedness of the complement in the first case then suffices.

In the second case work in the particular sector and put \(\lambda=\pi/\Theta\).
If \(w\) is positive throughout this component, take \(R_1>R_0\) positive.
The closed middle half of the arc of radius \(R_1\) has a positive lower bound for \(w\).
Write \(\phi=\lambda(\theta-\beta)\) and on the sector exterior to \(R_1\) consider the harmonic function
\[
           h(r,\theta)=(R_1/r)^\lambda \sin\phi
                       -(R_1/r)^{3\lambda}\sin(3\phi).
\]
Its harmonicity follows by the polar Laplacian, also for the full angle \(2\pi\) with its boundary ray omitted.
At the inner arc its value is \(-2\sin\phi\cos(2\phi)\), nonpositive outside the middle half.
On the rays its limiting value is zero and at infinity it tends uniformly to zero.
Thus \(w\ge c h\) on this sector for some \(c>0\).
Indeed choose \(c\) small using the inner arc, add a positive constant to \(w-ch\) for the far circular boundary, apply the minimum principle on increasingly large truncated sectors and remove the constant.
No value of \(w\) on the support is needed for the comparison, since it is nonnegative inside and \(h\) vanishes on the rays.

On the middle half of all sufficiently large arcs this gives \(w\ge c' R^{-\lambda}\) at radius \(R\).
The circle mean bound therefore gives \(H_R(\mu)\ge c''R^{-\lambda}\) for almost every sufficiently large \(R\), hence for all such \(R\) by continuity in the positive radius.
This contradicts (2).
It follows that \(w\) vanishes on the whole complement of \(K\).
The same reasoning works about the translated origin, with distances to that origin in the circle means and the tail condition.
For a line use the two half-planes, and for a ray use the slit plane.
A finite moment of order \(\lambda>0\) gives \(R^\lambda H_R(\mu)\to0\) by the tail integral of \(|y|^\lambda/\lambda\).

In both cases the support has area zero, so equality of the potentials holds almost everywhere in the plane.
Taking distributional Laplacians gives \(\nu=\mu\).
Every subsequence has now been accounted for.
The centered conclusions follow from the same bounded kernel argument as before.
Under pathwise uniform integrability of the positive singular logarithms we have \(\lim_{T\to\infty}\limsup_n H_T(\sigma_{n,0})=0\).
This gives (1) and convergence of the positive logarithmic moments of the eigenvalues by truncation, yielding the ordinary local norms.

<a id="bounded"></a>
## A test on bounded sizes

Use any of the input classes and its corresponding diagonal set \(\mathcal A\) from the [radius criterion](Yin_C_F0805_v1.md#statement).
On all finite Hermitian tuples \(X=A+Y\) there, test
\[
             \sup_{\max_j\|Y_j\|<t}\|F(A+Y)\|<\infty
                                   \quad\text{for each }t>0,           \tag{5}
\]
where the commuting \(A_j\) have joint spectrum in \(\mathcal A\) and are included in the supremum.
This is the bounded-size radius test for the fixed selfadjoint expression
\[
                           \begin{pmatrix}0&F\\F^*&0\end{pmatrix}
\]
since its spectral radius is the operator norm of \(F\).
The size bound is that of the cited criterion applied to this dilation.
It bounds the free singular spectrum by compact support of its free selfadjoint law and faithfulness, so the free Brown probability also has compact support.
The selfadjoint dilation already has weak convergence by the nested singular result.
The [pathwise test conclusion](Yin_C_F0805_v1.md#growth) on that event therefore gives convergence of the integrals of \(\log^+|x|\) for the dilation.
Indeed this function meets the logarithmic growth test there at every finite growth exponent, and bounded support on the samples is available at exponent zero.
The integral is exactly \(H_1(\sigma_{n,0})\) by the paired singular values with the doubled trace normalization.
Thus these positive singular logarithms are uniformly integrable on almost every path by truncation, and (1) holds.

Consequently (5) with free support of area zero and connected complement suffices unconditionally within that input class, even if the original evaluations are nonnormal.
It includes every such expression with **selfadjoint free value** satisfying (5).
The [moment and growth conclusions](Yin_C_F0805_v1.md#growth) then apply to the original output since its spectral radius is at most its norm and its weak event has full probability.
For example \(F=H+X(I-L^\dagger L)Y\) has free value \(H(s)\) for any freely injective square \(L\).
For a selfadjoint polynomial \(H\) and polynomial \(X,Y\), condition (5) holds in the class with bounded average raw diagonal second moment by the contraction bound on the projection.
In the unrestricted class one can instead use bounded expressions, for instance \(H=W_1(I+W_1^2)^{-1}\), \(X=W_2(I+W_2^2)^{-1}\), \(Y=\mathrm i I\), \(L=3-W_3\) in polynomial variable notation.

<a id="limitations"></a>
## Three tests on deterministic matrices

The following examples separate the hypotheses of the deterministic comparison.
All have a normal diagonal reference with the stated limiting law \(\mu\), and the shifts have the same weak singular limits as the reference by rank-one interlacing.
These examples concern this inference from singular limits and do not have the Wigner input laws of the Task.

First take the unitary cyclic shift in diagonal coordinates and subtract its closing edge in the original coordinates.
The nilpotent shift has all eigenvalues zero.
Both sequences have norms at most one, and the reference law tends to uniform probability on the circle, whose support separates the plane.
[Śniady, Section 2.6, equation (1)](../audits/literature/Sni02/readme.md#unaudited-discovery-overview) compares the nilpotent shift with its Haar unitary limit in star moments.
The finite cyclic reference and rank-one deletion here realize that comparison.

For two real-line examples use distinct real numbers \(x_1,\ldots,x_n\), \(P(z)=\prod_j(z-x_j)\), the diagonal reference with those entries and the rank-one change \(\mathbf1 v^{\mathsf T}\), where
\[
                        v_j=-\frac{(x_j-\mathrm i)^n}{P'(x_j)}.
\]
The changed characteristic polynomial is \(P(z)-\sum_j v_j P(z)/(z-x_j)\) by multilinearity.
It equals \((z-\mathrm i)^n\) since it is monic of degree \(n\) and agrees with it at every \(x_j\).
Taking equally spaced points on \([-1,1]\) gives compact support of area zero with connected complement and a different eigenvalue limit.
The preceding theorem implies failure of (1).

Finally use \(\theta_j=(j-1/2)\pi/n\) and \(x_j=\cot\theta_j\), giving the Cauchy limiting law \(dx/(\pi(1+x^2))\).
Indeed the uniform angle law gives that density, and restriction away from the endpoints followed by a bound on the omitted fraction suffices for bounded continuous tests.
Here \(P(z)=((z-\mathrm i)^n+(z+\mathrm i)^n)/2\) by evaluating at the \(n\) points.
Since \(x_j-\mathrm i=e^{-\mathrm i\theta_j}/\sin\theta_j\), differentiation gives \(|v_j|=1/(n\sin^2\theta_j)\).
The changed norm is therefore at most polynomial in \(n\).
The reference singular values in decreasing order are at most \(C n/j\) by the bound on cotangent in terms of distance to the endpoints and counting from both ends.
Their positive logarithms are uniformly integrable by summing \(\log^+(Cn/(jT))\), dividing by \(n\) and then taking \(T\to\infty\).
In fact the decreasing sum divided by \(n\) is at most \(\int_0^1\log^+(C/(uT))\,du\).
Rank-one interlacing and the polynomial norm bound preserve this property, so (1) holds.
However again the new eigenvalue probability is \(\delta_{\mathrm i}\).
The reference has every positive absolute moment below one, while
\[
           R H_R(\mu)=\frac{2}{\pi}\int_1^\infty
                    \frac{\log u}{R^{-2}+u^2}\,du\longrightarrow\frac2\pi.
\]
Thus the real-line conclusion cannot replace (2) merely by finiteness of every moment below one, even with uniformly integrable positive singular logarithms.

## Current assessment

[Selected decision](#decision-support-geometry-reviewed)

## Assessment history

### Decision support-geometry-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:42 |
| status | open |
| reason | The logarithmic tail comparison, sector criterion, bounded-size implication and examples await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Geometry and upper tails](#statement) | Almost sure weak limits on the original samples in two geometric situations with (1), and the corresponding potential modes. |
| argument | [Upper comparison](#argument) | Tightness and an inequality of potentials after subtracting common tails. |
| argument | [Sectors](#sectors) | Uniqueness from geometry and logarithmic tail decay at infinity. |
| argument | [Bounded-size condition](#bounded) | Selfadjoint dilation and transfer to the original output. |
| support | [Examples](#limitations) | Three deterministic tests for the limits of the inference. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The unmodified singular evaluation question. |
| dependency | [nested matrix expression](Yin_C_F0799_v1.md#statement) | Nested conventions, free and finite traces. |
| dependency | [weak singular convergence](Yin_C_F0477_v1.md#arrays) | Almost sure singular laws and logarithmic finiteness. |
| dependency | [Brown identity](Yin_C_F0394_v1.md#proof) | Potential and determinant identity for the affiliated evaluation. |
| support | [Śniady, Lemma 2](../audits/literature/Sni02/readme.md) | Attribution for logarithmic upper semicontinuity under different moment hypotheses. |
| dependency | [centered kernel comparison](Yin_C_F0510_v1.md#centering) | Continuity, uniform bounds after centering and the Laplacian. |
| dependency | [radius criterion](Yin_C_F0805_v1.md#statement) | Finite test applied to the dilation. |
| dependency | [moment and growth conclusions](Yin_C_F0805_v1.md#growth) | Growth conclusions on the event of weak convergence. |
| support | [shift comparison in Śniady, Section 2.6](../audits/literature/Sni02/readme.md#unaudited-discovery-overview) | Attribution for the cyclic and nilpotent shift comparison. |

### Decision support-geometry-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:47 |
| status | proved |
| reason | The independent review verifies the log tail comparison, the sector argument, the bounded-size transfer and all three deterministic examples. I clarified the attribution of the nilpotent shift and Haar unitary in Section 2.6 of Sni02. The finite cyclic reference and deletion are given here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Geometry and upper tails](#statement) | Almost sure weak limits on the original samples in two geometric situations with (1), and the corresponding potential modes. |
| argument | [Upper comparison](#argument) | Tightness and an inequality of potentials after subtracting common tails. |
| argument | [Sectors](#sectors) | Uniqueness from geometry and logarithmic tail decay at infinity. |
| argument | [Bounded-size condition](#bounded) | Selfadjoint dilation and transfer to the original output. |
| support | [Examples](#limitations) | Three deterministic tests for the limits of the inference. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The unmodified singular evaluation question. |
| dependency | [nested matrix expression](Yin_C_F0799_v1.md#statement) | Nested conventions, free and finite traces. |
| dependency | [weak singular convergence](Yin_C_F0477_v1.md#arrays) | Almost sure singular laws and logarithmic finiteness. |
| dependency | [Brown identity](Yin_C_F0394_v1.md#proof) | Potential and determinant identity for the affiliated evaluation. |
| support | [Śniady, Lemma 2](../audits/literature/Sni02/readme.md) | Attribution for logarithmic upper semicontinuity under different moment hypotheses. |
| dependency | [centered kernel comparison](Yin_C_F0510_v1.md#centering) | Continuity, uniform bounds after centering and the Laplacian. |
| dependency | [radius criterion](Yin_C_F0805_v1.md#statement) | Finite test applied to the dilation. |
| dependency | [moment and growth conclusions](Yin_C_F0805_v1.md#growth) | Growth conclusions on the event of weak convergence. |
| support | [Śniady, Section 2.6, equation (1)](../audits/literature/Sni02/readme.md#unaudited-discovery-overview) | Nilpotent shift and Haar unitary example. The cyclic finite realization is proved here. |
| review | [Independent review](../audits/reviews/Yin_R_F0838_v1.md#finding) | Independent review of the support geometry, comparison of upper tails and sufficient bounded-size test. |
