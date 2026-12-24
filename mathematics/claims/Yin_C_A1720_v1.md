---
author: Yin
---

# Exactly two words per unit of length suffice for general determinant and rank tests

Below two nonperiodic orbits the singular part of a pencil has a power bound and integer rank on every torsion-free group.
At exactly two orbits, even two coefficient letters on group generators with inverse cubes can represent arbitrary group matrices up to bounded changes, identities and zero coordinates.
This identifies where the general problems enter the word count.

I obtained the encoding for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The comparison is with [C1718](Yin_C_A1718_v1.md#statement).
Universality here concerns reductions, without assuming that either general problem has a negative answer.

## Statement

Let \(K\) be a marked finitely generated torsion-free group and \(B\) an \(s\)-square matrix over \(\mathbb CK\), \(s\ge1\), given by a fixed word template on the marking.
There is an embedding into a torsion-free group \(\Gamma=\langle g,h\rangle\) with \(g^3 h^3=e\) and a homomorphism to \(\mathbb Z\) taking \(g,h\) to \(-1,1\), respectively.
A finite presentation for \(K\) gives one for \(\Gamma\).
One can construct a pencil
\[
             T=I-M_g g-M_h h,\qquad M_g,M_h\in M_{12d}(\mathbb C)
\]
for some \(d\ge s\).
The coefficients are integral for an integral template and depend only on the template, including the number of marked generators.
They have the following properties.

1. For each \(k\ge1\) exactly \(2k\) of the length \(k\) words on the two letters have nonzero coefficient product.
   Every such word extends in both directions indefinitely with nonzero products.
   There are exactly two nonperiodic orbits in the sense of [C1715](Yin_C_A1715_v1.md#statement).
   The map \(c\mapsto M_g^*c M_g+M_h^*c M_h\) has spectral radius one.
2. With \(B\) now on the embedded group, there are invertible matrices over \(\mathbb C\Gamma\), with inverses there and uniformly bounded norms in both directions, giving
   \[
                         L T R=I_{11d-s}\oplus B\oplus 0_d .          \tag{1}
   \]
   For integral templates the changes and their inverses can be taken over \(\mathbb Z\Gamma\).
   The bounds depend only on the template.

Consequently, using the summed trace for rank and for the omitted-zero logarithmic determinant,
\[
       \operatorname{rk}T=11d-s+\operatorname{rk}B,\qquad
       \mathcal P(B)-C\le\mathcal P(T)\le\mathcal P(B)+C             \tag{2}
\]
for a finite constant depending only on the template, with simultaneous negative divergence allowed.
Thus both the individual and fixed-template uniform finiteness questions of torsion-free A0006 are equivalent to their restrictions to these integral pencils.
Integer complex rank for finitely presented torsion-free groups is equivalent to integer rank for these pencils with complex coefficients on the finitely presented outputs.

## Argument

### Linearizing the input

Use [C1719](Yin_C_A1719_v1.md#statement) for the group and replace the input generators by its prescribed words.
An empty marking can first be supplemented with an identity.
Use positive words for inverses since \(g^{-1}=g^2 h^3\) and \(h^{-1}=h^2 g^3\).
For a monomial of length at least two acting on a column variable, introduce separate variables for its successive proper nonempty suffixes, building from the right.
The defining equations subtract one generator times the immediately shorter variable from the new variable.
Use one last multiplication by the first generator in the original equation.
This gives a linear matrix
\[
                           A=A_0+A_g g+A_h h .
\]
In order of construction the auxiliary diagonal system is triangular with identity diagonal, so eliminating it by bounded polynomial changes gives \(B\) and identity blocks.
Indeed substitution is its Schur complement and its inverse is a finite triangular series.
Adjoin two more unit upper triangular two-square blocks with upper entries \(g,h\), respectively, ensuring \(A_g,A_h\ne0\).
Both reduce to identities by shears.
Use \(d\) for the resulting size of \(A\).
All changes so far and their inverses are polynomial with coefficients fixed by the input template, integral for integral inputs.

### The six positions

On a space of dimension \(2d\) put
\[
           H=\begin{pmatrix}I&-A_0\\0&I\end{pmatrix},\qquad
           E_j=\begin{pmatrix}0&-A_j\\0&0\end{pmatrix}\quad(j=g,h).
\]
Use six copies at positions \(0,\ldots,5\).
For a step from a position to the next cyclically, take the label list
\[
                           g,\ g,\ g,\ h,\ h,\ h
\]
in order starting at position zero.
The step matrix is \(I\) except for the last, from \(5\) to \(0\), which is \(H\).
At position zero add two loops with labels \(g,h\) and matrices \(E_g,E_h\), respectively.
Define \(M_j\) by summing the steps with label \(j\), with source in the column and target in the row.

In the pencil \(T\), eliminating positions 1 through 5 by successive identity pivots leaves an identity of size \(10d\) and at position zero the matrix
\[
        I-H h^3 g^3-E_g g-E_h h
               =\begin{pmatrix}0&A\\0&0\end{pmatrix}.
\]
This follows by substitution around the cycle and the inverse cube relation.
Permuting columns and using the first elimination for \(A\) proves (1).
The operations and their inverses are bounded in terms of the template since every group word acts unitarily.

### Counting actual products

Count sequences of labels in order of action, reversing the word in a matrix product.
Two or more loops on any path give zero coefficient because \(E_iH^lE_j=0\) for \(l\ge0\).
A path with exactly one loop has coefficient \(E_j\) for its label \(j\), since \(HE_j=E_jH=E_j\).
Paths without loops have invertible coefficient \(H^l\).

The sequences from paths without loops are the length \(k\) windows in the periodic pattern \(ggghhh\).
There are \(2k\) for \(1\le k\le3\), since both constant words and the words with a single switch occur, and six for \(k\ge3\), since all six phases already differ in length three.
These words have nonzero products.
For a fixed starting position the path without loops is unique and the loop terms have zero diagonal in their \(2d\)-square blocks, so they cannot cancel its diagonal.

A \(g\)-loop inserts one \(g\) at the start of a run of three \(g\)'s.
It gives a new window only when all four consecutive \(g\)'s are visible.
If the end is truncated, the observed portion agrees with the ordinary periodic pattern starting at the same phase.
An \(h\)-loop likewise gives a new window only when all four \(h\)'s are visible, using the periodic pattern from the right if the beginning is truncated.
For \(k\ge4\) each choice gives \(k-3\) new windows, one for each possible start of the run of four.
They are distinct and realized by extending the cycle in both directions around the chosen loop.
The run of four determines the unique loop position in any path with one loop, hence the whole path and its nonzero coefficient.
Together with the periodic words the total is \(2k\) at every \(k\).
All the words have the asserted extensions, so C1715 (2) gives exactly two nonperiodic orbits.

Only polynomially many paths survive at length \(k\) since there are six starting positions and at most one loop to choose.
Their coefficients have norm \(O(k+1)\), using \((H-I)^2=0\).
The trace of the \(k\)-th iterate of the indicated positive map at the identity is the sum of squared Hilbert–Schmidt norms of all word products of that length.
This grows at most polynomially and stays bounded below by the diagonal of a path without loops.
The map norm of each iterate is bounded by twice the norm of its value at the identity by splitting contractions into selfadjoint parts.
Thus the spectral radius equals one.

### Rank and logarithm

The spectral distribution of \(B\) for the group trace is unchanged in the larger group by decomposition into right cosets, with the original identity vector in the original group.
The rank statement of (2) follows immediately from (1).
The absolute logarithms of the changes in (1) have uniformly bounded trace by the bounds on the operators and their inverses.
The integral comparison of [C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) proves the logarithmic assertion, including the case of divergence.

For the individual question one may start with the finitely generated support subgroup.
For uniformity a single input template gives one output template throughout the marked groups by C1719 and the two polynomial constructions.
The inequalities (2) then transfer a lower bound back to that input template.
Conversely the pencils themselves belong to the respective classes in the unrestricted questions.
For the rank assertion a rectangular input may first be padded to a square with zero rows or columns, leaving its rank unchanged.
Finite presentation of the output now gives the equivalence claimed for A0004.
The zero block in (1) is essential to this construction.
It leaves the [nonnegative result for injective pencils in C1713](Yin_C_A1713_v1.md#statement) intact.

## Current assessment

[Selected decision](#decision-reviewed-two-orbits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:05 |
| status | open |
| reason | The encoding, word count and transfer of quantifiers await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal determinant and rank tests with two distinct labels, exactly twice the length in surviving words, two nonperiodic orbits and critical radius. |
| argument | [Argument](#argument) | Marked embedding, linearization, six positions, exact word count and logarithmic comparison. |
| dependency | [C1719](Yin_C_A1719_v1.md#decision-initial) | Uniform embedding, inverse cubes and preservation of finite presentation. |
| dependency | [C1715](Yin_C_A1715_v1.md#decision-reviewed-orbit-count) | Orbit count from the slope of two-sided words. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integral comparison (3) for bounded changes including kernels. |

### Decision reviewed-two-orbits

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:08 |
| status | proved |
| reason | The two inserted letters give exactly two nonperiodic orbits, and the zero summand allows the residual block to carry an arbitrary input matrix. R1680 verifies the transfer of both questions and R1679 the required embedding. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal determinant and rank tests with two distinct labels, exactly twice the length in surviving words, two nonperiodic orbits and critical radius. |
| argument | [Argument](#argument) | Marked embedding, linearization, six positions, exact word count and logarithmic comparison. |
| dependency | [C1719](Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes) | Uniform embedding, inverse cubes and preservation of finite presentation. |
| dependency | [C1715](Yin_C_A1715_v1.md#decision-reviewed-orbit-count) | Orbit count from the slope of two-sided words. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integral comparison (3) for bounded changes including kernels. |
| review | [R1680](../audits/reviews/Yin_R_A1680_v1.md#finding) | Independent inspection of the six-position construction, count and reductions, conditional on C1719. |
