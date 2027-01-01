---
author: Yin
---

# Relative entropy of finite Bernoulli extensions over a fixed free action

## Finding

At 2027-01-01T01:08 UTC an isolated agent who had no part in developing the proof independently checked the entire statement and argument of Yin_C_A2863_v1.
The reviewer received the fixed mathematics, the definitions in Seward and the [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) for context, without earlier findings, development discussions or defenses.
The minimum formula (1), the supremum assertion and finite attainment all follow under the stated hypotheses.
This finding covers no determinant bound or Task completion.

**Definitions and finite coding.**
The relative and outer definitions in Seward, arXiv:1501.03367v4, [p. 8](../../literature/pdf/Sew19--arxiv-v4.pdf#page=8) and [p. 9](../../literature/pdf/Sew19--arxiv-v4.pdf#page=9), agree with the uses here.
The invariant field is trivial by ergodicity and the pulled-back base field is invariant.
On the product, disjoint translates of finite windows give vanishing correlations for the dense family with centered field component, ruling out invariant vectors orthogonal to the base.
All translates of the root symbol generate the field, so transmitting the root over the base suffices for relative generation.

In approximating a countable message, first fix a finite coarsening and a decoder window \(D\) with small prediction error.
Coarsening cannot increase conditional entropy.
Replacing that coarsening by a finite rule on \(K\) with error \(\delta\) adds at most \(|D|\delta\) to prediction error by invariance.
The finite alphabet is fixed when taking \(\delta\) small in the entropy estimate.
With the base available, the correction uses only the root and \(KD\) by the right translation convention.
After adjoining it to the message, decoding is an identity for every field on a common conull base, even for an input law singular with respect to Bernoulli measure.

**Class averages.**
Essential freeness on the standard base excludes atoms and makes each orbit transporter unique almost everywhere.
Ergodicity rules out equal positive unmatched remainders after the countable matching procedure.
The lifts of the resulting piecewise group maps preserve measure and respect composition.
Extending each partial return on \(B\) by matching complements gives invariance across all returns for any invariant vector of the lifted full group.
Only countably many return identities are needed to extend this vector consistently along orbits, so ergodicity of \(Z\) forces constancy.
Thus the minimum norm vector of each closed convex hull is its constant mean.
On normalized \(Z_B\), the sum of the squared norms of the \(u_i\) is \(m\|u\|_2^2\).
Independence cancels the centered cross terms and the averaged bias has norm at most \(1/m\), giving (2) and a deterministic choice.

**Information and recovery.**
The conditional second moment is \(\sum_j p_j\log^2 p_j\), bounded with zero terms interpreted by continuity.
For \(b<d<H(\lambda)\), the omission probability is at most the right side of (2) divided by \((d-b)^2\), unchanged when passing from anchors to members of equal mass.
The product weights sum to one irrespective of the true joint law, so the kept words fit measurably into the prescribed multinomial class for large \(m\).
The entropy cost of the omission flag and replacement tends to zero.
An anchor need not be a member.
If \(gx'\) and \(hx'\) have the same anchor, and the inverse branches send them there by \(r\) and \(s\), then \(rg=sh\) by freeness at \(x'\).
Hence \(gz\) and \(hz\) share the very same lifted anchor and assigned word.
To invert the permutation and injection one can select the necessary translates measurably from the base, since \(G\) is countable.

**Deterministic choice and endpoints.**
Fix the corrected encoder first.
For each \(m\), finite separating partitions can reduce collisions of distinct anchors below an independently chosen tolerance.
On good points the total variation error, uniformly in the lifted words, is bounded by
\[
 \binom{|F|}{2}/m+|F|\,\|\lambda_m-\lambda\|_{\rm TV},
\]
where \(\lambda_m\) denotes the prescribed frequencies.
Indeed positions within each common word are distinct and different cells use independent permutations.
Conditioning on the base and applying the encoder preserve the bound.
By concavity the mean of the conditional costs is at most the cost of the averaged law.
Finite alphabet continuity and the bad-set bound therefore give a single deterministic choice with the required integrated cost.

For outer cost strictly below \(H(\lambda)\), a transmitting countable observation can still be chosen below that threshold.
Its finite coarsenings satisfy (3), and their translates predict the target with arbitrarily cheap corrections.
If \(c<H(\lambda)\), choosing \(k\) with \(\log|\operatorname{alphabet}(T)|/k<H(\lambda)-c\) puts the first crossing of \(c\) strictly inside the excluded interval, since the base reveals each new piece for free.
Equality \(c=H(\lambda)\) already gives (1), including a singleton alphabet.
Unbounded finite uniform entropies yield the asserted supremum even if infinite, and a single sufficiently large alphabet attains a finite supremum.

The proof uses no external result beyond the stated definitions and elementary arguments checked above.
The contextual comparisons to Proposition 6.5 and C2859 were outside the source check.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2863_v1.md#statement) | All hypotheses, relative and outer entropy conventions, formula (1), supremum and finite attainment. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2863_v1.md#argument) | Whole proof including exact finite coding, lifted averaging, information estimates, deterministic permutations, outer entropy approximation and interpolation. |
