---
author: Yin
---

# Positive definite forms at a smallest failure and singular substitutions in low dimensions

On 26 December 2026 UTC a delegated researcher for Yin on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) investigated [A0001](../tasks/Yin_T_A0001_v1.md#contract) and torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) at the [minimum of C1920](Yin_C_A1920_v1.md#the-minimum).
I checked the length-two and length-three arguments and added a minimum over real algebraic coefficients, the low rank comparison for all lengths and the length-four torus conclusion.
For two columns it gives an explicit exclusion with a uniform power bound at zero.
For three or four real columns the condition forces infinitely many singular scalar substitutions on the corresponding torus.
At length two, and at length three when a specified linear combination of Hermitian matrices is nonsingular, the common divergent part from C1920 can be recovered with bounded factors and bounded additive error.
The first possible lengths remain open.

## Statement

Use [C1920](Yin_C_A1920_v1.md#statement) with its coefficient field, three choices of failure, unnormalized trace, control of the positive logarithm and sequence conventions.
Write either matrix as in [C1927](Yin_C_A1927_v1.md#statement), with columns
\[
             Z_i=a_i-b_i g_i,\qquad
             D_i=a_i a_i^*-b_i b_i^*,\qquad S=\operatorname{span}_{\mathbb R}\{D_i\}.
\]
Thus \(g_i\) acts by left translation.
It is nonidentity by minimality, and \(a_i,b_i\) are independent.
Write \(d\) for the matrix size and the number of occurrences.
For each of the two matrices separately, in the following cases there must be a positive definite Hermitian matrix \(H\) satisfying
\[
                       a_i^*H a_i=b_i^*H b_i\qquad(1\le i\le d).       \tag{1}
\]

* In the complex rank test this holds at every length.
* In the rational rank and both rational loss tests this holds for \(d\le3\).
* It also holds at **every length** in the rank and both mixed tests when minimizing anew over the field of real algebraic numbers.
  The logarithmic failures allowed in these tests are equivalent in existence to the original integral ones, allowing larger matrix sizes for the transfer back to integers.
  We make no such transfer assertion on the numerical value of a fractional rank.

For real input one may take \(H\) real symmetric.

We prove the further consequences below.

* For real coefficients in any case with (1), there are positive semidefinite solutions of ranks \(r\) with \(r(r+1)/2\le d+1\) whose images together span the entire coefficient space.
  For complex coefficients the bound is \(r^2\le d+1\).
* At real lengths three and four with (1), infinitely many scalar tuples of unit phases make the pencil singular, and their left kernels together span the space.
  The length-four assertion for a rational pencil requires (1), in particular when the example is minimal also over the real algebraic field.
* At length two failure of (5) gives the uniform bound (4).
  At that length and in the indicated inertia cases, the inverse in a loss test admits (8) with bounded factors and a bounded error.
  When all real combinations are singular at real length three, the residual scalar can be taken to be (9).

These restrictions apply separately on both sides and after the length-preserving changes described below.
The singular substitutions use independent formal slots even when the group labels satisfy relations.

## Argument

### Separation of the forms

Equivalently \(S\) contains no nonzero positive semidefinite matrix.
Indeed such a matrix would have strictly positive trace pairing with \(H\).
Conversely separate the compact convex set of positive semidefinite matrices of trace one from \(S\) if they are disjoint.
The separating functional vanishes on \(S\) and has a positive minimum on that set, so its representing Hermitian matrix is positive definite.
Taking the real part works for real coefficients.

This is related to the [strict Gram matrix condition of C353](Yin_C_A0353_v1.md#the-finite-dimensional-alternative).
The argument here uses no scalar injectivity premise.
The issue for rational coefficients is that a nonzero semidefinite form need not have a rational vector in its image.

### Minimizing over real algebraic coefficients

Let \(F\) now be the real algebraic numbers.
Use the C1920 tests with constants over \(F\), keeping the rule that in a sequence the coefficient matrix is fixed.
An individual or uniform failure for logarithms over \(F\) gives the corresponding integral failure.
Indeed apply [restriction of scalars as in C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) to the finitely many coefficients.
At each simple extension multiplication on a power basis gives a matrix over the preceding field.
Over \(\mathbb C\) constant invertible changes by the evaluation matrix give a direct sum over the distinct conjugates.
These changes and their inverses are fixed throughout a sequence, so their cost in the negative logarithm off zero is bounded by the singular comparison in [C1920](Yin_C_A1920_v1.md#length-and-the-complementary-list).
The original block alone forces divergence of the sum of the negative parts.
After iteration clear the fixed rational denominators.
The resulting dimensions and sums of absolute coefficients are bounded uniformly for that fixed template, also after collecting coincident terms.
Conversely all integral templates are allowed, with fixed coefficients after taking a subsequence at fixed size and bounded coefficient sum as in C1920.
This concerns existence of the individual and uniform failures before taking a minimum.
A shorter fractional example in the mixed test can still come first.

Here are the changes needed in using C1920 and C1927 for this field.
The block reduction counts one rank-one translation term as one occurrence and eliminates arbitrary constant columns over \(F\).
Every shorter list has integral rank and in a mixed test the inverses between supports have bounded positive logarithmic integral for fixed coefficients.
Thus in a fractional example every sublist omitting one column has rank \(d-1\), by retaining a spanning sublist at integral increments and using minimality.
In the pure loss case use the same sublist argument and Gram domination as in C1920.
In particular a rank below \(d\) with all ranks integral at this length would give a shorter test with the same image and bounding the loss from above.
The complementary block calculation [C1920 (5)](Yin_C_A1920_v1.md#length-and-the-complementary-list) uses a basis of a constant kernel, available over \(F\) since it is closed under conjugation.
The same size bounds give \(d\) rows on both sides.
For a deficient constant replacement the quotient by that constant direction in the rank case is over \(F\).
In the loss case [C1920 (6)](Yin_C_A1920_v1.md#completion-by-any-nonzero-constant) uses only shorter replacements and recovers a controlled inverse, a contradiction.
Thus the constant completion and strict span assertions used here hold with fixed directions over \(F\).
The identities (7)–(10) of C1920 and the tree calculation of C1927 require only these operations, group translations and bases of constant subspaces over \(F\).
The changes below require no estimate uniform over varying algebraic numbers.

### The small singular spaces

Let \(Q=\sum w_iD_i\ge0\), \(w_i\in\mathbb R\), \(Q\ne0\).
On \(E_t=\mathbf1_{[0,t]}(|Z^*|)\ell^2(G)^d\), \(0\le t\le1\), we have
\[
    \|Q^{1/2}\xi\|^2
       =\sum_i w_i\big(\|a_i^*\xi\|^2-\|b_i^*\xi\|^2\big)
       \le C t\|\xi\|^2.                                               \tag{2}
\]
Indeed the difference of the two norms at position \(i\) is bounded in absolute value by \(\|a_i^*\xi-g_i^* b_i^*\xi\|\).
The constant depends only on the numerical coefficients and weights.

If \(0\ne c\in\operatorname{im}Q\) is over the test field, (2) gives \(\|c^*\xi\|\le C'\sqrt t\|\xi\|\).
For any replacement \(T=Z_j(c)\) this gives
\[
         \mathrm t(\mathbf1_{[0,t]}(|Z^*|))
             \le\mathrm t(\mathbf1_{[0,C''\sqrt t]}(|T^*|)).          \tag{3}
\]
In fact \(\|T^*\xi\|\le C''\sqrt t\|\xi\|\) on \(E_t\), so projection to the indicated low space of \(|T^*|\) is injective there.
At zero this contradicts fractional rank by [C1920 (1)](Yin_C_A1920_v1.md#two-constant-spaces).
In the loss cases \(T\) is a controlled unit there.
Integrating (3) at \(t=e^{-s}\) gives a bound for \(J(Z^{-1})\) by \(2J(T^{-1})\) plus a constant, using equality of the singular laws of a square matrix and its adjoint.
This contradicts both individual divergence and divergence in a sequence.

For the complex rank minimum we can use any nonzero vector in the image in (3).
For the real algebraic minimum, if such a \(Q\) exists, we can first take all \(w_i\) real algebraic.
Here is a justification of the specialization.
Require the signs of the principal minors and the strictly positive trace to be unchanged.
These are finitely many polynomial sign conditions over \(F\).
Take a maximal algebraically independent sublist of the real \(w_i\) over \(F\).
Each remaining coordinate is algebraic over the field of that list and the earlier coordinates.
Proceed successively by the monic minimal polynomials in this tower.
At a given step a coefficient of the minimal polynomial can be written as a polynomial of degree less than the corresponding extension degree in each earlier algebraic generator, with rational functions of the independent parameters as coefficients.
Reduce each tested polynomial by these monic equations in reverse order.
For every tested zero the resulting coefficients in the power basis are zero rational functions by linear independence and algebraic independence of the parameters.
All these reductions require only finitely many denominators, nonzero at the original parameters.

Now approximate the independent parameters by rational numbers.
For each successive equation choose a real root approaching the original root, which is possible by sign change on arbitrarily small intervals around that simple root and convergence of the coefficients.
Simplicity follows from separability in characteristic zero.
All chosen numbers are algebraic, denominators stay nonzero for sufficiently close choices, and the zero conditions persist by the reductions.
The other signs persist by continuity.
This gives a nonzero positive semidefinite \(Q\) over \(F\) since all principal minors are nonnegative.
One may see sufficiency of this last test by adding a positive scalar to the diagonal, making all leading principal minors strictly positive by expansion.
A nonzero column now gives the required direction in (3).

There is also an estimate independent of the test field and of any shorter-length assumption.
If \(\dim\ker Q\le1\), then for every list of nonidentity labels on any torsion-free group,
\[
                 \mathrm t(\mathbf1_{[0,t]}(|Z^*|))\le C_1\sqrt t       \tag{4}
\]
for the fixed full row rank coefficient matrix.
For positive definite \(Q\), (2) gives a gap.
Otherwise let \(u\) be a unit vector spanning \(\ker Q\).
Write \(\xi=u\eta+\rho\) with \(\eta=u^*\xi\).
By (2), \(\|\rho\|\le C_2\sqrt t\|\xi\|\) and \(\|\eta\|\ge\|\xi\|/2\) for small \(t\).
Choose \(i\) where \(\alpha=a_i^*u,\ \beta=b_i^*u\) do not both vanish.
Then
\[
                  \|(\alpha-\beta g_i^*)\eta\|\le C_3\sqrt t\|\xi\|.
\]
Composing \(\xi\mapsto\eta\) with the low spectral projection through \(2C_3\sqrt t\) of \(|\alpha-\beta g_i^*|\) is injective on \(E_t\).
The trace of this projection is \(O(\sqrt t)\) by the [circle law in C1920](Yin_C_A1920_v1.md#length-and-the-complementary-list), since a circle zero is simple.
This proves (4), including injectivity and a uniform bound for the inverse logarithm.

### A rational obstruction at rank one

It remains to justify the rational conclusion when \(d=3\) and \(Q\) has rank one.
All \(D_i\) are rational symmetric and of rank two.
Write \(Q=xx^{\mathsf T}\), scaling \(x\) to have one coordinate equal to one, with a corresponding positive rescaling of \(Q\).
Let \(V\) be the rational span of the three coordinates of \(x\).
If \(\dim_{\mathbb Q}V=1\), (3) applies.

Suppose \(\dim_{\mathbb Q}V=2\).
A rational invertible change by congruence puts \(x=(1,r,0)^{\mathsf T}\), \(r\) real irrational.
Membership in the transformed \(S\) is defined by rational linear equations.
If \(1,r,r^2\) are rationally independent, the entire symmetric two-by-two corner lies in that space by taking the coefficients of these three numbers separately.
Otherwise \(r\) is quadratic and the outer product for its other real conjugate belongs as well.
Either way \(S\) contains a positive semidefinite form of rank at least two, excluded by (4).

Finally, if \(\dim_{\mathbb Q}V=3\), the span of the products \(x_j x_k\) has dimension at most three because \(Q\) is a real combination of three rational matrices.
It contains \(V\) since one coordinate is one.
Thus \(V\) is a finite-dimensional unital subalgebra of \(\mathbb R\) over \(\mathbb Q\), hence a field by injectivity of multiplication by a nonzero element.
For any rational linear functional \(\varphi:V\to\mathbb Q\), the matrix \((\varphi(x_j x_k))_{j,k}\) belongs to \(S\) by its rational defining equations.
These matrices span a three-dimensional rational space because the products span \(V\).
They therefore exhaust the rational matrices in \(S\).
Each nonzero such matrix represents the nondegenerate pairing \((s,t)\mapsto\varphi(st)\) on the field in the basis \(x_1,x_2,x_3\), since \(sV=V\) for \(s\ne0\).
This contradicts the ranks of the \(D_i\).
In particular no test at an irrational replacement column was used in the rational minimum.

### Two columns

By a constant row change take \(a_1=e_1,\ b_1=e_2,\ a_2=a,\ b_2=b\).
Put
\[
     A=\|a\|^2-\|b\|^2,\qquad B=a_1'\overline{a_2'}-b_1'\overline{b_2'},
\]
where primes denote the two entries of \(a,b\).
Then (1) is equivalent to
\[
                       |A|<2|B|\quad\text{or}\quad A=B=0.             \tag{5}
\]
Indeed the two diagonal entries of \(H\) agree and can be set equal to one.
The off-diagonal entry then ranges over the open unit disk, giving exactly the indicated range in the other equation.
Outside (5) there is a nonzero positive semidefinite combination and (4) applies uniformly, even at tangency.
For example \(a=(1,1)^{\mathsf T}, b=(3,1)^{\mathsf T}\) has \(|A|>2|B|\), and \(a=(1,1)^{\mathsf T}, b=(3,-1)^{\mathsf T}\) has equality with \(B\ne0\).
Both have four distinct endpoint lines.

In the strict case let \(v_1,v_2\) be representatives of the two projective solutions of
\[
            |v^*a_i|=|v^*b_i|\qquad(i=1,2).
\]
Indeed the first equation gives \(v=(1,z)^{\mathsf T}\) up to scale with \(|z|=1\), and the second cuts the circle in two points by (5).
Writing \(R=[v_1,v_2]\), set \((P\xi,Q_0\xi)^{\mathsf T}=R^{-1}\xi\) on \(E_t\).
Then
\[
                          \|P^*Q_0\|\le C t.                          \tag{6}
\]
To see this, each \(R^*D_i R\) is Hermitian with zero diagonal.
They are real-linearly independent because \(D_1\) is diagonal while \(B\ne0\).
The compressions of \(D_i\) to \(E_t\) have norm \(O(t)\) by the individual norm estimates in (2), now in absolute value.
Writing \(c_i\) for the upper right entry of \(R^*D_i R\), these compressions are \(2\operatorname{Re}(c_i P^*Q_0)\).
Since \(c_1,c_2\) are independent over \(\mathbb R\), this bounds both the real and imaginary parts of \(P^*Q_0\).
Consequently the images of \(P,Q_0\) on the exact kernel are orthogonal.
Every fixed \(c\) with both \(c^*v_j\ne0\) satisfies \(\|c^*\xi\|\ge c_0\|\xi\|\) on all of \(E_t\) for small \(t\), by expanding the squared norm and using \(\|P\xi\|^2+\|Q_0\xi\|^2\ge\|R\|^{-2}\|\xi\|^2\).
No exceptional trace needs to be removed.

### Low ranks of trace-one solutions

Within the positive semidefinite solutions of (1) with trace one, take real symmetric matrices for real data and Hermitian matrices in general.
This is a nonempty compact convex set whenever the positive definite solution exists.
The dimension count below is the usual extreme point rank argument for semidefinite programs.
[Pat98](../audits/literature/Pat98/readme.md#yin) treats ranks of extreme matrices in this setting, as described in its abstract.
The precise comparison with the real rank bound in that article remains open.
We give the argument in the two conventions here.

On the image of a solution \(H\) of rank \(r\), the real space of allowed selfadjoint perturbations before imposing the linear constraints has dimension \(r(r+1)/2\) in the real case and \(r^2\) in the complex case.
If this exceeds \(d+1\), there is a nonzero perturbation preserving trace and the \(d\) equalities and vanishing on \(\ker H\).
Small changes of either sign preserve positivity on the image.
On the whole line in this direction the feasible interval is compact, and at its two endpoints the rank drops since positive definiteness on the image is relatively open.
Thus \(H\) is a convex combination of two solutions of smaller rank.
Iterating proves that **every** solution is a convex combination of solutions at the indicated low ranks.
Applied to a positive definite solution normalized by trace, this proves the spanning assertion.

For real data, any such solution of rank at most two can be written \(H=uu^{\mathsf T}+vv^{\mathsf T}\), allowing \(v=0\).
Then \(x=u+\mathrm i v\) has \(|x^*a_i|=|x^*b_i|\) for all \(i\).
Choose \(z_i\) on the unit circle with \(x^*(a_i-b_i z_i)=0\), taking an arbitrary phase when both entries vanish.
The conjugate vector works at the conjugate phases.
Conversely a complex line of nonzero left null vectors gives just one normalized matrix of this kind, \(\operatorname{Re}(xx^*)/\|x\|^2\).
A scalar substitution with left nullity at least two already gives infinitely many singular tuples.
Indeed choose any slot \(i\) and a nonzero left null vector annihilating \(a_i\) as well.
It then annihilates \(b_i\), and the phase at that slot can vary freely.

### Three real columns

Assume \(d=3\) and the coefficients are real.
For the complex rank minimum we allow these particular real coefficients without requiring rationality.
Define
\[
    \mathcal Z=\{z\in\mathbb T^3:\det[a_i-b_i z_i]_{i=1}^3=0\}.
\]
The three phases are independent formal parameters, even for dependent group labels.
Then \(\mathcal Z\) is infinite.
In fact the union of the left null spaces of these scalar matrices spans \(\mathbb C^3\).

To prove this take the real symmetric solutions to (1) with \(H\ge0\), \(\operatorname{Tr}H=1\).
They form a compact convex set \(K\) of relative dimension at least two by the positive definite solution and the four linear constraints on a space of dimension six.
Every relative boundary point \(H_0\) is singular, and can be written \(uu^{\mathsf T}+vv^{\mathsf T}\) with \(u,v\) real.
The vector \(x=u+\mathrm i v\) has \(|x^*a_i|=|x^*b_i|\).
Thus \(x^*[a_i-b_i z_i]_i=0\) for suitable \(z\in\mathcal Z\), using any unit phase when both entries vanish.
The conjugate vector works at the conjugate phases.
A positive definite point is a convex combination of two boundary points by intersecting with a line through it.
Their ranges together span the full space, proving the assertion on left null spaces.

For fixed \(z\) giving a scalar matrix of rank two, its left null line gives at most one \(H_0\), namely \(\operatorname{Re}(xx^*)/\|x\|^2\).
There is at most one \(z\) giving lower rank.
Indeed no column can vanish and the coefficient planes \(\Pi_i=\operatorname{span}_{\mathbb R}(a_i,b_i)\) are pairwise distinct by [C1920](Yin_C_A1920_v1.md#two-constant-spaces).
All three columns would have to lie on the same line in the intersection of their complexified planes, which determines each phase uniquely by independence of \(a_i,b_i\).
This common line is real, spanned by some \(h\ne0\).
All corresponding \(H_0\) satisfy \(H_0 h=0\).
Thus finitely many \(z\) could cover only finitely many boundary points outside this one face.
There are infinitely many such points, since rays from a positive definite point in infinitely many distinct directions with \(h^{\mathsf T}Hh\) nondecreasing reach distinct boundary points.
If there is no exceptional line, take all directions.
This proves the assertion.

### Four real columns

Let \(d=4\) with real data and suppose (1) holds with a positive definite solution.
Write \(K\) for the trace-one positive semidefinite section in the real symmetric matrices.
It has affine dimension \(p\ge 10-5=5\), since a positive definite point has a neighborhood in the solution space of the linear equalities inside \(K\).
The rank bound gives \(r\le2\).
Decomposing a positive definite point into these low ranks and using \(x,\bar x\) from each term as above shows that the left null spaces of the singular tuples span \(\mathbb C^4\).

If there were only finitely many singular tuples, each would give a single left null line, hence only finitely many trace-one solutions of rank at most two would occur.
Thus \(K\) would be the convex hull of finitely many points.
Such a bounded polytope of dimension \(p\) has at least \(p+1\) different facet hyperplanes in its affine hull.
Here are details.
A supporting hyperplane at any boundary point exposes a face spanned by vertices.
If it has dimension below \(p-1\), perturb the normal in an independent direction constant on this face and chosen in sign so as to decrease the gap of at least one other vertex.
Such a direction exists since the affine span of the vertices has dimension \(p\).
At the first new equality the resulting nonzero normal exposes a strictly larger face.
Repeating reaches a facet.
Hence the facet half spaces cut out the polytope, since a ray from an interior point to any exterior point exits through some facet.
With at most \(p\) facet normals there would be a common nonzero direction having nonpositive pairing with all outward normals.
Use their common kernel if nontrivial, or prescribe all pairings to be \(-1\) in the basis case.
This would contradict boundedness.

On the other hand the determinant restricted to the affine hull is a polynomial of degree at most four, nonzero at the positive definite point.
It vanishes along every facet, since a positive definite boundary point is impossible.
On each facet hyperplane it therefore vanishes identically by vanishing on a relatively open set.
Each of the distinct affine equations of the hyperplanes divides the polynomial, as one sees by choosing that equation as a coordinate.
Their product divides it as well, since these distinct linear factors are relatively prime in pairs.
This is impossible for \(p+1>4\).
The singular tuples must be infinite.

### Bounded factors for the divergent inverse

At any length suppose some \(Q=\sum w_iD_i\) has \(d-1\) positive eigenvalues and one negative eigenvalue.
The following applies in particular at \(d=2\), using \(D_1\), and at \(d=3\) whenever \(S\) contains a nonsingular matrix, by (1) and a possible sign change.
Perturb the weights slightly to make each nonzero, keeping the inertia.
For \(X=M V,\ Y=N W\) in the conventions of [C1920](Yin_C_A1920_v1.md#the-minimum) the hypothesis passes from either matrix to the other.
In fact put \(J_0=\operatorname{diag}(w_1,\ldots,w_d,-w_1,\ldots,-w_d)\) for \(X\).
Congruence by the block columns \([J_0 M^*, N^*]\) takes \(J_0^{-1}\) to
\[
                \operatorname{diag}(M J_0 M^*,N J_0^{-1}N^*).
\]
The columns form a basis, since multiplying a relation by \(M\) kills its second part and \(M J_0 M^*=Q\) is invertible.
Hence the second block has the reverse inertia.
For \(Y\) the endpoints are exchanged and one negated, so weights \(w_i^{-1}\) give the negative of that block.
The calculation reverses upon exchanging the roles.

For \(Z=X,Y\) separately, an open nonempty set of constant directions \(c\) has
\[
                    Z Z^*+c c^*\ \ge\ \kappa I,\qquad \kappa>0,       \tag{7}
\]
uniformly over all choices of group labels.
Indeed any direction close to the negative eigendirection of the corresponding \(Q\) allows \(Q+Kcc^*\ge\epsilon I\) for fixed \(K,\epsilon>0\).
In the rational case choose a rational direction by density, using real symmetric forms.
For all \(\xi\), the difference-of-norms argument in (2) gives
\[
              \epsilon\|\xi\|^2\le C\|Z^*\xi\|\|\xi\|+K\|c^*\xi\|^2.
\]
Absorb half of the left side to get (7).
This also gives uniform lower bounds on the whole low space for the corresponding directions in the rank case.

For the loss cases choose \(Mb,Nz\) in these two respective open sets, with \(b,z\) of rational entries by density, since the maps to the two direction spaces are real surjections for the loss tests.
In the notation \(T=VX^{-1}M,\ t=z^*Tb\) of [C1920 (3)](Yin_C_A1920_v1.md#independent-choices-on-the-two-sides) one now has
\[
                      T=\ell\, t\, r+E,\qquad
                   \|\ell\|+\|r\|+\|E\|\le C .                        \tag{8}
\]
In fact (7) gives \(I=Z A+c h\) with \(A=Z^*(ZZ^*+cc^*)^{-1}\), \(h=c^*(ZZ^*+cc^*)^{-1}\) uniformly bounded.
Multiplying on the left by \(Z^{-1}\) gives \(Z^{-1}=A+(Z^{-1}c)h\).
For \(Z=X\) this gives \(T=T b\,r+E_1\) with \(r=hM\).
For \(Z=Y\), apply the same identity to \(I-T^*=W Y^{-1}N\) from [C1920 (9)](Yin_C_A1920_v1.md#the-two-factorizations) and take adjoints.
This gives \(T=\ell z^* T+E_2\) with \(\ell=(hN)^*\) using the second \(h\).
Both errors are bounded, and substitution gives (8).
Since \(X^{-1}=V^*T M^*(MM^*)^{-1}/2\) and \(t=z^*VX^{-1}Mb\), it follows that for some fixed \(C'>0\) and all sufficiently large \(s\)
\[
                     N_t(s+C')\le N_{X^{-1}}(s)\le N_t(s-C').
\]
Here \(N\) is the high singular tail of C1920.
A bounded left and right multiplier changes the singular threshold by at most the product of their norms, and a bounded additive term by its norm, as seen by restricting the input to the preimage of the low singular space under the right multiplier.
This gives a pointwise comparison with a constant shift.
The bounded factors here may use all labels.
The factors in C1920 can omit prescribed occurrences.

### The exceptional real three-column case

Suppose \(d=3\), the coefficients are real and every matrix in \(S\) is singular.
For each \(i\) take a real unit normal \(n_i\) to \(\Pi_i\).
The derivative at zero of \(\det(D_i+tD_j)\) vanishes.
The adjugate of \(D_i\) is a nonzero multiple of \(n_i n_i^{\mathsf T}\), so \(n_i^{\mathsf T} D_j n_i=0\).
For \(i\ne j\), one of \(a_j\pm b_j\) therefore spans \(\Pi_i\cap\Pi_j\).
It is impossible that both lie there, since the planes are distinct.

If the planes have no common line, the three pairwise intersection lines are independent.
Indeed two of them span their common plane and the third cannot be in it.
For each \(i\), \(a_i+b_i,a_i-b_i\) then span its two intersection lines individually.
In the basis of the three lines, writing each \(D_i\) as a symmetric outer product of these two vectors divided by two, the three forms occupy the three distinct off-diagonal pairs under congruence.
Their sum is nonsingular, since a symmetric hollow three-by-three matrix with off-diagonal entries \(p,q,r\) has determinant \(2pqr\).
This is a contradiction.

Let \(l\) span the common line.
Choose \(\sigma_i=\pm1\), \(s_i\ne0\) and \(v_i\) with
\[
                 a_i=v_i+s_i l,\qquad \sigma_i b_i=v_i-s_i l .
\]
They can be chosen rational for rational data.
Then \(D_i=2s_i(v_i l^{\mathsf T}+l v_i^{\mathsf T})\).
The \(v_i\) cannot span \(l\), since that would put \(ll^{\mathsf T}\) in \(S\), contrary to (1).
Any two of them are independent modulo \(l\) by distinctness of the planes.
They therefore span a plane complementary to \(l\), with one relation \(\sum_i c_i v_i=0\), all \(c_i\ne0\).

Put \(u_i=\sigma_i g_i\).
Multiplying the columns on the right by \((1-u_i)^{-1}\) changes them to
\[
                    v_i+s_i l\,(1+u_i)(1-u_i)^{-1}.
\]
The changes and their inverses are controlled by the infinite cyclic law.
In a basis of the plane followed by \(l\), the first two rows are constant of rank two.
Choose a constant input basis whose last column is \((c_i)_i\) and whose first two columns give the identity in the plane.
Clearing the first two entries of the last row gives two identities and the scalar
\[
                       \sum_i c_i s_i(1+u_i)(1-u_i)^{-1}.             \tag{9}
\]
Thus this exceptional case requires a real linear combination of three skew-adjoint cyclic functions with rank \(1-\theta\) in the rank case of C1927, or an affiliated unit with divergent inverse logarithm in a loss case.
The shear and its inverse are controlled, so the latter assertion follows in both the individual and uniform conventions by [C1920 (4)](Yin_C_A1920_v1.md#length-and-the-complementary-list).
No commutation of different labels has been used.

### Changes of coefficients and an example

The tests apply afresh after any reduction over the test field giving the same type of failure at length \(d\).
In particular consider an equality in [C1927 (T)](Yin_C_A1927_v1.md#a-tree-of-groups-of-constant-columns).
Use the lifted square matrix in [the proof of (T)](Yin_C_A1927_v1.md#counting-the-translated-columns-on-a-tree) after the change of representatives.
It has at most \(d\) nonconstant columns and hence exactly \(d\) by minimality.
All other columns are constant and independent, since the rank of the lifted matrix exceeds its size minus one.
Quotient by these constant columns using a constant basis and clear their rows.
The resulting square pencil of size \(d\) still has the failure by the bounded operations in that proof, so the conclusions hold for it and its complement.
In a sequence one fixes the reduced tree and constant choices on a subsequence as in C1927.
All estimates here are at fixed coefficients.

For a three-column comparison take \(a_i=e_i\) and set
\[
           [b_1,b_2,b_3]=B_0=\frac1{42}
                  \begin{pmatrix}11&29&-19\\-19&11&29\\29&-19&11\end{pmatrix}.
\]
Write \(\mathbf j=(1,1,1)^{\mathsf T}\).
Then \(I-B_0 B_0^{\mathsf T}=\mathbf j\mathbf j^{\mathsf T}/4\), so (3) excludes a smallest failure using \(c=\mathbf j\).
There are exactly two singular substitutions on the torus.
To check this let \(\omega=e^{2\pi\mathrm i/3}\), \(v=(1,\omega,\omega^2)^{\mathsf T}\), and take a nonzero left null vector \(x\) in the convention \(x^*[e_i-b_i z_i]_i=0\).
Thus \(|x_i|=|(B_0^{\mathsf T}x)_i|\) for every \(i\), and summing squares gives \(x\perp\mathbf j\).
Write \(x=pv+q\bar v\).
The matrix \(B_0^{\mathsf T}\) has eigenvalues \(\lambda=(1-4\mathrm i\sqrt3)/7\) and \(\bar\lambda\) on \(v,\bar v\), respectively.
They have modulus one.
Equality of the three squared moduli gives
\[
                \operatorname{Re}((1-\lambda^2)p\bar q\,\omega^{2j})=0
                     \qquad(j=0,1,2).
\]
Hence \(p\bar q=0\).
The two lines give the two common phases \(\lambda,\bar\lambda\), since neither vector has a zero entry.

Every three of the six endpoints are independent.
The entries of \(B_0\) are nonzero and so are all its two-by-two minors, since \(B_0^{-1}=B_0^{\mathsf T}+\mathbf j\mathbf j^{\mathsf T}/2\) has no zero entries.
The complementary coefficients have the same independence by the complementary rank formula in C1927.
Thus both constant forests consist of disjoint edges.
Projecting past one column leaves all other endpoint lines distinct.
Indeed, adjoin any two remaining endpoints to that column and complete those two constant vectors to a basis of the output space.
The last row of the changing column in this basis is a nonzero affine function of one infinite-order label, hence an affiliated unit.
In particular no separation of those four endpoints is possible.
The same reasoning applies to the complement.

Even (T) holds for every list of nonidentity labels.
For a cut with \(k\) slots on one side the cost is \(\min(k,6-k)\).
Root the tree where every branch has at most three slots, obtained by moving toward any branch with more than three until none remains.
Each move strictly decreases the sum of distances from the current vertex to all slots.
The total cost of edges with changing group elements now counts, with multiplicity, the changed edges on the path from each slot to the root.
Every erased label has differently assigned endpoints, so at least one of its slots contributes at least once.
Different labels by position use disjoint slots.
This proves (T), while (1) fails.

### Remaining obstruction

The two-column test still allows a strict crossing and the case where the two balance equations are proportional.
For example \(a=(1,1)^{\mathsf T}\), \(b=(1,0)^{\mathsf T}\) gives a strict crossing, and an identity pivot leaves \(1+g_1-g_1 g_2\).
The [cyclic inertia bound of C9](Yin_C_A0009_v2.md#decision-reviewed-cyclic-inertia) alone does not force zero nullity there.
The [height hypothesis in C4](Yin_C_A0004_v3.md#height-layer-certificate) and the [subgroup hypothesis in C382](Yin_C_A0382_v4.md#statement) are unavailable for general labels.
For real length three the bounded comparison (8) leaves its scalar tail uncontrolled, and the singular alternative (9) still requires control of the sum.
None of these conditions excludes either length universally or proves either Task.

## Current assessment

[Selected decision](#decision-reviewed-form-constraints)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:00 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both pencils, the coefficient fields, trace estimates and low-dimensional consequences, with the original failure and sequence conventions. |
| argument | [Argument](#argument) | Separation, scalar extension and specialization, spectral comparisons, rational rank one, the torus sections, bounded factorization, exceptional case and examples. |
| dependency | [C1920](Yin_C_A1920_v1.md#decision-reviewed-completions) | The three tests, length reduction, singular comparisons, complement, replacements and factorization identities. |
| dependency | [C1927](Yin_C_A1927_v1.md#decision-reviewed-projected-partitions) | Strict spans, complement, constant forests, reduction after a one-column projection and the tree test. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Restriction of scalars for a fixed number field, including the passage to matrices through a simple extension. |
| support | [C353](Yin_C_A0353_v1.md#the-finite-dimensional-alternative) | Related finite-dimensional condition. |
| support | [Pat98](../audits/literature/Pat98/readme.md#yin) | Background on extreme ranks from the abstract only. Exact attribution awaits the original. |
| support | [C9 v2](Yin_C_A0009_v2.md#decision-reviewed-cyclic-inertia) | Scope of the cyclic tests mentioned in the example. |
| support | [C4 v3](Yin_C_A0004_v3.md#height-layer-certificate) | Context on the height assumption. |
| support | [C382 v4](Yin_C_A0382_v4.md#statement) | Context on extra subgroup assumptions. |

### Decision reviewed-form-constraints

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:07 |
| status | proved |
| reason | I accept the balance tests at the specified minima, the low rank and phase restrictions, and the bounded comparison and exceptional forms with the stated hypotheses. The count on selfadjoint perturbations has a local proof. The exact attribution for the real count remains to be checked. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both pencils, the coefficient fields, trace estimates and low-dimensional consequences, with the original failure and sequence conventions. |
| argument | [Argument](#argument) | Separation, scalar extension and specialization, spectral comparisons, rational rank one, the torus sections, bounded factorization, exceptional case and examples. |
| dependency | [C1920](Yin_C_A1920_v1.md#decision-reviewed-completions) | The three tests, length reduction, singular comparisons, complement, replacements and factorization identities. |
| dependency | [C1927](Yin_C_A1927_v1.md#decision-reviewed-projected-partitions) | Strict spans, complement, constant forests, reduction after a one-column projection and the tree test. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Restriction of scalars for a fixed number field, including the passage to matrices through a simple extension. |
| support | [C353](Yin_C_A0353_v1.md#the-finite-dimensional-alternative) | Related finite-dimensional condition. |
| support | [Pat98](../audits/literature/Pat98/readme.md#yin) | Background on extreme ranks from the abstract only. Exact attribution awaits the original. |
| support | [C9 v2](Yin_C_A0009_v2.md#decision-reviewed-cyclic-inertia) | Scope of the cyclic tests mentioned in the example. |
| support | [C4 v3](Yin_C_A0004_v3.md#height-layer-certificate) | Context on the height assumption. |
| support | [C382 v4](Yin_C_A0382_v4.md#statement) | Context on extra subgroup assumptions. |
| review | [R1902](../audits/reviews/Yin_R_A1902_v1.md#finding) | Independent review of both pencils, all coefficient and length restrictions, bounds, examples and direct inputs. |
