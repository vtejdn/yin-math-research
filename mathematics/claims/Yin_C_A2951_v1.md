---
author: Yin
---

# Relative lattice indices and the volume lost at one translate

On 1 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), agent-S proposed charging the sum of two lattices relative to a summand for the multiplication errors in a finite action.
Agent-S obtained the index estimate, the obstruction from C2485 and the shear test.
I checked the argument, added exact equality examples using dyadic orthogonal arrays, allowed separate lattices on the two paths and obtained an exact limiting volume difference.

The two volumes in this test have distinct meanings.
In [Ope26k, 9 December 2026, B1 and B2, pp. 27–31](../literature/pdf/Ope26k.pdf#page=27) the one-point formula at scale one gives half the normalized log determinant of the row Gram matrix.
The switch preceding Definition B.3 and the directed gap in Proposition B.4 motivate concatenating two such row arrays and subtracting the first volume.
The arithmetic cost of a **sum of ordinary full lattices** below is the log index over a summand.
The two operations are related here by an elementary estimate on the multiplication errors.
I use no transfer of the preprint's limiting valuation to regular traces.

## Statement

### Two ordinary lattices

Let \(U,V\) be ordinary real orthogonals of size \(D\).
For any full lattice \(\Lambda\) in \(\mathbb R^D\), put
\[
 I=[U\Lambda+V\Lambda:V\Lambda],\qquad
 \eta=\|U-V\|_{2,D},\qquad r=D^{-1}\operatorname{rank}(U-V),
\]
where \(\|B\|_{2,D}=D^{-1/2}\|B\|_{\rm HS}\) also for rectangular arrays with \(D\) columns.
Use infinite index if the lattices are incommensurable.
For \(r>0\),
\[
                \frac{\log I}{D}
               \ \ge\ r\log(1/\eta)+\frac r2\log r .             \tag{1}
\]
In particular the bound is independent of the shape, scaling and basis of \(\Lambda\).
Equality is possible at full rank with \(\eta\to0\) even for dyadic orthogonals and lattices of the form \(\{x:W x\text{ is integral}\}\) for dyadic isometries \(W\).

### A fixed table of products

Fix the finitely presented torsion-free \(H\), infinite-order \(\zeta\in H\) and finite sets \(S,T\) from [C2485 (1)](Yin_C_A2485_v1.md#a-finite-rank-inequality), for one prime and a sufficiently large power as there.
The [single-prime review](../audits/reviews/Yin_R_A2458_v1.md#finding) covers exactly the estimate needed here.
For orthogonal matrices \(\phi\) of size \(D\) assigned to \(S\cup T\cup ST\cup\{e,\zeta\}\) with \(\phi(e)=I_D\), put
\[
 \begin{split}
 \Delta&=\sum_{u\in S,v\in T}D^{-1}\operatorname{rank}
                  \big(\phi(u)\phi(v)-\phi(uv)\big),\\
 \epsilon&=\max_{u\in S,v\in T}\|\phi(u)\phi(v)-\phi(uv)\|_{2,D},\\
 L&=D^{-1}\sum_{u\in S,v\in T}
     \log[\phi(u)\phi(v)\Lambda_{u,v}+\phi(uv)\Lambda_{u,v}:
                                       \phi(uv)\Lambda_{u,v}] .
 \end{split}                                                         \tag{2}
\]
Use any full lattice separately for each ordered pair.
For \(0<\epsilon<1\) one has
\[
 \Delta\le\frac{L+|S||T|/(2e)}{\log(1/\epsilon)},\qquad
 \|I_D-\phi(\zeta)\|_{2,D}\le2\sqrt{6\Delta}.                    \tag{3}
\]
For \(\epsilon=0\) we have \(\Delta=0\).
Thus the image of \(\zeta\) approaches the identity when the errors go to zero in normalized rank, or when \(\epsilon\to0\) with \(L=o(\log(1/\epsilon))\) along the positive errors.
No approximate trace condition or control of separate covolumes enters.
One can also charge different lattices on the two paths as specified below.

### Comparing the volumes

Let \(\Gamma\) contain \(H\), write \(s=\zeta\), and take an integral \(m\)-square matrix \(Y\) over \(\Gamma\) acting by left convolution.
Write \(\mathrm t\) for the group trace summed on matrix diagonals.
Use
\[
 v(B)=\frac{1}{2m}\mathrm t\log B,\qquad
 v_D(B)=\frac{1}{2D}\log\det B
\]
for a positive regular Gram matrix and an ordinary positive Gram matrix, respectively.
These volumes count a kernel with logarithm minus infinity.
For \(\mathcal P(Y)\) we omit zero singular values as in A0006.
Choose a positive power of two \(c\ge\max(1,\|Y\|)\), and put
\[
 X=Y^*Y,\quad K_n=X+(I-X/c^2)^{2n},\quad R=1+\|Y\|^2
       \qquad(n\ge1).
\]
Then \(0<K_n\le R I\), with a positive lower bound at each fixed \(n\), and
\[
       K_n\downarrow X+\pi_{\ker Y},\qquad
       v(K_n)\downarrow\mathcal P(Y)/m .                           \tag{4}
\]
These follow by scalar spectral calculus and monotone convergence after subtracting from a constant.
In particular no kernel dimension has to be approximated.
The Gram array is the stack of \(Y\) and \((I-X/c^2)^n\).

Assume
\[
                          v(X+s^{-1} X s)\ge0.                     \tag{5}
\]
For \(d\) direct copies use ordinary orthonormal arrays \(W,W_s\) with \(D\) columns from balanced selections of [C2919](Yin_C_A2919_v1.md#finite-selections), using \(m\) input types per copy here.
Use the same positive number of distinct right translates per type in each selection, with one column at the identity per type allowed when \(md\ge5\).
They may use distinct dyadic words and translates on the same auxiliary free product extension.
Use the finite matrices
\[
            A=W^* K_n W,\qquad B=W_s^* s^{-1} K_n s W_s .
\]
They are ordinary Gram matrices of the two arrays obtained by composing with the respective stacks.
All these coefficients are dyadic.
Clearing a common denominator on the two arrays leaves their relative log volume unchanged.
Compare the directed gaps
\[
  G_n=v(K_n+s^{-1}K_n s)-v(K_n),\qquad
  g_n=v_D(A+B)-v_D(A),\qquad d_n=G_n-g_n.                         \tag{6}
\]
Each gap is the volume of the join relative to the first summand, with the adjoint arrays placed side by side.
For the table in (2) write
\[
                 \xi=\|W_s-s^{-1}W\phi(s)\|_{2,D},
\]
with \(n,d,D\), the arrays and the table assignments allowed to vary together.
Exact transport on the full group would give \(\xi=0\).
Even approximate transport at this one element satisfies the following obstruction.
For any \(t>0\),
\[
 \begin{split}
 d_n&\ge -\tfrac12\log 2-v(K_n+t I)
                    -\frac{R}{2t}\big(\xi+2\sqrt{6\Delta}\big),\\
 -\tfrac12\log(2R)&\le d_n\le \tfrac12\log(2R)-v(K_n).             \tag{7}
 \end{split}
\]
For any sequence with \(n\to\infty\), \(\xi\to0\) and \(\Delta\to0\), for each fixed input, put \(K=X+\pi_{\ker Y}\).
Then in the extended reals
\[
           \boxed{\quad d_n\longrightarrow
                 v\left(\frac{K+s^{-1}Ks}{2}\right)
                                       -\mathcal P(Y)/m .\quad}        \tag{8}
\]
The first term is between \(-(\log 2)/2\) and \((\log R)/2\) by (5).
There is no required rate between the table precision and \(n\).
When \(\mathcal P(Y)>-\infty\), the ordinary relative volume \(g_n\) always tends to \((\log 2)/2\).

### Scope for the determinant bounds

The test is nonempty even with exact transport and trivial representations.
Consequently a finite upper bound on the asymptotic error for **some** such sequence costs the entire lower bound up to the constants in (8).
Conversely an upper bound on \(-\mathcal P(Y)/m\) controls all the errors by (7).
For a uniform assertion one may choose the sequences separately for each input but must use a common bound.
The calculation only takes limits for a fixed input before using this common bound.
A two by two block shear below gives inputs satisfying (5) for arbitrary \(k\)-square matrices, preserving torsion-freeness and allowing a fixed new group at fixed original group.
Therefore the existence of finite upper bounds on these errors, with the size and coefficient dependence indicated there, is equivalent to the corresponding assertion of A0006.
The obstructions here do not cover general approximations in normalized Hilbert–Schmidt norm without the rank or lattice condition.

## Argument

### An index and a coefficient of a polynomial

For finite index set \(M=V^{-1}U\) and use a basis of \(\Lambda\).
In this basis \(\Lambda+M\Lambda=L^{-1}\mathbb Z^D\) for an integral matrix \(L\) with \(|\det L|=I\), by expressing a basis of \(\Lambda\) in a basis of the larger lattice.
Both \(L\) and \(L(M-I_D)\) are integral.
The coefficients of
\[
 \det(xI_D+M-I_D)=(\det L)^{-1}\det\big(xL+L(M-I_D)\big)
\]
therefore have denominator dividing \(I\).
The coefficient of degree \(D-rD\) has absolute value equal to the product of the nonzero singular values of \(M-I_D\) in the original Euclidean metric, since there \(M\) is orthogonal and \(M-I_D\) is normal.
This coefficient is basis independent.
Its absolute value lies between \(I^{-1}\) and \((\eta/\sqrt r)^{rD}\), the latter by the arithmetic-geometric mean inequality for the squared singular values.
This proves (1).

The leading coefficient of \(\log(1/\eta)\) at full rank cannot be increased even in dimension two.
Take \(V=I_2,\ \Lambda=\mathbb Z^2\) and
\[
 U=(N^2+1)^{-1}
          \begin{pmatrix}N^2-1&-2N\\2N&N^2-1\end{pmatrix}
\]
for positive even \(N\).
The numerator has relatively prime entries and determinant \((N^2+1)^2\).
The Smith form thus gives \(I=N^2+1\), whereas \(\eta=2/\sqrt{N^2+1}\) and \(r=1\).
This example concerns a single pair, without group equations.

### Equality using an integral condition on the columns

Let \(k\) be a positive power of two, \(D=4k\).
Define sign matrices starting with \(H_1=(1)\) by
\[
             H_{2j}=\begin{pmatrix}H_j&H_j\\-H_j^*&H_j^*\end{pmatrix}.
\]
Multiplication gives \(H_D H_D^*=D I_D\) and \(H_D+H_D^*=2I_D\) by induction.
Set \(B=H_D/(2k),\ U=I_D-B,\ V=I_D\).
Then \(B^*B=B+B^*=I_D/k\).
Thus \(U\) is dyadic orthogonal with \(r=1,\ \eta=k^{-1/2}\).

Let \(S_0\) be a cyclic permutation on the coordinates and use the dyadic isometry
\[
             W=\tfrac12\binom{I_D+S_0}{I_D-S_0}.
\]
The condition \(W x\) integral means that consecutive coordinates have integral half sum and half difference.
Equivalently they are integers of the same parity, so
\(\Lambda=2\mathbb Z^D+\mathbb Z\mathbf1\).
Now \(B^{-1}=H_D^*/2\) preserves \(\Lambda\) by inclusion.
The images of the doubled coordinate vectors have all coordinates odd.
The image of \(\mathbf1\) consists of half the column sums, all of the same parity because two distinct columns differ in \(D/2=2k\) positions.
Thus \(B\Lambda\supseteq\Lambda\) and
\[
        U\Lambda+\Lambda=B\Lambda,\qquad
                  I=|\det B|^{-1}=k^{D/2}.
\]
This gives exact equality in (1).
It concerns one pair, without simultaneous multiplication constraints.

### Costs on a triangle

Apply (1) to each product pair in the table, omitting zero errors.
Since \(r\log r\ge-1/e\), summation proves the first inequality of (3).
The second uses C2485 (1) over the reals and the norm bound two on the difference of orthogonals.
For a rational isometry with finitely supported columns the lattice used above is full, since it is discrete by isometry and contains a common denominator times the standard lattice.

For two full lattices put \(c(A,B)=D^{-1}\log[A+B:B]\), with infinity allowed.
Then
\[
                   c(A,C)\le c(A,B)+c(B,C).
\]
Indeed enlarge \(A+C\) to \(A+B+C\) and use the surjection from \((A+B)/B\) onto \((A+B+C)/(B+C)\).
For each pair \(u,v\) write \(U=\phi(u)\phi(v),\ V=\phi(uv)\).
With three arbitrary full lattices \(\Lambda_0,\Lambda_1,\Lambda_2\), the charge in \(L\) at \(\Lambda_0\) can be replaced by the larger sum
\[
      c(\phi(v)\Lambda_0,\Lambda_1)+c(\phi(u)\Lambda_1,\Lambda_2)
                                     +c(\Lambda_2,V\Lambda_0).
\]
This uses the triangle inequality twice and invariance under applying the same invertible linear map to both lattices.
The last term has the indicated reverse direction.
The lattices may vary with the product pair.

### Controlling the change under regularization

To verify this, balance gives
\[
        D^{-1}\operatorname{Tr}(W^* C W)=m^{-1}\mathrm t(C)
\]
for any bounded left convolution matrix \(C\) on the original types, by the [full translation identity](Yin_C_A2933_v1.md#what-the-full-translation-equations-supply).
It holds for all spectral functions used below.
On an eigenbasis of \(A\), scalar Jensen applied to the logarithm and the reciprocal gives
\[
 v_D(A)-v(K_n)\ \ge\ v_D(A+t I)-v(K_n+t I)\ \ge0.                 \tag{9}
\]
Indeed the second inequality uses the logarithm and the derivative of the middle difference is nonpositive by convexity of the reciprocal.
This controls loss hidden on a vanishing fraction of columns at very small singular values.

By (3),
\[
 \|s W_s-W\|_{2,D}\le \xi+2\sqrt{6\Delta},\qquad
 \|B-A\|_{2,D}\le 2R(\xi+2\sqrt{6\Delta}).
\]
Also
\[
 v_D(A+B)\le v_D(A+B+2t I)
   \le \tfrac12\log 2+v_D(A+t I)+\frac{\|B-A\|_{2,D}}{4t}.
\]
For the last inequality differentiate the log determinant along the segment from \(2A+2t I\) to \(A+B+2t I\).
Bound the inverses by \(1/(2t)\) and apply trace Cauchy–Schwarz.
The inequality \(K_n\ge X\) and (5) give a nonnegative regular volume for the sum in (6).
Here and below monotonicity of trace log follows by comparing spectral counts on subspaces and taking the limit from positive scalar regularizations.
Subtracting the last display and using (9) gives the first line of (7).
For the second use (9), the upper bound \(2R I\) on both sums, and \(g_n\ge0\).

For the exact limit put \(C_D=(A+B)/2\) and
\[
                        \delta_n(t)=v(K_n+tI)-v(K_n).
\]
For \(M=A,B,C_D\),
\[
                0\le v_D(M+tI)-v_D(M)\le\delta_n(t).
\]
For \(A\) this is (9) and the analogous identity applies to \(B\) by balance for \(W_s\) and traciality.
For \(C_D\), take an eigenbasis of \(C_D\) and bound each reciprocal of an eigenvalue shifted by \(r\ge0\) by the average of the two vector expectations of the shifted inverses of \(A,B\).
This is scalar Jensen first on the two means and then on each spectral measure.
Taking the trace and integrating \(0\le r\le t\) gives the bound.
Consequently
\[
     \left|g_n-\tfrac12\log 2\right|
       =|v_D(C_D)-v_D(A)|
       \le \delta_n(t)+\frac{R}{2t}\big(\xi+2\sqrt{6\Delta}\big),      \tag{10}
\]
by differentiation on the shifted segment as before.
If \(\mathcal P(Y)\) is finite, first take the upper limit in \(n\), then let \(t\downarrow0\).
The limit of \(\delta_n(t)\) is \(v(K+tI)-v(K)\) by (4), tending to zero.
Also \(v(K_n+s^{-1}K_n s)\downarrow v(K+s^{-1}Ks)\).
For this last assertion the positive sums decrease strongly by spectral calculus on the two individual terms.
At every strictly positive scalar shift the trace logarithms converge by bounded continuous functional calculus and normality.
Taking the infimum over these shifts commutes with the decreasing limit in \(n\).
Thus (8) holds in the finite case.
In the divergent case (7) with \(t\) fixed gives
\(\liminf d_n\ge-(\log 2)/2-v(K+tI)\), which tends to infinity as \(t\downarrow0\).
This proves (8) in both cases.

For example, if the coarse lower bound \(-(\log 2)/2-\mathcal P(Y)/m\) from (8) exceeds a proposed error \(E\), choose a fixed \(t>0\) so that
\[
        -\tfrac12\log 2-v(X+\pi_{\ker Y}+tI)>E+2a
\]
for some \(a>0\).
For large \(n\) with \(d_n\le E\) and \(\xi\le at/R\), (7) forces \(\Delta\ge a^2t^2/(24R^2)\).
Thus (3) requires \(L\ge (a^2t^2/(24R^2))\log(1/\epsilon)-|S||T|/(2e)\) at every such positive error below one.
The two-dimensional rotation and the equality construction after (1) check the scale for one pair and provide no construction on the required table.

### Preserving the size dependence by a shear

For an arbitrary \(k\)-square integral \(B_0\) over \(G\) use
\[
 \Gamma=(G\times H)*\langle u\rangle,\qquad
 Y=\begin{pmatrix} B_0&0\\-u&I_k\end{pmatrix},\qquad s=\zeta .
\]
Here \(u\) generates an infinite cyclic group.
Torsion-freeness is preserved by the direct product and cyclic reduction in the free product.
The size is \(m=2k\) and the coefficient sum is \(\|B_0\|_{\ell^1}+2k\).
The group \(\Gamma\) can be kept fixed for a fixed \(G\).
In \(\binom{Y}{Y s}\) select just the lower block of rows from each matrix.
Subtract \(s\) times the first of them from the second.
The two pivots after a column permutation are \(I_k\) and \((s u-u s)I_k\).
The latter is a unitary times a binomial for an infinite-order element, by free reduction.
Its logarithm is zero by the [circle formula of C2426](Yin_C_A2426_v1.md#logarithms-on-the-translates).
The full logarithm of the selected square is therefore zero by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Its Gram matrix is dominated by that of the entire stack, proving (5).

Writing \(Y=\operatorname{diag}(B_0,I_k)U\) with \(U\) the lower shear gives \(\|U^{\pm1}\|\le2\).
Comparison of \(YY^*\) with the two multiples \(4^{\pm1}\operatorname{diag}(B_0B_0^*,I_k)\) gives simultaneous divergence and, in the finite case,
\[
                   |\mathcal P(Y)-\mathcal P_G(B_0)|\le 2k\log 2 .
\]
The kernels coincide on this side, so the comparison uses the common orthogonal complement.
For injective inputs the two logarithms agree by determinant multiplication.
All subgroup inclusions preserve the regular laws by right cosets.
In particular a bound \(E\ge0\) on \(\liminf d_n\) in (8) gives
\[
                \mathcal P_G(B_0)\ge -2k(E+\tfrac32\log 2) .
\]
This handles individual, fixed-group and uniform questions with the stated change of group and budgets.

For [C1222 (4)](Yin_C_A1222_v1.md#consequences), \(\|B_0\|\le3\) by the row and column sums and \(Y\) is boundedly invertible.
Thus \(R\le17\) and the lower bound on \(\liminf d_n\) grows at least as \(k^\gamma/2-(\log2)/2\) along the indicated sizes.
The size grows, so this rules out a size-independent additive error per column even on these torsion-free examples.
For the [injective scalar of C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) the error tends to infinity on one fixed input.
That example has torsion, while the actual table \(H\) and the element \(s\) used to detect the error still have the same torsion-free hypotheses.

## Current assessment

[Selected decision](#decision-reviewed-relative-index)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:18 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Index bound with equality at dyadic data, table estimates, regularized comparison and exact limit of the volume difference, and transfer through the block shear. |
| argument | [Argument](#argument) | Coefficient of the characteristic polynomial, integral condition on a dyadic isometry, directed index inequality, balance and spectral regularization with the kernel filled. |
| dependency | [C2485](Yin_C_A2485_v1.md#decision-reviewed-linear-sofic) | Real normalized rank obstruction at one fixed torsion-free table. |
| dependency | [C2919](Yin_C_A2919_v1.md#decision-reviewed-three-translates) | Allowed dyadic orthogonal words, balanced ordinary arrays and full group translation equations. |
| dependency | [C2933](Yin_C_A2933_v1.md#decision-reviewed-output-volume) | Trace identity for every balanced selection and the relative volume setting. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Circle logarithm of the binomial pivot. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Triangular elimination and determinant multiplication. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Loss per column on the sparse sequence of growing sizes. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Single injective example with torsion and infinite loss. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=27) | Motivation from the one-point formula, the switch of arrays and Proposition B.4, without a transfer of valuation limits. |

### Decision reviewed-relative-index

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:27 |
| status | proved |
| reason | The determinant coefficient controls the rank cost in every lattice basis and the dyadic example attains equality. The shifted trace estimates give (8) even with an infinite loss, and the block shear preserves the two distinct lower-bound questions. R2941 checks these arguments independently, including the orientation of the comparison in Ope26k. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Index bound with equality at dyadic data, table estimates, regularized comparison and exact limit of the volume difference, and transfer through the block shear. |
| argument | [Argument](#argument) | Coefficient of the characteristic polynomial, integral condition on a dyadic isometry, directed index inequality, balance and spectral regularization with the kernel filled. |
| dependency | [C2485](Yin_C_A2485_v1.md#decision-reviewed-linear-sofic) | Real normalized rank obstruction at one fixed torsion-free table. |
| dependency | [C2919](Yin_C_A2919_v1.md#decision-reviewed-three-translates) | Allowed dyadic orthogonal words, balanced ordinary arrays and full group translation equations. |
| dependency | [C2933](Yin_C_A2933_v1.md#decision-reviewed-output-volume) | Trace identity for every balanced selection and the relative volume setting. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Circle logarithm of the binomial pivot. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Triangular elimination and determinant multiplication. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Loss per column on the sparse sequence of growing sizes. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Single injective example with torsion and infinite loss. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=27) | Motivation from the one-point formula, the switch of arrays and Proposition B.4, without a transfer of valuation limits. |
| review | [R2941](../audits/reviews/Yin_R_A2941_v1.md#finding) | Independent review of the full statement and argument, constants, limit passages, shear, examples and use of Ope26k. |
