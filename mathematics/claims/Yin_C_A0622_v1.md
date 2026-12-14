---
author: Yin
---

# Supports on ordered orbits and a determinant bound for well-ordered chains of convex subgroups

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S31](../strategies/Yin_S_A0031.md#mechanism).
The [cyclic comparison in C572](Yin_C_A0572_v1.md#statement) uses a discrete order on the group acting on the right.
A bounded interval can contain infinitely many degrees when this group is dense in the reals.
The paths used in the comparison satisfy a stronger restriction on their supports.
We prove it for every bi-order on the right and apply [C620](Yin_C_A0620_v1.md#statement) and [C621](Yin_C_A0621_v1.md#statement) when the convex subgroups are well ordered by inclusion.

## Statement

Let \(B,\Gamma\) be bi-ordered groups acting on a totally ordered set \(\Omega\), with \(B\) acting on the left and \(\Gamma\) on the right.
The actions commute and act by order automorphisms.
Assume \(b x\ge x\) for \(b>e\) in \(B\) and that \(\gamma\mapsto x\gamma\) is strictly increasing on \(\Gamma\) for every \(x\in\Omega\).
For a finite set \(P\) of strictly positive elements of \(B\), write \(P^*\) for all finite words on \(P\), including the empty word.
Use the letters in the order of application to a site, and denote the resulting action by \(w x\).
For \(x,y\in\Omega\) put
\[
             A(P,x,y)=\{\gamma\in\Gamma:w x=y\gamma
                                     \text{ for some }w\in P^*\}.     \tag{1}
\]
The following assertions hold for any subset \(A\) of a finite union of sets (1).

* The set \(A\) is well ordered.
  For every [convex jump](Yin_C_A0525_v1.md#finitely-many-jumps) \(N<L\) in \(\Gamma\) and \(g\in\Gamma\), the image of
  \[
                          g^{-1}(A\cap gL)                            \tag{2}
  \]
  in \(L/N\subseteq\mathbb R\) is finite below, meaning that it meets each interval \((-\infty,t]\) in a finite set.
* If a nontrivial convex \(L\) is the union of its proper convex subgroups, (2) is contained in one proper convex subgroup of \(L\).
* For any decreasing sequence of cosets \(g_nL_n\) of convex subgroups of \(\Gamma\), the intersections \(A\cap g_nL_n\) eventually agree.

In the setting of [C572](Yin_C_A0572_v1.md#statement), use the order induced by \(B\) on \(J_0/H_0\).
Replace the cyclicity alternative at a jump by
\[
           \text{the convex subgroups of }J_0/H_0
                      \text{ are well ordered by inclusion}.          \tag{3}
\]
The other two alternatives and the provisions for finitely generated subgroups and equivariant quotients of \(K\) remain as there.
Then the conclusions of C572 hold.
With the same unnormalized traces, first determinant coefficient and residue ranks we have
\[
  \ell_G(A)\ge\ell_K(c(A)),\qquad
  \mathcal P_G(T)\ge\ell_K(c(A))
              \ge\sum_{p\ \mathrm{prime}}(r-r_p(T))\log p\ge0 .       \tag{4}
\]
The first inequality holds for all full square \(A\) over \(\mathbb C(K)*B\).
The second chain holds for each integral rectangular \(T\) of positive rank \(r\) and every full submatrix \(A\) of size \(r\).
The nonnegative bound includes rank zero and finite extensions.
In applying the proof to a countable group it suffices to have the well-order condition on each \(\Gamma=J_v/H\) used in [C572, (7)](Yin_C_A0572_v1.md#which-classes-the-weight-detects) at a jump treated by (3).

For arbitrary \(\Gamma\) in that construction we also give a sufficient finite matrix test for the same jump comparison.
Use the full crossed series on \(\Gamma\) over the rings \(S'\subset F\) of [C572, (9)](Yin_C_A0572_v1.md#positive-matrices-and-their-reductions).
It suffices that the \(v\)-value of the first coefficient of the Dieudonné determinant be nonnegative for each full square matrix over the smaller ring for which the entries of **both** the matrix and its inverse over the larger ring have supports as in (1), allowing subsets and finite unions.
Here the sites are \(\Omega=B/H_0\).
We do not assert this test for unrestricted \(\Gamma\).

## Argument

### Paths between two classes

Fix a convex subgroup \(L\) of \(\Gamma\).
Group the sites into classes by declaring two sites equivalent if one is between two right \(L\)-translates of the other, endpoints included.
Translating the bounds back proves symmetry and composing bounds proves transitivity.
The classes are convex, and each left translation permutes them in order by commutation with the right action.
The class of \(z\) meets \(z\Gamma\) in exactly \(zL\) by convexity of \(L\).

Every positive letter acts nondecreasingly on classes in the sense that it either fixes the current class or moves it strictly forward.
From a word with prescribed initial and final classes delete every letter which fixes the class at which it is applied.
This leaves the same successive strict transitions.
There are only finitely many possible remaining words.
Indeed, if one is a proper subsequence of another, an extra letter makes a strict advance and subsequent matched letters preserve strict comparisons.
The terminal classes would differ.
Now apply the [finite-alphabet subsequence lemma of C521](Yin_C_A0521_v1.md#word-supports-and-finite-sums).
In particular all paths between the two prescribed classes visit altogether only finitely many classes.
For fixed \(x\), all the endpoints \(w x\) form a well-ordered set, since a strictly descending sequence would contradict the same subsequence lemma even with weak advances.
This proves well-ordering in (1).

To study (2) take the initial class of \(x\) and the terminal class of \(y g\).
Choose one site \(o_C\) in each of the finitely many classes \(C\) visited.
For every possible step \(a:C\to D\), choose bounds
\[
                    o_D h^-\le a o_C\le o_D h^+,\qquad h^\pm\in L.
\]
Use such bounds also for \(x\) and \(y g\) relative to their chosen sites.
If \(L\) is a union as in the second assertion, all the finitely many bounds belong to one proper convex subgroup \(L'\) of \(L\).
They propagate along any word by multiplication, since \(a(o_C h)=(a o_C)h\).
If \(w x=y g l\) with \(l\in L\), bounds for \(w x\) and \(y g\) give lower and upper bounds for \(l\) in \(L'\), hence \(l\in L'\).
This proves the assertion for one set (1), and the convex subgroups form a chain so finitely many sets cause no change.

### Degrees in a jump quotient

Suppose \(N<L\) is a jump and write \(\pi_L:L\to\Lambda=L/N\subseteq\mathbb R\) for the quotient map in additive notation.
If \(\Lambda\) is discrete, well-ordering already gives the assertion because the image of any nonempty (2) is bounded below.
Otherwise \(\Lambda\) is dense, since positive elements arbitrarily close to zero have multiples in every open interval.
For \(z\in C\) set
\[
                p_C(z)=\sup\{\pi_L(h):o_C h\le z,\ h\in L\}.
\]
The class bounds give a finite real number and
\(p_C(z h)=p_C(z)+\pi_L(h)\).
For a step \(a:C\to D\) one has
\[
                         p_D(a z)=p_D(a o_C)+p_C(z).                 \tag{5}
\]
Indeed \(z\) can be bounded on both sides by translates of \(o_C\) with projected degrees arbitrarily close to \(p_C(z)\).
For the upper bound take projected degrees strictly above the supremum.
Apply \(a\), use commutation and take the two bounds for \(p_D\).

A step fixing \(C\) adds the nonnegative number \(p_C(a o_C)\), since \(p_C(o_C)=0\).
For a fixed word of strict transitions the total contribution from those transitions is fixed by (5).
All deleted letters together add a sum of members of a fixed finite set of nonnegative reals.
The distinct sums below any real bound are finite, by bounding the multiplicity of each strictly positive summand.
Subtracting the terminal coordinate \(p_D(y g)\) from \(p_D(w x)\) now gives the claimed finiteness of projected degrees in (2).
This argument also applies when the initial and terminal classes differ.

### Descending chains of cosets

For a collection \(\mathcal W\) of words in a finite positive alphabet consider the following property.
For every initial site \(x\), every decreasing sequence \(L_n\) of convex subgroups and every nested decreasing sequence \(E_n\) of classes for \(L_n\), the sets
\[
                        \{w\in\mathcal W:w x\in E_n\}               \tag{6}
\]
eventually agree.
This property is preserved by finite unions and holds for finite collections of words.

It is preserved by concatenation.
Suppose \(\mathcal U,\mathcal V\) have the property and use first \(u\in\mathcal U\), then \(v\in\mathcal V\).
At level \(n\) consider the classes \(C\) for \(L_n\) which can occur at the intermediate site \(u x\) of a successful path \(v(u x)\in E_n\).
There are only finitely many by the strict transition argument for the combined alphabet.
To each such class assign its nonempty set
\[
                        I_{n,C}=\{u\in\mathcal U:u x\in C\}.
\]
Its members admit exactly the same successful suffixes at level \(n\) because each suffix permutes the classes.
The level \(n+1\) classes under consideration lie in unique such classes at level \(n\).
The associated sets are nested along the resulting tree and disjoint for distinct classes at a single level.

Only finitely many distinct sets \(I_{n,C}\) can occur.
In fact, a child with the same set as its parent is its only child.
Contract runs of equal sets, keeping one vertex also for a run which never ends.
The resulting forest has finitely many roots and each vertex has finitely many children, since a first strict change, if it occurs, occurs at a finite level.
If there were infinitely many vertices, one could choose a root and then successive children each with infinitely many descendants.
This would give an infinite sequence of nested classes at increasing levels for which the sets of prefixes strictly decrease, contradicting (6) for \(\mathcal U\).
Each set occurs over an interval of levels, as it cannot reappear after being lost or split.
Thus eventually the family of sets at a level is fixed.
Choose one \(u_I\in I\) in each of these finitely many sets.
The concatenations from \(I\) that work at level \(n\) then use exactly the suffixes \(v\) with \(v(u_I x)\in E_n\).
For each \(I\) these suffixes stabilize by (6) for \(\mathcal V\).
This proves the concatenation assertion.

We prove (6) for \(P^*\) by induction on the size of \(P\), starting with the empty alphabet.
If \(x\) belongs to every \(E_n\), successful words are precisely those using only letters preserving \(E_n\).
Leaving that class would preclude returning.
These subsets of letters decrease, since preserving a smaller class implies preserving its containing class at an earlier level.
They stabilize by finiteness.
Otherwise fix \(k\) with \(x\notin E_k\).
Every successful path at level \(k\) makes at least one strict transition.
For each of the finitely many possible words of strict transitions, all original words giving it are concatenations of the prescribed strict letters with arbitrary words fixing each intervening class, including the first and last classes.
At each such class the alphabet of letters fixing it is proper.
Indeed an adjacent strict letter cannot preserve either of the two classes it connects, since it is a bijection on classes.
The induction hypothesis and concatenation and union assertions apply to the entire collection successful at level \(k\).
This proves (6) since all subsequent tests are on that collection.

Given the cosets in the statement, take \(E_n\) to be the \(L_n\)-class of \(y g_n\).
These classes are nested because the cosets are nested, and \(y\Gamma\cap E_n=y g_n L_n\).
Intersect the endpoints in (6) with \(y\Gamma\) to obtain the third assertion for (1).
All three assertions pass to subsets and finite unions.

### Series for a well-ordered chain

Now suppose the convex subgroups of \(\Gamma\) are well ordered by inclusion.
They are all normal, since conjugation preserves the chain order and every order automorphism of a well-ordered set is the identity.
Use a crossed product over a division ring \(F\) with a unital subring \(S\) and a homomorphism \(v:F^\times\to\mathbb R\) as in [C621](Yin_C_A0621_v1.md#statement).
Thus the automorphisms preserve \(S,v\), the factors are units of \(S\), and \(v\) is nonnegative on the Dieudonné determinants of all square \(S\)-matrices invertible over \(F\).
In particular \(v\) vanishes on the units of \(S\).
Use the full ordered series of [C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) and assign a nonzero series the value of its first coefficient.
This gives a homomorphism by the rule for the first term of a product.

For each convex \(L\) define \(\mathcal E_L,R_L\) to consist of the series on \(L\) over \(F,S\), respectively, whose supports satisfy the first two assertions about (2) inside \(L\), for all convex subgroups there.
These are the restrictions on jump projections and on limit subgroups.
They are unchanged by translations on either side in \(L\) and by order automorphisms of \(L\), since the latter preserve the convex subgroups and induce increasing automorphisms of each jump quotient.
For right translation one can first conjugate and then translate on the left.
Finiteness below is preserved because the group elements of an Archimedean jump quotient are cofinal in the reals.
The restrictions also pass to subsets and finite unions.

We claim that \(\mathcal E_L\) is a division ring, \(R_L\) a subring, and the same matrix inequality holds for the first coefficient on this pair.
Proceed by induction along the chain, starting at the trivial subgroup.
At a nontrivial limit \(L\) the subgroup is the union of its proper convex subgroups, since their union is convex and there is no immediate predecessor.
Each series is supported in one such subgroup by the second restriction with \(g=e\).
Conversely an allowed support in a smaller convex subgroup satisfies the restrictions in \(L\).
For cosets of subgroups inside the smaller group that meet the support one can take the representative inside that group.
For a strictly larger subgroup all the support lies in a single lower subgroup, so any nonempty fiber has constant jump projection or satisfies the limit restriction after translation, enlarging the lower subgroup to include the translating element if needed.
Consequently both rings are directed unions and a finite matrix comes from a single stage.
Invertibility of a square matrix over a larger division ring implies invertibility over its division subring of definition by Gaussian elimination.
This proves the claim at the limit.

If \(N\) immediately precedes \(L\), choose lifts of \(L/N\) and group the series by their cosets of \(N\).
The resulting rings are exactly the crossed series finite below on \(L/N\) over the preceding pair.
Indeed the top projection must be finite below and all lower conditions concern the separate fibers.
Conversely those conditions give a well-ordered support by the order of the cosets and the well-ordering in each fiber.
Grouping products agrees with the crossed multiplication, since only finitely many pairs of projected degrees contribute to each projected coefficient.
Conjugation by a homogeneous lift preserves the preceding pair and its first-coefficient value, by order preservation, invariance of \(S,v\) and the unit factors.
The new factors are homogeneous units of \(R_N\), and the iterated first-coefficient value is the original one.
Thus [C621](Yin_C_A0621_v1.md#statement) gives all three conclusions at this jump.
We use \(\mathcal E=\mathcal E_\Gamma,\ R=R_\Gamma\) below.

### The smaller space of site series

At a jump treated by (3), first work in the countable setting of [C572](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup).
Take \(H=\pi^{-1}H_0,\ J=N_G(H)\) and the simple class being detected there.
The weights defined by restriction in (5) of C572, their detection property (6), the inclusions and finite index in (7), finite support (8) and the localization inequality (9) all precede any need for cyclicity of \(J_v/H\).
In particular they supply \(F=D_H,\ S=S'\) and \(v\) with the required matrix inequality.
The action of \(\Gamma=J_v/H\) uses conjugation by lifts in \(J_v\) and factors in \(H\).
It preserves \(S,v\), with all factors units in \(S\) of value zero.
This group is an ordered subgroup of \(J_0/H_0\).
The well-order property passes to ordered subgroups.
Indeed each nontrivial convex subgroup of an ordered subgroup is the union of the convex subgroups there generated by its positive elements.
Each of these is the intersection with the ambient convex subgroup generated by the same element, by the power bounds in [C525](Yin_C_A0525_v1.md#finitely-many-jumps).
Their union therefore also comes by intersection with an ambient convex subgroup.
The chain of intersections of a well-ordered chain is well ordered.

On the ordered left cosets \(\Omega=G/H=B/H_0\) the left \(B\)-action and right \(\Gamma\)-action have precisely the stated order properties, by convexity and the bi-order on \(B\).
Use the full space \(W\) of site series in [C572](Yin_C_A0572_v1.md#positive-matrices-and-their-reductions), with coefficients in \(F\) on the right of representatives, and \(V\) with coefficients in \(S\).
The right module operations over the full series rings are those in [C525](Yin_C_A0525_v1.md#the-modules-on-ordered-cosets).
Let \(W'\) consist of the series supported in finite unions of sets
\[
                        \{w x\gamma:w\in P^*,\ \gamma\in A\},         \tag{7}
\]
where \(A\) is any allowed support of \(\mathcal E\).
Put \(V'=W'\cap V\).
These sets are well ordered by well-ordering of \(P^*x\) and the ordered product argument of C525.
They are closed under taking the indicated right products in the sense that \(A\) can be replaced by \(A A'\) for another allowed support \(A'\).
Here the product of two allowed support sets is allowed by the same chain induction as for the series rings.
At a limit put both in one smaller subgroup.
At a jump take the sum of the two projections finite below, and in each fiber take the finite union of products of lower supports up to translations and conjugations.
Thus \(W'\) is a right \(\mathcal E\)-space and \(V'\) a right \(R\)-module.

Projection onto any union of right orbits preserves the pair.
At a single orbit \(y\Gamma\), the degrees in a set (7) are \(A(P,x,y)A\).
By the first two assertions and the product property this is an allowed support.
Conversely all allowed series on this orbit occur by taking the empty alphabet in (7).
Consequently the pair restricted to one orbit is precisely \((\mathcal E,R)\) in coordinates at \(y\).
Changing the lifts introduces only the stated actions and unit factors.

A fixed left translation by \(b\in B\) sends (7) into the same form by replacing \(P,x\) with \(bPb^{-1},b x\).
Sitewise linear maps do not enlarge site supports.
A positive path inverse as in [C525](Yin_C_A0525_v1.md#solving-away-the-other-cosets), also when compressed to a union of orbits, only enlarges the finite alphabet by the positive letters used for its strict moves.
The existence of that inverse on the full space and finiteness of the individual coefficient sums are already proved there.
It therefore preserves \(W'\), and preserves the corresponding part of \(V'\) whenever the diagonal inverses are over \(S\).
By the [positive presentations in C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) this also gives the ambient action on \(W'\) of the division ring generated by \(\mathbb C(K)*B\), including the inverses of all its nonzero elements.
In particular its invertible matrices act by ambient isomorphisms.
The matrices over \(\mathbb C(K)*B\) preserve \(V'\) because the site coefficients and representative changes are over \(S\), as in C572.

### Elimination at the exceptional orbits

Consider a positive presentation matrix \(L_+\) as in C572, with nonnegative quotient degrees and invertible constant over \(\mathbb C(K)\).
Its site diagonal \(L_+(sH)\) retains the terms fixing \(sH\) and conjugates by \(s^{-1}\).
The [finite support and inverse test of C572, (8)–(9)](Yin_C_A0572_v1.md#positive-matrices-and-their-reductions) give a finite union \(\mathcal B\) of right orbits outside which these site blocks have inverses over \(S\).
Write \(\mathcal U=\Omega\setminus\mathcal B\) and in that order put
\[
                     L_+=\begin{pmatrix}U&C\\B_1&A_1\end{pmatrix},
               \qquad D=A_1-B_1U^{-1}C .
\]
The compressed inverse on \(\mathcal U\) just described makes \(U\) a pair isomorphism.
Row and column elimination by pair isomorphisms leaves the identity on the first summand and the finite full matrix \(D\) over \(R\) on the second.
Hence [C620, (2)](Yin_C_A0620_v1.md#statement) applies, including when \(\mathcal B\) is empty.

In the order of the individual sites \(D\) has unchanged diagonal blocks and all other moves are strictly forward.
Indeed the correction paths leave an orbit in \(\mathcal B\) for \(\mathcal U\) and return to \(\mathcal B\), with strict moves and no backward step.
Eliminate **one orbit at a time** over \(\mathcal E\), as in the [calculation after (10) of C525](Yin_C_A0525_v1.md#solving-away-the-other-cosets).
A block from an orbit to itself has only nonnegative degrees and has the prescribed invertible site block as its constant.
Following elimination on this constant over \(F\) gives the determinant value of the constant and an inverse over \(\mathcal E\) supported in nonnegative degrees.
In detail, each scalar pivot has invertible constant, so its ordered series inverse has degree \(e\) and reciprocal constant, and the next elimination specializes to the corresponding step over \(F\).
Existence in \(\mathcal E\) follows from the division ring assertion.
The inverse never moves a site backward, so the Schur correction through this orbit between any two other orbits still consists of strict advances.
All remaining site blocks are unchanged.
This proves
\[
           w(L_+)=\sum_{sJ_v\in G/J_v}
                        v(\operatorname{Det}_F L_+(sH)).             \tag{8}
\]
The omitted orbits have value zero, using (9) of C572, and the summands are independent of representatives by \(J_v\)-invariance.
Interleaving of orbits imposes no extra condition.

For each pivot and elementary shear use the [two systems of C572](Yin_C_A0572_v1.md#applying-the-comparison-only-to-the-required-maps).
For a pivot \(x=g a L_+^{-1}b\) they are
\[
                  P_x=L_+,\qquad
                  Q_x=\begin{pmatrix}L_+&b\\-g a&0\end{pmatrix}.
\]
The last row translation by \(g^{-1}\) is a pair isomorphism and gives another positive presentation matrix with invertible constant, since \(ab\ne0\).
Thus (8) gives exactly the difference (11) of C572 by sitewise Schur elimination.
For a shear the full system is block triangular up to permutations with auxiliary diagonal \(L_+\) and external identities, so the difference is zero by C620.
Only the final product of the Schur complements is required to preserve \(V'\), and the original polynomial matrix does so.
Now use (4) of C620 in place of (5) of C571.
This gives (12) of C572 with the same weights and finite support.

The [signed divisor sum of C572](Yin_C_A0572_v1.md#summation-and-the-example) uses just the positive weight on the orbit at the chosen lattice, (7) there and this last inequality.
It therefore gives the same comparison at the jump.
Use [C568](Yin_C_A0568_v1.md#from-the-count-to-the-logarithm) on the jumps covered by the other alternatives and for the telescoping over all jumps.
In passing to a finitely generated subgroup, the smaller group acting trivially on the restricted jump quotient embeds modulo its upper subgroup into \(J_0/H_0\), as in C572.
Thus (3) passes to that subgroup.
The [equivariant quotients and final comparisons in C568](Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel) give the rest of (4), including the integral bound via [C567](Yin_C_A0567_v1.md#statement) and the finite extension assertion.
The weaker countable formulation uses the condition directly for every \(\Gamma\) required in that proof.

### The matrices for arbitrary right actions

We verify the sufficient test in the statement without (3).
Return to the full space \(W,V\) and full ordered series rings in place of \(W',V'\) and \(\mathcal E,R\).
The site elimination giving the determinant calculation in (8) works over these full division coefficients for any \(\Gamma\).
For the comparison we check precisely the finite matrices at which positivity is needed.

Realize each finite coordinate by an orbit, using a separate copy of the site space if necessary.
For a map between finite sums of such spaces and spaces restricted to unions of orbits, consider the support condition
\[
             \operatorname{supp}(f z)\subseteq
                        \bigcup_i P_i^* b_i\operatorname{supp}(z) ,   \tag{9}
\]
where the supports are the unions over the coordinates, \(b_i\in B\) and the finite union and the finite positive alphabets \(P_i\) are fixed for the map.
This condition is closed under sums and composition by conjugation of the alphabets.
In particular, between finite coordinates each matrix entry has support contained in a finite union of (1), by applying (9) to the corresponding unit vector.
The coordinate lifts have no effect on the occupied site.
Orbit projections and insertions, fixed translations, the positive matrices, their full inverses and the indicated compressed inverses all satisfy (9).

In (2) of C620 choose for \(L_+\) the comparison obtained by replacing \(A_1\) by \(I+B_1U^{-1}C\).
This gives a pair isomorphism whose inverse also satisfies (9), by eliminating \(U\).
The difference factors by admissible maps satisfying (9) through the exceptional coordinates, using the projection, \(D-I\) and the insertion.
The fixed row translation for a pivot preserves these assertions.
For the shear systems and then the two combined triangular systems of C620 take the comparisons on the diagonal, leaving the other blocks unchanged.
Finite triangular substitution gives (9) for the systems and their inverses and for the comparisons and their inverses.
The differences retain the stated factorizations by direct sums.
Admissibility of inverses is used only for the pair isomorphisms.

Consider [the finite-rank calculation of C620](Yin_C_A0620_v1.md#finite-rank-differences) using only these choices and comparisons with the same properties.
All ambient isomorphisms encountered there satisfy (9) in both directions, including changes by pair isomorphisms made in the elimination.
For \(I+U_1Z\) with the indicated finite factorization one has
\[
                 (I+ZU_1)^{-1}=I-Z(I+U_1Z)^{-1}U_1 .
\]
Thus both finite matrices in this inverse pair satisfy (9), and the test in the statement suffices wherever (5) of C620 is used for positivity.
The same applies to the inverse comparison of two pair isomorphisms in the independence argument.
The determinant identities on finite-dimensional subspaces there use no positivity.

In [the comparison of C620](Yin_C_A0620_v1.md#the-comparison-of-two-systems), the inverse of the external Schur complement is the bottom right corner of the inverse full system.
Thus it satisfies (9) as well.
The denominator \(I+ZP_0^{-1}U_1\) from \(P-P_0=U_1Z\) has inverse \(I-ZP^{-1}U_1\).
All factors in (8)–(9) of C620 satisfy (9) here, as do the inverses of the ambient isomorphisms there, by the explicit shear formulas.
Consequently in [C620, (6)](Yin_C_A0620_v1.md#one-denominator-for-all-powers) the representation
\[
                         T=I+U_1D_1^{-1}Z
\]
of the resulting admissible automorphism uses maps satisfying (9), including \(D_1^{-1}\) and \(T^{-1}\).
Block sums of denominators are allowed.
For each fixed \(m\ge1\) put \(S_m=\sum_{j=0}^{m-1}T^j\) and \(M_m=Z S_m U_1\).
Then \(T^m=I+U_1D_1^{-1}Z S_m\) gives
\[
            (D_1+M_m)^{-1}
                  =(I-D_1^{-1} Z S_m T^{-m} U_1)D_1^{-1}.
\]
Thus \(D_1+M_m\) and its inverse satisfy (9).
The former has coefficients in the smaller ring by admissibility of the forward maps.
The finite test gives exactly the inequality needed in (7) of C620.
No uniform alphabet as \(m\) varies is required, since the denominator is fixed.
This proves the stated sufficiency and locates the remaining matrix question outside the well-ordered case.

## Current assessment

[Selected decision](#decision-reviewed-ordered-orbit-paths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T15:18 |
| status | open |
| reason | The path supports, the sufficient test with inverse supports and the comparison using the iterated series rings await independent review together with the required matrix comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three support assertions, the extension of (4) under (3), the weaker countable condition and the sufficient matrix test for arbitrary right actions. |
| argument | [Argument](#argument) | Whole argument including (5)–(9), the limit stages, the smaller space of series, the two eliminations and every power in the finite test. |
| dependency | [C521](Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Subsequence comparison for words in a finite alphabet. |
| dependency | [C525](Yin_C_A0525_v1.md#finitely-many-jumps) | Ordered jump quotients and power bounds. |
| dependency | [C525 on the site modules](Yin_C_A0525_v1.md#the-modules-on-ordered-cosets) | Ordered product supports and right module operations. |
| dependency | [C525 on elimination](Yin_C_A0525_v1.md#solving-away-the-other-cosets) | Path inverse, compression and elimination one orbit at a time. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Crossed series, positive presentations and integral bound using residue ranks. |
| dependency | [C568](Yin_C_A0568_v1.md#statement) | Other jump alternatives, telescoping, restriction to subgroups, equivariant quotients and final determinant bounds. |
| dependency | [C572](Yin_C_A0572_v1.md#argument) | Restriction weights and localization through (9), site blocks, systems for the pivots and shears, and the final signed divisor sum. |
| dependency | [C620](Yin_C_A0620_v1.md#statement) | Finite matrix comparison, powers with a fixed denominator and the product of Schur complements. |
| dependency | [C621](Yin_C_A0621_v1.md#statement) | Positivity for crossed series finite below on an ordered subgroup of the reals at each successor stage. |

### Decision reviewed-ordered-orbit-paths

| Field | Value |
| --- | --- |
| date | 2026-12-14T15:39 |
| status | proved |
| reason | The finite strict paths control the real degrees and the nested intersections. The two positive assertions of C621 used in the proof hold under (1), as in v2. The support restriction persists through every power needed in the separate matrix test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three support assertions, the extension of (4) under (3), the weaker countable condition and the sufficient matrix test for arbitrary right actions. |
| argument | [Argument](#argument) | Whole argument including (5)–(9), the limit stages, the smaller space of series, the two eliminations and every power in the finite test. |
| dependency | [C521](Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Subsequence comparison for words in a finite alphabet. |
| dependency | [C525](Yin_C_A0525_v1.md#finitely-many-jumps) | Ordered jump quotients and power bounds. |
| dependency | [C525 on the site modules](Yin_C_A0525_v1.md#the-modules-on-ordered-cosets) | Ordered product supports and right module operations. |
| dependency | [C525 on elimination](Yin_C_A0525_v1.md#solving-away-the-other-cosets) | Path inverse, compression and elimination one orbit at a time. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Crossed series, positive presentations and integral bound using residue ranks. |
| dependency | [C568](Yin_C_A0568_v1.md#statement) | Other jump alternatives, telescoping, restriction to subgroups, equivariant quotients and final determinant bounds. |
| dependency | [C572](Yin_C_A0572_v1.md#argument) | Restriction weights and localization through (9), site blocks, systems for the pivots and shears, and the final signed divisor sum. |
| dependency | [C620](Yin_C_A0620_v1.md#statement) | Finite matrix comparison, powers with a fixed denominator and the product of Schur complements. |
| dependency | [C621 v2](Yin_C_A0621_v2.md#statement) | Positive case 2 under (1), unchanged from the use of v1 in the argument and checked for both versions by R572. No use of the unrestricted descent in v1. |
| review | [Independent finding R572](../audits/reviews/Yin_R_A0572_v1.md#finding) | All path assertions, the determinant comparison in (4), the subgroup and approximation provisions, and the finite matrix test on both supports. The review includes the exact positive case of C621 v2. |
