---
author: Yin
---
# Uniform integrals for a smooth difference

## Finding

At 2027-01-02T07:14 UTC I completed an isolated Codex review for Yin of the entire statement and argument of C3044 v1.
I had no part in developing the proof and received the fixed mathematics, the applicable rules and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without development discussions, assessments or prior review conclusions for C3044.
I found no mathematical gap in (1)–(3), their uniformity or the sharpness assertions, taking the upstream results at the scopes below.

### A single specialization

The kernel \(N\) is locally indicable because its finitely generated subgroups are free abelian.
Thus [C3033 (1)](../../claims/Yin_C_A3033_v1.md#a-condition-on-finite-sets) passes up the quotient map at the same height and radius, and the mark lengths agree in the two groups.
For a locally indicable quotient the zero length meets the hypothesis with height zero.
The identity block of the graph column gives full input support even for unbounded \(X\).
The [length assertion](../../claims/Yin_C_A3043_v1.md#lengths) and [simultaneous tests](../../claims/Yin_C_A3043_v1.md#finite-requirements) of C3043 therefore give one output for this graph at each evaluation.
The rank test uses \(J\), and the volume test uses a single bounded matrix over \(N\) formed by stacking \(J\) and \(e^{-T}I_{2k}\).
Its restriction has input Gram \(W^*W+e^{-2T}I_k\), with the identical formula for \(W_0\).
Both are bounded below by \(e^{-2T}I_k\), so the full-input logarithms give (4) with one occurrence and the same cost for every \(T>0\).
Neither \(D\) nor the precision enters the expression used to compute the output list.

### Uniformity of the abelian estimate

The [field argument](../../claims/Yin_C_A3042_v1.md#polynomial-tests-on-an-abelian-group) only needs torsion-free abelian \(N\) for the asserted rank agreement over its fraction field.
Every nonzero denominator is nonzero almost everywhere on the dual.
For a matrix of rank \(r>0\), restriction of its column span to the rows of an invertible \(r\)-minor is an isomorphism.
This verifies the proposed factorization, so the [Gram formula](../../claims/Yin_C_A3043_v1.md#tables-of-exact-equalities-and-degrees) uses invertible Grams, with a separate zero branch for rank zero.
It also verifies the projection formula for the full column specialization.
The two block ranks of \(P^0\) sum to at least \(k\), and the constant and leading coefficients of the corresponding minors give \(b\ge\lceil k/2\rceil\).

Enumerating pivot choices, clearing denominators and collecting words by every possible partition at each power gives finite bounds and a computable polynomial list without deciding any group equalities.
The chosen denominator \(q\) is nonzero in the group ring and \(\log^+\|q\|_\infty\) is bounded by the fixed term and polynomial bounds times \(1+\log^+\|a\|_\infty\), taking the positive part to vanish at zero.
For a nonzero formal \(b\)-minor \(p\) of the cleared matrix let \(m>0\) be its largest collected coefficient modulus.
The [six coordinates of C2622 (5)](../../claims/Yin_C_A2622_v1.md#operations-on-the-lamps) match [C2709 (1)](../../claims/Yin_C_A2709_v1.md#scalar-tests) even when they generate a nonprimitive subgroup.
Integrating that estimate at \(s=e^{-v}\) gives
\[
   \int\log^-|p(D)/q^b|
   \le \log^-m+C/\gamma+b\log^+\|q\|_\infty .
\]
The maximizing coefficient is a nonvanishing evaluation in the list, so this is bounded by a fixed multiple of \(H(a)\).
All larger minors vanish identically, while the chosen one is nonzero almost everywhere.
Its modulus is at most \(\|J\|^{b-1}\) times the smallest positive singular value of \(JP^0\) in each such fiber.
The negative logarithmic cost for all \(b\) values follows by summing, and passes to \(W_0\) by equality of the output Grams.
The bounds use no frequency control.
Taking maxima of the length denominators and a union of the polynomial lists is valid because the costs are nonnegative and \(H(a)\ge1\).
For integer parameters each surviving polynomial has modulus at least one and at most polynomial growth, including the constant case with empty tuple.

### Spectral and projection estimates

The zero mass on the specialized input is \(k-b\), so its contribution to (4) is exactly \(-(k-b)T\).
The other contribution is bounded below by \(-L_-(W_0)\).
On the original input the integral of the truncated logarithm is
\[
 L_+(W)-kT+\int_0^T\Delta_{e^{-t}}(W)\,dt .
\]
This formula counts the kernel and remains valid at atoms since each positive value meets the moving endpoint at most once.
The regularization adds at most \(k(\log 2)/2\), and \(\|W\|\le\|J\|\).
Consequently the integral of \(b-\Delta_{e^{-t}}(W)\) is bounded above uniformly in \(T\).
Its integrand is nonincreasing, so taking the supremum of initial integrals retains exactly the positive part.
For \(H_X=(I_k+X^*X)^{-1/2}\) the graph isometry gives \(W=ZH_X\).
As in [C3042](../../claims/Yin_C_A3042_v1.md#the-integrated-estimate), the kernel of \(\mathbf1_{(s,\infty)}(|Z|)H_X\) has codimension at most \(\Delta_s(Z)\), and \(W\) has norm at most \(s\) on this kernel.
This proves the required comparison also at \(s=0\).
The [sum estimate in C1440](../../claims/Yin_C_A1440_v1.md#operations-with-bounded-logarithmic-cost) bounds \(L_+(Z)\) by \(L_+(X)+L_+(D I_k)+2k\log 2\), using C3033 (2) for the first term.
Monotonicity gives the single-threshold bound, and for \(k=1\) full rank gives an affiliated unit whose entire negative logarithm is counted.

For the spectral projection \(P\) in the proof, bounded truncation and monotone convergence give \(e^{-t}\mathrm t(EPE)\le\|ZE\|_2^2\).
Since \(\mathrm t(EPE)=\mathrm t(PE)\) and \(\mathrm t((I-P)E)\le k-\mathrm t(P)\), commutation is unnecessary.
The supremum defining \(\eta_Z\) is nonincreasing, hence measurable.
Integrating the excess gives at most twice the deficit integral in (1) plus \(k\), even with projections chosen separately for every \(t\).

### Applications and scope

The [smooth construction of C3035](../../claims/Yin_C_A3035_v1.md#smooth-input-and-remaining-group-operations) gives the required lamp kernel and acting quotient at height three for either action.
The [prescribed extensions of C3040](../../claims/Yin_C_A3040_v1.md#across-the-scales-and-the-signed-action) preserve the action on the six named sites and the lengths used here.
For \(X-Y\) one uses \(X-A\) in the estimate, with finitely many layouts and the bounded additional labels admitted for sufficiently large \(R\).
The [equality pairs in C3042](../../claims/Yin_C_A3042_v1.md#equality) have determinant zero after conjugation because \(DD^\sigma=d^2\), and rank one since \(D\) is injective.
Direct sums with a final zero approximant in odd size give rank \(\lceil k/2\rceil\) and kernel trace \(\lfloor k/2\rfloor\).
Since \(\Delta_s(Z)\le r(Z)\) and \(\eta_Z(t)\ge k-r(Z)\), either strict improvement would force the corresponding integral to diverge.
Adding \(A\) preserves the difference for the full system.
The zero approximant gives the uniform partial integral for \(Y\), while [C3035 (1)](../../claims/Yin_C_A3035_v1.md#two-forms-of-divergence) has a nonintegrable lower tail for its full negative logarithm.

For [C2712 (1)](../../claims/Yin_C_A2712_v1.md#a-sufficient-test-for-negative-uniformity), the bounded signed occurrences give finitely many parameter-free layouts even with coincidences or an empty pivot.
An invertible affiliated pivot has relative inverse equal to its inverse.
Thus a common length denominator and cost suffice, and \(T\mathrm t(E)\le T\eta_Z(T)\le\int_0^T\eta_Z(t)\,dt\) proves (3).
Each comparison-region measure is bounded by the trace of the set projection, excluding the required growth at the stated lengths.

I checked the cited project inputs for applicability and found no additional unaccounted source requirement in the new argument.
This review takes C3043 and the other upstream results as fixed inputs and does not independently certify their proofs or underlying sources.
The restricted obstruction does not resolve the unrestricted torsion-free question or the full A0006 v2 contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3044 v1 statement](../../claims/Yin_C_A3044_v1.md#statement) | All hypotheses and conclusions of (1)–(3), including parameter dependence, sharpness and applications. |
| [Finding](#finding) | [C3044 v1 argument](../../claims/Yin_C_A3044_v1.md#argument) | Entire proof, including simultaneous specialization, uniform minor estimates, both integrations and all cited interfaces. |
