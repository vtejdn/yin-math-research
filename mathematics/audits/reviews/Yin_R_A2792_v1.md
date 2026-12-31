---
author: Yin
---

# Review of division by the common output difference

## Finding

At 2026-12-31T20:03 UTC an isolated agent outside proof development reviewed the whole statement and argument of C2804 v1.
The agent received the mathematical texts identified below and the applicable rules, with no prior findings, development discussion or author defense.
I checked the cited mathematical interfaces at the indicated scopes without reauditing the underlying proofs or external sources.

The matrix and private-position assertions, the alternatives for torsion-free \(C/Z\), and the logarithmic estimate (7) hold.
Two facts about the particular equal-weight construction remain unverified from these inputs, namely the denominator bound on the original rows and the identification of the data group with the triangle presentation.
I therefore give partial positive coverage and leave unconditional acceptance of the entire statement open.

### Separation, projection and division

Since \(z\) has infinite order, matching two exponents on the input side gives a unique ratio, and matching intermediate exponents gives multiplicativity of \(\lambda\).
In (1) the circle law gives full support for \(1-z\).
The right inverse \(F\) forces full final support for \(Y\), hence full initial support by the summed finite trace and polar decomposition.
Thus \(FY=I_k\).
For \(u=c x_i\) the fraction in a summand of (8) has the form
\[
                g(1-z)^{-1}u=gu(1-u^{-1}zu)^{-1}.
\]
Its denominator is primitive on \(u^{-1}Zu\).
If two such subgroups for \(u=c x_i\) and \(v=d x_j\) share a nonidentity element, then \(vu^{-1}\in C\), so \(x_j x_i^{-1}\in C\).
Across distinct blocks the left cosets thus intersect in at most singletons.
In C2797 (1) use scalar rational coefficients on the chosen block and the affiliated spaces of all other blocks and the identity singleton on the other side.
The resulting singleton fractions have rational coefficients, giving finite rational support before and after right translation by \(x_i^{-1}\).

A common positive multiple \(m\) exists on the finite supports.
Moving \(1-z^m\) past \(c\) puts \(1-z^{\lambda(c)m}\) on its left, and the Laurent quotient has coefficient sum \(\lambda(c)m\) even for negative exponents.
On the set of left cosets \(xN\), right multiplication by \(C\) descends because \(N\lhd C\).
It acts within each \(xC\) by the regular right action of \(C/N\).
Thus (9) projects to zero on the left and to \(m\) times (2) on the right, with no quotient group of \(G\) required.

For \(Z\lhd C\), the sign is constant on \(cZ=Zc\).
A nonzero column of the second factor in (2) gives a nonzero square-summable vector in the kernel of \(\pi_Z(A)\).
The kernel projection then has positive trace by faithfulness.
If all the factors vanish, each entry has zero sum on every \(Zc x_i\).
Pairing opposite signs costs at most half the total absolute coefficient sum and gives the claimed left factor with unrestricted interval lengths.
Cancellation in (1) gives \(VA=I_k\) and direct finiteness gives \(AV=I_k\).
The matrices \(V\), \((1-z)I_k\) and \(Y\) are bounded and injective.
The ordinary and omitted-zero logarithms therefore agree, and the circle integral of \(\log|1-e^{it}|\) is zero for normalized measure.
C513 gives the asserted equality with the summed trace.

### Private positions and dimension

For each fixed output row the common affiliated column is \(a(Y^{(0)})^\dagger e_r\).
The left coset \(w_j Z\) becomes \(w_jg_j^{-1}(g_j Z g_j^{-1})\) under right translation, so the coefficient one survives.
C2802 (1) puts the conjugates in a common cyclic group.
Equating nonzero powers with the representative on that row yields precisely \(g_{j(r)}^{-1}g_j\in C\).
Equality of two left \(H\)-cosets would give \(g_l=g_jh\) and then \(W_l=W_jh\), contradicting the private coordinate on \(w_jH\).
These steps use no bounds or denominator restrictions on other positions.

When every row occurs, each output coordinate lies in the affiliated range, and equality of initial and final traces gives \(n=k\).
The selected columns give (1) after the stated row normalization.
For the negative sign, \((1-z)^{-1}c_j(1-z)=-z^{-1}c_j=-c_jz\), confirming (10).
With common representatives of \(xC\), projection modulo \(Z\) therefore places all columns in the range of the same matrix.
On restriction to \(H/Z\), each private pair gives a separate translated copy of the input scaled by \(1/a\), so the closed column range has dimension \(|J|\).
Each diagonal of the larger range projection contributes its regular trace once for each left coset of \(H/Z\) in \(C/Z\), proving (6) at finite index without assuming normality of \(H\).

