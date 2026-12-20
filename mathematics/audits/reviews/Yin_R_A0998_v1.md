---
author: Yin
---

# Rank intervals on a singular curve and its normalization

## Finding

At 2026-12-20T21:45 UTC I completed the initial independent review for Yin of the entire [statement](../../claims/Yin_C_A1039_v1.md#statement) and [argument](../../claims/Yin_C_A1039_v1.md#argument) in the [revision registered at 2026-12-20T21:41 UTC](../../claims/Yin_C_A1039_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I formed my findings from the claim, its mathematical inputs, the applicable rules and the relevant [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract), without prior findings on C1039, development dialogue or author defenses.
I then compared the reviews of the dependencies and received source pointers for the alternating matrix example.

**Mathematical finding.**
The argument proves both exact intervals, the assertions about spectra and square identities and the generic value.
It also proves that an extreme rank attains the maximum, that every maximizer is primary at the singular point and lies outside the specified closed convex hull, and that no greatest rank exists.
I found no unresolved mathematical step.
The intervals describe the possible values of one matrix at a fixed probability.
I make no inference from membership of a value in (2) to extendibility of an individual rank with that value.
This is an algebraic example within the wider spectral question and leaves Task completion outside this review.

### Normalization and the singular point

The residues modulo \(d\) give the \(K[t^d]\)-module basis \(1,t^{d+1},\ldots,t^{2d-1}\) of \(A\).
Every ideal is a submodule of this finite free module over a principal ideal domain, so \(A\) is Noetherian.
The fraction field contains \(t=t^{d+1}/t^d\), and \(t\) satisfies \(u^d-t^d=0\) over \(A\).
Thus the finite integral extension \(K[t]\) is inside the common fraction field.
A monic equation of integral dependence over \(A\) is also monic over \(K[t]\), so the denominator argument forces any integral fraction to be polynomial.
This verifies normalization even when the characteristic divides \(d\).

Inverting \(t^d\) recovers both \(t\) and \(t^{-1}=t^{d-1}/t^d\).
This identifies the primes and local rings on the two principal opens, including the generic points.
For each generator \(t^{d+i}\) its \(d\)-th power belongs to \(t^d A\).
Consequently the remaining points are precisely \(\mathfrak m\) and \((t)\), with residue map the identity on \(K\).
Contraction is continuous for the constructible topologies by the principal open tests, and both spaces are compact Hausdorff by [C1034](../../claims/Yin_C_A1034_v1.md#description-of-the-closed-face).
For the Zariski assertion a nonzero prime off \(\mathfrak m\) has quotient a finite-dimensional domain over \(K\), hence a field by injectivity of multiplication by a nonzero element.
A proper closed set lies among the zeros of one nonzero polynomial and is finite.
Conversely finite sets of maximal ideals are closed.
The nonzero maximal ideal \(\mathfrak m\) thus has height one, equal to the dimension of \(A\).
The cotangent space \(\mathfrak m/\mathfrak m^2= t^d K[t]/t^{2d}K[t]\) has the \(d\) indicated monomials as basis and is unchanged by localization at \(\mathfrak m\), since it is a vector space over the residue field.
Its dimension exceeds one, proving singularity.

### Measures, components and denominators

The hypotheses of [C1034](../../claims/Yin_C_A1034_v1.md#statement) apply to both parameter algebras with the same \(E\).
I checked the measure and face arguments against [R993](Yin_R_A0993_v1.md#finding).
The residue fields here are \(K(t)\) and finite simple extensions of \(K\), including \(K\) itself.
The [one-generator cases of C1023](../../claims/Yin_C_A1023_v1.md#one-generator) and [R982](Yin_R_A0982_v1.md#finding) give uniqueness among all normalized ranks on the corresponding tensor products, with no separability condition.
For any rank on \(E[t]\), each power of a function in \(A\) has the same value after restriction.
Thus the two probabilities agree under pushforward on all principal opens.
These values determine all finite clopen cylinder masses by inclusion and exclusion, hence the regular probability by uniform approximation of continuous functions.
This works for uncountable \(K\) by [C1032](../../claims/Yin_C_A1032_v1.md#passing-to-the-limit-over-finite-fields-of-coefficients) and the [Riesz representation input](../literature/BHV08/readme.md#regular-probability-measures).
Pushforward along the homeomorphism and its inverse are continuous and affine on probabilities.
The two identifications of the square faces in C1034 therefore give exactly the asserted restriction homeomorphism.

Both algebras are Noetherian, so [C1036](../../claims/Yin_C_A1036_v1.md#the-primary-ranks) and [R995](Yin_R_A0995_v1.md#finding) apply to arbitrary ranks.
The isolated point argument excludes any nonatomic remainder of a regular probability, as in the [scattered space result cited there](../literature/Sem63/readme.md#yin).
The complementary positive splittings in [C1034](../../claims/Yin_C_A1034_v1.md#splitting-at-one-central-function) decrease on refining cylinders at a prime and give its point mass in the limit.
Finite sums of the resulting components are bounded in cone order by the original rank.
The residual rank after summing all positive masses vanishes because its mass is zero.
Thus the decomposition of the probability lifts to the rank itself.
Conversely countable mixtures have the stated measures since the tail mass bounds the error at every power.

At a prime other than \(\mathfrak m\), \(t^d\) has rank one in the primary component.
Multiplication by a full central denominator preserves matrix rank by the [Sylvester lower bound and clearing argument](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization).
Hence \(t\) is available in this localization, and the factorization through a single column bounds the rank of \(X\) by one.
Its upper left entry supplies the reverse bound.
This includes the generic rank.

### Upper bound and attainment

For \(Y=(X_{ij}I_s)\), the terms indexed by \((a,b)\) and \((b,a)\) for \(a<b\) in block \((i,j)\) of \(YJY\) combine to
\[
  (X_{ia}X_{bj}-X_{ib}X_{aj})J_{ab}=0
\]
by centrality and equality of exponents.
The diagonal blocks of \(J\) vanish.
In the odd case the first two kernel equations give \(v_2=-Pv_3\) and \(v_1=Qv_3\).
The remaining coefficient \(QP-PQ=e_{22}-e_{11}\) is invertible even in characteristic two.
The additional planes and all planes for even \(n\) have inverses given by their negatives.
By permutation and invertibility, \(\rho(YJ)=\rho(Y)=s\rho(X)\).
The Sylvester inequality for middle size \(sn\) gives \(0=\rho(YJY)\ge 2s\rho(X)-sn\), with no division inside \(K\) and no transpose assumption on the rank.

At \(\mathfrak m\) the residue rank gives zero.
Since \(d+n-1<2d\), the chosen coefficient vanishes on \(\mathfrak m^2\), giving exactly the product rule for the homomorphism to the dual numbers.
Its image contains \(\epsilon\), so the dual numbers as an \(A\)-module have the two simple factors given by \((\epsilon)\) and the residue quotient.
This explains the length two in the introduction, without asserting a composition length for the expanded module over general \(S\).
The diagonal \(E\)-action commutes with the two-dimensional representation over \(K\), and flattening followed by division by two preserves the normalized rank axioms.
Exactly the entries with \(i+j=n-1\) give multiplication by \(\epsilon\), of expanded rank one each.
All other entries vanish, so a column permutation gives \(n\) such blocks and normalized rank \(n/2\).
Every element of \(\mathfrak m\) acts with square zero, and every element outside acts invertibly.
Mixtures with the residue rank at this same point therefore fill \([0,n/2]\) there.
Adding the contribution away from \(\mathfrak m\) gives precisely \(1-w+w[0,n/2]\), including the singleton for \(w=0\).

### Extensions and order

On \(E[t]\) the factorization \(v\,t^d v^{\mathsf T}\) and extraction of its upper left entry give \(\rho(X)=\rho(t^d)\).
The mass at \((t)\) is exactly \(w\) by pushforward.
A primary component there giving full rank to \(t^d\) would give full rank to every \(t^{dj}\), contradicting the primary limit.
On a nilpotent Jordan block of order \(b\) each scalar polynomial with nonzero constant term acts invertibly and each multiple of \(t\) acts nilpotently.
The \(d\)-th power of the block has \(\max(0,b-d)\) unit pivots.
Division by \(b\) gives zero for \(b\le d\) and values approaching one from below otherwise.
Mixing the rank from such a block with the rank from the block of order one attains every intermediate value below one.
The other points can carry their residue ranks with the prescribed weights, giving \(\{1\}\) at \(w=0\) and \([1-w,1)\) at \(w>0\), including \(w=1\).

The maximizing set is a face by affinity of evaluation, nonempty by the dual numbers and compact by the closed rank axioms and continuity of evaluation.
In [C1031](../../claims/Yin_C_A1031_v1.md#the-average-and-restriction) the compact face argument only needs intersections of nested compact faces and separation by matrix coordinates.
Maximizing a separating coordinate would shrink any nonsingleton minimal face, so an extreme point of the full space attains the maximum.
Since \(n/2>1\), equality in the global bound forces \(w=1\) by (1).
Any pointwise greatest rank must dominate the generic rank on every nonzero scalar in \(A\), forcing full scalar ranks there and value one on \(X\), incompatible with the maximum.
All restrictions have value at most one on \(X\).
That inequality is closed and convex and separates every maximizer from the indicated closed convex hull.

### Sources and limits

I used the [rectangular Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) of §2.4 and the [block elimination in C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) checked in [R979](Yin_R_A0979_v1.md#finding).
I relied on the recorded source inspections and unchanged dependency reviews at the uses above, without re-auditing the external proofs.
The [Gurvits example](../literature/Gur04/Yin_U001.md#checked-counterexample-ordinary-rank-is-a-different-problem), Example 2.9 on p. 456, gives the complex alternating three-by-three space.
I also checked [Garg, Gurvits, Oliveira and Wigderson, Example 1.3, p. 227](../../literature/pdf/GGOW20.pdf#page=5) in the published 2020 article.
Ordering the rows and columns of their pencil by \(2,3,1\) and substituting \(z=-P,\ w=-Q\) gives the displayed \(J\) for \(n=3\).
This identifies the pencil, with no reliance on a free-field criterion or a claim that the source gives this substitution.
The block calculation here proves the needed invertibility directly over every field.
I found no remaining source gap at the checked uses and made no priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1039 statement](../../claims/Yin_C_A1039_v1.md#statement) | All stated fields, coefficient rings, sizes and probabilities, both spectra and faces, (1) and (2), and all extremality, order and separation assertions. |
| [Finding](#finding) | [C1039 argument](../../claims/Yin_C_A1039_v1.md#argument) | Whole proof including normalization, singularity, every matrix bound, the two realizations, mixtures and all endpoints. |
| [Finding](#finding) | [C1034](../../claims/Yin_C_A1034_v1.md#statement) | Constructible topology, power limits, residue ranks and the affine homeomorphism on the square face for both parameter algebras. |
| [Finding](#finding) | [C1036](../../claims/Yin_C_A1036_v1.md#statement) | Atomic probabilities, decomposition into primary ranks and extension at full central denominators. |
| [Finding](#finding) | [C1031](../../claims/Yin_C_A1031_v1.md#the-average-and-restriction) | Extreme point in a nonempty compact face of a space of ranks. |
