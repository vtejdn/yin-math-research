---
author: Yin
---

# Separating periodic and nonperiodic words by a polynomial matrix equivalence

When only finitely many nonperiodic orbits occur, a linear pencil admits a form with one monomial per such orbit connecting two direct sums of cycles.
The changes and their inverses are polynomial in the noncommuting letters.
Thus they are bounded uniformly after substitution of arbitrary group elements.

I obtained the equivalence for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The count is the slope for two-sided words in [C1715](Yin_C_A1715_v1.md#statement).

## Statement

Take the data of C1715 with \(\limsup b_k^{1/k}\le1\) and a finite number \(m\) of nonperiodic orbits.
Use indeterminates \(x_1,\ldots,x_q\) over \(\mathbb F\) with no commutation relations between them.
By stable equivalence we mean adjoining identity blocks to either side as necessary and multiplying on the left and right by square matrices invertible over this free polynomial ring.

The following stable equivalence holds.
\[
        I-\sum_i M_i x_i
           \ \sim\
         \begin{pmatrix}
             I-C_1 & -Y-\sum_{\alpha=1}^m E_\alpha w_\alpha(x)\\
               0   & I-C_2
         \end{pmatrix}.                                             \tag{1}
\]
Each \(C_b\) is a direct sum over the periodic orbits in \(X\).
On each orbit the positions in the two sums follow the same directed cycle, with possibly different space dimensions, including zero.
Each step is a constant linear map times a single variable, the same variable in the two sums.
The block \(Y\) has entries only from the second space at a position to the first space at the next position of that same cycle, again constant maps times the same variable.
Each \(E_\alpha\) is a constant block supported at a single pair of positions, and \(w_\alpha\) is a nonempty monomial.
The monomials need not remain distinct after evaluation.
All data can be obtained by finite procedures for rational input.
The equivalence also covers \(X=\varnothing\), with an empty matrix on the right.

## Argument

### Passing to long windows

Use the flag and quotient \(D_i\) of [C1715](Yin_C_A1715_v1.md#passing-to-two-sided-words).
On both outer subquotients every length \(n\) product vanishes, so the corresponding diagonal pencils have polynomial inverses by finite geometric sums.
In a basis for the flag, elementary block elimination and multiplication by these inverses remove both outer blocks, leaving \(I-\sum_i D_i x_i\) up to identity blocks.
If the quotient space \(W\) is zero the proof is complete.

Use the marking length \(L\) and a bound \(P\) for the diameter of all mark sets from [C1715](Yin_C_A1715_v1.md#counting-and-testing).
Fix \(s>P+2L\).
For each length \(s\) word \(w\) in \(X\), take a separate copy \(W_w=\operatorname{im}D_w\).
Map their direct sum to \(W\) by addition \(\pi\).
It is onto, since the images of single letters span \(W\) and this property iterates.
On the direct sum let \(B_i\) act on \(W_w\) by the restriction of \(D_i\) into the copy for the first \(s\) letters of \(iw\), with the zero action if \(D_iD_w=0\).
The image lies in that copy by the product rule.
We have
\[
                \pi B_i=D_i\pi,\qquad
                B_v|_{\ker\pi}=0\quad(|v|=s).
\]
Indeed \(B_v\) then sends every summand to the copy for \(v\) by the same \(D_v\) restricted to that summand, or is zero when \(v\) is absent.
Using a basis for the kernel of \(\pi\) and lifting a basis of \(W\) now shows \(I-\sum_i B_i x_i\) stably equivalent to the quotient pencil, by a further nilpotent elimination.

Think of a nonzero step as prepending a letter and dropping the last letter to give the next vertex.
A path of successive steps with letters \(i_1,\ldots,i_l\) from \(w\) has nonzero coefficient product precisely when \(i_l\cdots i_1 w\) occurs in \(X\).
Indeed the coefficient product is the restriction of \(D_{i_l}\cdots D_{i_1}\) to \(\operatorname{im}D_w\), and nonzero quotient words are exactly the words in \(X\).
Conversely an occurring word specifies all intermediate vertices by sliding the length \(s\) window.
Thus a walk whose coefficient product is nonzero can be followed inside some two-sided sequence.

### Removing the windows containing marks

Call a vertex periodic if it contains no whole marked window.
It is then a segment of a periodic sequence of period at most \(n\), by the overlap argument of C1715.
That periodic sequence belongs to \(X\).
Indeed the segment of length \(s\) contains \(n\) repeats of its period word \(v\), starting at the segment's beginning.
Hence \(D_v^n\ne0\), so \(D_v\) is not nilpotent since the space has dimension at most \(n\).
All powers of \(v\) occur, which suffices for every finite window in the periodic sequence.
Two adjacent periodic vertices overlap on \(s-1\) letters and therefore come from the same periodic sequence with the indicated shift.
The paths following these periodic sequences have nonzero coefficient products by the path criterion.
Thus the periodic vertices alone, with their direct edges, form disjoint directed cycles, one per periodic orbit.
Denote the corresponding part of \(\sum_i B_i x_i\) by \(C\).

On a nonperiodic two-sided sequence the length \(s\) windows containing a mark constitute one nonempty finite interval of window starts.
In fact a mark at \(j\) gives the interval \([j+L-s,j]\), and the marks have diameter at most \(P<s-L\).
This interval of starts has at most \(P+s-L+1\) elements in total for the union over the sequence.
It follows by the path criterion that the block on the nonperiodic vertices is nilpotent over the polynomial ring.
Eliminate its identity minus this block by the finite geometric sum and block shears.

The remaining matrix is \(I-C\) minus the sum of all path terms from a periodic vertex to a periodic vertex with a nonempty interior consisting entirely of nonperiodic vertices.
Indeed these terms are precisely the Schur correction, by the finite inverse series.
Exactly one path with nonzero coefficient product occurs per nonperiodic orbit in this enumeration.
Such an orbit gives the complete crossing of its interval of nonperiodic vertices, with one periodic vertex on either side.
Any nonzero path listed extends to a two-sided sequence and must be that crossing.
The path determines the whole sequence up to shift, since the windows at its ends extend periodically outwards and determine those periodic tails.
Thus the sum consists of \(m\) terms, each a constant map \(F_\alpha\) between two positions times one word \(w_\alpha(x)\).

### Separating the two sides

A product following two of these crossings with only periodic edges between them has zero coefficient matrix, also when the crossings are the same or there are no intervening steps.
Otherwise a sequence would have two intervals of nonperiodic vertices separated by a periodic vertex.
For each periodic position \(v\), let \(S_v\) be the span of all images reaching \(v\) by one crossing followed by any number of periodic steps, including zero.
It can be computed by adjoining the crossing images and repeatedly closing the spans under the periodic edge maps until dimensions stabilize.
The periodic maps preserve this family of subspaces.
Every \(F_\alpha\) has image in the corresponding target subspace and annihilates its source subspace.
Choosing constant complementary spaces at all positions, then placing all \(S_v\) first, yields (1).
All calculations are finite, with \(s\) available explicitly from C1715.
Polynomial changes and their polynomial inverses have uniformly bounded norms on unitary group labels by the triangle inequality.

## Current assessment

[Selected decision](#decision-reviewed-orbit-separation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:53 |
| status | open |
| reason | The path count and polynomial equivalence await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stable polynomial form with two sums of periodic blocks and one connecting monomial per nonperiodic orbit. |
| argument | [Argument](#argument) | Image spaces of long windows, nilpotent elimination and invariant subspaces generated by crossings. |
| dependency | [C1715](Yin_C_A1715_v1.md#decision-initial) | Two-sided quotient, periodic tails, marking rule and diameter bound. |

### Decision reviewed-orbit-separation

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:55 |
| status | proved |
| reason | The image spaces implement the word shifts by polynomial changes. Each nonperiodic orbit supplies a single crossing, and the images propagated from these crossings separate their two sides. R1676 verifies the construction and R1675 its language input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stable polynomial form with two sums of periodic blocks and one connecting monomial per nonperiodic orbit. |
| argument | [Argument](#argument) | Image spaces of long windows, nilpotent elimination and invariant subspaces generated by crossings. |
| dependency | [C1715](Yin_C_A1715_v1.md#decision-reviewed-orbit-count) | Two-sided quotient, periodic tails, marking rule and diameter bound. |
| review | [R1676](../audits/reviews/Yin_R_A1676_v1.md#finding) | Independent inspection of the full stable equivalence, conditional on C1715. |
