---
author: Yin
---

# Independent review of ordered interpolation after independent deletion

## Finding

At 2026-12-26T04:01 UTC I independently checked the full statement and argument of [Yin_C_A1902_v1](../../claims/Yin_C_A1902_v1.md#decision-initial) for Yin, including (1)–(7).
I find the claim correct with the strict restriction on retention in (4).
I was an isolated agent outside proof development.
I formed my mathematical judgment from the fixed text, the relevant [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before checking the selected dependency decisions and their review coverage.
I received no development discussion, defense or prior verdict on this claim.

### The deterministic conditions and inverse forms

Removing the site in (2) at each step puts every already removed site later in the resulting order.
The eventual error on those sites is a restriction of the vector bounded in (2).
Conversely, on an exhaustion the last member of a fixed finite set \(F\) takes one value \(i\) infinitely often.
The corresponding bounded sequence has a weakly convergent subsequence in its separable closed span.
Each finite coordinate restriction of \(T^*\) takes that convergence to norm convergence.
Hence for the weak limit \(u\) one has \(\mathbf1_F T^*u=\delta_i\), and the supremum of \(\|\mathbf1_E T^*u\|^2\) over finite \(E\subseteq I\setminus F\) is at most \(\epsilon^2\).
This also works for an eventually constant exhaustion.

On the retained domain the shifted quadratic supremum at \(\delta_i\) is attained over the whole space at \((A_p+sI_D)^{-1}\delta_i\).
Continuity permits finite tests, and taking the supremum over \(s>0\) commutes with the supremum over these tests.
Thus the exhaustion gives increasing measurable finite-set forms, allowing an infinite limit.
This verifies the [inverse form](../../claims/Yin_C_A1643_v1.md#inverse-forms) without any determinantal sampling assumption.
On a finite test space each interpolant bounds the form because the objective equals \(\|u\|^2-\|u-Tw\|^2\).

### The corrections and their moments

Conditioning on retaining \(i\) preserves the independent laws of all later bits.
Before step \(j\), the leading terms of earlier corrections are supported strictly before \(j\), so the current error there is the predictable coordinate \(z_j\) of \(Z\).
The leading term at \(j\) cancels it when retained, and all later corrections vanish there.
In \(Z\) itself only the tails enter, so \(Z_{\rm end}(j)=z_j\) even at omitted sites.
This proves (5) pathwise.
With \(c=p/q\), the centered multipliers have variance \(c\), so orthogonality gives
\[
 \mathbb E\|Z_{\rm end}\|^2\le\frac{\epsilon^2}{1-c\epsilon^2},
 \qquad
 \mathbb E\|U_{\rm end}\|^2\le M^2(1+c\mathbb E\|Z_{\rm end}\|^2)
                  \le\frac{M^2}{1-c\epsilon^2}
\]
when \(c\epsilon^2<1\).

For (6), the chord on \([-1/q,1/q]\) bounds the conditional expectation of the convex cosh factor by the equal endpoint average.
In every even power the average has nonnegative coefficients in \((\operatorname{Re}\langle x,v\rangle)^2\), giving the collinear bound also in a complex Hilbert space.
The predictable exponential factor therefore yields the stated supermartingale.
At the first strict crossing time \(\tau\) of \(t\), the event \(B\le at\) implies an overshoot at most \(at\) and \(\sum_{j>\tau}a_j^2\le a^2t^2\).
The conditional tail estimate applies to the joint event of a further displacement of at least \((1-a)t\) and this bound on the remaining sum.
It requires no conditioning on a future value of \(B\).
For \(a=1/(8\sqrt l)\), the coefficient is \(2\exp(-(8\sqrt l-1)^2/2)\le 2^{-l-1}\).
Integration gives \(\|S^*\|_l\le 2^{1+1/l}a^{-1}\|B\|_l\), which implies (6).

At \(l=2r\) the coefficient multiplying \(\|Z_{\rm end}\|_l\) is at most \(\sqrt2/4\).
Absorption gives \(\|Z_{\rm end}\|_l\le2\epsilon\) and then \(\|U_{\rm end}\|_l\le(1+\sqrt2/2)M\).
The \(r\)-th power of the finite form is bounded by \(\|U_{\rm end}\|^{2r}\).
Monotone convergence applies to the forms even though the interpolants and orders can vary with the finite set.
Either bound excludes infinite inverse diagonals simultaneously by countability.
A nonzero kernel projection would have a positive diagonal and contribute that diagonal divided by \(s\) to the shifted inverse.

### Stationary trace and endpoint

The fixed \(K=T^*T\) has the boundedness, positivity and translation invariance required by [C1663](../../claims/Yin_C_A1663_v1.md#statement).
Zero extension and monotone convergence give \(M_r(p)=\sum_{k=1}^n\mathbb E V_{(e,k)}^r\le np(4M^2)^r\).
In its comparison above order one, substitute exponent \(r\) and upper probability \(p\).
The prefactor \(x/p\) gives \(nx\) in (4), and the spectral limit counts any kernel on the retained domain.
For each fixed \(0<x<1\) one may choose \(p\) strictly between \(x\) and one before choosing an available sufficiently small error.
At order one the two trace expressions agree directly, and \(t^a\le1+t\) for \(0<a<1\) controls the lower orders.

In (7), \(1-p\epsilon^2/q=1-p/2\ge1/2\).
Jensen for the logarithm of the inverse uses spectral mass \(np\) on the retained corner, giving exactly (7).
For the injective group-ring contractions of [C1414](../../claims/Yin_C_A1414_v1.md#distances) this is \(L(q)\) at \(q=1-p\).
The hypotheses impose no uniform bound on \(M(\sqrt{q/2})\) as \(q\downarrow0\).
The estimate leaves \(L(0)\) and the full Task unresolved.

The selected decisions for C1643, C1663 and C1414 bind the inspected versions and select [R1603](Yin_R_A1603_v1.md#finding), [R1623](Yin_R_A1623_v1.md#finding) and [R1372](Yin_R_A1372_v1.md#finding), respectively.
Their independent review bindings cover the uses above.
This review of those inputs is limited to the indicated interfaces.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1902_v1.md#statement) | Both deterministic conditions, conditional moments, injectivity, the stationary trace bound and all positive orders below full retention. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1902_v1.md#argument) | Whole argument through (7), including exhaustion, both martingales, the conditional stopping estimate, the trace transfer and the endpoint limitation. |
| [Finding](#finding) | [C1643](../../claims/Yin_C_A1643_v1.md#decision-reviewed-inverse-moments) | Deterministic inverse form by finite tests and decreasing spectral shifts. |
| [Finding](#finding) | [C1663](../../claims/Yin_C_A1663_v1.md#decision-reviewed-inverse-transfer) | Comparison (1) above order one for the invariant Gram operator, with the smaller retention, trace factor and zero-shift limit. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Expected root trace, restricted logarithm at deletion probability \(q\) and distinction from the full logarithmic loss. |
