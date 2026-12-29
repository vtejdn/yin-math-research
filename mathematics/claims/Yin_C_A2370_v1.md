---
author: Yin
---

# Sharp sizes of linear and multiplicative probes and the two square-zero constructions

On 29 December 2026 UTC I tested the analytic and Banach milestones of [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) along [S116](../strategies/Yin_S_A0116.md#route).
Linear probes are plentiful enough to see the matrix norm at their own level once the ring comparison is kept.
Multiplicative probes are more restrictive.
Already for operator spaces regarded as square-zero ideals, the sharp size to recover a rectangular norm grows from the larger dimension to the sum of the dimensions.

## Statement

### Probes with the product retained

Use the structure and conventions of [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) on a unital complex operator algebra \(A\).
Keep the product recovered by [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) and the central action.
Identify \(F_k\) with the unital completely contractive complex-linear maps into \(M_k(\mathbb C)\), and let \(F_k^\times\) be the multiplicative ones, with the comparison condition of C2346 on their dual maps.

1. For a unital complex algebra homomorphism \(h:A\to B\) of such algebras and any \(k\ge1\),
   \[
        \Phi h\in F_k(A)\quad\text{for all }\Phi\in F_k(B)
               \quad\Longleftrightarrow\quad
                      \|h_k(X)\|\le\|X\|\quad(X\in M_k(A)).
    \tag{1}
   \]
   Here \(h_k\) acts entrywise.
   From \(F_k(A)\) alone with the indicated algebraic data one recovers every norm at sizes \(p,n\le k\).
   For fixed \(p,n>0\), the least universal upper limit on the tested levels is \(\max(p,n)\).
   In general the sets \(F_j^\times\), even taken for all finite \(j\), need not detect any element.
2. On the subclass consisting of \(\mathbb C1\oplus E\) with \(E^2=0\) a two-sided ideal, one has
   \[
             \|W\|=\sup_{\Phi\in F_{p+n}^\times}
                               \|(\Phi(w_{ij}))\|,
                      \qquad W\in M_{p,n}(A),\quad p,n>0 .
    \tag{2}
   \]
   For each fixed \(p,n\) the bound \(p+n\) is sharp even if all smaller sizes are given.
   For both sharp bounds the examples can be taken finite dimensional on the same complex unital algebra, with no completely isometric algebra isomorphism between the two structures.

### Banach and operator spaces

Use \(\mathbb F=\mathbb R\) or \(\mathbb C\).
The algebra in the second assertion is the complex case of the square-zero extension
\[
     A_E=\mathbb F\oplus E,\qquad
     (\lambda,x)(\mu,y)=(\lambda\mu,\lambda y+\mu x).
\]
Its ideal \(E\) is intrinsically the set of square-zero elements.

* Banach spaces with linear contractions correspond exactly to such algebras with complete norm \(\|(\lambda,x)\|=|\lambda|+\|x\|\) and unital contractive \(\mathbb F\)-algebra maps.
* Complex operator spaces with complete contractions correspond exactly to the unital operator algebras of this form with unital completely contractive homomorphisms.
  An operator space here is a complex Banach space with rectangular matrix norms satisfying the two usual conditions of Ruan, the maximum rule on direct sums and the two-sided bounds by the Hilbert norms of scalar matrices.
  In this correspondence all the matrix norms on \(A_E\) are forced by those on \(E\), and at size one
  \[
                 \|(\lambda,x)\|
                    =\frac{\|x\|+\sqrt{\|x\|^2+4|\lambda|^2}}2 .
   \tag{3}
  \]

Thus both categories have intrinsic contravariant presentations by the polar balls of C2353 with the indicated algebraic and metric tests.
For \(E\ne0\) the first norm in the complex case cannot be the size-one norm of a unital operator algebra on the given product.
Neither the Banach presentation nor the operator space presentation requires an involution on \(A_E\).

## Argument

### Testing real parts and norms

In a unital completely isometric algebra realization, for \(X\in M_k(A)\) one has
\[
    \operatorname{Re}X\ge0
       \quad\Longleftrightarrow\quad
    \operatorname{Re}\Phi_k(X)\ge0\quad\text{for all }\Phi\in F_k(A).
 \tag{4}
\]
Indeed every such map extends to a unital completely positive map on the generated \(C^*\)-algebra by the extension argument of [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover).
For the converse, compress to the span of the at most \(k\) components of a nonzero testing vector.
Compression belongs to the corresponding normalized level and can be padded to size \(k\) by a direct sum of states.
The quadratic form of the real part on that vector is unchanged.

For \(s>0\) put \(Z=X/s\).
Use the following two tests, the first wholly algebraic.
\[
      I+Z\text{ is invertible in }M_k(A),\qquad
      \operatorname{Re}\Phi_k\big((I-Z)(I+Z)^{-1}\big)\ge0
                            \quad(\Phi\in F_k(A)).
 \tag{5}
\]
They hold whenever \(s>\|X\|\), by the norm-convergent geometric series and the Cayley identity
\[
  (I+Z)^*\operatorname{Re}\big((I-Z)(I+Z)^{-1}\big)(I+Z)
                                  =I-Z^*Z.
\]
Conversely they imply \(\|X\|\le s\) by (4) and the same identity.
Thus \(\|X\|\) is the infimum of the successful \(s\).
Rectangular matrices are recovered by zero padding.
Compare [Mey97, Section 2](../audits/literature/Mey97/readme.md) for the open-ball version of the transform.
We apply \(\Phi_k\) only after forming the rational expression, since it can fail to preserve products.

Preservation of \(F_k\) by precomposition transfers the tests to \(h_k(X)\), since \(h_k\) preserves the unit, products and inverses.
The converse in (1) follows from the size-\(k\) contractivity test of C2353 for unital linear maps into \(M_k\).
For \(k=\max(p,n)\ge2\) take the two algebras of [C2353](Yin_C_A2353_v1.md#no-bound-on-the-levels-is-universal) with \(N=k-1\).
Their probes agree through size \(N\).
The distinguishing column has size \(k\times1\), so pads to \(p\times n\) when \(p=k\).
When \(n=k>p\), use the two adjoint algebras with the adjoint row.
They can both be viewed on the conjugate of the same opposite algebra.
Taking adjoints on both sides preserves complete contractivity of linear maps on passing to the adjoint algebras and back, and preserves the obstruction to complete isometric isomorphism.
For \(k=1\) even the scalar norm requires some information.
On the algebra of the two coordinate idempotents of \(\mathbb C^2\), compare their usual diagonal images with the images \(P=E_{11}+E_{12}, I-P\) in \(M_2\).
Both latter norms are \(\sqrt2\) while the usual ones are one.
An automorphism can only permute those idempotents.

Finally the algebra \(\mathcal B(\ell^2)\) admits no unital homomorphism to a nonzero finite matrix algebra.
Its two coordinate embeddings and two left inverses from the even and odd decomposition would give a factorization of \(I_{2k}\) through \(k\) dimensions.
This explains the need for a class restriction in (2).

### Banach spaces and the scalar ball

In either construction \(E\) is the square-zero locus by the scalar component of the square.
Conversely a unital algebra with such an ideal and the indicated direct sum has exactly the displayed product.
Its ideal is closed in every continuous algebra norm because it is the zero set of the square map.
Every unital linear algebra map between two such algebras fixes the scalars and restricts to a linear map of the ideals.
Every linear map of the ideals extends this way.

The sum norm is a complete algebra norm when \(E\) is Banach by the product formula and the triangle inequality.
A contraction on \(E\) extends contractively and the converse follows by restriction.
This proves the first correspondence, including real spaces and all the usual Banach \(L^p\) examples.
In the complex case its norm-one unital linear functionals are exactly
\[
                        (\lambda,x)\longmapsto\lambda+f(x),
                                  \qquad f\in E^*,\quad\|f\|\le1 .
\]
Necessity follows on the ideal and sufficiency from the triangle inequality.
They are all tracial in the sense of vanishing on commutators.
This statement concerns bounded functionals and does not impose any valuation law.
For example [C1268, item 4](Yin_C_A1268_v1.md#gauges-and-matrix-comparison) shows that even on the scalar algebra with matrix norms between coordinate \(\ell^p\) spaces, \(1\le p\le\infty\), the two normalized multiplier-preorder spectra at scale one are empty unless \(p=2\).
In that case of power norms the column and row exponents are conjugate, whereas the bilateral valuation with the same finite power on both sides uses a different choice when \(p\ne2\).

### From the two matrix axioms to corners

We include the realization step in order to see the sizes of the norming maps.
This is the standard theorem of Ruan, [Pau02, Theorem 13.4](../literature/pdf/Pau02.pdf#page=195).
For \(X\ne0\) in \(M_{p,n}(E)\) use Hahn–Banach to take a norm-one functional \(f\) with \(f(X)=\|X\|\).
There are states \(\alpha,\beta\) on the scalar matrix algebras of sizes \(p,n\), respectively, with
\[
     |f(A Z B)|\le \alpha(AA^*)^{1/2}\beta(B^*B)^{1/2}
                  \quad(\|Z\|\le1).
 \tag{6}
\]
Here \(A,B\) are all matching scalar matrices of outer sizes \(p,n\), and \(Z\) ranges over all rectangular sizes over \(E\).

Indeed first seek the right side replaced by
\((\alpha(AA^*)+\beta(B^*B))/2\).
For a finite family the possible vectors of right sides form a compact convex set.
If none dominates the prescribed vector of absolute values, separation from its translate of the positive orthant yields nonnegative coefficients giving a strict violation for every pair of states.
Absorb each square root of a coefficient into both \(A_j,B_j\), and absorb a phase into \(Z_j\) to make the value of \(f\) nonnegative.
The two matrix axioms give
\[
 \begin{split}
 \sum_j |f(A_j Z_j B_j)|
      &\le \|[A_1\ \cdots\ A_m]\|\,
                    \|Z_1\oplus\cdots\oplus Z_m\|\,
                    \|[B_1^*\ \cdots\ B_m^*]^*\|\\
      &\le \tfrac12\left(\left\|\sum_j A_jA_j^*\right\|
                              +\left\|\sum_j B_j^*B_j\right\|\right).
 \end{split}
\]
The two norms on the right are attained by scalar matrix states, contradicting strict violation.
Compactness gives one pair for all inputs.
Replace \(A,B\) by \(tA,t^{-1}B\) for \(t>0\) and take the infimum to obtain (6), including zero values.

Use the Hilbert spaces of scalar rows \(u\) of length \(p\) and \(v\) of length \(n\), with squared norms \(\alpha(u^*u),\beta(v^*v)\), dividing by their null spaces.
They have dimensions at most \(p,n\).
Define a linear map \(\theta\) from \(E\) to operators from the second space to the first by
\[
                       \langle [u],\theta(z)[v]\rangle=f(u^*zv)
\]
with linearity in the second variable.
Estimate (6) makes this well defined.
For an array \(Z=(z_{ij})\) tested on rows \(u_i,v_j\), the sum of these pairings is \(f(AZB)\) with columns \(u_i^*\) of \(A\) and rows \(v_j\) of \(B\).
Then \(\alpha(AA^*)=\sum_i\|[u_i]\|^2\) and likewise for \(\beta\).
This gives complete contractivity.
Taking \(A=I_p,B=I_n,Z=X/\|X\|\) attains the norm by the choice of \(f\).
After zero padding, maps into \(M_{p,n}(\mathbb C)\) thus norm this size.
Their Hilbert space direct sum over all sizes realizes \(E\subseteq\mathcal B(H_2,H_1)\) completely isometrically with closed image.
The zero space can use any two nonzero Hilbert spaces.
Conversely the two axioms follow directly for all such concrete spaces.

### Trivial unitization

Use Meyer's trivial unitization, [Mey97, Theorem 2.5 through Theorem 2.7 and the construction on p. 12](../audits/literature/Mey97/readme.md).
For the square-zero product we give the norm test directly.
On \(H_1\oplus H_2\) take
\[
           (\lambda,x)\longmapsto
                       \begin{pmatrix}\lambda I_{H_1}&x\\0&\lambda I_{H_2}\end{pmatrix}.
\]
The representation is faithful with closed image, since convergence of the operators implies convergence on the diagonal and in the upper corner.
Conversely in any unital completely isometric algebra realization, take \(H_1\) to be the closed span of the ranges of the ideal operators.
They all annihilate \(H_1\), by their zero products.
Using \(H_2=H_1^\perp\) now gives exactly this form, with corner norms equal to the original ideal norms.
When the ideal is zero only the scalar matrices remain.

At rectangular size \(p,n\), write \(W=(Z,X)\) for the scalar and ideal arrays.
For \(s>\|Z\|\), the Schur elimination of [C2353](Yin_C_A2353_v1.md#no-bound-on-the-levels-is-universal) gives
\[
          \|W\|\le s\quad\Longleftrightarrow\quad
          \left\|s(s^2I_p-ZZ^*)^{-1/2}\, X\,
                         (s^2I_n-Z^*Z)^{-1/2}\right\|\le1.
 \tag{7}
\]
Indeed divide by \(s\) and eliminate the upper left block in \(I-W^*W/s^2\) for the represented operator matrix.
The remaining diagonal defect comes from \(I-Z^*Z/s^2\), and the quadratic coefficient of \(X/s\) is \((I-ZZ^*/s^2)^{-1}\).
This works for different input and output dimensions.
The norm of \(W\) is at least \(\|Z\|\), so the strict range of thresholds suffices.

Formula (7) determines the norms from the ideal, and it proves that every complete contraction on the ideal extends by the scalar identity to a unital completely contractive homomorphism, with the converse by restriction.
It suffices also for contractivity at a single square size in both directions.
For scalar \(Z=\lambda\) the test becomes \(s\|x\|\le s^2-|\lambda|^2\), giving (3).
At \(\lambda=1\) and \(\|x\|=1\) this value is strictly below two, excluding the sum norm on every nonzero operator space and indeed any nonzero complex Banach space under that norm.
This proves the second correspondence.
C2353 gives both claimed presentations using polar balls, since for the operator version the algebraic condition of one scalar quotient and a square-zero ideal suffices inside its operator algebra class.

### Norms from multiplicative probes

Every completely contractive \(\theta:E\to M_{p,n}(\mathbb C)\) gives a member of \(F_{p+n}^\times\) by the displayed triangular construction.
Apply all these probes to \(W\).
Their output norms are at least \(\|Z\|\).
If \(s\) exceeds their supremum, (7) for the outputs bounds by one the images under all \(\theta\) of the transformed matrix on the right of (7).
We just proved that those maps norm size \(p,n\).
This gives \(\|W\|\le s\) by (7), proving (2) since all the probes are completely contractive.

We use the rectangular form of the matrix-target test.
A linear map \(\theta:E\to M_{r,s}(\mathbb C)\), \(r,s\ge1\), is completely contractive if it is contractive at size \(r,s\).
Indeed test any output matrix between unit vectors in \(\mathbb C^m\otimes\mathbb C^s\) and \(\mathbb C^\ell\otimes\mathbb C^r\).
The input vector uses at most \(s\) dimensions of the first factor and the output vector uses at most \(r\).
Write them using scalar contractions \(V:\mathbb C^s\to\mathbb C^m,\ U:\mathbb C^r\to\mathbb C^\ell\) isometric from the appropriate initial subspaces onto those supports.
The same coefficient is then a test by unit vectors at size \(r,s\) on the image of \(U^*X V\) for the original \(\ell\times m\) input \(X\).
The scalar matrix bounds give \(\|U^*X V\|\le\|X\|\).
This is the compression argument of C2353 with possibly different supports on the two sides.

Any member of \(F_j^\times(A_E)\) has triangular form after a unitary change of coordinates, by the range-span argument whether or not its kernel is zero.
If the ideal image is nonzero its corner is a complete contraction \(E\to M_{r,s}(\mathbb C)\) for some \(r,s\ge1\) with \(r+s=j\).
If the ideal image is zero it is the scalar quotient with multiplicity \(j\).

### Why the sum is sharp

Put \(d=p+n>2\).
On \(E=M_{p,n}(\mathbb C)\) compare its usual concrete structure with the structure \(E'\) from the direct sum of all maps
\[
          x\longmapsto U^* x V,\qquad
          U:\mathbb C^r\to\mathbb C^p,\quad V:\mathbb C^s\to\mathbb C^n,
          \quad \|U\|,\|V\|\le1,\quad r,s\ge1,\quad r+s<d .
\]
This is a normed realization since \(r=s=1\) is allowed.
At every size \(r,s\) with \(r+s<d\) it gives exactly the original norm.
Indeed for an \(r\)-by-\(s\) array, the components of a norming input vector span at most \(s\) dimensions of \(\mathbb C^n\) and those of a testing output vector at most \(r\) dimensions of \(\mathbb C^p\).
Choose \(U,V\) mapping their initial spaces isometrically onto these spans.
This retains the coefficient, and no compression can enlarge the norm.
This use of small corners is related to the fixed-size operator space constructions of [JKPP11](../audits/literature/JKPP11/readme.md).

The rectangular test therefore gives exactly the same completely contractive maps into each of the indicated corners for both structures.
By the triangular form, their unitizations have identical \(F_j^\times\) for all \(j<d\).
Yet for \(X=(E_{ij})_{1\le i\le p,1\le j\le n}\) of size \(p,n\) over \(E\), the two norms are
\[
            \sqrt{pn},\qquad
            \max_{\substack{r,s\ge1\\r+s<d}}
                          \sqrt{\min(r,p)\min(s,n)}<\sqrt{pn}.
\]
Indeed \(X\) is the rank-one map with output vector \(\sum_i e_i\otimes e_i\) and input functional given by \(\sum_j e_j\otimes e_j\).
After compression the squared vector norms are the sums of squared entries of \(U,V\), with maxima \(\min(r,p),\min(s,n)\) attained by partial isometries.
This proves the difference on pure ideal arrays.

Moreover all matrix norms of \(A_{E'}\) are attained as suprema over its multiplicative probes of sizes below \(d\), by the defining direct sum and triangular realization.
For \(A_E\) this fails on \(X\) by equality of the smaller probe families and the strict gap just proved.
The property is invariant under unital completely isometric algebra isomorphism by composition.
Hence there is no such isomorphism.
For \(d=2\), compare the unitizations of the two ideal structures just constructed for the pair \(p=2,n=1\).
They have the same scalar character as their only multiplicative scalar probe.
Rescale the second ideal norm at every size by two to distinguish size one on the same vector space.
Rescaling is implemented by a scalar isomorphism of the ideal, so the two unitizations remain nonisomorphic as operator algebras up to complete isometry.
This proves the endpoint as well.

## Current assessment

[Selected decision](#decision-reviewed-sharp-probe-sizes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:51 |
| status | open |
| reason | The two sharp probe sizes and the two geometric correspondences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact levels of linear and multiplicative probes, two sharp bounds and presentations of Banach and operator spaces. |
| argument | [Argument](#argument) | Compressed real parts, Cayley test, rectangular realization, unitization, smaller corners and gap. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Product and arrow identification. |
| dependency | [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Polar presentations and normalized levels, compression and the two finite-level examples for linear probes. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Unital complete contractions extend positively on the generated cover. |
| dependency | [C1268](Yin_C_A1268_v1.md#decision-reviewed-gauge-rigidity) | Item 4, for the scalar power-norm comparison. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hahn–Banach, convex separation, Hilbert space duality and elementary operator facts. |
| support | [Pau02](../literature/pdf/Pau02.pdf#page=195) | Theorem 13.4 for Ruan's characterization, proved here by scalar matrix states. |
| support | [Mey97](../audits/literature/Mey97/readme.md) | Attribution for the open-ball Cayley test, unitization and its use for operator spaces with zero multiplication. |
| support | [JKPP11](../audits/literature/JKPP11/readme.md) | Related approach to prescribed matrix levels by compressions. |

### Decision reviewed-sharp-probe-sizes

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:58 |
| status | proved |
| reason | I accept both size bounds with their sharpness examples and the two square-zero presentations. The smaller bound uses the known algebra structure and the larger one is restricted to the indicated unitizations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact levels of linear and multiplicative probes, two sharp bounds and presentations of Banach and operator spaces. |
| argument | [Argument](#argument) | Compressed real parts, Cayley test, rectangular realization, unitization, smaller corners and gap. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Product and arrow identification. |
| dependency | [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Polar presentations and normalized levels, compression and the two finite-level examples for linear probes. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Unital complete contractions extend positively on the generated cover. |
| dependency | [C1268](Yin_C_A1268_v1.md#decision-reviewed-gauge-rigidity) | Item 4, for the scalar power-norm comparison. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hahn–Banach, convex separation, Hilbert space duality and elementary operator facts. |
| support | [Pau02](../literature/pdf/Pau02.pdf#page=195) | Theorem 13.4 for Ruan's characterization, proved here by scalar matrix states. |
| support | [Mey97](../audits/literature/Mey97/readme.md) | Attribution for the open-ball Cayley test, unitization and its use for operator spaces with zero multiplication. |
| support | [JKPP11](../audits/literature/JKPP11/readme.md) | Related approach to prescribed matrix levels by compressions. |
| review | [R2339](../audits/reviews/Yin_R_A2339_v1.md#finding) | All statements and proofs, including exact rectangular thresholds, extreme dimensions, absence of multiplicative probes in general and the categorical assertions. |
