---
author: Yin
---

# A finite spectral growth exponent and a tail bound for every matrix polynomial

<a id="statement"></a>
## Which degree controls the eigenvalues

Let \(P\) be a fixed \(m\)-square matrix polynomial in \(g\) selfadjoint letters with arbitrary complex coefficients.
Take the set \(\mathcal S\) of suffixes of its words, including whole words and the empty suffix, and \(d_0=m|\mathcal S|\).
At size \(1\le d\le d_0\) use Hermitian \(d\)-square input matrices \(X\) with real coordinate variables and write
\[
           \det(I-zP(X))=1+\sum_{j=1}^{md} c_{d,j}(X) z^j .
\]
Use ordinary total degree in the real variables, omitting zero polynomials.
Put
\[
               \gamma=\max\big(\{0\}\cup
           \{\deg c_{d,j}/j:1\le d\le d_0,\ 1\le j\le md,\ c_{d,j}\ne0\}\big).
                                                                         \tag{1}
\]
This is a nonnegative rational number at most the entry degree.
The maximum is unchanged if all finite sizes are allowed.
It is the **least** exponent \(\alpha\ge0\) allowing a fixed constant in
\[
          \rho(P(X))\le C(1+\max_j\|X_j\|)^\alpha
\]
on all sizes and Hermitian tuples, where \(\rho\) denotes spectral radius.

When \(\gamma=0\) the empirical eigenvalue probability on every such tuple is exactly that of \(P(0)\).
For \(\gamma>0\) there are constants \(C\ge1,\ D>0\) depending only on \(P\) such that at **every** size \(n\), on **every** Hermitian tuple \(X\) and for \(u\ge1\),
\[
   \sum_{\lambda\in\operatorname{spec}P(X)}
                   \log^+\frac{|\lambda|}{C u^\gamma}
        \ \le\ D\sum_{j=1}^g\sum_{l=1}^n
                       \log^+\frac{s_l(X_j)}u .                       \tag{2}
\]
All eigenvalues and singular values count multiplicity.
Use \(\log^+0=0\).
The left side uses eigenvalues even if the operator norm of the matrix polynomial grows faster than this exponent.

<a id="arrays"></a>
### Consequences for independent inputs

