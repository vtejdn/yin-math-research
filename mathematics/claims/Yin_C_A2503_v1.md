---
author: Yin
---

# A gap in spectral diameter and a coordinate projection for the atomic part

I looked for a norm bound independent of matrix size for [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC for Yin.
The norm test in [C2440](Yin_C_A2440_v1.md#statement) depends on the center of the spectral interval.
Here a long shortest path detects an integer center even if shortest walks cancel.
The exceptional finite components in the classification of McKee and Smyth can then be grouped with all other point spectrum.

## Statement

### Diameter

Let \(X\) be a bounded real symmetric operator with integer entries in an orthonormal basis, of arbitrary positive dimension.
Its graph has one vertex per basis vector and edges at nonzero off-diagonal entries.
Write \(2T\) for the spectral diameter and \(c\) for the midpoint of the extreme spectral values.
Let \(\rho=2.00659\ldots\) be the spectral radius of the unweighted tree with three arms of lengths \(1,2,6\) attached to one center.
Suppose
\[
                            2T<4.019 .                               \tag{1}
\]
If some component is infinite, the nearest integer \(b\) to \(c\) is unique and one of the following holds.

* \(\|X-bI\|\le2\) and \(2T\le4\).
* \(c=b,\ T=\rho\).
  The components of \(X-bI\) with norm exceeding two are copies of that tree up to a change of basis signs, and at least one occurs.

It suffices that there be a shortest path of length \(4m\), with integer \(m\ge64\) and \(2T-2+3/m^2<2.019\).
In particular \(m=64\) suffices when \(T\le\rho\).
The gap above four is sharp even with infinite spectrum, as seen by a direct sum of the tree and the adjacency operator of the two-sided line.

Separately, if \(\|X\|<2.019\), each component has norm at most two or has at most 18 vertices and occurs in [MS12, Table 1](../audits/literature/MS12/readme.md#yin), up to signs and permutation.
In particular \(\|X\|<\rho\) implies \(\|X\|\le2\).

### Group matrices

Let \(A_1,\ldots,A_s\in M_k(\mathbb ZG)\) be selfadjoint and commuting for a discrete group \(G\), with \(s,k\ge1\).
Assume for each \(i\) that a nonconstant real polynomial \(P_i\) gives
\[
    X_i=P_i(A_i)\in M_k(\mathbb ZG),\qquad
    \operatorname{diam}\sigma(X_i)<4.019
       \quad\text{or}\quad \|X_i-b_i I\|<2.019
                             \ \text{for some }b_i\in\mathbb Z.       \tag{2}
\]
Integrality is required in both alternatives.
Use the left regular representation, with the regular trace summed on matrix diagonals.

The projection onto the closed span of all eigenspaces of each \(A_i\) is a coordinate projection.
On that part \(A_i\) has finite spectrum consisting of algebraic integers.
If \(A_i\) has infinite spectrum, choose the integer center \(b_i\) in the applicable test above.
On the complementary part the norm of \(X_i-b_iI\) is at most two.
For \(P=P_i\) of degree \(d\) with leading coefficient \(a\), \(1/|a|\) is an integer and \(P/a\) is monic integral.
The spectrum on that part is the full complex inverse image \(P^{-1}(b_i+[-2,2])\), entirely real.
Its measure is given by the continuous term of [C2498 (4)](Yin_C_A2498_v1.md#one-polynomial) with polynomial \(P-b_i\), of mass the size of that part.
Thus its logarithmic potential is given by (5) there.
For (1) with \(X=X_i\) of infinite spectrum the diameter is exactly \(4\) or \(2\rho\).
The sharpness example above is realized over \(\mathbb Z\) with eleven coordinates.

The following conclusions hold on the entire space.

* The logarithmic determinant omitting zero is nonnegative for every rectangular matrix polynomial over \(\mathbb ZJ\) in the whole inputs \(A_i\) with independent coefficients acting by scalar blocks on \(G\times J\), for every sofic group \(J\).
* With independent free letters and complex scalars, every entry of every expression \(Y\) allowed in [C2440](Yin_C_A2440_v1.md#statement) belongs to the division closure of \(\mathbb C[G\times F]\) in the affiliated algebra, for a free group \(F\) of any finite rank.
  If \(G\) is torsion-free then \(Y\) has integer rank and
  \[
      \mathrm t(\mathbf1_{(0,u]}(|Y|))+\mathrm t(\mathbf1_{[1/u,\infty)}(|Y|))
                              \le C u^\beta\qquad (0<u\le1),           \tag{3}
  \]
  with \(C<\infty,\ \beta>0\) uniform for fixed \(k,s\), upper bounds on \(\deg P_i,\|A_i\|\) and fixed expression including scalar inputs.
  Even the coefficients of the polynomials in the tests can vary.

This gives sufficient conditions in [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and the division-closure problem of [A0003](../tasks/Yin_T_A0003_v3.md#contract).

## Argument

### Finite compressions

I use the finite classification [MS12, arXiv v1](../audits/literature/MS12/readme.md#yin), Theorem 3 and Table 1 on p. 3 with the convention on pp. 5–6.
I accept this theorem at statement depth after inspecting the stated scope, the relevant drawings and the method in Section 7.
I did not check the enumeration or audit the full source proof.
For a connected integer symmetric matrix of norm strictly between \(2\) and \(2.019\), the order is at most 18.
The displayed exceptions on pp. 21–22 and 26–27 have zero diagonal and bipartite graph.
They are trees, squares with paths attached, or two squares sharing an edge with paths attached.
Thus their spectra are symmetric about zero, since flipping one color negates the matrix.
The only listed norm below \(2.0095\) in that range is \(\rho\), attained only on \(10f\) up to equivalence.
The overall sign allowed in the equivalence can also be implemented by the color change.

If a component of \(X\) has norm exceeding two, some finite connected principal compression has norm exceeding two.
Indeed a finite vector witnesses an absolute Rayleigh quotient exceeding two, and one can add paths between its supporting sites.
A larger connected finite compression still witnesses that inequality.
When \(\|X\|<2.019\), the classification therefore bounds the entire component by 18 vertices, giving the separate norm assertion.

### Detecting the center

Boundedness and integrality make the graph locally finite, so an infinite component contains arbitrarily long shortest paths.
Compress \(X-cI\) to a path as in the statement, with sites indexed from \(-2m\) to \(2m\).
There are no chords and signs can make all edge weights at least one.
The compression has norm at most \(T\).

For an integer \(q\ge1\) set \(u_j=(1-|j|/q)_+\), so that
\[
  N_q=\sum u_j^2=\frac{2q^2+1}{3q},\qquad
  \sum(u_j-u_{j+1})^2=\frac2q,\qquad
  \sum(u_j+u_{j+1})^2=4N_q-\frac2q .
\]
Place the entries \(u_j\) on the sites \(i+2j\) whenever \([i-2q,i+2q]\) fits in the path, and put zero elsewhere.
The squared norm of the image is at least the last sum from the intermediate sites plus the squared diagonal contributions.
With \(v_l=X_{ll}\) along the path this gives
\[
             \sum_j (v_{i+2j}-c)^2 u_j^2
                         \le (T^2-4)N_q+2/q.                          \tag{4}
\]
Taking \(i=0,q=m\) yields
\[
      \operatorname{dist}(c,\mathbb Z)^2\le T^2-4+\frac{6}{2m^2+1}
                       <0.04.
\]
Write \(b\) for the nearest integer.
Taking \(q=6\) in (4) gives \((v_i-c)^2<0.49\) at every \(|i|\le m\).
Any integer other than \(b\) would give a square greater than \(0.64\).
Thus the middle segment has constant diagonal \(b\) before centering.

Now put \(u_j\) at all consecutive sites \(j\) for \(q=m\), and also test with alternating signs.
The larger absolute Rayleigh quotient is at least
\[
          |b-c|+2-\frac{2}{m N_m}
                           \ge |b-c|+2-3/m^2 .
\]
Consequently \(\|X-bI\|\le T+|b-c|<2.019\).
Every exceptional component for this shift has symmetric spectrum, hence its norm is at most \(T\) since all its spectral values belong to an interval of length \(2T\).
The finite classification forces norm \(\rho\) and the tree \(10f\) for each exception.
In the presence of even one such component the endpoints for \(X\) are exactly \(b\pm\rho\).
The direct sum in the statement has these endpoints since the bilateral shift plus its inverse has spectrum \([-2,2]\).

### Point spectrum and the continuous part

Fix one input and omit its index.
The point subspaces of \(A\) and \(X=P(A)\) coincide by the spectral theorem, since the fibers are finite.
The two operators also have finite spectrum simultaneously.
In the finite case the whole space is the point subspace.
The powers of \(A\) are then supported on a fixed finite set of group positions by polynomial reduction.
As in [C2498](Yin_C_A2498_v1.md#the-integral-coefficients), the integral module generated by these powers including \(I\) is free of finite rank and preserved by multiplication by \(A\).
Its rank is the number of distinct spectral values, since the rational and complex ranks of the integer columns coincide and the spectrum is real with no Jordan parts.
The characteristic polynomial of multiplication annihilates \(A\) and has exactly that degree.
In particular its roots are precisely the spectral values and they are algebraic integers.

Suppose now that \(X\) has infinite spectrum.
There must be an infinite component because right translations identify all components meeting the same coordinate, so at most \(k\) types occur.
Under either hypothesis in (2) we thus have a shift \(Z=X-bI\) of norm \(<2.019\).
The union of exceptional components for \(Z\) is invariant under right translations and so gives a coordinate block for \(Z\).
It has finite spectrum by the component bound and finite number of types.
On the remaining coordinates \(Z\) is integral of norm at most two.
By [C2434 (1)](Yin_C_A2434_v1.md#statement) its point subspace there also has a coordinate projection and has finite spectrum.
Indeed the coordinates selected for that subspace carry only finite-order directions in the cosine identity, whose left side is a nonconstant polynomial.
This proves the coordinate and finiteness assertions for the entire point subspace of \(X\).

Every bounded operator commuting with the selfadjoint \(X\) respects this spectral projection.
In particular \(A\) splits, and on the point part the finite-fiber observation and the integral module argument apply to the restriction.
On the remaining nonzero block \(A\) has no atoms and \(P(A)-bI\) is integral of norm at most two.
[C2498 (4)–(5)](Yin_C_A2498_v1.md#one-polynomial) gives the asserted law, spectrum and potential there, along with integrality of \(1/|a|\) and \((P-b)/a\).
Adding \(b/a\) proves the assertion for \(P/a\).
This part already gives the full interval \(b+[-2,2]\) for \(X\), proving the diameter assertion with (1).

### Common refinement and uniform bounds

All point projections just constructed are coordinate projections preserved by every input.
On their common refinement each \(A_i\) on each block either has finite spectrum, hence a monic integral annihilator, or has \(P_i(A_i)-b_i I\) integral of norm at most two.
In the latter case \(P_i\) is attached to an infinite-spectrum input.
[Part 3 of C2438](Yin_C_A2438_v1.md#statement) and [C2440](Yin_C_A2440_v1.md#statement) apply separately on each block.
The scalar coefficient blocks preserve the splitting.
Taking generalized inverses and defined inverses respects direct sums, and reordering coordinates preserves the entry conclusion.
The regular traces add for ranks, both tails and logarithms omitting zero.

For torsion-free \(G\), a finite-spectrum restriction on a block of size \(j\) has at most \(j\) distinct values by the integer ranks just proved applied to the separate spectral kernels \(A_i-\lambda I\) there.
Thus its monic integral annihilator above has degree at most \(k\) and roots bounded by \(\|A_i\|\), leaving only finitely many choices.
For the continuous test write \(P=P_i\) and \(H\ge\max(1,\|A_i\|)\).
The two monic polynomials
\[
                        (P-b_i\pm2)/a
\]
are integral of bounded degree with all roots in \([-H,H]\).
There are finitely many possibilities by the elementary symmetric formulas.
Their difference determines \(a\), and their sum then determines \(P-b_i\).
This leaves finitely many tests in C2440, with at most \(k\) blocks to sum.
Taking the smallest exponent and bounding each constant by their maximum gives (3).

## Current assessment

[Selected decision](#decision-reviewed-diameter)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:20 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Diameter gap, sharp example, component classification, laws, logarithms, entries, ranks and uniform tails. |
| argument | [Argument](#argument) | Whole proof including (4), the integral center and the common coordinate refinement. |
| dependency | [MS12](../audits/literature/MS12/readme.md#yin) | arXiv v1, Theorem 3 and Table 1 on p. 3, conventions on pp. 5–6 and drawings on pp. 21–22, 26–27 for the finite compression step. Accepted at statement depth. |
| dependency | [C2434](Yin_C_A2434_v1.md#decision-reviewed-cosine-coordinates) | Coordinate point projection and cosine identity on the norm-two restriction. |
| dependency | [C2498](Yin_C_A2498_v1.md#decision-reviewed-branch-weights) | Single polynomial law and arithmetic conclusions on the continuous block. |
| dependency | [C2438](Yin_C_A2438_v1.md#decision-reviewed-finite-images) | Part 3 on each common block with independent sofic coefficients. |
| dependency | [C2440](Yin_C_A2440_v1.md#decision-reviewed-root-choices) | Division closure, ranks, tails and bound on finite spectral cardinality in the torsion-free case. |

### Decision reviewed-diameter

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:25 |
| status | proved |
| reason | The two path tests determine an integer center accurately enough to use the finite classification. All exceptional components contribute to the coordinate point projection. R2477 checks the proof and the precise use of MS12. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Diameter gap, sharp example, component classification, laws, logarithms, entries, ranks and uniform tails. |
| argument | [Argument](#argument) | Whole proof including (4), the integral center and the common coordinate refinement. |
| dependency | [MS12](../audits/literature/MS12/readme.md#yin) | arXiv v1, Theorem 3 and Table 1 on p. 3, conventions on pp. 5–6 and drawings on pp. 21–22, 26–27 for the finite compression step. Accepted at statement depth. |
| dependency | [C2434](Yin_C_A2434_v1.md#decision-reviewed-cosine-coordinates) | Coordinate point projection and cosine identity on the norm-two restriction. |
| dependency | [C2498](Yin_C_A2498_v1.md#decision-reviewed-branch-weights) | Single polynomial law and arithmetic conclusions on the continuous block. |
| dependency | [C2438](Yin_C_A2438_v1.md#decision-reviewed-finite-images) | Part 3 on each common block with independent sofic coefficients. |
| dependency | [C2440](Yin_C_A2440_v1.md#decision-reviewed-root-choices) | Division closure, ranks, tails and bound on finite spectral cardinality in the torsion-free case. |
| review | [R2477](../audits/reviews/Yin_R_A2477_v1.md#finding) | Independent inspection of the full statement and proof, including MS12 at statement and graph level and the four local inputs at the stated interfaces. |
