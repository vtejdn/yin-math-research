---
author: Yin
---

# Repeated words with common endpoints and transport

## Finding

At 2026-12-30T07:09 UTC an isolated agent for Yin independently checked the entire statement and argument of the uncommitted C2518 v1 dated 2026-12-30T07:06.
The reviewer had no part in developing the proof and received the fixed claim, the applicable rules and access to the cited mathematical inputs.
No proposer discussion, prior review findings or subsequent arguments entered the review.
The proof establishes (1), the collision and ordinary piece conclusions after deletion, and both conclusions about orbits under \(Gr(3)\).
I found no unresolved mathematical or source issue in these deductions.

### The estimate

The dimension inequality persists on each successive subspace in C2394.
The construction of the forms and row contractions there uses no path multiplicity hypothesis.
In particular C2394 (5) gives \(B_i A_b|_N=0\) for every \(i,b\), so the stack for one stage annihilates all later inputs.
Pulling a row back along the extended path cancels the last left translation on its own edge.
For another incoming color \(b\) the resulting coefficient is taken at the transport with that edge traversed backwards, precisely the term for \(wib\) in (3).
Absent incoming colors contribute zero.

At the root the matrix obtained by summing the diagonal blocks at the identity is positive with trace one.
Its Hilbert-Schmidt norm is at least \(a^{-1/2}\).
At a nonempty active word ending in \(b\), the permitted \(Q_i\) sum to \(H_b\).
In the direct sum of the equations, each child of an active word occurs once, and the previous terminal coordinates pass through with zero error.
Monotonicity of the reading count ensures that this accounts for every active word at the next level and every newly terminal word.
The contraction on each row thus gives (4), including when a continuation has no readings.

For fixed starting vertex, ending vertex and transport, specifying the final two colors of a terminal reading recovers the suffix uniquely by tracing backwards.
Left multiplication by the inverse suffix transport recovers the transport of its active prefix.
The multiplicity is therefore at most \(l(l-1)B\) across all lengths together, even though \(B\) imposes no bound on pairs of inactive words.
The one-edge version gives \(lB\) for the odd errors.
Apply orthogonality of group translations in the regular trace entrywise and Cauchy-Schwarz over the readings of each word.
There are at most \(n\) readings for active words and odd errors, and at most \(h\) for terminal words.
This gives the three bounds in the argument since \(\mathrm t P^2=1/p\) and \(\mathrm t Z^*Z\le u^2/p\).
For \(h=0\) the terminal weight vanishes.
The empty readings give \(B\ge1\).

Averaging only the active weights over \(R+1\) levels and adding the terminals once at the chosen level avoids a factor of \(R\) on their contribution.
The accumulated error has norm at most \(u\sqrt{RnlB/p}\) by Cauchy-Schwarz in the level index.
This proves (5) for \(p>0\), and the bound is immediate at zero.
The invertible change in C2394 preserves trace dimensions by polar decomposition.
On the intersection with the low spectral space of \(Y\), its successive substitution estimate gives \(\|x\|\le C_0su^{-b}\|x\|=\tfrac12u^{k-b}\|x\|\), forcing \(x=0\).
The codimension sum, the total trace \(kn\) for large \(s\) and normality of the finite trace at zero give exactly (1).

### Splittings and pieces

C2006 (14) gives every retained input one edge per color, and distinct input cosets give uniqueness backwards at each split output.
The estimate before (15) and the separate \(a-1\) coordinates are the inputs to C2397 (8) under exact divisibility alone.
With \(s=e^{-\theta L/8}\), the two spectral cutoffs there lose at most \(O(d_cs)+s^{-4}e^{-\theta L+o(L)}\) in component \(c\).
The surviving image has the same dimension, and deleting \(u_c\) inputs costs at most \(u_c\).
When \(u_c\ge d_c\), zero already bounds \(d_c-u_c\) from above.
Thus summing over at most \(N\) components leaves at least \(D/2-o(1)\) in the summed trace, uniformly in the splitting and deletion.

For \(R=\lceil N/h\rceil\) we have \(n/(R+1)\le h\) and \(Rns^2\le N(N+1)e^{-\theta L/4}=o(1)\) uniformly for \(h\ge1\).
Since \(n\ge D/2\), a sufficiently small \(c\) ensures \(h<n\) throughout the stated range.
Only finitely many normalized scalar lists arise for fixed \(K\), so (1) forces \(B\ge cD/h\) with \(c\) independent of \(\theta\) at sufficiently large depth for each fixed \(\theta\).
At the common start each word determines at most one path, so the paths have different words.
The representatives telescope to give the same actual product \(y\,U(\mathrm{path})x^{-1}\) for all of them.
No simultaneous choice of additional starts is required.

