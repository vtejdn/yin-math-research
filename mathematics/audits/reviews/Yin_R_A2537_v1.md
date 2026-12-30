---
author: Yin
---

# Independent review of the integral column estimates

## Finding

At 2026-12-30T14:33 UTC a separate agent for Yin reviewed the entire statement and argument of C2558 v1, including the final application.
The reviewer took no part in development and received the fixed mathematical inputs and applicable rules without development discussion or prior findings.
I verified (1)–(5) and the deductions from (3) of C2557, including the approximation estimates.
One size condition for invoking C2557 on the proposed sequence remains to be verified from the definition of the lift.

### Translations and signs

The resolvent comparison integrates in norm because the spectra are bounded away from zero and the difference decays quadratically at infinity.
For (7), \(VV^*\le YY^*\) gives the first comparison after conjugation by \(R\).
Passing to \(V^*R^2V\) and applying (6) gives the second, with no contribution from zero singular values.
The functional \(X\mapsto\mathrm t(HX)\) is positive by cyclicity, even when \(H\) and \(X\) do not commute.

For (8) the crossed sum is the trace Hilbert pairing of the list \(b_i b_j^*H^{1/2}\) with the list obtained by interchanging \(i,j\).
Its squared list norm is the uncrossed double sum in (8).
The other pairing gives \(\mathrm t(Hp^2)=\mathrm t H\), and the all-equal correction subtracts twice a sum of nonnegative terms.
The [convex hull argument](../../claims/Yin_C_A0125_v2.md#reduction-of-the-defect-with-one-more-group-element) works on the finite tuple since one simultaneous conjugation preserves the norm and every central pairing in each coordinate.
The bounded limits are central, so [AP18, Proposition 9.1.6](../literature/AP18/readme.md#central-averaging) identifies them with the indicated expectations.
This use needs no half-trace hypothesis.
Trace Cauchy–Schwarz gives convergence of the off-diagonal products after independent averaging.
The diagonal contributes at most \(\mathrm t H\), and the full sum of limiting products is at most \(h\,\mathrm t H\) since \(E_{\mathcal Z}(\operatorname{Tr}_h p)\le h\).

Since \(F\ne0\), the error allowance of \(\mathrm t H\) in the choice of finite law is positive.
Including the first moment gives the denominator bound \((2h+5)\mathrm t H\).
Discarding the high energies loses at most \(\mathrm t H/(2(2h+5))\) from the bounded right side of (7).
When \(W=0\) the energy vanishes almost surely.
The norm bound follows from the squared norm \(N\) of the signed column of unitaries, so all three bounds hold for the same choice.

### Free generators

Right cosets preserve the regular trace and order, so only the subgroup with the specified free basis is needed.
The projections onto words beginning with distinct oriented letters have orthogonal ranges.
A nonidentity syllable from \(K\) sends each positive first-letter range outside all such ranges.
This proves the stated compression identity and the bound \(\|C_1\|^2\le\mathrm t p\).
The row of blocks \(o_i S_{u_{ij}}\) has diagonal reverse product bounded by the identity, and its range lies in \(p\).
Consequently \((r-1)p\le C_2 C_2^*\le rp\).
Both adjoints vanish on \(1-p\), and the lower bound on \(p\) for the norm of their sum on unit vectors is \(2\sqrt h-\sqrt h\).
This gives (2) after squaring and conjugation, also for singular \(FF^*\).
Conjugating by \(A^{1/2}\) gives the bound on each diagonal block of \(Z^*AZ\).
In the logarithm estimate the second factor reduces to \(I+M_2^{1/2}(I+M_1)^{-1}M_2^{1/2}\) under the trace.
Subadditivity and invariance under permutations of the subgroup basis therefore give (3) for every column.

### Energies and scope

I used [HS07, Propositions 2.5–2.6](../literature/HS07/Yin_U001.md#affiliated-logarithms) only for bounded factors in the finite tracial algebra, multiplying normalized logarithms by the matrix size.
In (9) all factors and their product are injective, so counting or omitting the kernel gives identical values even if the determinant vanishes.
The middle factor has finite logarithm.
For either choice of energy the trace energy divided by \(E(z)\) is at most one.
For (5), \(c+E\le(1+c)(2+E)\) suffices for the stated constant.

For fixed \(t>0\) every inverse square root column has nonzero energy at most one for both choices.
The rational polynomial approximants have eventually nonzero columns, and clearing denominators cancels exactly in the quotient.
Summing the coordinate compressions and then applying monotone convergence gives the lower bound in (4), including \(+\infty\) when the negative logarithm diverges.
For injective \(X\) one has \(\|X^*X\|_{\ell^1}\le\|X\|_{\ell^1}^2\) and \(\mathcal P(X^*X)=2\mathcal P(X)\).
I checked the class quantifiers against [C2021](../../claims/Yin_C_A2021_v1.md#statement) and the effective comparisons in [C2550, test 3](../../claims/Yin_C_A2550_v1.md#statement).
These inputs concern the torsion-free class as a whole.
The denominator clearing supplies no bound on the unnormalized energy, and no part of the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) is settled by this equivalence.

### Squared lift and input limits

The [C2557 statement](../../claims/Yin_C_A2557_v1.md#statement) gives its large-volume construction for \(D\le k/16\) and sufficiently large \(m\).
Its [estimate of the volume](../../claims/Yin_C_A2557_v1.md#consequences-of-the-support-estimate) uses \(J-h\ge k/2\) in that range.
To apply it from bounded \(D\) alone one must check that the proposed sequence reaches this range for arbitrarily large \(m\), for example by verifying \(k(m)\to\infty\) for the specific lift.
The polynomial upper bound on \(k\) does not imply this growth.
I could not verify the order formula from the assigned inputs, which exclude the original lift construction.
This qualification affects only entry into the application.

Once in that range, the [integral right inverse and bounds (3)](../../claims/Yin_C_A2557_v1.md#large-volume-over-the-subgroup-of-the-last-block) ensure \(FF^*\) is boundedly invertible and \(h\log B=O(\log(2+m))\).
Both choices then give \(L(z)\gg mk\) while both energies are polynomially bounded.
Thus the ratio in (5) grows at least as fast as \(mk/\log(2+m)\) in both groups.
The free product is still torsion-free since both factors are torsion-free and cyclically reduced words of syllable length at least two have infinite order.
Integrality gives \(\|Az\|_{\ell^1}\le\tau(z^*A^2z)\le cB\) and \(\|z^*Az\|_{\ell^1}\le\tau((z^*Az)^2)\le B^2\).
The [finite section estimate](../../claims/Yin_C_A2557_v1.md#expansion-of-an-approximating-support) applies with one input coordinate in either group since \(\tau(z^*Az)\le B\le hB\) and the left side can start from \(L(z)/h\).
The section determinants remain positive integers in the free extension and \(w\le\sqrt c\,u\) still holds.
Thus bounded \(u\) forces \(\gamma(L)\gg mk\), and bounded \(\gamma(L)\) forces \(\log(1+u)\gg mk\).

The source checks used the recorded AP18 and HS07 statements and the fixed Claim interfaces above.
I did not re-audit the original source proofs or the upstream reductions.

## Supplement on the order of the squared lift

At 2026-12-30T14:36 UTC the same independent reviewer checked the remaining size condition using the construction parameters and order formula in [C2552 v1](../../claims/Yin_C_A2552_v1.md#the-stable-letter), supplied after the [initial finding](#finding).
I used the initial finding for all unchanged parts of C2558 v1.
The [input of C2557](../../claims/Yin_C_A2557_v1.md#statement) is \(X_\beta\) of C2552 (2) at the least integer correction.
Choosing \(\beta\) in \(X_\beta=A_0+\beta H_J\) and squaring this matrix both preserve its order \(k\), measured before any stabilization.
With \(l=m+1\), \(q=2^e\asymp m\) and \(s=\lfloor q/20\rfloor\), the order is
\[
 k=16 e q (sl)^5\asymp m^{11}\log(2+m).
\]
Indeed \(q/40\le s\le q/20\) for \(q\ge40\), and \(e=\log_2 q\).
If \(D\le D_*\) on an unbounded sequence of \(m\), every sufficiently large \(m\) in that sequence satisfies \(k(m)\ge16D_*\ge16D\).
Thus C2557 applies and gives \(J-h\ge 3k/4-4D\ge k/2\), as required for the volume estimate.
This resolves the only outstanding condition in the initial finding and completes independent coverage of C2558 v1, including its conditional application.
Whether such reductions can keep \(D\) bounded for arbitrarily large \(m\) remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Supplement](#supplement-on-the-order-of-the-squared-lift) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2558_v1.md#statement) | All quantifiers, both groups, both energies and the squared lift consequence subject to the size check above. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2558_v1.md#argument) | Entire proof and direct input uses, with entry into the size range of C2557 unresolved. |
| [Supplement](#supplement-on-the-order-of-the-squared-lift) | [Statement](../../claims/Yin_C_A2558_v1.md#statement) | Full statement using the initial finding and the verified size condition for bounded \(D\) along an unbounded sequence of \(m\). |
| [Supplement](#supplement-on-the-order-of-the-squared-lift) | [Argument](../../claims/Yin_C_A2558_v1.md#argument) | Entry into the application rechecked, with the initial finding retained for all other steps. |
| [Supplement](#supplement-on-the-order-of-the-squared-lift) | [C2552 parameters](../../claims/Yin_C_A2552_v1.md#the-stable-letter) | Parameters and order of the matrix in (2). |
| [Supplement](#supplement-on-the-order-of-the-squared-lift) | [C2557 input](../../claims/Yin_C_A2557_v1.md#statement) | Identification of the original order and applicability of the size threshold. |
