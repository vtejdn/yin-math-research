---
author: Yin
---
# Recognizing logarithmic limits on three layers and through dimension five

Which finite representations at the trivial character give the same ranks as logarithmic observations of unitaries?
For three layers with a definite pairing and no unused directions, symmetry after one change of scale suffices.
With additional directions, even a family of product inequalities at every scale can miss an obstruction.
Two comparisons involving a row and a bordered matrix give a complete test through dimension five.

I developed these criteria for Yin on 22 December 2026 UTC for the comparison of logarithmic precision and algebraic ranks in [A0008](../tasks/Yin_T_A0008_v2.md#contract).
They extend the [order-two realization of C1213](Yin_C_A1213_v1.md#finite-orders-at-the-trivial-character) and sharpen the [obstruction of C1217](Yin_C_A1217_v1.md#statement).
The ranks here come from finite modules over a free group algebra.
The criteria do not identify the determinant of the regular representation.

## Statement

Let \(A=\mathbb C F_d\) for \(1\le d<\infty\), with free generators \(u_i\), involution \(u_i^*=u_i^{-1}\), augmentation ideal \(J\) and
\[
                        h_i=(u_i-u_i^{-1})/(2\mathrm i).
\]
Use the [logarithmic limits of C1212](Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits).
Thus \(\mathcal L\) consists of the pointwise limits on all rectangular matrices of
\[
              B_L(X(U))=\int (1-L^{-1}\log^-s)_+\,d\sigma_{|X(U)|}(s)
\]
along nets with \(L\rightarrow\infty\).
Here \(U\) is a unitary tuple in a finite von Neumann algebra with a faithful normal tracial state, the trace is summed over matrix diagonals, \(\log^-s=(-\log s)_+\) and \(\log^-0=\infty\).
Write \(\mathcal C=\overline{\operatorname{conv}}\mathcal L\) in the pointwise topology.
For a nonzero finite-dimensional left module \(M\), let \(r_M(X)\) be the complex rank on columns from \(M\) divided by \(N=\dim M\).
In the module statements assume \(J^3M=0\).

### Inequalities on the whole closed convex hull

Write \(P_m(Y)\) for the alternating product of length \(m\) beginning with \(Y\), for instance \(P_3(Y)=YY^*Y\).
Every \(r\in\mathcal C\) satisfies
\[
      m r(XY)\le (m-2)r(X)+r(X^*X)+r(P_m(Y))
                         \qquad(m\ge2,\ m\text{ integral})            \tag{1}
\]
for all composable matrices.
For square matrices \(T=T^*,Y\) of the same size \(n\), set \(S=T^2\) and \(Z=\left(\begin{smallmatrix}Y&S\\S&0\end{smallmatrix}\right)\).
Then
\[
       3r(T\ \ Y)+5r(S)\le 3r(Z)+3r(T^3)+n+r(T),                   \tag{2}
\]
\[
       6\left|r(S\ \ Y)-r\binom SY\right|\le n+4r(T^3).             \tag{3}
\]
As in [C1212](Yin_C_A1212_v1.md#what-survives-a-change-of-scale), all these inequalities persist for \(r_0=r,\ r_{j+1}(X)=r_j(X^*X)\).
In particular both symmetries
\[
          r(X)=r(X^*),\qquad r(X^*X)=r(XX^*)                       \tag{4}
\]
hold for every rectangular \(X\).

### Three layers with a definite pairing

Suppose \(M=V\oplus W\oplus V\) with finite-dimensional complex Hilbert spaces and
\[
       h_i(v,w,z)=(0,A_i v,B_i v+A_i^* w),\qquad B_i=B_i^*,         \tag{5}
\]
where the images of the \(A_i\) span \(W\).
Put \(E=\bigcap_i\ker A_i\) and \(F=E^\perp\subseteq V\).
The second symmetry of (4), even restricted to \(X=\sum_i D_i h_i\) with arbitrary rectangular complex matrices \(D_i\), is equivalent to the existence of an isomorphism \(S_0:F\rightarrow W\) with
\[
                   H_i=(A_i|_F)S_0^{-1}=H_i^*.                     \tag{6}
\]
Under this condition \(r_M\) and all its iterates are normalized Sylvester ranks satisfying comparison by Hermitian squares on \(A\), (1) and (4).
The first iterate belongs to \(\mathcal L\).

If \(E=0\), the restricted symmetry, \(r_M\in\mathcal C\) and \(r_M\in\mathcal L\) are equivalent.
In this case (6) gives a realization by unitaries of size \(\dim W\) tending to the identity for the full range \(L\rightarrow\infty\).
The equivalence also holds if all \(B_i\) preserve \(E\), allowing a direct sum of realizations.

Independently of (5), if \(r_M\in\mathcal C\) and \(\{v:Jv=0\}=J^2M\), then the three spaces \(M/JM,\ JM/J^2M,\ J^2M\) have equal dimension.

### The complete test through dimension five

When \(N\le5\), the following are equivalent.

* \(r_M\in\mathcal C\).
* \(r_M\) satisfies (4) and satisfies (2) and (3) just for \(n=1\).
* \(r_M\) is a limit in \(\mathcal L\) using unitary matrices of size \(N\) tending to the identity for all \(L\rightarrow\infty\).

Through dimension four, (4) alone suffices.
For \(d=1\) every such module in arbitrary dimension is realizable.

For \(d=2\), write \(t=h_1,\ y=h_2\).
In the basis \(a,b,c,a',b'\), prescribe the only nonzero actions
\[
                 t a=c,\quad t c=a',\qquad y a=b',\quad y b=a'.     \tag{7}
\]
This is the restriction of [C1217](Yin_C_A1217_v1.md#statement) to two generators.
Its rank is exposed and satisfies (1) and (4) at all iterations, yet violates (2) by \(1/5\).
For \(T=t,\ Y=y\), put \(\mathcal F=\{T,S,T^3,(T\ \ Y),Z\}\).
At every \(L>0\) and every unitary pair,
\[
      L^{-1}+\max_{X\in\mathcal F}|B_L(X(U))-r_M(X)|\ge 1/75.       \tag{8}
\]
The [indecomposable weight of C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices) satisfies \(w_M(s)\le15/16\) for \(s\in\mathcal C\).
The same bound holds for the three-generator module of C1217.

## Argument

### Scaling a product

For bounded represented matrices use the summed trace \(\mathrm t\) and
\[
         b(H)=(2L)^{-1}\mathrm t\log(I+e^{2L}H^*H),\qquad
         \ell_+(H)=L^{-1}\mathrm t\log^+|H|.
\]
Both functions are unchanged by taking adjoints, by polar decomposition and the value zero on the kernel.
For width \(k\) the scalar comparison gives
\[
       0\le b(H)-B_L(H)
          \le k\big(L^{-1}\log^+\|H\|+\eta\big),
          \qquad \eta=(\log 2)/(2L).                               \tag{9}
\]
Every fixed matrix over \(A\) is uniformly bounded in unitary representations.

For composable matrices one has
\[
                        b(PHQ)\le b(H)+\ell_+(P)+\ell_+(Q).         \tag{10}
\]
For left multiplication first replace \(P\) by \(P_+=\max(I,|P|)\) in functional calculus, increasing the input Gram matrix.
Then
\[
 I+e^{2L}P_+HH^*P_+\ \le\ P_+(I+e^{2L}HH^*)P_+ .
\]
Use monotonicity of the traced logarithm on strictly positive matrices and [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
Both hold for the summed trace by scaling, and monotonicity also follows by the positive traced derivative there along a line segment.
Taking adjoints gives right multiplication.

Apply (10) to \(XY=(e^{-L/m}X)(e^{L/m}Y)\).
For a singular value \(s\) use \(x=-L^{-1}\log s\) with \(x=\infty\) at zero, and \(\phi_j=(1-jx)_+\).
The first factor contributes at most
\[
              (1-1/m-x)_+ +\eta
                    \le ((m-2)\phi_1+\phi_2)/m +\eta
\]
per singular value of \(X\), by splitting at \(x=1/2\).
The cost of right multiplication is the integral of \(\phi_m/m\) for \(Y\).
The positive singular values in \(P_m(Y)\) are the corresponding \(m\)-th powers, with the same tracial distribution by polar decomposition.
Each integral of \(\phi_j\) differs from the corresponding \(b\) by at most \(\eta\) times the input size.
Equation (9) now gives (1) in the limit.

### A row and a bordered matrix

Put \(c=e^{2L}\), \(D_j=(I+cT^{2j})^{-1/2}\) and \(D=D_2\).
Two exact identities isolate the gain over the diagonal blocks,
\[
           b(T\ \ Y)=b(T)+b(D_1Y),\qquad
           b(Z)=2b(S)+b(DYD).                                      \tag{11}
\]
The first follows by factoring \(D_1^{-1}\) on both sides of \(I+cT^2+cYY^*\).
For the second, the Schur complement of the lower diagonal block \(D^{-2}\) in \(I+cZZ^*\) is
\[
           D^{-2}+cYY^*-c^2 YS D^2 S Y^*
                     =D^{-2}+cY D^2Y^* .
\]
Use the same determinant product formula and factor \(D^{-1}\) on both sides.
The two triangular additions in this elimination have determinant one since conjugation by a diagonal sign takes each to its inverse.

In (10) use
\[
          D_1Y=(e^{L/3}D_1 D^{-1})(DYD)(e^{-L/3}D^{-1}).
\]
For each singular value of \(T\), write \(d_j=(2L)^{-1}\log(1+c s^{2j})\), so \(0\le d_j-\phi_j\le\eta\).
The two multipliers cost
\[
          (1/3-d_1+d_2)_+ +(d_2-1/3)_+
             \le d_3+(1-2d_1+d_2)/3+8\eta/3.                      \tag{12}
\]
Indeed with \(\phi_j\) in place of \(d_j\) the left side equals \(\phi_3\) for \(x\le1/2\) and \((1/3-\phi_1)_+\) above \(1/2\).
There it is at most \((1-2\phi_1)/3\).
Replacing the three functions increases the left side by at most \(2\eta\) and decreases the right side before its error term by at most \(2\eta/3\).
Integrating and using (11) gives (2) for \(b\) with \(8n\eta\) added on the right.

Similarly the two increments for the row and column in (3) are \(b(DY)\) and \(b(YD)\).
Pass from \(YD\) to \(DY\) by left and right multipliers \(e^{L/6}D,\ e^{-L/6}D^{-1}\), and reverse them to pass back.
Their cost per singular value is
\[
                 |d_2-1/6|\le 1/6+2d_3/3+\eta,
\]
since \(\phi_2\le1/3\) for \(x\ge1/3\) and \(\phi_2-1/3=2\phi_3/3\) below \(1/3\).
This gives (3) for \(b\) with error \(6n\eta\).
Equation (9) gives both inequalities on passing to limits.
They and (1) are closed affine inequalities, taking the two signs in (3).
The map \(r\mapsto(X\mapsto r(X^*X))\) is continuous and affine and preserves \(\mathcal L\) by [C1212](Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits), which also gives adjoint symmetry.
This proves the assertions on \(\mathcal C\) and all iterations.

### Pencils on the first two layers

By [the formal coordinates of C1213](Yin_C_A1213_v1.md#a-formal-unitary-identification), modulo \(J^3\) the \(h_i\) are the free selfadjoint letters of the truncated series algebra.
Indeed \(\sin X_i=X_i\) through degree two.
In particular prescribing actions \(N_i\) with all triple products zero means that the generators act by \(I+\mathrm iN_i-N_i^2/2\).

In (5) the form pairing the two copies of \(V\) by the identity and restricting to the given inner product on \(W\) has matrix
\[
                        G=\begin{pmatrix}0&0&I\\0&I&0\\I&0&0\end{pmatrix}.
\]
It makes all \(h_i\) selfadjoint, hence gives the first symmetry of (4) on every matrix.
For a pencil \(X=\sum_i D_i h_i\), the action of \(X^*X\) has only the block from the first to the last layer, with matrix
\[
                  \left(\sum_i D_i\otimes A_i\right)^*
                         \left(\sum_i D_i\otimes A_i\right).
\]
Thus the restricted second symmetry is exactly equality of ranks of every pencil in \(A_i|_F\) and the corresponding pencil in \((A_i|_F)^*\).

Write \(C_i=A_i|_F\).
On \(F\oplus W\) define two modules killed by \(J^2\), using arrows \(C_i:F\rightarrow W\) and \(C_i^*:W\rightarrow F\), respectively.
The two module ranks agree by [C1213, (3)](Yin_C_A1213_v1.md#an-explicit-limit-when-the-square-of-augmentation-acts-by-zero), since each compression there is one of the tested pencils.
By [C990, item 2](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices) the modules are isomorphic.
Indeed \(A\) is finitely generated and the two dimensions agree, so the weights determine the multiplicities of every finite indecomposable summand.
The images of the \(C_i\) span \(W\), and those of their adjoints span \(F\) by the common kernel condition.
The isomorphism on the tops and on the images of \(J\) therefore gives isomorphisms \(S_1:F\rightarrow W,\ R_1:W\rightarrow F\) with
\[
                            R_1 C_i=C_i^* S_1 .
\]
The adjoint equation gives another solution \((R,S)=(S_1^*,R_1^*)\).
For a phase \(\zeta\), take
\[
                       S_0=\zeta S_1+\bar\zeta R_1^*,\qquad R=S_0^* .
\]
This solves the same equations, and \(S_0\) is invertible except at finitely many phases, by the nonzero leading coefficient of \(\det(z S_1+R_1^*)\).
It follows that \(C_i S_0^{-1}=S_0^{-*}C_i^*\), proving (6).
Conversely (6) makes the two families of pencils equivalent by fixed invertible multipliers.
Zero spaces give the same conclusion directly.

### Product tests with additional directions

Assume (6).
Put \(f=\dim F=\dim W,\ e=\dim E,\ N=3f+2e\).
For any matrix \(X\) let \(P\) be its scalar part, \(p_X=\operatorname{rank}P\), and let \(k_X\) be the rank of the pencil in \(A_i\) whose coefficients are the linear coefficients of \(X\) compressed from \(\ker P\) to \(\ker P^*\).
Then \(k_X=k_{X^*}\).
We have
\[
     N r_M(X^*X)=Np_X+k_X,\qquad
     N r_M(X)=Np_X+2k_X+q_X,\qquad q_X\ge0.                          \tag{13}
\]
To see this, separate the invertible part \(P_0\) of \(P\) by constant unitaries and write the resulting matrix as
\(\left(\begin{smallmatrix}P_0+U&B\\C&D_0\end{smallmatrix}\right)\)
with radical entries outside \(P_0\).
The Schur correction in \(X^*X\) is exactly \(B^*P_0(P_0^*P_0)^{-1}P_0^*B=B^*B\) modulo cubic terms.
The remaining block is \(D_0^*D_0\), giving the first formula.
In \(X\) itself, the Schur correction has only a long block from the first to the last layer.
The remaining two successive arrows \(U_1,U_2\) have ranks \(k_X,k_{X^*}\), respectively.
If \(V_0\) denotes the remaining long block, the extra rank \(q_X\) is the rank of \(V_0\) from \(\ker U_1\) to the cokernel of \(U_2\).
This follows by projecting the image to the middle layer and computing the kernel of that projection inside the image.
Empty pivots obey the same formulas.

In particular the first iterate is the rank of the square-zero module with arrows \(C_i\) on \(F\oplus W\), augmented by \(N-2f\) trivial summands.
It has adjoint symmetry, so [C1213](Yin_C_A1213_v1.md#finite-orders-at-the-trivial-character) realizes this iterate.
All further tests on it follow from the first part of the proof.
For \(r_M\) itself, the two comparisons by Hermitian squares follow from the same C1213 since the rank factors through \(A/J^3\).

For products, use two invariant subspaces in (5),
\[
                  L_1=0\oplus W\oplus V,\qquad
                  L_2=E\oplus W\oplus V .
\]
The induced actions on the quotients are scalar.
On copies of \(L_1\) the rank of \(X\) is \((2f+e)p_X+k_X\).
On copies of \(L_2\) it is at most \((2f+2e)p_X+k_X+q_X\).
Indeed the pivot elimination used in (13) preserves these subspaces in both directions.
For the remaining block, \(L_1\) contributes the range of \(U_2\), and the additional inputs from \(E\) lie in \(\ker U_1\).
Bounding the rank of \(XY\) by the projected image dimension of \(Y\) and the restricted rank of \(X\) now gives
\[
 \begin{split}
          Nr_M(XY)&\le(f+e)p_Y+(2f+e)p_X+k_X,\\
          Nr_M(XY)&\le f p_Y+(2f+2e)p_X+k_X+q_X.
 \end{split}                                                        \tag{14}
\]
Adding the first bound to its version for \(Y^*X^*\) proves (1) at \(m=2\).
Twice the first bound plus the second gives
\[
                    3r_M(XY)\le p_Y+r_M(X)+r_M(X^*X).
\]
Since \(r_M(P_m(Y))\ge p_Y\) by the diagonal actions on all three layers, adding \((m-3)r_M(XY)\le(m-3)r_M(X)\) proves (1) for every \(m\ge3\).

### Realization on equal layers

Suppose \(E=0\) in (5).
Change coordinates by \(\operatorname{diag}(S_0,I,S_0^{-*})\), acting on the old column to give the new column.
The two successive blocks become \(H_i,H_i\), and the long block is \(K_i=S_0^{-*}B_i S_0^{-1}=K_i^*\).
These are the matrices of multiplication by
\[
                       sH_i+s^2K_i
               \quad\text{on } W\otimes\mathbb C[s]/(s^3).
\]
In the group generators take
\[
             U_i(L)=\exp\big(\mathrm i(\delta H_i+\delta^2K_i)\big),
                         \qquad \delta=e^{-L/3}.                    \tag{15}
\]

Here is the rank calculation, also used below at other lengths.
Suppose \(U_i(s)\) are matrix series analytic at zero of size \(l\), unitary for small real \(s\) and equal to the identity at zero.
Make the generators act on \((\mathbb C[s]/(s^a))^l\) by the series modulo \(s^a\).
For any fixed matrix over \(A\), the resulting analytic matrix can be reduced to diagonal powers \(s^{b_j}\) and zero rows or columns by multipliers analytic and invertible at zero.
In fact choose a nonzero entry of least vanishing order, divide by its unit factor and clear its row and column using divisibility by that power.
Iterate on the shorter matrix.
These multipliers remain invertible modulo \(s^a\) and are uniformly bounded together with their inverses near zero.
Thus the ordinary rank modulo \(s^a\) over \(\mathbb C\) is \(\sum_j(a-b_j)_+\).
At \(s=e^{-L/a}\), the two invertible multipliers change \(b\) by \(O(L^{-1})\) by (10) in both directions.
With normalized trace on \(M_l(\mathbb C)\), the limit of \(B_L\) is \(\sum_j(1-b_j/a)_+/l\) by (9), as required.
This proves (15), since the sine series gives the prescribed actions through degree two.

If the \(B_i\) preserve \(E\), Hermitian symmetry makes them block diagonal on \(F\oplus E\).
The summand \(E\oplus E\) has square-zero action and adjoint symmetry, so C1213 applies there.
Use three copies of (15) on the other summand to give each module its correct dimension weight under normalized trace.
Omit any zero summand.

### Dimensions without definiteness

We first describe an arbitrary finite module with the first symmetry of (4).
Write \(\rho\) for the action in any basis.
The representation \(a\mapsto\rho(a^*)^*\) has the same matrix rank and dimension.
As above C990 gives an invertible intertwiner \(G_1\), so \(G_1\rho(a)=\rho(a^*)^*G_1\).
Its adjoint satisfies the same equations by replacing \(a\) by \(a^*\).
A phase combination \(\zeta G_1+\bar\zeta G_1^*\) is Hermitian and invertible for a suitable phase by the determinant argument above.
Hence the module has a nondegenerate Hermitian form for which the \(h_i\) are selfadjoint.

Put \(K=\{v:Jv=0\}\).
Then \(K=(JM)^\perp\) for this form since \(J=J^*\).
The radical of the form restricted to \(K\) is \(K\cap JM\).
Any complement of this radical in \(K\) is nondegenerate and is a sum of trivial modules, so split it off orthogonally.
The remaining module satisfies \(K\subseteq JM\), using \(K\) now for its own annihilator.
The symmetries (4) pass to this remaining module by subtraction of the known trivial contributions.

When \(K\subseteq JM\), choose a complement \(W\) of \(K\) in \(JM\).
The form on \(W\) is nondegenerate since \(K\) is the radical on \(JM\).
Write \(p=\dim K,\ w=\dim W\).
In \(W^\perp\) choose a dual complement \(V\) to \(K\) paired by the identity, and make its own form zero by subtracting half its Gram matrix in the \(K\) coordinates.
Such a complement exists because \(\dim M/JM=p\) and the induced pairing with \(K\) is nondegenerate.
Now identify \(K\) with a second copy of \(V\).
The action is
\[
           h_i(v,w_0,z)=(0,A_i v,B_i v+A_i^*G_W w_0),\qquad B_i=B_i^*,       \tag{16}
\]
where \(G_W\) is the invertible Hermitian matrix of the form on \(W\).
Indeed \(J(JM)\subseteq K\) by \(J^3M=0\), and the remaining identities follow by selfadjointness.
The images of the \(A_i\) span \(W\) since the \(h_i\) generate \(J\) modulo \(J^3\).

Put \(R=(h_1\ \cdots\ h_d)\).
On the module the image of \(R\) is \(JM\), and the kernel of the column \(R^*\) is \(K\).
Therefore the ordinary rank of \(R^*R\) is \(w\).
The image of \(RR^*\) lies in \(J^2M\), of dimension at most \(p\).
Consequently the second symmetry in (4) implies \(w\le\dim J^2M\le p\).

If \(K=J^2M\) on the original module there was no trivial summand to remove.
Apply (1) with \(m=3,\ X=R,\ Y=I_d\otimes R\).
The product has image \(J^2M\), and \(P_3(Y)\) vanishes on \(M\).
Thus \(3p\le(p+w)+w\), proving \(p=w\).
This last argument allows an indefinite middle form.

The distinction matters even with equal dimensions.
On \(\mathbb C[s]/(s^6)\) take \(h_1=s^2,\ h_2=s^3\) acting by multiplication.
Here \(K=J^2M=(s^4)\), and the scalar series \(\exp(\mathrm i s^2),\exp(\mathrm i s^3)\) realize the module by the calculation after (15).
Indeed the sine corrections have order at least six.
Yet (5) is impossible since \(h_2^2=0\) would give \(A_2^*A_2=0\), hence \(h_1h_2=0\), whereas \(s^5\ne0\).

### Reduction through dimension five

Assume (4) and the scalar instances of (2) and (3), with \(N\le5\).
For \(J^2M=0\) the result follows from C1213.
Otherwise remove the trivial summand as in (16), so \(w\ge1\).
Since \(w\le p\) and \(2p+w\le5\), the only possibilities are \(w=1\) and \(p=1\) or \(2\).
Change the sign of the whole form if necessary and normalize the basis to get (5).
By (6) the \(A_i\) are real multiples of a common nonzero row.
If \(p=1\), the realization (15) applies, with repetition and the removed trivial summand to give total size \(N\).
This handles all dimensions below five.

There remains \(p=2,w=1\) with no trivial summand removed.
Choose top coordinates so the common row is \((1,0)\), and let \(a,b\) denote the two basis vectors there, \(c\) the middle vector and \(a',b'\) the paired bottom vectors.
Use real linear combinations of the letters \(h_i\), taking \(t\) with row \((1,0)\) and a basis \(x_1,\ldots,x_{d-1}\) of the combinations with zero row.
All these changes of letters can be inverted before taking exponentials.
For a real linear combination \(x\) write
\[
             B_x=\begin{pmatrix} k_x&\bar d_x\\d_x&e_x\end{pmatrix},
                      \qquad k_x,e_x\in\mathbb R,\quad d_x\in\mathbb C .
\]
Write \(U\) for the real span of the \(x_j\) and \(\delta,e\) for the real linear maps \(x\mapsto d_x,\ x\mapsto e_x\).
Whenever possible choose \(t\) with \(e_t=0\), which is always possible if \(e|_U\ne0\).

We can arrange \(k_t=d_t=0\) while leaving \(B_x\) unchanged on \(U\).
In fact conjugate by \(P^{-1}(\cdot)P\) using
\[
       P=\begin{pmatrix}I&0&0\\ C&1&0\\ -C^*C/2&-C^*&I\end{pmatrix},
                          \qquad C=(-k_t/2,-\bar d_t).
\]
This adds \(A_i^* C+C^* A_i\) to \(B_i\) and preserves both successive arrows.
Another allowed change, with
\[
                   Q=\begin{pmatrix}1&0\\ \lambda&\mu\end{pmatrix},
                        \qquad \mu\ne0,
\]
uses \(\operatorname{diag}(Q,1,Q^{-*})\) in place of \(P\).
It fixes the rows \(A_i\), sends \(B_i\) to \(Q^*B_iQ\) and hence sends \(d_x,e_x\) to \(\bar\mu(d_x+\lambda e_x),|\mu|^2 e_x\).
Repeat the first change if needed.

If \(\delta\) vanishes on \(U\cap\ker e\), its restriction to \(U\) is a complex multiple of \(e|_U\).
Choose \(\lambda\) to remove all \(d_x\) on \(U\).
After restoring \(d_t=k_t=0\), all the \(B_i\) preserve the unused direction \(\mathbb C b\).
The direct sum realization applies.

Suppose now that some \(x\in U\cap\ker e\) has \(d_x\ne0\).
If \(e_t=0\), normalize \(d_x=1\) by choosing \(\mu\), and set \(y=x-k_x t^2\).
The resulting \(t,y\) act exactly as in (7).
We will verify below that this contradicts (2).

In the remaining case \(e|_U=0,\ e_t\ne0\).
Replace \(t,c\) by their negatives together if necessary and choose \(|\mu|\) so \(e_t=1\).
If the real dimension of \(\delta(U)\) is one, choose the phase of \(\mu\) so all \(d_{x_j}\) are real.
In the ordered basis \(1,s,s^2,s^4,s^3\) of \(\mathbb C[s]/(s^5)\) the actions are multiplication by
\[
                   t=s^2,\qquad x_j=d_{x_j}s^3+k_{x_j}s^4 .
\]
Invert the real changes of letters to express each \(h_i\) by a real polynomial \(f_i(s)\) of order at least two.
Use \(\exp(\mathrm i f_i(s))\) for the generators, since \(\sin f_i(s)=f_i(s)\) modulo \(s^5\).
The analytic calculation following (15), with \(a=5\), proves realization.
Repeating the scalar representation five times gives size \(N\).

If \(\delta(U)\) has real dimension two, take a complex linear combination \(Y\) of the \(x_j-k_{x_j}t^2\) acting only by \(a\mapsto b'\).
This is possible since the two rows \((d_{x_j})_j\) and \((\bar d_{x_j})_j\) are then complex linearly independent.
The map \(S=t^2\) acts only by \(a\mapsto a'\).
Thus the row in (3) has rank \(2/5\) and the column rank \(1/5\).
As \(r_M(t^3)=0\), this violates (3).
All cases are exhausted.
Necessity and the inclusion of the stated realizations in \(\mathcal C\) prove the equivalence.

For a single generator one may decompose the nilpotent \(h_1\) into chains of lengths at most three in any dimension.
Explicitly lift a basis of its squared image to length-three chains, extend their endpoints to a basis of \(\ker h_1\cap\operatorname{im} h_1\) with endpoints of length-two chains, and complete to a basis of \(\ker h_1\) with singletons.
Applying \(h_1^2\) and then \(h_1\) shows independence, and the chains span by successively subtracting lifts of the two images.
Each chain of length \(a\) is realized by \(\exp(\mathrm i s)\) at \(s=e^{-L/a}\) by the same calculation, with \(a\) repetitions.

### The two-generator obstruction and its weight

In (7), the active arrow for \(t\) is \(1\), the one for \(y\) is zero, and \(B_y\) exchanges the two top coordinates into the paired bottom ones.
Thus (5) and (6) apply, giving all iterated product tests.
Here \(JM=\langle c,a',b'\rangle,\ K=\langle a',b'\rangle\).
An endomorphism with induced matrices \(R_0,S_1\) on \(M/JM,K\), respectively, satisfies \(S_1 H=H R_0\) for \(H=E_{11}\) and \(H=E_{12}+E_{21}\), the two matrices of \(t^2,y\).
These equations force \(R_0\) to be lower triangular with equal diagonal entries, and \(S_1\) upper triangular with the same diagonal.
For an idempotent both must be zero or both the identity.
The map induced by \(t\) onto \(JM/K\) forces the same choice there.
In the zero case the idempotent lowers the filtration \(M\supset JM\supset K\supset0\), hence vanishes.
In the identity case its complement vanishes.
This proves indecomposability, hence exposure by C990.
It also implies indecomposability after restoring the third generator of C1217.

For the tests in (8) one obtains
\[
        r_M(T)=2/5,\quad r_M(S)=1/5,\quad r_M(T^3)=0,\quad
        r_M(T\ \ Y)=3/5,\quad r_M(Z)=2/5 .
\]
Indeed \(Z\) sends the two top coordinate pairs \((\alpha,\beta),(\gamma,\nu)\) to the bottom pairs \((\beta+\gamma,\alpha),(\alpha,0)\).
This gives a violation of (2) by \(1/5\), as used above.

For (8), \(T,Y\) evaluate to contractions, so \(\|Z\|\le2\).
From (9) the right side of the finite \(b\) inequality for (2) exceeds its \(B_L\) counterpart by at most \(8\eta+18\eta+3\eta+\eta=30\eta\), including the error after (12).
The left side only decreases on replacing \(b\) by \(B_L\).
The absolute coefficients of the five observations sum to \(15\), and \(30\eta\le15/L\), proving (8).

Finally let \(D(s)\) denote the left side minus the right side of (2) for this pair of matrices and a normalized Sylvester rank \(s\).
For every such rank \(q\) one has \(q(Z)\le q(T\ \ Y)+q(S)\) by splitting into rows and factoring \(S=T^2\) in the first row.
Hence
\[
              D(q)\ge 2q(S)-3q(T^3)-q(T)-1\ge-3 .
\]
For \(s\in\mathcal C\), [C990, item 1](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices) gives an unnormalized residual rank of mass \(1-w_M(s)\) after subtracting \(w_M(s)r_M\).
Since \(D(s)\le0\) while \(D(r_M)=1/5\), affineness gives \(w_M(s)/5-3(1-w_M(s))\le0\).
This proves the weight bound.
The calculation uses the same five matrices on the three-generator module, so it proves that bound there as well.

## Current assessment

[Selected decision](#decision-reviewed-three-layers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:04 |
| status | open |
| reason | I submit the product and block inequalities, the realization criteria and the two-generator separation for independent proof inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three inequalities, definite pairings, layer dimensions, realization through dimension five, sharp dimension and generator count for the obstruction, and quantitative bounds. |
| argument | [Argument](#argument) | Scaling costs, Schur complements, equivalence of pencils, matrix series, the two invariant subspaces, reduction by the Hermitian form, dimension-five alternatives and the five tests. |
| dependency | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Sylvester ranks of logarithmic limits, adjoint symmetry, change of scale and the comparisons by Hermitian squares. |
| dependency | [C1213](Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Truncated coordinates, comparison by Hermitian squares, the square-zero pencil formula and realization. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Identification of finite modules of equal dimension from all matrix ranks, exposure and positivity of the residual rank. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and multiplicativity on bounded invertibles in a finite tracial algebra for (10) and (11). |
| support | [C1217](Yin_C_A1217_v1.md#decision-reviewed-fifteen-tests) | The original five-dimensional module on three generators, restricted here to its first two. |

### Decision reviewed-three-layers

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:25 |
| status | proved |
| reason | I accept the three inequalities, the paired case and classification through dimension five after review. The obstruction uses the two-generator module and rules out the full closed convex hull. The finite-dimensional criteria assume the third augmentation power kills the module. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three inequalities, definite pairings, layer dimensions, realization through dimension five, sharp dimension and generator count for the obstruction, and quantitative bounds. |
| argument | [Argument](#argument) | Scaling costs, Schur complements, equivalence of pencils, matrix series, the two invariant subspaces, reduction by the Hermitian form, dimension-five alternatives and the five tests. |
| dependency | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Sylvester ranks of logarithmic limits, adjoint symmetry, change of scale and the comparisons by Hermitian squares. |
| dependency | [C1213](Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Truncated coordinates, comparison by Hermitian squares, the square-zero pencil formula and realization. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Identification of finite modules of equal dimension from all matrix ranks, exposure and positivity of the residual rank. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and multiplicativity on bounded invertibles in a finite tracial algebra for (10) and (11). |
| support | [C1217](Yin_C_A1217_v1.md#decision-reviewed-fifteen-tests) | The original five-dimensional module on three generators, restricted here to its first two. |
| review | [R1171](../audits/reviews/Yin_R_A1171_v1.md#finding) | All assertions, including the reduction of the Hermitian pairing, the cases in dimension five and the finite numerical tests. |
