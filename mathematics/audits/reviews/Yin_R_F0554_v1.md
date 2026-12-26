---
author: Yin
---

# Independent review of the top coefficient criterion for a skew input

## Finding

At 2026-12-26T05:05 UTC an isolated agent outside proof development reviewed the entire [statement](../../claims/Yin_C_F0551_v1.md#statement), [criterion](../../claims/Yin_C_F0551_v1.md#criterion) and [argument](../../claims/Yin_C_F0551_v1.md#argument) of Yin_C_F0551_v1, fixed at the decision of 2026-12-26T05:01 UTC.
This initial review used the fixed candidate, the indicated Task scopes and the listed fixed Claim inputs, without development discussions, author defenses or other reviews.
The verdict is affirmative for the full Claim, including the independent component, both classes of expressions and the regularized limits.
I found no mathematical gap requiring repair.
The conclusions are for each fixed expression under each allowed coupling.
The general array, operator and convergence questions of F0012 v4 remain broader.

### Algebraic reduction

At each sufficiently large size choose a disk on which the scalar multiplier and one selected coefficient of each factor are finite and nonzero.
Unique factorization gives only finitely many projective divisors there, and the zero test for a nonzero field element promotes the resulting proportionality on that disk to a field identity.
No exceptional set uniform in the size is needed for this step.
An invertible complex substitution exists since a nonzero polynomial over the extension cannot vanish at all complex points.
The strict flag construction applies over the same algebraic closure, and each diagonal determinant is a factor.

For a strict diagonal tuple the matrix units applied to an invariant space with site components spanning \(U\) force its image under the invertible substitution \(P\) to contain \((\sum_j B_j U)\otimes\mathbb C^b\).
Strict expansion gives irreducibility, including when the drift is needed in this sum.
Homogenizing at size \(bk\) multiplies the affine determinant at \((Y_0')^{-1}Y_j'\) by \((\det Y_0')^q\).
On dividing the subsequent substitution by \((\det P)^k\), its nonzero value at zero, the field multiplier cancels.
For a directed cycle of length \(l\) the only walks contributing the squarefree product of its edge variables are the \(l\) rotations.
This cancels the divisor \(l\) in the log series even for repeated letters or a loop of length one.
The resulting traces separate simple classes by the simultaneous full matrix image, applied to numerical tuples of the same size.
At a generic-rank specialization the field kernel basis for the intertwiner equations spans the specialized kernel.
Taking the numerical coordinates of an invertible solution in that basis yields a field solution with nonzero determinant.
The site block equations are
\[
 \delta_{ia}B_jV_{cd}=U_{ia}B_j^0\delta_{cd}.
\]
The common kernel is zero and the image span is full by invertibility of the corresponding substitutions.
These equations first kill the off-diagonal blocks and then force identical diagonal blocks on each side.
Thus the reduction uses two channel bases and permits level dependence above the diagonal.

For each marked coefficient the union of maximal minors on the diagonal gives a block triangular minor with nonzero determinant.
The sum of its diagonal ranks is therefore at most one.
The degree of a block determinant is bounded by \(n\) times the number of its active marked letters.
Degrees add over the field, so attaining \(rn\) forces every marked letter to appear on the diagonal and every bound to be attained.
Each leading factor inherits proportionality.
Unmarked blocks are consequently equivalent to constants, and a block containing any of the other marked letters has a positive-energy rank-one coefficient.
In the remaining case only \(x_1\) is marked in that block.
After normalization, the only way to take degree \(n\) is to use all first-channel columns of the perturbation.
Expansion on the corresponding rows has positive sign and gives \(\det X'_1\det H\), proving the full determinant property for \(H\), also with the empty determinant equal to one.

### Elimination and the two projections

The constant diagonal pencils are nonshrunk, so their free singular laws have no atom at zero by free affine finiteness.
Weak convergence bounds the upper limit of the fraction of singular values below \(1/K\) by the free mass of \([0,1/K]\), tending to zero as \(K\to\infty\).
This yields nullity \(o(n)\) and tight singular laws for the diagonal pseudoinverse.
Both \(J_0N\) and \(NJ_0\) are strictly upper block triangular with fixed block count.
Their finite inverse series give a fixed span of level functions, and truncating each factor to bounded norm leaves only a sum of small-rank errors in every coefficient product.

Multiplying the first identity in (4) on the left by \(I+J_0N\) gives \(I-J_0H_0\).
Multiplying the second on the right by \(I+NJ_0\) gives \(I-H_0J_0\).
In the transpose equation the relevant range is therefore
\[
 (I+NJ_0)^{-\mathsf T}\ker H_0^{\mathsf T},
\]
since \((I-H_0J_0)^{\mathsf T}\) projects onto this kernel before the inverse factor acts.
The other range is \((I+J_0N)^{-1}\ker H_0\).
Spanning their coefficient images costs \(o(n)\) dimensions independently of the level and the skew noise.
In the two scalar equations the omitted auxiliary columns give \(B(I-JH)\) and \(C^{\mathsf T}(I-J^{\mathsf T}H^{\mathsf T})\).
Their ranges are absorbed by the same construction, while the omitted output axes require only the finite translation lists of \(BJ\) and \(C^{\mathsf T}J^{\mathsf T}\).
Thus (6)–(7) of Yin_C_F0550_v1 hold with the enlarged spaces, without estimating a growing inverse times an uncontrolled error.

For lifting, the auxiliary projection kills these two residual spaces, the coefficient images of the removed first coordinates and the left singular directions above \(n\) of each listed coefficient matrix.
Tightness bounds the added dimension by \(o(n)\).
The remaining factors give (21) in both orientations on regular compact patches, hence the factor \(O((1+n)^2)\) in (22) and vanishing normalized logarithmic cost.
In the final parity argument the shift of \(H_0\) changes each diagonal singular value by at most \(\lambda_n\).
One can avoid the finitely many forbidden shifts at each size and retain tightness of the shifted inverses.
The same finite series preserves bounded expression degree, so the bordered minors of order at most \(2k+r_n+1\) still have degree \(o(n)\).
At points where the original inverse exists, continuity applies to the compressed inverse and its second exterior power together.
At each size bounded convergence of the error indicators on the finitely many sheets permits the required area loss.
These approximations occur after the probabilistic estimates and need no independence from the sample.

### Component and coupling

Conjugating all inputs by a deterministic diagonal unitary \(U\) preserves the input assumptions and the spectral laws.
It replaces the phase test matrix \(P\) by \(U^{\mathsf T}PU\) up to unitary factors in the norm, a bijection of the phase choices.
The actual arrays supply the ordinary strict-block estimates.
The transpose sign used in the two scalar equations and in the changing packets applies to \(X\) alone.
Conditional on the independent data, including \(Y\), the coefficient matrices of \(D=(G+Y-BJC)/c_n\) are fixed.
They have tight singular laws because \(Y=W_{x_1}^\circ-c_nX\) does and \(1/c_n\le 1/c\).
The two systems with common noise use \(D,-D^{\mathsf T}\), so their difference is controlled by the same coefficient test on \(D+D^{\mathsf T}\).
The original erasure can be enumerated as a prescribed set for the joint test, with translations using only its incident entries.
The second erasure is chosen from the independent data and entries meeting the enlarged reserved interval.
Exposing the additional incident edges then leaves product laws on the remaining pairs.

For the first pivot the increments on the two orientations of each eligible edge are still opposite, each of modulus at least \(c/(3n)\).
The fixed factor in the force bound preserves the logarithmic slack in (11)–(12) of Yin_C_F0550_v1.
The packet ratios are unchanged.
For the second pivot both deleted equations have the force \(a_0/c_n\) modulo the indicated spaces and the central axis.
Subtracting cancels this force exactly, leaving \((D+D^{\mathsf T})R^{\mathsf T}a_0\) in the scalar residual.
The reciprocal weight costs at most \(3n/c\).
Neither improvement conditions the independent marks on success of the original full-array tests.
The lift and parity steps use the actual upper left entry, whose degree and tightness bounds still hold.

The single-size extension in the proof is legitimate for finite-dimensional Borel data.
For instance, take conditional probabilities given the actual inputs for the countable nested dyadic cube partitions of the auxiliary coordinates.
The refinement identities hold simultaneously almost surely.
Independent uniforms choose a unit cube and successive children with these probabilities, using the child-to-parent ratios on parents of positive probability.
The centers converge, and their joint laws with the inputs at each resolution equal those obtained by rounding the original auxiliary coordinates.
Passing to bounded continuous tests gives the required joint law with the limiting coordinates.
This can be done at all sizes while keeping the given inputs.
As a separate check, for observable weak errors the independent-size coupling already forces summability at each fixed tolerance by independence, taking the error zero off the specified event.
Summability then works for any coupling.

### Assembly and limits

On nonzero numerator sizes all diagonal blocks are invertible over the field.
The two basis determinants contribute the same term per site in the finite and free formulas.
After summing, \(n^{-1}\log|\det L_z|-mU_\mu\) differs from a scalar by a term tending to zero locally in the stated norms.
Factoring the polynomial leaves the scalar leading coefficient even with a degree deficit.
The Laplacian gives vague convergence with weights \(1/(mn)\), and full limiting mass gives the projective limit and vanishing mass at infinity.
The exact Schur identity identifies the planar eigenvalue probability on the invertible-denominator event.

Normalized GUE addition preserves the truncations by the triangle inequality and bounded multipliers.
Indeed, on \(|a+b|>\eta\) the larger summand exceeds \(\eta/2\) in modulus and its squared modulus controls \(|a+b|^2\) up to a factor four.
For the diagonals the truncated square of a sum is bounded by twice the sum of the truncated squares.
The GUE phase energy \(2(n-1)/n\) is independent of the phases, so minimization commutes with the weighted sum of the energies.
On \(t_n>1\) the Gaussian weight exceeds one half.
On \(t_n\le1\) the independent skew weight remains at least \(c/\sqrt2\).
Both deterministic subsequences are covered, and the nonzero generic denominator and Gaussian density give eventual exactness.
Fixed-size Taylor continuity in projective coefficients and a deterministic summable approximation transfer the almost-sure limit.
For the conditional mean, the summable probabilities of deviations of bounded tests give summable conditional probabilities almost surely by integration.
A countable determining class on the sphere then suffices.
The centered kernel extends continuously by zero at infinity into each finite disk norm and is bounded there.
This gives all stated positive moments with the event convention, and adding back the scalar positive log moment gives exactly the ordinary criterion.

In realization (6) the denominator factors are triangular after permutation, and elimination gives \(A-zI+B\operatorname{diag}(x_j)C\).
The substitution hypothesis makes the degree-\(mn\) coefficient nonzero by taking the marked inputs to be identities.
Free injectivity suffices by simultaneous auxiliary GUE substitutions for the two augmented pencils and three denominators.
For a scalar polynomial of degree \(0<k<n\), the nonzero terms of degree \(k\) give distinct monomials along the cyclic shift in each row, and the resulting weighted permutation has nonzero determinant polynomial.
Nonzero constants give invertible scalar matrices directly.
The product test therefore works for both factors on the same substitution.
Word chains give exact evaluations at every size and bounded tests give the weak limits of the means.
The additional polynomial moment results retain their degree and diagonal moment hypotheses.

### Sources and limits of this review

I checked the uses of the fixed inputs below at their stated mathematical interfaces, including the changes to the scalar-channel proof through its parity step.
For unique factorization I used the argument and attribution in [Yin_C_F0527_v1](../../claims/Yin_C_F0527_v1.md#proof).
For simple-class separation I used the [numerical trace argument](../../claims/Yin_C_F0394_v2.md#rank) with the [density theorem](../../claims/Yin_C_F0423_v1.md#flag) on irreducible finite-dimensional modules over an algebraically closed field.
For the [affiliated Schur identity](../../claims/Yin_C_F0394_v1.md#proof) I used the recorded logarithmic class and Brown measure results in the normalized finite tracial amplifications.
I found no missing substantive source for the new deductions.
This review accepts the earlier results at the indicated scopes and does not repeat their upstream proof or literature audits.
It neither establishes eventual invertibility of the original rational denominators nor resolves unrestricted inputs without the stated marked-letter hypotheses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Claim](../../claims/Yin_C_F0551_v1.md#statement) | Entire scalar and square statements, (1)–(3), coupling and convergence modes. |
| [Finding](#finding) | [General criterion](../../claims/Yin_C_F0551_v1.md#criterion) | All rank, size and proportionality hypotheses and conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0551_v1.md#argument) | Whole proof through both applications, including the constant diagonal reduction. |
| [Finding](#finding) | [Triangular extension](../../claims/Yin_C_F0551_v1.md#triangular) | Both residuals, observations, lifting and parity. |
| [Finding](#finding) | [Independent component](../../claims/Yin_C_F0551_v1.md#component) | Conditional laws, two forces and pivot scaling. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_F0551_v1.md#factor) | Saturation and auxiliary determinant. |
| [Finding](#finding) | [Noise and applications](../../claims/Yin_C_F0551_v1.md#noise) | Deterministic sequence split, Taylor transfer and both realizations. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization and both truncations. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Input and coupling scope. |
| [Finding](#finding) | [Operator question](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed operators, normalized traces and rational domains. |
| [Finding](#finding) | [Modes](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Comparison with requested potential and test-function modes. |
| [Finding](#finding) | [Affine representation](../../claims/Yin_C_F0510_v1.md#statement) | Exact and projective events and degree convention. |
| [Finding](#finding) | [Factor representations](../../claims/Yin_C_F0527_v1.md#statement) | Square specialization and injectivity assumptions. |
| [Finding](#finding) | [Projective divisors](../../claims/Yin_C_F0527_v1.md#proof) | Unique factorization and specialization. |
| [Finding](#finding) | [Sheets](../../claims/Yin_C_F0423_v1.md#curve) | Regular evaluations and field zero test. |
| [Finding](#finding) | [Density theorem](../../claims/Yin_C_F0423_v1.md#flag) | Full matrix image on an irreducible block. |
| [Finding](#finding) | [Strict flag](../../claims/Yin_C_F0424_v1.md#flag) | Two bases and all matrix units including drift. |
| [Finding](#finding) | [Simple classes](../../claims/Yin_C_F0394_v2.md#rank) | Numerical word traces and separation. |
| [Finding](#finding) | [Scalar comparison](../../claims/Yin_C_F0550_v1.md#statement) | Strict tuple, normalization and area conclusion. |
| [Finding](#finding) | [Scalar equations](../../claims/Yin_C_F0550_v1.md#argument) | (4)–(7) and translation spaces. |
| [Finding](#finding) | [Two erasures](../../claims/Yin_C_F0550_v1.md#threshold) | Coefficient scale, singular ranks and exposure. |
| [Finding](#finding) | [Pivot bounds](../../claims/Yin_C_F0550_v1.md#pivots) | Projected restrictions and scales. |
| [Finding](#finding) | [First pivot](../../claims/Yin_C_F0550_v1.md#first) | Changing marks, wedge and recovery inputs. |
| [Finding](#finding) | [Second pivot](../../claims/Yin_C_F0550_v1.md#second) | Opposite increments, subtraction and projection through (20). |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_F0550_v1.md#lifting) | Both orientations of (21) and (22). |
| [Finding](#finding) | [Parity](../../claims/Yin_C_F0550_v1.md#minors) | Regularized inverses, second exterior power and minor degrees. |
| [Finding](#finding) | [Free finiteness](../../claims/Yin_C_F0385_v17.md#statement) | Nonshrunk blocks and GUE substitutions. |
| [Finding](#finding) | [Singular laws](../../claims/Yin_C_F0397_v1.md#weak) | Weak limits, nullities and tightness. |
| [Finding](#finding) | [Scalar visibility](../../claims/Yin_C_F0549_v1.md#statement) | Enlarged set, auxiliary space and translations. |
| [Finding](#finding) | [Joint test](../../claims/Yin_C_F0547_v1.md#statement) | Two bounded parts, list and shared noise. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Conditional product law and increment bounds. |
| [Finding](#finding) | [Generic flag](../../claims/Yin_C_F0418_v6.md#generic) | Free denominator, generic invertibility and block formulas. |
| [Finding](#finding) | [Energy and modes](../../claims/Yin_C_F0526_v1.md#statement) | Gauge, event and moment conventions. |
| [Finding](#finding) | [Positive energy](../../claims/Yin_C_F0526_v1.md#strict) | Rank-one comparison on sizes with energy bounded below. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0526_v1.md#assembly) | Block constants, Gaussian noise, Taylor and potential transfer. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0527_v1.md#realization) | Formula (6), leading coefficient and cyclic substitution. |
| [Finding](#finding) | [Affiliated identity](../../claims/Yin_C_F0394_v1.md#proof) | Normalized Schur formula and logarithmic class. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0394_v1.md#planar) | Exact polynomial denominators. |
| [Finding](#finding) | [Polynomial estimates](../../claims/Yin_C_F0393_v1.md#statement) | Additional hypotheses and scope of the moment deductions. |
