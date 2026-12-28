---
author: Yin
---

# Independent review of the first height moment for one amenable scalar

## Finding

At 2026-12-28T15:16 UTC I independently reviewed for Yin the entire statement and argument of [C2211 v1 as proposed](../../claims/Yin_C_A2211_v1.md#decision-initial).
I was a separate agent outside proof development and received the fixed proposal, the governing instructions and access to the necessary mathematical inputs.
I read no development discussion, author defenses or earlier review conclusions.
I find the argument valid, including the uniform bound in (6) and both equivalences with the [amenable domain question](../../tasks/Yin_T_A0002_v2.md#contract).

Since \(\ker c^*c=\ker c\), C2210 applies with one input and width at most one, giving \(M(P)\le 1/4\).
Under the domain assertion C2189 applies on the torsion-free amenable product itself.
The kernel projection is then zero or one, so all coefficients at positive heights vanish and rank \(1/2\) cannot occur.

Under failure, C2202 gives independent \(F_l,E_j\), with \(t\) fixing the first event and cycling the \(N\) disjoint copies of the second through the common spare-bit corner.
Thus \(e_l p=q_l\) even if several indices use the same period.
The affiliated equations for each lamp leave just \((1-b)v\) free, and exchanging input and output at a unit preserves the uniqueness of the visible coordinates.
The free input and these independent choices account for the full nullity since \(1-zt\) is a unit in the affiliated ring.
On the \(e_l\) component the geometric factorization in (5) puts every projected \(r\) coordinate in \(\operatorname{ran}V_l\), as \(q_l\) commutes with \((zt)^N\).
Positivity and contractivity give the asserted order bound.

I checked the intermediate coordinates of the stopped shifts in both directions.
For \(U=Tb\) with array label \(b\), the forward denominator uses \(U(1-e)\) and the adjoint uses \((1-e)U^*\).
The forward sum ends at the terminal marker, while the backward sum stops before the starting marker and the final \(U^*\) reaches it.
This also works for adjacent markers.
In an inner comparison the right equal-bit guards suppress both return branches at an immediate disagreement.
Otherwise the swap creates the starting marker and changes no later pair.
Hence denominator evaluation and the reversal after a sign test use only the listed sites.
Completed outer readings keep all lamp events fixed, and on the chosen graph the input to the final inverse is exactly \(d-1\) times the source.

On \(q_l\) the prescribed signs leave the distances independent and geometric, with mean one and variance two.
The cut on their sum therefore loses a vanishing conditional fraction.
Including the spares and the ordinary stream still gives \(O(j+2)\) inspected sites uniformly for \(l<j\).
C2197 on the single lamp gives \(j\,\tau(\mathbf1_{(0,2^{-j/8}]}(a))\to0\) by integrability off zero.
Conditioning on the bit at a site costs at most a factor two, so the union bound survives averaging over inspected patterns.
For the operator norm the common truncation length is linear in \(j+2\).
Keeping the stopping projections in each translated term restricts its nonzero input to paths on which the tested site has the spectral cut.
Conjugation by the shifts and swaps permutes these cuts.
Each completed bit acts as a projection, leaving at most one unpaired \(a^\dagger\) per witness term.
The fixed nesting depth gives only polynomially many terms, so for some fixed \(C\) the norm is bounded by \(C(j+2)^C2^{j/8}=o(\sqrt N)\).
This verifies (6) without summing norms over bit patterns.

Intersecting the two cuts loses at most twice the trace defect.
For \(x\) on their intersection both \(x\) and \((zt)^Nx\) lie in \(g_l\), so the kernel vector differs from the isolated \(r\) input by at most \(2\|Sg_l\|\|x\|/\sqrt N\).
The resulting trace bound on \(V_l^*DV_l\) and (5) give (7).
For \(0<n<N\) the \(N-n\) partial isometries in the coefficient at height \(n\) have pairwise orthogonal initial sites and pairwise orthogonal final sites.
The band therefore has squared norm at least \(\tau(q_l)/8\) before the Parseval error, leaving at least \(\tau(q_l)/32\).
The new size has \(0<r_*<s\), so \(4^{-s}r_*<1/2\) and the three packing ranks have sum below one as required by [C1402](../../claims/Yin_C_A1402_v1.md#the-amenable-question) in C2202.
The height-zero corner intertwines coefficient extraction and scales the squared norms by \(\rho\).
This preserves width one, gives rank \(1/2\) and yields \(\rho N\tau(q_l)/128=\rho\,2^{-l-11}\).

Individual bands suffice for the prescribed unbounded weight, with no disjointness requirement.
In the oracle example \(\log(1+2^{j_l})\ge 2^{l^2+2}\log 2\) on the unbounded halting domain, giving divergence for every fixed positive exponent on that same scalar.
Membership at a candidate \(j\) needs only a bounded simulation in \(X\), so the unused array slice in C2202 gives \(W_J\equiv_T X\).
The known kernel trace bounds the squared error of each power approximation by its trace excess, hence finite partial sums are uniformly computable in \(W_J\).
The jump decides strict lower-cut membership for the sum.
Conversely a certified strict tail inequality can be found from the sum and the partial sums, or by searching a computable bound tending to zero.
By (8) this bounds \(2^{j_l}\) for any selected sufficiently large \(l\), deciding the halting domain by finitely many graph tests with finitely many exceptions hard-coded.
This proves the claimed degree and rules out the stated tail bound.

The cited project arguments cover the substantive inputs used here, including the unconditional omitted-zero logarithmic inequality on both amenable groups.
I found no missing source input in this deduction.
This review covers the interfaces below and does not re-audit external sources, the complete proofs of the input Claims or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2211 proposal](../../claims/Yin_C_A2211_v1.md#decision-initial) | Fixed proposal dated 2026-12-28T15:14 and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2211_v1.md#statement) | All quantifiers, first moment bound, rank-half restrictions, arbitrary weights, simultaneous divergence, degree and tail assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2211_v1.md#argument) | Whole proof including the source system, uniform spectral cuts, norm control, Fourier bands, scalar packing and both oracle reductions. |
| [Finding](#finding) | [C2210](../../claims/Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | First moment with one input and comparison with the logarithmic weight. |
| [Finding](#finding) | [C2202](../../claims/Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Group and period construction, guarded comparison, return equations, changed system size in scalar packing and word problem control. |
| [Finding](#finding) | [C2189](../../claims/Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Injectivity of a nonzero scalar on the amenable product under the domain assertion. |
| [Finding](#finding) | [C2197](../../claims/Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Integral logarithm inequality on countable amenable groups and small positive lamp spectrum. |
