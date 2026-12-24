---
author: Yin
---

# Four long paths meeting a signed graph at the critical norm

A negative square can join four rays at norm \(3/\sqrt2\).
There are precisely two other ways of joining four long paths under the separation hypothesis below.
Their ordinary matrices have three or four orthogonal columns, all of squared length three.
For three paths the attachment points need not determine the graph, but they are always within two steps of one center.

I obtained the classification on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [the three-arm estimate of C1761](Yin_C_A1761_v1.md#an-extra-coordinate-of-the-image) with signs retained at every further neighbor.

This version replaces the contact argument in [the first version](Yin_C_A1774_v1.md#all-additions-to-the-square), keeping the originally minimized tree fixed.

## Statement

Put \(s=2^{-1/2}\) and \(\lambda=3s\).
Let \(K\) be a nonempty finite connected simple bipartite graph.
At \(p\ge3\) specified vertices of \(K\), allowing repetitions, attach one path of length \(h\) per specification, otherwise disjoint from one another and from \(K\).
Call the vertices of attachment ports and the added paths leads.
Give each edge of this graph \(X\) a sign and let \(A\) be its real symmetric signed adjacency matrix.

Assume that each port has degree at least three in \(X\), that \(K\) contains no simple path of \(h-20\) consecutive vertices of degree two in \(X\), and that
\[
                        \|A\|^2\le 9/2+2^{-h}.
\]
For \(h\ge40\), any three specified leads lie in an induced tree consisting of three paths from a center in \(K\) to their tips.
The paths meet only at the center.
Each port on its own path is at most two edges from the center.

For all sufficiently large \(h\) one has \(p\le4\).
When \(p=4\), up to permutations, reversing the sides and switching signs at vertices, \(K\) is one of the following graphs, specified by its matrix from columns to rows.
\[
 \begin{split}
   H&=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
      \qquad
   D=\begin{pmatrix}
          1& 1& 1\\
          1&-1& 0\\
          1& 0&-1\\
          0& 1&-1
      \end{pmatrix},
      \qquad
   W=\left[D\ \ \begin{pmatrix}0\\1\\-1\\1\end{pmatrix}\right].
                                                               \tag{1}
 \end{split}
\]
For \(H\) the ports are all four vertices, each once.
For \(D,W\) the ports are all four rows, each once.
All three graphs with infinite leads have norm exactly \(\lambda\).

## Argument

### Short paths to three ports

Minimize the number of edges in a connected subgraph containing the three chosen tips.
It is a tree with just these leaves, hence has a unique center of degree three and three arms, each of length at least \(h\).
It is induced.
A chord within an arm shortens that arm.
A chord between two arms allows one to replace the longer of the two intervening segments to the center by the chord, saving an edge at least since a triangle is impossible.

Consider a vertex outside the tree with two or more neighbors on it.
Two on the same arm, counting the center there, must be two apart by the same shortening argument and bipartiteness.
For contacts on different arms at positive depths one may replace the segment from the deeper contact to the center by the two edges through the outside vertex.
Hence both depths are at most two.
In particular, at depth \(j\ge3\), an extra neighbor has either just this contact or a second on the same arm at depth \(j\pm2\).

Switch signs to make the tree positive, and use the vector of values \(s^j\) at depth \(j\), zero elsewhere.
Its squared norm is below four.
By [C1761 (3)](Yin_C_A1761_v1.md#an-extra-coordinate-of-the-image), summing the three tip losses with their own lengths, its image inside the tree has squared norm at most \(9\cdot 2^{-h}\) short of \(\lambda^2\) times the squared input norm.
Each extra neighbor at depth \(3\le j\le h-8\) would therefore give a contradiction, as the squared image coordinate there is at least \(s^{2j}/4>13\cdot2^{-h}\).
If the port had depth at least three, its degree would first force that depth to exceed \(h-8\).
Then depths \(3,\dots,h-8\) on the arm give too many consecutive degree-two vertices inside \(K\).
This proves the assertion for three leads.

### Passing to four infinite rays

For now take exactly four leads.
If the classification fails for arbitrarily large lengths, fix a sequence of failures with \(h\to\infty\).
All four ports have mutual distances at most four by the preceding result.
Root at the first port and pass to a subsequence on which each fixed ball stabilizes, retaining all port specifications, signs and the distinction between the leads and \(K\).
This is possible since every degree is at most four by the norm bound.
We get a connected graph with four distinguished infinite rays and norm at most \(\lambda\), by testing finitely supported vectors.
The part left after removing the open rays is still connected, since no simple path between its vertices needs to enter a ray.

The first three rays belong to a three-arm tree as above, minimal up to their tips at any sufficiently large equal truncation of the rays.
Indeed its portion before the rays is bounded and may be retained on a subsequence, and any shorter connecting tree in the limit would work in the finite graphs.
On this tree switch signs to positive.
The vector of the preceding test on the whole tree belongs to \(\ell^2\) and has image equal to \(\lambda\) times itself inside the tree.
Consequently every outside vertex has zero image coordinate.
Together with the two-contact argument this leaves exactly three possible sets of contacts for an outside neighbor, up to permuting the arms.

* Two points at depth one on distinct arms.
* Two points at depth two on distinct arms.
* The center and two points at depth two on distinct arms.

Indeed the contacts have the same depth parity.
Two on one arm alone cannot cancel, three equal moduli cannot cancel, and a center value of one needs precisely two of modulus \(1/2\) among the three available at depth two.

Take a shortest connection from the fourth port to the tree, then use the fourth ray.
The fourth port cannot be on the tree since then the first edge of its ray gives a single contact.
Write \(z\) for the neighbor just outside the tree on this connection.
From \(z\) onwards we have a chordless ray with no further contacts to the tree by minimality.
Denote by \(a,b\) the two arms involved in the contacts.

For the last two possibilities the tree and \(z\), with the ray from \(z\) left out, can be written with three rays on the rows of
\[
        M=[\, (1,1,0)^{\mathsf T}\quad (1,0,1)^{\mathsf T}
                         \quad m\,],
\quad m=(0,1,-1)^{\mathsf T}\ \text{or}\ (1,-1,-1)^{\mathsf T}.
\]
The rows are the center and the two depth-two contacts.
The columns are the depth-one vertices on \(a,b\) and \(z\).
The signs follow from cancellation.
In each case \(v=(1,1,0)^{\mathsf T}\) or \(v=(1,0,0)^{\mathsf T}\), respectively, satisfies \(MM^{\mathsf T}v=3v\) and \(m^{\mathsf T}v\ne0\).
Use \(v\) on the rows, \(M^{\mathsf T}v/\lambda\) on the columns and geometric continuation of ratio \(s\) on each row ray after switching.
This is a \(\lambda\)-eigenvector on that subgraph since \(\lambda(\lambda-s)=3\).
Its zero extension has nonzero image at the first new vertex of the ray from \(z\), which is impossible.

Thus the first possibility holds.
The center, two depth-one contacts and \(z\) form a negative square with a ray at each vertex.
The four rays here may still start inside the old \(K\).

### All additions to the square

Write \(c_0,c_1,c_2,c_3\) for the cyclically ordered square vertices and \(r_j\) for the first point on the ray at \(c_j\).
Use positive signs on the rays and the matrix \(H\) in (1) with rows \(c_0,c_2\) and columns \(c_1,c_3\).
Place the original center at \(c_0\) and \(z\) at \(c_2\).
Every point at depth \(j\ge0\) along the fourth ray from \(c_2\) has distance \(j+1\) from the original tree.
Indeed this holds up to the fourth port by the shortest connection, and from there by the attached ray.

In testing any extra neighbor, first suppose its only contacts are on that fourth ray, possibly including \(c_2\).
It has at most two contacts, two apart in the case of two, by the distance just proved and bipartiteness.
In the ray eigenvectors below the fourth ray can have nonzero value throughout, varying geometrically, so cancellation is impossible.
If the extra neighbor meets the original tree, any contact on the fourth ray is therefore at depth at most one by the same distance formula.
On the original tree we already know that all contacts have depth at most two from the original center.
This allows the four square vertices, the four first points and possibly the second point on the ray at \(c_0\).

The square with rays has a two-dimensional space of eigenvectors at \(\lambda\).
Use arbitrary values \(x,y\) at \(c_0,c_2\), the values \(s(x+y),s(x-y)\) at \(c_1,c_3\), and ratio \(s\) outwards.
This solves the equations, and any such eigenvector has to decay with this ratio on the rays.
Every extra neighbor must give zero against both vectors.
The additional second point on the ray at \(c_0\) has form \(x/2\).
If used, it would have to cancel with a signed selection among \(x,y,(x+y)/2,(x-y)/2\) by bipartiteness.
The coefficient of \(y\) requires both half forms or neither, leaving an integer coefficient of \(x\) before the \(x/2\) term.
So this second point is impossible.
By bipartiteness, after relabeling and switching, the possible contacts are \(c_0,c_2,r_1,r_3\).
The corresponding forms are \(x,y,(x+y)/2,(x-y)/2\).
A signed dependence with coefficients in \(\{0,\pm1\}\) uses exactly one square vertex and both first ray points.
Call the added vertex \(w_i\) if its square contact is \(c_i\).
There is at most one for each \(i\) by the degree bound.

If any occurs, take \(w_0\) and switch it to have contacts \(+1,-1,-1\) at \(c_0,r_1,r_3\).
We now have \(D\) with row rays, using rows \(c_0,c_2,r_1,r_3\) and columns \(c_1,c_3,w_0\).
Since \(D^{\mathsf T}D=3I\), each column as row values, with column values \(D^{\mathsf T}v/\lambda\) and geometric continuation, gives a \(\lambda\)-eigenvector.
For the third column the values at \(c_1,c_3,r_0,r_2,w_0\) are \(0,0,s,0,2s\).
Neither \(w_1\) nor \(w_3\) is possible.
Even with an edge to \(w_0\) the contact at \(r_0\) cannot be canceled.
The possible \(w_2\) gives the last column of \(W\) after switching.
It cannot meet \(w_0\) by bipartiteness.

No other vertex can attach.
Indeed a neighbor outside the new graph with no contact to the square or its original rays could now meet only the new columns.
For \(D\) or \(W\) their values are independently variable in the displayed construction because \(W^{\mathsf T} W=3I\) as well.
Hence the required zero image would be impossible.
This exhausts the connected limit.
Each original port, having degree at least three, must be the beginning of its final ray, since on the open ray the degree is two and an original lead contains no branching.
The limiting core is finite.
Stabilization of a ball containing that core and all its neighbors therefore forces exactly the claimed core in the original sequence, a contradiction.

For more than four leads retain four, shortening all others to single edges and including those edges in the core.
The degrees of the old core vertices are unchanged and the new leaves create no run of degree-two vertices.
The norm cannot increase by compression.
But no listed core has a leaf, excluding this possibility.

Finally the asserted norms on infinite rays follow by eliminating each ray in \(\lambda I-A\).
The open ray has norm at most two by the triangle inequality for the shift and its adjoint.
Its resolvent on the first coordinate equals \(s\) by geometric continuation.
For \(H\) the remaining form is \((\lambda-s)I\) minus the square adjacency, positive semidefinite with kernel since both singular values equal \(\sqrt2\).
For \(D,W\) the row diagonal is \(\lambda-s\) and the column diagonal \(\lambda\), so positivity with kernel follows from their squared column norms and orthogonality.
Bipartiteness gives the two-sided norm bound and the eigenvectors above give equality.

## Current assessment

[Selected decision](#decision-reviewed-four-ports)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T21:35 |
| status | open |
| reason | The proof with the original tree held fixed awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three nearby ports, the upper bound four, the complete list for four ports and the infinite norms. |
| argument | [Argument](#argument) | Minimal trees, one shortest connection to the fourth ray, the second point test and all possible attachments to the negative square. |
| dependency | [C1761](Yin_C_A1761_v1.md#decision-reviewed-branching-bound) | Squared norm estimate on a three-arm tree, with the three lengths used separately. |

### Decision reviewed-four-ports

| Field | Value |
| --- | --- |
| date | 2026-12-24T21:38 |
| status | proved |
| reason | I accept the classification after checking the fourth ray distance, the two independent forms and the additional half coefficient against R1736. The threshold for four ports is qualitative. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three nearby ports, the upper bound four, the complete list for four ports and the infinite norms. |
| argument | [Argument](#argument) | Minimal trees, one shortest connection to the fourth ray, the second point test and all possible attachments to the negative square. |
| dependency | [C1761](Yin_C_A1761_v1.md#decision-reviewed-branching-bound) | Squared norm estimate on a three-arm tree, with the three lengths used separately. |
| review | [R1736](../audits/reviews/Yin_R_A1736_v1.md#finding) | Independent inspection of the entire second version including all examples and the C1761 estimate. |
