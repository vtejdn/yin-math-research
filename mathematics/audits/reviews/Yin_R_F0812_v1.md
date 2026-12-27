---
author: Yin
---

# Coefficient criteria for logarithmic potentials and doubling envelopes

## Finding

At 2026-12-27T19:33 UTC an isolated agent reviewing for Yin found the complete argument of [the candidate](../../claims/Yin_C_F0808_v1.md#decision-coefficient-tails-candidate) valid at its stated scope.
The reviewer had no part in developing the proof and inspected the fixed candidate first, then its specified mathematical inputs and the relevant Task scope.
No development discussion, author defense or earlier review was consulted.
The review checks the applicability of the established inputs below and the full deductions in this candidate.
It takes the nested weak limit as an input without repeating its upstream proof.
There is no outstanding mathematical gap in these criteria for a given array.
The all-size almost sure conclusions still require the indicated weak convergence, and the general classification in Axis C remains outside this finding.

### Rank choices and individual entries

For \(F^k\) the graph has a fixed number \(h\) of row channels, even when a rectangular inverse requires several copies of a child system.
The selected columns span the range of \(A\), and restriction to the selected rows is injective there because the square minor is invertible.
Consequently \((C_*)_{:,J}A_{I,J}^{-1}B_{I,:}\) gives the common output operator, with the minus sign in (5) supplied by the Schur complement of \(A_{I,J}\).
At rank zero solvability forces \(B=0\), so the zero solution gives zero output and the determinant ratio is one.
In the bottom block of (5), all occurrences of a reflected pair lie among at most \(2h\) rows, counting the two sites across all channels.
The top block is independent of the entries.
Multilinearity therefore bounds the total degree in the two real coordinates of that pair by \(2h\), also after extraction of a coefficient of \(z\).
The same reasoning applies to every minor used to select the rank and the first admissible pivot.
The selection uses finitely many Borel tests at each size and gives a piecewise ratio, with no bound claimed on the number of pieces.
The product law uses each complex upper entry as a single random variable.

### Logarithms and the order of the limits

Triangularization gives the factors \(1-z\lambda_i^k\) with algebraic multiplicities even when \(F(W)\) has Jordan blocks.
At a zero on the integration circle the logarithmic singularity is integrable, since for \(1/2\le u\le1\) the squared modulus of \(1-u e^{i\theta}\) is \((1-u)^2+2u(1-\cos\theta)\).
Thus the circular mean divided by \(kN\) gives \(L(t)\).
The product upper bound has excess per factor at most \(\min(1,(x_i/t)^k)/k\) before averaging.
Since \(c_{k,0}=1\), replacing the sum by the maximum in the logarithmic criterion costs at most \(\log(N+1)/(kN)\) uniformly in the radius.

The free evaluation belongs to the logarithmic class in the nested theorem.
Its Brown probability has finite positive logarithm, also seen from the finite disk average of its potential there, since the negative part of the logarithmic kernel has uniformly bounded area integral on the disk.
For any finite \(q\ge1\) the centered kernel is continuous into the disk \(L^q\) space by local integrability of \(\lvert\log|w|\rvert^q\) and translation continuity.
It tends uniformly to zero on the disk as the pole goes to infinity.
Compactness of the parameter sphere gives finite continuous approximations in that norm and a deterministic bound.
The weak limit in probability therefore gives convergence of the centered error in every positive finite norm moment.
On any weakly convergent path the same argument applies to every disk and exponent.
The remaining constant has norm \((\pi a^2)^{1/q}|L(1)-c|\), where \(c\) is the target positive logarithm integral.
This proves both directions even on a single disk.
For fixed \(R\ge1\), truncating at \(\log R\) gives a bounded continuous integrand, as does \(P_1(R)\).
The two target errors tend to zero by integrability and bounded convergence, respectively.

For (7), keep \(\eta>0\) fixed while taking the size limit.
The bounded truncation at \(\log R_\eta\) has target at most \(c\), which suffices for the event \(L(1)-L(R_\eta)\le c+1\).
On this event the exponent of the omitted weighted sum divided by \(N\) is at most \(L(R_\eta)-2+\log 2\).
Consequently
\[
  L(R_\eta)\le Q_n(\eta)+\frac{\log(N+1)-\log(1-e^{-N})}{N}.
\]
The event has probability tending to one and holds eventually on each weakly convergent path.
Now \(R_\eta\to\infty\) as \(\eta\downarrow0\), and monotonicity controls all larger radii.
The reverse implication first fixes a large \(R\) and then makes \(\eta\log R\) small.
This comparison requires neither bounded support nor control of moments on the exceptional events.
It supplies the claimed probability and pathwise criteria for fixed positive fractions followed by their limit.

### Integrated tails

Including the mass at \(R\), the constant in (9) is bounded by
\(1+C/(1-C2^{-k})\le3C\).
This estimate uses increments on half-open intervals and is valid for singular continuous \(b\) as well.
Integrating the two bounds from (6) on opposite sides of the difference gives the more explicit estimates
\[
\begin{aligned}
 S_n(R)&\ge(\log 2-3C/k)T(R)-(3C/k)V(R),\\
 S_n(R)&\le(C\log 2+3C^2/k)T(R/2)+(3C^2/k)V(R/2).
\end{aligned}
\]
For the lower estimate, \(x=t\) contributes exactly \(\log 2\) to the logarithmic difference.
For the upper estimate the error uses \(2x\) in (9) and the doubling bound starts at \(R/2\ge t_0\).
These bounds give a strictly positive lower coefficient and finite statistics at every sample, including the zero envelope.

To check the direction with no prior target integrability, fix \(R\) with eventual probability of \(S_n(R)>1\) below one half, using Markov's inequality in the moment case.
As \(V(R)\le b(R)\), the lower estimate bounds the empirical envelope integral by a fixed constant with probability at least one half.
An infinite target integral would force divergence in probability by testing \(b\wedge M\) at arbitrarily large fixed \(M\).
The pathwise version uses a single path satisfying weak convergence and the tail limit, hence admitting some \(R\) with finite limsup.
Once integrability is established, the bound on the target integrand of \(V(R)\) decays geometrically in the dyadic index for fixed \(x\) and is dominated by a constant times \(1+b(x)\).
For each fixed radius the test defining \(V(R)\) is bounded continuous.
This order of limits justifies dropping the error terms in both inequalities.

Continuous cutoffs sandwich the discarded envelope between \(T(2R)\) and \(T(R)\), even for atoms at the endpoints.
The corresponding tails of the constant function vanish by weak convergence and tightness of the target.
For \(r>0\) the inequality \((u+v)^r\le 2^{\max(r-1,0)}(u^r+v^r)\) for \(u,v\ge0\) transfers all these bounds to moments.
Convergence for the mean probabilities follows at \(r=1\), and convergence of the mean envelope alone gives the required absolute mean tail bound by positivity after cutoff.
The criterion at \(r=1\) gives eventual integrability for signed mean tests and imposes no moment condition on finitely many initial sizes.
The probability and moment assertions apply to each test individually.
On a path with weak convergence and the required tails the deterministic argument works simultaneously for the whole class.

Finally \(v\mapsto H_k(e^v)\) is convex and nonincreasing, so its backward difference over \(\log 2\) is nonnegative and nonincreasing.
Increasing the cutoff moves the lower mass of \(d b_R\) to the new endpoint and leaves the rest in place.
Thus integer radii suffice for both statistics.
For (4) the first Borel–Cantelli lemma at countably many tolerances works in each coupling.
Failure gives one tolerance with divergent series for every sufficiently large integer radius.
The product coupling across sizes gives infinitely many exceedances at each such radius on one event by the second Borel–Cantelli lemma.
The separate weak convergence assumption includes this coupling.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Disk tests](../../claims/Yin_C_F0808_v1.md#statement) | All ranks, scalar logarithms, one or all disks, exponents, maximum and sum. |
| [Finding](#finding) | [Envelopes](../../claims/Yin_C_F0808_v1.md#envelopes) | Fixed power, target finiteness, whole test class, mean measures and coupling quantifiers. |
| [Finding](#finding) | [Graph and minors](../../claims/Yin_C_F0808_v1.md#argument) | Selection at every rank, determinant identity and degree per entry on each piece. |
| [Finding](#finding) | [Logarithm](../../claims/Yin_C_F0808_v1.md#log) | Circular means, bounded centered errors, truncated scalar and moments. |
| [Finding](#finding) | [Short lists](../../claims/Yin_C_F0808_v1.md#short) | Successive limits in probability and on weakly convergent paths. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0808_v1.md#comparison) | Endpoint mass, dyadic bound, both inequalities and absorption. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0808_v1.md#limits) | Integrability, cutoff arguments, all stated convergence modes and summability. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Relation to disk potentials and continuous tests for a fixed expression and array. |
| [Finding](#finding) | [Nested theorem](../../claims/Yin_C_F0799_v1.md#statement) | Actual evaluations, normalization and all-size weak convergence in probability. |
| [Finding](#finding) | [Array definitions](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, off-diagonal Lindeberg condition and truncated diagonals used by the nested theorem. |
| [Finding](#finding) | [Finite graph](../../claims/Yin_C_F0619_v1.md#argument) | Common output and solvability for the product of a fixed number of copies. |
| [Finding](#finding) | [Linear comparison](../../claims/Yin_C_F0455_v1.md#coefficients) | Circular and initial coefficient estimates adapted here without a support bound. |
| [Finding](#finding) | [Free logarithm](../../claims/Yin_C_F0799_v1.md#argument) | Free logarithmic class and applicability to the Brown target. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Bounded continuous disk-valued kernel and its weak convergence implication. |
