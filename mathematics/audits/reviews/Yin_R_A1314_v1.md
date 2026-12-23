---
author: Yin
---

# Independent review of the six-generator triangle and its tests

## Finding

At 2026-12-23T05:46 UTC I found a gap in [C1359 v1](../../claims/Yin_C_A1359_v1.md#statement).
I checked the entire statement and argument in an isolated agent context, with no role in development, no proposer discussion and no prior verdict on this proof.
The inputs were the version carrying the initial decision of 2026-12-23T05:43, its cited materials and the necessary interfaces of those materials.
I formed the objection directly from (4) and (5).

### The failed retractions

In [the triangle](../../claims/Yin_C_A1359_v1.md#a-triangle-of-three-groups), deleting \(S_{i+1}\) and retaining \(S_i\) sends the relator
\[
                 [a_i,g b_i g^{-1}]\qquad(g\in E_{i+1})
\]
to \([a_i,b_i]\).
These two letters generate the entire abstract \(S_i\) by (4).
That group is nonabelian since its embedded vertex group \(C'*\langle b\rangle\) has noncommuting elements \(z'\) and \(b\).
Thus even deletion onto a singleton fails to define a homomorphism.
Deletion onto the abstract pair \(S_i,S_{i+1}\) fails by the same test on \(S_{i+1}\) after deleting \(S_{i+2}\), since the second group embeds in the abstract pair by (6).

The inverse maps in (6) identify the group presented by the two factors and their own commutations with the indicated semidirect product.
They do not prove that this group maps injectively into the quotient with the third factor and the other commutations.
The claimed injections and intersection identities therefore remain unproved.
In particular the identification of the coset complex as simplicial and of its links with the specified coset graphs already uses the missing step.
Its subsequent curvature and fixed-point arguments cannot establish those prerequisites.
This gap leaves nontriviality and torsion-freeness of the proposed \(P_0\), the embeddings, the word problem bounds and the resulting tests and obstruction unestablished by this proof.
It does not refute the existence claims.

### Parts independent of the missing step

The chosen [C765 level](../../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) simultaneously gives the finite presentation, torsion-freeness, property (T), infinite central order and the compression in characteristic five.
Restriction of scalars multiplies both dimensions by the extension degree.
The first rank in [C663 (2)](../../claims/Yin_C_A0663_v1.md#statement) therefore gives the upper bound \(1/32\) and its single deficit term gives (3) on the same target.
For finite order \(l\ge2\) the product of the nonzero singular values on the cyclic subgroup is \(l\), so the lower bound is at least \((1-1/l)(1-\log 2/\log 5)>1/4\).
Infinite order gives rank one.
The finite group calculation and the [sofic determinant argument](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) use the same omitted-zero convention.
The property (T) image and finite generation arguments and the cyclic centralizer input justify the other starting targets.

The modified [lists](../../claims/Yin_C_A1359_v1.md#the-two-generator-group) have the required distinct residues even for the empty marking.
After killing \(L\) all loop labels still have infinite order and the only possible consecutive use at a nonloop with zero separating exponent would reverse it.
This proves freeness and uniqueness of the projected parse as in [C561](../../claims/Yin_C_A0561_v1.md#word-tests).
The fixed finitely presented groups require at most \(0'\) for the cyclic tests, and checking the lift costs only the indicated join with \(B_L\).
Amalgam normal form and the tree action give the vertex embeddings and finite subgroup assertion for \(S(L)\).
With \(z,z'\) killed, rows three and four kill \(a,b\), including for maps to \(\mathbb Z\).

The [tree argument](../../claims/Yin_C_A1359_v1.md#why-every-action-on-a-tree-has-a-fixed-vertex) applies to the images of the \(S_i\) without assuming the maps \(S_i\to P_L\) are injective.
If an element of \(S_i\) translates, the commuting conjugate subgroup preserves its axis and acts on it through \(\mathbb Z\).
This action must be trivial, contradicting the presence of the conjugate translation.
The bridge argument for elliptic elements and finite generation give each fixed subtree.
Projection gives \(F_i\cap gF_i\ne\varnothing\), excluding disjoint consecutive fixed subtrees by the first edge of their bridge.
The three subtrees thus intersect.
The six-letter finite presentation for the free marking, passage to two-letter quotients and triviality of maps to the starting groups also require no injectivity in the triangle.
For the target operations, projection to a quotient followed by restriction to the kernel, a fixed vertex for a tree action, and preservation of the finite table of relator prefixes give the claimed closure.
Finite subsets of marked limits and algebraic ultraproducts preserve the finitely many required inequalities as well.
The listed graph, finite extension and wreath product operations follow by the stated stabilizer, normal core and base subgroup arguments.

### Conditional checks after the gap

Assuming the injections and intersections asserted after (5), the chamber transitions model the presentation, with each defining loop in a vertex star.
The finite shapes give open stars in the path metric and the finite subdivision of a metric loop used to pass to edge loops.
In the abstract link the two distinct sites in a possible four-cycle separate by a site projection.
Thus the link length threshold would be \(6\pi/3=2\pi\), with no local finiteness hypothesis.
The resulting fixed point for a finite group would give a fixed vertex by type preservation.
The [site deletion in C531](../../claims/Yin_C_A0531_v1.md#group-constructions) and projection of the second amalgam factor to the link prove the clique assertion by induction.
The torsion-free projection group in \(W_1\) and torsion-free kernel in \(W_3\) give the proposed upper bound, and the largest clique in \(W_1\) realizes all \(|F|^r\) for finite \(F\le L\).
The same lower bound forces infinite least common multiple when \(\ell(L)=\infty\).

For the [word test](../../claims/Yin_C_A1359_v1.md#deciding-words), the abstract pair calculation reduces \(ABA\) to the ordered sites \(1,b\) and \(BAB\) to one site, including the coincident-site and identity cases.
These tests suffice since any link shortcut of length less than \(\pi\) uses at most two complete intermediate edges.
The end angles can be compared using algebraic sines and cosines.
The proposed positive-length certificates depend on injectivity for the changes of chamber label and the link tests.
With that hypothesis, local geodesicity would imply global minimization.
Small cone neighborhoods and compactness of the parameter interval give finitely many straight pieces, and unfolding between vertices or centers gives algebraic crossings, including the separate case of travel along an edge.
The two searches would then use no further oracle jump.

Under the claimed embeddings and torsion and word bounds, [C561](../../claims/Yin_C_A0561_v1.md#statement) supplies the required first embedding with two marked generators.
Right cosets preserve the regular trace and tensor products multiply ranks.
With the [rank group of C399 v4](../../claims/Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations), this gives the power divisibility from an integral linear combination for \(1/d(Q)\), or an infinite denominator by inclusion.
Finite subgroup averages force the lower divisibility by \(\ell(Q)\), so iteration amplifies a finite ratio greater than one.
The fixed tests use [C414](../../claims/Yin_C_A0414_v1.md#two-choices-of-word-problem) and [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) within their respective scopes.
For [C447](../../claims/Yin_C_A0447_v1.md#statement) at \(X=0'\), both inequalities in (1) would give exactly the required degree and the overgroup clause would contradict closure equality from [C131](../../claims/Yin_C_A0131_v1.md#statement).
For logarithms, inclusion preserves the original spectral measures and coefficient norms.
The fixed-group comparison uses C561 (2) for arbitrary substitutions and finitely many patterns at bounded norm, without requiring attainment of the infimum.

### Source scope

I checked the [BH99](../literature/BH99/readme.md#yin) original at I.5.6, I.7.13, I.7.16, I.7.19, II.1.4, II.2.8(1), II.5.4 and II.5.6.
The cone metric truncates angular distance at \(\pi\), and the complete geodesic, curvature, local geodesic and finite group conclusions apply under the geometric hypotheses just discussed.
I checked [Chi14, arXiv v4](../literature/Chi14/readme.md#yin), Theorem 2.2, Proposition 3.8 and the construction in Theorem 3.9, with the positive exponent convention in C413.
The recursive free product precedes the finite presentation and contains the resulting torsion-free group as a factor up to isomorphism.
The mutual embeddings thus give equality of rank groups independently of the triangle.
[C746](../../claims/Yin_C_A0746_v1.md#statement) is a separate denominator comparison, with no assertion of equality of arbitrary nondiscrete rank groups.
The exclusion of a construction of \(U\) inside \(\mathcal X\) by means of \(P_0\) still requires the missing properties above.

I accept the external theorems at the checked statements and the established project inputs at their cited scopes, including the source checks in [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source), [C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction), [C707](../../claims/Yin_C_A0707_v1.md#two-finitely-presented-sources-for-the-tests) and [L99](../../ledger/Yin_L_A0099_v1.md#the-orbits-of-the-two-cyclic-subgroups).
I found no separate missing source for the substantive invocations.
Cornulier and Kar serve only as background.
I did not re-audit the full proofs of the inputs or assess completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1359_v1.md#statement) | All target operations, the fixed presentation, quotient properties and consequences, with the gap above. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1359_v1.md#argument) | Whole argument and cited interfaces, with conditional scope after the failed retractions in (5). |
