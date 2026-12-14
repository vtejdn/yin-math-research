---
author: Yin
---

# Independent review of the rank distance to a Clifford projection in C522

## Finding

At 2026-12-14T00:17 UTC I independently reviewed for Yin the entire [C522 candidate of 2026-12-14T00:09 UTC](../../claims/Yin_C_A0522_v1.md#decision-initial).
The unfiltered Git blob was `90d1a9a5b110db25abbc2eeca15550d62a758d8a`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and review assignment without development dialogue, proposer defenses or prior findings on C522.
I formed my findings from the candidate, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting reviews of the dependencies.

The [argument](../../claims/Yin_C_A0522_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0522_v1.md#statement), including the sharper right side \(\tau(eQ)\) in (2), the minimum in (3) and the example with the specified normal subgroup \(H\).
The exclusion uses a split extension and a single permutation action satisfying (1) for every group element.
It leaves the approximation question for arbitrary overgroups and the determinant questions in A0006 open.

### The central summand and the intertwiner

Relabeling the binary group model in C504 gives one pair of lifts per vector in \(W\).
Reordering any word using the relations reduces it to one of these lifts, so permutations of the generators define the required action.
The norm of a finite real sum of \(e x_i\) is the Euclidean norm of its coefficients, by squaring in the corner.
Thus square summability suffices for norm convergence, and the zero traces of the summands give \(\tau(p)=\tau(e)/2=1/4\).
Compressing the anticommutator gives \(2p x_i p=2a_i p\), including at zero coefficients.

For \(F=\alpha_\gamma\beta_\gamma^{-1}\), the discrepancy on lifts of fixed vectors adds under multiplication because \(F\) fixes \(z\).
Its linear extension can have infinite coordinate support.
The span of the indicated orbits is still countable since the two actions generate a countable group and the field is finite.
The contragredient actions preserve the pairing defining \(H'\), and the coordinate functionals separate points of \(W\).
Consequently each nonzero label of \(V\) has a conjugation reversing its sign while preserving every label, forcing the corresponding coefficient of a central element to vanish.

Write \(L=L_\gamma\) and \(S=L\oplus L^\vee\).
The image of \(L^\vee-I\) on \(D\) lies in the pullback of the dual of the finite-dimensional image of \(L^{-1}-I\).
Hence \(K\) has index \(2^{\operatorname{rank}(S-I)}\).
For \(h d\in K\) the functional \(d\) is fixed and \(F(h)\) differs from \(h\) by precisely the sign implemented by \(d_\gamma\).
This makes \(e d_\gamma\) invariant for the twisted action of \(K\).
The term indexed by \(gK\) has label \((0,d_\gamma)+(S-I)[g]\), where \([g]\) denotes the image in \(V\).
Distinct cosets give distinct labels, so the finite average survives and left translation preserves it.
The intertwining identity gives \(T^*T\in\mathbb Ce\), and surjectivity of \(F\) also gives \(TT^*\in\mathbb Ce\).
Their traces agree and are strictly positive, giving a unitary in the corner after rescaling, with finite support independent of \(m\).

### The perturbations and the two limits

Conjugation by \(v_\gamma\) cancels the inner part of \(\alpha_\gamma\).
The product \(v_\gamma v_\delta v_{\gamma\delta}^*\) belongs to \(e\mathbb CH'\) and acts trivially there by conjugation because \(\beta\) is an action, hence is scalar in that corner.
The map on the coefficients multiplies each label by a central involutive unitary, multiplicatively in its \(W\) component.
It fixes the scalar factors and commutes with the action on the coefficients, so fixing the \(v_\gamma\) respects products and adjoints in the unique coset expansion.
Only the identity coset and zero \(V\) label contribute to the trace, and the map fixes that entire coefficient space.
The resulting isometry on the dense group algebra is onto there and intertwines left multiplication, giving a normal trace-preserving automorphism by unitary conjugation.

The support of \(b(w)-1\) is bounded by the join of the \(r_i\) indexed by the support of \(w\).
This costs at most \(\lvert\operatorname{supp}w\rvert/m\) in trace.
Each fixed \(u_\gamma\) involves finitely many such labels, and \(v_\gamma\) is fixed, giving convergence on \(e\gamma\) without any uniform estimate in \(\gamma\).
The unchanged complementary summand and the product bound give convergence on the group algebra.
C417 (8) costs at most a factor three at each relative inversion, even at singular inputs.
For a fixed regular approximant \(R\) to \(T\) the error in (5) is bounded by
\[
                 2d(T,R)+d(\Phi_m(R),R).
\]
Subgroup inclusion preserves ranks, so the first term is independent of \(m\), and the second tends to zero for that fixed \(R\).

For each fixed \(m\), the difference \(p-\Phi_m(p)=\sum_i a_i e x_i r_i\) squares to \(e\sum_i a_i^2 r_i\) since the lamps commute with \(H'\) and all cross terms cancel.
Its kernel projection in \(e\) is bounded by \(e\prod_{i\in J}(1-r_i)\) for every finite \(J\) of nonzero coefficients.
The trace \((1-1/m)^{|J|}/2\) tends to zero as these sets grow.
Thus the meet is zero, with no assertion of orthogonality.
Finite coefficient support would allow \(p\) itself as a group algebra approximant.
Since \(e\) is central, \(eQ\) is a projection in \(E_G\) and \(p\wedge Q=p\wedge eQ\).
The join of this meet and its image has trace \(2\tau(p\wedge Q)\) and lies under the join of \(eQ\) and its image.
The latter join gains at most the rank of the difference, which tends to zero by (5).
This proves (2).
The kernel of \(\pi-Q\) splits orthogonally into the common range and the common kernel, giving the distance formula by modularity.
Now \(2\tau(\pi\wedge Q)\le\tau(eQ)\le\tau(Q)\) gives (3), with equality at \(Q=0\) even for \(\pi=0\).

### The example and the cocycle obstruction

The five-letter images have ten internal pairs and two distinct images have twenty-one unequal cross pairs.
An outside generator contributes five cross pairs.
These parities preserve the relations, and the induced map on the quotient squares to the identity since six is even.
Invertibility on the quotient and on the central kernel gives invertibility on \(H\).
Every word in \(\Delta\) fixes all but finitely many generators, so composing with translation gives (1).
Translated edge swaps generate all finitary permutations by conjugation along finite paths.
Together with the six-site map and generators of \(B\) this generates \(\Gamma\), and the translates of \(x_1\) and their commutators generate \(H\).
The optional nonsofic group in C495 is infinite and embeds as \(B\) in \(G\), so any sofic approximation of \(G\) would restrict to the forbidden approximation.

Normality of \(H\) makes the set of pointwise \(H\)-fixed binary factors invariant under \(G\).
Projection onto these factors retains all coordinates required by C504 (10).
In the conjugation formula for \(c_0\), the two terms from \(g\) and \(g^{-1}\) cancel since \(H\) acts trivially there.
Killing \(z\) thus gives the equivariant linear map on \(W\).
Using one occupied and five fresh sites replaces one support point by five, reaching every size \(1\bmod 4\) and every set of that size by permutation.
The image weight is constant on this orbit.
Padding by at most three points and then removing them bounds every image weight by \(4b\), including the case \(b=0\).
The span of \(4b+1\) independent images would project onto every vector on the pivot coordinates, including the all-ones vector.
Hence the image is finite-dimensional, and its basis has finite total support because the target is a direct sum.
This contradicts (10) even for an infinite subset of labels with the same \(H\).

### Input and source coverage

I checked the four cited interfaces and used [R447](Yin_R_A0447_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations), [R395](Yin_R_A0395_v1.md#tensor-differences) and [R440](Yin_R_A0440_v1.md#finding) for unchanged support.
Square summability makes each nonzero coefficient value occur only finitely often, so infinite support gives the infinitely many distinct scalars required by C504.
The construction of the regular closure by finite expressions agrees with [JZ19, Proposition 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
I found no missing source input at this scope.
I did not repeat the full dependency proofs or audit their original external sources anew.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0522_v1.md#decision-initial) | Fixed proposal of 2026-12-14T00:09 UTC with its four declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0522_v1.md#statement) | All quantifiers, (1)–(3), subprojections, finite generation, obstruction to the specified cocycle and optional nonsoficity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0522_v1.md#argument) | Whole proof including the character extension, finite intertwiner, scalar factors, (4)–(5), both limits and the six-site example. |
| [Finding](#finding) | [C504](../../claims/Yin_C_A0504_v1.md#decision-reviewed-sparse-resampling) | Group model, strict threshold, projection distance and cocycle conditions (5) and (10). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Actual rank closure, relative inverses in (8) and modularity of the trace. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Trace-preserving inclusions and their effect on affiliated operations, supports and ranks. |
| [Finding](#finding) | [C495](../../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation) | Existence of a finitely generated nonsofic group for the optional choice of the translation group. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Proposition 3.4 on adjoining relative inverses in the regular closure. |
