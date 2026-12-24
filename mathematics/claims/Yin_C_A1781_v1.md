---
author: Yin
---

# Prime factors in the four-term tests near the first signed norm threshold

After removing common factors, only powers of two and three occur in the four coefficients found at norm excess at most \(2^{-\alpha N}\) for \(\alpha>1/3\).
For this conclusion the two ordinary attachments must be tested at the actual norm bound, which permits a small positive excess.
A pair of single contacts two steps apart produces a vector at the critical value with geometric tails on both ends.
Interaction with the two copies of the central square forces a path too long to fit.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [the matching tables of C1777](Yin_C_A1777_v1.md#statement) with [the near-critical two-ray test of C1780](Yin_C_A1780_v1.md#statement).

## Statement

Let \(B\) be an integral group-ring matrix over a torsion-free group, with \(d\) vertices in its bipartite graph of row and column types.
Use left convolution, regular norm, summed trace, rank \(\rho\) and logarithm \(\mathcal P\) omitting zero.
Write \(s=2^{-1/2}\), \(\lambda=3s\).
There is an absolute \(C>0\) such that, if
\[
           t\in\mathbb N,\qquad d\le 6t-C,\qquad
                   \|B\|^2\le9/2+2^{-t},                         \tag{1}
\]
and \(\rho(B)\) is nonintegral or \(\mathcal P(B)<0\), the following holds.

Use the scalar \(T=u+va+wb+zab\) and the two group labels as chosen in [C1777](Yin_C_A1777_v1.md#statement).
Put the coefficients in the table
\[
                      \begin{pmatrix}u&w\\v&z\end{pmatrix}.
\]
It has the form
\[
       g \begin{pmatrix}p_0&0\\0&p_1\end{pmatrix}
            M \begin{pmatrix}q_0&0\\0&q_1\end{pmatrix},
 \qquad
       M=\begin{pmatrix}1&1\\1&-1\end{pmatrix}
                  \quad\text{or}\quad
          \begin{pmatrix}-2&1\\-1&1\end{pmatrix},                  \tag{2}
\]
where \(g\) is a positive integer, \(p_i,q_i\) are nonzero integers with no prime factors other than two and three, and
\[
              \gcd(p_0,p_1)=\gcd(q_0,q_1)=1.
\]
Write \(T_0=T/g\).
Then
\[
 \begin{split}
                  \rho(B)&=j+\rho(T_0)\quad (j\in\mathbb Z_{\ge0}),\\
        \mathcal P(T_0)+\rho(T_0)\log g
              &\le\mathcal P(B)
               \le\mathcal P(T_0)+\rho(T_0)\log g+2d\log3 .
                                                                    \tag{3}
 \end{split}
\]
For \(B\) square injective, \(T_0\) is injective and \(\mathcal P(T_0)+\log g\) equals the logarithm on the noncyclic component.
All four factors \(p_i,q_i\) have moduli at most \(4^{d-4t+2004}\).
The second table in (2) may still contribute a common factor two.
The assertions apply in particular at square size \(N\) for each fixed \(\alpha>1/3\), \(\|B\|\le\lambda+2^{-\alpha N}\) and all sufficiently large \(N\).

## Argument

It suffices to prove the assertions eventually on any sequence as in (1) with \(6t-d\to\infty\), for otherwise we could choose a sequence of failures.
In particular \(t\to\infty\).
Use [C1775](Yin_C_A1775_v1.md#statement) and [C1777](Yin_C_A1777_v1.md#choosing-a-maximal-minor) on the noncyclic block.
The center is the signed square \(H\), with two attached graphs pairing its ports.
For a nonzero maximal commuting minor containing \(H\), the [two matching tables](Yin_C_A1777_v1.md#two-matching-tables-on-the-negative-square) give (2) before removal of any common factors, with ordinary nonzero signed determinants on the two states of each attachment.
It remains to show that for each attachment the absolute ratio of these two factors belongs to
\[
                           \{2^p3^q:p,q\in\mathbb Z\}.              \tag{4}
\]

### The graphs seen between two copies of the square

Put \(h=t-510\).
On each attachment take the initial and final stretches of degree-two vertices given by C1775.
All the vertices of each stretch are present in the selected minor.
Indeed the two states give matchings using and omitting the first edge at the corresponding port.
Along a path with internal degrees two the choice alternates, so a first missing vertex would eliminate one state.
Mark the vertex at distance \(h\) along each stretch and keep the two marked vertices as terminals.
When computing the two factors, remove the preceding paths and the square ports.
Matching along each removed portion is forced, and it keeps the terminal for the remaining determinant in one state and omits it in the other.
Hence the two absolute factors are exactly the two determinants of [C1779](Yin_C_A1779_v1.md#statement) in some order.
The specified balance of the sides follows from their nonvanishing.
Signs or unit group labels on the first edges have already been separated in the two matching tables.

The finite graph of selected internal vertices between the two markings, including those markings, has size at most
\[
                   d-4-4(h-1)=d-4h .
\]
This counts the four square vertices and all four removed stretches on the two attachments.
Work in the connected cover of the noncyclic component on its closed walk group as in C1775.
There is an ordinary copy of this internal graph, with signs, with the two paths of length \(h\) leading to ports on **different** lifted copies of \(H\).
Indeed the label was moved to one square incidence and is nonidentity.
At each of the two squares the first \(h-1\) edges along each other incidence are available disjointly.
All such pieces together give an induced subgraph, because each attachment starts with the disjoint degree-two stretches, all internal labels are trivial and the two square incidences with the chosen copy are its only contacts with squares.
The same is true with any further induced deletions inside the selected finite graph.

Apply the [cut vertex induction of C1779](Yin_C_A1779_v1.md#removing-a-cut-vertex) to these ordinary determinant pairs.
Its factorizations use no norm hypothesis.
In every piece with two terminals the external paths to the two copies of \(H\) remain available, with lengths at least \(h\).
When one of the terminals is now a separating vertex, extend through the discarded side by a shortest path to its terminal, then use its old path.
The resulting paths have no chord or extra contact with the retained piece by the separation.
A deletion of an unused component or a forced matched component leaves the original terminals intact.

Thus in each connected piece \(K\) of size \(n\ge3\) with no cut vertex that is reached by the induction, we have
\[
             n\le d-4h,\qquad
             2^{-h}2^{n/2}\le 2^{d/2-3h}=o(1).
\]
The norm of the graph consisting of \(K\) and two **infinite** rays at its terminals is at most \(\lambda+O(2^{-h})\).
To see this, restrict the actual cover to \(K\) and the first \(h-1\) edges of each of the two paths.
At \(\lambda\), eliminating the interiors of the infinite rays, meaning all vertices except the terminals, subtracts \(s\) at each terminal.
Using only the first \(h-1\) edges subtracts
\[
                         \frac{s-s^{2h-1}}{1-s^{2h}}
\]
by the path recurrence with value zero at distance \(h\).
The finite eliminated form is bounded below by \(-O(2^{-t})I\), by the norm bound in (1) on its minimizing extensions, which have uniformly bounded norm since the open paths have norm at most two.
The change at the terminals is \(O(2^{-h})\).
Completing the square on the open rays gives the lower bound \(-O(2^{-h})I\) on the full form of \(\lambda I\) minus the augmented adjacency, since the norm on the terminals and \(K\) is at most the full input norm.
Use bipartite symmetry for the other end.

### Excluding two single contacts

Take a geodesic between the terminals of this piece, then extend it along the two paths to the chosen ports of the two squares.
Write the result from port to port as \(P_0,\ldots,P_D\), where \(D\) is the edge length.
It is an induced path in the chosen subgraph.
It uses only the one original attachment apart from the two ports.
The other attachment uses at least \(2t-1000\) internal vertices, so
\[
                         D\le d-2t+1000,\qquad 4t-D\to\infty .    \tag{5}
\]
Here the projection into the finite attachment is simple on the internal path by the disjoint pieces used in the induction.

Suppose two off-path vertices in the piece meet the chosen geodesic only at the two points which are \(P_i,P_{i+2}\) in the extended indexing.
They cannot meet each other by bipartiteness, and have no further contacts to the extensions.
We have \(i,D-i-2\ge h\).
Switch to positive path signs and positive edges to both vertices.
Denote by \(A\) the signed adjacency of the cover.

On the infinite line with these two single contacts take value one at each off-line vertex and use values
\[
                       f_j=2s(s^{|j-i|}+s^{|j-i-2|})
\]
on the line.
This is a \(\lambda\)-eigenvector by the line recurrence and \(f_i=f_{i+2}=\lambda\).
Use the vector \(f\) with these values only for \(1\le j<D\) and at the two off-line vertices in the cover, setting every other coordinate to zero.
Its norm is uniformly bounded, and
\[
            \langle(\lambda I-A)f,f\rangle
                          =f_0 f_1+f_D f_{D-1}=O(2^{-h}),          \tag{6}
\]
where \(f_0,f_D\) refer to the untruncated formula.

At the first square take a \(\lambda\)-eigenvector of that square with four rays as in [C1774 v2](Yin_C_A1774_v2.md#all-additions-to-the-square), equal to one at \(P_0\).
It can be taken to have zero value at the opposite vertex and modulus \(s\) at the remaining two.
Use geometric continuation with the indicated signs for \(h-1\) steps on each ray, and extend by zero in the cover to obtain \(g\).
Then \(\|g\|=O(1)\) and \(\langle(\lambda I-A)g,g\rangle=O(2^{-h})\) by the four truncated tips.
At \(P_1\) the value of \(g\) is \(s\).
The residual of \(f\) seen by \(g\) gives
\[
                  \langle(\lambda I-A)f,g\rangle
                              =s f_0-f_1=-s f_0 .                  \tag{7}
\]
Indeed the only shared residual positions are the first interior vertex with omitted neighbor value \(f_0\) and the square port with incident value \(f_1\).
The other three truncated rays meet no support of \(f\) or any of its neighbors.

The form \((\lambda+2^{-t})I-A\) is positive by (1).
By (6) and its counterpart for \(g\), Cauchy–Schwarz bounds (7) by \(O(2^{-h})=O(2^{-t})\) in absolute value, including the cost of the scalar shift.
Thus \(s^i=O(2^{-t})\).
At the other square the same argument gives \(s^{D-i-2}=O(2^{-t})\), contradicting (5).
This rules out the excluded pair of [C1780](Yin_C_A1780_v1.md#statement).

### The factors

All estimates are uniform in the chosen pieces.
Thus C1780 applies to every piece of size at least three with no cut vertex for all sufficiently late indices.
Its ratios are two and three, while a single edge gives one.
The induction proves (4) for each attachment.
Removing the common positive gcd from each of the two pairs of signed factors gives the asserted prime restriction and their product of gcds gives \(g\).
The height bound follows from [C1777 (2)](Yin_C_A1777_v1.md#statement) since each factor occurs in a nonzero coefficient with the other factors of modulus at least one.
Equation (3) and the equality for an injective square follow from that claim by positive scaling of the scalar.
Finally for square size \(N\) use \(t=\lfloor\alpha N\rfloor-3\) as in C1777.

## Current assessment

[Selected decision](#decision-reviewed-prime-factors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:04 |
| status | open |
| reason | The two-ray norm passage and the exclusion of the single contacts at separation two await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | After removing the common factors from the matching tables only powers of two and three are needed, with the original rank and logarithm comparison. |
| argument | [Argument](#argument) | Removal of the long stretches, two-ray tests on the selected blocks, and interaction of a line eigenvector with both lifted squares. |
| dependency | [C1777](Yin_C_A1777_v1.md#decision-reviewed-two-ratios) | Central maximal minor, placement of the labels, both matching tables and spectral comparison. |
| dependency | [C1775](Yin_C_A1775_v1.md#decision-reviewed-two-returns) | Lift structure and lengths available at each end of the two attachments. |
| dependency | [C1779](Yin_C_A1779_v1.md#decision-reviewed-two-primes) | The two determinant states and their factorization across a cut vertex. |
| dependency | [C1780](Yin_C_A1780_v1.md#decision-initial) | Stable ratios for the blocks after excluding two single contacts at separation two. |
| dependency | [C1774 v2](Yin_C_A1774_v2.md#decision-reviewed-four-ports) | Square eigenvector with one prescribed port value at the critical norm. |

### Decision reviewed-prime-factors

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:08 |
| status | proved |
| reason | I accept the proof after checking the matching states and the two interactions in the lift. The conditional statement used in R1743 is proved in C1780 after R1742. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | After removing the common factors from the matching tables only powers of two and three are needed, with the original rank and logarithm comparison. |
| argument | [Argument](#argument) | Removal of the long stretches, two-ray tests on the selected blocks, and interaction of a line eigenvector with both lifted squares. |
| dependency | [C1777](Yin_C_A1777_v1.md#decision-reviewed-two-ratios) | Central maximal minor, placement of the labels, both matching tables and spectral comparison. |
| dependency | [C1775](Yin_C_A1775_v1.md#decision-reviewed-two-returns) | Lift structure and lengths available at each end of the two attachments. |
| dependency | [C1779](Yin_C_A1779_v1.md#decision-reviewed-two-primes) | The two determinant states and their factorization across a cut vertex. |
| dependency | [C1780](Yin_C_A1780_v1.md#decision-reviewed-stable-pairs) | Stable ratios for the blocks after excluding two single contacts at separation two. |
| dependency | [C1774 v2](Yin_C_A1774_v2.md#decision-reviewed-four-ports) | Square eigenvector with one prescribed port value at the critical norm. |
| review | [R1743](../audits/reviews/Yin_R_A1743_v1.md#finding) | Independent inspection of the full statement and proof, including both truncations and the prime restriction, using C1780 as a statement. |
