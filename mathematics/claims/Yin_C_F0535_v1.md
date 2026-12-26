---
author: Yin
---

# Failure of the planar Lindeberg converse for scalar polynomials of every degree at least three

<a id="statement"></a>
## A variance profile that reproduces a polynomial law

In the [triangular-array model](../tasks/Yin_T_F0013_v2.md#input-model) require all strict uppers to be independent and centered with second absolute moment \(1/n\) in normalized units.
Require independent centered real diagonals of raw second moments at most one.
The colors are independent within each size.
For [F0012, Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), weak Brown convergence and convergence of the ordinary planar potentials, even simultaneously and almost surely under **every** coupling, need not force (L-off) on any active color.
This already occurs for the scalar selfadjoint cubic
\[
             P(x,y)=y-\frac{x^2y+yx^2}{8}.
\]
For every fixed \(\eta>0\) the two (L-off) tail averages tend respectively to \(1\) and \(13/32\).
Both colors affect the target law.
The example can also have zero diagonals.

More generally, let \(g_1,\ldots,g_d\) be complex polynomials in two commuting variables such that
\[
 g_j(0,0)=1,\qquad
 g_j(v,u)=\overline{g_j(u,v)},\qquad |g_j(u,v)|\le 1
                      \quad(u,v\in[-2-\gamma,2+\gamma])
\]
for some \(\gamma>0\).
For \(g_j(u,v)=\sum_{a,b}c^{(j)}_{ab}u^av^b\) use the selfadjoint polynomial
\[
                Z_j(x,y_j)=\sum_{a,b}c^{(j)}_{ab}x^a y_j x^b .
\]
Fix a countable list of scalar or fixed-size matrix polynomials \(H\) in the \(d\) letters and put \(P_H=H(Z_1,\ldots,Z_d)\).
There is one sequence of laws for \(X_n,Y_{1,n},\ldots,Y_{d,n}\) as above for which, almost surely in every coupling, all the following limits hold on a common event for the list.
The empirical eigenvalue probabilities of \(P_H(X_n,Y_n)\) converge weakly through all sizes to the Brown probabilities of \(P_H(s_0,s_1,\ldots,s_d)\) at a free standard semicircular family.
Their ordinary potentials, normalized by the entire matrix size, converge in every finite local \(L^q\), \(1\le q<\infty\), also in every finite positive moment of the disk norm errors.
In fact the empirical spectra are eventually contained in a deterministic disk depending on \(H\) almost surely.
The normalized off-diagonal tail averages at every fixed positive threshold tend to
\[
  1\quad\text{for }X_n,\qquad
  1-\iint |g_j(u,v)|^2\,d\sigma(u)d\sigma(v)\quad\text{for }Y_{j,n},       \tag{1}
\]
where \(\sigma\) is the standard semicircle law.
Every nonconstant \(g_j\) gives a strictly positive loss.
In the assertion on every coupling the probability-one event may depend on the coupling.

The class includes, for instance, the two-sided factor \((1-x^2/4)y(1-x^2/4)\), whose second loss is \(39/64\).
Taking two copies of the cubic with common \(x\) and distinct \(y_1,y_2\), and adding the second multiplied by \(i\), gives a nonnormal example with three failing active colors.
For every \(k\ge3\), take
\[
 f_k(u)=1-c u^2(1+u/4)^{k-3},\qquad
 g(u,v)=\tfrac12(f_k(u)+f_k(v))
\]
with \(c>0\) small enough that \(0\le f_k\le1\) on \([-5/2,5/2]\).
Then \(Z\) has degree \(k\).
This disproves universal necessity beyond the [positive-factor converses](Yin_C_F0397_v2.md#statement).
It leaves the converse for other individual polynomials open.

<a id="argument"></a>
<a id="spectrum"></a>
## Conditioning on the spectrum of one ordinary GUE matrix

Take independent normalized GUE inputs \(G_0,G_1,\ldots,G_d\) at each size, independently across sizes for this construction.
The law on Hermitian matrices is proportional to \(\exp(-n\operatorname{Tr}G^2/2)\).
The off-diagonal complex Gaussian has independent real and imaginary parts of variance \(1/(2n)\), and each diagonal entry is real Gaussian of variance \(1/n\).
Unitary conjugation preserves this law by the density and the Euclidean structure of Hermitian matrices.

We give the small norm margin used below.
The tridiagonalization is the GUE case of [DE02, arXiv:math-ph/0206043v1, Table 1 and Corollary 2.3](https://arxiv.org/pdf/math-ph/0206043v1), with the matrix divided by \(\sqrt n\).
Conjugate the last \(n-1\) coordinates by a unitary depending on the first column below the diagonal to make that part a nonnegative multiple of the first remaining coordinate vector.
The remaining principal block is independent of the first column and remains Gaussian of the same variance scale after this conjugation, by invariance.
Repeating inside the successive remaining corners gives a tridiagonal matrix with diagonal variances \(1/n\) and each squared subdiagonal distributed as \(n^{-1}\sum_{a=1}^{n-j} E_a\) at position \(j\), with independent mean-one exponentials in that sum.
For any \(\epsilon>0\) the probability that a given subdiagonal exceeds \(1+\epsilon\) is at most \(\exp(-c_\epsilon n)\), by the exponential moment \((1-t)^{-1}\) and a sufficiently small fixed \(t>0\).
A union bound including the diagonal Gaussian tails and the absolute row sums now gives \(\limsup_n\|G_j\|\le2\) almost surely.

Write \(\lambda^{(n)}=(\lambda_1,\ldots,\lambda_n)\) for the ordered eigenvalues of \(G_0\).
Their empirical laws converge almost surely to \(\sigma\) by the [fixed-law theorem](Yin_C_F0186_v47.md#statement) for the identity polynomial.
Conditional on \(G_0\), simultaneous conjugation by a diagonalizing unitary transforms the tuple of \(Z_j(G_0,G_j)\) in law into
\[
                 \left((g_j(\lambda_a,\lambda_b)G_{j,ab})_{a,b=1}^n
                                                     \right)_{j=1}^d . \tag{2}
\]
Here the GUE inputs on the right may be fresh independent copies.
A measurable diagonalization exists, for instance by choosing orthonormal bases in the ordered eigenspaces using the projections of coordinate vectors.
The same conjugation, tensored with the auxiliary identity, works for every \(H\).

Apply the [fixed-law polynomial Brown theorem](Yin_C_F0394_v3.md#statement) to each composite \(P_H\), using its [unit triangular realization](Yin_C_F0394_v1.md#planar).
It gives almost-sure weak and ordinary potential convergence through all sizes, with every finite disk norm.
In this auxiliary product law, substitute (2) inside every \(H\).
The resulting random sequences have these same almost-sure properties by equality in law on the whole sequence.
The norm bound just proved and the fixed polynomials bound each output eventually by a deterministic constant, also in (2) by writing it as \(H(Z_j(\operatorname{diag}\lambda,G_j))\).

By Fubini there is a deterministic sequence of lists \(\lambda^{(n)}\) with the asserted semicircle limit, eventually contained in \([-2-\gamma,2+\gamma]\), such that all these conclusions for (2) hold almost surely in the product of the other GUE laws.
Use a single such sequence and set all entries of the finitely many outlying lists to zero if necessary.
These lists are deterministic parameters of the entry laws.
They supply no common randomness to different positions or colors.

<a id="entries"></a>
## Restoring the specified variance at every single position

For each \(n\ge2\) let \(\rho_n=n^{-5}\).
On each upper position of each color use an independent real raw variable \(J\), independent also of all GUE data, with probabilities \(\rho_n/2\) each at \(\pm\rho_n^{-1/2}\) and remaining probability at zero.
It is centered and has second moment one.
Take \(X_n\) with zero diagonal and these raw uppers divided by \(\sqrt n\).
For each \(Y_{j,n}\) use (2) on the diagonal and, writing \(a_{uv}=g_j(\lambda_u,\lambda_v)\), take on \(u<v\)
\[
      (Y_{j,n})_{uv}
       =a_{uv} G_{j,uv}+\sqrt{1-|a_{uv}|^2}\,J_{j,uv}/\sqrt n .
\]
Reflect by the conjugate, with an arbitrary harmless choice at \(n=1\).
Every required independence and second-moment identity holds because the lists are fixed and the two terms use independent centered variables.
The probability of any nonzero \(J\) at a size is \(O_d(n^{-3})\).
Almost surely eventually \(X_n=0\) and \(Z_j(X_n,Y_{j,n})=Y_{j,n}\) equals (2) for every \(j\).

For raw entries \(aZ+\sqrt{1-|a|^2}J\), with \(Z\) a unit-variance standard complex Gaussian, the second moment restricted to modulus at most \(\eta\sqrt n\) is \(|a|^2+o(1)\) uniformly over \(|a|\le1\).
On \(J=0\) this follows by the integrable Gaussian square tail and \(1-\rho_n\to1\), and the other event contributes at most \(\eta^2 n\rho_n\).
Subtract from one and average over upper positions.
The symmetric function \(|g_j|^2\) is continuous on the compact square, so the off-diagonal average tends to its double semicircle integral.
The raw variables of \(X_n\) give tail average one eventually.
A nonconstant \(g_j\) cannot have unit modulus throughout the square, since its squared modulus would then be a constant polynomial on the real plane, forcing both real and imaginary parts to be bounded polynomials there.
This proves (1).

<a id="modes"></a>
## Couplings and ordinary planar norms

The preceding construction with independent sizes has almost-sure convergence for the chosen countable list, including eventual spectral bounds.
For each fixed outcome statistic and each positive rational tolerance its one-size error probabilities must therefore be summable, by the second Borel--Cantelli lemma for independent sizes.
Use a bounded metric for weak convergence, positive integer radii and integer disk exponents, and the same eventual deterministic spectral bounds.
First Borel--Cantelli and countable intersection transfer everything to any coupling, with Hölder's inequality and restriction of disks giving the remaining exponents and radii.
The mean probabilities converge weakly by bounded convergence.

For moments let \(k\) be the degree of \(P_H\).
Constant polynomials need no estimate.
For \(k>0\) the [rank telescoping and log-majorization argument](Yin_C_F0393_v1.md#proof) gives
\[
 \int |w|^{2/k}\,d\mu_n(w)
          \le C_{P_H}\left(1+\sum_{j=0}^d\operatorname{tr}_n |W_j|^2\right),
\]
where \(\mu_n\) denotes the empirical probability and \(W_0=X_n,W_j=Y_{j,n}\) for \(j>0\).
The expectation is bounded by the actual second moments, without any Lindeberg assumption in this deterministic rank argument.
For every \(b\ge1\), Jensen and \((\log^+t)^b\le C_{b,k}(1+t^{2/k})\) now bound the \(b\)-th moments of \(\int\log^+|w|\,d\mu_n(w)\).
The [centered kernel](Yin_C_F0393_v1.md#kernel) is uniformly bounded in each local norm, so all positive finite moments of the norm errors tend to zero by uniform integrability.

<a id="examples"></a>
## Explicit cubic and zero-diagonal variant

For \(g(u,v)=1-(u^2+v^2)/8\), the semicircle moments of orders two and four are one and two.
Thus the double integral in (1) is \(1-4/8+6/64=19/32\).
At the free tuple \(\tau(Z^2)=\iint |g|^2\,d\sigma\,d\sigma\) by the two occurrences of the independent semicircle \(s_1\) and freeness, so suppressing \(x\) alone would change this moment to one, and suppressing \(y\) would give zero.
For the two-sided factor, \(\int (1-u^2/4)^2\,d\sigma=5/8\), giving the stated loss.
In the two-output example the commutator of \(Z_1,Z_2\) has the nonzero term \(y_1y_2-y_2y_1\) at \(x=0\), and a nonzero free polynomial in semicirculars is nonzero by its highest word component on the full Fock vacuum.
Thus \(Z_1+iZ_2\) is nonnormal.

For the single selfadjoint cubic one can erase the \(Y\) diagonal in the displayed construction.
The norm of the erased diagonal tends to zero almost surely by the Gaussian tail and a summable union bound.
Since \(X_n=0\) eventually, the two evaluations are eventually Hermitian matrices differing by that diagonal.
The Hermitian eigenvalue perturbation bound preserves weak convergence and eventual spectral boundedness.
The centered-kernel argument then gives all the same potential conclusions.
There is even an explicit choice of deterministic lists here, using the semicircle quantiles of orders \((a-1/2)/n\).
The maximum difference of these ordered lists from the random ordered GUE eigenvalues tends to zero almost surely by weak convergence, the norm bound and continuity and strict increase of the semicircle distribution function on its support.
Indeed any contrary subsequence has a further subsequence with the offending quantile indices divided by \(n\) converging in \([0,1]\), and the weak law pins its location between any two neighboring limiting quantiles, using the norm bound also at the endpoints.
The corresponding polynomial in the diagonal matrix and the same bounded GUE input then differs by a norm tending to zero.
This last norm argument is confined to the selfadjoint example.

## Current assessment

[Selected decision](#decision-profile-reviewed)

## Assessment history

### Decision profile-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:14 |
| status | open |
| reason | Conditioning on a Gaussian spectrum and restoring missing variance by independent summably rare entries gives a candidate counterexample to universal necessity of off-diagonal Lindeberg for scalar polynomial Brown limits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Variance-profile substitution](#statement) | Cubic, arbitrary higher degrees, countable noncommutative tests, true unit variances and both planar modes. |
| argument | [Conditional representation](#argument) | Gaussian tridiagonal norm bound and one fixed sequence of lists by disintegration. |
| support | [Original laws](#entries) | Independent positions and exact limiting tail averages. |
| support | [Convergence modes](#modes) | Every cross-size coupling and all finite positive moments of local potential norm errors. |
| support | [Examples](#examples) | Active letters, two-sided factors, nonnormality and explicit zero-diagonal quantiles. |

### Decision profile-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:20 |
| status | proved |
| reason | The independent review verifies conditional conjugation, the single deterministic choice for the list, positionwise variance repair, both tail limits and all asserted convergence modes. The cubic changes its target law on deleting either letter. Nonnormality and dependence on all three letters in the complex example do not assert a Brown law change upon each deletion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Variance-profile substitution](#statement) | Failure of universal necessity and the precise profile family. |
| argument | [Conditional representation](#argument) | Gaussian tridiagonal norm bound and one fixed sequence of lists by disintegration. |
| support | [Original laws](#entries) | Independent positions and exact limiting tail averages. |
| support | [Convergence modes](#modes) | Every cross-size coupling and all finite positive moments of local potential norm errors. |
| support | [Examples](#examples) | Active letters, two-sided factors, nonnormality and explicit zero-diagonal quantiles. |
| support | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and off-diagonal tails. |
| support | [Array converse](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Necessity only. |
| dependency | [Scalar theorem](Yin_C_F0186_v47.md#statement) | Semicircle law for the auxiliary GUE spectrum. |
| dependency | [Fixed-law theorem](Yin_C_F0394_v3.md#statement) | Exact all-size weak and ordinary potential convergence. |
| dependency | [Polynomial realization](Yin_C_F0394_v1.md#planar) | Unit triangular denominator. |
| dependency | [Power estimate](Yin_C_F0393_v1.md#proof) | Deterministic rank and exterior-power estimates. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Uniform disk bounds and continuity. |
| review | [Independent review](../audits/reviews/Yin_R_F0538_v1.md#profile) | Whole construction, interfaces with the fixed-law inputs, examples and attribution of the Gaussian reduction. |
