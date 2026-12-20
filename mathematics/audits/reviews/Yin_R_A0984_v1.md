---
author: Yin
---

# Independent review of the minimal field of rank loci on one discrete group

## Finding

At 2026-12-20T20:41 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A1025_v1.md#statement) and [argument](../../claims/Yin_C_A1025_v1.md#argument) in the [revision registered at 2026-12-20T20:37 UTC](../../claims/Yin_C_A1025_v1.md#decision-initial).
I worked in a separate context and took no part in proof development.
I received the fixed claim, the applicable rules, the relevant Task contracts and the named mathematical inputs, without development dialogue, author defenses or prior findings on this claim.
I checked the uses of [C1024](../../claims/Yin_C_A1024_v1.md#argument) directly from its candidate proof registered at 2026-12-20T20:35 UTC, independently of its pending review.
After forming my findings I compared the earlier reviews of the other inputs at the uses below.

**Mathematical conclusion.**
The argument establishes (1)–(3), simultaneous specialization and the stated group and field properties without any hypothesis on rank denominators.
I found no unresolved mathematical step.
The exact expressions use relative inverses in the actual star-regular closure.
The result gives neither a division-closure identity nor an unconditional lattice bound.

### Individual automorphisms and the auxiliary group

For \(J\le G\), the copies of the left regular representation on the right cosets give a normal inclusion with trace evaluated on the identity coset.
Spectral calculus and polar decomposition preserve supports and relative inverses, and rank isometry preserves limits.
This uses just the opening observation of C373 v3, independently of its division-ring hypothesis.
It gives \(\Gamma(G)\subseteq\Gamma(J)\).

For the converse in (4), the maximum in C515 (10) applies to each pair of rows separately.
If \(P\) is their common kernel projection and \(Q\) the support of its edge expectation, faithfulness gives \(P\le Q\).
Enlarging the individual kernels inside \(Q\) by \(I-Q\) gives meet \(P+I-Q\) with invertible expectation by finite dimensionality, including when \(P=0\).
Thus the [join calculation of C7 v13](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) gives equality at \(Q\), while the dimension formula bounds every other defect by the common nullity.
An idempotent and its orthogonal range projection have the same image and trace.
In each finite group block the trace is ordinary rank divided by group order.
A single coefficient automorphism bijects the idempotents and transports both incident images, preserving each defect by the hypotheses on the two rows.
No adjoint is transported.

At an HNN cut the [two corners of C398](../../claims/Yin_C_A0398_v1.md#the-two-hnn-corners) use \(tC_2t^{-1}=C_1\).
Opposite stable letters in a centered alternating product have an intervening coefficient outside the subgroup that would cancel them.
This gives freeness over the diagonal base, also after matrix amplification.
The second ring is conjugated by \(\operatorname{diag}(1,t^{-1})\), fixed under coefficient change, so ordinary minors before conjugation determine its ranks.
The sum trace gives twice the original rank for the doubled input.
Word splitting and stacking add the same identity summands on both sides.
Hence both cuts preserve invariance under the chosen automorphism.
The finite support words and connecting tree paths suffice even for an infinite graph, since reduced paths remain reduced in the full graph.
Trivial vertex and edge groups give every automorphism for the free group, proving \(\Gamma(H)=\Gamma(G)\).

A nonidentity word in the free factor has infinitely many conjugates by powers of a generator whose cyclic subgroup excludes it.
For a word with a \(G\)-syllable the core starting and ending in \(G\) separates the two outer free syllables, which record distinct conjugates.
Thus \(H\) is ICC even for trivial \(G\).
Its presentation adds two generators and no relations.
The center of the finite subtree spanned by a finite subgroup orbit gives a fixed vertex because there are no inversions.
Finite subgroups are therefore conjugate into a factor, and the free factor contributes only the trivial finite subgroup.
This proves the assertion about orders also for infinite least common multiple.

### The factor input and exact scalars

For \(A=\mathbb QH\), the Fourier coefficient test gives a factor and the two bounded transforms in C1024 force each central element of \(E_{\mathbb Q}(H)\) to be scalar.
Conjugation on the group basis fixes the rational expressions and their rank limits, so \(F_0\) is real.
The [graph limit](../../claims/Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations) retains full input dimension and zero vertical intersection.
The [relative inverse estimate](../../claims/Yin_C_A0417_v1.md#operations-and-limits) then gives complete star-regular closures.
The ring \(E_{\mathbb Q}(H)\) has field center and meets the simplicity criterion of [BS24](../literature/BS24/Yin_U001.md#bs24-u001).
In particular [C1023](../../claims/Yin_C_A1023_v1.md#statement) applies to the multiplication map into the complete faithful regular target \(U_H\).
Uniqueness of the tensor rank compares multiplication with its twist by any automorphism fixing the center.
For conjugation-stable coefficients the generated closed image is adjoint-stable by minimality.
The [idempotent formula](../../claims/Yin_C_A0830_v1.md#inverses-in-the-rank-closure) uses only inverses of actual units there, so compression of an inner inverse supplies the relative inverse.
Conversely the completed regular closure already contains the generators and these unit inverses.
This identifies its center with the stated compositum.

For the reverse implication about automorphisms in C1024, an approximant within rank \(1/2\) of a scalar has distance greater than \(1/2\) from every other scalar.
The [finite graph equations](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) specify the output uniquely on each input, even with nonunique auxiliary witnesses.
Appending the output equation increases rank by exactly the rank of the output map on the kernel of the original system.
The singleton test is therefore on a rational pencil, which forces every rank-preserving coefficient automorphism for \(H\) to fix \(F_0\).

For (5), put \(\alpha=r(V-\lambda)<1/4\).
The left supports of \(Y,Y'\) lie in freely independent subgroup algebras and their meet has trace \(\max(2\alpha-1,0)=0\).
The image modules are the full modules of these supports, so equal outputs must both vanish.
Writing \(D=V-V'\), the projection \(p=I-D^\dagger D\) contains no scalar parameter \(\lambda\) in its expression and has trace at least \(1-2\alpha>1/2\).
The second free conjugation acts on the entire algebra containing \(p\).
The two complementary projections have zero meet, giving full rank of the positive sum in (5).
Zero or identity supports give the same conclusions directly by faithfulness.
The numerator equals \(\lambda\) times the denominator, whose inverse exists in the affiliated ring.
In a product of nonzero powers of the four conjugates of \(b\) with adjacent indices distinct, nonzero powers of \(a\) separate the \(b\)-blocks.
This embeds the enlarged group back into \(H\) fixing \(G\).
It preserves the scalar output even though the approximant can move.
Thus \(F_0=F(G)\) in the actual closure.

### Descent, restriction and free products

[C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) gives complex closedness, and [uniqueness of reduced bases](../../claims/Yin_C_A0497_v1.md#from-one-variable-to-simultaneous-fields-of-definition) of the vanishing spaces in each degree descends the equations to \(kF(G)\).
The same equations apply on \(G\) by equality of ranks.
For a simultaneous field \(L\), the zero sublevels of \(z-c\) force \(k\subseteq L\).
Using all coefficients as variables, invariance of all real sublevels gives equality of ranks under every automorphism over \(L\).
Equation (1) then forces \(F(G)\subseteq L\).
Here the fixed field argument in C7 v10 uses separability and translations in a transcendence basis over any subfield, independently of soficity.
It also gives the ICC comparison, subgroup monotonicity and the graph compositum from intersections of automorphism groups.
Every finite matrix is supported in a finitely generated subgroup, and the fields of these subgroups form a directed family whose compositum is its union.

For algebraically closed \(k\supseteq F(G)\), each rank sublevel at the value of the prescribed tuple contains its \(k\)-locus.
For each positive target in a finite list, choose one strictly lower threshold arbitrarily close to it and one equation of that lower sublevel nonzero at the tuple.
The product of these equations stays nonzero at a common \(k\)-point of the locus by [finite type specialization](../../claims/Yin_C_A0783_v1.md#traces-and-scalar-specializations).
Zero targets already agree.
This proves the simultaneous approximation on \(G\) itself, hence transfer of closed lattices and exact matching for discrete ones.

For conjugation-stable \(k\) put \(K=kF(G)\).
The actual ring \(R_k(H)\) contains \(K\) by (5) and scalar inversion, so adjoining \(K\) changes neither closure on \(H\).
C1024 with initial ring \(K[H]\) and extension field \(\mathbb C\) gives injectivity over \(K\).
Tensoring the subgroup inclusion over this field preserves injectivity.
The group elements in any finite support are \(K\)-linearly independent, so comparing coordinates after extending them to a basis gives (2).
For eigenvalues, the same subgroup inclusion preserves every kernel rank.
Distinct scalar kernels on affiliated columns form a direct sum by interpolation, so a fixed positive lower bound on nullity leaves only finitely many eigenvalues.
The sublevel over \(K\) containing an eigenvalue at its own rank is therefore finite, excluding a transcendental orbit.

For \(C_2*C_2\), (4) and ordinary finite ranks give \(F(G)=\mathbb Q\), so (2) suffices.
Otherwise the number of fixed-length alternating words grows without bound.
Extending six distinct equal-length prefixes at their ends preserves incomparability.
In \(w_i^{-1}w_j\) the first unequal syllables can merge only to a nonidentity syllable.
Even if this is the sole remaining syllable, the ends are opposite to their respective prescribed factors.
Consequently no prescribed nonidentity syllable is lost in a reduced product of the six conjugate factors.
Each disjoint pair among the last four gives an infinite cyclic subgroup by alternating its two factors, freely with the first two factors and the other pair.
The resulting embedding of \(H\) into \(G\) fixes scalars, which suffices for (3).

### Source coverage and limits

I found no outstanding source issue at these uses.
I used [R982](Yin_R_A0982_v1.md#finding) for the unchanged extension theorem and [R981](Yin_R_A0981_v1.md#polynomial-sublevels) for the filtered interpolation argument.
I compared [R458](Yin_R_A0458_v1.md#finding) for the graph cuts and normal forms, [R275](Yin_R_A0275_v1.md#actual-containment-and-noncommutative-induced-embeddings) for the subgroup inclusion, [R162](Yin_R_A0162_v1.md#whole-finding) for the free projection law and [R20 v10](Yin_R_A0020_v10.md#whole-finding) for fixed fields.
I accepted the recorded source statements at their checked hypotheses, including [BBL21, Theorem 3.5(vii)](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface), [Ued08, Proposition 2.1](../literature/Ued08/Yin_U001.md#ued08-u001), [CK14, (1.5)–(1.7)](../literature/CK14/Yin_U001.md#ck14-u001), [JZ19, §§3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [The26b, Tag 00FV](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
I did not re-audit the original external proofs.
This finding addresses the rank and coefficient questions within [A0009](../../tasks/Yin_T_A0009_v1.md#contract) and makes no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1025_v1.md#statement) | All fields, matrices, group classes, specialization, eigenvalues and group properties in and around (1)–(3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1025_v1.md#argument) | Whole proof including (4), (5), both subgroup constructions, minimality and restriction of the tensor injection. |
| [Finding](#finding) | [C1024 statement](../../claims/Yin_C_A1024_v1.md#statement) | Factor and ICC hypotheses, scalar fields, invariant ranks, polynomial sublevels, specialization and eigenvalues. |
| [Finding](#finding) | [C1024 argument](../../claims/Yin_C_A1024_v1.md#argument) | Direct check at the rational group ring and the enlarged coefficient ring, including the actual representation, singleton test and simultaneous approximation. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) | Idempotent maximum for an individual automorphism and iteration over finite edge groups. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace-preserving subgroup inclusions on affiliated rings and rank limits. |
| [Finding](#finding) | [C124](../../claims/Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Free left supports and free complementary projections at the two different steps of (5). |
| [Finding](#finding) | [C7 v10](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Fixed fields of complex automorphism groups for arbitrary subfields. |
