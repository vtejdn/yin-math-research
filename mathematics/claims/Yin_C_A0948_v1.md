---
author: Yin
---

# How much of a Brown law can a rank and norm budget recover?

A small operator norm perturbation can recover Brown measure in the deterministic matrix setting of [Śniady, Theorem 7](../literature/pdf/Sni02--arxiv-v4.pdf#page=10).
We impose a second constraint, on the number of directions changed.
For any prescribed pair of budgets the answer at a translate is governed by clipping just the last singular values.
The very same random perturbation can approach that bound over the plane.

## Statement

### A finite matrix estimate

Use decreasing singular values \(s_1\ge\cdots\ge s_n\) of \(zI-A\) for \(A\in M_n(\mathbb C)\), and let
\[
  U_A(z)=\frac1n\log|\det(zI-A)|,\qquad
  H_{A,k,d}(z)=\frac1n\left(\sum_{i=1}^{n-k}\log s_i
                    +\sum_{i=n-k+1}^n\log\max(s_i,d)\right).
\]
Here \(1\le k\le n\), \(d>0\), \(h=k\log(en/k)\) with \(e\) Euler's number.
For every \(z\) outside the eigenvalues of \(A\),
\[
 H_{A,k,d}(z)\le
     \sup_{\operatorname{rank} B\le k,\ \|B\|\le d} U_{A+B}(z)
           \le H_{A,k,d}(z)+h/n .                                  \tag{1}
\]
The lower bound allows \(B\) to depend on \(z\).
For a **single** perturbation \(B=d U V^*\), with \(U,V\) independent Haar distributed \(n\)-by-\(k\) isometries, one has
\[
  \mathbb E\exp\left(\frac n2
                     |U_{A+B}(z)-H_{A,k,d}(z)|\right)\le e^{C h}    \tag{2}
\]
with a universal finite \(C\).
The same bound holds with the absolute difference replaced by its average against any fixed Borel probability on the plane giving the eigenvalues of \(A\) zero mass.
For \(k=0\) use \(H=U_A,\ B=0,\ h=0\).

### The largest limiting potential

Let \(n_j\to\infty\), \(A_j\in M_{n_j}(\mathbb C)\) satisfy [C947 (1)](Yin_C_A0947_v1.md#assumptions-and-the-extra-measure) with square integrable affiliated limit \(T\), using normalized matrix traces.
Let \(k_j/n_j\to0\) and \(0<d_j\le1\) and denote the corresponding functions by \(H_j\).
An allowed perturbation satisfies both budgets in (1).

The functions \(H_j\) are relatively compact in \(L^1_{\rm loc}(dA)\).
On any subsequence on which they converge, the limit is the potential \(U_\lambda\) of a probability of finite second moment.
There are deterministic allowed perturbations on this subsequence whose empirical eigenvalue probabilities tend weakly to \(\lambda\).
The perturbations in (2) give this convergence in probability, almost surely if \(n_j\) are strictly increasing, with no independence requirement between sizes.
Every weak subsequential limit \(\gamma\) for arbitrary allowed perturbations along that subsequence satisfies
\[
                           U_\gamma\le U_\lambda\le U_{\mu_T}         \tag{3}
\]
at all points, where \(\mu_T\) is the Brown probability.

On the full sequence a choice attaining \(\mu_T\) exists if and only if
\[
                               H_j\longrightarrow U_{\mu_T}
                                        \quad\text{in }L^1_{\rm loc}(dA).
                                                                      \tag{4}
\]
There always exist budgets with \(k_j/n_j\to0\) and \(d_j\to0\) satisfying (4).
These budgets can depend on the input sequence.
No claim of a universal decay rate is made.

### Repeated shifts

Take \(b_j\) copies of the nilpotent shift of size \(m_j\to\infty\) in direct sum, with \(n_j=b_j m_j\).
Under the preceding budget assumptions, if
\[
         \min(k_j/b_j,1)\to p,\qquad d_j^{1/m_j}\to\rho ,
\]
then the probability \(\lambda\) on the full sequence in (3) is
\[
                     (1-p)\delta_0+p\,\sigma_\rho                  \tag{5}
\]
with \(\sigma_\rho\) uniform on the circle of radius \(\rho\) and \(\sigma_0=\delta_0\).
The Brown target is \(\sigma_1\).

## Argument

### The deterministic bounds

After multiplication by two unitaries take \(zI-A\) to the diagonal with entries \(s_i\), changing the perturbation by outside unitaries and a sign.
All budgets and the isometry law are preserved.
Adding \((d-s_i)_+\) on the last \(k\) diagonal positions gives the lower bound.
For the upper bound expand the determinant by principal minors of the perturbation.
A term of order \(m\le k\) has absolute value at most
\[
                 \Big(\prod_{i=1}^{n-m} s_i\Big)d^m
                                 \le \exp(n H_{A,k,d}(z))
\]
by the norm bound on the minor and the decreasing order.
All higher minors vanish.
There are at most \(\sum_{m=0}^k {n\choose m}\le(en/k)^k\) terms, by bounding this sum times \((k/n)^k\) by \((1+k/n)^n\).
This proves (1).

### A coefficient with a small negative moment

For a uniform phase \(\omega\) the elementary estimate
\[
          \mathbb E |\alpha+\beta\omega|^{-1/2}
                      \le C_0\max(|\alpha|,|\beta|)^{-1/2}          \tag{6}
\]
holds with an absolute constant.
Normalize the larger modulus to one.
When the smaller is below \(1/2\) use the reverse triangle inequality.
Otherwise use \(|1-r e^{it}|^2=(1-r)^2+4r\sin^2(t/2)\) and integrability of \(|\sin(t/2)|^{-1/2}\).
Thus for any polynomial of degree at most one in each of \(a\) independent uniform phases its negative half moment is bounded by \(C_0^a\) times the inverse square root of the modulus of any one coefficient.
Integrate in each variable in turn, retaining either its constant or its linear term.

Put \(m=\#\{i>n-k:s_i<d\}\), let \(J\) be the last \(m\) rows and \(I\) the first \(m\) of the \(k\) columns.
In \(U\) multiply the rows in \(J\) and **all** \(k\) columns by independent uniform phases.
Condition initially on \(U,V\).
The determinant is of degree at most one in each of the \(m+k\) phases.
Indeed its expansion after the principal minor step is, for compatible subsets \(L,F\) of equal size in the row and column lists,
\[
           \sum_{L,F}d^{|L|}\Big(\prod_{i\notin L}s_i\Big)
                       \det U_{L,F}\ \overline{\det V_{L,F}},
\]
with the row phases in \(L\cap J\) and the column phases in \(F\) attached to each term by the minor product formula.
Selecting the monomial using exactly \(I\) of the column phases and all the row phases forces \(F=I\) and \(L=J\).
Its modulus is
\[
                \exp(n H_{A,k,d}(z))\,|\det U_{J,I}|\,
                                              |\det V_{J,I}|.      \tag{7}
\]
Empty determinants equal one.
The changed \(U\) has the original isometry law by left and right invariance.

Here is a bound for one minor when \(m>0\).
The first \(m\) columns have the law of \(G(G^*G)^{-1/2}\), for an \(n\)-by-\(m\) matrix \(G\) of independent standard circular complex Gaussians.
The law is invariant under left unitaries and hence uniform on the orthonormal frames, by transitivity and averaging, and the Gram matrix is invertible almost surely by the density.
Therefore Cauchy–Schwarz gives
\[
   \mathbb E|\det U_{J,I}|^{-1/2}
         \le\left(\mathbb E|\det G_J|^{-1}\right)^{1/2}
                \left(\mathbb E\det(G^*G)^{1/2}\right)^{1/2}.
\]
The last factor is at most \(n^{m/4}\) by the product of squared column norms and independence.
For the first expectation, successive orthogonal projections of the columns of the square matrix \(G_J\) off the previous ones give residual squared lengths distributed as sums of \(j\) independent mean-one exponential variables for \(j=m,\ldots,1\).
This follows conditionally by unitary invariance and polar integration in one complex coordinate.
The laws are independent of the preceding columns.
The determinant modulus is the product of the residual lengths.
For \(j\ge2\) the expectation of the reciprocal of a sum of \(j\) such variables is \(1/(j-1)\) by its density \(x^{j-1}e^{-x}/(j-1)!\), obtained by convolution.
Cauchy–Schwarz bounds the expected inverse length by \(1/\sqrt{j-1}\), and for \(j=1\) it is \(\sqrt\pi\).
Consequently
\[
           \mathbb E|\det G_J|^{-1}\le\frac{C_1^m}{\sqrt{m!}} .
\]
This proves \(\mathbb E|\det U_{J,I}|^{-1/2}\le \exp(C_2 h)\), since \(m!\ge(m/e)^m\) and \(m\log(en/m)\le h\).
The same holds for \(V\), independently.
Integrate (6) for the chosen coefficient (7).
We obtain
\[
         \mathbb E\exp\big(\tfrac n2(H_{A,k,d}(z)-U_{A+B}(z))\big)
                                          \le \exp(C_3 h).
\]
The opposite sign is bounded by (1).
This gives (2) after enlarging the constant, with the case \(k=0\) immediate.
Jensen's inequality and Tonelli give the assertion for averages, retaining a **single** random matrix for all parameters.

### Compactness and the maximal law

Every allowed change has normalized Hilbert–Schmidt norm at most \(\sqrt{k_j/n_j}\).
The second trace moments thus still converge, and (1) of C947 persists for the translates.
Indeed a rank \(k_j\) change alters the count above any singular threshold by at most \(k_j\), by restricting the larger subspace to the kernel of the difference and comparing dimensions.
Hence [C947](Yin_C_A0947_v1.md#recovering-the-part-at-scale-zero) gives tight empirical eigenvalue probabilities and convergence of their potentials in local area \(L^1\) on each weakly convergent subsequence.
The Brown probability of a matrix is its empirical eigenvalue probability with algebraic multiplicities, since its log determinant normalized by size is precisely their potential.

Write \(h_j=k_j\log(en_j/k_j)\) with the zero convention, so \(h_j/n_j\to0\).
Apply (2) to a fixed probability with continuous strictly positive area density, for instance a Gaussian.
The expected average error is at most \(2C h_j/n_j\), and the probability it exceeds any \(\delta>0\) is at most \(\exp(C h_j-n_j\delta/2)\).
Select a deterministic realization at each size with average error tending to zero.
The choice gives errors tending to zero in local \(L^1\), proving relative compactness of \(H_j\) by that of these potentials.
Every convergent subsequence therefore gives \(U_\lambda\) for a probability as in the statement, identified by distributional Laplacian.
The selected empirical probabilities tend weakly to this \(\lambda\), since all their cluster points have this potential.
The same reasoning applies to the random matrices in probability by passing from every subsequence to one with almost sure convergence of the average error.
For strictly increasing sizes the displayed probabilities are summable for every fixed \(\delta>0\), giving the almost sure conclusion directly.

Along such a convergent subsequence, any other weak limit from allowed changes has potential bounded above almost everywhere by \(U_\lambda\), by (1) and local \(L^1\) convergence.
Disk averages as in [C947](Yin_C_A0947_v1.md#recovering-the-part-at-scale-zero) give this inequality everywhere.
The upper bound by \(U_{\mu_T}\) follows from that claim applied to the selected sequence.
This proves (3).
If some allowed sequence attains \(\mu_T\), both ends of (3) then agree on every subsequence where \(H_j\) converges.
Compactness gives (4).
The converse follows from the selection already proved.

### Choosing both budgets to vanish

Fix \(0<\alpha<1/2\), take \(k_j=\lfloor\alpha n_j\rfloor\) and \(d_j=\alpha\) for the moment.
At almost every \(z\) the limiting singular law of \(zI-T\) has no atom at zero by [C938](Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity).
In decreasing probability quantiles \(s(v)\) of that law the limit of \(H_j(z)\) is
\[
           H^\alpha(z)=\int_0^{1-\alpha}\log s(v)\,dv+
                        \int_{1-\alpha}^1\log\max(s(v),\alpha)\,dv. \tag{8}
\]
Indeed weak convergence of the laws gives convergence of quantiles at their continuity indices by bracketing the distribution at continuity points of the latter.
The first portion stays bounded away from zero for all sufficiently large \(j\) at this \(z\).
Choose a positive continuity level below which the limiting mass is strictly less than \(\alpha/2\).
The second portion already has a cutoff.
The positive logarithms are uniformly integrable on the quantile interval by bounded second moments at this translate.
These facts justify the moving endpoint and (8).

This convergence holds in local area \(L^1\).
On any compact disk the positive parts are uniformly bounded by the local second moment bound.
For the negative parts use \(H_j\ge U_{A_j}\).
The negative part of the latter is dominated by the eigenvalue average of \(\log^-|z-w|\).
These functions are uniformly integrable in area on the disk, by cutting the logarithmic singularity at distance \(\delta\) at uniform cost \(\pi\delta^2/2\).
This gives the required local convergence.
In (8), as \(\alpha\downarrow0\) the functions decrease to \(U_{\mu_T}\), by the logarithmic potential formula for [square integrable inputs](Yin_C_A0946_v1.md#the-two-ways-of-averaging-the-logarithm).
This convergence is again local in \(L^1\) by monotonicity and local integrability.
Choosing a sequence of positive \(\alpha\)'s decreasing to zero sufficiently slowly gives (4), for example by requiring the error from (8) below \(1/l\) on the disk of radius \(l\) after the \(l\)-th switch.
This proves the assertion with both vanishing budgets.

### The two scales for a shift

For the repeated shifts the input tends in star moments to the Haar unitary.
Indeed adding the closing edge to every block changes relative rank by \(1/m_j\) and gives the uniform law of \(m_j\)-th roots of unity.
The traces of each word then differ by \(O(1/m_j)\) by telescoping with uniformly bounded factors.
Use [C944](Yin_C_A0944_v1.md#the-two-classical-limits) for the normal target.

At \(r=|z|\) with \(0<r<1\), all but the last singular value in each block are at least \(1-r\), by the single edge comparison with the cyclic unitary.
The last singular value \(s_{\min}\) lies between \((1-r)r^{m_j}\) and \(r^{m_j}\).
Indeed the inverse geometric sum for the translate of the shift has norm at most \(r^{-m_j}/(1-r)\) and has a corner entry of modulus \(r^{-m_j}\).
The original potential is \(\log r\).
Clipping singular values other than the last ones costs at most \((k_j/n_j)|\log(1-r)|\).
The last ones increase the potential by
\[
             \min(k_j/b_j,1)\,\frac{(\log d_j-\log s_{\min})_+}{m_j}
                     \ \longrightarrow\ p(\log\rho-\log r)_+ ,
\]
where the limit is zero for \(\rho=0\).
For \(r>1\) the lower bound \(r-1\) for every singular value gives vanishing change.
The pointwise limit off these exceptions is precisely the potential of (5), by circular averaging.
The compactness already proved identifies the full local \(L^1\) limit.
In this example even a sublinear rank budget can miss a positive fraction of the limiting circle.

## Current assessment

[Selected decision](#decision-reviewed-two-budgets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:59 |
| status | open |
| reason | Recover a Brown probability by changing a vanishing fraction of directions with vanishing operator norm. Determine the largest possible limiting potential for any two prescribed budgets. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite estimates at one translate and for an averaged test, the maximal subsequential potential and its selection, the recovery criterion and existence with both vanishing budgets, and the repeated shifts. |
| argument | [Argument](#argument) | Simultaneous phase extraction, Gaussian frame minors, compactness of potentials, normalized rank control, diagonal choice of thresholds and the two scales of the shift blocks. |
| dependency | [C947](Yin_C_A0947_v1.md#statement) | Tightness and comparison of subsequential potentials from translated singular convergence. |
| dependency | [C946](Yin_C_A0946_v1.md#decision-reviewed-second-moment-loss) | Brown potential and integrability of a square integrable affiliated input. |
| dependency | [C938](Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) | Almost everywhere injectivity of the limiting translates. |
| dependency | [C944](Yin_C_A0944_v1.md#the-two-classical-limits) | Brown law of the normal target. |
| support | [Sni02](../audits/literature/Sni02/readme.md#yin-on-deterministic-matrix-sequences) | Theorem 7 for small norm selection at a bounded star moment limit and Section 2.6 for comparison of the two shift laws. |

### Decision reviewed-two-budgets

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:05 |
| status | proved |
| reason | The selected minor controls a negative half moment for one random perturbation at every translate. The clipped logarithm determines the largest limiting potential, and a slow choice of both budgets recovers Brown measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite estimates at one translate and for an averaged test, the maximal subsequential potential and its selection, the recovery criterion and existence with both vanishing budgets, and the repeated shifts. |
| argument | [Argument](#argument) | Simultaneous phase extraction, Gaussian frame minors, compactness of potentials, normalized rank control, diagonal choice of thresholds and the two scales of the shift blocks. |
| dependency | [C947](Yin_C_A0947_v1.md#statement) | Tightness and comparison of subsequential potentials from translated singular convergence. |
| dependency | [C946](Yin_C_A0946_v1.md#decision-reviewed-second-moment-loss) | Brown potential and integrability of a square integrable affiliated input. |
| dependency | [C938](Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) | Almost everywhere injectivity of the limiting translates. |
| dependency | [C944](Yin_C_A0944_v1.md#the-two-classical-limits) | Brown law of the normal target. |
| support | [Sni02](../audits/literature/Sni02/readme.md#yin-on-deterministic-matrix-sequences) | Theorem 7 for small norm selection at a bounded star moment limit and Section 2.6 for comparison of the two shift laws. |
| review | [R906](../audits/reviews/Yin_R_A0906_v1.md#finding) | The finite size estimate, determinism and probability statements, compactness, convergence scope, both changing budgets and the phase diagram for shifts. |
