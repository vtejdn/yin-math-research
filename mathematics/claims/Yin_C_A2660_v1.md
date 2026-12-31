---
author: Yin
---

# From a disappearing kernel to a divergent logarithm near a torsion-free marking

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), [C2179](Yin_C_A2179_v1.md#statement) obtains a fixed integral matrix with divergent logarithm on markings converging to a torsion-free solvable group.
The examples there use marked elements of increasing prime order.
We give a conditional version with all nontrivial torsion of order two and no such element in any fixed ball at late stages.
It suffices to find a kernel for one fixed matrix that disappears at a torsion-free limit.
The calculation below controls the logarithm at the limit from the same input.

## Statement

Let \(G_i\) converge as finitely marked groups to a torsion-free \(G_\infty\).
Assume all finite orders in the \(G_i\) divide two.
For left convolution use group trace summed on matrix diagonals, \(\nu(T)\) for kernel dimension,
\[
              b_T(s)=\operatorname{Tr}\mathbf1_{(0,s]}(|T|)
\]
and \(\mathcal P(T)\) for the integral of the logarithm on positive singular values.

Suppose a fixed rectangular integral word matrix \(X\) satisfies
\[
           \theta_i=\nu_{G_i}(X)>0\quad\text{infinitely often},
           \qquad \nu_{G_\infty}(X)=0.                              \tag{1}
\]
Restrict to the positive subsequence and omit finitely many terms.
For any positive integers \(N_i\to\infty\) and fixed \(0<\gamma<10^{-9}\) there are new markings \(H_i\to H_\infty\) and one integral Gram word matrix \(B\) with the following properties.

* The \(H_i\) still have all finite orders dividing two, and \(H_\infty\) is torsion-free.
  Thus the tests of [C2652](Yin_C_A2652_v1.md#statement) for all Gaussian Gram matrices and all substitutions of Gaussian Hermitian matrices over free groups hold throughout.
  All moments of any fixed finite list of word matrices through any fixed degree agree eventually with the limiting ones.
* Write \(B_i,B_\infty\) for the evaluations.
  All are injective, and for some \(a>0\) and all sufficiently large \(t\), independently of \(i\),
  \[
               b_{B_i}(e^{-t})\ge a\theta_i^{N_i+2} t^{-1+\gamma}.
                                                                         \tag{2}
  \]
  In particular \(\mathcal P(B_i)=-\infty\) at every retained stage.
* For an integer \(q\ge1\) and \(c>0\), for \(0<s\le1\),
  \[
               b_{B_\infty}(c s^{4q})\le q b_{X_\infty}(s).           \tag{3}
  \]
  In particular a gap at zero, a power upper bound at zero or finiteness of the logarithm at \(X_\infty\) implies the respective property at \(B_\infty\), allowing a change of power.

The hypothesis (1) is left open here.
There is no assertion of divergence on a torsion-free group.

## Argument

### Endpoint probabilities from the kernel

The Gram matrices for \(X\) have a common norm bound and their moments converge by finite word tests.
Hence the spectral measures converge weakly by polynomial approximation.
Upper semicontinuity of the mass at zero gives \(\theta_i\to0\), and we use just \(0<\theta_i<1/2\) and \(\theta_\infty=0\).

For each input group \(G\), including the limit, use \(K=(G*\langle w\rangle)*\langle u\rangle\) with two free infinite cyclic factors.
For \(l\) input coordinates of \(X\) put
\[
  \begin{split}
       V&=(1,w,\ldots,w^{l-1}),\qquad P=X^*X,\qquad S=P+V^*V,\\
       x&=1-VS^{-1}V^*,\qquad x'=uxu^{-1},\\
       A&=x^2+(x')^2,\qquad f=x A^{-1}x .
  \end{split}                                                         \tag{4}
\]
Use affiliated inverses.
By [C248 v2 (8)–(9)](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar), \(S\) is injective and \(x\) is a positive contraction of nullity \(\theta\).
Here \(\theta\) is the corresponding input nullity.
The free conjugate calculation of [C429 (1)](Yin_C_A0429_v1.md#halving-an-unknown-nullity) gives injectivity of \(A\), \(0\le f\le1\) and
\[
                         \nu(f)=\nu(1-f)=\theta .
\]
This holds also at the limit.

### Putting the divergent input at a distance

Use the fixed input \(Y\) on \(Q=Q_2\) at the end of [the input construction of C2179](Yin_C_A2179_v1.md#supplying-the-inputs-uniformly-in-the-prime), before insertion in its (9).
It is a square integral word matrix of identity augmentation, injective with \(b_Y(e^{-t})\ge a_0 t^{-1+\gamma}\) for all sufficiently large \(t\) and some \(a_0>0\).
All finite subgroups of \(Q\) are elementary abelian of exponent dividing two.
Use exactly the first factor and the word system of [C2179 (4)](Yin_C_A2179_v1.md#an-input-at-one-distance).

In detail the new group is
\[
                H_i=(V(Q)\wr\mathbb Z)\times(K_i\wr\mathbb Z)
\]
with restricted direct sums.
In the first factor the marks are \(a'=a_0', b'=b_{-N_i}',v\), where \(a_j',b_j'\) denote the two infinite order generators of \(V(Q)\) at site \(j\) and \(v\) shifts sites up by one.
In the second factor take the marked generators of \(G_i\), \(w,u\) at the origin and a second shift.
The first factor has marked limit \(\mathbb Z^2\wr\mathbb Z\), since for each bounded word the two types of lamps eventually use disjoint sites and each generates an infinite cyclic group.
The second factor has limit \(K_\infty\wr\mathbb Z\) by free product normal form and the finite lists of lamp words after moving the shift to one end.
The product markings therefore converge to their direct product.
In \(V(Q)\) finite subgroups are conjugate into \(Q\) by the tree argument in C2179.
In the free products finite subgroups likewise fix vertices and are conjugate into factors.
In a wreath product with infinite cyclic shifts a finite subgroup lies in the sum of lamps.
Direct products and restricted sums preserve the restriction on finite orders.
This proves the assertions on groups and hence the formal tests by C2652 and the moment assertion by finite word tests.

For distance \(j\ge0\), C2179 gives an injective pencil
\[
                  M_j=A_0+a'A_1+v^j b' v^{-j} A_2
\]
with fixed integral matrices \(A_0,A_1,A_2\).
Indeed the two lamps recover the original words at \(j=N_i\), and commute at all other distances, giving identity by the recovered words and the augmentation.
Linearizing words adds invertible triangular auxiliary blocks with group units on the diagonal.
At \(j=N_i\) the graph of the word evaluations retains the original input, so \(b_{M_{N_i}}(s)\ge b_Y(s)\) for small \(s>0\).

### The interval equations

Use [C2179 (5)](Yin_C_A2179_v1.md#an-input-at-one-distance) with (4) as the lamp in the second factor.
The independent copies of \(f\) commute and have joint product law by the lamp traces.
Write \(s_j\) for their scalar spectral variables.
With the choice of shift direction there, use the bounded rectangular operator \(Z\) on two vector columns at each site with outputs
\[
 \begin{split}
      &s_j(\xi_{j+1}-v\xi_j)
                 +(1-s_j)((A_0+a'A_1)\xi_j+A_2\zeta_j),\\
      &s_j(\zeta_{j+1}-v\zeta_j)
                 +(1-s_j)(\zeta_{j+1}-b'\xi_{j+1}),\\
      &s_j(1-s_j)(\xi_j,\zeta_j,\xi_{j+1},\zeta_{j+1}).
 \end{split}                                                         \tag{5}
\]
The representation uses expected trace at the origin by the product trace and the vanishing of the trace at every nonzero power of the shift.

Almost surely the edges with \(s_j=1\) form finite runs, since their probability is \(\theta<1\).
They propagate both columns by \(v\).
Any adjacent edge with \(0<s_j<1\) forces both columns there to vanish in the kernel by the last row, hence also throughout the incident intervals.
On an interval with \(j\) edges of weight one and both boundary weights zero, the left equation sets the initial \(\zeta=b'\xi\) and the right equation tests \(M_j\) on the final \(\xi\).
This gives injectivity, also on singleton intervals.
At the limit the last row alone implies injectivity.

At a fixed starting position, \(N_i\) open edges between two zero weights have probability \(\theta_i^{N_i+2}\).
An input for \(M_{N_i}\) lifts by propagation on this interval, retaining its norm at least, with just the output of the final test left.
At a zero weight the two output slots of the first two rows belong to different neighboring intervals.
The lifts on distinct such intervals thus have orthogonal inputs and orthogonal outputs.
Summing the origin trace over the possible positions of the origin in one such interval counts the full dimension of the lifted space once, as in C2179 (6).
It follows by spectral subspace comparison that
\[
                           b_Z(s)\ge \theta_i^{N_i+2}b_Y(s)           \tag{6}
\]
for all sufficiently small \(s\) uniformly in \(i\).

### An integral matrix and a left inverse at the limit

Build an integral linear system \(J\) for (5).
For each application of \(x\) to \(z\) introduce a column \(d\), residual \(S d-V^*z\) and output \(z-Vd\), and conjugate for \(x'\).
For an application of \(f\) introduce a variable \(p\), residual \(A p-xz\) and output \(xp\).
Expand all instances of \(x,x'\) in these equations by the first rule, including the products defining \(A\).
Treat every occurrence separately in the finite order of evaluation, adding the residuals to the outputs of (5).
This gives a single rectangular integral word matrix.
Eliminating the \(S\) equations first gives the \(A\) equations in triangular order.
Thus the square block of residuals in the auxiliary variables is an affiliated unit.
Its Schur complement is \(Z\).
By [C448 (4)–(5)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), \(J\) is injective and \(b_J(s)\ge b_Z(s)\).
Set \(B=J^*J\).
Then \(b_B(e^{-t})=b_J(e^{-t/2})\), proving (2) by (6).
Its lower estimate has divergent integral in \(t\) at each stage, giving the asserted logarithm.

At the limit \(P,x,x',f,1-f\) are affiliated units.
In the affiliated ring,
\[
 \begin{split}
   x^{-1}&=1+VP^{-1}V^*,\qquad S^{-1}=P^{-1}-P^{-1}V^* x V P^{-1},\\
   A^{-1}&=x^{-1} f x^{-1},\qquad f^{-1}=1+x^{-1}(x')^2 x^{-1},\\
   (1-f)^{-1}&=1+x(x')^{-2}x .
 \end{split}                                                         \tag{7}
\]
The first line follows by multiplying with \(x,S\) using \(S-P=V^*V\).
The second follows from (4).
For the last identity use \(1-f=x A^{-1}(x')^2 x^{-1}\), obtained by expanding \(A\), and invert the product.

A left inverse of \(Z\) at the limit uses only the first two column slots of the last row of (5), applying \((1-f)^{-1}f^{-1}\) to them.
This is the identity on the input after composition with \(Z\), with the lamp evaluated at the origin in the group operator.
To obtain a left inverse \(R\) of \(J\), first eliminate the auxiliary variables using the supplied residuals, subtracting their contributions from the original output.
Apply the left inverse of \(Z\) to recover the original input, then solve for the auxiliary variables.
This is the block Schur elimination and uses just \(S^{-1}\), \(A^{-1}\) and bounded matrices in addition to the left inverse of \(Z\).
By (7), \(R\) is a finite sum of products of bounded matrices with occurrences of \(P^{-1}\).
We may take fixed group translations, \(x,x',f\) among the bounded factors.
Conjugates of an inverse are written with the conjugating unitaries outside.

Count \(q\ge1\) occurrences of \(P^{-1}\), increasing the bound to one if necessary.
Replace each by its restriction off \((0,s^2]\), extended by zero on that spectral subspace.
The resulting bounded matrix \(R_s\) has norm at most \(C s^{-2q}\) for \(0<s\le1\) with \(C\ge1\) independent of \(s\).
For every occurrence, require the partial product to its right after truncation, applied to \(J\xi\), to have zero component on this omitted spectral subspace.
Each condition costs at most \(b_{X_\infty}(s)\) in codimension by the range projection bound for a composition.
Here \(P\) has the input Gram law, unchanged by the free product, the site inclusion and the other direct factor.
On the intersection the truncated computations are exact, so \(R_sJ\xi=\xi\).
Indeed each product is then defined without truncation and agrees on this domain with its affiliated closure.

It follows that \(\|J\xi\|\ge C^{-1}s^{2q}\|\xi\|\) on a subspace of codimension at most \(q b_{X_\infty}(s)\).
The spectral subspace of \(B_\infty\) through \(c s^{4q}\), with \(c=1/(4C^2)\), intersects this subspace only in zero, proving (3).
The gap and power conclusions follow by substitution.
Finally the negative part of the logarithmic integral is the integral of the punctured count at \(e^{-t}\) over \(t>0\) by layer integration.
A linear change of \(t\) in (3) and bounded mass on finite intervals give the finiteness assertion.

## Current assessment

[Selected decision](#decision-reviewed-disappearing-kernel)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:15 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A disappearing positive nullity implies one injective Gram word matrix with divergent logarithm at the retained stages, only order-two torsion, and a limiting count upper bound. |
| argument | [Argument](#argument) | Two scalar contractions, a fixed input at a prescribed distance, disjoint interval lifts, affiliated Schur comparison, and a left inverse estimate in terms of the original Gram matrix. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The row removing one dimension and the scalar positive contraction with unchanged nullity. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Free conjugate and the endpoint calculation for a positive contraction. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Identity augmentation input at prime two before (9), pair group, triangular pencil, interval formula, origin trace and lift. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace and affiliated graph comparison for the integral linearization. |
| dependency | [C2652](Yin_C_A2652_v1.md#decision-reviewed-hermitian-criterion) | Gaussian Gram and free Hermitian tests for groups with finite orders dividing two. |

### Decision reviewed-disappearing-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:19 |
| status | proved |
| reason | R2642 verifies the transferred endpoint weights, interval linearization including both comparisons, common lower threshold and upper estimate from the limit. The hypothesis of a disappearing kernel remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A disappearing positive nullity implies one injective Gram word matrix with divergent logarithm at the retained stages, only order-two torsion, and a limiting count upper bound. |
| argument | [Argument](#argument) | Two scalar contractions, a fixed input at a prescribed distance, disjoint interval lifts, affiliated Schur comparison, and a left inverse estimate in terms of the original Gram matrix. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The row removing one dimension and the scalar positive contraction with unchanged nullity. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Free conjugate and the endpoint calculation for a positive contraction. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Identity augmentation input at prime two before (9), pair group, triangular pencil, interval formula, origin trace and lift. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace and affiliated graph comparison for the integral linearization. |
| dependency | [C2652](Yin_C_A2652_v1.md#decision-reviewed-hermitian-criterion) | Gaussian Gram and free Hermitian tests for groups with finite orders dividing two. |
| review | [R2642](../audits/reviews/Yin_R_A2642_v1.md#finding) | Independent full review of the construction and both spectral bounds, including the direct uses of the cited results. |
