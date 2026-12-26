---
author: Yin
---
# Finite rank of the sum of masked commutators

## Finding

At 2026-12-26T14:23 UTC I found the full [statement and argument of C1964 v1](../../claims/Yin_C_A1964_v1.md#decision-initial) correct under their stated hypotheses.
I performed this initial independent review for Yin as an isolated agent with no role in developing the proof.
I formed my mathematical judgment from the fixed text, the two relevant Task contracts and the necessary mathematical inputs before checking the selected decisions and review coverage of the inputs.
I received no development discussion, defense or earlier verdict on this Claim.

The free group is chosen as in the construction, with enough distinct letters.
One multiplier there works simultaneously for the classification on the specified positions and the exclusion on all positions for functions vanishing at infinity.
On the original group the simultaneous conclusion uses an absolutely summable multiplier, whereas the group-ring approximation works for a prescribed compact family and a prescribed rank threshold.
The proof is conditional on a smallest fractional matrix and establishes neither the existence nor the impossibility of such a matrix in [A0001](../../tasks/Yin_T_A0001_v1.md#contract).
It verifies the paired equation of [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) for the indicated projection without deciding the deletion question.

### Kernel, translations and boundary

The summed matrix trace gives rank \(n-a\) with \(0<a<1\).
Elimination leaves a scalar of rank \(1-a\), also when \(n=1\) and there is no pivot.
For \(n>1\) the unit property of \(Lu\) for each nonzero constant column \(u\) implies \(czLu\ne0\) since \(c\) is injective and \(z\ne0\).
Taking the list of \(zL_i\) and \((U_i p)^*\) in the positive inverse calculation gives \(c^2+\sum_i X_i^0(X_i^0)^*+\sum_iY_i^*Y_i=c\).
The summands before inversion lie in the two diagonal corners, so \(c\) commutes with \(p,q\).
The last component \(pc\) gives \(Y\) right support exactly \(p\), and its range is in the kernel of \(B^0\).
Equality of traces and faithfulness give the full range projection \(P\).
Thus a constant row killing \(Y\) would kill \(P\), contrary to the one-site Gram inequality for a nonzero row.
The same reasoning applies to a single component.

Right translating \(X^0\) by \(\ell^{-1}\) fixes its Gram matrix and leaves the space spanned by the \(X_i\lambda_g\) fixed as \(g\) ranges over the translated support.
The matrix of the projection of the first list onto this fixed space tends to zero by approximation with finite supports.
The strictly positive smallest Gram eigenvalue then gives (3) outside a finite set.
All minimality and Gram arguments take place on \(G\).
Amplification on the free coordinates preserves the full kernel and the trace.

For the convention on \(\rho_g\), the two terms sample \((\alpha g^{-1},\beta)\) and \((\alpha,\beta g)\), both with displacement \(\alpha g^{-1}\beta^{-1}\).
The sum of the squared absolute values of a masked primitive is bounded by the squared supremum norm of the matrix multiplier times the two squared list norms.
For the constant matrices \(B_g\), the first tensor term contracts to \(cq\otimes pc\) by \(XB=(0,\ldots,0,cq)\), and the second vanishes by \(BY=0\).
Outer multiplication gives (4), of rank one since \(p,q\ne0\), \(c\) is injective and \(h\) is invertible.
Substituting \(q=1-p\) in (4) and its adjoint cancels the two \(p,p\) terms in their difference, leaving \(hcP_e pc h^*-hcpP_e ch^*\).
The fractions with denominators \(hc,ch^*\) both represent \(p\).
Adjointing a primitive conjugates the scalar mask and inverts its argument, explaining the stated reversed family and sign.

### The two uses of independence

As a function of \(x\) in (5), the second sum lies in the span of the \(X_i\) and the first sum lies in the disjoint translated span.
Independence of the \(X_i\) gives the first identity in (6), and the full range of \(Y\) gives the second.
With \(y=d^{-1}t g_0^{-1}\) the \(g_0\) argument is precisely \(d\).
The finitely many indicated elements outside the finite conjugacy subgroup \(J\) admit simultaneous escape under conjugation because the direct sum of the permutation representations on their classes has no nonzero invariant vector and the finite-set tests on point masses are nonnegative integers.
The minimum-norm argument makes a convex average of these tests less than one.
For any finitely generated subgroup of \(J\) the index \(b\) of its center is finite, and the central group-ring determinant kills commutators and sends a central element to its \(b\)-th power.
Each commutator therefore has trivial \(b^2\)-th power, giving abelianness by torsion-freeness.
After stabilization and passage to the limit the adjoint rows have sites in \(Jg_0^{-1}\), exactly a right coset as required by C912.
Its finite Gram inequality forces all the coefficients to vanish, including the prescribed matrix at \(d\).

For the other use, a relation among the indicated \(D_{gij}\) splits by (3), giving \(XT=0\) and \(TY=0\), hence \(TP=0\).
If two ratios on one row differ, each corresponding subtraction cancels at least one original position without adding any.
The remaining rows have rank \(n-1\) by integrality and the loss of at most one, with rank zero for an empty list.
Their kernel has trace one and the original row acts nontrivially on it.
The two shortened rows differ by a nonzero multiple of that row, so one still acts nontrivially there.
The new kernel projection dominates \(P\) and is strictly smaller than the trace-one kernel projection of the remaining rows.
Its trace lies in \([a,1)\), contradicting the second minimum.
Thus \(T=\operatorname{diag}(b_i)B\).
The pivot determines a left annihilator of the first \(n-1\) columns from its last entry, giving \(X\operatorname{diag}(b_i)=b_n X\).
Then \(b_n cq=0\) and all the \(X_i\) are nonzero, proving independence.

### A common multiplier on the product

For (7) the last separator and the distinct block letters determine the decomposition uniquely.
The linear growth of the coefficient norm in the word length is dominated by the geometric weights for sufficiently small \(\delta\).
The transition matrix enumerates exactly the allowed reduced prefixes, and marking one block in the concatenation sums its contribution over all positions.
This yields the two stated rational series in the indicated order, since the free letters commute with the \(G\)-coefficients.
The finitely many elimination pivots remain units near \(\delta=0\).
Multiplication by the final projections uses only the actual star-regular closure, which also contains the inverse of the resulting unit.

Appending the same sufficiently long power and then \(jz\) preserves the relative word even in the presence of cancellation at the old ends.
The surviving power protects the separator.
After rescaling, \(qX=X\) and \(Yp=Y\) select \(H\) on the rows and \(K^*\) on the columns.
Replacing \(H\) by \(\mathrm iH\) multiplies the forward matrix by \(\mathrm i\) and the conjugate transpose by \(-\mathrm i\).
Two matrices of rank at most \(k\) thus isolate each term with rank at most \(2k\).
The bound extends from Gaussian integer combinations to arbitrary complex finite sums by clearing positive integer denominators and using continuity of finite minors.

At each site testing by all group letters separates the finite-dimensional span.
For finitely many sites one can take the sum of finitely many spaces giving surjectivity, and the product of the basis determinants is a nonzero polynomial there.
This permits common choices across all rows and independently across all columns.
The \(rs\) blocks have total rank at most \(2rsk\) by subadditivity, unchanged by the invertible local basis changes.
A functional extracting a supported coefficient is a sum of at most \(\min(r,s)\) products, each giving a two-sided compression.
Permuting \(t\) by right multiplication by \(g^{-1}\) therefore bounds the translate dimension by \(2rs\min(r,s)k\le 2n^3(1+|S|)^3 k\).
Any additional independent translates would already be independent on finitely many points.
For a nonzero bounded function the translations preserve the supremum norm on this space and have uniformly bounded inverses.
Their positive Gram matrices have a common positive lower bound, and congruence preserves their closed convex hull and determinant.
The unique log-determinant maximum gives an invariant inner product.
Evaluation at the identity realizes the desired coefficient, with the zero case separately of dimension zero.
Conversely the unitary coefficient at \(\alpha\beta^{-1}\) separates into finitely many bounded products, so the two square summable lists give finite-rank primitives and hence a finite-rank sum.

Without the support restriction the \(c_0\) hypothesis kills each tensor coordinate on the free factor by the limiting diagonal minors, for arbitrary fixed \(t,y\).
Fourier evaluation then gives (5) on each slice and the coset argument applies to both families.
I also checked the alternative construction (10).
Counting one shortening at nonempty words gives the inverse formula with numerator \(1-\delta^2\).
The two tails of norm less than \(1/3\) ensure invertibility after multiplication by the projections.
Common powers \(j^{4Nl}\) fix both images and the phases, while the off-diagonal free displacements and their inverses escape.
The constant diagonal must vanish, and a common \(j\) separates the two signs.
Surjectivity of the pair of homomorphisms gives both independent variables of (5) even with \(wv^{-1}\) fixed.

### The original group

The left tests in (8) use \(X_i,X_i\lambda_g\) in \(qM\) and the corresponding tests for \(Y^*\) in \(pM\).
The two spaces are orthogonal, and (3) permits the assigned values within the first.
The column tests after adjoint use \(Y_j^*\lambda_{g^{-1}}\) with \(g^{-1}\in Jg_0^{-1}\), independent by the full range of \(Y\) and C912.
Fourier separation realizes both finite systems by group-ring multipliers.
The reversed terms vanish, and the surviving second forward term has sign minus as in (9).
The crossed samples evaluate fixed square summable lists at translates of \(t^{-1}y\) or its inverse, so the common subsequence makes every phase limit exist.

The choices of sites use only finitely many exclusions and smallness of earlier samples at escaping sites.
The later terms contribute at most a fixed list bound times \(\sum_{r>s}\epsilon_r=o(\epsilon_s)\).
Dividing each row and column by its own weight thus leaves bounded samples with errors tending to zero.
All four types of off-diagonal displacement escape, so for each repeated request a minor of size \(k+1\) converges to the determinant of a constant diagonal matrix.
Finite rank forces its common diagonal value to vanish.
Weighting the four phase limits by \(\omega\) selects the coefficient of \(\overline\omega\), giving exactly \(4/b^2\) times (9).
Both families vanish by exchanging them and taking adjoints, with the same multiplier for all pairs.
The series is arbitrarily close to the identity in the group algebra norm of \(\ell^1(G)\).
Continuity of finite minors and a finite subcover supply one neighborhood for a compact family, so finite truncation suffices there.
For a fixed finite support the unit sphere is compact and positive real rescaling respects both terms.
The rescalings in the proof need no uniform lower bound on their weights and yield no lower bound for the Hilbert–Schmidt error.

### Source scope

I checked the six selected decisions below and the statement and argument coverage of their adopted independent findings at the uses indicated.
The two further references serve only for the scalar comparison.
At \(t=e\), evaluation at \(y^{-1}\) in (6) gives \(BM_fP=0\), so \(M_f\) preserves the kernel.
For \(f\in\ell^2(G)\), normality of \(M_f\) gives equal squared Hilbert–Schmidt norms of its two off-diagonal corners.
Each equals half the squared commutator norm, exactly the quadratic form of C1893 (1) with \(Q=I-P\).
A nonidentity Fourier coefficient of \(P\) must survive since its trace is nonintegral, and invariance under the corresponding infinite cyclic group forces \(f=0\).
For the alternative C935 (3), take a nonzero closed coordinate image \(W\) of the kernel, meaning the closure of its image in one coordinate.
It is right translation invariant of dimension at most \(a<1\) and is preserved by \(M_f\).
Thus \(f\) is orthogonal to the products of \(\overline W\) with \(W^\perp\), whose closed span has von Neumann dimension one by that inequality.
This verifies the alternative even for a matrix kernel.
I found no missing substantive source input at the checked interfaces.
The review does not re-audit the unrelated conclusions of the cited Claims or make a priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1964 v1 statement](../../claims/Yin_C_A1964_v1.md#statement) | Both minima, independent pairs, equivalence and dimension bound, unrestricted vanishing at infinity, the original group assertions and the boundary qualifications. |
| [Finding](#finding) | [C1964 v1 argument](../../claims/Yin_C_A1964_v1.md#argument) | Whole argument (1)–(10), including both free group constructions, the two independence arguments, simultaneous choice on the original group and the limits of the estimates. |
| [Finding](#finding) | [C892](../../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Size minimum for the canonical trace, square size and full kernel trace strictly between zero and one. |
| [Finding](#finding) | [C1945](../../claims/Yin_C_A1945_v1.md#decision-reviewed-complete-displacements) | Affiliated pivot, unit property of nonzero constant combinations of the left list and the Schur tensors for size at least two. |
| [Finding](#finding) | [C157 v2](../../claims/Yin_C_A0157_v2.md#decision-reviewed-projection-rank-cost) | Relative inverse, complementary corners, operator realization and sign of the paired commutator identity. |
| [Finding](#finding) | [C1057](../../claims/Yin_C_A1057_v1.md#decision-reviewed-boundary-approximation) | Positive inverse clearing with the complex field and both lists in the actual star-regular closure. |
| [Finding](#finding) | [C912](../../claims/Yin_C_A0912_v1.md#decision-reviewed-translate-bounds) | One-site and finite abelian right coset Gram independence for the full kernel, including size one. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Finite-index center determinant calculation for finitely generated subgroups of the finite conjugacy subgroup. |
| [Finding](#finding) | [C1893](../../claims/Yin_C_A1893_v1.md#statement) | Comparison with (1) for complementary projections in the square summable scalar case. |
| [Finding](#finding) | [C935](../../claims/Yin_C_A0935_v1.md#a-torsion-free-group) | Alternative scalar injectivity by (3) for the conjugate coordinate image and its original orthogonal complement. |
