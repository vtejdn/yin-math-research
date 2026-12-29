---
author: Yin
---

# Diffuseness and the ambient commutant of one additional projection

## Finding

At 2026-12-29T19:57 UTC I independently reviewed the full statement and argument of [C2435 v1](../../claims/Yin_C_A2435_v1.md#statement) for Yin.
I was an isolated agent outside proof development.
I received the fixed Claim, the Task contract and the scope of the initial review, then checked the relevant dependency arguments and sources without prior verdicts on the Claim or development discussion.
The Claim had Git blob identifier `fba8fb41800c3334ca4ebaaa5825d6aab72ccd63` in the working tree.
The contract, earlier Claims and source notes below matched commit `995b7e39c2faa345430630a1962e1ebdc3a15c7d`.

**Verdict**

The proof establishes the equivalence of the three conditions in each applicable convention and the necessary bound (2) for \(0<\eta<1\).
In the first convention one can choose the extensions for each \(\eta\).
In the second the matrices stay unchanged.
The commutant test takes place in the whole resulting ultraproduct, and diffuseness concerns \(B\) itself, even when its center is diffuse and its fibers are finite dimensional.
The test uses the trace and von Neumann algebra structure in the analytic part of A0009 v6.
This review covers only that comparison and gives no conclusion on the full reconstruction contract.

### Obstruction and lifts

The central support of a minimal projection is a central atom because every central cut either fixes or kills the projection.
Inside that factor comparison fills the unit with equivalent minimal projections, finitely many by faithfulness and finiteness of the trace.
Each \(p e_{i1}\) has initial support in \(e_{11}\) of trace at most \(\eta\), since its final support lies under \(p\).
The trace of the join is at most the sum, so the common kernel has trace at least \(w/n-n\eta\).
The sum of its diagonal copies commutes with every matrix unit and vanishes on the other summands.
This projection is killed by \(p\), hence is proper, and applying the argument to \(1-p\) gives the other half of (2).
Thus one atom rules out arbitrarily small traces.

In the diffuse case a minimal projection in a maximal abelian subalgebra would have scalar corner in \(B\) by maximality.
The equal splits in C2419 therefore apply, since normality gives suprema along chains and any nonzero remainder admits arbitrarily small positive cuts.
Assigning successive dyadic phases to the nested equal pieces gives unitaries converging in norm, with each fixed nonzero moment eventually zero.
This uses no countability of generators.

For arbitrary indices the trace quotient is a unital \(C^*\)-algebra with faithful trace.
One can lift its contractions to contractions by clipping the modulus of bounded lifts at one.
For a fast Cauchy subsequence, resetting each next lift to the preceding lift outside a suitable ultrafilter set bounds successive distances by a summable sequence uniformly in the index.
The coordinate limits then represent the trace metric limit.
This verifies the extension of the unit ball argument and normality of the trace.
Trace preservation implies normality of each inclusion by testing the difference of the two suprema of a bounded increasing net with the faithful trace.
For a polar partial isometry the two complementary projections have equal trace on every central cut, so C2422's comparison argument extends it to a unitary.
The squared distance to this unitary is bounded by the trace of \((1-x_j^*x_j)^2\).
Projection lifts follow from positive contraction lifts and rounding at \(1/2\).

### Free projections

The scalar edge in C839 gives the alternating orthogonal tensor spaces for \(M_j\) and the two-point algebra with positive weights \(\eta,1-\eta\).
Right multiplication by \(M_j\) preserves the initial projection letter even when the last letter contracts to a scalar.
Left multiplication by a centered \(M_j\) letter sends this space into its orthogonal complement.
Consequently for fixed \(L\) the Gram operator of the \(L\) inclusions differs from the identity in norm by at most
\[
 (L-1)\max_{1\le s<L}|\tau_j(u_j^s)| \qquad (L\ge2).
\]
Conjugation takes the initial letter space onto its left translate.
Approximate invariance of the centered vectors thus gives \(L\lim_\omega\|\operatorname{proj}_{H_j}\xi_j\|_2^2\le\lim_\omega\|\xi_j\|_2^2\) for each \(L\), before letting \(L\) grow.
The adjoint family has the same invariance.
The starting and ending conditions select orthogonal word types with possible overlap counted twice, so both vanishing estimates leave only words beginning and ending in \(M_j\).
On this remaining space the two products with \(p_j^0\) have different initial letters and squared norms \(\eta(1-\eta)\|\zeta\|_2^2\) each.
The commutator is bounded on the trace Hilbert space, so its vanishing forces the centered family to vanish.
The remaining coordinate scalars represent their ultralimit.

### Uniform estimate for matrices

The Gaussian density is invariant under left and right unitaries and a maximal minor vanishes with probability zero.
Polar integration gives the exponential law at scale \(d\).
If \(\|G\|>8\), a point of the half-net has image of norm greater than four.
Testing \(S_d>16d\) at exponent \(1/2\) gives (4), with \(5^{2r}\) net points and \(2r\le d\).
The volumetric net bounds hold in the ambient real dimensions by packing disjoint balls of half the separation.

Write \(\beta:=\min(\alpha,\eta)\) after the complement reductions.
For large \(d\), \(b,h\ge\beta d/16\) and \(d-k-r'\ge b\), including at \(\eta=1/2\).
Intersecting the low singular subspace with the fixed codimension \(b\) coordinate space leaves at least \(h\) directions if \(\dim Q\ge l\).
On the norm bound, the frame net adds at most \(t\sqrt h\) to the Frobenius norm.
For a fixed frame the test at \(t^{-2}\) on \(S_{(d-k)h}\le4t^2dh\) contributes \(4dh-(d-k)h\log(1+t^{-2})\) to the log bound.
Adding \(2r'h\log(1+16/t)\) gives at most
\[
 dh\bigl(4+\log17-(\beta/8)\log(1/t)\bigr).
\]
Thus \(\log(1/t)\ge8(5+\log17)/\beta\) suffices for \(c_1:=\beta/16\).

With \(G^\dagger\) the Moore–Penrose inverse, \(GG^\dagger=P\), so the residual is \((1-P)[Z,P]G\).
The bound \(8\delta\sqrt d\) and \(\|(1-Q)T\|_F\le\|G_2T\|_F/t\) give exactly (5) without a norm estimate for \(G^\dagger\).
Multiplying its residual on the left by \(1-L\) and on the right by \(1-Q\) removes the term with \(T\).
Conditional on \(G_2,G_1Q\), the remaining columns in an adapted basis are independent complex Gaussians with covariance \(d^{-1}I_k\).
The row cut has fixed dimension under this conditioning, so the scaled squared norm has law \(S_s\).
The norm and commutator restrictions are used only to imply a small value of this variable.
When \(\dim Q<l\), both \(k-\dim L\ge\alpha d/2\) and \(r-\dim Q\ge\eta d/2\) hold for large \(d\).
Consequently \(c_2:=\alpha\eta/4\) works, and \(8(1+8/t)\delta\le\sqrt{c_2/2}\) forces the value below or equal to \(s/2\).
The test at one gives \(\exp(-(\log2-1/2)s)\).
Combining the two exceptional probabilities allows \(c:=\tfrac12\min(c_1,c_2(\log2-1/2))\) in (3) for sufficiently large \(d\).

### Simultaneous choice and the ambient test

The block net has real dimension bound \(\sum_i d_i^2\le d\max_i d_i\) and its centers satisfy the same trace restrictions.
The commutator changes by at most twice the normalized distance.
Taking \(\max_i d_i/d<c/(2\log(1+8/\delta))\) bounds the failure probability by \(e^{-cd^2/2}\) plus (4) counted once.
This uniformity permits projections chosen after observing \(P\).

Bounded matrix sizes on an ultrafilter set would give a constant size on a smaller such set and hence a finite dimensional product by compactness of bounded balls.
For the Haar unitary, continuous functions of the lifts represent continuous functions of the limit.
The uniform law of the limit makes the endpoint neighborhoods arbitrarily small, and continuous majorants give the same limiting control on their coordinate masses.
Thus each fixed arc partition gives the required block sizes and representatives.
For any finite initial list the union bound gives simultaneous existence on an ultrafilter set.
Intersecting with the set where \(m_j\) reaches the last index shows that the longest feasible list eventually covers every fixed test along \(\omega\).
Complementation restores the larger traces.

A nonscalar von Neumann commutant has a nontrivial spectral projection, whose trace lies strictly inside one of the tested intervals.
For its lifts \(z_j\) and the corresponding fixed finite family of arc projections \(e_{ij}\), the off-block part is \(\sum_i e_{ij}[e_{ij},z_j]\), vanishing in tracial \(2\)-norm.
The compressions are contractions, so their idempotence errors vanish as well.
Rounding costs at most twice the error in this norm and preserves block diagonality.
The resulting projections still have traces inside the interval along the ultrafilter and commutators tending to zero, contradicting the fixed positive bound.

### Source verification

I checked the cited earlier arguments at the uses below and accept the standard source inputs at the following scope.
In the [AP18 draft](../literature/AP18/readme.md#yin-edition) I checked [Theorem 2.4.8 and Proposition 2.4.13](../../literature/pdf/AP18.pdf#page=44) for comparison and minimal projections, [Proposition 2.6.4](../../literature/pdf/AP18.pdf#page=53) for completeness with faithful trace, and [§5.3.2](../../literature/pdf/AP18.pdf#page=78) for the scalar reduced word decomposition.
I read the completeness proof of [Proposition 5.4.1](../../literature/pdf/AP18.pdf#page=81) for sequences and checked its extension above.
Rounding includes the endpoint one and avoids the half-open interval in the proof of Lemma 5.4.2.
In Conway's second edition I checked [Theorem V.8.1](../../literature/pdf/Con90.pdf#page=160) for the closed unital self-adjoint algebra generated by the circle coordinate, which separates points, and [Theorems IX.2.2–2.3](../../literature/pdf/Con90.pdf#page=278) for bounded normal operators and their Borel spectral projections.
These passages cover the analytic inputs used here.
I did not audit the textbook proofs in full or review unrelated conclusions of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2435 statement](../../claims/Yin_C_A2435_v1.md#statement) | All hypotheses, both ambient conventions, equivalence and atom bound. |
| [Finding](#finding) | [C2435 argument](../../claims/Yin_C_A2435_v1.md#argument) | Complete proof including uniform probability bounds, diagonal choice and ambient commutants. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Analytic and tracial comparison only. |
| [Finding](#finding) | [C2419](../../claims/Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Central supports of minimal projections and equal splits producing a Haar unitary. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Scalar free product, faithful trace and alternating tensor decomposition. |
| [Finding](#finding) | [C2422](../../claims/Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Extension of partial isometries by comparison on central cuts. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#tracial-ultraproducts) | Trace quotient, completeness and projection lifting with the endpoint included. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Approximation on the circle and spectral calculus at the precise passages above. |
