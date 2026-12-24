---
author: Yin
---
# Measuring affine displacements by differentiating a finite system on its kernel

Let a discrete group act by affine isometries of a real Hilbert space.
The squared norm of the differentiated equations on their common kernel equals a signed sum of squared displacements with coefficients read off from the kernel projection.
It controls all displacements along a finite set of generators of the Fourier support groupoid of that projection.
The estimate works even when zero is an accumulation point of the positive spectrum and the cocycle is unbounded.
For linear actions it gives an order comparison in the full group \(C^*\)-algebra.

I developed this result on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines the kernel argument of [C923](Yin_C_A0923_v1.md#the-two-kernel-projections) with the support question in [C1599](Yin_C_A1599_v1.md#exact-kernels).

## Statement

### A generating set from row relations

Use \(A\in M_{m,n}(\mathbb CG)\) for any discrete group \(G\).
Write \(B=A^*A,\ P=\mathbf1_{\{0\}}(B)\) and \(M_G\) for the group von Neumann algebra with its group trace \(\tau\), summed on matrix diagonals.
Use left convolution \(u_g\), arrows \(e=(i,g,j)\), Fourier coefficients \(A_e\) and the groupoid \(\Gamma(P)\) of [C1599](Yin_C_A1599_v1.md#arrows-and-coefficient-pairings).
Use the \(s\ge1\) nonzero terms of \(A\) after collection.
The all-zero matrix has trivial conclusions.
For each row \(i\), consider the finite list of Hilbert vectors
\[
             r_e=u_g e_j^*P\in L^2(M_G)^{1\times n}
             \qquad(e=(i,g,j),\ A_e\ne0)
\]
where \(e_j\) denotes a standard column.
A circuit is a minimal linearly dependent sublist in one row over \(\mathbb C\), allowing a singleton zero.
Let \(T\) consist of all arrows
\[
         e^{-1}f=(j,g^{-1}h,k)
       \quad\text{for distinct } e=(i,g,j),\ f=(i,h,k)
                    \text{ in a common circuit}.
\]
Then \(\Gamma(P)=\langle T\rangle\).

### An estimate uniform over actions

Use any action \(\alpha_g v=\pi(g)v+b(g)\) by affine isometries of a real Hilbert space \(V\).
Choose points \(v_j\) at input coordinates and \(w_i\) at outputs.
For an arrow of \(A\) put \(d_e=\alpha_g v_j-w_i\).
For an arrow of a square matrix on inputs put \(d_e=\alpha_g v_j-v_i\).
Define
\[
 \delta(A)_{ij}=\sum_g A_{(i,g,j)}\,d_{(i,g,j)}\otimes u_g,\quad
 E=\|\delta(A)P\|_2^2,\quad D=\max_{e\in T}\|d_e\|.
\]
The product on the right acts by ordinary matrix multiplication on the second tensor factor.
Use the complexification of \(V\), sum squared norms over all entries and take an empty maximum to be zero.
In particular \(E\) is independent of the output points since \(AP=0\).

Let \(\sigma\) be the smallest singular value over all **nonempty independent** sublists in the individual rows, using the map from Euclidean coefficients to their linear combination.
Take \(\sigma=1\) if there is no such sublist.
Thus \(0<\sigma\le1\).
Write \(b_A(t)=\tau(\mathbf1_{(0,t)}(|A|))\) and \(\|A\|_1=\sum_e |A_e|\).
Then
\[
  2E=-\sum_{e\in\operatorname{supp}B}
               \operatorname{Re}(B_e\overline{P_e})\,\|d_e\|^2,            \tag{1}
\]
and for every \(t>0\) with \(b_A(t)\le\sigma^4/(4s^2)\),
\[
        \frac{t\sigma^2}{2s}D\ \le\ \sqrt E\
                                     \le\ s\|A\|_1D.                     \tag{2}
\]
Such \(t\) always exist.
In particular \(\delta(A)P=0\) if and only if every arrow \((i,g,j)\) of \(\Gamma(P)\) satisfies \(\alpha_g v_j=v_i\).

### Full group algebra

Write \(L\) for the matrix over \(\mathbb RG\) with Fourier coefficients \(\operatorname{Re}(B_e\overline{P_e})\) and put
\[
    \Delta_T=\sum_{(i,g,j)\in T}(u_g e_j^*-e_i^*)^*(u_g e_j^*-e_i^*).
\]
In \(M_n(C^*(G))\) with the full norm one has
\[
 \frac{t^2\sigma^4}{4s^2\max(1,|T|)}\Delta_T\ \le\ L\
                       \le\ s^2\|A\|_1^2\Delta_T                        \tag{3}
\]
for the same \(t\).
The conclusion includes representations which do not factor through the reduced algebra.

## Argument

### Splitting rows

Connect two indices of a row if they lie in a common circuit and take connected components.
The spans for different components form a direct sum.
Indeed every relation is a sum of relations on circuits contained in its support, by subtracting multiples of such relations to remove one term at a time.
In particular each part of the row of \(A\) cut down to one component still annihilates \(P\).
Stacking all the parts as separate rows gives a matrix \(A_0\) with the same kernel, since adding the parts back recovers \(A\).
The Gram matrix \(A_0^* A_0\) has support in \(\langle T\rangle\).
Matrix units with labels in a subgroupoid span a star algebra, and taking the kernel projection by bounded functional calculus preserves this support condition by weak closure.
Thus \(\Gamma(P)\subseteq\langle T\rangle\).

On any circuit of size at least two the graph connecting nonorthogonal pairs is connected.
Otherwise the minimal relation would split across orthogonal subspaces.
For \(e,f\) as in the definition of \(T\), the inner product linear in the first variable is
\[
              \langle r_e,r_f\rangle
                =\tau(u_g P_{jk}u_h^*)=P_{e^{-1}f}.
\]
Chaining the arrows from nonorthogonal pairs proves the reverse inclusion.
In a component the transported points \(\alpha_g v_j\) have diameter at most \(sD\), by the triangle inequality along simple paths.
Subtracting the same vector from all displacements in one component has no effect after multiplication by \(P\).
Since \(\|r_e\|_2\le1\), this proves the upper bound in (2).

### A differentiated relation

For any finite row \(C\) over the group algebra with \(CP=0\), use the same input points and any output point for \(\delta(C)\).
Suppose \(H\) is a bounded row over \(M_G\) with \(m+1\) entries such that \(H\binom AC=0\).
Then
\[
                        H\cdot\binom{\delta(A)P}{\delta(C)P}=0,           \tag{4}
\]
where the dot uses the left action of \(u_g\) by \(\pi(g)\otimes u_g\).

Indeed this action commutes with the ordinary right action and is normal, as conjugating by \(\xi\otimes u_h\mapsto\pi(h)^{-1}\xi\otimes u_h\) gives the ordinary left action.
Use the disjoint union of input and output coordinates and assign the indicated point \(p_i\) to each coordinate.
The rule on the full square algebra sending \(E_{ij}u_g\) to
\[
                  (\alpha_g p_j-p_i)\otimes E_{ij}u_g
\]
is a derivation into the corresponding Hilbert bimodule by the cocycle identity.
It is closable from \(L^2\), since each output Fourier coordinate depends continuously on a single input coordinate.
Apply the two-kernel argument of [C923](Yin_C_A0923_v1.md#the-two-kernel-projections) to the matrix with only block \(\binom AC\) filled in.
On the input block the kernel projection is \(P\).
The row \(H\) on the output block factors through the adjoint kernel projection, giving (4).

Take \(Q=\mathbf1_{(0,t)}(|A|)\) and let \(R\in M_G\) be the range projection of \(CQ\).
Then \(\tau(R)\le b_A(t)\).
Write \(Z\) for the inverse of \(A\) on the spectral subspace \(|A|\ge t\), extended by zero on the orthogonal complement of its image.
Thus \(ZA=1-P-Q\) and \(\|Z\|\le1/t\).
Putting \(H=(-(1-R)CZ,1-R)\) in (4) gives
\[
             \|(1-R)\cdot\delta(C)P\|_2
                        \le \frac{\|C\|_1}t\sqrt E.                       \tag{5}
\]
For a single tensor \(\xi\otimes u_g\) the norm after the twisted left projection \(R\) is \(\|\xi\|\sqrt{\tau(R)}\), by the conjugation above.
Right multiplication by \(P\) is contractive.
Consequently, if each displacement in \(C\) has norm at most \(a\),
\[
                \|R\cdot\delta(C)P\|_2
                          \le a\|C\|_1\sqrt{b_A(t)}.                     \tag{6}
\]
In particular every finite row annihilating \(P\) satisfies \(\delta(C)P=0\) when \(E=0\), by letting \(t\) decrease to zero.

### Testing a circuit

Suppose \(D>0\) and take a circuit with a pair attaining \(D\).
Use the coefficients of a relation on this circuit as the row \(C\), with the original columns and labels and largest absolute coefficient one.
Then \(CP=0\), \(\|C\|_1\le s\), and every coefficient on the circuit has absolute value at least \(\sigma\).
For a coefficient smaller than one, the other vectors are independent and the remaining coefficient vector has norm at least one.
Their linear combination thus has norm at least \(\sigma\), while the omitted vector has norm at most one.

Set the output point for \(C\) equal to the transported point at one end of the pair.
All displacements have norm at most \(D\) and the other end has norm \(D\).
Removing the first end leaves independent vectors with least singular value at least \(\sigma\).
Tensoring this lower bound with the identity on the coefficient Hilbert space gives
\[
                       \|\delta(C)P\|_2\ge\sigma^2 D .
\]
Combining (5) and (6) at \(a=D\) proves the lower bound in (2).
Continuity of the finite trace on decreasing projections gives \(b_A(t)\to0\) as \(t\downarrow0\).
The zero condition follows by composition and inversion of the isometries.

### The signed sum

For each row, \(\sum_e A_e r_e=0\) with the sum over that row.
Expanding the squared norm of \(\sum_e A_e d_e\otimes r_e\) therefore gives
\[
  -\frac12\sum_{e,f}\operatorname{Re}
       (A_e\overline{A_f}\langle r_e,r_f\rangle)\,\|d_e-d_f\|^2
\]
using both orders of each pair.
In this formula \(\|d_e-d_f\|=\|d_{e^{-1}f}\|\).
Collecting by the difference arrow gives (1).

The matrix \(L\) is self-adjoint and its real coefficients sum to zero in each row by taking the identity coefficient of \((BP)_{ii}=0\).
For every unitary representation use its underlying real Hilbert space with zero cocycle.
The quadratic form of the represented \(L\) at the vector of input points equals the right side of (1) divided by two, by the zero sums.
That of \(\Delta_T\) is the corresponding sum of squared displacements on \(T\).
The comparison between this sum and its largest term, together with (2) in all unitary representations, proves (3).

## Current assessment

[Selected decision](#decision-reviewed-affine-kernels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T07:05 |
| status | open |
| reason | The use of a moving output point, the spectral cut and the order comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Circuit generators of the Fourier support groupoid, the differentiated norm identity, uniform estimates over affine actions and an order comparison in the full group algebra. |
| argument | [Argument](#argument) | Splitting the equations along linear dependencies and applying the two-kernel argument to a row relation after cutting the low positive spectrum. |
| dependency | [C923](Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | Two kernel projections for a closable derivation into a Hilbert bimodule with normal actions, as proved in its argument. |
| support | [C1599](Yin_C_A1599_v1.md#decision-reviewed-negative-arrows) | Arrow conventions and the support question for exact kernels. |

### Decision reviewed-affine-kernels

| Field | Value |
| --- | --- |
| date | 2026-12-24T07:11 |
| status | proved |
| reason | I accept the proof. The two-kernel identity passes a small derivative to every circuit relation after a spectral cut, and each circuit tests the displacement of its two farthest transported points. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Circuit generators of the Fourier support groupoid, the differentiated norm identity, uniform estimates over affine actions and an order comparison in the full group algebra. |
| argument | [Argument](#argument) | Splitting the equations along linear dependencies and applying the two-kernel argument to a row relation after cutting the low positive spectrum. |
| dependency | [C923](Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | Two kernel projections for a closable derivation into a Hilbert bimodule with normal actions, as proved in its argument. |
| support | [C1599](Yin_C_A1599_v1.md#decision-reviewed-negative-arrows) | Arrow conventions and the support question for exact kernels. |
| review | [R1560](../audits/reviews/Yin_R_A1560_v1.md#finding) | Independent inspection of the circuit generators, the bimodule argument, the spectral estimate, the sign and positivity in all representations. |
