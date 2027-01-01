---
author: Yin
---

# Finite conditional Brown laws over a central torus

## Finding

At 2027-01-01T13:29 UTC an isolated agent for Yin independently reviewed the entire [statement](../../claims/Yin_C_A2916_v1.md#statement) and [argument](../../claims/Yin_C_A2916_v1.md#argument) of C2916 v1.
The reviewer took no part in development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the specified upstream inputs and the BHS18 comparison without earlier findings or proposer discussion.
The argument establishes (1)–(4) with their stated hypotheses.
This finding checks the applicability of the upstream results at the uses below and takes those results as inputs.
It does not independently certify their full proof chains or resolve either unrestricted lower-bound question of A0006 v2.

### Conditional moments and finite support

In the tracial algebra of \(k\)-square matrices use \(\mathrm t/k\) and multiply the joint law and all outer matrix traces by \(k\).
The central letters commute with \(X\) and their inverses are bounded on both sides of [C1511 (1)](../../claims/Yin_C_A1511_v1.md#statement).
Their nonconstant Laurent monomials have zero trace because the chosen basis has no relations.
Thus the central marginal is \(k\,dz\), also for the one-point torus.
The countable dense test space in C2916 gives simultaneous conditional measures of mass \(k\) by positivity and uniform extension, and the disk bound permits all the power tests.
For \(T=X^ju^{-a}\), the [first-moment calculation of C0927](../../claims/Yin_C_A0927_v1.md#matrices-and-bounded-traces) uses only boundedness and the Brown potential at \(I-vT\).
Comparing its real and imaginary first variations gives the Fourier coefficient \(\mathrm t(T)\) as in [C2426 (5)](../../claims/Yin_C_A2426_v1.md#arithmetic-of-directional-moments).
Fourier uniqueness therefore gives precisely the integral Laurent polynomial on the central labels of \(X^j\).

For (5), rotation preserves the coefficient and conjugates the product label, so it preserves each central contribution separately.
Among fixed lists the only possible extra labels have order \(p\) modulo \(Z\), excluded for large \(p\) at fixed \(j\) by finite support.
The remaining diagonal terms give the Frobenius power, including \(j=0\).
This verifies the adaptation of [C2057 (11)](../../claims/Yin_C_A2057_v1.md#frobenius-congruences-for-the-laurent-polynomials) without any uniform exceptional set over all \(j\).

On a positive-measure set of a fixed support size \(r\), the determinant of \(H_0\) is the square of a nonzero Vandermonde determinant times the product of the masses.
Every larger minor vanishes there, hence identically by Laurent polynomial uniqueness.
Outside a common null set this fixes the rank and therefore the size of every finite fiber.
In the real case the leading singular matrix of order \(r+1\) is a Gram matrix, forcing the support into the zeros of a nonzero polynomial.
This last inference needs reality, whereas the general complex case assumes finiteness almost everywhere.

### Integral polynomial and weights

The factorization (6) makes \(H_0^{-1}H_l\) conjugate by \(V^{\mathsf T}\) to the diagonal of \(\lambda_i^l\), which verifies (7) over \(K\) and separability of \(P\).
At an irreducible of \(R\) the orders of the characteristic coefficients of all powers are bounded below by \(-r\) times the order of \(\det H_0\).
If the minimum order were negative, the largest index attaining it has a square term of strictly smaller order than every cross term at that index in the squaring identity.
No other index can drop below twice the minimum.
Iteration contradicts the bound, proving integrality in the Laurent unique factorization domain, including for the monic factors by Gauss's lemma.

The trace system (8) uses the Vandermonde matrix with unit weights, so it is nonsingular and interpolation recovers the actual masses.
The identities for every index then hold in one localization using the entries of \(C,w\).
After excluding the fixed denominators and discriminant, the second Vandermonde comparison needs (5) only at \(0\le j<r\).
The nodes \(\alpha_i^p\) remain distinct even with a zero node, and the reduced weights solve \(b^p=b\), hence lie in \(\mathbb F_p\).
For the characteristic polynomial of \(w(C)\) this forces each coefficient to be constant over \(\mathbb Q\), since a nonzero numerator-denominator minor survives reduction for all large primes.
Repeated weights cause no problem because the discriminant exclusions for complete splitting are made on the individual irreducible factors.

After clearing a fixed denominator on a root, the [ideal count of C2057](../../claims/Yin_C_A2057_v1.md#frobenius-congruences-for-the-laurent-polynomials) applies to its monogenic order of degree \(d\).
In a dyadic index range a small nonzero element generates a subideal of bounded relative index, yielding \(O(X)\) ideals up to index \(X\).
Complete splitting gives \(d\) independent choices per good prime in squarefree indices, so the resulting series dominates a positive multiple of \(\zeta(t)^d\) as \(t\downarrow1\), against the upper bound \(O((t-1)^{-1})\).
Thus \(d=1\).
Each weight is rational, hence fixed under all \(K\)-embeddings carrying one root of \(P_a\) to another.
Divisibility of \(w-w_a\) by \(P_a\) specializes away from null sets and positivity follows from the actual masses.

### Ranks, logarithms and the Gram case

The chosen minor has nonzero norm in the field of a root and its multiplication matrix over the monic quotient has entries in \(R\).
This proves simultaneous nonvanishing at all roots almost everywhere, while divisibility kills all larger minors.
The rank-zero convention contributes logarithm zero.
By the [circle integration and exterior power estimates of C2426](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates), the logarithm of each nonzero norm has finite nonnegative mean and the positive singular product dominates the selected minor.
After grouping the logarithms over each factor with its common weight, the integrable lower bound for the sum and uniform upper bounds on the summands control every negative part.
[C1511 (2)](../../claims/Yin_C_A1511_v1.md#singular-logarithms) gives the rank inequality and the omitted-zero estimate precisely at rank equality.
Joint spectral calculus provides equality for normal \(X\).
For square outputs the full logarithm instead uses C1511 (1), with a positive mass of determinant zeros exactly in the divisibility case.
Eisenstein at \(z\) in \(\mathbb Q[z]\) applies to \(y^D-z\) for every \(D\ge1\).
Only under injectivity does the resulting divergence directly give divergence for the omitted-zero logarithm.

For \(X=B^*B\), taking \(F=y\) and squaring the positive singular values gives (3).
The spectral identity \(P(u,X)=0\) permits the Chinese remainder interpolation of \(X^\dagger\), including value zero on the factor \(y\).
Each central denominator is invertible as an affiliated operator by the Haar null-set test.
Hence \(C=X^\dagger B^*\) has entries in \((\operatorname{Frac}\mathbb CZ)\mathbb CG\) and \(CBB^*=B^*\) since \(X^\dagger X\) is the projection onto the closure of the range of \(B^*\).
For torsion-free \(G\), [C2049 (2)](../../claims/Yin_C_A2049_v1.md#statement) applies with just \(Z\), including trivial \(Z\), giving integral rank and the asserted input-dependent power bound.

### Infinite real support and sources

The alternative in (4) applies when the set of fibers with finite support has measure zero, independently of torsion.
Infinite real support makes every leading Gram determinant positive almost everywhere and each is a nonzero integral Laurent polynomial.
The [Vandermonde identity and deletion inequality of C2191](../../claims/Yin_C_A2191_v1.md#leading-coefficients-in-the-group-ring) give, with the fiber mass \(k\) and \(d_l=V_l^{2/(l(l-1))}\),
\[
 \int\log d_l(S_z)\,dz\ \ge\
 \frac{\log(l!)-l\log k}{l(l-1)}\longrightarrow0 .
\]
The maxima are measurable as essential suprema under the product kernels because continuous tests attain the same supremum on their supports.
The logarithms decrease from a common upper bound, so monotone convergence applied to their differences from this bound proves the lower estimate.
The rescaled cosine polynomials are monic and their column bounds give the factor \(d/4\) after taking the limit, since \(\log(l!\,2^{l-1})=o(l^2)\).
This controls support and yields no estimate on near-zero mass for the infinite case.

The direct citations suffice for these uses.
Theorem 8.1 and the partial fraction argument on pp. 17–19 of the [BHS18 author version](../../literature/pdf/BHS18--author.pdf#page=18) support the comparison with Minton's univariate rational-function result.
Neither that theorem nor a uniform congruence over all indices is needed here.
The Burger and Valette attribution is through C2057, whose local ideal count was checked above, without a separate inspection of the original.
The comparison with [C2181 (1)](../../claims/Yin_C_A2181_v1.md#conditional-moments) concerns equal weight per multiset occurrence, which permits repetitions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2916_v1.md#statement) | All hypotheses and conclusions (1)–(4), including the injective test and torsion-free consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2916_v1.md#argument) | Entire proof, including conditional moments, rational weights, rank and logarithm comparisons, relative inverse, capacity and the cited interfaces. |
