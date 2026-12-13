---
author: Yin
---
# Individual determinant class rules out rank drops at a transcendental parameter

The main agent developed this argument for Yin on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the [coefficient question shared with A0001, A0004 and A0005](../strategies/Yin_S_A0024.md#route).
The hypothesis below asks only for individual finiteness of the logarithmic determinants.
It concerns the entire class allowing torsion, since the [fixed integral template in C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) uses torsion.
The calculation works with an arbitrary generic kernel in a matrix pencil.

## Statement

Let \(\mathsf{DC}\) mean that every square integral group-ring matrix over every discrete group has finite logarithmic Fuglede–Kadison determinant \(\mathcal P\) with zero singular values omitted.
Use left convolution, regular rank given by the trace of the range projection and the canonical group trace summed on the matrix diagonal.

1. Assume \(\mathsf{DC}\).
   For every discrete group \(G\), every rectangular polynomial matrix \(A(z)\) over \(\overline{\mathbb Q}G\) in one commuting variable and every transcendental \(\alpha\in\mathbb C\),
   \[
                    \operatorname{rk}_G A(\alpha)
                  =\sup_{z\in\mathbb C}\operatorname{rk}_G A(z).     \tag{1}
   \]
   In particular every eigenvalue of any matrix over \(\overline{\mathbb Q}G\) is algebraic.
   The same assertion holds for actual finite rational matrix expressions over \(\overline{\mathbb Q}G\), allowing unbounded affiliated inverses and an unbounded square output.
   In the latter assertion an eigenvalue means a nonzero kernel projection of the output minus the scalar in the affiliated algebra.
2. Still under \(\mathsf{DC}\), for any subfield \(K\subset\mathbb C\) of transcendence degree at most one over \(\mathbb Q\), two embeddings into \(\mathbb C\) agreeing on \(K\cap\overline{\mathbb Q}\) give the same ranks of matrices over \(KG\).
   Each such rank is a limit of ranks at algebraic coefficients in the same size and on the same group.
   Thus the strong Atiyah assertion on \(G\) over \(\overline{\mathbb Q}\) transfers to all these fields with the same denominator.
3. Conversely any failure of (1) on even one group, including one torsion-free group, yields a finitely generated group carrying an injective positive integral Gram matrix of determinant zero.
   The output group here may have torsion.
   It need not be the group supporting the rank drop.

The argument does not assert equality under embeddings that move algebraic constants, algebraic integrality of eigenvalues, or a transfer for arbitrary transcendence degree.
It leaves \(\mathsf{DC}\) open.

## Argument

### Pencils and the total size of their rank drops

First take a square integral pencil \(A(z)=A_0+zA_1\) of size \(k\), and set \(r=\sup_z\operatorname{rk}_G A(z)\).
For every finite list of distinct complex numbers \(z_1,\ldots,z_d\),
\[
                    \sum_{j=1}^d(r-\operatorname{rk}_G A(z_j))\le k .
                                                                    \tag{2}
\]
Indeed on input polynomials of degree at most \(d-2\), multiplication by \(A\) has outputs of degree at most \(d-1\).
Evaluating the output at the \(d\) points is an invertible coordinate change and gives rank at most the sum of the \(d\) ranks.
Evaluating instead at \(d-1\) distinct points of rank greater than \(r-\eta\) gives rank at least \((d-1)(r-\eta)\) since evaluation on the input is then invertible.
Such points exist by lower semicontinuity of rank as in [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring).
Let \(\eta\downarrow0\).
For \(d=1\) the bound is immediate.
This proves (2), even when \(r<k\).

### Small irreducible polynomials

Assume a transcendental point \(\alpha\) has positive rank loss \(\delta=r-\operatorname{rk}_G A(\alpha)\).
For arbitrarily large integers \(n\) we will use a primitive irreducible polynomial \(f\) over \(\mathbb Z\) of degree \(d\ge1\) such that, writing \(M(f)\) for ordinary multiplicative Mahler measure,
\[
       w=d+\log M(f),\qquad 1\le w\le C_0 n,\qquad
                  0<|f(\alpha)|\le \exp(-c_0 n w) .                \tag{3}
\]
The positive constants can depend on \(\alpha\), and we may choose a sequence with \(w\to\infty\).

To see this, evaluate all polynomials of degree at most \(n\) with coefficients in \(\{0,\ldots,2^n\}\) at \(\alpha\).
The values are distinct and lie in a square of side at most
\(2(n+1)2^n\max(1,|\alpha|)^n\).
Divide each side into \(\lfloor 2^{n^2/3}\rfloor\) intervals.
Two values share a subsquare, so their difference gives an integer polynomial \(P\) of coefficient height at most \(2^n\) with
\[
                            0<|P(\alpha)|\le e^{-c n^2}
\]
for a fixed \(c>0\) and large \(n\).
Factor \(P\) over the integers into its constant content and primitive irreducible factors, with repetitions.
By the [circle formula for Mahler measure](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel), every nonzero integer polynomial has \(M\ge1\), the measure is multiplicative, and
\[
                        M(P)\le\|P\|_1\le(n+1)2^n .
\]
Thus the weights \(\deg f+\log M(f)\) sum to \(O(n)\), while the quantities \(-\log|f(\alpha)|\) sum to at least \(c n^2\).
One factor satisfies (3).
The root product formula also gives \(\sum_i|f_i|\le2^d M(f)\) for \(f(z)=\sum_{i=0}^d f_i z^i\), by bounding each linear factor's coefficient sum.
Only finitely many integer polynomials can have bounded \(w\).
No fixed nonzero polynomial can meet (3) along unbounded \(n\), proving the last assertion.
Choose pairwise nonassociate irreducibles along a subsequence.
Their sets of roots are disjoint and each has simple roots in characteristic zero.
By (2), the sum of the rank losses on the roots of an individual selected polynomial tends to zero.

### A large mass at small positive singular values

Take the companion \(T_f\) with ones on the superdiagonal and last row
\((-f_0/f_d,\ldots,-f_{d-1}/f_d)\).
Use the integral matrix
\[
 B_f=(\operatorname{diag}(1,\ldots,1,f_d)\otimes I_k)
                 (I_d\otimes A_0+T_f\otimes A_1).                  \tag{4}
\]
The scalar factor has \(d\) coordinates, consisting only of \(f_d\) if \(d=1\).
By the Vandermonde change of basis and the invertible row scaling, its nullity is
\[
            d(k-r)+\sum_{f(z)=0}(r-\operatorname{rk}_G A(z)).
\]
In particular it is at most \(d(k-r)+\delta/2\) for the later polynomials in the sequence.
This calculation needs no conditioning estimate on the Vandermonde matrix.

We may perturb the coefficients of \(f\) to a polynomial \(g\) with the same degree and leading coefficient, simple roots and one root at \(\alpha\).
For \(d=1\) take \(g=f-f(\alpha)\).
For \(d\ge2\) use
\[
                         g(z)=f(z)-f(\alpha)+u(z-\alpha)
\]
with \(|u|\le |f(\alpha)|\).
Indeed the polynomial \((f(z)-f(\alpha))/(z-\alpha)\) is nonconstant.
Adding \(u\) avoids both its finitely many critical values with the appropriate sign and a zero at \(\alpha\), outside a finite list.
Then \(B_g\), defined over \(\mathbb CG\) by (4), has nullity at least \(d(k-r)+\delta\).
The only changed blocks in (4) are in the last row in the positions affected by the constant and linear terms.
Thus
\(\|B_f-B_g\|\le C_A|f(\alpha)|\)
for a fixed \(C_A\ge1\) depending on the pencil and \(\alpha\).
On \(\ker B_g\) this bounds the norm of \(B_f\).
The trace of its singular projection up to \(C_A|f(\alpha)|\) is consequently at least the nullity of \(B_g\), by intersecting with the spectral space strictly above the bound if the inequality failed.
Removing \(\ker B_f\) gives
\[
        b_{B_f}(C_A |f(\alpha)|)\ge\delta/2,\qquad
        L(B_f)\ge\tfrac{\delta}{2}(c_0 n w-\log C_A),               \tag{5}
\]
where \(b_B(x)\) is the trace of \(\mathbf1_{(0,x]}(|B|)\) and \(L(B)\) is the integral of the negative part of the logarithm over the positive spectrum.

### Computing many copies of one integer linear form

Let \(D\) be a power of two with \(D\asymp w\), large enough to hold \(d+1\) indices and the signed binary expansions of all \(f_i\).
Such a choice follows from the coefficient bound after (3).
Take \(D\) copies of the input of (4).
We claim that \(I_D\otimes B_f\) has a signed group-ring linear circuit in the [sense of C482](Yin_C_A0482_v1.md#statement) using at most
\[
                C'_A D^{\omega}\log(2D)\quad\text{gates},
                        \qquad \omega=\log_2 7<3.                 \tag{6}
\]
All block calculations with \(A_0,A_1\) use \(O_A(dD)\) gates, because the two integral matrices are fixed.
The last row of (4) then requires for each output coordinate the same integer linear form on \(d+1\) quantities per copy, using coefficients \(f_d,-f_0,\dots,-f_{d-1}\).
We can spend a fixed multiple depending on \(k\) for its coordinates.

Put the input quantities in a \(D\)-by-\(D\) array \(Y\) with copies as columns, padding the unused rows by zero.
If the coefficient of row \(i\) is \(\sum_j 2^j E_{ji}\) with \(E_{ji}\in\{-1,0,1\}\), first compute \(EY\), then sum its rows in each column with the binary weights by repeated doubling and addition.
The last step costs \(O(D^2)\) gates.
For the product use the recursion of [Strassen, Str69, pp. 354–355](https://doi.org/10.1007/BF02165411).
For a left array with blocks \(a,b,c,d'\) in row order and a right one with \(e,f',g,h\), take
\[
 \begin{array}{ll}
 M_1=(a+d')(e+h),& M_2=(c+d')e,\\
 M_3=a(f'-h),& M_4=d'(g-e),\\
 M_5=(a+b)h,& M_6=(c-a)(e+f'),\\
 M_7=(b-d')(g+h).&
 \end{array}
\]
The four output blocks in row order are
\(M_1+M_4-M_5+M_7,\ M_3+M_5,\ M_2+M_4,\ M_1-M_2+M_3+M_6\), by expansion.
The left arrays throughout consist of known integers.
Each scalar at a leaf has absolute value at most \(D\), since each step at most doubles the entry bound and the depth is \(\log_2 D\).
Multiplication of a variable by one such scalar costs \(O(\log(2D))\) signed addition gates.
Right-array sums and output combinations use \(O(D^2)\) additions at the top level and the corresponding squared sizes in the subproblems.
The recurrence with seven subproblems of half the side length gives (6).
Only integer multiples and additions of input vectors have been used in this product.

### Consequence for determinant class

For \(I_D\otimes B_f\), the size \(kdD\) and (6) give the parameter \(n_{\rm circ}\) of C482 at most \(C''_A D^\omega\log(2D)\).
The negative logarithmic integral of the direct sum is \(D L(B_f)\).
Since \(w\asymp D\) and \(n\ge w/C_0\), (5) bounds this integral below by a positive constant times \(D^3\) for large \(D\).
In particular its ratio to
\[
              n_{\rm circ}\log^2(2+n_{\rm circ})
                          \log\log(4+n_{\rm circ})
\]
is unbounded.
By [C482, (1)–(3)](Yin_C_A0482_v1.md#decision-reviewed-fixed-template), this gives the injective positive integral Gram example in part 3.
It contradicts \(\mathsf{DC}\) and proves (1) for integral pencils.
The use of many copies of the same form is essential to the saving in (6).
The argument would not gain the required power by charging each coefficient its own binary expansion for every copy.

### Other matrices, fields and eigenvalues

After padding, multiplication by a fixed scalar clears constant rational denominators.
For a matrix polynomial of positive degree \(a\), introduce variables \(x_0,\ldots,x_{a-1}\) and equations \(x_{i+1}-z x_i=0\) for \(0\le i<a-1\).
Use the remaining equations
\[
                \sum_{i=0}^{a-1} A_i x_i+z A_a x_{a-1}=0 .
\]
The resulting square pencil has exactly the original nullity, by the graph \(x_i=z^i x_0\).
Thus the rational polynomial case follows, including a failure of (1) giving the same obstruction.
For coefficients in a number field, take multiplication matrices on a rational basis.
Over \(\mathbb C\) this gives the direct sum over the embeddings.
For each summand the rank is its supremum outside a countable subset by (2) and the pencil construction.
The supremum of the sum is therefore the sum of the suprema.
At a transcendental parameter the rational case gives that maximal sum, forcing each summand to have its maximal rank.
Equivalently any failure in a summand gives a failure in the rational polynomial case.
No equality between the different suprema is needed.

For a finite extension of \(\mathbb Q(z)\), the [argument by components in C476](Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) uses the estimate there only through maximality at independent base parameters, its (3).
For one parameter we have just proved that input under \(\mathsf{DC}\).
Specifically, restriction to the power basis of a primitive element gives a sum over its distinct roots at each point off the discriminant and denominators.
Each irreducible component over \(\overline{\mathbb Q}\) has a rank supremum which is approached at algebraic points.
The sum attains the sum of the suprema at every transcendental parameter, so each branch attains its own supremum there.
Embeddings agreeing on the algebraic constants select the same component, by the field argument in C476.
Applying this to the finitely generated subfield of the coefficients proves part 2.
The closed denominator lattice for ranks gives the one for nullities by subtraction from the number of columns.

Finally linearize a fixed rational output \(T\) over \(\overline{\mathbb Q}G\) by [the auxiliary system in C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison).
Subtracting \(zI\) in the output block leaves the auxiliary pivot an affiliated unit.
The full pencil has the same nullity as \(T-zI\) in the affiliated ring.
That latter nullity is zero outside a countable set.
Indeed for finitely many distinct eigenvalues their kernel modules form a direct sum, since the scalar Lagrange polynomials in \(T\) select each module from the sum.
The total dimension cannot exceed the output size by rank monotonicity in the finite affiliated ring.
Equivalently the row of these kernel projections has an affiliated left inverse on the sum of the separate coordinate modules given by the Lagrange polynomials followed by the projections.
Thus the pencil has full rank somewhere.
Equation (1) gives full rank at every transcendental point, proving the eigenvalue assertion.

## Current assessment

[Selected decision](#decision-reviewed-one-parameter)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T20:07 |
| status | open |
| reason | The many-copy circuit estimate and the companion perturbation for a pencil with a persistent kernel await independent proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Maximal rank at transcendental parameters, one-variable coefficient fields, actual rational eigenvalues and the divergence consequence. |
| argument | [Argument](#argument) | Interpolation, irreducible selection, companion perturbation, signed linear circuits on multiple copies and the field reductions. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Equivalence of the circuit bound and individual determinant class for the unrestricted group class, including the injective consequence. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Evaluation on the polynomial input space and lower semicontinuity of regular rank. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Multiplicative Mahler measure of a polynomial in one variable. |
| dependency | [C476](Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | The finite-extension step only, with the input on one independent parameter proved here. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual auxiliary systems and rank elimination in the affiliated ring. |
| support | [Str69](#computing-many-copies-of-one-integer-linear-form) | Original seven-product method, with the formulas and the cost in signed additions verified here. |
| support | [C351](Yin_C_A0351_v1.md#full-polynomial-evaluations-at-a-transcendental-point) | Earlier full-rank formulation under the integral determinant bound. |

### Decision reviewed-one-parameter

| Field | Value |
| --- | --- |
| date | 2026-12-13T20:20 |
| status | proved |
| reason | The common kernel loss cancels in the companion comparison. Computing the shared coefficient forms on many copies costs a strictly smaller power than the logarithmic loss. The template for all groups gives the conditional rank and eigenvalue statements. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Maximal rank at transcendental parameters, one-variable coefficient fields, actual rational eigenvalues and the divergence consequence. |
| argument | [Argument](#argument) | Interpolation, irreducible selection, companion perturbation, signed linear circuits on multiple copies and the field reductions. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Equivalence of the circuit bound and individual determinant class for the unrestricted group class, including the injective consequence. |
| dependency | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Evaluation on the polynomial input space and lower semicontinuity of regular rank. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Multiplicative Mahler measure of a polynomial in one variable. |
| dependency | [C476](Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | The finite-extension step only, with the input on one independent parameter proved here. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual auxiliary systems and rank elimination in the affiliated ring. |
| support | [Str69](#computing-many-copies-of-one-integer-linear-form) | Original seven-product method, with the formulas and the cost in signed additions verified here. |
| support | [C351](Yin_C_A0351_v1.md#full-polynomial-evaluations-at-a-transcendental-point) | Earlier full-rank formulation under the integral determinant bound. |
| review | [Independent finding R430](../audits/reviews/Yin_R_A0430_v1.md#transcendental-rank-finding) | Whole proof including the coefficient cost, powers in the circuit estimate, the finite extension step and the actual affiliated eigenvalue test. |
