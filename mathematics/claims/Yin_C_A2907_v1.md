---
author: Yin
---

# Two inverse pairs with a first negative relation of length seven

On 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I examined the last length left by [C2906](Yin_C_A2906_v1.md#positivity).
The full form on the ball of radius four uses both positive and negative returns.
Only one marking up to changes of generators can still require a nonamenable calculation.

## Statement

Let \(a,b\) represent two distinct nonidentity inverse pairs in a torsion-free discrete group \(G\).
Write \(K=\langle a,b\rangle\) and suppose that
\[
 X=3-\alpha(a+a^{-1})-\beta(b+b^{-1})\ge0,\qquad
 \alpha,\beta\in\{1,-1\}
\]
in the left regular representation.
Use the signs \(\alpha,\beta\) on the respective inverse pairs and multiply them along words.
Suppose that the shortest negative relation has length seven.

If \(K\) is nonamenable, then both signs are negative and, up to exchanging or inverting the generators,
\[
                     a^5=b^5=(ab)^2 .                                \tag{1}
\]
In this case the nonempty cyclically reduced relations through length nine consist exactly of
\[
         aba b^{-4},\qquad a^4 b^{-1}a^{-1}b^{-1},\qquad
                      (ab)^2(ba)^{-2}                                 \tag{2}
\]
and their rotations and inverses.

Consequently outside this possibility the omitted-zero logarithm satisfies
\[
 \mathcal P_G(X)\ \ge\ \tfrac12 h(r),\qquad
 r=\tau_G(\mathbf 1_{(0,\infty)}(X)),\qquad
 h(r)=-r\log r-(1-r)\log(1-r),                                        \tag{3}
\]
with \(0\log 0=0\).
No injectivity hypothesis is needed.
The implication to amenability for four of the central cases below uses the following more general fact.
With both signs negative, \(a^4=b^{\pm3}\) and \((ab)^3=b^3\) force amenability of \(K\) under positivity of \(X\), without a restriction on shorter relations.

## Argument

Work in \(K\) by decomposition over its right cosets, preserving positivity and the spectral measure at the identity.
By [C2906](Yin_C_A2906_v1.md#when-a-shorter-relation-occurs) there is no nonempty freely reduced relation through length five.
In particular \(K\) is nonabelian.
The negative word of length seven is cyclically reduced, since removing an outer inverse pair preserves sign.
Exactly one generator occurs an odd number of times.
Call it \(b\), so that \(\beta=-1\).

### The complete lists

Consider the full list of nonempty cyclically reduced relations through length nine up to rotation and inversion.
A pure power is impossible by torsion-freeness.
A single occurrence of either generator makes it a power of the other.
A proper power makes its shorter root a relation of length at most four.
Thus one needs only nonpowers of lengths six through nine with at least two occurrences of each generator.
In [J23](../computations/programs/Yin_J_A0023/readme.md#reproduction) capitals A and B denote \(a,b\) respectively, with lowercase letters denoting their inverses.
Distinguish a negative class \(x\) of length seven as above.
Use independent inversions of the two generators to choose the least representative of its orbit, leaving the other classes unrestricted.

For any required sublist use the [identifications of C2906](Yin_C_A2906_v1.md#simultaneous-identities) on 4373 names.
In brief, every rotation of each required word and its inverse gives an identification of the initial half with the inverse of the remaining half, using the shorter initial half at odd length.
Propagate equalities by inversion and left and right extensions by single letters wherever stored.
Only actual equalities follow if the requirements hold.
A missing step implies nothing.
Reject a merger of two different classes if their shortest names have lengths summing to less than six, regardless of sign.
The names are indexed by increasing length, and the smaller representative index is always retained.
Also reject a repetition on the successive powers of a generator or a certified return on any of the first 32 powers of one of
\[
                 a^{-1}b^{-1}ab,\qquad a^{-1}b^{-1},\qquad a^{-1}b .
\]
Each return would give a short relation by torsion-freeness.

For fixed \(x\) first discard any other class failing this test together with \(x\), forming a pool of the remaining classes.
Begin with the requirement \(x\).
At a recursion step test the required sublist and return upon rejection.
Otherwise enlarge it by **every** class of the pool that can be read from the identity back to the identity using the retained right extensions.
Call the enlarged list \(C\).
At its first occurrence test \(C\) as a possible *complete* list.
Then recurse on \(C\) with any single member of the pool outside it added, taking all such choices even if the form test on \(C\) failed.

For a true full list \(S\) containing \(x\), no requirement inside \(S\) is rejected and all the forced additions stay in \(S\).
If \(C\subsetneq S\), a member of \(S\setminus C\) provides a next step inside \(S\).
Sizes strictly increase.
Repeated occurrences of the same \(C\) for the same \(x\) have identical tests and extensions, so processing it once suffices.
This proves coverage without assuming a decision procedure for the presented groups.

For each choice of \(\alpha\) first check for a negative class at six.
If none occurs, use all 161 freely reduced words \(s,t\) through length four, including the empty word.
Writing \(\sigma(c)\) for the sign of a letter, take the matrix
\[
 M_{st}=3[st^{-1}=1]-\sum_{c\in\{a,a^{-1},b,b^{-1}\}}
                              \sigma(c)[sct^{-1}=1].                   \tag{4}
\]
For a complete list all these indicators are known by free and cyclic reduction and lookup, because the words have length at most nine.
The form is the pullback of \(X\) to the names under right multiplication, unitarily equivalent to the left action by inverting group elements and using equal signs on inverse letters.
The images of the names need not be distinct.
In particular any negative vector for (4) excludes that complete list and choice of signs.

[The program](../computations/programs/Yin_J_A0023/forms.mjs) constructs the integer upper triangle by adding each term of (4) for the class on which it is present, including the always present empty class.
Elimination on a copy is used to find candidate vectors only.
The program verifies every strict negative value by evaluating the form on a rounded integer vector with arbitrary-precision integers.
It asserts no converse.
The class counts at lengths six through nine are \(54,152,401,1088\).
Of 28 normalized choices for \(x\), 26 pass the single-word test.
There are 344 lists counting the choice of \(x\).
Among the 688 signed choices, four have an earlier negative word and 673 give negative vectors.

### The eleven rows

The output gives these necessary alternatives, showing the first two words in each row.
Both choices in a sign entry give separate rows.

| \(\alpha\) | Distinguished word | Second word |
| --- | --- | --- |
| \(\pm1\) | AABaBaB | AAbabab |
| \(\pm1\) | AABaBab | AAbabaB |
| \(\pm1\) | AABabaB | AAbaBab |
| \(-1\) | AAAABBB | ABABAbb |
| \(-1\) | AAAABBB | ABBAbAb |
| \(-1\) | AABaBaB | AAABBBB |
| \(-1\) | AABaBaB | AAAbbbb |
| \(-1\) | ABAbbbb | AAAAbab |

For the first six put \(x_j=a^j b a^{-j}\).
In the displayed order the pairs of words give
\[
             x_2 x_1^s x_0^t=1,\qquad
             x_2^{-1}x_1^{-s} x_0^{-t}=1,
             \qquad (s,t)=(1,1),(1,-1),(-1,1)
\]
respectively.
Eliminating \(x_2\) makes \(x_0,x_1\) commute.
Since \(\langle x_1,x_2\rangle=\langle x_0,x_1\rangle\) by the first relation, the latter subgroup is abelian and normal with cyclic quotient.
This gives amenability by the [extension argument](Yin_C_A2904_v1.md#short-alternating-relations).

For the next four we obtain, after changes preserving the two negative signs,
\[
                     a^4=b^{\pm3},\qquad (ab)^3=b^3 .                  \tag{5}
\]
Indeed AAAABBB gives \(a^4=b^{-3}\).
ABABAbb gives \((ab)^3=b^3\), and rotating ABBAbAb to AbAbABB gives \((ab^{-1})^3=b^{-3}\), allowing inversion of \(b\).
For AABaBaB one has \((a^{-1}b)^3=a^{-3}\), with \(a^3=b^{\pm4}\) from the second word.
The common power is central, so \((ba^{-1})^3=a^{-3}\) as well.
Use the pair \(b,a^{-1}\).

The last row has exactly one more word, ABABabab, giving precisely (2).
The first two relations say \(aba=b^4\) and \(bab=a^4\), giving (1).

### The central quotient with orders three and four

Suppose now that (5) holds, both signs are negative and \(K\) is nonamenable.
We no longer need any assumption on lengths in \(K\).
Let \(z=b^3\), central and of infinite order.
As in [C2904](Yin_C_A2904_v1.md#applying-the-phase-test), the quotient \(\Lambda=K/\langle z\rangle\) is nonamenable and all its finite subgroups are cyclic.
For the latter assertion the preimage of a subgroup of order \(q\) embeds by the [average lift exponent](Yin_C_A2900_v1.md#truncating-by-the-sum-of-lengths) in \(q^{-1}\mathbb Z\), with \(z\) sent to one.
The kernel of that homomorphism has trivial \(q\)-th powers, so torsion-freeness applies.
Write \(u,v\) for the images of \(b,ab\) in \(\Lambda\).
Both have order three and their subgroups are distinct, since they generate a nonamenable group.

Use the bipartite graph on right cosets of \(\langle u\rangle,\langle v\rangle\), joining the two cosets containing \(g\) by an edge for every \(g\in\Lambda\).
It is simple since the subgroups intersect trivially, is cubic, and has transitive right action on edges.
Following consecutive edges without immediate reversal amounts to left multiplication by nontrivial powers alternately from the two factors.
By [C2904](Yin_C_A2904_v1.md#short-alternating-relations) the girth is at least eight.
The number \(q_8\) of eight-cycles through a fixed edge equals the number of alternating relation words of length eight starting in the \(u\)-factor in product order.
Indeed start at that edge and make the first change at the \(v\)-end, reading the product of successive left multipliers from right to left.
There is just one such traversal per cycle, and the absence of shorter cycles makes every returning word of this kind a cycle.

By the [fourth-step count](Yin_C_A2904_v1.md#coincidences-at-the-fourth-step), at most one class of period eight contributes, with eight readings, and period four is impossible.
The only other possible classes are \((uv)^4,(uv^{-1})^4\), with two readings each.
At least the second occurs since \(vu^{-1}\) is the image of \(a\).
It follows that
\[
                        q_8\in\{2,4,10,12\}.                          \tag{6}
\]

### The form on one part of the graph

Use the [central decomposition](Yin_C_A2873_v1.md#the-central-parameter-and-the-sign-on-the-cube-root) along \(z\) at the character \(z\mapsto -1\).
Positivity passes to this character by continuity on finite vectors.
Let \(U,V\) be the lifts of \(a,b\) acting as signed shifts on \(\ell^2(\Lambda)\).
Then \(U^4=V^3=(UV)^3=-I\).
Put \(H=U+U^{-1}\), so \(H^2=2I\) since \(U^{-2}=-U^2\).
Let \(P,Q\) be the projections for eigenvalue \(-1\) of \(V,UV\) respectively.
Thus
\[
       3P=I-V-V^{-1},\qquad 3Q=I-UV-(UV)^{-1}.
\]
Positivity gives \(4I+H\ge3P\).
The left side is invertible, so \(\|\sqrt3(4I+H)^{-1/2}P\|\le1\) by multiplying the inequality on both sides by the inverse square root and using the adjoint.
Substitution of \((4I+H)^{-1}=(4I-H)/14\) in \(3P(4I+H)^{-1}P\le P\) gives
\[
          2P+3PHP\ge0,\qquad 3PHP=9PQP-3P .                           \tag{7}
\]
The equality follows from \(VP=PV=-P\).

The two ranges have real orthonormal bases indexed by the two parts of the graph.
On each triple a signed cyclic shift with cube \(-I\) has a single \(-1\) eigenvector up to scale, with normalized entries \(\pm1/\sqrt3\).
Hence inner products of the two bases have magnitude \(1/3\) at incidences and vanish elsewhere.
On the \(P\)-part this makes \(3PHP\) the signed adjacency between vertices of graph distance two.
Indeed \(9PQP\) has diagonal three and each adjacent pair at distance two has a unique common neighbor in the other part.
The product of the three adjacency signs around a triangle given by one such neighbor is positive.

Take a root in the \(P\)-part and a vector with value three there and minus the incident adjacency sign at each of its six neighbors at distance two, zero elsewhere.
Among these six there are just the three adjacencies within the triples through the root, since the girth is at least eight.
Its quadratic form in (7) is
\[
                         2(9+6)-36+6=0 .
\]
The operator in (7) must therefore kill the vector.
At a vertex of graph distance four, each path of length four from the root contributes one real sign to the result.
Indeed any incident vertex at distance three has a unique shortest path from the root, and distinct such paths to the given vertex at distance four pass through different vertices at distance two, by the girth bound.
There are at least one and at most three such paths.
Cancellation forces exactly two.

All \(3\cdot2^3=24\) paths of length four without immediate reversal from the root end at distance four.
Each pair with common endpoint gives a simple cycle of length eight, as any extra meeting would give a shorter cycle.
Every cycle of length eight through the root is obtained exactly once from its opposite vertex.
There are therefore twelve cycles through the root.
Counting incidences with its three edges gives \(3q_8=24\), contrary to (6).
This proves the assertion for (5).

### The logarithm and scope

Whenever \(K\) is amenable and \(X\) is injective, (3) follows from the [integral compression bound](Yin_C_A2873_v1.md#an-integer-character-and-the-amenable-case), since \(h(1)=0\).
Otherwise, in the amenable case \(0<r<1\) by faithfulness and the identity coefficient three.
Apply [C2165 v2, (2)](Yin_C_A2165_v2.md#statement) to the countable group \(K\), the scalar \(X\) and the number field \(\mathbb Q\).
There is only one embedding, its regular rank is \(r\), and the index and both nonzero integral minor norms in that bound are at least one.
This proves (3).

For the finite search I used the simultaneous identities in C2906 and the signed local forms of C2877.
The alternating relations and finite subgroup test from C2904 apply directly to the graph used here.
The argument treats the first negative length seven, with no deduction of positivity or realizability from any of the eleven rows.
It leaves the case (1) with (2) for a separate test.

## Current assessment

[Selected decision](#decision-reviewed-seven-lists)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:17 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The remaining marking and full list through nine at first negative length seven, the entropy bound outside that case and the unconditional length scope of (5). |
| argument | [Argument](#argument) | The search for full lists, exact certificates in J23, reduction of all eleven rows, the central fiber and eight-cycle contradiction, and the rank cases in (3). |
| dependency | [J23](../computations/programs/Yin_J_A0023/readme.md#outcome) | All eleven local alternatives from (4) and the finite word restrictions. |
| dependency | [C2906](Yin_C_A2906_v1.md#decision-reviewed-seven) | The absence of shorter relations through five and the validity of path identifications. |
| dependency | [C2904](Yin_C_A2904_v1.md#decision-reviewed-opposite-triangles) | Amenable extensions, alternating relations and counts of length eight for two order-three generators. |
| dependency | [C2900](Yin_C_A2900_v1.md#decision-reviewed-total-length) | Cyclicity by lift exponents for finite subgroups of a central cyclic quotient. |
| dependency | [C2873](Yin_C_A2873_v1.md#decision-reviewed-two-pair-words) | Positive fibers over a central cyclic group and the amenable bound for positive injective operators. |
| dependency | [C2165 v2](Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy) | The entropy lower bound (2) at ranks strictly between zero and one in the rational scalar case. |
| support | [C2877](Yin_C_A2877_v1.md#decision-reviewed-negative-returns) | Precedent for signed tests in the word metric. |

### Decision reviewed-seven-lists

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:25 |
| status | proved |
| reason | The review checks every surviving row, the period and sign argument on the incidence graph and the omitted-zero bound. Its separate integer elimination reproduces all exclusions in the form test. This gives one possible signed return list for the nonamenable case, without a realization claim. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The remaining marking and full list through nine at first negative length seven, the entropy bound outside that case and the unconditional length scope of (5). |
| argument | [Argument](#argument) | The search for full lists, exact certificates in J23, reduction of all eleven rows, the central fiber and eight-cycle contradiction, and the rank cases in (3). |
| dependency | [J23](../computations/programs/Yin_J_A0023/readme.md#outcome) | All eleven local alternatives from (4) and the finite word restrictions. |
| dependency | [C2906](Yin_C_A2906_v1.md#decision-reviewed-seven) | The absence of shorter relations through five and the validity of path identifications. |
| dependency | [C2904](Yin_C_A2904_v1.md#decision-reviewed-opposite-triangles) | Amenable extensions, alternating relations and counts of length eight for two order-three generators. |
| dependency | [C2900](Yin_C_A2900_v1.md#decision-reviewed-total-length) | Cyclicity by lift exponents for finite subgroups of a central cyclic quotient. |
| dependency | [C2873](Yin_C_A2873_v1.md#decision-reviewed-two-pair-words) | Positive fibers over a central cyclic group and the amenable bound for positive injective operators. |
| dependency | [C2165 v2](Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy) | The entropy lower bound (2) at ranks strictly between zero and one in the rational scalar case. |
| support | [C2877](Yin_C_A2877_v1.md#decision-reviewed-negative-returns) | Precedent for signed tests in the word metric. |
| review | [R2897](../audits/reviews/Yin_R_A2897_v1.md#finding) | Independent review of the entire statement and argument including J23, with a second implementation using exact elimination. |
