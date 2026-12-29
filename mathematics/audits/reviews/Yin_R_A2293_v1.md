---
author: Yin
---

# Sharp logarithmic cost of an approximate inverse

## Finding

At 2026-12-29T12:20 UTC an isolated agent for Yin independently checked the full statement and argument of [C2325 v1, initial decision](../../claims/Yin_C_A2325_v1.md#decision-initial).
The reviewer had no part in proof development and worked from the proposal and its two declared inputs without prior findings or development discussion.
After the initial reading the reviewer rechecked the clarification that the restrictions preserve the limiting values in (1) and (2).
The proof passes at that scope.
Equality of the inner infima at each fixed positive radius is outside the assertion.

### The lower bounds

In the overgroup the automorphism preserves the group trace, and the decomposition into right cosets preserves the range projection of \(B\) and its trace law.
In particular \((1-p)w^*=y\) and \(ww^*\ge y^*y\), so the row estimate of [C2323](../../claims/Yin_C_A2323_v1.md#controlling-the-inverse-error) bounds \(D\Delta(K)\) with \(D=\sqrt{d(b,B)}\), including zero.
Its regularization permits arbitrary positive \(\delta,\eta\) and bounded operators before approximation.
The determinant of \(K\) equals that of \(L_0\), so the squared spectral defect is needed only for \(L_0\).
For \(s<1\) the remainder after charging \((1-s)^2\) times the cutoff logarithm is at most \((2s-s^2)\log(1/s)\le2(1-s)\).
For \(s\ge1\) the loss is nonpositive.
The defect therefore contributes at most \(r^2\) times the cutoff logarithm and \(2r\) in the exponent.
The two row errors each cost \(\epsilon\) and \(\max(1,U(AJ+\epsilon)/\epsilon^2)\le H/\epsilon^2\).
For \(J=0<U\) the same bound follows by letting the positive substitute for \(J\) decrease to zero after applying the estimates, while \(U=0\) forces \(y=0\).

At fixed \(\epsilon\) the exponential factor in (3) has upper limit at most \(e^L\) in (1).
In (2) a bounded objective bounds \(S\) since \(H\ge1\) and \(1-2r^2>1/2\).
Thus \(\epsilon=rS\) is eventually admissible at positive errors and the extra factor \(e^{2r}r^{-2r^2}(1+2r)\) tends to one.
At \(r=0\) the bound is \(D\le S\), and at \(S=0\) the power \(\epsilon^{1-2r^2}\) forces \(D=0\) for small \(r\).
These estimates apply to sequences approaching the infima in (2) without a cost bound.
When \(D\ge c>0\) and \(r,S\to0\), (3) gives eventual positivity of \(S\) and
\[
 r^2\log H\ge (1-2r^2)\log(1/S)+\log c-o(1),
\]
which verifies (4) uniformly in the remaining data.

### Attainment and sharpness

The [commuting copies in C2323](../../claims/Yin_C_A2323_v1.md#an-ordered-product-in-commuting-copies) apply on the \(G\) coordinates.
The rational columns there approximate the projected residual in the determinant upper bound.
After choosing the column, cutoff and number of copies, the exact inverse pair has finite \(H_0\), and the row norm lies between \(D\) and the upper estimate converging to \(D\).
One can therefore approximate each such pair closely enough to make \(r^2\log H\) tend to zero despite possible growth of \(H_0\).
This gives both zero-cost limits, also when the logarithmic integral is \(-\infty\).
For a corrected column the [factor of C2323 (3)](../../claims/Yin_C_A2323_v1.md#two-lower-bound-questions-and-the-domain-assertion) is \(D^2\), so vanishing permits zero cost and any finite cost bound in (1) excludes vanishing errors when \(D>0\).

The cyclic coordinates supply independent atomless real parts by the product trace and the circle law.
Each residue occurs \(n^2\) times among the \(n^3\) equally likely maximizing indices.
The forward shift lowers the index of a shared maximum by one, and either endpoint wins with total probability \(2/(n^3+1)\).
Consequently \(1/n\le\Pr(E_n^c)\le1/n+2/(n^3+1)\), and on \(E_n\) the exponent difference is exactly \(-L\) without modular wrap.
The cyclic and \(G\) factors remain independent after shifting, giving the asserted product for \(S\) and the bound \(\log H\le\log H_0+(n-2)L\).
Choosing \(n\) after \(H_0\) yields the budget in (1) and \(S\to De^{-L}\).
The wreath product preserves the stated group properties by generation from site zero and the shift, torsion-freeness of the base and quotient when applicable, and amenability under increasing unions, finite products and extensions.

For the identity the events \(\{J_n=n-1\}\) and \(\{J_n=1\}\cap E_n\) bound \(\log H\) below by \((n-2)L_j-\log n-O(1)\).
Together with the upper bound the error in the cost is \(O(L_j/n+(1+\log n)/n)=o(1)\).
The remaining factor \(\sqrt{\Pr(E_n)}\) tends to one independently of \(L_j\).
The [Bernstein argument in C2321](../../claims/Yin_C_A2321_v1.md#realizing-the-ordered-product-by-two-shifts) applies to continuous ramps by rational affine rescaling and rational approximation of the sampled values.
With parameters fixed, the finitely many comparisons converge off the tie sets with uniform bounds, so the square roots converge in \(L^2\).
Squaring and multiplying preserve convergence by telescoping, including shifted factors.
The self-adjoint polynomial factors commute across the two parts, giving single rational squares in the base.
Choosing precision last controls the absolute cost error and even the relative error in \(S\) for the identity.

The declared project inputs cover the uses checked here.
This review did not re-audit their upstream proofs or external sources, assess novelty, or check completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2325_v1.md#statement) | All four formulas, limiting restrictions, sharpness and corrected-column test. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2325_v1.md#argument) | Whole proof, including degenerate cases and the order of the approximation choices. |
| [Finding](#finding) | [C2323](../../claims/Yin_C_A2323_v1.md#decision-reviewed-one-shift) | Regularized spectral defect, row estimate, commuting inverse pairs and corrected columns at their uses. |
| [Finding](#finding) | [C2321](../../claims/Yin_C_A2321_v1.md#realizing-the-ordered-product-by-two-shifts) | Uniform rational polynomial approximation on a compact interval. |
