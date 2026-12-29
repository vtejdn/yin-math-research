---
author: Yin
---

# Independent review of coefficient detection for simple cyclic fractions

## Finding

At 2026-12-29T05:16 UTC I found the full statement of C2253 v1 proved, including the strict inequality (2).
I was an isolated reviewing agent for Yin with no role in developing the proof.
I read the proposal through its [initial decision](../../claims/Yin_C_A2253_v1.md#decision-initial) of 2026-12-29T05:15 UTC (Git blob `06df8d57cbc9e2a5991b53f861e243217729ddde`), then the relevant part of C581 v1 and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for context.
I received no development discussion, defense or earlier review findings.

The trace distribution of each infinite order generator is Haar since every nonzero power has trace zero.
This gives the affiliated inverse, while the expansion at zero is formal.
Each term contributes bounded coefficients, so \(M\) is finite even when the expansion is outside \(\ell^2\).
Moving a right label \(h\) to the left replaces \(k_i\) by \(h^{-1}k_i h\), preserving the phase and the shifted coefficients.
The intersection hypothesis must hold for the resulting directions.

Two intersecting cosets through \(y\) meet in the translate by \(y\) of the subgroup intersection.
Thus each cyclic coset has at most \(N\) polynomial labels and at most \(N-1\) further exceptional labels, including any multiple intersections.
The subtractions leave \(F\) off \(E\) and zero on \(E\) in each cyclic summand.
If \(M=0\), each remaining Laurent expansion is zero, so multiplication by the corresponding denominator gives zero numerator and \(B_0\) also vanishes.
This includes the empty sum.
After normalization the first difference with phase has coefficients bounded by two and support size at most \(N+2(2N)=5N\).

I checked [C581 (11)](../../claims/Yin_C_A0581_v1.md#two-bounds-on-one-singular-subspace) with its stated trace and right spectral projections.
The left cosets within each direction are distinct, including the singletons for the trivial subgroup.
Pairwise trivial subgroup intersections give \(K=1\), and the multiplicities give \(A\le1+d\) with \(d\le N^2+2N\).
Thus \(L\ge\max(8A,16d)\) gives (4) by monotonicity.
The Haar arc bound gives \(tT(t)\le10Nd+\sqrt{|E|}\le L\).
Under the proposed contradiction hypothesis each iteration takes \(L^{-a}\) to at most \(L^{1-2a}+L^{-199}\), giving the successive exponents \(36,70,138\) from \(19\).

The meet of the retained right projections and \(\mathbf1_{[0,\delta]}(|B|)\) has trace at least \(1-T(t_*)-\delta\).
On its range \(B'=B\) has norm at most \(\delta\), so this meet intersects \(\mathbf1_{(\delta,\infty)}(|B'|)\) trivially.
The projection dimension formula gives the claimed tail bound without commutativity.
The trivial summand survives since \(\sqrt{|E|}<t_*\), and \(\|B'\|\le L^{24}\) gives (5).

Outside \(E\) the translated Fourier supports of the truncated summands are disjoint.
Consequently the squared norm of each \(f'_C-p_C\) is at most \(\|B'\|_2^2\).
The discarded part of the numerator has norm at most \(10N L^{-69}\) in \(L^2\).
With at most \(5N+4N\) coefficients, the residual numerator has coefficient sum norm at most \(3\sqrt N(2L^{-44}+10NL^{-69})\le L^{-41}\).
Convolution with the formal geometric series preserves this upper bound on each coefficient regardless of the index gaps.
It bounds \(F\) off \(E\) and the coefficients of each \(p_C\) on \(E\).
At each label in \(E\), at most \(N\) such coefficients contribute alongside the coefficient of \(B_0\).
Thus \(M\le\max\{L^{-41},L^{-44}+NL^{-41}\}<1\), contradicting the normalization.
Scaling restores (2), and taking differences proves uniqueness for fixed generators and phases.

The cited C581 estimate supplies the only substantive prior result needed here.
I found no missing source for this argument.
This review covers its application and the full local proof, leaving other conclusions of C581 and the determinant questions in A0006 outside the verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2253_v1.md#statement) | All allowed groups, generators, phases and sums, the zero criterion, strict bound (2) and uniqueness for fixed choices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2253_v1.md#argument) | Whole proof including exceptional labels, tail iteration, truncation and coefficient recovery with the stated constants. |
| [Finding](#finding) | [C581](../../claims/Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Inequality (11) for distinct left cosets in each subgroup and pairwise trivial subgroup intersections, including the trivial subgroup. |
