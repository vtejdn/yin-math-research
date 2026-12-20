---
author: Yin
---

# A probability at each singular value cutoff

In the spectral theorem a circle of radius \(r\) around every spectral value gives a probability on the plane.
Its logarithmic potential is obtained by replacing distances below \(r\) by \(r\).
We carry out this prescription on the singular values of a translate.
Even without a positive logarithmic moment there is a probability at each positive radius.
Integrating it over squared radii has a local formula involving the two moduli of the translate.

## Statement

### Holomorphic matrices

Use a von Neumann algebra \(M\) with faithful normal tracial state \(\tau\).
For a norm holomorphic \(m\)-by-\(n\) matrix \(D(z)\) over \(M\) on a plane domain put
\[
           H_z=D(z)^*D(z),\qquad K_z=D(z)D(z)^*,
        \qquad U_s(z)=\tfrac12{\rm tr}\log\max(H_z,sI)\qquad(s>0),
\]
where \({\rm tr}\) sums the trace on the diagonal and the maximum is by functional calculus.
Then \(U_s\) is continuous subharmonic.
Let \(\nu_s=(2\pi)^{-1}\Delta U_s\).
Use the positive measure \(\kappa_z\) determined on rectangles by
\[
        \kappa_z(B\times C)
            ={\rm tr}\big(1_B(H_z)D'(z)^*1_C(K_z)D'(z)\big).
\]
For \(x,y\ge0\), let \(m_{x,y}\) be the uniform probability on the segment from \(x\) to \(y\), a point mass for \(x=y\).
The following is an identity of positive measures in \((z,s)\) with planar area \(dA\):
\[
                \nu_s(dz)\,ds
          =\frac{dA(z)}{\pi}\int m_{x,y}(ds)\,d\kappa_z(x,y).
                                                                     \tag{1}
\]
The left side uses \(s>0\), assigning zero to the slice \(s=0\).
Thus the right side has no mass on that slice either.

### Arbitrary affiliated translates

Take any \(T\in L^0(M)\), let \(D(z)=zI-T\) and use the same \(H_z,K_z\).
Let \(\sigma_u(X)\), \(0<u<1\), denote the decreasing singular quantile in the probability trace.
Use the finite difference
\[
           U_s(z)=\int_0^1
            \log\frac{\max(\sigma_u(zI-T),\sqrt{s})}
                      {\max(\sigma_u(T),\sqrt{s})}\,du              \tag{2}
\]
at **each** \(s>0\).
In the bounded case this just resets the additive constant to give \(U_s(0)=0\).
Then \(U_s\) is continuous subharmonic, \(\nu_s\) is a probability and (1) holds with
\[
       \kappa_z(B\times C)=\tau\big(1_B(H_z)1_C(K_z)\big).
\]
Both marginals are the law of the squared singular values of \(zI-T\).
In particular for every nonnegative Borel \(f\) on \([0,\infty)\),
\[
      \frac1\pi\int_{\mathbb C}\int\int_0^1
                 f((1-v)x+v y)\,dv\,d\kappa_z(x,y)\,dA(z)
                        =\int_0^\infty f(s)\,ds .                  \tag{3}
\]

The probability depends weakly continuously on \(T\) in the measure topology and \(s\) in \((0,\infty)\), jointly.
The following comparisons hold.

- For normal \(T\), \(\nu_s\) is the convolution of the spectral probability with the uniform probability on the circle of radius \(\sqrt s\).
- If \(\tau(\log^+|T|)<\infty\), then \(\nu_s\) tends weakly to the Brown probability as \(s\downarrow0\).
- For \(0<s<t\), the difference of the two measures is
  \[
                \nu_t-\nu_s
                       =\frac1{4\pi}\Delta_z\int_s^t
                              \tau(1_{[0,v)}(H_z))\,\frac{dv}{v}.   \tag{4}
  \]
  For bounded \(T\), \(\nu_s\) is supported on \(\{|z|\le\|T\|+\sqrt s\}\).
  Integrals of smooth subharmonic functions over these probabilities are nondecreasing in \(s\), starting with the Brown probability at zero.
  The integral of each harmonic polynomial is independent of \(s\).

