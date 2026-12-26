---
author: Yin
---

# Resolvents of an affiliated operator similar to a nontrivial dilation

A scalar commutation relation gives two possibilities for a single left fraction.
Either every nonzero scalar test on its denominator and numerator fails, or the full logarithm of the pencil is affine in the logarithm of the radius, with a slope determined by the two ends of the singular laws of powers.
An invariant splitting also applies to the commutation pair and to all the monomials with a resolvent in the logarithmic ring.

I obtained the result for Yin on 26 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It addresses the [scalar choices in C1983](Yin_C_A1983_v1.md#three-entries-with-a-common-denominator) and identifies the proportions escaping in each direction in [C1961 (2)](Yin_C_A1961_v1.md#statement) under a one-resolvent hypothesis.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, \(U=L^0(M)\) its affiliated algebra, and
\(\mathcal L=\{x\in U:\tau\log^+|x|<\infty\}\), using \(\log^+0=0\).
Use \(\ell(A)=\tau\log|A|\) on \(\mathcal L\), with a kernel contributing \(-\infty\), and \(\mu_A\) for Brown probability.
In a nonzero projection corner use its normalized trace for Brown probability.
Let \(X,S\in U^\times\) with
\[
                        S X S^{-1}=c X,\qquad c>1 .
\]
Each \(1-zX\), \(z\in\mathbb C^\times\), is an affiliated unit.
Write \(R_z(X)=(1-zX)^{-1}\).

### The dichotomy

Suppose \(R_w(X)\in\mathcal L\) for one nonzero \(w\).
Then for all \(z\ne0\), \(R_z(X)\in\mathcal L\).
For a common \(0\le p\le1\),
\[
 \begin{split}
         \mu_{R_z(X)}&=p\delta_1+(1-p)\delta_0,\\
      (1-zX)(1-wX)^{-1}&\in\mathcal L^\times,\qquad
     \ell\big((1-zX)(1-wX)^{-1}\big)=(1-p)\log|z/w| .
 \end{split}                                                         \tag{1}
\]
There are complementary idempotents \(E,1-E\) in \(U\), of ranks \(p,1-p\), commuting with \(X\) and every \(B\in U\) with \(B X=a X B\) for some \(a\in\mathbb C^\times\).
Complementarity here is algebraic on right affiliated columns.
The two range projections need not be orthogonal.
On the image of \(E\), \(X\) belongs to the corner logarithmic ring and has Brown probability \(\delta_0\).
On the image of \(1-E\), the same holds for \(X^{-1}\).
These assertions concern the nonzero corners.
In particular, for every \(C>0\),
\[
 \begin{split}
   \lim_{n\to\infty}\tau\mathbf1_{(0,e^{-Cn}]}(|X^n|)&=p,\\
   \lim_{n\to\infty}\tau\mathbf1_{[e^{Cn},\infty)}(|X^n|)&=1-p,\\
    \lim_{n\to\infty}(1-\zeta_n X^n)^{-1}&=E\quad\text{in measure}
             \qquad(e^{-Cn}\le|\zeta_n|\le e^{Cn}).
 \end{split}                                                         \tag{2}
\]
Each inverse in the last line belongs to \(\mathcal L\).
In particular \(E\) depends only on \(X\), is unchanged on replacing \(X\) by any nonzero scalar multiple and is replaced by \(1-E\) on inversion.

### Pencils over the logarithmic ring

Write \(X=A^{-1}B\) for \(A,B\in\mathcal L\cap U^\times\).
Then \(A-zB\) is a unit of \(\mathcal L\) for one nonzero \(z\) if and only if both of the following hold.

* At least one \(R_w(X)\) with \(w\ne0\) belongs to \(\mathcal L\).
* The **row** \([A\ B]\) has a right inverse over \(\mathcal L\), equivalently \((AA^*+BB^*)^{1/2}\in\mathcal L^\times\).

In that case for every \(z\ne0\),
\[
             \ell(A-zB)=\ell(A-B)+(1-p)\log|z| .                  \tag{3}
\]
In particular \(A\) is a unit of \(\mathcal L\) exactly for \(p=1\), and \(B\) exactly for \(p=0\).
If either test fails, \(\ell(A-zB)=-\infty\) for every \(z\ne0\), with no kernel at any of them.
For \(X=B A^{-1}\), replace the row test by a left inverse of the column \((A,B)^{\mathsf T}\), equivalently invertibility of \((A^*A+B^*B)^{1/2}\) in \(\mathcal L\).

There is one useful obstruction involving the other direction of a commutation pair.
If \(A,B\in\mathcal L\cap U^\times\) themselves satisfy \(A B=q B A\) with \(0<q\ne1\), then
\[
             \ell(A-zB)=-\infty\qquad (z\in\mathbb C).
                                                                    \tag{4}
\]
Thus if \(B A^{-1}\) has even one nonzero resolvent parameter as in (1), the column of \(A,B\) has divergent negative logarithm.
For \(A^{-1}B\) the corresponding conclusion is on the row.

### Simultaneous directions

Let \(P Q=e^{-d} Q P\) for \(P,Q\in U^\times,\ d>0\), and use \(W_{(i,j)}=e^{d i j/2}P^i Q^j\).
Take any finite list of nonzero lattice vectors \(v\) for which \(W_v\) has one resolvent as in (1).
The corresponding idempotents \(E_v\) commute with each other and with every monomial.
For each sign choice form the product of \(E_v\) for a plus and \(1-E_v\) for a minus.
If that product is nonzero, the signed vectors lie in one **open** half-plane through zero.
On that product range, the monomial of every nonzero nonnegative integer combination of the signed vectors belongs to the corner logarithmic ring and has Brown probability \(\delta_0\).
For any nonzero lattice direction in their real cone the corresponding assertion therefore holds for some positive power.
No resolvent hypothesis on those additional monomials in the whole algebra is needed.

## Argument

### Passing to a bounded set of Brown parameters

The positive-dimensional eigenmodules of \(X\) at finitely many distinct eigenvalues are in direct sum by interpolation.
Similarity preserves their dimensions by the affiliated column identities.
A nonzero eigenvalue would supply arbitrarily many such modules of the same positive dimension by dilation, impossible in trace one.
Thus \(1-zX\) has zero kernel and hence is an affiliated unit by polar decomposition and finiteness.
The same reasoning applies to every positive power of \(X\).
We use [the logarithmic ring and multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), [Brown potential and invariant corners](../audits/literature/HS07/Yin_U002.md#hs07-u002), and [similarity invariance in C1504 (1)](Yin_C_A1504_v1.md#statement).
In particular \(D\in\mathcal L\) belongs to \(\mathcal L^\times\) exactly when \(\ell(D)>-\infty\).

Rescale \(X\) so \(R=R_1(X)\in\mathcal L\).
For \(z\ne0\) put \(f_z(r)=r/(z+(1-z)r)\), a transformation of the Riemann sphere.
Then
\[
       D_z=(1-zX)(1-X)^{-1}=z+(1-z)R,\qquad
                  R_z(X)=R D_z^{-1}.                              \tag{5}
\]
For almost every \(z\) in the plane \(D_z\in\mathcal L^\times\).
Indeed the logarithmic potential of \(\mu_R\) is finite almost everywhere by local integrability of the negative logarithm and the integrable positive logarithm of \(\mu_R\).
For \(z\ne1\) use the potential at \(z/(z-1)\), which preserves null exceptional sets under this change of variable off its pole.

Whenever \(D_z\) is such a unit, we have
\[
                        \mu_{R_z(X)}=(f_z)_*\mu_R.                  \tag{6}
\]
Indeed the image probability has finite positive logarithm since the denominator has integrable negative logarithm.
For a scalar \(\xi\), subtract \(\ell(D_z)\) from \(\ell(R-\xi D_z)\).
By multiplication this gives \(\ell(R D_z^{-1}-\xi)\).
The numerator is affine in \(R\), so by the Brown formula the difference is
\(\int\log|f_z(r)-\xi|\,d\mu_R(r)\), including when the value is \(-\infty\).
A constant numerator gives the same formula directly.
Uniqueness of the Brown probability proves (6).

Choose \(z\) for which the two denominator tests at \(z,cz\) hold.
Since \(S R_z(X)S^{-1}=R_{cz}(X)\), C1504 gives equality of the two measures in (6).
Now \(f_{cz}=f_z\circ f_c\) and \(f_z\) is bijective on the sphere.
Thus \(\mu_R\) is invariant under \(f_c\).
The coordinate \(r\mapsto 1-1/r\) turns this into multiplication by \(c\).
The annuli \(c^n\le |s|<c^{n+1}\) in that coordinate have equal mass for all integers \(n\), so their mass vanishes.
This proves concentration on \(r=0,1\).
At those points \(z+(1-z)r\) takes the two nonzero values \(z,1\).
Hence all denominator tests now hold by the Brown formula, proving (1) by (5)–(6) and undoing the rescaling.

### Algebraic splitting and limits

Keep the normalization \(w=1\).
Use [C1505 (1)–(3)](Yin_C_A1505_v1.md#statement) for \(R\) on the singleton sets \(\{1\},\{0\}\).
Their invariant projections \(p_1,p_0\) have meet zero and join the identity.
On affiliated columns this gives a direct decomposition into their two image modules, since the image of the row of projections is the module of their join.
It gives an affiliated idempotent \(E\) with image \(p_1U\) and kernel \(p_0U\), by composing the inverse addition map with projection to the first summand.
Indeed any right module endomorphism of \(U\) is left multiplication by its value on the unit.
The idempotent commutes with \(R\) and hence with \(X=1-R^{-1}\).
We use the same corner assertions for every nonzero summand, omitting a zero summand.

On \(p_1\) the restriction of \(R\) has Brown probability \(\delta_1\), so its inverse is in the corner logarithmic ring.
Thus \(X\) there belongs to that ring with Brown probability \(\delta_0\).
For example compute \(\ell(X-\xi)\) on that corner by subtracting \(\ell(R)\) from \(\ell((1-\xi)R-1)\) with normalized trace.
The result is \(\log|\xi|\) for every \(\xi\).
On \(p_0\) the restriction of \(1-R\) has Brown probability \(\delta_1\), and \(X^{-1}=1-(1-R)^{-1}\).
This gives the other assertion.
The same reasoning applies to each smaller invariant submodule of either type, since the Brown probabilities on invariant corners are dominated after weighting by their traces.

By [C1505 (5) and the singular law of powers](Yin_C_A1505_v1.md#statement), on \(p_1\) the laws of \(|X^n|^{1/n}\) for the restricted operator converge to \(\delta_0\).
On \(p_0\) the same holds for the restricted inverse.
For each fixed \(C>0\), the trace of the full small spectral projection of \(|X^n|\) at \(e^{-Cn}\) therefore has lower limit at least \(p\).
Indeed the corresponding restricted low space projects injectively onto the full low space.
On that restricted space \(X^n\) has norm at most \(e^{-Cn}\), which excludes a nonzero intersection with the full strictly higher spectral space.
The bound on the restriction is valid on the Hilbert space because its product with that spectral projection is bounded in the affiliated algebra and \(X^n\) is closed.
By inversion the full high spectral mass at \(e^{Cn}\) has lower limit at least \(1-p\).
The two projections are disjoint, proving the two limits.
Fixed rescaling of \(X\) leaves the conclusions valid by using a larger \(C\) in both lower bounds.

By factoring \(1-\zeta_n X^n\) into scalar linear shifts all the inverses in (2) belong to \(\mathcal L\).
On \(p_1\) we have \(\zeta_n X^n\to0\) in measure by the restricted power law with a larger \(C\).
On \(p_0\) one has \(\zeta_n^{-1}X^{-n}\to0\) in measure.
Inversion of \(1-Z_n\) when invertible and \(Z_n\to0\) in measure gives a limit of the identity.
Indeed on a cut of trace tending to the total trace with \(\|Z_n\|\) there tending to zero, \(1-Z_n\) is bounded below by \(1-o(1)\).
On the image of that cut the inverse differs from the identity by \(o(1)\) in norm, and polar decomposition preserves the trace of the cut.
This proves the claim on inversion.
Use also \((1-B)^{-1}=1-(1-B^{-1})^{-1}\) for invertible \(B,1-B\).
Thus the two restricted limits are one and zero.
Multiplying on the right by \(E\) and \(1-E\) respectively gives (2) by continuity of multiplication in measure, as in [C1505](Yin_C_A1505_v1.md#a-decreasing-determinant-increment).

This argument proves the same limit for the original unscaled \(X\) by adjusting \(\zeta_n\).
It gives \(E\) for any scalar multiple, and \(1-E\) for the inverse by the preceding identity.
Finally \(B X=a X B\) implies
\[
             B(1-X^n)^{-1}=(1-a^n X^n)^{-1} B .
\]
Passing to the limit proves commutation with \(E\), even for noninvertible \(B\).

### Which pencils have a finite value?

For \(X=A^{-1}B\), if \(A-zB\in\mathcal L^\times\), its inverse times \(A\) is \(R_z(X)\).
Also \([A\ B]\) has the right inverse with entries \((A-zB)^{-1},-z(A-zB)^{-1}\).
Conversely, using any right inverse with entries \(U_1,U_2\in\mathcal L\) gives
\[
        (A-zB)^{-1}=R_z(X)U_1+z^{-1}(R_z(X)-1)U_2\in\mathcal L .
\]
Factoring \([A\ B]=N V\) with \(N=(AA^*+BB^*)^{1/2}\) and \(V V^*=1\) gives the equivalence with the test on \(N\).
Here \(N\) is in \(\mathcal L\) since \(N=[A\ B]V^*\), and is injective by the hypothesis on \(A\).
A right inverse therefore gives \(N^{-1}\in\mathcal L\) on multiplying by \(V\), and conversely \(V^*N^{-1}\) works.

Since \(A-zB=(A-B)(1-X)^{-1}(1-zX)\), (1) gives (3).
The identities \(A=(A-B)R_1(X),\ B=(A-B)(R_1(X)-1)\) give the tests at the two ends by their Brown probabilities.
For the right fraction \(X=B A^{-1}\), \(A-zB=(1-zX)A\).
The same proof uses a left inverse of the column, obtaining \((A-zB)^{-1}=U_1 R_z(X)+z^{-1}U_2(R_z(X)-1)\), and now \(A=R_1(X)(A-B)\), \(B=(R_1(X)-1)(A-B)\).
This proves all assertions for the pencils.

If \(A B=q B A\) as in (4), conjugation by \(B A^{-1}\) sends both \(A\) and \(B\) to \(q^{-1}\) times themselves.
Thus \(A-zB\), if a unit of \(\mathcal L\), would violate [C1328 (3)](Yin_C_A1328_v1.md#statement) for this conjugation, using the inverse conjugator if needed.
Indeed the absolute truncated logarithmic cost of the conjugator is \(o(T)\) by bounded convergence, and the cost of a unit of \(\mathcal L\) is bounded.
This proves (4).
Both ratios are themselves similar to nontrivial dilations by conjugation by \(A\) or its inverse, so the two pencil criteria give the indicated failures for the column and row.

### Simultaneous choices

By [the monomial law in C1962](Yin_C_A1962_v1.md#oriented-products), every nonzero direction admits a nontrivial dilation by conjugation by a transverse monomial or its inverse.
All monomials commute up to nonzero scalars, so each \(E_v\) commutes with them.
By (2) each \(E_v\) then commutes with all the other idempotents, by continuity in measure and commutation with their approximants.
The products for different choices kill one another and sum to one by distributivity.

On a nonzero product range take its orthogonal range projection and work in that corner.
Each signed monomial \(W_{\pm v}\) restricts to a unit of the affiliated corner with finite positive logarithm and Brown probability \(\delta_0\).
Indeed the range is invariant for all monomials and their inverses, and is contained in the indicated summand for each individual test.
Thus the restriction of each signed monomial has full logarithm \(-\infty\).

If the signed vectors were not in any open half-plane through zero, their convex hull would contain zero, by separating the closest point of that hull from zero otherwise.
There would then be a nontrivial nonnegative **integer** combination equal to zero.
To see this, take a convex representation of zero with minimal support.
Its augmented vectors with extra coordinate one are linearly independent since otherwise varying the coefficients along a dependence would remove a positive entry.
The coefficients are therefore rational and can be cleared.
On the corner, multiplication of the corresponding signed monomials would give a nonzero scalar, contradicting multiplicativity of logarithmic determinants since every factor belongs to the corner logarithmic ring with determinant zero.

For a nonzero nonnegative integer combination of the signed vectors, the corresponding monomial belongs to the corner logarithmic ring by multiplication.
It is similar to a nontrivial dilation there, since every transverse monomial and its inverse still preserve that range.
By C1504 its Brown probability is invariant under that dilation and hence equals \(\delta_0\), by the annulus argument.
For a nonzero lattice vector in the real cone, take a representation of minimal support with positive real coefficients.
Again linear dependence permits eliminating a positive coefficient, so the coefficients of that representation are rational.
Clearing them gives the result for a positive power, since \(W_v^n=W_{nv}\).

## Current assessment

[Selected decision](#decision-reviewed-dilation-resolvents)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:22 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Resolvent dichotomy, measures and powers, two orientations of ordinary fractions, joint obstruction and restrictions of signed lattice directions. |
| argument | [Argument](#argument) | All proofs, including fractional linear changes, invariant corners, convergence and the cone argument. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown measure invariance under arbitrary affiliated similarity when both operators belong to the logarithmic ring. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown splitting on the original algebra, invariant submodules, continuity of measure operations and the limit law of roots of singular values of powers. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Absolute cost of two units commuting up to a nontrivial positive scalar. |
| dependency | [C1962](Yin_C_A1962_v1.md#decision-reviewed-log-area) | Monomial law and dilations in the lattice of two powers. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity for affiliated operators. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential including its uniqueness and invariant corner rule. |
| support | [C1983](Yin_C_A1983_v1.md#three-entries-with-a-common-denominator) | Scalar tests motivating the two orientations. |
| support | [C1961](Yin_C_A1961_v1.md#statement) | Earlier escape estimate before splitting the two ends. |

### Decision reviewed-dilation-resolvents

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:27 |
| status | proved |
| reason | I accept the proof under the one-resolvent hypothesis for the splitting and with the additional row or column condition in the pencil test.
The idempotents act on affiliated modules and need not be orthogonal.
For a real cone the claim for lattice directions is on a positive power. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Resolvent dichotomy, measures and powers, two orientations of ordinary fractions, joint obstruction and restrictions of signed lattice directions. |
| argument | [Argument](#argument) | All proofs, including fractional linear changes, invariant corners, convergence and the cone argument. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown measure invariance under arbitrary affiliated similarity when both operators belong to the logarithmic ring. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown splitting on the original algebra, invariant submodules, continuity of measure operations and the limit law of roots of singular values of powers. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Absolute cost of two units commuting up to a nontrivial positive scalar. |
| dependency | [C1962](Yin_C_A1962_v1.md#decision-reviewed-log-area) | Monomial law and dilations in the lattice of two powers. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity for affiliated operators. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential including its uniqueness and invariant corner rule. |
| support | [C1983](Yin_C_A1983_v1.md#three-entries-with-a-common-denominator) | Scalar tests motivating the two orientations. |
| support | [C1961](Yin_C_A1961_v1.md#statement) | Earlier escape estimate before splitting the two ends. |
| review | [R1955](../audits/reviews/Yin_R_A1955_v1.md#finding) | Independent review of the dichotomy, similarity and Brown measures, both ends of the power laws, the two orientations and the simultaneous cone assertion. |
