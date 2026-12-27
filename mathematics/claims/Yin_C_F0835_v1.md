---
author: Yin
---

# Poisson sweeping and almost sure limits of the original singular evaluations

<a id="statement"></a>
## Two tests requiring no bounds on large singular logarithms

For [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take a square [nested expression](Yin_C_F0799_v1.md#statement) with arbitrary rectangular intermediate nodes and actual Moore–Penrose inverses, including at the free tuple.
Take the independent Hermitian arrays under (L-off) and (D-trunc), with any coupling over sizes.
Write \(A_n=F(W)\), \(A=F(s)\) at the free standard semicirculars, \(N=mn\) for the output order, and \(\nu_n\) for the eigenvalue probability with algebraic multiplicities.
Use the normalized matrix trace for the free Brown probability \(\mu\).
Let \(m_{\mathbb T}\) be uniform probability on the unit circle and \(h_{\mathbb R}(dx)=dx/(\pi(1+x^2))\).
For a probability \(\gamma\) on the corresponding boundary put
\[
             c(\gamma)=\max\{a\in[0,1]:\gamma\ge a m_{\mathbb T}\}
   \quad\text{or}\quad
             c(\gamma)=\max\{a\in[0,1]:\gamma\ge a h_{\mathbb R}\}.
\]
The inequalities are between measures.
Consider either of the following situations.

1. \(A\) is unitary, \(c(\mu)=0\), and \(\limsup_n\|A_n\|\le1\).
2. \(A\) is selfadjoint, possibly unbounded, \(c(\mu)=0\), and
   \(\liminf_n\lambda_{\min}(\operatorname{Im} A_n)\ge0\), where
   \(\operatorname{Im} D=(D-D^*)/(2\mathrm i)\).

On one event of probability one, simultaneously for all such fixed expressions, the corresponding path conditions imply
\[
                              \nu_n\Rightarrow\mu .                    \tag{1}
\]
The same conclusion in case 2 holds with signs reversed by taking the adjoint.
Here and below the Brown probability of a normal evaluation is its spectral probability.
In both cases the logarithmic potentials after subtracting their respective unit disk averages converge in every finite local \(L^q,\ q\ge1\).
In case 1 this holds for the ordinary potentials as well.
If the path conditions hold almost surely, the mean probabilities converge weakly and the centered norm errors on any fixed disk tend to zero in every positive finite moment.

A gap anywhere on the boundary suffices for \(c(\mu)=0\), as does a finite first absolute moment on the line.
The real test also allows heavy tails of infinite first moment and full support.
For example a probability of density proportional to \(|x|/(1+|x|)^3\) has these properties.
We give a [finite test and examples](#expressions) below.
The condition on \(c\) is exact for the deterministic information in [the classification](#classification).
That sharpness concerns what the comparison can prove, with no assertion of necessity in the independent array model.

<a id="sweeping"></a>
## The disk and the line

For \(w\) in the open unit disk define the circle probability
\[
         P_w(d\zeta)=\frac{1-|w|^2}{|\zeta-w|^2}\,m_{\mathbb T}(d\zeta)
\]
and for \(|w|=1\) set \(P_w=\delta_w\).
This is the planar [Poisson kernel, ABR01, (1.15)–(1.16) and Theorem 1.17, pp. 12–13](../audits/literature/ABR01/readme.md#yin).
For a probability \(\eta\) on the closed disk write \(\mathcal P\eta=\int P_w\,d\eta(w)\).
Expansion of the two geometric series in the denominator gives
\[
          \int \zeta^l\,dP_w(\zeta)=w^l,\qquad l=0,1,\ldots .
\]
Indeed at \(|w|<1\) the terms surviving circle integration give \((1-|w|^2)w^l\sum_{b\ge0}|w|^{2b}\).
The boundary case is immediate.
Together with complex conjugates these powers span the trigonometric polynomials, which are uniformly dense on the circle.
Thus sweeping is continuous for weak convergence, and \(\mathcal P\eta=\omega\) exactly when all holomorphic moments agree with those of the circle probability \(\omega\).

If \(\mathcal P\eta=\omega\) then
\[
              \int\frac{1-|w|}{1+|w|}\,d\eta(w)\le c(\omega) .          \tag{2}
\]
Indeed the integrand is the minimum interior density and vanishes on the circle.
Thus \(\eta=\omega\) is the only possibility precisely when \(c(\omega)=0\).
If \(c(\omega)>0\), use \(\omega-a m_{\mathbb T}+a\delta_0\) for any \(0<a\le c(\omega)\).
The maximum of \(\eta(\{|w|\le r\})\) for \(0\le r<1\) is at most \(\min(1,c(\omega)(1+r)/(1-r))\).
Existence of a maximum follows by compactness and upper semicontinuity.

Write
\[
                 \kappa(z)=\frac{z-\mathrm i}{z+\mathrm i},
                 \qquad \kappa^{-1}(w)=\mathrm i\frac{1+w}{1-w}.
\]
This maps the closed upper half-plane onto the closed disk with \(1\) removed, and sends \(h_{\mathbb R}\) to \(m_{\mathbb T}\) by the boundary derivative.
For a probability \(\eta\) on the closed upper half-plane define \(\mathcal H\eta\) by pushing forward under \(\kappa\), sweeping, then pulling back.
There is no mass at \(1\) after sweeping.
Conversely if \(\mathcal P\theta=\kappa_*\mu\) for a real probability \(\mu\), then \(\theta(\{1\})=0\) since any such atom would be preserved.
The lifting and uniqueness assertions therefore hold on the line too, with \(\mathcal H\) and \(h_{\mathbb R}\) replacing \(\mathcal P\) and \(m_{\mathbb T}\).
The transfer of weak limits through \(\kappa^{-1}\) uses only absence of a limiting atom at \(1\), by restricting away from successively smaller neighborhoods.

<a id="classification"></a>
## All possible limits for the deterministic comparison

Consider arbitrary sizes \(N\to\infty\), writing \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\).
Use weak convergence of eigenvalue probabilities with algebraic multiplicities.

* For contractions \(C_N\) with \(\operatorname{tr}_N C_N^l\to\int w^l\,d\omega(w)\) for every \(l\ge1\) and a circle probability \(\omega\), the possible limiting probabilities over such sequences are exactly
  \[
                          \{\theta:\mathcal P\theta=\omega\}.           \tag{3}
  \]
  Every one is realizable with \(\operatorname{rank}(I-C_N^*C_N)\le1\) and convergence of all joint star moments in \(C_N,C_N^*\) to the unitary model of law \(\omega\).
* For dissipative \(D_N=H_N+\mathrm i K_N\), where \(H_N=H_N^*\), \(K_N\succeq0\), suppose the spectral probabilities of \(H_N\) converge to a real probability \(\mu\) and the spectral probabilities of \(K_N\) converge to \(\delta_0\).
  The eigenvalue probabilities of \(D_N\) are tight and the possible limits over such sequences are exactly
  \[
                          \{\eta:\mathcal H\eta=\mu\}.                \tag{4}
  \]
  Here \(\eta\) ranges over probabilities on the closed upper half-plane.
  If one adds \(\limsup_N\operatorname{tr}_N K_N\le B\), \(0\le B<\infty\), the only extra condition on (4) is
  \[
                         \int\operatorname{Im} z\,d\eta(z)\le B.      \tag{5}
  \]
  Each permitted limit is realizable with \(\operatorname{rank} K_N\le1\).
  In particular the possible limits reduce to \(\mu\) if \(B=0\), and for any \(B>0\) they reduce to \(\mu\) precisely when \(c(\mu)=0\).
  All these realizing sequences have the limiting singular probabilities of the real model at each fixed shift.
  If \(\mu\) has finite positive logarithmic moment, they may also be chosen with uniformly integrable positive singular logarithms.

For (3) necessity follows by compactness, the trace identity for powers and [sweeping](#sweeping).
For (4) take the matrix Cayley transform, which satisfies
\[
  \|(D_N+\mathrm i I)^{-1}\|\le1,\quad
  \kappa(D_N)=I-2\mathrm i(D_N+\mathrm i I)^{-1},\quad
  I-\kappa(D_N)^*\kappa(D_N)
         =4(D_N+\mathrm i I)^{-*}K_N(D_N+\mathrm i I)^{-1}.            \tag{6}
\]
The inverse bound follows by taking the imaginary part of the quadratic form, and the last identity by multiplication.
The difference of \(\kappa(D_N)\) and \(\kappa(H_N)\) is a product of the two resolvents with \(K_N\) between them and a scalar of modulus two.
At a fixed \(t>0\) split \(K_N\) at \(t\), giving one term of norm at most \(2t\) and one of rank \(o(N)\).
Since the entire difference has norm at most two, the latter term has norm at most \(2+2t\).
Consequently the normalized trace norm tends to zero by sending \(t\) to zero.
Both transforms are contractions.
Telescoping each power gives agreement of the limiting holomorphic moments with \(\omega=\kappa_*\mu\).
By (3) any limit on the closed disk has sweep \(\omega\), hence no atom at \(1\).
The inverse change of variables proves tightness and necessity in (4), since every subsequence admits a further weakly convergent subsequence in the half-plane.
Lower semicontinuity of the integral of the nonnegative imaginary part and the trace identity give (5).

<a id="realization"></a>
## Realizing the limits with at most one defect dimension

Given \(z_j=x_j+\mathrm i y_j\), \(1\le j\le N\), \(y_j\ge0\), use the triangular form in [Arlinskiĭ and Tsekanovskiĭ, Theorem 2.7, p. 10](../audits/literature/AT06/readme.md#yin-triangular), with \(\beta_j=\sqrt{2y_j}\).
Take
\[
              D_{jj}=z_j,\qquad D_{jk}=2\mathrm i\sqrt{y_j y_k}
              \ (j<k),\qquad D_{jk}=0\ (j>k).
\]
Its spectrum is the prescribed list, and its imaginary part is \(vv^*\), \(v_j=\sqrt{y_j}\).
This direct construction permits repetitions and real points.
Its Cayley transform \(C\) is a contraction by (6), has the prescribed image spectrum, and has at most one singular value different from one.
A unitary \(U\) can be chosen with \(\operatorname{rank}(C-U)\le1\) by using the same two singular bases.
In any fixed star word replacement of \(C\) by \(U\) changes the normalized trace by at most twice the word length divided by \(N\), by telescoping.
For (3) approximate \(\theta\) by lists of \(N\) equal masses in the open disk and use their inverse Cayley images in the construction.
Such approximations follow by partitioning into finitely many cells of diameter tending to zero, choosing interior representatives within the mesh of each occupied cell, and rounding mass counts with total variation error bounded by the number of cells divided by \(N\), taking the meshes to zero sufficiently slowly.
The traces of positive powers have the required limits by (3), the negative powers of \(U\) follow by conjugation, and each unitary word reduces to an integer power.
This proves the star moment assertion, hence also weak convergence of shifted singular laws by boundedness.

For (4) use lists of \(N\) equal masses approximating \(\eta\) directly in the closed upper half-plane.
To specify the integrals as well, first replace mass outside an increasing disk by mass at zero, then round on a finite mesh there.
For each fixed disk and mesh the rounding errors in mass, in the imaginary part and in \(\log|z+\mathrm i|\) tend to zero.
Increasing the radii sufficiently slowly and refining the mesh sufficiently slowly gives convergence of both integrals whenever finite, and we can require all radii at most \(N\).
The imaginary trace is the empirical average of \(y_j\), giving the asserted budget when imposed.
The rank bound gives weak convergence of \(K_N\) to zero in spectral distribution.
Holomorphic moments of \(C_N=\kappa(D_N)\) tend to those of \(\kappa_*\mu\) by (4).
Since \(C_N\) and \(\kappa(H_N)\) differ by rank at most one, the unitary \(\kappa(H_N)\) has the same limiting moments, giving weak convergence on the circle by Fourier uniqueness.
Pulling back proves the required limit of \(H_N\).
The shifted singular convergence follows by rank interlacing with \(H_N\).
When \(c(\mu)>0\) a mass \(0<a\le\min(c(\mu),B)\) of the standard Cauchy law can be replaced by \(a\delta_{\mathrm i}\) if \(B>0\).
This gives a different law satisfying (4)–(5).

For the last logarithmic assertion observe that
\[
                    \int\log|z+\mathrm i|\,d\eta(z)
                      =\int\log|x+\mathrm i|\,d\mu(x).                \tag{7}
\]
Indeed in disk variables the integrand is \(\log 2-\log|1-w|\).
For \(0<r<1\) replace \(w\) there by \(rw\).
The resulting harmonic function has identical integrals by its series and sweeping.
The integrands are nonnegative and for \(r\ge1/2\) bounded above by \(\log 2-\log|1-w|+(\log 2)/2\), using \(|1-rw|^2\ge r|1-w|^2\).
Fatou first on the disk and dominated convergence on the circle give finiteness on the disk when the right side is finite.
Dominated convergence on the disk now gives (7) in that case, and the same reasoning starting on the disk shows that either both are finite or both are infinite.
By (6) the singular values of \(D_N+\mathrm i I\) are at least one.
Their mean logarithm is the empirical integral on the left of (7), by the determinant.
The weak singular convergence and this convergence of means give uniform integrability of the singular logarithms by truncation, which passes to \(\log^+s_j(D_N)\) by the unit shift.

<a id="arrays"></a>
## Application on one probability-one event

Use the [simultaneous selfadjoint limits](Yin_C_F0477_v1.md#arrays).
In case 1 they give weak convergence for the real and imaginary parts of each \(A_n^l\) to their free spectral laws.
The path bound makes all these parts bounded in norm for fixed \(l\), so their first moments converge.
Dividing \(A_n\) by \(\max(1,\|A_n\|)\) preserves these trace limits and moves eigenvalues by \(o(1)\) uniformly.
Apply (3) and (2) to get (1).

In case 2 put \(\epsilon_n=\max(0,-\lambda_{\min}(\operatorname{Im} A_n))\).
The matrices \(D_n=A_n+\mathrm i\epsilon_n I\) have real parts with spectral limit \(\mu\), and their positive imaginary parts have spectral limit \(\delta_0\) since the free imaginary part vanishes and \(\epsilon_n\to0\).
Use (4) and uniqueness on the line, then undo the translation, which moves all eigenvalues by \(\epsilon_n\).
This gives (1) without any assumption about positive logarithmic tails.
The same proof in case 2 works for any \(c(\mu)\) if additionally \(\operatorname{tr}_N\operatorname{Im}A_n\to0\), by (5).
For a normal free evaluation use spectral calculus in the [Brown identity](Yin_C_F0394_v1.md#proof) to identify its logarithmic potential.
The [bounded centered kernels](Yin_C_F0510_v1.md#centering) give the centered limits, the ordinary ones for the bounded spectra in case 1, and domination for taking all centered norm moments.
Bounded tests give the weak mean conclusion.

<a id="expressions"></a>
## Testing the finite inequalities

The exact universal assumptions
\[
           \|F(X)\|\le1\qquad\text{or}\qquad
                   \operatorname{Im}F(X)\succeq0
\]
on all finite Hermitian tuples \(X\) are each equivalent to the corresponding assumption up to the [action cost](Yin_C_F0615_v1.md#statement) \(d(F)\) in site size.
Indeed any violation has a witness \(v\) with \(\|F(X)v\|>\|v\|\) or with \(\operatorname{Im}\langle v,F(X)v\rangle<0\), using the inner product linear in the second variable.
The [compression preserving an action](Yin_C_F0615_v1.md#argument) keeps \(v\) and its image, hence this violation.
At fixed size the conditions are real polynomial tests with quantifiers using the Moore–Penrose equations.
These tests concern only the finite inequalities, leaving the free hypotheses to be checked separately.

For instance write \(P=I-L^\dagger L\) for any square expression with injective free evaluation, and take \(H\) formally selfadjoint.
Then
\[
               H+\mathrm i X P X^*,\qquad
               (H-\mathrm i I)(H+\mathrm i I)^\dagger (I-P)
\]
satisfy the dissipativity and contraction conditions respectively, with compatible square dimensions and arbitrary nested \(X\).
The free evaluations are \(H(s)\) and its Cayley transform, so the same real boundary test applies to both.
For \(H=W_1^\dagger\) the free law avoids \((-1/2,1/2)\) and has infinite first absolute moment by the positive semicircular density at zero.
Taking \(L=W_2\) with strictly imaginary off-diagonal signs and zero diagonal makes \(P\ne0\) at every odd size because a real skew-symmetric matrix of odd order is singular.
The proof of (1) requires no estimate for the amplification by \(X\) on this kernel.

## Current assessment

[Selected decision](#decision-sweeping-reviewed)

## Assessment history

### Decision sweeping-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:57 |
| status | open |
| reason | Poisson sweeping gives simultaneous limits without logarithmic estimates in two classes and permits a deterministic classification with an exact trace constraint. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Boundary tests](#statement) | Two pathwise conclusions for the original arrays and the precise deterministic scope of sharpness. |
| argument | [Sweeping](#sweeping) | Analytic moments, uniqueness and the Cauchy change of variables. |
| argument | [Classification](#classification) | All possible limits including a trace constraint and tightness. |
| argument | [Realization](#realization) | Realization with a single defect direction and positive logarithmic control. |
| argument | [Arrays](#arrays) | Simultaneous application and modes of convergence. |
| argument | [Finite test](#expressions) | Compression for the inequalities and singular examples. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations and the full sequence. |
| dependency | [nested expression](Yin_C_F0799_v1.md#statement) | Nested expression and input conventions. |
| support | [Poisson kernel, ABR01, (1.15)–(1.16) and Theorem 1.17, pp. 12–13](../audits/literature/ABR01/readme.md#yin) | Attribution for the Poisson formula on the disk, verified here by a series. |
| support | [Arlinskiĭ and Tsekanovskiĭ, Theorem 2.7, p. 10](../audits/literature/AT06/readme.md#yin-triangular) | Attribution for the displayed triangular matrix, checked directly. |
| dependency | [simultaneous selfadjoint limits](Yin_C_F0477_v1.md#arrays) | The simultaneous selfadjoint limits and positive logarithmic finiteness. |
| dependency | [Brown identity](Yin_C_F0394_v1.md#proof) | Identification of the normal target. |
| dependency | [bounded centered kernels](Yin_C_F0510_v1.md#centering) | Centered kernels on each disk. |
| dependency | [action cost](Yin_C_F0615_v1.md#statement) | Size for testing one action. |
| dependency | [compression preserving an action](Yin_C_F0615_v1.md#argument) | Preservation of an input vector and its image. |

### Decision sweeping-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:02 |
| status | proved |
| reason | The independent review verifies the two simultaneous original sample implications, sweeping on both boundaries and the sharp deterministic range with trace constraint, including the direct triangular realizations and logarithmic claim. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Boundary tests](#statement) | Two pathwise conclusions for the original arrays and the precise deterministic scope of sharpness. |
| argument | [Sweeping](#sweeping) | Analytic moments, uniqueness and the Cauchy change of variables. |
| argument | [Classification](#classification) | All possible limits including a trace constraint and tightness. |
| argument | [Realization](#realization) | Realization with a single defect direction and positive logarithmic control. |
| argument | [Arrays](#arrays) | Simultaneous application and modes of convergence. |
| argument | [Finite test](#expressions) | Compression for the inequalities and singular examples. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations and the full sequence. |
| dependency | [nested expression](Yin_C_F0799_v1.md#statement) | Nested expression and input conventions. |
| support | [Poisson kernel, ABR01, (1.15)–(1.16) and Theorem 1.17, pp. 12–13](../audits/literature/ABR01/readme.md#yin) | Attribution for the Poisson formula on the disk, verified here by a series. |
| support | [Arlinskiĭ and Tsekanovskiĭ, Theorem 2.7, p. 10](../audits/literature/AT06/readme.md#yin-triangular) | Attribution for the displayed triangular matrix, checked directly. |
| dependency | [simultaneous selfadjoint limits](Yin_C_F0477_v1.md#arrays) | The simultaneous selfadjoint limits and positive logarithmic finiteness. |
| dependency | [Brown identity](Yin_C_F0394_v1.md#proof) | Identification of the normal target. |
| dependency | [bounded centered kernels](Yin_C_F0510_v1.md#centering) | Centered kernels on each disk. |
| dependency | [action cost](Yin_C_F0615_v1.md#statement) | Size for testing one action. |
| dependency | [compression preserving an action](Yin_C_F0615_v1.md#argument) | Preservation of an input vector and its image. |
| review | [Independent review](../audits/reviews/Yin_R_F0839_v1.md#finding) | Independent review of both boundary criteria, deterministic classification, realization, trace budget, sources and expression tests. |
