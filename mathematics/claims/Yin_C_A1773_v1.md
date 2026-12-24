---
author: Yin
---

# When short cycles give a determinant bound for all three coefficients

A high number of short cycles in a three-coloured Cayley graph forces the marking to have an infinite metabelian quotient.
For example, at girth ten four different free cyclic classes of length ten suffice.
The conclusion applies to the actual group even if it satisfies additional long relations.

I obtained the tests on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use the short words of [C9 v4](Yin_C_A0009_v4.md#signed-paths-and-a-complete-finite-counting-convention), now with simultaneous restrictions from torsion-freeness, and the [metabelian quotient test](Yin_C_A1495_v1.md#statement).
The [finite calculation](../computations/programs/Yin_J_A0017/readme.md) checks necessary conditions for entire lists of identities.
The [first norm interval](Yin_C_A1771_v1.md#statement) is one application where the signs of the three coefficients can vary.

## Statement

Let \(H=\langle a,b\rangle\) be torsion-free with \(1,a,b\) distinct.
Take the bipartite graph on two copies of \(H\) with edges from \(h\) in the first part to \(g h\) in the second part for each \(g\in\{1,a,b\}\).
Write \(d\) for its girth, possibly infinite.
A proper cyclic colour string of even length \(n\) gives the word
\[
             g_1^{-1}g_2\cdots g_{n-1}^{-1}g_n.
\]
Proper means that adjacent colours are distinct, including the last and first.
Count the words in the free group up to conjugacy and inversion, retaining only classes which are identities in \(H\).
Let \(N_n\) count the retained classes.
For any assignment of a sign to each colour let \(s_n\) count the same classes weighted by the product of the signs on the string.
Here a class is counted once, with its sign.

Suppose \(H/H''\) is finite, where \(H''=[H',H']\) and \(H'=[H,H]\).
Then \(d\ge8\), and the following restrictions hold.

| Girth | Unsigned restrictions | Signed restrictions |
| --- | --- | --- |
| \(8\) | \(N_8=1,\ N_{10}\le3,\ N_{12}\le6\) | \(s_8=-1\) implies \(s_{10}\ge0\). |
| \(10\) | \(N_{10}\le3,\ N_{12}\le3\) | \(s_{10}\ge-1\), and \(s_{10}=-1\) implies \(s_{12}\le1\). |
| \(12\) | \(N_{12}\le4\) | The four-class case has the additional restriction below. |

At girth eight one may permute the three labels, normalize by a common left translation and take simultaneous inverses as needed to get \(b^2=a^3\) or \((ba)^2=a^3\).
At girth twelve with \(N_{12}=4\) the same operations put the four cyclic representatives in one of the eleven rows in the calculation below.
For \(8\le n\le12\) even, the signed number of proper cyclic strings closing at a fixed vertex of either part is \(n s_n\).

If any restriction fails, \(H/H''\) is infinite.
Consequently every
\[
                  T=\alpha+\beta a+\gamma b,\qquad
                   \alpha\beta\gamma\ne0
\]
with complex coefficients is injective in the regular representation, with the finite lower bound of [C1495](Yin_C_A1495_v1.md#statement) on the ordinary logarithmic determinant.
In particular the bound is nonnegative for nonzero Gaussian integer coefficients.
The same tests work in an arbitrary ambient discrete group containing \(H\).
Passing all tests provides no existence assertion for the group, the relations or a nontrivial kernel.

## Argument

### Word length and changes of marking

Use capitals for inverses and write the identity colour as \(0\).
The word of a proper cyclic string is cyclically reduced after the zero colours are deleted.
Two successive letters with opposite case cannot be inverse because they come from consecutive nonzero colours without a zero between them.
Two successive letters of the same case require a single intervening zero.
Conversely these insertions recover the cyclic string and its starting part from a cyclically reduced reading.
Thus for nonempty \(w\) the perimeter is
\[
       p(w)=\operatorname{length}(w)+
                \#\{\text{cyclic neighbouring letters with equal case}\}.
\]
It is invariant under rotation and inversion.
The sign is well defined, including the signs on the deleted zero colours.
A proper power identity forces its root to be an identity by torsion-freeness.
The perimeter of a power is the exponent times the perimeter of its cyclically reduced root.

For girth four or six the complete [short tables](Yin_C_A0009_v4.md#every-four--or-six-cycle-excludes-a-nonzero-kernel) give a cyclic or commuting pair, a common square, a cyclic normalizer or a label coincidence.
For a common square \(x^2=y^2\), conjugation by \(y\) inverts \(xy^{-1}\).
The normalizer argument below excludes each nondegenerate case under finite metabelianization.
Thus \(d\ge8\).
All identities at perimeter at most twelve are now nonpowers.
The finite table check below gives multiplicity \(n\) for each nonpower class of perimeter \(n=8,10,12\).
Odd rotation of the colour string interchanges the starting parts and preserves closure and sign.

The three basis substitutions
\[
           (a,b)\longmapsto (a^{-1},a^{-1}b),\quad
                           (a^{-1},b^{-1}),\quad (b,a)
\]
generate the changes used in the test on cyclic classes.
The first and last exchange colours with renormalization since common left translation cancels in consecutive pairs.
Inverting the two labels amounts to reading from the opposite part.
Each operation preserves the set of perimeters and carries the signs along with the colours.
A common sign change leaves all even products unchanged.
One can therefore test just four sign assignments with the identity colour positive.

### Two ways to certify an infinite metabelian quotient

Suppose \(H=\langle t,x\rangle\) and \(t x^m t^{-1}=x^q\) with nonzero integers \(m,q\).
If \(x=1\) the group is cyclic.
If \(|m|\ne |q|\) and \(x\ne1\), every group element \(h\) conjugates some nonzero power of \(x\) to another nonzero power.
Indeed the property holds on generators and inverses and composes by taking a common multiple of the middle exponents.
The ratio of output exponent to input exponent is well defined by infinite order and is multiplicative in \(h\).
It gives an infinite abelian image.
For \(m=1\) and \(q=\pm1\), the cyclic subgroup generated by \(x\) is normal and \(H\) itself is metabelian.

The second certificate is
\[
                     a^3,\ b^3,\ (a^{-1}b)^3\in Z(H).
\]
In the quotient by the centre write \(u,v\) for the images of \(a,b\), let \(t=vu\) and \(t_j=u^j t u^{-j}\) with indices modulo three.
Then \(v^3=(u^{-1}v)^3=1\) gives \(t_0t_2t_1=t_2t_0t_1=1\).
Thus the \(t_j\) generate an abelian normal subgroup with cyclic quotient.
It follows that \(H''\) is central.
If \(H/H''\) were finite, the centre would have finite index \(k\).
Choose representatives \(z_i\) for its cosets and write \(h z_i=z_{\pi_h(i)} c_i(h)\) with \(c_i(h)\) central.
Then \(h\mapsto\prod_i c_i(h)\) is a homomorphism to the centre, taking each central element to its \(k\)-th power.
The centre would be infinite since \(H\) is infinite, giving an infinite abelian image, a contradiction.

### Simultaneous tests on identities

Here are the finite steps in [J17](../computations/programs/Yin_J_A0017/main.py).
A rejection must be valid in every torsion-free realization of the identities at the given girth with finite metabelianization.
It is harmless to miss a consequence.
All nonempty lists below contain words which would have to be identities.

1. Generate the nonpower words from the proper cyclic colour strings using [the free-word routine](../computations/programs/Yin_J_A0001/cycles.py).
   Direct enumeration gives \(30,102,335\) nonpowers at \(8,10,12\), respectively.
   The routine checks the counts of strings against \(2^n+2\), and [the table check](../computations/programs/Yin_J_A0017/pairs.py) checks each perimeter and each nonpower multiplicity.
   Precompute the first certificate on \(t=a,\ x=ba^k\) for \(-4\le k\le2\), \(1\le m\le6\), \(1\le |q|\le6\), omitting \(|q|=m>1\).
   Use the nonpower cyclic forms of perimeter at most twenty of these relators and all their images under the three changes of marking, giving 271 forbidden classes.
   The subgroup generated by each such pair is the full group.
   Reject also if the three commutators of \(a^3\) with \(b\), of \(b^3\) with \(a\) and of \((a^{-1}b)^3\) with \(a\) are present.
   The last cube commutes with \(a^{-1}b\) automatically.

2. Apply [products of identities](../computations/programs/Yin_J_A0017/pairs.py) at successive perimeter limits \(12,14,16\).
   Within a stage start with the sorted input and visit each word against earlier words and itself, including words subsequently appended.
   Read each pair in cyclic rotations and inverse rotations.
   Use products with a nonempty cancellation where the words meet and no cancellation at the opposite junction before reduction.
   Freely and cyclically reduce the product and take the primitive root.
   The program can skip a cyclically reduced nonpower already above the limit.
   Ignore empty words and roots above the limit.
   Reject a perimeter below the girth.
   Append new classes in order of perimeter and then lexicographically for each pair, stopping additions at 100 words.
   Every addition is justified by multiplication, conjugacy, inversion and torsion-freeness.
   Use the preceding certificates after each stage.

3. After each stage also use [finite path identifications](../computations/programs/Yin_J_A0017/ball.py) with respective radii \(7,8,9\).
   The names are all paths without immediate reversal of length at most the radius, with a choice of starting part.
   A name represents transport between the two indicated parts, a map on all copies of the group coordinate.
   Equalities concern transports with matching start and end types.
   Every retained identity gives an equality between its two half paths from each cyclic starting position, one read forwards and the other backwards.
   This uses the inverse of chronological transport for the word convention and works for both starting types.

   Merge equal names and propagate equality by adding a common colour at either end whenever the two extensions are available.
   An immediate reversal is deleted.
   Store one available extension per class, side and colour, merging the results of any competing extensions.
   Indeed every map represented by a class has the same transport, so composition on either side preserves all identifications.
   A missing extension makes no assertion.
   Each merge keeps the lesser name in length-first order.
   Two distinct names of length less than \(d/2\) cannot be identified, since the paths would give a nonempty reduced loop of length less than \(d\) after deleting their common return.
   The initial segment of such names has size \(2+6(2^{d/2-1}-1)\).
   Finally follow repeated right extensions by the pair of colours \(0,a\) from the empty path in the first part while available.
   Repeating a class after a positive number of pairs forces a nonzero power of \(a\) to be the identity, also impossible.

### Exhaustion and results

Choose a marking which minimizes the least word of perimeter \(d\) among the changes of marking.
This first word must be the least of its orbit.
Other words of the same perimeter are larger.
No restriction on longer identities is imposed by this choice.

For \(d=8,10\), list possible first words and all possible additional nonpower classes through perimeter twelve.
Remove the forbidden classes and require the first singleton and its pairs with the other candidates to pass.
Try subsets of the additional candidates by increasing indices, testing at each node and discarding a branch only on rejection.
Report a passing list if the forced classes of perimeter at most twelve in the candidate pool are exactly that list.
Still test its extensions even where the list itself is not reported.
An actual complete set through twelve has all its subsets accepted along its branch and cannot lack a forced class.
Hence it must be reported.
The counts by \((N_{10},N_{12})\) are

| Girth | Multiplicities of the passing lists |
| --- | --- |
| \(8\) | One each at \((0,2),(0,6),(1,0),(1,1),(1,2),(2,3),(3,1)\). |
| \(10\) | \(9,26,12,3\) at \((1,0),(1,1),(1,2),(1,3)\), \(8,17,14\) at \((2,0),(2,1),(2,2)\), and \(3,6,2\) at \((3,0),(3,1),(3,3)\). |

At girth eight the first word is always `AAAbb` or `AAbab`, giving the stated relations, and no other perimeter-eight word remains in the same list.
For each sign choice let the set of negative nonidentity colours be \(D\).
Sum \((-1)^{\#\{\text{letters in }D\}}\) by perimeter, counting either case of the letter.
At girth eight the possible pairs \((s_{10},s_{12})\) with \(s_8=-1\) are \((0,1),(0,2),(1,-1),(1,0),(1,1),(2,-1)\).
At girth ten the least \(s_{10}\) is \(-1\), where \(s_{12}\) ranges over \(-1,0,1\).

At girth twelve start in the same way, and try triples, quadruples and fifth words in increasing order.
The preliminary tests on pairs, triples and quadruples use the perimeter-twelve stage with all three path radii.
Apply the full test to each remaining quadruple and its extensions by one larger word.
Any actual list of size at least five would pass on its first five words.
None do, and the complete list of passing quadruples is

```text
AAAAbAbAb AAAbbbb AAbabab ABBBAbAb
AAAAbAbAb AAAbbbb ABBBAbAb ABaBBaBAb
AAAAbAbAb AAbbabb ABBAbbb ABBaBBAb
AAAAbbb AAABaBaB AAbABaBAb AbAbAbbbb
AAAAbbb AAABaBaB ABABAbb AbAbAbbbb
AAABAbAb AAbAAbAB AAbaBBab AAbbaBaB
AAAbaab AABAAbb AABaBAAb AbAbAbbbb
AABABAb AABaBabb AAbAAbAbb ABaBBaBB
AABaBabb AAbAbbAbb AAbbbAbAb ABaBAbab
AABaBabb AAbaBBab ABBBaBaB ABaBBaBB
AAbaBBab AAbbaBaB ABBaBBaB ABaBaBBB
```

This proves the restrictions using finite integer and word operations.
The metabelian quotient conclusion now gives the asserted logarithm and injectivity by [C1495](Yin_C_A1495_v1.md#statement) on the original labels.
Decomposing the ambient regular representation by right cosets preserves the distribution for the canonical trace.

## Current assessment

[Selected decision](#decision-reviewed-short-relations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T21:09 |
| status | open |
| reason | The short relations, finite calculation and logarithmic conclusion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Girth and simultaneous signed cycle tests forcing an infinite metabelian quotient and scalar determinant bounds. |
| argument | [Argument](#argument) | Power conjugation and central cubes, path identifications, exhaustive list checks, marking changes and application to regular operators. |
| dependency | [C9 v4](Yin_C_A0009_v4.md#decision-reviewed-short-cycle-bound) | Girth four and six word tables and the colour convention. |
| dependency | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Injectivity and coefficient bounds for an infinite metabelian quotient. |
| dependency | [J17](../computations/programs/Yin_J_A0017/readme.md) | [Enumeration](../computations/programs/Yin_J_A0017/main.py), [word products](../computations/programs/Yin_J_A0017/pairs.py), [paths](../computations/programs/Yin_J_A0017/ball.py) and the two specified J1 inputs. |

### Decision reviewed-short-relations

| Field | Value |
| --- | --- |
| date | 2026-12-24T21:14 |
| status | proved |
| reason | I accept the proof. The two conjugation tests and the identifications of partial transports exclude only impossible identities under the quotient hypothesis. Independent enumeration agrees on all shortest lists and signed counts. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Girth and simultaneous signed cycle tests forcing an infinite metabelian quotient and scalar determinant bounds. |
| argument | [Argument](#argument) | Power conjugation and central cubes, path identifications, exhaustive list checks, marking changes and application to regular operators. |
| dependency | [C9 v4](Yin_C_A0009_v4.md#decision-reviewed-short-cycle-bound) | Girth four and six word tables and the colour convention. |
| dependency | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Injectivity and coefficient bounds for an infinite metabelian quotient. |
| dependency | [J17](../computations/programs/Yin_J_A0017/readme.md) | [Enumeration](../computations/programs/Yin_J_A0017/main.py), [word products](../computations/programs/Yin_J_A0017/pairs.py), [paths](../computations/programs/Yin_J_A0017/ball.py) and the two specified J1 inputs. |
| review | [R1733](../audits/reviews/Yin_R_A1733_v1.md#finding) | Independent inspection of both group certificates, the two cited interfaces, all three computation branches and the determinant conclusion. |
