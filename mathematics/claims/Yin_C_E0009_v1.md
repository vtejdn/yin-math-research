---
author: Yin
---
# Capacity and logarithmic potentials at the resolution of finitely many free moments

This applies [the common parent in E8](Yin_C_E0008_v1.md#statement) to the perturbation question in [E0004, criterion 1(b)](../tasks/Yin_T_E0004_v1.md#completion-criteria) on [S6](../strategies/Yin_S_E0006.md#route).
This mixed deduction uses the free semicircular equation and earlier project estimates at the precise scopes below.
At positive regularization the entire minimizing matrix controls a perturbed resolvent.
The resulting logarithmic error is smaller than the general bound at and above the scale of the inverse squared order.

## Statement

### Conditional comparisons

Let \(M_i\subset M\) be finite tracial von Neumann algebras with common base \(B\), faithful normal tracial state, trace expectations, and a comparison with the same individual algebras free over \(B\).
Suppose alternating centered products from the \(M_i\) have vanishing conditional expectation through length \(2L\), \(L\ge1\), as in [C2263 (1)](Yin_C_A2263_v1.md#statement).
On matrices use the entrywise conditional expectation \(E\) onto \(M_m(B)\) and the normalized matrix state \(\varphi\).
Use hats in the comparison.
For a positive \(A\) and its comparison suppose
\[
  0\le A,\widehat A\le R^2 I,\qquad
  E(A^j)=\widehat E(\widehat A^j)\quad (0\le j<n),\quad n\ge2,\ R>0.
                                                                        \tag{1}
\]
These are separate inequalities in the two algebras.
For \(A=T^*T\), with \(T\) a matrix polynomial of word length at most \(k\ge1\) in the individual algebras with common base coefficients, take \(n=1+\lfloor L/k\rfloor\) when \(L\ge k\).
For \(A\) itself a positive affine sum take \(n=2L+1\).

**Definition of the comparison scale and responses.**
Write
\[
 \begin{split}
  B_A(s)&=E((A+sI)^{-1}),\quad M_A(s)=\varphi((A+sI)^{-1}),\\
  F_A(s)&=\varphi\log(A+sI),\quad D(s)=F_A(s)-F_{\widehat A}(s),\\
  x_s&=n\operatorname{arsinh}(\sqrt{s}/R),\quad
  \delta=R^2\sinh^2(1/n),\quad \Lambda=\delta M_{\widehat A}(\delta).
 \end{split}
\]
For a hatted argument the expectation and state are hatted too.
All comparisons use \(s>0\).
Then
\[
 \tanh^2(x_s) B_{\widehat A}(s)\ \preceq\ B_A(s)\
                  \preceq\ \coth^2(x_s) B_{\widehat A}(s).              \tag{2}
\]
The two constants are sharp between laws with (1), even between perturbations of the same free pair through order \(2L\) with \(n=L+1\).
We do not claim optimal constants when one member must itself be the exact free model.

The matrix logarithm difference
\(E\log(A+sI)-\widehat E\log(\widehat A+sI)\)
lies in the Loewner interval
\[
 \left[-\int_s^\infty\frac{B_{\widehat A}(v)}{\sinh^2 x_v}\,dv,\
         \int_s^\infty\frac{B_{\widehat A}(v)}{\cosh^2 x_v}\,dv\right]. \tag{3}
\]
In particular, with universal constants \(C\),
\[
 |D(s)|\le C\Lambda
 \begin{cases}
  1+\log(\delta/s),&0<s<\delta,\\
  (1+x_s)e^{-x_s},&s\ge\delta .
 \end{cases}                                                          \tag{4}
\]
If the free response satisfies \(M_{\widehat A}(v)\le D_0/\sqrt v\) for \(v>0\), the stronger estimates are
\[
 \begin{split}
     -C\,\frac{R D_0}{n}\big(1+\log(\delta/s)\big)
      &\le D(s)\le \pi\,\frac{R D_0}{n} &&(0<s<\delta),\\
      |D(s)|&\le C\,\frac{R D_0}{n}
                    e^{-(2-1/n)x_s} &&(s\ge\delta).
 \end{split}                                                          \tag{5}
\]
Only the comparison response is assumed controlled, including for the lower bound on the perturbed logarithm.
For a two-term positive sum in [C2264 (2)](Yin_C_A2264_v1.md#two-measurements), its near-unit Brown integral with the trace normalized is consequently \(O((1+R D_0)/L)\) at \(s=\delta\), under this response bound and \(L\ge2\).

### The capacity test and nonnormal shifts

First take \(B=\mathbb C\), and let \(X_j\in M_j\) have standard semicircular laws.
For selfadjoint matrix coefficients put
\[
             T=a+\sum_j a_j X_j,\qquad S=a+\sum_j a_j s_j ,
\]
where the \(s_j\) are the freely independent copies.
Use \(A=T^2,\ \widehat A=S^2,\ n=L+1\).
For instance \(R\) may be any positive bound at least \(\|a\|+2\sum_j\|a_j\|\).
Then \(F_{\widehat A}(s)\) is the common optimized value in [E8 (3)](Yin_C_E0008_v1.md#two-orders-and-the-global-assertion) divided by \(m\), at \(\varepsilon=\sqrt{s}\), and
\[
          B_{\widehat A}(s)=b_s,\qquad
                 \Lambda=\delta\,\operatorname{tr}_m b_\delta ,        \tag{6}
\]
where \(b_s\) is the \(b\) coordinate of **any** minimizing pair of the second order of that action.
In particular one minimization at the resolution \(\delta\) supplies the error factor in (4) simultaneously at all positive scales.
Under [E8 (5)](Yin_C_E0008_v1.md#two-orders-and-the-global-assertion), (5) holds with \(D_0=1/\sqrt\gamma\).

For complex \(m\)-by-\(m\) coefficients take \(P=P_0+\sum_j P_j X_j\).
On any compact set of shifts \(z\), take a common positive \(R\ge\sup_z\|P_0-zI\|+2\sum_j\|P_j\|\).
Use the preceding assertion on the Hermitian dilation of \(P-zI\).
It controls
\[
     U_P^s(z)=\tfrac12\varphi\log\big((P-zI)^*(P-zI)+sI\big).
\]
In particular suppose the noise list includes pairs \(D_j,iD_j\), on distinct colors, with
\[
           2\sum_j D_j y D_j^*\ \succeq\
                  \gamma\operatorname{tr}_m(y)I\qquad (y\ge0)          \tag{7}
\]
for some \(\gamma>0\).
Arbitrary other noise matrices and the constant matrix are allowed.
Write \(U_{\widehat P}(z)=\varphi\log|\widehat P-zI|\) for the actual Brown potential of the free comparison.
Then
\[
 \sup_z|U_P^s(z)-U_{\widehat P}(z)|
     \le \frac C{\sqrt\gamma}
          \left(\sqrt{s}+\frac Rn(1+\log^+(\delta/s))\right) .         \tag{8}
\]
The supremum is on the chosen compact set.
At \(s=\delta\) this is \(O(R/(n\sqrt\gamma))\).
The order is attained even for an exactly free circular element when comparing a regularized potential with the limiting unregularized one.
For any smooth test \(\chi\) compactly supported in that set, the same bound times \(\|\Delta\chi\|_1/(2\pi)\) controls the difference of the regularized Laplacian test and the free Brown-measure test.

For fixed format with bounded \(R,D_0\), (5) removes the logarithmic factor in the lower comparison of [C2264 (3)](Yin_C_A2264_v1.md#unitary-letters) at \(s\asymp L^{-2}\) and gives an exponentially small bound in \(\sqrt L\) at \(s=L^{-1}\).
This is a positive-scale result.
It gives no uniform control of the perturbed omitted-zero logarithm as \(s\downarrow0\).
The [examples and scope checks](#sharpness-and-scope) below are included in the assertion.

## Argument

### Polynomial cancellation before taking traces

Expectations of all words through length \(2L\) agree.
Indeed combine adjacent factors of the same color and absorb base elements first.
For an alternating word expand each letter into its centered part and its base expectation.
The all-centered term vanishes in both models.
All other terms have fewer letters, so induction gives the identity.
On matrices expand the finitely many entries in a product.
The word-length counts in (1) follow directly.

Here is the relative polynomial estimate, using the Chebyshev resolvent construction of [C2087 after (13)](Yin_C_A2087_v1.md#argument) and the integration method of [C1736](Yin_C_A1736_v1.md#polynomial-estimates-for-the-resolvent).
Use \(T_n(\cos\theta)=\cos(n\theta)\), so \(T_n(\cosh u)=\cosh(nu)\) by the same recurrence.
The polynomial
\[
    p_s(t)=\frac{1-T_n(1-2t/R^2)/\cosh(2x_s)}{t+s}
\]
has degree at most \(n-1\), since the numerator vanishes at \(-s\).
On \(0\le t\le R^2\), the product \((t+s)p_s(t)\) belongs to \([1-\rho,1+\rho]\) with \(\rho=1/\cosh(2x_s)<1\).
Therefore the common expected polynomial lies between \((1-\rho)B_A(s)\) and \((1+\rho)B_A(s)\), and also between the analogous comparison bounds.
Eliminating it gives (2) since \((1+\rho)/(1-\rho)=\coth^2 x_s\).
No simultaneous diagonalization of the two expected resolvents was used.

Differentiate the operator logarithms in the scalar shift.
Their difference after expectation tends to zero in norm at infinity by subtracting \(\log s\) on both sides.
Integration of (2) gives (3) because
\(1-\tanh^2 x=1/\cosh^2 x\) and \(\coth^2 x-1=1/\sinh^2 x\).
The integrals converge in norm since both resolvents are bounded by \(1/v\) and the weights decay at infinity.

### Resolving the logarithm at the inverse squared order

For \(v\ge\delta\), use \(M_{\widehat A}(v)\le\Lambda/\delta\) in (3).
Under \(x=x_v\) one has \(v=R^2\sinh^2(x/n)\), so
\[
  \frac{dv}{\delta}=\frac{\sinh(2x/n)}{n\sinh^2(1/n)}\,dx
                       \le 2x e^{2x/n}\,dx .
\]
On \(x\ge1\) either weight in (3) is bounded by \(C e^{-2x}\).
Since \(n\ge2\), the integrated bound from \(x_s\ge1\) is at most \(C\Lambda(1+x_s)e^{-x_s}\).
For \(v<\delta\), both \(vM_A(v)\) and its hatted counterpart are increasing in \(v\).
At \(\delta\) each is at most \(\coth^2(1)\Lambda\) by (2).
Integrating the absolute derivative difference below \(\delta\) now costs at most \(\coth^2(1)\Lambda\log(\delta/s)\).
This proves (4).

For (5) use instead
\(M_{\widehat A}(v)\,dv\le (2R D_0/n)\cosh(x/n)\,dx\).
The positive side of (3) is bounded at all scales by
\[
       \frac{2R D_0}{n}\int_0^\infty\frac{dx}{\cosh x}
                       =\frac{\pi R D_0}{n},
\]
using \(\cosh(x/n)\le\cosh x\) and the primitive \(2\arctan(e^x)\).
For \(x_s\ge1\) the integrand in either bound, apart from \(2R D_0/n\), is at most \(C e^{-(2-1/n)x}\).
Below that scale use (4) and \(\Lambda\le D_0\sqrt\delta\le D_0 R\sinh(1)/n\).
The near-unit integral assertion follows by adding the localization error \(O(1/\lfloor L/2\rfloor)\) in C2264 (2) to (5) at \(\delta\).
This concerns precisely its centered comparison operator and the indicated positive shift.

### Why the full minimizing matrix gives the response

The scalar identification in (6) follows from E8 (4).
For its matrix assertion let \(c,b\) be a minimizing pair at \(\varepsilon=\sqrt{s}\), let \(u=(C_c+\eta)^{-1}a\) and put \(G=u+i\varepsilon b\).
By [E8 (8)](Yin_C_E0008_v1.md#global-order-and-the-limit-at-zero), the Hermitian parts of \(c^{1/2}G c^{1/2}\) commute and their squares sum to \(I\).
It follows that this matrix is unitary, whence
\[
                G^{-1}=cG^*c=a-i\varepsilon I-\eta(G).
\]
Here (1) of E8 gives \(cbc=I+\eta(b)\).
The physical matrix \(G_0=\widehat E((S-i\varepsilon I)^{-1})\) satisfies the same equation by the [semicircular resolvent identity](../audits/literature/Kar26/Yin_U001.md#faithful-setting) with the opposite sign for the resolvent used there.
Both matrices have strictly positive imaginary part.

For completeness the uniqueness at this use follows by a strict matrix contraction.
For either solution \(H\), write \(V_H=\operatorname{Im}H\).
Taking imaginary parts of the inverse gives
\[
       V_H=H(\varepsilon I+\eta(V_H))H^*
           =H^*(\varepsilon I+\eta(V_H))H .
\]
Subtract the inverse equations to obtain \(G-G_0=G\eta(G-G_0)G_0\).
Thus \(Z=V_G^{-1/2}(G-G_0)V_{G_0}^{-1/2}\) satisfies
\[
  Z=\sum_j L_j Z R_j,\quad
      L_j=V_G^{-1/2}G a_j V_G^{1/2},\qquad
      R_j=V_{G_0}^{1/2}a_j G_0 V_{G_0}^{-1/2}.
\]
The two identities for \(V_H\) imply \(\sum L_jL_j^*<I\) and \(\sum R_j^*R_j<I\), respectively.
Factoring the right-hand side through the block diagonal with copies of \(Z\), its norm is bounded by \(\|Z\|\) times the product of the row and column norms, strictly less than \(\|Z\|\) if \(Z\ne0\).
So \(G=G_0\).
Taking the imaginary part and dividing by \(\varepsilon\) proves (6).
The sufficient response bound now follows from E8 (5).

### The nonnormal case

Use \(H_z=\begin{pmatrix}0&P-zI\\ P^*-\bar z I&0\end{pmatrix}\).
The two diagonal blocks of \(H_z^2\) have identical scalar laws by trace cyclicity on their powers and polynomial approximation.
Thus the normalized logarithm of \(H_z^2+sI\) is \(2 U_P^s(z)\), and the same statement holds on the free side.
For the minimizing \(b_s=\begin{pmatrix}x&w\\ w^*&y\end{pmatrix}\) in size \(2m\), (6) and equality of the two trace laws give
\(\operatorname{tr}_m x=\operatorname{tr}_m y=\operatorname{tr}_{2m}b_s\).
Only this equality of traces is needed.

For the two Hermitian dilations of each pair \(D_j,iD_j\), the sum of their covariance terms on \(b_s\) is
\[
              2\operatorname{diag}(D_j y D_j^*,D_j^* x D_j).
\]
The off-diagonal entries cancel.
Test against \(b_s\) in normalized trace.
Condition (7) and cyclicity give for their sum over \(j\) a lower bound \(\gamma\operatorname{tr}_m x\operatorname{tr}_m y\).
All other contributions are nonnegative traces of Hermitian squares after conjugation by \(b_s^{1/2}\).
Therefore the inequality of E8 (5) holds **at every minimizing matrix** with constant \(\gamma\), which is all its proof at (8) needs.
This avoids assuming that an off-diagonal dilation has the required coercivity on every positive trial.

Consequently \(M_{\widehat A}(v)\le1/\sqrt{\gamma v}\) for the squared dilation.
Integrating from zero to \(s\) costs at most \(2\sqrt{s/\gamma}\).
The comparison potential at zero regularization is finite by this integral and monotone spectral calculus.
Half the sum of this bound and (5) proves (8).
For the distributional assertion use the defining identity \(\mu^{\rm Br}_{\widehat P}=(2\pi)^{-1}\Delta U_{\widehat P}\), move the Laplacian to the test function and apply (8).
There is no passage to the perturbed potential at zero.

For the circular example take \(m=1\), \(D_1=1/\sqrt2\), with just the indicated pair and \(P_0=z=0\).
Then \(\gamma=1\).
The covariance of the dilation sends \(I\) to \(I\), so the unique positive imaginary solution is \(i y I\) with \(y=(\sqrt{4+\varepsilon^2}-\varepsilon)/2\), by substitution.
The free response is \(y/\sqrt s\).
Thus \(U_{\widehat P}^s(0)-U_{\widehat P}(0)\sim\sqrt s\) by integration, giving the stated order at \(\delta\).
Larger matrix examples include all \(D_j=E_{kl}/\sqrt{2m}\) indexed by pairs \(k,l\), where (7) is equality with \(\gamma=1\).

### Sharpness and scope

**Two extremizers for the same free comparison.**
Use the involution test behind [C2263](Yin_C_A2263_v1.md#splitting-at-the-free-kernel) and the circle product calculation in [C2264](Yin_C_A2264_v1.md#powers-and-examples).
Here both extreme perturbations can be realized by selfadjoint affine sums.
Take \(n=L+1\), let \(z\) be uniform on the \(n\) roots of \(\xi\), \(\xi=1\) or \(-1\), and put
\[
  u=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
  v=\begin{pmatrix}0&\bar z\\z&0\end{pmatrix},\quad
  T=(R/2)(u-v).
\]
Use averaged normalized matrix trace.
The two symmetries have zero trace.
Every alternating centered product of odd length has trace zero, and one of length \(2j\) has trace a multiple of \(\mathbb E\operatorname{Re}(z^j)\).
Thus these pairs are \(2L\)-free and their common free comparison uses a uniform circle variable.
Here \(A=T^2=(R^2/2)(1-\operatorname{Re}z)I\).
Consequently \(T_n(1-2A/R^2)=\xi I\) in the two finite models.
Both sides of the residual estimate are attained with opposite signs, so the ratio of the two resolvents is exactly \(\coth^2(x_s)\) for plus over minus.
Indeed the common polynomial expectation is \((1-\rho)B_{A_+}=(1+\rho)B_{A_-}\).

With \(u_s=x_s/n\), the pointwise identity
\(A+sI=(R^2/4)e^{2u_s}|1-e^{-2u_s}z|^2 I\)
gives
\[
 D_\xi(s)=\frac2n\log|1-\xi e^{-2x_s}|,\qquad
 M_{\widehat A}(s)=\frac1{\sqrt{s(R^2+s)}} .
\]
Use the product over the \(n\) roots, the zero average of the convergent logarithm series on the circle, and differentiation of the free expression.
Thus \(D_0=1/R\) works in the response bound.
The scale \(1/n\) at \(x_s=1\), the logarithmic factor as \(x_s\downarrow0\) on the negative side and the exponential factor \(e^{-2x_s}/n\) for large \(x_s\) already occur here.
The extra mass at zero in the plus model is \(1/n\).
In particular these estimates do not remove the \(1/L\) rank window.

Taking the direct sum of the two models over \(B=\mathbb C^2\) with equal scalar weights and interchanging the summands gives the same scalar joint law and unchanged individual \(B\)-valued marginal laws, but interchanges the two distinct diagonal entries of \(B_A(s)\).
The conditional assertion (2) therefore distinguishes data lost by scalar spectral tests and by keeping only uncoupled one-color resolvents.
The argument uses no group quotient or reduction by free subordination.

**Finite freeness with actual semicircular marginals.**
Here is a separate example showing that the input to (6) need not be exactly free.
Take the free product of the dihedral group of order \(2n\) on reflections \(u_1,u_2\) with two further groups of order two generated by \(v_1,v_2\).
Use the group trace and \(M_i=W^*(u_i,v_i)\), \(i=1,2\).
Every alternating product of nonidentity elements in the two color subgroups with at most \(2n-1\) factors is nonidentity.
Indeed write each individual word in reduced form in \(u_i,v_i\).
In a word containing a new reflection, two consecutive new letters of the same type are separated by a nonempty alternating string of old reflections of length at most \(2n-1\).
This string cannot be the identity in the dihedral group.
Adjacent new letters of different types cannot cancel even if the old string is empty.
Thus the free product normal form retains a new letter.
With no new letters the dihedral relation still requires length at least \(2n\).
The vanishing extends from centered group sums to the von Neumann algebras by separate normality, subtracting scalar expectations in each variable.

Each \(z_i=u_iv_i\) is Haar and \(t_i=(z_i+z_i^*)/2\) commutes with \(u_i\).
Also \(\tau(u_i f(t_i))=0\) for bounded measurable \(f\), first from the reflection words \(u_i z_i^k\) and then by normality.
The continuous arcsine law of \(t_i\) can be sent by its distribution function and the quantile of the absolute standard semicircular law to a nonnegative function \(f(t_i)\) of that law.
Hence \(X_i=u_i f(t_i)\) is standard semicircular with sign \(u_i\).
The two signs witness failure of exact freeness.
More precisely let \(b=\tau(f(t_i))>0\).
The coefficient of \(u_i\) in \(X_i\) is \(b\).
For a strictly alternating word of length \(2n\), any terms using a new reflection still have zero trace.
In fact consecutive new letters of the same type lie within an odd number of consecutive color blocks, at most \(2n-1\), so the same no-cancellation argument applies.
Only the old letters contribute, with trace \(b^{2n}\), by the dihedral relation.
The conclusion for \(X_i\) follows by separate normality of this multilinear identity on centered elements.
Consequently the moment of degree \(2n\) of \(X_1+X_2\) differs from its free counterpart by \(2b^{2n}\).
Every other word at this degree has adjacent equal colors and reduces to a word of length at most \(2n-1\).
Thus the regularized log comparison is nontrivial even with these exact semicircular marginals, by the convergent power series at large \(s\) for \(\log(I+(X_1+X_2)^2/s)\).

**Comparison with the previous bounds and their exclusions.**
For two colors each bounded selfadjoint input of norm at most two is a sum of two unitary elements of its own algebra, by taking \(U=X/2+i(I-X^2/4)^{1/2}\) and \(U^*\).
The affine matrices therefore fit C2264 (3) with \(k=1\) and fixed linearization cost for fixed coefficient sizes.
For the normalized logarithm divide that estimate by the input dimension and multiply by two.
At \(s\asymp L^{-2}\) its lower error has order \((1+\log L)/L\) for a fixed positive norm bound, while (5) gives \(O(1/L)\).
At \(s=L^{-1}\), \(x_s\) grows as \(\sqrt L\) for fixed \(R\).
The full estimate also allows more than two colors.
Under (7) the improvement applies on compact sets of complex shifts to nonnormal polynomials such as the circular pencil.
The hypothesis on the comparison is then proved from the parent, with no density assumption on the perturbation.

The following limitations explain the role of the original countermodels.

* With word length comparable to \(L\), the matched degree for \(T^*T\) stays bounded and can be zero.
  Nothing in (1)–(8) discounts a positive integer nullity jump by treating it as a small change in rank.
  In particular the [recovery words of C2261](Yin_C_A2261_v1.md#statement) for commuting marks may give the zero commutator difference in the perturbed group and an injective word difference in the free group.
  Indeed for the two standard generators of \(\mathbb Z^2\) the recovery words cannot commute in the free group.
  Commuting nontrivial words preserve the translation axis of either one in the Cayley tree and act on it by translations.
  This action on the axis is faithful since a vertex stabilizer is trivial, so they would generate a cyclic group, impossible for their images.
  The nontrivial free commutator has infinite order, so its difference from the identity is injective.
* Every logarithm on the perturbed side has a positive shift.
  Even under the response bound a shift \(s=\exp(-c L)\) with \(c>0\) allows order-one loss, and \(s=\exp(-c 2^{L/2})\) allows more.
  At a fixed \(L\) the lower bound deteriorates without limit.
  This is compatible with the [measurable half-projection example](Yin_C_A2270_v1.md#other-half-projections) and its nonvanishing loss even with both kernels trivial.
  In that example C2270 (1) with \(C_0=0,\lambda=1\) separates the limiting logarithms by at least \(\log 2\), so a shift-uniform vanishing estimate on such general inputs would be false.
  No omitted-zero conclusion is drawn on the torsion families of [C1114](Yin_C_A1114_v1.md#statement) or [C2179](Yin_C_A2179_v1.md#statement), or from infinite order of the single unitary in [C2209](Yin_C_A2209_v1.md#statement).
  In particular a singular law with divergent negative logarithm cannot itself satisfy the response hypothesis, since the assumed derivative is integrable at zero.
* The limit of \(s(A+sI)^{-1}\) is the **full** kernel projection, by spectral calculus.
  For \(A=T^*T\) this is \(I-T^\dagger T\).
  Substituting a proper central cut of that projection as in [L168](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance) fails this identity and changes the limiting trace.
  No bound relies on an arbitrarily selected subprojection.

Thus the stronger comparison concerns positive-scale capacity and the free limiting potential.
It is not a claim of improved algebraic rank accuracy, sublinear complexity of a recovery word or uniform control of arithmetic omitted-zero determinants.
It achieves the perturbation component of option 1(b) together with the common parent on the whole selfadjoint cone.
The rational-denominator alternatives and the other Tasks retain their own scopes.

## Current assessment

[Selected decision](#decision-reviewed-conditional-response)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:50 |
| status | open |
| reason | The proposed proof and its applicability to the original contract await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matrix inequalities (1)–(8), sharp models, positive-scale comparisons including the nonnormal case, and the precise limitations. |
| argument | [Argument](#argument) | Matched conditional moments, relative polynomial estimate, integration, recovery of the matrix optimizer, perturbation estimates and all sharpness checks. |
| dependency | [E8](Yin_C_E0008_v1.md#decision-reviewed-adjoint-choice) | The parent on the full domain, global value, all minimizing pairs, their equation (8) and the response estimate. |
| dependency | [Kar26 U001](../audits/literature/Kar26/Yin_U001.md#faithful-setting) | Semicircular Dyson equation in the faithful tracial setting, with the sign reversed for the resolvent used here. |
| dependency | [C2264](Yin_C_A2264_v1.md#decision-reviewed-local-logarithms) | Two-measurement Brown localization and comparison with the earlier unitary-letter logarithm estimates. |
| dependency | [C2261](Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) | Recovery words and preservation of the subgroup used to test the word-length restriction. |
| dependency | [C2270](Yin_C_A2270_v1.md#decision-reviewed-spectral-scales) | The injective measurable example and the depth of its logarithmic obstruction. |

### Decision reviewed-conditional-response

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:02 |
| status | proved |
| reason | R9 checked the matrix comparison, the scale selected by the minimizing pair, the nonnormal estimates and sharpness, including the limits on all zero-scale uses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matrix inequalities (1)–(8), sharp models, positive-scale comparisons including the nonnormal case, and the precise limitations. |
| argument | [Argument](#argument) | Matched conditional moments, relative polynomial estimate, integration, recovery of the matrix optimizer, perturbation estimates and all sharpness checks. |
| dependency | [E8](Yin_C_E0008_v1.md#decision-reviewed-adjoint-choice) | The parent on the full domain, global value, all minimizing pairs, their equation (8) and the response estimate. |
| dependency | [Kar26 U001](../audits/literature/Kar26/Yin_U001.md#faithful-setting) | Semicircular Dyson equation in the faithful tracial setting, with the sign reversed for the resolvent used here. |
| dependency | [C2264](Yin_C_A2264_v1.md#decision-reviewed-local-logarithms) | Two-measurement Brown localization and comparison with the earlier unitary-letter logarithm estimates. |
| dependency | [C2261](Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) | Recovery words and preservation of the subgroup used to test the word-length restriction. |
| dependency | [C2270](Yin_C_A2270_v1.md#decision-reviewed-spectral-scales) | The injective measurable example and the depth of its logarithmic obstruction. |
| review | [R9](../audits/reviews/Yin_R_E0009_v1.md#finding) | Independent review of the statement, argument, actual dependencies and scope for the original Task. |
