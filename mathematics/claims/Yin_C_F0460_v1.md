---
author: Yin
---

# Independent additive noise with an unbounded limiting deformation

<a id="statement"></a>
## A comparison using only the excess of the positive singular logs

Use the [zero-diagonal noise](Yin_C_F0456_v1.md#statement) \(Z=\sum c_j W_j^\circ\), with (L-off), centered strict upper entries of second absolute moment \(1/n\) and \(\sum |c_j|^2=1\).
Let \(B_n\) be any \(n\)-square matrix independent of the strict uppers of those colors.
Write \(\nu_n\) for its singular probability, \(J^+(B_n)=\sum_i\log^+s_i(B_n)\).
Assume almost surely
\[
      \nu_n\Rightarrow\nu,\qquad
      \ell_\nu=\int\log^+(s)\,d\nu(s)<\infty,\qquad
                         n^{-1}J^+(B_n)=o(\log n)                       \tag{1}
\]
for a deterministic probability \(\nu\) on \([0,\infty)\), allowed unbounded support.
Use any coupling satisfying these assumptions.
For \(X=Z+B_n\), write \(U_n,T_{n,b_0}\) for the [unadjusted potential and clipped singular test](Yin_C_F0459_v1.md#statement).
Put \(d_n=(n^{-1}J^+(B_n)-\ell_\nu)^+\).
Then almost surely on every fixed finite disk \(D_R\) centered at zero,
\[
          \lim_{b_0\to\infty}\limsup_n
                 \inf_{0\le c\le d_n}
                \|U_n-c-T_{n,b_0}\|_{L^1(D_R)}=0 .                     \tag{2}
\]
This permits a bulk singular law with no positive power moment.
It addresses [affiliated deformations](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

<a id="transfer"></a>
## Consequences of a singular comparison at planar levels

Suppose also that on one probability-one event, at almost every \(z\) the singular probabilities of \(X-zI\) tend weakly to \(\sigma_z\), the spectral probability of \(|x-z|\) at an operator \(x\) in a finite tracial algebra.
We allow \(x\) affiliated, with \(\tau\log^+|x|<\infty\).
Use the Brown probability \(\mu\) with finite positive log moment and potential \(U(z)=\tau\log|x-z|\) almost everywhere.
Then for the eigenvalue probabilities \(\mu_n\) of \(X\), including algebraic multiplicities, almost surely
\[
 \begin{split}
         &\mu_n\Rightarrow\mu,\qquad
        r_n=\ell(\mu_n)-\ell(\mu),\quad
        \ell(\lambda)=\int\log^+|y|\,d\lambda(y),\\
         &\operatorname{dist}(r_n,[0,d_n])\longrightarrow0,\qquad
                    U_n-r_n\longrightarrow U\quad\text{in }L^p_{\rm loc}
                                             \quad(1\le p<\infty).
 \end{split}                                                           \tag{3}
\]
The mean measures converge weakly, and each centered potential error in any of these disk norms tends to zero in every positive finite moment.
Unadjusted convergence in any one such norm is equivalent to \(r_n\to0\), whether almost surely, in probability or in any specified positive finite moment.

<a id="proof"></a>
## One slowly increasing cutoff and several fixed cutoffs

Choose increasing continuity points \(C_j>1\) of \(\nu\) going to infinity.
At each size choose the largest \(j\le n\) with \(C_j\le n\) and
\[
                \left|\int_{[0,C_j]}\log^+(s)\,d(\nu_n-\nu)(s)\right|
                                                      \le 1/j.
\]
Write \(B_n=A+L\) by putting in \(A\) the singular directions with singular values at most this cutoff and in \(L\) the rest.
Use \(A=0\) if there is no choice.
These choices use only the frozen matrix.

Almost surely \(j\) tends to infinity by the convergence at each fixed continuity point.
Hence
\[
      \|A\|\le n,\quad \operatorname{rank} L=o(n),\quad
       J^+(A)/n\to\ell_\nu,\qquad J^+(L)/n=d_n+o(1).
\]
The singular probabilities of \(A\) tend weakly to \(\nu\) by the rank bound.
Consequently the list of \(\log(1+s_i(A))\) is asymptotically uniformly integrable, using the bounded continuous difference from \(\log^+\) and convergence of the means.
Take a fixed \(M_0>1+\ell_\nu\).
For all probability estimates condition on the frozen matrices.
Require \(J^+(A)\le M_0 n,\ \|A\|\le n\), and allow any deterministic sequence \(\operatorname{rank} L=o(n)\).

In the proof of (2) it is essential that the extra dimensions allowed in the exterior equation are chosen before the size of the support being tested.
For each fixed \(C>1\) we have
\[
             A=A_C+L_C,\qquad \|A_C\|\le C,\qquad
                         \operatorname{rank}L_C\le (M_0/\log C)n .      \tag{4}
\]
This splitting again uses the singular decomposition.
It may be chosen differently in different estimates without changing \(X\) or the sites tested on it.

<a id="sites"></a>
## Uniform estimates on the ordinary square

We verify the [deformation site conclusions](Yin_C_F0457_v1.md#statement) with these data.
For the [exterior construction](Yin_C_F0457_v1.md#proof), (2) there is still used with \(Y=Z+A\), and arbitrary output columns in \(\mathcal L=\operatorname{ran} L\).
To prove a given range it is sufficient to have that inequality with \(Y_C=Z+A_C\) and arbitrary output columns in
\(\operatorname{ran} L+\operatorname{ran} L_C\).
Indeed for every proposed \(U\) we may use the additional output \(L_C U\).
Use the transpose of the splitting in its other orientation.

In the first range with reserved fraction \(\sigma\), replace the condition on the extra dimension by at most \(\rho_\sigma n\), with \(\rho_\sigma>0\) sufficiently small depending on \(\sigma\) alone.
In fact the copied row count uses at most \(2(6\theta+\rho_\sigma)n\) real variables and a fixed multiple of \(n\) tests.
Together with the choices of support the logarithm of the pattern bound is
\[
            O\big((\theta+\rho_\sigma)\log(1/(\theta+\rho_\sigma))\big)n .
\]
As in that proof the exponential gain is \(c'\sigma n\) in the logarithm.
Take \(\rho_\sigma\) first, then \(C=C(\sigma)\) in (4) so large that \(M_0/\log C\le\rho_\sigma/2\), requiring also \(\operatorname{rank}L\le \rho_\sigma n/2\).
The row probabilities are uniform in the translations by \(A_C\) and the extra output.
The leakage step costs only a fixed constant depending on \(\sigma,C(\sigma)\), so the final \(c_\sigma>0\) can still be chosen independently of \(\theta\).
In particular we can then take \(\theta(1+c_\sigma^{-1})\) arbitrarily small.
The greedy construction is valid with this splitting, or choose the first set satisfying the resulting inequality with the original \(Y,\mathcal L\).
Its test uses only the reserved edges.

In the second range use a small absolute fraction \(\rho_*\), then \(C_*\) fixed by \(M_0/\log C_*\le\rho_*/2\).
Here the pattern bound has \(\xi_*+\rho_*\) in place of \(\theta+\rho_\sigma\) and beats the same cost by a fixed positive exponent for sufficiently small \(\rho_*,\xi_*\), independently of both reserved fractions.
This range thus still gives a fixed \(c_*>0\) and holds for the already chosen \(T\), since the argument is simultaneous in the support.
The same reasoning applies to the estimate on all output rows for reduction of varying axes.

Use the [schedule and force projections](Yin_C_F0457_v1.md#schedule) with the additional requirements \(\operatorname{rank}L/n\le\min(\rho_\sigma,\rho_*)/2\) at the step under consideration.
Every fixed step is still available eventually.
Keep \(\mathcal L\) itself in the force projection, using \(\|Y\|\le n^2+n\) on the same norm test on \(Z\).
Likewise the [reduction of varying exceptions](Yin_C_F0457_v1.md#axes) only projects off the restriction of \(\mathcal L\), using the resulting exterior inequality for the original \(Y\).
The cost of the inverse step uses only \(\|Y\|\le n^3\).

For [trimming and restoration](Yin_C_F0457_v1.md#normalization) use both exterior ranges on the same lifted inputs.
For its spread step the erasure and dimension allowance in the [shifted spread estimate](Yin_C_F0456_v1.md#proof) is independent of the norm bound on the frozen matrix.
Indeed \(\beta,\gamma,\delta,\eta,\tau\) of that proof are chosen using only the requested exceptional fraction and the translated rectangle test.
Take the cutoff in (4) large enough for \(\operatorname{ran} L+\operatorname{ran} L_C\) to fit that allowance eventually, and then use the spread estimate with \(A_C\).
The residual on the retained rows differs by precisely the allowed range term, even on unbounded inputs.
The choices of trimming and cap use the fixed second-range constant as before.
All subsequent steps to the integrated tail use only these estimates and the independent row test, since the entire drift is frozen.
Thus the same probability bounds hold with the same order of choices, including for Borel choices of the spectral parameters allowed in the original estimates.
Only the stated disk norm condition for integration of the exceptional area remains to be checked.

<a id="logs"></a>
## The constant and the exceptional levels

Use the [ordinary log comparison](Yin_C_F0459_v1.md#proof) with \(A,L\) from the first splitting.
In place of the half-power bound on \(Z+A\) use asymptotic uniform integrability of the list \(\log(1+s_i(Z+A))\).
It follows from the input half-power bound for \(Z\) and the same logarithmic property for \(A\), by
\(s^\downarrow_{2i-1}(Z+A)\le s^\downarrow_i(Z)+s^\downarrow_i(A)\)
and grouping consecutive pairs.
It applies uniformly also to restrictions and bounded shifts.
This still implies an \(O(n)\) bound for the log sum and \(o(n)\) over any \(o(n)\) singular directions.
Thus the [perturbation bound (7)](Yin_C_F0398_v2.md#proof) gives exactly the same comparisons for the positive logs and all the bordered polynomials, since the latter errors are fixed sums of restrictions and bounded shifts.
In particular \(J^+(X-zI)\le J^+(L)+O_R(n)\) uniformly, so monicity gives the disk \(L^2\) bound (3) of the comparison and permits the integrated tail conclusion.
The remaining positive tail after the first \(k\) terms there uses just the stated uniform integrability.
The logarithmic bound also puts the bottom \(m+1\) singular values of \(S\) below a common pathwise constant by rank interlacing at \(k=o(n)\), for \(m=\lceil(\log n)^6\rceil\).
Thus the [mesh and second-loss proof](Yin_C_F0459_v1.md#mesh) still applies.
It uses the sites and tests already verified and only the conditional product law for the unchanged interior edges.

For the [isolated first loss](Yin_C_F0459_v1.md#isolated), use one more fixed cutoff.
The [phase exclusion](Yin_C_F0458_v2.md#proof) chooses its deletion and rank allowance \(\delta\) from the noise rectangle test alone, independently of the drift bound, so choose \(C\) in (4) with \(M_0/\log C<\delta/2\).
Use \(A_C,L+L_C\) as the two drift terms solely in that exclusion.
They give the same \(X\) and therefore the same two residuals after lifting.
The phase test still removes only a set of prescribed small area before the noise is sampled.
All other uses of the data in the isolated proof are the conditional mark representation, the force and spread estimates just checked and the same scaled minors of \(X-zI\).
In particular the choices of \(T,V_0\) are not changed at this step.
For fixed constants the conditional probability estimates again give summable failures on some fixed small rank fraction for \(L\) and \(J^+(A)/n\le M_0\), by the same deterministic subsequence argument.
These requirements hold eventually almost surely.

The [two measurements](Yin_C_F0459_v1.md#variation) require only a polynomial bound on the ordinary part, granted by \(\|Z\|\le n^2,\ \|A\|\le n\).
The only remaining change is in the [nonnegativity argument](Yin_C_F0459_v1.md#interval) on \(r\le |z|\le2r\).
Replace \(C_*/\sqrt r\) there by
\[
                   n^{-1}\sum_i\log(1+s_i(Z+A)/r).
\]
Its iterated upper limit, first in \(n\) and then as \(r\to\infty\), is zero by the uniform integrability just proved, cutting first at a large singular value.
This proves (2) since \(J^+(L)/n=d_n+o(1)\).

<a id="brown"></a>
## Transfer to the Brown probability

Under the extra singular comparison, for each fixed cutoff \(b_0\) the functions \(T_{n,b_0}\) converge in disk \(L^1\) almost surely to the corresponding integrals of the test against \(\sigma_z\), by bounded convergence.
The limiting positive logs have uniformly bounded integrals against \(\sigma_z\) almost everywhere on this disk.
Indeed the law is unchanged by removing \(L\) in the singular comparison by its rank, and the sums for \(Z+A-zI\) divided by \(n\) are bounded uniformly.
Apply the upper cutoffs to \(\log^+\) and then monotone convergence.
The limiting negative logs are therefore integrable over the disk as well, by the assumed potential identity and local integrability of the Brown potential from its finite positive log moment.
Taking integer \(b_0\) to infinity, the limiting clipped integrals converge to \(U\) in disk \(L^1\).
Thus by (2)
\[
                    \inf_{0\le c\le d_n}\|U_n-c-U\|_{L^1(D_R)}
                                                          \longrightarrow0 .
\]
Apply the distributional Laplacian on each integer disk to obtain vague convergence of the empirical probabilities, hence weak convergence to the probability \(\mu\) by tightness.
The [centered kernel argument](Yin_C_F0393_v1.md#kernel) now gives \(U_n-r_n\to U\) almost surely in all the indicated norms and in every positive finite moment by deterministic boundedness of the norms of the centered kernels.
Comparison on the unit disk yields the distance assertion in (3).
The equivalences follow by both triangle inequalities against a constant function, and bounded convergence gives the mean weak assertion.

## Current assessment

[Selected decision](#decision-unbounded-reviewed)

## Assessment history

### Decision unbounded-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:01 |
| status | open |
| reason | Different fixed cutoffs in the exterior, spread and phase arguments allow only a positive log moment in the bulk. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two-sided clipping](#statement) | Singular comparison with a constant bounded by the positive logarithm excess. |
| argument | [The initial splitting](#proof) | Choice using only the frozen deformation and truncation of the bulk. |
| support | [Brown conclusion](#transfer) | Additional almost-everywhere singular convergence and the exact scalar criterion. |
| support | [Several fixed cutoffs](#sites) | Extra range dimensions, site scheduling and conditional bounds. |
| support | [Integrability and phase](#logs) | Positive log comparison, exclusion, area variation and lower endpoint. |
| support | [Removing both cutoffs](#brown) | Disk limits and weak convergence. |
| dependency | [Zero-diagonal noise](Yin_C_F0456_v1.md#statement) | Off-diagonal noise model. |
| dependency | [Unadjusted potential and clipped singular test](Yin_C_F0459_v1.md#statement) | Notation and comparison to be extended. |
| dependency | [Affiliated deformations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Affiliated evaluations as motivation. |
| dependency | [Deformation site conclusions](Yin_C_F0457_v1.md#statement) | Sites and conclusions to be transferred. |
| dependency | [Exterior construction](Yin_C_F0457_v1.md#proof) | Dependence on the translation dimension. |
| dependency | [Schedule and force projections](Yin_C_F0457_v1.md#schedule) | Shrinking reserved fraction and projections. |
| dependency | [Reduction of varying exceptions](Yin_C_F0457_v1.md#axes) | Reduction with only a polynomial norm bound. |
| dependency | [Trimming and restoration](Yin_C_F0457_v1.md#normalization) | Use of exterior constants and independent rows. |
| dependency | [Shifted spread estimate](Yin_C_F0456_v1.md#proof) | Erasure allowance independent of the matrix norm bound. |
| dependency | [Ordinary log comparison](Yin_C_F0459_v1.md#proof) | Ordinary logs, tail bound and bordered polynomials. |
| dependency | [Perturbation bound (7)](Yin_C_F0398_v2.md#proof) | Logarithmic cost of perturbing the largest singular values. |
| dependency | [Mesh and second-loss proof](Yin_C_F0459_v1.md#mesh) | Area and graph recovery. |
| dependency | [Isolated first loss](Yin_C_F0459_v1.md#isolated) | First loss argument after the independent bad-level exclusion. |
| dependency | [Phase exclusion](Yin_C_F0458_v2.md#proof) | Rank allowance independent of the bounded deformation. |
| dependency | [Two measurements](Yin_C_F0459_v1.md#variation) | Costs of projected measurements. |
| dependency | [Nonnegativity argument](Yin_C_F0459_v1.md#interval) | Lower endpoint by averaging on large annuli. |
| dependency | [Centered kernel argument](Yin_C_F0393_v1.md#kernel) | Continuity and boundedness on disks after subtracting one scalar. |

### Decision unbounded-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:07 |
| status | proved |
| reason | The dimension allowances precede the auxiliary norm cutoffs, so adding the exceptional ranges preserves the conditional tests. The split keeps the positive logarithm of the bulk uniformly integrable. The independent inspection supports both conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two-sided clipping](#statement) | Singular comparison with a constant bounded by the positive logarithm excess. |
| argument | [The initial splitting](#proof) | Choice using only the frozen deformation and truncation of the bulk. |
| support | [Brown conclusion](#transfer) | Additional almost-everywhere singular convergence and the exact scalar criterion. |
| support | [Several fixed cutoffs](#sites) | Extra range dimensions, site scheduling and conditional bounds. |
| support | [Integrability and phase](#logs) | Positive log comparison, exclusion, area variation and lower endpoint. |
| support | [Removing both cutoffs](#brown) | Disk limits and weak convergence. |
| dependency | [Zero-diagonal noise](Yin_C_F0456_v1.md#statement) | Off-diagonal noise model. |
| dependency | [Unadjusted potential and clipped singular test](Yin_C_F0459_v1.md#statement) | Notation and comparison to be extended. |
| dependency | [Affiliated deformations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Affiliated evaluations as motivation. |
| dependency | [Deformation site conclusions](Yin_C_F0457_v1.md#statement) | Sites and conclusions to be transferred. |
| dependency | [Exterior construction](Yin_C_F0457_v1.md#proof) | Dependence on the translation dimension. |
| dependency | [Schedule and force projections](Yin_C_F0457_v1.md#schedule) | Shrinking reserved fraction and projections. |
| dependency | [Reduction of varying exceptions](Yin_C_F0457_v1.md#axes) | Reduction with only a polynomial norm bound. |
| dependency | [Trimming and restoration](Yin_C_F0457_v1.md#normalization) | Use of exterior constants and independent rows. |
| dependency | [Shifted spread estimate](Yin_C_F0456_v1.md#proof) | Erasure allowance independent of the matrix norm bound. |
| dependency | [Ordinary log comparison](Yin_C_F0459_v1.md#proof) | Ordinary logs, tail bound and bordered polynomials. |
| dependency | [Perturbation bound (7)](Yin_C_F0398_v2.md#proof) | Logarithmic cost of perturbing the largest singular values. |
| dependency | [Mesh and second-loss proof](Yin_C_F0459_v1.md#mesh) | Area and graph recovery. |
| dependency | [Isolated first loss](Yin_C_F0459_v1.md#isolated) | First loss argument after the independent bad-level exclusion. |
| dependency | [Phase exclusion](Yin_C_F0458_v2.md#proof) | Rank allowance independent of the bounded deformation. |
| dependency | [Two measurements](Yin_C_F0459_v1.md#variation) | Costs of projected measurements. |
| dependency | [Nonnegativity argument](Yin_C_F0459_v1.md#interval) | Lower endpoint by averaging on large annuli. |
| dependency | [Centered kernel argument](Yin_C_F0393_v1.md#kernel) | Continuity and boundedness on disks after subtracting one scalar. |
| review | [Independent review](../audits/reviews/Yin_R_F0464_v1.md#finding) | Checks both comparisons, conditioning, dimension order, ordinary log losses and the potential transfer. |
