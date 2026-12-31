---
author: Yin
---

# Independent review of the probability space comparison in C2693

## Finding

At 2026-12-31T07:09 UTC an isolated agent for Yin reviewed the entire statement and argument of C2693 v1 and found the comparison valid, including (1)–(4).
The reviewer had no part in developing the proof and received the fixed mathematics, the contract for scope and the applicable rules without development discussion, author defenses or earlier findings.
The checks below concern the direct uses of the listed inputs.

### Actions and costs

On a common invariant conull Borel model, equality of two orbit points is a measurable test.
The first occurrences in the enumeration of the free product give measurable class sizes and measurable reindexings after any move.
These reindexings preserve product law on each finite or countably infinite class and compose because the labels stay at the same points.
This construction requires no choice of a representative of every orbit.

Writing \(S_p\) for root motion and \(L\) for a lamp action at the root, \(S_p L S_p^{-1}\) changes the label at \(p^{-1}x\).
Conjugating again by \(S_q\) changes the index to \(p^{-1}q^{-1}x=(qp)^{-1}x\), as required for the left shift.
Freeness on one side separates its positions simultaneously by countability.
Distinct lamp coordinates commute, a nontrivial configuration with trivial shift moves a label almost surely conditional on the root, and a nontrivial shift already moves the root.
The shift agreement event depends exactly on the new roots, while the two identity lamps test the same product coordinate with its original law.
Thus each cost is preserved exactly, also on finite classes.

For the graph operation the relabellings act by type-preserving graph automorphisms as in C1812.
The integer differences telescope at a vertex, and the resulting powers commute across an edge in the auxiliary graph product.
Common codes within a type give the conjugation relation with the acting group.
Conditioning on the original coordinates leaves measure preserving shifts on the auxiliary copies.
Every syllable of a fixed reduced word moves its current original coordinate almost surely by invariance under the preceding steps.
The finite word therefore has all exponents nonzero for every sufficiently long separating code, with the threshold allowed to depend on the input.
The reduced sequence criterion in C1812 applies also to the cyclic vertex groups, since a nonneighbor still separates each repeated vertex.
A nontrivial acting component survives projection even for a nonfaithful permutation action.
Conditional on the original input, a nonidentity shift on even one auxiliary copy has null fixed set by independence of two distinct nonatomic coordinates.
Equality of the two new vertex coordinates forces equality of every auxiliary shift, and disagreement persists on the original factor.
This proves the exact costs and freeness needed at every finite iteration, with countably many marks allowed.

### Initial estimates

Passing to the two countable images leaves the difference table and the weighted sums unchanged.
Each common edge label fixes the quotient coordinates and gives the same Bernoulli shift on the extra factor from either side of the amalgam.
For each side the transported minimum events partition almost surely by uniqueness of the exponential minimum, so the piecewise transport is invertible and preserves measure.
On the intersection for an edge \(f\to g\), the common label preserves \(P_g\), giving the asserted intertwining on its transported source.
In C2688 the conditional exponential rates sum to \(\sum_x\max(p(x)/p_f,p(\pi_0(s_0)x)/p_g)\), including rate one at \(f_0\).
The reciprocal is at least \(\min(p_f,p_g)/h_s\).
Sources for one mark are disjoint after transport, giving the simultaneous upper bounds.

For C2690 the abelianization action has abelian stabilizers on the metabelian side.
The box and level set calculation gives at most \(n^d\) positions and total exit fraction at most \(d/n\).
The net edge counts determine the path product by commutation at loops, and the doubled spanning tree preserves the counts in the length bound.
Inversion converts the right moves to the required left translation estimates.
The resulting support uses tests through \(4R_0\le 8(d+1)n^{d+1}\) with cost at most \(2(d/n+1/(2n+1))\).
Taking the integer part in C2690 loses at most a factor two above its threshold, within \(C_d\) in (3).
Below the threshold cost one suffices.
Padding shorter lists with identities preserves the tests, and an empty generating list gives the trivial group.
The unrestricted position groups need no amenability for the action construction.
C2691 serves only to compare the stronger subgroup and unitary requirements.

### Rank, queries and integrals

