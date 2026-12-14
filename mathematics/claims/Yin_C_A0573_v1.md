---
author: Yin
---

# Fourier support of a partial isometry and logarithmic loss in its defining equations

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S25](../strategies/Yin_S_A0025.md#route) and [S24](../strategies/Yin_S_A0024.md#route).
The starting point is the [minimal output in C570 v2](Yin_C_A0570_v2.md#systems-and-uniform-approximation).
Here we allow the trace of the input projection to tend to zero.
We also give a test on countably many addresses in one group, using the distance to the Fourier support of the output at each address.
The proof uses the [polynomial of C56](Yin_C_A0056_v1.md#argument) on two different matrices.
The first estimate uses the [restriction in C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
For the second we change the scale of the auxiliary coordinates before taking the kernel projection.

## Statement

### Equations and traces

Let \(J\) be a discrete group with a tuple of \(r\ge1\) marked elements, which need not generate \(J\).
Use left convolution, \(M=\mathcal N(J)\), its affiliated ring \(U\), the canonical trace \(\tau\) and its unnormalized matrix extension \(\operatorname{tr}\).
Let
\[
 b_T(t)=\operatorname{tr}\mathbf 1_{(0,t]}(|T|),\qquad
 L(T)=\int_0^1 b_T(t)\,\frac{dt}{t}
\]
for a bounded matrix \(T\).
Thus \(L\) measures the negative logarithm on the positive singular values below one, omitting the kernel.
Write \(\mathcal B(R)\) for the set of elements represented by words of length at most \(R\) in the marked letters and their inverses, including the identity.
Use \(\widehat V(g)_{ij}=\tau(g^{-1}V_{ij})\) and \(h(V)=\sup_{g,i,j}|\widehat V(g)_{ij}|\), with the [scalar height convention of Ioana, Popa and Vaes, (3.1)](../literature/pdf/IPV13.pdf#page=10).
The Fourier support of a matrix consists of the group elements \(g\) for which \(\widehat V(g)\ne0\).

Fix word matrices over \(\mathbb C F_r\) of compatible sizes and put
\[
              D=[D_x\ D_y\ D_z],\qquad H=[D_y\ D_z].
\]
The input and output blocks have \(a\) and \(b\) columns, respectively.
The auxiliary block may have no columns.
Fix \(K\ge1\) bounding the operator norm of \(D\) in all evaluations, for example by the sum of absolute coefficients enlarged to at least one.
At a given evaluation suppose there are a projection \(P\in M_a(M)\), a partial isometry \(Y\in M_{b,a}(M)\) and an affiliated matrix \(Z\) satisfying
\[
                   Y^*Y=P,\qquad D_xP+D_yY+D_z Z=0 .                              \tag{1}
\]
Use the following two hypotheses on the affiliated columns \((x,y,z)\) in \(\ker D\).

* **Minimal output.** Whenever \(x=0\), we have \(Y^*y=0\).
* **Bounded component.** There is a matrix \(C\in M_a(M)\), \(\|C\|\le M_0\) for a fixed \(M_0\ge1\), such that \(Y^*y=Cx\) on the whole kernel.

The second hypothesis implies the first, and \(CP=P\) then follows from (1).
For example a single-valued graph \(y=T x\) satisfies the first hypothesis.
If \(\|T\|\le M_0\), take \(C=Y^*T\).
If \(T\) is affiliated with \(Y^*T=P\), use \(C=P\) even if \(T\) is unbounded on the complementary input.
These examples include [fixed expressions with relative inverses](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) via their graph equations.

For each projection \(p\le P\), let \(c=\operatorname{tr}p\) and put
\[
       F_p(R)=\sqrt a\left(
            \sum_{g\in\mathcal B(R)}\sum_{i,j}
                           |\widehat{Yp}(g)_{ij}|^2\right)^{1/2}.
\]
It bounds the absolute trace pairing of \(Yp\) with every \(b\)-by-\(a\) contraction supported in \(\mathcal B(R)\), by Cauchy–Schwarz.

### Two estimates at a singular value threshold

There are constants \(A_1,A_2\ge1\), depending only on the marking length, the fixed word matrices, \(K\) and, for \(A_2\), the bound \(M_0\), with the following properties.
The estimates hold for all \(p\le P\) and \(0<t,\delta\le1\).

Under the minimal output hypothesis,
\[
         b_H(t)+\frac{K^2}{t^2}b_{D_z}(\delta)
                  \ \ge\ \frac{3c}{4}
                         -\frac{K^2}{t^2} F_p\bigl(A_1/(t\delta)\bigr).           \tag{2}
\]
Under the bounded component hypothesis,
\[
         b_D(t)+b_{D_z}(t)
                  \ \ge\ \kappa c-F_p(A_2/t^2),
         \qquad
         \kappa=
         \begin{cases}
           1/4 &\text{if } M_0=1,\\
           1/(32 M_0^2)&\text{if } M_0>1 .
         \end{cases}                                                            \tag{3}
\]
The matrices whose losses occur here are fixed before \(P,Y,Z,p,t,\delta\) are chosen.
The proof also applies to rectangular matrices and arbitrary traces of the kernel.

### Distances and logarithmic losses

Take any finite or countable family of orthogonal nonzero projections \(p_i\le P\).
Write \(\theta_i=\operatorname{tr}p_i\) and let \(d_i\) be the shortest length of a marked word \(g\) for which \(\widehat{Yp_i}(g)\ne0\).
These lengths are finite under the minimal output hypothesis.
For \(s\ge0\) let \(\ell(s)=\log\max(1,s)\).
Then the two respective hypotheses imply
\[
 \begin{split}
 L(H)+\tfrac12 L(D_z)
      &\ \ge\ \tfrac38\sum_i \theta_i\,
             \ell\left(\frac{\ell(d_i/A_1)}{K^2+1}\right),\\
 L(D)+L(D_z)
      &\ \ge\ \tfrac{\kappa}{2}\sum_i\theta_i\,\ell(d_i/A_2).
 \end{split}                                                                    \tag{4}
\]
No disjointness of Fourier supports is required in (4).

Suppose now that the supports of the \(Yp_i\) are pairwise disjoint and arrange the \(\theta_i\) in decreasing order, allowing ties.
Then for positive constants \(u_1,u_2\) and finite constants \(v_1,v_2\), with the same uniformity as the respective estimates above,
\[
 \begin{split}
 L(H)+\tfrac12 L(D_z)&\ \ge\ u_1\sum_i\theta_i\,\ell(\ell(\ell(i)))-v_1,\\
 L(D)+L(D_z)&\ \ge\ u_2\sum_i\theta_i\,\ell(\ell(i))-v_2 .
 \end{split}                                                                    \tag{5}
\]
Indices start at one.
For a single \(p\) of positive trace a height version holds without any decomposition.
With \(N=c/h(Yp)\), one has, for all sufficiently large \(N\),
\[
 \begin{split}
 L(H)+\tfrac12 L(D_z)&\ \ge\ u'_1 c\log\log\log N,\\
 L(D)+L(D_z)&\ \ge\ u'_2 c\log\log N
 \end{split}                                                                    \tag{6}
\]
for uniform positive constants under the respective hypotheses.

### Consequences for determinant class

For integral equations a divergent sum in the applicable line of (4) or (5) gives one finite integral matrix with divergent negative logarithm over the very same group, including when it is torsion-free.
The same is true if the corresponding right-hand sides, including (6), are unbounded with the evaluation fixed.
Over varying evaluations, unbounded right-hand sides give a fixed integral template of unbounded loss.
In the class allowing torsion this forces an individual failure of determinant class on a finitely generated group.
It does so in the torsion-free class under failure of complex strong Atiyah there.
An [exact single-valued scalar implementation](#applications-to-labels) with two distinct group labels on nonzero projections supplies the latter hypothesis directly.
These assertions extend to rational equations by clearing denominators before applying the estimates.

For example, consider \(n\) equal-trace addresses with total trace \(c_n>0\) and disjoint Fourier supports for their outputs.
In the bounded component case it suffices that \(c_n\log\log n\) be unbounded.
With only minimality it suffices that \(c_n\log\log\log n\) be unbounded.
These are conditional tests on implementations.
We do not construct one with the stated growth.

## Argument

### Polynomial and trace estimates

Let \(w\ge1\) be an integer bounding all word lengths in \(D\).
For \(s=(1-\cos\phi)/2\) in \([0,1]\) take the [normalized Fejér polynomial of C56](Yin_C_A0056_v1.md#argument)
\[
                     f_j(s)=\left|\frac1j\sum_{l=0}^{j-1}e^{il\phi}\right|^2
                                \qquad(j\ge1).
\]
Expansion in \(\cos(l\phi)\) gives a polynomial in \(s\) of degree at most \(j-1\).
The triangle inequality and the geometric sum give \(f_j(0)=1\) and
\[
                        0\le f_j(s)\le \min(1,1/(j^2s))\qquad (s>0).
\]
For a matrix \(B\) supported in the marked ball of radius \(w\), \(\|B\|\le L_0\) with \(L_0>0\), put \(W=f_j(B^*B/L_0^2)\).
Then \(W\) is a positive contraction of support in \(\mathcal B(2w(j-1))\).
The difference \(W-\pi_{\ker B}\) is the sum of two contractions.
On the singular subspace \((0,t]\) it has rank at most \(b_B(t)\), and on \((t,\infty)\) it has norm at most \(L_0^2/(j^2t^2)\).
Here rank is the trace of the range projection.
Cutting to a rectangular block cannot increase rank or norm.
In pairing with \(Yp\), an error of rank at most \(r_0\) and norm at most one contributes at most \(r_0\), since its trace norm is at most \(r_0\).
An error of norm at most \(\epsilon\) contributes at most \(\epsilon c\), since the trace norm of \(Yp\) is \(c\).
These estimates follow by polar decomposition and the trace pairing with contractions.

### Minimality and the auxiliary kernel

Put \(E=\pi_{\ker D_z^*}\) and \(A=D_y^* E D_y\).
By the affiliated inverse on supports, \(D_z\) has affiliated image \((I-E)U^m\) where \(m\) is the row count.
Thus the outputs at input zero are exactly the kernel of \(E D_y\) on affiliated columns, with projection \(I-s(A)\).
Minimality gives \(s(A)Y=Y\).
Multiplying (1) by \(D_y^* E\) yields
\[
                     A Y=-D_y^* E D_x P .
\]
By the [restriction estimate of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails),
\[
                       \operatorname{tr}\mathbf 1_{(0,t^2]}(A)\le b_H(t).          \tag{7}
\]
Indeed on the range of \(E\), \(H^*\) has first block \(D_y^*\) and second block zero.
Its restricted singular subspace in \([0,t]\) cannot meet the full singular subspace in \((t,\infty)\) nontrivially by the norm bounds.
Use the dimension formula and subtract the common kernel, since \(\ker H^*\subseteq\operatorname{ran} E\).
The positive singular distribution of the restriction is that of \(D_y^*E\), whose squared positive singular distribution is that of \(A\).

The projection \(YpY^*\) has trace \(c\) and lies in \(s(A)\).
Hence
\[
 \begin{split}
 \operatorname{tr}\big((Yp)^*(-D_y^* E D_x)\big)
      &=\operatorname{tr}(A YpY^*)\\
      &\ge t^2(c-b_H(t)).
 \end{split}                                                                    \tag{8}
\]
The equality uses \(Pp=p\) and cyclicity of the trace.
For \(c>0\) the trace on the first line is strictly positive by the support of \(A\).
Since \(D_y^* E D_x\) belongs to the matrix algebra of the marked subgroup, some Fourier coefficient of \(Yp\) on that subgroup is nonzero.
This proves finiteness of the \(d_i\).

Take
\[
                 j=\left\lceil 2K^2/(t\delta)\right\rceil,\qquad
                 W=f_j(D_z D_z^*/K^2).
\]
In (8) replace \(E\) by \(W\).
The error on the positive singular subspace of \(D_z^*\) through \(\delta\) contributes at most \(K^2 b_{D_z}(\delta)\), using equality of the positive singular distributions of adjoints.
The remaining error contributes at most \(K^4 c/(j^2\delta^2)\le t^2 c/4\).
The matrix \(-D_y^* W D_x\) has norm at most \(K^2\) and word length at most \(2w j\le A_1/(t\delta)\) with \(A_1=2w(2K^2+1)\).
Its pairing is therefore at most \(K^2 F_p(A_1/(t\delta))\) in absolute value.
These estimates prove (2).

### Rescaling the equations when one component is bounded

Suppose \(Y^*y=Cx\) on \(\ker D\).
We use two positive scales \(\sigma,\lambda\le1\) and form
\[
       D'=[D_x\ \sigma^{-1} D_y\ \lambda^{-1} D_z],
                     \qquad Q=\pi_{\ker D'}.
\]
Write \(Q_{xx},Q_{yx}\) for its input-input and output-input blocks.
Reading the first block column of \(Q\) in the original equations gives
\[
                       Y^* Q_{yx}=\sigma C Q_{xx}.                              \tag{9}
\]
Moreover \(D'D'^*\ge DD^*\) with equal supports because the change of scale is invertible.
Consequently \(b_{D'}(t)\le b_D(t)\).
For example, intersect the lower spectral subspace of the larger operator on the common support with the upper spectral subspace of the smaller operator at \(t^2\), as in (7).

We can use the lift \(Z=-D_z^\dagger(D_xP+D_yY)\) in (1), with the inverse taken on the support.
Let \(q\) be the initial projection of \(\mathbf 1_{(0,t]}(|D_z|) Z p\).
Then \(q\le p\), \(\operatorname{tr}q\le b_{D_z}(t)\), and \(p_0=p-q\) satisfies \(\|Z p_0\|\le 2K/t\).
Indeed the lift has no component in \(\ker D_z\), and its remaining inverse on positive singular values greater than \(t\) has norm at most \(1/t\).
The column
\[
                V=\begin{pmatrix}p_0\\ \sigma Y p_0\\ \lambda Z p_0\end{pmatrix}
\]
has range in \(Q\) and squared norm at most \(1+\sigma^2+(2K\lambda/t)^2\).
Thus \(Q\ge V V^*/(1+\sigma^2+(2K\lambda/t)^2)\).
Compress to the input block to obtain
\[
                         Q_{xx}\ge \frac{p_0}{1+\sigma^2+(2K\lambda/t)^2}.         \tag{10}
\]

If \(M_0=1\), then \(CP=P\) and contractivity imply \(PC=P\), since \(I-C^*C\ge0\) has zero compression to \(P\).
Choose \(\sigma=1\) and \(\lambda=t/(2K)\).
By (9) and (10),
\[
                  \operatorname{tr}((Yp)^*Q_{yx})
                    =\operatorname{tr}(p Q_{xx})
                    \ge (c-b_{D_z}(t))/3 .                                      \tag{11}
\]

If \(M_0>1\), choose \(\sigma=1/(8M_0)\), \(\lambda=t/(16 K M_0)\).
We may assume \(b_{D_z}(t)\le c/(32 M_0^2)\), as otherwise (3) already holds.
From (10),
\[
       \|(I-Q_{xx})p\|_2^2\le\operatorname{tr}(p(I-Q_{xx}))
           \le b_{D_z}(t)+c/(32 M_0^2)\le c/(16 M_0^2).
\]
Use \(CP=P\) and bound
\(\lvert\operatorname{tr}(p C(I-Q_{xx})p)\rvert\le M_0\sqrt c\,\|(I-Q_{xx})p\|_2\)
to get
\[
              \operatorname{Re}\operatorname{tr}((Yp)^* Q_{yx})
                           =\sigma\operatorname{Re}\operatorname{tr}(p C Q_{xx})
                           \ge 3\sigma c/4 .                                    \tag{12}
\]

For both choices take \(L_0=16 K^2 M_0/t\ge\|D'\|\) and
\[
                  j=\left\lceil 4 L_0/(t\sqrt{\sigma})\right\rceil,\qquad
                  W=f_j(D'^*D'/L_0^2).
\]
The entries of \(W\) are supported in \(\mathcal B(A_2/t^2)\), for instance with \(A_2=128w K^2 M_0\sqrt{8M_0}\).
Replacing \(Q_{yx}\) by \(W_{yx}\) in either pairing costs at most \(b_D(t)+\sigma c/16\) by the polynomial estimate.
The new pairing is bounded by \(F_p(A_2/t^2)\) since \(W_{yx}\) is a contraction.
In (11) use \(1/3-1/16\ge1/4\), and in (12) use \((3/4-1/16)\sigma\ge1/(32 M_0^2)\).
This proves (3).

### Integrating over the distances

For \(R\ge0\), sum the \(p_i\) with \(d_i>R\) to obtain a projection \(p(R)\le P\).
In the countable case the partial sums converge in \(L^2\) by orthogonality and \(\sum_i\theta_i\le a\).
Thus \(F_{p(R)}(R)=0\) and
\[
                        \operatorname{tr}p(R)=\sum_{d_i>R}\theta_i .
\]
In (3) take \(R=A_2/t^2\) and use \(p=p(R)\) to obtain
\[
                  b_D(t)+b_{D_z}(t)\ge
                             \kappa\sum_{d_i>A_2/t^2}\theta_i .                   \tag{13}
\]
Integration against \(dt/t\) for \(0<t\le1\) gives the second line of (4), since each address contributes on \(t>\sqrt{A_2/d_i}\).

In (2) put
\[
               \delta=\exp(-K^2/t^2),\qquad R=A_1\exp((K^2+1)/t^2).
\]
Here \(R\ge A_1/(t\delta)\).
Taking \(p=p(R)\) gives
\[
         b_H(t)+\frac{K^2}{t^2}b_{D_z}(\exp(-K^2/t^2))
                    \ge \tfrac34\sum_{d_i>A_1\exp((K^2+1)/t^2)}\theta_i .        \tag{14}
\]
The substitution \(s=K^2/t^2\) gives
\[
          \int_0^1\frac{K^2}{t^2}b_{D_z}(\exp(-K^2/t^2))\,\frac{dt}{t}
                     =\tfrac12\int_{K^2}^\infty b_{D_z}(e^{-s})\,ds
                     \le\tfrac12 L(D_z).
\]
Each index on the right of (14) contributes for \(t\le1\) with \((K^2+1)/t^2<\log(d_i/A_1)\) when \(d_i>A_1\).
This gives the first line of (4).
All termwise integrations use nonnegativity.

For (5), \(|\mathcal B(R)|\le (2r+1)^R\) by padding words of length at most \(\lfloor R\rfloor\) with the identity.
If the supports are disjoint, at most this many indices have \(d_i\le R\).
Thus the mass with \(d_i>R\) is at least \(\sum_{i>(2r+1)^R}\theta_i\) for the decreasing rearrangement.
Apply this bound before integrating (13) and (14).
The same formulas (4) now hold with \(d_i\) replaced by \(\log i/\log(2r+1)\) for the rearranged masses.
For large \(i\) the resulting weight in the first line differs from \(\log\log\log i\) by a bounded amount and that in the second line differs from \(\log\log i\) by a bounded amount.
The bounded errors have total contribution bounded by a constant times \(a\).
This proves (5).

For example, a uniform volume bound \(|\mathcal B(R)|\le C_v(1+R)^s\), \(s>0\), permits the replacement \(\max(0,(i/C_v)^{1/s}-1)\) in place of \(d_i\).
Indeed the mass beyond \(R\) is then at least \(\sum_{i>C_v(1+R)^s}\theta_i\).
This gives respective weights \(\ell(\ell(i))\) and \(\ell(i)\) in (5), with constants also depending on \(C_v,s\).

### The height of one output

With \(a,b,r\) fixed, for \(R\ge1\) we have
\[
                 F_p(R)\le a\sqrt b\,(2r+1)^{R/2}h(Yp)
                           \le C_1\exp(C_1 R)c/N                               \tag{15}
\]
for a constant \(C_1\ge1\).
In (3) take \(t=\sqrt{2C_1 A_2/\log N}\) for \(N\) sufficiently large.
The error on the right of (3) is then at most \(C_1 c/\sqrt N\le\kappa c/2\).
Consequently \(b_D(t)+b_{D_z}(t)\ge\kappa c/2\).
Integrating the same lower bound from \(t\) to one by monotonicity gives the second line of (6), since
\[
                \log(1/t)=\tfrac12\bigl(\log\log N-\log(2 C_1 A_2)\bigr).
\]

In (2) use the same \(\delta\) as in (14) and take
\[
                     \sqrt{2(K^2+1)/\log\log N}\le t\le1 .
\]
Then \(A_1/(t\delta)\le A_1\sqrt{\log N}\).
By (15) the error on the right of (2) is bounded by
\[
        C_2 c\,(\log\log N)\exp(C_1 A_1\sqrt{\log N})/N
\]
for a fixed \(C_2\), which is at most \(c/4\) for sufficiently large \(N\).
Integrate (2) on this interval, using the substitution following (14).
The lower bound is \(c/2\) times the logarithm of the reciprocal of the left endpoint.
This proves the first line of (6).

### From the loss to an individual matrix

For integral equations take \(H\oplus D_z\) or \(D\oplus D_z\) as appropriate and pad with zero rows or columns to a square matrix.
This preserves all positive singular values in the unnormalized convention.
A divergent weighted sum in (4) or (5), or unbounded lower bounds for the same evaluation, forces \(L=\infty\) for this very matrix.
The positive logarithm is finite by boundedness.
Thus the omitted-zero determinant vanishes.

For varying evaluations with unbounded \(L\) pass to the finitely generated marked subgroups, preserving the spectral distributions by right coset decomposition.
Choose evaluations with \(L\ge4^j\) for \(j\ge0\).
The [interval estimate C448, (1) and (7)](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) then gives one matrix of infinite loss, since \(\sum_j 2^{-j-2}4^j=\infty\) and the scale cost is constant.
Use the [order-two case of C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) for the class allowing torsion, and the hypothesis of failure of complex strong Atiyah for the torsion-free construction.
The exact-nullity supplement in the same argument of C461 gives an injective positive integral Gram matrix of determinant zero, possibly after changing groups again.
This transfer requires no algorithm for selecting the evaluations and asserts no degree for the resulting word problem.
For rational coefficients multiply the equations by a common integer before choosing \(K\).
The solutions and the two hypotheses are unchanged.

## Applications to labels

If \(p=\sum_{i=1}^n p_i\) has trace \(c_n>0\), the \(\theta_i\) are all \(c_n/n\) and the output supports are disjoint, then \(h(Yp)\le c_n/n\).
Indeed each Fourier coefficient of \(Yp_i\) is a trace pairing with a matrix unit times a group element, bounded by the trace norm \(\theta_i\).
At any group element at most one summand contributes.
Thus \(N\ge n\) in (6), which proves the two tests with shrinking \(c_n\).
For scalar group labels \(Yp_i=g_i p_i\), disjointness holds in particular when the \(p_i\) are supported in a subgroup \(K_0\) and the \(g_i K_0\) are distinct.

For an exact single-valued scalar implementation in a torsion-free group, suppose two distinct labels \(g_i,g_j\) occur on nonzero projections \(p_i,p_j\).
As in [C570 v2](Yin_C_A0570_v2.md#scalar-tests-in-the-torsion-free-class), consider the inputs on which the equations have output \(g_i x\).
The affiliated input module contains \(p_i\) and excludes \(p_j\), since \(g_i^{-1}g_j\) has infinite order and fixes no nonzero vector by left translation.
Its dimension is
\[
                    \nu([D_x+D_y g_i\ \ D_z])-\nu(D_z),
\]
where \(\nu\) is the trace of the kernel projection.
Indeed projection of the displayed kernel onto the input has kernel given by the auxiliary solutions at zero, and polar decomposition gives the image dimension by subtraction.
The input module is generated by a nonzero proper projection in \(\mathcal N(J)\).
Thus the dimension lies strictly between zero and one and one of the two nullities is nonintegral.
This supplies the needed failure hypothesis for transfer.
In the scalar label test with disjoint Fourier supports, two nonzero addresses necessarily carry different labels because the coefficient at the label itself is the positive trace of the address.

For the [controlled flip in C570 v2](Yin_C_A0570_v2.md#one-controlled-bit-in-the-binary-addresses) use its notation \(n=2^{2l+1}\), \(U\) for the permutation operator and \(Q\) for the negative spectral projection of the last bit flip inside \(P\).
The compression \(QU\) is a partial isometry with initial projection \(Q\), since \(U\) commutes with \(Q\) and is unitary on \(P\).
Indeed \(Q=(1-X_{2l+1})(1-z)/4\) has four distinct terms.
The formula there gives
\[
           QU=2^{-l} Q\prod_{j=1}^l(1+Z_{2j-1}+Z_{2j}-Z_{2j-1}Z_{2j}).
\]
All \(4^{l+1}\) terms are distinct by the independent involutions in the abelian subgroup and the different coset of the last flip.
Thus \(c=1/4\) and \(h(QU)=2^{-l-2}\), hence \(N=2^l\).
If \(U\) is realized by a fixed regular expression on that corner, include both \(P\) and \(Q\) in the expression using their displayed formulas in C570.
This gives a graph of the contraction \(QU\) with the bounded component hypothesis at \(M_0=1\).
The second line of (6) requires loss at least a constant times \(\log\log n\) in fixed graph matrices for large \(n\).
The same line applies to exact compressed lists in the [binary addresses of C482](Yin_C_A0482_v1.md#representing-the-coordinates-and-the-diagonal-operations) when the compression has a fixed expression and distinct data labels give disjoint supports.

For integral equations evaluated on finite groups, the positive singular values of a fixed word matrix have nonnegative total logarithm in the group trace.
Indeed the product of the positive eigenvalues of its ordinary regular Gram matrix is the absolute value of a nonzero integer characteristic coefficient.
Take the logarithm and divide by twice the group order.
A uniform norm bound therefore gives a uniform upper bound for \(L\), by bounding the positive part of the logarithm.
For \(n\) equal-trace addresses with disjoint Fourier supports this gives unconditional upper bounds on the total trace in this family.
They are \(O(1/\log\log n)\) under the bounded component hypothesis and \(O(1/\log\log\log n)\) under minimality alone.
For general groups we have obtained restrictions and criteria for divergence.
The linear cost question for [C482](Yin_C_A0482_v1.md#statement) remains open here.

## Current assessment

[Selected decision](#decision-reviewed-fourier-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T07:20 |
| status | open |
| reason | The two estimates, weighted sums, height tests and determinant implications await independent proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations, threshold estimates, distance and height bounds, individual and varying-evaluation consequences. |
| argument | [Argument](#argument) | Equations (1)–(15), the two compressions, auxiliary inverse cutoff, rescaling, integrations, volume variant and determinant transfer. |
| argument | [Applications](#applications-to-labels) | Nonzero scalar addresses, the controlled flip, shrinking traces and finite-group bounds. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Affiliated graph representation, support inverses and restriction inequality in (7). |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The interval construction and its integrated lower bound on varying evaluations. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | The interval construction with torsion and the exact-nullity supplement for injectivity. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Binary address group, projections and permutation layer for the fixed examples. |
| support | [C56](Yin_C_A0056_v1.md#decision-nonclosed-spectral-mass) | Normalized polynomial and elementary degree and size bounds, restated here. |
| support | [C570 v2](Yin_C_A0570_v2.md#decision-active-addresses) | Minimal output, the exact scalar test on nonzero addresses and the one-bit example developed quantitatively here. |

### Decision reviewed-fourier-loss

| Field | Value |
| --- | --- |
| date | 2026-12-14T07:33 |
| status | proved |
| reason | The restriction to the auxiliary kernel and the separate scaling argument give two threshold estimates valid on all the indicated subprojections. Orthogonality then allows their costs to be added before integration. The fixed-group divergent sums force an individual failure without a prior rank hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations, threshold estimates, distance and height bounds, individual and varying-evaluation consequences. |
| argument | [Argument](#argument) | Equations (1)–(15), the two compressions, auxiliary inverse cutoff, rescaling, integrations, volume variant and determinant transfer. |
| argument | [Applications](#applications-to-labels) | Nonzero scalar addresses, the controlled flip, shrinking traces and finite-group bounds. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Affiliated graph representation, support inverses and restriction inequality in (7). |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The interval construction and its integrated lower bound on varying evaluations. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | The interval construction with torsion and the exact-nullity supplement for injectivity. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Binary address group, projections and permutation layer for the fixed examples. |
| support | [C56](Yin_C_A0056_v1.md#decision-nonclosed-spectral-mass) | Normalized polynomial and elementary degree and size bounds, restated here. |
| support | [C570 v2](Yin_C_A0570_v2.md#decision-active-addresses) | Minimal output, the exact scalar test on nonzero addresses and the one-bit example developed quantitatively here. |
| review | [Independent finding R518](../audits/reviews/Yin_R_A0518_v1.md#finding) | All thresholds, weighted sums, height estimates, rational and torsion-free qualifications and the applications using the revised scalar test in C570 v2. |
