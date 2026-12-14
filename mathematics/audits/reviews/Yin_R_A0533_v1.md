---
author: Yin
---

# Independent review of rational evaluation at a prime and the wreath product tests

## Finding

At 2026-12-14T09:33 UTC I independently reviewed for Yin the entire [C587 v1 candidate](../../claims/Yin_C_A0587_v1.md#decision-initial) dated 2026-12-14T09:30 UTC.
The unfiltered Git blob was `bba8a920885623266d6a74afdbbec4732e6ba37a`.
I worked in a separate agent context and took no part in developing the argument.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the two Task contracts, the project arguments and the source units before consulting the supporting project reviews and R508 as a format example.

The proof establishes all three assertions, the rank bound and its sofic variant, the coefficient conclusions and stable finiteness at the stated primes.
I found no unresolved mathematical dependency.
The proof leaves the reverse implication under \(D(G)\) alone unresolved in general.
The matrices in (3) have finite logarithms individually and no asserted uniform coefficient bound.
They give no divergence for a single matrix and settle neither Task.

### The two evaluations

The coefficients of a compatible system specify elements of \(\mathbb Z_p\) uniquely, and finite support at each precision is precisely the stated valuation condition.
Addition and convolution are determined separately in every finite reduction.
For \(A\) and for the lift \(F\), C469 part 3 gives full support under \(D(G)\).
Indeed a nonzero kernel would produce eigenvalue \(1/p\) of an integral matrix by lifting a modular left inverse, excluded by C469 part 2.
Full initial support gives full final support by polar decomposition and faithfulness in the finite matrix algebra.
In the completion the geometric series for \(AF\) and \(FA\) terminate modulo every \(p^a\), producing both sides of the inverse.
Thus \(BF(AF)^{-1}C=BA^{-1}C\) in each ring.
The upper right inverse block of the product pivot is \(A_1^{-1}C_1B_2A_2^{-1}\), which gives the required order.
The sum and negative constructions permit testing equality by a single difference.

For (5), \(S_a A=I-(pZ)^a\), and \(S_a\) evaluates the inverse to precision \(p^a\).
When \(x_p=0\) the congruence in C584 holds with multiplier \(BS_a\), one output row and \(n+1\) columns.
I checked C584 (1) directly on this input.
Write \(F_0:=\ker V\cap\ker Y\), \(D:=(\ker V)^\perp\), \(J:=\overline{\operatorname{ran}V}\) and \(Z_a:=(Y-BS_a V)/p^a\).
The integral saddle matrix kills \(F_0\oplus J^\perp\).
From \(D,E,J\) to \(J,E,D\) the diagonal maps are \(V|_D\), \(p^{-2a}(Y|_E)^*(Y|_E)\) and \(V^*|_J\), since \(Z_a|_E=p^{-a}Y|_E\).
The first output depends only on \(D\) and the second receives no contribution from \(J\).
These diagonal maps and their adjoints are injective, so triangular substitution identifies the full effective support.
Polar identification of the outer spaces permits the bounded triangular formula on that support with the inherited sum traces.
The logarithms add to \(2\big(\mathcal P_G(V)+\mathcal P_G(Y|_E)-a(\dim_G E)\log p\big)\), including empty corners with contribution zero.
The saddle determinant bound thus forces \(\dim_G E=0\) as \(a\) increases, since the positive logarithmic parts for \(V,Y|_E\) are fixed and finite.
For \(v:=\binom{-A^{-1}C}{1}\) the identity \(Vv=0\) gives \((I-V^\dagger V)v=v\), where \(V^\dagger\) is the relative inverse.
Thus the kernel projection of \(V\) fixes \(v\), whence \(Yv=0\).
This proves well-definedness and the image is the entire stated value ring.

If the residue vanishes, \(BC=pD_0\) and \(A^{-1}-I=pA^{-1}Z\) give (6) in both rings.
The least valuation of any nonzero completed value is a finite integer.
It drops by one at each division while the analytic rank stays fixed.
Left translation and scaling by a nonzero integer prime to \(p\) allow the selected coefficient to become one modulo \(p\) without changing rank or support size.

### Infinite cyclic coordinates and the determinant

Right coset decomposition preserves affiliated supports, actual inverses and singular laws under inclusion.
For (7) the \(j\)-th summand in the affiliated evaluation vanishes individually.
In the reduction, moving \(z_1^j\) past a label \(g\) on its left gives \(z_g^j g\), so the coefficient at the identity acquires the factor \(h\) and each other supported coefficient vanishes.
The empty product works for \(s=1\).
Each nonconstant coordinate ratio has infinite order, so its trace moments give Haar measure.
The polynomial \(1-t\) has zero set of measure zero and logarithmic integral zero by the one-variable Mahler formula.
The same determinant conclusion holds for products of conjugates by addition of the integrable logarithms in the abelian base.
If \(G\) is torsion-free, every torsion element of \(W\) projects to the identity and hence belongs to the torsion-free base.

The denominators are nonzero elements of a Laurent domain, and every finite computation involves only finitely many of its variables.
Translation preserves the multiplicative set, so left coefficients in the localized crossed product can be cleared simultaneously.
For \(X:=pQ_a h^{-1}\) the product \(D_aR_a\) equals \(h^{-1}(1-(-X)^a)h\).
Clearing both \(D_a\) and the coefficient of \(p^a\) in this identity gives (8) in \(\mathbb ZW\).
The first \(N\) entries before division in (9) are \(-L_a B'(p Z')^a\) and the last is \(L_aR_a-h_a\).
After the stated row operation the Schur term is
\[
       -p^{-a}h_a+p^{-a}L_a B'(A')^{-1}C'=-p^{-a}h_a.
