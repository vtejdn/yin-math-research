---
author: Yin
---

# Independent review of rational spectral growth with commuting diagonals

## Finding

On 2026-12-26T13:47 UTC I independently reviewed for Yin the entire statement and proof of [Yin_C_F0611_v1](../../claims/Yin_C_F0611_v1.md#statement) as submitted in the [candidate decision](../../claims/Yin_C_F0611_v1.md#decision-commuting-candidate).
I worked in an isolated agent context outside proof development.
I received the fixed candidate, its specified dependencies and Task scope, then checked the cited arguments and necessary source statements without consulting development discussions or earlier review conclusions.

**Verdict.** The finite criterion, attainment of the least rational exponent, tail inequality (2), polynomial comparison and dimension obstruction all hold as stated.
I found no gap requiring repair or further review of this version.
The result concerns each admissible decomposition of an exact finite tuple.
The diagonal and moment questions in F0012 motivate the estimate and remain outside this verdict, including any passage to a random limit or prescription at a singular denominator.

### Finite tests

The real dimension of the Hermitian matrices on \(E\) is \(e^2\).
Eliminating a weight along a real dependence preserves the whole Gram matrix, so the weighted rows define an isometry.
For \(u\in U\), the coordinate of \(A_ju\) at each retained site is that site's eigenvalue times the coordinate of \(u\).
Weighting preserves this identity, and compression preserves \(Y_ju\) because \(Y_ju\in E\).
The selected joint values and padding by zero stay in \(\mathcal A\), even if it is disconnected or nonclosed.

The completion in C0591 v2 applies since \(X_jU\subset E\).
I checked its inverse block construction and the dimension constant.
At a size-\(p\) exact point the increasing word spans stabilize by length \((hp)^2\).
Block triangular evaluations realize their site blocks at size at most \(p((hp)^2+1)\).
Expanding the eliminated inverse in at most \(h^2\) basis blocks takes at most \(g^2h^2e\) such copies for the rank-one terms.
They preserve the prescribed columns and rows, and nonvanishing extends from the remaining complex entries to their Hermitian real form.
The preliminary enlargement of the complementary space uses the [fixed-law affine result](../../claims/Yin_C_F0385_v17.md#statement).
An exact point precludes a shrunk subspace, a circular Gaussian upper law excludes the obstruction on noisy blocks, and an invertible noiseless block cannot become skew-symmetric in odd order.

After padding the completion to reach \(s\) sites, the dimension is at most \(\max(Ke,s+p-1)\).
A unitary extending \(J\) identifies the prescribed actions.
The nonzero endpoint determinant allows a perturbation smaller than the strict norm margin at the other endpoint, however large the diagonal values.
The two affine eigenvector equations therefore preserve a nonzero eigenvector, with \(e\le(2g+1)(m+h)\).
For the inverse blocks the \(h\) systems use at most \(h^2\) components besides \(v\).
Uniqueness after completion and preservation of inner products with \(v\) recover the entire compressed inverse at size at most \(N\).

The size bounds are uniform in \(\mathcal A\).
For a given semialgebraic description, the tests use real and imaginary coordinates, the two positive definiteness conditions \(TI\pm Y_j>0\), and the admissible joint values at each site.
Taking the least upper bound of all eigenvalue moduli together with 1 is first-order, even for unattained suprema.
An infinite supremum at a finite threshold already occurs at one of finitely many sizes.
When \(F\) is finite, at each point of its graph at least one nonzero polynomial from a quantifier-free description must vanish, since persistent strict signs would give interior.
Two comparable leading monomials eventually have distinct powers of the ordinate.
The finitely many resulting rational powers give semialgebraic comparison sets, one containing a final interval.
Coefficient specializations that remove terms can be tested first, and raising positive quantities to integer powers clears the rational exponents in the comparison tests.
Monotonicity and \(F\ge1\) extend comparability to \(T\ge1\).
Taking \(T=1+\|Y\|\) gives attainment, and any smaller exponent in (1) would violate the lower comparison.

### Unbounded sets of inverse blocks

Direct sums give real convex combinations through square roots of weights on mutually orthogonal summands.
This works for any allowed joint values, without convexity of \(\mathcal A\).
Unboundedness is possible even with bounded output, for instance \(Q=x_1\) with zero ports and zero drift at nonzero scalars tending to zero.
The scale sets are nested and eventually nonempty by the exact point and \(0\in\mathcal A\).
After their spans stabilize, the spaces of bounded real functionals decrease and stabilize too.
Projection onto \(V\) is bounded at each fixed large scale by testing a basis of \(V\).
The projected images span \(V\), so for \(\dim V>0\) their determinant supremum is positive and finite.
Its graph is semialgebraic with the fixed projection coefficients as real parameters.
Choosing a determinant above half the supremum suffices because every replacement column in Cramer's rule belongs to the projected larger set.
Each coefficient is bounded by \(2D_*(T)/D_*(u)\), hence by a constant times \((T/u)^\beta\) by the same growth argument.

If \(W\in S\ominus V\) were outside \(\overline{B_u}\), strict separation from this closed convex set would produce a functional bounded on both sides by symmetry.
Its representing vector lies in \(V\), giving value zero at \(W\) although the supremum on \(B_u\) is nonnegative.
Thus \(W\) can be approximated within the radius of a ball about zero contained in \(B_u\), supplied by a basis and its negatives.
The approximant and the residual both belong to \(B_u\), giving exact cost at most two.
Grouping signs uses finite convex combinations, with any available matrix for a zero coefficient.
This also covers \(V=0\) by omitting the determinant step and \(S=0\) by taking both coefficients zero.
There are finitely many colors, so all thresholds, powers and costs can be made common.

### Determinants at one replacement

The upper Schur complement of \(Q\) in \(L_z\) is \(I-zD+zCQ^{-1}B\).
For \(d\ne0\), \(x/d,y/d\) are nonnegative and sum to one, so a witness of size at most \(N\) realizes the combination.
For \(d=0\) both coordinates vanish.
Relative to \(X\oplus Z\), the diagonal changes in \(\sigma rr^*\) are \(s vv^*\) and \(d ww^*\).
The upper off-diagonal coefficient is \(\sigma^2\sqrt{|sd|}=\sqrt{sd}\), also for \(a>0\).
The bound \(|sd|\le2|a|\cdot u^2/(2|a|)=u^2\) is uniform.

The inverse of the reference pencil splits across the two summands.
Thus the rectangular determinant identity has no mixed inverse terms and gives
\[
 q(s)=\det(I_h+sM+dM_j(Z,w))=G(x+sc_+,y-sc_-).
\]
In particular \(q(0)=\det Q(Z')/\det Q(Z)\) has modulus at least one.
With \(r_0=|a|/u>1\), interpolation of \(G\) costs at most a constant times \(r_0^{2h(2+\beta)}\) since \(|a|/b=4r_0^2\) and each variable has degree at most \(h\).
This bounds \(|q(s)/q(0)|\) in precisely the direction needed to divide the interpolated numerator by the original denominator at \(s=0\).

For the numerator the same calculation with the two inverse blocks gives a constant times the determinant of an \((m+h)\)-square matrix affine in \(s\).
Both reference matrices are invertible at \(z=0\), hence outside finitely many \(z\).
The interpolation identity with fixed nodes extends polynomially in \(z\) to those exceptions.
Since \(q\) is a nonzero polynomial of degree at most \(h\), a small perturbation of equally spaced interior nodes avoids its roots while maintaining the required separation.
The distances from \(a\) to the nodes are at most \(2|a|\).
Consequently extrapolation costs at most a constant times \(r_0^{m+h}\).
No lower bound at the nodes beyond exactness is used.

### Comparison and iteration

On the comparison segment the coefficient of \(t\) has rank at most the pencil order times \(\ell\), by subadditivity over the tensor terms.
Multilinearity therefore yields the two degree bounds \((m+h)\ell\) and \(h\ell\).
On the larger disk each exact quotient has modulus between \(2^{-mn}\) and \((3/2)^{mn}\).
These size-dependent bounds suffice for cancellation and nonvanishing at fixed size.
At each denominator root on the segment the numerator derivatives of lower order than its multiplicity vanish throughout the disk and hence identically in \(z\).
After cancellation the integral of the logarithmic derivative is holomorphic, and its imaginary part is controlled by the continuous argument changes of the remaining linear factors.
This gives \(b=\pi(m+2h)\ell\) without any dimension factor.
For \(b>0\) the disk map in the proof vanishes at zero and Schwarz's lemma gives \(|g|\le |2b+\mathrm i g|/2\) on the half disk, hence \(|g|\le2b\).
For \(\ell=0\) the endpoints agree.

An exact comparison \(X^0\) with \(\|X^0-A\|\le u\) can be fixed before choosing \(z\) because the nonzero determinant polynomial cannot vanish on an open real cube.
At each step the earlier couplings in the same color annihilate the next main vector.
The row of couplings has squared norm at most \(u^2\) since the auxiliary domains are distinct and the main ranges in each color are orthogonal.
Overlaps between colors do not enter the maximum norm.
This gives the strict bound \(\max(|a_i|,3u/2)+u<3|a_i|\) before each replacement and \(5u/2\) at the end.
The commuting parts agree with those of the direct sum comparison, and each processed pair contributes rank at most two in one color.
Applying (7) thus costs at most \(4\pi(m+2h)k\) in the logarithm.

Successive substitution in (4) avoids division by an intermediate characteristic determinant that might vanish.
The auxiliary factors cancel because their perturbation norms are at most \(3u/2\), so (1) keeps them nonzero on the circle.
The remaining inequality involves two fixed polynomials in \(z\), with no measurable selection required.
The mean of \(\log|1-z\lambda|\) there is \(\log^+(|z||\lambda|)\), including the integrable logarithmic singularity at equality.
The comparison mean is zero.
For \(u=2u_0v\), each removed eigenvalue contributes \(\log(|a_i|/u)+\log(2u_0)\) at threshold \(v\).
Thus one may take \(C_1=4C(8u_0)^\gamma\) and \(C_2=\max(1,C_6,C_{10}/\log 2)\).
These constants use only the fixed realization and joint set, since the functions \(F,\mathcal K_j\) are defined over all sizes independently of the witness size \(p\).
If \(k=0\), \(X^0=X\) already gives zero circular mean.
If \(\gamma=0\), (1) alone bounds every eigenvalue by \(C\).

### Examples and source scope

For matrix polynomials the [ordered word chains](../../claims/Yin_C_F0385_v15.md#linearization) have a unit triangular pivot and realize each required Schur complement.
In the unrestricted case (1) bounds all characteristic coefficients along each one-letter rank-one line by the elementary symmetric polynomial bounds at that size.
Constancy on these lines gives constancy on all tuples, consistent with [invariance in all directions](../../claims/Yin_C_F0520_v1.md#invisible).
Conversely the eigenvalues at zero repeated over the sites give exponent zero.
For the contraction example, the positive term is \((x_2x_1)^*(x_2x_1)\), and the top inverse block of the word pencil realizes the inverse of its Schur complement.
For any fixed \(z\ne0\) the scalar numerator and denominator differ by \(z\), so the reduced denominator at \(t=1\) is indeed \(1+M^2\) after normalization.

On the grid the row and column spans intersect in the constants.
Each projection moves its vector by at most \(3T/M\), so the change of the inner product is at most \(6T/M<1/r\).
The \(r^2\) joint projections are nonzero and mutually orthogonal.
Already the specified actions on a space of dimension \(2r-1\) force this lower bound, which leaves open methods retaining fewer data.

I verified the attribution to Bayer and Teichmann, Corollary 2 on p. 3 of the author copy, for the \(e^2\) real integrable coordinates on a finite counting space.
The finite proof supplies this step directly.
I accept Coste's Theorems 1.9 and 2.6 in the October 2002 text for real polynomial elimination and first-order definability with parameters, at printed pp. 11–12 and 28.
I found no unresolved source issue for these uses.
I checked the cited statements and their applicability without re-auditing the external proofs or the underlying fixed-law random matrix theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0611_v1.md#statement) | All admissible commuting parts, finite criterion, least exponent, (1)–(2) with multiplicities and polynomial comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0611_v1.md#argument) | Whole proof, including weighted compression, exact completion, semialgebraic tests and all subsequent sections. |
| [Finding](#finding) | [Two scales](../../claims/Yin_C_F0611_v1.md#responses) | Scalar example, inverse systems, convexity, bounded functionals, exact representation and uniform cost in (3). |
| [Finding](#finding) | [One replacement](../../claims/Yin_C_F0611_v1.md#step) | Choice of auxiliary block, signs, denominator ratio, numerator degree, nodes and (4)–(6). |
| [Finding](#finding) | [Bounded comparison](../../claims/Yin_C_F0611_v1.md#comparison) | Rank and degree, cancellation, argument control and disk estimate (7). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0611_v1.md#iteration) | Successive spaces, norm and rank bounds, auxiliary cancellation, (8) and averaging at all thresholds. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0611_v1.md#obstruction) | Dimension bound under the stated isometry and two families of prescribed actions. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Diagonal truncation as motivation only. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Realizations in selfadjoint letters and eigenvalue convention. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Disk moment question as motivation only. |
| [Finding](#finding) | [Bounded inputs](../../claims/Yin_C_F0593_v1.md#statement) | Comparison with bounded exact inputs in its spectral criterion. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0591_v2.md#statement) | Dimensions, nonempty exact domain, witness and constant \(K\). |
| [Finding](#finding) | [Matrix word chains](../../claims/Yin_C_F0394_v1.md#planar) | Everywhere exact finite realization and the inverse block example. |
| [Finding](#finding) | [Invisible directions](../../claims/Yin_C_F0575_v1.md#weak) | Comparison with removal of all inputs when the characteristic polynomial is invariant. |
| [Finding](#finding) | [Bayer and Teichmann](../../literature/pdf/BT06--author.pdf#page=3) | Corollary 2, attribution for weighted selection under finite counting measure. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_F0591_v2.md#completion) | Exact Hermitian completion with preserved columns, prescribed subspaces and dimension cost. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_F0591_v2.md#growth) | Eigenvector equations and finite monomial comparisons for the two suprema. |
| [Finding](#finding) | [Real field](../literature/Cos00/readme.md#ordered-real-field) | First-order definitions with real parameters for the graphs and bounds. |
| [Finding](#finding) | [Elimination](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Finite polynomial tests with coefficients as parameters. |
| [Finding](#finding) | [Determinants](../../claims/Yin_C_F0591_v2.md#ratio) | Schur sign and rectangular determinant identity. |
| [Finding](#finding) | [Argument estimate](../../claims/Yin_C_F0588_v1.md#strip) | Continuous argument along a real segment and the half-radius bound. |
| [Finding](#finding) | [Circular means](../../claims/Yin_C_F0591_v2.md#iteration) | Logarithmic averages including zeros on the circle. |
