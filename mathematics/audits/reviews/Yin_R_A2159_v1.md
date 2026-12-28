---
author: Yin
---

# Mixed conditional orders in signed Gram strings

## Finding

At 2026-12-28T12:33 UTC I independently checked for Yin the entire [initial proposal of C2194 v1](../../claims/Yin_C_A2194_v1.md#decision-initial).
I was an isolated agent outside proof development and received the fixed proposal, its required inputs and the review instructions without prior findings, development discussion or author defenses.
I find the permutation estimate (2) and both uniform length bounds proved under the stated assumptions.

### Permutation eigenvalues

The copy over the identity coset preserves the original action of \(H_i\), hence the eigenvector for \(X_i\).
Every other coset is disjoint from this copy.
Compression of each power of \(Y=X_{i-1}\) therefore gives exactly its coefficient deletion.
The cleared identity can be evaluated on the eigenvector because the denominator at \(x\) is nonzero, even outside the regular spectrum.
The resulting Gram matrix has rank \(m_i\) with independent first \(m_i\) vectors.
Consequently its monic relation has minimal degree on the cyclic space, so every root occurs there by selfadjointness.
Finite propagation preserves finite support through these finitely many powers and the change of action.
The remark about one cyclic space uses the stated finite-support hypothesis, fulfilled below by \(w\delta_H\).

Compression to the support of a finitely supported eigenvector retains its eigenvalue and bounds every conjugate after integral clearing by the coefficient sum.
At each step \(\mathbb Q(y)\subseteq\mathbb Q(x,y)\) gives the asserted degree bound even if the successive simple fields are not nested.
Writing \(e=[\mathbb Q(\alpha):\mathbb Q]\), the terminal integer norm at level zero gives
\[
        1\le (B|\alpha|)^{2^n} R^{\,2^{n-s}e-1}.
\]
Here \(q_0\le B\) absorbs the clearing factor and the chosen roots are nonzero.
Taking logarithms yields (2), also when only some rational steps are counted.

### The forward tail

In the polynomial quotient, the denominator of a rational test is invertible at every parameter because it misses every root, including repeated roots and points of zero weight.
The inverse matrix thus has rational entries regular on \(K_j\).
This justifies iteration for the rational test and its square.
After the last deletion, equality of successive operators forces zero conditional variance on the whole regular spectrum.
Each positive-weight contracting point then preserves the value of the stabilized test.
The uniform positive mass from C2074 and C2181 would force mass bounded away from zero in shrinking punctured neighborhoods of \(u_N(0)\) if the rational \(u_N\) were nonconstant.
This proves scalar stabilization separately at each order, with the normalized trace giving the scalar.

For fixed \(l\), the iterated law has at most \(\prod_{j=1}^l m_j\) points, so the determinant in (4) vanishes in the commuting algebra of functions of \(X_l\).
Both commutation and this determinant are identities of finite group-ring sums and survive augmentation.
The stabilizer of the base coset is exactly the intersection of subgroups, so each common unit eigenvector \(w\) of the augmented moments yields the scalar Gram matrix at \(w\delta_H\).
The first linear dependence of the successive powers on this vector gives a finite invariant space even if the rank drops.
The average of these laws has the prescribed normalized moments and all the averages share a compact support bound.
Moment convergence thus gives weak convergence, and every open interval \((0,\eta)\) has positive limiting mass by faithfulness and positive spectral accumulation at zero.
This supplies genuinely positive, arbitrarily small eigenvalues with finitely supported eigenvectors.

### Uniformity and limits

In infinite strings the sign symmetry, Gram bounds and spectral accumulation give all hypotheses of C2190, excluding \(m=1\).
The bounded word patterns yield finitely many rational linear systems, and infinite spectrum ensures uniqueness of the reduced moment functions.
The rationality argument in C2191 and the linear common divisor in C2192 give the least branch over \(\mathbb Q(x)\) for \(m>2\).
For \(m=2\) its degree is at most two.
Simplicity at zero and the two-sided quadratic bounds on accumulating spectral points give a positive quadratic leading term.
Finiteness then gives a common real interval of contraction and strict Hankel positivity, with the determinant identity holding rationally.
In particular this interval works for permutation eigenvalues outside the spectra.

The marked extraction preserves subgroup membership, signs and the Gram equations.
The Hausdorff limits contain the new spectra by weak convergence and faithfulness.
Boundedness on the original spectra excludes poles of each fixed reduced coefficient or moment on those limits.
Consequently the cleared conditional identities persist, and approximation by the original points retains all roots in the preceding compact set.
Contractivity on polynomial tests forces the limiting probability at a regular spectral point to be supported in the preceding regular spectrum.
Strict positivity near zero forces all \(m_j\) points there to carry mass.
Away from zero the argument allows losses of weight or collisions.

For two-point runs the equal-weight formula survives collisions with multiplicity, so unbounded lengths would contradict C2181 on a forward limit.
The centered limit must therefore retain infinitely many orders greater than two to the left.
A single eigenvalue from the right tail works for every backward length.
Its degree and the bound on \(R\) stay fixed while \(2^s\) diverges, contradicting (2).
For finite strings, each fixed position eventually lies in the interior.
The commuting cleared equations and coprimality give an inverse by Bézout for the retained denominator even without uniqueness of the witnesses.
The lower bound \(\delta I\) passes on finitely supported block vectors and ensures the required strict positivity in the infinite limit.

I checked the cited project inputs at their uses and found no missing substantive source in this argument.
C2193 supplies only the introductory comparison.
This review covers neither the underlying external sources nor completion of the unrestricted torsion-free problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2194_v1.md#statement) | Both uniform length bounds and the finite-support permutation estimate with arbitrary counted subset. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2194_v1.md#argument) | Whole proof, including propagation, scalar stabilization, cyclic spaces, possible loss of rank in limits and both contradictions. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Fixed Gram data, extraction, signs, injectivity and uniform mass. |
| [Finding](#finding) | [C2181](../../claims/Yin_C_A2181_v1.md#decision-reviewed-conditional-laws) | Mass for the squares, stabilization and exclusion of equal-weight tails with repetitions. |
| [Finding](#finding) | [C2190](../../claims/Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Hankel reconstruction, branch order and weights, subgroup extraction and retained witnesses. |
| [Finding](#finding) | [C2191](../../claims/Yin_C_A2191_v1.md#decision-reviewed-branch-length) | Rational linear systems and coefficients over the rationals. |
| [Finding](#finding) | [C2192](../../claims/Yin_C_A2192_v1.md#decision-reviewed-rational-poles) | Rational root, finite lists and scope of the earlier integer norm method. |
| [Finding](#finding) | [C2193](../../claims/Yin_C_A2193_v1.md#decision-reviewed-local-rank-increases) | Comparison with the conditional rank obstruction only. |
