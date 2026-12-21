---
author: Yin
---
# Places of division rings and vertical dimensions of graphs

In the [graph spectrum](Yin_C_A1111_v1.md#graph-families) of a division ring, testing the vertical dimensions of scalars can recover a place of the division ring.
One ordinary law on its residue division ring then determines all the graphs, including those of rectangular matrices.
This describes a family of faces.
Even extreme points need not belong to these faces.

I developed this result for Yin on 21 December 2026 UTC to compare ordinary and boundary observations in [A0003](../tasks/Yin_T_A0003_v3.md#contract) using [A0009](../tasks/Yin_T_A0009_v2.md#contract).

## Statement

### Places and graph laws

Let \(E\) be a complex division ring with involution restricting to conjugation on the central scalars.
Use [C1111](Yin_C_A1111_v1.md#graph-families), with \(v(X)\) the vertical dimension of the graph assigned to \(X\) and \(h(X)\) its horizontal dimension.
Thus a graph law assigns projections \(\pi_X\) of summed trace \(n\) to matrices of width \(n\), subject to
\[
           G_X^*K G_Y=0\ \Longrightarrow\ \pi_X K\pi_Y=0,\qquad
           G_X=\binom{I_n}{X},
\]
for complex matrices \(K\).
Use the topology of joint moments of the projection entries.
An ordinary law means a unital \(*\)-representation by affiliated operators in a finite von Neumann algebra with a faithful normal tracial state, considered up to joint law.

There is a bijection
\[
 \boxed{
 \begin{array}{c}
    \text{graph laws on }E\text{ with }v(a)\in\{0,1\}
                \text{ for every }a\in E
 \end{array}
 \quad\longleftrightarrow\quad
 \begin{array}{c}
    \text{total } *\text{-subrings }O\subseteq E
                      \text{ containing }\mathbb C,\\
    \text{with an ordinary law on }\bar E=O/\mathfrak m .
 \end{array}}                                                       \tag{1}
\]
Total means \(a\in O\) or \(a^{-1}\in O\) for each nonzero \(a\).
The ideal \(\mathfrak m\) consists of the nonunits of \(O\).
We use the place with finite values \(a\mapsto\bar a\) on \(O\) and value \(\infty\) on its complement.
No invariance of \(O\) under conjugation by \(E^\times\) is assumed.

In the direction from the graph law the formulas are
\[
           O=\{a:v(a)=0\},\qquad \mathfrak m=\{a:h(a)=1\}.
\]
For each fixed \(O\) this correspondence is an affine homeomorphism of its face with the ordinary laws on \(\bar E\), in the graph topology.
For a matrix \(X\in M_{m,n}(E)\) choose any \(T\in\mathrm{GL}_n(E)\) for which
\[
          W=G_X T=\binom{A}{B}
\]
has entries in \(O\) and contains the rows of \(I_n\).
Such \(T\) always exist.
The assigned graph is the image of \(\bar W\) in the given law and
\[
                v(X)=n-\operatorname{rk}_{\bar E}\bar A,\qquad
                h(X)=n-\operatorname{rk}_{\bar E}\bar B.              \tag{2}
\]
In particular both dimensions are integers for every matrix.
Here and below the size-zero cases use the empty identity.

### A limit outside the faces

Let \(F\) be a free group on \(g\ge2\) generators, with \(g\) finite, and let \(E=D_F\) be the actual division closure of \(\mathbb C F\) for its regular trace.
**Every** tracial law of \(g\) unitaries extends to a graph law on \(E\) in the closure of the ordinary laws on \(E\).

Take the first two unitaries in the normalized trace of \(M_2(\mathbb C)\) to be
\[
                 u=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
                 \qquad
                 w=\begin{pmatrix}0&1\\1&0\end{pmatrix}
\]
and take any remaining ones to be the identity.
In every graph extension
\[
                             v((u-1)^{-1})=1/2.                      \tag{3}
\]
Here the expression inside \(v\) uses the group letter in \(E\).
This fiber contains an extreme point of the whole graph spectrum.
No member of the fiber is a barycenter of a probability of laws from (1), even though some member is a limit of such laws.

## Argument

### Reading the finite part

In any graph law on a complex unital \(*\)-algebra, the scalars with \(v(a)=0\) form a unital complex \(*\)-subalgebra, where scalars here means matrices of size one.
Indeed a scalar constant has its ordinary graph by the scalar incidence rule.
For any finite set of elements with zero vertical dimension, restrict to the \(*\)-algebra it generates.
The [generator test of C1111](Yin_C_A1111_v1.md#vertical-and-horizontal-parts) identifies the restriction with an ordinary law.
This proves closure under the operations and gives the ordinary representation on the whole finite part.

Now assume the scalar hypothesis of (1).
For \(a\ne0\), exchanging the input and output gives the graph of \(a^{-1}\).
If \(v(a)=1\), the graph is precisely the vertical axis by faithfulness and the trace condition.
Thus the inverse has the zero value.
If \(a\in O\) is nonzero and \(a^{-1}\notin O\), the same reasoning shows that \(a\) has value zero.
If both lie in \(O\), the two values are inverse to each other.
Consequently \(O\) is total and the kernel of its ordinary representation is exactly its set of nonunits, also the elements with \(h(a)=1\).
The quotient is a division ring with its indicated law.

Conversely, for any total \(O\), the product of two elements of \(O\) can be a unit only if both are units, by taking one-sided inverses inside \(E\).
For nonzero nonunits \(a,b\), either \(a^{-1}b\in O\) or \(b^{-1}a\in O\).
Factoring \(a+b\) on the left by \(a\) or \(b\) proves closure under addition.
The nonunits therefore form a two-sided \(*\)-ideal and the quotient is a division ring.

### Reducing all graphs

Given a full column matrix over \(E\), in its first column choose a nonzero entry \(a\) such that \(b a^{-1}\in O\) for every entry \(b\) of that column.
This is possible since the comparison on nonzero entries is total and transitive.
Multiply the column on the right by \(a^{-1}\), clear its pivot row in all other columns and apply induction to the remaining rectangle.
The first column still has entries in \(O\).
Clear its entries in the new pivot rows by the other normalized columns, using only coefficients from \(O\).
This gives the required \(W\).

If \(W'=W L\) is a second choice, selecting the identity rows of \(W\) shows that \(L\) has entries in \(O\).
The reverse selection gives the same for \(L^{-1}\).
Reduction therefore preserves the column image independently of the choice.
In an ordinary representation of \(\bar E\), work on columns of affiliated operators and use the range projections of these images.
The identity rows give trace \(n\) and an algebraic left inverse.
All ranks over \(\bar E\) agree with the summed tracial ranks, by elimination to a rectangular identity with zeros, using only invertible row and column operations.
This proves (2) by projecting the column image onto the respective coordinate spaces.
If \(G_X^* K G_Y=0\), the same relation holds on the normalized columns and passes to their reductions.
It follows for their range projections by taking supports, as required.

For \(X\) over \(O\) the choice \(T=I_n\) recovers the ordinary law pulled back along the quotient.
For \(a\notin O\) use the column \([a^{-1};1]\), whose reduction is vertical.
This gives a graph law with exactly the specified finite part and kernel.
For uniqueness, permute the identity rows of \(W\) to the top, giving \(G_Z\) for a matrix \(Z\) over \(O\).
This row permutation carries the assigned graph for \(X\) onto that for \(Z\) by [scalar incidence in both directions](Yin_C_A1111_v1.md#reading-a-graph-family), since the columns differ by an invertible right change of basis.
Thus every graph is recovered by the formula.
The same coordinate permutations prove continuity and affineness for fixed \(O\) in all joint moments, with the inverse given by choosing lifts of residue matrices.
The vertical dimension at each scalar is affine, being the mass of one point of the measure in [C1111 (3)](Yin_C_A1111_v1.md#vertical-and-horizontal-parts).
Prescribing a value of zero or one at each scalar therefore specifies a face.

### Perturbing any unitary law

Let \(u_1,\ldots,u_g\) be an arbitrary unitary tuple generating a finite tracial von Neumann algebra \(M\).
In a tracial free product adjoin free Haar unitaries \(z_j\), free from \(M\).
For \(0<\epsilon<1\) set
\[
           w_j=\exp(\mathrm i\epsilon\operatorname{Re}z_j),\qquad
           u_j^{(\epsilon)}=u_j w_j.
\]
The \(w_j\) are free from each other and \(M\), and their laws are atomless since every level on the circle has Haar measure zero.
By [C1008](Yin_C_A1008_v1.md#data-and-comparison) the ranks at the \(w_j\) on the coproduct of \(L^0(M)\) with the free group algebra are the greatest among all normalized Sylvester matrix ranks agreeing on the coefficient algebra.
Here all the incident subalgebras are the scalars.
The same greatest rank holds at the \(z_j\).
This rank is unchanged by the automorphism multiplying each formal unitary on the left by the corresponding \(u_j\), since the automorphism fixes the coefficient algebra and permutes the competing ranks.
On group matrices, the tuple \(u_j^{(\epsilon)}\) therefore has exactly the free group ranks.

Those ranks are integers by [C977](Yin_C_A0977_v1.md#greatest-rank-with-the-coefficient-algebra-fixed) with scalar coefficients.
Consequently \(D_F\) is a division ring and the perturbed evaluation extends to it.
Indeed each nonzero scalar has rank one and hence an affiliated inverse.
In adjoining such inverses a matrix with the new expressions has rank equal to that of a larger matrix over the previous ring minus the size of an invertible pivot, by [Schur elimination](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison).
This preserves integrality and agreement at each step, including the zero tests needed for well-definedness.
These unital extensions preserve the involution by uniqueness.

Take a graph cluster law on \(D_F\) as \(\epsilon\downarrow0\), using [compactness in C1111](Yin_C_A1111_v1.md#graph-families).
Its group restriction is the prescribed law since the generators converge in norm.
Indeed for each polynomial matrix the formula for the ordinary graph uses just sums, products, adjoints and inversion of an operator bounded below by the identity.
This proves the extension assertion.

### A closed face with a fractional vertical dimension

Every graph law on \(D_F\) is ordinary on the group letters.
For a unitary letter the equality of squared input and output lengths holds on its graph by the scalar orthogonality identity, so there is no vertical part.
Use the generator test as before.
For the two displayed matrices, the relation \(u^*=u\) and anticommutation with \(w\) give nullity \(1/2\) for \(u-1\), since \(w\) interchanges the two complementary spectral projections.
Coordinate exchange proves (3).

Impose selfadjointness of the first two letters, their anticommutation and equality of the remaining letters to the identity.
These are finitely many closed facial conditions, since each asks for the trace of the square of the absolute value of a polynomial to vanish.
These traces are continuous affine graph observations, using the lower left entry \(u_j/2\) of the graph projection of each unitary.
The relations determine the displayed joint law.
Indeed every word reduces up to sign to one of \(1,u,w,uw\), and conjugating each of the last three by one generator changes its sign.
Thus the fiber is a nonempty compact face.
It contains an extreme point by taking a minimal nonempty closed face using compactness on chains.
If this face contained two points, maximizing a separating real or imaginary moment would give a proper nonempty closed face in it.
Finally a probability giving a barycenter in the fiber must satisfy all the finitely many zero tests almost surely.
This contradicts (3) if it is concentrated on (1).
The ordinary laws used in the perturbation all belong to (1) with \(O=E\).

## Current assessment

[Selected decision](#decision-reviewed-places)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:03 |
| status | open |
| reason | The reduction of arbitrary graph matrices to the residue division ring and the limits with fractional vertical dimension await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bijection, topology, matrix dimensions, perturbation and the face outside the classification. |
| argument | [Argument](#argument) | Reading the finite part, pivot selection, incidence, maximal ranks, extension and the facial tests. |
| dependency | [C1111](Yin_C_A1111_v1.md#decision-reviewed-graphs) | Graph rules, scalar incidence, generator test, inversion, endpoint masses, compactness and joint moments. |
| dependency | [C1008](Yin_C_A1008_v1.md#decision-reviewed-atom-order) | Greatest rank on adjoining a family of freely independent diffuse unitaries over scalar incidences. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Integer free group ranks with scalar coefficients. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Schur elimination with actual inverses. |

### Decision reviewed-places

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:15 |
| status | proved |
| reason | The integral vertical dimensions specify a total subring and its residue law. Reduction by row charts recovers all matrices. The two involutions force fractional vertical dimension on a closed face. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bijection, topology, matrix dimensions, perturbation and the face outside the classification. |
| argument | [Argument](#argument) | Reading the finite part, pivot selection, incidence, maximal ranks, extension and the facial tests. |
| dependency | [C1111](Yin_C_A1111_v1.md#decision-reviewed-graphs) | Graph rules, scalar incidence, generator test, inversion, endpoint masses, compactness and joint moments. |
| dependency | [C1008](Yin_C_A1008_v1.md#decision-reviewed-atom-order) | Greatest rank on adjoining a family of freely independent diffuse unitaries over scalar incidences. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Integer free group ranks with scalar coefficients. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Schur elimination with actual inverses. |
| support | [Hanche-Olsen](../audits/literature/Han04/readme.md#yin) | Attribution for the minimal compact face argument from the proof of Theorem 21. |
| review | [R1075](../audits/reviews/Yin_R_A1075_v1.md#finding) | The complete classification at the stated scalar endpoints and all the free group assertions. |
