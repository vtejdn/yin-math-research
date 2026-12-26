---
author: Yin
---

# Arbitrary polynomial coefficients around one skew off-diagonal input

<a id="statement"></a>
## Scalar and square matrix expressions

Use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and any coupling across sizes.
Split the letters into \(x,y_1,\ldots,y_g\).
Suppose the strict uppers of \(x\) are purely imaginary, after a prescribed deterministic diagonal unitary conjugation common to all the arrays at each size if necessary.
There is no sign condition on any \(y\) or any diagonal.
Then for **every fixed** scalar polynomial
\[
                          P=A(y)+B(y)x C(y),\qquad B,C\ne0,            \tag{1}
\]
the empirical eigenvalue probabilities of \(P(W)\) converge almost surely to the Brown probability of \(P(s)\) for free standard semicirculars.
All three polynomial coefficients are arbitrary, with complex coefficients.
The same is true of the mean probabilities.
In particular this includes \(x Q(y)\) for every nonzero scalar polynomial \(Q\), without a reversal identity on \(Q\).
There is no assertion about \(A(W)\) by itself.

More generally take the [affine representations](Yin_C_F0527_v1.md#statement) for \(A,B,C\), now square of order \(m\), with injective free denominators.
Use affiliated inverses and let
\[
        P=A(y)+B(y)\operatorname{diag}(x_1,\ldots,x_m) C(y) .           \tag{2}
\]
Assume that at every sufficiently large size there is a complex matrix substitution on which all three denominators and both \(B,C\) are invertible.
As in that result injectivity of \(B(s),C(s)\) suffices.
Require the skew off-diagonal hypothesis only on \(x_1\) and a positive lower limit of the [minimum phase energy](Yin_C_F0526_v1.md#statement) on each other \(x_j\).
This gives weak convergence almost surely on the exact sizes and projective weak convergence on the nonzero numerator sizes with the [specified realization (6)](Yin_C_F0527_v1.md#realization).
For square polynomial coefficients with the stated substitution condition and word chains this is through all sizes with the same conclusion for the means.

The [regularization and potential conclusions](Yin_C_F0526_v1.md#statement) also hold for these expressions.
In particular arbitrary positive deterministic normalized GUE perturbations and the first nonzero homogeneous Taylor prescription there use the same free limit.
Centered potentials converge almost surely in all finite local \(L^v,\ v\ge1\), and in all finite positive moments of the norm errors with the given event convention.
Ordinary convergence requires exactly the corresponding scalar positive logarithmic moment convergence as there.
The [polynomial moment estimates](Yin_C_F0393_v1.md#statement) apply with their additional hypotheses.

One can replace the skew off-diagonal hypothesis in either result by the following representation of the strict upper data, in the specified gauge and in normalized units.
\[
                W_{x_1}^\circ=c_n X+Y,\qquad
                                 0<c\le c_n\le1.                       \tag{3}
\]
Here \(x_1=x\) in (1), the circle removes the diagonal, \(c_n\) is deterministic, \(X\) is a zero-diagonal Hermitian array with skew transpose, centered independent strict uppers of second absolute moment \(1/n\) and (L-off), and \(Y\) is independent of \(X\).
The original assumption on the actual inputs is retained.
Use independent pairs for separate edges and joint independence of this representation from all diagonals and other letters within the size.
It suffices to have these representations of the single-size laws.

These are results for [the planar](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) and [operator questions](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The unrestricted case includes upper laws with no such independent component.

<a id="criterion"></a>
## A test on the top generic coefficient

More generally use an [affine realization with injective free denominator](Yin_C_F0510_v1.md#statement) and numerator \(L_z\).
Let \(x_1,\ldots,x_r\) be distinct marked letters, with the input conditions just given for (2) or (3), and suppose each marked coefficient in \(L_z\) has rank at most one.
Use generic \(n\)-square matrices for all inputs, with independent commuting variables for their entries.
Multiply all marked inputs by \(t\).
Suppose for every sufficiently large \(n\) the coefficient of **degree \(rn\)** in \(t\) of the generic numerator determinant is a nonzero polynomial in the input variables times a nonzero function of \(z\) alone.
Then the same exact, nonzero projective, regularization and centered conclusions hold.
The total marked rank bounds the degree by \(rn\).
The proof uses the top degree to control the block containing the skew letter.

<a id="argument"></a>
## From generic determinants to constant diagonal factors

Work over a fixed finite extension of \(\mathbb C(z)\), enlarging it a finite number of times where indicated.
Say that a tuple has the determinant property if at each sufficiently large generic matrix size its affine determinant is nonzero and is a polynomial over \(\mathbb C\) in the matrix entries times a scalar over the field.
A nonzero factor of such a polynomial over the field has the same property of proportionality.
Indeed normalize the coefficient vector projectively on a regular connected disk of a sheet.
The specialized nonzero factor divides a fixed complex polynomial.
It therefore has only finitely many possible projective coefficient vectors by unique factorization, so that vector is constant by continuity.
The conclusion holds over the field by the [factor argument](Yin_C_F0527_v1.md#proof) and the [zero test](Yin_C_F0423_v1.md#curve).

We first prove that an affine tuple with the determinant property has, after separate row and column changes over a fixed finite extension, an upper block triangular form with **constant diagonal tuples**.
The off-diagonal tuples may still depend on the level.
The empty tuple of order zero poses no condition.
By a generic invertible substitution and [strict triangularization](Yin_C_F0424_v1.md#flag), decompose into strictly expanding diagonal blocks.
Each retains the property by the factor argument.
It suffices to prove equivalence to a constant tuple for a strict block \(D,B_1,\ldots,B_g\) of size \(q\), writing \(B_0=D\).

Choose one sufficiently large \(b\) and complex \(b\)-square matrices \(Y_j\) with \(Y_0=I_b\) for which
\[
                         P=\sum_{j=0}^g B_j\otimes Y_j
\]
is invertible over the field.
Define
\[
                    T_{j,a,c}=P^{-1}(B_j\otimes E_{ac}),
                       \qquad 0\le j\le g,\quad 1\le a,c\le b .
\]
This tuple is irreducible at regular evaluations by the [matrix-unit test](Yin_C_F0424_v1.md#flag).
Including the drift directions is essential here.
The determinant property extends to homogeneous evaluations with a variable \(Y_0'\) in the drift position.
On invertible \(Y_0'\) factor out \(I_q\otimes Y_0'\) on the left and replace the other inputs by \((Y_0')^{-1}Y_j'\).
The multiplier from the field is unchanged, and the proportionality identity on the dense open set extends polynomially.

At every sufficiently large size \(bk\), substitute
\[
                   Y_j\otimes I_k+\sum_{a,c} E_{ac}\otimes Z_{j,a,c}
\]
for each homogeneous input, using generic \(k\)-square matrices \(Z_{j,a,c}\).
Divide the determinant by its value at zero in the new variables, \((\det P)^k\).
By the determinant property this gives a polynomial independent of the level, namely
\[
                   \det\left(I+\sum_{j,a,c}T_{j,a,c}\otimes Z_{j,a,c}\right).
\]
Thus all traces of words in \(T\) are constant.
For a word of length \(l\) choose \(k\ge l\) sufficiently large and place independent scalar variables on the successive directed edges of a cycle of length \(l\) in the corresponding \(Z\)'s, other entries zero.
In the formal log determinant the coefficient of the product of those variables is \((-1)^{l+1}\) times the word trace.
Indeed the degree-\(l\) term is the signed trace of the \(l\)-th power divided by \(l\), by differentiating the determinant with a common scalar parameter.
The \(l\) starting positions give exactly the same cyclic trace, including for repeated letters.

Fix a regular evaluation denoted by a superscript \(0\).
The [finite tuple trace argument](Yin_C_F0394_v2.md#rank) shows that the irreducible tuple \(T\) at each regular evaluation is similar to \(T^0\).
Equivalently, two distinct simple classes would admit a linear combination of words separating their traces by the simultaneous full matrix image.
There is an invertible field intertwiner \(V\) with \(T_{j,a,c}V=V T^0_{j,a,c}\).
Indeed the linear system has the generic rank at a regular evaluation after removal of finitely many points.
An invertible numerical solution there is a specialization of a linear combination of the field kernel basis, obtained by elimination at that rank.
Use \(U=PV(P^0)^{-1}\).
We obtain
\[
                  (B_j\otimes E_{ac})V=U(B_j^0\otimes E_{ac})
\]
for every index.
In site blocks the off-diagonal blocks of \(V\) vanish by the trivial joint kernel of the \(B_j\), and those of \(U\) vanish by the full image span of the \(B_j^0\).
The diagonal equalities are \(B_j V_{cc}=U_{aa} B_j^0\) for all \(a,c\).
The same two properties force common diagonal blocks \(V_0,U_0\), both invertible.
Hence \(U_0^{-1}B_j V_0=B_j^0\) for every \(j\), as claimed.

<a id="triangular"></a>
## Allowing upper triangular auxiliary matrices

In the [strict scalar-channel theorem](Yin_C_F0550_v1.md#statement) replace the level-independent auxiliary hypothesis by the determinant property for that auxiliary tuple.
We show that its conclusion is unchanged.
The case of empty auxiliary coordinates is included.
By the preceding argument make the lower right block upper triangular with fixed numerical coefficient tuples on its diagonal, using the identity on the first input and output coordinates.
The rank-one coefficient stays \(e_1e_1^{\mathsf T}\).
The full tuple is still strict and the level functions in all matrices have fixed bounded expression degree after adjoining the finitely many channel entries to the list of generators.
Use the notation of (1) there with
\[
                        H=H_0+N ,
\]
where \(H_0\) is block diagonal, independent of the level, and \(N\) is strictly upper block triangular with \(l\) block rows.
Here \(H_0\) refers only to the auxiliary diagonal in this section.

Each diagonal tuple is nonshrunk by the strict decomposition, so its free evaluation has no kernel by [free affine finiteness](Yin_C_F0385_v17.md#statement).
Thus each diagonal matrix evaluation has nullity \(o(n)\) almost surely and its Moore–Penrose inverse has tight singular laws by the [array singular limits](Yin_C_F0397_v1.md#weak).
Take \(J_0=H_0^\dagger\) and use
\[
                 J=(I+J_0N)^{-1}J_0=J_0(I+NJ_0)^{-1}
\]
in place of \(H^\dagger\).
These inverses are sums through degree at most \(l-1\).
The entries in \(J\) have bounded expression degree and its coefficient matrices have tight singular laws, since finite sums and products preserve that property by truncating the factors.
We have exact identities
\[
     I-JH=(I+J_0N)^{-1}(I-J_0H_0),\qquad
     I-HJ=(I-H_0J_0)(I+NJ_0)^{-1}.                                    \tag{4}
\]
Thus all columns of \(I-JH\) and \(I-J^{\mathsf T}H^{\mathsf T}\) lie in level-independent spaces of dimension \(o(n)\).
For the first take the images of \(\ker H_0\) under every coefficient matrix in the first factor on the right, and for the transpose use the corresponding transposed factors with \(\ker H_0^{\mathsf T}\).
These choices are independent of the marked noise.

We give the precise substitutions in the scalar-channel theorem.

* The [two eliminated equations](Yin_C_F0550_v1.md#argument) use \(h=J(r_2-C f)+(I-JH)h\) and the analogous transpose equality.
  These identities hold with our \(J\).
  In (6) there use the spaces from (4) in place of the two kernels in defining \(\mathcal N\).
  This includes the contributions of all omitted auxiliary columns, since \(B-BJH=B(I-JH)\), and likewise in the transpose.
  The dimension term \(\dim\ker H\) in the upper bound there is replaced by a fixed multiple of \(2\dim\ker H_0\).
  The coefficient matrices of \(BJ,C^{\mathsf T}J^{\mathsf T}\) are still finite lists.
* In the [coefficient tests](Yin_C_F0550_v1.md#threshold) the scalar term \(D=G-BJC\) again has a fixed finite basis with tight coefficient matrices independent of the marked noise.
  All subsequent observation and pivot calculations through (20) there require only the two equations with the same first-channel force, the output spaces, the ordinary estimates of the original strict block and the bounded field degrees.
  In particular the elimination does not operate on a small unknown residual at the auxiliary coordinates.
  Those coordinates have exact equations modulo the listed spaces.
* In the [lifting estimate](Yin_C_F0550_v1.md#lifting) remove the spaces of (4) alongside the images of the removed first coordinates and the large left singular directions for all coefficient matrices of \(J,J^{\mathsf T},JC,J^{\mathsf T}B^{\mathsf T}\).
  This costs \(o(n)\) dimensions.
  Both versions of (21) there follow from the same exact identities since the residual terms of (4) project to zero.
* In the [parity calculation](Yin_C_F0550_v1.md#minors), replace \(H_0\) on the diagonal by \(H_0+\lambda_n I\), keeping \(N\) unchanged.
  The resulting auxiliary inverse is the same finite sum with \(J_0\) replaced by \((H_0+\lambda_n I)^{-1}\), which has tight singular laws for the chosen \(\lambda_n\to0\) by the diagonal weak limits and singular value perturbation.
  The approximating first-channel Schur matrix has bounded entry degrees and tight coefficient matrices as required there.
  At each fixed size both approximations to the full inverse restriction and to its second exterior power are still available by continuity at the original invertible evaluations.

These substitutions give the same conclusion (2) of the scalar-channel theorem.

<a id="component"></a>
## An independent skew component

We also justify using the component assumption (3) above in the strict scalar-channel theorem, including for the preceding triangular auxiliary extension.
Use the given deterministic gauge first.
The full input law, with coefficient one in the marked position, satisfies all original hypotheses.
For auxiliary variables needed only in a single-size representation, one may extend the given coupling by the conditional distributions at each size, since the finite-dimensional variables are Borel on Euclidean spaces.
All single-size estimates remain simultaneous in the given coupling by the same summability and almost-sure inputs.
Work with \(c_n X+(G+Y)\) in the upper left entry, where \(G\) uses the marked diagonal and other letters as before.
Here \(Y\) has tight singular laws almost surely by the corresponding statement for \(W_{x_1}^\circ\) and \(X\) and their difference in (3).

Use \(D=(G+Y-BJC)/c_n\) in the scalar equations.
All independent coefficient tests hold with the same finite bases enlarged by the constant function if necessary.
In particular \(c_n^{-1}\) is uniformly bounded.
Divide the first-channel force by \(c_n\) in both orientations in (7) of the scalar-channel theorem.
The same factor on the two forces cancels in the [symmetric-column subtraction](Yin_C_F0550_v1.md#second), and any first-channel source at a single site is still absorbed there.
No term from \(Y\) is conditioned on by using a value of \(X\).
The original omitted sites depend, given all independent data, only on the entries of \(X\) meeting the original interval.
Thus the [second erasure](Yin_C_F0549_v1.md#statement) and the [joint observations](Yin_C_F0547_v1.md#statement) still use the same product laws as required.

In the two pivot experiments use the [candidate graph](Yin_C_F0441_v1.md#statement) of \(X\).
Each actual changing row and column has increment \(c_n\) times the former increment, still exactly opposite.
All bounds on the packet size and mark counts are identical.
The reciprocal entry bound \(3n\) becomes \(3n/c\) and the force lower bounds lose only the factor \(c\).
These constants are absorbed in the logarithmic slack, and the ratios used in the menus of packet differences are unchanged.
The original array estimates, including initial projections, force and recovery, use the actual inputs as before.
Their success is a test of the data in a failure event and is never imposed on the law of the unexposed marks.
The last two deterministic norm and parity arguments use the actual upper left entry, of bounded expression degree with tight coefficient matrices.
This proves the extension under (3).

<a id="factor"></a>
## Locating the entire auxiliary determinant

Take the [algebraic strict flag](Yin_C_F0418_v6.md#generic) of the numerator.
For any one marked letter its coefficient has rank at most one.
The sum of its diagonal block ranks is at most that rank, by taking a maximal minor in each diagonal block and combining the respective row and column lists.
In particular that letter can be active in at most one diagonal block.
For each block and generic site size \(n\), the determinant degree in \(t\) is at most \(n\) times the number of its active marked letters by rank, since any term using more columns of the marked perturbation vanishes.
The product of all diagonal determinants with the nonzero field factors equals the original determinant.
The degree requirement \(rn\) thus forces each marked letter to occur in exactly one diagonal block and every block to attain its degree bound.
The leading coefficients of these blocks multiply to the full leading coefficient up to the field factors.
Consequently each is proportional to a complex polynomial by the factor argument.

An unmarked block therefore has the determinant property.
Since it is strict, it is equivalent to a constant tuple by the first part of the proof.
A block with some positively bounded phase energy in the hypothesis has the [strict comparison for that coefficient](Yin_C_F0526_v1.md#strict).
The only remaining possible block contains just \(x_1\) among the marked letters.
Normalize that coefficient to \(e_1 e_1^{\mathsf T}\) by separate invertible channel changes over the field.
With all inputs generic, use the split into first and remaining channels.
The coefficient of \(t^n\) in its determinant is precisely
\[
                                \det X_1'\,\det H ,                   \tag{5}
\]
where \(X_1'\) is the generic matrix of that letter and \(H\) the auxiliary pencil.
Indeed selecting all \(n\) columns from the marked perturbation leaves precisely the lower right determinant after expansion on the first rows.
The same input and output ordering places the first coordinates first.
The field factors of the normalization do not affect proportionality.
Thus (5) gives the determinant property of \(H\), including the nonvanishing hypothesis.
The two extensions above now give the required strict comparison in this block.
This proves the top coefficient criterion on the original sizes by the [block assembly](Yin_C_F0526_v1.md#assembly).

<a id="noise"></a>
## All positive noise sequences and the two expression classes

Let \(t_n>0\) be deterministic and add independent normalized GUE inputs as in the regularization there.
The array assumptions persist by the [noise argument](Yin_C_F0526_v1.md#assembly).
For each originally positive phase energy the new energy stays bounded below positively.
On the sizes where \(t_n>1\), the marked letter \(x_1\) also has energy bounded below positively from the Gaussian contribution, since its minimum phase energy is a convex combination with the GUE value \(2(n-1)/n\) at the Gaussian weight \(t_n^2/(1+t_n^2)\).
On the other sizes (3) persists with lower bound \(c/\sqrt2\), absorbing the extra independent off-diagonal Gaussian into the remainder, after the same deterministic gauge.
The gauge preserves the GUE law.
These two deterministic subsequences suffice since the single-size estimates and almost-sure inputs apply along either subsequence.
Equivalently one can fill other sizes for the skew-component test with independent skew signs in \(x_1\), with zero diagonal there.
All other matrices and all used sizes keep their given joint law.
Thus the exact limit holds for every positive deterministic sequence, with eventual exactness by the nonzero denominator polynomial and the Gaussian densities as in the cited argument.
The [Taylor and potential transfer](Yin_C_F0526_v1.md#assembly) therefore gives the other claims, including the conditional mean of the Taylor probability.

Finally the [realization and leading coefficient calculation](Yin_C_F0527_v1.md#realization) for (2) has \(r=m\).
The leading term of degree \(mn\) is
\[
       \det Q_A\,\det Q_B\,\det Q_C\,
                    \det\big(B\operatorname{diag}(X_1',\ldots,X_m')C\big)
\]
on generic entries.
The expression, after clearing denominators by this determinant identity, is a nonzero polynomial independent of \(z\) by the substitution hypothesis.
The exact and projective conclusions follow from the criterion.
The same realization proof gives the sufficiency of free injectivity.
For (1) use the [word chains](Yin_C_F0394_v1.md#planar) and the [weighted cyclic substitutions](Yin_C_F0527_v1.md#realization) for the two nonzero polynomials at all sufficiently large sizes.
The denominators are then invertible on every input, so the exact limit holds on the full sequence.
For polynomial outputs the [power and ordinary potential conclusions](Yin_C_F0393_v1.md#statement) have precisely their previous extra hypotheses.

## Current assessment

[Selected decision](#decision-coefficient-reviewed)

## Assessment history

### Decision coefficient-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:01 |
| status | open |
| reason | The generic top coefficient controls the auxiliary tuple of the marked block. The triangular extension, component argument and consequences for arbitrary coefficient polynomials await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Polynomial and square expressions](#statement) | Independent skew input or component, other marked letters, weak, centered and regularized conclusions. |
| argument | [Constant diagonal factors](#argument) | Homogeneous generic substitutions, word traces and recovery of both constant bases. |
| support | [Criterion](#criterion) | Degree rn and projective coefficient property. |
| support | [Triangular extension](#triangular) | Finite auxiliary inverse formula, small left and right errors, lifting and singular approximation. |
| support | [Skew summand](#component) | Original-law and conditional noise hypotheses, marks and bounded weights. |
| support | [Block degrees](#factor) | Inheritance by the auxiliary determinant, product and unmarked blocks. |
| support | [Noise and applications](#noise) | Gaussian sizes, Taylor, potential modes and exact evaluations. |
| support | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and truncations. |
| support | [Planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original array contract. |
| support | [Operator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Domains and realization. |
| dependency | [Square factors](Yin_C_F0527_v1.md#statement) | Affine data and generic substitution conditions. |
| dependency | [Energy criterion](Yin_C_F0526_v1.md#statement) | Minimum energy definition and exact modes. |
| dependency | [Power estimates](Yin_C_F0393_v1.md#statement) | Additional polynomial moments and ordinary potentials. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Realization and exact and projective sizes. |
| dependency | [Factor argument](Yin_C_F0527_v1.md#proof) | Finitely many projective divisors and constancy. |
| dependency | [Field realization](Yin_C_F0423_v1.md#curve) | Regular zeros and identities. |
| dependency | [Strict decomposition](Yin_C_F0424_v1.md#flag) | Two bases, amplified matrix-unit test and specializations. |
| dependency | [Trace argument](Yin_C_F0394_v2.md#rank) | Simultaneous full matrix images of distinct simple tuples. |
| dependency | [Scalar-channel theorem](Yin_C_F0550_v1.md#statement) | Strict comparison to extend, constants and normalization. |
| dependency | [Two equations](Yin_C_F0550_v1.md#argument) | Substitution in the elimination and its output spaces. |
| dependency | [Independent coefficients](Yin_C_F0550_v1.md#threshold) | Tightness and the two erasures. |
| dependency | [First pivot](Yin_C_F0550_v1.md#first) | Pointwise scales, marked rows and the additive independent component. |
| dependency | [Second pivot](Yin_C_F0550_v1.md#second) | Subtraction with the same force and observation hypotheses. |
| dependency | [Lifting](Yin_C_F0550_v1.md#lifting) | Full projected norm comparison including the two residual spaces. |
| dependency | [Small minors](Yin_C_F0550_v1.md#minors) | Auxiliary regularization, finite expression degrees and signed ratio. |
| dependency | [Free finiteness](Yin_C_F0385_v17.md#statement) | Constant auxiliary diagonal tuples. |
| dependency | [Weak input laws](Yin_C_F0397_v1.md#weak) | Singular mass and tightness for inverses and coefficient matrices. |
| dependency | [Scalar visibility](Yin_C_F0549_v1.md#statement) | Independent data and enlargements in the component argument. |
| dependency | [Joint observations](Yin_C_F0547_v1.md#statement) | Conditional noise in both first-channel systems. |
| dependency | [Candidate representation](Yin_C_F0441_v1.md#statement) | Increment rescaling and eligibility. |
| dependency | [Algebraic flag](Yin_C_F0418_v6.md#generic) | Strict blocks of the numerator and injective free denominator. |
| dependency | [Positive energy](Yin_C_F0526_v1.md#strict) | Each block using another marked letter. |
| dependency | [Assembly](Yin_C_F0526_v1.md#assembly) | Adding blocks, GUE and the Taylor and potential consequences. |
| dependency | [Realization](Yin_C_F0527_v1.md#realization) | Numerator, leading coefficient, free sufficiency and weighted cyclic test. |
| dependency | [Word chains](Yin_C_F0394_v1.md#planar) | Exact polynomial denominators. |

### Decision coefficient-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:09 |
| status | proved |
| reason | The independent review verifies the constant diagonal factor argument, the auxiliary inverse formula, the independent component case, the leading coefficient criterion and all stated applications. It also checks the single-size representation and noise transfer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Polynomial and square expressions](#statement) | Independent skew input or component, other marked letters, weak, centered and regularized conclusions. |
| argument | [Constant diagonal factors](#argument) | Homogeneous generic substitutions, word traces and recovery of both constant bases. |
| support | [Criterion](#criterion) | Degree rn and projective coefficient property. |
| support | [Triangular extension](#triangular) | Finite auxiliary inverse formula, small left and right errors, lifting and singular approximation. |
| support | [Skew summand](#component) | Original-law and conditional noise hypotheses, marks and bounded weights. |
| support | [Block degrees](#factor) | Inheritance by the auxiliary determinant, product and unmarked blocks. |
| support | [Noise and applications](#noise) | Gaussian sizes, Taylor, potential modes and exact evaluations. |
| support | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and truncations. |
| support | [Planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original array contract. |
| support | [Operator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Domains and realization. |
| dependency | [Square factors](Yin_C_F0527_v1.md#statement) | Affine data and generic substitution conditions. |
| dependency | [Energy criterion](Yin_C_F0526_v1.md#statement) | Minimum energy definition and exact modes. |
| dependency | [Power estimates](Yin_C_F0393_v1.md#statement) | Additional polynomial moments and ordinary potentials. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Realization and exact and projective sizes. |
| dependency | [Factor argument](Yin_C_F0527_v1.md#proof) | Finitely many projective divisors and constancy. |
| dependency | [Field realization](Yin_C_F0423_v1.md#curve) | Regular zeros and identities. |
| dependency | [Strict decomposition](Yin_C_F0424_v1.md#flag) | Two bases, amplified matrix-unit test and specializations. |
| dependency | [Trace argument](Yin_C_F0394_v2.md#rank) | Simultaneous full matrix images of distinct simple tuples. |
| dependency | [Scalar-channel theorem](Yin_C_F0550_v1.md#statement) | Strict comparison to extend, constants and normalization. |
| dependency | [Two equations](Yin_C_F0550_v1.md#argument) | Substitution in the elimination and its output spaces. |
| dependency | [Independent coefficients](Yin_C_F0550_v1.md#threshold) | Tightness and the two erasures. |
| dependency | [First pivot](Yin_C_F0550_v1.md#first) | Pointwise scales, marked rows and the additive independent component. |
| dependency | [Second pivot](Yin_C_F0550_v1.md#second) | Subtraction with the same force and observation hypotheses. |
| dependency | [Lifting](Yin_C_F0550_v1.md#lifting) | Full projected norm comparison including the two residual spaces. |
| dependency | [Small minors](Yin_C_F0550_v1.md#minors) | Auxiliary regularization, finite expression degrees and signed ratio. |
| dependency | [Free finiteness](Yin_C_F0385_v17.md#statement) | Constant auxiliary diagonal tuples. |
| dependency | [Weak input laws](Yin_C_F0397_v1.md#weak) | Singular mass and tightness for inverses and coefficient matrices. |
| dependency | [Scalar visibility](Yin_C_F0549_v1.md#statement) | Independent data and enlargements in the component argument. |
| dependency | [Joint observations](Yin_C_F0547_v1.md#statement) | Conditional noise in both first-channel systems. |
| dependency | [Candidate representation](Yin_C_F0441_v1.md#statement) | Increment rescaling and eligibility. |
| dependency | [Algebraic flag](Yin_C_F0418_v6.md#generic) | Strict blocks of the numerator and injective free denominator. |
| dependency | [Positive energy](Yin_C_F0526_v1.md#strict) | Each block using another marked letter. |
| dependency | [Assembly](Yin_C_F0526_v1.md#assembly) | Adding blocks, GUE and the Taylor and potential consequences. |
| dependency | [Realization](Yin_C_F0527_v1.md#realization) | Numerator, leading coefficient, free sufficiency and weighted cyclic test. |
| dependency | [Word chains](Yin_C_F0394_v1.md#planar) | Exact polynomial denominators. |
| review | [Independent review](../audits/reviews/Yin_R_F0554_v1.md#finding) | Independent review of the top coefficient criterion and arbitrary polynomial factors surrounding one skew input. |
