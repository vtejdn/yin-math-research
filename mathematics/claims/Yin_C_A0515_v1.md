---
author: Yin
---

# Determinant class for graphs of groups with finite edge groups

This project deduction was developed for Yin by the delegated researcher on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S13](../strategies/Yin_S_A0013.md#route).
The [two-row rank formula](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) determines the atom at zero at a cut of a graph.
Here we estimate the logarithmic integral off this atom by subordination and successive compressions to subspaces of the finite-dimensional edge algebra.

A bounded search on that date for determinant class under free products, operator-valued subordination of logarithmic determinants and Brascamp–Lieb inequalities for finite von Neumann algebras located no transfer result used here.
The argument below uses the interior resolvent identity and proves the needed estimates for projections directly.

## Statement

For left convolution on a discrete group \(J\), use the group von Neumann algebra \(\mathcal N(J)\) with group trace summed on matrix diagonals.
For a bounded rectangular matrix \(L\) write \(\operatorname{rk}L\) for the trace of its range projection and
\[
             \mathcal P(L)=\int_{(0,\infty)}\log u\,d\mu_{|L|}(u)
\]
for the logarithmic determinant with [zero omitted](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant), using the spectral measure for this trace.
Determinant class means \(\mathcal P(L)>-\infty\), including \(\mathcal P(0)=0\).

Let \(G\) be the fundamental group of a [connected graph of discrete groups](Yin_C_A0398_v1.md#coefficients-and-edge-supports) with injective edge maps and **finite edge groups**.
Their orders may be unbounded.
If all finite complex group-ring matrices at every vertex are of determinant class, so is every finite complex group-ring matrix on \(G\).
In particular this holds for free products, with no hypothesis on rank denominators.

More generally, fix a common algebraically closed subfield \(k\subseteq\mathbb C\) stable under complex conjugation.
Consider two properties of \(J\).

1. For every finite matrix \(A\) over \(\mathbb CJ\) and every field automorphism \(\sigma\) of \(\mathbb C\) fixing \(k\) pointwise,
   \[
                         \operatorname{rk}(\sigma A)=\operatorname{rk}A.       \tag{1}
   \]
   Here \(\sigma\) acts only on coefficients.
2. Every finite matrix over \(kJ\) is of determinant class.

Property 1 passes from the vertices to \(G\), and the two properties together pass from the vertices to \(G\).
Taking \(k=\mathbb C\) gives the first assertion.
We give a quantitative comparison for a single cut in (3) below.
The constant there depends on the kernel projections of the rows and gives no uniform estimate over all inputs.
The argument uses finite dimensionality even for abelian edges and gives no conclusion here for an infinite cyclic edge.

## Argument

### The logarithm of a free sum

Work in a finite von Neumann algebra \(\mathcal M\) with faithful normal finite trace \(\operatorname{tr}\) and unit \(I\) of trace \(n\).
Use its restrictions on corners without renormalizing, and put \(\ell_e(X)=\operatorname{tr}_e\log X\) for positive invertible \(X\) in the corner of \(e\), with \(\ell=\ell_I\).
A zero corner contributes zero.
Let \(A_1,A_2\ge0\) in \(\mathcal M\) be free over a finite-dimensional unital von Neumann subalgebra \(B\) for the trace-preserving expectation \(E\).
Put \(T=A_1+A_2\), \(K_i=\pi_{\ker A_i}\), and for a projection \(W\in B\) and a positive invertible \(C\in B\) put
\[
 \begin{split}
 \delta(W)&=\sum_{i=1}^2\operatorname{tr}(K_i\wedge W)-\operatorname{tr}W,\\
 F(C)&=\sum_{i=1}^2\ell_{K_i}(K_i C K_i)-\ell(C).
 \end{split}
\]
The [free projection calculation of C7](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) gives
\[
                 \nu:=\operatorname{tr}(\pi_{\ker T})
                    =\max_{W\in B\ \mathrm{projection}}\delta(W).            \tag{2}
\]
Indeed \(\ker T\) is the intersection of the two kernels.
The dimension formula in \(W\) bounds \(\delta(W)\) by the dimension of that intersection.
For \(Q=s(E(\pi_{\ker T}))\), the common kernel lies in \(Q\) by faithfulness.
The projections \((K_i\wedge Q)+I-Q\) in the two free algebras have meet with expectation of full support.
Their join is \(I\) by the cited calculation, giving equality at \(Q\).

For \(M=1+\|T\|\) we claim
\[
 \mathcal P(T)\ \ge\ \sum_{i=1}^2\mathcal P(A_i)-n+
          \inf_{\substack{0<s\le1,\ C\in B\\sI\le C\le MI}}
                      \big(F(C)-\nu\log s\big).                              \tag{3}
\]
The proof below shows the infimum is finite under the conditions on the vertex rows.
We use the [traced derivative and bounded determinant product rule](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) in finite algebras and their corners.
The normalized identities give the logarithmic ones after multiplication by the trace of the unit.
In particular, for a positive invertible block operator, \(\ell\) is the sum of the corresponding logarithms of a diagonal pivot and its Schur complement.
Indeed triangular elimination is a congruence by a shear \(I+N\) with one off-diagonal block \(N\).
Its inverse \(I-N\) is unitarily conjugate to it by a diagonal sign, so its ordinary determinant is one.
We also use monotonicity of the traced logarithm, obtained by differentiating along an increasing line segment and then decreasing a scalar regularization to zero.

For \(s>0\) define
\[
 R=(T+sI)^{-1},\qquad C=E(R)^{-1},\qquad
 H_i=E_i(R)^{-1}-A_i,
\]
where \(E_i\) is the trace-preserving expectation onto \(W^*(B,A_i)\).
These are norm differentiable in \(s\) since \(R\ge(\|T\|+s)^{-1}I\).
We use [Belinschi, Bercovici and Liu, equation (3.7)](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) for the bounded selfadjoint free pair, normalizing the trace to a state.
The cited unit checks the statement and its applicability on the strict upper half-plane and accepts its analytic foundations.
At \(z=(-s+\mathrm i\varepsilon)I\) it gives
\[
        E_i((z-T)^{-1})=(\omega_i(z)-A_i)^{-1},\qquad \omega_i(z)\in B .
\]
The left side tends in norm to \(-E_i(R)\), invertible for this fixed \(s\), so inversion gives \(-H_i\in B\).
By order, \(R\le(A_i+sI)^{-1}\), hence \(H_i\ge sI\).
Applying \(E\) to \((T+sI)R=I\) and using
\(E(A_iR)=E(A_i E_i(R))=I-H_i C^{-1}\) gives
\[
               H_1+H_2=C+sI,\qquad sI\le H_i\le C\le (\|T\|+s)I .
\]
Consequently
\[
               \ell(T+sI)=\sum_{i=1}^2\ell(A_i+H_i)-\ell(C).                 \tag{4}
\]
In fact the derivative on the right is
\(\operatorname{tr}(C^{-1}(H_1'+H_2'-C'))=\operatorname{tr}R\), since \(E((A_i+H_i)^{-1})=C^{-1}\).
The difference tends to zero as \(s\) tends to infinity by the displayed order bounds after division of each argument by \(s\).

Integrating the derivative from \(H_i\) to \(C\) and bounding the inverse by its value at the start gives
\[
  \ell(A_i+C)-\ell(A_i+H_i)
      \le \operatorname{tr}(C^{-1}(C-H_i)).
\]
The sum of these errors is at most \(n\).
Pivoting \(A_i+C\) on \(K_i\) gives
\[
           \ell(A_i+C)\ge \ell_{K_i}(K_i C K_i)+\mathcal P(A_i),
\]
since the remaining Schur complement is the sum of \(A_i\) on \(I-K_i\) and the positive Schur complement of \(C\).
Insert these inequalities in (4), subtract \(\nu\log s\), and let \(s\downarrow0\).
The left side tends to \(\mathcal P(T)\) by spectral integration off the kernel, proving (3).

### Cutting the projections

We prove finiteness of the infimum in (3) under two conditions.
They involve only \(K_1,K_2\) and a family \(\mathscr E\) of projections of \(B\) containing \(0,I\), closed under differences of nested projections and sums of orthogonal projections.
In the complex case take all base projections.

* For \(X\in\mathscr E\), each \(XK_i\) is of determinant class.
* Whenever \(U,V\in\mathscr E\) and \(U\le X\le V\) for a projection \(X\in B\), some \(Y\in\mathscr E\) in that interval satisfies
  \(\operatorname{tr}Y=\operatorname{tr}X\) and \(\delta(Y)\ge\delta(X)\).

We use an elementary compression fact.
If \(D\) is bounded positive, injective and of determinant class in a corner, then every compression to a subprojection of that corner is injective there and of determinant class.
In fact the trace of the spectral subspace of the compression in \([0,a]\) is bounded by the trace of the corresponding subspace of \(D\).
Otherwise it would meet the spectral subspace of \(D\) in \((a,\infty)\) nontrivially by the dimension formula, contradicting the quadratic forms.
Integration gives the assertion.
The same reasoning applies to a compression containing the kernel if one first removes that kernel.
Also, increasing a positive operator while preserving its support preserves determinant class by monotonicity on the support.

For \(W\in\mathscr E\), set \(V=I-W\) and, for \(K=K_i\), write
\[
              K^0=K\wedge W,\qquad K^1=\operatorname{lp}(VK)=(K\vee W)-W,
\]
where \(\operatorname{lp}\) projects onto the closed range.
Write \(F_0,F_1,\delta_0,\delta_1\) for the functions associated with the two pairs in the respective corners \(W,V\), with the corresponding base corners.
For \(X\le W\) and \(Y\le V\),
\[
             \delta_0(X)=\delta(X),\qquad
             \delta_1(Y)=\delta(W+Y)-\delta(W).                              \tag{5}
\]
Indeed \(W+(K^1\wedge Y)=(K\vee W)\wedge(W+Y)\).
Taking traces with the dimension formula gives
\(\operatorname{tr}(K^1\wedge Y)=\operatorname{tr}(K\wedge(W+Y))-\operatorname{tr}(K\wedge W)\).
For the pair \(I-K_i\) the corresponding function is
\[
                     \delta^\perp(X)=\delta(I-X)-\delta(I).                  \tag{6}
\]
This follows by taking complements of joins.
Thus the second condition passes to both pairs in (5) with the restricted families, and to the complementary pair by reversing the interval in (6).

The first condition passes to all three pairs as well.
For \(X\le W\) in the family, restrict \((V+X)K\) on \(K\) to \(K^0\).
Its kernel inside \(K\) is contained in \(K^0\), and the restriction equals \(XK^0\).
Apply the compression fact to its Gram matrix.
For \(Y\le V\) in the family, \(Y K^1 Y\ge Y K Y\) because \(V K V\le K^1\).
Their supports agree since \(Y\operatorname{ran}(VK)\) is dense in the closure of \(Y\operatorname{ran}K^1\).
Finally, for any two projections \(K,X\) the positive contractions
\[
                   Z=X K X,\qquad D=(I-X)(I-K)(I-X)
\]
have the same spectral measure on \((0,1)\).
Indeed \(a=XK(I-X)\) satisfies \(aa^*=Z-Z^2\), \(a^*a=D-D^2\), \(Za=aD\), so its polar partial isometry intertwines the indicated spectral parts.
Applying this with \(I-X\) in place of \(X\) proves the complement assertion.

For \(C>0\) in \(B\) let \(C_0=WCW\) on \(W\) and let \(C_1\) be its Schur complement in \(C\) on \(V\).
If \(sI\le C\le MI\), both blocks satisfy the corresponding bounds in their corners, by compression and the inverse compression formula.
We have
\[
        F(C)\ \ge\ F_0(C_0)+F_1(C_1)
                            +2\sum_{i=1}^2\mathcal P(V K_i).                 \tag{7}
\]
To see this, pivot \(K C K\) inside \(K\) on \(K^0\).
For a vector \(\xi\) in \(K-K^0\), the quadratic form of the remaining Schur complement is
\[
     \inf_{\eta\in\operatorname{ran}K^0}
                    \langle C(\xi+\eta),\xi+\eta\rangle
            \ \ge\ \langle C_1 V\xi,V\xi\rangle .
\]
The inequality enlarges the minimizing subspace to the range of \(W\).
The map \(R=VK\) from \(K-K^0\) to \(K^1\) is injective with dense range.
Transport by its polar partial isometry and use bounded determinant multiplicativity on the source corner to get
\[
             \ell_{K-K^0}(R^* C_1 R)
                 =2\mathcal P(VK)+\ell_{K^1}(K^1 C_1 K^1),
\]
where the logarithm on the left is integrated on the injective corner, allowing spectrum down to zero.
The first condition makes this finite.
Summing the Schur inequalities and subtracting \(\ell(C)=\ell_W(C_0)+\ell_V(C_1)\) proves (7).

### The lower bound when all defects are nonpositive

Assume \(\delta(X)\le0\) for every base projection \(X\).
We show that \(F\) is bounded below for \(0<C\le I\), by induction on the dimension of \(B\).
The zero corner is immediate.
If a proper nonzero \(W\) has \(\delta(W)=0\), we can take such a \(W\) in \(\mathscr E\) by the second condition and faithfulness.
Both pairs in (5) have nonpositive defects and satisfy the same conditions.
Each base corner has smaller dimension and the two arguments in (7) are at most their corner units.
The induction hypothesis and the first condition prove the bound.

Suppose now that all proper nonzero projections have strictly negative defect.
If \(\delta(I)=0\), normalize \(\|C\|=1\) by scalar multiplication, since
\(F(cC)=F(C)+\delta(I)\log c\) for \(c>0\).
Apart from \(C=I\) we may write
\[
           C=e^{-tH},\qquad t>0,\quad H\in B,\quad H\ge0,\quad \|H\|=1,
\]
requiring also \(\min\operatorname{spec}H=0\) in the normalized case.
These directions form a compact set.

For each fixed direction the function \(f_H(t)=F(e^{-tH})\) is convex and vanishes at zero.
Indeed put \(Z=e^{-tH/2}K\), \(D=Z^*Z\) on \(K\), and \(P_t=Z D^{-1}Z^*\).
The first and second derivatives of \(\ell_K(D)\) are
\[
        -\operatorname{tr}(H P_t),\qquad
        \operatorname{tr}_K(D^{-1} Z^* H(I-P_t) H Z)\ge0,
\]
by differentiation, using \(D'=-Z^*HZ\) and \(D''=Z^*H^2 Z\).
The subtracted term \(\ell(e^{-tH})\) is linear.

List the distinct positive eigenvalues \(0<\lambda_1<\cdots<\lambda_r\) of \(H\), put \(\lambda_0=0\) and \(W_j=\mathbf 1_{[\lambda_j,\infty)}(H)\).
For \(W=W_j\) we have
\[
           \lim_{t\to\infty}\operatorname{tr}(W P_t)
                            =\operatorname{tr}(K\wedge W).                     \tag{8}
\]
The image of \(K\wedge W\) under \(e^{-tH/2}\) lies in \(W\) and has unchanged dimension, giving the lower bound.
For the upper bound take \(K_\varepsilon=\mathbf 1_{[\varepsilon^2,1]}(K(I-W)K)\) for \(0<\varepsilon<1\).
Its trace tends to \(\operatorname{tr}(K-(K\wedge W))\) as \(\varepsilon\downarrow0\).
For a vector \(\xi\) in this subspace the \(W\)-component of \(e^{-tH/2}\xi\) has norm at most \(e^{-t\lambda_j/2}\|\xi\|\).
The complementary component has norm at least \(\varepsilon e^{-t\lambda_{j-1}/2}\|\xi\|\).
Thus the norm of \(W\) on the image tends to zero at fixed \(\varepsilon\).
The projection onto that image lies under \(P_t\) and has trace \(\operatorname{tr}K_\varepsilon\), whereas \(\operatorname{tr}P_t=\operatorname{tr}K\).
First letting \(t\) tend to infinity and then \(\varepsilon\) to zero proves (8).

Expanding \(H=\sum_j(\lambda_j-\lambda_{j-1})W_j\) now gives
\[
     \lim_{t\to\infty} f'_H(t)
            =-\sum_j(\lambda_j-\lambda_{j-1})\delta(W_j)>0.
\]
Every \(W_j\) is nonzero, and none is the unit if \(\delta(I)=0\).
This calculation makes no determinant assumption at the spectral projections \(W_j\).
For each \(H\) there is a finite \(t_H>0\) with \(f_H(t_H)>0\).
By continuity this holds on a neighborhood at the same time, and convexity gives positivity there for all later times.
A finite subcover gives a common time, and compactness over the remaining bounded time interval gives the lower bound.
This completes the induction.
Scalar multiplication extends the bound to \(0<C\le MI\) for fixed \(M\).

### The contribution of a kernel

Choose \(W\in\mathscr E\) maximizing \(\delta\), possible by (2) and the second condition.
The pair on \(V\) in (5) has nonpositive defects.
On \(W\) take the complementary pair \(W-K_i^0\).
Its defect at \(X\le W\) is \(\delta(W-X)-\delta(W)\le0\) by (6).
Denote its logarithmic function by \(F_0^\perp\).
For \(C_0=sD\), \(D\ge W\) on \(W\), we have exactly
\[
                   F_0(C_0)=\nu\log s+F_0^\perp(D^{-1}).                     \tag{9}
\]
Indeed for a projection \(P\le W\) the Schur complement of \(PDP\) in \(D\) is the inverse of \((W-P)D^{-1}(W-P)\) in its corner.
Thus
\(\ell_P(PDP)=\ell_W(D)+\ell_{W-P}((W-P)D^{-1}(W-P))\).
Use this for the two projections \(K_i^0\) after scaling, with \(\delta_0(W)=\nu\).
Empty corners contribute zero in (7) and (9), including \(W=0,I\).
Applying the preceding lower bound to \(D^{-1}\le W\) and to \(C_1\le MV\) in (7) proves finiteness of the infimum in (3).

### The graph cuts and coefficient automorphisms

We use [word splitting and the two free algebras at a cut](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) in the following bounded form.
For an amalgam \(J_1*_{C}J_2\), the two group von Neumann algebras are free over \(\mathcal N(C)\) by the alternating normal form.
Take the two group rings as generating rings.
For an HNN extension of \(J\) with \(tC_2t^{-1}=C_1\), put \(U=\operatorname{diag}(1,t^{-1})\) and use
\[
          M_2(\mathcal N(J)),\qquad U M_2(\mathcal N(C_1))U^*,
          \qquad B_0=\operatorname{diag}(\mathcal N(C_1),\mathcal N(C_2)).
\]
The two algebras are free over \(B_0\) by the [HNN calculation in C398](Yin_C_A0398_v1.md#the-two-hnn-corners), the group case of [Ueda's Proposition 2.1](../audits/literature/Ued08/Yin_U001.md#ued08-u001).
That calculation checks the normal form directly, including arbitrary cardinalities.
Use the respective matrix group rings with the same conjugation.
They generate the whole amplified group ring since they supply all matrix units and \(t e_{12},t^{-1} e_{21}\).
Starting with a matrix \(X\), in the HNN case use the block entries \(X_{ij}I_2\), giving two copies after permutation.
All traces sum the diagonal entries with no factor of one half.
At this step the second factor has determinant class over every coefficient field, since \(C_1\) is finite.
Its ranks are invariant under every coefficient automorphism, by the ordinary minor test in the finite regular representation before conjugation.

For either cut, split a product \(uv\) from entry \((a,b)\) of the current matrix \(Y\) by passing to
\[
        \begin{pmatrix}
          Y-e_a uv e_b^*&e_a u\\ -v e_b^*&1
        \end{pmatrix}.
\]
Invertible bounded shears reduce this to \(Y\oplus1\).
Splitting off the first factor of each word terminates at an additive matrix \(Z_1+Z_2\) in the two rings.
Further replace this matrix by the vertically stacked rows
\[
                   L_1=[Z_1,-I],\qquad L_2=[Z_2,I].
\]
Adding the second row block to the first and then clearing \(Z_2\) reduces the stack to \((Z_1+Z_2)\oplus I\).
All operations use the given coefficient field and commute with applying a field automorphism to the group coefficients.
They change ranks only by the indicated identity summands.
Bounded invertible factors preserve determinant class in both directions.
For a left multiplier this follows by bounding the two Gram matrices above and below by positive multiples of each other on their common support.
For a right multiplier take adjoints, which preserve the nonzero singular-value measure by polar decomposition.

Amplify the base \(\mathcal N(C)\) or \(B_0\) to the common input size of the two rows and call the resulting algebra \(B\).
The two amplified algebras are free over \(B\) by expansion of centered matrix products.
In this setting \(A_i=L_i^*L_i\), and \(T\) is the Gram matrix of the stack.
Formula (2) gives the nullity of the stack as the maximum of
\[
                \delta(W)=\operatorname{tr}W-\sum_i\operatorname{rk}(L_i W).
                                                                            \tag{10}
\]
One may maximize the right side over all idempotents of \(B\).
Indeed an idempotent and its orthogonal range projection have the same image and the same trace, as is seen by writing the idempotent in blocks with its image first.
The range projection is in \(B\).

The base is a matrix algebra over a finite group algebra, or a sum of two such algebras.
Its trace on idempotents is rational by the finite regular representation, using on each group the ordinary matrix trace divided by the group order.
Coefficientwise application of \(\sigma\) permutes these idempotents bijectively and preserves their traces.
It respects the two embeddings of the edge, including the prescribed conjugation in the HNN case.
If both factors satisfy (1), the right side of (10) is therefore unchanged on transporting the rows and the idempotent together.
The maximum is unchanged, so (1) holds after the cut.
This argument uses no compatibility between \(\sigma\) and the adjoint operation.

### Choosing projections over the given field

Suppose now that the rows are over \(k\) and both factors have the two properties.
In \(B\) take \(\mathscr E\) to be the orthogonal projections whose entries in the matrix group rings have coefficients in \(k\).
This family contains \(0,I\) and has the two closure properties.
Since \(A_i=L_i^* L_i\) is of determinant class, \(\mathcal P(A_i)=2\mathcal P(L_i)\) is finite.
For \(X\in\mathscr E\), each \(L_i(I-X)\) is a matrix over the given factor ring, using the conjugated coordinates in the second HNN factor.
Therefore \((I-X)(I-K_i)(I-X)\) is of determinant class.
Indeed it dominates
\[
              \frac{(I-X) A_i(I-X)}{\max(1,\|A_i\|)}
\]
with the same support, since \(I-K_i\) is the support of \(A_i\).
The open-interval spectral comparison for \(Z,D\) above gives determinant class of \(X K_i\).
This verifies the first condition for (7).

For the second, fix \(U_0,V_0\in\mathscr E\) and a complex base projection \(U_0\le X\le V_0\).
Seek an idempotent \(P\in B\) with
\[
  P U_0=U_0,\qquad V_0 P=P,\qquad
  \operatorname{tr}P=\operatorname{tr}X,\qquad
  \operatorname{rk}(L_iP)\le\operatorname{rk}(L_i X)\quad(i=1,2).             \tag{11}
\]
Each rank constraint is Zariski closed in the complex group coefficients of \(P\) by [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring), applied to a linear matrix over the corresponding group von Neumann algebra.
In the second HNN factor first undo the fixed conjugation.
By (1) these sets are invariant under \(\operatorname{Aut}(\mathbb C/k)\), hence defined by polynomials over \(k\).
Indeed, as in [C496](Yin_C_A0496_v1.md#detecting-the-field-from-ranks), at each degree the unique reduced row echelon basis of the space of vanishing polynomials is fixed by all these automorphisms.
Their fixed field is \(k\), since a transcendental element can be included in a transcendence basis, translated by one and the resulting automorphism extended to the algebraic closure.

The other conditions, including \(P^2=P\), are polynomial equations over \(k\), using rationality of the required trace.
They have the simultaneous complex solution \(P=X\).
By the [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) they have a simultaneous solution over the algebraically closed field \(k\).
Indeed the ideal generated by all the equations is proper in the polynomial algebra in the finitely many coordinates, so a maximal ideal containing it has finite residue extension.
The orthogonal range projection \(Y\) of this \(P\) still has coefficients in \(k\).
In the finite regular representation it is the support of \(PP^*\), a polynomial over \(k\) in \(PP^*\) by interpolation on its finite spectrum, since \(k\) is conjugation stable and algebraically closed.
The group coefficients are read off on the identity basis vectors.
Now (11) gives \(U_0\le Y\le V_0\), equal traces of \(Y,X\), and \(\delta(Y)\ge\delta(X)\) by (10).
This proves the second condition.

By (3) the stack is of determinant class, since its logarithm is half that of \(T\).
Undoing the elementary operations proves the conclusion for the original matrix.
For a finite graph add the tree edges first and then the other edges.
For any graph the finite words used in a matrix and its coefficient transforms lie in a finite connected subgraph with the required connecting tree paths.
The [graph normal form](Yin_C_A0399_v3.md#classes-and-tree-actions) embeds this subgroup, and decomposition over right cosets preserves its spectral measures with the group trace.
This proves both assertions including for infinite graphs.

## Current assessment

[Selected decision](#decision-reviewed-finite-edge-logarithms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T23:24 |
| status | open |
| reason | The logarithmic estimate for a free sum, its field restrictions and the graph transfer await independent proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Determinant class on graphs with finite edges and the joint transfer with coefficient invariance over a common field. |
| argument | [Argument](#argument) | Equations (2)–(11), the projection inequalities and ray estimates, and the reductions for amalgams and HNN extensions. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) | Join of free projections with full expected support, for (2). |
| dependency | [BBL21](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior identity (3.7) for expectation onto the generated algebra, used before (4). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative, Schur elimination and bounded determinant multiplicativity on the injective corner in (7). |
| dependency | [C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Word splitting and two-row reduction on bounded generating rings. |
| dependency | [C398, HNN model](Yin_C_A0398_v1.md#the-two-hnn-corners) | Freeness with the two diagonal edge copies and the orientation of the stable letter. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions) | Graph normal form and the embedded finite subgraphs. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Complex Zariski closedness of each rank sublevel in (11). |
| dependency | [C496](Yin_C_A0496_v1.md#detecting-the-field-from-ranks) | Descent by reduced bases of spaces of equations, independent of the integer rank hypothesis in that application. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extension for the proper ideal in (11). |
| support | [Ued08](../audits/literature/Ued08/Yin_U001.md#ued08-u001) | Attribution for the amplified model checked by normal forms in C398. |

### Decision reviewed-finite-edge-logarithms

| Field | Value |
| --- | --- |
| date | 2026-12-13T23:38 |
| status | proved |
| reason | Subordination gives the logarithmic comparison over the finite edge algebra. The critical projections split the kernel loss, and the compression inequalities and convexity on the remaining rays bound the residual logarithm. The graph reductions respect the field conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Determinant class on graphs with finite edges and the joint transfer with coefficient invariance over a common field. |
| argument | [Argument](#argument) | Equations (2)–(11), the projection inequalities and ray estimates, and the reductions for amalgams and HNN extensions. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) | Join of free projections with full expected support, for (2). |
| dependency | [BBL21](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior identity (3.7) for expectation onto the generated algebra, used before (4). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative, Schur elimination and bounded determinant multiplicativity on the injective corner in (7). |
| dependency | [C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Word splitting and two-row reduction on bounded generating rings. |
| dependency | [C398, HNN model](Yin_C_A0398_v1.md#the-two-hnn-corners) | Freeness with the two diagonal edge copies and the orientation of the stable letter. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions) | Graph normal form and the embedded finite subgraphs. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Complex Zariski closedness of each rank sublevel in (11). |
| dependency | [C496](Yin_C_A0496_v1.md#detecting-the-field-from-ranks) | Descent by reduced bases of spaces of equations, independent of the integer rank hypothesis in that application. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extension for the proper ideal in (11). |
| support | [Ued08](../audits/literature/Ued08/Yin_U001.md#ued08-u001) | Attribution for the amplified model checked by normal forms in C398. |
| review | [Independent finding R458](../audits/reviews/Yin_R_A0458_v1.md#finding) | Both versions of the transfer, all spectral and field steps, and the reduction for amalgams, HNN extensions and arbitrary graphs. |
