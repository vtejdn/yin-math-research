---
author: Yin
---
# Single-column quotient tests and their determinant consequence

## Finding

At 2026-12-31T05:42 UTC I found the full statement and argument of C2680 v1 valid, including the conditional implication for A0006 v2.
I reviewed the fixed mathematical text as an isolated agent for Yin with no role in its development.
I used the specified mathematical inputs below without prior findings, development discussion or author responses.

For any \(s_0\in S\) the normalized support is in \(B\).
In \(B x\Lambda\) two representatives \(b,b'\) of the same element up to the right \(\Lambda\)-factor satisfy \(b^{-1}b'\in K_x\subseteq N_x\).
Normality of \(N_x\) identifies the fiber of \(bN_x\) with the set \(N_x b x\Lambda\), counting each element once.
The complement of the double coset is stable under both actions, so the map intertwines the left action of \(B\) and converts right multiplication by \(h\) into multiplication by \(\varepsilon(h)=0\).
The quotient is torsion-free by root closure of every kernel in the intersection.
This proves the alternative for each \(x\), without assuming either injectivity or normality of \(\Lambda\).

Summation on left cosets gives cancellation at each output because right multiplication by each element of \(\Lambda\) preserves the coset.
Discarding zero sums at inputs contributes zero for each color separately.
In any admissible splitting, each input retains all its edges in one component.
The tree words give \(d_v=t_s d_u\) on tree edges in either orientation, and \(d_v^{-1}t_s d_u\) is the word of the corresponding based loop for each remaining edge.
These relations telescope on arbitrary paths, so the component product in (3) vanishes by the separate output sums.
With no surviving inputs the component test is vacuous.
The root and normal closure procedure of C45 applies to any such finite list of words.
Its increasing union is root closed, and every stage lies in every eligible kernel, giving precisely the required quotient.
For each factor, equality within the blocks of one zero-sum partition suffices even if blocks coalesce.
Conversely the actual equality classes supply a partition whenever the factor vanishes.
The finite conjunction over splittings and components of these finite disjunctions is therefore semidecidable from the given graph and weights.

For every \(y\in P\), the choice \(x\in F\setminus\{y\}\) puts \(y\) on a translate by \(x^{-1}y\ne e\).
The two-edge walk for parallel colors there identifies their labels at \(y\), so projection separates the collected support.
It factors through each \(B/N_v\) on \(B\), and through each \(P_C\) on colors because a projected loop fixes a point under the free left action.
Thus both left factors survive, forcing the second alternatives in the absence of rational scalar zero divisors on torsion-free groups.
In a component with projected root \(r\), an input over \(x\) projects under its path word to \(xr^{-1}\).
Vanishing gives zero total weight separately at each site in each component and hence \(\varepsilon(V_x)=0\) on summing.
For \(V_x=a-1\) the two distinct cosets have weights \(-1,1\).
They must occur together, and cancellation in the group basis of \(P_C\) itself forces equality of the path products in every splitting.
Likewise the fiber in (2) at \(w_x\) with \(b=e\) contains no terms over another site, forcing (4).

From (4), \(n=w_x a\lambda^{-1}w_x^{-1}\) commutes with \(w_x\lambda w_x^{-1}\) under the centralizing hypothesis.
The orbit of the identity coset under \(\lambda\) has length \(j\le d\), so \(w_x\lambda^j w_x^{-1}\in K_{w_x}\), giving (5) without normality of the finite-index subgroup.
The coordinatewise extension of a homomorphism on \(H\) respects the shift and has torsion-free target by projection onto \(P\).
Killing \(\Lambda\) kills \(N_{w_x}\) on \(B\), so retaining \(a\) contradicts (4) and witnesses two nonzero factors already in the first test.
This last implication uses no index bound.

In C2006 the distinguished row survives the lifts, and the other rows occupy distinct left \(\Gamma\)-cosets.
The two terms are separated by \(a\notin\Lambda\), with \(a\) centralizing \(\Lambda\).
The sum on \(w_x\Lambda\) is \(-1\), whereas every \(z h\) with \(h=(2-\zeta_1-\zeta_2)^m\), \(m\ge1\), has sum zero there.
Here the factor \(h\) is on the right as in (1).
Thus C2006 (4) supplies the finite index with injective \(Y\) in its setting.
Its closed-path argument uses the surviving column and exact divisibility and does not require the inverse norm estimate once divisibility is given.
The extra separation conclusions still require the independent-coordinate hypotheses.

For nonzero scalar factors \(U,V\) with \(UV=0\), the kernel of \(\lambda(U)\) contains the nonzero range of \(\lambda(V)\) and is proper, as evaluation on \(\delta_e\) detects each nonzero polynomial.
Faithfulness gives nullity in \((0,1)\), violating complex strong Atiyah on a torsion-free group.
The conditional matrix assertion of C1114 then supplies a finitely generated torsion-free group with divergent negative logarithmic integral for the summed trace, since the tail \(a t^{-1+\eta}\) has divergent integral and the positive logarithm is bounded.
This single integral matrix also defeats every proposed finite complexity bound and yields a failing fixed template by lifting its finite support to words in a finite marking.
The group can change in this step.
The review establishes no instance of such a zero product and no Task completion.

The cited project inputs cover the uses checked here.
I found no missing external source for the new reasoning.
I used the indicated project results at their stated scopes without reauditing their upstream constructions.
C2583 serves only to compare the support restrictions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2680 statement](../../claims/Yin_C_A2680_v1.md#statement) | All quantifiers, both alternatives, semidecision, independent coordinates, arithmetic application and determinant consequence. |
| [Finding](#finding) | [C2680 argument](../../claims/Yin_C_A2680_v1.md#argument) | Whole proof, including both quotient maps, component relations, site separation, index and homomorphism implications. |
| [Finding](#finding) | [C45 quotient](../../claims/Yin_C_A0045_v1.md#the-universal-torsion-free-quotient-for-one-pairing-alternative) | Universality and enumeration of equalities from finitely many relators. |
| [Finding](#finding) | [C2575 section](../../claims/Yin_C_A2575_v1.md#the-full-section) | Product, shift, labels and parallel edges on right translates. |
| [Finding](#finding) | [C2006 statement](../../claims/Yin_C_A2006_v1.md#statement) | Scalar divisibility, commuting subgroup, finite index in (4) and scope of the uniformity comparison. |
| [Finding](#finding) | [C2006 inputs](../../claims/Yin_C_A2006_v1.md#the-finite-input-columns) | Distinguished difference in a separate input coset for each column. |
| [Finding](#finding) | [C2006 paths](../../claims/Yin_C_A2006_v1.md#closed-paths-in-the-actual-translation-graph) | Applicability of the index argument to exact divisibility with injective left factor. |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free integral matrix and its summed spectral tail. |
| [Finding](#finding) | [C2583 statement](../../claims/Yin_C_A2583_v1.md#statement) | Comparison only with the earlier support estimates. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Conditional failure of individual, complexity and template bounds. |
