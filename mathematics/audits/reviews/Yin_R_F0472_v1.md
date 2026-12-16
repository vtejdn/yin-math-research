---
author: Yin
---

# Independent review of log-power thresholds and the diagonal formula

## Finding

At 2026-12-15T22:41 UTC I independently checked the full statement and proof of the [F0468 v1 candidate dated 2026-12-15T22:39 UTC](../../claims/Yin_C_F0468_v1.md#decision-logpowers-candidate) for Yin.
I worked in an isolated Codex context outside proof development.
I formed my first findings from the candidate, applicable rules, Task scope and mathematical inputs before consulting earlier reviews of those inputs.
I received no strategy notes, development dialogue or proposer defenses.

The argument establishes the table, its potential specialization and (2) under the stated hypotheses.
The thresholds concern guarantees over laws for each fixed admissible \(S,X\).
The pathwise assertions allow any coupling, with a common event for all tests at the specified exponent.
This finding covers the indicated subproblem of F0012 and leaves Task completion open.

### Reduction and expected tails

Dividing the coefficients by their nonzero Euclidean norm gives the normalized weak limit, which transports by dilation and translation.
The quadratic form on a unit eigenvector puts each input eigenvalue in \(E\), so the weak limit is carried by this closed set too.
Finite coefficient poles lie at positive distance, making all their scalar log-power tests bounded continuous on \(E\).
Redundant denominator zeros on \(E\) are covered by the zero-shift Drazin convention.
The pole at infinity has positive order, so the single-letter criteria require exactly the remaining input test \(g_\alpha\), with \(\alpha=1\) for ordinary potentials.
The target integrals are finite.

The exterior-power comparison at each radius gives the excess inequality at exponent one, even with zero singular values.
Integrating the nonnegative linear excesses gives (4) for all \(d>1\), including \(u=0\) since \(d-2>-1\).
Discarding the singular directions above \(t/2\) in each summand leaves norm at most \(t\) for the sum on the intersection.
For \(R\ge4\) a positive diagonal excess at \(2|D_i|\) requires \(|D_i|>2\), where \(\log(2|D_i|)\le2Y_i\).
The other term costs at most \(\sup_{s>R/2}g_p(2s)/s^2\) times the squared Hilbert–Schmidt norm of \(Z\), whose expectation is \(n|b|^2+(n-1)\sum_j|c_j|^2\).
The supremum tends to zero.
Thus (1) controls the expected excess and hence the tails beyond \(2g_p(R)\) in test value.
Bounded truncations converge in absolute mean by weak convergence and bounded convergence.
For \(r>1\), Jensen bounds the \(r\)-th power of the nonnegative integral by the \(g_{r\alpha}\) integral, whose absolute mean convergence supplies uniform integrability even at \(r\alpha=p\).
For \(0<r<1\) concavity suffices.
Absolute first moments also give the mean-measure assertion.
For the colorwise implication at \(p=1\), (D-trunc) controls both the average probability above one and the square of the average truncated first moment.
The coefficient bound follows from \(1+cx\le(1+x)^{\max(1,c)}\) for \(c,x\ge0\).

### Removing large entries

The zero-diagonal colors satisfy the hypotheses of the pathwise singular-value estimate at exponent \(1/2\).
The count bound for sums gives (3) with the fixed shift included.
Also \(\mathbb P(\|Z\|>n^2)=O(n^{-3})\).
For \(d=\max(1,\alpha)\le p\), the expectation of the average in (5) is bounded by the left side of (1) raised to \(d/p\).
Independence across sites leaves at most \(O(n^2)\) index tuples in the centered fourth moment, giving the summable bound stated there.
The same estimate for bounded indicators gives \(|I|=o(n)\) almost surely, since a fixed positive threshold on \(|D_i|\) requires a fixed positive threshold on at least one active color and (D-trunc) controls each such frequency.

Outside the radius-\(n^2\) disks the diagonal inverse times \(tZ\) has norm below one throughout the homotopy.
The finitely many components are separated, so root continuity preserves their counts with multiplicities.
Component diameters at most \(2n^3\) permit matching even with repeated centers.
The singular-value ordering can be chosen separately because the comparison concerns sums.
The variational principle bounds each ordered displacement by \(\|Z\|\).
On \(I\) both displacements in log powers of order \(a=\alpha,d\) are \(O_a(n^{-1}(\log n)^{a-1})\), uniformly even for unbounded spikes.
Taking a positive part after subtracting the clipping level preserves the error bound.

Deleting the top \(k=|I|\) singular values changes the count \(N(t)\) to \((N(t)-k)^+\).
Up to \(2n^4\) the diagonal count at \(t/2\) includes all \(k\) removed indices, and beyond \(2n^4\) the remaining singular count vanishes.
Thus integration gives the asserted bound on the remaining excess, with the \(Z\) term controlled by (3) times a coefficient tending to zero.
After division by \(n\), the matching error vanishes before the radius tends to infinity.
The remaining eigenvalue measures retain the weak limit and have vanishing \(g_d\) tails, hence also \(g_\alpha\) tails.
The power mean inequality transfers (5) to \(\alpha\).
Restoring the matched terms proves (2) without bounding the average on \(I\).
The scalar criteria now give both directions of the almost-sure equivalences.

### Thresholds and counterexamples

For \(a=p/\alpha>2\) the chosen \(\theta\) gives \(1-a\theta<-1\).
The discard probabilities are summable and the exponential chord estimate for the capped sum gives an upper bound \(\exp(-\varepsilon n^{1-\theta}/2)\) eventually for each positive average threshold \(\varepsilon\).
Countably many thresholds suffice without independence across sizes.

The signed strict uppers satisfy (L-off), and the single exceptional diagonal costs at most \(1/n\) in (D-trunc).
All entries are centered, and the upper triangular entries across colors are independent within each size.
Conditioning as specified leaves a product density in the chosen color's raw diagonal variables.
For a denominator of degree \(l\) with leading coefficient \(d_l\), the coefficient of the product of their \(l\)-th powers in the determinant is \((d_l(c/\sqrt n)^l)^n\ne0\).
This includes constant denominators and gives exactness simultaneously in all sizes.
The background norm is \(O(\sqrt n)\), so the isolated spike retains one eigenvalue of modulus at least \(|c|e^{T_n}/2\).
A root with positive growth exponent at infinity has weight at least \(1/(mn)\), giving the stated radial lower bound.
On any disk \(H\) of positive finite radius the centered kernel gives the lower bound \(|H|^{1/q}\int g_1(|y|)\,d\mu_n(y)-C_{\mu,H,q}\) for the potential error norm.

In the first example \(p_nT_n^p/n=1/\sqrt{\log n}\) and \(T_n^\alpha/n\ge(\log n)^{1/4}\) even at \(2\alpha=p\).
Independent sizes give infinitely many occurrences almost surely.
In the second example \(p\theta<1<\alpha\theta\), so every positive error moment also fails there.
In the third, \(p_nT_n^p/n=1/n\) while \(\theta(\alpha r-p)>r\) forces divergence of the moment lower bound after subtracting the finite target.
These cover both ways to violate \(\alpha\max(1,r)\le p\).
Without (1), \(e^{n\alpha}/n\) diverges for every fixed \(\alpha>0\).
The same checks at \(\alpha=1\) give all the asserted potential failures.

### Sources and limits

I checked the applications against the earlier findings on [affine convergence](Yin_R_F0459_v1.md#finding) with its [first singular direction](Yin_R_F0458_v1.md#finding), [single-letter criteria](Yin_R_F0467_v1.md#finding), [reachable poles](Yin_R_F0470_v1.md#finding) and [powers and kernels](Yin_R_F0397_v1.md#power-tests).
I relied on these unchanged project results at their checked scopes without repeating their full proof chains.
The new estimates use elementary probability, integral comparisons and finite-dimensional arguments.
I found no unresolved source or attribution issue in the new deductions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0468_v1.md#statement) | All hypotheses, table entries, potential modes, law and coupling quantifiers, exactness, (2) and equivalences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0468_v1.md#proof) | Full proof through the counterexamples, including expected tails, colorwise implication and moment transfer. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0468_v1.md#matching) | Concentration, multiplicity, two orderings, deletion, uniform errors and residual tails. |
| [Finding](#finding) | [Almost-sure threshold](../../claims/Yin_C_F0468_v1.md#threshold) | Both summability bounds, coupling and common test event. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_F0468_v1.md#examples) | All four choices, centering, exactness, diagonal hypotheses, divergence and endpoint checks. |
| [Finding](#finding) | [Rational functions](../../claims/Yin_C_F0466_v1.md#statement) | Reachability, pole at infinity and chosen evaluation. |
| [Finding](#finding) | [Triangular model](../../tasks/Yin_T_F0013_v2.md#input-model) | Entry scaling, independence, Lindeberg, diagonal truncation and arbitrary coupling. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Active-color logarithmic condition at exponent one. |
| [Finding](#finding) | [Test criterion](../../claims/Yin_C_F0463_v1.md#growth) | Log powers, simultaneous tests, finite targets and convergence modes. |
| [Finding](#finding) | [Potential criterion](../../claims/Yin_C_F0463_v1.md#offset) | Positive infinity weight, finite poles, disk norms and all error modes. |
| [Finding](#finding) | [Affine comparison](../../claims/Yin_C_F0455_v1.md#statement) | Normalization, affine transport and full-sequence weak convergence. |
| [Finding](#finding) | [Pathwise powers](../../claims/Yin_C_F0393_v1.md#paths) | Half-power bound on each zero-diagonal color. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_F0393_v1.md#proof) | Deterministic log excess comparison at each radius. |
| [Finding](#finding) | [Root growth](../../claims/Yin_C_F0463_v1.md#tests) | Uniform lower bound from a coefficient pole at infinity. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform finite disk norm bound after subtracting the positive log moment. |
