---
author: Yin
---

# Cofactor observations when the two orientations are nearly aligned

This continuing argument for the [unmodified array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) uses the [Boolean derivative estimate](../claims/Yin_C_F0570_v1.md#statement).
It concerns the regime beyond the [separated recovery](../claims/Yin_C_F0571_v1.md#statement) and [exact signed comparison](../claims/Yin_C_F0574_v1.md#statement).
The [single-factorization example](../ledger/Yin_L_F0080_v20.md#single) explains the use of two orders of the resolvent identity.
The algebraic alternatives in this draft have no independent assessment.
The [regularized prescription](../claims/Yin_C_F0580_v1.md#statement) and [full weighted test](../claims/Yin_C_F0586_v1.md#test) now treat the common observation by other means.
Use the [signed projection proof](../claims/Yin_C_F0587_v1.md#statement) for the actual positive sign.
The correlated bound below and the version of partial recovery with an extra output space remain separate tests.
Keep the numbering of the calculations below for the continuing investigation.

For the [rectangular change](../claims/Yin_C_F0574_v1.md#change), write \(R\) for the number of central coordinates, \(r\) for the number of marked channels at one exterior center, and use \(x\) for the observed axes and \(y\) for the auxiliary axes.
In the formulas below \(s,t\) denote the base and alternative members.
Their common affine borders are \(b,c\), their deleted matrices are \(D_a\), and
\[
  f_a=-D_a^{-1}c,\quad g_a=-bD_a^{-1},\quad
  S_a=A_*+b f_a,\quad
  D_t-D_s=\iota u+v\pi,\quad \iota=\pi^{\mathsf T}.
\]
Put \(F_a=\pi f_a,\ G_a=g_a\iota,\ U_a=u f_a,\ V_a=g_a v\).
A superscript \(+\) denotes the linear part in \(y\) and a superscript \(0\) the restriction to \(y=0\).
No transpose condition is imposed on the two full matrices.
After the linear restrictions and deletions of the derivative estimate the four terms to contract with the trace gradient are
\[
            G_t^+ U_s^0+V_t^+F_s^0+G_s^0 U_t^+ + V_s^0 F_t^+ .
\]

<a id="near"></a>
## A test when the two orientations are nearly aligned

The following local alternative uses the two padded response lists without assuming a joint site theorem for independent formal variables in the two lists.
It applies when the change at the exterior center satisfies \(v=\sigma u^{\mathsf T}\), \(\sigma=\pm1\), even if neither ordinary pencil has that transpose sign.
It is a proposed test inside the original problem.
The hypotheses on the responses below are additional conditions to establish in a continuation.
The calculation only gives observed combinations of the two systems.

First one can arrange an **exact rank-one gradient** at each observed corner \(x\), using no estimate on a second singular value.
Choose an ordered principal set \(I\) of size \(k\) and a coordinate \(j\) outside it.
Write \(p(S)=\det S_{I,I}\), \(q(S)=\det S_{(I,j),(I,j)}\), with no symmetry assumption.
Let \(S_x=S_s(x,0)\), and suppose at the parameter under consideration that on the full primary cube
\[
                        |p(S_s)|\le a,\qquad |q(S_s)|\le a\epsilon ,
                       \qquad a>0,\quad 0<\epsilon\le1 .
\]
Use the polynomial in a matrix \(W\)
\[
                 P_x(W)=a^{-2}\big(p(S_x) q(W)-q(S_x)p(W)\big).
\]
Its supremum at \(W=S_s(x,y)\) on the \(y\)-cube is at most \(2\epsilon\).
Its trace gradient at \(W=S_x\) is
\[
 \begin{split}
        A(x)&=a^{-2} H(S_x) H(S_x^{\mathsf T})^{\mathsf T},\\
        H(S)&=p(S)e_j-E_I\operatorname{adj}(S_{II})S_{I,j}.           \tag{8}
 \end{split}
\]
Indeed \(q/p\) is the scalar Schur complement on \(j\), with differential
\[
  \big(e_j^{\mathsf T}-S_{j,I}S_{II}^{-1} E_I^{\mathsf T}\big)
       \,dS\,\big(e_j-E_I S_{II}^{-1} S_{I,j}\big).
\]
Multiplying by \(p^2\) gives the polynomial identity including a singular pivot.
For \(k=0\) the subtracted vector in \(H\) is zero.
The use of \(P_x\) is valid because the [Boolean derivative estimate](../claims/Yin_C_F0570_v1.md#statement) is simultaneous over all polynomials with the indicated degree, on one set of surviving directions.
Only the values at \(S_s\) enter its bound.
The matrices \(A(x)\) have Boolean degree at most \(4k\) in \(x\).

Write
\[
       X(x)=\binom{I_R}{f_s(x,0)},\qquad
       Y(x)=\binom{I_R}{g_s(x,0)^{\mathsf T}},\qquad
       Z(x)=X(x)A(x)+\sigma Y(x) A(x)^{\mathsf T}.                     \tag{9}
\]
Extend \(u,\pi\) by zero at the primary center coordinates.
Use \(\lesssim\) for constants depending on the fixed cube dimensions and polynomially on an upper bound \(K\ge1\) for the stated tests and the norms of \(X,Y,A\).
On the surviving \(y\) coordinates in the kernel of the excluded forms suppose one can prescribe each matrix unit \(W_0\) with
\[
           F_t^+(y)=G_t^+(y)^{\mathsf T}=W_0,\qquad
             V_t^+(y)=\sigma U_t^+(y)^{\mathsf T},\qquad
              \|y\|+\|U_t^+(y)\|\le K .                               \tag{10}
\]
Here \(t\) again denotes the alternative.
For example one may force \((f_t^+(y)-g_t^+(y)^{\mathsf T})=0\) before choosing the section if this difference takes values in a fixed-dimensional subspace of matrices.
The resulting extra linear constraints are common across exterior centers of the member.
The same disjoint force test then works with enough auxiliary axes if that dimension is bounded before choosing their number.
This happens for exactly matched primary increments with \(b^+=\sigma(c^+)^{\mathsf T}\) and \(\operatorname{rank}(D_t-\sigma D_t^{\mathsf T})\le h_0\) fixed, since the columns of the difference then lie in the range of \(D_t^{-1}-\sigma D_t^{-\mathsf T}\) of rank at most \(h_0\).
At most \(h_0 R\) constraints suffice here.
A bound \(o(n)\) by itself does not give a fixed count.

Under (10), retain **all four** terms of the derivative in [the response calculation](../claims/Yin_C_F0570_v1.md#response).
With \(\langle R_1,R_2\rangle=\operatorname{Tr}(R_1^{\mathsf T}R_2)\), their contraction gives
\[
 \big|\langle W_0,u Z(x)\rangle+
                 \sigma\langle U_t^+(y),\pi Z(x)\rangle\big|
                                                             \lesssim\epsilon . \tag{11}
\]
For example \(V_s(x,0)^{\mathsf T}=\sigma u g_s(x,0)^{\mathsf T}\) yields the second term of \(u Z(x)\).
The term \(G_s(x,0)U_t^+(y)\) yields the second term of \(\sigma\pi Z(x)\) after cyclic permutation and transpose in the trace.
The coefficients in the second pairing are independent of \(x\) and their norms are bounded.
The same bound with \(\epsilon+\eta\) in place of \(\epsilon\) follows if the equalities in (10) and the exterior sign relation hold within \(\eta\le1\), with the response coefficients and the changed row and column norms also bounded by \(K\).
This follows by expanding the four terms before evaluation and bounding each difference using the indicated norm bounds.

<a id="relative"></a>
## A quantitative direction for the positive sign

For \(\sigma=1\) there is a way to use the bounded coefficients in (11) without dividing by the smallest angular scale of the two rank-one factors.
Here are finite-dimensional details.
Write \(D=4k,\ s=rR\), let \(p_1\) be the number of observed axes and take \(p_1\ge D+(s+1)(D+1)\).
Let \(E=V_{D+1}\) on these axes, with Euclidean coefficient norm.
Use as formal site rows \(w_1,\ldots,w_r\) complex linear functionals on the span of all coefficient columns of \(X,Y\).
Their norm is the maximum of the row norms.
Assume that for each affine row \(h(x)\) of length \(R\) one can choose a row \(w\) with
\[
                       wX(x)=wY(x)=h(x),\qquad \|w\|\le K\|h\|_c .     \tag{12}
\]
Only the same prescribed values are needed.
Define linear maps on \(c=(c_1,\ldots,c_r)\) with \(c_i\in\mathbb C^R\) by
\[
              T(w)c=\sum_i w_i Z(\cdot)c_i\in E,\qquad
              \widehat T(w)c=(T(w)c,\epsilon c)\in E\oplus\mathbb C^s .
\]
Here and below \(w\) in \(T(w)\) denotes the list of rows.
Write \(L(w)\) for the exterior product of the \(s\) columns of \(\widehat T(w)\) and \(\gamma=\sup_{\|w\|\le1}\|L(w)\|\).
The identity block gives \(\gamma\ge\epsilon^s>0\).
For every unit vector \(P\in E\),
\[
             \sup_{\|w\|\le1}\|L(w)\wedge(P,0)\|
                                            \gtrsim \sqrt{\epsilon}\,\gamma .   \tag{13}
\]

To prove this choose \(w_*\) maximizing \(\|L\|\) and write \(\delta\) for the left side of (13) divided by \(\gamma\).
Assume \(\delta<1/2\), the other case being immediate.
By orthogonal projection,
\[
              (P,0)=\widehat T(w_*)c+e,\qquad
                \|e\|\le\delta,\quad \|c\|\le\delta/\epsilon,\quad
                                    \|T(w_*)c\|\ge1/2 .
\]
For each \(\|w\|\le1\) we claim
\[
         \operatorname{dist}((T(w)c,0),\operatorname{ran}\widehat T(w_*))
                                                              \lesssim\delta .  \tag{14}
\]
Differentiate \(L(v)\wedge\widehat T(v)c=0\) at \(v=w_*\) in direction \(w\).
The derivative of \(L(v)\wedge(P,0)\) there has norm at most \(C_s\delta\gamma\), and the derivative of \(L\) at most \(C_s\gamma\).
Indeed the polynomials have degree at most \(s\), and a supremum bound on the unit ball bounds that on the doubled ball by a fixed factor by scalar polynomial interpolation along radii.
Apply the one-variable Cauchy bound in the indicated direction.
The error term with \(e\) is at most \(C_s\delta\gamma\).
Dividing by \(\|L(w_*)\|=\gamma\) gives (14), by the exterior formula for distance.

Set \(B(x)=A(x)+A(x)^{\mathsf T}\) and \(\beta=\max_i\|B(\cdot)c_i\|_\square\).
For every \(v\in\mathbb C^R\) the rank-one identity
\[
      (A v)(A^{\mathsf T}v)^{\mathsf T}=(v^{\mathsf T}Av) A,\qquad
                        2v^{\mathsf T}Av=v^{\mathsf T}Bv
\]
gives \(\|Av\|\|A^{\mathsf T}v\|\lesssim\|v\|\|Bv\|\).
The two norms differ by at most \(\|Bv\|\) by the triangle inequality.
Hence their maximum is \(\lesssim\sqrt{\|v\|\|Bv\|}\).
By (9) and the bound on \(T(w_*)c\), it follows that
\[
                                1\lesssim\beta\|c\|
                                           \le\beta\delta/\epsilon .    \tag{15}
\]

Choose one scalar component \(b(x)\) of \(B(x)c_i\) with supremum at least \(\beta/\sqrt R\).
There is a corner \(x_*\) supported on at most \(D\) axes where \(|b(x_*)|\gtrsim\beta\), since those evaluations recover every coefficient by differences.
Take \(s+1\) disjoint sets of \(D+1\) remaining axes each.
In each set choose a nonempty binary string \(z_j\) supported there with \(|b(x_*+z_j)|\gtrsim\beta\).
Such a string exists by the vanishing alternating difference of order \(D+1\).
Choose an active coordinate \(a_j\) in each string.
By (12) one can realize each polynomial \(x_{a_j} b(x)\) as \(T(w)c\) with \(\|w\|\lesssim1\), using only row \(i\).
The evaluations at the \(s+1\) chosen corners are diagonal with moduli \(\gtrsim\beta\).
The resulting \(s+1\) vectors in \(E\) therefore have joint minimum stretch \(\gtrsim\beta\).
Their extensions by zero in the last \(s\) slots cannot all lie within \(o(\beta)\) of a subspace of dimension \(s\).
More precisely, take a unit combination whose orthogonal projection onto that subspace vanishes, and use the minimum stretch and Cauchy–Schwarz.
With (14) this gives \(\beta\lesssim\delta\), proving (13) by (15).

The last slots of \(\widehat T\) encode the coefficient bound in (11).
If \(Y_0=T(w)c+e_0\) with \(\|c\|\lesssim1,\ \|e_0\|\lesssim\epsilon,\ \|w\|\le1\), then
\[
                       \|L(w)\wedge(Y_0,0)\|\lesssim\epsilon\gamma .
\]
After division by \(\sqrt\epsilon\,\gamma\), this gives error \(\lesssim\sqrt\epsilon\) and a fixed polynomial coefficient lower bound for each unit functional, up to the test costs in (13).
No factor \(\epsilon^{-s}\) is spent.
The exterior coordinates here have various degrees because of the constant last slots.
To make one homogeneous polynomial row as in [the direction construction](../claims/Yin_C_F0566_v1.md#directions), first separate the determinants by row set, each homogeneous in \(w\), then pad to degree \(s\) by powers of a first fixed scalar coefficient of \(w_1 X\).
Use the disjoint powers in that construction with this and a second coefficient whose linear independence has inverse cost \(O(K)\) by (12), for instance a constant and a first difference in one input column.
The linear coordinate change on the formal row variables and its inverse cost at most powers of \(K\), by restricting to their two-dimensional orthogonal support and completing a basis.
In those variables the disjoint degree ranges preserve the lower bound and give an upper bound by fixed multiples of the individual upper bounds.
The two weight forms are bounded by \(K\) on the unit ball.

<a id="strong"></a>
## When the same test gives the full rate

Keep (8)–(12), allowing either sign.
If
\[
           \|Z(x)c\|\lesssim
                   \|(A(x)+\sigma A(x)^{\mathsf T})c\|+\epsilon\|c\|
                              \quad\text{for all }x,c ,                 \tag{16}
\]
the lower bound in (13) improves to a fixed multiple of \(\gamma\), up to the test costs.
Indeed with \(B=A+\sigma A^{\mathsf T}\), (14) and the disjoint coordinate argument still give \(\beta\lesssim\delta\).
Now \(1\lesssim\beta+\epsilon\|c\|\lesssim\delta\) from (16).
The error after dividing by \(\gamma\) is therefore \(O(\epsilon)\) with the same type of costs.

When at least two coordinates \(j,l\) remain off \(I\), take \(j\ne l\) and replace \(q(S)\) by the minor on rows \((I,l)\), columns \((I,j)\).
In (8) this replaces the second factor by \(H_l(S_x^{\mathsf T})\), keeping the first one \(H_j(S_x)\), by differentiation of the corresponding off-diagonal Schur entry.
Assume the two factors have norms \(\lesssim a\) and \(|p(S_x)|\gtrsim a\) at each observed corner.
Then (16) holds even without its last summand.
Indeed the two normalized factors have only their own coordinate on \(I^c\), of modulus \(\gtrsim1\).
Thus the \(j,l\) coordinates of \(B(x)c\) control both coefficients in its expression as the sum of those two factors times scalars.
The same scalars multiply their two bounded lifts in \(Z(x)c\).
Moreover
\[
 Z(x)e_l=a^{-2}p(S_x) X(x)H_j(S_x),\qquad
 Z(x)e_j=\sigma a^{-2}p(S_x) Y(x)H_l(S_x^{\mathsf T}).
\]
Thus the observed columns are separate in this case.
The off-diagonal test uses only the same orders of complementary minors as the principal one.
This argument gives no off-diagonal choice when only one coordinate remains.

For one remaining coordinate and \(\sigma=1\), write \(a_1=H(S_x)/p(S_x)\), \(b_1=H(S_x^{\mathsf T})/p(S_x)\), \(u_1=X(x)a_1,\ v_1=Y(x)b_1\).
Assume the same size and lower bounds as above.
The \(j\)-th coordinate of each central vector is one.
Put \(\theta=\|a_1-b_1\|\).
A sufficient condition for (16) is
\[
                          \|u_1-v_1\|\lesssim\theta+\sqrt\epsilon .     \tag{17}
\]
To see this omit the common factor \(p(S_x)^2/a^2\) of bounded modulus and bounded reciprocal.
For \(\lambda=b_1^{\mathsf T}c,\ \mu=a_1^{\mathsf T}c\), the norm \(b=\|\lambda a_1+\mu b_1\|\) dominates \(|\lambda+\mu|\) and, up to fixed costs, \(\theta|\mu|\).
Consequently
\[
 \|\lambda u_1+\mu v_1\|\lesssim b+\sqrt\epsilon\,|\mu|.
\]
If \(\theta\ge\sqrt\epsilon\) the last term is controlled by \(b\).
Otherwise \(2|\mu|\le|\lambda+\mu|+\theta\|c\|\), giving (16).
At the unforced corner an observation error \(O(\epsilon)\) on all columns of \(Z\) under a common complementary projection gives error \(O(\sqrt\epsilon)\) on \(u_1,v_1\).
For \(\theta\ge\sqrt\epsilon\) solve the two-column equation by the independent rows \(a_1^{\mathsf T},b_1^{\mathsf T}\), whose joint minimum stretch is \(\gtrsim\theta\) by their common \(j\)-th entry.
For smaller \(\theta\) use the observed sum and (17).

There is a concrete sufficient site condition for (17).
Suppose the full residuals of the two lifted columns in their respective orientations are \(\lesssim\epsilon\), the second singular value of the ordinary pencil is \(\gtrsim\sqrt\epsilon\), and the leading right lines of the two orientations have unit generators \(y_1,y_2\).
Then \(u_1,v_1\) differ from bounded multiples of their respective \(y_i\) by \(O(\sqrt\epsilon)\).
If restriction to the central coordinates has minimum stretch \(\gtrsim1\) on their joint span, (17) follows by testing their difference.
The same conclusion holds if the distance between the unit generators up to phase is \(\lesssim\sqrt\epsilon\) and the first line has central restriction bounded below, using that line alone.
For instance when \(L-L^{\mathsf T}\) has range in an allowed common residual space, the two lines satisfy the same ordinary equation modulo this space with errors at most \(s_1\lesssim\epsilon\).
If their phase distance exceeds \(\sqrt\epsilon\), orthonormalization of the pair costs \(O(1/\sqrt\epsilon)\).
The resulting residuals are \(O(\sqrt\epsilon)\), sufficient for a common-frame polynomial test at exponentially small \(\epsilon\) with subexponential test costs.
At least two independent observed central rows are needed for the two-line test.
Uniform use across the observed corners would require imposing the corresponding leading-plane restrictions by designation in the primary cube, with sufficiently small area losses for every corner.

<a id="continuation"></a>
## Limitations of the correlated argument and a recovery variant

The algebra above separates three requirements.

First, (12) can be tested using the full padded frame and the old forces.
For example suppose the primary changes are exactly symmetric, the defect \(L-L^{\mathsf T}\) is supported in output in a subspace \(\mathcal E\) containing both ordinary correction ranges, and the coordinate projection onto \(\mathcal E\) has norm at most \(1/2\) on the joint source axes.
For the list of coefficient columns of \(X,Y\), the central coordinates of a linear combination recover the sum of its two constant coefficient vectors.
Off the central rows the image under the original uncorrected ordinary matrix agrees with the sum of the primary leaf forces modulo \(\mathcal E\) restricted there.
More precisely on the whole space it is the sum of these leaf forces and some central residual modulo \(\mathcal E\).
Projection off \(\mathcal E\) detects this combined source vector up to a factor two.
The leaf forces on disjoint supports have minimum stretch \(\gtrsim n^{-1}\) on the sums of the two coefficients for each positive axis.
An ordinary matrix norm \(\le n^3\) therefore bounds the map from the combined columns to their coefficient sums by \(O(n^4)\).
Taking a functional on those sums proves (12).
To substitute the actual center rows into (13) one still needs the site theorem on an orthonormal basis of the combined span.
With exact common residual range every combination has zero residual off the sources modulo that range, so no small singular value of the combined list enters this residual check.
With an approximate range bound that last observation fails after arbitrary orthonormalization.

Second, an analytic scale for the exterior directions must work on the entire disk used in [marked recovery](../claims/Yin_C_F0522_v1.md#statement).
After clearing denominators by integer powers of \(d_*\), use all ambient rows of norm at most one as formal rows, since restriction to the coefficient span and extension by zero in its orthogonal complement preserve the supremum \(\gamma\).
The resulting \(\gamma\) is the norm of a polynomial in the field generators with target the space of exterior polynomials in the ambient rows with the supremum norm on that ball.
The [local oscillation estimate](../claims/Yin_C_F0500_v1.md#oscillation) allows this varying dimension.
One possible test is to fix a primary cube, then use a finer grid inside its disk, normalizing the direction by the supremum of this norm on each enlarged subdisk.
The lower bound at most points of each small disk then follows outside a small total area by that estimate.
This still needs a compatible ordered selection on the finer disks and recovery from the combined columns, whose two residuals need not be small in the original single orientation.

For the latter issue the following extension works with a small **dimension cost**.
In [partial recovery](../claims/Yin_C_F0495_v1.md#statement) allow any additional level-independent output subspace \(D_0\) of dimension \(h_0\) in the first distance on the right, replacing the permitted range by its sum with \(D_0\).
The conclusion then uses dimension at most \(C n^\alpha(\dim U+h_0)\), with the same error.
This is simultaneous over \(D_0\), which may depend on the sample.
Indeed in the [initial lift](../claims/Yin_C_F0495_v1.md#lift) enlarge the target \(0\oplus(U\otimes L)\) in its first slot by the images of \(D_0\) under all constant channel maps followed by the fixed site projections of that proof.
Use a basis of the channel maps, costing \(O(h_0)\) dimensions.
The actual map \(Z(\omega)\) there is one of their linear combinations.
For the nearest correction from the sum of spaces, subtract its original-range component by the free omitted columns and keep the \(D_0\) component in the enlarged target.
No bound on either component is needed.
The same recovery operator \(L_J\) now gives starting dimension \(O(\dim U+h_0)\) and the original initial error.

In each step of the [iteration](../claims/Yin_C_F0495_v1.md#iteration) add the restriction of \(D_0\) to \(F_1^c\) to the space \(W\) in that proof.
The equation there holds to the same error by the same decomposition of the nearest correction.
The restricted inverse and the constant channel maps act on this enlarged space.
Consequently the successive dimensions satisfy \(d_{j+1}+h_0\le C_1(d_j+h_0)\), with \(C_1\) independent of the exterior reduction factor.
Choose that factor large enough for \(\log_a C_1\le\alpha\) before the site allowance is fixed.
This proves the extension with the same common axes and probability tests.
For ordinary single-copy vectors use \(D_0\) in the first copy only.
This covers an additional fixed number of output directions in the combined-column recovery, and also a polynomially small dimension relative to \(n\) if the chosen family counts and the exponent \(\alpha\) leave room.
It does not give a dimension \(o(n)\) after multiplying an arbitrary \(o(n)\) allowance by a positive power of \(n\).

Third, (10) is available if the response discrepancy on the auxiliary axes has bounded rank in the sense above.
The alternative of a large discrepancy would require testing sufficiently many independent directions in it, or eliminating the last constraint on \(U_t^+\) in (10).
An \(o(n)\)-rank operator error alone and convergence of the pseudovariance distance to zero alone do not imply the fixed-rank hypothesis used here.
The common-frame calibration in [the numerical preparation](../claims/Yin_C_F0545_v1.md#statement) concerns the alternating sign and has its own output space and residual threshold.
It does not supply these missing implications for the positive sign.
For \(\sigma=-1\) and just one remaining coordinate, (16) can fail already when \(A=A^{\mathsf T}\) and \(X A\ne Y A\) at that corner.
Then the central difference is zero although the lifted difference can be large.
The off-diagonal argument requires another remaining coordinate.
These are limitations of the correlated argument under the original array hypotheses.
