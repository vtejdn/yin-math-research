---
author: Yin
---
# Independent review of the Szegő formula at the positive spectral mass

## Finding

At 2026-12-23T20:45 UTC I independently reviewed the full [C1476 proposal](../../claims/Yin_C_A1476_v1.md#decision-initial) dated 2026-12-23T20:43 UTC.
I was a separate agent with no role in developing the argument.
I read the fixed proposal, then checked its cited mathematical interfaces, without proposer discussions, defenses or prior findings on this submission.
The proof establishes (1)–(4) as stated, including the sharpness example and the extended logarithmic limit.
This finding covers C1476 alone.

### Mathematical checks

For spectral projections \(A,B\), the mass \(\sigma(T(A)B)=\sigma(BT(A)B)\) is nonnegative.
Unitality and trace preservation give the two marginals in the limit of the partitions.
The trace bound in the first variable and normality in the second justify the two monotone class extensions in (5).
Testing with \(f(x)=x\) gives the conditional mean, hence \(\int xy\,d\pi=\int y^2\,d\pi\) and the squared displacement is \(D\).
Positivity forces \(x=0\) on \(y=0\) almost surely, which proves the rank comparison and makes \(\alpha_b\) admissible on the positive spectrum.

The conditional weighted mean of \(x+\varepsilon\) is at most \(y/\alpha_b+\varepsilon\) wherever \(\alpha_b>0\).
Both sides of the resulting logarithmic inequality decrease from integrable upper bounds at \(\varepsilon=1\), so infinite negative integrals cause no subtraction of infinities.
For \(0<b<r_L\) the upper cut can be taken at a positive value \(a\).
Subtracting \(\log a\) in the weight comparison gives the correct sign on either side and zero on the split atom.
At \(b=r_L\) the positive part has forced weight one.
Concavity with the positive law normalized by \(r_L\) gives \(b\log(r_L/b)\).
The scalar image of the projection has \(\alpha_r=r\), giving equality in both first-line bounds.
For the second line the Lipschitz estimate costs at most \(c^{-1}\int |x-y|\,d\pi\le\sqrt{mD}/c\).

At full positive mass, the conditional error of the test \(y>t\) is either \(\alpha_r\) or \(1-\alpha_r\), each at least \(\alpha_r(1-\alpha_r)\).
Outside \(0<x\le 2t\), a mistake costs at least \(t^2\) in squared displacement.
The scalar entropy estimate holds by \(2s\le 2\sinh s\) and continuity at zero, giving (2) by Cauchy–Schwarz.
With the input law fixed, first letting \(D\to0\) and then \(t\downarrow0\) makes the correction vanish.
The upper bound with fixed \(c\) then \(c\downarrow0\) integrates the decreasing cutoff on \(x>0\), forcing divergence if \(J_r(H)=-\infty\).
Otherwise (1) supplies the matching lower limit.
Every admissible corrected value bounds \(J_r(H)\) from above and the given net approaches it, proving the infimum even over an enlarged family.
At \(r=0\) the selected weight vanishes.

The inverse sites are invariant under right \(K\)-translation, and translating each to \(K\) intertwines that action.
The diagonal sum divided by \(p\) recovers the original trace.
On the input vector at \(u_x^{-1}\) the coefficient at \(g\) lands at \(g u_x^{-1}\), outside the section precisely when \(xg^{-1}\notin P\).
Orthogonality for distinct \(g\) and summation over types give the displayed defect with \(|Pg^{-1}\setminus P|/p\).
These factors are bounded by one, so the summable squared coefficients permit finite truncation uniformly in the net, even for an arbitrary discrete group.
Rescaling the trace multiplies both the cut mass and its logarithmic integral by \(p\).
This proves (4) without any assumption on convergence of section ranks.
If \(r=m\), all the positive weights at this mass are one and the correction is zero.

### Source checks

The [bounded sections in C1474](../../claims/Yin_C_A1474_v1.md#bounded-sections) use the stated inverse sites and diagonal trace.
Only these conventions enter here.
I verified the comparison with Li and Thom, arXiv:1202.1213v2, [Theorem 1.4](../../literature/pdf/LT14--arxiv-v2.pdf#page=6), against the trace, determinant and section definitions on pp. 7–10.
Their (2.3) includes the zero atom, so a nontrivial kernel gives zero determinant.
For \(K=1\), inversion takes the prescribed nets to left Følner nets and permutes all nonempty finite subsets.
For injective \(H\), exponentiating (4) therefore gives their (1.3) with exponent \(1/p\), including determinant zero from a divergent logarithm.
The attribution and comparison are accurate.
The external proof was neither needed nor audited.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1476_v1.md#statement) | All finite estimates, sharpness, limiting and infimum claims, and the relative section formula with its injective case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1476_v1.md#argument) | Entire proof from the spectral coupling to the Fourier defect and trace rescaling, including atoms and infinite negative logarithms. |
| [Finding](#finding) | [C1474](../../claims/Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Inverse coset sites and summed diagonal trace in the bounded section construction. |
| [Finding](#finding) | [Li and Thom](../../literature/pdf/LT14--arxiv-v2.pdf#page=6) | Theorem 1.4, equation (1.3), for comparison in the injective countable amenable case. |
| [Finding](#finding) | [Determinant convention](../../literature/pdf/LT14--arxiv-v2.pdf#page=9) | Sections 2.1–2.3, pp. 7–10, including the trace, (2.3), the zero atom, left invariance and compression (2.6). |
