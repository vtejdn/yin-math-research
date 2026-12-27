---
author: Yin
---

# Lifting solutions made of boundedly many powers of short words

A long power of a short period may have arbitrarily large length compared with the girth parameter in the matching law.
Nevertheless, in a fixed system of equations we can lift **all** the solutions built from a bounded number of such powers and connecting words of bounded length divided by the girth parameter.
The exponent bound is entirely removed.
The same proof gives a word metric estimate on simultaneous conjugation which will be used to change the metric on the group.

I obtained the proof for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
For the comparison with universal sentences see [Kharlampovich and Sklinos](../audits/literature/KS24b/Yin_U001.md#ks24b-u001).
Their density assumption is not made here.
The intended use is for homomorphisms of bounded displacement in a modified metric, in the sense of [Groves and Hull](../audits/literature/GH19/Yin_U001.md#gh19-u001).
The results below do not assume any shortening theorem.

## Statement

Use the [original matching law of C2106](Yin_C_A2106_v1.md#the-original-matching-law), with \(\pi:F\to G\), signed letters \(T\), and girth parameter \(L=\lfloor c_0\log n\rfloor\).
Use the word lengths \(|w|\) in \(F\) and \(|g|_G\) in \(G\) from \(T\) and \(\pi(T)\).
On the vertices of the Cayley graph write
\[
                        d(x,y)=|x^{-1}y|_G/L .
\]
An ordinary geodesic means a word geodesic for these generators.
Distances to sets use vertices.

There is a fixed \(\eta>0\) for which we use the following periods.
Take each nonempty cyclically reduced word \(a\in F\) of length at most \(\eta L\) which is not a proper power in \(F\).
Put \(b=\pi(a)\), and let
\[
      Q=x\langle b\rangle,\qquad P_Q=x\langle b\rangle x^{-1}      \tag{1}
\]
for every \(x\in G\).
Here \(P_Q\) is the stabilizer of \(Q\) under left translation.

The following assertions hold with probability tending to one.
Every bound on a number of terms, size of an equation system or distance parameter in these assertions is fixed before sampling.
All constants are independent of \(n\), the actual words and the solutions.

1. For each fixed \(M\ge1\) there is \(B_M\) such that, if \(d(x,y)>B_M\), all the group elements \(g\) with
   \[
                    d(x,gx)\le M,\qquad d(y,gy)\le M              \tag{2}
   \]
   commute pairwise.
   Every finite subset of this set generates a cyclic group.
2. In (1) the group \(P_Q\) is maximal cyclic, equal to the centralizer of any of its nonidentity elements and equal to its normalizer.
   There is a common \(E\ge1\) such that every ordinary geodesic between points in \(Q\) lies in its \(E\)-neighborhood, and
   \[
              d(y,Q)\le d(y,gy)+E\qquad (1\ne g\in P_Q).           \tag{3}
   \]
   Also, for some \(\nu>0\), if a nonidentity \(g\) has
   \[
             \ell_d(g)=\lim_{k\to\infty}|g^k|_G/(kL)\le\nu,       \tag{4}
   \]
   then it belongs to some \(P_Q\).
3. Fix a finite system of group equations without coefficients and an integer \(m\ge1\).
   Every solution in \(G\) for which each variable is a product of at most \(m\) elements from
   \[
       \{g:|g|_G\le L\}\ \cup\
                  \{\pi(a)^k:a\text{ a period},\ k\in\mathbb Z\}   \tag{5}
   \]
   has a lift to a solution in \(F\).
   Thus there is one lift per variable, projecting to the **given** element of \(G\).
   This still holds if the condition on the variables is imposed only after a common conjugation.

We use only the ordinary free group geometry, [C2115](Yin_C_A2115_v1.md#statement) for substitutions in bounded systems, the two-generator case of [C2116](Yin_C_A2116_v1.md#statement) and [C2118](Yin_C_A2118_v1.md#statement), and the underlying estimates on relation lengths and thinness.

## Argument

### Bounded displacement at two endpoints

Take the events of [C2114](Yin_C_A2114_v1.md#a-uniform-scale-for-thinness) and [C2118](Yin_C_A2118_v1.md#statement), including those used in their proofs.
Thus ordinary geodesic triangles are \(D\)-thin in \(d\) for a fixed \(D\ge1\).
Every pair generates a free group.
A commuting pair generates a cyclic group, including the trivial case, by freeness.
A finite pairwise commuting set therefore generates a cyclic group, by adjoining one element at a time to a generator for the preceding ones.

Suppose two noncommuting elements \(g_1,g_2\) satisfy (2).
Each of them moves every vertex of an ordinary geodesic \([x,y]\) by at most \(M'=3M+4D\).
Indeed the quadrilateral with this side, its translate and the two end connectors is \(2D\)-thin by a diagonal.
A point near an end connector is within \(M+2D\) of the corresponding original endpoint and the estimate follows by the triangle inequality.
A point within \(2D\) of the translated side has parameter differing by at most \(M+2D\) from the nearby point's translated parameter.

Take a point \(y'\) on \([x,y]\) at distance \(R\) from \(x\), for a large fixed integer \(R\), assuming \(d(x,y)\ge R\).
Use the two [simultaneous conjugacy equations of C2118 (6)](Yin_C_A2118_v1.md#two-simultaneous-conjugacy-equations), with \(z\) a word from \(x\) to \(y'\) and
\[
            z a_i z^{-1}=b_i,\qquad
            a_i=(y')^{-1}g_i y',\quad b_i=x^{-1}g_i x
                     \quad(i=1,2)
\]
in \(G\).
Choose shortest words for \(a_i,b_i\), selecting only these four words for the length estimate.
Their lifts \(A_i,B_i\) in \(F\) have total length at most \(K L\) for a fixed \(K=K_0(4M'+1)\) independent of \(R\).
There is a common lift \(Z\) of \(z\) with \(ZA_iZ^{-1}=B_i\).
The translation axes of the two \(A_i\)'s in the free tree are each within \(KL\) of \(1\) and \(Z^{-1}\), by the displacement formula for the two pairs.
They cannot overlap in length greater than \(4KL+2\).
Indeed on such an overlap there is a vertex with room to translate in either order by the two elements, whose products would agree there, forcing commutation.
The interior of \([1,Z^{-1}]\) after removing \(KL\) at each end must lie in both axes whenever nonempty, by the unique paths in the tree.
Thus \(|Z|\le 6KL+2\), contradicting \(|\pi Z|_G=RL\) when \(R>6K+2\).
Take \(B_M=R\).
Only after choosing \(R\) do we impose the high probability event for these systems.
The lower bound on the shortest reduced relation from [C2106](Yin_C_A2106_v1.md#two-conclusions) will also be imposed.

### Cyclic orbits

Take \(\eta\le1\) smaller than the radius constant for the short section in C2118 and smaller than the shortest relation constant.
We may decrease it further below.
In particular \(b=\pi(a)\ne1\) for each period.
If \(b=u^j\) in \(G\) with \(|j|>1\), the section on \(\langle u\rangle\) would give \(a=\sigma(u)^j\), a contradiction.
For any element commuting with \(b^k\), \(k\ne0\), its group with \(b\) is free and the centralizer of \(b^k\) in that free group is cyclic.
Indeed it preserves the translation axis acting by translations, faithfully since a vertex stabilizer in the free tree is trivial.
Thus the element belongs to \(\langle b\rangle\) by the power exclusion.
A normalizer of the cyclic group also lies in it, since the free group generated by \(b\) and the normalizer element has no reflection of that axis.
Such a reflection would have square fixing a vertex, hence square trivial.
Conjugation proves the assertion for \(P_Q\).

Use [C2118 (2), (4) and (7)](Yin_C_A2118_v1.md#choosing-the-conjugator-to-obtain-the-given-subgroup) on the convex hull of \(\langle a\rangle\) in the free tree.
By the literal requirement of the section this hull is its axis and has the tree distance bound of (4) there with one common constant.
Its image, translated by \(x\), is at distance at most \(\eta\) from \(Q\) and contains \(Q\).
Thus the [geodesic estimate following (5) there](Yin_C_A2118_v1.md#geodesics-near-tree-arcs) gives the neighborhood assertion.
More precisely ordinary chords of the orbit and images of the corresponding tree arcs are within a fixed distance of each other in both directions.
For (3) translate the entire configuration by \(y^{-1}\) and use (7) there at the initial point of a shortest segment to the translated image of the axis.
The acting element is \(y^{-1}gy\), nonidentity in the subgroup preserving that image given by \(y^{-1}P_Q y\).
The bound for distance to this image gives (3) upon adding \(\eta\).
Only the fixed conjugacy system bound of that proof for the common tree constant is needed.

The limit in (4) exists by subadditivity.
For the section on \(\langle g\rangle\) write \(\sigma(g)=r c r^{-1}\) in reduced form with \(c\) cyclically reduced.
Then \(|c|\le C L\ell_d(g)\) by applying C2118 (1) to powers and dividing by the exponent.
For \(\nu=\eta/C\), a shortest word of which \(c\) is a positive power is a period whenever (4) holds.
Indeed if a cyclically reduced nontrivial word is a power, cyclic reduction of the base shows that the root is itself cyclically reduced and the repetitions have no cancellation.
Thus \(g\) belongs to the subgroup in (1) for \(x=\pi(r)\) and that period.

### Conjugating two periods along a short connector

We first detail the use of (2) to relate two occurrences of periods.
Let \(a,c\) be periods.
Write their images in \(G\) as \(\bar a,\bar c\), with bars on words in this proof only denoting the quotient map.
Suppose
\[
                        [\bar a,z\bar c z^{-1}]=1,\qquad
                                 |z|_G\le M L                         \tag{6}
\]
for a fixed \(M\).
Then there are a word \(r\) of length at most \(|a|\), a sign \(\epsilon\) and an integer \(j\) such that
\[
              r c r^{-1}=a^\epsilon\ \text{in }F,\qquad
                           z=\bar a^j \bar r\ \text{in } G.          \tag{7}
\]

Here and below we use the following elementary preprocessing for C2115.
In equations consisting of boundedly many pieces, each a reduced string interval or a literal language piece with either sign, first reduce each side at the level of actual letters.
Keep the equality of the reduced sides and append equations between the cancelled intervals, with the appropriate inversions.
This costs boundedly many pieces.
Indeed compare successive pieces at their common end in the current reduced stack and cancel the largest possible interval there.
Every positive cancellation empties an interval on one side or terminates the insertion of the new piece, so there are at most twice as many positive cancellations as old pieces.
Every resulting piece is still a permitted subinterval.
The additional equations have reduced sides and preserve all original names.
The sum of lengths is unchanged counting cancelled occurrences in the new equations.
After substitution these equations restore the original equalities by free cancellation.

Apply this to (6), naming each of the three words just once and using a geodesic representative of \(z\).
Use [C2115](Yin_C_A2115_v1.md#statement) with the empty language and \(B=1,\theta=1/2\), decreasing \(\eta\) once so that \(2\eta\) is at most the allowed protection fraction.
Keep all of \(a,c\) literally.
The bounds on the length and number of pieces are fixed for each \(M\), whereas \(\eta\) is independent of \(M\).
This gives a lift \(Z\) of \(z\) satisfying \([a,ZcZ^{-1}]=1\) in \(F\).
Both elements are nontrivial and neither is a proper power.
The axis argument gives \(ZcZ^{-1}=a^\epsilon\).
Since \(c\) is cyclically reduced, \(Z\) itself is on the axis of \(a\).
Translating by an integral power of \(a\) gives a vertex \(r\) of distance at most \(|a|\) from the identity.
This proves (7).

### Reducing the number of powers

Write each variable as a specified product from (5), using one common spelling at all occurrences, reversing it with signs for an inverse.
The resulting equations are finite products equal to the identity.
The number of factors is bounded in terms of the system and \(m\).
Regard the period bases and the connecting words as named words for substitution.
We may introduce additional named words during the construction.

For a product equal to the identity, make an ordinary geodesic polygon in the Cayley graph, one side for each factor.
A power factor \(\bar a^k\) has endpoints in a translate of \(\langle\bar a\rangle\), its associated orbit.
All vertices of its side lie within \(E\) of that orbit.
A connecting word has length \(O(L)\), or bounded length in \(d\).
Suppose the polygon has at most \(s\) sides and all connecting words have \(d\)-length at most \(s\), for a fixed sufficiently large \(s\).
There is a constant \(R_s\ge s\) such that if some side has \(d\)-length greater than \(R_s\), then two **different** power sides have associated orbits whose acting subgroups commute, and there are points of the two orbits at bounded \(d\)-distance from one another.

Indeed by triangulation each vertex of a side is within \(D_s\) of another side for a fixed \(D_s\), for instance \((s+2)D\), including digons by a degenerate triangle.
A one-sided polygon has length zero.
For two power sides take points of the first side within \(D_s\) of the second.
The two conjugated period elements move these points by at most \(M_s=2(E+D_s)+1\), by approximation on their respective orbits.
If this set has diameter greater than \(B_{M_s}\), the two elements commute by (2), and we have the two orbit points within \(2E+D_s\).
If no such pair exists, cover the long side by these sets and the portions near the connecting sides, of diameter at most \(s+2D_s\) each.
Since the side is geodesic with mesh \(1/L\), at most \(s\) such sets of bounded diameter cannot cover more than a bounded total length.
This gives \(R_s\).

In the long case cyclically rotate the equation and translate the polygon so the two selected powers occur as
\[
                    \bar a^k U\bar c^l V=1.                        \tag{8}
\]
Here \(U,V\) denote the products on the intervening sides, also used to denote their actual values.
The first orbit is \(\langle\bar a\rangle\), and the second is \(\bar a^k U\langle\bar c\rangle\).
Thus the near pair of orbit points yields
\[
             U=\bar a^p z\bar c^q,\qquad |z|_G\le(2E+D_s)L
\]
for integers \(p,q\).
Commutation of the two conjugated period elements implies (6) for this \(z\), by cancelling powers of \(\bar a,\bar c\).
Use (7) to write \(U=\bar a^t\bar r\) for an integer \(t\).
Introduce a name for \(r\) and impose three equations, writing the names as words,
\[
       r c r^{-1} a^{-\epsilon}=1,\qquad
       U r^{-1} a^{-t}=1,\qquad
       a^{k+t+\epsilon l}r V=1 .                                   \tag{9}
\]
These hold on the actual values.
In any group they imply the original equation in the names, by substituting for \(U\) and conjugating \(c^l\).
In particular the literal equality in (7) need not be preserved by any independent choice of later lifts.
We keep it as an equation throughout.

Set aside the first equation of (9) as an equation of bounded ordinary length divided by \(L\), without long powers.
Each of the other two has fewer power factors than (8), counting the new power once.
Repeat on them as needed, treating \(r\) as a connecting word.
The total number of equations, factors and new names stays bounded in terms of the original system and \(m\), by the strictly decreasing number of powers on each branch of this binary recursion.
Hence \(s\) can be fixed in advance large enough for the entire argument, independent of the actual exponents and the lengths of the periods.
A polygon with no long side has \(|k||a|\le C R_s L\) for every power \(\bar a^k\), by the cyclic short section of C2118 applied to this subgroup and the absence of cancellation in \(a^k\).
This gives bounded total expanded length divided by \(L\) in the final equations.

### One substitution for the whole final system

Bounded expanded length does not alone give a bounded number of pieces if very short words are repeated.
Let \(q\) bound the number of period names and choose a small fixed \(\xi>0\), allowed to depend on this bound.
For periods with \(|a|>\xi L\) the remaining exponents have bounded absolute value.
Thus expand these powers as boundedly many uses of the same named string.
For those with \(|a|\le\xi L\), require their letters to remain literal at every occurrence and use each entire nonempty power as a single **language piece**.
The same applies to their occurrences in the first equations in (9).

To justify this choice, for each possible list of the latter periods take the union of the languages of all immersed stretches on their labelled circles.
Include both directions and any number of turns.
At length \(h\) there are at most \(2q\xi L\) possible words per language, with a bound \(O_q(L)\) sufficient here.
Each has weight at most \(\rho^{\lfloor h/2\rfloor-1}\), since two successive turns of weight one are impossible in [C2106](Yin_C_A2106_v1.md#the-original-matching-law) and every other turn costs at most \(\rho=129/16513\).
This gives C2115 (1) with \(B=2\) and a fixed \(\sqrt\rho<\theta<1\) for large \(L\).
The number of possible lists is at most \((1+\xi L)^q 16516^{q\xi L}\).
Take \(\xi\) small enough to fit the allowed positive exponential rate.
The language of an empty list is empty.
The piece count after expanding the other periods is now fixed, possibly depending on \(\xi\), which is allowed in C2115.

After the preprocessing for cancellations, apply C2115 once to this entire system with no selected length needed.
For the small literal periods use their original words.
The other names receive a common substitution preserving each original group value.
All the bounded equations hold freely after this substitution, so working backwards through (9) gives free solutions to all initial equations.
Reading the original products with the new lifts of the names gives the prescribed images for every variable.
Finally a common conjugation may be undone with any lift of the conjugating element, since there are no coefficients in the initial equations.
All uses of the high probability events have fixed parameters after the choices above.
This proves the assertion, allowing arbitrarily many repetitions inside the original powers.

The change of distance to be tested next is to allow a unit step for each element of (5).
A uniform hyperbolicity constant for that metric would not alone imply uniform acylindricity.
In particular the unmodified distance \(d\) allows many powers of one letter to move two distant vertices on its axis by at most one.

## Current assessment

[Selected decision](#decision-reviewed-short-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:36 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pairwise commutation (2), the orbit, period and small translation assertions (1)–(4) and lifting all solutions built from (5), even after conjugacy. |
| argument | [Argument](#argument) | All displacement estimates and parameter choices, simultaneous equations and interval preprocessing, (6)–(9), the recursion and literal treatment of arbitrarily many repetitions. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | The matching law, turn bounds and shortest reduced relation length. |
| dependency | [C2114](Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Uniform thinness of geodesic triangles on the original scale. |
| dependency | [C2115](Yin_C_A2115_v1.md#decision-reviewed-literal-paths) | Joint substitution with protected letters and fixed path languages, with constants independent of the piece and length parameters. |
| dependency | [C2116](Yin_C_A2116_v1.md#decision-reviewed-free-subgroups) | Simultaneous freeness of two-generator groups. |
| dependency | [C2118](Yin_C_A2118_v1.md#decision-reviewed-short-sections) | Sections, bounds on convex hulls and chords, the nearest point argument (7) for uniform tree constants and simultaneous conjugacy equations. |
| support | [KS24b U001](../audits/literature/KS24b/Yin_U001.md#ks24b-u001) | Comparison with lifting specified solutions in a different random group model. |
| support | [GH19 U001](../audits/literature/GH19/Yin_U001.md#gh19-u001) | The meaning of bounded displacement and the additional uniformity required for Theorem B. No application of that theorem here. |

### Decision reviewed-short-powers

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:40 |
| status | proved |
| reason | I accept the proof including the two-endpoint test, uniform cyclic estimates and simultaneous lifting with no exponent bound. The factor count and the system are fixed before sampling. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pairwise commutation (2), the orbit, period and small translation assertions (1)–(4) and lifting all solutions built from (5), even after conjugacy. |
| argument | [Argument](#argument) | All displacement estimates and parameter choices, simultaneous equations and interval preprocessing, (6)–(9), the recursion and literal treatment of arbitrarily many repetitions. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | The matching law, turn bounds and shortest reduced relation length. |
| dependency | [C2114](Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Uniform thinness of geodesic triangles on the original scale. |
| dependency | [C2115](Yin_C_A2115_v1.md#decision-reviewed-literal-paths) | Joint substitution with protected letters and fixed path languages, with constants independent of the piece and length parameters. |
| dependency | [C2116](Yin_C_A2116_v1.md#decision-reviewed-free-subgroups) | Simultaneous freeness of two-generator groups. |
| dependency | [C2118](Yin_C_A2118_v1.md#decision-reviewed-short-sections) | Sections, bounds on convex hulls and chords, the nearest point argument (7) for uniform tree constants and simultaneous conjugacy equations. |
| support | [KS24b U001](../audits/literature/KS24b/Yin_U001.md#ks24b-u001) | Comparison with lifting specified solutions in a different random group model. |
| support | [GH19 U001](../audits/literature/GH19/Yin_U001.md#gh19-u001) | The meaning of bounded displacement and the additional uniformity required for Theorem B. No application of that theorem here. |
| review | [R2092](../audits/reviews/Yin_R_A2092_v1.md#finding) | Independent review of all statements and proofs, including all terminal equations with shared names and the dependence of constants. |
