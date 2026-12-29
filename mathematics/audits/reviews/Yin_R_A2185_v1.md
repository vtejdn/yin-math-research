---
author: Yin
---

# Free kernels, relative Fox matrices and the direct summand criterion

## Finding

At 2026-12-29T01:46 UTC I independently reviewed the whole statement and argument selected by [C2220 v1, initial decision](../../claims/Yin_C_A2220_v1.md#decision-initial) of 2026-12-29T01:44 UTC.
I was the isolated reviewing agent for Yin and had no part in developing the proof.
I received the fixed proposal and checked its cited mathematical inputs and the relevant question scopes without prior findings on the proposal, development discussion or author defenses.
I find the argument valid, including the two separate logarithmic equivalences and the obstruction for direct summands.

### The trees and the action

There are at least four directed letters, so the two forbidden cancellations leave a connector at every join, even with prescribed initial letters and a common final letter.
Equal length and distinctness ensure that reducing \(W_j^{-1}W_k\) for \(j\ne k\) leaves a letter on each side.
The outer \(b^{-1},b\) prevent any further cancellation through a nonzero power of \(c\).
This proves freeness and preserves the initial \(W_j\) in both orientations.
The indexed presentation consequently has one tree for each \(hJ\).
Its substitutions use finite paths and leave the auxiliary letters and one root per tree free.
The left action recovers the conjugates in (3), giving the asserted split extension and hence torsion-freeness.
Finite presentability follows in the stated case from the finite product presentation of \(H\) and the finite relative presentation.

For nontrivial finitely generated \(K\), the finite quotient of the axis hull has minimum valence two, so its total excess \(2\operatorname{rank}(K)-2\) gives the claimed vertex bound even for rank one.
At infinite index the hull is proper.
Every vertex of the hull lies within a fixed distance of some translate of a vertex with a missing edge.
This excludes a full forward half-tree, so one can extend a reduced word to eliminate any chosen surviving starting state in the finite graph.
No eliminated state can return.
This gives the required word, with a common length bound for any finite list.

The directional argument for \(L\ne1\) uses no finite quotient.
Every edge arbitrarily far along a ray in the leafless hull separates two points of the orbit because it lies in its convex hull.
For a present direction \(t_{i,a}\) this gives arbitrarily distant \(l\) with the prefix \(W_{i,a}\) on the path from \(fv\) to \(fl\).
The endpoint has distance \(d(f,C_K)\) from \(C_K\).
Paths missing the hull altogether have length at most \(d(fv,C_K)+d(f,C_K)\), since both endpoints then project to the same vertex.
Thus sufficiently long paths from outside have a unique initial direction toward the hull, and from inside they contain their entire fixed prefix in the hull.
The prescribed initial letters run through all \(2r\) directions, so a valence deficit excludes at least one of them.
A prohibited subword prevents every \(W_{i,a}\) from occurring inside the hull.

The \(G\)-translates in \(w_i\) keep the \(F\)-coordinate fixed.
Hence restriction to \(fJ\) respects all relations, and invariance under its stabilizer makes transport by \(K\) well defined.
For \(L=1\) the roots at \(1\) are equivariant, including when \(K=1\).
Otherwise each component off the invariant subtree attaches at a single vertex.
After eliminating its exterior \(x\)'s, the chosen \(u_{i,a}\) occurs once in its large equation and its only possible singleton equation at that origin is absent.
No other pivot in that stage depends on it.
The remaining singleton equations use distinct variables, leaving just identifications of \(x\)'s along index-zero edges.
The order on labels is invariant under left translation, so the surviving letters and equivalence classes are permuted, even for an infinite subtree.
This checks the quantifier for each \(K\) separately.

### The two operators

The relator prefix before \(R_j^{-1}\) equals \(R_j\) in \(\Gamma\), giving the first column \(t_j-R_j\) and the negative derivative block.
The original basis with one root per tree contains all distinct \(G\)-conjugates of \(z,u,y\), which justifies taking the height on their free product with \(G\).
The \(y_i\)-derivative of the commutator is \(z-[z,y_i]\).
Row normalization by the unitary \((w_i z)^{-1}\) leaves the identity at height zero and all other terms at reversed height one.
The height splits by \(z^{-1}\), so [C513 (2)](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) applies with constant coefficient \(I\).
The remaining diagonal blocks contribute logarithm zero by the circle integral for the infinite-order \(t_0\) and by unitarity.
Subgroup decomposition and the logarithmic ring of C513 justify elimination in the ambient group.

After retraction the first row forces the \(x\)-coordinate to vanish, the singleton rows kill the \(z,u\)-coordinates, and the final equations are \(-A\) on the \(y\)'s.
The abelianized translates of (4) have exactly these Fox rows.
The auxiliary orbits generate a free submodule by the tree basis, and killing them identifies just the \(x\)'s in each \(hJ\), proving (2).
Evaluating the relations in \(\ell^2 H\) gives the asserted Hom coordinates.
Each new-letter occurrence contributes at most one unit of coefficient mass, giving the bound \(2m+1+4rn+4n+\|A\|_{\ell^1}\) for either matrix independently of the lengths of the \(W_j\).

The first shear and its inverse lie in the logarithmic ring, since \(t_0-1\) has finite full logarithm.
Their laws depend only on the free basis of size \(m\).
The second shear and its inverse have bounded norms in terms of \(m\), since the words \(w_i\) contribute no \(z,u\) derivatives.
Applying [C1192 (3)](../../claims/Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) successively therefore gives a uniform integrable difference from the diagonal logarithms, with kernel assigned zero.
The diagonal form contributes exactly \(\mathcal P_G(A)\), even for \(A=0\) when the entire final block contributes zero.
An integrable difference bounds the discrepancy for finite integrals and forces simultaneous divergence if either integral is \(-\infty\).
For injective \(A\), multiplicativity applies to the full determinants even when they vanish.

### Test scopes and direct summands

The converse tests use only the constructed matrices.
Right-coset decomposition preserves the trace law on the support subgroup and under the embedding into [C413's universal group](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) for the finitely presented class.
The size and coefficient bounds and the additive cost in (1) transfer the uniform bound separately from individual finiteness.
Zero padding changes nullity by an integer, so [C779](../../claims/Yin_C_A0779_v1.md#three-equivalent-tests) applies to both classes.
[C2090 (1)](../../claims/Yin_C_A2090_v1.md#statement) gives the universal deletion equivalence in the unrestricted torsion-free case.
No implication here uses trace preservation under the quotient.

In the relative coset graph each edge retains its full translating element.
Inserting old letters at vertices thus lifts each cycle, and conjugating paths cancel in its chain, leaving precisely translates of Fox rows.
Differences from the fixed coset give the permuted basis on restriction, and the identity coset splits off \(M\) from restricted induction.
Additional free summands also restrict to permutation modules.
Conversely the finitely many coset equalities used by the finite relations suffice to lift the section to finitely generated stabilizers, since composition with the quotient recovers the original section.
The commuting relators then give the claimed semidirect product and induced module.

Only trivial stabilizers contribute square-summable vectors by torsion-freeness.
On the resulting finite sum the splitting idempotent has integral group-ring entries, and its products with its range projection in opposite orders are the two operators themselves.
Cyclicity gives integer trace, while the idempotent takes finitely supported columns to a dense set of finitely supported columns in its range.
The two coordinate maps preserve finite support and identify this range with \(\ker A_0\), so polar decomposition preserves the dimension.
The row in the free-tree example has rank one since a vector in the adjoint kernel is invariant under \(a\) and thus vanishes by square summability.
Leaf removal excludes any nonzero finitely supported flow of zero boundary.
[C1401](../../claims/Yin_C_A1401_v1.md#statement) applies to any prospective fractional witness since it is nonzero and has finite support.

### Inputs and limits

I found no missing substantive source input in this proof.
The six declared project dependencies were checked at their cited interfaces.
[C2199](../../claims/Yin_C_A2199_v1.md#statement) supplies the indicated comparison only.
This review accepts the earlier results at those interfaces and does not re-audit their proofs or external sources.
The equivalences leave the original questions open.
This finding covers no Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2220_v1.md#statement) | All four properties, subgroup families, direct summand criterion and test equivalences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2220_v1.md#argument) | Whole proof including both matrices, infinite subtree eliminations, uniform logarithmic cost, permutation modules, example and declared input interfaces. |
