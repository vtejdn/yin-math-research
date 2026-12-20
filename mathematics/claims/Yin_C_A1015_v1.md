---
author: Yin
---

# All matrix ranks after adjoining a central variable are determined on the center

[Jaikin-Zapirain and López-Álvarez, Proposition 5.9](../audits/literature/JL20/readme.md#yin), give restriction to the center for polynomials over a simple Artinian ring.
We prove the corresponding assertion with fixed base rank over arbitrary rank-closed star-regular subrings of a finite tracial affiliated algebra.
In particular, there need be no discreteness, finiteness of the center or complex scalar field in the coefficient ring.
The restriction also reflects pointwise order.

## Statement

### Restriction and order

Take \(E\subseteq L^0(M)\) and \(Z=Z(E)\) as in [C1013](Yin_C_A1013_v1.md#rings-and-the-cost-of-a-variation).
Thus \(E\) is a unital star-regular subring closed in the rank metric and \(M\) has a faithful normal tracial state \(\tau\).
Use the tracial rank \(r\) on both \(E\) and \(Z\), with summed traces on matrices.
Use \(S=E[t]\) with an ordinary central variable or \(S=E[t^{\pm1}]\) with an invertible central variable, and take \(S_Z\) to be the same construction over \(Z\).

Restriction is an affine homeomorphism
\[
  \{\text{normalized Sylvester matrix ranks on }S
                                      \text{ extending }r|_E\}
    \ \xrightarrow{\ \simeq\ }\
  \{\text{normalized Sylvester matrix ranks on }S_Z
                                      \text{ extending }r|_Z\}       \tag{1}
\]
for pointwise convergence.
No compatibility with an involution is imposed on the extensions.
For any two ranks \(\sigma,\sigma'\) on the left,
\[
   \sigma\le \sigma'\ \text{on all matrices}
     \quad\Longleftrightarrow\quad
   \sigma(f(t)^j)\le\sigma'(f(t)^j)
                             \quad\text{for every }c,f,j,           \tag{2}
\]
where \(c\) is a nonzero central projection of \(E\), \(f\) a pure irreducible monic polynomial over \(cZ\) and \(j\ge1\).
Here \(f(t)\) is supported on \(c\), including its leading term.
[Pure irreducibility](Yin_C_A1014_v1.md#central-tests) means irreducibility on every nonzero central subprojection of \(c\).
The order in (2) is the numerical order on each matrix, distinct from cone order.

Every finite list of matrices on the right of (1) can be matched exactly by a rank on the left given by finitely many central cuts and finite convex mixtures on each cut of substitutions by matrices with entries in \(cZ\) on the cut \(c\).
For the Laurent case these matrices can be taken invertible.

### Calculating the extension

Use the [dimensions of finite projected equations of C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
For \(c,f,j\) as in (2) put
\[
       K_{f,j}(N)=\{\xi\in cN:f(t)^j\xi=0\},\qquad
       \mu_{f,j}(e)=\tau(e)-\sigma(e f(t)^j)\quad(e\le c,\ e\in Z
                                              \text{ a projection})
\]
on left \(S\)-modules \(N\).
For a projective multiplicity \(H=p E^h\) supported on \(c\), write
\[
                 \mu_{f,j}(H)=d_\sigma(p K_{f,j}^h).               \tag{3}
\]
This is determined by the scalar cut values \(\mu_{f,j}(e)\) and comparison of projections over \(E\), as shown below.

For a polynomial matrix, introduce auxiliary coordinates for successive powers of \(t\) to obtain the pencil \(B+tA\) of the same nullity.
Use the projections \(P,Q,L\) and endomorphism \(T\) from [C993](Yin_C_A0993_v1.md#a-corner-over-the-original-coefficients) on this pencil.
Use the [completed chain decomposition of C1014](Yin_C_A1014_v1.md#the-summands) of \(T\) on \(L\), with chain data \(c_\alpha,f_\alpha,j_\alpha,H_\alpha\).
Then
\[
 \boxed{\quad
     \nu_\sigma(B+tA)=
        \dim P-\dim Q+
         \sum_\alpha\frac{\mu_{f_\alpha,j_\alpha}(H_\alpha)}
                           {\deg f_\alpha}.
       \quad}                                                     \tag{4}
\]
Nullity means input width minus rank.
For a Laurent matrix clear negative powers first.
The purely transcendental part contributes zero even for an abstract extension.
If every scalar test has the largest possible rank \(\tau(c)\), the resulting rank on all matrices is greatest.
Such an extension exists.

## Argument

### Passing from a cut to a projective multiplicity

The scalar kernel in the definition of \(K_{f,j}\) is stable under every coefficient in \(E\).
Consequently (3) is invariant under isomorphism of the projective modules, additive on direct sums and monotone under subequivalence.
All the inverse and projection identities restricting the comparison maps to the kernels hold on **every** left module.
For a central projection \(e\le c\), the map \(f(t)^j\) on \(eN\) has image \(e f(t)^j N\), giving exactly the indicated scalar formula by [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules).

Here is the comparison needed even when \(E\) has few scalar coefficients.
Two projections over \(E\) of possibly different sizes are comparable after a partition into central cuts, with one subequivalent to the other on each cut.
Indeed pad to a common size and match a maximal family of pairs of orthogonal subprojections with inverse maps between the matched parts.
The inverse maps sum in rank by the bound on total dimension.
For the unmatched parts \(p',q'\) we have \(q' X p'=0\) for every matrix \(X\) over \(E\), since a nonzero product and its relative inverse give another matching on their supports.
The join of the ranges of all \(X p'\) is given by a central projection repeated on the diagonal, by [the invariance argument of C1013](Yin_C_A1013_v1.md#why-stationarity-suffices-for-4).
It is orthogonal to \(q'\) and contains \(p'\).
This gives the comparison as in [C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure), without requiring the center to fill any ambient algebra.

For every positive integer \(m\), compare \(m\) copies of \(H\) with \(i\) copies of \(cE\) for \(0\le i\le mh\), taking a common refinement of the central partitions under \(c\).
On each piece \(e\) we have
\[
                   i_e(eE)\ \precsim\ m(eH)\
                                  \precsim\ (i_e+1)(eE)
\]
for some integer \(i_e\), using repeated direct sums.
Indeed take the largest \(i\) for which the first comparison holds, with the upper bound at \(mh\) supplied by the ambient size.
Thus
\[
       \frac1m\sum_e i_e\mu_{f,j}(e)
          \le\mu_{f,j}(H)
          \le\frac1m\sum_e (i_e+1)\mu_{f,j}(e).                    \tag{5}
\]
The gap is at most \(\tau(c)/m\).
This also proves monotonicity of the multiplicity value in all the scalar kernel dimensions.

### A pencil on arbitrary left modules

Clearing negative powers uses multiplication by a unit.
For an input \(x\) to a polynomial matrix put \(x_0=x\) and add the equations \(x_{i+1}=t x_i\) up to its degree.
Use the corresponding coefficient row on these columns.
Projection onto \(x\) is a bijection of kernels on every module, proving the linearization assertion by C982.

For a pencil \(F=B+tA\) use the sequences in [C993](Yin_C_A0993_v1.md#the-increasing-sequence), computed entirely over \(E\),
\[
         Q_0=0,\quad P_{k+1}=A^{-1}(Q_k),\quad
          Q_{k+1}=\operatorname{im}(BP_{k+1}),\quad
          P=\bigvee_k P_k,\qquad Q=\bigvee_k Q_k .
\]
Here \(A^{-1}(Q_k)\) is the input subspace mapped into the indicated subspace.
The stabilization identities \(P=A^{-1}(Q)\), \(Q=\operatorname{im} BP\) follow by rank continuity there.
The relative inverses and limits are over \(E\) by [C1013](Yin_C_A1013_v1.md#subspaces-and-the-center).
All the finite image and preimage equations over \(E\) give the same projection formulas on left modules after applying their matrices.
Indeed the relative inverse supplies a preimage on the range projection, and a kernel is specified by the complementary initial projection.
No adjoint operation on the module is required.

Abbreviate the ranges on columns of an arbitrary left module \(N\) by the projections themselves in the next calculation.
Then \(F P_k=Q_k\) as subgroups on that module.
For \(k=1\) the \(A\) term vanishes.
Inductively \(F P_k\) contains \(F P_{k-1}=Q_{k-1}\), which contains \(t A P_k\) by commutation, so it contains \(B P_k=Q_k\).
The opposite inclusion follows by addition.
Consequently
\[
                        Q_k\subseteq F P\subseteq Q .
\]
These are finite formulas for each \(k\).
Their dimensions show \(d_\sigma(FP)=\dim Q\), without asserting equality of the last two subgroups on every module.

Set \(H=I-P,\ K=I-Q\) in the two sizes.
On projecting the whole image of \(F\) by \(K\), the kernel is the intersection of that image with \(Q\).
It contains \(F P\) and lies in \(Q\), hence has dimension \(\dim Q\).
The projected image equals the image of \(K F H\).
Thus the nullity of \(F\) is \(\dim P-\dim Q\) plus the kernel dimension of this last map on \(H\).
This use of image dimensions avoids taking infinite unions on the module.

By [C993](Yin_C_A0993_v1.md#the-endomorphism-on-the-quotient), set
\[
 \begin{split}
        A'&=K A H,\quad B'=K B H,\quad
        T_0=-(A')^\dagger B',\quad C=(K-A'(A')^\dagger)B',\\
        L_k&=H\wedge\bigwedge_{a=0}^k\ker(C T_0^a),\qquad
                    L=\bigwedge_k L_k,\qquad T=L T_0 L .
 \end{split}
\]
The kernel on \(H\) is defined by \(Cx=0,\ T_0x=tx\).
This follows by multiplication with the relative inverse, since \((A')^\dagger A'=H\).
Conversely \(Cx=0\) gives \(A'(A')^\dagger B'x=B'x\), so the second equation recovers the pencil equation.
The kernel lies in every \(L_k\) by commutation.
Intersecting it with \(L\) loses dimension at most \(\dim L_k-\dim L\) for every \(k\), by the image of \(L_k-L\) on this kernel.
This bound tends to zero.
Since \(L\) is invariant under \(T_0\) by construction over \(E\), the intersection is exactly the kernel of \(T-t L\) on \(L\).
All limit arguments here use real inequalities of dimensions, never an infinite system in the formula calculus.

### The value for one chain

Apply [C1014](Yin_C_A1014_v1.md#the-summands) to this endomorphism.
Each finite partial sum, the purely transcendental part and the complement of both give invariant summands with their inclusion and projection maps over \(E\).
These maps commute with the variable.
Thus kernel dimensions add on this finite splitting by C982.
The remaining complement costs at most its tracial dimension, which tends to zero as the finite lists exhaust the chains.
On the purely transcendental part [C1013, (6)](Yin_C_A1013_v1.md#testing-an-abstract-extension) gives kernel dimension zero.

For a chain of length \(j\) and polynomial \(f\) of degree \(d\), take \(d\) copies.
By [C1014, (4)](Yin_C_A1014_v1.md#reduction-after-taking-copies) the action becomes the companion \(C(g)\) with \(g=f^j\) on copies of \(H_\alpha\).
Write \(n=\deg g\), \(g(s)=c s^n+\sum_{i=0}^{n-1}a_i s^i\), \(H_\alpha=p E^h\).
On \(n\) copies of \(pN^h\) the equations \(C(g)x=t x\) have a unique solution over each last coordinate \(x_{n-1}\in pK_{f,j}(N)^h\).
Indeed the rows \(i=n-1,\ldots,1\) determine
\[
                           x_{i-1}=t x_i+a_i x_{n-1}
\]
in descending order.
The remaining row imposes precisely \(g(t)x_{n-1}=0\).
This includes \(n=1\).
Thus the kernel dimension on the \(d\) copies is (3), giving the factor \(1/d\) in (4).

This proves (4), hence (2) by (5), since a rank inequality reverses on taking nullities.
The converse in (2) tests the indicated scalar matrices.
In particular restriction is injective.

### Matching finite data on the center

Take a normalized rank \(\eta\) on \(S_Z\) extending \(r|_Z\) and finitely many matrices there.
As before clear negative exponents.
After a finite partition by central projections, invertible operations over the central polynomial ring on each cut reduce all these matrices to diagonal ones with monic or zero entries.
Here are details to avoid assuming a field.
Split by degrees and supports of leading coefficients so that we can normalize a nonzero pivot to be monic.
Divide entries in its row and column by it and subtract multiples.
Whenever a nonzero remainder occurs, split by its degree and use it as the new monic pivot after a permutation.
The degree strictly drops on such a branch.
Without a remainder the row and column are cleared and one continues on the remaining rectangle.
There are only finitely many steps and cuts by induction on the smaller size and pivot degree.
Use [C1014](Yin_C_A1014_v1.md#factoring-on-central-cuts) for a further finite refinement with a common list of relatively prime pure irreducibles on each cut.
By including the polynomial \(s\) in this factorization we can assume each listed factor is \(s\) or has invertible constant term on its cut, by Bézout.

Fix one cut \(c\).
We use the unnormalized rank of mass \(\tau(c)\) there.
For distinct factors \(f\), kernels of any of the chosen powers add directly on every module by the polynomial residues from Bézout.
For two relatively prime factors \(g,h\), if \(g(t)h(t)x=0\) on the cut, the identity \(a g+b h=c\) writes \(x\) as a sum in their two kernels.
The same identity proves zero intersection.
Induction treats any finite list.
Consequently it suffices to realize the values
\[
              b_{f,k}=\tau(c)-\eta(f(t)^k),\qquad
                            1\le k\le m,\quad b_{f,0}=0
\]
for a common positive bound \(m\) on the exponents in the list.
Their sum at \(k=m\) over the different factors is at most \(\tau(c)\).
The increments \(u_{f,k}=b_{f,k}-b_{f,k-1}\) are nonnegative and decreasing.
Indeed on the kernel of \(f(t)^{k+1}\) the map \(f(t)\) takes values in the kernel of \(f(t)^k\) and the preimage of the kernel of \(f(t)^{k-1}\) is the kernel of \(f(t)^k\).
This compares the quotient dimensions by [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules), or by subtracting the two image dimensions with their common first kernel.

Truncate the list of increments at \(m\), setting the next value to zero **for this construction**.
For \(1\le j\le m\) put
\[
                        w_{f,j}=j(u_{f,j}-u_{f,j+1}).
\]
They are nonnegative, with \(\sum_j w_{f,j}=b_{f,m}\).
In the Laurent case the factor \(s\) has all weights zero.
Substitute \(C(f^j)\) for \(t\), and use the tracial rank divided by \(j\deg f\) on this amplification of \(cE\).
This rank has mass \(\tau(c)\) and restricts to \(r\) on \(cE\).
The substitution respects commutations, and its matrix is invertible when required by the constant term.
On \(f(t)^k\) the rank loss on the cut is
\[
                              \tau(c)\min(j,k)/j
\]
since multiplication by \(f^k\) on the quotient by \(f^j\) shifts the levels in the basis \(s^i f(s)^a,\ 0\le i<\deg f,\ 0\le a<j\).
There is zero loss on all the other listed factors by Bézout.

Use this rank with weight \(w_{f,j}/\tau(c)\).
The remaining weight uses a central scalar unit avoiding all the listed roots on the whole cut.
To construct it take more distinct nonzero rationals than the sum of the degrees.
The intersection of the bad supports over these rationals is zero.
Indeed the product polynomial is monic, and on any such intersection it would vanish at more rational values than its degree, impossible by the invertible rational Vandermonde matrix.
Here the bad support for a rational is the kernel projection of the product evaluated there.
Choose the first good rational on each part of the resulting finite central partition.
The combined scalar is a unit on \(c\), and all the listed evaluations are units there.
Telescoping now gives
\[
           \sum_j w_{f,j}\frac{\min(j,k)}{j}
                     =\sum_{h=1}^k u_{f,h}=b_{f,k}\qquad(k\le m).
\]
This realizes every requested test on that cut.
Sum over the finite central partition to obtain a normalized extension of \(r|_E\).
The original matrix ranks are matched since a matrix and the block sum of its central cuts factor through one another by the rows and columns of the central projections.

### Compactness

The rank spaces in (1) are compact Hausdorff in the pointwise topology.
Indeed the [Sylvester axioms](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) and the restriction equalities are closed conditions in a product of intervals with the smaller matrix size as the respective upper bound.
The closed conditions prescribing each value of \(\eta\) therefore have a common solution by the finite construction.
This proves surjectivity.
The affine restriction is continuous, so (1) follows by compactness.

Finally for every finite list of the scalar tests in (2), after a common refinement one may use just the avoiding scalar construction, making all ranks full on their supports.
Compactness gives an extension with this property for every scalar test, and (2) makes it greatest.
In the Laurent case this also meets the hypothesis of [JZ19, Proposition 7.7](../audits/literature/JZ19/Yin_U001.md#natural-rank-extensions) for the natural extension.
Indeed for matrices \(I+tA\) the constant term already gives generic full rank, since evaluation at each nonzero rational is an allowed extension, and ranks along nonzero rationals tending to zero have lower limit at least the rank at zero by [lower semicontinuity](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set).

## Current assessment

[Selected decision](#decision-reviewed-central-restriction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:41 |
| status | open |
| reason | The reduction from the tracial pencil to an arbitrary Sylvester rank and the finite interpolation on central cuts require review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Affine homeomorphism by restriction for polynomials and Laurent polynomials, order, finite matching, the calculation (4) and greatestness. |
| argument | [Argument](#argument) | Comparison by central cuts, finite formula dimensions through both limiting subspaces, the chain calculation, central diagonalization and companion substitutions. |
| dependency | [C1013](Yin_C_A1013_v1.md#testing-an-abstract-extension) | Purely transcendental part has full rank after arbitrary substitution by a commuting variable. Also the invariant projection argument. |
| dependency | [C1014](Yin_C_A1014_v1.md#the-summands) | Completed primary decomposition, amplification to central companion matrices and finite factorization on cuts. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Dimensions of finite equations and their images, inclusions, direct sums and projection kernels. |
| dependency | [C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) | Central comparison, with the needed proof given here for subrings without complex scalars. |
| dependency | [C993](Yin_C_A0993_v1.md#the-increasing-sequence) | Original two limiting subspaces and construction of the quotient endomorphism. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Sylvester axioms and closed conditions. |
| dependency | [C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity at the identity. |
| support | [JL20](../audits/literature/JL20/readme.md#yin) | Earlier restriction result for simple Artinian rings. |
| support | [JZ19](../audits/literature/JZ19/Yin_U001.md#natural-rank-extensions) | Relation to the full matrix pencil test in Proposition 7.7. |

### Decision reviewed-central-restriction

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:45 |
| status | proved |
| reason | The two limits in the pencil computation cost only the missing coefficient dimension at a finite stage. The companion calculation and central projection comparison yield the entire rank. Finite central interpolation proves surjectivity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Affine homeomorphism by restriction for polynomials and Laurent polynomials, order, finite matching, the calculation (4) and greatestness. |
| argument | [Argument](#argument) | Comparison by central cuts, finite formula dimensions through both limiting subspaces, the chain calculation, central diagonalization and companion substitutions. |
| dependency | [C1013](Yin_C_A1013_v1.md#testing-an-abstract-extension) | Purely transcendental part has full rank after arbitrary substitution by a commuting variable. Also the invariant projection argument. |
| dependency | [C1014](Yin_C_A1014_v1.md#the-summands) | Completed primary decomposition, amplification to central companion matrices and finite factorization on cuts. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Dimensions of finite equations and their images, inclusions, direct sums and projection kernels. |
| dependency | [C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) | Central comparison, with the needed proof given here for subrings without complex scalars. |
| dependency | [C993](Yin_C_A0993_v1.md#the-increasing-sequence) | Original two limiting subspaces and construction of the quotient endomorphism. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Sylvester axioms and closed conditions. |
| dependency | [C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity at the identity. |
| support | [JL20](../audits/literature/JL20/readme.md#yin) | Earlier restriction result for simple Artinian rings. |
| support | [JZ19](../audits/literature/JZ19/Yin_U001.md#natural-rank-extensions) | Relation to the full matrix pencil test in Proposition 7.7. |
| review | [R973](../audits/reviews/Yin_R_A0973_v1.md#finding) | Complete comparison, order, matching by matrices over the cut centers, the compactness argument, both ring conventions and the historical theorem comparisons. |