Use the [growth envelope setting](Yin_C_F0581_v1.md#statement), including fixed finite-variance laws or the independent Hermitian triangular arrays under (L-off) with bounded average raw diagonal second moments in every color and arbitrary coupling across sizes.
Write \(\nu_n\) for the empirical eigenvalue probability of \(P(W)\), \(\mu\) for the Brown measure of \(P(s)\) with normalized matrix trace and free standard semicirculars, and \(I_n(f)=\int f\,d(\nu_n-\mu)\).
For the almost-sure row with triangular arrays assume almost-sure weak convergence in the tested coupling.
The other rows use only [weak convergence in probability](Yin_C_F0418_v6.md#statement).
Under fixed laws [the almost-sure weak limit](Yin_C_F0394_v3.md#statement) holds on all sizes for polynomials.
If \(\gamma=0\) the two probabilities agree for every input at every size and all continuous tests are allowed.

For \(\gamma>0\), take a continuous nondecreasing \(B:[0,\infty)\to[0,\infty)\) and all continuous real \(f\) with \(|f(z)|\le C_f(1+B(|z|))\).
The following conditions suffice in the [unbounded test question](../tasks/Yin_T_F0012_v4.md#axis-c-modes).

| Conclusion | Fixed laws | Triangular arrays |
| --- | --- | --- |
| \(I_n(f)\to0\) almost surely on a single event for the whole class | \(B(t)=O(t^{1/\gamma})\) | \(\displaystyle\int_1^\infty B(t)^2t^{-1-2/\gamma}\,dt<\infty\) |
| Convergence in probability or against the mean probabilities | \(B(t)=O(t^{2/\gamma})\) | \(B(t)=O(t^{2/\gamma})\) |
| \(\mathbb E|I_n(f)|^r\to0,\ r>0\) | \(B(t)^{\max(1,r)}=O(t^{2/\gamma})\) | \(B(t)^{\max(1,r)}=O(t^{2/\gamma})\) |

All conditions are also **necessary for a guarantee over the stated input class for this particular \(P\)** if (1) attains \(\gamma\) on a single real scalar coordinate line.
Precisely, this means some color \(j_0\) has
\[
           \max_{j:c_{1,j}(t e_{j_0})\ne0}
                           \frac{\deg_t c_{1,j}(t e_{j_0})}{j}
                                             =\gamma .                 \tag{3}
\]
Here nonzero in the index means as a polynomial.
For the necessity assertions use the single radial test \(B(|z|)\), and examples with almost-sure weak convergence.
No claim of probabilistic optimality for every other \(P\) is made.

For example,
\[
                 P=\begin{pmatrix}0&x_1^3\\1&0\end{pmatrix}
\]
has \(\gamma=3/2\) by squaring and evaluating on the scalar line.
The common probability and mean power threshold is \(4/3\).
The calculation also permits several noncommuting letters, as in the example below.

<a id="argument"></a>
## Compression of an eigenvector and the zero case

Take any eigenvector of \(P(X)\) and write its channel components as \(v_i\in\mathbb C^n\).
Compress the tuple to the span \(H\) of all \(X_w v_i\) for \(w\in\mathcal S\) and \(1\le i\le m\), with \(X_\emptyset=I\).
Its dimension lies in \([1,d_0]\).
If \(Y_j=\pi_H X_j|_H\), then \(Y_w v_i=X_w v_i\) by applying the letters from the right, since every intermediate suffix vector lies in \(H\).
Thus the eigenvalue persists, and each norm can only decrease.

At each of the finitely many test sizes, with \(T=1+\max\|X_j\|\), every nonconstant characteristic coefficient has modulus at most \(C_0 T^{\gamma j}\), and likewise for the constants.
Using \(z=1/\lambda\) for a nonzero eigenvalue shows \(|\lambda|\le C T^\gamma\) by the triangle inequality and a geometric sum, with \(C\) uniform on these sizes.
Compression gives the bound on all sizes.
Conversely a bound of exponent \(\alpha\) bounds every coefficient at every fixed size by \(C_{d,j} T^{\alpha j}\) by the elementary symmetric sums.
This forces degree at most \(\alpha j\) by scaling a real tuple on which the highest homogeneous part does not vanish.
This proves all assertions about the exponent.

In particular for \(\gamma=0\) the coefficients at every size are constant, so the spectrum with multiplicities agrees with that at zero.
It gives exactly the eigenvalue probability of \(P(0)\).
The polynomial weak limit in probability identifies the Brown measure with this probability, by using for example normalized GUE inputs.
An example with noncommuting inputs and a fractional positive exponent is
\[
        P=\begin{pmatrix}0&x_1^3+x_1x_2x_1-x_2x_1^2\\1&0\end{pmatrix}.
\]
The square has the same cubic on both diagonal slots and zeros elsewhere.
Thus the norm of the square is bounded by \(3T^3\), giving spectral exponent at most \(3/2\), with equality on the \(x_1\) line.

<a id="strip"></a>
## Comparing determinants along a real segment

Here is the bound used to avoid a dependence on the norm of the polynomial output.
Take \(A,B\) two Hermitian tuples and let \(k\) be the sum of ranks of \(A_j-B_j\).
Suppose the segment \(B+t(A-B)\), \(0\le t\le1\), has input norms at most \(T\ge1\).
Write
\[
           H(z,t)=\det(I-zP(B+t(A-B))).
\]
Its degree in \(t\) is at most \(Lk\) with \(L\ge1\) fixed by \(P\).
Indeed the matrix difference in the two determinants at \(t\) and zero has rank at most \(k m\sum_w |w|\) by telescoping the words, also for complex \(t\).
Multilinearity in columns kills every term using more columns of that difference, while each of the used columns has degree at most the entry degree.
The same reasoning applies to changing any subset of input directions along an affine line, regardless of the other entries.

Take \(C_2\ge1\) such that the spectral bound on the segment is \(C_2 T^\gamma\).
For \(|z|<(C_2 T^\gamma)^{-1}\) and real \(0\le t\le1\), \(H(z,t)\ne0\).
On this disk define the holomorphic function
\[
               f(z)=\int_0^1\frac{\partial_t H(z,t)}{H(z,t)}\,dt .
\]
Then \(f(0)=0\), \(\exp(f(z))=H(z,1)/H(z,0)\), and
\[
                              |\operatorname{Im} f(z)|\le \pi Lk .
\]
Indeed for fixed \(z\) factor the polynomial in \(t\).
Each factor \(t-a\) traverses a line segment missing zero, so its continuous argument changes by at most \(\pi\).
There is no choice of a principal logarithm in this estimate.

For \(k>0\), \(U=\pi Lk+\mathrm i f\) has nonnegative real part and \(U(0)=\pi Lk\).
Apply Schwarz's lemma to \((U-U(0))/(U+U(0))\) on the disk.
On its concentric half disk \(|f|\le 2\pi Lk\).
For \(k=0\) the ratio is one.
In particular
\[
                  \left|\frac{H(z,1)}{H(z,0)}\right|
                    \le \exp(2\pi Lk)
                \qquad (|z|\le(2 C_2 T^\gamma)^{-1}).                 \tag{4}
\]

<a id="interpolation"></a>
## Separate interpolation of the large input eigenvalues

At \(T\ge1\) set the eigenvalues of each \(X_j\) of modulus greater than \(T\) to zero, obtaining the tuple \(B\).
Use \(k\) for the total number removed, with multiplicity.
Return them as independent parameters \(T t_l\) along the original orthogonal rank-one projections within each color.
Denote the new tuple by \(X(t)\).
For \(t\in[-1,1]^k\) the input norms stay at most \(T\), including on the segment from \(B\).
Thus at each \(|z|\le(2 C_2 T^\gamma)^{-1}\) the polynomial in \(t\)
\[
                     \frac{\det(I-zP(X(t)))}{\det(I-zP(B))}
\]
is bounded by \(\exp(2\pi L k)\) on that cube and has degree at most \(L\) in each separate variable by the rank-one calculation above.
Interpolate in each coordinate on the same \(L+1\) distinct nodes in \([-1,1]\).
The sum of absolute Lagrange weights is at most \(C_L |v|^L\) at any real \(v\) of modulus above one, directly from the product formulas.
Consequently, writing \(a_l\) for the removed eigenvalues,
\[
       \left|\frac{\det(I-zP(X))}{\det(I-zP(B))}\right|
                     \le \exp(C_3 k)\prod_{l=1}^k(|a_l|/T)^L.          \tag{5}
\]
This estimate is also valid with \(k=0\).

Average the logarithm on the circle at the indicated radius.
Each linear factor contributes the positive logarithm of the eigenvalue modulus times the radius, using the circular log identity also at equality.
The denominator has average zero.
Hence
\[
          \sum_\lambda\log^+\frac{|\lambda|}{2 C_2 T^\gamma}
                     \le C_3 k+L\sum_l\log(|a_l|/T).
\]
Use \(T=\exp(1)u\).
Every removed eigenvalue gives \(\log(|a_l|/u)=1+\log(|a_l|/T)\), proving (2).
No dimension enters the constants in (2).

<a id="transfer"></a>
## Passing the envelopes through (2)

Write
\[
           y_\lambda=\gamma^{-1}\log^+(|\lambda|/C),\qquad
                      x_{jl}=\log^+s_l(X_j).
\]
Using \(u=\exp(t)\), (2) gives
\[
           \sum_\lambda(y_\lambda-t)_+
                         \le(D/\gamma)\sum_{j,l}(x_{jl}-t)_+
                                                   \qquad(t\ge0).
\]
Thus the same inequality holds with any nondecreasing convex \(G\) vanishing at zero and the hinge at \(t\) replaced by \(G\).
Indeed interpolate \(G\) on the finite lists together with zero, using nonnegative multiples of the hinges at zero and the positive breakpoints.
Apply this also to \((G-G(t))_+\).

For a positive power \(p\) use \(G(y)=\exp(py)-1\).
Above \(t+1\) the excess over \(G(t)\) dominates \((1-\exp(-p))\exp(py)\).
Consequently vanishing input \(p\)-power tails in the averages divided by \(n\), on a path or in mean, give vanishing output \(p/\gamma\)-power tails in the same mode.
This also accounts for the constant \(C\).
Use the [fixed-law first-power estimate](Yin_C_F0393_v1.md#paths) on paths and the [second-power estimate](Yin_C_F0393_v1.md#mean) in mean for both models.
This proves all the power upper bounds.
The corresponding convergence follows by continuous cutoffs and weak convergence, since \(\mu\) has compact support.
For the moment row, when \(r\ge1\) apply Jensen on the tail with \(|f|^r\) using mean second-power tails of the inputs.
For \(r<1\) use convergence in absolute mean.
The bounded cutoff errors converge in every finite positive moment by boundedness and weak convergence in probability.

For the triangular almost-sure row, apply the [dyadic majorant](Yin_C_F0581_v1.md#argument) to \(u\mapsto B(Cu^\gamma)\) on \(u\ge1\).
Indeed the integral assumption gives
\(\int_1^\infty B(Cu^\gamma)^2u^{-3}\,du<\infty\)
by substitution.
Use the cited majorant with degree parameter one and envelope \(B(Cu^\gamma)\).
It gives a nondecreasing \(A\) majorizing this envelope on \(u\ge1\), satisfying
\[
                c^{1/2}A(u)\le A(cu)\le c^{3/2}A(u)\qquad(c\ge1),
\]
and the [entry argument](Yin_C_F0581_v1.md#entries) gives vanishing \(A\)-tails of all input singular lists almost surely.
Take \(G(y)=\int_0^y A(\exp x)\,dx\).
It is convex, bounded above by \(2A(\exp y)\), and \(G(y)-G(t)\ge\exp(-3/2)A(\exp y)\) at \(y\ge t+1\) by using the last unit interval.
The hinge comparison proves vanishing \(B\)-tails for the output eigenvalues.
This proves convergence for the entire indicated class on the same event.

<a id="spike"></a>
## Stability of a spectral witness under a smaller background

We give a deterministic observation valid for any finite witness of (1).
Take a fixed Hermitian tuple \(H\) of size \(d\) such that at least one of the polynomials \(c_{d,j}(aH)\) in \(a\) has degree \(\gamma j>0\).
Use \(H\) also for its zero extension to any \(n\ge d\), allowing a simultaneous unitary change.
There are constants \(c,\epsilon>0,\ A_0<\infty\) such that
\[
           \rho(P(AH+Y))\ge c A^\gamma
           \qquad(A\ge A_0,\ \max_j\|Y_j\|\le\epsilon A) .             \tag{6}
\]
The bound is uniform in \(n\).
A witness on one upper edge will give sharpness under (3).

Work on arbitrary sequences \(A\to\infty,\ \max_j\|Y_j\|=o(A)\).
The scaled characteristic polynomial on the **original** \(d\)-dimensional witness has limit
\[
             F_H(z)=\lim_{A\to\infty}
                              \det(I-z A^{-\gamma}P(AH))
                               \quad\text{at size }d .
\]
This is coefficientwise convergence by (1) at all sizes.
The polynomial has constant term one and a nonzero coefficient at a positive order.
We claim that the ratios on the enlarged space
\[
                   F_A(z)=\frac{\det(I-z A^{-\gamma}P(AH+Y))}
                                    {\det(I-z A^{-\gamma}P(Y))}
\]
converge to \(F_H\) locally uniformly in the plane.

The denominator has no zero on any given bounded disk eventually by the spectral bound on \(P(Y)\).
For uniform boundedness on \(|z|\le R\) apply (4) at \(T=\delta A\) with \(2C_2 R\delta^\gamma<1\).
First replace \(H\) by \(t H\) for \(0\le t\le t_0\) with \(t_0>0\) fixed so that \(t_0\max_j\|H_j\|\le\delta/2\).
Then both endpoints and the segment meet the input norm bound for large \(A\).
The sum of ranks is bounded independently of \(n\).
The resulting ratios have bounded degree in \(t\), so interpolation up to \(t=1\) on this fixed interval gives the required bound on \(F_A\).

To determine its Taylor coefficients, fix \(l\ge1\).
The polynomial \(\operatorname{Tr}P(X)^l\) with unnormalized trace has degree at most \(\gamma l\) in the Hermitian variables at every size by the spectral bound.
Indeed its absolute value is at most \(mn\rho(P(X))^l\) and scaling suffices again.
In the difference
\[
      A^{-\gamma l}\big(\operatorname{Tr}P(AH+Y)^l-
                                     \operatorname{Tr}P(Y)^l\big)
\]
we can therefore discard all higher homogeneous parts as zero polynomials.
In the remaining word expansion every term contains a copy of \(H\), so its trace is bounded in modulus by a **fixed** rank times the operator norm of that term.
Here \(m,d,l\) are fixed even when \(n\) increases.
Terms involving \(Y\) hence contribute \(o(1)\) after scaling, and the pure terms give exactly the same limit as the scaled trace on the original witness, since the fixed-size constant term divided by \(A^{\gamma l}\) vanishes.
The coefficient of \(z^l\) in the logarithm at zero is minus this scaled trace difference divided by \(l\), by factorization into eigenvalues.
Thus the Taylor coefficients of \(F_A\) tend to those of \(F_H\).
The uniform bounds on larger disks and Cauchy's estimates give convergence locally uniformly as claimed.

A circle around a zero of \(F_H\), avoiding zero and all other distinct roots, now contains a zero of \(F_A\) inside it for large \(A\) by Rouché's theorem.
The fixed outer radius of this circle gives a strictly positive lower bound for \(\rho(P(AH+Y))/A^\gamma\).
If no constants in (6) worked, one could use \(A\ge l,\ \epsilon=1/l,\ c=1/l\) successively to contradict this argument.
This proves (6).

<a id="necessity"></a>
## The one-color examples

Under (3) take the two-site real symmetric interchange in color \(j_0\) and zeros in all other colors.
It is unitarily equivalent to scalar arguments \(1,-1\) in this color.
The limiting polynomial of the two-site witness is the product of those of the scalar lines in the two directions.
By (3) at least one is nonconstant and both have constant term one, so the product is nonconstant.
Thus this is a witness in (6), also after a sign change.
It gives exactly the [edge lower bound](Yin_C_F0581_v1.md#edge) with exponent \(\gamma\), including arbitrary backgrounds of norm at most \(\epsilon A\) after deleting the edge and its reflection.
This argument permits an input degree strictly larger than \(\gamma\).

Now use the [triangular example](Yin_C_F0581_v1.md#triangular) with \(F(A)=B(cA^\gamma)\) and the [fixed-law examples](Yin_C_F0581_v1.md#fixed) with \(F_0(A)=B(c2^{-\gamma/2}A^\gamma)\).
For clarity, the almost-sure integral fails precisely when \(\int_1^\infty F(A)^2 A^{-3}\,dA\) diverges.
The inverse threshold \(t_n\) for \(F(A)\ge C_0 n\) then has \(\sum_n n/\max(t_n,n^{3/4})^2=\infty\), by the same integral calculation.
The indicated real spikes with a slowly vanishing variance budget therefore occur in isolation infinitely often under independent sizes, with a negligible background by the conditional norm estimate.
Here \(C_0>m(1+\int B(|z|)\,d\mu)\) and the radial average is at least \(C_0/m\) on the good spike events.
For the three fixed-law constructions the only required unbounded ratios at infinity are respectively \(F_0(A)/A,\ F_0(A)/A^2,\ F_0(A)^r/A^2\) for the almost-sure row, probability or mean row, and moment row at \(r>1\).
Failure of each stated condition gives exactly the corresponding unbounded ratio.
The sizes, raw masses, variance budgets and conditional bounds in those constructions use no integrality of the exponent in \(F_0\).
At the selected sizes the spike after normalization has modulus at least \(A_i/\sqrt2\) and its background norm is at most \(C A_i/i\) on the retained events.
Thus (6) supplies the required lower bound \(F_0(A_i)/(2mn_i)\) on the radial statistic with the same probabilities.
This proves all the failures including lower positive moments in the probability example.
The four-phase remainder keeps the real spike contribution to the raw pseudovariance at most \(1/2\), so the [separated weak theorem](Yin_C_F0571_v1.md#assembly) applies to the triangular examples as well.
All assertions concern fixed polynomials.

## Current assessment

[Selected decision](#decision-spectral-reviewed)

## Assessment history

### Decision spectral-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:44 |
| status | open |
| reason | Compressing one eigenvector bounds the test size. A holomorphic determinant ratio and separate interpolation propose a tail estimate at that spectral exponent, with sharp examples when a scalar line attains it. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Spectral growth and tails](#statement) | Finite exponent, zero case, uniform tail comparison, array guarantees and the sharp cases, including stability (6). |
| argument | [Compression](#argument) | Whole argument beginning with the finite dimension bound and optimality of the exponent. |
| support | [Arrays](#arrays) | Models, modes and exact scope of necessity. |
| support | [Segment](#strip) | Rank-dependent bound on the logarithm of a determinant ratio. |
| support | [Interpolation](#interpolation) | Rank-one variables, tensor interpolation and the circular logarithmic average. |
| support | [Growth classes](#transfer) | Convex comparison, moments and a dyadic majorant. |
| support | [Stability](#spike) | Uniform growth near a finite-dimensional witness in arbitrary larger dimensions. |
| support | [Examples](#necessity) | Two-site witness on a single scalar line and all sharpness transfers. |
| dependency | [growth envelope setting](Yin_C_F0581_v1.md#statement) | Input assumptions and earlier degree table. |
| dependency | [weak convergence in probability](Yin_C_F0418_v6.md#statement) | Weak convergence in probability for matrix polynomials. |
| dependency | [the almost-sure weak limit](Yin_C_F0394_v3.md#statement) | All-size fixed-law weak convergence. |
| support | [unbounded test question](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Growth and moment question. |
| dependency | [fixed-law first-power estimate](Yin_C_F0393_v1.md#paths) | First-power input tails on fixed-law paths. |
| dependency | [second-power estimate](Yin_C_F0393_v1.md#mean) | Second-power mean input tails for both models. |
| dependency | [dyadic majorant](Yin_C_F0581_v1.md#argument) | Construction with the rescaled envelope and degree parameter one. |
| dependency | [entry argument](Yin_C_F0581_v1.md#entries) | Almost-sure input tails for the dyadic majorant. |
| dependency | [edge lower bound](Yin_C_F0581_v1.md#edge) | Spike setting, conditional norm estimate and background law. |
| dependency | [triangular example](Yin_C_F0581_v1.md#triangular) | Divergence example with the spectral exponent. |
| dependency | [fixed-law examples](Yin_C_F0581_v1.md#fixed) | Three fixed input laws with the rescaled function. |
| dependency | [separated weak theorem](Yin_C_F0571_v1.md#assembly) | Verification of the weak premise for the examples. |

### Decision spectral-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:54 |
| status | proved |
| reason | The rank interpolation estimate has no ambient dimension loss, the witness survives an arbitrarily large background of small relative norm, and the independent review checks the modal conclusions under their exact hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Spectral growth and tails](#statement) | Finite exponent, zero case, uniform tail comparison, array guarantees and the sharp cases, including stability (6). |
| argument | [Compression](#argument) | Whole argument beginning with the finite dimension bound and optimality of the exponent. |
| support | [Arrays](#arrays) | Models, modes and exact scope of necessity. |
| support | [Segment](#strip) | Rank-dependent bound on the logarithm of a determinant ratio. |
| support | [Interpolation](#interpolation) | Rank-one variables, tensor interpolation and the circular logarithmic average. |
| support | [Growth classes](#transfer) | Convex comparison, moments and a dyadic majorant. |
| support | [Stability](#spike) | Uniform growth near a finite-dimensional witness in arbitrary larger dimensions. |
| support | [Examples](#necessity) | Two-site witness on a single scalar line and all sharpness transfers. |
| dependency | [growth envelope setting](Yin_C_F0581_v1.md#statement) | Input assumptions and earlier degree table. |
| dependency | [weak convergence in probability](Yin_C_F0418_v6.md#statement) | Weak convergence in probability for matrix polynomials. |
| dependency | [the almost-sure weak limit](Yin_C_F0394_v3.md#statement) | All-size fixed-law weak convergence. |
| support | [unbounded test question](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Growth and moment question. |
| dependency | [fixed-law first-power estimate](Yin_C_F0393_v1.md#paths) | First-power input tails on fixed-law paths. |
| dependency | [second-power estimate](Yin_C_F0393_v1.md#mean) | Second-power mean input tails for both models. |
| dependency | [dyadic majorant](Yin_C_F0581_v1.md#argument) | Construction with the rescaled envelope and degree parameter one. |
| dependency | [entry argument](Yin_C_F0581_v1.md#entries) | Almost-sure input tails for the dyadic majorant. |
| dependency | [edge lower bound](Yin_C_F0581_v1.md#edge) | Spike setting, conditional norm estimate and background law. |
| dependency | [triangular example](Yin_C_F0581_v1.md#triangular) | Divergence example with the spectral exponent. |
| dependency | [fixed-law examples](Yin_C_F0581_v1.md#fixed) | Three fixed input laws with the rescaled function. |
| dependency | [separated weak theorem](Yin_C_F0571_v1.md#assembly) | Verification of the weak premise for the examples. |
| review | [Independent review](../audits/reviews/Yin_R_F0591_v1.md#finding) | Spectral exponent, rank interpolation, stable witnesses and envelope tests under the stated weak hypotheses. |