For the source check I compared the cited unit with Gru15, arXiv:1210.0178v2, §1.1, pp. 2–4, Definitions 1.1–1.3.
The oriented coloring is reduced in that convention.
The two notions of piece count distinct labelled path maps and maps inequivalent under automorphisms of the entire labelled graph, respectively.
For a subarc the induced readings are such maps, possibly starting at outputs.
Distinctness survives restriction and reversal because a fixed prefix can be followed uniquely backwards.
The same uniqueness extends any automorphism identifying corresponding subarcs back to the original starts.

With \(h=\lfloor cD/3\rfloor\) two distinct reduced paths are available for large \(D\).
Canceling the common end and cyclically reducing their concatenation with one reversed leaves a nonempty walk, since complete cancellation would identify the two paths.
This includes the case of one empty path.
The whole walk retains identity transport under conjugation.
A shortest closed subinterval of the linear walk cut at a junction is a simple circuit meeting at most two surviving arcs, with no identity requirement on this shorter circuit.
It violates \(C(3)\) by the ordinary piece criterion.

### Orbits and scope

Following a fixed labelled path and then its reverse gives mutually inverse maps between the full vertex orbits of its endpoints, also across isomorphic components.
In the selected union with orbit sizes at most \(h\), more than \(h\) starts therefore give two inequivalent readings even under the full automorphism group.
The same circuit argument with essential pieces forces \(B=1\) when the union has \(n>h\).
For this union without deletion, C2397 (8) gives a lower bound of \(d_*-o(1)\) while (1) gives at most \(C_K(2h+o(1))\).
The case \(n\le h\) follows from \(d_*\le n\), proving (2) for every \(h\ge1\) after enlarging the constant.

The threshold \(\lfloor\epsilon D/C_K\rfloor\) excludes at most \(\epsilon D\) distinguished inputs for large \(D\).
C2006 (15) excludes only \(o(D)\) further inputs from the nonsofic conclusion because \(N/(DL)\to0\).
At every remaining base input the closed color products form the conjugate of the corresponding closed path group.
An automorphism preserves each signed color sequence, so these actual products fix every coset in its orbit and lie in every associated conjugate of \(\Gamma\).
The orbit has more than \(\epsilon D/C_K\) distinct cosets.

The source definitions suffice without a presentation or embedding theorem.
I checked the cited project inputs at their invoked interfaces without reauditing the underlying circuit construction or the determinant theorem used inside C2006.
C2006 (3) and C2023 (8) describe the remaining issue and a comparison only.
This review covers neither a realization nor a resolution of the torsion-free questions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2518 v1 statement](../../claims/Yin_C_A2518_v1.md#statement) | All hypotheses and conclusions of (1), deletion and collision bounds, failure of ordinary \(C(3)\), (2) and the common nonsofic subgroup conclusion. |
| [Finding](#finding) | [C2518 v1 argument](../../claims/Yin_C_A2518_v1.md#argument) | Entire proof through the orbit argument, including cutoff uniformity, both piece criteria and the limits of the conclusions. |
| [Finding](#finding) | [C2394 v1](../../claims/Yin_C_A2394_v1.md#decision-reviewed-matrix-paths) | Dimension condition (1), construction of (5), recurrence (6) and triangular combination of stages without the path assumptions of its final bound. |
| [Finding](#finding) | [C2397 v1](../../claims/Yin_C_A2397_v1.md#decision-reviewed-transport-readings) | Endpoint Fourier coefficients, normalization and the uniform surviving trace estimate (8) after deletion. |
| [Finding](#finding) | [C2006 v1](../../claims/Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Exact divisibility, distinguished coordinates, size bounds, simultaneous splittings (14), uniform small norm, closed products and the nonsofic consequence of (15). |
| [Finding](#finding) | [Gru15 source unit](../literature/Gru15/Yin_U001.md#closed-paths-and-the-two-small-cancellation-conditions) | Reduced labellings, ordinary and essential pieces and the two closed path criteria in §1.1, pp. 2–4. |
