---
author: Yin
---
# Optimal displacement for the three markings of C1601

## Finding

On 2026-12-24T07:12 UTC I independently checked the entire statement and argument of [C1601 v1 at its initial decision](../../claims/Yin_C_A1601_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed proposal, then inspected its mathematical inputs at their cited scope, without proposer discussions, defenses or prior findings on this submission.
The proof establishes \(d_K(U_n)=2n+2\) for each row and every \(n\ge1\), including the stated attainment, group properties and scalar consequence.
I found no mathematical gap.

### Groups and markings

The affine action witnesses infinite order for the root chain in \(BS(x,y)\), and the exponent of \(x\) gives the infinite cyclic quotient by its union.
In \(V(x,y,z)\) every nonempty reduced word on the end letters has alternating nonzero power syllables outside the amalgamating group, so it cannot lie in \(\langle y\rangle\).
In the kernel of the retraction killing \(z\), edge and left vertex stabilizers are trivial and right vertex stabilizers are conjugate to subgroups of the root union for \(z\).
The same descriptions apply to subgroups of the kernel.
The tree presentation gives a free quotient from the graph or a free product of the vertex groups.
A nontrivial free quotient maps onto \(\mathbb Z\), and a nontrivial factor in the second case is a retract, hence finitely generated when the subgroup being tested is.
This proves local indicability of the kernel and then of \(V\) by projection.

The two free endpoint groups therefore identify in the indicated amalgam for \(H\).
The middle letters outside the edge group establish properness of the vertex groups, and rotation covers every triple.
Finite subgroups fix vertices without inversions, giving torsion-freeness.
In a nontrivial finite image let \(p\) be the least prime dividing any generator order, necessarily odd by conjugacy to the square.
The predecessor of a generator with order divisible by \(p\) then has order divisible by \(\operatorname{ord}_p(2)>1\), hence by some prime smaller than \(p\).
The action on cosets thus excludes proper finite index subgroups.
The length-five relators kill the four generators individually on abelianization.

In the cube, conjugation by the generated subgroup realizes the full normal closure of the cross commutators inside the first copy.
The corresponding quotient of \(H\) is abelian since both projected lists generate it and commute with one another, hence trivial by perfectness.
The last two projections now give generation and separately witness every deletion.
The cube has a finite presentation by adding the finitely many cross commutations to the three presentations.

In the extension, \(h\mapsto e_1-e_h\) satisfies the left cocycle identity, and translates of the differences for the \(q_s\) give all differences by paths in their Cayley graph.
The map \(e_g\mapsto e_{gJ}\) is equivariant even when \(J\) is not normal.
Deleting a \(y_s\) puts the remaining image in the zero section, and deleting an \(x_s\) puts it in the section of the induced cocycle.
In either case properness of the relevant triple excludes the missing element from that section.
Both constructions preserve torsion-freeness, and generation by the two copies excludes nontrivial finite quotients.
The two blocks of relators give negative unit rows up to permutation, so the groups are perfect and the marking has full exponent rank.

### Lower bound

The finite permutation and bipartition actions are trivial.
The embedded \(H\) cannot fix a tuple, since intersecting with the specified finite index subgroup would make all of the nontrivial finitely generated perfect \(H\) locally indicable.
This also rules out the empty product.

On a tree where \(H\) has no fixed vertex, conjugacy to the square forces each letter to be elliptic.
The midpoint argument applies because \(xF_y\subset F_y\) for consecutive letters.
Thus neighboring subtrees meet, and the farthest root projection test forces a disjoint opposite pair.
Both intervening letters fix the bridge because each fixed subtree meets both sides.
For \(a,c\) the turn at \(P\) is reduced since \(ab\) moves the first edge towards \(Q\).
Pulling the next turn at \(tQ\) back by \((ab)^{-1}\) gives the distinct edges at \(Q\) towards \(P\) and \(cdP\).
The translated paths therefore form a line with shift \(2m\).
For \(b,d\) the conjugation by \(a\) preserves the bridge pointwise.

At least one opposite fixed set lies beyond the bridge midpoint \(r\) as seen from any vertex \(w\), at distance at least \(d(w,r)+m/2\).
Taking twice this bound at \(w\) and \(t^{-n}w\) and using the triangle inequality gives a maximum at least \(2nm+m\).
Even displacements raise the minimum possible value to \(2n+2\).

For the cube the other copies act by translations on the first copy's axis and have zero shift by perfectness.
For the extension a translation in \(I\) would give a common axis for its conjugates and thus an invariant line, on which a perfect group acts trivially.
In the all-elliptic case without a common fixed vertex the paths from the root to its projections onto the individual fixed sets exhaust a ray, giving the unique \(I\)-invariant end.
Normality then gives an end preserved by the whole group, so the eight elliptic generators fix a common tail.
Both contradictions justify the fixed subtree used in the proof.
In each construction projection is equivariant and nonexpanding, and the induced \(H\)-action still has no fixed vertex there.
The resulting one-coordinate bound survives the sum metric.

### Attainment and comparison

The fundamental edge separates \(F_b,F_d\) since neither middle letter fixes that edge.
The axis contains its midpoint, so the two distances to \(r\) for \(w,t^{-n}w\) are \(n-1/2,n+1/2\) in some order.
The nearer endpoint is at distance at most \(n\) and the farther at most \(n+1\), including when \(n=1\).
In each auxiliary coordinate the unique letter moving the farther endpoint by two fixes the nearer one, hence costs at most \(2n\) in the first coordinate.
Each block uses just its own auxiliary coordinate.
Both a product of the three vertex stabilizers and an extension of one vertex stabilizer by the torsion-free abelian group \(I\) are locally indicable by projection.

The identity term puts the input and output within \(D\), so every marked displacement at the input is at most \(2D\).
The full marking is already flagged at radius one since the group is perfect.
This checks the geometric comparison only, with no conclusion about divergence or the analytic estimates themselves.

### Source scope

I checked the normal form and action interfaces against [Diekert and Weiß, arXiv:1307.8297v3, pp. 22–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=22) and [pp. 26–30](../../literature/pdf/DW13--arxiv-v3.pdf#page=26), including Remark 3.13(ii) and Theorem 3.19.
The tree presentations require no finite quotient graph or faithful action.
I accepted these established inputs without auditing their full proofs.
The elementary axis and projection arguments of C424 and C441 use no local finiteness at the steps invoked here.

[Fisher, Gardam and Sánchez-Peralta, arXiv:2611.34571v1, p. 3](../../literature/pdf/FGS26.pdf#page=3) identifies the same Higman presentation and its absence of nontrivial finite quotients.
The proof of [Theorem 4.6, pp. 9–10](../../literature/pdf/FGS26.pdf#page=9) gives the cited splitting for four pairs \((1,2)\).
These are comparisons for locally proved facts.
The division ring theorem is unused.
This finding covers C1601 and the indicated interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1601_v1.md#statement) | All three groups, markings, relators, displacement infima, attainment and scalar consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1601_v1.md#argument) | Entire proof including the deletion tests, both bridge orientations, projections, simultaneous attainment and cited interfaces. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Amalgam normal form and vertex injections only. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentations and stabilizers for actions without inversions. |
| [Finding](#finding) | [C424](../../claims/Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Axis, translation length and centralizer action. |
| [Finding](#finding) | [C441](../../claims/Yin_C_A0441_v1.md#decision-reviewed-tree-geometry) | Elliptic midpoint and unique invariant end argument. |
| [Finding](#finding) | [FGS26](../../literature/pdf/FGS26.pdf#page=9) | Four-generator splitting in Theorem 4.6. |
| [Finding](#finding) | [C1351](../../claims/Yin_C_A1351_v1.md#decision-reviewed-bounded-displacements) | Displacement condition (1) with individual input and output points. |
| [Finding](#finding) | [C1592](../../claims/Yin_C_A1592_v1.md#decision-reviewed-bounded-subgroups) | Detection of subgroups with finite abelianization in a word ball. |
| [Finding](#finding) | [C1591](../../claims/Yin_C_A1591_v1.md#subgroups-in-word-balls) | Definition of flagged subsets invoked in C1592. |
