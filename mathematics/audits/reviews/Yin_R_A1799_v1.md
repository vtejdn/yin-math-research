---
author: Yin
---

# Leading power and logarithmic degree of a semialgebraic volume

## Finding

At 2026-12-25T02:25 UTC I independently checked the full statement and argument of [C1836 v1 through its initial decision](../../claims/Yin_C_A1836_v1.md#decision-initial) of 2026-12-25T02:24 UTC.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the submission and the cited mathematical inputs at their stated scopes, without proposer discussions, defenses or prior findings on this submission.
After forming my findings I also compared the rearrangement check in [R1795](Yin_R_A1795_v1.md#finding) for C1832.

**The statement and proof pass.**
The rule determines eventual vanishing or both exponents, and the proof gives a finite strictly positive leading constant in the latter case.
The introductory description of a bounded neighborhood needs the order of limits used in the proof.
Even for the whole unit interval the fixed neighborhood \(0\le x\le D\) of the minimizing point gives \(1-e^{-D}\), whereas the constant is \(1\).
The normalized contributions on bounded bands approach the constant as the band bound tends to infinity.
This wording issue does not affect (1) or its proof.

### Rearrangement and finite tests

In [C1832, volume estimates](../../claims/Yin_C_A1832_v1.md#volume-estimates), each line has a uniformly bounded number of cuts after discarding specialized zero polynomials.
The accepted interval lengths add to the fiber measure regardless of isolated points and endpoint conventions.
First-order descriptions of the cuts and sums therefore give semialgebraic lengths with all remaining variables as parameters.
Nested fibers give ordered lengths, so replacement by initial intervals preserves every previous downward closure.
Fubini preserves the section volume at each step.
The coordinate hyperplanes omitted by the logarithmic substitution have zero measure, and the Jacobian on the remaining cube is \(e^{-\ell(x)}\).

Treating coefficients as parameters allows elimination before their signs and zero specializations are tested.
After combining like terms, all within-polynomial comparisons of distinct forms have nonzero constant difference or nonzero integral linear part.
The strict cells can be tested for feasibility by rational linear inequalities.
The weak inequalities give their closures by interpolation with an interior point.
Compact truncation above the minimum leaves all minimizing vertices unchanged, so finite vertex tests and affine ranks at the global minimum suffice for \(\lambda,m\).
If \(\lambda=0\) the only minimizing point is the origin, hence \(m=0\).

### Displacement and localization

Take \(K\) large enough for the sum of all relative errors against any possible leading monomial to be less than one.
For \(N\) nonconstant comparisons the excluded slabs in the displacement cube have total volume at most \(2KNL^{d-1}\), uniformly in \(x,s\).
Constant differences eventually require no exclusion.
Upward closure then forces an accepted strict cell from any \(x\in A_s\), including points of exact cancellation.
Conversely the scaled gaps at \((s-D)y+Dw\) are at least \(D\epsilon\) by affinity, including when \(y\) lies on a wall.
The upper displacement in each coordinate is at most \(Dw_i\) since \(y_i\ge0\).
Taking a maximum over the finitely many witnesses proves (2) even for unbounded closures.

In (3) the cells meeting \(F\) are understood as the cell closures in the truncation.
Distance to each closure's own minimizing face is convex and bounds the distance to the union from above.
Thus the vertex bounds extend on that closure, while other nonempty compact truncations have a positive minimum gap.
For \(\ell(y)>\lambda+1\) the ratio is at most \(1+2\lambda\) by comparison with a point of \(F\).
Using \(x+u\in sP\) gives \(a_s(x)\ge-dL\) and
\[
  \operatorname{dist}(x,sF)
   \le \sqrt d\,L+C_1(a_s(x)+dL).
\]
Projection onto a dilated \(k\)-face's affine hull and its normal space therefore bounds the normalized tail by a constant times \(\sum_{j\ge\lfloor R\rfloor}e^{-j}(1+j)^d\), uniformly for large \(s\).
On a fixed band the weight is bounded by \(e^{dL}\), so faces with \(k<m\) contribute at most \(O_R(s^{k-m})\) each.

### Limit and positivity

Coincident affine hulls give just one cylinder.
For distinct \(m\)-planes the intersections have zero \(m\)-measure, including the case of distinct points when \(m=0\).
Off those intersections the distance to any other scaled plane is at least \(s\operatorname{dist}(y,L_j)-\|z\|\), so assigning overlaps to the first cylinder causes no ambiguity in the limit.
Orthogonal coordinates give precisely the Jacobian \(s^m\).
After collecting equal exponential rates even complete cancellation gives a stable sign test, and the band test is simply \(\ell(z)\le R\).
Dominated convergence on the fixed bounded domains followed by the uniform tail estimate gives the full limit.
The translated product over a maximal face in the last paragraph has positive normalized volume even for a single point, and its weight is bounded below since \(\ell(z)\le\sqrt d\) on the normal unit ball.
As a check with \(m>0\), the region \(X_1X_2<t\) has minimizing segment \(y_1+y_2=1\) in the closed quadrant and volume \(t(1+\log(1/t))\), in agreement with the rule.

### Sources and limits

The cited source records suffice for the uses checked.
I accept Coste's Theorem 2.6 in the October 2002 text, printed p. 28, for first-order definitions over the reals with parameters.
Cluckers and Miller's Theorem 1.3 with Definitions 1.1–1.2 in arXiv:0911.4373v1, pp. 2–3, applies to the integrable cube indicators as a comparison on closure under integration.
The exponent calculation and limit are proved locally.
I used the recorded source inspections and did not re-audit the external proofs, the remaining endpoint arguments of C1832 or any Task conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1836_v1.md#statement) | Entire dichotomy, finite tests, exponent ranges and positive leading equivalent for every stated dimension. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1836_v1.md#argument) | Whole proof including both displacements, polyhedral localization, uniform tail, cylinder intersections, convergence and positivity. |
| [Finding](#finding) | [C1832](../../claims/Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) | Successive volume-preserving semialgebraic fiber rearrangements in the proof of (2) only. |
| [Finding](#finding) | [Coste, Theorem 2.6](../literature/Cos00/readme.md#ordered-real-field) | First-order real definitions with parameters used in the rearrangement and polynomial tests. |
| [Finding](#finding) | [Cluckers and Miller, Theorem 1.3](../literature/CM11/readme.md#yin) | Stability under integration for comparison only. |
