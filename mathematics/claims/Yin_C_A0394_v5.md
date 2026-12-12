---
author: Yin
---

# Absolute continuity and annihilators of arbitrary spectral sets in a free product

## Statement

Let \(\Gamma=H*\langle u\rangle\) with \(H\) any discrete group and \(\langle u\rangle\cong\mathbb Z\).
Take the hypotheses on \(A,X,T\) from [v3](Yin_C_A0394_v3.md#free-product-operators).
Thus
\[
           A=\sum_{i\in I}c_i a_i,\qquad X=Au,\qquad T=X+X^* ,
\]
where the nonzero \(N\)-by-\(N\) matrices \(c_i\) are scalar multiples of unitaries, \(2\le |I|<\infty\), and the \(a_i\) are distinct elements of \(H\).
Each of \(a_i^{-1}a_j\) and \(a_i a_j^{-1}\) determines the ordered pair \((i,j)\) for \(i\ne j\), separately for the two types.
Use the left regular representation, the group trace and its unnormalized matrix extension \(\operatorname{tr}\).
Let
\[
                       \mu(B)=\operatorname{tr}\mathbf 1_B(T)
\]
for Borel \(B\subseteq\mathbb R\).

Then \(\mu\) is absolutely continuous, with locally bounded density on \(\mathbb R\setminus\{0\}\).
In fact for each compact \(K\subset\mathbb R\setminus\{0\}\) there is a constant \(C_K<\infty\) such that
\[
          \mu([a-\epsilon,a+\epsilon])\le C_K\epsilon
                          \quad (a\in K,\ \epsilon>0).             \tag{1}
\]
No bound for the density at zero is asserted.

Let \(p=\mathbf 1_B(T)\) for an arbitrary Borel set \(B\).
Use any common orthogonal decomposition into irreducible reducing subspaces of the \(c_i\).
Let \(W\) be the sum of those summands on which \(p\) acts nontrivially after tensoring with \(\ell^2(\Gamma)\), and let \(E_W\) be the constant orthogonal projection onto \(W\).
Denote by \(P\) the componentwise projection onto reduced words ending in the positive letter \(u\), and by \(R_\Gamma\) the \(*\)-regular closure of \(\mathbb C\Gamma\) in \(U_\Gamma=L^0(\mathcal N(\Gamma))\).
For a bounded row \(b\in M_{1,N}(\mathcal N(\Gamma))\) with \(Pb-bP\) of finite complex rank, or any row \(b\in M_{1,N}(R_\Gamma)\), we have
\[
                          bp=0\iff bE_W=0.                      \tag{2}
\]
In particular \(p\) belongs to the matrix regular closure exactly when \(p=E_W\).
For any \(m\ge1\) and \(D\in M_{m,N}(R_\Gamma)\), the least projection in \(M_m(R_\Gamma)\) dominating the left support of \(Dp\) is the left support of \(D E_W\).
The conclusions of [v3 for finite systems](Yin_C_A0394_v3.md#regular-closure-and-finite-systems) therefore apply with this \(p\), with lower dimension bound \(\dim W\), positive whenever \(p\ne0\).
These facts use no torsion assumption and no geometric construction.

## Argument

Rescale by a positive constant so that \(c_i^*c_i=c_ic_i^*=\beta_i I_N\) with \(\sum_i\beta_i=1\).
This only rescales the Borel sets and the constants in (1).

### Strict rank on an isotropic subspace

On \(\mathbb C^N\oplus\mathbb C^N\) put \(S_0(x,y)=(-y,x)\).
Call a subspace \(L\) isotropic here if \(S_0 L\perp L\).
For a real \(\lambda\ne0\) let
\[
  Y_0(x,y)=(y-\lambda x,A^*x),\qquad
  Y_1(x',y')=(A x',-y').
\]
The two coefficients are over \(\mathcal N(H)\).
We claim that for every nonzero isotropic \(L\)
\[
      \operatorname{rk}_H [Y_0,Y_1]|_{L\oplus L}>\dim L .        \tag{3}
\]
All ranks of restrictions are taken on the group Hilbert space with the indicated matrix coordinates.

Write
\[
       L=\{(x,C_0x+y):x\in V,\ y\in Z_0\},\qquad C_0:V\to Z_0^\perp,
\]
by projecting onto the first coordinate and taking the purely vertical part as in [v3](Yin_C_A0394_v3.md#excluding-all-atoms).
Isotropy gives \(V\perp Z_0\) by testing against \((0,y)\).
Write \(r=\dim V,\ d=\dim Z_0\) and take \(R_0,D_0\) to be the orthogonal projections onto \(V,Z_0\).
Extend \(C_0\) by zero.
On two copies of the matrix space set
\[
 \begin{split}
 Q&=R_0\oplus R_0,\qquad Z=D_0\oplus D_0,\qquad
 B_0=\begin{pmatrix}0&A\\ A^*&0\end{pmatrix},\\
 C&=((I-D_0)(\lambda I-C_0)R_0)\oplus(C_0R_0),\\
 Q_0&=Q-\operatorname{rp}(C),\qquad S=I-Z-\operatorname{lp}(C).
 \end{split}
\]
Here \(\operatorname{rp},\operatorname{lp}\) denote initial and range support.
The two vertical variables fill the orthogonal output summand \(Z_0\oplus Z_0\).
After projecting it off the remaining operator is \(D-C\) on \(Q\), with \(D=(I-Z)B_0 Q\).
Thus the rank in (3) is \(2d+\operatorname{rk}(D-C)\).

By the [two-kernel estimate of v3](Yin_C_A0394_v3.md#a-rank-bound-with-arbitrary-constant-diagonal-terms), if \(q_+,q_-\) project onto the kernels within \(Q\) of \(D-C,D+C\), respectively, then
\[
 \begin{split}
  2\operatorname{tr}q_+
  &\le \operatorname{tr}Q+\operatorname{tr}Q_0
          -\operatorname{rk}(Q B_0 S)-\operatorname{rk}((I-Z)B_0 Q_0),\\
  \|Q B_0 S\|_2^2,\ \|(I-Z)B_0 Q_0\|_2^2
  &\ge\operatorname{tr}Q_0-\operatorname{tr}Z .
 \end{split}                                                      \tag{4}
\]
In this use the matrix \(A\) replaces \(A'\) there.
The proof of those inequalities needs only the block signs, the normalization and the two difference conditions, all unchanged.
Moreover for a nonzero compression in either of those ranks the [fourth moment calculation](Yin_C_A0394_v3.md#ranks-of-the-two-off-diagonal-blocks) gives a **strict** lower bound by half its squared trace \(2\)-norm \(\|\cdot\|_2^2=\operatorname{tr}((\cdot)^*(\cdot))\).
Indeed for a nonzero off-diagonal block \(Y=\sum d_i a_i\), the estimate of \(\|Y^*Y\|_2^2\) by \(2\|Y\|_2^2\) drops the positive term \(\sum_i\operatorname{Tr}((d_i d_i^*)^2)\).
The same applies on the adjoint side and at least one block is nonzero.

It follows that \(\operatorname{tr}q_+\le r+d\), giving at least \(r+d\) in (3).
Equality would require
\[
         \operatorname{tr}Q_0=2d,\qquad
         Q B_0 S=0,\qquad (I-Z)B_0 Q_0=0.                        \tag{5}
\]
Indeed if \(\operatorname{tr}Q_0-2d\) is positive, the sum of the two ranks strictly exceeds \(\operatorname{tr}Q_0-\operatorname{tr}Z\) by the strict fourth moment bounds in (4).
If it is negative the nonnegative ranks already give strictness.
If it is zero both ranks must vanish.

Write \(N_1,N_2\subseteq V\) for the kernels of the two diagonal blocks of \(C\) inside \(V\).
The last identity of (5) gives \(c_i^*N_1\subseteq Z_0,\ c_i N_2\subseteq Z_0\) for each \(i\), by distinctness of the labels in each off-diagonal block.
Since the \(c_i\) are invertible and \(\dim N_1+\dim N_2=2d\), both dimensions equal \(d\) and both inclusions are equalities.
The adjoint of the middle identity of (5) gives
\[
    c_i V\subseteq Z_0\oplus\operatorname{ran}C_1,\qquad
    c_i^* V\subseteq Z_0\oplus\operatorname{ran}C_2 ,
\]
where \(C_1,C_2\) are the blocks of \(C\).
Each right side has dimension \(r\).
Since each coefficient is a nonzero scalar times a unitary, it follows that
\[
       c_i(V\ominus N_2)=\operatorname{ran} C_1,\qquad
       c_i^*(V\ominus N_1)=\operatorname{ran} C_2 .
\]

On \((V\ominus N_1)\oplus(V\ominus N_2)\) we can therefore apply the inverse of the restriction of \(C\) to its range after \(D\).
The resulting bounded operator \(Z_1\) is off-diagonal with upper block \(\sum_i U_i a_i\) and lower block \(\sum_i V_i a_i^{-1}\), with all the coefficient maps invertible between the two spaces.
The ranges of \(q_+\) and \(q_-\) are the common kernel \(Q_0\) plus the eigenspaces of \(Z_1\) at \(1\) and \(-1\), respectively.
Their traces are equal by the block sign, and their intersection has trace \(2d\).
In the equality case the join has trace \(2(r+d)-2d=2r\) by the dimension formula, so the two eigenspaces span a dense subspace of the remaining summand.
It follows that \(Z_1^2=I\) there.
If \(r>d\), the top block of the square has nonzero coefficient \(U_i V_j\) at \(a_i a_j^{-1}\) for any \(i\ne j\), by the ordered difference condition.
This is impossible.
Hence \(r=d\), so \(C=0\).
Its second block gives \(C_0=0\), and the first now gives \(\lambda V\subseteq Z_0\).
As \(V\perp Z_0\) and \(\lambda\ne0\), this forces \(r=d=0\), contrary to \(L\ne0\).
This proves (3).

Every subspace of an isotropic \(L\) is isotropic.
Consequently the [strict free-generator bound](Yin_C_A0397_v1.md#statement) for \(k=1\) applies on \(L\) by choosing an orthonormal basis there.
For every such \(L\ne0\) and \(\lambda\ne0\), the operator
\[
                Y_0+Y_1 u\quad\text{on }\ell^2(\Gamma)\otimes L
                                                                    \tag{6}
\]
is bounded below.
The bound may depend on \(L,\lambda\).

### Narrow spectral intervals

Let \(J:\mathbb C^N\to\ell^2(\Gamma)\otimes\mathbb C^N\) insert the identity fiber, and define
\[
             L_0 x=(x,X^*x),\qquad
             U_0=\binom{J^*}{J^*X^*}.
\]
Thus \(U_0\) takes the identity coordinates of \(L_0\).
The [terminal commutator](Yin_C_A0394_v3.md#holomorphic-relations-from-a-finite-rank-commutator) is
\[
                      [P,T]=U_0^*S_0 U_0 .
\]
For \(e=\mathbf 1_{[a-\epsilon,a+\epsilon]}(T)\) with \(\mu_e=\operatorname{tr}e>0\), put \(G_e=\mu_e^{-1}U_0 e U_0^*\).
This constant positive matrix has ordinary trace between \(1\) and \(1+\|X\|^2\), by the two diagonal blocks and traciality.
Using polar decomposition of \(U_0 e\),
\[
         \mu_e\|G_e^{1/2}S_0 G_e^{1/2}\|
                     =\|e[P,T]e\|\le 2\epsilon .                \tag{7}
\]
Indeed subtract \(a\) from \(T\) before estimating the commutator on this spectral projection.

If (1) fails on the compact set \(K\), take intervals with \(\epsilon/\mu_e\to0\).
Then \(\epsilon\to0\), since \(\mu_e\le N\).
Pass to a subsequence with \(a\to\lambda\in K,\ G_e\to G\).
The range \(L\) of \(G\) is nonzero and isotropic by (7).
Let \(D_L\) be its orthogonal projection.
The identity coefficient of \(L_0 e L_0^*\) is \(\mu_e G_e\), so
\[
   \frac{\|(I-D_L)L_0 e\|_2^2}{\mu_e}
        =\operatorname{Tr}_{2N}((I-D_L)G_e)\longrightarrow0,
       \qquad
   \frac{\|L_0 e\|_2^2}{\mu_e}=\operatorname{Tr}_{2N}G_e\ge1 .
\]
On the other hand
\[
           (Y_0+Y_1 u)L_0 e=\binom{(T-\lambda)e}{0}
\]
since \(u X^*=A^*\).
Its squared \(2\)-norm divided by \(\mu_e\) is at most \((\epsilon+|a-\lambda|)^2\).
Consequently \(\|(Y_0+Y_1u)D_L L_0 e\|_2/\sqrt{\mu_e}\to0\).
This contradicts (6), whose squared lower bound applies to each column and hence to the trace \(2\)-norm.

This proves (1).
The interval estimate implies absolute continuity with bounded density locally away from zero, by covering open sets there by countably many intervals and using outer regularity.
There is no mass at zero by [v3](Yin_C_A0394_v3.md#excluding-all-atoms).
Thus \(\mu\) is absolutely continuous on all of \(\mathbb R\).
So are all vector spectral measures, since zero group trace of a spectral projection forces the projection to vanish by faithfulness.

### Testing a measurable set without a complementary gap

Take a bounded row \(b\) as in (2) satisfying \(bp=0\).
Restrict to an irreducible active block of dimension \(r\), suppressing the restriction in \(b,T,X,p,J,P\).
The commutator condition persists since the inclusion of that block commutes with the terminal projections.
Let \(Q_b\) be the orthogonal projection in the scalar output space off the finite-dimensional range of \(Pb-bP\).
For \(s\) in the upper half-plane put \(R(s)=(s-T)^{-1}\).
We show that every \(2r\)-row minor of the holomorphic map
\[
            Q_b b R(s)[XJ,-J]:\mathbb C^{2r}\longrightarrow\ell^2(\Gamma)
                                                                    \tag{8}
\]
vanishes identically.
Select any \(2r\) distinct output coordinates, with unit vectors \(\zeta_j\), and denote the selected square matrix by \(M(s)\).

For \(a\in\mathbb R\), \(\epsilon>0\), take \(s=a+i\epsilon\) and
\[
                  e=\mathbf 1_{B\cap[a-\epsilon,a+\epsilon]}(T).
\]
Since \(be=0\) and \(Q_b bPe=Q_b Pbe=0\), applying \(Q_b bR(s)\) to
\((s-T)Pe=P(s-T)e+[P,T]e\) gives
\[
          Q_b b R(s)[XJ,-J]\binom{J^*e}{J^*X^*e}
                         =-Q_b b R(s)P(s-T)e .
\]
Write \(\xi_j=b^*Q_b\zeta_j\).
On selecting the rows, the squared Hilbert–Schmidt norm of the right side is at most
\[
                       2\epsilon^2\sum_j \|R(\bar s)\xi_j\|^2 .
\]
This follows by taking adjoints and using \(\|e(\bar s-T)\|\le\sqrt2\epsilon\).
The column of evaluation maps on the left has squared Hilbert–Schmidt norm at least \(\operatorname{tr}e\), already from its first entry.

There is a nowhere zero scalar holomorphic multiplier \(d(s)\), with \(|d(s)|\le1\), making all entries of \(d(s)M(s)\) bounded.
Indeed by polarization each entry is a linear combination of finitely many functions \(m_\xi(s)=\langle R(s)\xi,\xi\rangle\) in the linear-first convention.
They have nonpositive imaginary part.
Both \(1/(1+i m_\xi)\) and \(m_\xi/(1+i m_\xi)\) have modulus at most one.
Use the product of those reciprocal factors over the finite list.
Consequently \(f(s)=\det(d(s)M(s))\) is bounded.
Taking the product of the singular values and bounding all but the smallest by a constant gives
\[
            |f(a+i\epsilon)|^2\frac{\operatorname{tr}e}{2\epsilon}
                 \le C\epsilon\sum_j\|R(a-i\epsilon)\xi_j\|^2      \tag{9}
\]
for a constant independent of \(a,\epsilon\).
Here the smallest singular value squared times the squared Hilbert–Schmidt norm of the column bounds the squared norm of its image from below.

Let \(g\) be the density of the restricted trace measure \(\operatorname{tr}(\mathbf 1_{(\cdot)}(T)p)\), which is supported on \(B\), nonnegative and of positive integral.
Let \(g_j\) be the density of the vector spectral measure of \(\xi_j\).
Then \(g_j=0\) almost everywhere on \(B\) since \(p b^*=0\).
As functions of \(a\), \((2\epsilon)^{-1}\operatorname{tr}e\) is the interval average of \(g\) and
\[
       \epsilon\|R(a-i\epsilon)\xi_j\|^2
                 =\int \frac{\epsilon}{(a-t)^2+\epsilon^2}g_j(t)\,dt .
\]
They converge in \(L^1(\mathbb R)\) to \(g\) and \(\pi g_j\), respectively.
For either kernel normalized to have integral one, the error is bounded by the kernel average of the \(L^1\) translation differences.
Translations are continuous at zero by approximation by continuous compactly supported functions, and the kernels have vanishing mass outside each neighborhood of zero.
Integrating (9) over \(B\) and using boundedness of \(f\) now gives
\[
                      \int_B |f(a+i\epsilon)|^2 g(a)\,da\to0 .
\]

This forces \(f=0\).
For completeness suppose otherwise and divide it by a constant to make its supremum at most one.
Take \(s_0=x+iy\) with \(f(s_0)\ne0\).
For \(0<\epsilon<y/2\) compose with the disk map
\[
                   z\longmapsto x+i\epsilon+i(y-\epsilon)
                                       \frac{1+z}{1-z} .
\]
The mean of minus the logarithm of the modulus on every circle about zero within the disk avoiding zeros on that circle is at most \(-\log|f(s_0)|\).
Indeed factor out the finitely many zeros inside, use the harmonic mean-value formula on the zero-free part and use that the mean of \(\log|z-a|\) on \(|z|=\rho>|a|\) is \(\log\rho\) by the power series.
Let the radii increase to one.
Since the integrands are nonnegative, Fatou's lemma and the change of variables on the boundary give
\[
    \int_{\mathbb R}-\log|f(t+i\epsilon)|
                  \frac{y-\epsilon}{\pi((t-x)^2+(y-\epsilon)^2)}\,dt
                         \le-\log|f(s_0)|.
\]
The boundary map has real part \(x-(y-\epsilon)\cot(\theta/2)\), giving the displayed weight.
It is bounded below uniformly in \(\epsilon\) on each fixed bounded interval.
On a bounded subset of \(B\) of positive Lebesgue measure where \(g\) is bounded below by a positive constant, the squared moduli tend to zero in \(L^1\).
Along a subsequence they tend to zero almost everywhere there, contradicting the logarithmic bound by Fatou's lemma.
This proves the assertion and hence \(\det M(s)=0\), since \(d\) has no zeros.

### Annihilators and finite systems

All full minors of (8) now vanish on the upper half-plane and hence on the exterior of a sufficiently large disk by analytic continuation.
For small nonzero \(z\), putting \(s=1/z\) and rescaling columns gives vanishing of the full minors of
\[
             Q_b b (1-zT)^{-1}[zXJ,-J].
\]
The map is holomorphic near zero, and the [maximal minor argument of v3](Yin_C_A0394_v3.md#holomorphic-relations-from-a-finite-rank-commutator) gives a pair of holomorphic germs \(v(z),w(z)\) with nonzero joint value at zero for which
\[
                b(1-zT)^{-1}(zXJv(z)-Jw(z))
\]
lies in the fixed finite-dimensional complement of the range of \(Q_b\).
Only the vanishing of the minors is needed for this step.
The [right translation argument of v3](Yin_C_A0394_v3.md#right-translations-force-all-holomorphic-pairs) then applies without change.
In detail, if a pair gives an image in a finite-dimensional space, calling the vector before \(b\) above \(f(z)\), the pair
\[
                (\mathbf 1_{\{g=1\}}v+f_g,\ z(X^*f)_g)
\]
has the same finite-dimensional image property for every \(g\), with the space allowed to change.
The first- and second-order coefficients at the two sets of letters and their ordered differences give all pairs at zero by irreducibility.
The resulting holomorphic basis gives a common finite-dimensional space containing the ranges of all \(bT^jJ\), hence \(bQ(T)=0\) for a nonzero scalar polynomial \(Q\).
There are no atoms, so \(Q(T)\) has dense range and \(b=0\) on this block.

This proves (2) for the bounded rows, including the converse since \(p\le E_W\).
If \(p=0\), then \(W=0\) and there is nothing to test.
For the remaining assertions use the [regular projection and finite system argument of v3](Yin_C_A0394_v3.md#regular-closure-and-finite-systems).
Every projection over \(R_\Gamma\) has finite-rank terminal commutator by representing its range with a finite system and passing first to the kernel and then to the range projection of a coordinate image.
The initial support of a regular row is such a projection, with the same kernel as the row.
This gives (2) for arbitrary affiliated rows over the regular closure.
If a regular projection \(q\) dominates the left support of \(Dp\), apply (2) to \((1-q)D\).
It follows that \(q\) dominates the left support of \(D E_W\), which itself is regular and dominates that of \(Dp\).
Taking \(D=I\) gives the membership assertion.
For a finite homogeneous group-ring system, its affiliated coordinate image is the module of its regular range projection and the closure of its Hilbert coordinate image is the range of that same projection.
Containment of the corresponding range of \(p\) therefore implies containment for \(E_W\), with dimension at least \(\dim W\).

### Source and scope

This investigation for Yin on 2026-12-12 UTC concerns the [strong Atiyah question](../tasks/Yin_T_A0001_v1.md#contract) and [the deletion question](../tasks/Yin_T_A0003_v3.md#contract).
The strict rank input gives a lower bound only on the indicated isotropic subspaces.
The estimate of spectral mass uses that lower bound at a limiting subspace and needs no uniform choice of the weights across all subspaces.
Absolute continuity allows the use of full resolvents in (8) even without a spectral gap.
It does not assume boundary continuity of the Cauchy transforms.
Searches for absolute continuity of free convolutions, estimates for free unitary pencils and boundary uniqueness of Cauchy transforms suggested comparisons only.
The interval and Poisson approximations and the logarithmic mean inequality used here are derived directly.
For related elementary arguments see the [Poisson approximation in the Voi98 inspection](../audits/literature/Voi98/Yin_U002.md#proposition-35-scalar-hilbert-transform-realization) and the [one-variable polynomial case of Jensen's formula](../audits/literature/Den09/Yin_U001.md).
No full regularity assertion for the ambient division closure or general integrality conclusion follows.

## Assessment history

### Decision borel-bands

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:44 |
| status | open |
| reason | The argument for absolute continuity and the extension to all Borel spectral projections, including the strict rank input, await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Absolute continuity, the interval estimate away from zero, all Borel spectral sets, both classes of rows and the finite-system conclusions. |
| argument | [Argument](#argument) | Equations (1)–(9), the strict isotropic inequality, limiting subspace, resolvent minors without a gap and use of the holomorphic relations. |
| dependency | [Constant shifts and terminal commutators](Yin_C_A0394_v3.md#decision-reviewed-regular-band-annihilators) | Fourth moments, two-kernel inequality, no atom at zero, commutator formula, maximal minors, right translations and regular projection arguments. |
| dependency | [Strict free-generator bound](Yin_C_A0397_v1.md#decision-strict-free-rank) | Inequality (3) there with one free letter, applied to all nonzero subspaces of an isotropic constant space. |

### Decision reviewed-borel-bands

| Field | Value |
| --- | --- |
| date | 2026-12-12T21:05 |
| status | proved |
| reason | I accept the proof of absolute continuity and the extension to all Borel sets. The local density bound is away from zero, where the absence of an atom already suffices for absolute continuity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Absolute continuity, the interval estimate away from zero, all Borel spectral sets, both classes of rows and the finite-system conclusions. |
| argument | [Argument](#argument) | Equations (1)–(9), the strict isotropic inequality, limiting subspace, resolvent minors without a gap and use of the holomorphic relations. |
| dependency | [Constant shifts and terminal commutators](Yin_C_A0394_v3.md#decision-reviewed-regular-band-annihilators) | Fourth moments, two-kernel inequality, no atom at zero, commutator formula, maximal minors, right translations and regular projection arguments. |
| dependency | [Strict free-generator bound](Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Inequality (3) there with one free letter, applied to all nonzero subspaces of an isotropic constant space. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0336_v5.md#whole-proof-finding) | All hypotheses, the strict isotropic inequality and lower bound, the interval and full resolvent arguments, both kinds of rows and the finite systems. |

## Current assessment

[Selected decision](#decision-reviewed-borel-bands)
