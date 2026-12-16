---
author: Yin
---

# Determinant coefficients and a marked letter in a polynomial background

## Finding

At 2026-12-16T03:48 UTC I independently reviewed the full [F0527 v1 candidate](../../claims/Yin_C_F0527_v1.md#decision-letter-candidate) for Yin.
I worked as an isolated Codex reviewer outside proof development, with the candidate, its necessary inputs, the Task scope and applicable rules.
I formed my initial findings before consulting the reviews of the inputs and received no development discussion or proposer defenses.
I then checked the added attribution in the same version and the adopted rank-one result.
The mathematical argument was unchanged.

I found no gap in the coefficient test or its application to the stated scalar, matrix and rational expressions.
The conclusions apply for each fixed realization and coupling, with each deterministic positive noise sequence considered separately.
The generic witness in (3) need not occur in the sampled laws.
The exact rational conclusion therefore concerns the sizes where all three denominators are invertible, without an assertion of eventual exactness for the original arrays or convergence conditional on rare successes.

### The unmarked factors

For each sufficiently large size and each regular sheet evaluation, the triangular determinant is an identity in the independent entry variables and \(t\), with a nonzero numerical multiplier from the two changes of basis.
Every unmarked diagonal determinant divides the selected coefficient because that determinant has no \(t\) dependence.
The same nonzero polynomial \(H_n\) works for all these evaluations, so none of the factors can vanish identically in the entries.
This includes a block with only drift and also allows \(H_n\) to be constant.

The factor multiplicities of \(H_n\) bound those of each divisor, leaving finitely many classes modulo complex scalars at this size.
Continuity fixes the projective vector on one connected disk.
The cross products with its value at \(\omega_0\) vanish on infinitely many base points, so the finite-extension zero test makes them zero in the field.
A coordinate nonzero at \(\omega_0\) then gives the scalar in (5), which cannot vanish on any regular sheet since the whole vector there is nonzero.
After substitution of the actual entries, invertibility over the field thus forces a nonzero determinant at this same \(\omega_0\).

At any fixed pair of regular evaluations, strict expansion excludes shrinkage and an active GUE color rules out the fixed-law obstruction.
A noiseless strict block is scalar with nonzero drift.
Using the same auxiliary matrices at both evaluations gives eventual invertibility and the claimed deterministic limit for \(n^{-1}\log|a_n|\), with factor \(q\) from the normalized channel trace.
The argument only intersects two fixed-level events.
The maximum over finitely many sheets tends to zero pointwise off the fixed exceptional set, giving convergence of the errors in area measure.
The entries of the flag use fixed generators, so each coefficient of the determinant of order \(qn\) has degree at most \(C n\) in them.
Division by the chosen complex coordinate at \(\omega_0\) preserves that estimate.
The exponential bound therefore gives a fixed positive exponent after scaling by \(1/n\), independently of that coordinate's magnitude.
Convergence in measure on one disk bounds the centers and yields every finite local norm by truncation.
Equation (5) now gives the asserted sample-dependent centering with the minus sign on the reference free log.

### The realization and the limits

The permutation in (6) makes the denominator block lower triangular with diagonal blocks \(Q_C,I_r,I_r,Q_B,Q_A\).
Solving the auxiliary rows in that order gives
\[
 -Q_C^{-1}G_Cu,\quad Cu,\quad XCu,\quad
 -Q_B^{-1}G_BXCu,\quad -Q_A^{-1}G_Au .
\]
This verifies both the finite determinant factor and the affiliated Schur complement, including the rectangular port sizes and the positive sign on \(BXC\).
Each \(x_j\) occurs in a single channel entry.
In the generic fraction field the \(t^{mn}\) coefficient is the denominator determinant times \(\det(BXC)\), independent of \(z\).
Condition (3) proves nonvanishing, and the numerator identity makes this a polynomial even with rational factors.

For \(r=m\) the two augmented pencils have invertible affiliated Schur complements under the extra injectivity hypothesis.
A shrinking subspace would contradict injectivity by trace dimension, so common auxiliary GUE substitutions work eventually for the finite list of pencils.
For each nonzero scalar polynomial of degree \(k<n\), the site labels on the cyclic shifts distinguish letters at every position of a length-\(k\) word.
The top determinant term has degree \(nk\) and is a signed product of nonzero row weights, also for a nonzero constant with \(k=0\).
The two determinants thus admit a common specialization since their product is nonzero.
Word chains preserve the order of every word at its designated ports and have everywhere invertible denominators.
In both witness arguments \(x_j=I_n\) suffices.

In a marked block a nonzero marked coefficient has rank one by restriction of the transformed coefficient.
Its energy lower bound gives the strict comparison on all field-invertible sizes.
For real strict uppers the phase sum \(n^{-2}\sum_{i\ne j}|p_i+p_j|^2\) is bounded below by \(2-4/n\) by expanding the square, also for discrete laws.
For nonzero numerator all blocks are field-invertible, and their finitely many comparisons combine without independence between blocks.
The changes of basis cancel against the free terms and the free denominator contributes a scalar.
The distributional Laplacian removes the scalars and yields the finite part of the root measure with normalization \(1/(mn)\), even when the degree drops.
The limiting probability has mass one, giving the projective conclusion and the planar conclusion on exact sizes.
Bounded convergence gives the mean probabilities for the everywhere exact polynomial cases.

Normalized Gaussian perturbation changes each marked minimum to \((e_{j,n}+2t_n^2(n-1)/n)/(1+t_n^2)\), preserving a positive lower limit.
The algebraic test is unchanged, so the same argument applies to every deterministic sequence used in the summable Taylor approximation.
The input noise, Taylor and conditional mean arguments require no direction condition on the unmarked colors.
The bounded continuous centered kernel into each finite disk space gives the positive moment conclusions with errors zero off the indicated events.
Ordinary potentials still require the corresponding scalar log moment convergence.

### Evidence and limits

I checked the revised citation against [The26b, Lemma 10.120.10, Tag 0BC1](https://stacks.math.columbia.edu/tag/0BC1) on 2026-12-16.
Its field case applies to the finitely many commuting complex entry variables.
The local primitive-product argument proves the needed factorization, so the reference supplies attribution.
I found no further source omission in the new argument.

I used the existing independent coverage of [word chains](Yin_R_F0398_v1.md#finding), [affiliated denominators and flags](Yin_R_F0422_v6.md#finding), [algebraic evaluations](Yin_R_F0427_v1.md#finding), [fixed laws](Yin_R_F0395_v2.md#finding), [exponential estimates](Yin_R_F0510_v1.md#finding) and [rank-one energy](Yin_R_F0530_v1.md#finding) at the interfaces checked above.
This review does not re-audit their full supporting chains or establish completion of F0012 v4.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Marked products](../../claims/Yin_C_F0527_v1.md#statement) | Full statement, including scalar examples, matrix and rational hypotheses, coupling, event restrictions, regularizations, means and potential modes. |
| [Finding](#finding) | [Fixed divisors](../../claims/Yin_C_F0527_v1.md#proof) | Complete argument, including local factorization proof and Tag 0BC1 attribution, field proportionality, simultaneous sheet estimates, GUE comparison, centering and transfer to the arrays. |
| [Finding](#finding) | [Coefficient test](../../claims/Yin_C_F0527_v1.md#test) | Rank bound, generic entries and existence of a nonzero level-independent coefficient at each sufficiently large size. |
| [Finding](#finding) | [Rectangular realization](../../claims/Yin_C_F0527_v1.md#realization) | All signs, dimensions, denominator domain, marked ranks, leading coefficient, square and scalar witnesses. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, off-diagonal Lindeberg and diagonal truncation assumptions. |
| [Finding](#finding) | [Rank-one energy](../../claims/Yin_C_F0526_v1.md#statement) | Minimum, exact and projective sizes, perturbations and potential modes. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0394_v1.md#planar) | Entrywise chains with separate input and output indices and universal finite invertibility. |
| [Finding](#finding) | [Operator scope](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Matrix normalization and rational domain for this intermediate result. |
| [Finding](#finding) | [Affine flag](../../claims/Yin_C_F0418_v6.md#generic) | Fixed algebraic changes, strict expansion off finite exceptions, finite and free weights and generic witnesses. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0526_v1.md#strict) | Nonzero marked coefficient, energy threshold and one scalar common to all sheets on invertible sizes. |
| [Finding](#finding) | [Zero test](../../claims/Yin_C_F0423_v1.md#curve) | Vanishing on a disk forces the field identity across all sheets. |
| [Finding](#finding) | [Fixed-law theorem](../../claims/Yin_C_F0385_v17.md#statement) | Gaussian pairs and finite lists, nonshrinkage, absence of obstruction, normalization and eventual invertibility. |
| [Finding](#finding) | [Exponential bounds](../../claims/Yin_C_F0506_v1.md#statement) | Scalar expression of degree at most linear in size with unrestricted complex coefficients. |
| [Finding](#finding) | [Norm criterion](../../claims/Yin_C_F0506_v1.md#limit) | Bounded centers and all finite local norms for the maximum error over sheets. |
| [Finding](#finding) | [Assembly and noise](../../claims/Yin_C_F0526_v1.md#assembly) | Combination of strict comparisons, projective and exact passage, both perturbations, conditional mean and centered errors. |
