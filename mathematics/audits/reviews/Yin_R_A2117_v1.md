---
author: Yin
---

# Moving spectral cuts at a discrete rank limit

## Finding

At 2026-12-27T22:03 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A2148_v1.md#statement) and [argument](../../claims/Yin_C_A2148_v1.md#argument) of [C2148 v1](../../claims/Yin_C_A2148_v1.md#decision-initial).
I was a separate agent outside proof development.
I used the fixed mathematics and the relevant Task contracts, without drafts, proposer discussion, author defenses or prior findings on C2148.
After forming my mathematical judgment I checked the selected decisions and their declared review scopes for the ten direct dependencies.
I used the mathematical arguments at the interfaces below and did not read the separate reports or repeat the underlying literature audits.

**Conclusion.**
The statement follows at the stated quantifiers.
In particular the bound counts intervals for the positive singular values in the summed trace convention, and the same lift works for every fixed tolerance eventually.
This gives no bound on the logarithmic integral of the exceptional mass and no general resolution of [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003](../../tasks/Yin_T_A0003_v3.md#contract) or [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### The scale intervals

For a singular value \(x\) the multiplier \(q=(1+e^{2s}x^2)^{-1}\) has derivative \(-2q(1-q)\) of absolute value at most \(1/2\), including at zero.
This justifies (2) against a measure of mass \(b\).
The end values are \(b\) and the trace of the kernel projection \(I-A^\dagger A\) over \(R\).
Every nonzero difference over \(R\) has image projection over \(R\) and rank at least \(1/d\).
Thus the rank closure in C973 adds nothing.
The contractions in (2) have one fixed form, since the positive scale is a scalar slot and the inverse Gram matrix exists in the affiliated algebra.
If (3) failed, C973 would give a subsequence with the derivative tending to zero and the contractions converging in trace Hilbert space to a matrix over \(R\).
It remains a positive contraction by boundedness and convergence in measure.
Continuity of its trace and of its squared Hilbert space norm forces zero trace of the positive defect \(D-D^2\), hence a projection by faithfulness, while its trace stays at least \(\eta\) from the lattice.

The retained sets are the inverse images of the \(bd\) closed bands
\([k/d+\eta,(k+1)/d-\eta]\) for \(0\le k<bd\).
Monotonicity and the lattice end values make each nonempty inverse image a bounded closed interval, of length at most \(b/c_\eta\).
The empty union is allowed, in particular for the zero form.
On each complementary component the drop of \(f\) is at most \(2\eta\).
For a fixed affine pencil in the tuple and its adjoints, the Gram spectra stay in a compact interval, so polynomial approximation gives fixed slope convergence from the joint moments.
Together with (1), C972 and then C958 applied to the scaled form give (4), with no separate coefficient bound.
Writing \(\delta_j\) for the supremum in (4), the drop of \(f_j\) is at most \(2\eta+2\delta_j\) on the same component, including its endpoint limits.

If \(s=-\log x\) lies outside the unit enlargements, the entire segment \([s-1,s+1]\) lies in one component.
Its scalar drop is \(\tanh(1)\), so the drop across that component dominates \(\tanh(1)\) times the mass of all such \(x\) assigned to it.
This uses monotonicity of each scalar multiplier, also on the two infinite tails.
Summing gives at most \((bd+1)(2\eta+2\delta_j)/\tanh(1)\) omitted mass on either side.
Choose \(\eta\) small and then \(j\) large.
Reflection preserves the length bound \(b/c_\eta+2\), and the intervals depend only on the limiting evaluation and the tolerance once the parameters are fixed.

### Signs, products and scalar normalization

For a component with scale endpoints \(a,b'\) in the positive scale variable, set \(\theta=\arctan(a|x|)\), \(\phi=\arctan(b'|x|)\), both zero for \(x=0\).
The normalized sign integral there has absolute value \(2(\phi-\theta)/\pi\).
Its square is at most \(\sin^2(\phi-\theta)\le\cos^2\theta-\cos^2\phi\), since \(\sin(\phi+\theta)\ge\sin(\phi-\theta)\).
Integration and Cauchy–Schwarz give C2145 (7) for any selfadjoint affiliated form, without the free hypotheses used elsewhere in C2145.
The discarded trace norm is therefore at most \((bd+1)\sqrt{b(2\eta+2\delta_j)}\) for a sign of size \(b\).
Compression to an entry does not increase trace norm.
The full and retained signs are contractions because the scalar integrand has constant sign at each spectral value.
Thus telescoping costs the sum of the individual errors even for noncommuting products.

For \(T=e^sH\) the lower left graph block is \(T(I+T^*T)^{-1}\).
The graph construction of C973 with the adjoint alphabet allows C958 to compare words of these entries and the other projected systems jointly.
The integrands depend continuously in norm on each finite scale interval by the uniformly bounded scalar derivative in \(s\).
The common integration regions have bounded product volume for fixed \(\eta\), so the uniform trace error tends to zero before \(\eta\) is decreased.
The positive half-line projection is \((I-\pi_{\ker H}+\operatorname{sgn}H)/2\).
Adding the kernel, translating the form and taking differences handles endpoints, singleton intervals and unbounded intervals.
Nonnegative singular thresholds use the square in \(A^*A\), and negative ones are trivial.

