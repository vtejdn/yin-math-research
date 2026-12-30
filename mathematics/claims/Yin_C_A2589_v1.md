---
author: Yin
---

# Isometric enlargement with no sofic images and the same Bernoulli test

I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) for Yin on 30 December 2026 UTC on [S42](../strategies/Yin_S_A0042.md#route).
Starting with a single group from C2588, the operation below keeps the original measured determinant test in both directions.
For arbitrary groups one can therefore impose the same restriction on sofic images on both sides of the lower-bound problem.

## Statement

Take a countable group \(H\) with a finite or countable generating list \(h_i\), possibly with repetitions and trivial letters.
Write \(|\cdot|_H\) for the corresponding word length with inverses.
There is an inclusion \(H\le W\) with the following simultaneous properties.

1. Every homomorphism from \(W\) to any sofic group is trivial.
   This also holds with target any metric ultraproduct of finite unitary or finite projective unitary subgroups in the distances of [C658](Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group).
   Every finite subgroup of \(W\) is conjugate into \(H\).
2. The marking of \(W\) extends the given list, and
   \[
                         |h|_W=|h|_H\qquad(h\in H).                   \tag{1}
   \]
   For a finite list of length \(n\), the extended list has size \(O(1+n)\).
   The construction is uniform on presentations on the given list, giving a finite presentation for a finite input presentation and a recursive one for a recursive input presentation.
   For finite lists it preserves the word problem degree and has a polynomial time word algorithm relative to the given one, uniformly in \(n\) and input word length.
3. For the Bernoulli determinant condition of [C2535](Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) we have
   \[
                           \mathsf B(W)\iff\mathsf B(H).
   \]
   The regular singular measure of every finite group-ring matrix over \(H\) is unchanged in \(W\).
   This uses left convolution and the group trace summed on matrix diagonals.
   In particular the omitted-zero logarithm \(\mathcal P\) is unchanged, also at minus infinity.
   The matrix order and sum of absolute integral coefficients are unchanged and any support radius in the marking is retained.

Consequently, in either the unrestricted or the torsion-free class, testing A0006 can be restricted to finitely generated groups with no nontrivial homomorphism to a sofic group.
This works for individual finiteness, each uniform bound in order and coefficient cost, and each uniform integral word template.
It also preserves any simultaneous list of witnesses on one countable group.
For a possibly uncountable fixed group, any failure of a lower bound at fixed complexity has countably many witnesses on a single countable subgroup and thus on a single such \(W\).
The assertions include the corresponding tests with injectivity required.
These reductions make no assertion that the sign on the integral group ring ascends from \(H\) to \(W\) under just that weaker hypothesis.

## Argument

### The attaching word

Fix a nonhalting index in [C2588](Yin_C_A2588_v1.md#statement) and let \(P\) be the resulting nontrivial torsion-free finitely presented group.
It satisfies \(\mathsf B\), has a polynomial time word algorithm and admits no nontrivial homomorphism to a sofic group.
Choose a finite marking and a nontrivial generator.
Use \(L=P*P\), with the two copies of that generator called \(p,q\).
Use the union of the two generating lists.
Let
\[
                            s=(p q)^8 .
\]
On each factor assign the value \(1\) to the chosen generator, \(-1\) to its inverse and zero to the other elements.
These are well defined since the generator has infinite order.
For \(b\in L\) write \(\psi(b)\) for the sum on its reduced syllables.
Then
\[
      \psi(s^m)=16m,\qquad
      |\psi(b b')-\psi(b)-\psi(b')|\le3.                              \tag{2}
\]
Indeed inverse syllables cancel and at most one pair has to be merged after cancellation.
This is the split quasimorphism calculation of [Rolli, Proposition 4 and Section 3.1](../literature/pdf/Rol13--arxiv-v2.pdf#page=7) with real trivial coefficients.

Let \(s^m\) be expressed as a product of powers \(s^{n_i}\) and \(l\) individual generator letters of \(L\) with inverses allowed.
After merging consecutive powers there are at most \(l+1\) such powers.
The sum of their exponents is unchanged, and at most \(2l\) multiplications are needed.
Since the individual letters have absolute value at most one under \(\psi\), (2) gives
\[
                         16|m-\textstyle\sum_i n_i|\le7l .          \tag{3}
\]

### Attaching the groups and checking word lengths

Begin with \(H_0=H*\langle r\rangle\) for \(r\) of infinite order.
The original word length on \(H\) is retained, since killing \(r\) is a retraction which does not increase word length.
To this central vertex attach a separate copy of \(L\) at each entry of the list
\[
                              r,\quad h_i r .
\]
Identify \(s\) with the corresponding entry \(x\).
These identifications of infinite cyclic groups are injective, since every \(x\) has exponent one under the homomorphism counting \(r\), and (2) detects the powers of \(s\).
Use the vertex generators for \(W\), the fundamental group of this tree.
We use the normal form and tree facts of [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop).

Consider one attachment to a group \(B\) already containing \(H_0\) with \(|x|_B\le2\).
A word in the vertex letters representing an element of \(B\) can be reduced from the inside in the amalgam \(B*_{x=s} L\).
Retain a budget equal to the original length of each subword.
A segment in \(B\) has a \(B\)-word of at most this budget initially and after concatenation.
When such a segment is in \(\langle x\rangle\), say \(x^{n_i}\), one can treat it as the single power \(s^{n_i}\) in an \(L\)-segment, keeping that \(B\)-word and its budget.
An \(L\)-segment thus consists of original \(L\)-letters and such inserted powers.
If its product is \(s^m\), replace it by the retained \(B\)-words for the powers, followed by \(x^{m-\sum_i n_i}\).
The resulting word represents \(x^m\) since all those retained words represent powers of \(x\).
Its length is bounded by the sum of their budgets and
\[
                        2|m-\textstyle\sum_i n_i|\le l
\]
by (3), paid by the \(l\) original \(L\)-letters in this segment.
No lower bound on \(|x^{n_i}|_B\) was required.

For precision one may use the path from the base vertex \(B\) back to \(B\), inserting the edge and its inverse around each letter from \(L\).
An adjacent inverse edge pair with an intervening label from the edge subgroup performs just one of these two replacements.
Concatenate labels at the same vertex after each pinch.
A reduced loop of positive edge length cannot represent an element of \(B\), since multiplying by the inverse of that element at the end would give a reduced nonempty loop for the identity.
Thus all crossings can be removed and the resulting \(B\)-word costs at most the initial length.
This proves isometry for a single attachment in the extended generators.
Apply the argument successively to finitely many attachments.
Every word uses only finitely many and their group embeds by the same normal form.
This proves (1).

### Images, presentations and word tests

Any map to a sofic group kills the two factors of every \(L\), hence every \(x\).
This kills \(r\) and all \(h_i\), so the map is trivial.
The same reasoning applies to the two metric ultraproduct targets by C2588.
A finite subgroup acting on the coset tree fixes a vertex, since its finite orbit spans a finite subtree and an edge at the center cannot be inverted.
The same argument in the free products, with torsion-free factors except possibly \(H\), proves the finite subgroup assertion.

The presentation uses just the given presentation, \(r\), copies of a fixed presentation of \(L\) and the displayed identifications.
For recursive presentations one can enumerate the attached copies over the given effective generating list.
For finite lists the number of new generators is as claimed.

For a polynomial time oracle algorithm use the whole tree with base \(H_0\).
On a base label measure the absolute exponent of \(r\), and on an \(L\)-label measure \(|\psi|/16\).
These are subadditive up to a constant by (2) and equal \(|m|\) on both sides of each transfer of a power.
Represent a word of length \(N\) by a based path as above.
The sum of these quantities is initially \(O(N)\) and stays \(O(N)\) since there are only \(O(N)\) concatenations and transfers, each changing the upper bound by at most a constant.
Every exponent transported is \(O(N)\), so the total length of all explicit replacement words is \(O((1+N)^2)\).
Test membership in the edge subgroups using the signed counts to get the only possible exponent, checking integrality on the \(L\) side and testing equality.
Free product normal forms in \(H_0\) and \(L\) use the given oracle and the fixed word algorithm.
The count \(\psi\) uses only equality with the distinguished generators and inverses in the two copies.
The work and oracle query lengths are polynomial even for unsuccessful tests, and scanning the path for consecutive pinches takes only polynomially many such tests.
This proves the assertion, with reverse reduction by inclusion.

### Determinants

If \(\mathsf B(H)\) holds then [C2536](Yin_C_A2536_v1.md#statement) gives \(\mathsf B(H_0)\), \(\mathsf B(L)\) and \(\mathsf B(W)\) by the free products and the cyclic edge groups.
The converse is subgroup inheritance in C2535.
The ordinary regular operators restrict to copies on the right cosets of \(H\).
In particular all Gram moments agree by the identity coefficient formula, giving the same singular measures and kernel dimensions.
Injectivity is preserved in both directions.
For one matrix we can start with the finitely generated support subgroup, or with the subgroup generated by the chosen marking for a word template.
For a sequence use the countable subgroup generated by the union of supports and any specified labels.
A sequence with values tending to minus infinity exists if the infimum is minus infinity, allowing a constant sequence in the attained case.
Together with the finite subgroup assertion and (1) these facts prove the reductions.

### Scope

I used the [two-generator comparison of C561](Yin_C_A0561_v1.md#statement), the [examples in C659](Yin_C_A0659_v1.md#statement) and the vertex construction and syllable estimates in C2588.
For the external comparisons I used the [public discovery check](Yin_C_A2516_v1.md#argument) and the search recorded in C2588.
Here we keep the marking on \(H\) inside a larger generating list.
Neither a two-generator marking nor a presentation independent of \(H\) is required.

## Current assessment

[Selected decision](#decision-reviewed-isometric)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:31 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Isometric enlargement, homomorphisms, finite subgroups, word algorithms, Bernoulli equivalence and exact transfer of A0006 tests. |
| argument | [Argument](#argument) | Cyclic identifications, budgets for both directions of the normal form reduction, polynomial bound on exponents and unchanged regular laws. |
| dependency | [C2588](Yin_C_A2588_v1.md#decision-reviewed-no-sofic-images) | Fixed torsion-free finitely presented group satisfying the Bernoulli bound with polynomial word problem and both types of homomorphisms trivial. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Path normal forms, the coset tree and vertex inclusions. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Bernoulli convention and subgroup inheritance. |
| dependency | [C2536](Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) | Bernoulli closure under free products and the tree with cyclic edges. |
| support | [C658](Yin_C_A0658_v1.md#decision-reviewed-finite-unitary) | Normalized metric conventions for the two ultraproduct targets. |
| support | [Rol13](../literature/pdf/Rol13--arxiv-v2.pdf#page=7) | Signed syllable count as a split quasimorphism, proved directly at the scope used. |

### Decision reviewed-isometric

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:35 |
| status | proved |
| reason | R2568 checks the two transfers of a word budget, preservation of the power tests and all determinant and image conclusions. Tuple evaluations use the retained letters in an enlarged marking, which may be countable when keeping a whole sequence on one group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Isometric enlargement, homomorphisms, finite subgroups, word algorithms, Bernoulli equivalence and exact transfer of A0006 tests. |
| argument | [Argument](#argument) | Cyclic identifications, budgets for both directions of the normal form reduction, polynomial bound on exponents and unchanged regular laws. |
| dependency | [C2588](Yin_C_A2588_v1.md#decision-reviewed-no-sofic-images) | Fixed torsion-free finitely presented group satisfying the Bernoulli bound with polynomial word problem and both types of homomorphisms trivial. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Path normal forms, the coset tree and vertex inclusions. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Bernoulli convention and subgroup inheritance. |
| dependency | [C2536](Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) | Bernoulli closure under free products and the tree with cyclic edges. |
| support | [C658](Yin_C_A0658_v1.md#decision-reviewed-finite-unitary) | Normalized metric conventions for the two ultraproduct targets. |
| support | [Rol13](../literature/pdf/Rol13--arxiv-v2.pdf#page=7) | Signed syllable count as a split quasimorphism, proved directly at the scope used. |
| review | [R2568](../audits/reviews/Yin_R_A2568_v1.md#finding) | Independent review of the entire statement and argument, all direct applications and the split quasimorphism attribution. |
