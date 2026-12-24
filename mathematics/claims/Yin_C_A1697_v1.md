---
author: Yin
---

# Rank and determinant tests on one coordinate of a surjective system

For an integral positive matrix add a single input column at the last coordinate.
Test only systems that are surjective with a kernel of summed trace one, and read the last diagonal entry of the kernel projection.
The alternatives zero or injective on this coordinate detect complex strong Atiyah.
The logarithmic losses on injective coordinates detect both torsion-free questions of A0006, with the size and coefficient sum controlled in both directions.
All the projections being read use boundedly invertible Gram matrices.

I obtained the tests for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract).
Compare the [coordinate gaps in C1604](Yin_C_A1604_v1.md#statement).

## Statement

For a discrete group \(\Gamma\), take an integer \(q\ge1\) and a positive \(J\in M_n(\mathbb Q\Gamma)\) such that \(J\le I\), \(qJ\) is integral and the leading \((n-1)\)-square block of \(J\) is boundedly invertible when present.
With \(e\) the last coordinate column of size \(n\), form
\[
             L=q[J\ \ e],\qquad D=(\pi_{\ker L})_{n+1,n+1}.         \tag{1}
\]
Use the regular representation, group trace \(\tau\) and summed matrix trace \(\mathrm t\).
All such \(L\) are surjective with nullity one.
The positive contraction \(D\) has support trace
\[
                      \operatorname{rk}D=\operatorname{rk}J-(n-1).
                                                                        \tag{2}
\]
It is a scalar rational expression with one boundedly invertible matrix denominator.

* Complex strong Atiyah for all torsion-free groups is equivalent to \(D=0\) or \(\ker D=0\) in all tests (1) on torsion-free groups.
  For [A0004](../tasks/Yin_T_A0004_v2.md#contract) the same test on finitely presented torsion-free groups suffices and is necessary.
  In this latter case one can use only the fixed universal finitely presented torsion-free group of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
* Individual determinant class on torsion-free groups in [A0006](../tasks/Yin_T_A0006_v2.md#contract) is equivalent to
  \(\tau\log D>-\infty\) in all tests (1) with \(J\) injective over these groups.
  These are exactly the tests with \(D\) injective.
* A uniform finite lower bound in the size and coefficient sum of the integral input in A0006 over torsion-free groups is equivalent to a uniform finite lower bound for \(\tau\log D\) in the size and coefficient sum of \(L\) over torsion-free groups in the same injective tests.
  Explicit bounds transfer in both directions.
  So does uniform boundedness from below on every fixed template, restricting the tests to markings satisfying the stated conditions.

Although each system in (1) has a spectral gap on the output space, no common lower bound for that gap is assumed.

## Argument

### One coordinate

The leading block condition implies that \(J^2+ee^*\) is boundedly invertible.
Indeed the first \(n-1\) outputs of \(J\), together with the last input coordinate, give an invertible triangular system, and the sum of their squared norms is bounded by the quadratic form of \(J^2+ee^*\).
This includes \(n=1\).
Thus \(LL^*\) is invertible, giving the assertion on \(L\) by polar decomposition and
\[
               D=I-e^*(J^2+ee^*)^{-1}e.                            \tag{3}
\]

Write \(J=\left(\begin{smallmatrix}A&v\\ v^*&b\end{smallmatrix}\right)=[C\ \ x]\), with \(A\) the leading block and \(C\) the first \(n-1\) columns, and write \(s=b-v^*A^{-1}v\).
Let \(Q\) be the orthogonal projection onto the closed range of \(C\).
This range is closed because the top block is invertible.
The squared distance of \(x\) to it is the operator
\[
           \Delta=x^*(I-Q)x
             =s(I+v^* A^{-2}v)^{-1}s .
\]
Indeed the orthogonal complement of the range is the graph with column \((-A^{-1}v,I)^{\mathsf T}\), and applying its adjoint to \(x\) gives \(s\).
By the last Schur pivot in \(J^2+ee^*\) we have
\[
                     D=I-(I+\Delta)^{-1}
                          =\Delta(I+\Delta)^{-1}\le s^2 .           \tag{4}
\]
For \(n=1\) read \(Q=0,\ s=J,\ \Delta=s^2\).
Thus \(\ker D=\ker s\), and elimination of \(A\) gives (2).
For injective \(J\), \(s\) is injective and
\[
          2\mathrm t\log J-\log 2\ \le\ \tau\log D
                                  \ \le\ 2\tau\log s .              \tag{5}
\]
Use logarithmic order on positive regularizations in (4) and take decreasing limits for the upper bound.

For the other direction put \(K=J^2+\epsilon I\), \(\epsilon>0\), \(g=e^*K^{-1}e\).
Differentiating \(\mathrm t\log(K+t ee^*)\) gives
\[
        \tau(e^*(K+t ee^*)^{-1}e)=\tau(g(I+tg)^{-1}).
\]
Use the [bounded resolvent derivative](Yin_C_A1681_v1.md#bounded-positive-logarithm), cyclicity and
\((K+t ee^*)^{-1}e=K^{-1}e(I+tg)^{-1}\).
Integration from zero to one gives
\[
           \mathrm t\log K-\mathrm t\log(K+ee^*)=
              \tau\log(I+g)^{-1}
                 =\tau\log\big(I-e^*(K+ee^*)^{-1}e\big).
\]
Here \(\tau\log(I+g)^{-1}\) denotes the trace of the logarithm of \((I+g)^{-1}\).
The last positive argument decreases in norm to \(D\).
Its trace logarithm tends to that of \(D\) by comparison with \(D\) and \(D+\eta I\) for arbitrarily small \(\eta>0\), using monotone convergence for scalar spectral cutoffs.
Thus \(\tau\log D=2\mathrm t\log J-\mathrm t\log(J^2+ee^*)\), including divergence to minus infinity.
Since \(J^2+ee^*\le I+ee^*\), this proves (5).

### Producing the coordinates

For a nonzero integral matrix \(P\) with \(k\) columns on \(G\), take \(l=\|P\|_{\ell^1}\) and \(m\) the least power of two at least \(k\).
Pad \(P^*P/l^2\) by zeros to size \(m\), calling the result \(H\).
Use [C1695](Yin_C_A1695_v1.md#statement) with \(r=\operatorname{rk}P\), \(d=\lceil r\rceil-1\).
In \(\Gamma=G*\mathbb F_2\), for each \(j=0,\ldots,d\) take as \(J\) the leading \(j+1\) square compression of \(W^* H W\).
Its leading block of size \(j\) is boundedly invertible when present.
Its \(s\) in (4) is precisely the scalar pivot \(s_j\) of C1695.
In (1) use \(q=(ml)^2\).
By the signed word formula of [C1693](Yin_C_A1693_v1.md#statement) the entries of \(qJ\) are integral and
\[
                        \|L\|_{\ell^1}\le (m^4+m^2)l^2 .           \tag{6}
\]
Indeed each coefficient occurrence in \(P^*P\) contributes at most \(m^2\) choices of output entry and \(m^2\) pairs of signed words in that entry.
The coefficient sum of \(P^*P\) is at most \(l^2\).
A fixed input template permits a common \(l\) at least one bounding the specialized coefficient sums, with the same argument and only finitely many output templates.

For the rank assertions, integer ranks of all complex matrices imply the stated alternatives by (2).
Conversely if a complex rank fails to be integral, [C779 (2)](Yin_C_A0779_v1.md#a-single-direct-power) with lattice parameter one gives a nonintegral rank for an integral matrix on a finite direct power.
The class of torsion-free groups and its finitely presented subclass are closed under finite direct powers and adjoining two free generators.
For the latter operation use cyclic reduction of free product words and adjoining generators without relators.
Apply the construction to this integral matrix.
At \(j=d\), (2) and C1695 give \(\operatorname{rk}D=r-d\in(0,1)\).
In the finitely presented case embed the result in the group of C413.
Restriction to the subgroup is a direct sum of regular copies on right cosets, preserving the trace on the subgroup, all gaps and the formula for \(D\).
This proves all assertions concerning rank.

### The logarithmic assertions

A lower bound \(-F(n,u)\) for \(\mathcal P_\Gamma(qJ)\) at size \(n\) and coefficient sum at most \(u=\|L\|_{\ell^1}\) gives the lower bound
\[
                        -2F(n,u)-2n\log u-\log 2
\]
for \(\tau\log D\) in (5), since \(q\le u\).
The same argument transfers individual finiteness.

For the converse, first assume just the individual test for injective \(J\).
For any square injective integral \(P\), \(r=k\), so all the constructed \(J\) are injective by C1695.
Equation (5) gives finiteness for all \(s_j\), hence for \(H\) by [C1695 (2)](Yin_C_A1695_v1.md#statement) and thus for \(P\).
This suffices for individual finiteness for every integral matrix in the class by [C461](Yin_C_A0461_v1.md#statement) since it includes every injective integral Gram matrix.

For uniformity suppose \(-B(n_0,u_0)\), with \(B\ge0\), bounds \(\tau\log D\) from below in all injective tests of sizes \(n\le n_0\) and coefficient sum at most \(u_0\).
Bounds given separately at each integer size and sum can be replaced by finite maxima.
By the individual result and [C1396 at parameter one](Yin_C_A1396_v1.md#statement), all torsion-free groups have integer ranks.
Indeed a failure on a finitely generated group would yield an injective integral Gram matrix with divergent negative logarithm by integrating the lower mass bound there, and every finite matrix is supported on a finitely generated subgroup.
Consequently for any nonzero square integral \(P\) the rank \(r\) is integral and every \(J\) in our construction is injective.
With \(B_0=B(m,(m^4+m^2)l^2)\), (5) and (6) give \(\tau\log s_j\ge-B_0/2\).
Use \(h(1)=0\) and \(h(r/m)\ge0\) for the entropy in C1695.
The convention of A0006 then gives
\[
      2\mathcal P_G(P)-2r\log l
                =\ell^\circ(H)=\sum_{j=0}^{r-1}\tau\log s_j
                                          +m h(r/m)\ge-r B_0/2.
\]
Thus \(\mathcal P_G(P)\ge-k B_0/4\), and the zero matrix needs no test.
Finally bounded integral coefficient sum and bounded size give only finitely many templates when each occurrence may use a separate letter, and any fixed template has bounded coefficient sum.
This applies also to (1) with its distinguished column since \(q\le\|L\|_{\ell^1}\).
It proves the uniform template assertion.

## Current assessment

[Selected decision](#decision-reviewed-surjective-coordinate)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:09 |
| status | open |
| reason | The projection calculation, both directions in the rank and determinant tests, costs and use of the class-wide inputs await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Complex rank integrality and the two torsion-free determinant questions tested by the last kernel coordinate of a surjective system with one more column than rows. |
| argument | [Argument](#argument) | Calculate the last projection entry, compare its logarithm with two determinants and construct the tests by free Schur elimination with controlled coefficient sum. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A fixed finitely presented torsion-free group containing all finitely presented torsion-free groups. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Passage from injective Gram matrices to individual finiteness on the torsion-free class. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Integral rank tests on a finite direct power in the torsion-free case. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | At parameter one, a nonintegral rank forces a divergent injective Gram matrix on a torsion-free group, including for finitely generated input. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Resolvent differentiation for bounded positive invertibles and logarithmic order. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Explicit integral coefficients of the scaled dyadic basis. |
| dependency | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Free scalar pivots, bounded leading inverses, rank and total logarithm. |

### Decision reviewed-surjective-coordinate

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:18 |
| status | proved |
| reason | I accept the proof after verifying the output gap, the last coordinate formula and both bounds in (5). The uniform converse first obtains individual finiteness and uses C1396 to establish integer rank before treating singular inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Complex rank integrality and the two torsion-free determinant questions tested by the last kernel coordinate of a surjective system with one more column than rows. |
| argument | [Argument](#argument) | Calculate the last projection entry, compare its logarithm with two determinants and construct the tests by free Schur elimination with controlled coefficient sum. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A fixed finitely presented torsion-free group containing all finitely presented torsion-free groups. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Passage from injective Gram matrices to individual finiteness on the torsion-free class. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Integral rank tests on a finite direct power in the torsion-free case. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | At parameter one, a nonintegral rank forces a divergent injective Gram matrix on a torsion-free group, including for finitely generated input. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Resolvent differentiation for bounded positive invertibles and logarithmic order. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Explicit integral coefficients of the scaled dyadic basis. |
| dependency | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Free scalar pivots, bounded leading inverses, rank and total logarithm. |
| review | [R1657](../audits/reviews/Yin_R_A1657_v1.md#finding) | Both directions for all rank, individual, uniform and template assertions, including the seven cited interfaces. |
