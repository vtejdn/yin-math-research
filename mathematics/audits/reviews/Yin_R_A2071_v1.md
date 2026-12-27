---
author: Yin
---

# Logarithmic determinants and simultaneous selections on a forest of blocks

## Finding

At 2026-12-27T16:38 UTC I independently checked the full statement and argument of [C2102 v1, initial decision of 2026-12-27T16:35 UTC](../../claims/Yin_C_A2102_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I formed my findings in isolation from the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical inputs, without development discussions or earlier verdicts on C2102.
Only afterwards did I check the selected decisions of the four supporting Claims and the review scopes those decisions declare.
I checked the uses below directly and relied on no separate reading of earlier R findings.

**Conclusion.**
The proof establishes (1)–(7) with the stated quantifiers, including countably infinite blocks in (1)–(4) and attainment in (4) for finite blocks.
The determinant uses the summed trace and omits the zero singular spectrum.
A single infinite block is admissible and (3) then provides no independent lower bound on its selected logarithms.
The unrestricted lower bounds in the Task do not follow.

### Resolvents and logarithms

Right translation preserves the ordering of displacements used to number the at most \(D\) incidences at a site.
This gives a finite number of root types for C1414 and C1631–C1632, even with infinite blocks.
Dummy columns of the graph are sampled surely and dummy rows never, giving no kept bits or entropy.
The common row and column bounds give the stated norm bound by Cauchy–Schwarz.
With \(S\) skew-adjoint, \(I+S\) has inverse of norm at most one, and its diagonal blocks are the two resolvents by elimination.
Removing a block separates its sites, since a remaining connection between two of them would give a cycle.
Consequently \(X=U_b^*M^{-1}U_b\) satisfies \(X=D_b-D_bS_bX\) with \(D_b\) diagonal and bounded below by \(1/(1+tK^2)\).
Writing \(A=D_b^{1/2}S_bD_b^{1/2}\) gives (8) and
\[
  S_b X=D_b^{-1/2}\big(I-(I+A)^{-1}\big)D_b^{1/2}.
\]
The graph projection thus gives the asserted probabilities of keeping incidences, with the column bit complemented.
Summing these diagonals gives \(1-\epsilon_v\) because \(SM^{-1}=I-M^{-1}\).
The two trace sums coincide with \(r_t\) by polar decomposition.

The uniform resolvent and inverse diagonal bounds on compact positive parameter intervals also bound the first two derivatives there, by differentiating the resolvents.
Thus one can differentiate the trace of the logarithm in norm before averaging, with cyclicity combining the terms from the scaled logarithm series.
In the derivative with respect to \(\log t\), the two diagonal multipliers contribute \(\sum_b p_{vb}(\log d_{vb})^{\cdot}\) at a site.
Adding the derivative of the correction in (9) gives
\[
   (\textstyle\sum_b p_{vb}-1)\dot\epsilon_v/\epsilon_v
       +\sum_b (p_{vb}-1)\dot p_{vb}/(1-p_{vb})
   =-\dot\epsilon_v-\sum_b\dot p_{vb}=0.
\]
There are no singular denominators for finite \(t\), and all terms of (9) vanish at zero.

The adjoint restriction in C1632 (1) reads sampled coordinates on the graph with logarithm \(-h_t/2\).
Removing the isometric normalization adds \(\Phi_L(1)/2\).
On the sampled target the shear has logarithm zero by unitary conjugacy to its inverse and multiplicativity.
The resulting direct sum with the identity proves injectivity, density and finite logarithm for \(FLE\) on the indicated corners.
The factor \(\sqrt t\) contributes \(r_t\log t/2\), and averaging the logarithms of the boundedly invertible diagonal factors contributes \(\langle\sum_b p_{vb}\log d_{vb}\rangle/2\).
This gives (10), and the correction in (9) plus \(\sum_b p_{vb}\log d_{vb}\) is exactly \(-\epsilon_v\log\epsilon_v+\sum_b(1-p_{vb})\log(1-p_{vb})\).

For a sampled bit of conditional inclusion probability \(q\), scalar Jensen on the sampled compression gives the lower contribution \(-q\log q\) after averaging.
Complementing the bits preserves the conditioned entropy and exchanges \(q\) and \(1-q\) by the finite pattern formula.
This gives half the sum of binary entropies even for complemented columns.
Since \(g''(p)=1/(1-p)-1/p\le0\) on \((0,1/2]\), concavity from zero and antisymmetry give \(\sum_i g(a_i)\ge0\) for the stated probability list, including an isolated site.
This proves the lower bound in (2), and the bit count and \(-x\log x\le1/e\) give its upper bound.
For squared singular value \(x\), the derivative of the scalar expression on the left of (2) with respect to \(\log t\) is \(-tx\log t/(1+tx)^2\).
Subtracting from its bounded value at one gives a nonnegative increasing function for monotone convergence, with zero contribution at \(x=0\).
Taking the two infima yields (3) even at divergence.

### Coupling and rank

The star laws agree on each shared bit by (1).
Moving the starting vertex across one edge disintegrates both constructions over the same bit with conditionally independent sides.
This proves consistency and root independence on finite spanning subtrees, including arbitrary finite restrictions of infinite stars.
Countably many cylinder probabilities give the measurable stationary extension.
The direct sum has the same spectral trace by its individual block laws, including the two kernel traces on the selected spaces.
Faithfulness gives injectivity and density, hence ranks \(r_t\) approaching \(r\).
The entropy in (2) continues to refer to the original graph law.

For any admissible selection, identification with distinct sites is isometric on each side.
The integer potentials along the unique forest paths give a diagonal unitary on each side on the unit circle, regardless of measurability of the chosen starting vertices, since only equality of spectral diagonals is needed.
For \(V=(I+UU^*)^{-1/2}U'D_0^{-1/2}\) the mixed derivative used to prove (11) is \(\mathrm t(V^*V)\ge0\).
Thus the circle average bounds the central value.
The uniform norm bound dominates the logarithm divided by \(\log s\) for \(s\ge2\), giving the converse rank inequality.
When each block is finite, the simultaneous conditional cylinder limits assign probability zero to every forbidden event because each is a countable union of forbidden cylinders restricted by measurable background conditions.
Testing against background indicators preserves zero probabilities even for minors whose entries vary with the background.
The countably generated matrix and partition law suffices, and the limiting conditional law can be used on the original background.
The expected occupied column count passes to the limit by the finite number of root bits, giving attainment, including the empty minors.

### Integral entries and costs

In a finite selected nonsingular minor the two logarithmic parts have ordered totals by integrality of its determinant.
Redistributing both parts separately as in C1645 preserves expected sums by nonnegative transport and bounds the negative expectation by the finite positive one.
No moment of the block size is used.
The resolvent diagonals tend to the kernel diagonals, giving (5) by bounded convergence.

The compression of \(I-C\) to any finite cycle kills its signed vector, so the probability of missing the cycle vanishes.
There are only countably many cycles.
Deleting the incident sites costs at most the sampled incidence density and the surviving incidence graph is a subgraph.
Each side of a deletion costs at most its lost dimension in rank by polar decomposition and can only decrease the regularized logarithm by positive order, using the adjoint for columns.
For positive remaining rank, (5) makes the normalized mean log singular value finite and nonnegative.
Jensen for \(\log(1+t e^{2x})\) now gives (6), and zero remaining rank gives the trivial bound.

C1632 (2) preserves the rank under any stationary coupling of the conditional support samples.
When costs approach zero for the selected matrix, subtracting \(r\log t\) from its bound leaves a lower bound tending to zero.
The integral of \(\log(x+1/t)\) on its positive squared singular spectrum decreases to twice its omitted logarithm.
This proves nonnegativity before using the exact entropy cost.
C1645 states its comparison for group-ring inputs, but the diagonal Jensen and complement calculation above applies conditionally to each random support projection, giving (7) after averaging.

For \(1+a+b\), deleting identity labels from a nonbacktracking circuit would leave a nonempty reduced word by the alternating signs and the prohibition on adjacent equal labels.
The resulting cubic tree also has full support projections.
Indeed for a kernel vector, the two forward children across each adjacent forward row have sum equal to the negative parent value.
Their squared masses sum to at least half the parent mass.
After the first generation there are two forward rows per column, so successive column shell masses cannot decrease from a nonzero starting value.
The same reasoning applies to the adjoint.
Thus exact-rank sampling retains the tree, and the finite-component edge count \(3-3d\le2-d\) requires \(d\ge1/2\).

### Source scope

The direct sources cover the uses above.
I accepted multiplicativity from [HS07, author edition, Propositions 2.5–2.6 on p. 7](../literature/HS07/Yin_U001.md#affiliated-logarithms) at the scope of the existing source inspection.
All factors are bounded with integrable positive logarithm.
Polar identifications put them in a common finite corner, where normalizing the trace and then multiplying the logarithms by the corner trace recovers the summed convention.
Zero corners contribute zero.
I did not re-audit the original source proof.
The previous finite-component criterion supplies a comparison and the transport and entropy arguments only.
No finite-component approximation of an infinite block is assumed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2102_v1.md#statement) | All hypotheses and conclusions (1)–(7), including infinite blocks, finite-block attainment and the exact-rank application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2102_v1.md#argument) | Full derivation through (8)–(11), conditional laws, entropy, rank, limiting operations, cycles and the cubic tree example. |
| [Finding](#finding) | [C1414 v1](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Covariant finite trace, polar dimension comparisons and nonnegative transport on padded incidence types. |
| [Finding](#finding) | [C1631 v1](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional determinantal laws, inclusion, avoidance, complementation and entropy with independent uniform priorities. |
| [Finding](#finding) | [C1632 v1](../../claims/Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Projection restriction and adjoint, finite logarithmic cost, equivalent corners and both support samples under any stationary coupling. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Additivity of full logarithms on equivalent finite corners for the graph normalization, shear and diagonal factors. |
| [Finding](#finding) | [C1645 v1](../../claims/Yin_C_A1645_v1.md#decision-reviewed-graph-cuts) | Transfer of the two logarithmic parts, diagonal Jensen and complement bounds with conditioning, and comparison with finite-component deletion. |
