---
author: Yin
---

# Independent review of the estimate from one lamp direction

## Finding

At 2026-12-31T09:35 UTC a separate agent uninvolved in developing the proof independently checked the full statement and argument of C2716 v1.
The initial review used the mathematical texts identified below and the applicable rules, without development discussions, assessments or earlier findings.
I find the proof valid for the stated actions and all the indicated parameter choices, including the empty pivot.

### The trace and the eliminating row

Simultaneous right translation of both indices implements the change of base point by unitary conjugation.
Countability allows a common conull set for the entry identities, and bounded strong approximation gives measurable projections and polar parts.
For a positive field, zero integral at the identity forces every diagonal entry to vanish almost everywhere by covariance, hence the whole field vanishes.
The squared column norm integrates to the squared row norm by changing variables separately by each \(g\) and summing nonnegative terms.
This proves (5) with unnormalized matrix trace even for infinite \(\sigma(X)\).
Applying it to \(pZ\) gives (6) because its identity row is the constant row of \(Z\) restricted to \(\Omega\).

An adjoint support shift reads \(sg\) at \(g\), so the output projection after restriction is bounded by \(\operatorname{diag}(p^+-p,p^+,\ldots,p^+)\).
Subtracting its trace bound from \((r+1)M\) leaves \(M(1-\Delta)\).
The initial projection of the polar part of \(J_0P\) is \(P\) since \(K^*\) has zero kernel, and the final one is \(Q\le p\).
The regularized column lies in the kernel defining \(P\), giving both row identities in (7) by adjunction.
The compression function \(t/(t+\lambda)\) has square increasing to the support indicator.
This accounts for the entire trace of \(Q\) without a lower bound on the nonzero spectrum.

For \(r>0\) put \(B_E=K^{-1}bP_E\).
The cuts \(e_j=\mathbf1_{[0,j]}(|B_E|)\) make \(B_Ee_j\) bounded.
In particular \(KB_Ee_j=bP_Ee_j\) and \(Ze_j=(D-a)P_Ee_j+cB_Ee_j\).
Hence \(UcB_Ee_j=-VbP_Ee_j\) gives the claimed sign and order in \(UZ e_j=(UD-H)P_Ee_j\).
With \(A=(UD-H)P_E\), (6) and \(U^2\le p\) bound \(\mathcal T(Ae_jA^*)\) by \(M\|Z\|_2^2\).
The positive fields \(Ae_jA^*\) increase to \(AA^*\), so (5) gives (8) without commuting the cuts through any factor.
For \(r=0\) the terms involving the pivot disappear and one takes identity cuts.

### Frequencies, observation and integration

The coefficient of \(A_0s\) at \(k\) is the coefficient of \(A_0\) at \(ks^{-1}\) at the same base point.
Thus right multiplication by \(s\in L\) moves the coefficient at \(gl\) to \(gls\), and the Fourier representation gives the stated multiplier also for bounded spectral indicators.
Right support in \(p\) puts \(g^{-1}x\) in \(l\Omega\) for each contributing \(gl\).
Translating the intersection for two such positions by \(l_1^{-1}\) gives (1) with \(l_1^{-1}l_2\).
This controls the union of both supports, so partial Fourier transformation leaves a common interval of width at most \(n\), regardless of the other five frequencies.