In the column convention the trace of a permutation kernel is the measure of its fixed set.
Essential freeness on each side gives the regular trace, and agreement on the common source projection bounds rank by its complement.
For the enlarged action, the coordinates \(y_{g^{-1}x}\) are conditionally independent uniform variables on each side because its positions are distinct.
Replacing \(x\) by \(sx\) replaces \(g\) by \(s^{-1}g\) in this list, giving precisely the covariance in C2535.
Off-identity terms still have zero trace.
Thus the trace Hilbert space identifications on the group spans and on the finite crossed product sums intertwine left multiplication and give normal faithful embeddings.

Invariance gives the same disagreement probability for paired inverses and the telescoping bound \(c(w)\) for either direction of a word.
For either choice of side, its entire transcript is independent of the root by the constant conditional Bernoulli law.
The event of querying \(w\) at step \(k\) therefore factors in probability against disagreement of its inverse images of the root.
If none disagree along that transcript, determinism gives the same answers, stopping time and output by induction.
Summing over \(k,w\) by nonnegativity proves both bounds in (3), including repeated queries, different word relations and infinite expectations.

The rank argument needs only the common finite trace.
For relative inverses the difference splits as
\[
 A^\dagger-B^\dagger
 =A^\dagger(B-A)B^\dagger
  + A^\dagger(I-BB^\dagger)
  -(I-A^\dagger A)B^\dagger .
\]
The last two terms factor through \(A^*-B^*\) up to sign, using \(A^\dagger=A^\dagger(A^\dagger)^*A^*\) and \(B^\dagger=B^*(B^\dagger)^*B^\dagger\).
This verifies the factor three per inverse, with block and product costs added over expanded occurrences.
The bounded spectral band intersection in C1812 gives the singular and selfadjoint comparisons with the summed trace, including the zero threshold.
For the unitary walk C2688 bounds variation by \(1+\pi^2+\pi^3/2<30\), uniformly in time, and divides by the matrix size for probability observations.
Bounded expanded syntax therefore gives a summable multiple of \(2^{-j/(d+1)}j^{1/(2(d+1))}\).

Equal input masses give the clipped integral error \(C(T+\log K)\) including zero.
Removing zero adds at most \(CT\) by the kernel mass comparison.
If a charge is infinite one can first cap each scalar rank charge at one, and for \(T=0,\ K=1\) both integrals vanish.
This proves (4) at the endpoints as well.
The estimate supplies no full logarithmic lower bound at fixed positive cost and does not resolve A0006 v2.

The cited local inputs cover the conventions and arguments used here.
I found no missing substantive source in those uses.
The review did not independently audit external editions, the full proofs of unrelated dependency conclusions or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2693 statement](../../claims/Yin_C_A2693_v1.md#statement) | All hypotheses, operations, quantifiers, bounds and applications. |
| [Finding](#finding) | [C2693 argument](../../claims/Yin_C_A2693_v1.md#argument) | Whole proof including measurability, freeness, transport, embeddings and estimates. |
| [Finding](#finding) | [C2688 statement](../../claims/Yin_C_A2688_v1.md#statement) | Finite lists, expression charges and unitary observations. |
| [Finding](#finding) | [C2688 argument](../../claims/Yin_C_A2688_v1.md#argument) | Amalgam action, minimum probabilities, rank and variation estimates. |
| [Finding](#finding) | [C2690 statement](../../claims/Yin_C_A2690_v1.md#statement) | One metabelian side and the uniform constant in (3). |
| [Finding](#finding) | [C2690 argument](../../claims/Yin_C_A2690_v1.md#argument) | Weighted lists, length and translation estimates through (3). |
| [Finding](#finding) | [C1812 graph argument](../../claims/Yin_C_A1812_v1.md#putting-the-couplings-on-the-graph) | Reduced vertex words and trace Hilbert spaces. |
| [Finding](#finding) | [C1812 rank argument](../../claims/Yin_C_A1812_v1.md#passing-to-expressions-and-to-integral-ranks) | Affiliated expressions and spectral counts. |
| [Finding](#finding) | [C2535 definitions](../../claims/Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) | Column kernels, diagonal trace and left Bernoulli convention. |
| [Finding](#finding) | [C2535 action rings](../../claims/Yin_C_A2535_v1.md#action-rings-and-moments) | Density of finite sums and identification for free actions. |
| [Finding](#finding) | [C2691 statement](../../claims/Yin_C_A2691_v1.md#statement) | Comparison only with the subgroup and unitary formulation. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and limits of the application. |
