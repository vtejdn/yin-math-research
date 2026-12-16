---
author: Yin
---

# One shared coordinate and stronger metric estimates for a finite factor

On 15 December 2026 UTC the delegated researcher for Yin continued the [height minimization for A0007](../claims/Yin_C_A0730_v1.md#statement).
Throughout this working calculation use (1)–(13) and their notation from [C730](../claims/Yin_C_A0730_v1.md#a-bound-depending-only-on-the-common-coordinates).
In particular [the private blocks](../claims/Yin_C_A0730_v1.md#removing-the-two-private-blocks) and their Schur complements determine the matrices in (10)–(12).
The question is how much of the loss can be removed with one finite factor.
The comparisons below are separate from the independently checked statements of C730.

## One shared coordinate with no loss

Suppose now \(n_0=1\), \(G_1\) is finite and \(G_2\) is any group with \(D(G_2)\).
There is no conjugacy class hypothesis on \(G_2\).
Then
\[
                            \mathcal P(T)\ge0.                        \tag{14}
\]
This covers arbitrary numbers of private coordinates and arbitrary kernels.
It uses (11)–(12), which do not need scalar minimizers.
In particular (14) is independent of the comparison of projection lattices in (2).

### A bound from the diagonal of a rational projection

For a finite group \(G\) of order \(N\) use the ordinary lattice height of the rational subspace in the regular coordinate representation, divided by \(N\).
This is a height as in (1).
Indeed the rational regular closure acts by rational matrices, since for a rational matrix its inverse between its initial and final subspaces and its zero extension are rational by rational linear equations.
The lattice kernel and image proof of (1) and the complement identity are the [ordinary volume calculation](Yin_D_A0109.md#choices-on-an-elementary-abelian-group).
Ordinary matrix traces and logarithms are divided by \(N\).

For every subspace \(W\) in these coordinates let \(f\) be the fractional part of \(d(W)\).
With \(0\log0=0\),
\[
             2h(W)\ge\max\{-f\log f,-(1-f)\log(1-f)\}.              \tag{15}
\]
To see this take a column basis \(B\) of the integer lattice of \(W\) and let \(P=B(B^*B)^{-1}B^*\) be its real orthogonal projection.
For each subset \(I\) of coordinate indices of size \(\dim_{\mathbb R} W\) in the real model put
\[
                p_I=\det P_{I,I}
                          =\frac{|\det B_I|^2}{\det(B^*B)} .
\]
The numbers sum to one by expanding the Gram determinant.
Moreover \(\sum_{I\ni j}p_I=P_{jj}\), by the same expansion after multiplying row \(j\) of \(B\) by \(\sqrt t\).
The Gram determinant ratio is \(1+(t-1)P_{jj}\) by the rank-one determinant formula.
Each nonzero \(p_I\) is at least \(\exp(-2N h(W))\) by integrality of \(B\).
It is at most \(\prod_{j\in I}P_{jj}\) by the volume bound for a Gram determinant.
Thus
\[
                   2N h(W)\ge -\sum_I p_I\log p_I
                             \ge -\sum_j P_{jj}\log P_{jj}.
\]
Within each block of \(N\) coordinates the projection diagonal is constant, since the range is invariant under the right regular action.
Call the constants \(q_l\).
They lie in \([0,1]\) and sum to \(d(W)\).
By concavity the sum of \(-q_l\log q_l\) at fixed total is minimized by taking all but at most one entry zero or one.
Indeed move any two fractional entries with fixed sum to an endpoint giving the smaller value.
The minimum is \(-f\log f\).
Apply the same argument to the complementary projection, using equality of the two heights, to get (15), also for integer dimensions.

### Arithmetic cost of the two restrictions

Write the two relevant blocks of \(X_i\) as \([D_i\ B_i]\), in order of private and shared columns.
Use
\[
 \begin{split}
   Y_i&=(1-P_{\operatorname{im}D_i})B_i,\qquad
   a_i=d(\ker D_i),\qquad u_i=d(\ker Y_i),\\
   e_i&=2\mathcal P(D_i)+2\mathcal P(Y_i),\qquad q=u_1+u_2 .
 \end{split}
\]
Here \(D_i\) acts just on the private coordinates and \(Y_i\) acts on one coordinate, so \(0\le u_i\le1\).
We claim
\[
  \nu=a_1+a_2+(q-1)_+,\qquad
  e_1\ge H(u_1),\quad e_2\ge0,\qquad
  H(x)=-x\log x-(1-x)\log(1-x).                                    \tag{16}
\]
For the kernel identity, the two private images occupy disjoint row spaces.
Subtracting the rank of the private columns leaves precisely the rank of the stacked \(Y_i\) over the free product, by projecting off those images.
In the one shared coordinate the two kernel projections are free and have traces \(u_i\).
Their meet has trace \((q-1)_+\) by [C515, (2)](../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum), applied to the two positive Grams of \(Y_i\), with scalar projections zero and one as the only trials.
The \(Y_i\) lie in the two separate factor algebras and are bounded, as required there.
This proves the first assertion.

On the first factor take the height from (15), and on the second take any height given by \(D(G_2)\).
Apply (1) to \(D_i\) on the full private space and then [C676, (5)](../claims/Yin_C_A0676_v1.md#adding-integral-observations) with \(W=\operatorname{im}D_i\) and \(B=B_i\).
Adding gives
\[
              e_i\ge2h(\ker Y_i)+
                          2h(\ker D_i\oplus\operatorname{im}X_i).
\]
Here and below the height for each expression is taken in its own factor.
The dimension in the last term is \(n_i+1-u_i\), since the extra column adds rank \(1-u_i\).
The bound for \(e_2\) follows from nonnegativity.
For \(0<u_1<1\) the fractional dimensions in the first factor are \(u_1,1-u_1\).
Apply (15) to each, using respectively the bounds \(-u_1\log u_1\) and \(-(1-u_1)\log(1-u_1)\).
The endpoints follow from nonnegativity.
This proves (16).

### Eliminating the shared scalar

For an arbitrary positive scalar \(g\), elimination of the private columns gives
\[
 \begin{split}
 F_i(g)&=\ell(D_i^*D_i+sI)+\ell(g+Z_i),\\
 Z_i&=B_i^*\big(I-D_i(D_i^*D_i+sI)^{-1}D_i^*\big)B_i
                                      \ \ge Y_i^*Y_i.
 \end{split}
\]
The inverse comparison follows from the singular calculus, since the expression in parentheses is the identity on the complement of the private image and positive on that image.
Separating the kernel contributions and using (16) gives
\[
                       F_i(g)\ge a_i\log s+e_i+u_i\log g .            \tag{17}
\]
Also \(\tau((h_i+Z_i)^{-1})=c^{-1}\) by (11), with the normalized trace on one coordinate.
Concavity of the scalar logarithm on its spectral distribution yields
\(\ell(h_i+Z_i)\ge\log c\).
Consequently when \(c\ge1\), (11) and nonnegativity of \(\mathcal P(D_i)\) give
\(\ell(T+sI)\ge (a_1+a_2)\log s+\log c\ge\nu\log s\).

It remains to consider \(c\le1\).
If \(q=0\), use (17) in (12) with any positive split to get the same conclusion.
For \(q>0\) take \(g_i=(c+s)u_i/q\), using positive splits tending to this choice when one \(u_i\) vanishes.
Apply (17) before passage to such a limiting split, so no inverse at zero is needed.
Together with (12) and (16) this gives
\[
 \begin{split}
      \ell(T+sI)-\nu\log s\ \ge\
       H(u_1)+q\log(c+s)-\log c
           +\sum_i u_i\log u_i-q\log q-(q-1)_+\log s .              \tag{18}
 \end{split}
\]
For \(0<q\le1\), \(q\log(c+s)-\log c\ge(q-1)\log c\ge0\).
The other terms give \(H(u_1)-qH(u_1/q)\ge0\) by concavity and \(H(0)=0\).
For \(1<q\le2\), put \(z=c/s\ge1\).
Then
\[
         q\log(z+1)-\log z
                      \ge q\log q-(q-1)\log(q-1)
\]
by minimizing at \(z=1/(q-1)\).
The lower bound in (18) is therefore at least
\[
            -(1-u_1)\log(1-u_1)+u_2\log u_2-(q-1)\log(q-1)
                      =u_2 H\big((1-u_1)/u_2\big)\ge0 .
\]
This proves \(\ell(T+sI)\ge\nu\log s\) in every case.
Subtract \(\nu\log s\) and integrate on the positive spectrum as in (13) to obtain (14).

## A stronger comparison for a finite factor

For any finite group \(G\) there is a version of the second estimate of (3) in which the matrix inside the logarithm can be smaller.
Suppose \(H,C\) are positive definite real scalar \(n\)-square matrices, \(X\) is a rectangular integral matrix over \(G\) with \(n\) columns, and
\[
                 Q=X^*X+H,\qquad E(Q^{-1})\le C^{-1},                \tag{19}
\]
where \(E\) is the entrywise regular trace.
Then, for the scalar filtration from (2),
\[
                \ell(Q)-\log\det C
                      \ge\int_0^\infty\operatorname{rk}(XP_{S_t})\,dt .
                                                                         \tag{20}
\]
This handles the change from \(H_i\) to \(C\) in (10) separately for each finite factor.
The proof uses the actual regular lattice of the finite factor.
It does not prove (20) for every group satisfying the determinant bound.

### A bound for the kernel with the smaller metric

Write \(N=|G|\), and compute in the finite real regular coordinate space, with one block of \(n\) coordinates for each group element.
For a rational subspace \(K\) preserved by the right regular action, consider the matrix
\[
                 B_K=P_K (P_K H P_K|_K)^{-1} P_K,
\]
with the inverse on \(K\) and extension by zero.
If each diagonal block of \(B_K\) is at most \(C^{-1}\), we claim
\[
             \frac{2}{N}\log\operatorname{covol}_H(K\cap\mathbb Z^{nN})
                           \ge -\int_0^\infty d(K\cap S_t)\,dt.       \tag{21}
\]
Here the volume on the left uses the metric \(I_N\otimes H\).
We write the same scalar matrix for its amplification when the block count is understood.
For the case \(K=\ker X\), (19) implies the hypothesis since \(B_K\le Q^{-1}\).
Indeed the compression of \(Q\) to \(K\) equals that of \(H\), and the extended inverse of that compression is dominated by \(Q^{-1}\) as in the proof of (3).
All diagonal blocks of \(Q^{-1}\) agree with \(E(Q^{-1})\) by the right action.

We record the slope calculation for the ordinary scalar lattice.
List the successive distinct subspaces of the filtration for all real parameters in increasing order of inclusion,
\[
                  0=L_0\subset L_1\subset\cdots\subset L_b=\mathbb R^n.
\]
Let \(t_j\) be the parameter at which \(L_j,L_{j-1}\) are both minimizing.
The slopes \(\lambda_j=-t_j\) increase strictly.
The lattice on \(L_j/L_{j-1}\) is the image of \(L_j\cap\mathbb Z^n\) there, and the metric is the quotient of \(C\), namely the minimum of the squared \(C\)-norm over lifts of a class.
Every rank \(r\) sublattice in that quotient has twice its log volume at least \(\lambda_j r\).
Indeed saturate it in its rational span, which can only decrease volume.
Lift its span to the inverse image \(Y\) in \(L_j\).
The volume of \(Y\cap\mathbb Z^n\) in the \(C\)-metric is the product of the corresponding volume for \(L_{j-1}\) and that of the saturated quotient lattice in its span, by completing a basis and projecting orthogonally in this metric.
The minimizing inequality for \(L_{j-1}\) against \(Y\) at \(t_j\) gives the bound.
The whole quotient has equality since \(L_j\) also minimizes.
The existence of the adjacent tie parameters follows from the minimum of the finitely many affine functions in (2), keeping the largest minimizer at a tie.
A space minimizing only at the tie does not enter this list unless it is that largest minimizer.

To prove (21), intersect \(K\) successively with the amplified \(L_j\) as \(j\) decreases.
In passing from \(K\cap L_j\) to \(K\cap L_{j-1}\), take the quotient maps to \(L_j/L_{j-1}\) on one group coordinate at a time, keeping the kernel of each map before using the next coordinate.
After all \(N\) maps the required intersection has been reached.
All these maps take integer lattice points to the specified quotient lattices.

Each such map on its current kernel is contractive from the \(H\)-metric to the quotient \(C\)-metric.
In fact the adjoint of the inclusion of \(K\) with its \(H\)-metric into the ordinary Euclidean space, followed by that inclusion, gives \(B_K\) on the ambient space.
Thus projecting \(K\) to any one block has squared norm at most one with output metric \(C\), by the assumed diagonal block bound.
Restriction to a smaller kernel preserves contractivity, and passage to the quotient of \(C\) is contractive.
For a map of rank \(r\) in this procedure, the original covolume is at least the kernel covolume times the covolume of the image lattice.
Indeed extend a kernel basis and project the added vectors off its span in the domain metric.
Their volume cannot increase on applying the map.
The image lattice has twice its log volume at least \(\lambda_j r\).
Summation and division by \(N\) therefore give the lower bound
\[
           \sum_j\lambda_j\big(d(K\cap L_j)-d(K\cap L_{j-1})\big).
\]
Dropping the nonnegative slopes leaves exactly the right side of (21), by integrating the finite filtration.
This proves the claim.

### Restricting to the negative slopes

Let \(S\) be the sum of the layers of strictly negative slope in the sense that \(S=L_j\) for the largest \(j\) with \(\lambda_j<0\), or zero if there is none.
It minimizes the scalar objective at \(t=0\).
Use a basis \(D\) of \(S\cap\mathbb Z^n\) on columns and extend it to an integral unimodular matrix.
Replace the remaining columns by their projections off \(S\) in the \(C\)-metric, obtaining a real change of basis \(L\) of determinant of absolute value one.
Then \(L^* C L=\operatorname{diag}(C_0,C_1)\) with \(C_0=D^* C D\).
Write
\[
            Q_0=D^* Q D=(XD)^*(XD)+D^* H D.
\]
The changed inverse bound is
\[
                  E((L^* Q L)^{-1})\le\operatorname{diag}(C_0^{-1},C_1^{-1}).
\]
In particular \(E(Q_0^{-1})\le C_0^{-1}\) by inverse compression.
Also
\[
                         \ell(Q)\ge\ell(Q_0)+\log\det C_1.           \tag{22}
\]
Indeed the inverse of the Schur complement of \(Q_0\) is the other diagonal block of the changed inverse.
Its diagonal blocks indexed by group elements are all at most \(C_1^{-1}\).
The ordinary determinant is at most the product of their determinants by successive positive Schur complements, and the group trace divides the logarithm by \(N\).
This gives (22), since the congruence by \(L\) preserves the trace logarithm here.

The strictly negative part of the scalar filtration for \(C_0\) is the filtration for \(C\) inside \(S\), expressed in the basis \(D\).
Indeed for every \(t>0\) the original minimizers lie in \(S\) by the nesting argument, and the basis identifies the respective integer lattices and restricted metrics.
In particular \(\log\det C_0=j_C(0)\).
The matrix \(XD\) is integral.
Pivoting \(Q_0\) on \(\ker(XD)\) as for (3), and taking the regular lattice height in (1), gives
\[
     \ell(Q_0)\ \ge\
        \frac2N\log\operatorname{covol}_{D^* H D}
                        \big(\ker(XD)\cap\mathbb Z^{N\dim S}\big)
       \ \ge\ -\int_0^\infty d(\ker X\cap S_t)\,dt .
\]
The first bound uses \(2\mathcal P(XD)\ge 2h(\ker(XD))\) and the metric compression on the kernel.
The second is (21) in the changed coordinates.
Since \(\log\det C=\log\det C_0+\log\det C_1\), use (8) and (22) to conclude (20).
In particular no choice of integral coordinates diagonalizing the given real scalar matrix was needed.

## A stronger one-sided estimate that fails

The preceding estimate uses \(C\) in the flag for the finite factor.
One might try to use the other metric \(B=C-H\) to absorb the change on the second factor too.
We give two tests of this proposal.
Here take \(H=tI_2\), \(t>0\), and set
\[
             C^{-1}=E((X^*X+H)^{-1}),\qquad B=C-H .
\]
When \(B>0\), the estimate in question would require
\[
      \ell(X^*X+H)-\log\det C
          \ \ge\ -\int_0^\infty d(K\cap S_v(B))\,dv-\log\det B ,
                         \qquad K=\ker X,                            \tag{23}
\]
where \(S_v(B)\) is the family from (2) with metric \(B\).
In both tests \(d(K)=1\) and \(B/t\) tends to the Gram matrix of an integral unimodular basis.
Then each scalar slope of \(B\) equals \(\log t+o(1)\).
Indeed after a fixed unimodular change of the integer lattice the normalized metric \(B/t\) lies between \((1-\varepsilon_t)I\) and \((1+\varepsilon_t)I\) with \(\varepsilon_t\to0\).
For a rational subspace its metric volume term is bounded below using nonnegativity of the ordinary lattice height.
For comparison with the full trial use the corresponding upper eigenvalue bound on the Schur complement as in the proof of (2).
Thus the zero and full trials are forced on the two sides of an interval of length \(o(1)\) about \(-\log t\).
It follows that the right side of (23) is \(-\log t+o(1)\).

In the delegate's example \(G=C_2=\langle g\rangle\) and \(X=[1+g,\ 1]\).
The two character rows are \([2,1]\) and \([0,1]\), so
\[
      t C^{-1}\ \longrightarrow\
        \begin{pmatrix}3/5&-1/5\\-1/5&2/5\end{pmatrix},\qquad
      B/t\ \longrightarrow\begin{pmatrix}1&1\\1&2\end{pmatrix}.
\]
These follow by averaging the kernel projections of the two rows and then inverting.
The second limit is the Gram matrix of the columns \((1,0)\), \((1,1)\).
Since \(\ell(X^*X+tI)=\tfrac12\log(t(t+5))+\tfrac12\log(t(t+1))\), the left side of (23) is
\(-\log t-\tfrac12\log5+o(1)\).

In the main researcher's example take \(X=[1,\ g]\) for any nonidentity group element, in particular in a finite group.
The row Gram is \(2\) and the input support projection \(X^*X/2\) has entrywise expectation \(I/2\).
Consequently
\[
       C^{-1}=\tfrac12\big(t^{-1}+(t+2)^{-1}\big)I,\qquad
       B=\frac{t}{1+t}I .
\]
The left side of (23) is \(\log(t(t+2))-\log\det C=-\log t-\log2+o(1)\).
Both examples contradict (23) for all sufficiently small \(t\).
They test the one-factor statement for the indicated positive metric.
No second row realizing this metric through (10) is asserted.
