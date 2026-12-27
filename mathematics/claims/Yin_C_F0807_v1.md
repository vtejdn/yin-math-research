---
author: Yin
---

# Two bounded free inverses separating extensions of the same diagonal path law

<a id="statement"></a>
## Almost sure limits and the exact moment threshold on one array

For the [coupling question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) and [ordinary disk moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes), take the two fixed one-channel affine pencils
\[
             Q_0(x)=a-x_1-x_2,\qquad
             Q_1(x)=a-x_1-x_2+x_3,\qquad a=100.
\]
Use either exact inversion on success or the Moore–Penrose convention \(T_j=Q_j^\dagger\) on every finite sample.
At standard free semicirculars both inverses are bounded by \(1/(a-6)\), since each letter has norm two.
Neither denominator is universally invertible on finite Hermitian inputs.
Use the Brown probabilities \(\mu_j\) of the free inverses, and empirical eigenvalue probabilities \(\mu_{j,n}\) for the actual Moore–Penrose outputs with masses \(1/n\) and algebraic multiplicities.

For **each** \(\rho>0\) there are three independent real symmetric [triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) satisfying (L-off), with uniformly bounded average second moments of the raw diagonal entries, and a prescribed coupling of their diagonals with the following properties.
Use [the distinction between the two kinds of extensions](Yin_C_F0806_v1.md#statement).
In each extension the entries are independent within every size with exactly the specified laws.

* In **every** extension the two empirical probabilities converge weakly almost surely on the whole sequence and their means converge weakly.
  Almost surely \(Q_1\) is eventually invertible and \(T_0\) has ordinary potential convergence in all finite local \(L^q,\ q\ge1\).
* In every extension preserving the one-size upper laws conditional on the **whole** diagonal path, \(Q_0\) is also almost surely eventually invertible and \(T_1\) also has almost sure ordinary potential convergence in all these norms.
* There is another extension of that very same diagonal law under which \(Q_0\) is singular infinitely often almost surely.
  Along those sizes the mean of the ordinary potential of \(T_1\) over the unit disk tends to positive infinity.
  Along the remaining sizes it converges to the target mean.
  In particular this happens when the inverse used for \(T_1\) is exact.
* In every extension put \(U_\lambda(w)=\int\log|w-z|\,d\lambda(z)\) and \(D_b=\{w:|w|<b\}\).
  On every such disk with \(0<b<\infty\), for each \(1\le q<\infty\) and \(0<r<\infty\),
  \[
    \lim_n\mathbb E\|U_{\mu_{1,n}}-U_{\mu_1}\|_{L^q(D_b)}^r
       =\begin{cases}
           0&r<\rho,\\
           (\pi b^2)^{\rho/q}&r=\rho,\\
           +\infty&r>\rho .
         \end{cases}                                                  \tag{1}
  \]
  The same limits hold when the error is set to zero on singular samples of \(Q_1\).
  The corresponding moments for \(T_0\) tend to zero at all orders.
  One may arrange convergence also at \(r=\rho\) without changing the assertions on weak convergence, invertibility and almost sure ordinary disk convergence.

The construction below also gives [thresholds for powers of the positive logarithm](#powers).
Changing the extension in these examples has no effect on a one-size law.
The separation and the simultaneous thresholds were developed for Yin on 2026-12-27.

<a id="laws"></a>
## Two exceptional sites

In the block \(4^k\le n<4^{k+1}\) put
\[
       m=2^k,\qquad L=3m^2,\qquad
       \delta=\frac{m-1}{L+m-1},\qquad p=\frac1m,\qquad
       s_n=\frac1{L+m-1},\qquad w_n=\sqrt{m/n} .
\]
Use \(k\ge1\), filling smaller sizes by fair raw signs and zero diagonal.
Choose independent random records across blocks.
In each block mark **every** size with probability \(\delta\), and otherwise mark exactly one size uniformly.
Let \(S_n\) denote the mark indicator.
Set
\[
       M_n=\left\lceil n s_n^{-1/\rho}/\log 2\right\rceil,\qquad
       \epsilon_n=2^{-M_n},\qquad
       W_{1,11}=S_n(a-w_n^2/a),\qquad W_{3,11}=\epsilon_n .
\]
All other diagonals are zero.
These are the normalized entries, and the prescribed path reveals the marks.

At each size use independent upper entries, independent of \(S_n\).

* On sites \(3,\ldots,n\) use independent fair signs divided by \(\sqrt n\) in all three letters.
* Put \(W_{2,12}=\pm w_n\) with probabilities \(p/2\) each and zero otherwise.
  Write \(J_n\) for the indicator of a nonzero value.
* On every remaining strict upper position meeting site one or two use \(0\) except with probability \(2^{-2n}\), in which case take a fair sign times \(2^n/\sqrt n\).

Every strict upper entry has mean zero and second moment \(1/n\).
The \(O(n)\) exceptional positions therefore contribute \(O(1/n)\) to the off-diagonal Lindeberg average, and the bulk entries have modulus \(1/\sqrt n\).
The normalized diagonal second moment sums are bounded, as required.
In particular (D-trunc) holds.
Define \(E_n=\{S_n=J_n=1\}\).
At each size its probability is
\[
                   p\left(\delta+\frac{1-\delta}L\right)=s_n
                                             \asymp n^{-1}.            \tag{2}
\]

<a id="argument"></a>
## Coupling and exact singularities

Almost surely only finitely many blocks have all marks since \(\sum_k\delta<\infty\).
Hence on almost every diagonal path
\[
                             \sum_n S_n p<\infty
\]
where \(p=2^{-k}\) in block \(k\).
In every extension satisfying the additional conditional restriction the conditional probabilities of \(E_n\) are \(S_np\), so only finitely many occur.
In the other extension, if there is just one mark, put \(J_n=1\) there.
At every unmarked size draw \(J_n\) with probability \(p\) of one.
If all sizes are marked, put \(J_n=0\) throughout.
Then
\[
            \Pr(J_n=1\mid S_n=1)
               =\frac{(1-\delta)/L}{\delta+(1-\delta)/L}=p .
\]
This preserves independence at each size when the remaining upper data and fair signs are sampled independently of these choices.
Almost surely \(E_n\) now occurs exactly once in each sufficiently late block.

Let \(G_n\) be the event that the last group of exceptional entries is zero and each bulk letter has norm at most \(20\).
Its failure probability is \(O(e^{-c n})\), uniformly over extensions.
Indeed for a real unit vector \(u\) on the bulk sites, the exponential moment at \(t\) of \(u^{\mathsf T}W_j u\) there is at most \(\exp(t^2/n)\) by the fair sign estimate \(\cosh v\le e^{v^2/2}\).
Apply the two tails at \(10\) to a \(1/4\)-net of cardinality at most \(9^n\), obtained by packing disjoint balls of radius \(1/8\) in the ball of radius \(9/8\).
The supremum of the quadratic form in modulus is at most twice its maximum on the net.
Use also the union bound on the exceptional positions.

On \(G_n\) both matrices split into a two-site part and an invertible positive bulk with bounded inverse.
The former parts are
\[
    \begin{pmatrix}
        a-S_n(a-w_n^2/a)+j\epsilon_n&-W_{2,12}\\
        -W_{2,12}&a
    \end{pmatrix},\qquad j=0,1.                                       \tag{3}
\]
Thus \(Q_0\) is singular exactly on \(E_n\), and \(Q_1\) is invertible.
On \(E_n\) the two-site determinant for \(j=1\) equals \(a\epsilon_n\) and the larger eigenvalue lies between \(a\) and \(2a\) for all large sizes.
Consequently the larger inverse eigenvalue \(\lambda_n\) satisfies
\[
          \log\lambda_n=M_n\log 2+O(1).
                                                                    \tag{4}
\]
The corresponding zero eigenvalue for \(Q_0\) gives zero in \(T_0\).
All other two-site output eigenvalues on \(G_n\), including those off \(E_n\), have modulus \(O(n)\) by (3), since off \(E_n\) the determinant is bounded below by \(w_n^2\).
This proves all the claims about invertibility by Borel–Cantelli.

<a id="plane"></a>
## The contribution on disks

Use [the polynomial weak limit](Yin_C_F0592_v1.md#statement) for \(Q_j\) and bounded continuous tests equal to the desired tests of the reciprocal on \([40,160]\).
On \(G_n\) every bulk eigenvalue is in this interval, which also contains the free spectrum.
The two exceptional eigenvalues contribute \(O(1/n)\) on bounded tests.
Since the free variables here are selfadjoint, the Brown probabilities are their spectral laws, and applying the reciprocal on the free spectrum gives the free inverse laws.
This gives the claimed weak convergence in every coupling and convergence against the means by bounded convergence.

For clarity the [bounded continuous kernel on disks](Yin_C_F0510_v1.md#centering) is the map
\[
             z\longmapsto
           \log|\cdot-z|-\log^+|z|\quad\text{in } L^q(D_b).
\]
Its integral differences tend to zero almost surely and in all positive finite absolute norm moments under the weak limit, by continuous approximation on compact sets and the uniform bound.
Use integer exponents and integer radii, then restriction and Hölder, for the simultaneous pathwise assertion.
On \(G_n\) the bounded bulk contribution to the scalar positive log moment converges to the target contribution almost surely and in every positive finite moment when restricted to that event, using a bounded continuous cutoff equal to the test on the common compact support of the bulk inverse spectra.
The two-site contributions except (4) are \(O((1+\log n)/n)\).
Accordingly on \(G_n\) the error of potentials for \(T_1\) equals the constant function
\[
                    \mathbf1_{E_n}\, M_n(\log 2)/n                   \tag{5}
\]
plus a remainder tending to zero almost surely and in every positive finite norm moment on that event.
For \(T_0\) only the remainder occurs.
This gives the asserted pathwise conclusions, including divergence of the unit disk average along the indicated sizes and convergence to the ordinary target on the others.

We justify all moment assertions also on \(G_n^c\).
At a fixed size multiply either pencil by the integer \(a n 2^{M_n}\).
Every entry of the scaled matrix is then the value of an integer polynomial in \(\sqrt n,\sqrt m\).
This follows from \(w_n=\sqrt n\sqrt m/n\) and \(1/\sqrt n=\sqrt n/n\).
At all four formal choices of the signs on these two radicals the moduli after multiplication are at most \(\exp(C(M_n+n+\log n))\).
For a scaled minor write its integer polynomial as \(P\).
The monic polynomial
\[
           \prod_{\sigma,\tau\in\{-1,1\}}
                 \big(x-P(\sigma\sqrt n,\tau\sqrt m)\big)
\]
has integer coefficients by evenness in each radical.
Its lowest nonzero coefficient has modulus at least one and equals up to sign the product of all the nonzero evaluations.
This includes the actual evaluation if nonzero, even when some other sign choices give zeros.
By the determinant expansion for the other evaluations and division by the scale, every nonzero unscaled minor has modulus at least
\[
                   \exp\big(-C' n(M_n+n+\log n)\big).
\]
Take an actual full-rank minor of the size equal to the rank.
Its modulus is bounded above by the product of the nonzero singular values, by taking the top nonzero exterior power.
The largest singular value is at most \(e^{C'' n}\) for all large \(n\).
It follows that \(\log^+\|T_j\|\) is bounded by a fixed polynomial in \(n\), including the zero rank case.
Together with the bounded disk kernel this makes the contribution of \(G_n^c\) negligible at every fixed moment.

Finally (5) has \(r\)-th disk norm moment on \(G_n\) asymptotic to
\[
                (\pi b^2)^{r/q}s_n^{\,1-r/\rho}.
\]
Use the triangle inequality in the outer \(L^r\) for \(r\ge1\) and \(|x^r-y^r|\le|x-y|^r\) on nonnegative numbers for \(r<1\) to absorb the remainder.
This gives (1).
Dividing the real expression inside the ceiling defining \(M_n\) by \(\log n\) gives the variant with convergence at \(r=\rho\).
The divergent quantity in (5) on \(E_n\) still tends to infinity there, and orders strictly greater than \(\rho\) still diverge in (1).

<a id="powers"></a>
## Powers of the positive logarithm

Use the original \(M_n\).
For \(f(z)=(\log^+|z|)^\alpha,\ \alpha>0\), the error in the integral for \(T_1\) is the exceptional contribution
\[
                   \mathbf1_{E_n\cap G_n}\,
                        \frac{(M_n\log 2)^\alpha}{n}(1+o(1))
\]
plus a term tending to zero almost surely and in all finite positive moments.
The relative error in the display is uniform by (4).
The free and good bulk tests vanish since the inverse norms there are less than one.
The other good two-site contributions are \(O((1+\log n)^\alpha/n)\), and the previous polynomial bound handles the bad event.

In the extension with infinitely many failures, almost sure convergence therefore holds exactly for \(\alpha<\rho/(1+\rho)\).
With (1) of the [conditional coupling problem](Yin_C_F0806_v1.md#statement), all positive logarithmic powers work almost surely on a single event.
In every extension convergence in \(r\)-th absolute moment holds exactly for
\[
                         \alpha<(1+1/r)\frac{\rho}{1+\rho}.
\]
Indeed the exceptional moment has order \(n^{-1+r(\alpha(1+1/\rho)-1)}\).
At equality it stays bounded away from zero.
In particular the criterion with \(r=1\) is the one for the mean probabilities against this test.
At every fixed power convergence in probability holds by (2).

## Current assessment

[Selected decision](#decision-block-threshold-reviewed)

## Assessment history

### Decision block-threshold-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:25 |
| status | open |
| reason | The example proposes the same one-size laws under two extensions of one diagonal coupling, with different pathwise singularities, explicit disk thresholds and logarithmic test cutoffs. The probability and rare-event moment estimates require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two bounded free inverses](#statement) | A single prescribed diagonal law, distinct specifications of conditional upper laws, and every prescribed positive moment threshold including endpoint variants. |
| support | [One-size inputs](#laws) | Independent upper entries with exact variances and two exceptional sites. |
| argument | [Conditional comparison](#argument) | Mark and success probabilities in each extension and spectrum of the two-site block. |
| argument | [Disk limit](#plane) | Weak limit under all extensions, positive logarithm and disk moments even on rare failures of separation. |
| support | [Powers](#powers) | Almost sure and mean thresholds for logarithmic powers on the same samples. |
| support | [coupling question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Arbitrary cross-size couplings and the pathwise question. |
| support | [ordinary disk moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Potential modes and growth across the denominator regimes. |
| support | [triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalized strict upper variances and allowed diagonals. |
| support | [conditional coupling problem](Yin_C_F0806_v1.md#statement) | One-size and conditional independence conventions for extending a prescribed diagonal path law. |
| dependency | [the polynomial weak limit](Yin_C_F0592_v1.md#statement) | Weak convergence for the two affine selfadjoint polynomials in every coupling. |
| dependency | [bounded continuous kernel on disks](Yin_C_F0510_v1.md#centering) | Convergence and uniform norm bounds after removing the positive logarithm. |

### Decision block-threshold-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:31 |
| status | proved |
| reason | The independent review verifies the same one-size marginals and the different extensions of one diagonal law, including the requirement of independence within each size. The minor estimate controls exceptional samples and gives both endpoint choices at any prescribed positive cutoff. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two bounded free inverses](#statement) | A single prescribed diagonal law, distinct specifications of conditional upper laws, and every prescribed positive moment threshold including endpoint variants. |
| support | [One-size inputs](#laws) | Independent upper entries with exact variances and two exceptional sites. |
| argument | [Conditional comparison](#argument) | Mark and success probabilities in each extension and spectrum of the two-site block. |
| argument | [Disk limit](#plane) | Weak limit under all extensions, positive logarithm and disk moments even on rare failures of separation. |
| support | [Powers](#powers) | Almost sure and mean thresholds for logarithmic powers on the same samples. |
| support | [coupling question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Arbitrary cross-size couplings and the pathwise question. |
| support | [ordinary disk moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Potential modes and growth across the denominator regimes. |
| support | [triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalized strict upper variances and allowed diagonals. |
| support | [conditional coupling problem](Yin_C_F0806_v1.md#statement) | One-size and conditional independence conventions for extending a prescribed diagonal path law. |
| dependency | [the polynomial weak limit](Yin_C_F0592_v1.md#statement) | Weak convergence for the two affine selfadjoint polynomials in every coupling. |
| dependency | [bounded continuous kernel on disks](Yin_C_F0510_v1.md#centering) | Convergence and uniform norm bounds after removing the positive logarithm. |
| review | [Independent review](../audits/reviews/Yin_R_F0811_v1.md#finding) | Independent review of singularities and exact potential moment thresholds on two exceptional sites. |