A nonintegral rank gives a nonintegral kernel dimension by subtraction from \(k\), also for the square Gram matrix.
For torsion-free \(C/Z\), C1114 then supplies the asserted individual divergence.
Otherwise a strict integral drop costs at least one.
At \(k=1\) the private term keeps the projected rank positive even at infinite index.
For \(K\lhd G\) inside \(H\) the coefficient \(1/a\) survives on \(w_{j(1)}K\), and a monomial inverse pair would force its reciprocal \(a\) to be integral.

### Equal weights and the remaining inputs

Centrality in \(H\) allows the right multiplier in C2801 (2) to pass through \(1-\zeta\).
The polynomial bounds on the total column count and \(D_0\), together with \(\log Q\ge P\log 2-\log P\), give \(2\sqrt{|J|}D_0/Q\le e^{-2c'P}\) for an absolute \(c'>0\) at large stages.
The private positions give a lower bound one for the input map regardless of the sizes of other entries.
The comparison in C2799 thus gives mass at least \((1-e^{-2c'P})|J|/M\) through \(e^{-c'P}\), since each assigned pair contributes at most the summed group trace.
This costs at least \(c'P(1-e^{-2c'P})|J|/M\) in the negative part of the logarithm.
The positive part is at most \(k\log(2+B)\) by the operator norm bound on \(Y^{(0)}\).
Unitary row normalization and (3) yield (7), independently of the two issues below.
The bound on the coefficient sum applies to \(Y^{(0)}\) and gives no bound on interval lengths in \(V\).

* The equality \(D_0 A=Q[W_{j(r)}]_r\) is exact.
  C2802 expressly places the extra rows in \((1/Q)\mathbb ZH\).
  For the original rows C2801 states membership in \(\mathbb Z[1/Q]H\), which allows \(1/Q^2\).
  The specified statements do not verify that a single \(Q\) clears the original coefficients of \(-B_*^{-1}V\) for the chosen representatives.
  The specific formula or a bound on those denominators is needed to certify integrality of \(D_0A\).
* C787 proves torsion-freeness after killing the central generator for its stated triangle presentation.
  The supplied statements do not identify the full data group across copies with such a presentation or verify the required link conditions for it.
  Torsion-freeness and centrality alone would allow \(H=\langle u\rangle\cong\mathbb Z\) and \(\zeta=u^2\).
  The presentation and the identification of its central generator with the residual element require a separate check.

These are limits on verifying the construction from the selected inputs.
Neither example refutes the particular construction.
In a torsion-free overgroup, a conjugator taking \(z\) to \(z^2\) destroys normality of \(Z\) in \(C\), while a square root of \(z\) gives torsion in \(C/Z\) whenever \(Z\lhd C\).
In the first case one can amalgamate \(H\) over \(Z\) with \(\mathbb Z[1/2]\rtimes\mathbb Z\), where the generator of the second factor acts by doubling, identifying \(z\) with the translation by one.
In the second case one can amalgamate with an infinite cyclic group over its subgroup of index two, keeping \(z\) central.
In both cases a cyclically reduced word of length at least two has powers of unbounded reduced length, so torsion would have to come from a factor.
No transfer realizing the limiting hypothesis in (7) has been established here, and this review gives no completion finding for A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2804 statement](../../claims/Yin_C_A2804_v1.md#statement) | Entire statement examined, with the two construction facts above left open. |
| [Finding](#finding) | [C2804 argument](../../claims/Yin_C_A2804_v1.md#argument) | All steps examined, including unrestricted auxiliary positions in (4), the finite-index comparison and the independent scope of (7). |
| [Finding](#finding) | [C2797 statement](../../claims/Yin_C_A2797_v1.md#statement) | Scalar rational specialization of the intersection formula. |
| [Finding](#finding) | [C2802 statement](../../claims/Yin_C_A2802_v1.md#statement) | Common cyclic subgroup criterion and precise placement conditions for equal weights. |
| [Finding](#finding) | [C2799 statement](../../claims/Yin_C_A2799_v1.md#statement) | Original rows, assigned pairs and trace conventions. |
| [Finding](#finding) | [C2799 dimension comparison](../../claims/Yin_C_A2799_v1.md#dimension-on-the-assigned-cosets) | Private coordinates and compression using the new residual norm. |
| [Finding](#finding) | [C2801 statement](../../claims/Yin_C_A2801_v1.md#statement) | Equal residuals, column count, multiplier bounds and stated coefficient ring. |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free implication from failure of complex strong Atiyah. |
| [Finding](#finding) | [C787 triangle presentation](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Quotient conclusion for the specified presentation only. |
| [Finding](#finding) | [C513 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Determinant multiplication for bounded injective square factors. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted-zero convention and scope of the conditional implications. |
