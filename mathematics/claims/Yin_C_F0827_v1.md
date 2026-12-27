---
author: Yin
---

# A sharp scalar interpolation test for weighted Moore–Penrose realizations

<a id="statement"></a>
## The parameter test and its limits

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider arbitrary [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) satisfying (L-off) and (D-trunc).
Use free standard semicirculars in a finite von Neumann algebra with a faithful normal tracial state, normalized matrix trace for free outputs and mass \(1/N\) per eigenvalue with algebraic multiplicity for \(N=mn\).
Use the actual Moore–Penrose convention at every finite node and the affiliated convention at the free tuple.
All almost sure statements concern each fixed expression and parameter separately under every cross-size coupling with the specified one-size laws.

The [positive weight comparison](Yin_C_F0821_v1.md#exceptional) used a power bound on the kernel dimension and convergence of an ordinary determinant.
Here [a projective comparison](#transfer) uses the rank of the part of the weighted projection leaving the left kernel and a summability test sharp for scalar interpolation.
The [sharpness example](#threshold) concerns this method alone.
In particular let \(a_n\) be the number of eigenvalues strictly between zero and one of the selected projection compressed to the left kernel, counted with multiplicity.
Under (2) below, there is a deterministic \(\mathcal E\subset(0,\infty)\) of Hausdorff dimension zero such that for each fixed weight outside \(\mathcal E\) the almost sure Brown limit under any given coupling is equivalent to the two-level limit (4) of a common envelope under that coupling.
The [reference criteria](#reference) and the [weighted block example](#realization) give cases where (4) holds, including a model without ordinary log control.
These conclusions do not decide convergence at a specified exceptional weight.
A development agent for Yin obtained these estimates on 27 December 2026 UTC.

<a id="argument"></a>
<a id="rows"></a>
## Effective degree for arbitrary row projections

Take compatible fixed expressions \(D,C,Q,B\), with \(D,Q\) square of orders \(m,q\), and \(Q(s)\) injective.
This includes the affine realizations and permits [nested rectangular inverses](Yin_C_F0799_v1.md#statement) inside the four blocks.
Let \(E\) be a fixed orthogonal channel projection on the output of \(Q\), amplified at each size, and take
\[
 S_t=I-E+t^{-1/2}E,\qquad
 F_t=D-C(S_tQ)^\dagger S_t B,\qquad t>0 .
\]
The free output is \(F=D(s)-C(s)Q(s)^{-1}B(s)\), independent of \(t\), with Brown probability \(\mu\).
At a finite sample put \(L=\ker Q^*\).
The parameter degree needed below is at most
\[
                 a=\operatorname{rank}(\pi_{L^\perp}E|_L).
\]
In particular \(a\le\dim L=o(n)\) almost surely by [rank convergence](Yin_C_F0477_v1.md#arrays).

Choose an orthonormal basis \(V\) of \(L\) diagonalizing \(V^*EV\).
For right side \(b\), the least squares solution \(y=(S_t Q)^\dagger S_t b\) is orthogonal to \(\ker Q\), and \(S_t^*S_t(b-Qy)\in L\).
With \(M_t=(S_t^*S_t)^{-1}=I+(t-1)E\), applying \(V^*\) determines the residual uniquely as \(M_t V(V^*M_tV)^{-1}V^*b\).
Apply \(Q^\dagger\) to \(Qy\) and use \(Q^\dagger V=0\).
An eigenvector of the compression at zero is annihilated by \(E\), and one at one is fixed by \(E\).
Both give zero in \(Q^\dagger EV\).
Keep the columns \(U\) corresponding to the remaining eigenvalues and set \(\Lambda=U^*EU\).
There are precisely \(a\) such columns since \(V^*E\pi_{L^\perp}EV=V^*EV-(V^*EV)^2\).
Consequently
\[
 F_t=F_1+(t-1)C Q^\dagger EU\big(I+(t-1)\Lambda\big)^{-1}U^* B .
\]
Use any fixed measurable basis rule, for instance projections of coordinate vectors and successive orthogonalization on each ordered eigenspace.
The polynomial
\[
 p_n(z,t)=
 \det\begin{pmatrix}
 zI-F_1 &(t-1)C Q^\dagger EU\\
 U^*B &I+(t-1)\Lambda
 \end{pmatrix}
 =\det(I+(t-1)\Lambda)\det(zI-F_t)                                  \tag{1}
\]
has degree at most \(a\) in \(t\) by its last \(a\) columns.
The factor on the right is strictly positive for \(t>0\) and independent of \(z\).
Empty determinants are one.

<a id="transfer"></a>
## A scalar comparison without any absolute volume normalization

The following argument works for any measurable random polynomial \(p_n(z,t)\) of \(t\)-degree at most a measurable \(a_n\), whose value for \(t>0\) is a nonzero scalar times a monic polynomial of degree \(N\) in \(z\).
The scalar may depend on the sample and \(t\).
Denote the root probability by \(\nu_{n,t}\), and assume
\[
 \sum_n \mathbb E\big[\mathbf1_{\{a_n>0\}}\exp(-c n/a_n)\big]<\infty
                                \qquad(c>0).                          \tag{2}
\]
Use zero for the summand at \(a_n=0\).
A deterministic bound \(a_n\le d_n\) outside summable failure probabilities suffices when \(\sum_{n:d_n>0}\exp(-c n/d_n)<\infty\) for each \(c>0\).
This permits \(d_n=o(n/\log n)\), and also larger degrees on sufficiently sparse subsequences.

Set \(H_n(z)=\max_{0\le u\le1}|p_n(z,u)|\), using arbitrary finite log values on its finite zero set.
There is a deterministic \(\mathcal E\subset(0,\infty)\) of Hausdorff dimension zero depending only on the one-size laws such that for each fixed \(t\notin\mathcal E\), almost surely
\[
             \frac{\log|p_n(z,t)|-\log H_n(z)}N\longrightarrow0
                       \quad\text{in local planar area measure}.      \tag{3}
\]
In particular for any target probability \(\mu\) with finite positive log moment, weak convergence to \(\mu\) at such a \(t\) is equivalent on these paths to
\[
 \frac{\log H_n(z)-\log H_n(w)}N
     \longrightarrow U_\mu(z)-U_\mu(w)
      \quad\text{in product area measure on every disk squared},       \tag{4}
\]
where \(U_\mu(z)=\int\log|z-y|\,d\mu(y)\).
Indeed the leading coefficients in (1) or its generalization disappear from the difference.
Apply the [centered kernel and Laplacian argument](Yin_C_F0510_v1.md#centering) to the probability potentials.
It gives both directions, including tightness from the full limiting mass.
Thus either the parameters giving almost sure convergence under every coupling form a set of Hausdorff dimension zero, or their complement does.
In particular a set of good parameters of positive Hausdorff dimension suffices for the second alternative.
This reasoning never requires simultaneous convergence for all parameters outside \(\mathcal E\).

### Proof of (3)

For any integer \(M\ge1\) use \(H_{n,M}\) with the interval \([0,M]\) instead.
For a nonzero polynomial in \(t\) of degree \(b\le a_n\) write \(\alpha_1,\ldots,\alpha_b\) for the complex roots counted with multiplicity.
At each regular level and \(0\le t\le M\),
\[
 \log\frac{H_{n,M}(z)}{|p_n(z,t)|}
 \le\sum_{j=1}^b\log\frac{M+|\alpha_j|}{|t-\alpha_j|}
 \le\sum_{j=1}^b\log\!\left(1+\frac{2M}{|t-\alpha_j|}\right).          \tag{5}
\]
The average over \(0\le t\le1\) of each last term is bounded by a constant depending only on \(M\).
Indeed \(|t-\alpha|\ge|t-\operatorname{Re}\alpha|\), and integration within distance one costs at most \(2\int_0^1\log(1+2M/x)\,dx\), with a bounded integrand elsewhere.
Hence \(0\le\log H_{n,M}-\log H_n\le C_M a_n\).
Condition (2) implies \(a_n/n\rightarrow0\) almost surely by summability at each fixed positive tolerance.

Fix \(\epsilon>0\), a disk \(D\) and \(0<\alpha<1\).
If the left side in (5) exceeds \(\epsilon n\), we have \(b\ge1\).
Exponentiating \(\alpha/b\) times (5) and using the arithmetic-geometric mean inequality bounds the indicator by
\[
 C_{M,\alpha}\mathbf1_{\{a_n>0\}}e^{-\alpha\epsilon n/a_n}
      \left(1+\frac1b\sum_{j=1}^b |t-\alpha_j|^{-\alpha}\right)
\]
on \(b>0\), with zero used otherwise.
Push the average of these point masses onto the real axis by taking real parts, integrate against area in \(z\in D\) and the sample law with the displayed exponential weight, then sum over \(n\).
The resulting positive measure \(\rho\) on the real line is finite by (2).
The ordered root multisets can be taken measurably by degree strata and continuity of roots as multisets at fixed degree with nonzero leading coefficient.
We can ignore the finitely many levels where a polynomial is identically zero in the parameter.
Thus the sum of expected bad areas is finite wherever
\[
                        \int |t-x|^{-\alpha}\,d\rho(x)<\infty .
\]

For completeness the divergence set has Hausdorff dimension at most \(\alpha\).
Fix \(\beta>\alpha\).
If \(\rho([t-2^{-j},t+2^{-j}])\le2^{-\beta j}\) eventually, summing over the dyadic annuli gives a finite integral.
Whenever the inequality fails, one of at most four adjacent dyadic intervals of length \(2^{-j}\) meeting this ball has mass at least \(2^{-\beta j}/4\), using half-open intervals.
There are at most \(4\rho(\mathbb R)2^{\beta j}\) such intervals, whose enlargements by \(2^{-j}\) on each side cover the failing points.
Summing the powers of their lengths for each exponent larger than \(\beta\) proves the assertion by letting \(\beta\) decrease to \(\alpha\).
The set where the sum of expected bad areas diverges therefore has dimension zero, by taking \(\alpha\) arbitrarily small.
Union over positive rational \(\epsilon\), integers \(M\) and centered disks of positive integer radius.
At any fixed remaining point the sum of bad areas is almost surely finite in any coupling.
Together with the comparison of the two maxima this proves (3).

<a id="threshold"></a>
## Failure at every fixed parameter in an interval when the series diverges

For deterministic integer bounds \(0\le d_n\le n\) with \(d_n=o(n)\), suppose \(\sum_{n:d_n>0}\exp(-c n/d_n)=\infty\) for some \(c>0\).
We give a sharpness example for the scalar argument with a normal reference, bounded norms, a good envelope and convergence in probability at every fixed parameter.
These matrices need no Wigner entries and supply no counterexample under the input laws of the Task.

Use \(N=n\) and \(u=t/(1+t)\) for \(t>0\), also allowing the reference \(u=0\).
At positive \(d_n\) partition \(n\) into \(d_n\) lengths \(l\) differing by at most one.
Take the direct sum of cyclic shifts, replacing the closing entry in each by \(1-u/b_n\), where a single \(b_n\) is uniform on \([1/3,2/3]\).
For a length one block use that entry alone.
At \(d_n=0\) take just an unchanged cycle of length \(n\).
The difference from the unitary reference has rank at most \(d_n\).
Each block contributes \(z^l-(1-u/b_n)\) to the characteristic polynomial.
Clearing a factor \(1+t\) per changed block gives a polynomial of \(t\)-degree at most \(d_n\) with level-independent leading normalization.
All operator norms are at most two.

The reference probabilities converge to uniform probability on the unit circle by equal spacing and the diverging minimum length.
The same holds in probability at every fixed \(t\), since \(\Pr\{|1-u/b_n|<e^{-\epsilon\lfloor n/d_n\rfloor}\}\le C e^{-\epsilon\lfloor n/d_n\rfloor}\) on the positive sizes, by the density bound.
All ordinary local potential norm errors therefore tend to zero in every positive finite moment by bounded support and [kernel continuity](Yin_C_F0510_v1.md#centering).
Even (4) holds deterministically.
Indeed at \(t=0\) the reference gives a lower bound for \(H_n\), while each cleared factor on \([0,1]\) is bounded by \(6\max(1,|z|^l)\).
Off the unit circle the normalized reference log tends to \(\log^+|z|\) by the displayed factors, and the same upper limit holds for \(n^{-1}\log H_n\).

For every fixed \(t\in[1/2,2]\) we have \(u\in[1/3,2/3]\).
The probability of \(|1-u/b_n|\le e^{-c n/d_n}\) is at least a constant times \(e^{-c n/d_n}\), including the two endpoints, by taking \(|b_n-u|\le e^{-c n/d_n}/3\).
Under independence across sizes these events occur infinitely often almost surely.
All roots then lie in \(|z|\le e^{-c/2}\) since \(l\le2n/d_n\).
Thus the exceptional parameters for almost sure convergence include this entire interval even though no fixed parameter fails in probability.

The same example gives sharpness for prescribed one-size laws of random integer degrees \(0\le d_n\le n\) with \(d_n=o(n)\) almost surely under independence across sizes.
Use \(b_n\) independent of \(d_n\) and take independent pairs across sizes.
Conditionally the preceding bounds apply with that realized degree.
The probability limit follows by bounded convergence.
If (2) fails for \(a_n=d_n\), integrating the last lower bound gives a divergent series of probabilities at every fixed \(t\) in the same interval.

<a id="reference"></a>
## Sufficient references

Write \(s_i^\downarrow\) for decreasing singular values, \(J_a(T)=\sum_{i=1}^a\log^+s_i^\downarrow(T)\), padding by zeros with \(\log^+0=0\).
For a reference \(A_n\) of order \(N\) consider the following two properties on almost every path.
Its eigenvalue probabilities tend weakly to \(\mu\), and for all \(h=o(n)\)
\[
                 \frac{J_h((zI-A_n)^{-1})}{N}\longrightarrow0
                      \quad\text{in local area measure}.              \tag{6}
\]
As usual inverses at the finite spectrum can be ignored.

For the general projection in (1), suppose \(F_1\) is such a reference, and \(J_a(CQ^\dagger EU)+J_a(U^*B)=o(n)\) almost surely.
Then (4) follows.
Indeed at \(0\le t\le1\) divide (1) by \(\det(zI-F_1)\) using the first diagonal block.
The remaining determinant is that of a contraction \(I+(t-1)\Lambda\) plus a matrix
\[
           -(t-1) U^*B(zI-F_1)^{-1} C Q^\dagger EU.
\]
Thus the log maximum of the ratio lies between zero by \(t=1\) and
\[
       a\log 2+J_a(U^*B)+J_a((zI-F_1)^{-1})+J_a(CQ^\dagger EU).
\]
Here \(s_i\) of the sum is at most \(1+s_i\) of the added matrix by the variational principle.
For products use \(J_a(T)=\log\max_{0\le j\le a}\|\bigwedge^j T\|\), with order zero contributing one.
This proves the assertion by (6) and [the two-level criterion](Yin_C_F0510_v1.md#centering).
If (2) also holds, almost sure convergence follows outside the deterministic set of dimension zero.
No bound on an ordinary eigenvalue log moment was used.

Two sources of references will be useful.

* If the \(A_n\) are normal, (6) follows directly.
  Indeed for a disk \(D\) the integral of each \((\log^-|z-y|)^2\) is bounded by the integral of \((\log|z|)^2\) over the unit disk, uniformly in \(y\).
  Cauchy–Schwarz bounds the disk \(L^2\) norm of the left side in (6) by \(C\sqrt{h/N}\).
  Here \(\log^-x=\max(0,-\log x)\).
  Selfadjoint nested expressions give actual weak limits by [the selfadjoint theorem](Yin_C_F0477_v1.md#arrays), even with unrestricted diagonal outliers under (D-trunc).
  Their Cayley transforms also give examples by continuous mapping and the normal spectral formula.
* Take a fixed matrix polynomial in letters with eventually bounded normalized diagonals almost surely, still under (L-off) and (D-trunc).
  By [the polynomial theorem](Yin_C_F0592_v1.md#statement) its eigenvalue probabilities converge almost surely.
  The positive singular logarithms are uniformly integrable on each such path for the shifted evaluations on bounded disks.
  Indeed [the sample estimate](Yin_C_F0393_v1.md#paths) at exponent \(1/2\) applies with diagonal zero.
  Adding the bounded diagonals increases each singular value by at most their norm.
  The [word truncation argument](Yin_C_F0393_v1.md#proof) then gives the assertion for the polynomial and bounded shifts.
  It also gives uniform integrability of the positive eigenvalue logarithms, hence ordinary potential convergence locally in every finite power by kernel continuity.
  By [weak singular convergence](Yin_C_F0477_v1.md#arrays) the normalized positive singular log sum tends to its free integral for almost every level on almost every path.
  Subtracting the ordinary potential gives convergence of the normalized negative singular log sum to its free integral in local area measure.
  The free integral is finite almost everywhere by the Brown potential identity and finite positive logarithm.
  Subtract its truncation at a fixed height \(j\), using \(\min(j,\log^- x)\) also at zero.
  Weak singular convergence treats this bounded continuous function, and the remaining free tail decreases to zero almost everywhere as \(j\) increases.
  The truncated contribution of the first \(h\) terms to (6) is at most \(jh/N\).
  This proves (6).

<a id="realization"></a>
## A weighted realization with a reference at zero

Let \(A_n,X,Y,L_0\) be fixed nested expressions, with \(A_n\) square of order \(N\) and \(L_0\) square of order \(qn\), freely injective.
Write \(\pi=\pi_{\ker L_0^*}\), \(k=\operatorname{rank}\pi=o(n)\) almost surely.
For \(t>0\) the actual output
\[
                       A_n+u X\pi Y,\qquad u=\frac{t}{1+t}             \tag{7}
\]
is obtained by adding the following denominator, input and output blocks to the realization of \(A_n\), in direct sum with any previous denominator, scaling the lower group of equations by \(t^{-1/2}\) in both denominator and input.
\[
    \begin{pmatrix}L_0&I\\0&I\end{pmatrix},\qquad
                   \binom Y0,\qquad [\,0\ \ -X\,].
\]
Indeed minimizing \(\|L_0 r+v-b\|^2+t^{-1}\|v\|^2\) first over \(r\) leaves \(\|\pi(v-b)\|^2+t^{-1}\|v\|^2\).
The unique minimizing \(v\) is \(u\pi b\), independently of the minimum-norm choice for \(r\).
Consequently this is a single affine realization when \(A_n\) has such a realization and \(L_0,X,Y\) are affine.
The free enlarged denominator is injective in this case provided the old one is.
In either case the free output is unchanged since \(\pi\) vanishes there.

Suppose \(A_n\) is a reference as above and \(J_k(X\pi Y)=o(n)\).
Then (4) holds for the characteristic polynomial in parameter \(u\), using \(u=0\) for the lower bound and \(k\log 2+J_k((zI-A_n)^{-1})+J_k(X\pi Y)\) for the upper log ratio as above.
The parameter degree is at most \(\operatorname{rank}(X\pi Y)\) by multilinearity in bases for that perturbation.
Thus (2) at this rank suffices for almost sure weak Brown convergence outside a deterministic set of weights \(t\) of Hausdorff dimension zero.
The inverse map \(u\mapsto u/(1-u)\) is Lipschitz on each compact subinterval of \((0,1)\), preserving the zero dimension by transferring covers.
At each such fixed weight the centered potentials converge almost surely in all finite local \(L^v\), \(v\ge1\), by kernel continuity.
The mean probabilities converge weakly and the centered norm errors on each disk tend to zero in every positive finite moment by bounded convergence.
For all fixed weights including any exceptions the [nested theorem](Yin_C_F0799_v1.md#statement) gives the probability limit and these mean and centered moment assertions.

### Realizing prescribed kernel sizes within the qualitative model

For any deterministic \(0\le k_n\le n\) with \(k_n=o(n)\) use \(L_0=3-W_1\).
The free inverse is bounded.
On the first \(k_n\) sites take the diagonal of \(W_1\) equal to three and on the remaining sites take independent uniform real diagonals in \([-1/n,1/n]\).
Off these first sites use normalized fair real signs on the strict upper edges.
On the edges touching the first sites use independent zero entries except for a probability \(p_n=n^{-5}\) of a fair sign times \((np_n)^{-1/2}\).
All strict upper entries are centered of second absolute moment \(1/n\).
The exceptional edges contribute \(O(k_n/n)\) to (L-off), and (D-trunc) follows immediately.
The probability that some exceptional edge is nonzero is at most \(n^2p_n\), a summable bound.
On the remaining sites \(3-W_1\) is invertible almost surely since the determinant has a nonzero product term in the independent continuous diagonals.
Thus \(k=k_n\) eventually under every coupling.
For example \(A_n=W_1W_2\), \(X=W_2\), \(Y=I\) with a second qualitative letter of bounded normalized diagonal give an affine instance of (7).
Use \(Q=I,\ B=W_2,\ C=-W_1,\ D=0\) in the reference.
The polynomial estimates give the needed logarithmic bounds, and one may use any \(k_n\) obeying the series condition.

For an example without an ordinary volume bound use \(A_n=W_2\), \(X=I,\ Y=\mathrm i I\), and put \(e^{n^2}\) on the first diagonal of \(W_2\), zero elsewhere on its diagonal, with normalized fair real signs off the diagonal.
This still satisfies the two qualitative conditions.
The reference has a positive eigenvalue log average at least \(n\) by the first coordinate vector.
Its normality gives (6) independently of this divergence.

## Current assessment

[Selected decision](#decision-projection-weights-reviewed)

## Assessment history

### Decision projection-weights-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:13 |
| status | open |
| reason | The sharp scalar comparison and its application to weighted kernel projections await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Parameter theorem](#statement) | Effective degree and a common test for every fixed parameter outside a deterministic set of dimension zero. |
| argument | [Degree](#argument) | Compression of the channel projection to the actual left kernel. |
| argument | [Scalar comparison](#transfer) | A two-level difference, a potential estimate and a dyadic Hausdorff cover under (2). |
| argument | [Sharpness](#threshold) | Bounded matrix families for which omitting (2) loses an interval of parameters, outside the Wigner model. |
| argument | [References](#reference) | Resolvent tails for normal and polynomial samples. |
| support | [Weighted block](#realization) | Fixed expressions, an affine construction and prescribed kernel sizes. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularization on singular evaluations. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Arrays and normalization. |
| support | [positive weight comparison](Yin_C_F0821_v1.md#exceptional) | Earlier weight comparison for a specific model. |
| dependency | [nested theorem](Yin_C_F0799_v1.md#statement) | Qualitative nested limit in probability and potential moments after centering. |
| dependency | [weak singular convergence](Yin_C_F0477_v1.md#arrays) | Kernels, rectangular expressions and selfadjoint limits. |
| dependency | [the two-level criterion](Yin_C_F0510_v1.md#centering) | Two-level equivalence and local continuity for probability potentials. |
| dependency | [the polynomial theorem](Yin_C_F0592_v1.md#statement) | Almost sure polynomial weak limit. |
| dependency | [the sample estimate](Yin_C_F0393_v1.md#paths) | Sample moment control for zero-diagonal inputs. |
| dependency | [word truncation argument](Yin_C_F0393_v1.md#proof) | Passing from site matrices to arbitrary fixed words and their sums. |

### Decision projection-weights-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:18 |
| status | proved |
| reason | The independent review verifies the compression formula, the exceptional set cover and sharpness for general scalar polynomials. I made the strict upper convention explicit in the prescribed-kernel example as read in the review. The examples of exceptional behavior concern abstract matrix families. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Parameter theorem](#statement) | Effective degree and a common test for every fixed parameter outside a deterministic set of dimension zero. |
| argument | [Degree](#argument) | Compression of the channel projection to the actual left kernel. |
| argument | [Scalar comparison](#transfer) | A two-level difference, a potential estimate and a dyadic Hausdorff cover under (2). |
| argument | [Sharpness](#threshold) | Bounded matrix families for which omitting (2) loses an interval of parameters, outside the Wigner model. |
| argument | [References](#reference) | Resolvent tails for normal and polynomial samples. |
| support | [Weighted block](#realization) | Fixed expressions, an affine construction and prescribed kernel sizes. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularization on singular evaluations. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Arrays and normalization. |
| support | [positive weight comparison](Yin_C_F0821_v1.md#exceptional) | Earlier weight comparison for a specific model. |
| dependency | [nested theorem](Yin_C_F0799_v1.md#statement) | Qualitative nested limit in probability and potential moments after centering. |
| dependency | [weak singular convergence](Yin_C_F0477_v1.md#arrays) | Kernels, rectangular expressions and selfadjoint limits. |
| dependency | [the two-level criterion](Yin_C_F0510_v1.md#centering) | Two-level equivalence and local continuity for probability potentials. |
| dependency | [the polynomial theorem](Yin_C_F0592_v1.md#statement) | Almost sure polynomial weak limit. |
| dependency | [the sample estimate](Yin_C_F0393_v1.md#paths) | Sample moment control for zero-diagonal inputs. |
| dependency | [word truncation argument](Yin_C_F0393_v1.md#proof) | Passing from site matrices to arbitrary fixed words and their sums. |
| review | [Independent review](../audits/reviews/Yin_R_F0831_v1.md#finding) | Independent review of effective projection degree, the two-level parameter theorem and its sharpness. |
