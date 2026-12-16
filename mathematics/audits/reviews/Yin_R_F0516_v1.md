---
author: Yin
---

# Independent review of the finite word criterion for signed pencils

## Finding

At 2026-12-16T02:33 UTC I independently checked the full [F0512 v1 candidate](../../claims/Yin_C_F0512_v1.md#decision-words-candidate) of 2026-12-16T02:31 UTC for Yin.
I worked in an isolated Codex context outside proof development, with the candidate, necessary mathematical inputs, Task scope and applicable rules.
I formed the initial findings before consulting the earlier reviews of those inputs and received no development discussion, strategy notes or proposer defenses.

The two finite tests suffice for (3) and the stated affine consequences.
For each fixed pencil and coupling the conclusion is pathwise on the sizes satisfying both field invertibility and (2).
The offsets may depend on the sample and size.
The argument gives no guarantee of infinitely many such sizes or of (3) with zero offsets.
This is an intermediate result for F0012 v4.

### Lengths and diagonal occurrences

For \(B_j=ca\) the discrepancy in (1) is \(aB_vc+\sigma_v aB_{v^R}c\).
Ordinary transpose in the second summand reverses the word and gives exactly the stated representation in dimension \(2q\).
At length zero the reachable span has dimension one, even though the output then vanishes by \(2ac=0\).
If two successive spans agree, every letter preserves the earlier one by left multiplication.
Otherwise each step adds at least one dimension, so length \(2q-1\) reaches the full span of all word images.
For the unmarked words the analogous initial vector is the pair of identities in a space of dimension \(2q^2\) over \(\mathbb C(z)\).
The trace difference is linear there, and the bound \(2q^2\) even allows one extra step.
This includes an empty unmarked alphabet.

After passage to the composition flag, the selected maximal diagonal minors together form an upper block triangular minor with nonzero determinant.
Thus a marked letter can survive in at most one diagonal block, and there it has rank one.
It may disappear entirely in the diagonal tuple.
The monic drift gives full image span on the whole space and strict increase on each nonzero proper subspace by irreducibility.
The word bases in the flag give this irreducibility over the extension and at every regular specialization.

### Alternating form and the signed input

In a block where \(T_j=ca\ne0\) the trace of \(B_jB_v\) receives exactly the contribution \(aT_vc\).
Taking the word \(u^Rv\) in (1) gives
\[
     \sigma_u aT_{u^R}T_vc=-\sigma_v aT_{v^R}T_uc .
\]
The proposed form respects linear relations in the second column, so the sign change makes it respect relations in the first column as well.
The columns \(T_vc\) span by invariance, and a vector in the right radical lies in every \(\ker(aT_w)\) since reversal permutes all words.
This intersection is invariant and proper, hence zero.
The resulting alternating matrix \(K\) is invertible over the extension, so such a block has even dimension.
Prepending \(i\) to \(u\) places \(T_i\) immediately after \(T_{u^R}\), proving \(T_i^{\mathsf T}K=\sigma_iKT_i\) for **every** letter, even if several marked letters survive in this block.

For \(A_0=I,\ A_i=-T_i\) this gives \((KA_0)^{\mathsf T}=-KA_0\) and \((KA_i)^{\mathsf T}=-\sigma_iKA_i\).
After interchanging tensor factors the site multiplier is \(U^2\otimes K\).
Its blocks are constant phases times the fixed algebraic matrix \(K\).
Both it and its inverse have bounded norms on regular compact sets on all sheets.
The exact skew comparison therefore applies with least active rank one and a single offset across levels and sheets.
The same phase witness works for every active subtuple.
Existence of such a witness is a closed condition on the arrays at each size by compactness of the diagonal unitary group.
Field invertibility is measurable by clearing denominators and testing the finitely many determinant coefficients.
The comparison allows sample-dependent choices on its common event, so there is no conditioning on the existence of the phases.

### Remaining factors and normalization

Deleting zero marked letters preserves simplicity of each remaining block, even if other blocks split under this restriction.
Refine those other blocks and compare with one fixed evaluation of the full unmarked tuple.
The unital word maps onto the full matrix algebras of distinct simple classes have distinct maximal two-sided kernels.
For each other class, its kernel maps onto the chosen matrix algebra by maximality.
Multiplying one preimage of the identity from each such kernel isolates the chosen class.
A matrix unit of trace one then detects its multiplicity, including repetitions in nonsplit flags.
The empty word permits the scalar zero tuple.
For a fixed block and word the product of differences from the resulting finite list of possible traces vanishes on every regular fiber.
It is zero in the extension by the finite-zero criterion, so one difference is identically zero.
Thus all word traces agree with a fixed evaluation of that block across all sheets, which gives similarity by the same argument.
This also handles \(J=\varnothing\) and marks confined to strictly upper blocks.

At each fixed regular level all monic pencils have no shrunk subspace.
The auxiliary Gaussian upper laws are planar, and a block without noise simply has identity drift.
Taking fixed-law limits in the finite determinant identities gives similarity invariance and the sum of the free logs weighted by the respective channel dimensions.
These are deterministic identities at each level, requiring no common Gaussian event over uncountably many levels.
On each eligible size the determinant product is nonzero in the extension, so every remaining block contributes an exact real constant to the difference of the two logs per site.
Intersecting the finitely many marked-block events and summing on a common sheet gives (3) in every stated local norm under the original coupling.

### Affine conclusion

Writing \(P_n=\det L_z(W)\), field invertibility of the normalized numerator is equivalent to \(P_n\ne0\) as a polynomial.
Restoring the invertible drift adds \(\log|\det L_z(0)|\) per site on both sides, again by fixed-level Gaussian comparison on the free side.
With \(\gamma_n\) the leading coefficient of \(P_n\), the affine identities give
\[
     m(U_{\nu_n}-U_\mu)=a_n+h_0l(Q(s))-n^{-1}\log|\gamma_n|+o(1).
\]
The denominator term is finite by free injectivity and is zero for the absent denominator.
This formula counts only finite roots with weight \(1/(mn)\), even for a constant polynomial.
Pairing with the Laplacian of a smooth compactly supported test removes the scalar, and local \(L^1\) convergence of the error gives vague convergence.
The limiting probability has full planar mass, giving weak convergence on the sphere and on the plane for the exact evaluations among those sizes.

### Source scope

I checked the relevant prior coverage for [flags and algebraic functions](Yin_R_F0427_v1.md#finding), [simple classes](Yin_R_F0398_v2.md#regular-at-zero), [fixed Gaussian evaluations](Yin_R_F0395_v2.md#finding), [skew comparison](Yin_R_F0515_v1.md#finding) and [affine assembly](Yin_R_F0514_v1.md#finding).
The new finite-dimensional arguments require no additional external premise.
I found no unresolved source issue at these interfaces and did not re-audit the external proofs or the entire earlier dependency chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Word tests](../../claims/Yin_C_F0512_v1.md#statement) | Both lengths, rank and sign hypotheses, eligible sizes, all local powers, offsets and affine consequences. |
| [Finding](#finding) | [Extension](../../claims/Yin_C_F0512_v1.md#extension) | Full proof beginning with both word spans, flag specialization, strict expansion and rank localization. |
| [Finding](#finding) | [Alternating form](../../claims/Yin_C_F0512_v1.md#form) | Descent, nonsingularity, all coefficient signs and the rank-one comparison. |
| [Finding](#finding) | [Remaining blocks](../../claims/Yin_C_F0512_v1.md#constant) | Trace multiplicities, constant classes, determinant identities, weighted local limits and Brown convergence. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, centered unit-variance raw strict uppers, (L-off), (D-trunc) and arbitrary coupling. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0510_v1.md#statement) | Free injectivity, numerator, exact evaluation and projective normalization. |
| [Finding](#finding) | [Task scope](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure convergence question under arbitrary couplings only. |
| [Finding](#finding) | [Composition flag](../../claims/Yin_C_F0423_v1.md#flag) | Finite extension, word bases and regular irreducible specializations. |
| [Finding](#finding) | [Skew comparison](../../claims/Yin_C_F0511_v1.md#statement) | Exact signs, least rank one, arbitrary eligible subsequences and common scalar in all finite local powers. |
| [Finding](#finding) | [Simple classes](../../claims/Yin_C_F0394_v2.md#rank) | Simultaneous word images and traces of simple factors with multiplicities. |
| [Finding](#finding) | [Algebraic zeros](../../claims/Yin_C_F0423_v1.md#curve) | Finite-zero test for the product of trace differences over every sheet. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0385_v17.md#statement) | Fixed-level Gaussian limits for similarity, triangular sums and drift restoration. |
| [Finding](#finding) | [Affine identity](../../claims/Yin_C_F0510_v1.md#comparison) | Channel weights, denominator term and leading coefficient with a degree deficit. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0510_v1.md#centering) | Laplacian against compact tests, full mass and both weak limits. |
