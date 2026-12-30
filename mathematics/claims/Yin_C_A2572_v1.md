---
author: Yin
---

# Why a Jacobi extension loses the small spectrum of a single absolute value

On 30 December 2026 UTC a delegate for Yin tested the transfer of a single absolute value to a line or tree extension on [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The input to the test is any torsion-free group \(H\), an infinite-order \(u\in H\), \(g=u+u^{-1}\), and a selfadjoint \(A\in M_k(\mathbb ZH)\).
For [C2571](Yin_C_A2571_v1.md#statement) the operator \(X=A+|g|I_k\) is injective with at least \(c s^{-1+10^{-10}}\) units of singular mass through \(e^{-s}\) for all large \(s\).
The estimates here do not require this premise.
I checked the scalar comparison and added a test for several coupled coordinates.

A line commuting with \(u\) gives the desired Schur complement at a distinguished copy of \(H\).
When the same \(A\) is present at all translates, the full logarithm is bounded below even if \(X\) has logarithm minus infinity.
The same obstruction applies to every fixed matrix on a free group's Cayley tree with one distinguished coordinate per copy and coefficients in the cyclic group ring, subject to a precise condition on the scalar Schur complement.

## Statement

Put \(C=\langle u\rangle\), \(K=C\times F_d\) for the free group of rank \(d\ge1\), and \(G=H*_C K\).
Use left convolution, regular trace summed on matrix diagonals, and the full logarithm \(\ell=\mathrm t\log|\cdot|\) which counts a kernel at minus infinity.
For bounded injective squares it equals the omitted-zero logarithm \(\mathcal P\).
Let
\[
 J=\begin{pmatrix}a&b\\ c&D\end{pmatrix}\in M_{1+m}(\mathbb Z K),
 \qquad R=a-bD^{-1}c,
 \qquad T(A)=I_k\otimes J + A\otimes e_{11}.
\]
The lower block \(D\) of order \(m\) must be injective, allowing \(m=0\) with \(R=a\).
Take the inverse in the affiliated algebra.
Assume
\[
                      R\notin L^0(\mathcal N(C)).                    \tag{1}
\]
This holds in particular if \(R\) is integrable and its expectation onto \(\mathcal N(C)\) equals \(|g|\).
Indeed otherwise \(R=|g|\), and both \(R-g\) and \(R+g\) have rank \(1/2\) by the Haar law of \(u\), contradicting integer rank for the rational expressions by [C1746 (1)](Yin_C_A1746_v1.md#statement).

Write \(J_w\) for the free group matrix after substituting \(u=w\) and \(dw\) for Haar probability on the circle.
Then
\[
 \inf_{A\in M_k(\mathcal N(H))}\ell_G(T(A))
    = k\int_{\mathbb T}\inf_{z\in\mathbb C}
                   \ell_{F_d}(J_w+z e_{11})\,dw
    \ \ge\ -k B.                                                     \tag{2}
\]
The constant \(B<\infty\) can be taken uniformly at bounded order, total absolute coefficient sum and free word length in \(J\), independently of the powers of \(u\).
The infimum even allows arbitrary bounded matrices in the first factor.
For the original integral inputs the conclusion includes injectivity of \(T(A)\).
No bound on \(A\) is needed for (2).

For the [two explicit systems on the line](#the-line-and-its-feedback) the lower bounds are \(k\log12\) and \(k\log3\).
For a matrix of interacting entries the [infimum in (3)](#a-test-for-several-coupled-coordinates) has a computable alternative.
It either admits the same kind of uniform finite lower bound in the prescribed parameters or is minus infinity even for injective outputs with bounded operators from the base as substitutions, allowing the norms to vary.
The second case can occur for an injective Schur complement with expectation \(|g|I_4\), with the infinite loss attained at a positive boundedly invertible substitution having smooth cyclic symbol.
This does not give a negative answer to the integral question.

## Argument

### Replacing the first factor by cyclic coefficients

One realization of \(G\) is the semidirect product of the free group on \(H/C\times\{1,\ldots,d\}\) by \(H\) acting on the cosets by left translation.
The free letters at \(C\) commute with \(C\), and the inverse map sends a letter at \(hC\) to the conjugate by \(h\) of the corresponding letter in \(K\).
Both maps preserve the defining relations and their compositions fix the generators.
This proves torsion-freeness by projection onto \(H\).
It also gives freeness of the two vertex algebras over \(\mathcal N(C)\) for the trace-preserving expectation.
In an alternating word outside \(C\), successive nonempty free words from \(K\) land at distinct consecutive cosets because the intervening \(H\)-letter lies outside \(C\).
Thus the product lies outside \(C\), with the single \(H\)-letter case immediate.
The vanishing of the expectation extends from centered group sums to the von Neumann algebras by \(L^2\) approximation in one slot at a time, since the remaining factors are bounded and the expectation contracts the \(L^2\) norm.

By [C1746 (2)](Yin_C_A1746_v1.md#statement), \(D^{-1}\) and \(R\) have integrable positive logarithm.
Use [the logarithmic ring and multiplicativity in C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), including zero determinants.
The two block shears eliminating the off-diagonal entries against \(D\) have logarithm zero, so
\[
                \ell_G(T(A))=k\ell_K(D)+\ell_G(RI_k+A).
\]
Here and below the empty pivot contributes zero.
Set \(W=(1+RR^*)^{-1/2}\).
Both \(W\) and \(WR\) are bounded, and \(\ell_K(W)>-\infty\) by the positive logarithm bound on \(R\).
Apply [C1609 (2)](Yin_C_A1609_v1.md#replacing-a-graph) at zero regularization to the Gram matrix of \([WR I_k,W I_k]\) over \(\mathcal N(K)\), with the graph variable \(A\) over \(\mathcal N(H)\) and base \(\mathcal N(C)\).
Dividing the Gram logarithm by two and cancelling \(k\ell_K(W)\) gives
\[
 \inf_A\ell_G(T(A))=\inf_{L\in M_k(\mathcal N(C))}\ell_K(T(L)).
\]
In each Fourier fiber a unitary in \(M_k(\mathbb C)\) triangularizes \(L(w)\).
The resulting block triangular matrix has diagonal blocks \(J_w+z e_{11}\) for the eigenvalues \(z\) counted with multiplicity.
By [HS07, Proposition 2.24](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization), the full logarithms add in the summed trace.
This proves the lower comparison in the equality of (2) by fiber integration.
For the reverse comparison enumerate a countable dense subset of \(\mathbb C\) starting at zero.
Choose \(L(w)\) scalar on all \(k\) coordinates, minimizing the fiber logarithm on the first \(n\) values with ties settled by least index.
These choices are bounded and measurable since the full logarithm is the decreasing limit of the continuous regularized logarithms in \((w,z)\).
Upper semicontinuity implies that the infimum over the dense set equals that over the plane.
The minima decrease with a common constant upper bound from \(z=0\), giving equality by monotone convergence from above.

### The scalar infimum on the free tree

Adjoin a further free basis letter \(v\), keeping \(C\) central in \(C\times F_{d+1}\).
If \(R\) commutes with \(v\), so does \(R(1+R^*R)^{-1/2}\).
Its Fourier support then lies in \(K\cap vKv^{-1}=C\) by free reduction.
Recovering \(R\) by inverting the bounded transform contradicts (1).
Thus \(Rv-vR\) has rank one by C1746, and the [fiber decomposition there](Yin_C_A1746_v1.md#passing-to-the-product-group) gives a common conull set where \(D_w\) is injective and \(R_w\) is nonscalar.
At each such \(w\), for **every** \(z\in\mathbb C\), \(R_w+z\) is nonzero and has rank one by integer rank over the free group.
This order of quantifiers allows the optimizing scalar to depend on \(w\).

For complex \(\lambda,\mu\) with \(|\lambda|^2+|\mu|^2=1\) set
\[
 J_w(\lambda,\mu)=
 \begin{pmatrix}\lambda a_w+\mu&\lambda b_w\\ c_w&D_w\end{pmatrix}.
\]
It has full rank on the whole sphere at these phases.
For \(\lambda\ne0\) use the Schur complement \(\lambda(R_w+\mu/\lambda)\), and at \(\lambda=0\) use the triangular matrix with diagonal \(\mu,D_w\).
By the compact constant-rank estimate of [C1745](Yin_C_A1745_v1.md#statement), the infimum \(\delta(w)\) of the full determinants on this sphere is strictly positive.
Normalizing \((1,z)\) to the sphere scales the first row by \((1+|z|^2)^{-1/2}\), hence
\[
                   \ell_{F_d}(J_w+ze_{11})\ge\log\delta(w).
\]

To integrate this lower bound, replace each cyclic power occurring in \(J\) by a separate scalar phase and use real coordinates \(p\) for these phases.
With independent phases the infimum of the full determinants on the sphere, including possible zeros, has a semialgebraic graph over the rationals by [C1744](Yin_C_A1744_v1.md#statement) and [real elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients).
Indeed the greatest lower bound is characterized by the lower bound and approximation within every positive error.
Use a finite list of integral polynomials \(f(p,t)=\sum_j f_j(p)t^j\) in a sign description of this graph.

At the graph point \(t=\delta(w)>0\) after substituting \(p=p(w)\), some \(f(p(w),\cdot)\) which is not identically zero must vanish there.
Otherwise all signs persist on a vertical interval, contrary to uniqueness.
When \(\delta(w)\le1\), the first nonzero coefficient satisfies
\[
                     |f_j(p(w))|\le M\delta(w),
\]
where \(M\ge1\) bounds all sums of absolute coefficients on the phase torus.
Each coefficient after substitution is a Laurent polynomial in \(w\) with Gaussian rational coefficients of bounded common denominator, since real and imaginary parts of the phases use \(w^n,w^{-n}\) and fixed factors \(1/2,1/(2i)\).
This denominator bound survives collisions of powers.
For each nonzero Laurent polynomial so obtained, [Jensen's formula as in C1793](Yin_C_A1793_v1.md#controlling-the-logarithmic-derivative) bounds its mean logarithm below by minus the logarithm of that denominator.
Its positive logarithm is at most \(\log M\).
Thus the integral of \(\log^-\delta\) is bounded by \(\log M\) plus the sum of the negative logarithmic integrals for the finitely many nonzero coefficient polynomials.
This proves (2), since at the stated bounds only finitely many expressions before phase substitution occur up to renaming the free letters.

### The line and its feedback

For \(d=1\) denote the new generator by \(v\), and put
\[
 q=2(16+g^2),\qquad r=16-g^2\ge12,\qquad
 Q=q-r(v+v^{-1}).
\]
First take \(J=Q\) with no auxiliary coordinates.
On \(\ell^2(H)\) the compression of \((Q+\epsilon)^{-1}\) is the cyclic multiplier
\[
 \int_{\mathbb T}\frac{d\zeta}{q+\epsilon-r(\zeta+\zeta^{-1})}
        =\big((q+\epsilon)^2-4r^2\big)^{-1/2}\qquad(\epsilon>0).
\]
Indeed compression keeps precisely the subgroup coefficients in \(K\cap H=C\).
The integral follows by expanding the two geometric series after writing the denominator as \(r(1-\rho\zeta)(1-\rho\bar\zeta)/\rho\) with \(0<\rho<1\) and \(\rho+\rho^{-1}=(q+\epsilon)/r\).
The inverse of this compression is the Schur complement of \(Q+\epsilon\) at this copy of \(H\), by block inversion since the compression to the orthogonal complement is bounded below by \(\epsilon\).
It converges in norm to \(16|g|\), since \(q^2-4r^2=256g^2\).
Consequently adding \(16A\) only on that copy would give \(16X\) in the limit.

In the regular representation \(16A\) occurs on all right cosets of \(H\).
Formula (2) gives
\[
           \ell_G(Q I_k+16A)\ge k\int_{\mathbb T}\log r(w)\,dw
                                  \ge k\log12.
\]
Indeed for each \(w\) the infimum over scalar shifts of the mean logarithm of \(q+z-r(v+v^{-1})\) is \(\log r\), by the leading coefficient after multiplication by \(v\) and equality at \(z=-q\).
Thus reinserting the translated copies changes the determinant estimate even though the inverse compression gave the desired modulus exactly in the limit.

There is also a bounded Schur complement whose **expectation** equals the modulus.
Take
\[
                  J=\begin{pmatrix}0&4g\\4g&-Q\end{pmatrix},
          \qquad R=16g^2/Q .
\]
Here \(Q\ge4g^2\) is injective, \(0\le R\le4\), and the same circle integral gives \(E_C R=|g|\) almost everywhere.
The absolute determinant after a scalar shift on the first coordinate is \(|16g^2+zQ|\) on each circle.
Let \(M_z\) be its geometric mean at fixed \(w\).
Jensen's formula gives \(|z|r\le M_z\) and \(|16g^2+zq|\le2M_z\), the latter by the sum of the two roots after multiplication by \(v\), also immediate for a constant.
It follows that
\[
          M_z\ge \frac{16g^2r}{q+2r}=\frac{g^2r}{4}.
\]
Equality holds at \(z=-g^2/4\) because the Laurent polynomial then equals \((g^2r/4)(2+v+v^{-1})\).
Since \(g\) has mean logarithm of its absolute value zero, (2) yields \(\ell_G(T(A))\ge k\log3\).

At bounded \(k\), order and free word length in \(J\), and total absolute coefficient sums in \(A,J\), formula (2) bounds the negative logarithmic integral uniformly by subtracting the full lower bound from the elementary norm bound on the positive part.
The singular mass through \(e^{-s}\) is then \(O(1/s)\).
This excludes both the proposed tail transfer and unbounded negative logarithms for the specified construction.
The argument uses freeness over the cyclic algebra and a scalar Schur complement repeated identically on the inputs.

### A test for several coupled coordinates

In the notation of (2) replace the distinguished scalar by the first \(p\) coordinates of a fixed \(J\) of order \(p+m\).
Let \(\iota\) insert any \(p\)-square into that corner, with zeros elsewhere.
For \(Y\in M_p(\mathcal N(H))\) use the full logarithm of \(J+\iota Y\).
Use the same \(D\) hypothesis for the bottom \(m\) coordinates.
Then
\[
  \inf_Y\ell_G(J+\iota Y)=
        \int_{\mathbb T}\log\delta_p(w)\,dw,\qquad
  \delta_p(w)=\inf_{Z\in M_p(\mathbb C)}
                       \Delta_{F_d}(J_w+\iota Z),                  \tag{3}
\]
where \(\Delta=\exp\ell\).
Indeed the argument through the graph comparison works with \(R\) a \(p\)-square and \(W=(I+RR^*)^{-1/2}\), using the row \([WR,W]\).
The positive logarithm is finite for \(R\) by C1746.
The density argument for the reverse inequality uses all scalar matrices of size \(p\), meaning matrices with complex entries.
The case with further copies and an arbitrary matrix on their combined distinguished coordinates is absorbed into this notation.

For each specialization of the cyclic powers, exactly one of the following holds.

* The set of phases with \(\delta_p(w)=0\) has Haar measure zero.
  The infimum in (3) then has a uniform finite lower bound in terms of the order, absolute coefficient sum and free word length, independent even of the powers of \(u\).
* This zero set has positive measure.
  The infimum is minus infinity, even over substitutions in \(M_p(\mathcal N(C))\).
  It is approachable by substitutions with injective output.

The semialgebraic graph and vertical polynomial argument used for (2) apply unchanged to the infimum in (3), proving the first case.
For a fixed list of cyclic exponents the zero set is semialgebraic since \(w\mapsto w^n\) on the circle has a real polynomial description for every signed integer \(n\).
The positive-measure alternative is equivalent to containing an open arc and can be decided by real elimination with the exact free group determinant formulas of C1744.
For the injective approximation in the second case use each bounded measurable base substitution furnished by the density argument.
Perturb it by a scalar constant times the identity, arbitrarily little.
Only countably many scalar perturbations need to be avoided.
Indeed the bounded matrix \(J+\iota(Y+zI)\) is a polynomial in \(z\) and has supremum rank \(m+p\).
By affiliated elimination its rank is \(m\) plus the rank of \(R+Y+zI\).
The latter approaches \(p\) as \(|z|\to\infty\), since the kernel meets the spectral range of \(|R+Y|\) below \(|z|\) only at zero.
Apply [C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) to the bounded polynomial.
Upper semicontinuity of the full logarithm of the bounded matrix allows the small perturbation with arbitrarily little increase, or with any prescribed negative target near a point of value minus infinity.
No integrality of these substitutions is claimed.

### A coupled example at both signs

Even a selfadjoint integral realization of an injective \(R\) with \(E_C R=|g|I_p\) can be in the second case, and the same is true if only scalar shifts of the distinguished matrix are used for that case.
Use \(p=4\), \(d=1\).
In the line example above put \(R_0=16g^2/Q(v^4)\), writing \(Q(v^4)\) for substitution of \(v^4\) for \(v\).
Start with
\[
                  \operatorname{diag}(g,-g,2R_0,2R_0).
\]
Conjugate first by the normalized four-by-four Walsh matrix and then by \(\operatorname{diag}(1,v,v^2,v^3)\).
Call the result \(R_1\).
It is injective by the joint torus law.
Each diagonal entry is \(R_0\).
The off-diagonal entries have powers in nonzero classes modulo four, so \(E_C R_1=|g|I_4\).
The two scalar shifts \(\pm g I_4\) both leave a kernel of dimension at least one.
There is an integral realization with no change of scale.
The bounded part from \(\operatorname{diag}(g,-g,0,0)\) after the conjugations can contain factors \(1/2\).
Use Schur elimination of ordinary integer pivots \(2,-2\) to produce each such selfadjoint pair of entries.
More explicitly, a matrix \(H+H^*\) with \(2H\) integral is
\[
                H+H^*=\big((I+2H)^*(I+2H)-I-(2H)^*(2H)\big)/2,
\]
and the half-integral entries from that pair of conjugated terms are off the diagonal.
Each of the last two components has coefficient \(8g^2/Q(v^4)\) times an outer product of column vectors of signed powers.
Use two copies of a row with multiplier \(2g\) and pivot \(-Q(v^4)\) for each such outer product.
Then the full selfadjoint integral system has injective auxiliary block and the stated Schur complement.
This places a joint realization of the desired expectation outside the uniform exclusion for a repeated scalar channel.
The two singular shifts themselves give kernels, so they do not witness divergence of the omitted logarithm.
The following substitution explains the difference between the two requirements.

Here the loss is possible even for a single positive boundedly invertible substitution with smooth cyclic symbol, outside the group ring.
Use
\[
           Y=(g+\epsilon)I_4,\qquad
           \epsilon=16\exp(-1/(2-g))
\]
away from \(g=2\), putting \(\epsilon=0\) there.
All derivatives of the extra term vanish at that point by exponential decay against inverse powers of \(2-g\).
For \(g\le1\) we have \(\epsilon\ge16/e\), and for \(g>1\) we have \(g+\epsilon>1\).
Thus the symbol of \(Y\) is bounded below by one.
After the above unitary changes, the Schur term \(R_1+Y\) has diagonal entries
\[
                     2g+\epsilon,\quad\epsilon,\quad
                       2R_0+g+\epsilon,\quad2R_0+g+\epsilon.
\]
Only the second approaches zero, and it has no kernel.
Its logarithm has integral minus infinity since \(2-2\cos t\le t^2\) near zero.
By the same Schur factorization the full matrix is injective with logarithm minus infinity.
This substitution already uses a function flat at one point.
It cannot be a Laurent polynomial since the additional term is nonzero elsewhere.
Whether an integral substitution can retain the loss requires other information.

## Current assessment

[Selected decision](#decision-reviewed-free-tree)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T16:16 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform lower bound for repeated scalar Schur complements, two line formulas, the matrix alternative and the coupled example. |
| argument | [Argument](#argument) | Graph comparison through the cyclic algebra, fiberwise minimization, parameter estimates and the realizations including the singular shifts. |
| dependency | [C1609](Yin_C_A1609_v1.md#decision-reviewed-free-graphs) | Equality of the infima over free and base substitutions for bounded rows at zero regularization. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The logarithmic ring, inversion and multiplicativity. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Integral ranks on central free products in direct product form, the fiber argument and logarithms of rational expressions. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Lower determinant bound on a compact constant-rank family. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Semialgebraic description of the full determinant over a free group. |
| dependency | [C1793](Yin_C_A1793_v1.md#decision-reviewed-winding) | Circle logarithm estimate from a leading coefficient. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Scalar perturbations attaining maximal rank off a countable set. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Full determinant on bounded block triangular matrices. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Real elimination with rational coefficients. |
| support | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | The single absolute value motivating the extension. |

### Decision reviewed-free-tree

| Field | Value |
| --- | --- |
| date | 2026-12-30T16:21 |
| status | proved |
| reason | R2551 checked the graph comparison, fiber minimization and uniformity, both realizations on the line and the matrix alternative. The infinite loss in the coupled example uses a smooth symbol outside the integral group ring. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform lower bound for repeated scalar Schur complements, two line formulas, the matrix alternative and the coupled example. |
| argument | [Argument](#argument) | Graph comparison through the cyclic algebra, fiberwise minimization, parameter estimates and the realizations including the singular shifts. |
| dependency | [C1609](Yin_C_A1609_v1.md#decision-reviewed-free-graphs) | Equality of the infima over free and base substitutions for bounded rows at zero regularization. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The logarithmic ring, inversion and multiplicativity. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Integral ranks on central free products in direct product form, the fiber argument and logarithms of rational expressions. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Lower determinant bound on a compact constant-rank family. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Semialgebraic description of the full determinant over a free group. |
| dependency | [C1793](Yin_C_A1793_v1.md#decision-reviewed-winding) | Circle logarithm estimate from a leading coefficient. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Scalar perturbations attaining maximal rank off a countable set. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Full determinant on bounded block triangular matrices. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Real elimination with rational coefficients. |
| support | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | The single absolute value motivating the extension. |
| review | [R2551](../audits/reviews/Yin_R_A2551_v1.md#finding) | Full independent review of the entire statement and argument, including the distinction between full and omitted logarithms. |
