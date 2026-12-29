---
author: Yin
---

# Independent review of integer scales and spectral cuts in C2287 v1

## Finding

At 2026-12-29T07:35 UTC I reviewed the [initial proposal](../../claims/Yin_C_A2287_v1.md#decision-initial) for Yin in a separate agent context with no role in proof development.
I received the fixed statement and whole argument with their declared inputs and checked the six interfaces below without development discussion, author defenses or prior review findings.

**Gap in the positive tail.**
The output filtration in [Adjacent exponents](../../claims/Yin_C_A2287_v1.md#adjacent-exponents) makes a false inclusion immediately before (8).
Write \(Y\) for the original polynomial output.
Scaling the solution by \(u^{m-j}\) gives output \(u^{m-j}Y\), whereas (5) with \(k=m-j\) and \(y=Y/u^j\) requires \(u^{m-2j}Y\).
In the scalar algebra take \(A(u)=u^2\), \(Z(u)=(-u^2,1)\), \(m=3\) and \(j=2\).
The solution \((1,u^2)\) has degree below three with both earlier output coefficients zero and coefficient one at degree two.
Yet \(M_{m-j}=M_1\) comes from \(uy=u^2x\), hence \(y(0)=0\) and the vertical part is zero.
This refutes the proposed coefficient inclusion.
It leaves the second inequality of (8) unsupported and does not refute that inequality or the theorem.

**Other steps checked.**
The graph equations and selector rank differences in C837 use relative inverse identities on affiliated columns, which apply also to unbounded letters.
C1022 applies over the real scalar field to the tracial Sylvester rank.
Proper sublevels are finite, so the two ranks are simultaneously maximal off a countable union of finite sets.
The evaluation and interpolation bounds on the two section maps give \(m(p+c)-(m+l)p=mc-lp\) without the bijectivity used elsewhere in C2282.

Dividing out common initial zeros of the pair allows Laurent witnesses and gives the lower bound \(b\) for the trace of \(P_k\).
Each bounded system lifts its image projection exactly.
After a common right spectral cutoff, the lifted pairs converge in norm and the discarded part of the projected constant term costs at most the square root of the discarded trace in square norm.
Increasing the bounded systems gives \(\mathrm t(P_k)\le b\) and (6).
Strong convergence preserves the closed span of the coordinate images, and dimension subtraction then gives the limiting kernel dimensions.
Division of an output vanishing at zero identifies the horizontal part with \(I_{k+1}\).
The compression therefore has masses \(b-i_k\) at zero and \(i_{k+1}\) at one, giving (7).
The input filtration divides the input and witness by \(u^j\) and leaves the output in (5) scaled by \(u^{-j}\), which gives the first inequality of (8).

**Consequences.**
The missing bound affects the endpoint \(i_{+\infty}=b-r\), hence both assertions of (2) and their use in the common cover.
Conditional on (2), truncation to \(-m\le k<m\) loses at most \(2lp/m\), strictly below the prescribed loss since \(p\le D\).
The common limiting tuple and adjoint letters meet C972 and C958, including uniform ranks and graph moments after arbitrary common dilations.
At a punctured limit the finitely many scaled open intervals become disjoint, and the strict margin and rank convergence control both uncovered masses.
Translation and reversal preserve the degree bound, and constant subsequences use convergence of the zero masses.
The subsequence argument then gives uniform lengths.
Conditional on this cover the C2148 sign integral has omitted scalar tails at most \(4e^{-T}/\pi\) on covered values.
The remaining trace cost is bounded by the uncovered positive mass.
Contractions allow telescoping, and C958 controls the products on the common bounded-length integration sets even for distinct parameters across signs.
Kernel projections handle endpoint choices.
These checks do not establish unconditional comparison from the submitted argument.

**Source scope.**
The six declared project inputs identify the steps used, and I found no missing source at those interfaces.
I checked their applicability without re-auditing their full proofs, external literature or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2287_v1.md#statement) | All scale, cover and trace word assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2287_v1.md#argument) | Whole proof with a failed inclusion before (8) and dependent conclusions unresolved. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated graphs, selector ranks and input compression. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial rank sublevels over the reals. |
| [Finding](#finding) | [C2282](../../claims/Yin_C_A2282_v1.md#decision-reviewed-projected-multipliers) | Section estimate by evaluation and interpolation. |
| [Finding](#finding) | [C972](../../claims/Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Fixed affine tests at a common limit. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform rank and projection word comparisons. |
| [Finding](#finding) | [C2148](../../claims/Yin_C_A2148_v1.md#decision-reviewed-moving-cuts) | Sign integral and joint products given a common cover. |
