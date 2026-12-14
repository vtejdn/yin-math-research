---
author: Yin
---

# Two projections and the logarithmic determinant of a pencil in a cyclic extension

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#route).
In [C509](Yin_C_A0509_v1.md#statement) a common rank denominator forces the last output on a finite interval to attain the full rank.
Here two increasing sequences of projections in the original matrix sizes give a comparison even when no finite interval suffices.
For injective pencils the comparison computes a limit at radius zero.
For a central variable the same projections test whether the atom of a logarithmic potential accounts exactly for the chains at the chosen point and whether the punctured logarithm is integrable there.

A bounded search that day on determinant class under infinite cyclic extensions, singular operator pencils, generalized eigenspaces and angles between projections supplied no transfer theorem used here.
The finite-dimensional recursion for the second sequence below is the second Wong sequence in [Ivanyos, Karpinski, Qiao and Santha, IKQS13, arXiv v2, Definition 4, p. 6](../literature/pdf/IKQS13--arxiv-v2.pdf#page=6) for the matrix spaces spanned by the respective coefficients.
That passage was checked for attribution.
We use closed images and a twist by the action and prove the required properties directly.

## Statement

Let \(\mathcal M\) be a finite von Neumann algebra with a faithful normal tracial state, let \(\alpha\) be a trace-preserving automorphism and use the crossed product \(\mathcal N=\mathcal M\rtimes_\alpha\mathbb Z\).
The unitary \(t\) satisfies \(txt^{-1}=\alpha(x)\), and the trace takes the trace of the coefficient at height zero.
In particular \(\mathcal M=\mathcal N(K)\) and \(\mathcal N=\mathcal N(K\rtimes_\alpha\langle t\rangle)\) use left convolution and the group traces for a discrete group \(K\).
Write \(\operatorname{tr}\) for the trace summed on matrix diagonals, without renormalizing on corners.
For each bounded rectangular matrix \(D\) put
\[
 \operatorname{lp}D=\pi_{\overline{\operatorname{ran}D}},\qquad
 K_D=\pi_{\ker D},\qquad
 \operatorname{rk}D=\operatorname{tr}(\operatorname{lp}D),\qquad
 \mathcal P(D)=\int_{(0,\infty)}\log u\,d\operatorname{tr}\mathbf1_{[0,u]}(|D|).
\]
We use the [omitted-zero convention](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant), so \(\mathcal P(0)=0\), and determinant class means \(\mathcal P(D)>-\infty\).

Take \(A,B\in M_{m,k}(\mathcal M)\), \(m,k\ge1\), and \(T_s=A+sBt\) for \(s>0\).
Starting with \(X_0=0,\ Y_0=0\) in the input and output spaces respectively, form
\[
 X_{j+1}=K_{(I-Y_j)A},\qquad
 Y_{j+1}=\operatorname{lp}\big(B\alpha(X_{j+1})\big),\qquad
 X=\bigvee_j X_j,\quad Y=\bigvee_j Y_j.                              \tag{1}
\]
The automorphism acts entrywise.
Write
\[
 \begin{split}
 R&=B\alpha(X),\qquad S=(I-Y)A,\qquad d=\operatorname{tr}Y,\qquad
 r=d+k-\operatorname{tr}X,\\
 a&=\mathcal P\big((I-\alpha(X))K_B\big),\qquad
 b=\mathcal P\big(YK_{A^*}\big),\qquad
 M=\max(1,\|A\|,\|B\|).
 \end{split}
\]

### Bounds and the limit at zero

Both sequences increase.
At every \(s>0\) one has
\[
 \begin{split}
 \operatorname{rk}T_s&=r,\qquad
 \operatorname{rk}(T_s X)=\operatorname{rk}R=d,\qquad
 \operatorname{rk}((I-Y)T_s)=\operatorname{rk}S=r-d,\\
 \mathcal P(T_s)&=\mathcal P(T_sX)+\mathcal P((I-Y)T_s)\\
                 &\ge d\log s+\mathcal P(R)+\mathcal P(S).
 \end{split}                                                          \tag{2}
\]
The terms on the last line satisfy
\[
 \begin{split}
 \mathcal P(B)-(\operatorname{rk}B-d)\log M+a
        &\le\mathcal P(R)\le d\log M+a,\\
 \mathcal P(A)-(\operatorname{rk}A-r+d)\log M+b
        &\le\mathcal P(S)\le(r-d)\log M+b .
 \end{split}                                                          \tag{3}
\]
Thus for \(A,B\) of determinant class the two products of projections in \(a,b\) suffice to test finiteness of the lower bound.

Suppose \(T_1\) is injective, allowing \(m\ge k\).
Then \(d=\operatorname{tr}X\) and
\[
 \begin{split}
 \mathcal P(T_s X)&=d\log s+\mathcal P(R),\\
 \lim_{s\downarrow0}\big(\mathcal P(T_s)-d\log s\big)
           &=\mathcal P(R)+\mathcal P(S).
 \end{split}                                                          \tag{4}
\]
In particular \(a=-\infty\) forces \(\mathcal P(T_s)=-\infty\) for all \(s>0\).
The conclusion from \(b=-\infty\) alone is weaker.

For \(m=k\) and \(T_1\) injective let \(F_N\) be the lower bidiagonal matrix of \(T_1\) on heights \(0,\ldots,N-1\).
Block row \(i\) has \(\alpha^{-i}(A)\) on the diagonal and \(\alpha^{-i}(B)\) immediately to the left when \(i>0\).
Then
\[
  \operatorname{tr}K_{F_N}=\operatorname{tr}X_N,\qquad
  \limsup_{N\to\infty}\frac{\mathcal P(F_N)}{N}
                              \le\mathcal P(R)+\mathcal P(S).          \tag{5}
\]
Consequently any linear lower bound along an unbounded subsequence controls the sum in (4).
In particular, if every integral matrix over \(K\) has nonnegative omitted-zero logarithm, the sum is nonnegative for integral \(A,B\) in (5).

### Transfer and a central parameter

Suppose every square integral matrix over \(K\) is of determinant class.
For integral \(A,B\) each finite step of (1) gives finite values in the formulas for \(a,b\) with \(X_j,Y_j\) in place of \(X,Y\).
If \(a,b\) are finite for all square integral pencils for the given action, every integral matrix over \(K\rtimes_\alpha\mathbb Z\) is of determinant class.
It suffices, for example, that the two limiting projections always belong to matrices over the actual rational regular closure of \(K\).
No bound on rank denominators is required.

Suppose now that \(\alpha\) is the identity.
Use the independent Haar coordinate \(t\) and put
\[
 L_c(s)=\mathcal P\big(A+(c+st)B\big)
                 \qquad(c\in\mathbb C,\ s>0).
\]
Attach a subscript \(c\) to the data of (1)–(4) for \(A+cB,B\).
All these circle matrices have the same rank \(r\).
Either all \(L_c(s)=-\infty\), or all are finite and there is a positive Borel measure \(\nu\) on \(\mathbb C\) of mass at most \(\operatorname{rk}B\) such that
\[
 L_c(s)=L_0(1)+
 \int_{\mathbb C}\log\frac{\max(s,|z-c|)}{\max(1,|z|)}\,d\nu(z).     \tag{6}
\]
In particular, in the finite case,
\[
 L_c(s)-L_0(1)\le \operatorname{rk}B\log\max(s,1+|c|).
\]

In this finite case suppose \(T_1\) is injective.
For every \(c\), \(a_c>-\infty\) and \(\nu(\{c\})\ge d_c\).
Whenever \(A+cB\) is of determinant class,
\[
  b_c>-\infty
  \quad\Longleftrightarrow\quad
  \nu(\{c\})=d_c\quad\text{and}\quad
      \int_{0<|z-c|<1}-\log|z-c|\,d\nu(z)<\infty .                    \tag{7}
\]
Consequently for an injective integral pencil in a central extension under the determinant class hypothesis on \(K\), one algebraic center with both products of determinant class proves finiteness.
One center of any kind with \(a_c=-\infty\) proves divergence.
These tests do not decide whether determinant class always passes to the extension for the group trace.

### Examples

For the [integral lamplighter pencil of C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals), every algebraic specialization has a kernel, \(X_j\) never stabilizes at the center zero, and \(\mathcal P(R)+\mathcal P(S)\ge0\), with \(a,b\) finite.

For a faithful noncanonical trace one can have \(b=-\infty\) and \(\mathcal P(T_1)>-\infty\) even with \(T_1\) injective and every algebraic coefficient matrix on the base of determinant class.
Precisely, as in [C511](Yin_C_A0511_v1.md#statement), use an injective unital \(*\)-representation of the complex group algebra of the free group on four generators in a countable product of finite matrix algebras with a faithful normal tracial state.
There is such a representation and a size-six integral pencil with this behavior for an independent Haar coordinate.
This distinguishes a failure of the limit bound from the actual divergence in C511.

## Argument

### The two increasing sequences

An increase of \(Y_j\) enlarges the inverse image under \(A\), and an increase of \(X_{j+1}\) enlarges the closed image under \(B\) after applying \(\alpha\).
Induction gives both monotonicities.
Normality and continuity of \(B\) give \(Y=\operatorname{lp}R\).
Also \(X\le K_S\).
For \(Z=K_S-X\), the map \((Y-Y_j)AZ\) is injective on \(Z\), since a vector in its kernel there belongs to \(X_{j+1}\).
Thus \(\operatorname{tr}Z\le\operatorname{tr}(Y-Y_j)\to0\), and
\[
                    K_S=X,\qquad \operatorname{lp}R=Y.              \tag{8}
\]
These identities persist in the crossed product by the trace-preserving inclusion.
In particular \(BtX=B\alpha(X)t\) has range projection \(Y\), while \(AX\) has image in \(Y\).

### The triangular decomposition

Use the regularization
\[
    V_\epsilon(D)=\tfrac12\operatorname{tr}\log(I+DD^*/\epsilon).
\]
By [C509, (6) and the height action](Yin_C_A0509_v1.md#the-leading-coefficient-and-its-cost),
\[
 \lim_{\epsilon\downarrow0}
   \big(V_\epsilon(D)+\tfrac12\operatorname{rk}D\log\epsilon\big)
                    =\mathcal P(D),\qquad
 \lim_{\epsilon\downarrow0}\frac{2V_\epsilon(D)}{|\log\epsilon|}
                    =\operatorname{rk}D .
\]
The second limit follows by bounded convergence at bounded \(D\).
For a polynomial \(D(z)\) the function \(V_\epsilon(D(z))\) is subharmonic by the [rectangular calculation of C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
In this crossed product replacing \(t\) by \(wt\), \(|w|=1\), preserves the trace and the singular laws, as is seen by weighting each height \(i\) by \(w^i\).

Apply the disk mean inequality to the two polynomials
\[
              sBtX+zAX,\qquad (I-Y)(A+zsBt).
\]
On the unit circle the first has the law of \(T_sX\) by removing the scalar \(z\) and twisting by \(\bar z\).
The second has the law of \((I-Y)T_s\).
Hence each rank is at least the rank at zero.
By (8) the first rank is at most \(\operatorname{tr}Y\) and the second is at most \(\operatorname{tr}(I-X)\), exactly the two ranks at zero.
Equality gives the two logarithmic lower bounds by adding the same rank correction in each comparison.

In the decompositions \(X,I-X\) and \(Y,I-Y\) the matrix \(T_s\) is upper triangular.
Its first diagonal map has dense range in \(Y\) and its second is injective on \(I-X\).
Therefore the kernel is the kernel of the first map within \(X\).
The closed range is the sum of \(Y\) and the closed range of the second diagonal map, since the former contains all the contributions of the off-diagonal block.
Remove the kernel from the first input and restrict the second output to its range projection.
The polar partial isometries of the resulting diagonal maps identify their respective inputs and outputs.
The resulting square operator on the input support is triangular with injective diagonal blocks and has the positive singular values of \(T_s\).
Now [HS07, Proposition 2.24](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) gives the sum of the two logarithms, using the inherited traces after undoing the normalization.
A zero block contributes zero.
This proves (2), allowing \(-\infty\).

### The costs of the projection products

Let \(D\) be a bounded matrix of norm at most \(M\), let \(E\) be an input projection, and put \(P=I-K_D,\ Z=\operatorname{lp}(PE)\).
The map \(D\) is injective on \(Z\le P\), and \(DE=(DZ)(PE)\).
After restricting each factor to its input and output supports the intermediate space is exactly \(Z\).
Thus the polar identifications and [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) give
\[
 \operatorname{rk}(DE)=\operatorname{tr}Z,\qquad
 \mathcal P(DE)=\mathcal P(DZ)+\mathcal P(PE).
\]
One has
\[
 \mathcal P(D)-(\operatorname{rk}D-\operatorname{tr}Z)\log M
                \le\mathcal P(DZ)\le(\operatorname{tr}Z)\log M .
\]
For the lower bound apply the [positive singular value comparison of C509](Yin_C_A0509_v1.md#comparing-positive-singular-values) to the restriction on \(Z\).
Inside \(P\), the spectral space of this restriction below \(u\) meets the spectral space of \(|D|\) at or above \(u\) trivially, so its trace is bounded by the mass of \(|D|\) in \((0,u)\).
Integrate against \(du/u\) up to \(M\).

The [complement calculation of C515](Yin_C_A0515_v1.md#cutting-the-projections) gives \(\mathcal P(PE)=\mathcal P((I-E)(I-P))\).
Indeed the positive contractions \(EPE\) and \((I-E)(I-P)(I-E)\) have the same laws on \((0,1)\), and endpoints contribute zero to these omitted-zero logarithms.
Take \(D=B,E=\alpha(X)\), then \(D=A^*,E=I-Y\), using equality of the positive singular laws of a matrix and its adjoint.
This proves (3).

### The flag for an injective pencil

By (2), injectivity of \(T_1\) gives \(\operatorname{tr}X=d\) and injectivity at every \(s>0\).
On \(X\) the operator \(U=Bt\) is injective with dense range in \(Y\), by the rank equality for \(R\).
For every \(j\ge1\),
\[
 \operatorname{lp}(UX_j)=Y_j,\qquad
 \operatorname{lp}(AX_j)\le Y_{j-1},\qquad
 \operatorname{tr}X_j=\operatorname{tr}Y_j.
\]
The first equality uses \(t X_j=\alpha(X_j)t\).
Put \(E_j=X_j-X_{j-1}\), \(H_j=Y_j-Y_{j-1}\).
The projection of \(UX_j\) onto \(H_j\) has dense range there and vanishes on \(X_{j-1}\).
Thus \(H_j U E_j\) has dense range in \(H_j\) and is injective on \(E_j\) by equality of the traces.
With the two flags truncated at \(j\), the maps \(UX_j,T_s X_j\) are triangular from \(X_j\) to \(Y_j\), with diagonal maps \(H_i U E_i,s H_i U E_i\), respectively.
The triangular formula yields
\[
                \mathcal P(T_sX_j)
                  =(\operatorname{tr}X_j)\log s+\mathcal P(UX_j).
\]

For \(D=U,T_s\), the positive singular laws of \(DX_j\) converge weakly to that of \(DX\), since the bounded products and their adjoints converge strongly and their ranks converge.
In particular regularization gives \(\limsup_j\mathcal P(DX_j)\le\mathcal P(DX)\).
Conversely the restriction estimate used in (3) gives
\[
 \mathcal P(DX_j)\ge\mathcal P(DX)
                  -\operatorname{tr}(X-X_j)\log\max(1,\|D\|).
\]
Hence the logarithms converge even if the limit is \(-\infty\).
Since \(UX=Rt\), this proves the first equality of (4).
The second block \((I-Y)T_s\) tends in norm to \(S\) as \(s\downarrow0\), with unchanged rank.
The same upper semicontinuity and the lower bound \(\mathcal P((I-Y)T_s)\ge\mathcal P(S)\) give (4).

### Truncation on the cyclic quotient

Write a column at height \(i\) as \(t^i x_i\).
The block row of the compression \(F_N(s)\) of \(T_s\) is then
\[
                \alpha^{-i}(A)x_i+s\alpha^{-i}(B)x_{i-1},
                    \qquad 0\le i<N,\qquad x_{-1}=0 .
\]
Here \(F_N=F_N(1)\).
For the kernel calculation use [right modules of affiliated columns](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
Images are the exact projection modules of the closed ranges by relative inversion.
In the kernel of \(F_N\), extraction of the last coordinate has image the module of \(\alpha^{1-N}(X_N)\).
Indeed it starts with \(X_1=K_A\).
If the possible columns at \(i-1\) have projection \(\alpha^{1-i}(X_i)\), the second term at \(i\) has image projection \(\alpha^{-i}(Y_i)\).
The new condition is precisely membership of \(x_i\) in the module of \(\alpha^{-i}(X_{i+1})\).
The extraction has zero kernel since any solution with last coordinate zero also has the next output zero.
For Hilbert space vectors this follows by extending by zero and using injectivity of \(T_1\).
It holds on affiliated columns as well, since the finite system with the extra zero coordinate has the same kernel projection.
Taking traces proves the nullity identity of (5).

For \(0<s\le1\) one has \(F_N(s)=D_s F_N D_s^{-1}\), where \(D_s\) is block diagonal with entries \(s^i I_k\).
The [change of metric formula of C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) uses only bounded multiplicativity in the finite tracial algebra.
Since the matrix is square and the logarithm of the condition number is \(-(N-1)\log s\), it gives
\[
            \mathcal P(F_N(s))
             \ge \mathcal P(F_N)+(N-1)(\operatorname{tr}X_N)\log s.
\]
This holds also for infinite negative logarithms.
For fixed \(s\) the singular laws of \(F_N(s)\), divided by \(N\), converge weakly to that of \(T_s\).
Indeed the diagonal blocks of the \(p\)-th Gram power agree with those on the full line on all heights at distance greater than \(2p\) from the boundary, since only paths of length at most \(2p\) enter them.
There the diagonal trace agrees with the crossed product trace by invariance under \(\alpha\).
By the common norm bound the remaining heights contribute \(O(1/N)\) after division by \(N\).
Polynomial approximation on the common bounded spectral interval gives the assertion.
The normalized ranks also converge by the nullity identity, as \(\operatorname{tr}X_N\le k\).
Regularization now gives
\[
  \limsup_N N^{-1}\mathcal P(F_N)
       \le \mathcal P(T_s)-d\log s.
\]
Let \(s\downarrow0\) in (4) to obtain the rest of (5).

### Passing determinant class to the extension

Use \(R_{\mathbb Q}(K)\) in the sense of [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), formed by finite operations including relative inversion.
This ring is preserved by \(\alpha\) since the automorphism preserves the group ring and the defining operations.
By matrix regularity all finite stages of (1) are over this ring for integral \(A,B\), using kernel and range projections from relative inverses.
The hypothesis on \(K\) gives determinant class for all these finite products by C516.
The same reasoning applies to the two limiting products whenever \(X,Y\) belong to matrices over this ring.
The convergence of the projections in rank alone gives no such inference.

To treat any square integral matrix over the extension, first right multiply by a power of \(t\) to obtain \(\sum_{i=0}^h A_i t^i\), with \(A_i\) integral over \(K\).
Introduce input columns \(x_1,\ldots,x_h\) in addition to \(x_0\).
Use as outputs \(\sum_i A_i x_i\) and \(x_i-t x_{i-1}\) for \(1\le i\le h\).
This is a square integral pencil.
The auxiliary triangular block is boundedly invertible, and elimination gives the original matrix with identity summands up to bounded invertible factors.
These preserve determinant class by [the Gram comparison of C515](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms).
Now (2)–(3) prove the transfer under the stated test.

### A measure for the central pencil

Put \(F(z)=A+zB\) and \(r_0=\sup_z\operatorname{rk}F(z)\).
The [interpolation calculation of C488, (2)](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) works for these bounded tracial matrices.
Indeed on polynomials of degree at most \(n-2\), multiplication by \(F\) has rank at most the sum of the ranks at any \(n\) distinct output nodes.
It has rank at least \((n-1)(r_0-\delta)\) by evaluation at \(n-1\) distinct input nodes of rank greater than \(r_0-\delta\).
These nodes exist by lower semicontinuity, obtained from the continuous regularizations \(\operatorname{tr}(|F|^2(\epsilon I+|F|^2)^{-1})\) increasing to the rank.
The input evaluations are invertible coordinates, and the same holds for the \(n\) output evaluations.
Thus the total rank deficit on any finite set is at most \(r_0\).
Only countably many points can have smaller rank.
Every circle consequently has integrated rank \(r_0=r\) by Fourier transformation in \(t\).

Write \(v_\epsilon(z)=V_\epsilon(F(z))\) and let \(m_{\mathbb T}\) be Haar probability on the unit circle.
For fixed \(\epsilon>0\), this smooth nonnegative subharmonic function has growth at most \(C_\epsilon+(\operatorname{rk}B)\log^+|z|\).
Indeed the spectral space above \(\|A\|\) of \(|F(z)|\) meets the kernel of \(B\) trivially, while the norm is at most \(\|A\|+|z|\|B\|\).
By [the disk calculation in C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) the measure \(\sigma_\epsilon=(2\pi)^{-1}\nabla^2 v_\epsilon\) has mass at most \(\operatorname{rk}B\).
Taking the difference of two circle averages as in [C508](Yin_C_A0508_v1.md#averaging-the-logarithmic-kernel) gives
\[
 \int_{\mathbb T}\big(v_\epsilon(c+sw)-v_\epsilon(w)\big)\,dm_{\mathbb T}(w)
   =\int_{\mathbb C}\log\frac{\max(s,|z-c|)}{\max(1,|z|)}
                                             \,d\sigma_\epsilon(z).          \tag{9}
\]
For any fixed \(c,s\) the two circles lie in a disk of fixed radius.
In the Poisson–Jensen calculation on radius \(R\) tending to infinity the harmonic difference is \(O_{\epsilon,c,s}((1+\log R)/R)\) and the correction to the logarithmic kernel is uniformly \(O_{c,s}(1/R)\).
The two remaining means of \(\log|z-u|\) in the variable \(u\) are \(\log\max(s,|z-c|)\) and \(\log\max(1,|z|)\).
Their difference is bounded and continuous, tending to zero at infinity.

Each of the averages on the left converges to the corresponding \(L\) after adding \(\tfrac12 r\log\epsilon\).
The uniform mass bound and (9) therefore give the dichotomy of finiteness.
In the finite case take a weakly convergent subsequence of \(\sigma_{1/n}\) on the one-point compactification of the plane.
To see existence directly, add enough mass at infinity to make the total \(\operatorname{rk}B\), and choose nested finite Borel partitions of this compact metric space with mesh tending to zero.
Successive finite covers by small balls and refinement give such partitions.
On a diagonal subsequence the masses of all cells converge.
Divide an interval of length \(\operatorname{rk}B\) recursively into subintervals of these limiting lengths according to the refinements.
Except for countably many endpoints, a point selects nested cell closures of diameters tending to zero, hence a unique point of the compactification.
This measurable map is a limit of maps constant on each subinterval at a given level.
Its pushforward of length measure gives convergence of integrals of every continuous function by uniform continuity.
Use the zero measure when the total mass is zero.
Restrict the limit to the plane to obtain \(\nu\), since all the kernels in (9) vanish at infinity.
This proves (6), and its upper bound follows from \(|z-c|\le(1+|c|)\max(1,|z|)\).

For an injective pencil in the finite case, (2)–(4) give \(a_c>-\infty\).
For \(s\le1\) the second block of (2) has a common norm bound for fixed \(c\), so
\[
                     L_c(s)\le d_c\log s+O_c(1).
\]
From (6),
\[
 L_c(s)-L_c(1)=\int_{|z-c|<1}\log\max(s,|z-c|)\,d\nu(z).
\]
After division by \(\log s<0\), bounded convergence gives \(\nu(\{c\})\ge d_c\).
Subtracting \(d_c\log s\) instead and applying monotone convergence off \(c\) shows that the limit in (4) is finite exactly under the two conditions on the right of (7).
Since \(\mathcal P(R_c)\) is finite by (4), the equivalence follows from (3).
For integral coefficients and algebraic \(c\), base determinant class implies determinant class of \(A+cB\) by [C516, scalar extension](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension).
This proves the assertions concerning algebraic centers and divergence.

### The lamplighter pencil

For an ordinary square matrix pencil \(F(z)=A+zB\) with nonzero determinant polynomial, write \(\det F(z)=z^q(c_0+O(z))\) with \(c_0\ne0\).
Use the usual unnormalized matrix trace in this paragraph.
Then \(d=q\) and
\[
                        \mathcal P(R)+\mathcal P(S)=\log|c_0|.       \tag{10}
\]
Indeed \(L_0(s)=q\log s+\log|c_0|+o(1)\) by the uniform small-circle expansion.
Both terms in (4) on the base are finite in finite dimension, so comparison of slopes and constants proves (10).

In [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) each interval between consecutive delimiters carries a square integral pencil.
Its determinant is a nonzero constant times the nonzero word polynomial \(p_w\), by eliminating the equations identifying the \(c_i\) and then the successive \(a_i\), with constant pivots.
Therefore its first nonzero coefficient at zero is a nonzero integer.
The projections and products in (1)–(3) act blockwise, by spectral calculus and the increasing limits.
The group trace is the sum of the unnormalized block traces weighted by the probabilities of the corresponding words beginning at a delimiter at the origin, including the delimiter conditions.
Indeed split configurations according to the offset of the origin in its interval and translate each offset to the start.
This sums the diagonal entries over the entire interval.
The weighted sum of the sizes equals the input size two.
All positive logarithmic parts are summable by the common norm bound.
Thus (10) gives \(\mathcal P(R)+\mathcal P(S)\ge0\), and (3) gives \(a,b>-\infty\).

Words producing \(p_w(z)=z^h\) occur with positive probability for arbitrarily large \(h\).
On each such block the nullity of \(F_N\) is \(\min(N,h)\).
Indeed the same constant-pivot eliminations work over \(\mathbb C[z]/(z^N)\), where the remaining multiplication by \(z^h\) has this nullity, and the block bidiagonal matrix is exactly multiplication modulo \(z^N\).
By (5) the increases of \(X_j\) persist at every order.
The loss at every algebraic specialization is the one proved in C162.

### Divergence of the second projection cost with a finite pencil logarithm

We adapt the [rank-preserving perturbations of C511](Yin_C_A0511_v1.md#preserving-a-finite-list-of-base-ranks).
Here a rank-one change makes a characteristic polynomial a pure power.
A second change leaves a very small coefficient at its lowest surviving order while the highest coefficient stays one.

Use the free group \(F\) of C511 and write
\[
 U_i=(S_i+\mathrm i I)(S_i-\mathrm i I)^{-1},\qquad H=S_1+\mathrm i S_2
\]
for four Hermitian matrices \(S_i\) of common size \(N\).
Take the size-three Gaussian integral pencil
\[
 Q(z)=
 \begin{pmatrix}
 z&-\mathrm i(1,\mathrm i)\\
 V&D
 \end{pmatrix},\qquad
 V=\binom{g_1+1}{g_2+1},\qquad D=\operatorname{diag}(g_1-1,g_2-1).
\]
As in [the size-doubling calculation of C511](Yin_C_A0511_v1.md#an-integral-matrix-for-two-arbitrary-complex-matrices), replace \(\mathrm i\) by the two-by-two matrix with columns \((0,1)^{\mathsf T},(-1,0)^{\mathsf T}\), leaving \(z\) and the group letters unchanged.
Call the resulting size-six integral pencil \(W(z)\).
At \(g_i=U_i\) the two complex summands have the same invertible lower block \(D\) and Schur complements \(zI+H,zI-H^*\), respectively, by the inverse Cayley formulas.
In particular the determinant polynomial is nonzero on every such block.
Using ordinary unnormalized block traces, its logarithm averaged on the unit circle is at least \(2\log|\det D|\).
Indeed both monic Schur determinants have nonnegative mean logarithm by factoring into linear factors and using the circle mean of \(\log|z-u|\).

Enumerate the square matrices over \(\overline{\mathbb Q}F\).
For the first \(j\) use the affine pencils of sizes \(s_l\) and the upper triangular coefficient form (4) of C511.
As proved there, at arbitrarily large common sizes \(N\) one can choose algebraic Hermitian coordinates making every first diagonal block of full row rank and every second diagonal block of full column rank.
Require \(N>16\sum_{l\le j}s_l^2\) and \(H'=S_1+\mathrm i S_2\) to have distinct eigenvalues.
The latter discriminant is a nonzero polynomial by the diagonal example and may be included in the simultaneous minor test of C511.
Write \(H'=P\operatorname{diag}(z_1,\ldots,z_N)P^{-1}\) over the algebraic numbers.
Put
\[
 h_i=\frac{z_i^N}{\prod_{l\ne i}(z_i-z_l)},\qquad
 H_0=P\big(\operatorname{diag}(z_i)-\mathbf 1 h^{\mathsf T}\big)P^{-1},
\]
where \(\mathbf 1\) is the column of ones.
The characteristic polynomial is \(x^N\).
Indeed the determinant after the update equals
\(\prod_i(x-z_i)+\sum_i h_i\prod_{l\ne i}(x-z_l)\)
by multilinearity, and agrees with \(x^N\) at the \(N\) distinct points \(z_i\).

Change the first two Hermitian coordinates to the real and imaginary Hermitian parts of \(H_0\) and keep the other two fixed.
Each change has rank at most two.
By the [coordinate span argument of C511](Yin_C_A0511_v1.md#a-singular-pencil-with-large-spans-of-null-vectors), the coordinate columns in the kernels of the adjoints of the first diagonal blocks and of the second diagonal blocks now span an algebraic space \(E\) of dimension at most \(16\sum_{l\le j}s_l^2\).
Choose a nonzero algebraic column \(u\in E^\perp\) and use
\[
                          H_\eta=H_0+\eta uu^*,\qquad \eta\in\mathbb R .
\]
This changes only \(S_1\) and the difference annihilates \(E\).
Thus the two indicated kernels persist and are unchanged for small \(|\eta|\) by the old nonzero minors.
The off-diagonal block agrees on the second kernel, giving constant ranks for all \(j\) tests by the block rank identity of C511.

By multilinearity \(\det(xI-H_\eta)=x^N-\eta q(x)\).
The coefficient of \(x^{N-1}\) is \(-\operatorname{Tr}H_\eta=-\eta\|u\|^2\), so \(q\) has degree \(N-1\).
If \(q_0\) is its lowest nonzero coefficient, for \(\eta\ne0\) the modulus of the lowest nonzero coefficient of \(\det W(z)\) is
\[
                            |\det D|^2\,|\eta q_0|^2 .
\]
Here \(D\) depends on \(\eta\) and is invertible, with norm at most two.

As in [C511, the choice of weights](Yin_C_A0511_v1.md#the-faithful-representation-and-the-logarithmic-sums), include for each \(j\) a second algebraic unitary tuple avoiding eigenvalue one in each generator and giving linearly independent evaluations of the reduced words of length at most \(j\).
Bound the negative logarithmic parts of the first \(j\) tests by a finite \(C_j\ge0\) in the normalized block traces for both this tuple and the first tuple throughout a neighborhood of \(\eta=0\).
This is possible by continuity and the constant test ranks.
Give each tuple weight \(w_j=2^{-j-3}/(1+C_j)\).
Now choose a positive rational \(\eta\) in that neighborhood making the displayed modulus at most \(\exp(-N/w_j)\).
Add a scalar block with \(S_1=1,\ S_2=S_3=S_4=0\) carrying the remaining weight at least \(3/4\).

The product representation is injective by word separation.
All weights are positive, and the weighted sum of normalized traces is faithful and normal, with real part at \(g_2\) at most \(-1/2\).
Every algebraic base test has finite omitted-zero logarithm by summing \(2w_j C_j\) beyond its index and treating the finitely many earlier blocks separately.
Rectangles follow by padding.
In particular the base logarithm of \(D\) is finite.
The unit-circle bound from the Schur determinants therefore gives an injective \(W(t)\) of determinant class, since all positive logarithmic parts are bounded in normalized trace by the fixed integral pencil.
Yet (10) on each first tuple contributes at most \(-1\) after normalization by \(N\) and multiplication by \(w_j\).
The positive parts for \(R,S\) are summable by their common norm bound, so \(\mathcal P(R)+\mathcal P(S)=-\infty\).
By (4) the first term is finite, and (3) with the base hypothesis forces \(b=-\infty\).
This example concerns a faithful trace that differs from the group trace.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-flags)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:11 |
| status | open |
| reason | The projection bounds, the limiting identity and the two examples await independent proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(7), the transfer and central tests, the lamplighter example and the faithful noncanonical example. |
| argument | [Argument](#argument) | The two flags, corner comparisons, skew truncation, circle measures and examples including the rank-preserving perturbation. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Height averaging, regularized trace limits and comparison of positive singular values on a subprojection of the initial support. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Subharmonicity for bounded rectangular polynomials and the logarithmic growth bound on the mass of the Riesz measure. |
| dependency | [C508](Yin_C_A0508_v1.md#averaging-the-logarithmic-kernel) | Difference of compactly supported circle averages, with the disk radius enlarged in (9). |
| dependency | [HS07, Proposition 2.24](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithm after polar identification, using the summed corner traces. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity between the support corners in (3). |
| dependency | [C515](Yin_C_A0515_v1.md#cutting-the-projections) | The two complementary products of projections have identical singular laws on the open unit interval. |
| dependency | [C515, elimination](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) | Bounded invertible changes preserve determinant class for the passage to a pencil. |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Matrix regularity and logarithms at the finite stages and on the actual regular closure, including passage to algebraic coefficients. |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Exact images and kernels of maps on affiliated columns in (5). |
| dependency | [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of the omitted-zero logarithm under a bounded similarity in (5). |
| dependency | [C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | The evaluation argument for countably many losses, applied here to arbitrary bounded rectangular coefficients. |
| dependency | [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) | The integral interval equations, the word polynomials, the trace and the exceptional parameters. |
| dependency | [C511](Yin_C_A0511_v1.md#decision-reviewed-noncanonical-transfer) | The finite test linearization, simultaneous block ranks, perturbation criterion, word separation and weighting, adapted to the size-six example. |

### Decision reviewed-cyclic-flags

| Field | Value |
| --- | --- |
| date | 2026-12-14T01:23 |
| status | proved |
| reason | The limiting projections split the pencil into a dense range and an injective block. On the increasing input flag the logarithm is exact for an injective pencil. The circle comparison gives the potential test, including the distinction between the second angle and the full logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(7), the transfer and central tests, the lamplighter example and the faithful noncanonical example. |
| argument | [Argument](#argument) | The two flags, corner comparisons, skew truncation, circle measures and examples including the rank-preserving perturbation. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Height averaging, regularized trace limits and comparison of positive singular values on a subprojection of the initial support. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Subharmonicity for bounded rectangular polynomials and the logarithmic growth bound on the mass of the Riesz measure. |
| dependency | [C508](Yin_C_A0508_v1.md#averaging-the-logarithmic-kernel) | Difference of compactly supported circle averages, with the disk radius enlarged in (9). |
| dependency | [HS07, Proposition 2.24](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithm after polar identification, using the summed corner traces. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity between the support corners in (3). |
| dependency | [C515](Yin_C_A0515_v1.md#cutting-the-projections) | The two complementary products of projections have identical singular laws on the open unit interval. |
| dependency | [C515, elimination](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) | Bounded invertible changes preserve determinant class for the passage to a pencil. |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Matrix regularity and logarithms at the finite stages and on the actual regular closure, including passage to algebraic coefficients. |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Exact images and kernels of maps on affiliated columns in (5). |
| dependency | [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of the omitted-zero logarithm under a bounded similarity in (5). |
| dependency | [C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | The evaluation argument for countably many losses, applied here to arbitrary bounded rectangular coefficients. |
| dependency | [C162](Yin_C_A0162_v1.md#the-integral-pencil-on-lamplighter-intervals) | The integral interval equations, the word polynomials, the trace and the exceptional parameters. |
| dependency | [C511](Yin_C_A0511_v1.md#decision-reviewed-noncanonical-transfer) | The finite test linearization, simultaneous block ranks, perturbation criterion, word separation and weighting, adapted to the size-six example. |
| review | [Independent finding R477](../audits/reviews/Yin_R_A0477_v1.md#finding) | All statements covering the skew flags, finite sections, central measure and both examples with the specific traces. |
