---
author: Yin
---

# Scalar minimizers of a height with a positive definite metric

A delegated researcher and the main researcher for Yin independently proposed using conjugation invariance to obtain a scalar minimizer of a height on a group with infinite nonidentity conjugacy classes.
On 15 December 2026 UTC the delegate worked out the weighted inequalities, the passage from a minimizing sequence to an ordinary rational subspace, a version using finite twists and a comparison for a free sum.
This addresses the common positive definite matrix in [C515, (4)](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) for [A0007](../tasks/Yin_T_A0007_v4.md#contract).
The minimization uses the height of [C676](Yin_C_A0676_v1.md#statement) and the filtration argument of [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice).

A second delegated argument on 15 December 2026 UTC developed the simultaneous choice of heights for signed permutation twists.
I include that argument and the integer basis calculation here.
The extra hypothesis in (2) is used to get scalarity in this proof.
The deductions in (3) and (9) below only require the conclusion (2) for the corresponding heights over all the scalar metrics.

## Statement

Let \(G\) be a discrete group with \(D(G)\).
Use the subspaces of C676 in finite numbers of coordinates over \(H=\ell^2(G)\).
Thus \(P_W\), the orthogonal projection onto \(W\subseteq H^n\), belongs to the matrix ring over the actual \(*\)-regular closure of \(\mathbb QG\) in the affiliated algebra.
We write \(d(W)=\operatorname{tr}P_W\), with the regular trace summed on matrix diagonals.
Images and sums of subspaces are closed.
Use \(\mathcal P\) for the logarithmic determinant with zero omitted and \(\ell=\operatorname{tr}\log\) on positive invertible elements, with \(\ell_W\) denoting the trace logarithm on \(W\) without normalizing the trace there.
A zero corner contributes zero.
A height \(h\) means a function in [C676, condition 2](Yin_C_A0676_v1.md#statement).
In particular, for every matrix \(T\) over \(\mathbb ZG\),
\[
             h(\ker(T|_W))+h(TW)-h(W)\le\mathcal P(TP_W).            \tag{1}
\]
It is nonnegative, additive on coordinate direct sums, unchanged by coordinate permutations and by orthogonal complementation, and zero on zero and full subspaces.

For a real symmetric positive definite \(n\)-square matrix \(C\), acting on the scalar coordinates, put
\[
  J_C(W)=2h(W)+\ell_W(P_W C P_W),\qquad
  j_C(t)=\inf_W\{J_C(W)+t d(W)\}\quad(t\in\mathbb R).
\]
Call a subspace scalar rational if it comes by amplification from a rational subspace of \(\mathbb R^n\).
For a rational \(V\subseteq\mathbb R^n\) write
\(b(V)=\log\operatorname{covol}(V\cap\mathbb Z^n)\) in its span, with \(b(0)=0\).

Suppose every nonidentity conjugacy class of \(G\) is infinite.
Then for **every** height \(h\),
\[
       j_C(t)=\min_{V\subseteq\mathbb R^n\ {\rm rational}}
                   \{2b(V)+\log\det_V(P_V C P_V)+t\dim V\}.
                                                                         \tag{2}
\]
The same conclusion holds for a single height working for every \(C\) and \(t\) if every nonidentity element with a finite conjugacy class survives in a finite quotient of \(G\).
In this version take the height fixed under the twists specified below.

One can use a decreasing family \(S_t\) of ordinary rational minimizers of (2).
It has only finitely many distinct members, and the minimizer is unique except at finitely many \(t\).
We also denote the corresponding amplified subspaces by \(S_t\).
For every \(W\) as above and every rectangular integral \(X\) with \(n\) columns,
\[
 \begin{split}
             J_C(W)&\ge-\int_0^\infty d(W\cap S_t)\,dt,\\
      \ell(X^*X+C)-\log\det C
                  &\ge\int_0^\infty \operatorname{rk}(X P_{S_t})\,dt .
 \end{split}                                                            \tag{3}
\]
Both integrands vanish for \(t>\max(0,\log\|C^{-1}\|)\).
The same ordinary scalar subspaces work for all groups and heights in the indicated cases.

## Proof of scalar minimization

### Changing the inner product

For an allowed \(W\), \(\tfrac12\ell_W(P_W C P_W)\) is the logarithm of the isomorphism \(C^{1/2}:W\to C^{1/2}W\).
This use of the image is in the ambient von Neumann algebra.
No height on the transformed space is required.
For positive definite real scalar metrics \(C\) on the source and \(D\) on the target of an integral \(T\), write \(K=\ker(T|_W)\), \(V=TW\).
Then
\[
        J_C(K)+J_D(V)-J_C(W)
             \le 2\mathcal P\left(D^{1/2} T C^{-1/2} P_{C^{1/2}W}\right).
                                                                         \tag{4}
\]
Indeed \(C^{1/2}\) takes \(K\) onto \(C^{1/2}K\) and induces an isomorphism between their orthogonal complements inside the respective domain subspaces.
For this latter map first apply \(C^{1/2}\) and then project off \(C^{1/2}K\).
Its logarithm is the difference of the logarithms for \(C^{1/2}\) on \(W\) and \(K\) by block triangular additivity.
It and its inverse are bounded since the scalar metric is bounded above and below.
On these complements the transformed restriction composed with the induced isomorphism equals the original restriction followed by \(D^{1/2}\) on \(V\).
The original restricted logarithm is finite by (1) and boundedness of \(T\).
The logarithms add on composition by the [isomorphism argument on the supports](Yin_C_A0675_v1.md#maps-between-subspaces), also for the bounded metric changes with bounded inverses.
The projection and metrics for those changes need only lie in the ambient finite algebra.
Substitution in (1) gives (4).

The function \(J_C\) is submodular,
\[
              J_C(W+V)+J_C(W\cap V)\le J_C(W)+J_C(V).                 \tag{5}
\]
Apply (4) to addition on \(W\oplus V\) with source metric \(C\oplus C\) and target metric \(C\).
The kernel is the signed diagonal copy of \(I=W\cap V\).
Its value for \(J_{C\oplus C}\) is \(J_C(I)+d(I)\log2\), by applying (4) to the diagonal embedding and its left inverse given by the first-coordinate projection.
The transformed addition is ordinary addition on \(C^{1/2}W\oplus C^{1/2}V\).
Its doubled logarithm is at most \(d(I)\log2\).
Indeed the common part contributes exactly this term.
On the two remaining subspaces orthogonal to the common part within each domain summand, addition is injective and its Gram has trace equal to the dimension of that domain.
Use \(\log x\le x-1\) on its positive spectrum, as in [C676](Yin_C_A0676_v1.md#submodularity-and-existence).
This proves (5).

For later use the infimum for \(m\) identical diagonal copies of \(C\), at the same parameter \(t\), is \(m j_C(t)\).
The upper bound follows by direct sums.
For the lower bound apply (4) to the projection of an arbitrary trial onto its first block, using the matching block metrics.
The transformed projection is contractive, so its logarithm is nonpositive.
The kernel lies in the remaining blocks.
Adding the dimension terms and continuing on the remaining blocks gives the lower bound.

### Almost minimizing projections

The function \(j_C\) is finite, concave and Lipschitz with constant \(n\).
Indeed \(h\ge0\), \(W=0\) is allowed, and all metric compressions are bounded below by the least eigenvalue of \(C\).
At a point \(t\) of differentiability, every sequence of trials \(W_i\) with values tending to \(j_C(t)\) has
\[
                            d(W_i)\longrightarrow j_C'(t).
\]
This follows by comparing each trial at \(t\) to the infima a fixed distance on either side of \(t\), then taking that distance to zero in the two difference quotients.
Such points are dense since the one-sided slopes of a concave function are decreasing, and the open intervals between unequal one-sided slopes at distinct points are disjoint.

By (5) and the dimension formula the sum of the errors at the join and the meet of two trials is at most the sum of the individual errors.
Thus the dimensions of \(W_i+W_l\) and \(W_i\cap W_l\) both tend to \(j_C'(t)\) as \(i,l\to\infty\).
Their difference bounds the rank of \(P_{W_i}-P_{W_l}\), since this operator vanishes on the intersection and on the orthogonal complement of the sum.
The projections therefore have a unique rank limit \(P\), the same for every minimizing sequence by interleaving.

For clarity, take a subsequence with the ranks of successive differences summable.
The join of the ranges of all differences from index \(a\) onward has trace tending to zero as \(a\to\infty\), by subadditivity on finite joins and normality.
On the complement of that join the projections of this tail all agree, since their differences are selfadjoint.
These complements increase to the identity, so the subsequence has a strong limit in the von Neumann algebra, a projection by uniform boundedness.
The same tail estimate gives convergence to it in rank, and the Cauchy property gives the conclusion for the full sequence.
This variant of the [filtration calculation in C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) uses no assertion of continuity of \(h\) in the rank metric.

### The center and finite twists

Inner automorphisms preserve the height by [C676](Yin_C_A0676_v1.md#invariance-and-restrictions) and preserve the scalar metric.
The uniqueness just proved makes every entry of \(P\) central.
The group Fourier coefficients of each such entry are constant on conjugacy classes and square summable, so they vanish on all infinite conjugacy classes.
This proves that \(P\) is scalar when all nonidentity conjugacy classes are infinite.
Moreover it is real since the rational regular closure is fixed entrywise by complex conjugation in the group basis, which preserves relative inverses, and the strong projection limit preserves that reality.

Here is the extension using finite quotients.
For any finite permutation representation \(\pi\) of degree \(m\), let
\(\Delta_\pi(g)=g\otimes\pi(g)\).
One can choose \(h\) such that
\[
                         h(\Delta_\pi W)=m h(W)                     \tag{6}
\]
for all these representations at once.
The simultaneous choice for signed permutations is proved below in [the finite twist argument](#a-common-choice-for-twists-by-finite-representations).
To recall the argument, conjugation of the regular amplification on the fiber at \(x\) by \(\pi(x)\) implements \(\Delta_\pi\).
It preserves kernels, images and regular operations and multiplies the unnormalized matrix trace by \(m\).
Integral matrices go to integral matrices.
Thus \(h\mapsto m^{-1}h\circ\Delta_\pi\) acts continuously and affinely on the nonempty compact convex space of heights.
These operations commute by permutation of the two tensor factors.
Successive averaging of powers and taking cluster points gives a fixed height for each finite list, and compactness gives (6) simultaneously.

At a differentiability point of \(j_C\), the two sequences of projections
\(\Delta_\pi P_{W_i}\) and \(P_{W_i}\otimes I_m\) are both minimizing for the amplified scalar metric \(C\otimes I_m\).
For the former this uses (6) and the corresponding trace formula for the compressed metric.
For the latter use direct sums.
The infimum is \(m j_C(t)\) by the projection argument after (5), so the amplified infimum function is differentiable at \(t\).
The two limits are equal by the same uniqueness.
Thus
\(\Delta_\pi P=P\otimes I_m\), since the implementing unitary preserves strong convergence.
At each nonzero Fourier coefficient of an entry of \(P\) this forces \(\pi(g)=I_m\).
Now take the regular permutations of finite quotients.
Under the stated hypothesis on the finite conjugacy classes only the identity remains.
This proves scalarity in the second case of (2) as well.

### From real to rational scalar subspaces

Write \(P\) for the rank limit at a differentiability point, now the amplification of an ordinary real subspace \(V\) of dimension \(k\).
For every \(k\)-by-\(n\) integer matrix \(B\) invertible as a map from \(V\) to \(\mathbb R^k\),
\[
                \liminf_i h(W_i)\ \ge\ -\log|\det(B|_V)|,            \tag{7}
\]
with Euclidean orthonormal coordinates on \(V\).
Indeed (1) and nonnegativity give \(h(W_i)\ge-\mathcal P(BP_{W_i})\).
The singular measures converge weakly on a common compact interval by strong convergence of the projections and their adjoints and uniform boundedness.
Equivalently each fixed Gram moment converges by rank convergence and the bound on operator norms.
Apply [C641, (a)](Yin_C_A0641_v1.md#singular-limits), which gives the upper limit bound on the omitted-zero logarithms without any lower bound on singular values.
This proves (7).
The heights of the minimizing sequence are bounded since the compressed metric is uniformly bounded above and below.

If \(V\) were irrational, write it, after a coordinate permutation, as the graph of a real matrix \(U\) with some irrational entry \(U_{ij}\).
Use all the first \(k\) coordinates except the \(j\)-th, replacing it by
\(p x_j-q x_{k+i}\) with integers \(p,q\).
On the graph the absolute determinant is
\[
                       \frac{|p-qU_{ij}|}{\sqrt{\det(I+U^*U)}} .
\]
This can be made arbitrarily small and nonzero by placing the fractional parts of \(0,U_{ij},\ldots,l U_{ij}\) into \(l\) equal intervals and taking a difference, then increasing \(l\).
It contradicts the uniform bound and (7).

For rational \(V\), take a basis matrix \(D\) of \(V\cap\mathbb Z^n\) on columns, and extend these columns to an integral unimodular matrix.
Such an extension follows by diagonalizing integer equations defining \(V\) using invertible integer operations, as detailed in [the lattice calculation](#integer-bases-and-a-finite-group-example).
Use the first \(k\) rows of the inverse for \(B\) in (7).
The determinant on \(V\) then has absolute value \(\exp(-b(V))\).
Also \(h(V)=b(V)\) on the amplified scalar space by (1) in the two directions with \(D\) and this left inverse.
This covers the zero subspace by the empty determinant convention.
The compressed metric term is continuous along the sequence by applying continuous functional calculus on a common compact positive interval to \(P_{W_i}CP_{W_i}+1-P_{W_i}\).
It follows that \(V\) actually attains the infimum at \(t\).

The scalar minimizers needed in this argument range over a finite set even as \(t\) varies.
For \(t>\log\|C^{-1}\|\), only the zero subspace can minimize by the lower eigenvalue bound.
For \(t<-\log\|C\|\), only the full space can minimize.
Indeed the logarithm of the Schur complement on any orthogonal complement is at most its dimension times \(\log\|C\|\), by comparison with the compression of \(C\).
On the remaining compact interval the scalar minimizing candidates have bounded \(b(V)\).
An exterior product of the integer basis vectors has integer coordinates and Euclidean norm \(\exp b(V)\), so there are only finitely many such products.
The spanned subspace is determined by the exterior product, by testing which vectors have zero exterior product with it.
Equation (2) now holds for all \(t\) by continuity and the dense set of differentiability points.
The scalar minimizing family has a largest member at each \(t\), by (5) and the dimension formula.
Taking these largest minimizers gives decreasing \(S_t\).
Indeed, for \(s<t\), use \(S_s+S_t\) at \(s\) and \(S_s\cap S_t\) at \(t\).
Minimality and (5) imply \((t-s)d(S_t)\le(t-s)d(S_s\cap S_t)\).
Off the finitely many crossings of distinct affine functions in the minimum, uniqueness also holds among all allowed subspaces by the rank-limit argument.

## The integral inequalities

Fix a trial \(W\) and put
\[
           j_W(t)=\inf_{Y\subseteq W}\big(J_C(Y)+t d(Y)\big).
\]
For \(t\ge0\), intersecting any such \(Y\) with \(S_t\) cannot increase its objective.
Indeed (5) with the dimension terms added bounds the change by the loss on replacing \(S_t\) by \(S_t+Y\), which is nonpositive by optimality.
Thus one can use trials below \(W\cap S_t\).
For \(a>0\) compare those trials at \(t+a\) and then let their errors at \(t\) tend to zero.
This gives
\[
                     j_W(t+a)-j_W(t)\le a\,d(W\cap S_t).
\]
The integrand is decreasing and zero for \(t>\max(0,\log\|C^{-1}\|)\), when \(j_W(t)=0\).
Summing and taking Riemann sums gives the first assertion in (3) since \(J_C(W)\ge j_W(0)\).
For the unrestricted problem the opposite bound on the same difference with \(d(S_{t+a})\) follows by testing \(S_{t+a}\) at \(t\).
Consequently
\[
               J_C(S_0)=j_C(0)=-\int_0^\infty d(S_t)\,dt.            \tag{8}
\]

Put \(S=S_0\) and \(K=S\cap\ker X\).
First,
\[
 \ell(X^*X+C)-\log\det C
          \ge \ell_S\big(P_S(X^*X+C)P_S\big)-\ell_S(P_S C P_S).
\]
Indeed write the left side as \(\ell(I+X C^{-1}X^*)\) using equality of the nonzero singular distributions before and after taking an adjoint.
The inverse of the compression of \(C\) to \(S\), extended by zero, is at most \(C^{-1}\).
To see this conjugate by \(C^{1/2}\), obtaining the projection onto \(C^{1/2}S\) on the first side.
The comparison follows by monotonicity of the trace logarithm and the same Gram identity.

Inside \(S\), pivot on \(K\).
The remaining Schur complement is bounded below by the Gram matrix of \(X\) on the orthogonal complement of \(K\) in \(S\), since the extra term is a Schur complement of the positive metric.
Thus the first trace on the right is at least
\(\ell_K(P_K C P_K)+2\mathcal P(XP_S)\), with the lower bound on the injective part obtained by decreasing a positive regularization if necessary.
Use (1) on \(S\), dropping the nonnegative image height.
The whole difference therefore dominates \(J_C(K)-J_C(S)\).
Apply the first part of (3) to \(K\) and (8) to \(S\).
Since \(S_t\subseteq S\) for \(t\ge0\), the difference is at least
\[
         \int_0^\infty\big(d(S_t)-d(K\cap S_t)\big)\,dt
                  =\int_0^\infty \operatorname{rk}(X P_{S_t})\,dt.
\]
This proves (3).

## A bound depending only on the common coordinates

Consider two groups \(G_1,G_2\) with \(D(G_i)\), each having some height satisfying (2) for every size, real positive definite metric and parameter.
The following argument needs only this consequence of the hypotheses on finite conjugacy classes.
Work over \(G_1*G_2\) in scalar coordinate spaces
\[
                  E_1\oplus E_0\oplus E_2,\qquad
                  n_j=\dim E_j,\qquad n=n_1+n_0+n_2 .
\]
Let \(X_i\) be integral rectangular matrices over \(G_i\) with this common column space, zero on \(E_{3-i}\).
Write
\[
               A_i=X_i^* X_i,\quad T=A_1+A_2,\qquad
               \nu=\operatorname{tr}\pi_{\ker T}.
\]
Thus the two rows share only \(E_0\).
We claim
\[
          \mathcal P(T)\ge
          -\big(n_0-\operatorname{tr}(P_{E_0}\pi_{\ker T})\big)\log2 .
                                                                         \tag{9}
\]
In particular the bound on the stacked rectangular operator is half of this.
The term involving the kernel uses its trace on the common coordinates, even if it is not supported there.

### Removing the two private blocks

For \(0<s\le1\) use the positive matrices \(C,H_i\) in [C515, (4)](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) with scalar base \(M_n(\mathbb C)\).
The two matrix algebras over the factors are free over this base, since each entry of a product of alternating centered matrices is a sum of alternating centered scalar products in the group factors.
The expectation \(E\) onto the base is the entrywise group trace.
The given integral entries are real in the group basis, so \(C=E((T+sI)^{-1})^{-1}\) and \(H_i\) are real as well.
Indeed \(H_j-sI=E(A_i(T+sI)^{-1})C\) for \(i\ne j\), by the identities preceding (4) there.
We use
\[
 \begin{split}
 C&=H_1+H_2-sI,\qquad H_i\ge sI,\\
 E((A_i+H_i)^{-1})&=C^{-1},\\
 \ell(T+sI)&=\ell(A_1+H_1)+\ell(A_2+H_2)-\log\det C .
 \end{split}                                                          \tag{10}
\]

Since \(H_j-sI=E(A_i(T+sI)^{-1})C\), it has zero rows on \(E_j\), hence also zero columns by selfadjointness.
The off-diagonal block \(E_1,E_2\) of \(C\) therefore vanishes.
Let \(h_i\) be the Schur complement on \(E_0\) after removing \(E_{3-i}\) from the restriction of \(H_i\) to \(E_0\oplus E_{3-i}\).
Let \(c\) be the Schur complement on \(E_0\) after removing both private blocks from \(C\).
All three are at least \(sI\) by compression of the inverses.
The private diagonal blocks of \(C\) are those of the corresponding \(H_{3-i}\), and likewise for the blocks coupling \(E_i\) to \(E_0\).
It follows by block elimination that
\[
       c=h_1+h_2-sI,\qquad
       c^{-1}=(C^{-1})_{00}.
\]
For a real positive definite \(g\) on \(E_0\), set
\[
        F_i(g)=\ell_{E_i\oplus E_0}
          \big(A_i|_{E_i\oplus E_0}+sI_{E_i}\oplus g\big),
\]
using the indicated order of the coordinates.
Eliminating \(E_{3-i}\) in each term of (10) cancels both private scalar determinants against those in \(\log\det C\), giving
\[
   \ell(T+sI)=F_1(h_1)+F_2(h_2)-\log\det c,\qquad
   E\left[\big(A_i|_{E_i\oplus E_0}+sI_{E_i}\oplus h_i\big)^{-1}\right]_{00}
                        =c^{-1}.                                     \tag{11}
\]
Empty private blocks cause no change.
If \(n_0=0\) the two given rows act on disjoint coordinates and (9) follows directly from \(D(G_i)\), so below take \(n_0>0\).

For every positive definite pair \(g_1,g_2\) with \(g_1+g_2=c+sI\), concavity and (11) give
\[
                    \ell(T+sI)\ge F_1(g_1)+F_2(g_2)-\log\det c.       \tag{12}
\]
Indeed the derivative of \(F_i\) at \(h_i\) on a direction \(L\) is \(\operatorname{Tr}(c^{-1} L)\) by the [traced derivative rule in C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum).
The second derivative on the line is nonpositive since it is the negative trace of the square of a selfadjoint matrix, after conjugating the direction by the inverse square root.
The two tangent corrections cancel in the sum.

### Using the same scalar flag twice

Take \(g=(c+sI)/2\) in both positions of (12).
Let \(S_t\) now denote the scalar family in (2) for \(g\) on \(E_0\).
For the two block metrics \(sI_{E_i}\oplus g\), the scalar minimizing spaces at \(0\le t<-\log s\) can be taken to be \(E_i\oplus S_t\), by the same projection and direct sum argument used after (5).
For \(t>-\log s\) both minimizers are zero since \(g\ge sI\).
Apply (3) to each \(F_i(g)\) and add.
For \(U_t=E_1\oplus S_t\oplus E_2\), the sum of the two rank integrands on that interval is
\[
             \sum_i\operatorname{rk}(X_i P_{U_t})
                         \ge d(U_t)-\nu.
\]
This follows just by restricting the stacked map to \(U_t\), since its kernel is contained in the full kernel.
We obtain
\[
       \ell(T+sI)\ge
             \nu\log s+2\log\det g-\log\det c
                                      +\int_0^\infty d(S_t)\,dt .
\]
Here the private terms \((n_1+n_2)\log s\) have canceled exactly.
By (8) the integral is \(-j_g(0)\ge-\log\det g\) using the full scalar trial.
Consequently
\[
         \ell(T+sI)-\nu\log s
              \ge -n_0\log2+\log\det(I+s c^{-1}).                    \tag{13}
\]
The matrix \(s c^{-1}\) tends to the \(00\) block of \(E(\pi_{\ker T})\) by (10), (11) and bounded spectral convergence.
Its eigenvalues lie in \([0,1]\).
Use \(\log(1+x)\ge x\log2\) on that interval.
The left side tends to \(\mathcal P(T)\) by integration on the positive spectrum and monotone convergence after a constant upper bound.
This proves (9).

The same estimate applies when a side is a finite group, independently of the direct proof of scalar minimization there by regular matrices.
In general (9) contains a cost for each shared coordinate.
Growing a linearization can increase the number of these coordinates, so (9) alone does not give the determinant sign for unrestricted free products.

## Integer bases and a finite group example

For a rational subspace \(W\) in a real Euclidean coordinate space let
\(b(W)=\log\operatorname{covol}(W\cap\mathbb Z^m)\) in its span, with \(b(0)=0\).
An integer basis of a rational subspace lattice extends to one of the whole lattice, and similarly for two nested such lattices, by integral diagonalization of the defining equations.
For example choose a nonzero entry of smallest possible positive absolute value under invertible integer row and column operations, move it first, clear its row and column by division with remainder and repeat on the smaller block.
A smaller nonzero remainder would contradict the choice.
The volume of an extended basis is the product of the original volume and the volume of the projections of the remaining vectors off the original span.

This gives \(b(W^\perp)=b(W)\).
Indeed projecting \(\mathbb Z^m\) onto \(W^\perp\) gives a lattice of covolume \(\exp(-b(W))\) by the extended basis calculation.
Its dual in \(W^\perp\) is \(W^\perp\cap\mathbb Z^m\), since a vector in \(W^\perp\) pairs equally with a vector and its projection.
Dual lattice covolumes are reciprocal by the inverse transpose formula for bases.
The function \(b\) is nonnegative by the integer Gram determinant of a basis, is additive on coordinate direct sums and satisfies (1) on rational subspaces for ordinary integer matrices with the unnormalized logarithm.
Indeed extend a basis of the kernel lattice to one of the domain subspace lattice.
The images of the added vectors are independent integer vectors spanning the image and their volume is at least the covolume there.
That volume also equals the volume of the added vectors projected off the kernel times the product of the positive singular values of the restriction.
Taking logarithms gives (1).

For \(C_2=\langle c\rangle\) the regular representation on the two coordinates and the diagonal one sending \(c\) to \(\operatorname{diag}(1,-1)\) give two heights.
Use one half the ordinary \(b\) on the image of the projection evaluated in either representation.
Indeed the two representations are unitarily equivalent by normalized sum and difference, have integral group matrices and give the same normalized regular trace.
All rational subspaces over this group are evaluated as rational projections, since the rational algebra splits into two rational fields by the sign characters.
Thus the lattice computation gives (1) with the required normalization.
The positive eigenspace of \(c\) has height \(\tfrac14\log 2\) in the first case and zero in the second.

## A common choice for twists by finite representations

Here the only hypothesis is \(D(G)\).
For a representation \(\pi:G\to O_m(\mathbb Z)\) by signed permutations let
\[
           \Delta_\pi(g)=g\otimes\pi(g),\qquad
           (T_\pi h)(W)=m^{-1}h(\Delta_\pi W),                       \tag{14}
\]
where \(\Delta_\pi W\) denotes the range of the image of its projection.
Then all \(T_\pi\) act on the compact convex space \(\mathcal H(G)\) of all heights in [C676](Yin_C_A0676_v1.md#statement) and have a common fixed point.
Moreover the set of their common fixed points is preserved by every group automorphism.
This gives a selection before trying to impose outer automorphisms.

Indeed on \(\ell^2(G)\otimes\mathbb C^m\) the unitary sending
\(\delta_x\otimes v\) to \(\delta_x\otimes\pi(x)v\) conjugates the amplification of left translation by \(g\) to \(\Delta_\pi(g)\).
Thus the map preserves all supports and relative inverses and sends the rational regular closure into matrices over the same closure.
It sends integral matrices to integral matrices.
The group trace with the unnormalized extra matrix trace is multiplied by \(m\), since the unitary is the identity on the identity fiber, so all ranks and logarithms are multiplied by \(m\).
This gives every required condition in (14), including (1) with its restricted kernel and image.

The maps on heights are continuous and affine.
They commute since successive twists are the tensor product of the representations and exchanging the two tensor factors is a coordinate permutation.
Any finite subfamily has a common fixed point by taking successive cluster points of averages of powers of each map.
At every step the already imposed fixed point sets are preserved by commutation, and the difference between an average of the first \(l\) iterates and its transform is the difference of the two end terms divided by \(l\), tending to zero at each coordinate by compactness.
Compactness gives one height fixed by the whole family.
Precomposing by a group automorphism permutes the representations in (14), proving the last assertion.

For any finite subgroup \(K\le G\) injecting into some finite quotient of \(G\), all these common fixed heights have the same restriction to \(K\).
Specifically they give the normalized ordinary lattice height from the regular representation of \(K\).
To see this, first note that every height on \(G\) has value \(b(W)\) on a scalar rational subspace \(W\) amplified by the group identity.
Use the integral embedding given by a basis of \(W\cap\mathbb Z^m\) and its integral left inverse obtained by extending that basis.
The two instances of (1) give equality with its logarithmic volume.
Now take in (14) the regular permutation representation of the finite quotient.
Its restriction to \(K\) is a direct sum of regular representations.
On one such block, conjugating \(\Delta_\pi(g)\) by the diagonal matrix with entries \(x\) indexed by \(x\in K\) gives just the scalar regular permutation of \(g\in K\), since \((gx)^{-1}g x=1\).
This conjugation preserves height by [C676, invariance](Yin_C_A0676_v1.md#invariance-and-restrictions).
The fixed point equation (14) and the scalar calculation prove the assertion for \(K\).

## Current assessment

[Selected decision](#decision-reviewed-scalar-minimum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:38 |
| status | open |
| reason | Check the scalar minimization and the signed permutation fixed height. In the free sum estimate keep the number of shared inputs distinct from the sizes of the two private input spaces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditions for (2), and the height, scalar flag and logarithm comparison in (1)–(3). |
| argument | [Minimization](#proof-of-scalar-minimization) | Change of metric, orthogonal complements, submodular loss, rank limits, central coefficients, twists and rationality in (4)–(7). |
| argument | [Integral inequalities](#the-integral-inequalities) | Both conclusions of (3) from (2) over all scalar metrics. |
| argument | [Common coordinates](#a-bound-depending-only-on-the-common-coordinates) | Estimate (9) from the indicated minimization property, eliminating the private inputs and (10)–(13). |
| argument | [Lattices](#integer-bases-and-a-finite-group-example) | Primitive bases, the two heights on the group of order two and their values. |
| argument | [Twists](#a-common-choice-for-twists-by-finite-representations) | Common fixed height for all signed permutations under the sign alone and the restriction to finite subgroups detected in finite quotients. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Compact convex set of heights, translations, inequalities, duality and submodularity. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Logarithm of a map on the initial and final subspaces. |
| dependency | [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Subordination, logarithm and derivative for the sum at (10). |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Upper limit on the restricted logarithms at the real scalar projection. |
| support | [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Dimension comparison at the chosen parameter. |

### Decision reviewed-scalar-minimum

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:08 |
| status | proved |
| reason | A common choice for all finite signed twists works under the determinant sign alone. The conclusion on the scalar lattice minimum uses the stated finite quotient condition in this proof. The two-factor estimate allows arbitrary private coordinates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditions for (2), and the height, scalar flag and logarithm comparison in (1)–(3). |
| argument | [Minimization](#proof-of-scalar-minimization) | Change of metric, orthogonal complements, submodular loss, rank limits, central coefficients, twists and rationality in (4)–(7). |
| argument | [Integral inequalities](#the-integral-inequalities) | Both conclusions of (3) from (2) over all scalar metrics. |
| argument | [Common coordinates](#a-bound-depending-only-on-the-common-coordinates) | Estimate (9) from the indicated minimization property, eliminating the private inputs and (10)–(13). |
| argument | [Lattices](#integer-bases-and-a-finite-group-example) | Primitive bases, the two heights on the group of order two and their values. |
| argument | [Twists](#a-common-choice-for-twists-by-finite-representations) | Common fixed height for all signed permutations under the sign alone and the restriction to finite subgroups detected in finite quotients. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Compact convex set of heights, translations, inequalities, duality and submodularity. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Logarithm of a map on the initial and final subspaces. |
| dependency | [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Subordination, logarithm and derivative for the sum at (10). |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Upper limit on the restricted logarithms at the real scalar projection. |
| support | [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Dimension comparison at the chosen parameter. |
| support | [Anzai and Ishikawa](../literature/pdf/AI77.pdf#page=5) | Markov–Kakutani corollary for commuting continuous affine maps on a compact convex set, used for attribution of the local proof. |
| support | [Bekka, de la Harpe and Valette](../literature/pdf/BHV08--draft-2007.pdf#page=419) | E.2.5 and E.2.6(ii) for regular absorption. |
| support | [Regev and Stephens-Davidowitz](../literature/pdf/RS24--arxiv-v6.pdf#page=12) | The lattice filtration and the factor of two in the slope. |
| review | [R681](../audits/reviews/Yin_R_A0681_v1.md#finding) | Independent check of (1)–(14), both minimization hypotheses, the common-coordinate estimate and source identifications. |
