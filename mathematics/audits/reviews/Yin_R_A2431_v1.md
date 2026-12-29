---
author: Yin
---

# Transfer matrices and logarithmic losses at network cuts

## Finding

At 2026-12-29T21:20 UTC I independently reviewed for Yin the entire statement and argument selected by [C2459 v2, initial decision](../../claims/Yin_C_A2459_v2.md#decision-initial).
I was an isolated agent outside development and revision of the proof.
I read the fixed proposal and then its cited mathematical inputs, without the previous version, prior reviews of this claim or development discussions.
I found no remaining gap in (1)–(12) or their stated consequences.

### Denominators and elimination

The Fourier supports of the finitely many coefficients generate a countable subgroup.
The coset inclusions in C764 preserve their joint trace with the new lamps and the independent central phase.
The lamp exponent sum is invariant under the group action, so twisting by its character fixes the coefficients and rotates both relay choices.
The mixed derivative in C468 applies after factoring out the fixed positive matrix, with cyclicity and the same trace on the nonzero singular spectra of the two rectangular products.
The regularized logarithms for a polynomial with constant term \(I\) decrease from a common upper bound on the circle.
Their limiting mean would be \(-\infty\) for a nonzero kernel or divergent negative tail in the product algebra, whereas the center value gives a nonnegative lower bound in the limit.
Character invariance transfers the resulting lower bound to the individual denominators.
For \(E\) the scalar mean is \(2\log^+s\), and the difference \((1-s^2)^2\) of the squared moduli in the contraction test holds off the null phase \(z=1\).
These facts give (7) and the stated bound by the sum of the squared entry norms.
Both group extensions have torsion-free kernels.

In (8), \(WK^{-1}L_h=[0\ \ h^{-1/2}I_M]\).
The congruence contributes \(-2\mathcal P(Q)-M\log h\) to the full trace logarithm by the triangular factorization of C675 and multiplicativity.
The assumed bound on the negative logarithm of \(Q\) puts \(K^{-1}\) in the logarithmic ring.
At fixed \(\epsilon\), the lower bound for \(S_h\) is at least \(\min(1,\min(1,\epsilon)/\|K\|^2)\).
The upper singular bound by one plus the singular function of \((K^{-1})^*JK^{-1}\) gives integrable domination.
C2423 gives convergence in measure under the products, hence convergence of singular functions almost everywhere.
In the remaining first block the identity supplies the lower bound and the block at \(\epsilon=1\) supplies domination.
This justifies the order of the two limits even for unbounded inverses.

### Comparison and rank

Each of the \(M\) rows in (9) uses an independent phase row with leading one and length \(1+n_i\) at each site.
Its expected Gram matrix is the identity, and C2452 gives cost at most \(48\) before the additional \(\log c_{1+n_i}\le1\) in C2449.
The deterministic weighted Gram sum has coefficient \(h\,\operatorname{Tr}(S_i)/d_i^2\) on \(L_i^*L_i\).
For an arbitrary competitor the normalized contribution of one scaled row has trace at most one by rank and contraction.
For the scaled rows the comparison via \(U\) uses only a contraction of the positive part of \(U^*U-I\).
On block \(i\) the trace of \(UU^*-I\) is at most \(d_i^2\), giving the stated Jensen term with mass \(m_i\).
The factor \(1/2\) in (8) gives exactly \(\alpha\).
The polynomial for the second comparison equals \(E(Y_0-VL)\) on the circle, so (8) adds precisely \(\beta\).
The two specified choices of \(d_i\) satisfy the advertised bounds by \(\log(1+x)\le x\) and \(\lceil\sqrt{n_i}\rceil^2\le4n_i\).
Unit triangular denominators have zero logarithm by the shear identity.

The scalar difference between the two regularizations has total variation \(\log2\).
Comparing each transfer to \(A\) avoids any common-extension assumption and costs at most \(M\log2\) twice.
The threshold infimum works at ties, at \(s=0\) by integrability of the positive part, and at full rank by monotone convergence of the truncated negative part.
Beyond the rank there is a strictly negative linear term as \(u\) tends to infinity.
This covers zero rank and infinite endpoint loss as well.
The two prefix comparisons force equal ranks by testing strictly between any two unequal ranks.
In (10) completing each touched block adds only new coordinate rows to the span.
Eliminating these coordinates leaves precisely \(K_S\), and factoring the selected equations of any competitor through the same stack gives the upper rank bound without logarithmic assumptions.

### Truncated losses

The excess in C2449 is \(r(R_I)-|I|-r\), yielding (11) with the strict upper count.
For full blocks the repeated stacks reduce by unitaries and bounded invertible scalings to single copies.
The coordinate elimination and its inverse are uniformly bounded, so the logarithms of the positive singular values change by a bounded amount at each index.
The identity summand increases the prefix length by its own rank without changing the negative loss, including at ties at one.

For the partial selection in the revision, duplication has uniformly bounded norm \(c_0\) and the additional coordinate rows cost at most \(|I'|-|I|\) in the upper count.
Testing the bound at \(c_0e^{-v}\) cancels that rank cost against the increased prefix length.
The resulting full-selection integrand is evaluated at \(v-\log c_0\).
The omitted initial interval costs at most \((r+|I|)\min(u,\log c_0)\), also when \(u<\log c_0\).
Thus (12) controls every partial selection from above and the full selections give the lower bound.
The chain in C2449 has at most \(M+1\) terms, with uniform row norms and positive logarithms under the stated bounds.

The shears and their inverses have uniformly bounded positive logarithms since \(L_+(P_H^{-1})=L_-(P_H)\le L_+(P_H)\).
On the image support the restricted inverse is a compression of the inverse, so C2452 (6) bounds both signs of the log singular difference.
Truncation preserves this bound.
The same denominator estimate for \(V\) and the common rank allow cancellation of \(ru\) in (5).
This gives both sides of (3) for finite \(u\), and monotone convergence preserves them as inequalities at infinity.
For a single cut of larger rank the selected prefix stays above zero, while a family requires the stated uniform prefix tests.
The integral matrix assertion follows directly from (4) at \(d_i=1\).

### Sources and limits

I checked the cited project results at their interfaces and found no unresolved source use.
I accept [HS07, Propositions 2.5–2.6](../literature/HS07/Yin_U001.md#affiliated-logarithms) from the recorded source inspection for finite faithful tracial states, with the trace rescaled in corners.
The [Park and Sahai comparison](../literature/PS13b/readme.md#yin) concerns the commuting rank precedent only.
I used those source records without a new audit of the papers or the upstream proofs.
This finding covers the fixed claim only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2459_v2.md#decision-initial) | Fixed proposal and the declared inputs used in the proof. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2459_v2.md#statement) | Both relay choices, all competitors and parameters, rank and uniform cut tests including endpoints. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2459_v2.md#argument) | Whole proof including both limits, weighted rows, phase comparison, revised partial selection and passage to the two transfers. |
