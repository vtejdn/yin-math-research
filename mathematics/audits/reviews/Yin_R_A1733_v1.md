---
author: Yin
---

# Short cycles and the metabelian quotient of a two-generator group

## Finding

At 2026-12-24T21:13 UTC I found the full statement and argument of [C1773 v1](../../claims/Yin_C_A1773_v1.md#decision-initial) valid through the initial decision of 2026-12-24T21:09 UTC.
I reviewed the proposal as an isolated agent with no role in its development.
I received the fixed proposal, the indicated mathematical and computational inputs and the applicable rules, without development discussions, defenses or previous findings on this submission.

### Words and group certificates

The inverse of chronological transport has a negative first exponent in part zero and a positive one in part one.
Deleting identity colours from a cyclically proper string creates precisely one omission between successive letters of like case and none between unlike cases.
Successive letters with opposite exponents on the same label would require a prohibited immediate reversal.
This proves cyclic reduction and recovers the colour multiplicities, including that of the identity, from any cyclic representative.
Inserting the omitted colours in the root of a power divides the perimeter by the exponent.
Thus at girth at least eight an identity of perimeter at most twelve cannot be a proper power in the free group.
Shifting the marked start by one edge exchanges parts, and right translations allow any fixed starting vertex.

I checked all six and thirteen classes at lengths four and six against C9 v4.
The only cases beyond coincidence, cyclicity and commutation are inversion of a generator by the other and a common square.
In the latter case \(y(xy^{-1})y^{-1}=yx^{-1}\), and \(y,xy^{-1}\) generate the group.
Each inversion leaves a normal cyclic subgroup with cyclic quotient.
For power conjugation, two exponent pairs for the same conjugator have equal cross products since the element being powered has infinite order.
Composing conjugations multiplies their ratios, and a ratio of absolute value different from one has infinite order.
The pair \(a,ba^k\) generates even when \(ba^k=1\), in which case the group is cyclic.
These arguments are valid in the presence of arbitrary further relations.

In the cube test the last commutator certifies centrality of \((a^{-1}b)^3\) because \(a,a^{-1}b\) generate.
Modulo the centre, \(v=t_0u^{-1}\) and \(u^{-1}v=t_2u\), so cubing gives the two displayed products in C1773.
Their equality makes \(t_0,t_2\) commute and determines \(t_1\) in their subgroup, which is invariant under \(u\).
Hence \(H''\) is central.
If the centre had finite index \(k\), the coset factors would satisfy \(c_i(gh)=c_{\pi_h(i)}(g)c_i(h)\).
Their product therefore defines an abelian image containing the \(k\)-th powers of the infinite torsion-free centre, contradicting finite metabelianization.

### Computation and exhaustion

I ran the [full command](../../computations/programs/Yin_J_A0017/readme.md#reproduction) with Python 3.14.3 and assertions enabled.
I also enumerated all colour tuples independently for even lengths four through twelve, discarding adjacent coincidences cyclically.
The resulting class multiplicities agreed individually with J1.
There were \(30\), \(102\) and \(335\) nonpower classes at the last three lengths, respectively, each with multiplicity equal to the perimeter.
Permuting all three colours and using both starting parts reproduced the substitution orbits, including the orbit expansion in the set of 271 forbidden classes.
Equivalently, swapping zero and \(a\) followed by normalization gives \(a^{-1},a^{-1}b\), swapping \(a,b\) needs no normalization, and inverting both exchanges the parts.
The normalized markings preserve the generated group and transport the sign assignments bijectively.

I checked the product procedure at both junctions.
When both factors survive maximal cancellation, the excluded opposite cancellation makes the remainder cyclically reduced, so the early length test is safe for a nonpower.
When a factor disappears the routine still reduces cyclically before taking a root.
Every retained root is forced by torsion-freeness, and the cap can only omit consequences.
For the path procedure, forward and reversed half paths have equal transport from the same part since their concatenation with the second path reversed closes identically.
Prepending changes the starting part and appending preserves it, including when a reversal is deleted.
The stored transitions therefore express valid compositions even when taken from different members of a merged class.
The length ordering places exactly \(2+6(2^{d/2-1}-1)\) names below half the girth.
Identifying two distinct such paths gives a nonempty reduced closed walk shorter than the girth after common terminal edges are removed.
A repeated class under the two right extensions \(0,a\) gives \(a^j=1\) for some \(j>0\), excluded by torsion-freeness and \(a\ne1\).

Minimizing the first representative of perimeter \(d\) over markings makes it least in its own orbit without imposing any order condition on longer words.
Every subset of a realizable list survives the necessary tests even if bounded closure misses some consequences.
The comparison with the pool controls reporting alone, so a subset missing a forced word can still grow into the complete list.
At girth twelve every list with at least five members supplies an increasing prefix of five and passes all the preliminary tests on that branch.

As a cross-check I recomputed the search with separate product and root calculations, paths indexed directly by colour tuples, a stack of pending identifications and an iterative traversal of increasing subsets.
I summed the products of edge signs directly for all eight assignments.
Both computations gave the stated multiplicities for the seven and one hundred lists at girths eight and ten, respectively, and the same eleven displayed quadruples with no fifth word at girth twelve.
The two initial words at girth eight give \(b^2=a^3\) and \(bab=a^2\), the latter equivalent to \((ba)^2=a^3\).
The signed triples agree throughout, in particular \(s_{10}\ge0\) when \(d=8,\ s_8=-1\), and \(s_{10}\ge-1\) with \(s_{12}\le1\) at equality when \(d=10\).
The finite calculation proves necessary conditions only.

### Determinant and sources

Failure of a restriction forces \(H/H''\) infinite for the original generating pair.
The proved statement of C1495 applies with \(x=a,\ y=b\) and coefficients \(\alpha,\beta,\gamma\), including its exclusion of zero factors from the logarithmic minimum.
Every included modulus is at least one for nonzero Gaussian integer coefficients.
Each right coset carries a copy of the subgroup operator, and the identity vector gives the same spectral distribution, so the ambient conclusion follows.
I checked the two project citations at their invoked scopes and found no unresolved source dependency.
I used C1495 as an established input without reauditing its supporting chain.
This finding covers neither realizability of surviving lists nor completion of either research task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1773_v1.md#statement) | All girth, multiplicity, sign, marking and determinant assertions with the stated hypotheses and limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1773_v1.md#argument) | Full proof including the certificates, pruning, enumeration, eleven rows and ambient conclusion. |
| [Finding](#finding) | [C9 v4](../../claims/Yin_C_A0009_v4.md#decision-reviewed-short-cycle-bound) | Colour convention and complete four- and six-cycle classifications. |
| [Finding](#finding) | [C1495 v1](../../claims/Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Application of the established injectivity and coefficient bounds. |
| [Finding](#finding) | [J17](../../computations/programs/Yin_J_A0017/readme.md) | Reproduction, stated finite coverage and results for the three girths. |
| [Finding](#finding) | [J17 enumeration](../../computations/programs/Yin_J_A0017/main.py) | Certificates, all branches, reporting and signed counts. |
| [Finding](#finding) | [J17 products](../../computations/programs/Yin_J_A0017/pairs.py) | Word tables, orbit generation, reductions, roots and capped closure. |
| [Finding](#finding) | [J17 paths](../../computations/programs/Yin_J_A0017/ball.py) | Path reconstruction, typed extensions, equality propagation and both rejection criteria. |
| [Finding](#finding) | [J1 cycles](../../computations/programs/Yin_J_A0001/cycles.py) | Inversion, reduction, canonical representatives, powers and colour tables. |
| [Finding](#finding) | [J1 substitutions](../../computations/programs/Yin_J_A0001/ten_cycle_orbits.py) | Free substitution and canonical reduction in the marking action. |
