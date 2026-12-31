---
author: Yin
---

# Independent review of the transfer of the omitted logarithm in C2780

## Finding

At 2026-12-31T17:27 UTC an isolated agent outside proof development reviewed the complete statement and argument of [C2780 v1](../../claims/Yin_C_A2780_v1.md#statement).
The initial inputs were the mathematical text, the specified dependency passages and the contract bound below.
No prior verdict, development discussion or author defense entered the review.

**Mathematical finding.**
The argument establishes (3)–(6) and the group action consequences with the stated hypotheses.
In particular the coefficient of the restricted logarithm is one even when restriction increases rank.
The reduction leaves the costs themselves to be controlled and does not resolve the unrestricted or torsion-free questions of A0006.

### The estimate with one reference

For \(e=\mathbf1_{(t,\infty)}(V_0)\), the compression of \(V_0^{-1/2}ZV_0^{-1/2}\) to \(e\) has expectation \(e\) and lies between zero and \(re\).
If \(b\) is its projection above \(1/2\), then \(\mathrm t e\le \mathrm t(e-b)/2+r\mathrm t b\).
Thus \(\mathrm t b\ge \mathrm t e/(2r-1)\).
The image of \(b\) under \(V_0^{-1/2}\) is closed and has the same trace dimension since the map is bounded below.
On this image the form of \(Q\) strictly exceeds \(t/2\) times the squared norm on every nonzero vector.
The intersection with the low spectral space is zero, giving (8) even with an atom at \(t/2\).

For \(p=\mathbf1_{(0,8]}(V_0)\), the part of \(p\) outside its meet with \(\mathbf1_{(0,8]}(Q)\) has trace at most \(n_Q(8)\), by the polar decomposition of \(\mathbf1_{(8,\infty)}(Q)p\).
On this remainder \(pZp\le 8rp\) suffices, while on the meet the compression of \(Q\) equals that of \(Q_8\).
The off-diagonal terms have zero trace.
Replacing \(\mathrm t(p(Q_8-I))\) by \(\mathrm t(Q_8-I)\) costs at most \(\mathrm t(I-p)\), included in the tail integral.

The derivative ratio \(2(x+1)\) gives the bound \(18g(x)\) up to eight by integration from one on each side.
Beyond eight the clipped expression decreases and \(g\) increases.
For \(x>4\), \(g(x)\ge1/5\) and \(1+\log(2x)\le 1+\log8+2g(x)\le22g(x)\).
Integrating (8) from eight with the boundary term at eight gives the tail bound \(44r\,\mathrm t g(Q)\) after the change of variable \(t=2s\).
The remainder contributes at most \(8r n_Q(8)\le40r\,\mathrm t g(Q)\), giving \(18+44r+40r\le102r\) in (7).

### Kernels, normalization and limits

The form inequality \(X\le rY\) gives \(\pi_Y\le\pi_X\).
In the corrected case \(W=X+\pi_Y+\epsilon I\) therefore lies below \(U_\epsilon\), has expectation \(V_\epsilon\) since \(\pi_Y\in B\), and satisfies \(W\le rV_\epsilon\).
This bypasses any need to identify \(E_B\pi_X\) with \(\pi_Y\).
The same comparisons hold with both corrections omitted.
Dividing the trace by \(\mathrm t I\) for C1926 preserves the expectations.
Order preservation and the normalization of scalar inputs bound \(D\) between \(\epsilon I\) and \((\|U\|+\epsilon)I\).
Membership in \(N\subseteq B\) permits the congruence through \(E_B\) without any action on \(B\).

The logarithm series along the two paths can be differentiated under the trace because the common bounds give a geometric majorant for the differentiated series.
Cyclicity cancels the congruence contribution in the trace difference.
For the pair normalized to sum to \(I\), scalar calculus gives (9), and congruence invariance gives \(\mathrm t g(Q)=h(U_\epsilon,D)\).
C2779 then supplies \(2\pi/\lambda\), yielding (3).
In the uncorrected case the relative input normalized by \(V_\epsilon\) has expectation \(I\), so its trace logarithm is nonpositive.
Common addition decreases each cost by the contraction comparison in C2779.
Moving the subtracted logarithm before passing to the limit avoids subtracting two infinite integrals.
The two logarithms decrease from a common scalar upper bound, proving (4) even at \(-\infty\).

For (6), \(P_X\le c^2I\) since the two summands act on orthogonal supports and \(c\ge1\).
The trace of \(I\) is \(k\), and the two regularized logarithms in (9) have equal trace.
The sum \(T=P_X+aP_X\) is injective even when the original kernels differ.
Thus \((T/(T+2\epsilon I))^{1/2}\to I\) in trace square norm.
Sandwiching the original difference contraction gives convergence in the same norm, hence convergence of traces of all polynomial truncations of \(\sum_{j\ge1}x^{2j}/(2j)\).
Taking their supremum gives the lower limit inequality for the costs, and common addition gives the upper one, including infinite cost.

### Group and family scope

Only terms from the same left coset survive in \(E_H(A^*A)\), and left translation preserves their Gram matrices.
The right coset decomposition preserves the subgroup spectral trace, so taking the square root divides the omitted logarithm by two.
Zero padding preserves the positive singular values in summed trace.
The finite permutation argument in C451 uses a positive integer product on the nonzero spectrum of the integral Gram matrix and upper semicontinuity of the lower truncation with value zero at zero.
This proves the required sign without assuming convergence of kernel masses.
For \(A=0\) the corrected input is \(I\) and all costs vanish.

For sofic \(H\) under the gap and inclusion hypotheses, a lower bound \(-K\) gives each cost at most \(2k\log c+2K\).
Conversely a per-generator bound \(L\) gives the lower bound \(-102\pi c\,\#F\,L/\lambda\) since each occupied coset consumes at least one unit of integral coefficient mass for nonzero \(A\).
This proves the individual equivalence and the uniform equivalence over arbitrary families at fixed \(k,c\) with common upper bounds on \(\#F\) and \(1/\lambda\).

The invariant square-summable coefficients are supported on finite orbits, with finite orbit sums dense in the fixed space.
The gap therefore passes to matrices by summing on entries.
For full conjugation, each finitely generated subgroup of the finite-orbit subgroup has center of finite index by intersecting the generator centralizers.
The representative rewriting gives a finitely generated center whose separating finite-index kernels are normal in the entire finitely generated subgroup by centrality.
Its finite quotients therefore supply all required finite permutation tests.

For an injective complex Gram input, rescaling by \(\alpha>0\) changes the defect cutoff to \(\epsilon/\alpha\) and multiplies the relative rows by \(\alpha^{-1/2}\), preserving logarithmic integrability.
The uncorrected bound is uniform over all cutoffs, so C2770 gives splitting and containment of the least subgroup.
Its finite generating set lies in finite orbits, and intersecting the stabilizers in \(L\) centralizes the whole subgroup.

**Source scope.**
The cited local passages supply the inputs used here.
The comparison to C2770 (7) is methodological, since C2780 proves its own spectral estimate.
I found no missing substantive source in the inspected argument.
I checked the interfaces of the cited claims and the indicated local derivations without reauditing the full proofs of those claims, their external sources or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2780 statement](../../claims/Yin_C_A2780_v1.md#statement) | All hypotheses, estimates, equivalences and group action consequences. |
| [Finding](#finding) | [C2780 argument](../../claims/Yin_C_A2780_v1.md#argument) | Whole argument including (7)–(9), both regularizations, limits and subgroup applications. |
| [Finding](#finding) | [C2779 statement](../../claims/Yin_C_A2779_v1.md#statement) | Gap (1), relative cost and positive input estimate (2). |
| [Finding](#finding) | [C2779 resolvents](../../claims/Yin_C_A2779_v1.md#comparing-two-resolvents) | Congruence invariance, (5) and common addition. |
| [Finding](#finding) | [C1926 normalization](../../claims/Yin_C_A1926_v1.md#conditional-normalization) | Existence, scalar normalization and order preservation. |
| [Finding](#finding) | [C2075 restriction](../../claims/Yin_C_A2075_v1.md#a-subgroup-determined-by-a-positive-form) | Gram decomposition and order bound (2). |
| [Finding](#finding) | [C451 determinant](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Elementary integral finite permutation argument only. |
| [Finding](#finding) | [C2770 statement](../../claims/Yin_C_A2770_v1.md#statement) | Row module, splitting test (4) and finite generation for one injective Gram input. |
| [Finding](#finding) | [C2770 comparison](../../claims/Yin_C_A2770_v1.md#separating-cosets) | Dimension comparison around (7). |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the restricted reduction only. |
