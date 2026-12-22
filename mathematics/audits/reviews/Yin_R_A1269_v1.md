---
author: Yin
---

# Integral ranks and determinant class for permutation actions and simultaneous edge tests

## Finding

At 2026-12-22T21:42 UTC I completed an initial independent review for Yin of the [statement](../../claims/Yin_C_A1316_v1.md#statement) and [argument](../../claims/Yin_C_A1316_v1.md#argument) in the version registered at 2026-12-22T21:38 UTC.
I was the reviewing agent in a separate context and took no part in developing the proof.
I received the fixed claim, the applicable rules and the scope of the assignment, with access to the named mathematical inputs and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I formed my findings from the mathematics before checking the earlier reviews of the dependencies.
I received no prior verdict on C1316, development discussion or author defense.

**The argument proves the statement in full.**
The rank hypothesis in (1) is on the ambient group over \(k\).
The graph arguments in (3) and in the extension of C1315 use complex integral ranks, even when only rational determinant class is sought.
I found no unresolved dependency at these uses.

### Quotient stages and logarithms

Intersecting an extension with a subgroup leaves an earlier kernel and a subgroup of the last quotient, which is again finite or locally indicable.
For extension closure, the preimages of a directed family cover the extension, and the preimage of a preceding normal kernel leaves exactly the prescribed last quotient.
The induction on the quotient stage works for any kernel already in \(\mathcal E\).
A common ordinal bound for a set of stages permits the directed union and thus the asserted closure, including finite products by extension.
The torsion subgroup of a finitely generated abelian group is finite and the quotient is free abelian.
Consequently the finite and abelian steps of C646 are available, and both kinds of steps defining \(\mathcal E\) occur in \(\mathcal R\) of C399 v3.
This reasoning needs no closure of \(\mathcal E\) under arbitrary quotients.

Over a subgroup the operator repeats on each right coset, and the identity coset gives the full singular measure with the original summed trace.
This also justifies testing a finite matrix at one stage of a directed union.
In the upward induction for (1) every intermediate group is a subgroup of \(J\), so integrality over \(k\) holds there independently of how the preceding quotient was built.
For the [division criterion of C1293](../../claims/Yin_C_A1293_v1.md#the-two-row-matrices), [C1191 (7)](../../claims/Yin_C_A1191_v1.md#testing-scalar-expressions) expresses the rank of a scalar division expression as a difference of two ranks of matrices over the same group ring by conjugation stability.
Thus a nonzero such expression has rank one and is an [affiliated unit](../literature/JZ19/Yin_U001.md#regular-closure-definitions), whose inverse belongs to the division closure.
Conversely elimination over the division ring gives integral ranks.
This verifies the division hypothesis of C513, and determinant class on the preceding kernel includes its injective square tests.
Every finitely generated subgroup with finite abelianization projects trivially to the locally indicable quotient, as required for both reductions there.

For a finite step with subgroup \(B\) of index \(m\), left convolution written on the right \(kB\)-module in a basis of left coset representatives has entries over \(kB\).
For a spectral projection of the input absolute value, the vector at each representative gives the same diagonal coefficient as the identity vector by right translation.
Summing over representatives and input coordinates therefore gives \(m\) times the original spectral measure, including its mass at zero.
Removing zero commutes with this scaling, also for singular rectangular matrices.
This verifies the field and side conventions for the transfer in Luc22.
The scaling alone would only put the original ranks in \(m^{-1}\mathbb Z\) given integral subgroup ranks.

### Stabilizers and intersections

In (4) the inverse map on free generators is independent of the choice of \(p\) representing \(pH_i\) precisely by the commutations with \(H_i\).
It respects the permutation action and the two maps fix the respective generators on composition.
For an action through one image \(P/N\), each \(H_i\) contains \(N\).
An averaging projection for a cyclic subgroup of order \(a>1\) would have rank \(1/a\), so \(P\) is torsion-free.
C399 v3 (4) applies inside \(P\), where complex ranks are already integral, starting from the identical inclusion \(N\le N\).
It gives agreement at both incidences of every loop.

For \(P\) and its stabilizers the complex division closure is a division ring, hence already regular and discrete for the scalar rank metric.
In particular its relative inverses are ordinary inverses for nonzero elements, and it equals the regular closure and its rank closure.
The generic maximizers of C399 v3 therefore agree almost everywhere as required in C417.
All edge denominators are one, so C417 (5) gives the nullity group \(\mathbb Z\) for (4) by the single vertex.
Rank plus nullity is the number of input coordinates.
This supplies the complex rank assertion before any application of (1) to (4).

The kernel over \(P/N\) is \(\mathbb F(X)\times N\) because \(N\) acts trivially.
Subgroups of the free group act freely without inversions on its Cayley tree and are free by the criterion in C377 v4.
Each nontrivial finitely generated one maps onto \(\mathbb Z\).
C513 thus passes determinant class from \(N\) to this kernel, using integral ranks on \(N\) over \(k\).
Now (1) applies to (4), and the reverse implication uses the vertex subgroup.

For finitely many orbits and finite test lists the common kernel of the maps is normal and contained in every representative stabilizer, so it fixes every site.
The image is a subgroup of a finite product in \(\mathcal E\), including the trivial image for empty lists.
For general lists the finite sublists give decreasing subgroups of the fixed vertex group with the same two inclusions.
Each reduced path has only finitely many exclusions at reversals, all preserved on a common tail by decrease to the intersection.
The maps from the intersection graph preserve vertices and thus separate finite subsets eventually.
C1313 gives convergence of ranks, hence eventual equality for each fixed complex matrix by the common lattice \(\mathbb Z\).
For a matrix over \(k\), one such image with finite logarithm suffices by C1313 (1).
The subgroup union over finite sets of orbits includes every finite support.

### Finite-index domains and the enlarged graph

The two representatives \(p s_{p^{-1}i}\) and \(s_i\) lie in the same left coset.
Inserting \(s_{p^{-1}i}s_{p^{-1}i}^{-1}\) in the product gives the displayed cocycle with the inverse permutation on the second tuple.
On the stabilizer of \(L\) in the wreath product, the \(L\)-coordinate is a homomorphism, so requiring membership in \(D\) defines a subgroup even for nonnormal \(D\).
Its inverse image first forces \(p\in L\) and then \(f(p)\in D\).
The target is a finite extension of a finite power of \(Q\).
Neither normality of \(L\) nor a rank assertion on this target is needed.

In the first enlargement of C1315, each finite set of exceptional coordinates uses one copy of \(P\) and finitely many pair targets with repetitions.
The prescribed values on the remaining coordinates are multiplicative, giving precisely the required mixed products with \(Y\).
In the second enlargement the possible \(U\) form a subset of the power set of \(L\), invariant under automorphisms by precomposition.
The stabilizer \(Y\times U\) is obtained by composing with projection to \(L\).
The loop presentation for \(Y\times M\) therefore falls under (3), since every letter commutes with \(Y\).
Only the first enlargement requires products with the pair targets.

The letter shift forces a finite orbit into \(L\) by disjoint translates of reduced letter sequences.
The coordinate shift then forces the whole orbit into \(i(P)\).
Conjugation by \(t_{U,0}\) takes an element of \(L\setminus U\) outside \(L\) by reduced form, regardless of the index of \(U\).
A swap of unequal coordinates takes the tuple outside \(i(P)\), and a finite orbit also requires a finite \(\Gamma\)-orbit.
Conversely all generators fix \(i(E)\) using the pointwise hypothesis in C1315.
For the lift \(a\) of the transporter the opposite image is \(a^{-1}i(E)\) with the conjugated action.
The two intersections in C1315 (3) ensure that neither direction of a reversal acquires a pinch, giving the original graph injection, including loops and arbitrary graphs since each path uses finitely many edges.

The full vertex groups \(M\) with these actions satisfy the second comparison of C1296 with fixed factor \(Y\).
It applies over \(\mathbb C\) to ranks and, when needed, over \(k\) to division and determinant class by restriction of the rank assertion.
In the mixed product induction each new graph factor is replaced by one earlier ambient group and finitely many earlier pair targets with all other factors fixed.
This decreases the number of new graph factors, including for repeated entries.
The remaining operations of C1296 apply separately at the same two fields, and a finite list at a limit already lies at a common earlier stage.
Tests used only in (2) add no product hypothesis, including when the identity of \(P\in\mathcal E\) tests an arbitrary subgroup.

### Review limits

I reused the unchanged results at the scopes below, including [R341 v3](Yin_R_A0341_v3.md#whole-finding), [R359](Yin_R_A0359_v1.md#rank-filtrations), [R456](Yin_R_A0456_v1.md#finding), [R1266](Yin_R_A1266_v1.md#finding), [R1268](Yin_R_A1268_v1.md#finding) and [R1247](Yin_R_A1247_v1.md#finding).
I checked the changed applications directly and used the [DW13 v3 source account](../../claims/Yin_C_A0377_v4.md#source-and-limitation-boundary) for normal forms and free tree actions.
I did not repeat the underlying analytic proofs or re-audit the original external proofs.
This review makes no uniform lower-bound or Task completion determination.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1316_v1.md#statement) | All quotient, field, action and graph hypotheses, (1)–(3), finite-index domains and iteration. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1316_v1.md#argument) | Whole proof, including both inductions, (4), arbitrary intersections, the cocycle, simultaneous tests and both incidence maps. |
| [Finding](#finding) | [C646](../../claims/Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) | Hierarchy with finite and abelian quotients. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup regular representations, traces and spectral measures. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Both reductions for locally indicable quotients at the indicated fields. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Finite-index restriction with summed trace and kernel omitted. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#conclusions) | Class \(\mathcal R\) and relative agreement (4) in the given ambient group. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Agreement in rank closures and (5) for loops with edge denominators one. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | DW13 v3, Corollary 3.20 on free tree actions, without any finite rank requirement. |
| [Finding](#finding) | [C1313](../../claims/Yin_C_A1313_v1.md#passage-to-an-intersection) | Eventual equality of ranks and the individual logarithm comparison for decreasing edge groups. |
| [Finding](#finding) | [C1315](../../claims/Yin_C_A1315_v1.md#argument) | First enlargement, altered letter family, finite orbits, transport, graph injection and induction with repetitions. |
| [Finding](#finding) | [C1296](../../claims/Yin_C_A1296_v1.md#keeping-a-direct-factor-fixed) | Fixed-factor graph comparison and remaining mixed product operations over the two fields. |
