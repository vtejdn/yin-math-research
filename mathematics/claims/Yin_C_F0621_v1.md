---
author: Yin
---

# Comparing a Moore–Penrose output using just the middle inverse

<a id="statement"></a>
## Singular samples in heterogeneous arrays

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict uppers of second absolute moment \(1/n\), (L-off), (D-trunc) and any coupling across sizes.
Take fixed compatible affine pencils in the selfadjoint letters, with \(D,Q\) of orders \(m,q\), and put \(p=m+q\).
Write
\[
       M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad
       R=D-CQ^\dagger B,\qquad J=\binom{0}{I},\qquad P=(0\ \ I).
\]
Here \(J\) inserts denominator **outputs** and \(P\) extracts denominator **inputs** in \(M_z\).
Write \(\mu_n\) for the eigenvalue probability of \(R(W)\) with mass \(1/(mn)\) per algebraic multiplicity.
At the free standard semicirculars \(s\) in a finite von Neumann algebra with faithful normal tracial state \(\tau\), assume \(Q(s)\) injective and write \(\mu\) for the Brown measure of the affiliated evaluation with \(\operatorname{tr}_m\otimes\tau\).
The [exact array theorem](Yin_C_F0592_v1.md#statement) treats the sizes with invertible denominator.
We give a criterion on **all** sizes for the [rational convergence question](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

At each sample write \(K=\ker Q,\ L=\ker Q^*\) with \(k=\dim K=\dim L\).
For \(z\) off the finite spectrum of \(R\), let \(c=G_z b\) denote the solution of
\[
           Pc\perp K,\qquad M_z c-b\in JL .
\]
This solution exists and is unique by the [two representations](#border) below.
In particular \(G_z\) has kernel \(JL\), range \((P^*K)^\perp\) and rank \(pn-k\).

Take the [ordinary sites](Yin_C_F0502_v1.md#ordinary) \(O=T^c\) for every block of a [strict flag](Yin_C_F0418_v6.md#generic) of \(M_z\).
The sites there are chosen independently of the coefficients.
Put
\[
  h=\sum_{\alpha\ {\rm noisy}}\lceil400 q_\alpha^2\log n\rceil,\qquad
  d_n=h+p|T|+k,\qquad
  J_d(A)=\sum_{j=1}^d\log^+s_j^\downarrow(A),
\]
with \(q_\alpha\) the block orders and zero padding in decreasing singular order.
Allow level-independent spaces \(X,Y\) in the middle channels, depending on the sample and of total dimension \(o(n)\), containing all axes on \(T\) and respectively \(P^*K,JL\).
For suitable real scalars \(a_n\) one has
\[
   \frac{\log|\det(R-z)|+J_{d_n}(\pi_{X^\perp}G_z|_{Y^\perp})}{n}
                     -a_n\longrightarrow m U_\mu(z),                 \tag{3}
\]
almost surely in every finite local \(L^v,\ v\ge1\), where \(U_\mu\) is the ordinary logarithmic potential.
No invertibility of any evaluated diagonal block of \(M_z\) is required.
When \(M_z\) itself is strictly expanding, one can take \(d_n=h+k\).
Either cutoff may be enlarged to an integer sequence independent of \(z\) with ratio to \(n\) tending to zero.
For the fixed realization, array and ordinary preparation there is one event of probability one such that on each of its paths the conclusion holds for all choices satisfying the space and cutoff conditions on that path.
Every level statement involving inverses in this comparison may omit the finite spectrum.
The [coordinate identity](#coordinates) also gives the loss of using the best coordinate borders in both augmented matrices on any one sample.

Consequently weak convergence is equivalent on these paths to vanishing local \(L^1\) oscillation of \(J_{d_n}/n\) in (3), for instance after subtracting its mean on the unit disk.
It suffices that this oscillation vanish for one admissible choice.
If the diagonal blocks in an algebraic flag of \(M_z\) are all equivalent by invertible channel changes over the coefficient field to constant tuples, the criterion holds and \(\mu_n\Rightarrow\mu\) almost surely.
In the constant case the channel changes may depend on the level and the diagonal block but must be common to its drift and noises.
We make no claim of vanishing oscillation on all singular samples for general nonconstant blocks.

<a id="argument"></a>
<a id="border"></a>
## Two inverses with the same middle block

At a finite sample let \(K=\ker Q,\ L=\ker Q^*\), with common dimension \(k=o(n)\) almost surely by the [singular and rank limits](Yin_C_F0477_v1.md#arrays).
Choose \(qn\)-by-\(k\) matrices \(U,V\) such that \(\pi_K U\) and \(V^*|_L\) are isomorphisms, with orthogonal projections throughout.
For \(E=UV^*\) the identity is
\[
                 Q^\dagger=Q^*(Q^* Q Q^*+E)^{-1}Q^*.                 \tag{1}
\]
The middle product \(Q Q^* Q\) would give the wrong orientation, already for \(Q=\mathrm i\).
Indeed \(Q^* Q Q^*\) maps \(L^\perp\) bijectively to \(K^\perp\), with its positive singular values the cubes of those of \(Q\).
For a right side in \(K^\perp\), applying \(\pi_K\) forces \(V^*u=0\) on the solution \(u\).
This proves injectivity for zero right side and fixes the \(L^\perp\) component for any right side in \(K^\perp\).
The outer \(Q^*\) ignores the \(L\) component, giving (1) by singular value decomposition.
For fixed \(k\) the axes may be chosen before the stars by independent Gaussian draws, simultaneously for all the finitely many corners of that nullity by conditioning on the arrays and candidate data.
For any finite collection of samples this simultaneous assertion is on the subcollection of the specified nullity.

The affine matrix acting on \((r,c,u)\), with \(c=(x,y)\), is
\[
             H_E(z)=\begin{pmatrix}
                 Q^*&0&E\\
                 -J&M_z&0\\
                 0&-P&Q^*
             \end{pmatrix}.
\]
For zero auxiliary and denominator sources the equations give \(y=Q^*u,\ r=Bx+Qy\) and \((Q^* Q Q^*+E)u=-Q^* Bx\).
By the [border calculation](Yin_C_F0599_v1.md#border), \(\det H_E\) is a nonzero constant times \(\det(R-z)\), with the constant independent of \(z\).
In particular all ordinary complementary minor identities apply to \(H_E\).

For a second matrix choose a partial isometry \(F\) from \(K\) onto \(L\), zero on \(K^\perp\), and put
\[
         N_z=\begin{pmatrix} D-z&C\pi_{K^\perp}\\
                          \pi_{L^\perp}B&Q+F\end{pmatrix}.
\]
It satisfies \(\det N_z=\det(Q+F)\det(R-z)\) by orthogonal direct sums in the denominator.
For almost every \(z\),
\[
    G_z:=(H_E(z)^{-1})_{cc}=N_z^{-1}-P^*F^*J^*.                       \tag{2}
\]
Indeed a source \(b\) only in the middle rows of \(H_E\) gives \(r\in L,\ Pc\in K^\perp\) and \(\pi_{(JL)^\perp}M_z c=\pi_{(JL)^\perp}b\).
Every such \(c\) lifts uniquely, since \(Q^*u=Pc\) and \(V^*u=0\) determine \(u\), and \(Jr=M_zc-b\).
For \(N_z\) the same equation on \((P^*K)^\perp\) is supplemented by the inverse of \(F\) between the missing spaces, proving (2).
The middle inverse is independent of the border even at a singular denominator.
In particular \(\det H_E\) times each minor of \(G_z\) is a signed complementary minor of the affine lift with deletions **only in the middle**.

For singular value estimates there is a smaller bordered matrix.
Take isometries \(U_K,U_L\) onto \(K,L\) and write
\[
               A_z=\begin{pmatrix}M_z&J U_L\\ U_K^* P&0\end{pmatrix}.
\]
The two middle equations just used show that \(A_z\) is invertible for almost every \(z\) and its leading inverse block is \(G_z\).
These isometries can depend on the exterior sample, so this smaller representation is for the estimates only.

<a id="coordinates"></a>
## A common coordinate choice

In (1) choose \(U,V\) to be coordinate isometries on lists \(I_0,J_0\) of \(k\) coordinates each.
Use \(A_E,H_E\) in the order of the [two affine matrices](Yin_C_F0599_v1.md#border).
Write \(U_K,U_L\) for isometries onto \(K,L\).
For \(P=A_0,H_0(z)\), at levels with \(R-z\) invertible, write \(P_E\) for the corresponding bordered matrix.
Then
\[
           |\det P_E|= d_+(P)\,
             |\det(U_K^*U)|\,|\det(V^*U_L)| .                         \tag{4}
\]
Here \(d_+(P)\) is the product over positive singular values, and \(P\) in this calculation denotes the full matrix in question.
Use the [kernel identities](Yin_C_F0614_v1.md#argument) for the two groups.
The left and right kernels of \(P\) are exactly \(K,L\) in the first and last groups.
Use singular bases of \(P\).
A determinant term using fewer than \(k\) border columns vanishes by rank, and one using more vanishes by the rank of the border.
In the term using \(k\), all the other columns must come from the positive singular values.
The remaining determinant is that of \(U_K^*U V^*U_L\).
In the coordinate bases the same expansion shows that the bordered determinant equals up to sign the full minor deleting the specified rows and columns.
Thus the **same** coordinate lists optimize both moduli at every such level.
They also work at all other levels in the polynomial identity (8) of the cited calculation when transverse.
By Cauchy–Binet the squares of the first factor after \(d_+(P)\) sum to one over row lists, and likewise for the second over column lists, each in increasing order.
Consequently the optimal loss in the logarithm is at most \(\log\binom{qn}{k}=o(n)\) when \(k=o(n)\).

<a id="tails"></a>
## Singular values after the indicated cutoffs

First work on regular compact sets of the flag.
In each noisy diagonal block on \(O\) lift its first \(\lceil400 q_\alpha^2\log n\rceil\) increasing singular values below one to one, choosing singular bases also at zero.
This gives an invertible block whose inverse has uniformly integrable positive singular logarithms with weight \(1/n\), off a base set of area tending to zero, by [the ordinary tail (2)–(3)](Yin_C_F0502_v1.md#statement) with zero correction.
Blocks without noise are scalar and bounded away from zero there.
The strictly upper blocks have uniformly integrable positive singular logarithms by [the sample estimate](Yin_C_F0393_v1.md#paths) at exponent \(1/2\) on the zero-diagonal inputs and the bounded diagonals on \(O\).
The inverse of the changed triangular matrix is a finite sum of fixed-length products of these factors.
Uniform integrability persists by
\[
  s^\downarrow_{i+j-1}(AB)\le s_i^\downarrow(A)s_j^\downarrow(B),
  \qquad
  s^\downarrow_{i+j-1}(A+B)\le s_i^\downarrow(A)+s_j^\downarrow(B).
\]
For the product restrict the input to the low subspace of \(B\) whose image lies in the low subspace of \(A\), at codimension at most \(i+j-2\).
For the sum intersect the low subspaces.
Taking \(i=j\) therefore bounds paired log tails by sums of the two log tails with fixed constants.
The channel changes and their inverses are uniformly bounded on the compact set.

Undoing the rank-\(\le h\) change costs at most \(h\) indices in the increasing singular list.
Going from \((M_z)_{O,O}\) to \(M_z\) costs at most \(p|T|\), since retaining the input subspace costs that codimension and dropping output rows can only decrease lengths.
Going from \(M_z\) to \(A_z\) by the same reasoning costs at most \(k\) further indices.
It follows that the positive singular logarithms of \(A_z^{-1}\) after \(d_n\) are uniformly integrable with the same qualifications, hence so are those of the compression in (3).

For the smaller cutoff assume that \(M_z\) itself is strictly expanding and first add \(\epsilon_n I\) on the \(T\) coordinates of \(M_z\) in \(A_z\).
As in [the principal approximation](Yin_C_F0509_v1.md#ordinary), choose deterministic positive \(\epsilon_n\) so the inverse of the changed \(A_z\) is within one of \(A_z^{-1}\) off vanishing area, eventually almost surely, and the changed principal block on \(T\) is invertible over the field.
Indeed the latter determinant is monic in the change and the changed full determinant is nonzero at change zero over the field.
Use measurable bases of the kernels, almost-everywhere continuity of the inverse at zero and bounded convergence at each size, taking the probability of area above \(1/n\) on the disk of radius \(n\) below \(n^{-3}\).
Eliminate the changed \(T\) block.
The \(O,O\) part of the resulting matrix is exactly the ordinary Schur complement of the changed \(M_z\), with a correction depending only on the allowed data and with both required ranges.
The additional \(k\) rows and columns may depend on all entries.
Apply the ordinary tail to the \(O,O\) part alone and then the \(k\)-index comparison to the full Schur complement.
Its inverse is the restriction of the changed full inverse to \(O\) and the additional coordinates.
Restricting further to \(O\) and adding an error of norm at most one preserves the tail bound for \(G_z|_{O,O}\), since \(\log^+(1+t)\le\log 2+\log^+t\).
This gives the cutoff \(h+k\) for the compression in (3).

<a id="comparison"></a>
## The loss in the ordinary determinant

Apply the [prescribed minor estimate](Yin_C_F0508_v1.md#statement) to \(N_z\) with reference matrix \((M_z)_{O,O}\) padded by zeros.
The required complementary block of the difference vanishes because the changes off \(T\) occur only on columns \(P^*K\) or rows \(JL\).
The positive log tails of the reference matrix are controlled as for the strictly upper blocks, and its weak singular limit is the free law of \(M_z(s)\) almost everywhere by [weak convergence](Yin_C_F0397_v1.md#weak), Fubini and the rank of the padding change.
Thus at fixed clip \(t>0\) the reference term divided by \(n\) tends to \(p\) times the free integral of \(\frac12\log(x^2+t^2)\).
On the compression the first \(d_n=o(n)\) terms of the inverse regularization differ from the indicated positive logs by at most \(d_n(1+|\log t|)\) in total.
The remaining normalized sum vanishes as \(t\downarrow0\) after the upper size limit by the tail just proved, as in [removing the regularization](Yin_C_F0509_v1.md#ordinary-limit).
After the clip decreases to zero the free limit is \(m U_\mu+q\,l(Q(s))\) by [the affiliated Schur identity](Yin_C_F0418_v6.md#generic), with normalized free log determinant \(l\).
The prescribed minor logarithm divided by \(n\) differs from a scalar by a vanishing local norm error since the spaces are constant in \(z\) and \(N_z\) is affine in \(z\).
Absorb also the free denominator term and \(\log|\det(Q+F)|/n\) into the scalar.
Exhaustion gives (3) in area measure and the [centered exponential bounds](Yin_C_F0508_v1.md#algebraic) give the asserted powers by the [fixed exponent criterion](Yin_C_F0506_v1.md#limit).

Consequently weak convergence is equivalent on these paths to vanishing local \(L^1\) oscillation of \(J_{d_n}/n\) in (3), for instance after subtracting its mean on the unit disk.
Indeed \(\log|\det(R-z)|/n=mU_{\mu_n}\), and the [centered kernel and Laplacian argument](Yin_C_F0510_v1.md#centering) gives both implications.
This isolates the needed estimates on the middle inverse without charging logarithms of \(Q^\dagger\) in the two outer channels.
The count \(d_n\) can be much larger than \(\log n\).
Even a subexponential bound on the norm of the compressed inverse need not control this sum.

These arguments use a fixed countable exhaustion and countably many clipping thresholds.
The area and sample estimates are applied before any choices of \(X,Y\), and further compression only decreases the singular values.
The additional normalized log sum between the indicated cutoff and any larger \(o(n)\) cutoff tends to zero off the same area exceptions by uniform integrability of the tail there.
This proves the simultaneous assertion.

<a id="constant"></a>
## Constant diagonal tuples in the flag

Use the fixed algebraic changes in the hypothesis, including the flag bases.
In these coordinates the equation for \(c\) is upper triangular with diagonal blocks \(L_\alpha(W)\) independent of \(z\), with nonshrunk coefficient tuples, and upper blocks consisting of fixed finite sums of input matrices and identities times channel matrices over the same field.
The right side comes from \(b+Jr\) where \(r\in L\).
All channel matrices and changes in this paragraph have bounded norm on each regular compact set avoiding their poles and determinant zeros.

Work on a sample path with \(d_n=o(n)\).
Choose \(B_n\to\infty\) sufficiently slowly that \(d_n\log B_n=o(n)\), with \(B_n\ge2\).
Use the inverse of each \(L_\alpha(W)\) on singular values at least \(1/B_n\), zero elsewhere.
Its norm is at most \(B_n\).
The discarded domain has dimension \(o(n)\) by the [weak singular limit](Yin_C_F0397_v1.md#weak) and the absence of a free kernel from the [nonshrinking criterion](Yin_C_F0385_v17.md#statement).
Each input \(W_j\) can be replaced in the upper blocks by its part of norm at most \(B_n\) in the spectral decomposition, with the remaining range also of dimension \(o(n)\) by the same weak convergence.

Take the span \(E\) of the physical components of \(L\) and of the discarded domain subspaces of all diagonal blocks, together with the high ranges of all inputs just described.
The resulting site space has dimension \(o(n)\).
Starting with \(E\), adjoin its images under the site matrices of every channel entry of each clipped inverse and each clipped input.
Repeat \(2p+2\) times, keeping the previous spaces.
The final site space \(E'\) still has dimension \(o(n)\) and is independent of the level.
For unit \(b\), each block of \(c\) in the changed coordinates is a sum of a vector of norm at most \(C B_n^{C'}\) on the compact set and a vector with all site components in \(E'\).
Indeed at each step include the discarded part of the unknown in \(E\), and absorb the right side from \(Jr\) and every high input action into copies of \(E\) before applying the clipped inverse.
Each previously solved block needs at most one more clipped input action and one more clipped inverse.
There are at most \(p\) steps, with fixed channel maps preserving every product of copies of a site subspace.
The bounds follow by induction, including after the final basis change.

Enlarge \(X\) by all channel copies of \(E'\).
The compressed norm is now bounded by \(C B_n^{C'}\), so its first \(d_n\) positive logs divided by \(n\) tend uniformly to zero on every such compact set.
This gives convergence in area measure on disks.
The centered exponential bounds and fixed exponent criterion used above give vanishing oscillation in every finite local power, yielding the claimed weak convergence.

## Current assessment

[Selected decision](#decision-middle-reviewed)

## Assessment history

### Decision middle-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:40 |
| status | open |
| reason | The comparison through the middle inverse, both cutoffs and the additional projection for constant diagonal blocks await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | All-size comparisons, larger and smaller cutoffs, coordinate choice, equivalence and the constant case. |
| argument | [Inverse identities](#argument) | Whole proof starting with the two equivalent systems on the middle channels. |
| support | [Coordinate choice](#coordinates) | Determinant factor and uniform loss over the level on a fixed sample. |
| support | [Inverse tails](#tails) | Removal of at most the stated number of singular directions. |
| support | [Comparison](#comparison) | Centered local powers and weak equivalence, simultaneous subspace choices. |
| support | [Constant flag](#constant) | Additional fixed projections and vanishing oscillation. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array model, independent coordinates and qualitative conditions. |
| support | [exact array theorem](Yin_C_F0592_v1.md#statement) | Comparison with exact evaluation. |
| support | [rational convergence question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Question on singular finite evaluations. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | Ordinary sites chosen for all fixed block tests. |
| dependency | [the affiliated Schur identity](Yin_C_F0418_v6.md#generic) | Existence of the strict flag, free generic log and Schur identity with normalized weights. |
| dependency | [singular and rank limits](Yin_C_F0477_v1.md#arrays) | Sublinear dimension of both finite kernels. |
| dependency | [two affine matrices](Yin_C_F0599_v1.md#border) | Schur complement at a transverse border. |
| dependency | [kernel identities](Yin_C_F0614_v1.md#argument) | Positive product formula and embedded kernels for the augmented systems. |
| dependency | [the ordinary tail (2)–(3)](Yin_C_F0502_v1.md#statement) | Logarithmic cutoff, with and without a correction on the ordinary coordinates. |
| dependency | [the sample estimate](Yin_C_F0393_v1.md#paths) | Input tails for zeroed diagonals. |
| dependency | [the principal approximation](Yin_C_F0509_v1.md#ordinary) | Small changes on omitted sites preserving the needed inverse approximation. |
| dependency | [prescribed minor estimate](Yin_C_F0508_v1.md#statement) | Prescribed minors for the changing middle inverse, including uniformity of the algebraic bounds. |
| dependency | [weak singular limit](Yin_C_F0397_v1.md#weak) | Law of the full affine pencil, padded restriction and clipping of constant blocks. |
| dependency | [removing the regularization](Yin_C_F0509_v1.md#ordinary-limit) | Removal of the fixed-height regularization after tail control. |
| dependency | [centered exponential bounds](Yin_C_F0508_v1.md#algebraic) | Bounds for the two functions before and after removing the inverse sum. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Upgrade from area measure to local finite powers. |
| dependency | [centered kernel and Laplacian argument](Yin_C_F0510_v1.md#centering) | Equivalence of centered potentials and weak convergence. |
| dependency | [nonshrinking criterion](Yin_C_F0385_v17.md#statement) | Absence of free zero mass on constant strict diagonal blocks. |

### Decision middle-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:48 |
| status | proved |
| reason | The independent review verifies the compressed inverse comparison at both cutoffs, the coordinate identity and the constant flag argument. The common event is explicitly pathwise, exactly as checked by the reviewer. On each path it covers choices satisfying the dimension and cutoff conditions on that path. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | All-size comparisons, larger and smaller cutoffs, coordinate choice, equivalence and the constant case. |
| argument | [Inverse identities](#argument) | Whole proof starting with the two equivalent systems on the middle channels. |
| support | [Coordinate choice](#coordinates) | Determinant factor and uniform loss over the level on a fixed sample. |
| support | [Inverse tails](#tails) | Removal of at most the stated number of singular directions. |
| support | [Comparison](#comparison) | Centered local powers and weak equivalence, simultaneous subspace choices. |
| support | [Constant flag](#constant) | Additional fixed projections and vanishing oscillation. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array model, independent coordinates and qualitative conditions. |
| support | [exact array theorem](Yin_C_F0592_v1.md#statement) | Comparison with exact evaluation. |
| support | [rational convergence question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Question on singular finite evaluations. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | Ordinary sites chosen for all fixed block tests. |
| dependency | [the affiliated Schur identity](Yin_C_F0418_v6.md#generic) | Existence of the strict flag, free generic log and Schur identity with normalized weights. |
| dependency | [singular and rank limits](Yin_C_F0477_v1.md#arrays) | Sublinear dimension of both finite kernels. |
| dependency | [two affine matrices](Yin_C_F0599_v1.md#border) | Schur complement at a transverse border. |
| dependency | [kernel identities](Yin_C_F0614_v1.md#argument) | Positive product formula and embedded kernels for the augmented systems. |
| dependency | [the ordinary tail (2)–(3)](Yin_C_F0502_v1.md#statement) | Logarithmic cutoff, with and without a correction on the ordinary coordinates. |
| dependency | [the sample estimate](Yin_C_F0393_v1.md#paths) | Input tails for zeroed diagonals. |
| dependency | [the principal approximation](Yin_C_F0509_v1.md#ordinary) | Small changes on omitted sites preserving the needed inverse approximation. |
| dependency | [prescribed minor estimate](Yin_C_F0508_v1.md#statement) | Prescribed minors for the changing middle inverse, including uniformity of the algebraic bounds. |
| dependency | [weak singular limit](Yin_C_F0397_v1.md#weak) | Law of the full affine pencil, padded restriction and clipping of constant blocks. |
| dependency | [removing the regularization](Yin_C_F0509_v1.md#ordinary-limit) | Removal of the fixed-height regularization after tail control. |
| dependency | [centered exponential bounds](Yin_C_F0508_v1.md#algebraic) | Bounds for the two functions before and after removing the inverse sum. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Upgrade from area measure to local finite powers. |
| dependency | [centered kernel and Laplacian argument](Yin_C_F0510_v1.md#centering) | Equivalence of centered potentials and weak convergence. |
| dependency | [nonshrinking criterion](Yin_C_F0385_v17.md#statement) | Absence of free zero mass on constant strict diagonal blocks. |
| review | [Independent review](../audits/reviews/Yin_R_F0625_v1.md#finding) | Independent review of the middle inverse criterion, its two cutoffs, the pathwise quantifier and constant flag case. |
