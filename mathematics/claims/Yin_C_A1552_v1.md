---
author: Yin
---
# Sixteen translates of a single ordered difference

For the uniform and individual logarithm questions on torsion-free groups one can restrict to an identity matrix plus columns drawn from sixteen translates of \((u-1)(v-1)\) with signs.
The commuting determinant is one.
The rank of the constant coefficient matrix isolates an obstruction that is absent through rank two, regardless of the total matrix size.

I obtained the tests on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use [C1550](Yin_C_A1550_v1.md#statement) for the two-row result and [C1551](Yin_C_A1551_v1.md#statement) for the common exponent bound.

## Statement

Take torsion-free groups \(G=\langle u,v\rangle\) with independent heights onto \(\mathbb Z^2\) taking the pair to its standard basis and \([u^k,v^j]\ne1\) for \(kj\ne0\).
Let \(D\) be diagonal of size \(n\ge1\) with entries of the form
\[
                        u^i(u-1)(v-1)v^j,\qquad -2\le i,j\le1 .
\]
Write \(D(a,d)\) for the same diagonal in commuting variables.
Use a constant complex matrix \(A\) of size \(n\) and put
\[
                          P=I_n+A D,\qquad
                   \det(I_n+A D(a,d))=1.                            \tag{1}
\]
Use the regular trace summed on matrix diagonals, \(\nu\) for kernel dimension, \(\ell\) for the full logarithmic determinant and \(\mathcal P\) for the logarithmic integral omitting zero.

1. For \(h=\operatorname{rank}_{\mathbb C} A\) one has \(\nu(P)\le\max(0,h-2)\).
   For \(h\le2\) one has \(\ell(P)>-\infty\), and \(\ell(P)\ge0\) for Gaussian integer \(A\).
2. In (1) require any two rows of \(A\) to be identical or have disjoint supports.
   Integrality of \(\nu(P)\) for these complex matrices is equivalent to integrality of all complex group matrix ranks on torsion-free groups.
   The same holds with finite presentation imposed on both sides.
3. Impose the row condition of part 2 and require every entry of \(A\) to be in \(\{0,1,-1\}\).
   The following tests on **injective** members give respectively the individual and uniform properties of torsion-free A0006.
   * Each has \(\mathcal P(P)>-\infty\).
   * For every \(n\) the values of \(\mathcal P(P)\) are uniformly bounded below.

   The equivalences hold also with finite presentation imposed throughout.
   For both uniform questions it suffices to test finitely presented pair groups embedded in one fixed finitely presented torsion-free group containing all such groups.

Thus parts 2 and 3 need only \(h\ge3\).
At that rank and above part 1 gives no integrality conclusion for a possibly nonzero kernel, and the global logarithm questions remain open.

## Argument

### Compressing the coefficient matrix

Write \(A=L R\) through \(h\) coordinates.
For Gaussian integer \(A\) one may choose the factors over \(\mathbb Z[i]\) by unimodular row elimination putting the image in the first \(h\) coordinates, using the [Euclidean operations in C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two).
The two identity pivots for \(I+L R D\) and \(I_h+R D L\) give the same nullity and full logarithm by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
For \(h=0\) the claim is immediate.
Otherwise the latter matrix is ordered in \(u,v\) and still has commuting determinant one.
Both concatenated ranks in C1550 are \(h\) by this determinant.
Thus the regular rank is at least \(\min(h,2)\) and the assertions for \(h\le2\) follow as well.

### Expanding adjacent differences

Take \(W,Z,N\) from C1551 for any matrix \(T\) of identity augmentation.
The coordinate restrictions in C1551 (1) give
\[
             W(a,d)=I+\sum_{ij\ne0}W_{ij}(a^i-1)(d^j-1).
\]
Here the sum ranges over indices with both coordinates nonzero.
Each factor telescopes into at most two signed adjacent differences with smaller exponent between \(-2\) and \(1\).
Thus the ordered evaluation of \(W\) has the form
\[
                      Z=I+\sum_l t_l e_{p_l q_l}D_l
\]
with \(D_l\) among the sixteen choices in the statement.
Split repeated terms so \(t_l=\pm1\) for integral input.
By C1551 the number of terms is then at most \(4(N+16N^3)\).
For an empty sum use \(P=I_1\).
Otherwise take a matrix \(J\) whose row \(l\) selects coordinate \(q_l\) and a matrix \(C\) whose column \(l\) is \(t_l e_{p_l}\).
Thus \(Z=I+C D J\).
The matrix \(P=I+J C D\) in (1) has \(A=JC\), whose rows are equal or have disjoint supports since each column of \(C\) has one nonzero entry.
The two eliminations again give \(\nu(P)=\nu(Z)\), \(\ell(P)=\ell(Z)\) and the commuting determinant one.
Hence \(\nu(P)=\nu(T)\) and \(\ell(P)=\ell(T)\) without any size cost in the logarithm.

### Rank and logarithmic tests

Apply [C560 (1)](Yin_C_A0560_v1.md#statement) at \(t=2\) to a square matrix \(B\) of size \(k\) on a finitely generated torsion-free group.
It gives \(T\) of identity augmentation on the product with the fixed lifted triangle group, integral for integral input, with
\[
  \nu(T)=\nu(B),\qquad \mathcal P(T)=2\mathcal P(B)+e,\quad
  |e|\le80k\log(4(k+\|B\|_1)),\quad
  \|T\|_1\le 8\cdot2^{64}(k+\|B\|_1)^2 .
\]
Here the norm is the sum of absolute coefficients, and the product preserves finite presentation by the [presentation in C560](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation).
Thus the expansion gives part 2 by using square Gram matrices for rectangular kernels and taking the support subgroup in the unrestricted case.
The converse is by inclusion.
For injective integral \(B\), the output is injective with
\[
                             \mathcal P(P)=2\mathcal P(B)+e.         \tag{2}
\]
Individual finiteness follows from the indicated test even for singular matrices by [C1397, part 1](Yin_C_A1397_v1.md#statement) with trivial finite subgroup.
The other implication follows by inclusion.

For uniformity use the finitely presented torsion-free group \(U\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) containing every finitely presented torsion-free group.
It suffices by C1397, part 3 to bound injective integral \(B\) on \(U\) of size at most \(k\) and norm at most \(r\), for positive integers \(k,r\).
Fix a generating list of length \(g\) for the product of \(U\) with the lifted triangle group and put
\[
              q=8\cdot 2^{64}(k+r)^2,\quad
              M=(16(g+q)+6)q,\qquad m=4(M+16 M^3).
\]
Adjoin the nonidentity support elements of \(T\) to that list.
There are at most \(q\) further letters and at most \(q\) signed terms of word length one in the expansion of C1551, since the identity coefficient is forced by augmentation.
Thus \(N\le M\) and \(n\le m\), and the output group is finitely presented and embeds in \(U\).
A bound \(-F(n)\) on the test family with \(F\ge0\) gives by (2)
\[
                     \mathcal P(B)\ge
                     -\tfrac12\left(\max_{1\le n\le m} F(n)
                                       +80k\log(4(k+r))\right).
\]
This gives both uniform conclusions.
Conversely \(\|P\|_1\le n+4n^2\), so either uniform property implies the corresponding test.

## Current assessment

[Selected decision](#decision-reviewed-sixteen-translates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:40 |
| status | open |
| reason | The rank bound and the forward and converse quantifiers in the tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank and determinant tests on one ordered difference with sixteen choices of translates, coefficient compression through rank two, and the individual and uniform implications. |
| argument | [Argument](#argument) | Compress the coefficients, expand the ordered encoding in adjacent differences, use identity augmentation and transfer the uniform bound on the universal group. |
| dependency | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Rank and arithmetic full logarithm through rank two. |
| dependency | [C1551](Yin_C_A1551_v1.md#decision-reviewed-fixed-exponents) | Exact ordered encoding with coordinate restrictions and quantitative bounds. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Block elimination and logarithmic multiplicativity. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Identity augmentation and the quantitative transfer at size multiplier two. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Tests on injective inputs and transfer through the universal group for uniform bounds. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A universal finitely presented torsion-free group. |

### Decision reviewed-sixteen-translates

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:44 |
| status | proved |
| reason | I accept the proof after checking the row condition, the coefficient rank bound, the two identity pivots and the uniform transfer against R1511. The transfer computes a bound given one on the indicated family. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank and determinant tests on one ordered difference with sixteen choices of translates, coefficient compression through rank two, and the individual and uniform implications. |
| argument | [Argument](#argument) | Compress the coefficients, expand the ordered encoding in adjacent differences, use identity augmentation and transfer the uniform bound on the universal group. |
| dependency | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Rank and arithmetic full logarithm through rank two. |
| dependency | [C1551](Yin_C_A1551_v1.md#decision-reviewed-fixed-exponents) | Exact ordered encoding with coordinate restrictions and quantitative bounds. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Block elimination and logarithmic multiplicativity. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Identity augmentation and the quantitative transfer at size multiplier two. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Tests on injective inputs and transfer through the universal group for uniform bounds. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A universal finitely presented torsion-free group. |
| review | [R1511](../audits/reviews/Yin_R_A1511_v1.md#finding) | Independent review of the rank and logarithm assertions, both presentation classes, the quantitative transfer and all cited interfaces. |
