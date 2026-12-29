---
author: Yin
---

# Exact determinant prices for a free quotient from the variation of heights on flags

For a free quotient the logarithmic loss of transporting one coordinate can be read on the kernel group.
One must control changes of height along a whole flag of subspaces.
Using a single transport of a sum, one can test every selected increment on the flag at once.
Conversely the oblique angles in the height inequalities pay for all the projections needed to estimate the determinant on the free group.

I obtained this criterion on 29 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It gives a quantitative version of [C677](Yin_C_A0677_v1.md#statement).
It also allows a preexisting loss in the kernel.
Here the shared algebra at each crossing contains an entire matrix block over the kernel group, which permits a different estimate from the passage bound in [C2356](Yin_C_A2356_v1.md#edges-and-circuits).

## Statement

Let \(J\) be a discrete group with an action \(\alpha\) of the free group \(F\) on a basis \(S\) of arbitrary cardinality.
Use \(G=J\rtimes F\), writing \(u_s x u_s^{-1}=\alpha_s(x)\) for \(x\in J\).
Take left convolution, regular traces summed on matrix diagonals, and \(\mathcal P\) the trace logarithm of the positive singular values omitting the kernel.
An integral matrix has entries in the indicated integral group ring.

On all rectangular integral matrices over \(J\) take a finite nonnegative function \(p\) satisfying
\[
  p(A)=0\ \text{on integer scalar matrices},\qquad p(T^*)=p(T),\qquad
  p(T\oplus U),\ p(TU)\ \le p(T)+p(U)                                 \tag{1}
\]
whenever the respective operations are defined.
Prescribe a finite nonnegative price \(c_s\) for each \(s\in S\).
In a finite linear circuit allow arbitrary reuse of coordinates.
Charge \(p(T)\) for applying an integral matrix \(T\) over \(J\), and \(c_s\) for left multiplication of one coordinate by \(u_s\) or \(u_s^{-1}\).

Write \(R\) for the actual star-regular closure of \(\mathbb QJ\) in the affiliated algebra of \(\mathcal N(J)\).
Subspaces have projections over \(R\) in all finite sizes.
Write \(P_W\) for their projections and \(d(W)\) for trace dimension, and use closed images and sums.
A height with cost \(p\) is a nonnegative real function \(h(W)\), zero on zero and full subspaces, additive on coordinate direct sums, invariant under coordinate permutations and orthogonal complements, with
\[
         h(\ker(T|_W))+h(TW)-h(W)\ \le\ \mathcal P_J(TP_W)+p(T)         \tag{2}
\]
for every integral \(T\) over \(J\) on the ambient coordinates of \(W\).

The following are equivalent.

1. For every circuit with output matrix \(B\) over \(G\),
   \[
                         \mathcal P_G(B)\ge -\text{total price}.      \tag{3}
   \]
2. There is one height with cost \(p\) such that, writing
   \(\delta_s(W)=h(\alpha_s W)-h(W)\) with entrywise transport of projections,
   \[
        \boxed{\quad \sum_{j=1}^m
               (\delta_s(W_j)-\delta_s(W_{j-1}))_+\le n c_s\quad}     \tag{4}
   \]
   for every \(s\in S\) and every finite flag
   \(0=W_0\subseteq W_1\subseteq\cdots\subseteq W_m=\ell^2(J)^n\).
   Here \(x_+=\max(x,0)\).

The sum in (4) is half the total variation on the flag since the endpoint values vanish.
One can equivalently test the sum of the signed increments on an arbitrary selection of successive intervals.
The same bounds then hold for the inverse actions by transporting the flag and reversing the sign of the increments.
No invariance of \(p\) is required.

In particular under the determinant sign on \(J\) one may take \(p=0\).
The least common price of a basis transport is the minimum over such heights of the supremum of the left side of (4) divided by \(n>0\), over the basis and the flags, allowing infinity and using zero for an empty supremum.
This follows by compactness in [C676](Yin_C_A0676_v1.md#statement) and lower semicontinuity of the supremum.
Zero recovers the invariant height criterion.
For an invariant height even with nonzero \(p\), arbitrary integral matrices over the free subgroup are free of charge.
In this case (3) gives
\[
         \mathcal P_G\left(\sum_{g\in D} T_g u_g\right)
                    \ \ge\ -p\big([T_g]_{g\in D}\big)                 \tag{5}
\]
for a finite subset \(D\) of the free group with horizontal concatenation, by applying the row to copies of the input translated by the free words.
In general (4) can charge for every basis letter in a long word.
The result gives no unconditional fixed-support bound.

## Argument

### Reading a whole flag with one transport

Suppose (3) holds.
The infimum of all circuit prices on \(G\) satisfies (1) there, using reverse evaluation and summing contributions before an adjoint operation as in [C2356](Yin_C_A2356_v1.md#a-cost-on-one-group).
All integral matrices are computable.
By [the height construction in C2356](Yin_C_A2356_v1.md#subspace-inequalities-with-the-same-cost) there is a height on \(G\) with this cost.
Restrict it to \(J\) to obtain (2).
Indeed subgroup inclusion preserves the trace, operations and heights of the given spaces under restriction as in [C676](Yin_C_A0676_v1.md#invariance-and-restrictions), and the infimum is at most \(p(T)\) there.
We use the same symbol for the original height on \(G\).

Fix \(s\) and write \(U=u_s I_n\).
On the larger group the projection onto \(UW\) is \(U P_W U^*\), so its height is exactly \(h(\alpha_s W)\).
Select any nonempty collection of intervals from a flag, with endpoints
\[
        L_1\subseteq V_1\subseteq L_2\subseteq V_2
                   \subseteq\cdots\subseteq L_l\subseteq V_l .
\]
On the coordinate sum of the \(V_i\) and the \(UL_i\) use inputs \(x_i\in V_i,\ y_i\in UL_i\).
In descending order from \(l\) to \(1\) use output pairs \((z_i,x_i)\) given by
\[
                z_l=U\sum_{j=1}^l x_j+y_l,\qquad
                z_i=y_i-y_{i+1}\quad (i<l).                          \tag{6}
\]
The ambient map \(D_0\) is boundedly invertible by back substitution, and costs at most \(n c_s\).

In the image space \(Y\), project successively to each output coordinate block in this order, continuing each time in the kernel of that projection.
The successive images are \(UV_i,L_i\) in pairs.
Indeed after all earlier pairs have vanished one has \(x_j=0\) for \(j>i\) and \(z_i=U\sum_{j\le i}x_j+y_i\), with the eliminated \(y_j\) determined by \(y_i,\sum_{j\le i}x_j\) through the earlier zero equations.
Those equations are solvable for all remaining variables since \(V_i\subseteq L_{i+1}\) when \(i<l\).
Thus \(z_i\) fills \(UV_i\).
Its vanishing then requires \(x_i\in L_i\) since all earlier-indexed \(x_j\) belong to \(L_i\).
Every such \(x_i\) is possible.

Write \(Z\) for the coordinate direct sum of these successive images.
The projection \(P_Z:Y\to Z\) composed with (6) on its domain has logarithm zero.
To see this identify the \(y,z\) blocks with the original coordinates by \(U^*\), and split into orthogonal successive differences of the flag of endpoints.
On each nonzero difference with any active inputs, the \(x_j\) start at some \(r\) and continue through \(l\).
The \(y_j\) start at \(r\) or \(r+1\), allowing the empty list.
In the first case the outputs retain all these \(x_j\) and all the \(z_j\) from \(r\) on.
In the second case they retain the same \(z_j\) but drop \(x_r\).
The first scalar matrix has an integer inverse by subtraction of the known sum and recovery by differences.
In the second case \(y_r=0\), so the differences recover all the \(y_j\), and the sum recovers \(x_r\).
Thus both scalar matrices are unimodular.

Apply (2) on \(G\) to (6), and then to the successive coordinate projections on the image and the remaining kernels, which are free of charge.
The latter logarithms add to \(\mathcal P(P_Z P_Y)\) by block triangularity, using the successive kernels for the domain flag and the ordered images in \(Z\).
Indeed the diagonal blocks are precisely the successive projections off their kernels.
All the maps between supports used here have finite logarithms by [C2356](Yin_C_A2356_v1.md#subspace-inequalities-with-the-same-cost) and [C675](Yin_C_A0675_v1.md#maps-between-subspaces).
Together with the logarithm on the domain of (6) this gives zero by the composition just computed.
Consequently
\[
           \sum_i\big(h(UV_i)+h(L_i)-h(V_i)-h(UL_i)\big)\le n c_s .
\]
Selecting the positive increments proves (4).

### Comparing two decreasing families

For the converse assume (2) and (4).
In particular \(\mathcal P_J(T)\ge-p(T)\) by the full domain.
Write \(M=\mathcal N(J)\) and let \(E\) be the rank closure of \(R\).
For a bounded positive invertible matrix \(C\) over \(M\), write \(\ell(C)=\mathrm t\log C\) using the summed trace and \(\ell_W(C)\) for the corresponding trace logarithm of its compression to \(W\).
Put
\[
       J_h(W)=2h(W)+\ell_W(C),\qquad
       j_h(t)=\inf_{W}\{J_h(W)+t d(W)\}.
\]
Initially use subspaces over \(R\).
We use the [metric and rank closure conclusions of C2356](Yin_C_A2356_v1.md#integration-and-the-stack-of-rows), proved there by [C2352](Yin_C_A2352_v1.md#integration-without-discrete-ranks).
They use (2), including zero price for scalar maps.
In particular the objective is submodular.
At the differentiability points of the concave function \(j_h\), minimizing sequences have a common limiting projection in rank over \(E\), of dimension \(j_h'(t)\).
Its range \(S_h(t)\) minimizes the objective with the lower semicontinuous extension of \(h\) in rank and has finite extended height.
Use the same notation on this extension.
The spaces are decreasing, vanish for \(t>\max(0,\log\|C^{-1}\|)\), and split blockwise for a block diagonal metric.
All uses of the spaces omit the countably many exceptional parameters.

For one transport let \(h'=h\circ\alpha_s,\ \delta=h'-h\) on this block of \(n\) inputs.
Use the same metric in both problems.
The conclusions for \(h'\) follow by transport with the corresponding change of prices.
We claim that if \(C\ge e^{-L} I,\ L>0\), then
\[
       \int_0^L d(S_h(t)\cap S_{h'}(t))\,dt
                              \ge -\ell(C)-2n c_s .                   \tag{7}
\]
Indeed on subspaces over \(R\) let \(a(W)\) be the supremum of the sums of the negative parts of increments of \(\delta\) along finite flags from zero to \(W\).
Both \(a\) and \(b=a+\delta\) are increasing by adjoining one step, and bounded between zero and \(n c_s\) by completing the flag to the full space.
In fact \(b\) uses the positive parts on the same flags.
Use the auxiliary infimum
\[
           q(t)=\inf_W (J_h(W)-2a(W)+t d(W)),
                    \qquad J_h-2a=J_{h'}-2b .
\]
This is finite, concave and Lipschitz.
At common differentiability points,
\[
                     q'(t)\ge d(S_h(t)+S_{h'}(t)).
\]
To prove this, take a minimizing sequence for \(q\) and join each trial first with a trial approaching the infimum for \(j_h\), then with one for \(j_{h'}\).
In the first join, submodularity for \(J_h+t d\) bounds the increase by the error of the second trial since the intersection has value at least \(j_h(t)\).
Subtracting \(2a\) can only improve this comparison.
Use \(b\) for the second join.
The resulting sequence still minimizes for \(q\), so its dimensions tend to \(q'(t)\) by testing its affine functions on both sides of \(t\).
The joins of the two added trials converge in rank to the sum of the limiting spaces by [C417](Yin_C_A0417_v1.md#operations-and-limits).

Integrate the dimension formula using \(j_h(L)=j_{h'}(L)=0,\ q(L)\le0\).
The left hand side of (7) is at least
\[
     -j_h(0)-j_{h'}(0)+q(0)-q(L)
               \ \ge\ -j_{h'}(0)-2n c_s\ \ge\ -\ell(C)-2n c_s
\]
by \(q\ge j_h-2n c_s\) and the full trial for \(j_{h'}\).
For the identity transport this gives the same statement with zero price.

### Using the angles in a flag

In this step split the coordinates over \(J\) into finitely many blocks, and let \(\mathcal B\) consist of all block diagonal matrices over \(M\).
Take \(C\in\mathcal B\) positive invertible with \(C\ge e^{-L} I\).
Let \(T\) be integral over \(J\) on these inputs.
Suppose \(H\) is positive invertible in \(\mathcal B\) with
\[
                   \mathbb E_{\mathcal B}((T^*T+H)^{-1})=C^{-1}
\]
for the trace-preserving expectation.
We prove the estimate
\[
     \ell(T^*T+H)-\ell C
                   \ \ge\ \int_0^L r(TP_{S_h(t)})\,dt-2p(T),        \tag{8}
\]
where \(r\) is trace rank.
In particular this does not require adding a fraction of \(C\) in place of \(H\).

Set \(Y=C^{-1/2}(T^*T+H)C^{-1/2}\).
For every projection \(Q\in\mathcal B\) the Schur complement gives
\[
    \ell(Y)=\ell_Q(Y)-\ell_{I-Q}(Y^{-1})\ \ge\ \ell_Q(Y) .
\]
Indeed \(\mathbb E_{\mathcal B}(Y^{-1})=I\), so the second logarithm is at most zero by \(\log x\le x-1\).
We may thus lower bound the left side of (8) by the logarithm on \(Q\) of the compression of \(C^{-1/2}T^*T C^{-1/2}\), whenever that compression is injective on \(Q\).
Here and below we use [bounded triangular elimination](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) and [multiplicativity on supports](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
In the latter use one identifies supports by polar partial isometries as in [C675](Yin_C_A0675_v1.md#maps-between-subspaces).
For bounded triangular maps with injective, dense diagonal maps of finite logarithm, the same factorization works since the inverses of those maps have finite positive logarithm and the shears with these affiliated entries have logarithm zero by sign conjugation.

Use \(U[C]\) for the space \(C^{1/2}U\).
For finite-height subspaces \(U,V\) over \(E\) one has the strengthened submodular estimate
\[
 J_h(U)+J_h(V)+2\mathcal P\big((I-P_{V[C]})P_{U[C]}\big)
                   \ \ge\ J_h(U+V)+J_h(U\cap V).                     \tag{9}
\]
For the proof use addition on \(U\oplus V\) with metric \(C\) in every block.
The weighted form of (2) is obtained by adding the target and kernel compression logarithms and subtracting the domain compression logarithm from twice the inequality for the heights.
The right hand side becomes twice the logarithm for the map between the transformed spaces, by the triangular calculation of [C692 (7)](Yin_C_A0692_v1.md#changing-the-inner-product).
That calculation only uses bounded invertible metric changes and hence works over \(M\).
The height inequality extends to finite-height spaces over \(E\) as in C2356.
The addition map has zero price.
Its kernel is the signed diagonal copy of \(U\cap V\), whose weighted value is at least \(J_h(U\cap V)+d(U\cap V)\log 2\) by projecting onto one component.
The transformed addition has twice-logarithm \(d(U\cap V)\log 2\) plus the angle term on the left of (9).
Indeed on the common part addition has nonzero singular value \(\sqrt2\), and off it one pivots first on \(V[C]\), leaving projection off \(V[C]\) on the other space.
The logarithm is finite by (2) on addition and bounded metric change.
Equivalently the last pivot has finite logarithm by eliminating the upper block with the identity pivot using a bounded shear.
This proves (9).

Choose a differentiability point \(u<0\), put \(S_*=S_h(u)\), and let \(W=S_*\cap\ker T\).
Both have finite extended height by (2).
Choose a partition from \(u\) to some \(v>L\) at differentiability points for the blocks, including the endpoints.
Use the decreasing spaces \(S_h(t)\) on that partition in reverse order to make an increasing flag from zero to \(S_*\).
Refine each step by changing just one block at a time.
Write its successive spaces as \(V_0=0,V_1,\ldots,V_m=S_*\) and set \(W_i=W\cap V_i\).
All have finite height by submodularity, the block splitting and the height inequality for scalar projections.
For the step from \(V_{i-1}\) to \(V_i\) let \(t_i\) be the larger parameter of the partition interval being used.

For each step define
\[
       B_i=\overline{(I-P_{V_{i-1}[C]}) W_i[C]}
                                  \ \subseteq\ V_i[C]\ominus V_{i-1}[C].
\]
This is supported in one block, so its projection belongs to \(\mathcal B\).
Here full matrix blocks over \(M\) are essential.
Set \(B=\bigoplus_i B_i\).
The projection from \(W[C]\) into \(B\) is triangular on the two flags, with diagonal maps the indicated projections off \(V_{i-1}[C]\) on \(W_i[C]\ominus W_{i-1}[C]\).
They are injective with dense image in \(B_i\) and have finite logarithms by (9).
That inequality with \(U=W_i,\ V=V_{i-1}\) now gives
\[
 \begin{split}
 J_h(W)+2\mathcal P(P_B P_{W[C]})
     &\ge\sum_i \big(J_h(W_i+V_{i-1})-J_h(V_{i-1})\big)\\
     &\ge-\sum_i t_i (d(W_i)-d(W_{i-1})).                           \tag{10}
 \end{split}
\]
Indeed the space \(W_i+V_{i-1}\) only enlarges the changing block of \(V_{i-1}\), since every other block there is already that of \(V_i\).
In the changing block the old space minimizes at \(t_i\).
The other blocks cancel by additivity, which holds in the rank closure by approximating the summands for one inequality and applying (2) to scalar coordinate projections for the other.
As the mesh tends to zero the sum without the minus sign tends to
\[
           u d(W)+\int_u^v d(W\cap S_h(t))\,dt
\]
by summation by parts and monotonicity.

Take \(Q=P_{S_*[C]}-P_B\).
On \(S_*[C]\) the map \(T C^{-1/2}\) has kernel \(W[C]\) and its twice-logarithm off the kernel equals
\[
                      2\mathcal P(TP_{S_*})+\ell_W(C)-\ell_{S_*}(C).
\]
This follows by factoring \(T|_{S_*}\) through \(C^{1/2}|_{S_*}\), with its restriction on \(W\) removed from the first factor's logarithm.
All logarithms are finite by (2) and the metric bounds.
On restricting the transformed map to \(Q\), the additional twice-logarithm is \(2\mathcal P(P_B P_{W[C]})\).
In fact the projection from \(Q\) onto \(S_*[C]\ominus W[C]\) has the same logarithm as the projection from \(W[C]\) to \(B\).
For \(D=P_B(P_{S_*[C]}-P_{W[C]})\), the two squared operators on the target of the first map and the target of the second are respectively \(I-D^*D\) and \(I-DD^*\) in their corners.
The positive spectra of \(D^*D,DD^*\) agree with trace multiplicities, and extra zeros contribute nothing to the logarithms of the complements.
The first projection is therefore also an isomorphism on affiliated columns, since its domain and target have equal trace.

Using this \(Q\) in the Schur comparison, applying (2) to \(T|_{S_*}\), and then using (10) as the mesh tends to zero gives
\[
 \begin{split}
 \ell(Y)
    &\ge -2p(T)-J_h(S_*)-u d(W)-\int_u^v d(W\cap S_h(t))\,dt\\
    &=-2p(T)+u(d(S_*)-d(W))+\int_u^v r(TP_{S_h(t)})\,dt .
 \end{split}
\]
Here \(J_h(S_*)=j_h(u)-u d(S_*)\), \(j_h(v)=0\), and \(S_h(t)\subseteq S_*\) for \(t\ge u\).
Let \(u\) increase to zero.
The integral above \(L\) vanishes, proving (8).

### A stack for the free basis

Take finitely many blocks of total width \(n\), at most one for each of the labels \(1,s\) with \(s\in S\).
Denote their widths by \(n_e\) and put \(D=\operatorname{diag}(u_e I_{n_e})\) with \(u_1=1,\ c_1=0\).
For arbitrary integral matrices \(T_0,T_1\) over \(J\) on these inputs use the stack
\[
                       Z=\binom{T_0}{T_1 D}.
\]
We prove
\[
                    \mathcal P_G(Z)\ge
                            -p(T_0)-p(T_1)-\sum_e n_e c_e.          \tag{11}
\]

Assume \(n>0\).
The algebras \(M_n(M)\) and \(D^* M_n(M)D\) are free over the block diagonal algebra \(\mathcal B\) above.
Indeed both contain this algebra and centered elements have zero diagonal blocks.
In any block path of an alternating product each step changes the label.
In the free quotient the steps of the second algebra contribute \(e^{-1}f\) for distinct labels \(e,f\), and the intervening steps of the first change the end label to a different start label.
Thus the alternating string of inverse and forward labels from the second algebra is reduced after deleting identity labels.
Successive labels before deletion differ, so deletion leaves neighboring letters of the same sign across each skipped identity.
There is at least one surviving letter whenever the second algebra occurs.
The trace-preserving expectation onto \(\mathcal B\) therefore vanishes by the free quotient grading.
A single centered first factor also has zero expectation.

Write \(A_0=T_0^*T_0,\ A_1=D^*T_1^*T_1D\).
For \(s_0=e^{-L}\) with \(L>0\), use the [free sum regularization identity C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), valid for general von Neumann bases.
There are positive invertibles \(C,H_i\) in \(\mathcal B\) with
\[
 \begin{split}
 C&\ge H_i\ge s_0 I,\qquad
       \mathbb E_{\mathcal B}((A_i+H_i)^{-1})=C^{-1},\\
 \ell(Z^*Z+s_0 I)
       &=\ell(C)+\sum_i\big(\ell(A_i+H_i)-\ell(C)\big).
 \end{split}
\]
Apply (8) to \(T_0\) and to \(T_1\), in the latter case after conjugating the data by \(D\).
This preserves the base and trace and hence the expectation.
Back in the original coordinates write \(S_0(t),S_1(t)\) for the two resulting block families.
On each block they use \(C\) there with \(h\) and \(h\circ\alpha_e\), respectively.
Indeed transporting the trial subspace by \(u_e\) conjugates its projection and the metric by the same unitary.
Let \(S(t)=S_0(t)\cap S_1(t)\), and put \(\nu=d(\ker Z)\).
The two ranks at each common parameter have sum at least
\[
             r(ZP_{S(t)})\ge d(S(t))-\nu
\]
by restriction and the dimension formula.
Using (7) separately on the blocks gives
\[
       \ell(Z^*Z+s_0 I)+L\nu
                    \ge -2p(T_0)-2p(T_1)-2\sum_e n_e c_e.
\]
Let \(L\to\infty\) using monotone convergence off the kernel after subtracting from a constant.
This proves (11).

### From the stack to the circuit

For a circuit of total price \(a\) computing \(B\), take the selfadjoint matrix
\[
       Y=\begin{pmatrix}0&B\\B^*&0\end{pmatrix},\qquad
       F_l=I_l\otimes Y-J_l\otimes I
\]
where \(J_l\) has ones on the first superdiagonal and zeros elsewhere.
By [the chain calculation in C769](Yin_C_A0769_v1.md#an-initial-bound-with-the-ambient-dimensions),
\(\mathcal P(F_l)=2l\mathcal P(B)\) and its nullity is that of \(Y\) for every \(l\).

Realize this chain as the Schur complement of a stack (11).
Keep all original coordinates and ordinary gate outputs in the identity block, read identically by both rows.
Use new variables for the outputs and impose their defining equations.
Every \(J\)-gate equation is placed in \(T_0\).
For a multiplication \(y=u_s x\), add a coordinate \(z\) in block \(s\), impose \(z=x\) in the first row group and \(y=u_s z\) in the second.
For \(y=u_s^{-1}x\) use \(z=y\) in the first and \(x=u_s z\) in the second.
Original outputs and shifts use only scalar wiring.
The adjoint circuit has the same price by reversing operations with scalar additions before each adjoint.
Hence \(p(T_0)+p(T_1)+\sum n_e c_e\le2l a\) by (1), since all local equations use the direct sum of the \(J\)-gates and scalar identities with integer scalar wiring.

With auxiliary variables ordered by computation the pivot has diagonal blocks with logarithm zero and bounded inverses.
For a transport take \(y,z\) together, solving the two equations with the old inputs fixed.
The forward case pivots on identities, and the reverse case on a unitary and an identity, up to permutations and signs.
Thus the auxiliary pivot is boundedly invertible of logarithm zero.
The eliminating shears and their inverses have norms bounded independently of \(l\), since all auxiliary blocks and the couplings to original coordinates are copies of fixed blocks.
The shift acts only on original coordinates.
By [C726 (4)](Yin_C_A0726_v1.md#changes-of-metric) the difference from \(\mathcal P(F_l)\) is bounded by a constant times the fixed nullity.
In particular (11) forces finiteness.
Divide the lower bound \(-2la-O(1)\) for \(2l\mathcal P(B)\) by \(2l\) and pass to the limit to obtain (3).

## Current assessment

[Selected decision](#decision-reviewed-flag-prices)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:47 |
| status | open |
| reason | Independent verification is pending for the recovery of successive increments, comparison of the two flags, angular estimate and exact price including singular matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for the specified prices, least common price and row consequence. |
| argument | [Argument](#argument) | One transport, two minimizing families, angular estimate without a constant, free stack and circuit elimination. |
| dependency | [C2356](Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Height with cost and metric conclusions for scalar operations at price zero. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Compactness, height restriction and ordinary scalar inequalities. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Logarithms on supports and triangular maps. |
| dependency | [C2352](Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Metric minimizers, lower semicontinuous extension and block splitting as used by C2356. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of joins. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Triangular calculation for a change of metric. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity, including bounded factorizations. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Positive free sum identity over the block algebra. |
| dependency | [C769](Yin_C_A0769_v1.md#decision-reviewed-pencil-height) | Chain identity including fixed nullity. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Omitted-zero cost of the eliminating shears. |
| support | [C677](Yin_C_A0677_v1.md#decision-reviewed-free-quotient) | Previous characterization at zero prices. |

### Decision reviewed-flag-prices

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:52 |
| status | proved |
| reason | I accept the equivalence and exact prices. Successive output kernels recover all selected increments in one operation, and the block projections account for the logarithmic angle terms without an extra loss. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for the specified prices, least common price and row consequence. |
| argument | [Argument](#argument) | One transport, two minimizing families, angular estimate without a constant, free stack and circuit elimination. |
| dependency | [C2356](Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Height with cost and metric conclusions for scalar operations at price zero. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Compactness, height restriction and ordinary scalar inequalities. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Logarithms on supports and triangular maps. |
| dependency | [C2352](Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Metric minimizers, lower semicontinuous extension and block splitting as used by C2356. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of joins. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Triangular calculation for a change of metric. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity, including bounded factorizations. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Positive free sum identity over the block algebra. |
| dependency | [C769](Yin_C_A0769_v1.md#decision-reviewed-pencil-height) | Chain identity including fixed nullity. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Omitted-zero cost of the eliminating shears. |
| support | [C677](Yin_C_A0677_v1.md#decision-reviewed-free-quotient) | Previous characterization at zero prices. |
| review | [R2337](../audits/reviews/Yin_R_A2337_v1.md#finding) | Independent verification of both directions, rank limits, constants, singular matrices and the stated uses of the inputs. |
