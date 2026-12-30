---
author: Yin
---

# Exact weights on algebraic branches of joint spectral measures

The polynomial norm test in [C2440](Yin_C_A2440_v1.md#statement) bounds small values by considering every combination of roots.
I determined the conditional probabilities on 30 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route).
A trace theorem applies over the splitting field itself.
This forces a constant rational weight per root in each orbit, even before integration on a torus.
For a single polynomial the continuous part of the law uses every branch with the same weight.

## Statement

Use left convolution of a discrete group \(G\), regular trace \(\mathrm t\) summed on matrix diagonals, joint spectral measures of this mass, and the omitted-zero logarithm \(\mathcal P\) of [A0006](../tasks/Yin_T_A0006_v2.md#contract).

### Central Laurent coefficients

Let \(H\le Z(G)\) be finitely generated free abelian, possibly trivial, let \(B=\operatorname{Frac}\mathbb CH\), and take commuting selfadjoint \(A_1,\ldots,A_s\in M_k(\mathbb CG)\).
Suppose each \(A_i\) is annihilated by a monic polynomial \(q_i\in B[t]\), using the central localization at the nonzero elements of \(\mathbb CH\).
Discard repeated factors.
In a common splitting field take all root tuples \(\alpha=(\alpha_1,\ldots,\alpha_s)\), with \(q_i(\alpha_i)=0\), and their orbits \(\mathcal O\) under automorphisms over \(B\).

For each orbit there is \(w_{\mathcal O}\in\mathbb Q_{\ge0}\), with \(\sum_{\mathcal O} w_{\mathcal O}=k\), such that for Haar almost every character \(z\in\widehat H\) the joint law at \(z\) is
\[
             \sum_{\mathcal O:w_{\mathcal O}>0}
              \frac{w_{\mathcal O}}{|\mathcal O|}
                    \sum_{\alpha\in\mathcal O}\delta_{\alpha(z)} .     \tag{1}
\]
The law at \(z\) uses the regular trace on the twisted group of \(G/H\) obtained by sending each \(h\) to \(z(h)\).
Specialization of the finite root lists is explained below.
The displayed sums are independent of choices and every tuple of positive weight is real there.
For torsion-free \(G\) all \(w_{\mathcal O}\) are integers.

### Polynomial images of norm at most two

Now allow arbitrary \(G\) and assume for the commuting selfadjoint inputs above only that
\[
         X_i=P_i(A_i)\in M_k(\mathbb ZG),\qquad \|X_i\|\le2             \tag{2}
\]
with nonconstant real polynomials \(P_i\).
Use the coordinate blocks of [C2434 (3)](Yin_C_A2434_v1.md#statement).
On each block, after conjugation by group labels and passage to a subgroup \(K\), one has
\[
    Q_i(A_i)=y_i I,\quad Q_i=C_p\circ P_i,\quad y_i=h_i+h_i^{-1},
                  \quad C_p(z+z^{-1})=z^p+z^{-p}.                     \tag{3}
\]
Here \(H=\langle h_i\rangle\) is free abelian and normal in \(K\), and \(K\) acts by signs on the list.
The index \(p>0\) can be enlarged to achieve this, as below.
The \(y_i\) are central in \(\mathbb CK\).

Take the field \(B_0=\mathbb C(y_1,\ldots,y_s)\subseteq B\).
Use the orbits over **\(B_0\)** of the root tuples of \(Q_i(t)-y_i\), taking distinct roots.
Then (1) holds on this block **conditionally on the values of the \(y_i\)**.
The base law is the image of Haar measure on \(\widehat H\) by \(z\mapsto(y_i(z))_i\).
The orbit weights now sum to the block size, are rational, and are again integers for torsion-free groups.
This determines the joint law by summing the integrated block laws.
An orbit of zero weight contributes nothing even if some of its tuples are real.

### One polynomial

Take \(A=A^*\in M_k(\mathbb CG)\) with (2) for \(P\) of degree \(d\) and leading coefficient \(a\).
Write \(\mu_A\) for its law and \(\rho\) for the probability law of \(z+z^{-1}\) on the unit circle with Haar measure.
There is an integer \(0\le l\le k\) such that
\[
          \mu_A=\mu_{\rm fin}
             +\frac l d\int_{-2}^2\sum_{P(t)=s}\delta_t\,d\rho(s),     \tag{4}
\]
where \(\mu_{\rm fin}\) has finite support and mass \(k-l\).
Omit the second term for \(l=0\).
When \(l>0\), the second term is absolutely continuous, every complex root over \([-2,2]\) is real, and the spectrum is exactly \(P^{-1}([-2,2])\).
In particular for \(x\in\mathbb C\), writing \(G_0(u)=\log\max\{|z|: z^2-uz+1=0\}\), its logarithmic potential is
\[
          \int\log|x-t|\,d(\mu_A-\mu_{\rm fin})(t)
                      =\frac l d\big(G_0(P(x))-\log|a|\big).         \tag{5}
\]

Suppose also \(A\in M_k(\mathbb ZG)\).
All its atoms are algebraic integers.
When \(l>0\), \(b=1/|a|\) is a positive integer and \(P/a\) is monic integral.
Every nonzero \(f\in\mathbb Z[t]\) with leading coefficient \(c\) satisfies
\[
              \mathcal P(f(A))\ \ge\
                       l\left(\log|c|+\frac{\deg f}{d}\log b\right).   \tag{6}
\]
For \(l=0\) the lower bound means zero, with no restriction on \(a\).
Thus the single-variable test excludes nonintegral rational eigenvalues and gives a quantitative bound even when the polynomial with integral value in (2) has nonintegral coefficients.

## Argument

### Interpolation over the splitting field

Choose normalized representatives of the cosets of the central \(H\) and put \(D=G/H\).
Their products give an \(H\)-valued normalized two-cocycle \(\sigma\).
The central localization is exactly the twisted group algebra \(B^\sigma D\) by the coset basis.
In particular passing to the splitting field \(L\) gives \(L^\sigma D\) with the same basis.
For a character \(z\) the unitary twisted left translations on the basis of \(\ell^2(D)\) use the multipliers \(z(\sigma(g,h))\) for \(g,h\in D\).
They form a faithful representation of the algebraic twisted group ring by applying a sum to the identity vector.
Its identity trace is tracial by the cocycle identity and faithful on positive operators in the generated von Neumann algebra by the commuting right translations.
For polynomials in the original group matrices the ordinary trace is the integral of the specialized traces, since a term contributes only at the identity coset and integration there extracts the identity in \(H\).
This also holds for their joint laws by boundedness on the compact joint range and polynomial approximation.
Including Laurent monomials of \(H\) in the moment test gives the conditional interpretation.

A polynomial identity over \(B\) specializes off the zero sets of its denominators, null sets by the one-variable root bound and induction.
Thus discarding repeated factors preserves annihilation, by selfadjointness in the specializations and then independence of the finite coset basis and of Laurent polynomials.
More explicitly, a rational coefficient vanishing almost everywhere has zero numerator.
For a tuple \(\alpha\) use the interpolating idempotent
\[
           e_\alpha=\prod_i\ \prod_{\beta\ne\alpha_i}
                       \frac{A_i-\beta I}{\alpha_i-\beta}
                               \quad\text{in } M_k(L^\sigma D),       \tag{7}
\]
where \(\beta\) ranges over the other roots in the \(i\)-th list.
These are orthogonal in multiplication, sum to the identity and satisfy \(A_i e_\alpha=\alpha_i e_\alpha\).
This follows by evaluation modulo the separate squarefree polynomials, whose quotient over \(L\) is the product over all tuples.

By [Passman's Theorem 5(i), p. 4, with the matrix reduction](../audits/literature/Pas01/Yin_U001.md#pas01-u001), the sum of the diagonal identity coefficients of each \(e_\alpha\) belongs to \(\mathbb Q\).
Indeed the field \(L\) has characteristic zero and contains all roots of unity, so the shift and diagonal matrices in that reduction work over \(L\) as well.
Tensoring the twisted algebra with the matrix ring in this basis divides the summed trace by \(k\).
The theorem applies to the algebraic idempotent.
It is unnecessary to apply it to any completion.
As the coefficients of the \(A_i\) and the multiplication table are fixed by the automorphisms over \(B\), these rational numbers agree throughout each orbit.

Here and below specialize away from finitely many exceptional Laurent zero sets as follows.
Take a primitive generator of the finite separable extension \(L/B\) and its monic minimal polynomial.
Write the finitely many elements needed in this basis, including the roots and inverses of all differences used.
Avoid zeros of denominators and of the discriminant of the primitive polynomial.
At such a point any choice of root for the specialized primitive polynomial preserves all the required identities, by reduction modulo the monic polynomial before specializing.
This procedure concerns a finite table of elements and equations, without asserting evaluation on the whole field.
The root lists are complete with all the indicated distinctions because their factorizations and inverse identities persist.
The symmetric sums on any orbit of polynomial test values belong to the base field and their specializations are independent of choices.
Equivalently one can use the coefficients of the product of linear factors for the values of any fixed linear form on that orbit.
For all linear forms together, the coefficients in the variables of the linear form require only finitely many elements of the base field.
This determines the multiset of tuples by unique factorization.

At the specialized inputs (7) are the spectral projections, possibly zero, by the joint functional calculus for commuting selfadjoints with finite spectrum.
Thus the rational traces are nonnegative, and a tuple with positive trace must be real.
Summing the equal traces within an orbit gives \(w_{\mathcal O}\) and proves (1).

The sum of (7) on an orbit has coefficients in \(B\) and specializes to an orthogonal projection.
After clearing a common Laurent denominator it is over \(\mathbb CG\).
It gives an actual bounded projection in the original von Neumann algebra.
Indeed the central denominator is invertible as an affiliated operator by Fourier transformation, and the same transformation over the cosets gives precisely the specialized projections almost everywhere.
In detail, in the coordinates \(h u_g\) of a lift \(u_g\), a lift \(u_f\) moves \(g\) to \(fg\) with central multiplier \(\sigma(f,g)\).
This is the twisted action above after Fourier transformation in \(h\).
The regular trace of this projection is \(w_{\mathcal O}\).
For torsion-free \(G\) use the [central assertion of C457 (2)](Yin_C_A0457_v1.md#a-central-subgroup-with-arbitrary-quotient) to conclude integrality.

### Conditioning on the central polynomial values

Apply C2434 to the \(X_i\), including the \(A_i\) among the commuting matrices.
The resulting finitely generated abelian subgroup can be replaced by its subgroup of powers of an exponent killing its finite torsion, and \(p\) by the corresponding multiple.
Retain the original block and the subgroup \(K\), which still acts by signs on the new generators.
The identity \(C_u(C_v(t))=C_{uv}(t)\) gives (3).
All calculations in subgroups use the usual right coset decomposition of the regular representation.

Let \(K'\) be the kernel of the conjugation action on \(H\), of finite index \(m\) in \(K\).
Write the left convolutions over \(K\) as matrices over \(K'\) using the cosets \(xK'\).
This multiplies the summed trace by \(m\), since a diagonal identity coefficient must come from the original identity.
All \(y_i\) still act by scalar matrices because they are fixed by \(K\).
Use the central result over \(K'\) with the root lists in (3), dividing all trace weights by \(m\).
Write \(c_\alpha\) for the resulting individual rational weights.
They are constant on the orbits over \(B\).

The extension \(B/B_0\) is Galois.
Indeed the generators \(h_i\) are roots of \(t^2-y_i t+1\) and the other roots are their inverses.
The automorphisms act by lattice automorphisms on \(H\) and preserve Haar measure on its dual.
Take a common finite Galois splitting field over \(B_0\) including \(B\).
For a polynomial test \(f\), the conditional integral over \(K'\) after division by \(m\) is the specialization of
\[
                            \sum_\alpha c_\alpha f(\alpha)\in B.
\]
Average this element over \(\operatorname{Gal}(B/B_0)\).
This preserves its integral against every bounded function of the \(y_i\) by Haar invariance.
The average is equivalently over the whole splitting group over \(B_0\).
It replaces the individual weights in each larger orbit by their mean, giving (1) with \(w_{\mathcal O}=\sum_{\alpha\in\mathcal O}c_\alpha\).
All roots in an orbit of positive weight are real almost everywhere.
In fact the multiset obtained by applying a field automorphism to a positive-weight orbit over \(B\) is obtained by the corresponding Haar preserving substitution in the coefficients describing that multiset.
The sums in (1) are measurable in the \(y_i\), using the orbit coefficients over \(B_0\) as above.
The formula for polynomial tests on this bounded real range gives the conditional law.

For torsion-free \(G\) the index \(m\) need not be paid in the total weight of an orbit over \(B_0\).
Interpolate a polynomial which vanishes on that orbit and equals one at the other tuples.
The formula using the sum of the complementary Lagrange polynomials has coefficients in \(B_0\).
Clear a common denominator in the \(y_i\) and substitute \(Q_i(t_i)\) for \(y_i\) in the coefficients to obtain an ordinary complex polynomial \(f(t_1,\ldots,t_s)\).
On the root tuples the substitutions restore the \(y_i\), and the cleared factor is nonzero almost everywhere because it is nonzero in \(B\).
The kernel trace of \(f(A)\) on the original block is exactly \(w_{\mathcal O}\).
It is an integer by [C2440 (4)](Yin_C_A2440_v1.md#scalar-tests-and-the-normal-abelian-subgroup), since the polynomials \(Q_i\) in (3) have integral values of norm at most two on these block inputs.
This proves the assertion without dividing any integrality conclusion by a group index.

### The scalar law

For one \(P\), write \(Q=C_p\circ P\) on a block.
If \(h=1\), then \(Q(A)=2I\) there, giving finite spectrum.
Otherwise \(B_0=\mathbb C(y)\) with \(y=h+h^{-1}\) transcendental.
There is just one orbit of roots because \(Q(t)-y\) is irreducible over \(\mathbb C(y)\) by linearity in \(y\) in the two-variable polynomial ring and primitivity over \(\mathbb C[y]\).
Thus the conditional measure uses all \(pd\) roots equally.
Under the arcsine probability \(\rho\), a uniformly chosen root of \(C_p(s)=y\) has law \(\rho\).
For \(y=2\cos v\) take the cosines doubled at \((v+2\pi j)/p\), \(0\le j<p\), with \(v\) uniform on \([0,2\pi]\).
These give all roots almost surely and mixing the angles gives a uniform angle.
Composing the two uniform choices proves (4), with \(l\) the sum of the sizes of the infinite-direction blocks.

If \(l>0\), almost surely all \(d\) roots for \(P(t)=s\) are real.
Taking limits gives real roots for every \(s\in[-2,2]\) by continuity of polynomial root multisets.
Every such preimage is in the support by the same continuity and full support of \(\rho\).
The finite blocks also have \(P\)-values in this interval.
Faithfulness gives the asserted equality of spectra.
The second measure in (4) is absolutely continuous since the image under \(P\) of any Lebesgue null subset of this compact real set is null and \(\rho\) is absolutely continuous.

Taking logarithms of absolute values in \(P(x)-s=a\prod_{P(t)=s}(x-t)\) and integrating gives (5).
Indeed
\[
   \int \log|u-s|\,d\rho(s)
       =\int_{\mathbb T}\log|z^2-uz+1|\,dm(z)=G_0(u)
\]
for Haar probability \(m\).
For each root \(v\), the mean of \(\log|z-v|\) is \(\log\max(1,|v|)\) by the power series for the logarithm inside the disk and factoring out \(v\) outside.
For a root on the circle take radial limits, using after rotation the integrable logarithmic bound at angle zero from
\(|e^{it}-r|^2=(1-r)^2+2r(1-\cos t)\) for \(r\ge1/2\).
The two roots are reciprocal.
All negative parts in (5) are therefore integrable, since the positive parts are bounded for fixed \(x\).

### The integral coefficients

Suppose \(A\) is integral.
On every finite-spectrum block its powers lie in a fixed finite set of group positions by polynomial reduction.
The \(\mathbb Z\)-module generated by these powers is finitely generated since it lies in a finite free module.
Multiplication by the block preserves this module, so a monic integral polynomial annihilates the block by applying the determinant identity to a finite generating list and then to the identity matrix.
This proves the assertion about atoms.

When \(l>0\), the powers through \(d\) of the original \(A\) are linearly independent by infinite spectrum.
They are integral and \(P(A)\) is integral, so comparison at a nonsingular coefficient minor gives \(P\in\mathbb Q[t]\).
Take a block with \(h\) of infinite order and again restrict to \(K'\).
The resulting integral matrix \(A'\) is annihilated by
\[
             \frac{C_p(P(t))-h-h^{-1}}{a^p} \in B[t],
                               \qquad B=\mathbb C(h).                \tag{8}
\]
This polynomial is irreducible even over \(B\).
In fact \(z^2-C_p(P(t))z+1\) is irreducible over \(\mathbb C(t)\) as a polynomial in \(z\).
The discriminant \(C_p(P(t))^2-4\) cannot be a square, since a rational square root would be polynomial and the difference of the two squares would be the nonzero constant four, forcing both polynomials to be constant.
Primitivity in both variables gives the claim over \(\mathbb C(z)\), with \(z=h\).
Thus (8) is the minimal polynomial in the central localization.

Every power of \(A'\) is supported on a fixed finite union of \(H\)-cosets by reduction using (8).
Let \(R=\mathbb Z[h,h^{-1}]\).
The \(R\)-module generated by the powers, including the identity, is a submodule of a finite free \(R\)-module by integrality and the coset bound.
It is finitely generated since \(R\) is Noetherian and is preserved by multiplication by \(A'\).
The same determinant identity yields a monic annihilator over \(R\).
The coefficients of (8), as symmetric expressions in a sublist of its roots, are integral over \(R\).
They lie in \(\mathbb Q(h)\) and hence belong to \(R\) by integral closure of the Laurent polynomial ring.
Comparing the coefficient of \(h\) gives \(a^{-p}\in\mathbb Z\), so \(1/a\in\mathbb Z\).
The polynomial \(C_p(P(t))/a^p\) has integer coefficients as well.
Since \(C_p(a x)/a^p\) is monic integral in \(x\), \(P(t)/a\) is integral over \(\mathbb Z[t]\).
It lies in \(\mathbb Q(t)\), which proves the assertion by integral closure.

For the finite blocks the logarithm of \(f(A)\) is nonnegative by [C2438 part 3](Yin_C_A2438_v1.md#statement) with trivial independent group.
The restrictions of \(P(A)\) still satisfy (2) after the block changes of labels.
For the continuous measure, factor \(f\) over \(\mathbb C\), include the leading coefficient and apply (5) to every root.
The roots themselves have measure zero there.
As \(G_0\ge0\), this proves (6).

## Current assessment

[Selected decision](#decision-reviewed-branch-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:59 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional measures, rational weights, integer orbit masses without torsion, the one-variable law, coefficients and logarithmic bound. |
| argument | [Argument](#argument) | Interpolation in the splitting field, twisted specialization, averaging, the two irreducibilities, the Laurent module and the logarithmic calculation. |
| dependency | [Pas01 U001](../audits/literature/Pas01/Yin_U001.md#pas01-u001) | Theorem 5(i) on p. 4 over a characteristic-zero field and the matrix reduction with roots of unity. |
| dependency | [C457](Yin_C_A0457_v1.md#decision-reviewed-abelian-denominators) | Central denominator case of (2) for the trace of the sum of projections. |
| dependency | [C2434](Yin_C_A2434_v1.md#decision-reviewed-cosine-coordinates) | Simultaneous coordinate blocks, sign action and common polynomial. |
| dependency | [C2440](Yin_C_A2440_v1.md#decision-reviewed-root-choices) | Integer kernel trace in (4) for a polynomial cutting out an orbit over the field of central values. |
| dependency | [C2438](Yin_C_A2438_v1.md#decision-reviewed-finite-images) | Nonnegativity on the finite-spectrum blocks by part 3. |

### Decision reviewed-branch-weights

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:03 |
| status | proved |
| reason | Rationality in the splitting field fixes the individual trace weights. The orbit test recovers integrality on the original block and the single-variable irreducibility determines every continuous branch. I accept the conditional laws and the arithmetic consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional measures, rational weights, integer orbit masses without torsion, the one-variable law, coefficients and logarithmic bound. |
| argument | [Argument](#argument) | Interpolation in the splitting field, twisted specialization, averaging, the two irreducibilities, the Laurent module and the logarithmic calculation. |
| dependency | [Pas01 U001](../audits/literature/Pas01/Yin_U001.md#pas01-u001) | Theorem 5(i) on p. 4 over a characteristic-zero field and the matrix reduction with roots of unity. |
| dependency | [C457](Yin_C_A0457_v1.md#decision-reviewed-abelian-denominators) | Central denominator case of (2) for the trace of the sum of projections. |
| dependency | [C2434](Yin_C_A2434_v1.md#decision-reviewed-cosine-coordinates) | Simultaneous coordinate blocks, sign action and common polynomial. |
| dependency | [C2440](Yin_C_A2440_v1.md#decision-reviewed-root-choices) | Integer kernel trace in (4) for a polynomial cutting out an orbit over the field of central values. |
| dependency | [C2438](Yin_C_A2438_v1.md#decision-reviewed-finite-images) | Nonnegativity on the finite-spectrum blocks by part 3. |
| review | [R2472](../audits/reviews/Yin_R_A2472_v1.md#finding) | Complete proof at the four Claim interfaces, with the source statement and applicability of Pas01 checked in the author manuscript. |