\]
The pivot has finite logarithm by \(D(G)\), injectivity and boundedness.
Both it and \(h_a\) therefore have inverses with integrable positive logarithm.
The elementary shears belong to the same ring with their inverses, and sign conjugation identifies each determinant with its reciprocal.
This justifies elimination even for an unbounded pivot inverse.
The diagonal factors are units, giving injectivity and agreement with the omitted-zero convention.
The trace counts the \(s\) copies of the pivot and one scalar factor, yielding (3) in size \(sn+1\) for the normalized pivot of size \(n\).
The constant is fixed before \(a\) varies, so sufficiently large \(a\) contradicts \(D(W)\) whenever the map has nonzero kernel.

### The finite lamp argument

In the separating case the graph of \(\pi\) embeds \(G\) and conjugates the lamps by the required left translations.
Restriction of finite permutation tests gives soficity of the image, and products of finite models give soficity after adjoining an infinite cyclic factor, using finite cycles of increasing length.
This supplies infinitely many sites also when \(G\) is finite.
In the direct wreath product test each map is bijective by the permutation of the first coordinate and the translation of each fibre.
In the composite the contribution of the lamp at \(u\) in \(h^{-1}b\) goes to \(\sigma(u^{-1})\sigma(k)v\), equal on good sites to \(\sigma((k^{-1}u)^{-1})v\).
The contribution from \(k^{-1}c\) is unchanged.
There are finitely many required products and distinctness tests, so their exceptional fractions tend to zero.
A nontrivial top moves almost every first coordinate, while a nonzero lamp with trivial top acts without fixed points over every site separating its support.
This proves the needed assertion for finite cyclic lamps for arbitrary cardinalities.

For C559 the permutation replacement preserves the original coefficient norm bound on the operator norm.
After division by the number of sites, each fixed polynomial trace tends to its product trace by the word tests with actual adjoint permutations.
The C466 majorants vanish at zero and decrease to the logarithm elsewhere on the common Gram interval.
Thus imposing all the polynomial inequalities after these finite limits gives the determinant bound with the correct zero convention.
This uses \(D(G)\) alone on the first factor.

Write \(F_1:=\{1\}\cup D_0\).
The forbidden sites for the next \(u_i\) lie in the finite union of \(F_1^{-1}F_1u_j\) over earlier \(j\).
The disjoint translates therefore give independent strings by the identity coefficient in the direct sum of the lamps.
At each site this coefficient is \(1/l\) for the average and \(1-1/l\) for its complement.
The probability of any tie is bounded by \(\binom{d+1}{2}\max(1/l,1-1/l)^k\).
Symmetry proves the trace limit in (10).
For \(g\in S\), comparison with \(\pi(g)^{-1}\) in the translated event contradicts the comparison with \(\pi(g)\) in the original event, even for an involution.
Thus \(P(gPg^{-1})=0\), giving the asserted vanishing in the rational group ring.

Every projection coefficient has denominator dividing a power of \(l\), a unit modulo \(p\).
Consequently \(P f P=P\) after reduction, and the minus sign in the lower left block gives Schur complement \(1\).
Clearing a common denominator preserves modular invertibility, so C469 applies in the ambient group.
The analytic Schur complement has rank one, with the two summands supported on the orthogonal corners \(1-P\) and \(P\).
Hence \(P x_\infty P\) has rank \(\tau(P)\), bounded by the original rank.
The limit gives \(1/(d+1)\ge1/(2s-1)\), including \(P=1\) when \(d=0\).
In particular (6) rules out a nonzero kernel under the finite cyclic hypothesis.
A singleton fibre modulo the sofic radical supplies finitely many separating homomorphisms whose product separates that term from all the others, with the trivial target sufficient for a singleton support.

### Coefficients, fields and source scope

