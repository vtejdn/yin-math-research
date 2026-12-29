---
author: Yin
---
# Finite column combinations on tensor powers at a prescribed density

## Finding

At 2026-12-29T23:38 UTC I found the full statement and argument of [C2483 v1 through its initial decision](../../claims/Yin_C_A2483_v1.md#decision-initial) valid at Git blob `c7a634146f9e835a229cdd62647dc16d22257ac7`.
I reviewed the proposal as a separate agent for Yin with no role in developing the proof.
I read the fixed proposal, the relevant dependency arguments and the A0006 v2 contract in isolation from development discussions, defenses and prior findings on the proposal.

### Stationarity and the upper bound

Density averages the root probabilities uniformly over row types, with the type sampled independently of the order.
On each fixed finite input support the norm and root constraints give a deterministic compact set.
On a nonempty such set the infimum of the preceding squared norm over a fixed countable dense subset is measurable and equals the attained minimum by continuity.
Countably many supports suffice.
Translation of a witness preserves the constraints, so the success projection and order are jointly stationary.
The same holds after restricting successes to a deterministic class and putting the class first.

I checked the positive invertible case of C1630 (7) directly in its argument.
Uniform positivity controls the inverse past compressions along the interpolation, and the normalized minimizing images give a covariant isometry, hence a unitary by the faithful finite trace in C1414.
Thus the trace derivative sums the logarithmic derivatives of the squared distances for any jointly stationary order.
For \(I+uEYY^*E\), unselected coordinates decouple and a selected site's excess squared distance is at least \((b+M/u)^{-1}\) by testing against the witness and applying Cauchy–Schwarz.
Polar decomposition uses the same row divisor on both sides.
The trace tangent estimate from C2481 applies to the logarithm on this compact positive spectral range by the same spectral projection weights.
The linear term vanishes on the class by the common diagonal and the masses \(p,f\), and is nonpositive elsewhere.
Both logarithms in the difference on the left of (6) integrate separately for \(0<\alpha<1\), giving the factor \(((1+b)^\alpha-b^\alpha)M^{-\alpha}\).
Continuity gives (8) at one.

The polynomial loss in choosing one class leaves the density exponent unchanged.
Its limiting frequency satisfies \(K(w)\le c\) by (9), on a subsequence chosen before fixing any \(x,t\).
Moving the class first preserves the error bound under the change of scale because all remaining predecessors have the root's multiplier.
After division by \(n\alpha\), the left side of the logged inequality is bounded below by \(a+w\cdot t-(x-1)(c+d)-o(1)\) in the limit, using \(\log(1+b)\le dn+o(n)\).
The right side tends to \(K(w)+x\log M_{1/x}(t)\).
Under constant diagonals the tensor spectral laws agree by equality of all moments on a compact interval, so the same argument takes \(f=1\) without a class loss.

### Lower bound

The trace differentiation in (11) survives a kernel since \(s(s+\epsilon)^{\alpha-1}\) converges uniformly to \(s^\alpha\) on each \([0,D]\) for fixed \(0<\alpha\le1\).
The regularized trace derivatives therefore pass through line integration, and \(s^\alpha\log s\) is bounded locally uniformly in positive \(\alpha\).
For finite \(\inf F\), comparison with fixed near minimizers forces the quadratic penalty to zero.
The correction terms in (12) are \(2\epsilon x(x-1)\) in the interior (zero at one) and \(2\epsilon\|t\|^2\).
The one-sided derivative at one gives \(B\le R+2\epsilon\).
Thus \(\pi\to w\) and \(B\le R+o(1)\) even for escaping parameters.

At fixed parameters the tilted log variance is finite since \(s^\alpha\log^2 s\) is bounded on the spectrum.
The simultaneous frequency and product event loses only a polynomial factor upon selecting a class.
Removing the tilt on its interval gives \(f_n\rho_n\ge\exp(-nB-o(n))\), hence (13).
The inverse restricted to that interval gives squared cost at most \(e^{-n\mu+n^{3/4}}/\rho_n\) before multiplication by \(e^{nw_n\cdot t}\) in squared norm.
Only the output on the class is needed.
At each fixed \(n\), finite approximation followed by root normalization preserves both bounds up to the stated factor, also over the rationals for real integral inputs.
Translations and factor permutations transfer one fixed choice to the class before the labels are sampled.

Conditional on the root label being at most \(q\), every other class site precedes it with probability at most \(q\).
Summing against the fixed squared output and applying Markov's inequality gives density at least \(f_nq/2\) at error \(4q/\rho_n\).
Writing \(h=\max(c,K(\pi))\), the construction gives
\[
  -n^{-1}\log p\le h+o(1),\qquad n^{-1}\log b\le B-h+o(1),\qquad
  -n^{-1}\log M\ge\inf F+K(\pi)-o(1).
\]
Here \(h\to c\), so the error exponent is at most \(d+o(1)\).
Successive cutoffs absorb all fixed-parameter errors, including the frequency error multiplied by \(t\), and allow the outer supremum to be approached for all sufficiently large \(n\).
An infimum of \(-\infty\) imposes no lower bound.
For (4) the uniform letter law gives \(K(\pi)=0\) and the one-variable minimization gives the same cost estimate.
The two-row example correctly distinguishes the density and error restrictions.

### Critical rate and scope

The rank is unchanged under the invertible row multipliers.
At \(t=0\) the large-\(x\) slope is \(\log r+R\), giving the subcritical obstruction.
At equality the normalized positive power means converge in logarithm to \(L(t)\), including \(-\infty\) by monotone convergence of the rescaled difference quotients.
The regularization integrates \(\log(s+\epsilon)\) on the positive spectrum alone.
Its first derivative is bounded by \(\|h\|_\infty\), and its second is nonnegative by the positive contraction \(Q\).
This transfers infinite negative logarithms to every tilt and, in the finite case, gives the supporting inequality on passing to the range projection at \(u\).
The normalized projection diagonal has sum one and entries at most \(1/(kr)\), so its entropy cost is at most \(-\log r\).
It attains the inner infimum in (17) at \(u\), giving the lower inequality against \(L(u)-\log D(u)\).
For the reverse inequality one bounds that infimum at every \(u\) before taking the supremum representing \(K(w)\).
This verifies (5), including \(r=1\).

For \(k\le k_0\) and coefficient sum at most \(m_0\), a nonzero integral input has \(kr\ge m_0^{-2}\).
A bound \(\mathcal P\ge-F\) with \(F\ge0\) allows \(C=2m_0^2F+\log(k_0m_0^2)+1\), with slack for the sublinear error.
Conversely a common \(C\ge0\) gives \(\mathcal P\ge-k_0C/2\).
The same implications hold individually and the support subgroup preserves the trace law by right cosets.
At bounded size and coefficient sum there are only finitely many templates needed, by recording a position and sign for each unit term and using a separate formal generator for its group element.
The zero input is separate.
These are equivalences at the stated scopes of A0006, with no bound on \(C\) established and no Task completion finding.

The stationary trace, distance formula and trace tangent estimate are supported by the linked local arguments.
For the tangent inequality I used the Klein inequality attribution already recorded in [C2481](../../claims/Yin_C_A2481_v1.md#sources-for-the-two-local-estimates).
I found no missing substantive source input and did not re-audit the external publication or unrelated conclusions of the dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2483 statement](../../claims/Yin_C_A2483_v1.md#statement) | All hypotheses, rates, critical bounds, example and torsion-free equivalences. |
| [Finding](#finding) | [C2483 argument](../../claims/Yin_C_A2483_v1.md#argument) | Entire proof from measurable selection through optimization, fixed finite vectors, rank and uniform conversion. |
| [Finding](#finding) | [C1630](../../claims/Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Stationary trace and (7) for positive invertibles jointly stationary with the order. |
| [Finding](#finding) | [C2481](../../claims/Yin_C_A2481_v1.md#decision-reviewed-prediction-powers) | Trace tangent argument in (7) and its adaptation to a single class of rows. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Faithful finite expected trace used in C1630 for stationary fields. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and quantifiers for the two torsion-free tests only. |