On \(B_0\) the perturbation in C2621 vanishes.
The two factors of \(d\) each have small ball probability \(O(h)\) at radius \(h\) by the circle arc length formula.
Boundedness of \(F'\) therefore costs \(O(e^{-T/8})\) in the five variables without any independence assumption.
I checked the estimate used from C2715 (1), including the sign change around a simple zero, propagation over a fixed number of disks and the interpolation bound from separated nodes.
The branches \(F_0\) and \(F_0^{-1}\) differ by at least \(e-e^{-1}\) on the real axis, and taking the node count proportional to \(n+1\) absorbs the geometric contour error uniformly in the observed measure.
On the selected slices, squaring that estimate with the first polynomial scaled by \(w\) gives a factor at least \(e^{-T/2-C_2(n+1)(1+s)}\).
The norm on the observation set uses restricted Haar measure, so summation and integration of nonnegative terms give exactly (9).

In the limit the lost trace is
\(\mathcal T(P_Y(p-Q)P_Y)=\mathcal T((p-Q)P_Y(p-Q))\le M\Delta\)
by (5), without assuming commutation.
The full term is \(M\mu_5(Y)\) by (6).
For \(C_2c_0\le 1/2\) the remaining error after division is at most \(e^{-T}\), proving (3).
When \(a_0=c_0T/(1+s)\ge4\), the chosen integer \(n\) satisfies \(n\ge a_0/2\) and \(n+1\le a_0\).
The probability bound suffices for smaller \(a_0\).
The resulting estimate is numerical for each \(s\), so no measurable choice of actions is required.
Integration uses \(\int_0^\infty(1+s)e^{-s}\,ds=2\) and the slice identity also holds at \(\eta=0,1\).

### Applications and scope

The open balls separate as required and the inverse shifts enlarge the radius by at most \(H\).
The binomial expansion gives \(B=(r+1)((1+2H)^a-1)\) since \(n^{-k}\le n^{-1}\) for \(k\ge1\).
The line action satisfies the inversion relation even though the reflection has order two, and that relation kills the image of \(u\) under every real homomorphism.
Right cosets of the generated subgroup give identical copies of the convolution operators, preserving the affiliated inverse and the trace at the identity.
Restricting the error in C2712 (1) on the right to \(B_0\) only decreases its norm.
Thus bounded \(B\) forces bounded \(T\mu(E\cap B_0)\), excluding that sufficient test under these hypotheses.
Neither determinant question in the A0006 v2 contract is resolved by this exclusion.

The cited local passages supply the coefficient, the observation estimate and the precise test used here.
C2713 and C2714 provide comparisons whose needed steps are also justified directly in C2716.
I found no missing substantive source input in this proof.
This review does not cover the separate arithmetic construction of the coefficient, the consequences of the test in C2712 or the full Task dependency chain.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2716 statement](../../claims/Yin_C_A2716_v1.md#statement) | All quantifiers, estimates (3) and (4), examples and exclusion. |
| [Finding](#finding) | [C2716 argument](../../claims/Yin_C_A2716_v1.md#argument) | Whole proof including (5) through (9), limits, integration and applications. |
| [Finding](#finding) | [C158 subgroup inclusion](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Right coset decomposition for the support subgroup and affiliated units. |
| [Finding](#finding) | [C2621 variables](../../claims/Yin_C_A2621_v1.md#statement) | Cosine coordinates and positivity of the selected function. |
| [Finding](#finding) | [C2621 branches](../../claims/Yin_C_A2621_v1.md#flat-functions-and-two-analytic-branches) | Evaluation on the strict first region of C2716. |
| [Finding](#finding) | [C2622 coefficient](../../claims/Yin_C_A2622_v1.md#operations-on-the-lamps) | Formula (5), bounds on the primed function and factorization of the lamp difference. |
| [Finding](#finding) | [C2712 test](../../claims/Yin_C_A2712_v1.md#a-sufficient-test-for-negative-uniformity) | Hypotheses and incompatibility of (1) at bounded expansion cost. |
| [Finding](#finding) | [C2713 small values](../../claims/Yin_C_A2713_v1.md#counting-the-simultaneous-reads) | Exceptional measure for the two factors. |
| [Finding](#finding) | [C2714 normalization](../../claims/Yin_C_A2714_v1.md#a-finite-system-and-simultaneous-normalization) | Kernel projection and regularization used as a model for the field argument. |
| [Finding](#finding) | [C2715 estimate](../../claims/Yin_C_A2715_v1.md#statement) | Inequality (1) with moving common interval and restricted measure. |
| [Finding](#finding) | [C2715 recovery](../../claims/Yin_C_A2715_v1.md#recovering-the-two-coefficients) | Uniform analytic continuation and recovery of both coefficients. |
| [Finding](#finding) | [C2715 interpolation](../../claims/Yin_C_A2715_v1.md#interpolating-from-the-measured-set) | Dependence on degree and observed measure in (1). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
