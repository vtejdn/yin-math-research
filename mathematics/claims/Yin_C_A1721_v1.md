---
author: Yin
---

# Semisimplicity at periodic words raises the threshold to three orbits

At two nonperiodic orbits, vanishing of the extra constant between the singular coordinates suffices for reduction to one group variable.
Semisimplicity at the eigenvalue one for the periodic coefficient products removes that term.
This holds in particular for coefficient matrices with at most one nonzero entry per column.

I obtained the criterion for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
It strengthens [C1718](Yin_C_A1718_v1.md#statement) for coefficient families satisfying the additional finite test.

## Statement

Take \(T=A_0-\sum_i A_i g_i\) of size \(n\) with complex coefficients, \(A_0\) invertible and group labels in a torsion-free group \(\Gamma\).
Let \(M_i=A_0^{-1}A_i\), and use the counts \(b_k\) and two-sided sequences \(X\) of [C1715](Yin_C_A1715_v1.md#statement).
Suppose \(\limsup b_k^{1/k}\le1\) and \(X\) has finitely many nonperiodic orbits, say \(m\).

For every periodic sequence of \(X\) let \(w\) be one full least period, allowing all starting phases.
Suppose
\[
                        \ker(I-M_w)^2=\ker(I-M_w),                   \tag{1}
\]
where the left side means the kernel of the square.
It suffices to test all words of lengths \(1,\ldots,n\).
This condition is automatic if every \(M_i\) has at most one nonzero entry per column, or if every \(M_i\) has at most one nonzero entry per row.

In the reduction [C1717 (1)–(3)](Yin_C_A1717_v1.md#statement) one can then take
\[
                            Z=\sum_{\alpha=1}^m Z_\alpha v_\alpha     \tag{2}
\]
with no additional constant term.
For \(m\le2\) it follows that the rank \(r=\operatorname{rk}T\) for the trace \(\mathrm t\) summed on diagonals is an integer determined by finitely many group word tests.
The Moore–Penrose inverse and the kernel projections of \(T,T^*\) have entries in the division closure \(D_\Gamma\) of \(\mathbb C\Gamma\) in the affiliated ring.
At \(r>0\),
\[
             \mathrm t\mathbf1_{(0,s]}(|T|)\le C s^{1/r}
                      \quad(0<s\le1),\qquad \mathcal P(T)\ge-Cr ,    \tag{3}
\]
where \(\mathcal P\) is the omitted-zero logarithmic determinant.
The constant is uniform for fixed coefficients.
The case \(r=0\) has \(\mathcal P(T)=0\).
In particular these conclusions hold under (1) and \(\liminf b_k/k<3\) without separate growth or orbit assumptions.

## Argument

### The periodic matrix before taking invariant subspaces

The [count of C1715](Yin_C_A1715_v1.md#counting-and-testing) gives the assertions about growth and \(m\) under the strict threshold, by the same block division argument as there and \(a_k\le b_k\).
Every periodic sequence in \(X\) has period at most \(n\) by [C1715](Yin_C_A1715_v1.md#isolating-nonperiodic-patterns).
For the column condition each product has at most one nonzero entry per column.
Its iterates move each basis vector to a scalar multiple of one basis vector or to zero.
The spans of the vectors on the directed cycles of the resulting partial function give an invariant subspace with nilpotent quotient.
On each cycle the matrix raised to the cycle length is a nonzero scalar times the identity, so each cycle block is diagonalizable over \(\mathbb C\).
This gives (1) since the quotient has only eigenvalue zero.
The row case follows by transposing products.

Consider the periodic matrix \(C\) in [C1716 before the separation into two sides](Yin_C_A1716_v1.md#removing-the-windows-containing-marks).
On a fixed orbit of period \(p\) evaluate all its variables at one and write \(J\) for this constant cyclic matrix.
The matrix \(J^p\) is diagonal in the positions.
Each diagonal block is a restriction of the quotient product \(D_w\) for a length \(p\) periodic word to its corresponding window image.
Indeed the steps prepend successive letters, so the matrix product reads the \(p\) prepended letters in the order they have in the sequence.
The starting and ending length \(s\) windows coincide.
The quotient \(D_w\) is induced by the original product on a common invariant subquotient by C1715.
Thus the minimal polynomial of each diagonal block divides that of the corresponding \(M_w\).
By (1) each such polynomial has at most a simple root at one.
The same is true of \(J^p\) and then of \(J\), since a Jordan chain of length two at one for \(J\) would give one for \(J^p\) in characteristic zero.

### Removing the extra constant

After the separation in C1716, on the orbit at scalar labels one, write
\[
                        J=\begin{pmatrix}J_1&Y_0\\0&J_2\end{pmatrix}.
\]
The two diagonal matrices inherit semisimplicity at one.
Algebraic multiplicity is additive over the two blocks, hence
\[
            \dim\ker(I-J)=\dim\ker(I-J_1)+\dim\ker(I-J_2).
\]
It follows that \(Y_0\ker(I-J_2)\subseteq\operatorname{im}(I-J_1)\).
Indeed projection onto the second space maps \(\ker(I-J)\) into \(\ker(I-J_2)\) with kernel isomorphic to \(\ker(I-J_1)\), so this projection is onto.

In [C1717](Yin_C_A1717_v1.md#gauging-the-periodic-parts) an orbit contributing zero coordinates has group label product \(e\).
After the common change of basis at its positions, its two diagonal blocks and its same-cycle edges between the sides are exactly \(I-J_1,I-J_2,-Y_0\).
The block of these edges between zero coordinates is the induced map from the second kernel to the first cokernel in the chosen bases.
The inclusion just proved makes that map zero.
No other orbit contributes to the extra constant, and the crossing terms retain their individual labels, which may themselves evaluate to \(e\).
This gives (2).

### At most two labels

If \(m=2\), multiply \(Z\) on the left by the scalar unitary \(v_1^{-1}\) to get \(Z_1+Z_2 v_1^{-1}v_2\).
For \(m\le1\) a constant suffices after the same operation when needed.
The unitary change can be applied on the entire second block row of C1717 (2), affecting only \(W,Z\) there and preserving all the required bounds.
It is over the group ring with inverse there.
The [single affine calculation of C1718](Yin_C_A1718_v1.md#a-single-affine-label) now gives the rank and the division closure statements, testing at most one additional group word for each choice of periodic products.
For clarity, that calculation uses just the one-label form and the transfers of C1717.
It selects a full-rank minor of size \(k\) in the residual block, using ordinary complex rank at the identity and rational function rank for a Haar label.
The [compression argument of C1718](Yin_C_A1718_v1.md#keeping-the-exponent-in-the-original-rank) uses this minor and \(Q_1,Q_2\) of C1717, still with \(d_1+k+d_2\le r\).
Its upper tail estimate and integration give (3).

## Current assessment

[Selected decision](#decision-reviewed-periodic-semisimplicity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:11 |
| status | open |
| reason | The extra constant and the application through two orbits await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Removal of the extra constant by periodic semisimplicity, and the two-orbit rank, division closure and power bounds. |
| argument | [Argument](#argument) | Minimal polynomials of periodic window actions, zero kernel-to-cokernel map and the one-variable estimate. |
| dependency | [C1715](Yin_C_A1715_v1.md#decision-reviewed-orbit-count) | Orbit count, periodic length bound and quotient letters. |
| dependency | [C1716](Yin_C_A1716_v1.md#decision-reviewed-orbit-separation) | Periodic window matrix and invariant spaces. |
| dependency | [C1717](Yin_C_A1717_v1.md#decision-reviewed-crossing-pencil) | Common gauge and reduction of the two diagonal families. |
| dependency | [C1718](Yin_C_A1718_v1.md#decision-reviewed-one-orbit) | Single-label rank, inner inverse and compression arguments. |

### Decision reviewed-periodic-semisimplicity

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:13 |
| status | proved |
| reason | The periodic kernel maps onto the second diagonal kernel and kills the extra constant between the zero coordinates. R1681 checks this sufficient condition and the transfers. The introductory sentence now states sufficiency only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Removal of the extra constant by periodic semisimplicity, and the two-orbit rank, division closure and power bounds. |
| argument | [Argument](#argument) | Minimal polynomials of periodic window actions, zero kernel-to-cokernel map and the one-variable estimate. |
| dependency | [C1715](Yin_C_A1715_v1.md#decision-reviewed-orbit-count) | Orbit count, periodic length bound and quotient letters. |
| dependency | [C1716](Yin_C_A1716_v1.md#decision-reviewed-orbit-separation) | Periodic window matrix and invariant spaces. |
| dependency | [C1717](Yin_C_A1717_v1.md#decision-reviewed-crossing-pencil) | Common gauge and reduction of the two diagonal families. |
| dependency | [C1718](Yin_C_A1718_v1.md#decision-reviewed-one-orbit) | Single-label rank, inner inverse and compression arguments. |
| review | [R1681](../audits/reviews/Yin_R_A1681_v1.md#finding) | Independent inspection of the full criterion and applications, including the distinction between sufficiency and necessity. |
