---
author: Yin
---
# Recognizing matrix ranks and tracial laws by one comparison of finite systems

How much more does \(C\) tell us after \(S\) has been observed?
If a change of variables weakens the new observation and strengthens the background, the gain should decrease.
We show that this comparison determines the admissible points in two geometries.
The algebraic one uses factorization and the metric one uses sums of squares.
No representation, power series, continuity, rank inequality or trace is part of the comparison.

## Statement

### Definition of the spectrum of finite systems

Let \(A\) be a unital complex algebra.
Use all finite rectangular matrices over \(A\), including empty ones.
A background is specified by a scalar \(e\) and a preorder \(\preceq\) on observations with the same input width, possibly different output heights.
In the following two cases put
\[
  \begin{array}{c|c|l}
       &e& C\preceq D\\ \hline
   \text{exact constraints}&0&C=UD\text{ for some matrix }U\text{ over }A\\
   \text{quadratic cost}&1&D^*D-C^*C=Z^*Z\text{ for some matrix }Z\text{ over }A .
  \end{array}                                                     \tag{1}
\]
Only the second row requires an involution.
Allowing an arbitrary height for \(Z\) includes all finite sums of hermitian squares.
Write \(S_e=\binom{eI}{S}\), with identity of the input width.

**Definition.**
The spectrum for this background consists of the finite real-valued functions \(V\) on matrices, zero on zero maps, with \(V(1)=1\) and \(V(M\oplus N)=V(M)+V(N)\), satisfying the single comparison
\[
 \boxed{\quad C\preceq DX,\qquad T_e X\preceq S_e
      \quad\Longrightarrow\quad V(C\mid S)\le V(D\mid T),\quad}
 \qquad
 V(C\mid S)=V\binom SC-V(S).                                      \tag{2}
\]
Here \(S,C\) have width \(n\), \(T,D\) have width \(m\), and \(X\) is any \(m\)-by-\(n\) matrix over \(A\).
The topology and order on points are pointwise on matrices.
They give a convex space of points.
Call a point **bounded** if for each \(a\in A\) some \(R_a>0\) satisfies
\[
                    V(ab)\le V(R_a b)\qquad(b\in A).                \tag{3}
\]
This test involves scalar entries only.
Common prescribed bounds may also be used.
In (1) the background enters solely through the preorder and the extra row block in (2).

### Recognition

1. For exact constraints the points are precisely all normalized Sylvester matrix ranks on the underlying algebra.
   They are all bounded.
   The same assertion holds over any unital ring, using \(R_a=1\).
2. For quadratic cost the bounded points are in bijection with the tracial states \(\tau\) on \(A\) for which left multiplication in the GNS representation is bounded for every element.
   No faithfulness or prescribed \(C^*\)-norm is required.
   With \(\mathrm t_n=\operatorname{Tr}_n\otimes\tau\) in the generated tracial von Neumann algebra, the correspondence and its inverse are
   \[
     V(C)=\frac{\mathrm t_n\log(I+C^*C)}{\log 2},\qquad
     \tau(a^*a)=\lim_{h\downarrow0}\frac{\log 2}{h}\,V(\sqrt h\,a).   \tag{4}
   \]
   Operators on the right of the first formula are evaluated in that representation.
   The constants in (3) work exactly when they bound the corresponding operator norms.
   In particular all points in this background are bounded if for every \(a\) one has \(R_a^2-a^*a\) a sum of hermitian squares for some \(R_a\).
3. Both correspondences are affine and natural for pullback by unital homomorphisms preserving the relevant structure.
   For fixed bounds in the second row the topology agrees with pointwise convergence of states.
   Each such point specializes naturally to an exact point by
   \[
           r(C)=\lim_{s\to\infty}\frac{V(sC)}{V(s)},                \tag{5}
   \]
   the tracial rank.
   At every finite \(s>0\), \(V(sC)\) is determined by the single point, and these values recover the entire singular measure including the mass at zero.

## Argument

In either row, use the identity change of variables to see that a zero observation has zero gain and all gains are nonnegative.
Here adding zero rows does not change a value, by direct sum with a matrix of width zero.
With both backgrounds empty, domination of observations implies domination of values.
Extra background rows decrease the gain by (2).

### Exact constraints

