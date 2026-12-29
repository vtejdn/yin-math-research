---
author: Yin
---

# Ranks and inverses over polynomial preimages of intervals with free letters

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) and [S13](../strategies/Yin_S_A0013.md#route) for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
The simultaneous form in [C2434](Yin_C_A2434_v1.md#statement) puts the equations for the different coordinates over one abelian group on each block.
Interpolation separates algebraic choices of their roots.
The potential poles come from one coordinate at a time, so boundedness permits specialization even at the trivial character.

## Statement

Let \(G\) be a discrete group.
Take commuting selfadjoint \(A_1,\ldots,A_s\in M_k(\mathbb CG)\), with \(s,k\ge1\).
Suppose that for nonconstant real polynomials \(P_i\) one has
\[
                X_i=P_i(A_i)\in M_k(\mathbb ZG),\qquad \|X_i\|\le2.     \tag{1}
\]
Use left convolution and summed regular traces \(\mathrm t\).
Allow an independent free group \(F_l\) of any fixed finite rank, including zero, and set \(J=G\times F_l\).
Write \(U_J\) for the affiliated algebra and \(D_J\) for the division closure of \(\mathbb CJ\) in \(U_J\).

Form finite rectangular matrix expressions \(Y\) with the whole \(A_i\) as variables, using complex scalars and free basis elements times \(I_k\), arithmetic, outer block formation, adjoints and generalized inverses.
The generalized inverse \(B^\dagger\) is the inverse between supports extended by zero.
Ordinary square inverses may be used where defined.

1. All entries of \(Y\), now including the individual entries inside the \(k\)-by-\(k\) blocks, lie in \(D_J\).
   In particular, if a system
   \[
                    Lx=b,\qquad yL=c,\qquad u=cx=yb                     \tag{2}
   \]
   has affiliated solutions, a square \(L\) of the stated form and a column and row \(b,c\) over \(D_J\), then \(u\in D_J\).
   For the group-ring systems of [C2031 (3)](Yin_C_A2031_v1.md#the-value-of-the-two-dimensions) on a nontrivial finitely generated torsion-free \(J\), the restriction on \(L\) suffices for the unrestricted commutator equation to give rationality at this output.

2. If \(G\) is torsion-free then \(\operatorname{rk}_J Y\) is an integer.
   Moreover in this case
   \[
       \mathrm t(\mathbf1_{(0,t]}(|Y|))+\mathrm t(\mathbf1_{[1/t,\infty)}(|Y|))
                           \le C t^\beta\qquad(0<t\le1),                \tag{3}
   \]
   where \(C<\infty\) and \(\beta>0\) are independent of \(G\) and the \(A_i\), for fixed \(k,s,P_i\) and expression with fixed scalar inputs.
   A rational exponent can be computed using only the degrees and the expression format with its variable and scalar positions.
   The constant is computable for fixed algebraic coefficients and scalar inputs.
   The absolute logarithm on the positive spectrum thus has a uniform integral bound.
   For **the estimate (3) alone**, the \(A_i\) may even be arbitrary commuting bounded selfadjoints in \(M_k(\mathcal N(G))\) satisfying (1).

In particular for \(l=0\) both claims apply to the kernel projections of all matrix polynomials in the tuple.
No assertion about a universal test allowing arbitrary group-ring matrices as extra coefficients is needed here.

## Argument

### Scalar tests and the normal abelian subgroup

For each complex scalar polynomial \(f\) in the \(s\) variables, let \(E_f\) be the kernel projection of \(f(A)\).
We first prove
\[
 E_f\in M_k(D_G),\qquad
         \mathrm t(E_f)\in\mathbb Z\quad\text{if }G\text{ is torsion-free}.    \tag{4}
\]
Apply [C2434 (3)](Yin_C_A2434_v1.md#statement) to the \(X_i\), including the \(A_i\) in the commuting family.
On each block, after conjugation by group labels, the \(A_i\) are over \(\mathbb CK\) for a subgroup \(K\le G\) with a finitely generated abelian normal subgroup \(H\).
Writing \(h_i\) for its indicated generators, we have
\[
          Q_i(A_i)=y_i I,\qquad Q_i=C_p\circ P_i,\qquad
                   y_i=h_i+h_i^{-1}\in Z(\mathbb CK).
\]
Here \(C_p(z+z^{-1})=z^p+z^{-p}\).
Replace \(p\) by a multiple and take the corresponding powers of all \(h_i\) so that their new subgroup \(H\) is free abelian.
It suffices to kill the finite torsion subgroup of the old \(H\).
The action of \(K\) on the new \(H\) still factors through a finite group, acting by signs on the list.
All trace and division closure conclusions pass to \(G\) by the right coset decomposition, since group inclusion preserves affiliated operations.
The diagonal changes of labels and the block sums preserve the conclusions as well.

Work on one block.
Put \(R=\mathbb CH\), a Laurent polynomial ring, and let \(B\) be its fraction field.
Make \(Q_i(t)-y_i\) monic by scalar division.
For \(h_i=1\) take just the monic product of its distinct linear factors, which still annihilates \(A_i\) by selfadjointness.
For \(h_i\ne1\) the polynomial is already separable over \(B\), since a common root with its derivative would make \(y_i\) a complex constant.
Call the resulting monic polynomials \(q_i\in R[t]\), with distinct root lists \(S_i\) in a common splitting field over \(B\).
Let \(\Delta=\prod_i\operatorname{disc}(q_i)\ne0\).
It is invariant under \(K\).

### Separating root tuples

Use interpolation on all root tuples, including those which may never occur on our block.
With \(t=(t_1,\ldots,t_s)\) put
\[
   e(t)=\sum_{\substack{\alpha\in\prod_i S_i\\ f(\alpha)=0}}
                  \prod_i\prod_{\substack{b\in S_i\\b\ne\alpha_i}}
                           \frac{t_i-b}{\alpha_i-b}.                    \tag{5}
\]
Its coefficients are in \(B\), since the equation selecting the tuples is invariant under the splitting field automorphisms over \(B\).
They are fixed also by the action of \(K\) on \(B\), since each such automorphism extends to the splitting field permuting the same lists and respecting \(f\).
Indeed an extension to an algebraic closure carries the splitting field onto itself because it preserves the defining polynomials.
Moreover \(\Delta e\in R[t_1,\ldots,t_s]\).
Multiplication by the discriminants clears the root differences, and the remaining coefficients are integral over \(R\) and belong to \(B\).
This gives membership in \(R\) since Laurent polynomial rings are integrally closed.
Equivalently, a reduced fraction satisfying a monic polynomial cannot have a nonunit denominator, by unique factorization.

To justify evaluation on the operators, reduce modulo the monic \(q_i(t_i)\).
In that quotient over \(B\) the identities
\[
             e^2=e,\qquad fe=0,\qquad fa=1-e
\]
hold for a polynomial \(a\) obtained by interpolating \(1/f\) at the remaining tuples and zero at the selected ones.
The identities follow by testing every root tuple, since the quotient over the splitting field is the product of the evaluation fields by successive one-variable interpolation.
The same symmetries put the coefficients of \(a\) in the \(K\)-invariant part of \(B\).
Every nonzero member of \(R\) is an affiliated unit by Fourier transformation on \(H\), since nonzero Laurent polynomials have Haar null zero sets.
The invariant fractions are central affiliated operators over \(K\).
Hence all three identities hold on substitution of the commuting \(A_i\).
The operator \(e(A)\) belongs to the commutative affiliated algebra of the \(A_i\) and these central normal coefficients, so the identities make it exactly the orthogonal projection \(E_f\).
In particular its entries belong to \(D_K\), and \(\Delta E_f\) is over \(\mathbb CK\).

### Removing the possible poles at the identity

For integer traces assume \(G\) torsion-free.
We verify the nonvanishing denominator hypothesis of [C457](Yin_C_A0457_v1.md#removing-the-index-when-the-denominator-survives-augmentation).
Write any entry of \(\Delta E_f\) as \(\sum_x b_x x\) for distinct right cosets \(Hx\), \(b_x\in R\).
Each \(b_x/\Delta\) is essentially bounded on the dual torus of \(H\).
Indeed applying the trace preserving expectation to \(H\) after multiplication of the corresponding entry of \(E_f\) by \(x^{-1}\) on the right gives a bounded coefficient, and multiplication by \(\Delta\) gives \(b_x\).
Equivalently this expectation is compression to the subgroup on the regular Hilbert space.

Each nonconstant discriminant in \(\Delta\) is a Laurent polynomial in a single \(h_i\).
Writing \(h_i\) as a power of a primitive lattice vector and factoring in one variable, all nonunit factors of \(\Delta\) are of the form \(v-\lambda\), where \(v\) is primitive in \(H\) and \(\lambda\in\mathbb C^\times\).
Use \(v\) as a coordinate of the torus.
For a factor with \(|\lambda|=1\), its full multiplicity in \(\Delta\) must divide out of every \(b_x\).
Otherwise a remaining pole in that variable for almost all choices of the other variables contradicts essential boundedness by Fubini.
Here the nonzero residual polynomials at \(v=\lambda\) vanish on null sets only.
This includes the case of one variable.
Thus after cancellation the whole matrix has a common denominator in \(R\) nonzero at the trivial character.
It works on the right as required there, by taking adjoints of the left denominator identity and using \(E_f^*=E_f\).
The one-step lattice filtration \(0\subseteq H\) has finite action, so [C457 after (15)](Yin_C_A0457_v1.md#removing-the-index-when-the-denominator-survives-augmentation) gives integer trace, including the trivial subgroup case by its central assertion.
This proves (4).

### Partitions for the free group operations

Write \(\nu\) for the joint spectral measure of \(A\), of mass \(k\).
First evaluate on a numerical tuple \(a\in\mathbb R^s\) with the free letters still in \(F_l\).
For expressions with only genuine square inverses, domain and rank are decided by the zero patterns of a computable finite list of polynomials in the real scalar parameters, as in [C1746](Yin_C_A1746_v1.md#zero-tests-over-the-free-group).
Use its affine borders and finite tests with all scalar inputs as parameters, without adding any central letters.
The ranks are integers by the [free division ring calculation of C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
For \(l=0\) these assertions are just Gaussian elimination and minors.

Generalized inverses reduce to finitely many such expressions.
Process the operations in order.
At a matrix \(B\) of rank \(r>0\) choose a square invertible submatrix of size \(r\), testing in a fixed order, over the free division ring.
Such a submatrix exists by elimination.
The columns selected by this submatrix give a full column matrix \(V\), and reading the selected rows and using the inverse submatrix gives the unique full row matrix \(W\) with \(B=VW\).
Column and row fullness give respectively injectivity and dense range by the division ring rank comparison, so the two Gram inverses in
\[
           B^\dagger=W^*(WW^*)^{-1}(V^*V)^{-1}V^*
\]
are genuine affiliated inverses.
The two products with \(B\) are the respective selfadjoint support projections by multiplication.
Use zero in rank zero.
Testing the required submatrices creates only finitely many branches defined by polynomial zero tests.
This also gives a finite list of expressions with genuine inverses to which the uniform estimates below can be applied.

The calculation over \(J\) integrates these free group calculations against \(\nu\).
Indeed the original tuple generates a commutative von Neumann algebra on which the trace is integration against \(\nu\), and the free coordinates give an independent tensor factor.
Bounded matrices and their spectral projections decompose pointwise.
For affiliated operations one may take spectral truncations and pass in measure, as in [C1746](Yin_C_A1746_v1.md#passing-to-the-product-group).
In detail the integrated trace of a singular count is its fiber integral on bounded inputs.
Truncating each measurable affiliated field at increasing norms converges in measure on each fiber and globally by bounded convergence of the counts.
Sums and products preserve this convergence by the [singular count inequalities in C2423](Yin_C_A2423_v1.md#singular-counts).
The generalized inverse is obtained pointwise by polar decomposition, with the supporting projections and reciprocal on the positive spectrum given by measurable spectral calculus.
Equivalently the bounded regularizations \(B^*(BB^*+\epsilon I)^{-1}\) converge in measure to that inverse fiberwise and globally.
This proves the integration of the ranks and singular measures and the almost everywhere criterion for each required genuine inverse.
The same reasoning applies to arbitrary bounded selfadjoints in the last assertion of part 2.

Return to the group-ring \(A_i\).
With the other constants fixed, each test is the vanishing of a scalar polynomial in \(a\).
Its spectral projection satisfies (4).
Products of such zero projections are again zero projections by summing absolute squares of the testing polynomials on real arguments.
Hence the projections for Boolean combinations have entries in \(D_G\) and have integer traces for torsion-free \(G\) by inclusion and exclusion.
On each piece the fiber rank is a constant integer.
This proves the rank assertion.

For the entry assertion use the [Gram elimination of C132](Yin_C_A0132_v1.md#argument) in \(D_J\).
A square matrix over that ring which is invertible over \(U_J\) has inverse entries in \(D_J\).
Indeed the successive Gram pivots of its columns are affiliated units and scalar inverse closure suffices.
All partition projections commute as whole matrices with the operators in the expression.
On a piece with projection \(P\), carry out the selected ordinary inverse calculation in the corner.
At each square inverse, extend the matrix by the identity on the complement of \(P\) in each outer coordinate and compress the inverse back.
The extension is a unit by the almost everywhere domain criterion.
The entries used at every step are thus in \(D_J\), which is closed under adjoints by its definition.
Summing the pieces proves part 1, since in (2) we have \(u=cL^\dagger b\) by \(LL^\dagger L=L\).

### Uniform bounds across choices of roots

Assume torsion-freeness and now allow the more general \(A_i\) for the estimate.
All possible real \(a_i\) in the joint spectrum lie in a bounded interval fixed by \(P_i\), since \(|P_i(a_i)|\le2\).
Use the finitely many ordinary expressions of the preceding argument.
For each, [C1745 (1)](Yin_C_A1745_v1.md#statement) bounds the sum of the two tail masses at a point in its domain by
\[
                        C_0 h(a)^{-1}t^\alpha
\]
for a computable \(\alpha>0\), taking the least exponent over the list.
Here \(h\) is the minimum of the inverse quadratic weight in all real parameters and the absolute values of finitely many **nonzero at that point** polynomial tests.
One may take the union of all test lists.
The quadratic weight is bounded below by a positive constant depending on the fixed data.
The free group of rank zero can equally be treated using an unused free letter, since taking the product with the identity preserves the singular measures.

Fix one test \(f\), a real polynomial in \(a\) after fixing the other scalar parameters.
For \(x_i=P_i(a_i)\) consider the monic polynomial in \(v\)
\[
       B_x(v)=\prod_{\substack{\alpha_i:\ P_i(\alpha_i)=x_i\\1\le i\le s}}
                          \big(v-f(\alpha_1,\ldots,\alpha_s)\big),       \tag{6}
\]
over all tuples of complex roots counted with multiplicity.
Its coefficients are polynomials in \(x\) by symmetry in each root list after making each equation monic.
For an explicit computation one can take the characteristic polynomial of multiplication by \(f\) modulo the separate monic equations in the monomial box of exponents below their degrees.
This formula holds for simple roots by evaluation and for repeated roots by continuity.
All roots of the separate equations are uniformly bounded for \(|x_i|\le2\) by the ordinary monic root bound, so all factors have bounded constant terms.
If \(0<|f(a)|<\epsilon\), the lowest nonzero coefficient of \(B_x\) in ascending powers of \(v\) has modulus at most \(C_1\epsilon\).
It is the signed product of all nonzero test values on the root list, and one of them is \(f(a)\).
The use of the lowest nonzero coefficient allows any number of zero test values on other choices of roots.

By [C2426 (1)–(2)](Yin_C_A2426_v1.md#statement) the pushforward of \(\nu\) by the \(P_i\) is a weighted sum of torus images of total mass \(k\).
On each such torus \(x_i=z_i+z_i^{-1}\), with each \(z_i\) a monomial times a root of unity from a fixed computable finite list.
Consequently every coefficient polynomial in (6) after substitution is a Laurent sum with a computable bound \(N\ge1\) on the number of terms from the fixed degrees and formats.
Monomial exponents can vary arbitrarily.
All nonzero merged coefficients have a uniform positive lower bound for fixed data since they are among finitely many subset sums with phases from this list.
It is computable for algebraic data.
By the [short character sum estimate of C1746 (3)](Yin_C_A1746_v1.md#a-bound-for-the-tests-under-all-central-markings), the probability on each torus of a nonzero value of any such sum having modulus at most \(C_1\epsilon\) is bounded by \(C_2\epsilon^{1/N}\) for \(0<\epsilon\le1\).
An identically zero sum contributes nothing to this event.
Summing over the coefficients of (6), the test list and the weighted tori gives
\[
                         \nu\{h(a)<\epsilon\}\le C_3\epsilon^{1/N}
\]
after increasing the constant for the quadratic weight.
This step uses only the law of \(x\), without any assumption about the conditional weights of its roots.

On this exceptional set use twice the outer input size for the fiber tail sum.
On its complement use \(C_0\epsilon^{-1}t^\alpha\).
Integration and \(\epsilon=t^{N\alpha/(N+1)}\) give (3) with exponent \(\alpha/(N+1)\) and the asserted computability.
Integrating the bound in \(dt/t\) over \((0,1)\) gives the absolute logarithm assertion.

## Current assessment

[Selected decision](#decision-reviewed-root-choices)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:11 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entries in the division closure, compatible systems, integer ranks and uniform tails with the larger domain for the estimate. |
| argument | [Argument](#argument) | Interpolation, pole cancellation, free group partitions, inverses in corners and the polynomial of all root choices. |
| dependency | [C2434](Yin_C_A2434_v1.md#decision-reviewed-cosine-coordinates) | Simultaneous reduction to central values in blocks. |
| dependency | [C457](Yin_C_A0457_v1.md#decision-reviewed-abelian-denominators) | Projection trace for finite action when a denominator survives augmentation. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Division closure and rank over the free field. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Zero tests for free expressions, fiberwise calculation and the short character sum estimate (3). |
| dependency | [C2423](Yin_C_A2423_v1.md#decision-reviewed-fourier-restriction) | Singular count inequalities (5) for arbitrary affiliated matrices, independent of the determinant sign. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inverses over the scalar division closure by Gram elimination. |
| dependency | [C2031](Yin_C_A2031_v1.md#decision-reviewed-adjoint-lines) | Interpretation of compatible systems in the unrestricted commutator test. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Polynomial weights and tail bounds on the domain of a fixed free expression. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Joint torus law and uniform conductor for the integral values. |

### Decision reviewed-root-choices

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:15 |
| status | proved |
| reason | Interpolation restricts the poles to individual characters, so bounded projection coefficients admit the specialization. Zero tests handle the generalized inverses, and the product over all roots controls the tails even for arbitrary conditional root weights. I accept both conclusions after R2411. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entries in the division closure, compatible systems, integer ranks and uniform tails with the larger domain for the estimate. |
| argument | [Argument](#argument) | Interpolation, pole cancellation, free group partitions, inverses in corners and the polynomial of all root choices. |
| dependency | [C2434](Yin_C_A2434_v1.md#decision-reviewed-cosine-coordinates) | Simultaneous reduction to central values in blocks. |
| dependency | [C457](Yin_C_A0457_v1.md#decision-reviewed-abelian-denominators) | Projection trace for finite action when a denominator survives augmentation. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Division closure and rank over the free field. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Zero tests for free expressions, fiberwise calculation and the short character sum estimate (3). |
| dependency | [C2423](Yin_C_A2423_v1.md#decision-reviewed-fourier-restriction) | Singular count inequalities (5) for arbitrary affiliated matrices, independent of the determinant sign. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inverses over the scalar division closure by Gram elimination. |
| dependency | [C2031](Yin_C_A2031_v1.md#decision-reviewed-adjoint-lines) | Interpretation of compatible systems in the unrestricted commutator test. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Polynomial weights and tail bounds on the domain of a fixed free expression. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Joint torus law and uniform conductor for the integral values. |
| review | [R2411](../audits/reviews/Yin_R_A2411_v1.md#finding) | Independent inspection of both assertions and the larger domain of the tail estimate, with all nine input interfaces. |
