---
author: Yin
---

# Determinant comparison with several strict factors and a singular constant pencil

For [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider a refinement of [the comparison with the full middle inverse](Yin_C_F0621_v1.md#statement).
It uses **one diagonal block of the inverse at a time**.
Earlier blocks in a fixed order have independent Gaussian additions of rank \(o(n)\).
The argument permits repeated equivalent factors and arbitrary couplings through the Moore–Penrose projections.
The determinant comparison below is separate from the [single-block row and mark estimates](Yin_C_F0623_v1.md#statement).
The [repeated-factor example](#repetition) rules out applying the uncentered estimate to each factor even with additional projections.

<a id="statement"></a>
<a id="comparison"></a>
## Successive changes of single factors

Use the [independent Hermitian arrays](Yin_C_F0592_v1.md#statement) with (L-off), (D-trunc), centered strict uppers of second absolute moment \(1/n\) and any coupling of sizes.
Take fixed compatible affine pencils in the selfadjoint letters, with \(D,Q\) of orders \(m,q\), and put \(p=m+q\).
At free standard semicirculars \(s\) in a finite von Neumann algebra with faithful normal tracial state \(\tau\), suppose \(Q(s)\) is injective.
Write \(\mu\) for the Brown probability of \(D(s)-C(s)Q(s)^{-1}B(s)\) with the affiliated inverse and normalized channel trace, \(U_\mu\) for its ordinary logarithmic potential and \(l\) for the free log determinant with the appropriate normalized channel trace.
At the finite sample use
\[
 R=D-CQ^\dagger B,\qquad
 M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad
 N_z=\begin{pmatrix}D-z&C\pi_{K^\perp}\\
                \pi_{L^\perp}B&Q+F_0\end{pmatrix}.
\]
Here \(K=\ker Q,\ L=\ker Q^*\), and \(F_0\) is any level-independent partial isometry from \(K\) onto \(L\) with initial space \(K\).
Their common dimension \(k\) is \(o(n)\) almost surely by [rank convergence](Yin_C_F0477_v1.md#arrays).
As in [the middle system](Yin_C_F0621_v1.md#border), the inverse of \(Q+F_0\) is \(Q^\dagger+F_0^*\), so
\[
                    \det N_z=\det(Q+F_0)\det(R-z).
\]
In particular \(N_z\) is invertible over the function field even if \(M_z\) is singular there.

Take the [two-sided flag and free identities](Yin_C_F0592_v1.md#assembly) for \(U M_z V\), over a fixed finite extension of \(\mathbb C(z)\).
Channel matrices are amplified by the site identity.
Let \(b\) be the number of diagonal blocks, \(M_i\) their pencils of orders \(p_i\), and let \(\mathcal I\) index those inequivalent to tuples of complex constants under the two basis changes.
Make the other diagonal tuples constant by block diagonal basis changes included in \(U,V\).
All blocks in \(\mathcal I\) have active noise.
Fix any order on \(\mathcal I\), independent of the order of the flag.
Put
\[
       \beta=-\log|\det U|-\log|\det V|
\]
using one-site determinants.

Take the [ordinary sites](Yin_C_F0502_v1.md#ordinary) \(O=T^c\) and let \(E\subset\mathbb C^n\) contain \(\mathbb C^T\) and every individual physical channel image of both \(K,L\).
One may take their sum.
For each \(i\in\mathcal I\) prescribe spaces \(X_i,Y_i\) of the same dimension \(u_i\) in its input and output, both containing \(E^{p_i}\).
Allow sample dependence, with
\[
                   u=p\dim E+\sum_{i\in\mathcal I} u_i=o(n)
\]
almost surely.
The spaces are common to all levels and sheets and are chosen **before** the Gaussian additions below.
Use measurable choices throughout.
For each \(i\in\mathcal I\) choose a width \(r_i=o(n)\) large enough that
\[
            \min_{i\in\mathcal I} r_i\ge
             10(b+1)(u+h+1),\qquad
            h=\sum_{i\in\mathcal I}\lceil400 p_i^2\log n\rceil          \tag{1}
\]
eventually almost surely, when \(\mathcal I\ne\varnothing\).
Widths may depend on the same initial data.
Deterministic widths are possible by taking deterministic stages for the almost sure convergence \(u/n\to0\).

Start with \(A^{(0)}=U N_z V\).
At step \(i\) denote the current matrix by \(A^{(<i)}\).
Use orthonormal coordinates on \(X_i^\perp,Y_i^\perp\) and write \(\iota_i,\kappa_i\) for their isometric embeddings into the full input and output, supported on block \(i\).
Form
\[
  Z_i=\iota_i^*(A^{(<i)})^{-1}\kappa_i,\qquad
  A^{(\le i)}=A^{(<i)}+\kappa_i S_i T_i^*\iota_i^* .
\]
Conditionally on the initial data the \(S_i,T_i\) are independent with \(r_i\) columns, independent centered circular complex Gaussian entries of absolute second moment \(1/n\), and no level dependence.
The partial determinants are nonzero over the field almost surely, by setting all additions to zero in the polynomial test.
Write \(A^{\rm end}\) for the last matrix, with the original matrix used for an empty list.

With \(J_r(Z)=\sum_{j=1}^r\log^+s_j^\downarrow(Z)\) in decreasing singular order, padding by zeros with \(\log^+0=0\), there exist real scalars \(a_n\) common to all levels and sheets such that
\[
  \frac1n\left(\log|\det(R-z)|+\sum_{i\in\mathcal I} J_{r_i}(Z_i)\right)
                    -a_n \longrightarrow m U_\mu(z).                 \tag{2}
\]
Convergence is almost sure on the extension by the Gaussians in all finite \(L^v_{\rm loc}\), \(v\ge1\), taking maximum absolute error over sheets.
Only the joint Gaussian law within each size conditional on the original data there is needed.
Thus weak convergence of the eigenvalue probabilities of \(R\) to \(\mu\) is equivalent on these paths to vanishing local \(L^1\) oscillation of \(\sum_i J_{r_i}(Z_i)/n\) after subtraction of its unit disk mean on one sheet selection.
This follows from the [centered kernel and Laplacian argument](Yin_C_F0510_v1.md#centering) with eigenvalue weights \(1/(mn)\).
When the oscillation criterion holds almost surely, convergence of eigenvalue probabilities descends to the original samples.
There is no assertion that the individual summands must have vanishing oscillation.

For a repeated active factor, the [construction below](#repetition) has the claimed spectral limit while, for each fixed flag and test order, even the first test has a divergent uncentered tail above every logarithmic lower cutoff along a subsequence on a disk.
This holds with all the allowed further level-independent sublinear projections.

<a id="argument"></a>
<a id="balance"></a>
## Which minors can occur

Choose fixed orthonormal coordinates at the given size adapted to the prescribed spaces, preserving the splitting by \(E\) and \(E^\perp\) on constant blocks.
Call the \(X_i^\perp,Y_i^\perp\) axes free.
An admissible minor keeps **all** other axes, including every row and column of every constant block, and omits the same number of free rows and free columns within each \(i\).
The empty determinant has value one.
At a regular level let \(D_i^0=\kappa_i^* A^{(0)}\iota_i\), and set
\[
            B_0=A^{(0)}-\sum_{i\in\mathcal I}\kappa_i D_i^0\iota_i^* .
\]
The difference \(N_z-M_z\) vanishes from \((E^\perp)^p\) to \((E^\perp)^p\).
Indeed its terms use either the input kernel or the output cokernel.
The same is true after the channel changes, so \(D_i^0\) is exactly the corresponding compression of \(M_i(W)\).
Outside the prescribed axes and the constant-block copies of \(E\), the entries of \(B_0\) are strictly upper in the flag or on a constant diagonal block.

Consider a nonzero permutation term of an admissible minor of \(B_0\).
At most \(2u\) entries meet these exceptional axes.
The sum of column block index minus row block index over the whole term is zero by balance.
Every downward step meets an exceptional axis and its absolute size is at most \(b-1\).
There are therefore at most \(2u(b-1)\) strictly upward steps.
With \(d=2bu\), at most \(d\) entries in the term can be other than level-independent constant-block diagonal entries.
In particular any nonzero admissible minor keeps at most \(d\) free rows and at most \(d\) free columns.
This conclusion survives arbitrary separate unitary changes of the free input and output bases within each block.

Let \(B_*\) be the Euclidean norm of the vector of all admissible minors of \(B_0\).
It is invariant under those changes, by unitarity on the exterior powers for each retained size in each block.
It is nonzero over regular levels outside a finite sample-dependent exceptional set.
Indeed expansion of \(\det A^{(0)}\) in the added \(D_i^0\) leaves only admissible minors of \(B_0\), and \(\det A^{(0)}\) is nonzero over the field.
In the original adapted bases the vector defining \(B_*\) has expression degree \(O(d)\) in a fixed list of field generators by the permutation bound.
By [the algebraic norm estimate](Yin_C_F0506_v1.md#statement), for some real \(b_n\),
\[
                 n^{-1}\log B_*=b_n+o(1)                             \tag{3}
\]
in the norms of (2).
The determinants in this vector can have order comparable to \(n\) when the constant pencil is large or singular.
It is the degree estimate that permits retaining them.

<a id="ordinary"></a>
## The diagonal products

Change free bases separately at each level to diagonalize each \(D_i^0\) by singular value decomposition.
Use a common index for paired free row and column axes, writing \(\sigma_j\) for the resulting nonnegative diagonal entries.
In each block \(i\), set aside the first
\[
                l_i=u_i+\lceil400p_i^2\log n\rceil
\]
in increasing singular order, and call the remaining indices \(H\) across all blocks.
Write \(\Sigma=\prod_{j\in H}\sigma_j\).
Eventually each block has enough free axes.
Almost surely off vanishing area on regular compact sets, on all sheets, these products are positive and
\[
       \frac1n\log\Sigma\longrightarrow
                       \sum_{i\in\mathcal I}p_i l(M_i(s))             \tag{4}
\]
in area measure.
Also the sum of any \(o(n)\) of the \(\log^+\sigma_j\) is \(o(n)\), and the same holds for \(\log^-\sigma_j\) on \(H\), uniformly outside the indicated exceptions.

For the negative tails take the [ordinary tail bounds (2)–(3)](Yin_C_F0502_v1.md#statement) with zero correction.
Restricting the input to a subspace can only increase the increasing singular values at a given index when all output coordinates are kept.
Removing at most \(u_i\) output dimensions then loses at most \(u_i\) indices, by intersecting the comparison subspaces with the kernel of the removed output.
This proves the assertion on \(H\).
For positive tails the [sample estimate](Yin_C_F0393_v1.md#paths) at exponent \(1/2\) applies to the zero-diagonal inputs.
On the ordinary sites the diagonals are bounded, and coefficients are bounded on regular compact sets.
For a finite sum of fixed channel multiples, discarding the top \(j\) singular directions of each input changes the matrix by rank \(O(j)\) and bounds the rest in norm by a fixed multiple of one plus the largest next input singular value.
This gives uniform integrability of the positive logarithms, also after compression.
The [weak singular limit](Yin_C_F0397_v1.md#weak) and Fubini give that limit almost everywhere on every sheet, unchanged by the \(o(n)\) deleted directions.
Apply it to logs clipped at both ends and remove the clips using these tails and finiteness of the free logarithms from [the free flag identity](Yin_C_F0418_v6.md#generic).
For this last passage in area measure one can first take the size limit at fixed clips and then increase the clips, since the finite free clipped integrals converge pointwise to the free log.

<a id="interpolation"></a>
## Completing a small minor without losing its size

Let \(L_*\) be the maximum modulus of the admissible minors of \(A^{(0)}\) omitting at most \(r_i\) rows and columns per block, taken in the singular bases just chosen.
On the sets with the tail bounds above,
\[
                       \log L_*=\log B_*+\log\Sigma+o(n).              \tag{5}
\]
All subset counts of order \(o(n)\) among \(O(n)\) axes have logarithm \(o(n)\), by \(\binom Nj\le(eN/j)^j\).

For the upper bound expand in the diagonal entries.
Every surviving term uses an admissible minor of \(B_0\) with at most \(d\) free rows.
The used diagonal indices therefore omit at most \(d+\sum_i r_i\) free indices.
There are only \(\exp(o(n))\) terms, and each diagonal product is at most \(\Sigma\exp(o(n))\) by the two tail estimates.

For the lower bound select an admissible minor of \(B_0\) of modulus at least \(B_*\exp(-o(n))\), possible by the support and count bounds.
Expand this time in the **negative** of the diagonal, starting from \(A^{(0)}\).
Every product uses at most \(d\) entries and has modulus at most \(\exp(o(n))\).
Some admissible minor \(A^{(0)}_{I,J}\) keeping at most \(d\) free rows therefore satisfies
\[
                   |\det A^{(0)}_{I,J}|\ge B_*\exp(-o(n)).
\]
Let \(H'\) consist of those indices in \(H\) with neither axis used by this minor.
We have \(|H\setminus H'|\le 2d\).
In the minor retaining \(I\cup H', J\cup H'\), multiply the diagonal entries indexed by \(H'\) by a scalar \(x\) and call the determinant \(P(x)\).
The leading coefficient at degree \(a=|H'|\) has modulus
\[
           \bigg(\prod_{j\in H'}\sigma_j\bigg)|\det A^{(0)}_{I,J}|
                         \ge \Sigma B_*\exp(-o(n)).
\]
On expansion in **all** the diagonal entries at most \(d\) of the \(H'\) indices can remain in the \(B_0\) minor.
Thus \(P(x)=x^{a-d}Q_1(x)\) with \(\deg Q_1\le d\), taking \(a\ge d\) eventually when \(\mathcal I\ne\varnothing\).
The case of an empty list in (5) is immediate.
The leading coefficient just found equals the coefficient of \((x-1)^d\) in \(x^{-(a-d)}P(x)\) at one.
Through order \(d\) the Taylor coefficients of the negative power have modulus at most \(\binom{a+d}{d}=\exp(o(n))\).
At order \(j\le d\) the Taylor coefficient of \(P\) is the sum over \(j\)-subsets of \(H'\) of the corresponding diagonal products times the minors with those pairs deleted, up to signs.
The total number of omitted free rows is at most
\[
                         \sum_i l_i+2d+d,
\]
so (1) puts every such minor in the family defining \(L_*\).
The count and diagonal products cost \(\exp(o(n))\).
This bounds the leading coefficient by \(L_*\exp(o(n))\) and proves (5), even when larger terms of the original determinant cancel.

<a id="gaussian"></a>
## Gaussian tests of the selected minors

The following estimate is conditional on a fixed matrix and a fixed regular level.
Let \(N\) be that matrix, with prescribed axes and additions as above, and \(L_*>0\) the maximum over its admissible minors with at most \(r_i\) pairs omitted per block, in any chosen adapted bases.
Write \(d_0=\sum_i r_i=o(n)\).
With \(N'\) the matrix after all additions,
\[
               \log|\det N'|=\log L_*+o(n)                            \tag{6}
\]
except with conditional probability at most \(O(n^{-12})\).
The errors can be bounded using only the widths, \(n\) and the fixed channel orders.
The basis choices here can precede the Gaussian draws separately at each level, by unitary invariance.

For the upper bound expand in minors of the additions.
Only the indicated admissible minors remain since the additions are block diagonal with ranks at most \(r_i\).
Their coefficients are products of minors of \(S_i T_i^*\) of total order at most \(d_0\).
The operator norms of \(S_i,T_i\) are bounded by a fixed constant with exponentially small failure.
For example use \(1/4\)-nets on both unit spheres, of size at most \(9^{2pn}\) on each for large \(n\), and the complex Gaussian tail of each scalar pairing at a sufficiently large constant.
The triangle inequality then costs only \(\exp(o(n))\) by the same subset counts.

For the lower bound fix a maximizing minor, with omitted free row and column lists \(I_i,J_i\) of lengths \(a_i\le r_i\).
Use fresh independent phases uniform on the unit circle to multiply every column of each \(S_i\), and also each row in \(I_i\) of \(S_i\) and in \(J_i\) of \(\overline{T_i}\).
The joint law is unchanged.
The determinant is affine in each phase separately since its dependence on that phase is through a rank-one change.
Extract degree one for the first \(a_i\) column phases and zero for the others, and degree one for all these row phases.
The coefficient has modulus
\[
                  L_* \prod_i
         |\det (S_i)_{I_i,[a_i]}|\ |\det (T_i)_{J_i,[a_i]}| .
\]
Indeed the column choices fix the order and rank-one terms in each block, then the row choices force exactly the omitted sets.
Expanding the selected product by Cauchy–Binet gives the formula.

For \(0<\alpha<1\) and \(|w|=1\) uniform,
\[
           \mathbb E |c+w d'|^{-\alpha}
                \le C_\alpha\max(|c|,|d'|)^{-\alpha}.
\]
After scaling and rotation the left side involves \(|1-tw|\) with \(0\le t\le1\).
For \(t<1/2\) it is bounded below inside the absolute value by \(1/2\), and otherwise by \(2^{-1/2}|1-w|\).
Integrating successively bounds the negative moment by \(C_\alpha^{3d_0}\) times the negative moment of the coefficient.
For a square Gaussian submatrix of order \(a\) here the latter factor from one determinant is at most
\[
                   C_\alpha^a (n^a/a!)^{\alpha/2}.
\]
To see this orthogonalize columns in order.
The squared residual times \(n\) at remaining dimension \(j\) is a sum of \(j\) independent mean-one exponentials, conditionally on the previous columns.
For \(j\ge2\) its reciprocal has mean \(1/(j-1)\) by integration of the density \(x^{j-1}e^{-x}/(j-1)!\), obtained by convolution.
Concavity gives the bound at power \(\alpha/2\), and the \(j=1\) integral is finite.
This proves
\[
       \mathbb E |\det N'|^{-\alpha}
              \le L_*^{-\alpha}
                    \exp\left(C\sum_i r_i\log(e n/r_i)\right)
\]
for large \(n\), with zero terms omitted.
Markov's inequality adds \(O(\log n)\) to the logarithmic error for the specified failure probability.
This proves (6) even for arbitrarily slow sublinear widths.

At one step, condition also on the previous additions.
The determinant ratio is exactly
\[
             \frac{\det A^{(\le i)}}{\det A^{(<i)}}
                            =\det(I+T_i^* Z_i S_i).
\]
Its log modulus is \(J_{r_i}(Z_i)+o(n)\) with the same type of conditional failure bound.
Indeed the upper bound follows by expanding in exterior powers, using the norm bounds on \(S_i,T_i\) and summing the binomial coefficients in order \(r_i\).
For the lower bound work in singular bases of \(Z_i\) and let \(a\le r_i\) attain the largest product of the first \(a\) singular values, including the empty product.
Extract the first \(a\) rank-one terms and the first \(a\) rows on both sides by the same phases.
By expanding \(\det(I+T_i^*Z_iS_i)\) in principal minors and then using Cauchy–Binet the coefficient has modulus \(e^{J_{r_i}(Z_i)}\) times the two Gaussian determinants.
The preceding negative moment proof applies.

<a id="assembly"></a>
## Passing back to the original determinant

Apply (6) to \(A^{(0)}\) in the singular bases in (5), and apply the one-step estimate in the prescribed order.
At each size use Fubini over a bounded disk and all sheets, then Markov with area threshold \(n^{-2}\).
The conditional bounds are uniform, so outside area tending to zero both comparisons hold eventually almost surely by summability.
For variable widths one can restrict each probability bound to widths at most \(n\) since the restrictions eventually hold almost surely.
The errors divided by \(n\) then tend to zero on the paths in use.
Finite exceptional sets per sample do not matter.
On the regular compact sets, in area measure, (3)–(6) give
\[
 \begin{split}
 \frac1n\log|\det A^{\rm end}|
     &= \frac1n\log|\det A^{(0)}|+\frac1n\sum_i J_{r_i}(Z_i)+o(1)\\
     &= b_n+\sum_{i\in\mathcal I}p_i l(M_i(s))+o(1).
 \end{split}
\]
The two identities needed to subtract these expressions are
\[
 \begin{split}
  \frac1n\log|\det A^{(0)}|
      &=-\beta+\frac1n\log|\det(Q+F_0)|+\frac1n\log|\det(R-z)|,\\
  mU_\mu+q l(Q(s))
      &=\beta+\sum_{i=1}^{b}p_i l(M_i(s)).
 \end{split}
\]
The omitted constant blocks have finite constant free logarithms.
Thus (2) holds in area measure with
\[
          a_n=b_n+q l(Q(s))
                    -\sum_{i\notin\mathcal I}p_i l(M_i(s))
                    -\frac1n\log|\det(Q+F_0)|.
\]
Use a countable regular compact exhaustion to cover bounded disks up to arbitrarily small area.
The matrices \(A^{(<i)}\) have entries of bounded expression degree over a fixed finite extension, and the two maps compressing each inverse are constant in the level in these coordinates.
Therefore the [centered exponential bounds](Yin_C_F0506_v1.md#statement) apply to each \(J_{r_i}(Z_i)/n\) and to the original characteristic log divided by \(n\).
By the [fixed exponent criterion](Yin_C_F0506_v1.md#limit) this gives the claimed finite local powers.

For a single block the comparison uses just the original compressed middle inverse in the changed coordinates.
At the opposite extreme, if all blocks are equivalent to constant tuples, (2) has no inverse remainder, even for nonsplit upper triangular extensions among them.
In general the earlier additions in \(Z_i\) matter.
For example the matrix with inverse
\(\left(\begin{smallmatrix}1&t\\ t&1\end{smallmatrix}\right)\), \(t>1\), has diagonal inverse entries one, but adding one to its first diagonal entry changes the second diagonal inverse entry to \(1-t^2/2\).
This elementary example concerns the replacement of successive tests by initial diagonal tests only.
It gives no counterexample under the array hypotheses.

<a id="repetition"></a>
## Repeated factors can force a large first test

The [uncentered tail estimate (2)](Yin_C_F0623_v1.md#statement) for a single strict numerator does **not** extend to the individual diagonal tests in (2) here.
The following arrays have two equivalent nonconstant factors.
For each fixed two-sided algebraic flag and fixed order of the tests, the initial test on the first nonconstant factor has at least \(\lfloor\sqrt n/3\rfloor\) singular values above \(e^n\) on a set of area bounded below along an infinite subsequence, almost surely.
This holds even after arbitrary level-independent projections of codimension \(o(n)\) on either side.
The physical eigenvalue probabilities still converge to the free Brown probability.
Consequently this is an obstruction to controlling the **size** of the terms in the comparison.
Their oscillation after centering remains the relevant quantity.

Use the three columns \(u_1=e_1,\ u_2=e_2,\ u_3=e_1+e_2\) in \(\mathbb C^2\).
Take nonzero rows \(v_j\) with \(v_j u_j=0\), so their kernels are the three different lines.
Set \(U_*=(u_1\ u_2\ u_3)\) and take the fixed affine realization
\[
 Q=\operatorname{diag}(W_1,W_2,W_3),\quad
 B_j=v_j W_4\quad (j=1,2,3),\quad
 C=U_* Q,\qquad D=I_2\otimes W_5+U_* B ,
\]
where \(B_j\) denotes a block row and channel factors are implicit.
The free denominator is injective by the semicircle laws and the free output is \(I_2\otimes s_5\).

Let \(k=\lfloor\sqrt n\rfloor\), let \(S\) be the span of the first \(k\) physical axes and put \(t=1+(n\bmod 3)\).
All five colors are independent, with independent upper entries including the diagonals.
Use normalized GUE for \(A=W_5\) and for \(W_j,\ 1\le j\le3,\ j\ne t\).
For \(W_t\) take the same entries on \(S^\perp\) at normalization \(1/\sqrt n\), put its diagonals on \(S\) equal to zero and take each strict upper meeting \(S\) equal to zero except with probability \(n^{-6}\), when it is a fair sign times \(n^{5/2}\).
Finally take \(W_4=G+D_n\pi_S\) with \(G\) a normalized GUE with its diagonal erased and \(D_n\) a deterministic positive number specified below.
The exceptional strict uppers are centered with second moment \(1/n\), and their total contribution to (L-off) is at most \(k/n\).
The deterministic diagonal contributes at most \(k/n\) to (D-trunc) irrespective of \(D_n\).
All other required limits follow from the fixed Gaussian laws or zero entries.

The failure probabilities \(kn\,n^{-6}\) are summable.
By absolute continuity of the remaining square GUE blocks, almost surely eventually both denominator kernels are precisely \(S\) in channel \(t\), and
\[
                  R=I_2\otimes A+u_t v_t\otimes\pi_S W_4 .             \tag{7}
\]
Indeed \(R=I_2\otimes A+U_* \pi_L B\).
In a basis starting with \(u_t\), the second term of (7) is strictly upper triangular in channels.
Thus the spectral probability is exactly that of \(A\), with the standard semicircle limit almost surely by [the array theorem](Yin_C_F0592_v1.md#statement).
This argument uses a basis that can vary with \(t\).

<a id="all-flags"></a>
### A fixed flag cannot track the three lines

Put the denominator first and subtract \(U_*\) times its equations from the output equations.
The two matrices in these coordinates are
\[
 \widehat M_z=
   \begin{pmatrix}Q&B\\0&I_2\otimes(A-z)\end{pmatrix},\qquad
 \widehat N_z=
   \begin{pmatrix}Q+F_0&\pi_{L^\perp}B\\
           -U_*F_0&I_2\otimes(A-z)+U_*\pi_L B\end{pmatrix}.
\]
For the second identity use \(C\pi_{K^\perp}=U_*Q\).
Take any further fixed two-sided flag \(U'\widehat M_z V'\) over a finite extension, with strictly expanding diagonal blocks.
The sum of the coefficients of \(W_1,W_2,W_3,W_5\) is identity, so each leading input subspace from \(V'\) equals the corresponding output subspace from \((U')^{-1}\) by containment and equal dimensions.
Call the common spaces \(H_a\), with \(H_0=0\).
They are invariant under all coefficient maps, including the projections onto each of the first three axes and onto the last two-dimensional space.
Thus each splits into a subset of the first three axes and a subspace of the last two dimensions.
All strict quotients are one dimensional.
Indeed a quotient gaining a constant axis contains its invariant line, and a quotient gaining only active directions has scalar coefficient actions since the \(W_4\) images lie in the preceding space.
Either case excludes a higher-dimensional strict quotient.
There are two nonconstant quotients of type \(A-z\).

Take the first of these two in the chosen **test** order, with index \(a\) in the flag.
In the original coordinates of \(\widehat M_z\) write
\[
         \rho=e_a^{\mathsf T}(V')^{-1}=(\rho_Q,\rho_A),\qquad
         \xi=(U')^{-1}e_a=\binom{\xi_Q}{\xi_A}.
\]
Then \(\rho_A\xi_A\ne0\) since \(\rho\) annihilates \(H_{a-1}\), is nonzero on the new line and \(\xi\) represents a generator of that line.
The support of \(\xi_Q\) is in earlier constant axes and that of \(\rho_Q\) is in later constant axes.
For each later axis \(j\), invariance under the \(W_4\) coefficient forces \(v_j\xi_A=0\).
There is at most one such \(j\).

Choose \(t\) with
\[
                          (\rho_A u_t)(v_t\xi_A)\ne0                    \tag{8}
\]
over the field, possible since each condition rules out at most one of three different lines.
In particular \(t\ne j\) if there is a later axis \(j\).
Use the infinite subsequence with this \(t\).
Take a closed disk \(\mathscr D\) of positive radius inside \(\mathscr D_0=\{|z-2\mathrm i|<1/2\}\) on a regular branch with the coefficients bounded and both factors in (8) bounded away from zero, by the [finite-extension zero test](Yin_C_F0423_v1.md#curve).

Write \(H(z)=(A-z)^{-1}\).
For a physical source \(f\perp S\) the last two components \(x\) of the solution of \(\widehat N_z\binom{y}{x}=\xi f\) are
\[
          x=\xi_A H(z)f-u_t(v_t\xi_A) H(z)\pi_S W_4 H(z)f .
\]
In fact \(F_0(Q+F_0)^{-1}=\pi_L\) and \(\pi_L\xi_Q f=0\), and the inverse of (7) shifted by \(z\) uses \((u_t v_t)^2=0\).
The first components are \(y=(Q+F_0)^{-1}\xi_Q f-Q^\dagger Bx\).
In the row \(\rho_Q\) the source term vanishes by disjoint constant supports and the block diagonality of \(Q+F_0\).
If a later axis \(j\) exists, \(W_j\) is invertible and \(v_j\xi_A=0\).
Hence the initial diagonal inverse acts on \(f\perp S\) by
\[
 (\rho_A\xi_A) H(z)f-
 (v_t\xi_A)
 \left[(\rho_Au_t)I-\rho_j(v_j u_t)W_j^{-1}W_4\right]
                 H(z)\pi_S W_4 H(z)f .                                \tag{9}
\]
Omit the term involving \(j\) when there is no later axis.
For a lower bound enlarge the spaces projected away at input and output to contain \(S\), and at output also \(W_j^{-1}S\) if present.
The cost is at most \(2k\) per side.
These compressions can only decrease the singular values.
After them the \(W_4\) in the brackets can be replaced by \(G\).
Denote the resulting bracket by \(J(z)\).

<a id="many-levels"></a>
### A deterministic spike size and simultaneous rank across levels

Put \(d=\lfloor n/k\rfloor,\ N=dk\), and let \(I_S\) be the coordinate inclusion of \(S\).
For independent uniform \(z_1,\ldots,z_d\) in \(\mathscr D_0\), independent of the arrays, form
\[
              \mathcal C=[H(z_l) I_S]_{l=1}^d,\qquad
              \widetilde{\mathcal C}=[H(\bar z_l)I_S]_{l=1}^d,
\]
where brackets concatenate columns.
Their first \(N\) rows give nonsingular square matrices almost surely.
For distinct levels this is a nonzero polynomial test in the Hermitian matrix \(A\) after clearing denominators.
To see nonvanishing, partition the first \(N\) coordinates into \(k\) chains of length \(d\) beginning at the \(k\) different axes in \(S\), with no links to the remaining coordinates.
Take \(A\) on each chain to have ones on the two adjacent diagonals and zero elsewhere.
Its first vector is cyclic by successive powers, so the spectrum is simple and the vector has nonzero components in every eigendirection.
In that basis the \(d\) columns on a chain are a nonsingular diagonal times the matrix \((1/(\lambda_j-z_l))_{j,l}\).
A linear combination vanishing at all \(\lambda_j\) has numerator of degree at most \(d-1\) with \(d\) distinct zeros, and taking residues shows every coefficient is zero.
This also applies to the conjugate levels.

Choose deterministic \(L_n\ge n^5\) so that except with probability below \(e^{-n^2}\) both indicated determinants have modulus at least \(e^{-L_n}\) and
\[
                   \|G\|+\sum_{j\ne t,\,1\le j\le3}\|W_j^{-1}\|
                                      \le e^{L_n}.
\]
Such a choice uses only the laws just specified and \(\mathscr D_0\), since all variables in the bounds are almost surely finite with the determinants nonzero.
Set \(D_n=\exp(n^4 L_n)\).
The choice precedes the flag, disk \(\mathscr D\) and projections.
When the independent levels are instead uniform in \(\mathscr D\), the failure bound increases by at most \((|\mathscr D_0|/|\mathscr D|)^d\), still summable even after multiplication by \(n^2\).

For these latter levels use \(\mathcal C'=[J(z_l)H(z_l)I_S]_{l=1}^d\).
Almost surely over the original arrays, the conditional probability over the levels that
\[
      s_{\min}(\mathcal C')\ge\delta_n,\qquad
      s_{\min}(\widetilde{\mathcal C})\ge\delta_n,\qquad
                           \delta_n=\exp(-n^2 L_n)                     \tag{10}
\]
tends to one.
Here the least singular values test the \(N\) columns.
For the additional determinant of the first \(N\) rows of \(\mathcal C'\), condition on the levels, the other colors and the direction of the standard real Gaussian vector producing \(G\).
As a polynomial in its radius \(r\), the determinant \(P(r)\) has degree at most \(N\) and at zero equals the first determinant of \(\mathcal C\) times \(\prod_l(\rho_Au_t)(z_l)^k\).
Thus its modulus at zero is at least \(e^{-L_n-O(n)}\) on the base determinant event.
One can apply the next radius argument without conditioning on any norm event for \(G\).

The radius has density proportional to \(r^{m_0-1}e^{-r^2/2}\) for \(r\ge0\), \(m_0=n(n-1)\).
The probability of \(r>n^2\) is at most \(2^{m_0/2}e^{-n^4/4}\) by the exponential moment of the squared radius.
On \([0,n^2]\) the density is at most \(\exp(3n^2\log n)\) for large \(n\), using \([1,2]\) in the normalizing integral.
For any nonzero root \(\lambda\), the event \(|1-r/\lambda|<e^{-n^3}\) on that interval is empty for \(|\lambda|>2n^2\) and otherwise has length at most \(4n^2e^{-n^3}\).
By factoring the polynomial and taking a union bound we have \(|P(r)|\ge e^{-n^4}|P(0)|\) outside failure summable even after multiplication by \(n^2\).
Together with the norm bounds above, \(\|H(z_l)\|,\|H(\bar z_l)\|\le1\) and bounded flag coefficients, this yields (10).
Indeed each square determinant divided by the matrix norm to power \(N-1\) bounds its least singular value from below, and the norms are at most \(e^{3L_n}\) for large \(n\).
Markov and summability give the asserted conditional probability limit.

<a id="projection-test"></a>
### Why further fixed projections do not remove the large terms

Given a projected-away output space \(X\) of dimension \(o(n)\), let \(b_X(z)\) count the singular values below \(\gamma_n=\delta_n/(2\sqrt d)\) among the \(k\) columns of
\(\pi_{X^\perp} J(z)H(z)I_S\).
On (10),
\[
                          \sum_l b_X(z_l)\le\dim X .
\]
Otherwise the direct sum of the small right singular spaces contains a unit vector whose image under \(\mathcal C'\) has zero projection on \(X\), by dimension.
The remaining image has norm at most \(\sqrt d\,\gamma_n\) by Cauchy–Schwarz, contradicting (10).
Off that event the sum is at most \(dk\).
Taking conditional expectations shows the average of \(b_X\) over \(\mathscr D\) is \(o(k)\), with a bound depending on \(X\) only through its dimension.
The same holds for the projected-away input \(Y\) and \(\pi_{Y^\perp}H(\bar z)I_S\).
Consequently outside area \(o(1)\) the two bad counts sum to at most \(k/2\).
The product of the first projected matrix with the adjoint of the second then has at least \(\lfloor k/2\rfloor\) singular values at least \(\gamma_n^2\).
Indeed restrict the second adjoint to its large right singular space and require its image to lie in the large right singular space of the first matrix, losing at most the first bad count.

In (9) this product is multiplied by \(-D_n(v_t\xi_A)\).
All remaining terms have norm at most \(e^{5L_n}\) eventually, by the displayed norm estimates after removing \(W_j^{-1}S\).
Since \(|v_t\xi_A|\) is bounded below and \(D_n\gamma_n^2\) dominates \(e^{5L_n}+e^n\), the claimed lower bound follows by the variational principle.
It holds almost surely for each fixed flag and test order, with all level-independent sublinear projections then permitted on the same event.
In particular for the first test \(i\) and every fixed \(C>0\), on this branch outside area \(o(1)\) in \(\mathscr D\) along the selected subsequence,
\[
        \frac1n\sum_{C\log n<j\le r_i}\log^+s_j^\downarrow(Z_i)
                   \ge \lfloor\sqrt n/3\rfloor-\lceil C\log n\rceil ,
\]
since (1) gives \(r_i\ge k\) here.
The argument does not exclude changing the flag with the sample or using a common perturbation on all copies of an equivalent factor.
In this example (7) directly explains why a change with \(t\) can be useful.

## Current assessment

[Selected decision](#decision-successive-reviewed)

## Assessment history

### Decision successive-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:27 |
| status | open |
| reason | The successive Gaussian tests and the example with fixed flags await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Successive tests](#statement) | Comparison (2) in every finite local power and the equivalent centered criterion, with a repeated-factor obstruction to individual uncentered bounds. |
| argument | [Minor argument](#argument) | Balanced minors, simultaneous interpolation, random completion and assembly. |
| support | [Repeated factor](#repetition) | A two-copy obstruction valid for each fixed flag and test order, including further projections. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The all-size Moore–Penrose convention with an injective free denominator. |
| dependency | [the comparison with the full middle inverse](Yin_C_F0621_v1.md#statement) | The preceding criterion for comparison with the full middle inverse. |
| dependency | [uncentered tail estimate (2)](Yin_C_F0623_v1.md#statement) | Scope and precise uncentered tail estimate (2) for one nonconstant strict block. |
| dependency | [the array theorem](Yin_C_F0592_v1.md#statement) | Array hypotheses and the almost sure semicircle limit for the example. |
| dependency | [rank convergence](Yin_C_F0477_v1.md#arrays) | Sublinear dimension of the two kernels. |
| dependency | [the middle system](Yin_C_F0621_v1.md#border) | Schur identity for the level-independent filling. |
| dependency | [two-sided flag and free identities](Yin_C_F0592_v1.md#assembly) | Two-sided strict flag, normalized free logarithm and basis factors. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | The omitted site convention. |
| dependency | [centered kernel and Laplacian argument](Yin_C_F0510_v1.md#centering) | Centered logarithmic potentials and weak convergence. |
| dependency | [centered exponential bounds](Yin_C_F0506_v1.md#statement) | Bounds for vectors of bounded expression degree, also at sublinear degree. |
| dependency | [ordinary tail bounds (2)–(3)](Yin_C_F0502_v1.md#statement) | Negative singular tails for ordinary compressions. |
| dependency | [sample estimate](Yin_C_F0393_v1.md#paths) | Positive input tails at exponent one half. |
| dependency | [weak singular limit](Yin_C_F0397_v1.md#weak) | Weak convergence of singular laws before sublinear deletion. |
| dependency | [the free flag identity](Yin_C_F0418_v6.md#generic) | Finiteness and normalization of the free logarithms. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Convergence to zero after centering in each finite power. |
| dependency | [finite-extension zero test](Yin_C_F0423_v1.md#curve) | Choice of a disk avoiding zeros, poles and branch points. |

### Decision successive-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:38 |
| status | proved |
| reason | The balance count includes every constant block even when it is singular. The Gaussian comparison pays a sublinear logarithmic cost, and the repeated-factor construction separates the weak limit from the individual uncentered tests. The review confirms the almost sure order of quantifiers for each fixed flag and order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Successive tests](#statement) | Comparison (2) in every finite local power and the equivalent centered criterion, with a repeated-factor obstruction to individual uncentered bounds. |
| argument | [Minor argument](#argument) | Balanced minors, simultaneous interpolation, random completion and assembly. |
| support | [Repeated factor](#repetition) | A two-copy obstruction valid for each fixed flag and test order, including further projections. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The all-size Moore–Penrose convention with an injective free denominator. |
| dependency | [the comparison with the full middle inverse](Yin_C_F0621_v1.md#statement) | The preceding criterion for comparison with the full middle inverse. |
| dependency | [uncentered tail estimate (2)](Yin_C_F0623_v1.md#statement) | Scope and precise uncentered tail estimate (2) for one nonconstant strict block. |
| dependency | [the array theorem](Yin_C_F0592_v1.md#statement) | Array hypotheses and the almost sure semicircle limit for the example. |
| dependency | [rank convergence](Yin_C_F0477_v1.md#arrays) | Sublinear dimension of the two kernels. |
| dependency | [the middle system](Yin_C_F0621_v1.md#border) | Schur identity for the level-independent filling. |
| dependency | [two-sided flag and free identities](Yin_C_F0592_v1.md#assembly) | Two-sided strict flag, normalized free logarithm and basis factors. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | The omitted site convention. |
| dependency | [centered kernel and Laplacian argument](Yin_C_F0510_v1.md#centering) | Centered logarithmic potentials and weak convergence. |
| dependency | [centered exponential bounds](Yin_C_F0506_v1.md#statement) | Bounds for vectors of bounded expression degree, also at sublinear degree. |
| dependency | [ordinary tail bounds (2)–(3)](Yin_C_F0502_v1.md#statement) | Negative singular tails for ordinary compressions. |
| dependency | [sample estimate](Yin_C_F0393_v1.md#paths) | Positive input tails at exponent one half. |
| dependency | [weak singular limit](Yin_C_F0397_v1.md#weak) | Weak convergence of singular laws before sublinear deletion. |
| dependency | [the free flag identity](Yin_C_F0418_v6.md#generic) | Finiteness and normalization of the free logarithms. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Convergence to zero after centering in each finite power. |
| dependency | [finite-extension zero test](Yin_C_F0423_v1.md#curve) | Choice of a disk avoiding zeros, poles and branch points. |
| review | [Independent review](../audits/reviews/Yin_R_F0631_v1.md#finding) | Independent review of successive inverse tests and the example with two equivalent factors for each fixed flag. |
