---
author: Yin
---

# The least logarithmic cost of prescribing the limiting eigenvalue law

<a id="statement"></a>
## Positive costs at vanishing relative rank

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider arbitrary changes of vanishing relative rank.
The [logarithmic prescription theorem](Yin_C_A0953_v1.md#statement) characterizes the laws attainable with vanishing logarithmic cost.
We give the whole cost as a function of the desired law, including a version allowing unbounded common tails of the eigenvalues and singular values.

Let \(N\to\infty\) through any sequence of sizes and let \(A_N\) be square matrices of those sizes.
Write \(\sigma_z(D)\) for the singular probability of \(zI-D\), \(\nu_D\) for the eigenvalue probability with algebraic multiplicities, and set
\[
  \ell(D)=\int\log(1+x)\,d\sigma_0(D)(x),\qquad
  H_t(\gamma)=\int\log^+(|w|/t)\,d\gamma(w),\qquad t>0 .
\]
Use \(\log^+0=0\).
Let \(T\) be affiliated to a finite von Neumann algebra with a faithful normal tracial state, \(\ell(T)<\infty\), and \(\mu\) its Brown probability.
Assume
\[
           \sigma_z(A_N)\Rightarrow\sigma_z(T)
                   \quad\text{at zero and at area almost every }z.     \tag{1}
\]
For a probability \(\lambda\) with \(H_1(\lambda)<\infty\) define
\[
  a=a(\lambda,\mu)=\operatorname*{ess\,sup}_{z\in\mathbb C}
                   (U_\lambda(z)-U_\mu(z)),\qquad
  U_\gamma(z)=\int\log|z-w|\,d\gamma(w).                               \tag{2}
\]
Area is used in (2), and \(0\le a\le\infty\).
Consider matrices \(B=B_N\) with
\[
           \operatorname{rank}(B-A_N)=o(N),\qquad
                             \nu_B\Rightarrow\lambda .                \tag{3}
\]
Write
\[
 \begin{split}
      s_N(B)&=H_1(\sigma_0(B))-H_1(\sigma_0(T)),\\
      h_N(B)&=H_1(\nu_B)-H_1(\lambda),\qquad d_N(B)=s_N(B)-h_N(B).
 \end{split}
\]

* Every sequence in (3) has
  \[
            \liminf h_N(B)\ge0,\qquad
            \liminf d_N(B)\ge a,\qquad
            s_N(B)=\ell(B)-\ell(T)+o(1).                              \tag{4}
  \]
  The second inequality holds even if the two individual terms defining \(d_N\) tend to infinity.
* If \(a<\infty\), there is a sequence in (3) with \(h_N(B)\to0,\ s_N(B)\to a\).
  In fact for **every** finite \(d\ge a\) and every prescribed sequence \(t_N\ge0\) of finite numbers, one can attain
  \[
                   h_N(B)=t_N+o(1),\qquad d_N(B)=d+o(1).              \tag{5}
  \]
* If also \(\ell(A_N)\to\ell(T)\), every sequence in (3) satisfies
  \[
                    \limsup_N(s_N(B)-\ell(B-A_N))\le0 .               \tag{6}
  \]
  In (5) one can attain \(\ell(B-A_N)=t_N+d+o(1)\).
  In particular the least limiting cost of the change itself is exactly \(a\).
  A finite cost bound \(b\ge0\) in the sense \(\limsup\ell(B-A_N)\le b\) permits precisely \(a\le b\).
  Probabilities with infinite \(H_1\) cannot be attained under such a finite bound and this extra hypothesis on \(A_N\).

Thus even under (1) alone the least excess of the output singular logarithms is \(a\), as is the least excess after removing the escaping eigenvalue logarithms.
The value \(+\infty\) for an infimum includes the possibility that (3) is empty.
For the original [nested evaluations](Yin_C_F0799_v1.md#statement), use (1) on the probability-one event of [simultaneous singular limits](Yin_C_F0477_v1.md#arrays) under (L-off) and (D-trunc).
This is a deterministic statement on each such path.
The changes need not be Wigner evaluations or measurable choices on the sample space.
For the unmodified path, (4) still bounds each subsequential limit of finite positive logarithmic moment, taking \(B=A_N\) along the subsequence.
The [tail comparison](Yin_C_F0834_v1.md#argument) is the zero excess case of this obstruction.

<a id="lower"></a>
## A lower bound that cancels common escape

The potentials in (2) are locally integrable and finite almost everywhere.
For the Brown probability we use the [logarithmic class and Brown identity](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability)
\[
                     U_\mu(z)=\int\log x\,d\sigma_z(T)(x).
\]
The mean of \(U_\gamma\) on a circle about zero of radius \(r>0\) is \(\log r+H_r(\gamma)\), by the circle mean of each logarithm.
Taking radii going to infinity outside an exceptional null set proves \(a\ge0\).
For finite \(a\), the order \(U_\lambda\le U_\mu+a\) holds everywhere by disk averaging and passage down to the centers.
For this passage the circular averages of a single logarithm about \(z\) are \(\log\max(r,|z-w|)\), decreasing to the logarithm there, and are dominated above for bounded radii by an integrable function of \(w\).
The conclusion includes values \(-\infty\).

By singular interlacing (1) holds also for \(B\).
Lower semicontinuity gives the first assertion of (4), and \(\log(1+x)-\log^+x\) bounded continuous on \([0,\infty)\) gives the last.
The difference
\[
            H_1(\sigma_z(B))-H_1(\sigma_0(B))
              \longrightarrow H_1(\sigma_z(T))-H_1(\sigma_0(T))        \tag{7}
\]
holds for almost every \(z\).
Indeed subtract \(H_R\) from \(H_1\) on both sides to use bounded tests.
For the matrices the difference of the two removed integrals has absolute value at most \(|z|/R\) by the unit Lipschitz estimate for each ordered singular value under scalar shifts.
The limiting singular probabilities have finite logarithms on the positive side by applying this shift comparison first to \(H_1-H_R\) and then taking \(R\to\infty\).

Take any subsequence on which \(d_N\) tends to its lower limit \(d_*\), allowing infinite endpoints.
By the [centered kernel comparison](Yin_C_F0510_v1.md#centering) pass to a further sequence with \(U_{\nu_B}-H_1(\nu_B)\to U_\lambda-H_1(\lambda)\) almost everywhere, using local \(L^1\) convergence and a diagonal choice.
The finite determinant identity gives
\[
 \begin{split}
 U_{\nu_B}(z)-H_1(\nu_B)
    &=H_1(\sigma_z(B))-H_1(\sigma_0(B))
         +H_1(\sigma_0(T))-H_1(\lambda)+d_N(B)\\
    &\hspace{10mm}-\int\log^- x\,d\sigma_z(B)(x).
 \end{split}
\]
If \(d_*=+\infty\) the bound is immediate.
Otherwise (7) and lower semicontinuity of the last integral imply
\(U_\lambda(z)\le U_\mu(z)+d_*\) almost everywhere, excluding \(d_*=-\infty\).
This gives (4).

For any two matrices \(X,Y\) the count of singular values above \(x\) for \(X+Y\) is at most the sum of the two counts above \(x/2\), by intersecting the two subspaces where the respective norms are at most \(x/2\).
Integration against \(dx/x\) gives
\[
                H_R(\sigma_0(X+Y))
           \le H_{R/2}(\sigma_0(X))+H_{R/2}(\sigma_0(Y)).              \tag{8}
\]
When \(\ell(A_N)\to\ell(T)\), use (8) with \(X=A_N,\ Y=B-A_N,\ R\ge2\).
In \(s_N\) the terms for \(H_1-H_R\) cancel up to \(o(1)\) for fixed \(R\).
The first tail in (8) converges to \(H_{R/2}(\sigma_0(T))\) by subtracting a bounded continuous integrand from \(\log(1+x)\).
The other tail is at most \(\ell(Y)\).
Letting \(R\) tend to infinity proves (6).
A bounded cost thus bounds \(H_1(\sigma_0(B))\), hence \(H_1(\nu_B)\) by exterior powers.
This excludes infinite \(H_1\) at the limit even without assuming it finite in advance.

We will also use the consequence
\[
         \ell(X+Y)\le\ell(X)+\ell(Y)+o(1)                             \tag{9}
\]
whenever both ranks are \(o(N)\).
Indeed apply (8) at \(R=2\) and bound the difference of the integrals of \(\log(1+x)\) and \(\log^+(x/2)\) for \(X+Y\) by \((\log 3)\operatorname{rank}(X+Y)/N\).
No bound on either norm is involved.

<a id="interpolation"></a>
## Assigning the roots independently of the eigenvector conditioning

We use the interpolation identity of [Merzel et al., Theorem 1 and Lemma 3](../audits/literature/MMM%2B21/readme.md#yin), as in the [separated assignment](Yin_C_A0951_v1.md#assigning-a-nearby-list-inside-a-separated-block).
The following choice of the row removes the dependence of the estimate on the norm of the matrix and on the dual eigenvectors.

Let \(D\) be \(k\)-square with distinct eigenvalues \(x_i\), and prescribe any \(k\) roots \(y_j\).
Put
\[
      p(z)=\prod_i(z-x_i),\quad q(z)=\prod_j(z-y_j),\qquad
                   c_i=-q(x_i)/p'(x_i).
\]
Choose unit right eigenvectors \(r_i\) and a unit vector \(v\) with \(|v^*r_i|\ge1/(2k)\) for every \(i\).
For \(k\ge2\) take a uniform point on the complex unit sphere.
The squared scalar product with any fixed unit vector is distributed as one exponential variable divided by the sum of \(k\) independent mean-one exponentials, including that variable, by normalizing independent standard circular Gaussians.
Conditioning on the other \(k-1\) exponentials gives probability \(1-(1-t)^{k-1}\le(k-1)t\) below \(0<t<1\).
Take \(t=1/(4k^2)\) and use the union bound.
The choice for \(k=1\) is immediate.
Set
\[
                u=\sum_i\frac{c_i}{v^*r_i}r_i,\qquad
                   \|uv^*\|\le 2k^2\max_i|c_i|.                     \tag{10}
\]
The determinant of \(zI-D-uv^*\) divided by \(p(z)\) is
\(1-v^*(zI-D)^{-1}u=1-\sum_i c_i/(z-x_i)=q(z)/p(z)\), by factoring the determinant and comparing residues and the value at infinity.
In particular for \(g\)-separated inputs and \(|y_j-x_j|\le\epsilon\) the norm in (10) is at most
\[
                        2k^2\epsilon(1+\epsilon/g)^{k-1}.            \tag{11}
\]

<a id="blocks"></a>
## Large blocks and the potential difference

Let \(\rho,\xi\) be compactly supported planar probabilities with bounded area densities and
\[
                         U_\xi\le U_\rho+L,\qquad L\ge0 .
\]
Sample \(k\) independent \(x_i\) of law \(\rho\) and independently \(k\) independent \(y_j\) of law \(\xi\).
For every \(\delta>0\), with probability tending to one,
\[
                 \max_i\frac1k\log|q(x_i)/p'(x_i)|<L+\delta .        \tag{12}
\]
Indeed conditional on \(x_i=x\), the logarithms in the numerator are independent of mean \(U_\xi(x)\), and those in the denominator are independent of mean \(U_\rho(x)\).
Both lists have uniformly bounded fourth moments on the common bounding disk, by bounded densities and local integrability of \(|\log|z||^4\).
The fourth moment of a centered sum of \(k\) or \(k-1\) terms is \(O(k^2)\) by expansion, since only index patterns with every multiplicity at least two contribute.
The missing denominator term changes the normalized mean by \(O(1/k)\).
Markov's inequality and a union bound over the \(k\) centers give (12).
Almost surely all sampled points are distinct.

Consequently, for any fixed \(0<\delta<1\), every sufficiently large fixed \(k\) has the following property.
From a list of length \(M\to\infty\) with empirical probabilities tending weakly to \(\rho\), divide a fraction at least \(1-\delta\) of the list positions into disjoint blocks of length \(k\).
For clarity this is an existence assertion for all sufficiently large \(M\).
Each chosen block has distinct points and admits target roots satisfying (12) and having empirical probability at bounded Lipschitz distance less than \(\delta\) from \(\xi\), with \(H_1\) differing by less than \(\delta\).
We use tests of sup norm and Lipschitz constant at most one.
To see existence, randomly permute the positions and take consecutive blocks, ignoring the final remainder.
Supply independent targets of law \(\xi\) for each block.
For fixed \(k\) the distribution in one block converges to the independent experiment, since sampling with replacement has repeat probability at most \(k(k-1)/(2M)\).
Use the open conditions of distinct points, (12) and the two strict tolerances.
For large \(k\) their probability in the independent experiment exceeds \(1-\delta/3\), by (12) and the law of large numbers on the compact disk, using a finite uniform net for the Lipschitz tests.
The expected discarded fraction is then less than \(\delta\) for all sufficiently large \(M\), including the remainder.
This gives a deterministic choice.

A unitary Schur form can put any such groups into consecutive diagonal blocks, in any prescribed order, by choosing an eigenvector first and continuing on the remaining compression.
Use (10) inside the selected diagonal blocks, retaining all other entries.
Each block costs rank at most one and unnormalized logarithmic cost at most
\[
                \log(1+2k^2 e^{k(L+\delta)})\le k(L+2\delta)           \tag{13}
\]
for sufficiently large \(k\).
Off-diagonal blocks do not affect the new spectrum, and the change is block diagonal in unitary coordinates, so the costs add.

<a id="construction"></a>
## Realizing the minimum on the original sizes

Suppose first \(\ell(A_N)\to\ell(T)\) and \(a<\infty\).
By [the recovery at the matrix sizes](Yin_C_A0952_v1.md#matrix-inputs) there exist \(X_N\) with
\[
  \operatorname{rank}(X_N-A_N)=o(N),\quad\|X_N-A_N\|\to0,\qquad
                   \nu_{X_N}\Rightarrow\mu .
\]
In particular \(\ell(X_N)\to\ell(T)\).
The singular logarithms \(\log^+s\) of \(X_N\) are uniformly integrable by weak convergence and this convergence of means for \(\log(1+s)\).
The eigenvalue logarithms are uniformly integrable as well, since the tail \(H_R\) for the eigenvalues is bounded by the singular tail for every \(R\).
These facts also follow from [the two tail estimates](Yin_C_A0952_v1.md#logarithmic-tails-on-both-laws).

As in [the atomic cancellation](Yin_C_A0951_v1.md#atoms-that-do-not-have-to-move), \(U_\lambda\le U_\mu+a\) implies \(\lambda(\{x\})\ge\mu(\{x\})\) for every \(x\).
Indeed divide the circle means about \(x\) by \(\log r<0\) and send \(r\downarrow0\).
For a probability \(\gamma\) the resulting limit is \(\gamma(\{x\})\), since the ratio for \(\log\max(r,|x-w|)\) tends to the point indicator and is dominated for \(r<e^{-1}\) by \(1+\log^+|x-w|\).
Let \(\alpha\) be the atomic part of \(\mu\), and \(\beta=1-\alpha(\mathbb C)\).
If \(\beta=0\) we have \(\lambda=\mu,\ a=0\), and \(X_N\) attains the minimum.
Otherwise put
\[
     \mu'=(\mu-\alpha)/\beta,\qquad \lambda'=(\lambda-\alpha)/\beta,
                 \qquad U_{\lambda'}\le U_{\mu'}+a/\beta
                    \quad\text{a.e.}                                \tag{14}
\]
by subtracting the finite almost everywhere potential of the common part.

Keep inactive positions of the list of eigenvalues of \(X_N\) whose empirical subprobabilities with weights \(1/N\) converge to \(\alpha\).
To do this, use successively more atoms, disjoint shrinking disks around the finitely many in each stage, and select up to \(\lfloor N\mu(\{x\})\rfloor\) points in each disk.
At fixed stage the asymptotic shortfall divided by \(N\) is zero by weak convergence on open sets.
Increasing the stages sufficiently slowly proves the assertion.
The active list has size \(\beta N+o(N)\) and limiting probability \(\mu'\) after normalization.

Fix an integer \(j\ge2\).
A real orthogonal projection onto a line can be chosen to send \(\mu'\) to a nonatomic probability.
Indeed for two independent samples the points differ almost surely, and a uniformly chosen direction identifies them with probability zero.
Fubini gives a direction for which two projected samples agree with probability zero.
Sort the active list along this direction, divide it into \(j\) consecutive pieces of equal size leaving fewer than \(j\) extra positions, and group corresponding positions across all pieces.
Within each resulting group distances are at least \(g_j>0\) for all sufficiently large \(N\).
Otherwise a shrinking interval along a subsequence would contain a fraction at least \(1/(2j)\) of the active projections by the index spacing.
Tightness bounds its centers along a further subsequence and closed neighborhoods of a limit center would force an atom.

Choose \(0<\epsilon=\epsilon_j\le1/j\) so small that (11) at \(k=j,\ g=g_j\) is at most \(1/j\).
In unitary Schur coordinates for these groups move each active eigenvalue in the groups by a vector from the disk of radius \(\epsilon\), using (11).
The total rank is at most \(N/j\) and the total norm at most \(1/j\).
The old points and the chosen displacements can have empirical joint limit \(\mu'\otimes m_\epsilon\), with \(m_\epsilon\) normalized area on the disk.
For example choose independent marks with this law of displacement.
For any finite list of bounded continuous tests the variances of the averages tend to zero and the expectations have the required limits.
Use a growing finite selection from a countable convergence determining family sufficiently slowly to choose deterministic marks, using tightness of the two coordinates.
The ungrouped active positions may be left fixed.

For this fixed \(\epsilon\), convolution of (14) with \(m_\epsilon\) preserves the upper bound everywhere by local integrability.
For \(\gamma=\mu',\lambda'\) let \(\gamma_R\) be its conditional law on \(|w|\le R\).
Then
\[
                  U_{\gamma_R*m_\epsilon}-U_{\gamma*m_\epsilon}
                          \longrightarrow0
                       \quad\text{uniformly on the plane}.           \tag{15}
\]
In fact \(K_\epsilon(z)=\int\log|z-u|\,dm_\epsilon(u)\) differs from \(\log(1+|z|)\) by a bounded amount for fixed \(\epsilon\), by local integrability and the behavior at infinity.
In integrating against \(\gamma_R-\gamma\) one may subtract \(K_\epsilon(z)\) from \(K_\epsilon(z-w)\).
The resulting absolute value is bounded by \(C_\epsilon+\log(1+|w|)\) by the triangle inequality in both directions.
This bound integrated against the variation of \(\gamma_R-\gamma\) tends to zero, proving (15).

Choose \(R=R_j\ge j\), a continuity radius for both probabilities, large enough that their outside masses are each below \(1/j\) and
\[
       \rho=\mu'_R*m_\epsilon,\qquad \xi=\lambda'_R*m_\epsilon,\qquad
                      U_\xi\le U_\rho+a/\beta+1/j .                  \tag{16}
\]
The two smoothed laws have bounded densities and compact support.
The active positions whose **old** points were inside the disk have empirical probability after the move tending to \(\rho\), by the joint limit and the continuity radius.
Apply [the large block construction](#blocks) to this sublist in a new unitary Schur form of the whole matrix with
\(L=a/\beta+1/j,\ \delta=1/j\) and a sufficiently large fixed \(k=k_j\ge j\).
This second change has rank at most \(N/k\) and normalized cost at most
\[
                  (\beta+o(1))(a/\beta+3/j)                           \tag{17}
\]
as \(N\to\infty\) for fixed \(j\), by (13).

Now let \(j\to\infty\) sufficiently slowly.
More explicitly, take successive size thresholds above which the fixed-stage estimates, including the inactive weak limit and the active proportions, hold within \(1/j\), and take the thresholds strictly increasing and tending to infinity.
The inactive measure tends to \(\alpha\), the unassigned active proportion tends to zero, and the newly assigned roots have total limiting mass \(\beta\) with normalized law tending to \(\lambda'\) by (16) and the block tolerances.
Thus (3) holds.
The total cost \(\ell(B-A_N)\) has upper limit at most \(a\), by (9), (17), and the vanishing norm and relative rank of the preliminary changes.
From (4) and (6) we obtain \(s_N\to a,\ h_N\to0\) and \(\ell(B-A_N)\to a\).

<a id="escape"></a>
## Prescribing both escaping terms

Still under \(\ell(A_N)\to\ell(T)\), choose unitary Schur coordinates of \(A_N\) and reserve the first two positions.
Setting those rows and columns to zero costs rank at most four and vanishing \(\ell\), since \(\log(1+\|A_N\|)=o(N)\) by uniform integrability.
The remaining diagonal block of size \(N-2\) has (1) by rank interlacing and has limiting \(\ell\) equal to \(\ell(T)\) by singular value domination for a compression and uniform integrability.
Apply the minimum construction there.
Use on the reserved summand the matrix
\[
             \begin{pmatrix}
              e^{Nt_N}& e^{N(t_N+d-a)}\\
              0&0
             \end{pmatrix}.                                          \tag{18}
\]
Its contribution to the full empirical \(H_1\) for eigenvalues is \(t_N\), and for singular values is \(t_N+d-a+O(1/N)\) since \(d\ge a\).
The latter estimate holds for \(\ell\) as well.
The other summand contributes its limiting values up to \(o(1)\), since the size factor \((N-2)/N\) multiplies bounded integrals there.
This proves (5) with no upper bound on the growth of \(t_N\).
For the change itself (9) gives an upper bound \(t_N+d+o(1)\), and (6) gives the matching lower bound.

Finally under (1) alone replace the singular values of \(A_N\) above \(R_N\) by \(R_N\), with \(R_N\to\infty\) sufficiently slowly.
This has rank cost \(o(N)\) by tightness.
At each fixed cap the integral of the capped logarithm converges by (1), so the caps can be chosen to give \(\ell\to\ell(T)\) by monotone convergence and a diagonal choice.
All the singular limits of (1) persist by rank interlacing.
Apply the construction to these matrices and use rank subadditivity relative to the original \(A_N\).
This gives (5) for the output excesses in full generality.
The cost of the preliminary capping relative to \(A_N\) need not be small.

## Current assessment

[Selected decision](#decision-least-cost-reviewed)

## Assessment history

### Decision least-cost-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:05 |
| status | open |
| reason | The potential difference is a lower bound even with common escape. Assignment on separated and then smoothed blocks gives a candidate sharp upper bound at the given sizes. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Least cost](#statement) | All three bounds and their attainability for a fixed sequence, and the pathwise scope. |
| argument | [Lower bounds](#lower) | Canceling the escaping terms without individual bounds. |
| argument | [Interpolation](#interpolation) | Rank-one assignment independently of the dual eigenvectors. |
| argument | [Large blocks](#blocks) | Uniform bound on the interpolation coefficients at almost all blocks. |
| argument | [Minimum](#construction) | Two groupings, disk smoothing, finite truncation and the limiting cost. |
| argument | [Escape](#escape) | Exact excesses with arbitrary common escape and reduction to integrable input. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Changes of singular evaluations. |
| support | [logarithmic prescription theorem](Yin_C_A0953_v1.md#statement) | Prior characterization of zero cost. |
| dependency | [nested evaluations](Yin_C_F0799_v1.md#statement) | The nested output conventions. |
| dependency | [simultaneous singular limits](Yin_C_F0477_v1.md#arrays) | Almost sure hypotheses for applying the deterministic result. |
| support | [tail comparison](Yin_C_F0834_v1.md#argument) | Prior zero excess comparison. |
| dependency | [logarithmic class and Brown identity](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability) | Brown identity and logarithmic finiteness. |
| dependency | [centered kernel comparison](Yin_C_F0510_v1.md#centering) | Almost everywhere extraction from local convergence of centered potentials. |
| support | [Merzel et al., Theorem 1 and Lemma 3](../audits/literature/MMM%2B21/readme.md#yin) | Attribution for the rank-one identity and existence for simple spectra. |
| support | [separated assignment](Yin_C_A0951_v1.md#assigning-a-nearby-list-inside-a-separated-block) | Prior separated block estimate and comparison. |
| dependency | [the recovery at the matrix sizes](Yin_C_A0952_v1.md#matrix-inputs) | Choosing a sequence with Brown limit at negligible rank and norm cost. |
| dependency | [the two tail estimates](Yin_C_A0952_v1.md#logarithmic-tails-on-both-laws) | Uniform integrability of both lists. |
| support | [the atomic cancellation](Yin_C_A0951_v1.md#atoms-that-do-not-have-to-move) | Atomic separation extended here by a finite additive constant. |

### Decision least-cost-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:10 |
| status | proved |
| reason | Independent review verifies the sharp bounds, conditioning-free assignment, approximation at all given sizes and arbitrary common escape. The cost of the change itself uses convergence of the input logarithmic moment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Least cost](#statement) | All three bounds and their attainability for a fixed sequence, and the pathwise scope. |
| argument | [Lower bounds](#lower) | Canceling the escaping terms without individual bounds. |
| argument | [Interpolation](#interpolation) | Rank-one assignment independently of the dual eigenvectors. |
| argument | [Large blocks](#blocks) | Uniform bound on the interpolation coefficients at almost all blocks. |
| argument | [Minimum](#construction) | Two groupings, disk smoothing, finite truncation and the limiting cost. |
| argument | [Escape](#escape) | Exact excesses with arbitrary common escape and reduction to integrable input. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Changes of singular evaluations. |
| support | [logarithmic prescription theorem](Yin_C_A0953_v1.md#statement) | Prior characterization of zero cost. |
| dependency | [nested evaluations](Yin_C_F0799_v1.md#statement) | The nested output conventions. |
| dependency | [simultaneous singular limits](Yin_C_F0477_v1.md#arrays) | Almost sure hypotheses for applying the deterministic result. |
| support | [tail comparison](Yin_C_F0834_v1.md#argument) | Prior zero excess comparison. |
| dependency | [logarithmic class and Brown identity](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability) | Brown identity and logarithmic finiteness. |
| dependency | [centered kernel comparison](Yin_C_F0510_v1.md#centering) | Almost everywhere extraction from local convergence of centered potentials. |
| support | [Merzel et al., Theorem 1 and Lemma 3](../audits/literature/MMM%2B21/readme.md#yin) | Attribution for the rank-one identity and existence for simple spectra. |
| support | [separated assignment](Yin_C_A0951_v1.md#assigning-a-nearby-list-inside-a-separated-block) | Prior separated block estimate and comparison. |
| dependency | [the recovery at the matrix sizes](Yin_C_A0952_v1.md#matrix-inputs) | Choosing a sequence with Brown limit at negligible rank and norm cost. |
| dependency | [the two tail estimates](Yin_C_A0952_v1.md#logarithmic-tails-on-both-laws) | Uniform integrability of both lists. |
| support | [the atomic cancellation](Yin_C_A0951_v1.md#atoms-that-do-not-have-to-move) | Atomic separation extended here by a finite additive constant. |
| review | [Independent review](../audits/reviews/Yin_R_F0840_v1.md#finding) | Independent review of the least logarithmic cost, rank-one interpolation, grouping on the given sizes, sharp excesses and sample path application. |
