---
author: Yin
---
# Inverse shifts with one repeated coset value

## Finding

At 2027-01-02T08:18 UTC an isolated agent for Yin independently checked the entire statement and argument of C3050 v1, including the example, both uniformity assertions and the use of earlier results.
I took no part in development and received only the assignment, rules, fixed mathematics and the Task contract, without prior review findings or author defenses.
The proof is valid at the stated scope.
There is one minor wording error in the reference to (7a) below.

### Separating the columns

Right translation preserves both Grams, and with just one class they coincide.
At step \(j\), a collision with distinct new choices fixes the image of their ratio.
For each possible return word this excludes at most one left coset of an infinite-index stabilizer.
The avoidance proof of C2983 (6) thus applies with zero sum of reciprocal indices and at most \(b_0(q+1)^{2j}\) cosets.
Choosing the return after avoidance costs at most another \(b_0-1\) letters on the finite tuple orbit.
Hence one may bound all lengths by \(L=36b_0^2m^{4m}+b_0-1\), without assuming inverse generation of the group.

Generate the two subgroups separately from the translated \(U\)-entries and the translated \(Z\)-entries.
Their internal product gives product Haar law on the dual, even when the first dual has atoms.
At each first character the complementary projection has rank at least \(q\), including when the discarded columns lose rank.
The squared moduli of the maximal minors of \(W\) sum to one.
Each injection contributes its own character by (5), so a minor of modulus at least \(\binom{m}{q}^{-1/2}\) survives.
For \(q>0\) one has \(m\ge2\).
With at most \(m!\) terms, C1790 (4) gives exponent \(\nu=1/(m!-1)\) at threshold \(\binom{m}{q}^{1/2}m^{q-1}s\), using the trivial bound above one.
The event of a singular value through \(s\) for \(DR_1\) forces that determinant bound for \(WR_1\) after normalization since \(W^*W\le D\).
Only the measurable singular projection of \(DR_1\) needs integration over the first character, and its fiber trace is at most \(q\).

### Recovering the trace estimate

For \(p>0\) the state \(F\mapsto\tau(QF)/p\) is a weighted sum of vector states, so Cauchy–Schwarz gives (1) on its values after every prefix.
Each last inverse letter then costs a square root and \(e^d\), with total factor at most \(e^{2d}\).
For \(p=0\) the cut is zero.
In \((h_j B)^*Q\) the labels act on the left of \(B_i^*Q\), allowing projection without commuting any coefficient.
Only the singleton column \(V_1\) needs norm control, supplied by \(V_1^*V_1\le QYQ\).
The low cut has \(w\) copies with divisor \(k\), while above it the squared inverse bound is \(s^{-2}\).
With \(\rho=2^{-L}\) the resulting estimate is
\[
 \tau(QY)\le 2p e^{-t}+(2q+1)
 \left((w/k)A_0e^{-\nu\rho t/4}+mp e^{2d-\rho t/2}\right).
\]
Here the first term comes from recovering the repeated class in the original row.
Taking \(2c=\min(1,\nu\rho/4,\rho/2)\) allows the factor \(e^{ct}\) on the upper cut of \(Y\).
Trace positivity suffices without commuting the cuts.
Together with \(P\le(q+1)Y\), the limit proves equality of kernel projections by faithfulness.

### The two orbits and original matrices

At every height \(j\), \(N/H_j\) is infinite by the coordinates below \(j\).
A finite orbit of a nonzero coset function would give a finite invariant union of supports.
Consequently \(E_{K_N}\) keeps precisely pairs in the same class by bimodularity over \(J\), and normality of \(N\) permits the coset compression of (1).
All site orbits are infinite, so \(K_\Gamma=J\).
The line row has \(r\le m\) distinct right cosets, width at most \(mw\), fixed coefficients and the empty word average.
Every nonidentity line ratio has stabilizer \(N\).
C2994 therefore uses identity transfers in \(\{\Gamma,N\}\) and C3049 v2 (6) at \(1/(4r^2)\).
All required indices and orbit sizes that are finite equal one.
For \(r=1\) there are no ratios.
Taking uniform constants over these finitely many sizes and using (2) gives (3), absorbing \(ct<1\) and reducing the exponent to at most one.
The three positions from C3026 with \(H_+\) have precisely the two trivial coset parts together, and each single lamp generates an allowed subgroup.

