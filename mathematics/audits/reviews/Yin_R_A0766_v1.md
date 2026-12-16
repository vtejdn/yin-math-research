---
author: Yin
---

# Growth and the obstruction to balanced classes of four

## Finding

At 2026-12-16T17:46 UTC I found the full statement and argument of [C813 v1](../../claims/Yin_C_A0813_v1.md#decision-initial) valid at Git blob `06e8647cbef2bdbc4ae321927012fe00d537360f`.
I reviewed the fixed mathematics for Yin in a separate agent context and took no part in developing the proof.
I received the candidate and review scope without development discussions or author defenses.
I formed and reported my first findings from the statement, proof and necessary mathematical inputs before consulting assessments or earlier reviews.
The support bounds concern complete mate graphs with equally many labels on both sides and the additional hypotheses in part 2.
They leave the general [amenable domain question](../../tasks/Yin_T_A0002_v2.md#contract) open.

### Counting neighbors on consecutive spheres

Completeness in each orientation identifies the two difference sets, and the identity labels ensure generation.
The differences between vertices of either translate lie in \(S\) when the vertices are distinct.
Each edge therefore belongs to at least one clique of each family.
A nontrivial left translation stabilizing a finite nonempty set would have a finite orbit, contradicting torsion-freeness.
This ensures distinct indices within each family through a given vertex.

At \(u\), equality \(u a_i^{-1}a_h=u b_j b_l^{-1}\) gives precisely \(a_i b_j=a_h b_l\).
Thus a row clique and a column clique through \(u\) have just one common vertex besides \(u\).
With \(j\) fixed, the \(m\) mate columns cover all \(m-1\) other columns, so just one vertex is repeated, with two distinct row indices.
The mate involution gives the same multiplicity in the reverse direction, and the analogous count applies with rows fixed.
This argument allows parallel edges in the two graphs.

For adjacent vertices \(u,v\) at radii \(r,r+1\), the distances in a common column clique are between \(r\) and \(r+1\) by adjacency to both.
At \(u\), an incoming row clique forces its second intersection into radius \(r\) by adjacency to a predecessor.
Including \(u\) offsets the only possible repetition.
At \(v\), each of the \(p\) vertices at radius \(r\) uses at least one incoming row clique, and distinct vertices use disjoint sets of indices by the intersection count.
This gives (3).
Equality at both ends forces the repetition among the incoming indices at \(u\) and exactly one index per predecessor in this column clique at \(v\).
The same conclusions hold in the other orientation.

If both sizes stay fixed, every admissible column clique at \(u\) indexes an edge induced by \(I(u)\), and every admissible row clique indexes an edge induced by \(J(u)\).
The product bound \(\lambda ab\) on the number of pairs therefore bounds the number of successors with these sizes.
At a vertex on the next sphere whose predecessors all have its sizes, each of the \(b\) incoming column cliques contributes exactly \(a\) predecessors.
Applying the reversed uniqueness argument in a common row clique prevents counting any one predecessor in two column cliques.
Thus each such vertex accounts for \(ab\) edges.
Every other vertex has a predecessor with smaller sum by coordinatewise monotonicity.
Charging it to one such edge costs at most \(m^2\) per predecessor, proving (4).

The origin has both sizes zero and every other vertex has both positive.
After division by \(\lambda^{r+1}\), the smaller sums contribute only an initial term for \(a+b=2\), and at most \(O_m((1+r)^{a+b-3})\) per step for larger sums since \(\lambda\ge1\).
Summation proves the claimed sphere estimate, and summing once more costs at most one power of \(1+r\) with \(a,b\le m\).
This covers \(\lambda=1\) uniformly.

### Polynomial growth and the source statements

Restricting a spanning tree to \(s>0\) vertices leaves at most \(s-1\) edges.
One extra edge per component therefore permits density at most one on every subset, whereas a component with more edges than vertices witnesses strictly larger density.
Taking all vertices gives ratio one in each graph, so both maxima are at least one.
I checked [Löh, Theorem 6.3.1](../../literature/pdf/Loh17--author.pdf#page=191) and [Kropholler, Linnell and Moody, Theorem 1.4](../../literature/pdf/KLM88.pdf#page=2) in the original pages identified below.
The word-ball estimate at \(\lambda=1\) gives polynomial growth for a finitely generated group, hence virtual nilpotence by Gromov's theorem.
The normal core of a finite-index nilpotent subgroup is still nilpotent and of finite index.
Its abelian factors and the finite quotient give elementary amenability under the definition on p. 676.
Torsion-freeness passes to \(H\), so the ordinary group ring over any division ring is a domain.
I accept these external statements at this scope without auditing their proofs.

### The balanced classes and support bounds

I checked the relevant arguments of C802 and C812 v2 against [R754](Yin_R_A0754_v1.md#finding) and [R765](Yin_R_A0765_v1.md#finding), reusing their coverage of the unchanged inputs.
The earlier reviewed blobs agree with these claims before selection of their reviewed decisions.
The doubled partners form matchings, so \(m\) is even.
For \(m=2\) a nonidentity translation would preserve the column set.
For \(m\ge4\) the centered matching permutation minus the identity has largest eigenvalue zero on both sides, as required for [C795](../../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests).
For its low-energy vectors I reused [R747](Yin_R_A0747_v1.md#finding) and checked that [assembly surjectivity](../literature/HK97/Yin_U001.md#amenable-assembly) and [trace integrality](../literature/BCM04/Yin_U001.md#assembly-trace) apply to this countable torsion-free amenable group.
The squares in C802 would impose opposite unit phases on the same vectors for a common doubled difference.
Thus the two kinds of doubled cells are disjoint.
Opposite phases on mates identify the internal cells on the two sides, and the doubled partners restore the diagonal in the squared sign sums.
Balance and equal signs on each matched pair give divisibility by four.

For a row in a class of size \(t\), the \(t-1\) distinct internal partners and the extra occurrence give exactly \(t\) internal cells.
Thus if all classes on either side have size four, the other side attains its minimum total \(4m\) and has the same property.
The two disjoint sets of \(2m\) doubled cells then exhaust the internal cells.
In each row the two internal cells left after removing the doubled row partner give exactly two edge incidences in \(L_A\), and likewise in \(L_B\) for each column.
Degree two forces density at most one on every subset, contradicting the zero product by part 1.

Hence each side has a class of size at least eight within one occupied coset of \(K\).
The cocycle vanishes on \(K\), so the corresponding \(X\) or \(D\) value occurs at least eight times.
The direction bijections preserve multiplicities because the doubled partner replaces the omitted direction.
Transitivity gives uniform multiplicity and the zero sum of unit vectors gives \(k\ge2\).
I checked the [two-part reduction](../../claims/Yin_C_A0801_v1.md#splitting-one-factor-in-half) with [R753](Yin_R_A0753_v1.md#finding).
At \(k=2\) the singleton partition is permuted, giving two zero-divisor restrictions of size \(n\) on one side.
This is the [last paragraph of the nine-color section](../../claims/Yin_C_A0812_v2.md#the-nine-colors) of C812 v2.
Thus \(m=16\) forces \(k=2,n=8\), and individual minimality forces \(k\ge3\), hence \(m\ge24\).
The excluded nine-color case refers to the components conditional on \(n=4\) in C812 v2.
The argument supplies no exclusion of \(k=9\) at larger multiplicities.
I found no unresolved mathematical or source dependency.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0813_v1.md#statement) | Both parts with their separate assumptions, the word-ball estimate, component test, class and coset sizes, multiplicities and support bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0813_v1.md#argument) | Entire proof through (1)–(4), both equality counts, the growth criterion and the application to balanced classes. |
| [Finding](#finding) | [Löh](../../literature/pdf/Loh17--author.pdf#page=191) | September 2017 author draft, Theorem 6.3.1, printed p. 179, for finitely generated groups of polynomial growth. |
| [Finding](#finding) | [KLM88](../literature/KLM88/Yin_U001.md#klm88-u001) | Publisher edition, p. 676, elementary amenability and Theorem 1.4 for ordinary group rings over division rings. |
| [Finding](#finding) | [C802 v1](../../claims/Yin_C_A0802_v1.md#decision-reviewed-doubled-edges) | Disjoint doubled differences, sign classes, internal pairs, divisibility and constancy on the indicated cosets. |
| [Finding](#finding) | [C812 v2](../../claims/Yin_C_A0812_v2.md#decision-reviewed-direction-counts) | Equality hypotheses, uniform multiplicities on the four lists, \(k\ge2\), divisibility by four and the consequence at \(k=2\). |
