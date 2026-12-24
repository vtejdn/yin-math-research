---
author: Yin
---

# Two vertices per layer between the ends of a signed block

In a finite bipartite graph without a cut vertex, put one ray at each of two vertices.
If the signed adjacency has norm strictly below \(3/\sqrt2\), the two ends almost determine the shape of the finite graph.
Apart from a square whose ends are adjacent, every vertex lies on a shortest path between the ends, and each intermediate distance occurs just twice.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It concerns the ordinary graphs between the ports in [C1777](Yin_C_A1777_v1.md#statement).
Eliminating a geodesic line makes every vertex adjacent to the line have the same residual diagonal.

## Statement

Let \(K\) be a finite connected simple bipartite graph with at least three vertices, remaining connected on deleting any one vertex.
Fix distinct vertices \(u,v\) at distance \(m\).
Attach disjoint infinite rays starting there and otherwise disjoint from \(K\).
Let \(A\) be the symmetric adjacency on this enlarged graph with arbitrary signs on the edges.
Put \(s=2^{-1/2}\), \(\lambda=3s\), and assume
\[
                               \|A\|<\lambda .
\]
Then one of the following holds.

* \(m=1\) and \(K\) is a square with product of signs \(-1\).
* \(m\ge2\), every vertex of \(K\) lies on a geodesic from \(u\) to \(v\), and for each \(1\le i<m\) there are exactly two vertices at distance \(i\) from \(u\).
  Edges join consecutive layers, with every vertex in an intermediate layer having neighbors in both adjacent layers.

## Argument

### Eliminating a line

Extend a shortest path from \(u=P_0\) to \(v=P_m\) along the rays, giving a geodesic line \(P\) indexed by the integers.
Switch signs at vertices so its edges are positive.
Every vertex off \(P\) adjacent to \(P\) will be called a contact.
It has at most two neighbors on \(P\), spaced two apart if there are two, by distance and bipartiteness.

Eliminate the line in \((\lambda I-A)/s\).
The remaining finite matrix \(Q\) is positive definite since the original operator is bounded below by a strictly positive constant.
The kernel of the inverse on the line for the unscaled \(\lambda I-A_P\) is \(2s\,s^{|i-j|}\) by the geometric recurrence.
Thus the remaining matrix starts with diagonal three and signed off-diagonal edges of modulus \(\sqrt2\), and we subtract the pairings of line incidence vectors using
\[
                             G_{ij}=2s^{|i-j|}.
\]
Two contacts of a vertex with the line must have opposite signs since otherwise its diagonal becomes negative.
Switching at each contact and writing \(e_i\) for the corresponding line coordinate, the two types of incidence vector are
\[
                 A_i=e_i,\qquad B_i=e_{i-1}-e_{i+1}.
\]
Here \(0\le i\le m\) in the first case and \(1\le i<m\) in the second.
Call \(i\) the center and put \(b=0,1\) for types \(A,B\), respectively.
Each vector has squared \(G\)-norm two.
Thus **each contact has diagonal one** in \(Q\), whereas all vertices farther from \(P\) have diagonal three.

For two contacts \(x,y\) with centers \(i\le j\), put
\[
                      L(x,y)=j-i+b_x+b_y .
\]
This is the maximum distance between their neighbors on \(P\).
For \(i<j\) the absolute value of the subtracted pairing is \(2s^{L(x,y)}\).
Indeed the factors after \(2s^{j-i}\) are one for two single contacts, \(s^{-1}-s=s\) in absolute value for one double contact and \(s^2\) for two double contacts, including \(j-i=1\) by direct evaluation.
Two copies of the same type at the same center are impossible, since they cannot be adjacent by parity and the pairing would be two.
For \(A_i,B_i\) the pairing is zero.

Every off-diagonal entry between contacts has modulus strictly below one.
A direct edge requires \(L\le3\) and \(L\) odd by geodesicity and parity.
Consequently the following restrictions hold.

1. \(A_i,A_{i+1}\) must be adjacent with cancellation giving \(Q_{xy}=0\).
   The resulting square is negative.
2. \(A_i,B_i\) cannot be adjacent.
   The case \(L=2\) is impossible for distinct centers, excluding \(A_i,A_{i+2}\) and \(A_i,B_{i\pm1}\).
3. For \(L=3\) either there is no edge or its sign gives partial cancellation.
   In both cases \(|Q_{xy}|=s\).
   At greater spans the pairing alone gives the entry.

### Paths beyond the contacts

Let \(U\) consist of all vertices farther from \(P\) than the contacts.
Each contact has at most one neighbor in \(U\), since two would give the impossible diagonal \(1-4/3\) on eliminating the two independent neighbors in the corresponding principal matrix.
Following this edge into \(U\), the next vertex has diagonal one after eliminating the contact.
Inductively along the path every pivot is one and there is room for at most one further neighbor in \(U\).
There can be no return to an earlier vertex, since that vertex already used its one forward neighbor.
In particular the components on \(U\) are paths, each met by contacts only at endpoints, counting a single vertex as a path.
Indeed starting at any such meeting gives the same one-forward-neighbor restriction.
Every component is reached by connectedness.
Both ends have contact neighbors, with at least two contacts in total, since \(K\) has minimum degree two.

Take any two distinct contacts \(x,y\) joined through one such path, using \(l\ge2\) edges.
In the principal matrix using these contacts and the intervening vertices, eliminate the interior.
Both diagonals become
\[
 a_l=\frac{s^{2l}}{1-s^{2l}},
 \qquad
 \text{and the off-diagonal changes by }\ \pm b_l,\qquad
 b_l=\frac{s^l}{1-s^{2l}} .
\]
Indeed the successive interior equations are \(f_{j-1}+f_{j+1}=\lambda f_j\) after switching.
The value next to the first endpoint with endpoint values \(c,d\) is
\(( (s-s^{2l-1})c+(s^{l-1}-s^{l+1})d)/(1-s^{2l})\).
Subtract its contribution with multiplier \(1/s\) from the first equation.
Positive definiteness now gives
\[
       \frac{s^l}{1+s^l}<|Q_{xy}|<\frac{s^l}{1-s^l}.               \tag{1}
\]
A direct edge as well would require odd \(l\ge3\), when the upper bound is less than \(s\) and a zero entry also fails.
Contacts at the same center are excluded by (1).
Thus \(|Q_{xy}|=2s^L\), where \(L=L(x,y)\).
Geodesicity and parity give \(L\le l+2\) with the same parity as \(l\).
For \(L\le l\) the upper bound in (1) fails since \(s^l\le1/2\).
We obtain
\[
                              L=l+2 .                              \tag{2}
\]

No component on \(U\) can meet three contacts.
Otherwise among three such contacts either all meet the same endpoint or two meet one endpoint and the other meets the far endpoint.
Their three spans would be \(4,4,4\) or \(4,L,L\) with \(L\ge4\) by (2).
For three centers in increasing order the sum of the two consecutive spans minus the outer span equals twice the middle \(b\), at most two, a contradiction.

### Where another contact can lie

Use the word link for each path in (2) and for each direct edge between contacts with span three.
Each is a replacement for a part of \(P\) of the same length after including the two outer incidences.
If the centers are \(i<j\), it joins \(P_{i-b_x}\) to \(P_{j+b_y}\).
Its off-line vertices occupy successive levels
\[
                            [i+1-b_x,j-1+b_y]                      \tag{3}
\]
of distance from \(u\) on this geodesic.
The only other edges between contacts are the forced edges between consecutive single contacts.

No third contact has center strictly between \(i,j\).
For a direct link between \(A_i,A_{i+3}\) a single contact there would have a forbidden separation two and a double one a forbidden separation one from a single.
Between \(A_i,B_{i+2}\) either type at \(i+1\) is forbidden, and the reverse order is identical.
Two double contacts of span three have consecutive centers.

For a link of length \(l\ge2\) eliminate its interior as above, retaining any third contact \(w\).
The entries from \(w\) to \(x,y\) stay unchanged, as the interior meets no other contact.
Both must have modulus less than
\[
                  \sqrt{a_l}=\frac{s^l}{\sqrt{1-s^{2l}}}
                                      <s^{l-1}\le s .
\]
Thus at distinct centers each of its spans to the ends must be at least \(l+2=L\), unless the corresponding entry is zero from consecutive single contacts.
Indeed for spans between three and \(L-1\) the modulus is \(2s^{\mathrm{span}}\ge s^{l-1}\).
If the center were strictly between, both spans would be less than \(L\).
Equality for either one would require a double contact next to a single at the other end, forbidden above.
Two zero entries would force singles two apart.
This proves the exclusion.

Also a double contact at the end of a link cannot have a single contact at that same center.
For links of length at least two the single would have span \(L-1\ge3\) to the far end, again impossible.
For span three use the separation rules directly.
This allows the other possibility of a double contact at the center of a single end of a link.

A single contact cannot belong to two links.
Two on the same side would have to end at the same center by the interior exclusion, then at the same contact by the preceding paragraph.
A direct link and a path through \(U\) cannot have the same endpoints, and each contact has at most one neighbor in \(U\).
Two on opposite sides give a shortcut of two edges, by joining the replacements at the single contact instead of going to the line and back.
For a double contact there is at most one link on each side by the same uniqueness argument.

### Counting the layers

The contacts of type \(B_i\) already lie on geodesics at level \(i\), by replacing \(P_i\) in the original geodesic.
Each remaining single contact that is not on a link must be paired with a neighboring single contact, by minimum degree two.
Consecutive singles form disjoint pairs, since three in succession are impossible.
Consider \(A_i,A_{i+1}\).
There are no double contacts at either center.
A link using \(A_i\) must come from the left and one using \(A_{i+1}\) must go to the right by the interior exclusion and the fact their direct edge has span one.
Both cannot happen, since the two single contacts would then be adjacent at levels \(i-1\) and \(i+2\).
If just the left link occurs, extend its geodesic replacement from \(A_i\) through \(A_{i+1}\) to \(P_{i+1}\).
It has the same length as going from \(A_i\) through \(P_i\) to \(P_{i+1}\), giving the extra vertex \(A_{i+1}\) at level \(i\).
The right link similarly puts \(A_i\) at level \(i+1\).

If neither occurs, the two vertices and \(P_i,P_{i+1}\) form a negative square with no other incident edges at the two off-line vertices.
No link can go past the pair by the interior exclusion.
No other contact meets \(P_i\) or \(P_{i+1}\) by the separation rules, and no contact joins the line strictly to the left of the pair to the part strictly to the right.
Thus \(P_i\) would be a cut vertex for \(i>0\), and \(P_{i+1}\) would be one for \(i+1<m\).
We obtain exactly the stated square when this case occurs.

Otherwise all vertices lie on geodesics.
For clarity we count the off-line vertices at any given level.
In (3) the open intervals between the link centers are disjoint by interior exclusion and uniqueness at given centers.
At an end center, (3) includes the level just when that end is a double contact, and then the vertex is that very contact, even if it is shared by two links.
An isolated double contact or one at the center of a single end can only contribute at its own center, outside the interiors and at no double end of another link.
The extras from consecutive single pairs are at the center of the linked single, which has no double contact there, is not interior to any link, and belongs to only one pair.
Consequently at most one vertex off \(P\) occurs at each intermediate level.
At least one must occur since a unique vertex at an intermediate distance would separate \(u\) and \(v\).
Vertices at levels zero and \(m\) are the two ends alone, so in this case \(m\ge2\) by the size of \(K\).
Consecutive levels are the only possible neighbors by distance and bipartiteness, and each required neighbor exists by the geodesic property.

## Current assessment

[Selected decision](#decision-reviewed-two-layers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T21:55 |
| status | open |
| reason | The shape assertion and the contact and path restrictions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A strictly subcritical signed block with two rays is an adjacent negative square or has exactly two vertices in each intermediate distance layer. |
| argument | [Argument](#argument) | Elimination of the geodesic line, positivity on paths beyond it, exclusion between the alternative geodesics and counting all vertices. |
| support | [C1777](Yin_C_A1777_v1.md#statement) | Motivation for the ordinary graph question only. |

### Decision reviewed-two-layers

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:00 |
| status | proved |
| reason | I accept the proof after checking the strict contact inequalities, exclusions on paths beyond the line and the count through a pair of consecutive single contacts against R1740. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A strictly subcritical signed block with two rays is an adjacent negative square or has exactly two vertices in each intermediate distance layer. |
| argument | [Argument](#argument) | Elimination of the geodesic line, positivity on paths beyond it, exclusion between the alternative geodesics and counting all vertices. |
| support | [C1777](Yin_C_A1777_v1.md#statement) | Motivation for the ordinary graph question only. |
| review | [R1740](../audits/reviews/Yin_R_A1740_v1.md#finding) | Independent inspection of the full statement and proof, including the square and all uses of strict positivity. |
