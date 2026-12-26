---
author: Yin
---

# Prescribing a growing block of eigenvalues with one exceptional diagonal entry

We address the [second logarithmic moment](Yin_C_F0575_v1.md#remaining) in the [unbounded test question](../tasks/Yin_T_F0012_v4.md#axis-c-modes).
In a product of two independent Hermitian matrices, an arrowhead block permits exact interpolation of the characteristic polynomial on the event of a single large diagonal entry.
At the equally spaced nodes below, the reciprocal derivatives in the interpolation formula grow at most exponentially in the block size, avoiding the factor \(n\) per step of [the cycle construction](Yin_C_F0575_v1.md#cycle).
This settles the small positive logarithmic powers at the second moment for the universal almost-sure guarantee.
It also characterizes the individual continuous tests for the two polynomials below, leaving other individual polynomials open.

<a id="statement"></a>
## The almost-sure guarantees

Use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off), (D-trunc) and any coupling across sizes.
Let \(y_i=(W_{j,ii})_j\) and assume
\[
           \frac1n\sum_{i=1}^n\mathbb E(\log^+\|\pi y_i\|)^2
                  \longrightarrow0,\qquad \log^+0=0,
\]
with the [visible projection](Yin_C_F0521_v1.md#polynomial).
For each of the scalar polynomials
\[
              P=x_1x_2,\qquad Q=x_1(x_2+\mathrm i x_3),
\]
this projection is the identity.
Indeed replacing \(x_j\) by \(x_j+v_j h\) in the free polynomial shows that vanishing of the coefficients of the words involving \(h\) forces the real vector \(v\) to be zero.
Write \(\mu_n\) for the empirical eigenvalue probability with algebraic multiplicities and \(\mu\) for the Brown measure of the same polynomial at freely independent standard semicirculars in a finite von Neumann algebra with a faithful normal tracial state.
Assume \(\mu_n\Rightarrow\mu\) almost surely for the polynomial being tested.

For a continuous real function \(f\) on the plane, define
\[
      F_P(z)=\tfrac12\big(f(z)+f(\bar z)\big),\qquad F_Q(z)=f(z).
\]
For \(S=P,Q\), the universal almost-sure guarantee for \(\int f\,d\mu_n\rightarrow\int f\,d\mu\) holds exactly when \(F_S\) is bounded.
All tests in the positive class converge on the same weak event.
The same characterization holds if the second power in the diagonal log condition is replaced by any fixed \(0<p\le2\).
For each test outside the class, there are arrays with centered entries and independent sizes satisfying every stated assumption for which
\[
                      \limsup_n\left|\int f\,d\mu_n\right|=\infty
                      \qquad\text{almost surely}.
\]
In particular a single example for \(P\) has this divergence simultaneously for \(f(z)=(\log^+|z|)^\alpha\) for every \(\alpha>0\).

<a id="argument"></a>
## The bounded class

The counterexamples for the second power also satisfy the lower powers by concavity after taking the average over the sites and the probability law.
For the positive assertion, the spectrum of \(AB\) for finite Hermitian \(A,B\) is conjugation invariant with multiplicities.
Indeed \((AB)^*=BA\), and \(\det(z-AB)=\det(z-BA)\) by eliminating either diagonal block in the matrix with block rows \((zI,A)\) and \((B,I)\) at \(z\ne0\), then using polynomial identity.
The weak limit inherits this invariance.
Consequently the finite and limiting integrals of \(f\) for \(P\) equal those of \(F_P\), using compact support of the limiting Brown measure.
For either polynomial, bounded \(F_S\) therefore suffices.

<a id="interpolation"></a>
## A prescribed characteristic polynomial

Take \(L=(\log n)^{1/4}\), \(t=\exp(nL)\), and let \(h_n\) be deterministic and nondecreasing with \(h_n\rightarrow\infty\) and \(h_n\le\log\log n\) for large \(n\).
Use sufficiently large \(n\) throughout.
Let \(k\) be the largest odd positive integer at most \(n/h_n\), and fix \(w=w_n\) with \(|w|\le e^L\).
The intended block on a center and \(k\) leaves has characteristic polynomial
\[
 H(z)=
 \begin{cases}
   ((z-w)(z-\bar w))^{(k+1)/2},&S=P,\\
   (z-w)^{k+1},&S=Q .
 \end{cases}
\]
Put \(d_j=j/k\) for \(1\le j\le k\), \(D(z)=\prod_j(z-d_j)\), and take \(a\) to be the sum of the roots of \(H\) with multiplicity minus \(\sum_j d_j\).
Choose signs \(s_j\) and numbers \(b_j\) such that
\[
                   s_j b_j^2=-\frac{H(d_j)}{t D'(d_j)} .               \tag{1}
\]
For \(P\) the right side is real, so take its sign and the real square root of its modulus, using sign one at zero.
For \(Q\) take \(s_j=1\) and either complex square root.

The prescribed first input is \(A=\operatorname{diag}(t,s_1,\ldots,s_k)\).
Use the complex symmetric matrix
\[
           C=\begin{pmatrix}
             a/t & b^{\mathsf T}\\
             b & \operatorname{diag}(s_j d_j)
           \end{pmatrix},
           \qquad b=(b_1,\ldots,b_k)^{\mathsf T}.
\]
The remaining input is \(C\) for \(P\), and the two remaining inputs for \(Q\) are the entrywise real and imaginary parts of \(C\).
All prescribed inputs are real symmetric.
The output in either case is \(AC\).
Eliminating the diagonal block with entries \(z-d_j\) and extending the polynomial identity gives
\[
        \det(z-AC)=(z-a)D(z)-t\sum_j s_j b_j^2\prod_{\ell\ne j}(z-d_\ell).
\]
The two highest coefficients agree with those of \(H\) by the choice of \(a\).
Equation (1) gives agreement at the \(k\) distinct nodes \(d_j\).
The difference has degree at most \(k-1\), hence vanishes identically.

The entries \(b_j\) and \(a/t\) all have modulus at most \(n^{-10}\) eventually.
Indeed
\[
     |D'(d_j)|^{-1}=\frac{k^{k-1}}{(j-1)!(k-j)!}
                \le\frac{(2k)^{k-1}}{(k-1)!}\le e^{O(k)},
\]
where the last estimate follows by comparing \(\sum_{\ell=1}^{k-1}\log\ell\) with the integral of \(\log x\) from \(1\) to \(k-1\).
Thus the right side of (1) has modulus at most
\(\exp(-nL+(k+1)(L+\log 2)+O(k))=\exp(-(1-o(1))nL)\).
Also \(|a|\le(k+1)(1+e^L)\).

<a id="laws"></a>
## Realizing the block with independent entries

Take independent sizes and independent diagonal and strict upper entries over all colors within each size.
Use the first \(k+1\) sites for the indicated block.
Below the diagonal use Hermitian reflection.
All values in this construction are normalized matrix entries.
Write \(r=n^{-6}\) and \(q=1/(n\log n)\).

* At the center of the first input use \(t,-t,0\) with probabilities \(q/2,q/2,1-q\).
* At each other prescribed diagonal position with value \(v\), use \(v\) with probability \(1-r\) and \(-(1-r)v/r\) with probability \(r\).
  The remaining diagonal positions are zero.
* For every strict upper pair meeting the block, let \(v\) be the prescribed real value in the input, using zero for links to its complement.
  Give the entry the value \(v\) with probability \(1-r\) and each of the values
  \[
               -\frac{(1-r)v}{r}
                  \ \pm\ \sqrt{\frac{1/n-(1-r)v^2/r}{r}}
  \]
  with probability \(r/2\).
  The radicand is nonnegative since \(|v|\le n^{-10}\).
  The mean is zero, and the second moment is
  \((1-r)v^2/r+(1/n-(1-r)v^2/r)=1/n\).
* On the complement take independent centered circular Gaussian strict uppers of second absolute moment \(1/n\).
  One can also use this law with zero diagonals throughout at the finitely many omitted sizes.

The exceptional pairs occupy \(O(n(k+1))=o(n^2)\) positions, each with raw second moment one.
The Gaussian raw law has vanishing second moment tails, giving (L-off).
The contribution to (D-trunc) is at most \((k+1)/n\).
Away from the first input at the center, each prescribed diagonal value has modulus at most one, with a possible correction of modulus at most \(1/r\).
Taking the union bound at each site over the fixed number of colors gives
\[
  \frac1n\sum_i\mathbb E(\log^+\|y_i\|)^2
       \le C\frac{k+1}{n}\left(1+r\log^2 n\right)+C\frac{q(nL)^2}{n}
       \longrightarrow0,
\]
because \(q(nL)^2/n=1/\sqrt{\log n}\).
All entries are centered.
The probability of any correction among the strict upper or diagonal entries is \(O(n^2r)\), summable.
Almost surely eventually the block is isolated with precisely the indicated values except for that center.
By independence across sizes and \(\sum_n q=\infty\), the center is \(+t\) infinitely often almost surely.
At every sufficiently large such size the isolated block has the characteristic polynomial \(H\).

<a id="weak"></a>
## The remaining eigenvalues and the choice of tests

For completeness the weak limit follows directly from the [fixed-law scalar polynomial theorem](Yin_C_F0186_v47.md#statement) on the Gaussian complement.
Its size \(m_n=n-k-1\) satisfies \(m_n/n\rightarrow1\).
Along each residue class modulo four these sizes are eventually strictly increasing.
Indeed \(k_{n+4}-k_n<4/h_n+2<4\) eventually by monotonicity of \(h_n\) and rounding to an odd integer.
Multiply each complementary input by \(\sqrt{n/m_n}\) to give it the fixed Gaussian raw strict upper law and zero raw diagonal law with normalization \(m_n^{-1/2}\).
Along each residue class the theorem applies after filling any missing sizes with independent copies.
Returning to the original normalization scales the eigenvalues by \(m_n/n\) since the two polynomials are homogeneous of degree two.

Almost surely the complementary eigenvalues remain in a fixed disk for all sufficiently large \(n\).
Indeed for a complementary input \(B\) at its original normalization and a complex unit vector \(u\), the real Gaussian \(u^*Bu\) has variance
\(2\sum_{i<j}|u_i|^2|u_j|^2/n\le1/n\).
A maximal \(1/4\)-separated set on the unit sphere forms a net of at most \(9^{2m_n}\) points by comparing disjoint balls of radius \(1/8\) with a ball of radius \(9/8\).
Approximating a unit eigenvector of maximal absolute eigenvalue by a net point bounds \(\|B\|\) by twice the maximum absolute quadratic form on the net.
Thus \(\mathbb P(\|B\|>8)\le2\cdot9^{2m_n}e^{-8n}\), summable for every color.
The fixed disk for the products follows by the operator norm bound.
Consequently the scaling tending to one preserves weak convergence, and the complementary contribution with weight \(m_n/n\) converges to the Brown integral for every continuous \(f\) by a compact cutoff.
The isolated block has relative size tending to zero, which proves the asserted full weak convergence even on spike sizes.

Suppose \(F_S\) is unbounded in absolute value.
Let \(M_n=\max_{|z|\le e^L}|F_S(z)|\) and choose \(w_n\) attaining this maximum.
Then \(M_n\) increases to infinity and \(h_n=\min(\sqrt{M_n},\log\log n)\) meets the conditions above for large \(n\).
On the positive spike subsequence the block contributes \((k+1)F_S(w_n)/n\) to the integral.
Its absolute value is asymptotic to \(M_n/h_n\), which tends to infinity.
The bounded complementary contribution cannot cancel this divergence.

Finally choose \(w_n=e^L\) and \(h_n=\log\log n\) independently of \(\alpha\).
On the same positive spike subsequence the block contributes
\[
          \frac{k+1}{n} L^\alpha
                     \sim\frac{(\log n)^{\alpha/4}}{\log\log n}
                     \longrightarrow\infty
\]
for every \(\alpha>0\).
The remaining contribution is nonnegative.
This proves the simultaneous assertion and in particular covers \(0<\alpha<1/2\).

<a id="lower"></a>
## Lower moments and convergence in probability

For either polynomial, if the diagonal logarithmic moment order satisfies \(0<p<1\), the same boundedness characterization holds for convergence in probability and for convergence in any given positive absolute error moment, under the same weak premise.
Sufficiency follows by bounded convergence at the level of the integrals of \(F_S\).
For necessity change the center of the first input to \(t\) with probability \(1-r\) and to \(-(1-r)t/r\) with probability \(r=n^{-6}\).
The expected normalized contribution of that entry to the diagonal \(p\)-th logarithmic moment is at most \(C_p(nL+6\log n)^p/n\to0\).
The positive spike and all other prescribed entries now occur eventually almost surely by summability.
Thus the absolute integral tends to infinity almost surely for each targeted unbounded \(F_S\), which implies failure in probability and in every positive error moment.
For the nonnegative radial powers this also gives divergence against the mean measures by Fatou's lemma.
The input laws still have all the required independence, centering and upper variance properties.

## Current assessment

[Selected decision](#decision-arrowhead-reviewed)

## Assessment history

### Decision arrowhead-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:02 |
| status | open |
| reason | The proposed interpolation prescribes a large block of equal or conjugate eigenvalues using tiny centered edge corrections. Independent inspection of the construction and the individual test characterizations is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Individual continuous tests](#statement) | Both products, the second and smaller diagonal log moments and all couplings with almost-sure weak convergence. This includes the probability and moment assertions below the first logarithmic moment. |
| support | [Lower moment tests](#lower) | Probability and absolute errors below the first moment and the nonnegative radial mean failures. |
| argument | [Conjugation invariance](#argument) | Whole argument including the positive assertions. |
| support | [Arrowhead interpolation](#interpolation) | Prescribed characteristic polynomial at a spike. |
| support | [Entry laws](#laws) | Independent centered realization with exact upper variances. |
| support | [Weak limit](#weak) | Gaussian complement and selection of the growing block and the target. |
| support | [second logarithmic moment](Yin_C_F0575_v1.md#remaining) | Boundary to be tested. |
| support | [unbounded test question](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Requested test classes. |
| support | [the cycle construction](Yin_C_F0575_v1.md#cycle) | Earlier loss per step. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input independence and the two truncation conditions. |
| dependency | [visible projection](Yin_C_F0521_v1.md#polynomial) | Definition of the visible subspace. |
| dependency | [fixed-law scalar polynomial theorem](Yin_C_F0186_v47.md#statement) | Almost-sure convergence for the Gaussian complementary matrices. |

### Decision arrowhead-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:07 |
| status | proved |
| reason | The interpolation has the prescribed characteristic polynomial, with very small connections admitting independent centered corrections at exact variance. Independent review confirms all couplings in the positive direction, the failure examples and the common spike subsequence for all positive logarithmic powers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Individual continuous tests](#statement) | Both products, the second and smaller diagonal log moments and all couplings with almost-sure weak convergence. This includes the probability and moment assertions below the first logarithmic moment. |
| support | [Lower moment tests](#lower) | Probability and absolute errors below the first moment and the nonnegative radial mean failures. |
| argument | [Conjugation invariance](#argument) | Whole argument including the positive assertions. |
| support | [Arrowhead interpolation](#interpolation) | Prescribed characteristic polynomial at a spike. |
| support | [Entry laws](#laws) | Independent centered realization with exact upper variances. |
| support | [Weak limit](#weak) | Gaussian complement and selection of the growing block and the target. |
| support | [second logarithmic moment](Yin_C_F0575_v1.md#remaining) | Boundary to be tested. |
| support | [unbounded test question](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Requested test classes. |
| support | [the cycle construction](Yin_C_F0575_v1.md#cycle) | Earlier loss per step. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input independence and the two truncation conditions. |
| dependency | [visible projection](Yin_C_F0521_v1.md#polynomial) | Definition of the visible subspace. |
| dependency | [fixed-law scalar polynomial theorem](Yin_C_F0186_v47.md#statement) | Almost-sure convergence for the Gaussian complementary matrices. |
| review | [Independent review](../audits/reviews/Yin_R_F0580_v1.md#finding) | Independent review of the two product characterizations and the interpolation counterexample at the second diagonal log moment. |