With both backgrounds empty we can in fact use any \(X\), so that
\(V(UDX)\le V(D)\).
To see the triangular inequality, first observe \((0,N)\), then \((M,B)\).
Restrict the inputs to the first coordinates by the column inclusion in (2).
It kills the background and shows that the second gain is at least \(V(M)\).
Row permutations preserve values.
Together with direct sums this gives the [Sylvester axioms](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures), including (3) with \(R_a=1\).

Conversely let \(r\) be a Sylvester rank, \(TX=HS\) and \(C=UDX\).
The rank of
\[
        \begin{pmatrix}T&0\\ D&0\\0&S\end{pmatrix}
        \quad\text{equals that of}\quad
        \begin{pmatrix}T&0\\D&DX\\0&S\end{pmatrix}.
\]
Indeed add the first block column times \(X\) to the second, then subtract \(H\) times the last block row from the first.
The triangular bound, applied after reversing the order of row and column blocks if necessary, gives
\[
       r\binom TD+r(S)\ \ge\ r(T)+r\binom{DX}S
                               \ \ge\ r(T)+r\binom SC .
\]
This is (2).
No adjoint symmetry has been used.

### Slopes in a quadratic background

Write \(P\ge0\) for membership in the algebraic cone of hermitian squares at a fixed matrix size, using rectangular factors as in (1).
All order comparisons before representation are in this cone, even when it is not proper.
Since equal Gram matrices give equal values, define
\[
      v(C^*C)=(\log 2)V(C),\qquad
      g_P(Q)=v(P+Q)-v(P)\quad(P,Q\ge0).
\]
In this notation (2) reads
\[
   Q\le X^*D X,\qquad X^*(I+R)X\le I+P
           \quad\Longrightarrow\quad  g_P(Q)\le g_R(D)             \tag{6}
\]
for positive forms \(P,Q,R,D\).
In particular \(0\le g_P(Q)\le v(Q)\) and \(g_P(Q)\) decreases as \(P\) increases.
Taking \(X=\sqrt{1+s}\,I\) and its inverse in the two directions gives
\[
             v(sI+(1+s)P)=v(sI)+v(P) \qquad(s\ge0).                \tag{7}
\]
Consequently \(u\mapsto v(e^u-1)\) on the nonnegative real line is additive and increasing.
Its value at \(\log 2\) is \(\log 2\), so rational approximation and direct sums give \(v(sI_n)=n\log(1+s)\).
A second consequence of (7) is
\[
                   g_P(s(I+P))=n\log(1+s).                       \tag{8}
\]

Assume (3).
For a scalar \(a\), \(v(h a^*a)\le\log(1+hR_a^2)\).
For a row \(a=(a_1,\ldots,a_n)\), \(a^*a\le n\operatorname{diag}(a_j^*a_j)\) by summing the squares of all pairwise differences of the coordinate rows \(a_j e_j^{\mathsf T}\), where \(e_j\) is a standard scalar column.
Subadditivity of \(v\) follows from \(g_P(Q)\le v(Q)\).
Decomposing into rows now gives \(v(hQ)=O_Q(h)\) for every \(Q\ge0\).
For \(s\ge0\), the function \(v(P+sQ)\) is therefore Lipschitz.
It is concave since equal forward increments decrease, first giving midpoint concavity and then concavity by continuity.
In particular
\[
                  d_P(Q)=\lim_{h\downarrow0}h^{-1}g_P(hQ)
\]
exists, is finite, is positively homogeneous, and decreases with the background.

Here is the additivity step that makes this comparison restrictive.
The function \(d_P\) itself has diminishing increments, by passing to the limit in the corresponding inequalities for \(v\).
In particular it is concave on each ray with an arbitrary positive base, also directly by taking limits of the concave functions of the ray parameter.
For \(A_1,A_2\ge0\) and \(s>0\),
\[
 d_P(sA_1+A_2)-d_P(sA_1)
       =\frac{d_P(A_1+s^{-1}A_2)-d_P(A_1)}{s^{-1}} .
\]
The left side decreases with \(s\), whereas the right side increases by concavity.
Their common value is constant.
At \(s\downarrow0\) the left side tends to \(d_P(A_2)\) since \(d_P\) is increasing and subadditive.
This proves additivity.
It extends \(d_P\) uniquely to a positive complex linear functional on the full matrix algebra, by differences on the selfadjoint part and then complex linearity.
Indeed \(4a=(a+I)^2-(a-I)^2\) for \(a=a^*\), and equality of two differences is equality after cross addition.

