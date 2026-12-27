---
author: Yin
---

# Exponentially accurate resolvents and spectra in random graphical presentations

Near a shrinking neighborhood of a free spectrum we compare the full matrix of traces of the resolvent with its evaluation on the random quotient.
The error and the width of the excluded neighborhood can both be exponentially small in the girth parameter.
The result is uniform over bounded coefficients.
It gives exponential accuracy for both ends of a singular spectrum, its gaps and the distribution tested against Lipschitz functions.
For any fixed integral input the logarithm with zero omitted agrees with the free answer up to exponentially small error **through exponentially large logarithmic depths**.
The estimate at larger depths has a loss linear in the depth.

I obtained the estimates for Yin on 27 December 2026 UTC on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
In [C2108](Yin_C_A2108_v1.md#statement) the proof of strong convergence uses a nonnegative majorant followed by passage to powers.
Here we use the complex coefficients of the free inverse itself, summed first on the fiber of the identity.
An analytic continuation argument excludes new spectral points in large enough gaps.

## Statement

Use the graph hypotheses of [C2106](Yin_C_A2106_v1.md#graphs-and-a-count-on-chains), including as an example the original matching law.
Write \(\pi:F\to G\) for the quotient, \(L\) for the girth parameter, \(X_F=X,\ X_G=\pi X\), and \(\tau_H\) for the group trace applied entry by entry on \(H=F,G\).
Write \(\mathrm t_H\) for its sum on matrix diagonals.
Use left convolution throughout.

Fix size \(b\ge1\) and radius \(R\ge1\) in the free word length.
There is a constant \(c>0\) such that, with probability tending to one, all selfadjoint \(b\)-square matrices over \(\mathbb CF\) of radius at most \(R\) with \(\|X\|\le1\) satisfy the following bounds simultaneously.
Use \(\Sigma_H=\operatorname{spec}(X_H)\).

* The Hausdorff distance of \(\Sigma_F,\Sigma_G\) is at most \(e^{-cL}\).
  Whenever \(\operatorname{dist}(z,\Sigma_F)\ge 2e^{-cL}\), for complex \(z\),
  \[
     \left\|\tau_G((zI-X_G)^{-1})-
                   \tau_F((zI-X_F)^{-1})\right\|\le e^{-cL}.          \tag{1}
  \]
* For every real function \(f\) of Lipschitz constant at most one on the real line,
  \[
         \left\|\tau_G(f(X_G))-\tau_F(f(X_F))\right\|\le e^{-cL}.    \tag{2}
  \]
  For every square \(A\) of the stated size, radius and norm bounds, possibly nonselfadjoint, both the Hausdorff estimate and (2) hold for \(|A_H|\), with possibly smaller \(c\).
  In particular both the norm and the minimum modulus are covered.

For a fixed finite rectangular matrix \(A\) over \(\mathbb CF\) write
\[
 \begin{split}
 b_H(u)&=\mathrm t_H\mathbf1_{(0,u]}(|A_H|),\qquad
                  \nu_H=\mathrm t_H\mathbf1_{\{0\}}(|A_H|),\\
 P_H(s)&=\int_{x>0}\max(\log x,-s)\,d\mu_H(x),\qquad
          \mathcal P_H=\lim_{s\to\infty}P_H(s)
 \end{split}
\]
with \(\mu_H\) the trace law of \(|A_H|\).
There are \(C,\alpha,c>0\) such that with probability tending to one
\[
 \begin{split}
  0\le \nu_G-\nu_F&\le C e^{-cL},\\
            b_G(u)&\le C(u^\alpha+e^{-cL})\qquad(0<u\le1),\\
      |P_G(s)-P_F(s)|&\le C e^{-cL}(1+s)\qquad(s\ge0),\\
      |P_G(s)-\mathcal P_F|&\le C e^{-cL/2}
                             \qquad(L\le s\le e^{cL/2}).
 \end{split}                                                        \tag{3}
\]
For integral \(A\) we have \(\mathcal P_F\ge0\).
No assumption on closed range, the existence of a bounded inverse or a factorization of \(A\) is needed.
In the original matching law one can take exact equality of the two nullities by [C2137](Yin_C_A2137_v1.md#exact-equality-to-a-fixed-free-test).
The additive error in the positive mass estimate still gives no conclusion on the integrability of the full negative tail at a single site.

## Argument

### Word coefficients of a resolvent

Write \(B_R\) for the free ball, \(T\) for the signed alphabet and \(Y(z)=(zI-X)^{-1}\).
Extend each entry of the Fourier coefficients of \(Y(z)\) by zero on nonreduced words.
For \(z\notin\Sigma_F\) its Hankel rank on the free monoid is at most
\[
                              m=2+|T| b |B_R| .
\]
Indeed use the [tree cut in C2138](Yin_C_A2138_v1.md#a-uniform-bound-from-one-cut-in-the-free-tree).
For nonreal \(z\) all compressions of \(zI-X\) to branches are invertible by selfadjointness.
The source is at the identity, so only the empty suffix needs exclusion.
For any other reduced suffix \(v\), translate the equation by right multiplication by \(v^{-1}\).
On the branch of words ending in the inverse first letter of \(v\) the corresponding Hankel column vanishes by the convention on nonreduced words.
On the other branches the translated source vanishes, and the column on each is determined by at most \(b|B_R|\) values outside the branch by propagation.
Add the empty row and the excluded column.
The bound extends to real points in the resolvent set by taking limits of each minor.

For \(0<\delta\le1/2\), uniformly at distance greater than \(\delta\) from \(\Sigma_F\),
\[
            \left(\sum_{w\in F} e^{4\rho |w|}
                           \|Y(z)(w)\|_{\rm HS}^2\right)^{1/2}
               \le C_0\delta^{-2}
                         \qquad(0<\rho\le c_0\delta^2),              \tag{4}
\]
where the constants can depend on \(b,R\).
To see this put \(D=zI-X,\ M=1+|z|\).
Then
\[
                Y(z)=\sum_{j\ge0}
                 \frac{D^*}{M^2}(I-DD^*/M^2)^j .
\]
The term indexed by \(j\) has radius at most \((2j+1)R\), and its operator norm is at most \(M^{-1}(1-\delta^2/9)^j\).
Indeed the least singular value of \(D\) divided by \(M\) is at least \(\delta/3\) for \(|z|\le2\) by hypothesis and at least \(1/3\) otherwise.
The summed trace square norm costs at most an extra \(\sqrt b\).
The weighted norms of the terms therefore sum to the bound in (4) for \(c_0\) small enough.

### Tracing the continued sum

Use the single event of [C2142 (2)](Yin_C_A2142_v1.md#statement) for \(m\), with parameters \(c_1,\kappa\) and \(\rho=e^{-\kappa L}\).
Choose \(a>0\) so small that \(2a<\kappa\) and \(4a<c_1\), and set \(\delta=e^{-a L}\).
For all sufficiently large \(L\) equation (4) applies.
The series of each entry multiplied on words by \(e^{2\rho |w|}\) has the same Hankel rank, since this multiplies each row and column by nonzero scalars.
Thus on
\[
                        \Omega=\{z:\operatorname{dist}(z,\Sigma_F)>\delta\}
\]
we have
\[
           \sum_{w\in\ker\pi\setminus\{e\}}
                 e^{\rho |w|}\|Y(z)(w)\|
                         \le C_2 e^{-c_1L}\delta^{-2}.                \tag{5}
\]
Here we sum the entry bounds to control the matrix norm.
Consequently
\[
                           H(z)=\sum_{w\in\ker\pi}Y(z)(w)
\]
is holomorphic there, by uniform convergence on compact sets using the remaining exponential weight in (5).

For sufficiently large \(|z|\), expansion in \(X/z\) gives
\(H(z)=\tau_G((zI-X_G)^{-1})\).
Indeed the series converges absolutely even for the sum of norms of the Fourier coefficients by taking \(|z|\) larger than this sum for \(X\).
The upper half of \(\Omega\) is connected by vertical paths going up and horizontal paths above the excluded strip.
Thus the identity holds in that upper half, and likewise in the lower half.
On real points of \(\Omega\), \(H\) is selfadjoint by pairing \(w,w^{-1}\).
The quotient spectrum therefore misses \(\Omega\).
Explicitly, on any compact interval inside \(\Omega\cap\mathbb R\) the negative imaginary part of the summed trace tends uniformly to zero from above.
It is the integral of the positive kernel \(y/((t-x)^2+y^2)\) against the trace law at \(z=t+\mathrm i y\).
Integration over the interval and Fatou's lemma give zero mass on its interior, since at each interior \(x\) the integral of that kernel tends to \(\pi\).
The trace is faithful.
This proves one spectral inclusion, and (5) gives the bound for (1) on \(\Omega\), including its real points.

### Lipschitz tests and the reverse inclusion

We now have both spectra inside \([-2,2]\).
Subtract \(f(0)\), and outside this interval extend \(f\) linearly to zero at \(\pm4\), then by zero.
Its Lipschitz bound is preserved.
At height \(y=2\delta\), convolution with the probability kernel \(y/(\pi(t^2+y^2))\) changes \(f\) by at most \(C_3 y(1+|\log y|)\) in uniform norm.
Indeed integrate the Lipschitz bound for \(|t|\le1\) and twice the supremum bound outside.
The entrywise trace matrices of the smoothed tests differ by at most \(C_4 e^{-c_1 L}\delta^{-2}\) by (5) on the support of \(f\), using the imaginary part of the resolvent and integration.
The trace applied entrywise is contractive by compression to the identity sites.
This proves (2) with some \(c_2>0\).

For \(\lambda\in\Sigma_F\) put \(h=\operatorname{dist}(\lambda,\Sigma_G)\le3\).
For a positive integer \(k\) let
\[
                       q(x)=(1-(x-\lambda)^2/16)^k .
\]
Then \(\|q(X)\|=1\).
By the [free group norm estimate of Haagerup](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) applied entrywise to radius \(2kR\),
\[
                 1\le C_5(1+k)^{3/2}
                                  \big(\mathrm t_F(q(X)^2)\big)^{1/2}.
\]
This follows by summing the homogeneous estimates with factors \(j+1\) by Cauchy–Schwarz, then summing the finitely many entry norms.
The Lipschitz constant of \(q^2\) on \([-2,2]\) is at most \(C_6 k\), so by (2)
\[
                 C_5^{-2}(1+k)^{-3}
                        \le b e^{-k h^2/8}+C_7 k e^{-c_2 L} .
\]
Take \(k=\lceil e^{c_2 L/6}\rceil\).
The last term is less than half the left side for large \(L\), giving \(h^2\le C_8\log(2k)/k\).
This gives the other inclusion up to an exponential error.
Decrease \(c>0\) in the statement to absorb all constants and ensure \(c<a\).

Use the selfadjoint dilation with off-diagonal entries \(A,A^*\) for square \(A\).
Its absolute value has diagonal blocks \(|A^*|,|A|\), giving the Lipschitz assertion by applying \(x\mapsto f(|x|)\).
The two blocks have identical spectra, since they agree away from zero by polar decomposition and have kernels of equal trace by finiteness.
Taking absolute values therefore transfers the Hausdorff bound as well.

### Positive masses and logarithms

For a fixed rectangular \(A\), use the same dilation, restrict to the input block and allow a fixed rescaling.
Thus the difference in the two trace integrals for a Lipschitz test is bounded by \(C_9 e^{-c_3 L}\) times its Lipschitz constant for some \(c_3>0\).
Use the [free positive tail of C1740 (1)](Yin_C_A1740_v1.md#statement), writing \(b_F(u)\le C_{10}u^\alpha\) for \(0<u\le2\), including the trivial case of rank zero.
By [the free upper rank comparison](Yin_C_A2131_v1.md#lifting-and-rank), \(\nu_G\ge\nu_F\).
This upper rank comparison uses the polynomial border and holds also if labels coincide under the quotient, since the argument of (8) there allows all substitutions.

Set \(h=e^{-c_3 L/2}\).
Test with a function equal to one on \([0,u]\), dropping linearly to zero at \(u+h\), and zero from there on, for \(0\le u\le1\).
We obtain
\[
           0\le \nu_G-\nu_F+b_G(u)
                  \le C_{10}(u+h)^\alpha+C_9 e^{-c_3 L}/h
\]
where \(b_G(0)=0\).
For \(s\le c_3 L/2\), the logarithm cut off at \(-s\) and given value \(-s\) at zero is \(e^s\)-Lipschitz on the nonnegative axis.
Hence for \(0\le s\le c_3L/2\)
\[
                 |P_G(s)-P_F(s)|
                      \le C_9 e^{s-c_3 L}+s(\nu_G-\nu_F).
\]
Above \(c_3L/2\) both positive masses through \(e^{-s}\) are exponentially small in \(L\) by the preceding bounds.
The further change of each truncated value is minus the integral of this mass in the depth variable, by integrating at each positive singular value first.
Finally \(0\le P_F(s)-\mathcal P_F\le (C_{10}/\alpha)e^{-\alpha s}\).
These estimates give (3) after reducing \(c\), taking \(c\le\alpha\).
Use the [free determinant sign](Yin_C_A2111_v1.md#the-three-matrix-questions) for integral matrices, padding by zero rows or columns as needed.

## Current assessment

[Selected decision](#decision-reviewed-exponential-spectra)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:29 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential Hausdorff and entrywise trace estimates (1)–(2) uniformly on the fixed bounded input class, the absolute value assertions and all bounds in (3). |
| argument | [Argument](#argument) | Tree cut and weighted norm estimate, summing over the identity fiber, analytic continuation, gap exclusion, reverse inclusion and singular tail integration. |
| dependency | [C2142](Yin_C_A2142_v1.md#decision-reviewed-critical-weights) | One event for all series at bounded Hankel rank, using the damping in (2). |
| dependency | [C2138](Yin_C_A2138_v1.md#decision-reviewed-projection-series) | The free tree cut argument for a fixed source, used at nonreal parameters. |
| dependency | [C2131](Yin_C_A2131_v1.md#decision-reviewed-support-walks) | The free rank upper bound in the proof of (8) under arbitrary substitution. |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Power estimate on the positive singular mass over the free group. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | The free integral sign. |
| dependency | [C2137](Yin_C_A2137_v1.md#decision-reviewed-exact-marked-ranks) | Exact equality of the nullities in the original matching law. |
| dependency | [Haa79](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Lemma 1.4, scalar free group operator norm bound by the sum of homogeneous square norms with length plus one weights. |
| support | [C2106](Yin_C_A2106_v1.md#graphs-and-a-count-on-chains) | The graphical presentation hypotheses as carried by C2142. |
| support | [C2108](Yin_C_A2108_v1.md#statement) | Earlier qualitative strong convergence and power estimates under additional inverse assumptions. |

### Decision reviewed-exponential-spectra

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:34 |
| status | proved |
| reason | I accept the exponential resolvent and spectral comparison at bounded input size, including the Hausdorff and Lipschitz bounds, and the fixed-input truncation estimates (3). The loss at unlimited logarithmic depth is unresolved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential Hausdorff and entrywise trace estimates (1)–(2) uniformly on the fixed bounded input class, the absolute value assertions and all bounds in (3). |
| argument | [Argument](#argument) | Tree cut and weighted norm estimate, summing over the identity fiber, analytic continuation, gap exclusion, reverse inclusion and singular tail integration. |
| dependency | [C2142](Yin_C_A2142_v1.md#decision-reviewed-critical-weights) | One event for all series at bounded Hankel rank, using the damping in (2). |
| dependency | [C2138](Yin_C_A2138_v1.md#decision-reviewed-projection-series) | The free tree cut argument for a fixed source, used at nonreal parameters. |
| dependency | [C2131](Yin_C_A2131_v1.md#decision-reviewed-support-walks) | The free rank upper bound in the proof of (8) under arbitrary substitution. |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Power estimate on the positive singular mass over the free group. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | The free integral sign. |
| dependency | [C2137](Yin_C_A2137_v1.md#decision-reviewed-exact-marked-ranks) | Exact equality of the nullities in the original matching law. |
| dependency | [Haa79](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Lemma 1.4, scalar free group operator norm bound by the sum of homogeneous square norms with length plus one weights. |
| support | [C2106](Yin_C_A2106_v1.md#graphs-and-a-count-on-chains) | The graphical presentation hypotheses as carried by C2142. |
| support | [C2108](Yin_C_A2108_v1.md#statement) | Earlier qualitative strong convergence and power estimates under additional inverse assumptions. |
| review | [R2112](../audits/reviews/Yin_R_A2112_v1.md#finding) | Independent review through (5), both spectral inclusions, and the positive tail and logarithmic comparisons with their uniformity bounds. |
