---
author: Yin
---

# Unit balls on the character group and their normalized matrix probes

On 29 December 2026 UTC I investigated the [analytic criterion in A0009 v6](../tasks/Yin_T_A0009_v6.md#completion-criteria) on [S116](../strategies/Yin_S_A0116.md#route).
The extra data can all be subsets of finite powers of the same compact group.
Even the matrix probes are obtained by fixing values on scalar matrices inside those subsets.
No involution is used on the algebra.

## Statement

### Polarity and the analytic choices

Use [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) and the central actions and slopes of [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests).
Write \(\mathcal R\) for the ring of sections on the compact envelope \(X\).
Pair \(M_{p,n}(\mathcal R)\) with \(X^{p n}\) by
\[
           (A,x)\longmapsto\langle A,x\rangle
                      =\sum_{ij}a_{ij}(x_{ij})\in\mathbb T .
\]
Use the image \(I\) of \([-1/4,1/4]\) in \(\mathbb T\).
The polar \(F^\circ\) of a subset on either side consists of the elements on the other side pairing into \(I\) with all of \(F\).
Select \(K_{p,n}\subset X^{p n}\) satisfying \(K_{p,n}=K_{p,n}^{\circ\circ}\).
These sets are automatically compact.
Write \(B_{p,n}=K_{p,n}^\circ\).
An arrow \(f:Y\to X\) must send each selected set for \(Y\) into the corresponding one for \(X\) entry by entry.

With real or complex scalars, write \(\mathcal A\) for the algebra of sections.
At each retained size require \(B=B_{p,n}\) to be convex, balanced and absorbing.
Require its gauge \(g(A)=\inf\{r>0\mid A\in rB\}\) to vanish only at zero, and \(B\) to contain \(\{g\le1\}\).
Use \(\|\cdot\|=g\).

1. At size one require \(\|1\|=1\) and \(\|ab\|\le\|a\|\|b\|\).
   Add completeness for a Banach algebra.
2. At all sizes \(p,n\ge0\), require in addition \(\|\Pi\|\le1\) for every rectangular partial permutation and \(\|AB\|\le\|A\|\|B\|\) in all compatible sizes.
   Empty matrices are zero.
   This recovers in particular the matrix-normed complex algebras of [C1258 v2](Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations).
3. For complex unital operator algebras require all sizes, completeness at size one, and
   \[
        \|A\oplus B\|=\max(\|A\|,\|B\|),\qquad
        \|S1\|\le\|S\|_{2\to2}
        \quad\text{for every scalar matrix }S .
   \tag{1}
   \]
   Here \(S1\) means its entries times the unit, and \(2\to2\) uses the Hilbert space norm.
   The scalar inequality implies the partial permutation condition.
   With the scalar inequality and rectangular multiplication, multiplication by scalar matrices on either side obeys the corresponding Hilbert norm bounds.

These are intrinsic converse criteria and contravariant equivalences for the named classes with unital linear algebra homomorphisms contractive at the retained sizes.
In case 3 the algebra is concretely realizable as a norm-closed unital subalgebra of operators on a nonzero complex Hilbert space with all its prescribed matrix norms.
We include a direct proof of this classical representation criterion.
Norm one for the unit selects nonzero algebras in these choices.
The base equivalence including the zero ring is unaffected.
The same polarity, using a family indexed by radii instead of scalar rescaling, gives multiplicative ultrametric seminorms, as detailed below.

### Intrinsic normalized tests

For real or complex norms the selected \(K_{p,n}\) is exactly the image of the real dual unit ball by
\[
                 \ell\longmapsto \big(A\mapsto \ell(A)/4\bmod\mathbb Z\big).
 \tag{2}
\]
This is a homeomorphism for pointwise convergence on that ball.
In the complex case replace \(\ell\) by the unique complex-linear functional \(\varphi\) with real part \(\ell\).

For case 3 take the closed subset \(F_n\) of \(K_{n,n}\) specified just on scalar matrices by
\[
    \langle S1,x\rangle=\frac{\operatorname{Re}\operatorname{Tr}(S)}{4n}
                  \pmod{\mathbb Z}\qquad(S\in M_n(\mathbb C)),\qquad n\ge1 ,
 \tag{3}
\]
where \(\operatorname{Tr}\) is unnormalized.
Then
\[
       x\longmapsto\varphi_x\longmapsto
       \Phi_x(a)_{ij}=n\,\varphi_x(E_{ij}a)
 \tag{4}
\]
identifies \(F_n\) affinely and homeomorphically with all unital completely contractive complex-linear maps \(\mathcal A\to M_n(\mathbb C)\), in the pointwise topology.
Here the affine structure of (2) is used, \(E_{ij}a\) has entry \(a\) in position \(ij\) and zeros elsewhere, and \(\varphi_x\) corresponds to \(x\) by (2).
It suffices to test unitality and contractivity of the amplification at size \(n\).
The identification is natural under precomposition, including by unital completely contractive linear maps.
For instance averaging the two coordinates of \(\mathbb C^2\) is unital and completely contractive for its diagonal operator norms by the triangle inequality at every size, yet sends a coordinate idempotent to \(1/2\).

The resulting probes recover every rectangular norm by
\[
              \|A\|=\sup_{x\in F_{p+n}}\|(\Phi_x(a_{ij}))\|,
                    \qquad A\in M_{p,n}(\mathcal A),\quad p,n>0 .
 \tag{5}
\]
Nevertheless for **each** \(N\ge1\) there are two finite-dimensional non-selfadjoint unital operator algebra structures on the same complex unital algebra with identical \(K_{p,n}\) for \(p,n\le N\) and identical \(F_n\) for \(n\le N\), but no completely isometric algebra isomorphism.
Their matrix norms already differ at \(N+1\).

## Argument

### Reading the compact sets

Both polar operations reverse inclusions, and \(F\subset F^{\circ\circ}\) gives \(F^\circ=F^{\circ\circ\circ}\).
For the additive dual of a finite matrix space, restricting to each entry identifies that dual exactly with the indicated power of \(X\), including its pointwise topology.
If the unit sets are given, balancing and absorption give absolute homogeneity and finiteness of the gauge, and convexity gives subadditivity by using radii slightly above the respective infima.
The remaining axioms identify the sets exactly with closed norm balls.

Conversely, for a real norm ball \(B\) every real functional of norm at most one produces an element of \(B^\circ\) by (2).
For \(\|A\|>1\), real Hahn–Banach gives a functional of norm one attaining \(\|A\|\) on \(A\).
Scale it down if necessary so that its value on \(A\) lies strictly between 1 and 3.
Formula (2) then excludes \(A\) from \(B^{\circ\circ}\).
This proves saturation of all norm balls, including the underlying real balls in the complex case.

Every additive character \(\chi\) sending \(B\) into \(I\) is norm continuous.
For a positive integer \(m\), on \(B/m\) all multiples up to \(m\) have values in \(I\).
The representative of \(\chi\) in \([-1/4,1/4]\) there must have absolute value at most \(1/(4m)\), by taking the first multiple that would leave that interval, still of absolute value at most \(1/2\).
Consequently \(t\mapsto\chi(tA)\) has a real slope for every \(A\), as in C2351.
Four times this slope defines a real-linear functional \(\ell\).
On \(B\) the slope has absolute value at most \(1/4\) by using all \(|t|\le1\), proving (2).
The lift is unique and continuous for pointwise convergence since one can test \(A\) after rescaling it into \(B\), where the representative is continuous.
For a complex space, \(\varphi(A)=\ell(A)-\mathrm i\ell(\mathrm i A)\) has the same norm by rotations.
Thus all polar data and affine operations are recovered.
These arguments use only the ordinary real Hahn–Banach theorem, as in [Con90](../audits/literature/Con90/readme.md#yin), Chapter III, Section 6.

An arrow sends the selected compact sets into one another exactly when pullback sends the corresponding section balls into one another in the opposite direction, by the pairing and saturation.
The argument holds also for the continuous additive maps dual to linear maps without multiplicativity.
With multiplicativity imposed by the base pair comparison, this proves all the stated arrow correspondences once the concrete realization is established.
Unitary changes of scalar coordinates at operator levels are isometries by applying the bounds to each change and its inverse.
Zero padding and compression in any matrix-normed case recover the rectangular norms from square ones by partial permutations.
For fixed sizes the maximum entry norm is a lower bound and the sum of entry norms an upper bound, by the same comparisons and addition.
Thus completeness at size one suffices throughout.

### Representation by an order on formal tensors

The representation in case 3 is the Blecher–Ruan–Sinclair criterion, [BRS90](../audits/literature/BRS90/readme.md) and [Pau02](../audits/literature/Pau02/readme.md#matrix-tests-and-the-generated-envelope), Corollary 16.7 and Theorem 17.9.
Here is a proof in which only scalar changes of rows, matrix contractions and an order-unit argument are needed.

Let \(\mathcal B\) be any complex algebra satisfying the matrix conditions of case 3, initially without assuming completeness.
Use the real fixed space of the conjugate-linear flip \(a\otimes\bar b\mapsto b\otimes\bar a\) in the algebraic complex tensor product \(\mathcal B\otimes\overline{\mathcal B}\).
For a finite column \(u\) put
\[
           [u]=\sum_i u_i\otimes\overline{u_i},\qquad
           D=\{[u]-[Zu]\mid \|Z\|\le1\}.
\]
Allow any suitable rectangular \(Z\) over \(\mathcal B\).
Then \(D\) is a convex cone, by stacking columns using block diagonal contractions and scaling columns.
It contains every \([u]\).
These tensors span the real space since averaging a simple tensor with its flip is obtained from squares of sums and differences, allowing complex factors in the vectors.
Moreover
\[
                 \|a\|^2[1]-[a]\in D
\]
by using \(Z=a/\|a\|\) when \(a\ne0\).
Thus \([1]\) is an order unit.

We prove the sharp reverse implication
\[
                   r[1]-[a]\in D\quad\Longrightarrow\quad r\ge\|a\|^2 .
 \tag{6}
\]
If two columns have equal bracket, a scalar unitary takes one to the other after zero padding.
Indeed express all their entries in a common finite basis of their span.
The coordinate columns for these basis elements have the same pairwise scalar products by equality of the tensors.
The resulting isometry between their spans extends to a unitary in a common finite ambient dimension.

Suppose first \(r\ge0\), and write
\[
             [a]+[u]=r[1]+[Zu]\qquad(\|Z\|\le1).
\]
There is a rectangular contraction sending \((\sqrt r\,1,u)^{\mathsf T}\), in stacked notation, to \((a,u)^{\mathsf T}\).
Use \(1\oplus Z\) and then the scalar unitary, padding and projecting as necessary.
Repeat on \(m\) copies of the scalar input, using the **same** auxiliary column \(u\) each time and preserving the other entries by direct sums and permutations.
The composite is still contractive.
The input column has norm at most \(\sqrt{mr+\|u\|^2}\), since it is obtained by applying a block diagonal contraction with blocks \(1,\ldots,1,u/\|u\|\) to the scalar column with entries \(\sqrt r,\ldots,\sqrt r,\|u\|\).
Use a zero block for \(u=0\).
The output has norm at least \(\sqrt m\,\|a\|\), by applying the scalar row averaging the \(m\) copies of \(a\) with coefficients \(1/\sqrt m\) and killing the other entries.
Let \(m\) tend to infinity.

If \(r<0\), the bracket identity would instead give a contraction sending \(u\) to the stack of \(u,a,\sqrt{-r}\,1\).
Repeating on the surviving \(u\) would give \(m\) copies of \(\sqrt{-r}\,1\) from a fixed input, contradicting the same row estimate.
This proves (6).

In particular \(-[1]\notin D\).
For a fixed \(a\) the real order-unit domination argument of [C2351](Yin_C_A2351_v1.md#two-orders-of-testing-a-bound) now gives a functional \(\omega\) nonnegative on \(D\), normalized at \([1]\) and with \(\omega([a])=\|a\|^2\).
Indeed the argument there uses just domination by the order unit and exclusion of its negative, and (6) computes the infimum.
Extend \(\omega\) complex-linearly to the full tensor space by splitting into fixed and imaginary fixed parts.
Then
\[
               (x,y)\longmapsto\omega(y\otimes\bar x)
\]
is a positive semidefinite inner product, linear in the second variable.
The defining inequalities for \(D\) say that every matrix contraction acts by left multiplication contractively between the corresponding Hilbert sums after quotienting by the null vectors and completing.
This includes preservation of the null spaces, and arbitrary matrices act with their prescribed upper bounds by scaling.
It gives a unital completely contractive representation of \(\mathcal B\) attaining the norm of \(a\) on the unit vector represented by \(1\).

Apply this to \(\mathcal B=M_n(\mathcal A)\) with matrix norms obtained by flattening the blocks.
All axioms pass to these norms, since a scalar coefficient matrix acts as its tensor product with \(I_n\).
For a chosen \(A\in M_n(\mathcal A)\) obtain a representation \(\rho\) norming \(A\).
The diagonal matrix units act as orthogonal projections.
Indeed a contractive idempotent on a Hilbert space has perpendicular range and kernel, by comparing a range vector with its sum with arbitrary multiples of a kernel vector.
These projections have pairwise orthogonal ranges summing to the whole space.
The off-diagonal matrix units are contractions that have contractive inverses between the appropriate ranges and thus identify them unitarily.
Using \(\rho(E_{i1}1)\) to identify the first range with each other range makes \(\rho\) the \(n\)-fold amplification of the representation of \(\mathcal A\) on the first range given by \(a\mapsto\rho(E_{11}a)\) there.
That representation is completely contractive by embedding each matrix into the corresponding first corners and using padding and compression.
Its amplification attains the norm of \(A\).
Taking the Hilbert direct sum over all \(n,A\) proves complete isometry, and completeness gives closed image.
Conversely all these matrix axioms hold for a concrete unital norm-closed operator algebra by ordinary operator norm estimates.

### The normalized subset reads exactly the matrix maps

First, a linear map \(\Phi:\mathcal A\to M_n(\mathbb C)\) contractive at size \(n\) is completely contractive.
This is Smith's test, [Pau02](../audits/literature/Pau02/readme.md#matrix-tests-and-the-generated-envelope), Proposition 8.11.
Indeed for \(m\ge n\) any given input and output unit vectors in \(\mathbb C^m\otimes\mathbb C^n\) each use at most \(n\) dimensions of the first factor, by expanding in the second.
Choose two isometries \(\mathbb C^n\to\mathbb C^m\) onto spaces containing their respective first-factor supports.
Compress the input matrix on the left by the adjoint of the output isometry and on the right by the input isometry.
Condition (1) with multiplication bounds controls its norm.
The tested coefficient of \(\Phi_m\) is now one of \(\Phi_n\) on this compression.
Smaller sizes and rectangular sizes follow by padding.
No products of values of \(\Phi\) are needed.

For a unital completely contractive map, the functional
\[
           \varphi(A)=\langle w,\Phi_n(A)w\rangle,\qquad
           w=n^{-1/2}\sum_{j=1}^n e_j\otimes e_j
 \tag{7}
\]
is contractive and restricts on scalar matrices to the normalized trace.
Here the Hilbert space inner product is linear on the right.
Thus (2) gives an element of \(F_n\).
Conversely (3), by testing all real multiples and then imaginary multiples, gives exactly that trace restriction for \(\varphi_x\).
Formula (4) then gives a unital linear \(\Phi\) and (7) holds by expansion.

To see contractivity, represent the algebra concretely as just proved.
Extend \(\varphi_x\) by norm-preserving complex Hahn–Banach to the full bounded operators on the \(n\)-fold Hilbert sum.
The extension \(\psi\) is positive.
For selfadjoint \(D\) the bound
\[
          |1+\mathrm i t\psi(D)|^2\le 1+t^2\|D\|^2
                      \qquad(t\in\mathbb R)
\]
first makes \(\psi(D)\) real.
For \(0\le D\le I\), \(\|I-D\|\le1\) gives \(\psi(D)\ge0\), then scale.
Write two unit vectors in the space of (7) as \((R\otimes I_n)w,(S\otimes I_n)w\).
All vectors have this form by expansion, and the normalized traces of \(R^*R,S^*S\) are one.
The coefficient between them equals \(\psi(R^*AS)\), with scalar matrices acting on the block indices.
Cauchy–Schwarz for the positive functional gives
\[
         |\psi(R^*AS)|^2
             \le\psi(R^*R)\psi(S^*A^*AS)
             \le\|A\|^2\psi(R^*R)\psi(S^*S)
             =\|A\|^2 .
\]
This proves the required contractivity at size \(n\).
The calculation also shows that each such map extends to a unital completely positive map on the ambient bounded operators.
Use the same formula \(n\psi(E_{ij}a)\) on that algebra.
For a positive block matrix of size \(n\), (7) tested at each \((S\otimes I_n)w\) gives \(\psi(S^*AS)\ge0\).
The preceding two-isometry compression argument with the same isometry on both sides gives positivity at all sizes.

The formulas in (4) and (7) are affine and pointwise continuous in both directions thanks to (2).
They intertwine precomposition because entrywise pullback commutes with the inclusion \(a\mapsto E_{ij}a\).
For (5), take unit input and output vectors for a matrix in a concrete realization, approximating its norm by a coefficient in absolute value.
Compress the entire algebra to the span of their \(p+n\) component vectors.
This gives a unital completely contractive map into matrices of dimension at most \(p+n\) retaining that coefficient.
Pad to exactly \(p+n\) by a direct sum of unit vector functionals if necessary.
Taking the supremum and using complete contractivity in the other direction proves (5).

### No bound on the levels is universal

Fix \(d=N+1\) and \(E=\mathbb C^d\).
Use the same square-zero extension \(\mathbb C\oplus E\) with product
\[
            (\lambda,u)(\mu,v)=(\lambda\mu,\lambda v+\mu u).
\]
Give it first the operator algebra norms of
\[
           (\lambda,u)\longmapsto
           \begin{pmatrix}\lambda I_E&u\\0&\lambda\end{pmatrix}
                    \quad\text{on }E\oplus\mathbb C .
\]
For the second use the direct sum of the analogous matrices with column \(Pu\) on \(\mathbb C^N\oplus\mathbb C\), over all contractions \(P:E\to\mathbb C^N\).
Both are faithful finite-dimensional algebras with closed range.
They are non-selfadjoint since a nonzero upper column has its adjoint in the other corner.
This compression is related to the fixed-level approach of [JKPP11](../audits/literature/JKPP11/readme.md), Section 3.
We verify the precise norms here.

At square size \(m\), after permuting coordinates, the first realization has the form
\[
             \begin{pmatrix}Z\otimes I_E&U\\0&Z\end{pmatrix},
               \qquad U:\mathbb C^m\longrightarrow\mathbb C^m\otimes E .
\]
For the other use \(I_N\) and \((I_m\otimes P)U\) in the corresponding places.
For any threshold \(s>\|Z\|\) divide the block matrix by \(s\).
The criterion for \(\left(\begin{smallmatrix}A&X\\0&B\end{smallmatrix}\right)\) to be contractive when the diagonal blocks have norms strictly less than one is
\[
            \|(I-AA^*)^{-1/2}X(I-B^*B)^{-1/2}\|\le1 .
\]
Indeed in \(I-T^*T\) for this block matrix \(T\), eliminating the positive upper left block gives
\(I-B^*B-X^*(I-AA^*)^{-1}X\), using
\(I+A(I-A^*A)^{-1}A^*=(I-AA^*)^{-1}\).
Here the transformed column for the second model is precisely the transformed column for the first followed by \(I_m\otimes P\).
For \(m\le N\) their supremal norms agree, since a norming vector for the first transformed column has output with at most \(m\) components in \(E\).
Choose \(P\) isometric on their span and zero on its orthogonal complement.
Both block norms are at least \(\|Z\|\), so the tests at all such thresholds prove equality.
Use zero padding for rectangular sizes.

For \(m=d\), take \(Z=0\) and let the first column of \(U\) consist of all \(d\) standard basis vectors in order, the other columns zero.
The two norms are \(\sqrt d\) and \(\sqrt N\), since \(\sum_j\|P e_j\|^2=\operatorname{Tr}(PP^*)\le N\) with equality available.
Any completely isometric algebra isomorphism preserves the ideal of square-zero elements and acts on it by a linear Hilbert space isometry at size one, hence by a unitary.
The displayed discrepancy persists for every orthonormal basis, excluding such an isomorphism.
Polarity gives equality of the stated compact sets and (3) gives equality of the probe sets through \(N\).
In particular even keeping the original product and unit at every truncation does not resolve the obstruction.

### What the norm assumptions detect

The following losses occur with the underlying algebra fixed.

* On the dual numbers \(\mathbb C[d]/(d^2)\), compare the complete norm \(|z|+|w|\) on \(z+wd\) with the operator norm for \(d=E_{12}\) in size two.
  Both are unital algebra norms by the multiplication formula.
  An algebra isometry must send \(d\) to a unimodular multiple of \(d\).
  The norm of \(1+d\) is 2 in the first case and strictly smaller in the second.
  Indeed for any Hilbert space contraction \(T\) with \(T^2=0\), decomposing by \(\ker T\) and its orthogonal complement gives only an upper right block of norm at most one.
  Thus \(\|I+T\|\) is bounded by the norm of the scalar matrix with rows \((1,1),(0,1)\), namely \((1+\sqrt5)/2\).
  So even the first Banach algebra norm cannot be an operator algebra norm.
* The scalar algebra with matrix norms between coordinate \(\ell^q\)-spaces for any \(1\le q\le\infty\) meets the matrix-normed conditions and the direct sum rule.
  The two-entry column of ones for \(q<2\), or its transpose for \(q>2\), violates the scalar Hilbert bound.
  The column norm is \(2^{1/q}\) and the row norm is \(2^{1-1/q}\), with \(1/\infty=0\).
* Giving \(Z+Wd\) the matrix norm \(\|Z\|_{2\to2}+\|W\|_{\rm HS}\) on the dual numbers, where the second norm is the square root of the sum of the squared entry moduli, retains the scalar and multiplicative bounds.
  The estimate follows from the Hilbert–Schmidt ideal inequalities, obtained by applying the operator bound to each column and also to adjoints.
  The direct sum of two copies of \(d\) has norm \(\sqrt2\).
* Pull back the matrix norms on the span of \(I,E_{12}\) by the unital linear bijection sending \(t\) to \(E_{12}/2\) on \(\mathbb C[t]/(t^2-1)\).
  The direct sum and scalar rules remain and multiplication fails the bound already on \(t^2\).
* Polynomials with the matrix supremum norms on \([0,1]\) satisfy all the operator inequalities.
  The geometric partial sums for \(1/(2-t)\) converge uniformly to a nonpolynomial, so completeness is independent.
* An involution on an operator algebra, even an isometric one, need not be the Hilbert space adjoint.
  On \(M_2(\mathbb C)\) take \(a^\#=Ja^*J\) with \(J=\operatorname{diag}(1,-1)\).
  This is isometric, but a nonzero matrix with range spanned by \((1,1)\) has \(a^\#a=0\).
  The \(C^*\)-identity distinguishes the compatible case.

### A radius version for ultrametric seminorms

The same pairing has an exact algebraic form without any real scalar action.
For every \(r\ge0\) specify a closed subgroup \(K(r)\subseteq X\), and set \(B(r)=K(r)^\circ\).
For a subgroup, the arc condition is equivalent to annihilation since a subgroup contained in \(I\) is zero by the multiples argument.
The polar is therefore an annihilator and each side determines the other by character separation in C2346.
Take \(B(r)\) increasing, with union all sections, and require \(B(r)=\bigcap_{s>r}B(s)\).
Set
\[
           \nu(a)=\min\{r\ge0\mid a\in B(r)\}.
\]
The minimum exists by these requirements.
Impose \(\nu(1)=1\) and, for \(t=\nu(a)\) and all \(s\ge0\), require
\[
 \begin{cases}
     T_a K(ts)=K(s) &\text{if }t>0,\\
     T_a K(0)=0 &\text{if }t=0 .
 \end{cases}
 \tag{8}
\]
The indices on \(K\) are ordinary radii and \(T_a\) ranges over the intrinsically determined translations.
The annihilator on sections of \(T_a K(ts)\) consists of the \(b\) with \(ba\in B(ts)\).
These images are compact subgroups.
Hence for \(t>0\) the first equality means \(\nu(ba)\le ts\) exactly when \(\nu(b)\le s\).
For \(t=0\) the second means all \(ba\) have value zero.
This proves that (8) is equivalent to multiplicativity.
The additive subgroups give the strong triangle inequality and \(\nu(0)=0\).
Conversely all finite multiplicative ultrametric seminorms give these data by taking annihilators of their closed-radius balls.
The common kernel of the radius tests on sections is the support ideal \(B(0)\).
The test \(fK_Y(r)\subseteq K_X(r)\) for all \(r\) says the corresponding ring map does not increase values.
Equality at all radii means that the seminorm pulls back exactly, by taking annihilators again.

Thus for a commutative algebra over a non-Archimedean valued field one gets the affine Berkovich points by fixing the value on scalars and taking all such choices.
Use the topology generated by \(a\notin B(r)\) and by \(a\in B(s)\) for some \(s<r\), for each \(a,r\).
This is precisely pointwise convergence, so ordinary pullback to the source algebra is continuous.
For the convention compare [JSY22](../audits/literature/JSY22/Yin_U001.md#ordinary-seminorms), where the ground field is real closed.
The passage to arbitrary valued fields here uses only the displayed definitions.
One can additionally impose a bound by a prescribed Banach norm if using a bounded spectrum.
The formulas apply, for example, on \(\mathbb Q_p[t]\) to \(\nu(a)=|a(z)|_p\) for \(z\in\mathbb Q_p\).
Forgetting the subgroups loses which sections vanish at \(z\), as seen by varying \(z\) and testing linear polynomials.

## Current assessment

[Selected decision](#decision-reviewed-polar-balls-and-probes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:51 |
| status | open |
| reason | The analytic recognition theorem, its direct representation proof and the finite-level obstruction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polar recognition, concrete realization, natural probes, norm recovery, level obstruction and ultrametric specialization. |
| argument | [Argument](#argument) | Arc lifting, repeated column estimates, normalized restrictions, matrix compression, separating models and subgroup tests. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character duality, translations, separation of subgroups and unital maps. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central maps, real slopes and the order-unit domination argument. |
| support | [C1258 v2](Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations) | Matrix-normed convention, with the additional Hilbert norm conditions imposed separately here. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hahn–Banach domination and extension and elementary Hilbert space facts. |
| support | [BRS90](../audits/literature/BRS90/readme.md) | Attribution for the unital representation theorem, proved directly. |
| support | [Pau02](../audits/literature/Pau02/readme.md#matrix-tests-and-the-generated-envelope) | Attribution for the representation criterion and Smith's test. |
| support | [JKPP11](../audits/literature/JKPP11/readme.md) | Related fixed-level norms on operator spaces. |
| support | [JSY22](../audits/literature/JSY22/Yin_U001.md#ordinary-seminorms) | Affine convention for multiplicative seminorms. |

### Decision reviewed-polar-balls-and-probes

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:56 |
| status | proved |
| reason | I accept the representation, intrinsic probe identification, all finite-level counterexamples and the radius variant. The normalized functional and extension argument has the additional classical comparison indicated below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polar recognition, concrete realization, natural probes, norm recovery, level obstruction and ultrametric specialization. |
| argument | [Argument](#argument) | Arc lifting, repeated column estimates, normalized restrictions, matrix compression, separating models and subgroup tests. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character duality, translations, separation of subgroups and unital maps. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central maps, real slopes and the order-unit domination argument. |
| support | [C1258 v2](Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations) | Matrix-normed convention, with the additional Hilbert norm conditions imposed separately here. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hahn–Banach domination and extension and elementary Hilbert space facts. |
| support | [BRS90](../audits/literature/BRS90/readme.md) | Attribution for the unital representation theorem, proved directly. |
| support | [Pau02](../audits/literature/Pau02/readme.md#matrix-tests-and-the-generated-envelope) | Attribution for the representation criterion and Smith's test. |
| support | [JKPP11](../audits/literature/JKPP11/readme.md) | Related fixed-level norms on operator spaces. |
| support | [JSY22](../audits/literature/JSY22/Yin_U001.md#ordinary-seminorms) | Affine convention for multiplicative seminorms. |
| support | [Pau02 Chapter 6](../audits/literature/Pau02/readme.md#yin) | Printed pp. 73–75, especially Theorems 6.3–6.4 and the paragraph following Theorem 6.4, for normalized functionals and extension to matrices in formulas (4) and (7). |
| review | [R2321](../audits/reviews/Yin_R_A2321_v1.md#finding) | Full independent check of polarity, sharp norm realization, normalized matrix maps, failure of fixed truncation, necessity examples and ultrametric data. |
