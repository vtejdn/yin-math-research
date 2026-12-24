---
author: Yin
---

# The cost of the kernel at the two attachments of a negative square

The denominator from an ordinary pivot need not measure the whole loss at a kernel.
One must also account for the lengths of the two propagated vectors and the sizes of their end values.
In the comparison below the complete coefficient factor is the product of two Euclidean lengths.
It applies even if the two entries used for the pivot are the smaller ones.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use [the two cross minors of C1776](Yin_C_A1776_v1.md#the-two-cross-minors) and [the matching tables of C1777](Yin_C_A1777_v1.md#two-matching-tables-on-the-negative-square).

## Statement

Use the signed square \(H=\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\), with rows \(R_1,R_2\) and columns \(C_1,C_2\).
Use two disjoint signed bipartite attachments \(X,Y\), one for each pair of ports in one of the following orders.
Each attachment uses one incidence to an internal vertex at each of its ports and has no other contact with \(H\).
All scalar edge weights are signs.
Put one group label \(a\) at the \(R_1\) incidence and \(b\) at the indicated column incidence of \(Y\), always as an entry from column to row.
The two labels generate a noncyclic subgroup of a torsion-free group, and all other labels are trivial.

| Ports of \(X\) | Ports of \(Y\) | Incidence of \(b\) | \(M\) |
| --- | --- | --- | --- |
| \(R_1,R_2\) | \(C_1,C_2\) | \(C_1\) | \(H\) |
| \(R_1,C_1\) | \(R_2,C_2\) | \(C_2\) | \(\left(\begin{smallmatrix}-2&1\\-1&1\end{smallmatrix}\right)\) |

Take a square matrix \(F\) of size \(N\) given by this graph.
Allow disconnected internal graphs.
Replace \(a,b\) by commuting \(x,y\), and assume the determinant has all four monomials with nonzero coefficients.
Write it, up to sign, as
\[
           (1\ \ x)\operatorname{diag}(p_0,p_1)
                M\operatorname{diag}(q_0,q_1)(1\ \ y)^{\mathsf T}
\]
using the signed attachment factors of C1777 without removing common factors.
The subscripts are the exponents in the matching choices.
Write \(T=u+va+wb+zab\) using these coefficients in order \(1,x,y,xy\), and put
\[
             L=\sqrt{p_0^2+p_1^2}\sqrt{q_0^2+q_1^2}.
\]
Use left convolution, rank \(\rho\), nullity \(\nu\) and logarithm \(\mathcal P\) omitting zero with summed regular trace.

Assume that at each port the attachment starts with \(m\ge2\) consecutive internal vertices of degree two on paths disjoint through these stretches.
Then for an absolute \(c>0\),
\[
 \begin{split}
           \nu(F)&=\nu(T),\\
           \mathcal P(F)&\ge\mathcal P(T)+\nu(T)\log(c m L).        \tag{1}
 \end{split}
\]
Equality of logarithms holds for \(\nu(T)=0\), and finiteness is simultaneous in general.

For a vector in \(\ker F\) take as end values the two central column values and the two values at the neighboring internal columns along the row incidences.
For a vector in \(\ker F^*\) reverse rows and columns.
If for both kernels every coordinate has norm at most \(D\) times the greatest end norm, \(D\ge1\), then for an absolute \(C\)
\[
           \mathcal P(F)\le\mathcal P(T)+
                                    \nu(T)\log(C D^2 N L).         \tag{2}
\]
The end and coordinate norms are ordinary Hilbert space norms.

## Argument

### Cross pivot and lengths

The matching expansion of [C1777](Yin_C_A1777_v1.md#two-matching-tables-on-the-negative-square) works with the \(Y\) label on the indicated column in both cases.
In the second case using the attachment consumes both its ports or neither, so the variable still records precisely that choice.
All four factors are nonzero and the coefficient table is invertible.
Delete \(R_1\) and the marked column to get the nonsingular ordinary cross pivot \(P\) of C1776.
We have
\[
                          |\det P|=|p_0 q_0|.                       \tag{3}
\]
In the first pairing the remaining port on each side must be used by its attachment, since each attachment takes just one port.
In the second pairing neither attachment can use its remaining port since its internal graph is balanced, and the sole surviving square entry has modulus one.
These are exactly the two choices of exponent zero in each case.

Permute the coordinates to place \(P\) first and write
\[
                     F=\begin{pmatrix}P&U\\ V&Z\end{pmatrix}.
\]
The remaining scalar is \(T/k\), \(|k|=|p_0 q_0|\), by [C1776](Yin_C_A1776_v1.md#the-two-cross-minors).
Thus the nullities agree.
The entire logarithm is
\[
 \mathcal P(T)+\nu(T)\log|k|
   +\tfrac12\mathrm t\log_{\ker T}(\Phi^*\Phi)
   +\tfrac12\mathrm t\log_{\ker T^*}(\Psi^*\Psi),                   \tag{4}
\]
where the traces on the two subspaces are inherited and a zero subspace contributes zero.
The maps to the two kernels of the square are
\[
     \Phi(h)=(-P^{-1}Uh,h),\qquad
     \Psi(f)=(-(P^{-1})^*V^* f,f).
\]
This is precisely the [singular corner formula of C1776](Yin_C_A1776_v1.md#cost-at-a-singular-corner).
In particular finiteness is simultaneous.

### Values at the four ports

Write \(P_1=|p_1/p_0|\) and \(Q_1=|q_1/q_0|\).
For \(\Phi(h)\) the greatest end norm is comparable with \((1+Q_1^2)^{1/2}\|h\|\), with absolute constants.
For \(\Psi(f)\) it is comparable with \((1+P_1^2)^{1/2}\|f\|\).
Here are the details.

For the first pairing, \(h\) is the value at \(C_1\).
The internal matrix of \(Y\) has one more row than column.
Its two maximal minors deleting respectively the neighbors of \(C_1,C_2\) have moduli \(|q_1|,|q_0|\) by forced matching.
Thus the internal equations on that attachment require the norm at \(C_2\) to be \(Q_1\|h\|\).
Indeed the signed maximal minors give a vector in the left kernel by determinant expansion with a repeated column, and the term from \(C_1\) includes just a unitary and a sign besides its coefficient.
The two row incidences then give end values bounded by the sum of the two central column norms, by the central equations.
For the adjoint, \(f\) is at \(R_1\) and transposing the internal matrix of \(X\) gives the same calculation with \(P_1\).

For the second pairing \(h\) is at \(C_2\).
The internal matrix of \(Y\) has determinant of modulus \(|q_0|\).
Its inverse entry between the two neighbors at the ports has modulus \(Q_1\) by the cofactor formula, since removing both neighbors gives the modulus \(|q_1|\).
Consequently the value at the neighboring column of \(R_2\) has norm \(Q_1\|h\|\).
The equation at \(R_2\) bounds the norm at \(C_1\) by \((1+Q_1)\|h\|\), and the equation at \(R_1\) bounds the remaining end norm by \((2+Q_1)\|h\|\).
In the adjoint start at \(R_1\), use the inverse entry through \(X\) to the row next to \(C_1\), and then use the two central column equations in order \(C_1,C_2\).
This gives the assertion with \(P_1\).

Along a degree-two stretch every second value has the same norm by the intervening equation with unitary coefficients.
Hence the squared norm of either image is at least \(\lfloor m/2\rfloor\) times the squared greatest end norm.
Under the additional assumption it is at most \(ND^2\) times that squared end norm.
These are operator inequalities on the two kernel subspaces.
They have the same trace \(\nu(T)\), by polar decomposition.
Putting the estimates in (4) and using
\[
           |k|\sqrt{1+P_1^2}\sqrt{1+Q_1^2}=L
\]
proves both inequalities.

## Current assessment

[Selected decision](#decision-reviewed-kernel-price)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:07 |
| status | open |
| reason | The exact pivot and the two estimates at the endpoints await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Kernel cost with the Euclidean norms of the two coefficient pairs, including the upper bound under end-value control. |
| argument | [Argument](#argument) | Cross pivot at two square vertices, complementary attachment minors, endpoint values and propagation along degree-two paths. |
| dependency | [C1776](Yin_C_A1776_v1.md#decision-reviewed-two-terms) | Cross pivot giving the ordered product and exact metric terms at a kernel. |
| dependency | [C1777](Yin_C_A1777_v1.md#decision-reviewed-two-ratios) | Signed matching expansions on the two pairings of square vertices. |

### Decision reviewed-kernel-price

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:10 |
| status | proved |
| reason | I accept the bounds after checking the scalar order in both pairings, the two complementary minors and the propagated lengths against R1744. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Kernel cost with the Euclidean norms of the two coefficient pairs, including the upper bound under end-value control. |
| argument | [Argument](#argument) | Cross pivot at two square vertices, complementary attachment minors, endpoint values and propagation along degree-two paths. |
| dependency | [C1776](Yin_C_A1776_v1.md#decision-reviewed-two-terms) | Cross pivot giving the ordered product and exact metric terms at a kernel. |
| dependency | [C1777](Yin_C_A1777_v1.md#decision-reviewed-two-ratios) | Signed matching expansions on the two pairings of square vertices. |
| review | [R1744](../audits/reviews/Yin_R_A1744_v1.md#finding) | Independent inspection of both pairings, the proof of the kernel formulas and bounds, and the invoked determinant comparisons. |
