---
author: Yin
---

# Uniform skew phase exclusion on compact annuli

<a id="finding"></a>
## Independent finding

At 2026-12-15T20:36 UTC I checked the complete statement and proof of [F0443 v1](../../claims/Yin_C_F0443_v1.md#statement), the candidate dated 2026-12-15T20:35.
I was a separate Codex reviewer with no role in developing the proof.
I formed my initial findings from the candidate, its mathematical inputs and the relevant Task scope, without proposer dialogue, defenses or prior proof reviews.
I then compared the applicable earlier findings on the inputs listed below.

The proof establishes the claimed exponential bound for each deterministic phase sequence at the sizes satisfying the energy bound.
The event covers the entire closed annulus and all allowed exceptional sets and vectors, including choices made from the sample.
The quantifiers allow neither a sample-dependent choice of phase nor a growing cap \(K\).
The earlier random-level statement supplies context only.
Here the normalization and cap on the complement are explicit hypotheses, so there is no need to infer them from small residuals.
This is an intermediate result for F0012 Axis A.

### Conditional tests

In either orientation the sum of the colors has second absolute moment \(1/n\) by centering and independence.
The averaged tail estimate passes to this sum by bounding its magnitude by the number of active colors times the largest summand.
All but \(o(n)\) rows are good in F0398 (6) even for an arbitrarily slow Lindeberg limit.
They are fixed by the laws, and the bound is uniform on sublists containing the requisite number of large coefficients.
For fixed \(F,J,A\) the two column spaces use only edges incident to \(F\), and the coordinate axes use no randomness.
Freezing the other data leaves independent rows across the rectangle, since only one orientation of each cross edge is tested.
The frozen diagonal and any fixed level supply shifts for a fixed vector.
No logarithmic condition on that diagonal enters the test.

In F0401 (8) the copied-row bound at \(\lambda=1/4\) can first be made smaller than \(e^{-13n}\) by increasing the fixed number of copies.
The pattern count in at most \(2\omega n\) real coordinates then costs at most \(e^n\) for small enough \(\omega\).
Only the row threshold and starting size need the input fraction \(\nu\).
Thus \(3|F|+|J|\le7\delta n<\omega n\) works with \(\delta\) chosen before \(K\).
The conditional bound \(e^{-10n}\) survives \(8^n\) choices times a fixed finite net, after integrating each conditional estimate separately.
This gives (2) for all vectors in each space, regardless of their norm or how their coefficients were chosen.

### Defect and diagonal estimates

At most \(\sqrt{\xi}\,n\) columns have variance sum greater than \(\sqrt{\xi}\).
For a strict triangle \(T\) of the defect and a permitted unit vector, centering and independence within each row give \(\mathbb E\|Tu\|^2\le\sqrt{\xi}\).
Clipping each real component at \(\epsilon/(4\sqrt n)\) gives an expected average at most \(4\xi^{1/4}/\epsilon\).
With independent row signs \(\sigma\), the contraction term is at most \(C\mathbb E\|T^*\sigma\|/(\epsilon\sqrt n)\le C\sqrt{\xi}/\epsilon\), since \(\mathbb E\|T\|_{\rm HS}^2\le n\xi\).
The supremum over the deterministic restricted unit ball changes by at most \(1/n\) under one row replacement.
Making its mean less than \(\lambda_0/8\) and using tolerance \(\lambda_0/8\) gives failure at most \(e^{-2n(\lambda_0/8)^2}\) per component.
Combining the four components requires no independence between opposite triangles.
The same split with fixed large thresholds gives the ordinary leakage bound, also for the transpose by conjugating the adjoint.

For any fixed \(a>0\), \(|D_i|>a\) requires at least one active diagonal entry of modulus greater than \(a/\sum_\beta |c_\beta|\).
By (D-trunc) the expected count is \(o(n)\), and independence across sites gives exponential concentration at every fixed positive fraction.
This allows both the \(K\)-dependent enlargement and the subsequent smaller threshold on the remaining sites.

### Residual comparison and the net

The two sets added to \(F\) together cost at most \(\delta n\) sites and \(1/8\) of the squared mass, by the cap.
Equation (4) has \(e=-P_I(My)_I-(M^{\mathsf T}w)_I\).
The transpose contributes the same \(-z\) as the first equation, and both diagonal contributions to the main vector equal \(P_I\operatorname{diag}(D_i)y_I\).
Extending the restricted inputs by zero permits (3) and ordinary leakage on the same sample.
The three exceptional fractions sum to \(\delta\), leaving error at most \(3\epsilon+(C_\delta+2+R)\xi\).
On \(I\setminus J\) take the sum of the two column terms after division by \(2zP_I\).
Using the free axes to set \(u=y\) on \(F\cup J\) gives \(\|u-y\|\le\tau\) once the error is at most \(2r\tau\).
This uses \(r>0\) and places no norm bound on either vector on \(F\).

Coordinates below \(1/(2\sqrt n)\) in modulus on \(I\) contribute at most \(1/4\) to \(\|y_I\|^2\ge7/8\).
There are at least \(5n/(8K^2)\) remaining coordinates, and \(16\tau^2<1/(4K^2)\) suffices for the asserted count for \(u\).
One can reserve \(\lceil\nu n\rceil\) such coordinates before selecting \(A\), since \(|I|\ge(1-2\delta)n\).
Choose \(z_0\) within \(\tau\) of \(z\) from a finite net in the annulus.
The shift error on \(I\) is bounded by \(\tau\|y_I\|\le\tau\), even when \(y_F\) is unbounded.
With \(\xi\le\tau\), the terms other than off-diagonal leakage thus exceed \(h/(2\sqrt n)\) on at most \(4(3+R)^2\tau^2 n/h^2\) sites of \(I\).
Choose \(\tau\) after \(h,C_*\) to make this less than \(n/32\) and \(C_*\tau<h/2\).
Adding the leakage exceptions leaves fewer than \(n/16\) possible large outputs against the required \(n/8\).
These choices work even for \(r=R\).
Taking \(\epsilon\) next and \(\xi\) last satisfies all preceding smallness conditions.
The finitely many remaining exponential bounds combine into \(e^{-cn}\) for some \(c>0\) and all sufficiently large qualifying sizes.

### Source scope

The source interfaces are adequate.
I used the [Bai, Cui and Hu v2 source audit](../literature/BCH24/Yin_U001.md#section-by-section-verification) for (4.8) on independent summands on p. 9 and the clipping and pattern arguments of Lemma 4.1 on pp. 10–11.
The [F0398](Yin_R_F0402_v1.md#finding), [F0399](Yin_R_F0403_v1.md#finding) and [F0401](Yin_R_F0405_v1.md#finding) reviews agree at the inspected interfaces.
I checked the local adaptations above and relied on the existing verification of the underlying probability inequalities.
I did not re-audit their original proofs or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0443_v1.md#statement) | All hypotheses, phase and cap quantifiers, annulus, residuals and exponential failure. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0443_v1.md#rows) | Complete proof from the conditional rectangle through the final contradiction. |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_F0443_v1.md#clipping) | Fixed energy and thresholds, exceptional columns, ordinary leakage and diagonal counts. |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_F0443_v1.md#exclusion) | Both equations, arbitrary exceptional coordinates, witness, parameter order and finite net. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Phase energy](../../claims/Yin_C_F0441_v1.md#statement) | Definition (1) under the original laws. |
| [Finding](#finding) | [Earlier pair](../../claims/Yin_C_F0401_v1.md#paired) | Comparison of the random-level and capped formulations. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar triangular-array scope only. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0401_v1.md#linear) | Conditional (8), dimension, threshold and failure exponent. |
| [Finding](#finding) | [Skew argument](../../claims/Yin_C_F0401_v1.md#skew) | Column deletion, triangle clipping and comparison of the two equations. |
| [Finding](#finding) | [Scalar concentration](../../claims/Yin_C_F0398_v1.md#proof) | Good rows and (6) for independent sublists. |
| [Finding](#finding) | [Triangles](../../claims/Yin_C_F0398_v1.md#spread) | Contraction, bounded differences and real pattern count. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Item 1 with any fixed allowed exceptional fraction. |
| [Finding](#finding) | [BCH24, Section 4](../literature/BCH24/Yin_U001.md#bch24-u001) | Recorded verification of (4.8) and the parts of Lemma 4.1 used in the scalar estimates. |
