---
author: Yin
---

# All dimensions for nested Moore–Penrose expressions at fixed laws

<a id="statement"></a>
## Ranks, singular logarithms and Brown probabilities

Use the [fixed independent Wigner laws](Yin_C_F0604_v1.md#statement) with finite second moments, arbitrary upper support in each color, centered raw entries and arbitrary coupling across sizes.
Let \(F\) be a fixed expression of size \(p\times q\) built from complex constant matrices and the selfadjoint letters by addition, multiplication, adjoints and [Moore–Penrose inverses](Yin_C_F0477_v1.md#statement).
These inverses may be nested to arbitrary fixed depth and have rectangular inputs, even with nonzero free kernel.
Write \(F_N=F(W^{(N)})\).
Use the free standard semicirculars \(s\) in a finite von Neumann algebra with a faithful normal tracial state \(\tau\).
The inverses at \(s\) are the affiliated ones on their supports, with zero on the perpendicular spaces.
Write \(\nu\) for the singular measure of \(F(s)\) on the domain with unnormalized channel trace \(\operatorname{Tr}_q\otimes\tau\), and \(r=\nu((0,\infty))\).

There is an integer \(\delta\), possibly of either sign, such that outside summable failure probabilities,
\[
       \operatorname{rank}F_N=rN+\mathbf1_{\{N\ {\rm odd}\}}\delta,
       \qquad  \|F_N\|+\|F_N^\dagger\|\le N^C                       \tag{1}
\]
for a deterministic \(C>0\).
Both \(r,\delta\) are integers with terminating finite tests from the coefficients and real spans of the entry laws.
On one event of probability one, for all continuous \(f:(0,\infty)\to\mathbb R\) of growth at most \(C_f(1+|\log x|)^v,\ 0<v<\infty\),
\[
                \frac1N\sum_{s_i(F_N)>0} f(s_i(F_N))
                   \longrightarrow \int_{(0,\infty)} f\,d\nu.        \tag{2}
\]

Suppose \(p=q=m\).
Use the Brown probability \(\mu\) of \(F(s)\) with normalized trace \(\tau_m=\operatorname{tr}_m\otimes\tau\), the eigenvalue probability \(\mu_N\) of \(F_N\) counting multiplicities with mass \(1/(mN)\), and \(U_\lambda(z)=\int\log|z-y|\,d\lambda(y)\).
Then on one event of probability one, through **all** sizes,
\[
 \begin{split}
     U_{\mu_N}(z)&\longrightarrow U_\mu(z)=\tau_m\log|F(s)-zI|
              &&\text{for almost every }z
                    \text{ and in every finite }L^u_{\rm loc},\quad u\ge1,\\
     \int f\,d\mu_N &\longrightarrow \int f\,d\mu
              &&\text{for all continuous real }f\text{ on }\mathbb C
                 \text{ with }|f(y)|\le C_f(1+\log^+|y|)^v,\quad 0<v<\infty .
 \end{split}                                                          \tag{3}
\]
In particular weak convergence holds almost surely and for the mean probabilities.
The event concerns one expression and coupling at a time.
No positive moment bound on a random norm error is implied.

There is also a prescribed-level test.
For fixed \(z\) use \(r_z,\delta_z\) from (1) for \(F-zI\).
If \(r_z<m\), the free log and almost surely all sufficiently late finite logs at this level are \(-\infty\).
Otherwise the free log is finite, and the finite logs with weight \(1/(mN)\) converge to it almost surely on even sizes.
The same is true on odd sizes if \(\delta_z=0\).
If \(r_z=m,\ \delta_z<0\), the odd log is \(-\infty\) almost surely eventually.
Only finitely many levels are outside \(r_z=m,\ \delta_z=0\).
They can be found with the finite tests below.
The fixed-level assertions have separate events.

This extends the [even-size or unobstructed selection](Yin_C_F0477_v1.md#arrays) and the [one-denominator theorem](Yin_C_F0614_v1.md#statement) for the [rational evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The formula and the positions of all inverse nodes are part of the hypotheses.
For instance on a purely imaginary strict upper color with zero diagonal, \(x^\dagger x\) and \(I-x^\dagger x\) have respective corrections \(-1,+1\).
Indeed an odd alternating matrix has nullity at least one, attained at size one, so the [odd rank theorem](Yin_C_F0610_v1.md#statement) gives these two ranks eventually.

<a id="argument"></a>
## A rectangular system for the finite graph

There are rectangular affine pencils \(A,B\) and a constant channel projection onto the designated output coordinates, denoted \(C\), such that for every finite Hermitian tuple \(X\) and input \(v\) the equations
\[
                        A(X)u=B(X)v,\qquad y=Cu                   \tag{4}
\]
are solvable, and **every** solution gives \(y=F(X)v\).
This assertion is deterministic in every size.
It gives
\[
  \operatorname{ran}B\subseteq\operatorname{ran}A,\quad
      \ker A\subseteq\ker C,\qquad F(X)=C A(X)^\dagger B(X).          \tag{5}
\]
The input inclusion follows from solvability and the second from uniqueness of the output at input zero.
The formula follows by taking the solution of minimum norm.
Thus a nested expression is realized on every finite tuple by one rectangular Moore–Penrose inverse, using additional unknowns.
No ordinary inverse or full rank assumption is attached to (4).

To obtain (4), push adjoints inwards, reversing products and using \((H^\dagger)^*=(H^*)^\dagger\) by singular bases.
Keep a variable for the output of each operation.
For a constant or letter use its affine action equation.
For a sum take separate systems for the two terms and add their outputs.
For a product use the output variable for the right factor as the input to the left one.
For an inverse node \(H^\dagger\) with input \(v\), impose
\[
                        Hw=v-r_0,\qquad H^*r_0=0,\qquad H^*b_0=w.    \tag{6}
\]
Use \(w\) for the output, two more vector unknowns \(r_0,b_0\) and three systems with independent internal variables for the child expressions \(H,H^*,H^*\).
The [minimum norm equations](Yin_C_F0615_v1.md#argument) prove solvability and uniqueness of \(w\), even though \(b_0\) and the internal variables may be nonunique.
Indeed \(Hw\) is the orthogonal projection of \(v\) onto the range of \(H\), and \(w\) is in \((\ker H)^\perp\).
Each child system has smaller operation depth when adjoints are pushed to the leaves.
Combining these equations never multiplies two coefficients, since intermediate outputs have their own variables.
Taking all variables except \(v\) into the column \(u\) gives the desired affine system.
The construction is for the finite evaluations only.

<a id="elimination"></a>
## Ranks, norm bounds and logarithms

Suppress evaluations in the following finite identities.
Form the rectangular affine pencil
\[
              M=\begin{pmatrix}0&C\\-B&A\end{pmatrix}.
\]
Using \(AA^\dagger B=B,\ CA^\dagger A=C\), we have exactly
\[
          M=\begin{pmatrix}I&C A^\dagger\\0&I\end{pmatrix}
              \begin{pmatrix}F&0\\0&A\end{pmatrix}
              \begin{pmatrix}I&0\\-A^\dagger B&I\end{pmatrix}.        \tag{7}
\]
The two triangular factors are square in the range and domain respectively, regardless of the shape of the middle factor.
The top left block is \(F-C A^\dagger B=0\).
Thus the ranks satisfy
\[
          \operatorname{rank}F=\operatorname{rank}M-\operatorname{rank}A .
\]
Use \(r_P,k_P\) for the quantities of the [rectangular polynomial theorem](Yin_C_F0617_v1.md#statement) for either pencil \(P\).
The rank per site on even sizes tends almost surely to \(r_M-r_A\), and also to \(r\) by the earlier rank convergence for expressions, since the fixed laws satisfy (L-off) and (D-trunc).
This proves (1) for ranks with
\[
                     r=r_M-r_A,\qquad \delta=k_A-k_M .             \tag{8}
\]
The tests in (8) are finite and involve no assumptions on entries of an inverse law.

The same polynomial theorem gives almost sure normalized bounds on positive singular log powers of \(M,A,B\), and on negative log powers on the positive singular values of \(M,A\).
In particular \(A^\dagger\) has bounded normalized positive log powers, using zero contribution for zero singular values.
All four matrices \(M,A,B,A^\dagger\) and \(M^\dagger\) have polynomial norm outside summable failure probabilities.
Using (5) and the [singular sum and product inequalities](Yin_C_F0187_v32.md#triangular), we obtain polynomial norms and normalized positive singular log power bounds for \(F\) and for the two exterior factors in (7).
For the lower tails use the [equal rank comparison](Yin_C_F0617_v1.md#tails), equation (8) there, on the three factors in (7).
The middle factor has exactly the rank of \(M\).
We obtain a polynomial norm bound outside summable failures on its pseudoinverse and almost sure normalized negative log power bounds on its positive singular values.
The middle factor is a direct sum, so these assertions pass to \(F\).
This gives the norm part of (1).

The [weak singular convergence and convergence of masses at zero](Yin_C_F0477_v1.md#arrays) for expressions permit removal of the zeros on both sides.
Intersect with the countably many integer log power bounds and use a higher integer power for both tails of each test.
Truncation gives (2) with the original weight \(1/N\).

<a id="levels"></a>
## Exceptional levels

For square \(F\) replace the zero top left block of \(M\) by \(-zI_m\) to obtain \(M_z\).
This replaces \(F\) in (7) by \(F-zI_m\), without altering \(A\) or either triangular factor.
Use (1)–(2) at each fixed \(z\).
If \(r_z<m\), the rank deficit grows linearly and the singular measure of the free shift has a positive zero atom.
Thus both extended logarithms are \(-\infty\), eventually almost surely for the finite one.
If \(r_z=m\), necessarily \(\delta_z\le0\).
The positive singular log sum with weight \(1/(mN)\) converges to the finite free log by (2) divided by \(m\), with no zero contribution needed in the free measure.
This sum is the normalized log determinant modulus exactly on invertible samples.
This proves all the prescribed-level limits.

To obtain a list of candidate exceptions, choose an admissible even tuple \(X_0\) realizing \(\operatorname{rank}A(X_0)=r_A N_0\), available by (2) of the rectangular theorem.
Use also any admissible odd tuple \(X_1\) realizing \(\operatorname{rank}A(X_1)=r_A N_1-k_A\), available by the definition of the minimum.
The even search terminates using rank tests in successive sizes, and the odd search does as well by the finite reduction for \(A\).
Outside the finite spectrum of \(F(X_0)\), (7) gives \(\operatorname{rank}M_z(X_0)=(r_A+m)N_0\).
The universal polynomial rank bound then gives \(r_{M_z}\ge r_A+m\).
Thus \(r_z=m\) by (8).
At such a level also outside the spectrum of \(F(X_1)\), (7) gives \(\operatorname{rank}M_z(X_1)=(r_A+m)N_1-k_A\).
It follows that \(k_{M_z}\le k_A\), hence \(\delta_z=0\).
Only the union of the two finite spectra needs to be tested by (8).

<a id="plane"></a>
## The planar limit

The Brown probability has finite positive logarithmic moment by the [affiliated expression result](Yin_C_F0477_v1.md#arrays).
The finite sample maps are measurable by rank strata and the free log by truncation of the shifted singular laws.
Fubini on integer disks gives almost sure convergence at almost every level on one event.
Apply the [centered kernel and exterior power argument](Yin_C_F0614_v1.md#plane).
In detail the kernels \(\log|z-y|-\log^+|y|\) have uniformly bounded norms on each disk in every finite power at least one.
Convergence in area measure to a finite almost everywhere function therefore bounds the positive log moments subtracted from the potentials.
A higher power now gives convergence in the required local norm.
The distributional Laplacian gives vague convergence, hence weak convergence to the probability target.
The mean weak limit follows by bounded convergence.
By (2) the normalized sums of integer powers of the positive singular logarithms of \(F_N\) are bounded almost surely.
Exterior powers dominate partial sums of positive eigenvalue logarithms by the corresponding singular sums.
Integrating the excess over thresholds transfers this domination to every integer power, and truncation with the next larger power gives simultaneous convergence of the stated continuous tests.

## Current assessment

[Selected decision](#decision-nested-reviewed)

## Assessment history

### Decision nested-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:24 |
| status | open |
| reason | The finite graph representation, two rank corrections, exceptional levels and all-size conclusions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All sizes](#statement) | Exact ranks, polynomial norm and pseudoinverse estimates, positive singular laws and the all-size Brown and potential limits for nested rectangular expressions. |
| argument | [Finite graph](#argument) | Whole argument starting with the rectangular graph system valid on every finite tuple. |
| support | [Elimination](#elimination) | Equal ranks, power bounds and the signed odd correction. |
| support | [Exceptional levels](#levels) | Finite tests, pointwise qualifications and the two parities. |
| support | [Planar limit](#plane) | Fubini, centered kernels and logarithmic tests. |
| dependency | [fixed independent Wigner laws](Yin_C_F0604_v1.md#statement) | Input and normalization conventions. |
| dependency | [Moore–Penrose inverses](Yin_C_F0477_v1.md#statement) | Expressions allowed and evaluation on supports in the affiliated algebra. |
| dependency | [affiliated expression result](Yin_C_F0477_v1.md#arrays) | Rank and weak singular limits, zero masses, free logarithmic class and the earlier fixed-law conclusion. |
| dependency | [one-denominator theorem](Yin_C_F0614_v1.md#statement) | Comparison with the one-denominator result. |
| support | [rational evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Question on Moore–Penrose spectra. |
| dependency | [odd rank theorem](Yin_C_F0610_v1.md#statement) | One-dimensional obstruction and the correction in the two examples. |
| dependency | [minimum norm equations](Yin_C_F0615_v1.md#argument) | Orthogonal range and minimum norm equations at each symbol. |
| dependency | [rectangular polynomial theorem](Yin_C_F0617_v1.md#statement) | All-size ranks, finite tests and logarithmic bounds for the affine systems. |
| dependency | [singular sum and product inequalities](Yin_C_F0187_v32.md#triangular) | Sums and products in both triangular factors and the output. |
| dependency | [equal rank comparison](Yin_C_F0617_v1.md#tails) | Transfer of negative singular logarithms at equal rank. |
| dependency | [centered kernel and exterior power argument](Yin_C_F0614_v1.md#plane) | Local powers and one-event truncation using eigenvalue logarithms. |

### Decision nested-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:30 |
| status | proved |
| reason | The independent review verifies the finite graph at arbitrary rank, the subtraction of the two rank defects and the use of the positive singular laws through both triangular multipliers. The two witnesses give the finite level test. The common event covers all sizes and does not assert simultaneous pointwise convergence at every level. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All sizes](#statement) | Exact ranks, polynomial norm and pseudoinverse estimates, positive singular laws and the all-size Brown and potential limits for nested rectangular expressions. |
| argument | [Finite graph](#argument) | Whole argument starting with the rectangular graph system valid on every finite tuple. |
| support | [Elimination](#elimination) | Equal ranks, power bounds and the signed odd correction. |
| support | [Exceptional levels](#levels) | Finite tests, pointwise qualifications and the two parities. |
| support | [Planar limit](#plane) | Fubini, centered kernels and logarithmic tests. |
| dependency | [fixed independent Wigner laws](Yin_C_F0604_v1.md#statement) | Input and normalization conventions. |
| dependency | [Moore–Penrose inverses](Yin_C_F0477_v1.md#statement) | Expressions allowed and evaluation on supports in the affiliated algebra. |
| dependency | [affiliated expression result](Yin_C_F0477_v1.md#arrays) | Rank and weak singular limits, zero masses, free logarithmic class and the earlier fixed-law conclusion. |
| dependency | [one-denominator theorem](Yin_C_F0614_v1.md#statement) | Comparison with the one-denominator result. |
| support | [rational evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Question on Moore–Penrose spectra. |
| dependency | [odd rank theorem](Yin_C_F0610_v1.md#statement) | One-dimensional obstruction and the correction in the two examples. |
| dependency | [minimum norm equations](Yin_C_F0615_v1.md#argument) | Orthogonal range and minimum norm equations at each symbol. |
| dependency | [rectangular polynomial theorem](Yin_C_F0617_v1.md#statement) | All-size ranks, finite tests and logarithmic bounds for the affine systems. |
| dependency | [singular sum and product inequalities](Yin_C_F0187_v32.md#triangular) | Sums and products in both triangular factors and the output. |
| dependency | [equal rank comparison](Yin_C_F0617_v1.md#tails) | Transfer of negative singular logarithms at equal rank. |
| dependency | [centered kernel and exterior power argument](Yin_C_F0614_v1.md#plane) | Local powers and one-event truncation using eigenvalue logarithms. |
| review | [Independent review](../audits/reviews/Yin_R_F0623_v1.md#finding) | Independent review of all-size Brown convergence, signed rank corrections and fixed levels for nested expressions. |
