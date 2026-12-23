---
author: Yin
---

# Independent review of prescribed stabilizers and link coverings

## Finding

At 2026-12-23T12:10 UTC I found the full [C1407 v1 argument](../../claims/Yin_C_A1407_v1.md#argument) valid for the statement submitted at [the initial decision](../../claims/Yin_C_A1407_v1.md#decision-initial).
I was an isolated reviewing agent with no role in the development.
I read the submission, then the mathematical inputs at their uses and the relevant standard results.
I received no development discussion, defense or earlier finding on this submission.
This finding covers the construction and all its stated consequences, without assessing any wider Task or comparison.

### The covering and the action

The freely varying coordinates of a cube form a simplex, giving the asserted dimension and links.
Flagness identifies the link \(D\) of \(i\) with the full subcomplex on its neighbors, so forgetting the other coordinates preserves the simplex condition and splits each end inclusion.
The signs on the non-neighbors determine exactly one cylinder at each vertex.
The deletion and the link are again flag, and restriction of a principal covering works even when it disconnects the total space.
When \(I\) is empty the point has the required action, and when \(D\) has no vertices each cylinder is an interval with the prescribed free fiber of directions at each end.

Over an end vertex the pairs form \(A\times_{F_v}p_v^{-1}(i)\), where \(p_v\) is the original link covering.
This is an \(A\)-torsor since the fiber is an \(F_v\)-torsor.
The cone \(i*D\) is contractible, so each choice over \(i\) selects one copy of the entire cone even for disconnected \(D\).
The restrictions of these copies partition the preimage of \(D\) at that vertex.
Consequently the separate centers extend the punctured sheets by genuine evenly covered neighborhoods, equivariantly under \(A\).
The simply connected cover of \(Y_D\) lifts into this cover, with no connectedness requirement on the latter.
Uniqueness gives \(s(bu)=\rho(b)s(u)\) for the lift \(s\) and a homomorphism \(\rho:B\to A\).
A kernel element gives a closed path in \(Z\) above the included loop, hence the retraction forces that element to be trivial.

In particular the attachment of a single copy is injective even over vertices.
Two points with the same image must differ by some \(b\in B\) since the inclusion downstairs is injective.
Then \(\rho(b)\) is in a finite point stabilizer, and \(B\) is torsion-free by the induction with trivial groups.
Thus \(b=1\).
This also checks the face intersections of the lifted cubes, since different tree edges can share only one end and intersections there are intersections of faces in the old complex.
For the whole family at one incidence the induced cover maps bijectively on fibers by the torsor description, hence is isomorphic as a covering.
It supplies precisely the old sheets away from vertices and restores the missing copies of \(i*D\) at each vertex with the prescribed action.
This proves the local cone and covering assertions, including local finiteness, and the quotient retains the specified cubes.

The finite graph presentation uses only finitely many edge relations per edge since \(Y_D\) is a connected finite complex.
On removing a leaf, its vertex space together with the adjoining mapping cylinder retracts by deformation onto the opposite attaching copy, a contractible CW subcomplex of this contractible piece.
This gives contractibility over finite subtrees.
Local finiteness puts the image of any sphere in finitely many cells, hence over a finite subtree.
The connected CW complex is therefore contractible.
Finite cell stabilizers and local finiteness give properness, and freeness on the complement of the vertices together with the cube projections gives trivial positive-dimensional cell stabilizers.
The center of the finite subtree spanned by a finite orbit supplies a fixed vertex since there are no inversions.
A nontrivial finite subgroup cannot fix two tree vertices by torsion-freeness of the edge groups.
Induction now gives the single fixed vertex in its vertex space.
Infinite subgroups fix no point, and all \(F_v\) occur, proving the model assertion and the stated least common multiple.

### Subgroups and products

Each finite subgroup embeds into the product of its projections, so its order divides the common product bound.
In the zero-coordinate case regular ranks are ordinary ranks divided by the subgroup order, with equality of the denominator witnessed by averaging.
For a positive coordinate count, a vertex stabilizer of \(H\) embeds into the product obtained by replacing the chosen factor by a conjugate end group.
This decreases the count by one even when the action has a kernel.
There is a common stage bound for all vertices and the graph step puts \(H\) in \(\mathcal B\).
The induction gives finite denominators at the vertices before part 3 of C399 v4 is used there.
It gives agreement at both incidences of every edge, including for an infinite quotient graph.
Formula (2) therefore gives the least common multiple of the vertex denominators, exactly \(\ell(H)\) by the fixed vertex argument.
Part 3 now applies to \(H\), with matrix size one in (6) for torsion-free \(H\).
On each finite generating marking, [C131](../../claims/Yin_C_A0131_v1.md#statement) tests the regular closure for every affiliated input, so it tests the division closure as claimed.
The same hierarchy membership and finite denominator suffice for C1347 v2, part 1, with the same summed trace and kernel omitted.
The conclusion concerns finiteness for each matrix, with no assertion of a uniform bound or sign.

### Source scope

I checked the cited project results at their invoked interfaces, without repeating their underlying proof audits.
For the tree construction and subgroup presentations I checked the [C399 v2 tree input](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) and Diekert and Weiß, DW13 arXiv v3, [coset action, p. 26](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) and [Theorem 3.19, p. 30](../../literature/pdf/DW13--arxiv-v3.pdf#page=30).
These apply to the connected graph with injective edge maps and to the restricted actions without inversions.
For the covering arguments I checked Hatcher, Hat02, author electronic edition, [Propositions 1.33–1.34, pp. 61–62](../../literature/pdf/Hat02--author-electronic.pdf#page=70) and [Proposition 1.39, p. 71](../../literature/pdf/Hat02--author-electronic.pdf#page=80).
The lifting domains are connected locally path-connected complexes with trivial fundamental group, and the universal cover is connected.
For the leaf retraction and the map to a point I checked [Proposition 0.16 and Corollary 0.20, pp. 15–16](../../literature/pdf/Hat02--author-electronic.pdf#page=24) and [Whitehead's theorem 4.5, p. 346](../../literature/pdf/Hat02--author-electronic.pdf#page=355).
I accept these standard inputs at the stated hypotheses after checking their statements and applicability, without auditing their general proofs.
I found no unresolved source dependency at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1407_v1.md#statement) | All prescribed link actions, the proper model and fixed sets, and all subgroup and product conclusions including degenerate cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1407_v1.md#argument) | Full induction, extensions of the covers, tree attachments, contractibility, stabilizers and analytic applications. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#coefficients-and-edge-supports) | Injective incidences and stable letter convention. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Graph formula (2), hierarchy, agreement, equality and structure of closures and the finite marking criterion. |
| [Finding](#finding) | [C1347 v2](../../claims/Yin_C_A1347_v2.md#decision-reviewed-tree-products) | Part 1 for the same hierarchy and finite denominator with the summed regular trace. |
