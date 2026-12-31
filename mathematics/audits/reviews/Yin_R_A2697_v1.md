---
author: Yin
---

# The order of a lamp modulo the coefficient subgroup

## Finding

At 2026-12-31T09:11 UTC I found the full statement and argument of C2713 v1 supported, including the leading constant and the restriction on both pivot subgroups under their respective hypotheses.
I reviewed the proof as a separate agent who took no part in its development.
This initial isolated review used the fixed mathematical text, the dependency passages below and the A0006 v2 contract, without assessments, prior reviews or development discussion.

For the left cuts, the meet of the spectral projections for \(|Y_j^*|\) has trace tending to one and makes each \(Y_j^*e\) bounded.
Thus \(eR\) has support in the union of the right cosets \(Bx_j\).
The difference before expectation costs at most \(\epsilon+\|1-e\|_2\|D\|\) because the cut is on the left of the entire restricted error.
For reversed factors, the right cuts for \(|Y_j|\) instead give \(\|R-Re\|_2^2=\tau(R^*R(1-e))\to0\) by normality when \(R\) is in trace \(L^2\).
This yields support in the union of \(x_jB\) without commuting any cut past \(P_E\).
For \(a\in Bx_j\cap L\) the intersection is \(Ka\), while for \(a\in x_jB\cap L\) it is \(aK\).
Both give the same rule for translation by the annihilator of \(K\).
The resulting at most \(m\) character vectors admit a common annihilating functional on \(m+1\) coordinates for each fixed shift list.

At \(-\alpha+i\operatorname{arcosh}2\) the zero of the translated radicand is simple and the other radicands have positive real part for distinct phases modulo \(2\pi\).
In a relation the highest derivative of order \(k\) at that phase would contribute a nonzero coefficient at exponent \(1/2-k\), absent from all lower derivatives and all the other phases.
This proves independence also for the limiting derivative families.
If the divided difference matrix is \(H\), the old coefficients are \(H^{\mathsf T}\) times the new ones.
Since each entry has modulus at most \(\delta^{-m}\), the new maximum is at least \(A_0\delta^m/(m+1)\).
The normalized functions converge along a subsequence with each fixed derivative by the real mean value formula on each cluster.
The nonzero analytic limit gives finitely many intervals with a fixed derivative of one real component bounded away from zero on each.
The C2621 divided difference estimate applies there, with order zero excluding sufficiently small sublevels.
The resulting fixed positive power on this subsequence rules out the proposed violations with exponent \(1/n\) and constant \(n\), proving uniformity in (5).

The phase image of the annihilator has order \(N\) or is the full circle, since its annihilating integers are precisely those \(r\) with \(u^r\in K\).
Use Borel representatives up to Haar null sets.
Conditional on the preceding shifts at fixed \(x\), each forbidden arc removes at most \(1/N+\delta/\pi\) from the next hit probability, even if a hit strongly favors that arc.
Iteration and convexity therefore give the claimed lower bound.
On the hit set the weight \(w\) in the construction of C2621 vanishes, giving exactly \(F_0\) for the first pair.
For fixed separated shifts the coefficient with \(|b_j|=1\) has prefactor of modulus at least \(c\epsilon^{1/8}\) outside an exceptional set of measure \(O(\epsilon^{1/16})\) by the two factors of \(d\).
This exception and all prefactors are independent of the first angle.
With \(\delta^m=\epsilon^{1/8}\) the sublevel ratio is \(O_m(\epsilon^{1/4})\).
Integration bounds the measurable simultaneous hit event uniformly without selecting the functionals measurably.
Taking the root in the lower bound and restoring the discarded measure at most \(4\epsilon\) preserves a positive power.

The open strip in the example spans \(m\) spacings and contains at most \(m\) points of each orbit.
Integrating \(1-s/\pi\) over its two halves gives \(m/N-m^2/(2N^2)\).
Interpolation uses orbit-invariant measurable coefficients bounded for each fixed \(N\), which suffices for the asserted sharpness over \(M_B\).

The forest equations \(p_iw=q_j\) propagate from one vertex per tree, including the fixed scalar row.
The inverse transforms as \(QK_0^{-1}P^{-1}\), so all changes cancel in the complement.
On each right coset of \(B\) the transformed pivot acts as the same matrix on copies of \(\ell^2(B)\).
Its kernel and adjoint kernel therefore vanish already over \(B\), giving the affiliated inverse there.
Expanding the first column costs at most one translate per term, also allowing a zero sum or empty pivot.
The adjoint gives the reversed order with the term count of its own first column.
Bounded integral cost bounds both counts uniformly.
For \(\rho=\mu(E\cap B_0)\), C2712 (1) gives absolute error at most \(e^{-T}\) on that portion and \(T\rho\to\infty\).
Thus \(m/N\ge(1-o(1))\rho>0\) eventually, giving (3) for every allowed choice of bases.

The direct mathematical inputs suffice.
For precision, the subgroup inclusion used in C2713 is in the opening paragraph of C158 v3's subgroup coordinates argument, more directly than its statement link suggests.
The right coset check above needs no hypothesis on a quotient of \(G\).
The branch identity uses the constructed function of C2621, beyond the properties listed in its existence statement.
This review covers those uses only.
It establishes a necessary condition for the proposed approximation, leaving its integral realization and the determinant questions of A0006 v2 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2713 v1 statement](../../claims/Yin_C_A2713_v1.md#statement) | Both factor orders, uniform estimate, first-order sharpness, pivot subgroups and sequence conclusion. |
| [Finding](#finding) | [C2713 v1 argument](../../claims/Yin_C_A2713_v1.md#argument) | Whole proof including coset orientations, analytic and probabilistic estimates, interpolation, changes of basis and adjoints. |
| [Finding](#finding) | [C158 v3 subgroup inclusions](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Right coset decomposition and reflection of affiliated invertibility for the pivot. |
| [Finding](#finding) | [C2621 v1 branches](../../claims/Yin_C_A2621_v1.md#flat-functions-and-two-analytic-branches) | The constructed function on the region where the first cosine is smaller. |
| [Finding](#finding) | [C2621 v1 sublevels](../../claims/Yin_C_A2621_v1.md#polynomial-tests) | One-dimensional derivative estimate on the finite cover. |
| [Finding](#finding) | [C2622 v1 lamps](../../claims/Yin_C_A2622_v1.md#operations-on-the-lamps) | Formula (5), independent coordinates, bounded positive denominator and binomial factors. |
| [Finding](#finding) | [C2712 v1 test](../../claims/Yin_C_A2712_v1.md#a-sufficient-test-for-negative-uniformity) | Hypotheses, costs, error normalization and portion sizes in (1). |
| [Finding](#finding) | [C2712 v1 spectral cuts](../../claims/Yin_C_A2712_v1.md#unbounded-coefficients-on-the-other-side) | Simultaneous left truncation alone. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope with the lower-bound questions only. |