At \(d=1\) a nonzero scalar in \(R\) has rank one by integrality, and both support projections are the identity by equality of their traces and faithfulness.
Its relative inverse is therefore an inverse in \(R\).
An interval of mass greater than \(1/2\) must contain every median, including for atomic laws.
Part 1 on the constant tuple therefore gives tight centered logarithms for the entire sequence, hence tight singular laws of the rescaled values and of their inverses by polar decomposition.
The rescaling preserves a fixed form with one extra scalar.
C973 gives a subsequential limit in measure in \(R\), and the uniform inverse tail bound excludes zero.
For the commutation assertion C1961 (2) applies with its dilation parameter equal to \(c\), with no clipped moment assumption.
The normalizing factors and arbitrary nonzero scalars only translate logarithms.
An interval of fixed bounded length carrying at least \(3/4\) of the mass contradicts (2) as the maximum norm of the exponent pair tends to infinity.

### A single lift and both moving markings

At each fixed operation bound the true equations may involve arbitrarily many different literal short constants across the list.
C2130 selects a bounded subsystem equivalent over \(F\), each equation using boundedly many constants, exactly the distinction used in C2133.
For the prescribed system and this subsystem together C2129 (1) applies to finitely many ordinary patterns, since each power uses only commutation or the two triviality equations and the computed values are prescribed downstairs.
In the nontrivial case the cyclic centralizer upstairs maps injectively because the projected base has infinite order.
This recovers every actual integer exponent, also at nested steps.
A false equation cannot become true under lifting.
The thresholds for successive finite operation bounds can be taken increasing, keeping the fixed prescribed system throughout.
These lifts are independent of the tolerance in the singular value estimate.

Every fixed word on any fixed number of calculated entries then agrees eventually, since composing its calculations uses boundedly many more operations.
On a diagonally convergent subsequence both markings have the same group trace limit.
For any fixed complex word matrix C2126 (6) gives convergence of the free ranks.
The Laurent pivots in (7)–(8) are invertible at both sites and give the quotient upper bound for these particular lifts.
The common Gram bound and continuous approximation from below give the reverse lower limit in (9).
The limiting ranks are integers as limits of integers.
Here integrality of the marked limit uses C2126, while C2137 supplies the sampling hypotheses and the division ring argument for matrix operations.
Indeed elimination over the limiting division closure gives integral matrix ranks.
The formula in C2137 using a kernel basis and its Gram inverse keeps relative inverses in this division ring.

The common limiting evaluation supplies the same intervals for both sequences.
For signs a form selfadjoint only at the two moving evaluations can always be written there as \((H+H^*)/2\), ensuring a selfadjoint evaluation also at the intermediate limit.
Thus the two comparisons with the limit apply with the same coefficients even in this case.
If uniformity failed, one could select a sequence requiring length bounds tending to infinity at one fixed tolerance or having a fixed positive product discrepancy.
The common subsequence contradicts either selection, and a finite list needs only a finite maximum.
For arbitrary free markings alone the same extraction uses (6) directly.
The one-interval conclusion for scalar units again precludes vanishing on bounded moving windows.

**Sources.**
The selected decisions cover the inputs used here.
C1158 concerns polynomial quantiles away from exceptional trace levels and is a comparison only.
I found no missing source for a necessary step at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2148_v1.md#statement) | All three assertions at a discrete limiting rank, the commutation consequence and the simultaneous and free marking assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2148_v1.md#argument) | Entire proof from (2) through (4), joint products, scalar limits, power calculations, prescribed equations and common marked limits. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Fixed graph systems, compactness in trace Hilbert space for bounded forms and in measure for tight singular laws, with limits over the rank closure. |
| [Finding](#finding) | [C972](../../claims/Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Fixed affine ranks and moments of the bounded enlarged tuple imply uniform affine slope comparison. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Slopes of scaled forms and joint words of projected solutions with adjoints and relative inverses. |
| [Finding](#finding) | [C2145](../../claims/Yin_C_A2145_v1.md#decision-reviewed-sharp-projections) | Sign integral (6), scalar estimate (7), contraction products and endpoint projections only. |
| [Finding](#finding) | [C1961](../../claims/Yin_C_A1961_v1.md#decision-reviewed-log-intervals) | Equation (2) for unrestricted exponent pairs and scalar translations. |
| [Finding](#finding) | [C2126](../../claims/Yin_C_A2126_v1.md#decision-scope-on-the-whole-sample) | Free marked convergence, comparison (6)–(9) under projection to the given marking, integrality and division closure at the limit. |
| [Finding](#finding) | [C2137](../../claims/Yin_C_A2137_v1.md#decision-reviewed-exact-marked-ranks) | Original events, torsion-freeness, whole-sample integrality and matrix closure over a division ring. |
| [Finding](#finding) | [C2133](../../claims/Yin_C_A2133_v1.md#decision-reviewed-calculated-supports) | Literal constants from the whole short ball with one lift at each fixed calculation bound. |
| [Finding](#finding) | [C2130](../../claims/Yin_C_A2130_v1.md#decision-reviewed-uniform-subsystems) | Uniform subsystem over the free group, recovery of power outputs and growing operation bounds. |
| [Finding](#finding) | [C2129](../../claims/Yin_C_A2129_v1.md#decision-reviewed-prescribed-coefficients) | Equation (1) for the fixed prescribed system augmented by bounded ordinary patterns with the actual coefficients. |
| [Finding](#finding) | [C1158](../../claims/Yin_C_A1158_v1.md#statement) | Comparison only with the monomial estimates for polynomial quantiles. |
