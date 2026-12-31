---
author: Yin
---
# Subgroup expectations of the Walsh graph projections

## Finding

At 2026-12-31T09:46 UTC an isolated agent for Yin independently checked the entire statement and argument of C2717 v1 and found them valid.
The reviewer had no part in developing the proof and read the fixed claim, the Task contract and the indicated mathematical passages without prior assessments, reviews or development discussions.
The review takes C2571 (1) and C2708 (1) as input theorems and checks their applicability here.

**The subgroup and the variance.**
For \(a,q\in D\) with \(hqh'\in H\), the product \((hah')(hqh')^{-1}=haq^{-1}h^{-1}\) puts the allowed \(a\) exactly in \(Kq\).
Fourier restriction therefore gives \(hZqh'\), up to the entry sign.
Its squared modulus is conjugate to \(|Z|^2\), whose trace law is unchanged on passing from \(D\) to \(\Gamma\) by decomposition over right cosets.
An empty intersection gives defect one.
In (4) the two moduli agree and at each fixed \(u\) the denominator has at most finitely many circle zeros.
Multiplying the numerator by \(q^{-1}\) leaves at most six terms in each of \(A,B\), each with coefficient \(\ell^1\)-norm at most twelve.
These bounds also cover \(F=1\).

If every polynomial (5) vanished identically, averaging the resulting almost everywhere equality over the annihilator would give \(f=Z\), hence zero defect.
Otherwise orthogonality on the annihilator, after collecting identical restricted characters, bounds the squared \(L^2\)-norm of a nonzero coefficient below by one.
Compactness gives one translation attaining modulus at least one.
On the invariant set \(Y\) the squared difference integral is at most \(4s\Pr(Y)\), since the conditional variance is \(1-|Z|^2\).
Consequently on at least half the set the modulus of (5) is at most \(12^2\sqrt{8s}\).
C2708 (1) applies with \(A=L=D\) in its notation, at most 72 distinct frequencies and the singleton constant function, since a nonzero exponential polynomial is analytic and cannot be flat.
Normalization by the largest coefficient can only decrease this threshold.
The exponent is half the input exponent, with the probability bound one covering larger thresholds.
All constants are independent of the frequencies, subgroup and coset.

**Trace and projection bounds.**
For a square contraction polar decomposition matches the nonzero singular parts and gives equal traces to the two kernels.
Below \(1/2\) only the lower branch contributes, with \(1-2s\le t<1\), hence \(0<1-t^2\le4s\).
This verifies (6) even with an atom at \(t=1\).
When \(v\in H\), bimodularity removes both conjugations and each column of the monomial blocks contributes just one scalar defect.
Centrality cancels both cross terms for \(U\), while \(\alpha^2+\beta^2=1\) gives unitarity and the two displayed defects scaled by \(\beta^2\) after expectation.
One can use the scalar estimate up to \(s=\beta^2/4\) for both matrices and the full trace above that threshold.
When \(v\notin H\), the norm bound \(\beta\) gives the gap \(1/5\) for the enlarged projection.
Equation (3) uses this same hypothesis and \(H\)-bimodularity.
The restriction is essential since \(H=\Gamma,\ J=I\) would violate its lower bound.
Summing the estimates costs only the matrix size, and integrating \(s^{\gamma-1}\) gives the asserted uniform bound per input.

**Simultaneous choice for the original projection.**
Doubling admits one separate pair per summand for every sufficiently large dyadic \(N\), independently of \(H\).
The full padding flips the low bit and the selected pairs preserve parity.
Thus \(E_H V_0=0\) for \(m>1\), and the opposite-parity terms of \(V_0P\) vanish for even or infinite \(m\).
For \(P_*\) the free high bits impose the same block of sixteen, and the low bit imposes equal parity with total weight \(1/8\).
Each parity class has eight indices spaced by two, so the largest surviving residue class has size at most \(\lceil8/(m/\gcd(2,m))\rceil\), or one at infinity.
The positive two by two block form bounds each expected partial isometry by \(\|E_HP\|\).
This gives at most \(6/8\) for odd \(m\ge3\) and at most \(4/8\) for even \(m\ge4\) or infinity.
For \(m=2\) the equal or zero blocks on each pair factor through the identity on the low bit.
On each parity the common central power cancels, leaving the high-bit Walsh matrix and powers of \(v^2\) in the subgroup algebra.
The monomial argument then applies with defect one on unused coordinates.
Together with \(m=1\) these cases exhaust arbitrary subgroups, including those mixing the two factors.

**Integral realization and interior shift.**
For odd \(r\), C2571 (9) is used only once in each mixed summand of \(H_r^2\), preserving its factor order.
The doubled list has mean \(2q_0H_r^2/N\) on each diagonal block, and distinct outer residues kill all other means.
The general list gives the same conclusion with its own positive scalar and norm below \(1/2\).
The shifted absolute value has copies of the mean divided by two, with the additional factor \(\beta\) for \(U\).
A fixed positive multiple of \(H_r^2\) is injective and retains the divergent logarithm by C2571 (1).
The injective left denominator and common Walsh normalization in C2571 work in every ordering.
The two substitutions respectively impose \(5x_1=3Vy_1+4vy_2\) and \(5x_2=3V^*y_2-4v^{-1}y_1\) on precisely the original coordinates.

**Sources and limits.**
The fixed passages supply the required nontrivial inputs.
C1597 describes an optional logarithmic comparison and C2711 motivates the test.
Neither supplies a step in the power estimate.
This review does not reprove the input theorems or audit their upstream sources.
The unshifted estimates concern these full projections and leave the general tests with integral matrices in A0006 v2 unresolved.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2717 v1 statement](../../claims/Yin_C_A2717_v1.md#statement) | All quantifiers, both projection families, uniform bounds, shift and the conditional comparison (3). |
| [Finding](#finding) | [C2717 v1 argument](../../claims/Yin_C_A2717_v1.md#argument) | Whole proof including subgroup restriction, variance, singular laws, placement, all orders of the central generator and the integral equations. |
| [Finding](#finding) | [C158 v3 subgroup coordinates](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Right coset decomposition for the trace law. |
| [Finding](#finding) | [C2571 v1 statement](../../claims/Yin_C_A2571_v1.md#statement) | Group, infinite order, odd parameter, injectivity and tail in (1). |
| [Finding](#finding) | [C2571 v1 Walsh construction](../../claims/Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary) | Circle quotient, (9), signed monomial list, padding, size and mean. |
| [Finding](#finding) | [C2571 v1 integral equations](../../claims/Yin_C_A2571_v1.md#integral-equations-for-the-projection) | Left clearing and exact graph coordinates. |
| [Finding](#finding) | [C2708 v1 statement](../../claims/Yin_C_A2708_v1.md#statement) | Hypotheses, normalization and uniform constants of (1). |
| [Finding](#finding) | [C1597 v1 statement](../../claims/Yin_C_A1597_v1.md#statement) | Context of the optional positive elimination comparison only. |
| [Finding](#finding) | [C2711 v1 comparison](../../claims/Yin_C_A2711_v1.md#a-finite-comparison) | Definition of the expectation test and trace convention. |
| [Finding](#finding) | [C2711 v1 torsion-free questions](../../claims/Yin_C_A2711_v1.md#the-torsion-free-questions) | Scope of the motivating test only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the two lower-bound questions only. |
