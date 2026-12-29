---
author: Yin
---

# Independent review of the commutator grid for metabelian powers

## Finding

At 2026-12-29T16:10 UTC I found the full argument of [C2378 v1, initial decision](../../claims/Yin_C_A2378_v1.md#decision-initial) valid for both the module assertion and the operator conclusions.
I reviewed it for Yin as a separate agent uninvolved in proof development.
I read the fixed proposal and the necessary mathematics of C2371 v2 in isolation, without prior findings, development discussion or author defenses.

### Grid and common divisors

The two conjugations commute on \(N\) because their commutator acts by an element of \(N\).
Thus the indicated orbit generates the normal closure of \([s,t]\), which equals \(N\), and the successive commutator ratios have the sign in (3).
In (4) the truncated expansions apply directly to \(v\) before the outer translation, even for negative indices.
The adjugate acts over the commutative ring \(R\) on the coefficient vectors.
Each full column minor kills \(P_i(0)=s^iv\) on at least \(p\) distinct rows, hence kills \(v\) by interpolation regardless of the grid origin.

For fixed \(n\), a nonzero polynomial in each direction bounds the numbers of identically zero rows and columns by \(p-1,q-1\).
After coefficient normalization and passage to a subsequence, the surviving evaluations are bounded away from zero and infinity.
The logarithms of the two normalization factors cancel around each intact square.
The bound \(8(p+q)n<(n-1)^2/4\) therefore forces over three quarters of the elementary commutators into \(\ker\ell\) if every specialized system has a nonzero solution.
An injective \(\ell\) excludes this for nontrivial \(N\), giving a nonzero minor.

At rank at least two, dependence along both axes at the origin would place the entire orbit in a rational line.
Along the independent axis every adjacent pair stays independent.
For a common irreducible divisor, rational independence of the first \(r-1\) exponents gives a unique dominant monomial in each nonzero coefficient in the last variable.
The nonzero extreme coefficients bound both the roots and their reciprocals by powers of \(u_k\), so a subsequential limit exists with kernel of rank at most one.
At most \(\lceil(n-1)/2\rceil\) zero squares per line are then possible, contradicting the count.
Avoiding the finitely many proper coefficient subspaces gives \(F\) coprime to \(D\).
Injectivity modulo \(D\) survives free extension over cosets and localization, so \(F(zD)=D(zF)\) gives \(zD\in D R_C\), including the unit case.

### Rank one

Let \(b_{ij}\) denote the translated array divided pointwise by the conjugated array.
Its unit square ratios give \(b_{ij}=b_{i0}b_{0j}/b_{00}\).
Rescaling the rows and columns therefore gives the same nonzero Laurent polynomial test on every conjugate of a fixed generator of \(N_0\).
Its roots are complex even in an extension field, so the images of all \(a_{ij}\) belong to a single finite set.
They generate a finitely generated abelian image.
In a nontrivial prime order quotient the two scalar recurrences hold as integer relations, without requiring the quotient to carry either conjugation.
Coprimality and the two-sided indices exclude any zero recurrence coefficient modulo that prime.
All images of the \(a_{ij}\) would consequently stay a fixed positive distance from one.

Outside disks of radius \(B>2\), each linear factor ratio or its inverse differs from one by at most \(1/(B-1)\).
The four ratios use at most \(4(\max(p,q)-1)\) factors, so \(B\) can be fixed before increasing the grid size \(m\).
Only \(O_{B,p,q}(m)\) squares are excluded, contradicting that positive distance on a surviving square.
If a difference had no power in \(I\), localizing \(R/I\) at that difference and taking a residue field would contradict the resulting triviality of every field character.
For (2), a positive minimum among the admissible nonnegative exponents forces \(C\cap\langle c\rangle=\{1\}\).
The inverted differences remain regular on the quotient group ring because their directions have infinite order there.
Clearing denominators gives a nonzero finitely supported function killed by powers of all differences.
As in C2371 v2, each translation would fix this function by diagonalization on finite orbits and injectivity of differences on infinite orbits, impossible on the infinite quotient.

### Operator conclusions and sources

Passing to signed powers uses integral Laurent multipliers and leaves both primitives unchanged.
Finite index supplies such powers in the virtually metabelian example.
Commuting powers are covered directly by C2371 v2.
Killing the finite torsion of an abelianization of rank at most one gives cyclic image, with kernel in \(N\).
For cyclic \(N\), \(t^2\) centralizes \(N\) and \([s,t^2]\in N\), giving the stated normal abelian subgroup and cyclic quotient even after restriction.

Otherwise \(s\) normalizes \(N\) and has infinite order modulo \(N\).
The common cutoff applies to exactly the space \(\mathcal E\) used here, giving the required intersection for complex coefficients and separately for the original additive group.
The class of \(Z\) satisfies both equations since \((1-t)^qT\in\mathcal E\), and its annihilator is exactly the ideal in the criterion.
After recovery from the original first equation, (6) makes \((1-t)^qT\) finite over \(\Lambda\).
Single-direction division and (6) then give \(T\in\Lambda[G]\), allowing recovery from the original second equation with the stated length and direction bounds.
For equality the common primitive uses words in the labels, and its denominator directions retain infinite order by the allowed powers and conjugations.
The two abelian fraction tests therefore transfer without a group hypothesis at the destination.

I found no missing substantive source in the new argument.
I checked the uses of C2371 v2 against its statement and argument, taking its proved results as inputs.
This review does not independently establish its full dependency chain or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2378_v1.md#statement) | Both module rank ranges, all localizations for noncyclic derived group, tail implication, direction bounds and equality transfer. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2378_v1.md#argument) | Whole proof from the shifted grid minors through the common divisor and field arguments to the operator conclusions. |
| [Finding](#finding) | [C2371 v2](../../claims/Yin_C_A2371_v2.md#decision-reviewed-normal-abelian) | Commuting powers, cyclic quotient, localization, common cutoff, ideal criterion, recovery and positive tests at their uses in C2373. |
