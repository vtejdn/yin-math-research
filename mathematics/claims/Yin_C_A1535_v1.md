---
author: Yin
---
# Removing the cyclic boundary when the action fixes the relation values

If the common action of two lifts fixes the values of all lifted relators, one can adjoin a single cyclic generator realizing that action and commuting with the two lifts.
This gives a nonnegative logarithm for every rectangular polynomial at their weighted sum under the hypotheses below.
It does not require the coefficient algebra to have discrete ranks.

I obtained the bound on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It strengthens [C1534 (3)](Yin_C_A1534_v1.md#statement) for these actions.

## Statement

Use the groups \(K\lhd\Gamma\), torsion-free quotient \(Q\), lifts \(g,h\), common action \(\sigma\), degree order \(n\), and \(T=\alpha g+\beta h\) of C1534.
Use left convolution, regular traces summed on matrix diagonals and logarithms \(\mathcal P\) omitting zero singular values.
Suppose \(K\) satisfies \(\mathcal P_K(X)\ge0\) for all square integral group matrices.
Assume \(|\alpha|,|\beta|\ge1\).
Put \(J=\langle g,h\rangle\).

If
\[
                          \sigma(c)=c\qquad(c\in J\cap K),           \tag{1}
\]
then for every rectangular matrix polynomial with Gaussian integer group coefficients \(A_s\) over \(K\),
\[
                  \mathcal P_\Gamma\Big(\sum_{s=0}^d A_s T^s\Big)
                                \ \ge\ 0 .                           \tag{2}
\]
In particular this holds when \(J\cap K\) is trivial or \(K\) has trivial center.
Condition (1) is equivalent to the existence of an overgroup of \(\Gamma\) containing an element commuting with \(g,h\) whose conjugation on \(K\) is \(\sigma\).

With \(J\cap K\) trivial, one may replace the marked quotient hypotheses of C1534 by the assumption of an infinite planar isometry image of \(Q\) if \(\alpha,\beta\) are nonzero Gaussian integers.

## Argument

### Realizing the action

Necessity of (1) follows since the added element must commute with \(J\).
To see the center assertion, each \(c\in J\cap K\) acts on \(K\) by a power of \(\sigma\), read from any word in the lifts.
Thus conjugation by \(\sigma(c)\) agrees with conjugation by \(c\) on \(K\) and \(\sigma(c)c^{-1}\in Z(K)\).

Since \(x,y\) generate the quotient, \(\Gamma=KJ\).
Under (1) the assignment
\[
                        \eta(k j)=\sigma(k)j
                                  \qquad(k\in K,\ j\in J)
\]
is well defined because two choices of decomposition differ by an element of \(J\cap K\).
It is a homomorphism since the action of each \(j\) on \(K\) commutes with \(\sigma\), and replacing \(\sigma\) by its inverse gives the inverse map.
Take \(\widetilde\Gamma=\Gamma\rtimes_\eta\langle u\rangle\) with \(u\) the generator of an infinite cyclic group.
It commutes with \(J\), proving sufficiency.
There is an exact sequence
\[
      1\longrightarrow H=K\rtimes_\sigma\langle u\rangle
          \longrightarrow\widetilde\Gamma\longrightarrow Q\longrightarrow1 ,
\]
where the map to \(Q\) kills \(u\) since \(\eta\) induces the identity on \(Q\).

### The determinant inequality on the new kernel

The cyclic extension \(H\) satisfies the determinant inequality by the normal cyclic case of [Schick, Theorem 1.21](../literature/pdf/Sch01--arxiv-v2.pdf#page=6) with the [erratum](../literature/pdf/Sch01--arxiv-v2.pdf#page=27).
Here we verify the case needed by the integer degree calculation of [C1534](Yin_C_A1534_v1.md#integer-degree).

Indeed any integral matrix over \(H\) can be multiplied on the right by a common power of \(u\) to give \(P(u)=\sum_{s=0}^d B_s u^s\) with integral coefficients over \(K\).
The length \(N\) triangular section has block \(\sigma^{-i}(B_{i-j})\) in row \(i\), column \(j\), after unitary changes by \(u^i,u^j\), with missing coefficients zero.
Its omitted-zero logarithm is nonnegative by the hypothesis on \(K\).
The normalized section ranks converge to the rank of \(P(u)\) by the coefficient list bound [C1512 (3)](Yin_C_A1512_v1.md#statement) and the circle of degree characters as in C1534.
The normalized singular laws converge weakly by expansion of moments, since only words of total degree zero contribute away from the boundary and the boundary fraction tends to zero.
Thus the kernel masses converge and clipping from below followed by subtraction of the kernel terms gives the desired inequality on \(H\).

### The commuting variable

In \(\widetilde\Gamma\) both \(g\) and \(h\) act on \(H\) by \(\operatorname{Ad}(u)\), since they implement \(\sigma\) on \(K\) and fix \(u\).
If \(n>0\), use [C1531](Yin_C_A1531_v1.md#a-power-of-a-sum-of-lifts) with inner power one on \(H\).
It gives nonnegative omitted-zero logarithms for all Gaussian integer group matrix polynomials over \(H\) evaluated at \(S=u^{-1}T\).
In particular apply it to
\[
                        \sum_{s=0}^d (A_s u^s) S^s .
\]
This is the original evaluation since \(u\) commutes with the lifts.
Its singular law restricts unchanged to \(\Gamma\) by right cosets, proving (2).
For \(n=0\) the bound already follows from C1534.

Finally, when \(J\cap K\) is trivial the quotient map restricts to an isomorphism \(J\to Q\).
Again it suffices to treat \(n>0\).
Then \(\sigma^n=1\) since any word of exponent \(n\) that is a relator in \(Q\) is already a relator in \(J\).
Take the finite cyclic extension \(H'=K\rtimes_\sigma C_n\), writing \(u'\) for its cyclic generator.
It satisfies the determinant inequality by induction of matrices to \(K\), which multiplies the regular spectral trace by \(n\) and retains integral entries, as in [C1499](Yin_C_A1499_v1.md#induction-and-homogeneous-binomials).
The splitting \(\Gamma=K\rtimes J\) gives the homomorphism
\[
        \Gamma\longrightarrow H'\times Q,\qquad
          k\longmapsto(k,1),\quad g\longmapsto(u',x),\quad
          h\longmapsto(u',y).
\]
Indeed the common degree modulo \(n\) is defined on \(J\), and the action on \(K\) factors through this degree.
The map is injective by projecting first to \(Q\) and then restricting to \(K\).
Apply [C1528](Yin_C_A1528_v1.md#statement) with coefficients \(A_s (u')^s\) over \(H'\) and independent pair \(\alpha x+\beta y\).
Right cosets preserve the regular singular laws and give the claimed planar case.

## Current assessment

[Selected decision](#decision-reviewed-fixed-relations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:34 |
| status | open |
| reason | The extension criterion, cyclic permanence calculation and the separate planar realization await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonnegative logarithms at two lifts when the common action fixes all values of quotient relators, including centerless kernels and the split planar case. |
| argument | [Argument](#argument) | Adjoin an element realizing the action while fixing both lifts and test the resulting commuting variable, with a finite cyclic model in the split case. |
| dependency | [C1499](Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Preservation of integral entries and trace scaling on a finite cyclic extension. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks of the cyclic coefficient lists. |
| dependency | [C1528](Yin_C_A1528_v1.md#decision-reviewed-weighted-pairs) | Split planar case with independent Gaussian weighted pair. |
| dependency | [C1531](Yin_C_A1531_v1.md#decision-reviewed-corner-weights) | Translation by an inner implementer and the polynomial inequality. |
| dependency | [C1534](Yin_C_A1534_v1.md#decision-reviewed-common-action) | Common degree, section comparison and the infinite cyclic case. |
| support | [Schick](../literature/pdf/Sch01--arxiv-v2.pdf#page=6) | Theorem 1.21 for attribution of normal cyclic permanence, proved here at this scope. |

### Decision reviewed-fixed-relations

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:36 |
| status | proved |
| reason | I accept the proof after checking compatibility of the extension on the intersection, the distinct choices of cyclic groups and trace preservation in the direct product realization against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonnegative logarithms at two lifts when the common action fixes all values of quotient relators, including centerless kernels and the split planar case. |
| argument | [Argument](#argument) | Adjoin an element realizing the action while fixing both lifts and test the resulting commuting variable, with a finite cyclic model in the split case. |
| dependency | [C1499](Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Preservation of integral entries and trace scaling on a finite cyclic extension. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks of the cyclic coefficient lists. |
| dependency | [C1528](Yin_C_A1528_v1.md#decision-reviewed-weighted-pairs) | Split planar case with independent Gaussian weighted pair. |
| dependency | [C1531](Yin_C_A1531_v1.md#decision-reviewed-corner-weights) | Translation by an inner implementer and the polynomial inequality. |
| dependency | [C1534](Yin_C_A1534_v1.md#decision-reviewed-common-action) | Common degree, section comparison and the infinite cyclic case. |
| support | [Schick](../literature/pdf/Sch01--arxiv-v2.pdf#page=6) | Theorem 1.21 for attribution of normal cyclic permanence, proved here at this scope. |
| review | [R1494](../audits/reviews/Yin_R_A1494_v1.md#finding) | Independent inspection of the extension criterion, cyclic permanence, nonnegative logarithm and split planar case. |