Affiliated elimination of the border gives the pivot and \(-x_\infty\), hence the claimed rank excess.
C582 (1) applies with \(k=\mathbb Q\) because the matrix inverse belongs to the actual regular closure.
Its proof uses \(D(G)\) for coefficient recovery independently of the bordered condition.
The prime comparison rules out each prime dividing both \(m\) and the least clearing denominator by applying the integral identity to that multiple.
For a lift \(F\) of the inverse modulo \(m\), the difference divided by \(m\) is \(BA^{-1}ZC\) with \(Z:=(I-AF)/m\).
This again has finite support, proving reduction at the entire modulus.
The order two and order three lamp subgroups of the order six base cover the odd primes and \(2\), respectively.

For \(A=XY\) the matrix \(YA^{-1}\) is a right inverse of \(X\) in the affiliated ring, hence also a left inverse by equality of the support traces.
Comparing each entry of \(YA^{-1}X\) with the corresponding constant proves the reverse identity after reduction.
The faithful multiplication representation of a degree \(r\) extension enlarges matrix size by \(r\).
For an arbitrary field the extra inverse variable keeps the selected nonzero coefficient nonzero in every residue field of the generated algebra.
After localizing the polynomial algebra on the independent generators at the common leading denominator, the field quotient is integral over it.
The monic equation for the inverse of each nonzero element then puts that inverse in the localized algebra.
A positive number of variables would leave a nonunit irreducible in the first variable, since only finitely many divide the denominator.
This proves the finite extension step locally.

The candidate gives that last argument without a source locator.
I verified its attribution to the [weak Nullstellensatz, Theorem 10.34.1(1)](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) for the finite type algebra over \(\mathbb F_p\).
The Claim should cite this identification as attribution for its local proof.
I found no other outstanding source issue.
I used the recorded source inspections below for their stated interfaces, including the corrections to the fraction argument in HS07, without a new audit of the original proofs.
I made no novelty judgment or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0587_v1.md#decision-initial) | The open decision of 2026-12-14T09:30 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0587_v1.md#statement) | Both evaluation directions, both wreath product hypotheses, the fixed size sequence, quantitative rank, sofic separation, finite support and all fields of the indicated characteristic. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0587_v1.md#argument) | Whole proof of (1)–(10), including the determinant and rank calculations, permutation models, composite moduli and specialization. |
| [Finding](#finding) | [C469](../../claims/Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Part 3 for both pivots and cleared denominators as in [R411](Yin_R_A0411_v1.md#kernel-determinants-and-arithmetic). |
| [Finding](#finding) | [C584](../../claims/Yin_C_A0584_v1.md#a-determinant-identity-and-the-rank-increase) | Equation (1) for the fixed rows at every precision, checked directly as in [R530](Yin_R_A0530_v1.md#finding). |
| [Finding](#finding) | [C584 proof](../../claims/Yin_C_A0584_v1.md#restriction-to-the-kernel) | Saddle matrix on the effective supports with inherited traces, independently of the other estimates in C584. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inclusion, ranks, spectral laws and inversion as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C434](../../claims/Yin_C_A0434_v1.md#infinite-cyclic-coordinates-and-a-weak-isomorphism) | Coordinate differences and circle formula as in [R376](Yin_R_A0376_v1.md#rational-determinants), independent of the group existence statement. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#argument) | Matrix entries, inverse logarithms and shear determinants as in [R456](Yin_R_A0456_v1.md#finding). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product with a sofic group as in [R503](Yin_R_A0503_v1.md#finding) and [R504](Yin_R_A0504_v1.md#finding). |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial tests with zero omitted as in [R410](Yin_R_A0410_v1.md#finding). |
| [Finding](#finding) | [C582](../../claims/Yin_C_A0582_v1.md#decision-reviewed-rank-closure-coefficients) | Rationality from (1), hypothesis (3), conclusion (5) and lifting by (12) as in [R527](Yin_R_A0527_v1.md#finding). |
| [Finding](#finding) | [C460](../../claims/Yin_C_A0460_v1.md#the-base-of-a-permutational-wreath-product) | Comparison with the regular action and GKP25 Theorem 3.6 at the countable scope checked in [R402](Yin_R_A0402_v1.md#filtration-limits). |
| [Finding](#finding) | [C580](../../claims/Yin_C_A0580_v1.md#decision-reviewed-simultaneous-detection) | Definition of the sofic radical by intersection of kernels only. |
| [Finding](#finding) | [HS07 triangular formula](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Proposition 2.24, author edition pp. 22–23, applied on the effective support in C584. |
| [Finding](#finding) | [HS07 logarithmic ring](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6, author edition pp. 3–7, applied to units in (9). |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite tracial adaptation of bounded multiplicativity used in both HS07 interfaces. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Omitted-zero convention and one-variable Mahler measure for \(1-t\) in arXiv v2. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Theorem 7.2.8 for closed affiliated sums and products in a finite tracial algebra. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Journal §§3–4, support projections, rank, relative inverses and matrix regularity. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Tag 00FV, item 00FW, attribution for the finite residue field argument proved locally. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Sum trace and scope of the torsion-free complex rank question. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, individual divergence and limits of a sequence with varying coefficient complexity. |