Write \(\theta_n=d_0\) at size \(n\).
Then \(0\le d_P\le\theta_n\) as positive functionals and \(d_P(I+P)=n\) by (8).
Scalar unitary changes of variables preserve \(\theta_n\) by (6).
Averaging over the diagonal signs removes all off-diagonal entries, and direct sums give \(\theta_n=\operatorname{Tr}_n\otimes\tau\), with \(\tau=\theta_1\) a state.
From (3) on replacing \(b\) by \(\sqrt h\,b\) we obtain
\[
                 \tau(b^*a^*ab)\le R_a^2\tau(b^*b).                \tag{9}
\]
This constructs the bounded left representation on the completion of \(A\) modulo the null space of the form \(\tau(b^*c)\).

### Why the state is tracial

All \(d_P\) descend continuously to the norm closure of the represented matrix algebra.
Indeed Cauchy–Schwarz gives
\[
 |d_P(Y)|^2\le n\,\theta_n(Y^*Y)\le n^2\|\pi(Y)\|^2
\]
for the representation \(\pi\) from (9).
Positivity passes to the closure by approximating factors of squares there.
The same applies to the positive difference \(\theta_n-d_P\).

For \(a=a^*\in A\), set \(P=t^2 a^2\), \(X=1+it a\) for real \(t\).
Then \(X^*X=1+P\).
For \(Q\ge0\), (6) at first order in the observation gives
\[
             d_P(X^*QX)\le\tau(Q).
\]
But \((\tau-d_P)(1)=t^2 d_P(a^2)\le t^2\tau(a^2)\) by (8).
A positive functional on the norm closure is bounded on positive elements by its value at the identity times their norm, by order.
Thus \(\tau(X^*QX)\le\tau(Q)+O(t^2)\) near zero.
Expanding for both signs of \(t\) gives \(\tau(Qa-aQ)=0\).
The positive cone spans \(A\), so \(\tau\) is a trace.
As in the [tracial GNS construction in C844](Yin_C_A0844_v1.md#which-germs-occur), right multiplication is now bounded by passing to adjoints.
It commutes with the left action, making the cyclic vector separating for the generated von Neumann algebra.
The vector state extends there to a faithful normal trace by separate weak continuity and density.
This reasoning uses the bounds for individual elements and requires no finite generating set.

### The value away from zero

Fix \(P=B^*B\) for \(B\) with \(p\) rows and \(n\) columns.
In the representation put
\[
     Y=\binom{I_n}{B},\quad H=I_n+P=Y^*Y,\quad \Pi=YH^{-1}Y^* .
\]
The graph projection \(\Pi\) lies in the norm closure even if the original algebra lacks the inverse.
In (6) use \(X=Y\), \(R=0\) and take slopes to get
\[
                 d_P(Y^*EY)\le\theta_{n+p}(E)\qquad(E\ge0).          \tag{10}
\]
This holds on the norm closure by approximation.
The two functionals agree on \(\Pi\), since the left side there is \(d_P(H)=n\) and the right side is \(n\) by traciality.
Their positive difference vanishes on the whole corner \(\Pi M_{n+p}(\overline{\pi(A)})\Pi\), by comparison with multiples of \(\Pi\) on positive elements.
For any \(Q\ge0\) substitute \(E=YH^{-1}QH^{-1}Y^*\) in that corner.
It follows that
\[
                    d_P(Q)=\theta_n((I_n+P)^{-1}Q).                \tag{11}
\]
In particular the right derivative of \(v(sP)\) is the continuous function \(\theta_n((I+sP)^{-1}P)\).
Concavity bounds each secant slope by the two endpoint right derivatives.
Integration from zero to one and scalar spectral calculus give \(v(P)=\theta_n\log(I+P)\).
This proves necessity and uniqueness in (4).

### Sufficiency and recovery

Conversely a tracial state with bounded left action defines (4).
It is normalized, respects direct sums and satisfies (3) for the asserted constants by \(b^*a^*ab\le R_a^2 b^*b\) in the representation.
For positive forms \(P,Q\) its increment is
\[
         g_P(Q)=\mathrm t_n\log(I+(I+P)^{-1/2}Q(I+P)^{-1/2}).
\]
Indeed along the segment from \(I+P\) to \(I+P+Q\) the trace logarithm has derivative \(\mathrm t_n((I+P+tQ)^{-1}Q)\).
One can expand \(\log\) in powers about a scalar larger than all the norms along the segment.
After rescaling, the series and its termwise derivatives converge uniformly since the segment is bounded below by \(I\).
Cyclicity gives the derivative displayed above.
It is unchanged by the fixed congruence with \((I+P)^{-1/2}\).
The same derivative proves trace monotonicity on positive invertibles along any positive increment.

Under (6) the represented \(K=(I+R)^{1/2}X(I+P)^{-1/2}\) is a contraction.
Write \(L=(I+R)^{-1/2}D(I+R)^{-1/2}\).
The form added to \(I\) in the increment is at most \(K^*LK\).
The trace of \(\log(I+K^*LK)\) equals that of \(\log(I+L^{1/2}KK^*L^{1/2})\) by cyclicity on powers and polynomial approximation with zero constant term for \(\log(1+x)\).
The last added form is bounded by \(L\).
This gives (6) and hence (2).
If \(R_a^2-a^*a\) is already a sum of squares in the algebra, (3) follows from (2) with empty backgrounds and \(X=1\).

Entrywise homomorphisms preserve the indicated comparisons and the formulas commute with restriction.
The scalar test (3) survives pullback.
Affineness and continuity from traces to values at fixed bounds follow by polynomial approximation on a common bounded interval, using a common bound for each of the finitely many entries.
In the converse direction the error in the slope in (4) at \(h>0\) is at most \(hR_a^4/2\) by the scalar logarithm estimate.
Polarization gives continuity on the entire algebra.
For each fixed pair of laws use their larger entry bounds to obtain affineness without a globally prescribed bound.

For fixed \(C\), the Taylor coefficients of \((\log 2)V(\sqrt h\,C)\) at zero give the traces of all positive powers of \(C^*C\).
The zeroth moment is the input width.
Polynomial approximation on a compact interval determines the measure, including any atom at zero.
Dividing by \(\log(1+s^2)\) in the integral of \(\log(1+s^2 x)\) gives the mass on \(x>0\) by bounded convergence at large \(s\).
This gives (5) with the summed matrix trace.
The tracial rank is a Sylvester rank by [C844](Yin_C_A0844_v1.md#ranks-and-rational-charts) applied to the finitely many entries of each test.
The statements include empty inputs and outputs, which contribute zero.

## Current assessment

[Selected decision](#decision-reviewed-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:08 |
| status | open |
| reason | The comparison is proposed as an intrinsic recognition theorem for the second contract of A0009. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both backgrounds, the scalar boundedness test, the correspondences, naturality, topology and specialization. |
| argument | [Argument](#argument) | Exact elimination, slopes on sums of squares, cyclic symmetry, the graph corner and the converse including recovery. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Definition of normalized Sylvester rank in Section 2.4. |
| dependency | [C844 tracial representation](Yin_C_A0844_v1.md#which-germs-occur) | Bounded left and right actions, separating trace vector and extension to the generated von Neumann algebra. |
| dependency | [C844 matrix rank](Yin_C_A0844_v1.md#ranks-and-rational-charts) | Sylvester axioms for the tracial rank used in (5). |

### Decision reviewed-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:14 |
| status | proved |
| reason | The same comparison gives elimination for exact constraints and positive additive slopes for quadratic observations. The change by an imaginary selfadjoint multiple forces a trace, and equality on the graph corner recovers all increments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both backgrounds, the scalar boundedness test, the correspondences, naturality, topology and specialization. |
| argument | [Argument](#argument) | Exact elimination, slopes on sums of squares, cyclic symmetry, the graph corner and the converse including recovery. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Definition of normalized Sylvester rank in Section 2.4. |
| dependency | [C844 tracial representation](Yin_C_A0844_v1.md#which-germs-occur) | Bounded left and right actions, separating trace vector and extension to the generated von Neumann algebra. |
| dependency | [C844 matrix rank](Yin_C_A0844_v1.md#ranks-and-rational-charts) | Sylvester axioms for the tracial rank used in (5). |
| review | [R1018](../audits/reviews/Yin_R_A1018_v1.md#finding) | Both directions in both backgrounds, graph corners, topology, recovery, empty dimensions and the three cited inputs. |
