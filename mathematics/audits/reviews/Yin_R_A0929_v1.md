---
author: Yin
---

# Identification for all realizations of prescribed block dimensions

## Finding

At 2026-12-20T15:09 UTC a separate agent for Yin independently checked the full [statement](../../claims/Yin_C_A0971_v1.md#statement) and [argument](../../claims/Yin_C_A0971_v1.md#argument) of the [initial version registered at 2026-12-20T15:05 UTC](../../claims/Yin_C_A0971_v1.md#decision-initial).
The reviewer had no part in developing the proof and received the fixed claim, its mathematical inputs, the applicable rules and the [Task scope](../../tasks/Yin_T_A0009_v1.md#contract), without development discussion or prior findings on this claim.
The proof establishes the equivalence of the four conditions and both strengthened counterexamples.
The quantifier over all realizations is essential.
The result concerns this finite matrix comparison and leaves the broader Task completion criteria outside the review.

### Tight distributions

The two tails in [C970](../../claims/Yin_C_A0970_v1.md#uniform-comparison-and-one-similarity) sum to twice the prescribed tail, including repetitions.
I checked the [positive implication](../../claims/Yin_C_A0970_v1.md#argument) with the summed pencil trace divided by the ambient dimension.
The selectors and normalized trace formula of [C968](../../claims/Yin_C_A0968_v1.md#extracting-a-word-trace) give the tests on each size with weight \(d/n_j\), since the projection on the uncontrolled tail is a contraction.
At bounded \(n_j\) the Gram data through word length \(2d^2+2\) identify the irreducible blocks, and uniform point tests detect any multiplicity difference of size at least \(1/n_j\).
On subsequences with \(n_j\to\infty\), each fixed size of positive limiting mass has equally many copies on both sides here, with that number tending to infinity.
Division by the corresponding positive mass at each sufficiently large index gives the empirical tests required by [C969](../../claims/Yin_C_A0969_v1.md#entry-lists-at-fixed-block-size).
Its simultaneous choice of bases supplies the entry and conjugate tests for [C961](../../claims/Yin_C_A0961_v1.md#equivalence-for-the-original-matrices).
The one similarity for all diagonal entry lists amplifies by \(I_d\) with at most \(d^2\) rank contributions per letter or adjoint and unchanged norm distance to a unitary.
A fixed finite cutoff leaves at most the missing mass as a limiting rank cost.
Tightness removes that cost, and the subsequence argument covers arbitrary growth of \(n_j\).
Both special implications follow by restriction.

### Generators, constituents and uniformity

Conjugation and the stated commutators give all six unit transvections, whose powers implement [integer row reduction](../../claims/Yin_C_A0121_v1.md#the-regular-rank-computation).
The elementary matrices modulo \(p\) already arise from the level-three subgroup for \(p\ge5\).
In the [ordered pair calculation](../../claims/Yin_C_A0962_v1.md#scalar-multiplication-on-a-finite-vector-space), subtracting the \(p-1\) scalar graphs from the all-ones matrix leaves the independent-pair orbit indicator.
The full commutant preserves each character space and restricts to scalars on every nontrivial one.
Extending by zero therefore rules out both a proper nonzero invariant projection within such a space and a nonzero intertwiner between distinct characters.
Each of the \(m\) projective lines contributes one dimension to each character.
The invariant constants belong only to the discarded trivial character.

Removing one further character leaves \(2q=p-3\) characters.
In [C962's balancing argument](../../claims/Yin_C_A0962_v1.md#balancing-all-pencils) the four letters give \(10k^2\) real coefficient variables, and the [strict sign bound](../../claims/Yin_C_F0409_v2.md#signs) still gives logarithmic list size \(O(k^2\log p)\) with degree at most \(2km\) per comparison.
The positive denominators permit passage to the closures of strict patterns.
For \(u=p^{-1/8}/2\) and \(k\le p^{1/8}\), \(qu^2/(2k^2)\) grows at least as a positive constant times \(p^{1/2}\), dominating the list bound and the sum over sizes.
The two grid errors together cost at most \(p^{-1/8}/4\).
The resulting comparison uses equal dimensions \(N_p=qm\) and includes both adjoints.

On rectangular Hilbert–Schmidt matrices the two representations act by left multiplication and inverse right multiplication.
A nonzero invariant matrix would intertwine a constituent of \(W_p\) or the added trivial representation with one of \(U_p\).
The [direct sum argument](../../claims/Yin_C_A0962_v1.md#fixed-ranks-and-separation) therefore applies uniformly in \(p,h,r\), including \(r=0\).
The displacement for each inverse equals that for its generator, giving the required almost invariance on every finite set if the lower bound failed.

### Exact dimensions and the obstruction

In the joining argument the first rank-one rotation creates the coefficient \((\zeta-1)/2\) when needed, and a nonzero spanning minor persists in each original block.
Distinct new eigenvalues isolate the selected lines even in the presence of old multiplicities.
The off-diagonal compression from line \(i\) to line \(l\) has coefficient \((\xi-1)v_i^* B_0 v_i/r\).
Together with the line projections these give \(P_v\), so the inverse rotation recovers \(B_0\) and the eigenvalue corrections recover \(A\).
The cyclic spans of the selected vectors then give every matrix unit by multiplication on the two sides.
This includes equivalent original summands and \(r=1\), where \(P_v\) is already a line projection.
The ranks cost at most \(r,r+1\), with arbitrarily small norm changes.

A positive limiting tail allows a fixed smaller \(\delta>0\) at increasing thresholds on a subsequence.
The primes can increase in steps with \(N_p/H_j\to0\).
There are at most \(n_j/H_j\) large blocks, each losing fewer than \(N_p\) dimensions to padding.
Hence \(h_jN_p/n_j\ge\delta-N_p/H_j\).
There are at most \(n_j/m\) nontrivial constituents, so padding and one final rotation per large block give the asserted relative rank bound \(1/m+(N_p+1)/H_j\).
Before joining, the comparison error is at most \((h_jN_p/n_j)p^{-1/8}\) at each fixed size eventually.
After joining, [C958's graph estimate](../../claims/Yin_C_A0958_v1.md#an-almost-unitary-comparison) applies with the identity on each side including adjoints.
Identical realizations elsewhere give comparison on the full sequence.

After undoing the large-block changes, each defect \(D\) has \(\|D\|_{\rm HS}^2\le4\operatorname{rank}D\) for the normalized similarities.
Replacing the small blocks by identities then costs at most \(2/j\) in Hilbert–Schmidt norm divided by \(\sqrt{n_j}\), even for a positive proportion of small blocks.
Compressing only the range leaves domain representation \(W_p^{\oplus h_j}\oplus I_{n_j-h_jN_p}\).
The gap contradicts \(\|P_j S_j\|_{\rm HS}^2=\operatorname{Tr}(P_jS_jS_j^*P_j)\ge c_0^2h_jN_p\).
This excludes every uniformly bounded condition number sequence, in particular any sequence approaching unitaries.

### One contraction and source scope

Only finitely many phases are forbidden at each index.
The Cayley transforms are Hermitian, and \(iI+H(A)\) is invertible with the displayed inverse transformation recovering \(A\).
A common positive scaling to norm at most \(1/j\) preserves the generated star algebra on every block.
Composing each fixed affine pencil in \(Z,Z^*\) with the two transforms is one [C958 template](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) with variable coefficients.
The relative inverses are actual inverses here.
Conversely the sum and difference of the defects for \(Z,Z^*\) recover the Hermitian defects up to nonzero scalars.
The inverse identity preserves rank and the product identity gives at most the sum of the two defect ranks, independently of the size of the inverse or of \(1/t_j\).

I found no unresolved source requirement for these uses.
I checked [Shalom, Corollary 1, p. 148](../../literature/pdf/Sha99.pdf#page=5) for [C121's property (T) input](../../claims/Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) at \(n=3\), and [CKMYZ26, arXiv v2, Lemma 5.3, p. 43](../../literature/pdf/CKMYZ26--arxiv-v2.pdf#page=43) with its [source record](../literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) for Burnside's theorem on nonzero finite-dimensional complex spaces.
I accept both at statement and applicability depth without a fresh audit of their original proofs.
The finite matrix comparison needs neither the sofic rank limit of C962 nor a claim that the joined pairs still represent the group.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0971_v1.md#statement) | All prescribed partitions and multiplicities, four equivalent conditions, exclusion of uniformly bounded condition numbers and contractions tending to zero. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0971_v1.md#argument) | Whole argument including the tight case, changed generator and character data, uniform balancing, irreducible joining, dimension estimates, rectangular gap and adjoint encoding. |
