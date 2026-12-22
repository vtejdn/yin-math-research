---
author: Yin
---
# Determinant approximation by periodic lamps with infinite cyclic shift

Replace a line of free abelian lamps by a circle of \(n\) lamps and keep the shift of infinite order.
The logarithmic determinant then converges for every fixed complex group-ring matrix, even when it has a kernel.
In particular, this family of torsion-free groups cannot separate the integral lower bound from uniform integrability of the negative logarithm for fixed matrices.

A delegated researcher for Yin developed this project deduction on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[Chen's periodic calculation](../audits/literature/Che26/Yin_U001.md#the-periodic-calculation) uses the circle of lamps for one scalar two-term expression in the shift.
General matrices lead to products of rational matrices with overlapping inputs.
The [exterior power estimates of C1207](Yin_C_A1207_v1.md#statement) compare the eigenvalues on the circle with the singular values on the line.
The latter enter through the [full output windows of C836](Yin_C_A0836_v1.md#exact-rank-increments).

## Statement

Let \(a\ge1\) and \(b\ge0\) be integers, \(I_\infty:=\mathbb Z\), \(I_n:=\mathbb Z/n\mathbb Z\) for \(n\ge1\), and
\[
  B_s:=\mathbb Z^b\oplus\bigoplus_{i\in I_s}\mathbb Z^a,\qquad
  G_s:=B_s\rtimes\langle u\rangle,\qquad s\in\{1,2,\ldots,\infty\}.
\]
The infinite cyclic generator \(u\) fixes \(\mathbb Z^b\) and carries the lamp at \(i\) to the lamp at \(i+1\) by the identity on the coordinates.
Mark each group by the standard bases at the origin and in the fixed summand, together with \(u\).
Use the quotient \(G_\infty\rightarrow G_n\) identifying lamp positions modulo \(n\).

Let \(M\) be a fixed finite rectangular matrix over \(\mathbb CG_\infty\), and let \(M_s\) denote its image, with \(M_\infty:=M\).
Write \(\sigma_s\) for the singular value measure of \(M_s\) under left convolution, using the canonical group trace summed on the input diagonal.
Write
\[
  r_s:=\sigma_s((0,\infty)),\qquad
  \mathcal P_s(M_s):=\int_{(0,\infty)}\log t\,d\sigma_s(t)
\]
for the rank and the [logarithmic Fuglede–Kadison determinant with the kernel omitted](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).

These are torsion-free groups, \(G_n\rightarrow G_\infty\) in the marked topology, and each satisfies \(D\), meaning nonnegativity of \(\mathcal P_s\) for all integral matrices.
For complex matrices all the ranks \(r_s\) are integers, \(r_n=r_\infty\) for all sufficiently large \(n\), and all the indicated logarithms are finite.
Moreover
\[
 \lim_{n\rightarrow\infty}\mathcal P_n(M_n)=\mathcal P_\infty(M),
 \qquad
 \lim_{\epsilon\downarrow0}\sup_s
       \int_{(0,\epsilon]}|\log t|\,d\sigma_s(t)=0 .
 \tag{1}
\]

There is also a finite matrix conclusion for \(b=0\).
Use independent Haar points \(x_0,\ldots,x_{n-1}\in\mathbb T^a\) and an independent Haar scalar \(z\).
Represent coordinate \(h\) of the lamp at \(i\) by the diagonal matrix with entries \(x_{i+j,h}\), \(0\le j<n\), reading indices modulo \(n\).
Represent \(u\) by the cyclic shift with ones on the superdiagonal and entry \(z\) in the bottom left corner.
Let \(F_n\) be the resulting complex matrix for \(M_n\).
Its rank is \(n r_n\) almost surely, and
\[
        L_n:=\frac1n\log\prod_{t_j(F_n)>0} t_j(F_n)
             \ \longrightarrow\ \mathcal P_\infty(M)
 \tag{2}
\]
almost surely and in every \(L^p\), \(1\le p<\infty\), for the singular values counted with multiplicities.
For every \(\delta>0\) one has \(\Pr(|L_n-\mathcal P_\infty(M)|>\delta)\le C_\delta e^{-c_\delta n}\) for positive constants depending on the matrix and the tolerance.
The coupling across sizes is arbitrary.

## Argument

### Haar coordinates on a circle of lamps

Projection to the infinite height and torsion freeness of \(B_s\) give torsion freeness of \(G_s\).
A word of nonzero height stays nontrivial, and the finitely many occupied positions of a word of height zero remain distinct modulo all sufficiently large \(n\).
This gives marked convergence.

In the finite matrix model above, for general \(b\) also let the fixed basis elements act by independent scalar Haar coordinates \(y\in\mathbb T^b\), independent of the other variables.
Write \(\alpha\) for conjugation by \(u\), so that on coefficient functions \(\alpha x_{i,h}=x_{i+1,h}\) and \(\alpha y_j=y_j\).
The model sends each coefficient \(f\) to \(\operatorname{diag}(\alpha^j f)_{0\le j<n}\) and respects this conjugation rule.
Integration of the matrix trace divided by \(n\) gives the canonical group trace.
Indeed the trace at height not divisible by \(n\) is zero, a nonzero multiple of \(n\) gives a nonconstant power of \(z\), and at height zero the lamp and fixed coordinates give the coefficient of the identity.
Applying this to powers of the Gram matrix and using polynomial approximation on a bounded interval gives the integrated singular law, with weight \(1/n\) per singular value.

The fiber matrix has Laurent polynomial entries and a constant rank \(R_n\) almost everywhere, the largest order of a minor that is nonzero as a polynomial.
For rank zero take the empty minor.
By the exterior power formula, the product of the positive singular values equals the Euclidean norm of the vector of all order-\(R_n\) minors almost everywhere.
In fact the corresponding exterior power has rank one and its single nonzero singular value is this product.
Thus the logarithm of the product is integrable by [C1207 (3)](Yin_C_A1207_v1.md#concentration-of-the-logarithms).
The individual positive log parts are bounded for each \(n\), so the negative parts are integrable as well.
Consequently
\[
                r_n=R_n/n,\qquad \mathcal P_n(M_n)=\mathbb E L_n,
 \tag{3}
\]
using the expression of (2) also for these fibers with \(y\).

For integral entries of the group matrix, take a nonzero minor of this maximal order.
It is an integral Laurent polynomial.
Its mean log modulus is nonnegative, by the [one-variable circle formula](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) applied successively, at each step keeping the logarithm of the absolute leading coefficient until reaching a nonzero integer.
The integrals at each step are finite by C1207 (3).
The vector norm dominates this minor in modulus, hence \(D(G_n)\).
Every integral matrix over \(G_n\) admits an integral lift through the quotient.

### Rational coefficients and the shift

On the line use independent Haar lamps \(x_i\in\mathbb T^a\), \(i\in\mathbb Z\), and the independent fixed coordinates \(y\).
The coefficient algebra is represented by multiplication on this probability space.
Indeed the lamp and fixed characters form the Fourier basis, and the group trace vanishes at every nonzero height.
The same description, with periodic indices, holds for the coefficients of \(G_n\).
Thus the [canonical tracial extension in C836](Yin_C_A0836_v1.md#the-ascending-algebra-and-the-two-windows) applies with the shift automorphism in all cases.

Let \(K_s\) be the field of rational functions in the coefficient coordinates, each function using only finitely many.
Represent them by affiliated operators, which is faithful since every nonzero Laurent polynomial vanishes only on a Haar null set.
Use the ring
\[
                           K_s[u,u^{-1};\alpha],\qquad uf=\alpha(f)u .
\]
We use the [logarithmic ring of Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) in the group von Neumann algebra with its faithful normal tracial state and in its matrix algebras.
Membership means integrability of the positive part of the logarithm, entrywise for matrices.
Each rational coefficient belongs to this ring by C1207 (3), as does its inverse when nonzero.
Finite sums and products therefore belong to it.
Write \(\ell_s\) for the full logarithmic determinant on its units, using the sum trace.
This is finite and additive on products by the cited Lemmas 2.3–2.4 and Propositions 2.5–2.6, with the inspection and normalization given there.
For bounded injective units it agrees with \(\mathcal P_s\).
A shear adding a multiple of one row to another has logarithm zero, since its inverse is conjugate to it by a diagonal sign matrix.

Any square polynomial in \(u\) with bounded coefficient matrices and injective constant coefficient \(C_0\) of finite logarithm is a unit of the logarithmic ring.
Indeed the lower rank increment at length one in [C836 (2)](Yin_C_A0836_v1.md#opposite-bounds-from-the-two-windows) equals the full input size because \(T_1=C_0\).
This forces injectivity, and [C836 (7)](Yin_C_A0836_v1.md#exact-rank-increments) gives a logarithm at least \(\mathcal P_s(C_0)\).
The inverse criterion of Haagerup and Schultz applies.
In particular every nonzero scalar skew Laurent polynomial is a unit here.
Translate its lowest exponent to zero by right multiplication by a power of \(u\), and multiply on the left by a nonzero Laurent polynomial in the coefficient coordinates clearing all denominators.
The new constant term is a nonzero Laurent polynomial, and both multipliers are units.

In what follows any fixed finite sequence of coefficient calculations on the line specializes to the circle for all sufficiently large \(n\).
The finitely many sites used, including all shifts in the calculations, remain distinct.
Thus the substitutions preserve every nonzero numerator and denominator used and all equalities in those calculations.
This argument only specializes finitely many expressions at a time.

### Determinants of the first-order systems

Take an invertible \(d\)-by-\(d\) matrix \(A\) over \(K_\infty\), and use the same notation for its specializations for large \(n\).
Put
\[
  A_j:=\alpha^j A,\qquad P_0:=I_d,\qquad P_j:=A_0\cdots A_{j-1},
\]
writing \(P_n^\circ\) when the letters in this product are periodic of period \(n\).
For a complex \(d\)-square matrix \(P\) define
\[
    g(P):=\log\max_{0\le k\le d}\|\textstyle\bigwedge^k P\|,\qquad
    h(P):=\log\max_{0\le k\le d}\rho(\textstyle\bigwedge^k P).
\]
Here \(g\) is the sum of the positive log singular values and \(h\) the sum of the positive log eigenvalue moduli.
We prove
\[
 \begin{split}
 \ell_\infty(I_d-Au)
       &=\lim_{N\rightarrow\infty}\frac1N\mathbb E g(P_N),\\
 \ell_n(I_d-Au)
       &=\frac1n\mathbb E h(P_n^\circ).
 \end{split}
 \tag{4}
\]
For comparison, [Deninger, Theorem 9 (29)](../literature/pdf/Den11--arxiv-v2.pdf#page=15) gives the sum of positive Lyapunov exponents with multiplicity for an essentially bounded matrix over an ergodic base with integrable positive log inverse norm.
The product order and these hypotheses were checked on pp. 13–15 of arXiv v2.
We derive (4) directly to allow poles of \(A\) and fixed coordinates.

Choose a nonzero Laurent polynomial \(D\) in the coefficient coordinates such that \(A\alpha(D)\) has Laurent polynomial entries.
Then
\[
       W:=(I_d-Au)D=D I_d-A\alpha(D)u
\]
is bounded with injective constant term of finite logarithm.
By the preceding argument its logarithm is \(\ell_s(I_d-Au)+d\,\mathbb E\log|D|\) on every group in use.

On the circle the ordinary determinant of the fiber of \(W\) is
\[
       \left(\prod_{j=0}^{n-1}(\alpha^j D)^d\right)
                       \det(I_d-zP_n^\circ).
\]
Indeed, after factoring out the diagonal multiplier, the remaining rows are \(v_j-A_jv_{j+1}\) with \(v_n=zv_0\).
Eliminating \(v_{n-1},\ldots,v_1\) gives the displayed last determinant, with identity pivots.
The mean in \(z\) of its log modulus is \(h(P_n^\circ)\) by the circle formula for the factors \(1-z\lambda\) over the eigenvalues \(\lambda\).
The full determinant has integrable logarithm by (3) and the multiplier does as well.
After subtracting the multiplier contribution, (3) gives the second line of (4).

On the line, [C836 (6)](Yin_C_A0836_v1.md#exact-rank-increments) gives \(\mathcal P_\infty(W)\) as the limit of the logarithms of the full output windows divided by the input length \(N\).
By [the window formula (1) there](Yin_C_A0836_v1.md#the-ascending-algebra-and-the-two-windows), block column \(j\), \(0\le j<N\), has entries
\(-A_j\alpha^{j+1}(D),\alpha^{j+1}(D) I_d\) in block rows \(j,j+1\).
Divide this column by \(\alpha^{j+1}(D)\) at each Haar point.
The product of singular values of a full-column matrix is its column volume, the square root of the Gram determinant.
Thus the division subtracts \(Nd\,\mathbb E\log|D|\) from the integrated log volume.
The unscaled window has full column rank almost everywhere by the last \(N\) rows of blocks, and its log volume is integrable by a nonzero minor as above.

Let \(Z_N\) denote the divided matrix.
Prepend the \(d\) columns having \(I_d\) in row zero and zeros elsewhere to make a square block unit upper triangular matrix \(J_N\).
The first \(d\) rows of \(J_N^{-1}\) are
\[
                          L:=[I_d,P_1,\ldots,P_N].
\]
Since \(J_N^*J_N\) has determinant one and bottom right block \(Z_N^* Z_N\), its inverse has top left block \(LL^*\) of determinant \(\det(Z_N^*Z_N)\), by the Schur complement.
Therefore
\[
         \ell_\infty(I_d-Au)
             =\lim_{N\rightarrow\infty}\frac{1}{2N}\mathbb E\log\det(LL^*).
 \tag{5}
\]

The inequality \(LL^*\ge I_d+P_NP_N^*\) shows that the log volume in (5) before division by \(N\) is at least \(g(P_N)\).
To bound it above take any \(d\) columns of \(L\) with times \(0\le i_1\le\cdots\le i_d\le N\), setting \(i_0:=0\).
The modulus of their determinant is at most
\[
          \prod_{j=1}^d
              \|\textstyle\bigwedge^{d-j+1}
                   (A_{i_{j-1}}\cdots A_{i_j-1})\|.
 \tag{6}
\]
Indeed factor their common prefix through time \(i_1\) out of the wedge.
The first vector is now a coordinate unit vector, and wedging with it has norm at most one.
The remaining vectors share the prefix from \(i_1\) to \(i_2\), giving the next exterior norm, and iteration proves (6).

The function \(g\) is nonnegative and subadditive under multiplication.
Partition the \(N\) steps into successive blocks of a fixed length \(l\) and a possible final remainder.
In the logarithm of (6), count the \(g\) values of full blocks contained in the indicated intervals and bound each piece of a cut block by its single-step values.
Since the intervals have disjoint interiors, there are at most \((d+1)l\) such single steps, including the final remainder.
We can include every full block in the sum.
The number of minors is at most \((d(N+1))^d\), so the logarithm of their Euclidean norm satisfies
\[
 \tfrac12\mathbb E\log\det(LL^*)
 \le \lfloor N/l\rfloor\,\mathbb E g(P_l)
      +(d+1)l\sqrt{N\mathbb E g(A_0)^2}
      +\tfrac d2\log(d(N+1)).
\]
Here we used Cauchy–Binet, stationarity and the bound on the expected maximum of \(g(A_j)\) by the square root of the sum of second moments.
These are finite by C1207 (3).
The means \(\mathbb E g(P_N)\) are subadditive, so their ratios converge to the infimum.
First letting \(N\) tend to infinity and then taking that infimum over \(l\) proves the first line of (4).

### Comparing the growth rates

Condition on \(y\).
For almost all \(y\) the determinant of \(A\) and its denominators remain nonzero rational functions of the lamps, by (3) of C1207 applied to their coefficients.
After shifting the starting lamp index, the rule reads a fixed finite interval.
Apply [C1207 (1)–(2)](Yin_C_A1207_v1.md#statement) to its transpose to account for the product order.
Transposition preserves the singular values and the eigenvalues.
Taking maxima over the finitely many exterior powers gives
\[
          \lim_{n\rightarrow\infty}\frac1n\mathbb E_x h(P_n^\circ)
             =\lim_{N\rightarrow\infty}\frac1N\mathbb E_x g(P_N)
 \tag{7}
\]
for those fixed \(y\).
Both normalized means are between zero and \(\mathbb E_x g(A_0)\), since \(h\le g\) and for sufficiently large \(n\) each single step in the cyclic model has its original marginal law.
This bound is integrable in \(y\) by C1207 (3).
Thus (4) and dominated convergence prove convergence for \(I_d-Au\).

### Reduction of arbitrary matrices

A nonzero skew Laurent polynomial on the line can be written, after right multiplication by a power of \(u\), as \(q:=\sum_{j=0}^d c_j u^j\) with \(c_0c_d\ne0\).
The multiplier has logarithm zero.
The logarithm of \(c_0\) is unchanged in the periodic specializations for large \(n\), since the coefficient law is unchanged.
For \(d\ge1\) take the companion matrix \(A\) over \(K_\infty\) with first row
\(-c_0^{-1}(c_1,\ldots,c_d)\), ones on the subdiagonal and other entries zero.
It is invertible since \(c_d\ne0\).
The lower rows of \(I_d-Au\) give the equations \(v_j=uv_{j-1}\), \(1\le j<d\).
Their pivot on \(v_1,\ldots,v_{d-1}\) is unit lower triangular, and the remaining entry after elimination is \(c_0^{-1}q\).
All eliminations are shears in the logarithmic ring.
Thus
\[
                        \ell_s(q)=\ell_s(c_0)+\ell_s(I_d-Au)
\]
on the line and in every sufficiently large specialization.
For \(d=0\) only the coefficient occurs.
This proves convergence for each nonzero scalar skew Laurent polynomial.

We use the [skew Laurent division of C523](Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials) over \(K_s\) and its right version.
For clarity, the width of a nonzero polynomial is the difference of its highest and lowest exponents.
As long as the dividend has width at least that of the divisor, cancel its highest term by a monomial multiple of the divisor, introducing no term below its lowest exponent.
For division on either side the coefficient equation is solvable since \(\alpha\) is an automorphism of the field.
With a nonzero pivot moved to the first position, apply this procedure down its column by row operations and along its row by column operations.
Whenever a nonzero remainder occurs, restart with the remainder as pivot, strictly decreasing the width.
Otherwise both the row and column can be cleared, and induction gives a diagonal matrix with the zero entries last.
The operations are shears and permutations, of full logarithm zero.

For ranks use [the affiliated image and kernel formulas of C1076](Yin_C_A1076_v1.md#dimension-and-the-upper-estimate).
They give rank invariance under invertible row and column transformations over the affiliated algebra.
All nonzero diagonal entries above have rank one, proving integer rank at every \(s\) by working separately in each ring.
For large \(n\) we can specialize one fixed diagonalization from the line including the inverses of the operations, with the same nonzero pivots.
Thus rank stabilizes.
In the injective square case the diagonal has no zero entries, so the scalar result and multiplicativity give convergence of the logarithms.

For a rectangular matrix we can add zero rows or columns to make it square, preserving rank and the positive singular values with their trace masses.
For a singular square \(M\), write \(XMY\) for the diagonalization on the line and \(q\) for the number of zero entries on its diagonal.
Take the last \(q\) columns of \(Y\) and \(X^*\), respectively.
By the diagonal form their images on affiliated columns are the kernels of \(M\) and \(M^*\), and each has rank \(q\).
Clear the coefficient denominators of each column by a nonzero Laurent polynomial on the right, giving bounded group-ring matrices \(V,U\), respectively.
Indeed a coefficient \(f\) at \(u^j\) becomes \(f\alpha^j(D)\) on multiplication by \(D\), so use the product of the denominators shifted back by their respective exponents.
These column scalings are affiliated units and preserve the images and ranks.
The same properties hold after every sufficiently large specialization.
By C1076 the final support projections of \(V,U\) are the respective kernel projections.

Form the square matrix
\[
       H:=\begin{pmatrix}M&U\\ V^*&0\end{pmatrix},\qquad
       H^*H=\begin{pmatrix}M^*M+VV^*&0\\0&U^*U\end{pmatrix}.
\]
The two summands in the first block have orthogonal complementary supports.
Thus \(H,V^*V,U^*U\) are injective, and polar decomposition gives
\[
 \mathcal P_s(M_s)
    =\mathcal P_s(H_s)-\tfrac12\mathcal P_s(V_s^*V_s)
                        -\tfrac12\mathcal P_s(U_s^*U_s),
 \tag{8}
\]
where \(H_s,V_s,U_s\) denote the respective specializations.
Indeed the spectral measures of \(VV^*\) and \(V^*V\) agree away from zero, and passing to a Gram matrix doubles the logarithm.
All three terms on the right have finite logarithms by the injective case.
This proves convergence also in the singular case.
Together with the finite-level result it gives \(D(G_\infty)\).

### Uniform integrability and finite matrices

The measures \(\sigma_n\) have a common compact support bound by the coefficient norm of the fixed matrix.
All moments of the Gram measures converge by marked convergence, so \(\sigma_n\) converge weakly to \(\sigma_\infty\) by polynomial approximation and the square root map.
The masses at zero stabilize by the rank result.
For \(0<c<1\), subtracting the convergent logarithms from the integrals of \(\log\max(t,c)\) with the atom at zero removed shows that
\[
      D_s(c):=\int_{(0,c)}\log(c/t)\,d\sigma_s(t)
            \quad\text{satisfies}\quad
      \lim_{n\rightarrow\infty}D_n(c)=D_\infty(c).
\]
Each \(D_s(c)\) decreases to zero as \(c\downarrow0\) by finiteness.
Choose \(c\) first at the limit to bound all sufficiently large \(n\), then decrease it for the remaining finitely many levels.
Since \(|\log t|\le2\log(c/t)\) for \(0<t\le c^2\), this proves (1).

Finally take \(b=0\).
In the fiber matrix of a fixed group-ring matrix each lamp coordinate occurs in a bounded number of rows independently of \(n\).
Indeed for a monomial \(fu^j\) with \(f\) a lamp monomial, each index of its finite support can bring a specified lamp to just one row in the cyclic block.
The wrap variable \(z\) occurs in at most \(|j|\) rows of that block for \(n>|j|\).
All exponents in each entry are bounded, so the exponents of each single coordinate in the vector of all maximal nonzero minors lie in a fixed bounded integer interval.
The bound may depend on \(M\).
The restriction on \(n\) discards only finitely many levels.

By [C1207 (4)](Yin_C_A1207_v1.md#concentration-of-the-logarithms) applied to this vector in \(an+1\) independent Haar coordinates, (3) gives
\[
      \mathbb E\exp(tn(L_n-\mathcal P_n(M_n)))
               \le\exp(Cnt^2)\qquad (|t|\le t_0)
\]
with positive constants independent of large \(n\).
For a fixed tolerance take \(t\) of each sign and sufficiently small magnitude, and use (1) for the centering.
This proves the exponential estimate in (2), allowing an increase of the prefactor for the finitely many small levels.
For \(s>0\), optimizing the same bound up to \(t_0\) gives
\(\Pr(|L_n-\mathcal P_n(M_n)|>s)\le2e^{-cn\min(s^2,s)}\) for some \(c>0\) at all large levels.
Integrating the tails gives convergence in all finite \(L^p\), and summability at each fixed tolerance gives almost sure convergence.
This uses no independence between sizes.

## Current assessment

[Selected decision](#decision-reviewed-lamp-approximation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:04 |
| status | open |
| reason | This proposal derives determinant approximation on the periodic lamp family from C1207. Review of that input and of the application, including the treatment of nonzero kernels, is required. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All fixed complex matrices, rank stabilization, the integral lower bound, uniform integrability and the finite matrix conclusion with the indicated fixed summand restriction. |
| argument | [Argument](#argument) | Cyclic fibers, full output volumes, exterior growth, skew Laurent reduction, kernel columns, tails and concentration. |
| dependency | [C1207](Yin_C_A1207_v1.md#statement) | Equality of the exterior growth limits for the transposed rule at almost all fixed coordinates in (7). |
| dependency | [C1207 estimates](Yin_C_A1207_v1.md#concentration-of-the-logarithms) | Laurent vector integrability and the concentration estimate (4) with bounded exponents per coordinate. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | The tracial cyclic extension, the two windows (1), the rank bounds (2) and the injective formulas (6) and (7). |
| dependency | [C1076](Yin_C_A1076_v1.md#dimension-and-the-upper-estimate) | Affiliated column images, support projections, kernels and rank under invertible operations. |
| dependency | [C523](Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials) | Division by width over a field with shift automorphism, used on both sides. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | The logarithmic ring, inverse criterion and multiplicativity in matrix sizes with the summed trace. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | The circle formula with the leading coefficient and the determinant normalization. |
| support | [Che26](../audits/literature/Che26/Yin_U001.md#the-periodic-calculation) | The scalar periodic lamp calculation, with an independent infinite cyclic shift. |

### Decision reviewed-lamp-approximation

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:16 |
| status | proved |
| reason | I accept the transfer from rational products to full output windows and the reduction of kernels by two polynomial bases. The finite Haar matrices give the stated deviation estimates in the absence of fixed parameters. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All fixed complex matrices, rank stabilization, the integral lower bound, uniform integrability and the finite matrix conclusion with the indicated fixed summand restriction. |
| argument | [Argument](#argument) | Cyclic fibers, full output volumes, exterior growth, skew Laurent reduction, kernel columns, tails and concentration. |
| dependency | [C1207](Yin_C_A1207_v1.md#statement) | Equality of the exterior growth limits for the transposed rule at almost all fixed coordinates in (7). |
| dependency | [C1207 estimates](Yin_C_A1207_v1.md#concentration-of-the-logarithms) | Laurent vector integrability and the concentration estimate (4) with bounded exponents per coordinate. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | The tracial cyclic extension, the two windows (1), the rank bounds (2) and the injective formulas (6) and (7). |
| dependency | [C1076](Yin_C_A1076_v1.md#dimension-and-the-upper-estimate) | Affiliated column images, support projections, kernels and rank under invertible operations. |
| dependency | [C523](Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials) | Division by width over a field with shift automorphism, used on both sides. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | The logarithmic ring, inverse criterion and multiplicativity in matrix sizes with the summed trace. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | The circle formula with the leading coefficient and the determinant normalization. |
| support | [Che26](../audits/literature/Che26/Yin_U001.md#the-periodic-calculation) | The scalar periodic lamp calculation, with an independent infinite cyclic shift. |
| review | [R1159](../audits/reviews/Yin_R_A1159_v1.md#finding) | Full statement and proof, including specialization, matrix kernels, singular tails and the scope of the comparison with ergodic products. |
