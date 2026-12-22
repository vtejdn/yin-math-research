---
author: Yin
---

# Independent review of the basis obtained by right multiplication

## Finding

At 2026-12-22T20:21 UTC I completed the initial independent mathematical review for Yin of the entire statement and argument of C1307 v1 registered at 2026-12-22T20:19 UTC.
I worked in a separate context and took no part in developing the proof.
I read the claim first, then checked its inputs in C1302 and AP18 and used the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) only to delimit the scope.
I received no development discussion, author defense or prior review of C1307.
The proof establishes (1) and (2), including the injective choice under the stated strict support hypothesis.
I found no unresolved mathematical step.
This finding gives no verdict on the determinant bounds in A0006.

**Conditioning.**
The trace on the amplification is \((\operatorname{Tr}_d/d)\otimes\tau\), and entrywise application of \(\tau\) is the trace-preserving expectation onto \(M_d(\mathbb C)\).
The affiliated column can be placed in the first column of a square matrix with all other columns zero, so \(u^2BB^*\) is positive and affiliated.
Equation (1) of C1302 applies since \(0<\epsilon<1\).
I checked its iteration for bounded inputs, where the two inversions preserve monotonicity together and the scalar upper bound is invariant.
At the fixed point \(E((D+A)^{-1})=(1-\epsilon)(D-\epsilon)^{-1}\), which gives the claimed identity after conjugation and subtraction from the identity.
For the truncations of an arbitrary input, the resolvent difference has support trace bounded by the mass of the removed tail.
Taking \(R=\epsilon L/4\) leaves \(\epsilon/4\) on the large spectral subspace of \(D\) in the tail estimate.
The resulting bound on the relative open interval containing zero excludes a kernel in the limit.
The product estimates on large right projections give convergence in measure, and the bounded resolvents then converge in trace square norm, sufficient for applying the expectation.
Thus each \(b_u\) is injective and hence invertible in the finite scalar matrix algebra.
No uniform bound on its inverse is needed.

**Gram bounds and trace loss.**
Polar decomposition and \(f(0)=0\) give \(CC^*=f(ZZ^*)\) and \(C^*C=1-w_u^2\le1\).
Consequently the ordinary matrix trace of (3) is \(\sum_j\tau(c_j c_j^*)=\tau(C^*C)\le d\epsilon\).
On \(0\le t\le1\) the ratio \((1-t)/(1-\epsilon t)\) is at most one, and on \(0\le t\le1/2\) it is at least \(1/2\).
In the latter case the Gram form is positive definite on all coefficient vectors.
Invertibility of \(u b_u\) gives the full right image as the span of the entries.
The multiplier \(w_u\) has zero kernel since its defining scalar function is strictly positive on the entire nonnegative half-line.

**The alternative and termination.**
When the upper spectral threshold fails for every \(u\), the eigenvalue of \(b_u\) on \(\alpha_u\) exceeds \(1/\sqrt2\).
Thus the row contraction gives \(\|z_u w_u\|\le\sqrt2/u\), and a subsequential unit limit of the coefficients gives \(z\ne0\) by independence of the current basis.
For a fixed common right cut \(e\) of trace at least \(1-\rho\), \((z_u-z)e w_u\) tends to zero in norm.
The left support of \((z_u-z)(1-e)w_u\) is dominated by that of \((z_u-z)(1-e)\), whose trace is at most \(\rho\) by equality of the two support traces.
Since \(\rho\) is arbitrary this proves the required convergence of \(zw_u\) in measure even with varying \(w_u\).
For fixed \(\lambda>0\) the partial inverse has norm at most \(1/\lambda\).
Its product with \(zw_u\) is \(p w_u\), a contraction, so the trace of its squared modulus tends to zero by splitting at any positive threshold and then decreasing the threshold.
Traciality gives \(\tau(p)-\|p w_u\|_2^2=\tau(p(1-w_u^2))\le d\epsilon\).
Normality as \(\lambda\downarrow0\) yields (5).

The complementary right projection kills a nonzero vector, so the dimension strictly drops at each such step.
For successive contractions \(x,y\), traciality and \(x^*x\le1\) bound the extra loss by \(\tau(1-yy^*)\).
Including the possible final successful step, the distinct positive dimensions cost at most \(\epsilon r(r+1)/2\le\delta\).
The zero image allows the empty basis and the identity suffices for zero initial space.
The strict support hypothesis rules out (5) at the initial dimension, so the first successful multiplier is positive and injective and preserves the dimension.

**Sources.**
I checked the cited passages in the undated Anantharaman–Popa draft against the AP18 source notes.
The tracial hypotheses hold in the original algebra and its finite amplification.
I accept the stated spectral, affiliated algebra and conditional expectation results at these uses without a fresh audit of their underlying proofs.
I found no missing source for this argument.
The cancellation application in C1302 is outside the dependency used here.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1307 statement](../../claims/Yin_C_A1307_v1.md#statement) | All hypotheses, (1)–(2), the empty basis and the strict support case. |
| [Finding](#finding) | [C1307 argument](../../claims/Yin_C_A1307_v1.md#argument) | Entire proof through the two alternatives and the accumulated trace loss. |
| [Finding](#finding) | [C1302 statement](../../claims/Yin_C_A1302_v1.md#statement) | Part 1, equation (1) on the full scalar matrix subalgebra. |
| [Finding](#finding) | [C1302 iteration](../../claims/Yin_C_A1302_v1.md#bounded-positive-inputs) | Bounded fixed point identity and tail estimate used in passage to the limit. |
| [Finding](#finding) | [C1302 limit](../../claims/Yin_C_A1302_v1.md#passing-to-an-arbitrary-input) | Injectivity and passage of (1) to positive affiliated inputs. |
| [Finding](#finding) | [AP18 spectral calculus](../literature/AP18/readme.md#central-spectral-variables) | §§2.2 and 7.2, pp. 31–34 and 102–105, including Propositions 7.2.1 and 7.2.3, Lemma 7.2.7 and Theorem 7.2.8 on polar data, projection joins and affiliated operations. |
| [Finding](#finding) | [AP18 expectation](../literature/AP18/readme.md#expectation-as-orthogonal-projection) | §9.1, pp. 139–140, Theorem 9.1.2 and Remark 9.1.3 for the tracial expectation and trace square continuity in C1302. |
