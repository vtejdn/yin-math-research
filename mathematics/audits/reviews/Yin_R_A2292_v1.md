---
author: Yin
---

# Common small spaces and the conditional threshold in C2324

## Finding

At 2026-12-29T12:18 UTC an isolated agent for Yin independently checked the full statement and proof of [C2324 v1](../../claims/Yin_C_A2324_v1.md#statement) through its initial decision, Git blob `8a06f84751c4e2d10dfb7b994d612c70acd93dab`.
The reviewer had no part in development and received the proposal and access to its named inputs and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract), without development dialogue, defenses or prior findings on the proposal.
The argument establishes the stated claims at the indicated scopes.

### Actual equality

Finiteness makes the polar parts of the injective square factors unitary.
The middle fraction and its adjoint give \(A_1US=A_0C\) and \(B_0S=rB_1UC\), respectively.
Substituting these into (6) uses only commutation of \(S,C\) with each other.
The identities for \(GG^*\) and \(JJ^*\) bound \(\|G\|^2,\|J\|^2\) by \(2/(1+r^2)\) and \(1\), respectively, and show both ranges are dense.
Expanding the four defects with positive signs on \((G,C),(J,S)\) leaves the two scaled marginal differences plus \(L_T(B_1)-L_T(rB_1)\).
The common scaling adds \(l\) and replaces \(T\) by \(T-l\) in each original cutoff for \(T\ge l\).
The last difference tends to \(+\log r\) since the scaled \(rB_1\) is an injective contraction.
Thus C1327 applies with the same strict tails and normalized trace.
The left factors in (6) bound the translated \(C,S\) tails by the stated crossed minima, with \(rB_1\) giving the stronger bound for \(S\).
The extra weight \(r^2\) cannot increase the low count for \(J\), and the two discarded end intervals have vanishing cost.
Dominated convergence then excludes two integrable stack tails.
For the vertical stack of \(Z_i^*\) the modulus is \(K_Z\), so a failure in C2322 would give an integrable exponential bound or a gap, also after normalizing the trace.
Group automorphisms preserve the singular laws, and common scaling on either side preserves the product relation.

### Coupling and conditional estimates

Left polar alignment preserves the required laws.
Rational levels decreasing to \(s\) recover the strict spectral cut by normality and give simultaneous monotone versions in (3).
Positivity of the matrix densities and the bimodule identity justify the recursive inner products and balancing.
Splitting the full first letter into its expectation and centered part gives an isometry onto the word space and the compression (8).
Cycling one generator past a reduced centered word of length at least two gives zero trace on both sides, since replacing a product of adjacent letters by its expectation still leaves a nonempty centered word.
Length one and the base use the layer traces.
Separate weak continuity extends traciality, and bounded terminal vectors from the base give cyclicity by density.
This yields a faithful normal trace and normal trace preserving inclusions identifying the two product coordinates.

For \(\zeta=e\Omega\) each complementary high projection costs at most \(\epsilon\|\zeta\|\).
Off \(R\), (8) bounds the squared compression norms by \(c_{Zi}\), and \(Q_0+Q_1\ge I\) accounts for the empty summand.
On the two pieces of \(R\), right multiplication by \(e\) contracts the trace \(L^2\) norm even without commutation.
The two squared main bounds sum to \(m_Z(s)\), while the error in Euclidean norm is at most \(\sqrt2\,\epsilon\|\zeta\|\).
The positive limiting coefficient \(\sqrt{b_Z}\) allows one shift for both stacks uniformly in \(s,T\).
In (2) at \(T+l'\) the initial interval costs \(o(1)\) since \(h_A,h_B\to0\), and (9) then costs at most a factor \(1+\delta\) on the rest before taking the lower limit.

### Rates and example

The sets \(R_Z(s)\) shrink and their integrands decrease.
After the small initial fraction of the cutoff is removed, the lower bound therefore holds at every large depth by setting \(s=uT\).
The product dimension estimate controls the lower discard and gives \(O(1/s)\) mass up to and including \(e^{-s/2}\) by letting the exponent increase to \(1/2\) from below.
The product and its adjoint bound the upper discard by \(r^2e^{-s}\) for either marginal.
The remaining integral of order at least \(1/s\) thus forces both the asserted probability and measure bounds.

In the example \(p_{2m+j}=(a-j)/((2m+j+a)(m+a))\) for \(j=0,1\).
These summable positive masses dominate \(s_n\), and \(p_{m-1}-p_m=2s_{2m}-s_m\) for every \(m\ge1\).
Hence each positive marginal mass agrees, and normalization gives agreement at zero.
The level sums differ by one, and the larger conditional bound is at most \(1/2+1/a<c_*\), including at strict cutoff jumps.
This leaves the strict endpoint open and supplies no group-ring example or Task completion.

### Source scope

The listed inputs support the stated uses.
The word construction proves the required realization locally.
The reviewed proposal lacks a bibliographic attribution for the standard tracial amalgamated free product construction.
This attribution needs a separate source check since the cited C1613 comparison concerns estimates for already free measurements.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2324_v1.md#statement) | Both product hypotheses, stack and conditional bounds, rates, location and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2324_v1.md#argument) | Full proof including (6)–(9), the tracial realization, all cutoff limits and the commuting example. |
| [Finding](#finding) | [C1327](../../claims/Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Nonnegativity and the overlap upper bound for defects of contractions in (2). |
| [Finding](#finding) | [C2322](../../claims/Yin_C_A2322_v1.md#decision-reviewed-partial-translations) | Failure of a finite test gives a power bound or gap for the rectangular stack over a torsion-free group. |
| [Finding](#finding) | [C2319](../../claims/Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Affiliated inverse identity (1) and its use for injective square factors in a finite algebra. |
| [Finding](#finding) | [C1613](../../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Comparison only with the supremum over base projections in the free stack estimate. |
