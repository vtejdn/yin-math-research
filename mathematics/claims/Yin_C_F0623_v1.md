---
author: Yin
---

# A logarithmic cutoff independent of the nullity of the denominator

<a id="target"></a>
<a id="statement"></a>
## Logarithmic cutoff for the middle inverse

Take the [independent Hermitian arrays](Yin_C_F0592_v1.md#statement) under (L-off) and (D-trunc) with any coupling of sizes.
Use the [middle inverse](Yin_C_F0621_v1.md#border) of the affine realization
\[
  M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad R=D-CQ^\dagger B
\]
with fixed channel orders \(m,q\), \(p=m+q\) and \(Q(s)\) injective at the free standard semicirculars.
Assume here that \(M_z\) is [strictly expanding](Yin_C_F0424_v1.md#statement) away from finitely many levels, with active noise.
Write \(J\) for injection of the last \(q\) outputs and \(P\) for extraction of the last \(q\) inputs.
For a source \(f\) take the middle component \(c=G_z f\) of any solution of
\[
 H x=\begin{pmatrix}Q^*&0&0\\ -J&M_z&0\\0&-P&Q^*\end{pmatrix}
          \begin{pmatrix}r\\ c\\ u\end{pmatrix}
     =\begin{pmatrix}0\\f\\0\end{pmatrix}.                              \tag{1}
\]
The kernel and cokernel of \(Q\) are \(K,L\), of dimension \(k=o(n)\) almost surely by [rank convergence](Yin_C_F0477_v1.md#arrays).
The first and last equations mean \(r\in L,\ Pc\perp K\).
Eliminating \(Pc\) in the projected middle equation gives the invertible Schur complement \(R-z\) for almost every \(z\).
Thus \(c\) is unique, and using the adjoint equations gives \(G_z^*\) with the roles of \(K,L\) exchanged.
There is no border in (1).

Let \(T\) be the omitted set specified below and let \(\mathcal K,\mathcal L\subset\mathbb C^n\) be the sums of the individual physical channel images of \(K,L\).
Use the level-independent spaces
\[
  X=(\mathbb C^T+\mathcal L)^p,\qquad
  Y=(\mathbb C^T+\mathcal K)^p,\qquad
  Z_z=\pi_{X^\perp}G_z|_{Y^\perp}.
\]
For [the comparison (3)](Yin_C_F0621_v1.md#statement) one must also include \(P^*K\) in \(X\) and \(JL\) in \(Y\).
Make that final enlargement only after proving the upper estimates with the displayed spaces.
This can only decrease each singular value.
Write \(h=\lceil400p^2\log n\rceil\).
Suppose \(M_z\) is inequivalent to a constant tuple under two invertible channel changes over \(\mathbb C(z)\), common to its coefficients.
For some fixed \(C_0\), almost surely on every regular compact set outside area tending to zero,
\[
   \frac1n\sum_{C_0\log n<d\le h+k}\log^+s_d^\downarrow(Z_z)
                      \longrightarrow0                                  \tag{2}
\]
uniformly on the retained levels, with decreasing singular order and zero padding.
One can use any given almost surely sublinear upper cutoff after adapting the deterministic schedule in the [choice of source dimension](#certificates).
More precisely we prove the [pointwise bound (22)](#deletion) on the retained levels, including the index \(\lceil C_0\log n\rceil+2\) by this enlargement.
The row estimate (4), the observation (10) on the final quotient and the uniform visibility (13) with its stated frame assumptions are included.
The regular compact sets exclude the finite exceptional sets for the fixed algebraic and observation constructions below.
By [the ordinary tail and prescribed minor comparison](Yin_C_F0621_v1.md#statement) and the [centered area bounds](Yin_C_F0508_v1.md#algebraic), (2) leaves the oscillation of only \(O(\log n)\) positive inverse logarithms to test.
Indeed use the larger of \(h+k\) and \(\lceil C_0\log n\rceil\) in that comparison and remove the excess in area measure.
Both choices of the inverse sum have the centered exponential bounds there, so [the norm criterion](Yin_C_F0506_v1.md#limit) upgrades the centered difference to every finite local power.

The [constant case](Yin_C_F0621_v1.md#constant) already gives weak convergence.
In what follows assume inequivalence to a constant tuple.
This reduction leaves the first logarithmically many terms open in the [Moore–Penrose array problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

<a id="argument"></a>
<a id="row"></a>
## A restored row with arbitrarily large additional columns

Here is a useful variant of the [exterior power estimate](Yin_C_F0399_v1.md#exterior).
Let \(D_0\) be a fixed positive integer and let \(E\) be a finite-dimensional Hilbert space of any dimension.
For a good row \(i\) in the sense of the [linear concentration estimate (6)](Yin_C_F0398_v1.md#proof), put
\[
     A=A_*+\sum_{j,l} W_{j,il} A_{jl},\qquad
     A_*, A_{jl}:\mathbb C^{D_0}\rightarrow E.
\]
Use any sublist of fresh strict off-diagonal entries and freeze all other data.
Let \(\lambda\) be a nonzero complex linear functional on the domain.
Assume for every \(a\) with \(\lambda(a)=1\) and every \(F\subset E\) of dimension at most \(D_0\) that
\[
   \#\{l:\max_j\|\pi_{F^\perp} A_{jl}a\|\ge b\}\ge\beta n               \tag{3}
\]
for some \(b>0\) and fixed \(\beta>0\).
Then for any prescribed \(\delta>0\),
\[
 \mathbb P\{\exists a:\ \lambda(a)=1,\ \|A a\|\le u\}\le\delta            \tag{4}
\]
for all sufficiently large \(n\) and sufficiently small \(u/b\).
There is no bound on \(A_{jl}\), the translation, the other components of \(a\), or their sizes relative to \(b\).
One can conjugate the fresh entries.

To prove this choose \(m_0\) disjoint random groups of \(\lfloor\beta n/(4m_0)\rfloor\) sites uniformly without replacement, independently of the row.
Take \(m_0\) larger than the maximum number of deleted coordinates in [the Boolean derivative estimate (1)](Yin_C_F0570_v1.md#statement) with no quadratic forms, at most \(D_0^2\) linear forms, no initial deletions and degree at most \(D_0\).
Resample all the entries in each group with independent copies.
If the probability in (4) is \(p_0\), all corners succeed with probability at least \(p_0^{2^{m_0}}\) by the repeated Cauchy–Schwarz argument of the exterior estimate.

Fix \(e\) with \(\lambda(e)=1\) and a basis of \(\ker\lambda\).
Take the largest rank \(r_0\) of the nuisance images of this basis over the corners.
Choose \(r_0\) basis columns \(e_1,\ldots,e_{r_0}\) and orient the cube at a corner \(A^0\) maximizing the volume
\[
              V=\|A^0e_1\wedge\cdots\wedge A^0e_{r_0}\|
\]
among these choices and corners, taking \(V=1\) at rank zero.
Write \(A(y)=A^0+\sum y_j\Delta_j\) in this orientation.
On the whole successful cube the volume with the extra first column \(A(y)e\) is at most \(uV\).
Indeed if the selected columns are dependent the volume vanishes, and otherwise they span all nuisance columns there.

At the base replace \(e\) by the unique \(a=e+\sum t_j e_j\) for which \(A^0 a\) is orthogonal to the selected images.
The corresponding exterior polynomial is unchanged at every \(y\).
Use the scalar determinant given by the \(r_0\) orthonormal rows along the selected image span and one unit row \(v^*\) annihilating the whole range of \(A^0\).
Its derivative at zero in coordinate \(j\) has modulus
\[
                              V\,|v^*\Delta_j a| .
\]
This follows by expanding in the row zero at the base, since the base first column vanishes on all the other rows.
One can choose \(v\) simultaneously detecting every nonzero vector \(\pi_{(\operatorname{ran}A^0)^\perp}\Delta_j a\) up to a fixed factor depending only on \(m_0\).
For instance on the span of those vectors take a standard complex Gaussian, use a union bound on its scalar lower tails and Markov on its squared norm, then normalize.
If all vectors vanish there is nothing to choose.
The scalar determinant is a polynomial of degree at most \(D_0\) in at most \(D_0^2\) linear forms with constants.
The Boolean derivative estimate gives at least one group with
\[
              \|\pi_{(\operatorname{ran}A^0)^\perp}\Delta_j a\|
                                  \le C_{D_0,m_0}u .                  \tag{5}
\]
No derivative of a selected vector or basis is taken.

Union over the finitely many orientations, column lists, ranks and groups.
For a specified choice the base has the original row law independently of the grouping.
Define \(a\) by the indicated orthogonalization on that base alone whenever the specified columns are independent.
Conditionally on the base, the indicated group contains a fixed positive fraction of the sites in (3) except with probability \(o(1)\), by the variance of sampling without replacement.
One color supplies a fixed positive fraction among those.
The unused copies on the group are fresh, and the old values give only a translation.
The [Gaussian scalar test for vector sums](Yin_C_F0399_v1.md#exterior) makes the probability of (5) as small as desired with \(u/b\) small and \(n\) large.
The union and the cube lower bound prove (4).

<a id="certificates"></a>
## Independent sources and equations for the orthogonal projections

Choose deterministic integers \(s_n=o(n)\), with \(s_n/\log n\rightarrow\infty\), dominating \(k+h\) by a factor tending to infinity almost surely.
Such a schedule follows by deterministic stages on the almost sure tail suprema of \((k+h)/n\).
One can include any other given almost surely sublinear cutoff.
Use the [ordinary sites](Yin_C_F0502_v1.md#ordinary) for the original arrays, starting the omissions with the first \(s_n\) sites and the large diagonal sites.
The prescribed interval fits at each fixed stage after starting that stage sufficiently late.
In particular \(T\) does not use either of the two matrices of sources below.
Write \(O=T^c\) and \(A_{\rm res}\) for the deterministic reserved interval in that construction.

Take independent matrices \(S_0,T_0\) of size \(pn\)-by-\(s_n\), each with independent complex Gaussian entries of absolute second moment \(1/n\) on \(O\) and zero rows on \(T\).
The unmasked variables are independent of all original arrays.
Let \(S\) be \(S_0\) restricted isometrically on its domain to \(\ker(\pi_Y S_0)\), and let \(T_1\) be \(T_0\) restricted to \(\ker(\pi_X T_0)\), using orthonormal coordinates in the two kernels.
Conditionally on the arrays these matrices have independent Gaussian columns in \(Y^\perp,X^\perp\) respectively with the same variance, independently of one another, conditional also on the two restrictions.
Indeed each determining projection is independent of the complementary Gaussian coordinates on \(O\).
Each width is at least \(s_n-pq k\), since the rows on \(T\) vanish.

Use the rectangular matrix
\[
                            B_z=T_1^*G_z S .
\]
At any fixed regular level with \(G_z\) defined, except with conditional probability \(C e^{-c s_n}\), when \(pq k\le s_n/4\),
\[
            s_d^\downarrow(B_z)\ge c(s_n/n)\,s_d^\downarrow(Z_z)
                                      \quad(1\le d\le c_1 s_n)          \tag{6}
\]
for a sufficiently small fixed \(c_1>0\).
Indeed project \(S\) onto the leading \(\lfloor c_1s_n\rfloor\) right singular directions of \(Z_z\).
This Gaussian matrix has least row stretch at least \(c\sqrt{s_n/n}\).
Then apply the same bound to \(T_1^*\) on the leading left singular directions of \(Z_z S\), conditionally on \(S\).
Restriction to the first \(d\) directions in each test and the variational principle give (6), since \(T_1^*G_z S=T_1^*Z_z S\).
For the Gaussian bound, the squared stretch of each fixed unit row after multiplying by \(n\) is a sum of at least \(3s_n/4\) and at most \(s_n\) independent mean-one exponentials.
Exponential Markov puts it between \(s_n/4\) and \(3s_n\) except with probability \(2e^{-c s_n}\).
Apply the bound on a \(1/16\)-net of at most \(33^{2c_1 s_n}\) vectors and extend first the upper then the lower bound.
The same upper argument on the full sources, using a fixed larger upper threshold, gives \(\|S_0\|+\|T_0\|\le C\) with exponentially small failure.

The following equations avoid conditioning the fresh rows on the kernels used in (6).
Put \(b_0=pq\) and let \(Q_b\) denote \(b_0\) copies of \(Q\).
Let \(\mathcal D\) map \(b_0\) vectors \(w_{ab}\) of \(q\) channels to \(p\) channels by
\[
                 (\mathcal D w)_a=\sum_{b=1}^q (w_{ab})_b .
\]
Then \(\mathcal D(\ker Q_b^*)=\mathcal L^p\) and \(\mathcal D(\ker Q_b)=\mathcal K^p\).
Use the affine pencil
\[
       \mathcal H=H\oplus Q_b^*\oplus Q_b^*,\qquad
       \mathcal H=\mathcal H_0+\sum_{j>0}\mathcal H_j W_j
\]
where the second notation suppresses tensor factors.
Write \(D_0\) for its fixed channel order.
Take right and left columns with the indicated components, satisfying
\[
 \begin{aligned}
 \mathcal H\,\mathbf x
   &=((0,S_0 a,0),\,0,\,\mathcal D^* S_0 a),
        &\mathbf x&=((r,c,u),w,\xi),\\
 \mathcal H^*\,\mathbf y
   &=((0,T_0 b,0),\,\mathcal D^* T_0 b,\,0),
        &\mathbf y&=((r',c',u'),\zeta,\widetilde w).
 \end{aligned}                                                        \tag{7}
\]
The right equation on \(\xi\) is solvable precisely when \(S_0 a\perp\mathcal K^p\), since \(\operatorname{ran}Q_b^*=(\ker Q_b)^\perp\).
The left equation on \(\zeta\) similarly enforces \(T_0 b\perp\mathcal L^p\).
The right \(w\) can be chosen to realize
\[
                    \|T_0^*(c+\mathcal D w)\|=\|T_1^*c\|.
\]
Indeed minimize over \(T_0^*\mathcal L^p\), whose orthogonal complement is exactly the restricted domain defining \(T_1\).
Similarly choose \(\widetilde w\) to give \(\|S_0^*(c'+\mathcal D\widetilde w)\|=\|S^*c'\|\).
These choices can all be made linear in their data.

Consequently \(s_d^\downarrow(B_z)>e^t\) gives \(d\) columns on each side of (7) for which the coefficient matrices of \(a,b\) have operator norms at most \(e^{-t}\), and
\[
              T_1^*c,\quad T_0^*(c+\mathcal D w),\quad
              S^*c',\quad S_0^*(c'+\mathcal D\widetilde w)             \tag{8}
\]
are isometries.
Use the right and left singular vectors divided by their singular values for the two sources, including their isometric embeddings.
No norm bound on the columns of (7) is required.
The larger systems cost a fixed number of dimensions whenever one more site is set to zero.
They retain all channels of the two outer pencils, even though no norm bound on their inverse is available.
Both uses of the spaces \(X,Y\) here matter.
The images of \(r,u'\) will also be killed when testing visibility of the two frames.

<a id="active"></a>
## Which observations detect the middle channel

This part gives the algebraic reason for using a nonconstant strict block.
Write \(F=\mathbb C(z)\), and use the transpose for the formal left system, conjugating the numerical vectors when applying that system.
For every prescribed middle input column \(v_c\) over \(F\) there is a lift
\[
                  v=((0,v_c,v_u),0,0)                                 \tag{9}
\]
with the following property.
Take a scalar row \(\rho\) of length \(D_0\) and apply the [minimal row pair](Yin_C_F0622_v1.md#argument) to \(D_0\) copies of \(\mathcal H\) with the fixed trace observation.
On an actual column \(\mathbf x\) insert the copies \(\rho_l\mathbf x\), so the observation is \(\rho\mathbf x\).
Let \(Y_*\) denote the input coordinates of the resulting minimal system after repeatedly removing its common noise kernel as in [the quotient construction](Yin_C_F0622_v1.md#reconstruct).
The following \(p\)-vector is a bounded channel image of \(Y_*\) on regular compact sets,
\[
                         \rho(v)\big(c+E_r r\big),                       \tag{10}
\]
where \(E_r\) is a fixed channel map over \(F\).
The map from \(Y_*\) is independent of \(\rho,\mathbf x\).
The transpose assertion has a lift \(w_*=((w_r,w_c,0),0,0)\), the middle component \(c'\) and the auxiliary \(u'\) in place of \(r\), with the adjoint convention after conjugation.

Here are details establishing (10).
Take one fixed complex substitution \(U_j\) of order \(a_0\), \(U_0=I\), invertible for all diagonal blocks of \(\mathcal H\) over \(F\), by [generic invertibility](Yin_C_F0418_v6.md#generic).
Write \(U=\sum_j\mathcal H_j\otimes U_j\).
Use the algebra generated over \(F\) by
\[
                       U^{-1}(\mathcal H_j\otimes E_{ab})               \tag{11}
\]
for all matrix units, including \(j=0\).
It contains \(I\otimes E\) for every \(E\), by replacing the matrix unit in the \(j\)-th summand by \(U_j E\) and summing.
The [amplified flag test](Yin_C_F0424_v1.md#flag) makes the middle action irreducible even over an algebraic closure, and likewise on the simple diagonal factors of \(Q^*\), which can be chosen over \(\mathbb C\).
Indeed the constant tuple can be split by equal dimension subspaces over \(\mathbb C\) and the resulting full matrix algebras remain full by extension.

No one of the constant simple actions is isomorphic to the middle action.
An intertwiner must be a channel matrix tensored with \(I\), by the common \(I\otimes E\) above.
The corresponding output map obtained by multiplying by the two substitutions, one inversely, intertwines every pair of coefficient matrices tensored with every matrix unit.
It too is a channel matrix tensored with \(I\), since the joint coefficient images span and thus the output map commutes with every \(I\otimes E\) on a spanning set.
This would give equivalence to a constant tuple, excluded here.
Even equivalence over an algebraic closure would give it over \(F\), by solving the linear system and taking a point of nonzero determinant in the infinite field.

It follows that one can prescribe any matrix on the middle and zero on every constant simple diagonal block at once.
Use the [simultaneous density argument](Yin_C_F0490_v1.md#density) on one representative per simple type over the algebraic closure, using bases of these finite-dimensional spaces.
The endomorphisms are scalar by taking an eigenvalue, and the zero intertwiner condition was just checked.
The prescription descends to \(F\) by linear elimination on a finite list of words.
Moreover one can achieve identity on the middle with zero on the constant factors by an element \(A_1\) which is a sum of words ending on the right in a generator with \(j>0\).
Indeed the corresponding noise matrices in (11) have zero common kernel on the middle by [strict expansion](Yin_C_F0424_v1.md#pairs).
Write identity there as a sum of left multiples of those matrices and realize each left multiplier by the simultaneous prescription.

A high power \(A\) of \(A_1\) has zero on each whole constant block by nilpotence on their flags.
It has the form \(\iota\pi\), zero on the two additional summands, with
\[
               \iota=\begin{pmatrix}0\\I\\F_u\end{pmatrix},\qquad
               \pi=(F_r,I,0),\qquad \pi\iota=I .
\]
Indeed after killing the diagonal constant blocks, squaring once more replaces the lower left block by the product of the other two off-diagonal blocks.
The power can be chosen arbitrarily high.
Consequently \(A B A=\iota B_{\rm mid}\pi\) gives any desired middle matrix \(B_{\rm mid}\), with arbitrarily many noise generators in every word.

To check the repeated quotient in (10), tensor the two equal row spaces of the trace construction with the auxiliary row space of order \(a_0\).
The output row space is the input row space multiplied by \(U^{-1}\), using copies, by the inclusion and equality of dimensions.
Thus the input row space is stable under (11).
After passing to the quotient by the common noise kernel its new input row space is exactly the span of the old one multiplied by the generators with \(j>0\).
This is the annihilator of that kernel because those rows span the row spaces of the induced noise matrices.
It remains stable under all generators by the same equal-pair argument, or by observing that the removed kernel is preserved by (11) on the quotient representation.
Indeed the noise generators kill it and \(U\) acts there through the drift alone.
Repeating shows that words containing at least the number of removal steps in noise generators land in the final row space.
This number is at most \(D_0^2\).

Take the trace row in one auxiliary coordinate, say the first, multiply on the right by \(A B A\) on each copy and use the first auxiliary input coordinate.
Choose \(B_{\rm mid}\) to send a middle vector to \(v_c\otimes e_1\) multiplied by any one of its first-auxiliary-coordinate entries.
The resulting scalar on the copied input is precisely that component of (10), with \(v_u\) the first-to-first block of \(F_u\) applied to \(v_c\) and \(E_r\) the corresponding block of \(F_r\).
As the row is fixed over \(F\), its coordinates in the final row space are bounded on regular compact sets after excluding finitely many levels.
This proves (10).

Choose an active \(j_*\) and fixed \(v_c,w_c\) with \(w_c^{\mathsf T} M_{j_*}v_c\ne0\), where \(M_j\) denotes the noise coefficient of \(M_z\).
The two lifts have the important pairing
\[
              w_*^{\mathsf T}\mathcal H_{j_*}v
                       =w_c^{\mathsf T} M_{j_*}v_c\ne0 .               \tag{12}
\]
Only these two lifts will be used.

<a id="spread"></a>
## Visibility with no bound on the auxiliary components

Use (7) and (8) on any restriction of their right or left column spaces to \(d'\ge d/2\) orthonormal combinations.
For the right columns \(\mathbf x\) and every row \(\rho\), the estimate needed is
\[
  \#\{l\in O\setminus A_{\rm res}:
            \|\rho\mathbf x_l\|\ge e^{-t/4}|\rho(v)|\}\ge\beta n .        \tag{13}
\]
Here \(\mathbf x_l\) has all channels and \(d'\) columns.
Use the same estimate for \(\overline{\mathbf y}\) with \(w_*\).
On each regular compact set one can take \(\beta>0\) fixed, for example \(1/4\), and
\[
         t=t_d=C\log(e n/d)+C'_n\log^+(C m_n/d)+C'' ,
         \qquad C'_n m_n/n\rightarrow0,                                \tag{14}
\]
where \(m_n\) is the small-set threshold of the ordinary site construction.
The estimates are simultaneous outside summably small failures.
The constants can be increased at will, with \(C'_n\) a fixed multiple of \(1+c_\sigma^{-1}\) in that construction.
All exterior tests in this section are made on the full sample before any deletion.

First extend [the two-range estimate (4)](Yin_C_F0502_v1.md#ordinary) to allow any additional linear combination of the individual physical columns of \(S_0,T_0\) in its output.
One can also use their conjugates in the conjugated equations.
At a fixed stage let the reserved fraction be \(\sigma\), the threshold \(m_n=\lfloor\theta n\rfloor\) and the upper range endpoint \(\lfloor\xi_* n\rfloor\).
For a test set \(E\subset O\), \(l\le |E|\le4l\), put \(F_1=T\cup E\) and \(I=U_l\setminus F_1\) in the notation of that estimate.
Thus \(U_l=A_{\rm res}\) for \(l\le m_n\) and otherwise \(U_l=[n]\).
Condition on the original arrays.
With \(N\) the horizontal concatenation of the zero-diagonal inputs restricted to rows \(I\) and columns \(F_1^c\), put \(P_I=(I_I+NN^*)^{-1/2}\).
Here \(I_I\) denotes the identity on the indicated rows.
For any prescribed output \(h_1\) on \(I\),
\[
              \min_y(\|y\|^2+\|Ny+h_1\|^2)=\|P_I h_1\|^2
\]
by singular decomposition.
Use this for the output from columns on \(F_1\), first alone and then with Gaussian columns.

In detail, let \(\mathcal E\) be the span after multiplication by \(P_I\) of those original columns on \(F_1\).
Its dimension is at most \(g |F_1|\), with \(g\) the number of input colors.
Take \(\xi_*\) sufficiently small absolutely in terms of \(g\) and \(\theta\) sufficiently small in terms of \(\sigma,g\), so this is at most \(|I|/8\).
All but at most \(|I|/8\) singular values of \(P_I\) are bounded below by an absolute positive constant depending on \(g\).
Indeed the [input singular count above 3](Yin_C_F0399_v1.md#proof) for each zero-diagonal matrix gives that property after discarding its high singular ranges, simultaneously for these restrictions at the fixed fractions.
The schedules can be slowed accordingly.
Thus \(\pi_{\mathcal E^\perp}P_I\) has at least \(|I|/2\) singular values above a fixed positive constant.
For the Gaussian matrix \(G_I\) formed by the \(2ps_n\) auxiliary columns on these rows the same net argument as for (6) gives
\[
       s_{\min}(\pi_{\mathcal E^\perp} P_I G_I)\ge c\sqrt{|I|/n},
       \qquad \|P_I G_I\|\le C\sqrt{|I|/n}
\]
except with probability \(C e^{-c'|I|}\).
Constants in these bounds are independent of the two shrinking fractions.
For the first range the log count of sets is \(O(\theta\log(1/\theta)n)\) and \(|I|\ge\sigma n/2\).
For the second it is \(O(\xi_*\log(1/\xi_*)n)\) and \(|I|\ge n/2\).
Shrinking the fixed fractions as needed pays for both counts.
There is no union over \(T\), which is already fixed.
The inequalities show that adding \(P_I G_I h\) to a vector in \(\mathcal E\) can reduce its norm only by a fixed factor.
In fact the complementary projection bounds \(\|P_I G_I h\|\) by a constant times the norm of the sum, so use the triangle inequality.
Apply the minimum formula and then the original exterior estimate to a minimizing tail without Gaussian columns.
This preserves the stated two ranges up to the fixed factor.
The argument applies to several columns by summing squared norms.
As in the original construction, choose the fixed stages late enough to make all required failures summable.

Apply this enlarged exterior estimate to the vectors \(Y_*\) in (10), defined on \(O\) from all \(d'\) columns.
They satisfy the final quotient equations with right sides in the physical column space of the extra Gaussian matrices plus \(\sum_j\operatorname{ran}W_{j,O,T}\), taken in each channel.
This follows from (7), with the omitted site terms included.
There is no small residual and no bound on the coefficients of these columns.
The final noise maps have zero joint kernel by construction.
Write \(u_i\) for the decreasing site Hilbert–Schmidt norms of \(Y_*\) and \(f(l)=\sum_{i>l} u_i^2\).
Use the \(l\) largest sites for \(E\), the noise images there and on all ordinary sites for the stacked inputs, and the omitted inputs and extra columns to subtract the prescribed right sides.
The remaining output on the tested rows is just the drift and bounded site diagonals applied to \(Y_*\).
The [dimension-sensitive recurrence (7)](Yin_C_F0416_v1.md#visibility) therefore reads
\[
         f(l-1)\le(1+C_l/l) f(l),\qquad
         C_l\le C(1+c_\sigma^{-1})\ \ (l\le m_n),\quad C_l\le C\ \ (l>m_n)
                                                                          \tag{15}
\]
up to \(\lfloor\xi_* n\rfloor\).
All bounds use only the fixed regular compact set for the joint injectivity and drift constants.

For \(l_0=\lfloor d'/(2p)\rfloor\), the lower bound is
\[
                        f(l_0)\ge c\,d'|\rho(v)|^2 .                    \tag{16}
\]
Indeed take combinations of the \(d'\) columns annihilating the \(p\) coordinates in (10) at the \(l_0\) largest sites.
There remain at least \(d'/2\) orthonormal combinations.
By (8), applying \(T_1^*\) to the \(p\) coordinates in (10) has stretch \(|\rho(v)|\), since \(E_r r\in\mathcal L^p\) and the sources vanish on \(T\).
The norm of \(T_1\) is bounded.
Sum the resulting squared lower bounds on the retained sites, using (10).
The same reasoning uses \(S^*\) and \(u'\in K\) for the left columns.
Iteration of (15) or monotonicity now gives
\[
 f(\lfloor\xi_* n\rfloor)
    \ge c\, d'|\rho(v)|^2
       \exp\{-C_2\log(e n/d)-C_{2,n}\log^+(C_2m_n/d)\},                \tag{17}
\]
where \(C_{2,n}\le C_2(1+c_\sigma^{-1})\).

For the upper test, use the [finite equations for a minimal row pair](Yin_C_F0622_v1.md#argument), with the trace on \(D_0\) copies as above.
Use **the vector estimate (2)** of the [two-type test](Yin_C_F0494_v1.md#statement) with the [free omitted columns](Yin_C_F0495_v1.md#omissions).
There is no need to estimate the inverse rows in that test.
The Gaussian source columns are allowed omitted columns.
In the omitted-column proof take the vector exclusion before the step deriving the inverse bound by Gaussian draws.
Indeed for each of the \(2p\) groups one may take the Gaussian entries on \(O\) from the first \(s_n\) columns of an extra independent normalized GUE array, because these first sites lie in \(T\).
The auxiliary colors have zero coefficients on the retained sites and unrestricted omitted input columns.
Equivalently the [cap and dimension argument for the omitted columns](Yin_C_F0495_v1.md#omissions) adds \(O(s_n)\) independent old column variables.
The estimate is simultaneous over all the admissible row sets.
The number of auxiliary colors is fixed.
For the transpose use conjugated inputs and the conjugate column spaces.

For precision, take any set \(J_0\subset O\) of \(\lfloor n/3\rfloor\) sites.
On one combination of columns, if the final quotient vector \(Y_* h\) has norm above \(a>0\) at at least \(\xi_* n/16\) sites, then
\[
          \|(\rho\mathbf x h)_{J_0}\|\ge c a\sqrt n .                    \tag{18}
\]
In fact the evaluated finite equations have first output zero after the free omitted columns, and observed output bounded by a fixed multiple of the left side by [the evaluation maps](Yin_C_F0495_v1.md#lift).
The finite input off \(J_0\) is projected off its common noise kernel.
It still determines \(Y_* h\) by bounded maps, since restriction to the finite noise row span gives the first rational quotient and the later quotients factor through it, as in [the quotient construction](Yin_C_F0622_v1.md#reconstruct).
Thus the vector test at the indicated fixed site fraction gives (18).

If (13) fails with \(\rho(v)\ne0\), take \(J_0\) among the small sites.
The squared Hilbert–Schmidt norm of the observation on \(J_0\) is at most \(n e^{-t/2}|\rho(v)|^2\).
Consequently fewer than \(\lfloor\xi_* n\rfloor\) site blocks of \(Y_*\) have Hilbert–Schmidt norm above \(C_3 e^{-t/4}|\rho(v)|\) for sufficiently large fixed \(C_3\).
To see this take a standard complex Gaussian column \(h\) of length \(d'\).
On each of the indicated large sites the vector norm exceeds half that threshold with probability at least \(9/32\) by the second moment bound on its squared norm.
The expected count then gives a fixed positive probability of at least \(\xi_* n/16\) such sites.
Markov bounds the squared observation by a fixed multiple of its expectation on some such realization.
This contradicts (18) for large \(C_3\).
Thus \(f(\lfloor\xi_*n\rfloor)\le n C_3^2 e^{-t/2}|\rho(v)|^2\), impossible by (17) after increasing the constants in (14).
This proves (13), including the transpose by the same reasoning.

<a id="deletion"></a>
## Reverse restoration for the Gaussian source matrix

Use [reverse restoration](Yin_C_F0416_v1.md#deletion), with (4) in place of its least stretch test.
Fix a regular level, \(C_0\log n<d\le c_1 s_n\), \(t=t_d\), and set \(b_t=e^{-t/4}\).
Suppose (7) and (8) hold on \(d\) columns, together with the coefficient bounds following (7).
For the moment require also \(\epsilon\|\mathbf x\|\le1\) for the right frame, with \(\epsilon>0\) deterministic.
We will remove this requirement below.

Reveal the original diagonals, entries meeting \(A_{\rm res}\) and then \(T\), and the independent source data.
Do not reveal the kernel projections or the choices of sources in the two restricted domains.
Choose an ordered list of \(\lfloor d/(4D_0)\rfloor\) good ordinary sites off \(A_{\rm res}\).
At each step impose vanishing on all previous sites of the whole left vector \(\mathbf y\).
The remaining width is at least \(d/2\).
By (12) and (13) on this left frame, there are at least \(\beta n/2\) choices of the next good site \(i\) with a unit combination satisfying
\[
           |\mathbf y_i^*\mathcal H_{j_*} v|\ge c b_t .                 \tag{19}
\]
Indeed use the transpose observation \((\mathcal H_{j_*}v)^{\mathsf T}\), and discard the \(o(n)\) rows failing the scalar concentration prerequisite.
The previous sites already have zero observations.

For a prescribed list prefix including \(i\), let \(I\) be its complement in \([n]\).
Use as test space the pairs \((\mathbf x_I,a)\) satisfying the right equations (7) on the principal restriction \(I,I\), with the original \(S_{0,I}\) on \(I\).
Use the norm
\[
 \left(e^{2t}\|a\|^2+
       \|T_{0,I}^*(c_I+\mathcal D w_I)\|^2+
       \epsilon^2\|\mathbf x_I\|^2\right)^{1/2}.                        \tag{20}
\]
The space and this norm are known before restoring \(i\).
The components of \(\mathbf x_I\) are unrestricted except for the given equations.
In particular no inverse of a deleted pencil, nor its nullity, occurs in this test.

Subtract the right equation multiplied by \(\mathbf y_I^*\) from the full left equation tested on \(\mathbf x_I\) extended by zero.
Using vanishing on the earlier deleted sites gives
\[
 \begin{split}
 \mathbf y_i^*\mathcal H_{i,I}\mathbf x_I
       -(c'_i+\mathcal D\widetilde w_i)^* S_{0,i}a
     &= b^* T_{0,I}^*(c_I+\mathcal D w_I)\\
     &\quad -(c'+\mathcal D\widetilde w)^* S_0 a .                       \tag{21}
 \end{split}
\]
The source coefficient \(b\) belongs to the chosen left combination.
The last term has modulus at most \(\|a\|\) by (8), and \(\|b\|\le e^{-t}\).
Thus the left side has dual norm at most \(2 e^{-t}\) on (20).
In particular the correction on \(i\) stays as a known part of the linear map tested on \(\mathbf y_i^*\).
Omitting it would require a bound on the auxiliary component \(\widetilde w_i\).

In the notation of (3) and (4), use the dual of (20) for \(E\), the variable row \(\rho\) in place of \(\mathbf y_i^*\), and
\[
           \lambda(\rho)=\rho\mathcal H_{j_*}v .
\]
Then the first term on the left of (21) involves precisely the fresh strict uppers or their conjugates on \(i\) to \(I\setminus(A_{\rm res}\cup T)\), together with terms already exposed.
For the given \(j_*\) the coefficient at \(l\) is the functional
\[
                (\mathbf x_I,a)\longmapsto\rho\mathcal H_{j_*}\mathbf x_l .
\]
The second term of the left side is fixed as a map on the rows.
Thus (19) and (21) give the event in (4) with \(u=C e^{-t}/b_t\).

To verify (3), take any subspace of the dual of dimension at most \(D_0\).
Restrict the original right frame to combinations vanishing on every site in the prefix including \(i\), and annihilated in (20) by that subspace.
These conditions cost at most \(D_0\lfloor d/(4D_0)\rfloor+D_0\) dimensions.
At least \(d/2\) remain.
Every unit combination has norm at most \(\sqrt3\) in (20), by (8), the coefficient bound and vanishing on the whole prefix.
Its restriction solves exactly the right equations of the test space.
Apply (13) with row \(\rho\mathcal H_{j_*}\) for each \(\lambda(\rho)=1\).
At each of the detected sites a unit combination realizes the lower bound \(b_t\).
The dual norm after projection is thus at least \(b_t/\sqrt3\), since the annihilator was imposed.
This proves (3) with that threshold, simultaneously for all the subspaces and rows.
It is a condition on the data before restoration, regardless of the use of original frames to imply it.

At a fixed prefix, conditional on the principal data, the probability of (3) and the event in (4) is at most \(\beta/4\) by the row estimate, increasing \(C''\) in (14) so that \(C e^{-t}/b_t^2\) is sufficiently small.
The bounds are uniform in \(\epsilon>0\).
For a prescribed list reveal the sites in reverse.
The expected number of lists passing these two tests is at most \((\beta n/4)^{\lfloor d/(4D_0)\rfloor}\).
On the supposed event with the simultaneous estimates there are at least \((\beta n/2)^{\lfloor d/(4D_0)\rfloor}\) lists.
Thus the probability of this event is bounded by \(2^{-\lfloor d/(4D_0)\rfloor}\).
This argument does not condition on the full-sample visibility event.
The frame events with the extra bound increase as \(\epsilon\downarrow0\), and every finite frame has finite norm.
Taking this limit removes the extra bound.
All the tests at one level can be written using only finite-dimensional linear equations, singular values and quantified real polynomial inequalities with deterministic bounds.
For the area statement one can use measurable choices of orthonormal bases on rank strata or the [quantifier elimination convention](Yin_C_F0583_v1.md#convention).

Choose \(C_0\) large in terms of \(D_0\) to make the probability sum over these indices \(O(n^{-12})\).
Use (6), the simultaneous estimates and Fubini, excluding the finitely many singular levels per sample.
For example integrate the preceding violation probabilities on a fixed compact set and use Markov with area threshold \(n^{-2}\), treating the simultaneous sample failures separately.
The exceptional area tends to zero almost surely.
The dimension condition for (6) and \(h+k\le c_1s_n\) hold almost surely eventually by the choice of \(s_n\), without a summability assumption on \(k\).
This gives, on the retained levels,
\[
           \log^+s_d^\downarrow(Z_z)
                      \le t_d+\log(n/s_n)+O(1)
                  \quad(C_0\log n<d\le h+k).                           \tag{22}
\]
Although the proof uses extra Gaussians, (22) itself refers only to the original sample, so its almost sure conclusion descends to that sample.
The \(\log(n/s_n)\) term is bounded by \(\log(n/d)\) in this range.
The normalized sum of \(\log(e n/d)\) over \(d\le h+k\) vanishes by integrability of \(\log(1/x)\) at zero.
The last nonconstant term in (14) costs \(O(C'_n m_n/n)=o(1)\) by the same integral.
This gives (2) and the stated extension to sublinear cutoffs.
The constants can depend on the compact set but \(C_0\) need only depend on \(D_0\).
Use a countable compact exhaustion.

## Current assessment

[Selected decision](#decision-logarithmic-reviewed)

## Assessment history

### Decision logarithmic-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:57 |
| status | open |
| reason | The estimates for the projected sources and the common observation through auxiliary equations await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Logarithmic cutoff](#statement) | Equations (2) and (22), intermediate row, quotient and visibility assertions, transfer to the centered comparison. |
| argument | [Restored row](#argument) | Whole proof, starting with a fixed functional in place of a least singular value. |
| support | [Projection equations](#certificates) | Independent sources, compression of a frame and primal and dual systems. |
| support | [Lift](#active) | Algebraic separation from constant blocks and survival of the observed row through the quotient. |
| support | [Visibility](#spread) | Both masks, enlarged exterior inequalities and quantitative observation on both systems. |
| support | [Restoration](#deletion) | Reverse exposure, dual norm with unrestricted auxiliary components, summation and area. |
| dependency | [independent Hermitian arrays](Yin_C_F0592_v1.md#statement) | Array and distribution assumptions. |
| dependency | [middle inverse](Yin_C_F0621_v1.md#border) | The restricted inverse and its equations on the original sample. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion and the channel convention. |
| dependency | [rank convergence](Yin_C_F0477_v1.md#arrays) | Almost sure sublinear nullity with no rate. |
| dependency | [the ordinary tail and prescribed minor comparison](Yin_C_F0621_v1.md#statement) | Larger permissible cutoffs and space inclusions. |
| dependency | [centered area bounds](Yin_C_F0508_v1.md#algebraic) | Centered local bounds for the projected matrices after enlargement. |
| dependency | [the norm criterion](Yin_C_F0506_v1.md#limit) | Transfer of area convergence to every local power. |
| dependency | [constant case](Yin_C_F0621_v1.md#constant) | Separate constant case. |
| support | [Moore–Penrose array problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Purpose in the rational question. |
| dependency | [Gaussian scalar test for vector sums](Yin_C_F0399_v1.md#exterior) | Independent vector sums, scalar tests and the resampled cube. |
| dependency | [linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) | Good rows, including reflected complex entries. |
| dependency | [the Boolean derivative estimate (1)](Yin_C_F0570_v1.md#statement) | First derivatives and degree-dependent deletion count with no quadratic forms. |
| dependency | [the two-range estimate (4)](Yin_C_F0502_v1.md#ordinary) | Ordinary choice and both exterior ranges. |
| dependency | [finite equations for a minimal row pair](Yin_C_F0622_v1.md#argument) | Smallest row system and the gain estimate over its coefficient field. |
| dependency | [the quotient construction](Yin_C_F0622_v1.md#reconstruct) | Passage through the common noise kernel. |
| dependency | [generic invertibility](Yin_C_F0418_v6.md#generic) | One common finite substitution for all diagonal blocks. |
| dependency | [amplified flag test](Yin_C_F0424_v1.md#flag) | Irreducibility of the amplified actions. |
| dependency | [simultaneous density argument](Yin_C_F0490_v1.md#density) | Prescribing the middle block and annihilating the constant factors. |
| dependency | [strict expansion](Yin_C_F0424_v1.md#pairs) | Joint noise kernel on a strict block. |
| dependency | [input singular count above 3](Yin_C_F0399_v1.md#proof) | Controlling most singular values of a zero-diagonal matrix. |
| dependency | [dimension-sensitive recurrence (7)](Yin_C_F0416_v1.md#visibility) | Ordered site mass estimate for a frame of variable width. |
| dependency | [two-type test](Yin_C_F0494_v1.md#statement) | Vector lower bound for two types of sites. |
| dependency | [cap and dimension argument for the omitted columns](Yin_C_F0495_v1.md#omissions) | Uniformity after adding unrestricted columns on the omitted sites. |
| dependency | [the evaluation maps](Yin_C_F0495_v1.md#lift) | The scalar observation and evaluation on the noise span. |
| dependency | [reverse restoration](Yin_C_F0416_v1.md#deletion) | Reverse exposure and counting lists on the event. |
| dependency | [quantifier elimination convention](Yin_C_F0583_v1.md#convention) | Measurable tests for the finite systems at one level. |

### Decision logarithmic-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:10 |
| status | proved |
| reason | The independent review verifies the simultaneous lower tests despite unbounded auxiliary components, including the observation after quotienting and the conditional law in the row restoration. Only the principal data and the original source matrices are needed before revealing each new row, with the full-sample tests used for counting. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Logarithmic cutoff](#statement) | Equations (2) and (22), intermediate row, quotient and visibility assertions, transfer to the centered comparison. |
| argument | [Restored row](#argument) | Whole proof, starting with a fixed functional in place of a least singular value. |
| support | [Projection equations](#certificates) | Independent sources, compression of a frame and primal and dual systems. |
| support | [Lift](#active) | Algebraic separation from constant blocks and survival of the observed row through the quotient. |
| support | [Visibility](#spread) | Both masks, enlarged exterior inequalities and quantitative observation on both systems. |
| support | [Restoration](#deletion) | Reverse exposure, dual norm with unrestricted auxiliary components, summation and area. |
| dependency | [independent Hermitian arrays](Yin_C_F0592_v1.md#statement) | Array and distribution assumptions. |
| dependency | [middle inverse](Yin_C_F0621_v1.md#border) | The restricted inverse and its equations on the original sample. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion and the channel convention. |
| dependency | [rank convergence](Yin_C_F0477_v1.md#arrays) | Almost sure sublinear nullity with no rate. |
| dependency | [the ordinary tail and prescribed minor comparison](Yin_C_F0621_v1.md#statement) | Larger permissible cutoffs and space inclusions. |
| dependency | [centered area bounds](Yin_C_F0508_v1.md#algebraic) | Centered local bounds for the projected matrices after enlargement. |
| dependency | [the norm criterion](Yin_C_F0506_v1.md#limit) | Transfer of area convergence to every local power. |
| dependency | [constant case](Yin_C_F0621_v1.md#constant) | Separate constant case. |
| support | [Moore–Penrose array problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Purpose in the rational question. |
| dependency | [Gaussian scalar test for vector sums](Yin_C_F0399_v1.md#exterior) | Independent vector sums, scalar tests and the resampled cube. |
| dependency | [linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) | Good rows, including reflected complex entries. |
| dependency | [the Boolean derivative estimate (1)](Yin_C_F0570_v1.md#statement) | First derivatives and degree-dependent deletion count with no quadratic forms. |
| dependency | [the two-range estimate (4)](Yin_C_F0502_v1.md#ordinary) | Ordinary choice and both exterior ranges. |
| dependency | [finite equations for a minimal row pair](Yin_C_F0622_v1.md#argument) | Smallest row system and the gain estimate over its coefficient field. |
| dependency | [the quotient construction](Yin_C_F0622_v1.md#reconstruct) | Passage through the common noise kernel. |
| dependency | [generic invertibility](Yin_C_F0418_v6.md#generic) | One common finite substitution for all diagonal blocks. |
| dependency | [amplified flag test](Yin_C_F0424_v1.md#flag) | Irreducibility of the amplified actions. |
| dependency | [simultaneous density argument](Yin_C_F0490_v1.md#density) | Prescribing the middle block and annihilating the constant factors. |
| dependency | [strict expansion](Yin_C_F0424_v1.md#pairs) | Joint noise kernel on a strict block. |
| dependency | [input singular count above 3](Yin_C_F0399_v1.md#proof) | Controlling most singular values of a zero-diagonal matrix. |
| dependency | [dimension-sensitive recurrence (7)](Yin_C_F0416_v1.md#visibility) | Ordered site mass estimate for a frame of variable width. |
| dependency | [two-type test](Yin_C_F0494_v1.md#statement) | Vector lower bound for two types of sites. |
| dependency | [cap and dimension argument for the omitted columns](Yin_C_F0495_v1.md#omissions) | Uniformity after adding unrestricted columns on the omitted sites. |
| dependency | [the evaluation maps](Yin_C_F0495_v1.md#lift) | The scalar observation and evaluation on the noise span. |
| dependency | [reverse restoration](Yin_C_F0416_v1.md#deletion) | Reverse exposure and counting lists on the event. |
| dependency | [quantifier elimination convention](Yin_C_F0583_v1.md#convention) | Measurable tests for the finite systems at one level. |
| review | [Independent review](../audits/reviews/Yin_R_F0627_v1.md#finding) | Independent review of the logarithmic cutoff independent of the nullity for a nonconstant strict numerator. |
