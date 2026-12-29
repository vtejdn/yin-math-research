---
author: Yin
---

# Splittings over virtually polycyclic subgroups at the first possible length

<a id="ss25-u001"></a>
## Scott and Swarup, Theorem 15.2

On 29 December 2026 UTC I checked the [2025 preprint](readme.md#yin) for Yin.
The input for [A0006](../../../tasks/Yin_T_A0006_v2.md#contract) concerns a finitely generated group \(L\) with several simultaneous differences.
The stabilizer obtained from those differences can have arbitrary finite abelian rank.
The splitting need not preserve that stabilizer.

### Specialization

Let \(L\) be one-ended and finitely generated.
Write \(\mathrm{VPC}(k)\) for virtually polycyclic groups of Hirsch length \(k\), counting infinite cyclic factors of a polycyclic subgroup of finite index.
Use the conventions on [p. 7](../../../literature/pdf/SS25.pdf#page=7).
A nontrivial \(M\)-almost invariant set is the inverse image of a subset of \(M\backslash L\) whose symmetric difference with every right translate is finite and for which both sides are infinite in the quotient.
The number \(e(L,M)\) is the dimension over \(\mathbb F_2\) of almost invariant subsets modulo finite subsets, using symmetric difference.
At infinite index the constant class of the whole space is nonzero, so \(e(L,M)>1\) is equivalent to existence of such a nontrivial set.

Suppose \(h\ge1\), there is a nontrivial almost invariant set over some \(\mathrm{VPC}(h)\) subgroup, and
\[
 e(L,M)=1
 \qquad\text{for every }\mathrm{VPC}(k)\text{ subgroup }M,\quad 0\le k<h .
\]
Then at least one of the following holds.

1. \(L\) is \(\mathrm{VPC}(h+1)\).
2. \(L\) has a nontrivial splitting over some \(\mathrm{VPC}(h)\) subgroup.
3. \(L\) has a normal \(\mathrm{VPC}(h-1)\) subgroup with Fuchsian quotient, infinite and not two-ended.

These are [Theorem 15.2, p. 125](../../../literature/pdf/SS25.pdf#page=125) with \(n=h-1\) and empty family, retaining only the part of alternative 3 given by [Definition 12.5, pp. 90–91](../../../literature/pdf/SS25.pdf#page=90) about the group extension.
The quotient acts discretely on the hyperbolic plane.
The empty family imposes no conditions on the sets or splittings by [Definitions 5.1–2, p. 16](../../../literature/pdf/SS25.pdf#page=16) and gives the ordinary ends by [p. 19](../../../literature/pdf/SS25.pdf#page=19).
[Definition 6.2, p. 28](../../../literature/pdf/SS25.pdf#page=28) requires countability and finite relative generation for a finite family.
Thus finite generation suffices.
Theorem 15.1 has an additional peripheral assumption which fails here.

### Proof and limits of inspection

The argument on [pp. 125–126](../../../literature/pdf/SS25.pdf#page=125) takes the algebraic regular neighbourhood of one set.
An isolated vertex yields an edge splitting.
In a non-isolated component the crossings have a common type.
Weak crossings give a splitting, and strong crossings outside case 1 give a vertex with a Fuchsian quotient.
An incident edge then gives case 2, or the whole decomposition consists of that vertex and gives case 3.
I checked the statement, the parameter shift, the proof at this level and the stated interfaces with Theorems 9.13, 11.32, 12.7 and Lemma 14.3.
I accept the theorem as an external input.
I have not rederived those four results, the existence of the neighbourhood or the underlying accessibility arguments.

[Lemma 10.5 and Remark 10.6, pp. 70–71](../../../literature/pdf/SS25.pdf#page=70) suggest passing from a cut modulo \(H\) to its component stabilizer \(K\le H\), possibly of infinite index.
For the ordinary Cayley graph one can justify the boundary count in that argument as follows.
Delete an \(H\)-invariant vertex set contained in finitely many \(H\)-orbits and choose a component of the remaining graph.
An \(H\)-translate identifying two oriented boundary edges pointing into this component has to send the component to itself.
Thus each ambient \(H\)-orbit supplies at most one \(K\)-orbit of those edges.
This last observation matters because \(H\)-finiteness and \(K\)-invariance alone would allow infinitely many \(K\)-orbits.
The group action here uses the coset convention of the paper.
A conversion from a cocycle to such a cut and the consequences of amenability for the three alternatives require separate arguments.
