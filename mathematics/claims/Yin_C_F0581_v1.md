---
author: Yin
---

# Exact growth envelopes under second moments

<a id="statement"></a>
## Polynomial degree and the endpoint under arbitrary couplings

Let \(P\) be a fixed \(m\)-square matrix polynomial in selfadjoint letters of degree at most \(k\ge1\).
Write \(\nu_n\) for the empirical eigenvalue probability counting algebraic multiplicities of \(P(W)\) and \(\mu\) for its free Brown limit, using free standard semicirculars and the normalized matrix trace.
Consider either the [fixed finite-variance Wigner laws](Yin_C_F0394_v3.md#statement) or the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), with **bounded average raw diagonal second moment** in each color.
Allow arbitrary coupling of sizes.
For the almost-sure statements with triangular arrays assume almost-sure weak convergence in the coupling being tested.
The [weak limit in probability](Yin_C_F0418_v6.md#statement) needs no such premise since the diagonal bound implies (D-trunc).
Under fixed laws the polynomial realization is everywhere exact and the almost-sure weak limit holds.

Fix a continuous nondecreasing \(B:[0,\infty)\to[0,\infty)\) and use every continuous real \(f\) with \(|f(z)|\le C_f(1+B(|z|))\).
Write \(I_n(f)=\int f\,d(\nu_n-\mu)\).
For the [unbounded test question](../tasks/Yin_T_F0012_v4.md#axis-c-modes) the following are exact guarantees over these polynomials and the stated laws.

| Conclusion | Fixed laws | Triangular arrays |
| --- | --- | --- |
| \(I_n(f)\to0\) almost surely on one event for the whole class | \(B(t)=O(t^{1/k})\) | \(\displaystyle\int_1^\infty B(t)^2t^{-1-2/k}\,dt<\infty\) |
| Convergence in probability or against the mean measures | \(B(t)=O(t^{2/k})\) | \(B(t)=O(t^{2/k})\) |
| \(\mathbb E|I_n(f)|^r\to0\), \(r>0\) | \(B(t)^{\max(1,r)}=O(t^{2/k})\) | \(B(t)^{\max(1,r)}=O(t^{2/k})\) |

The conditions are also exact for each fixed polynomial for which the coefficient of some word \(x_j^k\) has a nonzero eigenvalue.
In particular \(x_1^k\) suffices for sharpness over the entire degree class.
Every necessity assertion uses the single radial test \(B(|z|)\) on inputs with almost-sure weak convergence and zero diagonals.
We make no assertion of necessity for each other polynomial of degree \(k\).
For example the [characteristic exponent of one affine form](Yin_C_F0467_v1.md#statement) can be smaller than the entry degree.

The almost-sure distinction for an envelope equal at infinity to \(t^{1/k}/(\log t)^\lambda\) occurs between \(\lambda\ge0\) for fixed laws and \(\lambda>1/2\) for the triangular guarantee.
For the pure power this recovers the different endpoints of the [power estimates](Yin_C_F0393_v1.md#statement).
Those estimates already imply all sufficiency assertions except the almost-sure triangular integral and the higher moments in the last row.
For \(r>1\) use the vanishing mean tails of order \(2/k\) there and Jensen on the tail integral with \(|f|^r\), then bounded continuous cutoffs and weak convergence in probability.
For \(r\le1\) absolute mean suffices.

<a id="argument"></a>
## A majorant for the entries and the eigenvalues

After changing variables \(t=u^k\), the integral condition is equivalent to
\[
           \int_1^\infty B(u^k)^2u^{-3}\,du<\infty,
       \qquad\text{or}\qquad
           \sum_{j\ge0}2^{-2j}B(2^{k(j+1)})^2<\infty ,                \tag{1}
\]
by monotonicity on dyadic intervals.
Use
\[
      A(u)=\sum_{j\ge0} B(2^{k(j+1)})
                    \min\big((u/2^j)^{1/2},(u/2^j)^{3/2}\big),
                          \qquad u\ge0 .
\]
The series converges locally uniformly by (1).
It majorizes \(B(u^k)\) for \(u\ge1\) by using the summand at the lower end of that dyadic interval.
For \(c\ge1\) we have
\[
                    c^{1/2} A(u)\le A(cu)\le c^{3/2}A(u).              \tag{2}
\]
Also \(A(\sqrt v)\) is concave in \(v\ge0\), since each summand is a minimum of two concave functions with a nonnegative multiplier.
It vanishes at zero and is subadditive there and on the positive half-line by concavity.
At dyadic arguments
\[
         2^{-l}A(2^l)=\sum_{j\ge0}
                 2^{-j}B(2^{k(j+1)})\,2^{-|j-l|/2}.
\]
The right side is square summable in \(l\ge0\), by the triangle inequality for translated square summable sequences and the summability of the geometric weights.
Thus
\[
                  \sum_{j\ge0}2^{-2j}A(2^{j+1})^2<\infty,\qquad
                             A(u)=O(u)\quad(u\ge1).                    \tag{3}
\]

<a id="entries"></a>
## The independent large entries

For one color write \(Y\) for each independent normalized upper or diagonal entry with weight \(h=2\) or \(1\), respectively.
The variance assumptions and (L-off) give
\[
            \sum_Y h\mathbb E |Y|^2=O(n),\qquad
            \sum_Y h\mathbb E |Y|^2\mathbf1_{\{|Y|>1\}}=o(n) .
\]
The entire normalized diagonal squared sum has expectation \(O(1)\).
Let \(V_Y=h A(|Y|)\mathbf1_{\{|Y|>1\}}\) and \(A_j=2A(2^{j+1})\).
The mean of \(n^{-1}\sum V_Y\) vanishes by (3), and its summands before division have total second moment \(O(n)\).
Summed over all large sizes, the union bound on any \(V_Y>n\) is at most
\[
                     C\sum_{j\ge0}2^{-2j}\sum_{n<A_j}n<\infty,
\]
by counting entries with \(2^j<|Y|\le2^{j+1}\) and using (3).
For \(V'_Y=\min(V_Y,n)\), the fourth centered moment satisfies
\[
   \mathbb E\left|\frac1n\sum_Y(V'_Y-\mathbb E V'_Y)\right|^4
        \le \frac C{n^2}+\frac C{n^3}
                     \sum_{j\ge0}2^{-2j}\min(n,A_j)^4 .
\]
Indeed the paired indices in the expansion are bounded by the squared total second moment, and single indices by the same dyadic count.
Splitting the sum at \(A_j\) gives \(\sum_n n^{-3}\min(n,A_j)^4\le C A_j^2\).
By (3), Markov and Borel–Cantelli we obtain \(n^{-1}\sum V_Y\to0\) almost surely for any coupling.

Use the [entry decomposition](Yin_C_F0393_v1.md#paths) at modulus one.
For the matrix \(H\) of large entries, Jensen applied to the diagonal of \(HH^*\) in an eigenbasis gives
\[
          \sum_i A(s_i(H))
             \le\sum_i A\left(\sqrt{\sum_j |H_{ij}|^2}\right)
             \le\sum_Y V_Y .
\]
The last step uses subadditivity in the squared argument.
The remaining matrix has bounded normalized squared Hilbert–Schmidt norm almost surely eventually by the cited independent bounded-entry estimate.
Since \(A(u)=O(u)\) at infinity, its singular list has vanishing tails in the averages of \(A\).
Using \(s_{2i-1}^\downarrow(B+C)\le s_i^\downarrow(B)+s_i^\downarrow(C)\) and (2) gives the same tail property for the original input.
Here vanishing tails mean that the upper limit in \(n\) of the average above a cutoff tends to zero as the cutoff grows.
Take the common event for all colors.

<a id="eigenvalues"></a>
## Passing to polynomial outputs

The [rank truncation estimate](Yin_C_F0393_v1.md#proof) bounds successive groups of fixed size of the descending singular values of \(P(W)\) by \(C t_i^k\), where \(t_i\) is the maximum of one and all \(i\)-th descending input singular values.
Thus the output singular values \(s\) have vanishing tails in the averages of \(A(s^{1/k})\), by (2).
Define the nonnegative convex function
\[
                             G(y)=\int_0^y A(e^{x/k})\,dx,\qquad y\ge0 .
\]
By (2), \(G(y)\le 2k A(e^{y/k})\), and \(G(y)\ge c_k A(e^{y/k})\) for \(y\ge1\) by using the last unit interval.
For \(y\ge1\) this gives \(B(e^y)\le c_k^{-1}G(y)\).

Write \(z_i,x_i\) for the descending positive logarithms of absolute eigenvalues and singular values of the output.
By exterior powers \(\sum_{i\le j}z_i\le\sum_{i\le j}x_i\) for every \(j\), using only the positive terms on the left.
Maximizing after subtracting \(jt\) gives the same inequality for sums over all indices of the hinges \((z_i-t)_+\) and \((x_i-t)_+\), \(t\ge0\).
Use nonnegative linear combinations of hinges and piecewise linear interpolation on an interval containing both finite lists.
This gives
\[
                       \sum_i(G(z_i)-G(K))_+
                                  \le\sum_{x_i>K}G(x_i) .
\]
For \(B\) nontrivial, \(G\) is unbounded, so for a sufficiently high threshold \(K'\ge1\) with \(G(K')\ge2G(K)\), this proves vanishing tails of the averages of \(B(|\lambda|)\) over the absolute eigenvalues \(|\lambda|>e^{K'}\).
The zero function needs no tail argument.
Together with the assumed weak convergence this proves the triangular almost-sure guarantee on one event for all tests in the class.

<a id="edge"></a>
## Detecting one large edge in a matrix polynomial

We now prove necessity under the nonzero eigenvalue hypothesis on the coefficient \(D\) of \(x_j^k\).
Take all raw diagonals zero and in all other colors independent unit raw variables uniform on \(\{1,-1,\mathrm i,-\mathrm i\}\).
In color \(j\) use the centered raw laws specified below.
Each has variance one and pseudovariance of modulus at most \(1/2\).
Consequently in the triangular cases the [all-index comparison for separated blocks](Yin_C_F0571_v1.md#assembly) gives the weak premise for every polynomial.
Indeed each active color contributes at least \((1-1/n)/2\) in the phase distance.
All examples use independent sizes.

There are constants \(c,\delta>0\), depending only on the polynomial, such that if one normalized entry in color \(j\) has real value \(\pm A\), \(A\to\infty\), and after removing it and its reflection all the input norms are at most \(\delta A\), then the spectral radius of \(P(W)\) is at least \(cA^k\) for large \(A\).
To see this scale by \(A^{-k}\).
The term from this edge alone is, up to tensor order, the product tensor of \(D\) with the \(k\)-th power of a signed interchange on two coordinates, extended by zero.
Its spectrum contains a nonzero eigenvalue, and up to unitary equivalence the matrix is a fixed finite block plus zeros.
A small circle enclosing one such eigenvalue and separated from zero and all other distinct eigenvalues has a uniform resolvent bound independent of \(n\), for each of the two signs.
The remaining terms have norm at most \(C_P(\delta+A^{-1})\) for \(\delta\le1\) by expanding the fixed words.
Take \(\delta\) small enough.
The resolvent bound keeps the circle free of spectrum throughout the linear homotopy adding the remainder, so the enclosed count stays positive by continuity of roots.
This proves the assertion even for nondiagonalizable \(D\).

We will use the following elementary norm estimate.
If all independent raw upper entries have symmetric laws supported in modulus at most \(K\), with zero diagonal, the normalized Hermitian matrix has norm at most \(C K\) outside probability \(e^{-c' n}\) for absolute constants, allowing some entries fixed at zero.
For each fixed unit vector \(u\) the quadratic form is a sum of independent symmetric real variables bounded by \(2K|u_i u_l|/\sqrt n\) over \(i<l\).
The sum of squared bounds is at most \(2K^2/n\), so use \(\cosh t\le e^{t^2/2}\) and exponential Markov.
A \(1/4\)-net of at most \(9^{2n}\) points, by packing, detects at least half the norm.
A sufficiently large fixed \(C\) gives the assertion by a union bound.

<a id="triangular"></a>
## Divergence at the triangular endpoint

If (1) fails, \(A\mapsto F(A)=B(cA^k)\) has
\(\int_1^\infty F(A)^2 A^{-3}\,dA=\infty\), by a constant rescaling.
Take a constant \(C_0>m(1+\int B(|z|)\,d\mu(z))\) and set
\[
            t_n=\inf\{A\ge1:F(A)\ge C_0 n\},\qquad
                          a_n=\max(t_n,n^{3/4}).
\]
Then \(\sum_n n/t_n^2=\infty\), since
\[
               \sum_n n/t_n^2
                  =2\int_1^\infty A^{-3}\sum_{n\le F(A)/C_0} n\,dA .
\]
Also \(\sum_n n/a_n^2=\infty\).
Indeed if \(t_n<n^{3/4}\) infinitely often, at each such \(n\) every \(l\) between \(n/2\) and \(n\) has \(a_l\le n^{3/4}\), proving divergence already on those intervals.
Otherwise the sequences eventually agree.

Choose \(0<\eta_n\le1/4\) tending to zero so slowly that
\(\sum_n\eta_n\min(1,n/a_n^2)=\infty\).
Use successive finite blocks of unweighted sum at least one with multiplier \(1/(4l)\) on block \(l\).
In color \(j\) of the polynomial use independently at each edge a symmetric real raw spike of modulus \(\sqrt n\,a_n\) with probability
\[
                  p_n=\frac{\eta_n}{n^2}\min(1,n/a_n^2).
\]
For the remaining probability use the four phases above with modulus \(\sqrt{(1-p_n n a_n^2)/(1-p_n)}\).
The variance contribution of the spikes is at most \(\eta_n\), proving (L-off), exact unit second moment and the stated pseudovariance bound.
The probability of exactly one spike is bounded below by \(c_1 n^2 p_n\) for large \(n\), by the binomial formula.
Conditioning on its location, all remaining terms have the bounded norm estimate with fixed \(K\).
Hence infinitely often almost surely the output has an eigenvalue contributing at least \(C_0/m\) to the radial average.
This disproves convergence.

<a id="fixed"></a>
## One fixed law on a sequence of scales

For the other necessities use a single fixed raw law, which also satisfies the triangular assumptions.
In the marked color assign probability \(p_i\) to a symmetric real spike of modulus \(A_i\sqrt{n_i}\) for each index \(i\), taking the remaining mass uniformly on the four phases with common modulus chosen to give variance one.
In the constructions below
\[
                   \sum_i p_i<1/2,\qquad
                   \sum_i p_i n_i A_i^2<1/2 ,
\]
so the remaining modulus is at most two and the pseudovariance condition holds.
All sizes \(n_i\) are integers, growing at least by a factor four.
Choose \(A_i\) increasing with
\[
                A_i\ge i(2+\max_{\ell<i} A_\ell\sqrt{n_\ell}),
\]
using zero as the empty maximum.
In all cases arrange \(\sum_{\ell\ge i}p_\ell\le C/n_i^2\) by the displayed choices below and geometric separation of the sizes.

For \(n_i\le n\le2n_i\) the event that exactly one upper entry has label \(i\) and no other entry has a label at least \(i\) has probability at least \(c_2 n_i^2 p_i\) for a fixed \(c_2>0\).
Indeed use the binomial expression with the probability of avoiding all these labels on every other edge.
Conditional on its position the remaining marked-color law is symmetric and bounded by \(2+\max_{\ell<i} A_\ell\sqrt{n_\ell}\) in raw units.
The other colors are bounded as well.
By the norm estimate the probability of a large output eigenvalue with the same lower bound up to a constant is retained for large \(i\), with normalized spike at least \(A_i/\sqrt2\).
Set \(F_0(A)=B(c 2^{-k/2} A^k)\).
Thus the radial statistic is at least \(F_0(A_i)/(2m n_i)\) on events of probability at least \(c_3 n_i^2 p_i\).

* If the fixed-law almost-sure bound fails, \(F_0(A)/A\) is unbounded at infinity.
  Choose \(A_i\) so large and then \(n_i=\lfloor F_0(A_i)/(4C_0)\rfloor\) so that \(A_i/n_i\le2^{-i-4}\), with \(C_0\) as above.
  Take \(p_i=n_i^{-3}\).
  The variance cost is summable below \(1/2\), and summing the lower probability over the disjoint size intervals diverges.
  Independent sizes give almost-sure failure.
* If the probability or mean bound fails, \(F_0(A)/A^2\) is unbounded.
  Use \(n_i=\lceil 2^{i+5} A_i^2\rceil\) and choose \(A_i\) so that \(F_0(A_i)/n_i\ge i\).
  Take \(p_i=n_i^{-2}\).
  The radial integral exceeds a diverging threshold on events of probability bounded below, giving all the failures in probability, mean and positive error moments.
* Finally for \(r>1\) if \(F_0(A)^r/A^2\) is unbounded, choose the next size \(n_i\) first, and then \(A_i\) so large that \(A_i^2\ge n_i\) and
\[
           2^{-i-5} n_i^{1-r} F_0(A_i)^r/A_i^2\ge i .
\]
  Take \(p_i=2^{-i-5}/(n_i A_i^2)\).
  The variance cost is at most \(2^{-i-5}\) per level.
  The event lower bound at \(n_i\) gives divergence of the \(r\)-th absolute error moments, since \(F_0(A_i)/n_i\to\infty\) by this inequality and \(A_i^2\ge n_i\).

Every recursive choice can take \(n_i\) sufficiently large for the size separation and total probability bounds.
The nonnegative mean lower bounds allow infinite expectations.
This proves all the sharpness statements.

## Current assessment

[Selected decision](#decision-growth-reviewed)

## Assessment history

### Decision growth-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:31 |
| status | open |
| reason | A dyadic majorant controls both large entries and logarithmic eigenvalue tails. The proposed endpoint and the separate fixed-law counterexamples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact growth classes](#statement) | All stated polynomial, coupling and growth guarantees as well as sharpness under the pure leading coefficient condition. |
| argument | [Majorant](#argument) | Whole argument beginning with the comparison on dyadic scales. |
| support | [Independent entries](#entries) | Capped fourth moment and concave transfer to input singular values. |
| support | [Eigenvalues](#eigenvalues) | Exterior powers and the convex majorant in log radius. |
| support | [One large entry](#edge) | Matrix-valued detection of a spike and the norm control. |
| support | [Triangular examples](#triangular) | Infinite occurrence at divergent integral. |
| support | [Fixed examples](#fixed) | A single finite-variance law for each remaining sharpness assertion. |
| dependency | [fixed finite-variance Wigner laws](Yin_C_F0394_v3.md#statement) | Fixed model and all-size polynomial weak convergence. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent arrays, centering and (L-off). |
| dependency | [weak limit in probability](Yin_C_F0418_v6.md#statement) | Unconditional weak convergence in probability. |
| support | [unbounded test question](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Test growth problem. |
| dependency | [characteristic exponent of one affine form](Yin_C_F0467_v1.md#statement) | Possible smaller exponents for fixed matrix polynomials. |
| dependency | [power estimates](Yin_C_F0393_v1.md#statement) | First powers under fixed laws and mean second powers under both models. |
| dependency | [entry decomposition](Yin_C_F0393_v1.md#paths) | Bounded part and diagonal contribution. |
| dependency | [rank truncation estimate](Yin_C_F0393_v1.md#proof) | Transfer from inputs to fixed polynomial singular values. |
| dependency | [all-index comparison for separated blocks](Yin_C_F0571_v1.md#assembly) | Examples with centered, nonaligned upper laws. |

### Decision growth-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:47 |
| status | proved |
| reason | The dyadic majorant gives summable array tails independently of cross-size coupling, and the separated one-edge examples verify sharpness in the stated scope. Independent review confirms the moment and weak convergence hypotheses in each row. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact growth classes](#statement) | All stated polynomial, coupling and growth guarantees as well as sharpness under the pure leading coefficient condition. |
| argument | [Majorant](#argument) | Whole argument beginning with the comparison on dyadic scales. |
| support | [Independent entries](#entries) | Capped fourth moment and concave transfer to input singular values. |
| support | [Eigenvalues](#eigenvalues) | Exterior powers and the convex majorant in log radius. |
| support | [One large entry](#edge) | Matrix-valued detection of a spike and the norm control. |
| support | [Triangular examples](#triangular) | Infinite occurrence at divergent integral. |
| support | [Fixed examples](#fixed) | A single finite-variance law for each remaining sharpness assertion. |
| dependency | [fixed finite-variance Wigner laws](Yin_C_F0394_v3.md#statement) | Fixed model and all-size polynomial weak convergence. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent arrays, centering and (L-off). |
| dependency | [weak limit in probability](Yin_C_F0418_v6.md#statement) | Unconditional weak convergence in probability. |
| support | [unbounded test question](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Test growth problem. |
| dependency | [characteristic exponent of one affine form](Yin_C_F0467_v1.md#statement) | Possible smaller exponents for fixed matrix polynomials. |
| dependency | [power estimates](Yin_C_F0393_v1.md#statement) | First powers under fixed laws and mean second powers under both models. |
| dependency | [entry decomposition](Yin_C_F0393_v1.md#paths) | Bounded part and diagonal contribution. |
| dependency | [rank truncation estimate](Yin_C_F0393_v1.md#proof) | Transfer from inputs to fixed polynomial singular values. |
| dependency | [all-index comparison for separated blocks](Yin_C_F0571_v1.md#assembly) | Examples with centered, nonaligned upper laws. |
| review | [Independent review](../audits/reviews/Yin_R_F0584_v1.md#finding) | Independent review of growth envelopes, moment modes and sharp examples for Wigner polynomials. |