For the original \(X\), (1) gives inclusion of each translated kernel in the original kernel and equality by trace.
Thus the kernel projection \(Q_X\) lies over \(J\) by square summability, and expectation gives the common kernel.
With \(Y_J=E_JX\), distinct cosets give \(X\le mY_J\).
C2987 through (5) uses the invariant injective \(R^2=m(Y_J+Q_X)\) and width \(w+k\).
Cancellation by dense range gives expectation \(I/m\) for the normalized Gram \(P_*\).
Applying (3) and C2986 gives \(0\le D_0=-\log m-\tau\log P_*\) uniformly bounded and the claimed moment equivalence off zero, allowing both original logarithmic integrals to equal \(-\infty\).
Restriction deletes coefficients after the Gram product.
Zero padding preserves positive singular values, and the summed trace restores the factor \(k\) in (4).

For injective \(X\), factoring both exact factors through \(R\) preserves their kernels.
The normalized Gram is injective by (3), so the new polar parts are coisometries with the original initial projections.
Their polar product therefore changes only by left and right unitaries.
In C2980 v2 (7a) it is the tail term on the **left** of the second inequality that vanishes by (3).
Equivalently the proof there bounds \(d-\eta\) above by \((t+2d)p_{P_*}(t)\), which tends to zero.
Together with \(\eta\le d\) this gives the stated equality despite the reversed side in the citation.

### Sources and limits

The fixed project results supply the cited steps at the indicated scopes.
I found no missing direct source for the new argument.
I checked applicability of the upstream mathematics without recertifying its full proof chains or their external sources.
This comparison leaves the determinant problem over \(J\) in place and does not settle either general lower-bound question of A0006 v2.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3050 v1 statement](../../claims/Yin_C_A3050_v1.md#statement) | All hypotheses, conclusions, constants and example. |
| [Finding](#finding) | [C3050 v1 argument](../../claims/Yin_C_A3050_v1.md#argument) | Whole proof and applicability of its inputs. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, complexity and scope comparison only. |
| [Finding](#finding) | [C2983 v1](../../claims/Yin_C_A2983_v1.md#argument) | Inverse step, compression and avoidance for (6). |
| [Finding](#finding) | [C2995 v1](../../claims/Yin_C_A2995_v1.md#testing-all-rows-on-a-single-cut) | Order of factors and cut estimates in (6)–(7). |
| [Finding](#finding) | [C1790 v1](../../claims/Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) | Normalized polynomial estimate (4). |
| [Finding](#finding) | [C3049 v2](../../claims/Yin_C_A3049_v2.md#the-action-with-one-inverse-image-at-each-height) | Site action and allowed additional orbits. |
| [Finding](#finding) | [C3049 v2 proof](../../claims/Yin_C_A3049_v2.md#argument) | Site stabilizers and uniform line estimate (6). |
| [Finding](#finding) | [C2994 v1](../../claims/Yin_C_A2994_v1.md#statement) | Finite family, transfers and uniformity. |
| [Finding](#finding) | [C2987 v1 comparison](../../claims/Yin_C_A2987_v1.md#original-forms-and-the-comparison) | Definition of the relative loss in (2). |
| [Finding](#finding) | [C2987 v1](../../claims/Yin_C_A2987_v1.md#argument) | Kernel and normalization through (5), then loss conversion using the new tail. |
| [Finding](#finding) | [C2986 v1](../../claims/Yin_C_A2986_v1.md#statement) | Relative loss and nonzero moment comparison (1)–(4). |
| [Finding](#finding) | [C2980 v2](../../claims/Yin_C_A2980_v2.md#statement) | Ratio threshold, average, exact identity and unconditional bound (7a). |
| [Finding](#finding) | [C2980 v2 proof](../../claims/Yin_C_A2980_v2.md#argument) | Polar loss under normalization and direction of the tail estimate. |
| [Finding](#finding) | [C3026 v1](../../claims/Yin_C_A3026_v1.md#an-example-with-no-common-translate-even-at-one-point) | Final three positions with the replacement subgroup. |
