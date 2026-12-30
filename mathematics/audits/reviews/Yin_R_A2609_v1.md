---
author: Yin
---
# A cyclic orbit violating the lower bounds for the three-family construction

## Finding

At 2026-12-30T23:21 UTC an isolated agent independent of proof development reviewed the entire [statement](../../claims/Yin_C_A2628_v1.md#statement) and [argument](../../claims/Yin_C_A2628_v1.md#argument) of C2628 v1.
The initial review used the fixed mathematical texts listed below, the original contract and the applicable rules, without prior findings on the proof, development discussions or author defenses.
The lower bound in (5) is false on cyclic orbits, even for the scalar identity over the trivial group.
The same obstruction disproves the lower bound for the input Gram matrices at two distinct scales and the assertions that all these estimates hold simultaneously.

### A finite test on the cyclic orbit

Fix any type \(j\), write \(p=s_{j1}, q=s_{j2}, r=s_{j3}\) and put
\[
                  w=p^{-1}r q^{-1}p,\qquad o=(j,e_\Gamma).
\]
For \(n\ge1\) the word \(w^n=p^{-1}(r q^{-1})^n p\) is reduced and the powers are distinct.
Reading from the right, each pair of letters acts by \(s_{ji'}^{-1}s_{ji}\), a passage through a single output with identical receiving coordinates.
There is no reversal, so these \(n+1\) passages form the unique path from \(o\) to \(ow^n\).
By (2) its coefficient is \((-\lambda)^{n+1}\) for every injective input in the claim.
In particular the exceptional case in the proof of (5) really occurs.

For the unit vector \(\xi_N=N^{-1/2}\sum_{a=0}^{N-1}(-1)^a\delta_{ow^a}\), right invariance gives
\[
 \langle \xi_N,L\xi_N\rangle
 =1-2\lambda^2\sum_{n=1}^{N-1}(1-n/N)\lambda^{n-1}
 \longrightarrow 1-\frac{2\lambda^2}{1-\lambda}.
\]
This is the value of the proposed symbol at \(t=\pi\).
Indeed the real part in that symbol is \((\cos t+\lambda)/(1+2\lambda\cos t+\lambda^2)\), increasing in \(\cos t\).
The lower endpoint in C2628 uses the wrong denominator.
For \(A=1\), \(K=1\) and \(u=1/36\), one has \(D=I,\ s=1/37,\ \beta=1/300,\ \lambda=12/25\), giving the limit \(37/325<1/3\).
Thus finite vectors already violate (5) in a torsion-free example.
For every fixed input the limit tends to zero as \(s\downarrow0\).

Take \(\gamma=2\beta\) with both shifts in the stated interval, as holds in the example since \(\beta(1/4)=1/3\) there.
Write \(g(x)=d_\beta d_\gamma q_\beta(x)q_\gamma(x)\) for the scalar function defining \(B_\beta^*B_\gamma\), with positive clearing integers.
Since \(1/\sqrt2\le f_\gamma/f_\beta\le1\), the relative errors imply
\[
 \frac{\langle \xi_N,g(M)\xi_N\rangle}{d(g)}
 \le \sqrt2(21/19)^2\,\langle \xi_N,L\xi_N\rangle .
\]
Here \(L=(M+\beta)^{-1}/d((\,\cdot\,+\beta)^{-1})\), so the clearing factors cancel.
The limit of the right side in the example is \(\sqrt2(21/19)^2(37/325)<1/4\).
Taking first \(N\) large at each shift and then \(\beta\downarrow0\) rules out every positive uniform lower factor on this orbit, independently of the chosen approximations.

### Scope of the other calculations

The real resolvent calculation through (4) checks out.
The translations in \(U\) eliminate the off-diagonal traces before the orthogonal averaging in C2601, so spectral integration gives the same \(s\) at every receiving coordinate.
Injectivity gives the strict parametrization from \(s=0\) to \(s=1\) by limits, and \(r^2=2\lambda\) in C2601 (15) makes the argument of the logarithm in (1) exactly \(u\).
The quantile calculation in C2601 permits an infinite negative part.
In the forest recursion \(TT^*=3I-ee^*\) gives \(ea+Tz=3Pea/(2+s)\) and squared mass at most \(3\lambda\) in the first generation, then ratio at most \(2\lambda<1\).
The nonroot residual vanishes by \(3Ku(2\lambda-1)=-\beta\), and the root residual is \(9Ku\lambda+\beta=\beta/s\).
Uniqueness for the positive shift proves (2).
The disjoint incoming copies therefore give (3), with \(0\le J_m\otimes Q\le mI\), and the normalized sum for \(m=3\) gives \(3P/(2+s)\).
Rescaling yields (4) with factor \(1/(3K)\), including the stated logarithmic limit by injectivity and identity padding.

For \(x^{-1}Hx\), the central nontrivial syllable forces the passage through \(Hx\) by the reduced path description.
Right translation fixing this output takes the initial half to the reversed final half.
Changing the nonidentity syllable keeps their incident edges distinct there, so the off-diagonal factor is indeed \(|a|^2/(2+s)\) times the specified block of \(P\).
This proves the conjugate bounds, and absence of free letters gives the identity compression over \(H\) for all types.
The cyclic decomposition into components, the fixed-output case and the axis obtained by concatenating segments of least positive displacement are valid.
For \(b\ge2\) or \(a\ge2\) the off-diagonal row sum is at most \(2^{1-a}/(2^b-1)\le2/3\).
For \(b=1,a=0\) the geometric coefficients give the stated Poisson bounds.
For \(a=b=1\) with a changed coordinate the row sum is at most \(1/9+1/2\).
In the remaining case the symbol has maximum \(1+2\lambda^2/(1+\lambda)\le4/3\), so the upper bound survives on every orbit.

Equality of diagonal laws follows from all positive resolvents by expansion at infinity and polynomial density.
The upper bound alone gives \((1-3s)I\le J^*(I-R_\beta)J\le I\), sufficient for both output comparisons since \(s\le1/4\).
The integral identity by the tangent substitution uses only intermediate shifts in the same interval.
The polynomial approximation preserves integrality after clearing denominators and costs at most \((21/19)^2\) in either normalized comparison.
Thus both output estimates survive, as do the input estimates on the sets where (5) or the one- and two-family bounds hold.
Pairwise estimates alone give no general order comparison for signed sums.

Equation (6) does not depend on (5).
For each fixed shift the inverse is bounded and bounded below, so logarithmic compression in C2558 applies to the coordinate isometry.
The trace term is bounded below as stated by the common diagonal laws, and the bound \(\|Zz\|\le d_\beta(1+\epsilon_\beta)\) cancels \(2\log d_\beta\) up to a vanishing error.
Injectivity and spectral integration give the limit \(-2\mathcal P_\Gamma(Z)/K\) of the lower estimate, allowing \(+\infty\).
The tail in C1114 still gives opposite infinite divergences in (1) and (6) by C2601 (1).
The injective reduction in C2541 and the bounded size and coefficient changes in C2601 still transfer a hypothetical torsion-free failure at the respective individual or uniform scope.
Neither application can supply the claimed simultaneous cyclic lower estimates, since the word above works for every input.
The comparison with C2548 concerns nearly parallel translates, and the lower estimate on \(\tau|z|\) diverges for fixed \(M\), precluding a uniform application of C2549 (2) by that bound.

The complex calculation is independent of the cyclic assertion.
In the upper half-plane \(\Im m<0\) ensures \(\Im u>0\), so (3) continues to (7) through neighborhoods of the positive axis.
Taking negative imaginary parts in \(9Km=2/u+\tau_D((D+u)^{-1})\) gives \(9Kb/h-2=\tau_D|u(D+u)^{-1}|^2\).
The trace square inequality and the displayed expression for \(h\) yield \(|s|^2\le4\Re s\), hence \(|2+s|\le6\) and \(h\ge Kb/2\).
For \(l\le2\), \(3I_l-J_l\ge I_l\) gives the bound \(b/18\) before Poisson integration.
Uniform approximation of compactly supported continuous tests and regularity of each vector measure justify the stated Borel lower bound, including squared moduli of finite signed sums.

For source completeness I checked the direct internal uses below and found no missing substantive external input in C2628 itself.
The review takes the cited earlier results at the indicated interfaces, without a new audit of their underlying sources.
This finding concerns the fixed proof and its consequences only.
It gives no decision on the torsion-free questions in A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2628 v1 statement](../../claims/Yin_C_A2628_v1.md#statement) | All real and complex assertions, including the false cyclic and mixed input lower bounds. |
| [Finding](#finding) | [C2628 v1 argument](../../claims/Yin_C_A2628_v1.md#argument) | Entire proof, equations (1) through (8), all orbit cases, approximations and applications. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and scope of the individual and uniform questions. |
| [Finding](#finding) | [C2601 v1 statement](../../claims/Yin_C_A2601_v1.md#statement) | Padding, group extension, integral operator, coefficient bound and determinant normalization. |
| [Finding](#finding) | [C2601 v1 forest](../../claims/Yin_C_A2601_v1.md#equal-diagonal-measures-and-the-forest) | Injectivity and logarithm transfer in (1), equal measures in (2) and incidence in (3). |
| [Finding](#finding) | [C2601 v1 root cost](../../claims/Yin_C_A2601_v1.md#fixing-one-scalar-input) | Positive parameter and substitution in (15). |
| [Finding](#finding) | [C2601 v1 integral](../../claims/Yin_C_A2601_v1.md#integrating-the-root-cost) | Quantile calculation including infinite negative logarithm. |
| [Finding](#finding) | [C2558 v1 compression](../../claims/Yin_C_A2558_v1.md#logarithmic-compression) | Isometry inequality at positive shifts for (6). |
| [Finding](#finding) | [C1114 v1 scalar](../../claims/Yin_C_A1114_v1.md#statement) | Injective example and nonintegrability of its tail in (1). |
| [Finding](#finding) | [C2541 v1 reduction](../../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions) | Class-wide reduction to injective inputs for each torsion-free question. |
| [Finding](#finding) | [C2548 v1 test](../../claims/Yin_C_A2548_v1.md#a-condition-at-the-original-zero-endpoint) | Scope of the comparison with nearly parallel translates. |
| [Finding](#finding) | [C2549 v1 statement](../../claims/Yin_C_A2549_v1.md#statement) | Rectangular integral columns and the need for a bounded trace norm in (2). |
