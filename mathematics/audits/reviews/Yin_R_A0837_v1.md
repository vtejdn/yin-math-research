---
author: Yin
---

# Equivariant factorizations and invariant Hilbert norms

## Finding

At 2026-12-20T06:26 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A0880_v1.md#statement) and [argument](../../claims/Yin_C_A0880_v1.md#argument) of C880 v1 as registered at 2026-12-20T06:22 UTC.
The reviewer had no part in proof development and received the fixed claim, relevant mathematical inputs, applicable rules and scope before making this initial assessment.
No proposer discussion or previous review of C880 or C879 was used.
I checked the argument of C879 directly for the singleton lists required here.

**The argument proves both factorizations, their converses and the equivalence with an invariant Hilbert norm.**
I found no missing mathematical step at this scope.
This is a review of an intermediate result, with [A0009's completion criteria](../../tasks/Yin_T_A0009_v1.md#completion-criteria) outside its scope.

### The two tests

The orbit family contains the entire image of the unit ball and is invariant since left multiplication by any group element permutes the group.
For repetitions, zero weights and distinct translates alike, the sum of squared norms of the vectors tested by type two is at most \(P^2\sum_i\lambda_i=P^2\).
The sign coefficients are real, so the resulting random sum is \(u(Z)\) for either domain field.
The product trace is the average over the finite sign space.
At a given trace tolerance, continuity at zero supplies one small ball at threshold one.
Rescaling bounds the tails uniformly on the unit ball.
Splitting according to \(\|Z\|>A\) then costs at most \(P^2T_2^2/A^2\) plus the unit ball tail at \(s/A\), with \(A\) chosen before \(s\).

This is exactly the uniform sign test of [C876](../../claims/Yin_C_A0876_v1.md#argument), since \(\delta_t\le t s^2+N(s)\).
I checked the passage through conditioning on independent Gaussian moduli, the variance derivative and the common cut at one small scale.
Truncating the whole finite list first preserves the defect bound, and the [finite tests in C875](../../claims/Yin_C_A0875_v1.md#finite-tests) allow arbitrary index sets through the ultralimit trace and bounded truncations.
For [C877](../../claims/Yin_C_A0877_v1.md#argument) take \(\mathcal B=\mathcal M\), one coefficient equal to one and \(q=2\).
The conditional resolvent for the fixed algebra and convex averaging of the translated truncated tests give \(4^{-2}S\le K+4\gamma S\) with \(4\gamma=4^{-2}/2\).
Absorption precedes removal of the truncation.
Thus the invariant weight works without an invariant mean.
It has an affiliated inverse, so the converse uses only [continuity of multiplication in measure](../literature/FK86/Yin_U001.md#measure-topology-interface).
A scalar weight with zero kernel gives the claimed unweighted bound.

For \(0<p<2\), scalar concavity gives \(\mathbb E\|u(Z)\|_p^p\le (MPT_2)^p\) even below one.
In [C878](../../claims/Yin_C_A0878_v1.md#a-fourth-moment-lower-bound) independent signs have \(m=1\) and \(\rho_i=1\), so the fourth moment estimate uses \(k=2\).
The defect inequality is \(d\le3\delta_t(D_\epsilon)\).
Its integral has the same finite positive factor on both sides.
With coefficients \(\sqrt{\lambda_i}a_i\) this gives \(K\le3^{1/p}MPT_2\) for the singleton lists, with the factor three applied to moments.

In [C879](../../claims/Yin_C_A0879_v1.md#argument) the [free resolvents of C874 v2](../../claims/Yin_C_A0874_v2.md#the-two-resolvents) give the derivative at boundary weights too, by bounding slopes with the two minimizing pairs.
At the common maximizer the vertex inequalities control the sum over scales, and the two geometric series converge precisely in the required range.
The trace loss under tail meets is bounded by the factor \((1-2^{-p})^{-1}\).
After the finite tests and invariant descent, the squared division factor on blocks with maximum index \(j\) is at most \(4\tau(f_0)^{2\alpha}2^{(p-2)j}\).
This matches the second cost in (4) there, while the first bounds \(\tau(f_0)\) and hence supplies the uniform positive lower bound for \(f\).
For entries normalized to \(K=1\) the compression by \(p_j\) has squared norm at most \(C_p 2^{(2-p)j}\), forcing the \(d_{-\infty},d_{-\infty}\) corner to vanish as \(j\to-\infty\).
The case \(K=0\) gives the zero map.

The same \(f\) works on the whole orbit.
On each spectral cut of \(f^\alpha\) for \([1/n,n]\), the compressed Jordan operator has quadratic form at least \(1/n\) times the squared Hilbert norm.
The cuts exhaust the identity, so uniqueness enforces consistency under rescaling, field linearity and equivariance.
For the converse \(\|f^\alpha\|_{1/\alpha}=1\) and [the two product estimates and sum bound](../../claims/Yin_C_A0879_v1.md#estimates-in-the-reverse-direction) give continuity even for \(p<1\).

### The embedding

A trace tail neighborhood is invariant under every \(\theta_g\).
Continuity of the inverse on the image and continuity of \(u\) give such a neighborhood with preimage between a ball of radius \(r>0\) and the unit ball.
Invariance gives \(\|\pi_g\|\le1/r\) simultaneously for all \(g\).
If unit vectors had Hilbert images tending to zero, multiplying by \(w^{-1}\) on both sides would force their original images to tend to zero in measure, contradicting continuity of the inverse.
The resulting equivalent complete norm is induced by the pullback of the tracial inner product, taking its real part in the real case.

In the full Fock construction real symmetry gives cyclic vacuum moments and cancels the two vacuum terms of the left and right commutator.
Separate weak operator continuity extends the trace identity in each argument.
The right polynomial orbit spans all finite tensors of real vectors by induction, and their complex span is dense for every Hilbert dimension.
This gives separation, hence faithfulness.
The orthogonal actions extend on every tensor power and preserve the vacuum.
For the complex map \(u(ix)=i u(x)\), and \(x,ix\) as real vectors are orthogonal with equal lengths.
Thus the vacuum norm is exactly \(\|x\|_H\).
For a Hilbert unit vector,
\(1\le 1/4+8\tau(1_{(1/2,\infty)}(|u(x)|))\).
The resulting \(3/32\) bound scales uniformly to vectors of norm at least any fixed positive radius, proving continuity of the inverse.
The upper operator norm bound gives forward continuity.
No countability assumption enters either implication.

### Sources and limits

I checked [PR17, arXiv v5, Section 3, pp. 14–16](../../literature/pdf/PR17--arxiv-v5.pdf#page=14) and [AMTT20, arXiv v3, Theorem 3.5, p. 12](../../literature/pdf/AMTT20--arxiv-v3.pdf#page=12) and [Remark 3.18, p. 22](../../literature/pdf/AMTT20--arxiv-v3.pdf#page=22) as comparisons.
PR17 (3.2) averages squared inverse costs over densities, while AMTT20 treats a scalar invariant weight and discusses type two.
Neither supplies the noncommutative implications here.
For attribution of the standard Fock model I checked [NS06, Definitions 7.13 and Remarks 7.14, pp. 103–104](../../literature/pdf/NS06.pdf#page=120) and [Proposition 7.18, pp. 107–108](../../literature/pdf/NS06.pdf#page=124).
That proposition concerns a finite basis and a generated \(C^*\)-algebra.
C880 supplies the argument for the von Neumann algebra in arbitrary dimension.

I accepted [AP18, Theorem 9.1.2, p. 140](../../literature/pdf/AP18.pdf#page=146) for the unital tracial inclusions, the [recorded circular normalization](../literature/NS06/Yin_U003.md#inspected-passages) and [sequential spectral convergence](../literature/BHL21/Yin_U001.md#separability-in-the-applications) at their indicated scopes.
The latter reduction uses one countably generated subalgebra for each sequence.
This review excludes a fresh audit of external proofs, priority, and conclusions of the supporting claims outside their uses here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C880 statement](../../claims/Yin_C_A0880_v1.md#statement) | Both fields, arbitrary groups, both factorizations and converses, estimates and invariant Hilbert norm equivalence. |
| [Finding](#finding) | [C880 argument](../../claims/Yin_C_A0880_v1.md#argument) | Whole argument including all four claim interfaces, topology in both directions and the full Fock realization. |
| [Finding](#finding) | [C876](../../claims/Yin_C_A0876_v1.md#decision-reviewed-random-tests) | Uniform sign tails to a common injective weight and the variance derivatives used for the free test. |
| [Finding](#finding) | [C877](../../claims/Yin_C_A0877_v1.md#decision-reviewed-equivariant-cuts) | A fixed weight for exponent two and invariant increasing projections for singleton lists. |
| [Finding](#finding) | [C878](../../claims/Yin_C_A0878_v1.md#decision-reviewed-pointwise-comparison) | Circular moment bounded by three times the sign moment for affiliated coefficients. |
| [Finding](#finding) | [C879 singleton test](../../claims/Yin_C_A0879_v1.md#testing-mixtures-of-lists) | All mixtures of lists with one entry, invariant density, lower bound and uniform Hilbert cost. |
| [Finding](#finding) | [C879 argument](../../claims/Yin_C_A0879_v1.md#argument) | Construction for singleton lists, injectivity of the Jordan operator and reverse product and sum estimates. |