Equation (1) concerns the two **commuting actions** on a trace Hilbert space.
It does not require the two moduli in \(M\) to commute.
The affine germ of [C844](Yin_C_A0844_v1.md#statement) determines all these probabilities for bounded inputs by the singular laws.

## Argument

### Differentiation before choosing a cutoff

Left multiplication by \(K_z\) and right multiplication by \(H_z\) act on square integrable rectangular matrices.
Their commuting spectral projections give the measure \(\kappa_z\) at the vector \(D'(z)\), with \(x\) the right variable.
For bounded continuous tests this is locally a weakly continuous family, by polynomial approximation on common compact rectangles.
It has locally bounded mass \(\|D'(z)\|_2^2\).

For a polynomial \(g\) put \(h(x)=(xg'(x))'\).
We claim
\[
        \tfrac14\Delta_z {\rm tr}\,g(H_z)
               =\int\int_0^1 h((1-v)x+v y)\,dv\,d\kappa_z(x,y).
                                                                     \tag{5}
\]
Indeed, write \(D=D(z)\) and suppress \(z\) in \(H,K\).
For \(g(x)=x^a,\ a\ge1\), the holomorphic derivative of the trace is \(a\,{\rm tr}(H^{a-1}D^*D')\) by cyclicity.
In the antiholomorphic derivative, differentiating \(D^*\) gives the term with \(j=a-1\) in
\[
                     a\sum_{j=0}^{a-1}
                           {\rm tr}(H^j D'^* K^{a-1-j} D').
\]
Differentiating a copy of \(H\) inserts \(D'^*D\), giving the remaining terms by \(DH^kD^*=K^{k+1}\).
This sum is the integral of the divided difference of \(a x^a\) at \(x,y\), using its derivative on equal arguments.
That difference is the segment integral in (5).
Constants give zero on both sides.

For continuous compactly supported \(h\) on the nonnegative axis take
\[
             g(x)=\int_0^\infty h(s)\log\max(x,s)\,ds .
\]
This is continuous even at zero, with
\(g(x)-g(0)=\int_0^x t^{-1}\int_0^t h(s)\,ds\,dt\).
Approximating \(h\) uniformly on a bounded interval by polynomials gives polynomials approximating \(g\) there by this last formula with the same initial value.
Thus (5) holds distributionally on any compact region in the domain, taking the interval to contain all local spectra.
The same formula integrated against a test in \(z\) yields (1), initially as a distribution tested in both variables by products of test functions.
Fubini for the left side is justified by the local bound \(C(1+|\log s|)\) for \(U_s\) at small \(s\).

For each fixed \(s>0\), approximate a point mass there by nonnegative continuous densities with support shrinking to that point.
The potentials converge locally uniformly by continuity of the scalar cutoff in \(s>0\).
Thus \(\Delta U_s\) is positive, defining a measure and giving subharmonicity by smoothing or the submean inequality.
The measures are continuous on smooth compact tests as \(s\) varies over the positive axis.
They have integrable mass on compact sets up to \(s=0\), by dominating the set by a smooth nonnegative cutoff and using the preceding logarithmic bound.
Hence the identity on product tests gives equality of the locally finite measures, including at the endpoint in (1).

### Removing boundedness

One may write
\[
           \sigma_u(X)=\inf\{\|Xp\|:p=p^*=p^2,\ \tau(I-p)\le u\}
\]
in the decreasing quantile convention.
Indeed spectral truncation gives the upper estimate.
Any strictly smaller bound would make the chosen subspace have nonzero intersection with a bounded spectral interval above the bound, by the dimension comparison of [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices).
Consequently adding a bounded operator of norm \(a\) changes the quantiles by at most \(a\).
If \(X_j\to X\) in measure, then \(\sigma_u(X_j)\to\sigma_u(X)\) at each continuity index.
To see this, intersect any test projection with a projection of trace at least \(1-\delta\) where \(X_j-X\) has norm at most \(\delta\).
The change of trace allowance is at most \(\delta\) and the change in norm bound is at most \(\delta\), in both directions.
Use the quantiles at \(u-\delta,u+\delta\) and then decrease \(\delta\).
Monotonicity leaves at most countably many discontinuities.

The absolute integrand in (2) is bounded by
\(\log(1+|z|/\sqrt{s})\).
It follows by dominated convergence at the continuity indices that (2) is jointly continuous for convergence in measure of \(T\), ordinary convergence of \(z\) and \(s>0\).
This also gives uniform convergence on compact parameter sets in \(z,s\) along a converging sequence of operators.
In particular, truncating \(T\) in modulus gives continuous subharmonic approximants converging locally uniformly to \(U_s\).

For the same truncations the probability couplings \(\kappa_z\) converge weakly for every \(z\).
Indeed the two moduli squared converge in measure by [the affiliated operations](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
For nonnegative inputs \(H_j\to H\) in measure the contractions \((I+H_j)^{-1}\) converge in measure by the difference of inverses.
Products of these contractions for both variables converge in measure and in trace by uniform boundedness.
Polynomial approximation in the two coordinates \((1+x)^{-1},(1+y)^{-1}\) proves convergence on the compactified rectangle.
The limit puts no mass at infinity by the spectral measures of the two finite affiliated variables, giving ordinary weak convergence.
The two marginals agree by polar decomposition and equality of the kernel traces.
This also gives measurability in \(z\) by the same reasoning.
Apply bounded convergence to (5) in its integrated form (1) with \(h\) continuous of compact support.
The bound for (2) is locally integrable in \(s\) at zero uniformly on compact \(z\) sets.
This proves (1) for the affiliated input.

### Total mass

For fixed \(u\in(0,1)\) we have
\(\sigma_u(zI-T)/|z|\to1\) as \(|z|\to\infty\), by convergence of \(I-T/z\) to \(I\) in measure and continuity of the constant quantile function.
The bound for (2) therefore gives
\[
                       U_s(z)/\log|z|\longrightarrow 1
                                     \qquad(|z|\to\infty).
\]
For a continuous subharmonic function the difference of the circular means about the origin at radii \(R>1\) and \(1\) is
\(\int_1^R \nu_s(\{|z|<r\})\,dr/r\), by the [circle calculation of C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means).
Equivalently integrate the Laplacian of a smooth convolution and pass to the limit at almost every radius, using local boundedness of the masses and uniform convergence on compact sets.
Dividing by \(\log R\) and using monotonicity of the disk mass proves total mass one.
Now (1) gives (3) by marginalization.
The local uniform convergence already proved gives convergence on smooth compact tests for jointly varying \(T,s\).
Since all masses including the limiting mass are one, a compact cutoff retaining arbitrarily close to one of the limiting mass gives weak convergence.

### The two classical limits

For normal \(T\) use the ordinary spectral measure.
The difference in (2) equals the integral against its scalar law of
\[
             \log\max(|z-\lambda|,\sqrt s)
                          -\log\max(|\lambda|,\sqrt s).
\]
For example this follows first for bounded truncations, then by the same uniform bound for the scalar difference and by continuity of (2) in measure.
The first term is the circular average of \(\log|z-\lambda-\sqrt s\,e^{i\theta}|\), by the scalar mean formula, or by harmonicity inside and outside the circle and continuity of the mean.
Its normalized Laplacian is uniform probability on that circle.
The bound on the difference permits testing the Laplacian before integrating in \(\lambda\), proving the convolution formula.

For an input with finite positive logarithm in trace one can omit the subtractive term of (2) for computing Laplacians.
The remaining potentials decrease to \(\log\Delta(zI-T)\) by spectral integration.
Their limit is locally integrable and has the Brown probability as normalized Laplacian by [HS07, Theorem 2.7](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability).
Here \(\Delta\) inside the logarithm denotes the Fuglede–Kadison determinant.
The potentials have a common local upper bound for \(s\le1\) by the quantile bound and the positive logarithmic moment.
Thus the convergence is local in \(L^1\), proving weak convergence of the probabilities as above.

Integrating the scalar derivative of the logarithmic cutoff between two positive scales gives (4), with an additive constant in the potential killed by the Laplacian.
For bounded \(T\) both marginals of \(\kappa_z\) lie above or at \((|z|-\|T\|)^2\) if \(|z|>\|T\|\).
Hence (1) excludes mass beyond the stated disk, first for almost every \(s\), then at every positive \(s\) by continuity on compact tests away from the disk.
The function under the Laplacian in (4) has compact support there at the larger scale.
Testing (4) by a smooth subharmonic function, using a cutoff constant on a neighborhood of that compact disk, gives the claimed monotonicity since the integral multiplying its Laplacian is nonnegative.
For harmonic tests the difference vanishes.
The limit at zero uses the same compact support.
Finally the [metric germ of C844](Yin_C_A0844_v1.md#residues-and-normal-variations) gives the needed singular laws and hence (2) for all bounded translates.

## Current assessment

[Selected decision](#decision-reviewed-circle-probability)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:36 |
| status | open |
| reason | Test the spectral theorem by a sharp cutoff in the singular values, with a circle at each scalar point. Seek a positive normalization requiring no logarithmic moment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rectangular holomorphic curves, the segment formula including zero scale as a null slice, positive thresholds for arbitrary affiliated inputs, unit mass, continuity, comparisons and recovery at the germ. |
| argument | [Argument](#argument) | Differentiation and integrated cutoffs, compression characterization of quantiles, truncation, normalization at infinity, the normal convolution, the Brown limit with its hypothesis and scale differences. |
| dependency | [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Subharmonic functions, Riesz measures and circular means. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and distribution estimates. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial convergence in measure of affiliated operations. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability) | The Brown law for finite positive logarithmic moment. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Singular laws of bounded translates. |

### Decision reviewed-circle-probability

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:41 |
| status | proved |
| reason | The segment averages give positive measures at every cutoff. Subtracting before integration and using the circular growth at infinity prove unit mass for general affiliated translates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rectangular holomorphic curves, the segment formula including zero scale as a null slice, positive thresholds for arbitrary affiliated inputs, unit mass, continuity, comparisons and recovery at the germ. |
| argument | [Argument](#argument) | Differentiation and integrated cutoffs, compression characterization of quantiles, truncation, normalization at infinity, the normal convolution, the Brown limit with its hypothesis and scale differences. |
| dependency | [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Subharmonic functions, Riesz measures and circular means. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and distribution estimates. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial convergence in measure of affiliated operations. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability) | The Brown law for finite positive logarithmic moment. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Singular laws of bounded translates. |
| support | [FK86, pp. 273–274 and 281](../literature/pdf/FK86.pdf#page=6) | Definition 2.1, Proposition 2.2 and Lemma 3.4(ii) for the quantile facts proved here and checked in R902. |
| review | [R902](../audits/reviews/Yin_R_A0902_v1.md#finding) | The rectangular calculation, zero slice, affiliation without a logarithmic moment, continuity, two limits and named inputs. |
