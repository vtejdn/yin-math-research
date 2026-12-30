---
author: Yin
---
# Isometric inclusion in a group with only trivial homomorphisms to sofic groups

## Finding

At 2026-12-30T18:33 UTC an isolated agent independent of proof development checked the full statement and argument of C2589 v1.
The agent received the fixed mathematics, the A0006 v2 contract and the specified inputs, without development discussions, author defenses or prior findings.
The argument establishes the stated inclusion and reductions.
The template variables retain their values inside an extended marking, and the common overgroup for a countable family of witnesses may itself require countably many generators.

### Isometry

Fix one known nonhalting machine, for example an unconditional loop.
The corresponding group in C2588 is infinite, torsion-free and finitely presented, with the required word algorithm, Bernoulli condition and restrictions on homomorphisms.
One can test its fixed generators to choose a nonidentity one.
In each copy the resulting function on syllables is alternating, including at the identity, because the chosen element has infinite order.
For \(m\ne0\) each of the \(16|m|\) syllables of \(s^m\) contributes the sign of \(m\).
Alternation makes cancellation contribute zero to the defect, and a final merger changes the sum by at most three.
With \(l\) original letters and at most \(l+1\) blocks of powers after combination, the accumulated defect is at most \(6l\).
The letters themselves contribute at most \(l\), giving (3), including \(l=0\) and the empty word.

The base exponent of \(r\) on every attaching element is one, so even repeated or trivial entries of the original list give injective edge maps.
Distinct copies use distinct edges even if their base images coincide.
In a single amalgamation, each surviving label accounts for a disjoint interval of the original path.
In an \(L\)-label the intervals already transferred from the base retain their base words.
The remaining \(l\) original letters pay for the correction because \(2|m-\sum_i n_i|\le 7l/8\).
The retained words multiply to \(x^{\sum_i n_i}\), regardless of their individual lengths, and replacing the whole interval spends each budget only once.
An unpinched positive-length reduced loop stays reduced on multiplying its last label by any base element, so it cannot represent a base element.
This proves the required lower bound on length, and the old generating list gives the reverse bound.
Successive attachments retain the words of length at most two for each \(x\).
Every finite substar embeds by reduced paths, and every word lies in one, giving the countable case.
Retraction killing \(r\) gives the initial isometry, also for the empty list.

### Images and effectivity

Every homomorphism to a target in part 1 kills both factors of every leaf by C2588, hence kills \(r\), then each \(h_i\).
The unitary assertions use finite subgroups at every coordinate with the normalized Hilbert–Schmidt distance or its scalar quotient.
For a finite subgroup one can first work in a finite substar.
The center of the subtree spanned by a finite orbit supplies a fixed vertex since edge inversions are excluded.
Applying the same argument to the free products leaves only conjugates of \(H\) as possible locations of a nontrivial finite subgroup.

For \(n\) original generators the new list has \(n+1+(n+1)d\) entries for fixed leaf list length \(d\).
The leaf presentations and attaching relators are uniform, including enumeration for an effective countable list.
An input of length \(N\) has at most \(2N\) edge traversals.
The initial sum of the absolute \(r\)-exponents at the base and the quantities \(|\psi|/16\) at the leaves is at most \(N\).
Each successful pinch deletes two, and merging adjacent labels increases the total of the absolute counts by at most \(3/16\) per merger.
Transfer preserves this total, so both a transferred exponent and an integral candidate for an unsuccessful test have size \(O(N)\).
The stored words thus have total length \(O((1+N)^2)\).
Testing the unique possible power by equality is necessary and sufficient on both sides.
Free product reduction joins syllable words without increasing their total length, using the given oracle or the fixed factor algorithm for equality tests.
There are only linearly many scans of a path of linear edge length, and generator indices can be handled in polynomial time in \(n+N+1\).
Inclusion gives the reverse word problem reduction.

### Determinants and quantifiers

