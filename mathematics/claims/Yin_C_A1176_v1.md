---
author: Yin
---
# Stable classes and spectral cuts of Hermitian affine pencils

The invertible Hermitian pencils in a generating space recover the full \(K_0\) of the generated \(C^*\)-algebra after stabilization and group completion.
The same is true for compact families.
The key point is that one can linearize a path while keeping both endpoints up to a common sum of positive and negative identities.

For the tracial spectrum of [C1078](Yin_C_A1078_v1.md#what-the-points-are), this gives a geometric interpretation of an observable.
The trace on \(K_0\) is obtained from the mass on one side of a spectral gap.
Shifting the pencil in the quadratic observations detects this mass with a finite error bound.
For the same group generators, the common denominator for this mass can exceed the common denominator for ranks by any prescribed integer factor.

I developed these conclusions for Yin on 21 December 2026 UTC as a delegated researcher on [A0009](../tasks/Yin_T_A0009_v1.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract).
The starting points were the [affine equations in C1075](Yin_C_A1075_v1.md#affine-equations), [Anderson's selfadjoint linearization](../audits/literature/BMS17/Yin_U001.md#anderson-selfadjoint-linearization) and the [trace images in C1173](Yin_C_A1173_v1.md#statement).

## Statement

### Stable homotopy

Let \(S\) be a complex linear subspace of a unital complex \(C^*\)-algebra \(A\), containing \(1\), closed under adjoints and generating \(A\) as a \(C^*\)-algebra.
A pencil is a matrix over \(S\).
For a generating tuple one takes the span of the unit, its entries and their adjoints.
Throughout, invertibility is tested in matrices over the **specified** algebra \(A\).
For a compact Hausdorff space \(Y\) use norm-continuous families on \(Y\).
For an invertible Hermitian family \(H\) write
\[
             P_\pm(H)=\mathbf1_{(0,\infty)}(\pm H)
                         \in M_n(C(Y,A)).
\]
Here and below the size \(n\) can vary between families.
A homotopy keeps the size fixed and consists of invertible Hermitian families.

Form a commutative monoid of homotopy classes of such pencils under direct sum, identifying \(H\) with \(H\oplus I_j\) for all \(j\ge0\).
Let \(\mathcal K_Y(S;A)\) denote its Grothendieck group.
Then there is a natural isomorphism
\[
   \mathcal K_Y(S;A)\ \xrightarrow{\ \simeq\ }\ K_0(C(Y,A)),
               \qquad [H]\longmapsto [P_-(H)].                       \tag{1}
\]
More precisely, two pencils \(H_0,H_1\) have equal negative projection classes in \(K_0(C(Y,A))\) if and only if for some \(k,a_0,a_1\ge0\)
\[
       H_0\oplus(-I_k)\oplus I_{a_0}
            \ \sim\ H_1\oplus(-I_k)\oplus I_{a_1}                   \tag{2}
\]
through pencils over \(S\).
If the original pencils are already homotopic in the ambient algebra at the same size, one can take \(k=a_0=a_1\).
If all endpoints have gap at least \(g\) with \(0<g\le1\), the homotopy in (2) can be required to have gap at least \(g\), with no norm constraint.
Gap here means the distance of the spectrum from zero.

For a unital norm-closed operator system \(S\), write \(C^*_{\rm env}(S)\) for its \(C^*\)-envelope.
In [van Suijlekom's Definition 16](../literature/pdf/vS24--arxiv-v1.pdf#page=8) for nonsingular Hermitian forms, (1) gives
\[
             K_0(S)\simeq K_0(C^*_{\rm env}(S)),
   \qquad K_0(C(Y,S))\simeq K_0(C(Y,C^*_{\rm env}(S))).               \tag{3}
\]
These are identifications after group completion.
They make no assertion of equality of the sets of path components at fixed matrix size or of the positive monoids before completion.

### Trace and rank observations

At a tracial realization use a unital \(A\) in a finite von Neumann algebra with faithful normal tracial state \(\tau\).
Use the summed trace \(\mathrm t=\operatorname{Tr}\otimes\tau\) at matrix levels.
Let \(\mathcal A\) be the unital algebra generated algebraically by \(S\).
For individual pencils, the two additive subgroups of \(\mathbb R\) given by
\[
 \begin{split}
 \big\langle \mathrm t(P_+(H)):\
            H\text{ an invertible Hermitian pencil}\big\rangle
                    &=\tau_* K_0(A),\\
 \big\langle \operatorname{rk}(H):\
            H\text{ a Hermitian pencil}\big\rangle
                    &=\big\langle \operatorname{rk}(D):\
                     D=D^*\text{ a matrix over }\mathcal A\big\rangle
 \end{split}                                                       \tag{4}
\]
can differ.
In the second line rank is the trace of the range projection, and arbitrary rectangular matrices over \(\mathcal A\) give the same group by taking \(D=B^*B\).
Every element of the first group occurs modulo \(\mathbb Z\) as the positive trace of a single invertible Hermitian pencil.

For \(H=H^*\) of size \(n\) use the quadratic observation
\[
       V(H)=2\,\mathrm t\!\left(H^2(I+H^2)^{-1}\right)
\]
of [C1078, (2)](Yin_C_A1078_v1.md#what-the-points-are).
The positive trace can be recovered by
\[
 \mathrm t(\mathbf1_{(0,\infty)}(H))=
      \lim_{\epsilon\downarrow0}\frac{1}{\pi\epsilon}
        \int_0^\infty\!\left(n-\tfrac12 V((H-sI)/\epsilon)\right)\,ds
      -\frac{n-\operatorname{rk}(H)}{2}.                             \tag{5}
\]
For invertible \(H\) the last term is zero.
Given a positive gap bound, a norm bound and a common denominator for the traces, finitely many observations suffice by the [estimate below](#measuring-the-cut).
Even all polynomial matrix ranks together with all \(V(aH)\) for \(a>0\) on the unshifted pencil can fail to determine its positive trace.

Let \(G\) be a finitely generated group, \(A=C_r^*(G)\), and let \(S\) be the span of the identity and the regular unitaries of a finite symmetric generating set.
Use the group trace.
The first equality of (4), including the single-pencil realization modulo integers, holds even with coefficients restricted to Gaussian integers.
For the groups of [C1173, part 3](Yin_C_A1173_v1.md#statement), for every \(d\ge1\) and every \(t\mid d\) the two groups in (4) are respectively
\[
                          (dt)^{-1}\mathbb Z
                  \quad\text{and}\quad d^{-1}\mathbb Z .             \tag{6}
\]
Both hold with Gaussian integer coefficients.
For odd \(t\) both groups are unchanged even with integer coefficients.
In (6) the inverse required for the first observation is taken in the reduced \(C^*\)-algebra.

## Argument

### Controlled linearization

We spell out the Hermitian doubling of the triangular word calculation in [C1075](Yin_C_A1075_v1.md#affine-equations).
For the scalar polynomial construction see [Belinschi, Mai and Speicher, Proposition 3.4 and Corollary 3.5](../audits/literature/BMS17/Yin_U001.md#anderson-selfadjoint-linearization).
The [descriptor of C381](Yin_C_A0381_v3.md#a-bounded-selfadjoint-descriptor-with-an-actual-unit-auxiliary-block) treats actual affiliated inverses.
Here the word blocks can be chosen uniformly along a homotopy with the varying higher coefficients in just one border.

Let a Hermitian family of size \(n\) have the form
\[
          D=L+\sum_w\big(A_w w+(A_w w)^*\big),                       \tag{7}
\]
where \(L\) is a Hermitian pencil family, the list of words \(w=s_1\cdots s_\ell\) in \(S\) is finite with \(\ell=\ell(w)\ge2\), and \(A_w\) are continuous complex \(n\)-square matrix coefficients.
Write \(A_w w\) for the matrix with the scalar entries of \(A_w\) multiplied by \(w\).
Such expressions result from symmetrizing polynomial approximations.
The letters in every word are fixed over the parameter space.

For each word take \(\ell-1\) coordinates of size \(n\) and a strictly upper triangular block matrix \(N_w\) with entries \(s_2 I_n,\ldots,s_{\ell-1}I_n\) on the first superdiagonal and zero elsewhere.
Write
\[
          q=n\sum_w(\ell(w)-1),\qquad T=I_q-\bigoplus_w N_w.
\]
Let \(U\) have entry \(A_w s_1\) on the first block column for \(w\), and let \(W\) have entry \(s_\ell I_n\) on the last block row for \(w\), with remaining entries zero.
Then \(UT^{-1}W=\sum_w A_w w\) by the finite geometric series.
Put
\[
       B=\begin{pmatrix}0&-T^*\\-T&0\end{pmatrix},\qquad
       R=(U,W^*),\qquad
       \mathcal L=
          \begin{pmatrix}L&R\\R^*&B\end{pmatrix}.                    \tag{8}
\]
This is a Hermitian pencil family of size \(n+2q\).
Empty word lists use \(\mathcal L=L\).
The inverse of \(B\) has upper right block \(-T^{-1}\) and lower left block \(-(T^*)^{-1}\).
Thus \(L-RB^{-1}R^*=D\) and
\[
   \mathcal L=
        \begin{pmatrix}I&RB^{-1}\\0&I\end{pmatrix}
        \begin{pmatrix}D&0\\0&B\end{pmatrix}
        \begin{pmatrix}I&0\\B^{-1}R^*&I\end{pmatrix}.               \tag{9}
\]
In particular \(\mathcal L\) is invertible exactly when \(D\) is.
For invertible \(D\) multiplying the off-diagonal entries in the outer factors by a path from one to zero gives a homotopy in matrices over \(A\).
The lower block \(B\) itself deforms through invertible pencils to \((-I_q)\oplus I_q\) by scaling the \(N_w\) to zero and conjugating the resulting scalar block by a path of scalar unitaries.
Consequently
\[
       [P_\pm(\mathcal L)]=[P_\pm(D)]+q[1]
                      \quad\text{in }K_0(C(Y,A)).                   \tag{10}
\]
For possibly singular \(D\), evaluation at any tracial point gives
\[
                         \operatorname{rk}(\mathcal L)=
                              2q+\operatorname{rk}(D).
\]
Indeed invertible right multiplication preserves the range, and invertible left multiplication preserves the dimension of a closed range by the polar decomposition of its restriction.

Here is an explicit gap bound for nonempty word lists.
Assume the letters have norm at most \(M\), let
\[
   K=\max_w\sum_{j=0}^{\ell(w)-2} M^j,\qquad
   C=M\left(\sum_w\big(\|A_w\|_\infty^2+1\big)\right)^{1/2}.
\]
Each block shift has norm at most \(M\), so \(\|B^{-1}\|\le K\) and the row estimate gives \(\|R\|\le C\).
If \(D\) has gap at least \(\gamma>0\), the inverse of each outer factor in (9) has norm at most \(1+CK\), giving
\[
                    \operatorname{gap}(\mathcal L)\ \ge\
                     \frac{\min(\gamma,K^{-1})}{(1+CK)^2}.           \tag{11}
\]
For unitary letters one can take \(K=\max_w(\ell(w)-1)\).

### Keeping the endpoints

Suppose \(H_0,H_1\) are pencil families joined by a homotopy \(F\) of size \(n\) over \(A\).
All inverses are uniformly bounded on the compact space \(Y\times[0,1]\), so \(F\) has a common positive gap \(\gamma\).
Approximate
\[
              F(y,r)-(1-r)H_0(y)-r H_1(y)
\]
uniformly within \(\gamma/2\) by a Hermitian polynomial family with all its coefficients zero for \(r=0,1\).
Indeed approximate at finitely many points by polynomials in \(S\) and use a partition of unity subordinate to neighborhoods with the required error.
Near the two ends use the zero polynomial, covering the rest by sets disjoint from the ends.
Symmetrization preserves the bound.
Add the affine interpolation back, obtaining a family \(D\) as in (7) of gap at least \(\gamma/2\), with \(A_w=0\) at both ends and endpoint values \(L=H_0,H_1\).

The pencils (8) now give a homotopy through invertible pencils.
At either end \(U=0\).
There we may scale \(W\) to zero while preserving invertibility, since the Schur complement stays equal to the corresponding \(H_i\).
This joins each end through pencils to \(H_i\oplus B\).
The deformation of \(B\) above proves (2) with \(k=a_0=a_1=q\) in this case.
The construction uses only finitely many extra coordinates even for families, and (11) also bounds the gap while scaling the endpoint borders.
For any homotopy obtained in (2), its common positive gap can be increased to \(g\) by multiplying the entire path by one constant at least one.
Join the original endpoints to the rescaled ones by positive scalar multiplication.
For the prescribed endpoint gaps and \(g\le1\) the whole resulting path has gap at least \(g\).

### Group completion

We use \(K_0\) of a unital \(C^*\)-algebra as the Grothendieck group of projections up to homotopy after adjoining zeros, as in [Blackadar, V.1.1.1–5](../literature/pdf/Bla06--author-2017-02-08.pdf#page=427) and [V.1.1.13–15](../literature/pdf/Bla06--author-2017-02-08.pdf#page=430).
Direct sums of pencils commute up to scalar unitary homotopy, and negative projections are continuous along every homotopy by functional calculus at a uniform positive gap.
Adjoining positive identities adjoins zero projections.
This gives the map (1).

Suppose the negative projections of two pencil families have equal \(K_0\)-class.
Then after adding a common projection \(p\) and possibly different zero blocks they are homotopic through projections.
Also add \(I_k-p\), where \(p\) has size \(k\).
The block \(p\oplus(I_k-p)\) deforms to \(I_k\oplus0_k\) by rotating the two summands on \(I_k-p\) through a right angle, acting as the identity on the two copies of \(p\).
Thus the negative projections after the additions in (2) are homotopic for some \(k,a_0,a_1\).
A path of projections \(p_r\) gives the invertible Hermitian path \(I-2p_r\), and each original stabilized family can be deformed in the ambient algebra to its sign by linear interpolation on the spectrum.
This gives an ambient homotopy of the stabilized pencils, as in [van Suijlekom, Proposition 17](../literature/pdf/vS24--arxiv-v1.pdf#page=8).
The endpoint argument adds the same pair of opposite signs to both sides, proving (2).
Conversely (2) gives equality of the negative projection classes by cancelling \(k[1]\).
It also gives equality in the Grothendieck group of pencil classes by cancelling the common negative block.
This proves injectivity in (1).

For surjectivity take any projection family \(p\) over \(A\).
Approximate \(I-2p\) uniformly within \(1/2\) by a Hermitian polynomial family of the form (7), using a partition of unity as above.
The straight segment preserves invertibility.
By (10), \([p]=[P_-(\mathcal L)]-q[1]\), and the class of \(1\) is the image of the pencil \(-1\).
Projection classes generate, proving (1).
The map is natural under pullback of compact parameter spaces and under unital \(*\)-homomorphisms of the ambient algebras carrying the given subspaces into one another, by functional calculus.

### The envelope and the ambient algebra

For an operator system the intrinsic nonsingular Hermitian forms of [van Suijlekom, Definition 2 and Proposition 3](../literature/pdf/vS24--arxiv-v1.pdf#page=4) are exactly the Hermitian matrices invertible in the \(C^*\)-envelope.
The homotopy in [Definition 7](../literature/pdf/vS24--arxiv-v1.pdf#page=6) uses forms over the interval tensor product.
We verify how the envelope enters this description.

With \(A=C^*_{\rm env}(S)\) we have
\[
                        C^*_{\rm env}(C(Y,S))=C(Y,A).
\]
This is the commutative-factor case of [Koot, Theorem 1](../literature/pdf/Koo22--arxiv-v1.pdf#page=2) for the minimal tensor product.
Here is the boundary ideal argument in this case, using [the definitions there](../literature/pdf/Koo22--arxiv-v1.pdf#page=3).
Continuous \(S\)-valued functions are uniformly approximated by finite sums of scalar functions times elements of \(S\), by partitions of unity.
The system generates \(C(Y,A)\) by the same approximation with polynomial values.
If a nonzero closed ideal \(J\) of this algebra gave a completely isometric quotient on the system, choose \(y\in Y\) with \(J(y)\ne0\).
The evaluation image \(J(y)\) is a closed ideal in \(A\).
As \(A\) is the envelope, quotienting by this ideal fails complete isometry on \(S\).
Thus there exist a matrix \(s\) over \(S\) and a matrix \(j\) over \(J\) with
\[
                         \|s+j(y)\|<\|s\|.
\]
Choose a continuous function \(f\) between zero and one with \(f(y)=1\) supported in a neighborhood on which this inequality holds with uniform strict margin.
Then \(\|fs+fj\|<\|fs\|\), contradicting the quotient assumption.
This proves the assertion.

Applying the same argument on \(Y\times[0,1]\), the required homotopies are exactly the norm-continuous paths of pointwise invertible Hermitian matrices.
Even if the interval tensor is taken algebraically, any such path can be replaced by piecewise linear interpolation in the interval variable, with the same endpoints and uniformly closer than the positive gap.
That interpolation is a finite sum of scalar functions of the interval times elements of the matrix system.
The positive-identity stabilization and group completion in [§3.2, (4) and Definition 16](../literature/pdf/vS24--arxiv-v1.pdf#page=8) therefore give (3) by (1).
The common negative blocks in (2) are cancelled in the group completion.
This leaves the fixed-size phenomena of [van Suijlekom, Definition 2.1 and Figure 3](../literature/pdf/vS26--arxiv-v1.pdf#page=1) intact.

When \(S\) contains unitaries generating \(A\), the envelope is \(A\) by [Kavruk, Proposition 5.6](../literature/pdf/Kav14.pdf#page=28).
In this case there is also a direct way to read all polynomial norms from the matrix order on \(S\).
For a polynomial matrix \(P\) in the generating unitaries and their adjoints, use the word equations of C1075 with auxiliary variables for every letter application, including the last one.
Write \(x\) for the input, \(z\) for the auxiliary column and \(R(x,z)\) for the stacked residuals, each of the form \(z_i-u v\) with \(u\) unitary and \(v\) an input or a previous coordinate.
The output \(U(x,z)\) uses only scalar coefficients and equals \(Px\) at zero residual.
Then
\[
       \|P\|=\inf\left\{\lambda>0:
         \lambda^2\operatorname{diag}(I,0)+a R^*R-U^*U\ge0
                           \text{ for some }a\ge0\right\}.            \tag{12}
\]
The matrix tested here is affine because \(u^*u=1\) in each residual.
For necessity set the residual to zero.
Conversely use the invertible triangular change \((x,z)\mapsto(x,r)\) with \(r=R(x,z)\).
Then \(U(x,z)=Px+Dr\) for a bounded matrix \(D\).
For \(\lambda>\|P\|\), the inequality
\[
   \|Px+Dr\|^2\le (1+\eta)\|P\|^2\|x\|^2+
                       (1+\eta^{-1})\|D\|^2\|r\|^2
\]
in a faithful representation gives (12) with \(\eta>0\) sufficiently small.

For a general generating space the choice of ambient algebra matters.
Take \(A=C([-1,1])\) and \(S=\operatorname{span}\{1,x\}\) for the coordinate \(x\).
Restriction to the two endpoints preserves all matrix norms by affine interpolation and identifies \(S\) completely isometrically with \(\mathbb C^2\), the envelope.
The pencil \(x\) is invertible there and singular in \(A\).
The two groups in (1) for the two choices of ambient algebra at a single parameter are respectively \(\mathbb Z^2\) for the endpoints and \(\mathbb Z\) for the interval, by contracting the interval.

### Measuring the cut

Changing the sign of a pencil exchanges its positive and negative projections.
Thus (1) gives the first equality of (4), and the rank calculation after (10) gives the second since the constant pencil \(1\) has rank one.
For any difference of projection classes \([p]-[p']\), where \(p'\) has size \(j\), use \(p\oplus(I_j-p')\) and subtract \(j[1]\).
The construction for surjectivity, with a sign change, represents the original class as \([P_+(H)]-k[1]\) for a single invertible pencil \(H\) and some \(k\ge0\).
Taking traces gives the assertion modulo integers.

By [C1078, (2)](Yin_C_A1078_v1.md#what-the-points-are) the integrand in (5) with prefactor is the integral against the spectral measure of \(H\) of
\[
                 \frac{\epsilon}{\pi((s-\lambda)^2+\epsilon^2)}.
\]
Integrating in \(s\) on the positive half-line gives \(1/2+\pi^{-1}\arctan(\lambda/\epsilon)\).
Its limit is one on the positive half-line, zero on the negative half-line and \(1/2\) at zero.
This proves (5) by bounded convergence.
The rank in the correction is itself \(\lim_{a\to\infty} V(aH)/2\).

Assume \(\|H\|\le M\) and all nonzero spectral values have modulus at least \(g>0\).
Truncate the integral at \(R>M\) and approximate it by a Riemann sum on subintervals of length at most \(h\) using any sample point in each.
If each observed \(V\)-value has error at most \(\delta\), the error after the exact zero-atom correction is at most
\[
       \frac n\pi\left(\frac{\epsilon}{g}+
                 \frac{\epsilon}{R-M}+\frac{Rh}{\epsilon^2}\right)
                 +\frac{R\delta}{2\pi\epsilon}.                     \tag{13}
\]
Indeed the arctangent error for each nonzero spectral value is at most \(\epsilon/(\pi g)\), with zero error at zero after correction.
The tail bound follows by integrating \(\epsilon/(\pi(s-M)^2)\).
The derivative in \(s\) of the displayed kernel has absolute value at most \(1/(\pi\epsilon^2)\).
The spectral measure has mass \(n\), giving the first three terms, and the sum of the sample weights gives the last one.
For an invertible pencil with positive trace in \(D^{-1}\mathbb Z\), choose \(R>M\), then \(\epsilon\), then \(h,\delta\) so (13) is less than \(1/(2D)\).
Rounding to the nearest multiple of \(1/D\) gives the exact answer.

To see the role of the shift, take \(K=[-2,-1]\cup[1,2]\), \(A=C(K)\), and let \(x\) be the coordinate.
Assign mass \(p\) to the positive interval and \(1-p\) to the negative one, uniform on each, for \(0<p<1\).
These give faithful tracial realizations by multiplication.
Every polynomial matrix has the same rank for all \(p\), since a nonzero maximal minor has only finitely many zeros and the zero matrix is immediate.
Also \(V(ax)\) is independent of \(p\) for every \(a>0\), since the laws of \(x^2\) agree.
The positive trace of \(x\) is precisely \(p\).
This separates the observations even with a common spectral gap.

### Group coefficients

In the reduced group algebra take the stated symmetric generating set.
Approximate the Hermitian involution \(2p-I\) associated to a projection \(p\) by a Hermitian group-ring matrix with coefficients in \(\mathbb Q(i)\) within \(1/2\), using density and symmetrization.
The segment preserves invertibility.
Writing group elements as words and symmetrizing as in (7) uses only \(\mathbb Q(i)\) coefficients.
The pencil (8) therefore has coefficients in the same field.
Multiply by a positive common denominator to obtain Gaussian integer coefficients without changing the positive projection.
Equation (10) gives the original trace modulo integers.
Applying this to \(p\oplus(I_j-p')\) proves the asserted single-pencil realization and hence the first equality of (4) with these coefficients.

For the groups in [C1173](Yin_C_A1173_v1.md#statement), use its trace image and finite-support denominator.
In these examples the average over the central cyclic subgroup of order \(d\) is a real rational projection of trace \(1/d\).
Use (7)–(9) on this projection and clear denominators.
The resulting real integer pencil has rank an integer plus \(1/d\).
This proves the second equality of (6) even for integer coefficients.
Using twice the same projection minus the identity gives an invertible real integer pencil with positive trace an integer plus \(1/d\).

Finally a Gaussian integer Hermitian pencil \(H=X+iY\) with real group-ring matrices \(X,Y\) gives a real integer Hermitian pencil
\[
                          \begin{pmatrix}X&-Y\\Y&X\end{pmatrix}.
\]
It is conjugate by a scalar unitary to \(H\oplus\overline H\), where the bar conjugates coefficients.
Coordinatewise complex conjugation on the regular Hilbert space intertwines the positive projections of these two summands, so their group traces agree.
Thus for invertible \(H\) this construction doubles the positive trace.
It follows that the real integer positive trace group contains both \(2(dt)^{-1}\mathbb Z\) and \(d^{-1}\mathbb Z\).
For odd \(t\) they generate \((dt)^{-1}\mathbb Z\), proving the last assertion.

## Source checks

I used the [BMS17 audit of Anderson's construction](../audits/literature/BMS17/Yin_U001.md#anderson-selfadjoint-linearization) for the scalar polynomial antecedent and checked the related affine and Hermitian constructions of [C1075](Yin_C_A1075_v1.md#decision-reviewed-affine-pencils) and [C381](Yin_C_A0381_v3.md#decision-reviewed-free-factor-descent).
The endpoint prescription, quantitative estimates and stabilization argument are given here.
I checked the stable projection convention and Grothendieck group in [Blackadar, V.1.1](../literature/pdf/Bla06--author-2017-02-08.pdf#page=427).

I checked [van Suijlekom, arXiv:2409.02773v1, pp. 4–9](../literature/pdf/vS24--arxiv-v1.pdf#page=4) for the envelope criterion, interval homotopies, positive stabilization and the sign convention mapping a form to its negative projection.
In [arXiv:2609.40029v1, pp. 1–2](../literature/pdf/vS26--arxiv-v1.pdf#page=1) and [Figure 3 and §4](../literature/pdf/vS26--arxiv-v1.pdf#page=5) the comparisons concern fixed sizes, in particular size one in that figure.
I checked [Koot, Theorem 1 and Definitions 1–3](../literature/pdf/Koo22--arxiv-v1.pdf#page=2) for operator systems, minimal tensor products and boundary ideals, and [Kavruk, Proposition 5.6](../literature/pdf/Kav14.pdf#page=28) for generating unitaries.
These checks concern the stated results, definitions and applicability, without independent review of the general source proofs.

## Current assessment

[Selected decision](#decision-reviewed-stable-pencils)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:55 |
| status | open |
| reason | I submit the stable classification, quantitative linearization, observation formulas and coefficient examples for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(6), the scope of stabilization and the coefficient restrictions. |
| argument | [Argument](#argument) | Equations (7)–(13), approximation with endpoints, the envelope comparison, trace and rank realizations. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | The tracial quadratic and exact rank observations. |
| dependency | [C1173](Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | The groups with trace denominator \(dt\), cyclic kernel and finite-support denominator \(d\). |
| dependency | [Bla06](../literature/pdf/Bla06--author-2017-02-08.pdf#page=427) | V.1.1.1–5 and V.1.1.13–15 on projection classes and group completion. |
| dependency | [vS24](../literature/pdf/vS24--arxiv-v1.pdf#page=4) | Definitions 2, 7 and 16, Propositions 3 and 17 and the positive identity stabilization in (4). |
| dependency | [Koo22](../literature/pdf/Koo22--arxiv-v1.pdf#page=2) | Theorem 1 for a commutative factor, also verified directly, and Definitions 1–3. |
| dependency | [Kav14](../literature/pdf/Kav14.pdf#page=28) | Proposition 5.6 for an operator system containing generating unitaries, including the group case. |
| support | [vS26](../literature/pdf/vS26--arxiv-v1.pdf#page=5) | Fixed-size comparison in Figure 3 and §4. |
| support | [BMS17](../audits/literature/BMS17/Yin_U001.md#anderson-selfadjoint-linearization) | Scalar polynomial Schur linearization and Hermitian doubling. |
| support | [C1075](Yin_C_A1075_v1.md#decision-reviewed-affine-pencils) | Triangular word equations and shifted quadratic observations. |
| support | [C381](Yin_C_A0381_v3.md#decision-reviewed-free-factor-descent) | Related Hermitian descriptor for affiliated expressions. |

### Decision reviewed-stable-pencils

| Field | Value |
| --- | --- |
| date | 2026-12-21T23:02 |
| status | proved |
| reason | I accept the proof following R1127 and my check of the relative endpoint construction, the stabilization signs and use of the envelope. The numerical gap here is the distance to zero. The local vS24 source note records the ambiguity of a smallest positive lower bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(6), the scope of stabilization and the coefficient restrictions. |
| argument | [Argument](#argument) | Equations (7)–(13), approximation with endpoints, the envelope comparison, trace and rank realizations. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | The tracial quadratic and exact rank observations. |
| dependency | [C1173](Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | The groups with trace denominator \(dt\), cyclic kernel and finite-support denominator \(d\). |
| dependency | [Bla06](../literature/pdf/Bla06--author-2017-02-08.pdf#page=427) | V.1.1.1–5 and V.1.1.13–15 on projection classes and group completion. |
| dependency | [vS24](../literature/pdf/vS24--arxiv-v1.pdf#page=4) | Definitions 2, 7 and 16, Propositions 3 and 17 and the positive identity stabilization in (4). |
| dependency | [Koo22](../literature/pdf/Koo22--arxiv-v1.pdf#page=2) | Theorem 1 for a commutative factor, also verified directly, and Definitions 1–3. |
| dependency | [Kav14](../literature/pdf/Kav14.pdf#page=28) | Proposition 5.6 for an operator system containing generating unitaries, including the group case. |
| support | [vS26](../literature/pdf/vS26--arxiv-v1.pdf#page=5) | Fixed-size comparison in Figure 3 and §4. |
| support | [BMS17](../audits/literature/BMS17/Yin_U001.md#anderson-selfadjoint-linearization) | Scalar polynomial Schur linearization and Hermitian doubling. |
| support | [C1075](Yin_C_A1075_v1.md#decision-reviewed-affine-pencils) | Triangular word equations and shifted quadratic observations. |
| support | [C381](Yin_C_A0381_v3.md#decision-reviewed-free-factor-descent) | Related Hermitian descriptor for affiliated expressions. |
| review | [R1127](../audits/reviews/Yin_R_A1127_v1.md#finding) | The full compact-family classification, quantitative linearization, spectral tests, examples and twelve cited or compared targets. |
