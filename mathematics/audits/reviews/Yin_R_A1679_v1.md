---
author: Yin
---

# Embedding with inverse cubes and an effective finite presentation

## Finding

At 2026-12-24T17:06 UTC I independently verified the whole statement and argument of [C1719 v1 through its initial decision](../../claims/Yin_C_A1719_v1.md#decision-initial) for Yin.
The proof passes, including the uniform bound on the words and the effective presentation on the final pair.
I worked in a separate agent context with no part in developing the construction.
I read the fixed submission, then its mathematical inputs at the scopes below, with the applicable rules and neutral references.
I received no proposer discussion, defense or earlier assessment of this proof.
The finding concerns this embedding theorem alone.

### The two shifts and the embedded copy

In [C589 (2)](../../claims/Yin_C_A0589_v1.md#making-each-generator-a-commutator) both cyclic edge maps are injective by projection to the exponent of \(u\).
This holds even if some \(k_i\) are trivial or equal.
The [graph-of-groups inputs of C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) apply to one vertex with these loop edges.
I checked [DW13 v3, Proposition 3.7 and Corollary 3.9](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), [Remark 3.13(ii)](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) and the [tree action](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) at the level of statements and conventions.
The vertex group embeds and the stable letters are nontrivial.
A finite cyclic subgroup fixes a vertex since the center of the finite subtree spanned by an orbit is a vertex or an edge and the action has no inversions.
This proves the required torsion assertion.
Substituting \(k_i=[v_i,u]\) eliminates the original generators in a finite presentation, and a marked quotient preserves every defining relation with \(u,v_i\) sent to their namesakes.

Dividing an equality of differences by five reduces the modulus to \(2p_d+1\).
Signed differences then agree as integers, and rounding their quotient by \(L\) gives \(j-l\).
The remainder determines \(j+l\) when \(j\ne l\).
Thus a nonzero translate of the support meets it at most once.
Of the two placements giving a chosen letter or its inverse at one coordinate, at least one avoids any prescribed second coordinate.
This gives both factors of every inner pair, including for \(m=1\).
The reverse of the displayed list cancels from the middle outwards, and each cyclic rotation represents a conjugate of the same element.
This verifies the product in (2) without assuming that all shifts commute.

At the outer level \(g^3h^3=PQR=1\), and the action of \(b^3\) is trivial.
Shift exponents distinguish the generators and give the required surjection.
At each stage torsion would have to lie in the base by the infinite cyclic projection.

For (3) write \(T(f)=yfy^{-1}\).
The identity
\[
 [U y^r,V y^r]=U T^r(V)T^r(U)^{-1}V^{-1}
\]
gives the second expression with \((U,V,r)=(1,x_{-1}^{-1}x_0,1)\) and the third with \((x_{-1}^{-1},x_0x_{-1}^{-2},-1)\).
All rearrangements involve shifts at distance at most two, whose distinct supports are disjoint modulo five.
The two outer tuples in (4) are trivial respectively at coordinates two and one, even after the indicated conjugations.
At coordinate zero the two sets of inner offsets have only residue zero in common modulo five.
The nonzero difference \(s_{i+1}-s_1\) therefore forces the unique overlap to use \(x_1\) and \(x_{-2}^{-1}\) from (3), giving \(v_i\) and \(u^{-1}\) at inner zero.
Their commutator is \((k_i u)^{-1}u=k_i^{-1}\).
Inversion realizes exactly the original marking at a single coordinate, so injectivity follows from the vertex inclusion.
The word has a bounded number of powers of \(Q\) with exponents of magnitude at most \(N+2\), and \(P,Q,R\) have bounded length in \(g,h\).
This gives the cubic bound uniformly.
Coordinatewise application of the marked quotient preserves both shifts and sends the generating pair onto the new pair.

### Pair projections and source coverage

For the first two outer coordinates, each projection is onto since \(x=z^{-1}y^{-1}\).
Conjugating entries paired with the identity proves normality in the corresponding factor.
Multiplication of pairs makes the map from the first factor to the class of the second entry a homomorphism.
Multiplying by a pair with first entry one gives the claimed kernel.
This is the subdirect case of Goursat's lemma, as checked in [Bauer, Sen and Zvengrowski, BSZ15, Theorem 2.3, pp. 3–4](https://www.sav.sk/journals/uploads/0205123901BaSeZv.pdf#page=3).
The local argument supplies this step directly, so the reference identifies the construction only.

The two maps to \(D\) impose (2) in the two required orders.
The resulting recurrence \(x_{j+1}x_j^{-2}x_{j-1}=1\) determines either endpoint from its neighbors.
Starting with commuting \(x_0,x_1\) gives \(x_j=x_0c^j\) in both directions.
Periodicity gives \(c^N=1\), and the product in (2) gives \(x_0^N=1\) since \(N\) is odd and \(N\) divides \(N(N-1)/2\).
Their finite abelian subgroup is normalized by \(y\) and contains \(x\).
The rotated product kills \(y^N\) modulo this subgroup, making \(D\) finite.
The product of the two kernels thus has finite index and lies in the pair projection.
Rotation treats every pair.

I accept [BHMS13, arXiv:1205.6175v1, Theorem 3.7, p. 15](../../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) at statement level.
I checked the explicit presentation and tuple inputs, the finite-index pair hypothesis and the output presentation on that very set of tuples.
The inner translates are distinct by the overlap bound and the outer tuples by their shift exponents.
Each application therefore has an explicit set of words in finitely presented factors, first \(W\) and then \(A\).
In each step the shift permutes the given base generators and splits the projection onto \(\mathbb Z\).
Adjoining its conjugation relations allows elimination of the translates, and the final change of generators has inverse \(g=ab^{-1}, h=b\).
I found no unresolved mathematical or source input.
I did not audit the original proofs of the external theorems or run the presentation algorithm.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1719_v1.md#statement) | All markings, the embedding and relation (1), uniform length, marked epimorphisms, torsion and effective finite presentation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1719_v1.md#argument) | Whole proof, including (2)–(4), the common quotient and both presentation steps. |
| [Finding](#finding) | [C589 v1](../../claims/Yin_C_A0589_v1.md#decision-reviewed-two-generator-presentation) | Multiple HNN extension, normal form and torsion, finite presentation, marked quotients and uniqueness of ordered differences. |
| [Finding](#finding) | [BHMS13 v1, Theorem 3.7](../../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) | Statement, hypotheses and effective output for the two sets of tuples. |