C2535 supplies the infinite cyclic case by soficity.
C2536 applies first to the two free products over trivial groups and then to the countable star with infinite cyclic edges.
All vertices are countable and all edge groups amenable.
For the converse, restriction to \(H\) gives one independent Bernoulli base per right coset, equivalent to the original nonatomic base by C2535.
This equivalence concerns \(\mathsf B\) and gives no ascent from the integral group-ring sign alone.

For a matrix supported on \(H\), each right coset \(Hg\) gives a copy of the same left convolution by right translation.
The identity coset computes the summed diagonal trace, so there is no index factor even at uncountable index.
The Gram spectral measures agree by compact support and equality of all moments including the zeroth.
Taking square roots preserves equality, including the zero atom, and integrating on the positive half-line gives identical omitted-zero logarithms even at \(-\infty\).
The copies also preserve injectivity in both directions.
Embedding keeps distinct coefficients separate, and (1) keeps every support radius.

For one matrix take its finitely generated support subgroup.
For a template take the subgroup generated by its whole tuple, including unused variables.
Thus the infimum over generated \(r\)-marked groups equals the infimum over arbitrary \(r\)-tuples in finitely generated overgroups of the specified kind.
In the reverse direction each such tuple generates an admissible subgroup with the same value.
The proof does not require the tuple to generate the overgroup or establish that stronger restriction.
The argument works with injectivity imposed and with either torsion convention.
A family on one countable group embeds simultaneously by using that group as \(H\).
For a fixed group of arbitrary cardinality with infimum \(-\infty\) at fixed complexity, choose one value below \(-j\) for each positive integer \(j\), allowing repetitions.
The union of the supports and the specified finite tuples generates a countable subgroup, giving one countable \(W\) for the sequence.
These are reductions of A0006, leaving the lower bounds themselves open.

### Source scope

The attribution to Rolli is accurate.
I checked [Proposition 4 and its proof, pp. 7–8](../../literature/pdf/Rol13--arxiv-v2.pdf#page=7) and [Section 3.1, p. 11](../../literature/pdf/Rol13--arxiv-v2.pdf#page=11) in arXiv:1305.0095v2.
For the trivial real action the split sum there is exactly the syllable sum used here, and the local cancellation argument supplies the estimate.
I used the normal form and tree facts with the source locators recorded in C377 v4.
I checked the cited project results at their interfaces, without a new audit of their full proofs or underlying sources.
The [two-generator comparison](../../claims/Yin_C_A0561_v1.md#statement) and [examples](../../claims/Yin_C_A0659_v1.md#statement) are background.
No discovery search or priority claim enters the proof.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2589 v1 statement](../../claims/Yin_C_A2589_v1.md#statement) | All three properties, quantifiers and consequences. |
| [Finding](#finding) | [C2589 v1 argument](../../claims/Yin_C_A2589_v1.md#argument) | Whole proof, constants, effectivity, dependencies and reductions. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Compatibility of reductions only. |
| [Finding](#finding) | [C2588 v1](../../claims/Yin_C_A2588_v1.md#statement) | Fixed nonhalting group and the properties used for the leaves. |
| [Finding](#finding) | [C658 v1](../../claims/Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group) | Target groups and distances. |
| [Finding](#finding) | [C377 v4 normal form](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Vertex inclusions and reduced paths. |
| [Finding](#finding) | [C377 v4 tree](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Vertex stabilizers and absence of inversions. |
| [Finding](#finding) | [C2535 v1 definition](../../claims/Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) | Bernoulli base and determinant conventions. |
| [Finding](#finding) | [C2535 v1 conclusions](../../claims/Yin_C_A2535_v1.md#conclusions) | Sofic case and subgroup inheritance. |
| [Finding](#finding) | [C2536 v1](../../claims/Yin_C_A2536_v1.md#statement) | Closure under countable graphs with amenable edge groups. |
