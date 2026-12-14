---
author: Yin
---

# Independent review of the determinant bound over a bi-ordered quotient with abelian kernel

## Finding

At 2026-12-14T06:42 UTC I independently reviewed for Yin the entire [C568 v1 candidate](../../claims/Yin_C_A0568_v1.md#decision-initial) dated 2026-12-14T06:34 UTC.
Its unfiltered Git blob hash was `2d5df99d72b829084dcea93f085ebc82b69da00d`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and review scope, including the question of which order is used, without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting supporting project reviews and a format example.

The proof establishes (2) and (3) for the stated extensions, including the approximation by equivariant quotients of the kernel.
It also proves the three sufficient conditions, the omitted-zero bound at finite index and both examples.
The two alternatives can be used at different jumps of the order on \(B\).
Neither an order on \(G\) nor a splitting of the extension is needed.
The argument leaves the case of unrestricted actions and the general lower-bound questions in A0006 open.

One phrase in the [denominator calculation](../../claims/Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel) at line 404 needs clarification.
The homomorphism applied to the Dieudonné determinant is \(x\mapsto\ell_K(c(x))\).
Indeed the first coefficient of a product in C567 (6) has both a monomial factor and a conjugated coefficient, so \(c\) itself need not be multiplicative.
Taking \(\ell_K\) removes both effects.
Each side changes by the same signed quantity \((\operatorname{size} A)\ell_K(z)\), which can be negative for complex coefficients.
The invariance stated at the start of C568 already supplies this step.

### The scalar and the period bound

In a finitely generated enlargement of \(L\) the rational span of \(L\) meets the new lattice in a direct summand, since the quotient is finitely generated torsion-free abelian.
The intersection embeds in \(n^{-1}L\) for one positive integer \(n\).
A nonzero nonunit retains at least two support points there, and widths in the extra variables show that independent directions introduce no factors up to units.
I checked the complex calculation in C566 (7) for a single irreducible \(f\) of affine rank \(k\ge2\).
Normalization at a least exponent makes the product over an orbit of distinct factors of \(f(X^n)\) invariant, with invariant complement.
Irreducibility in \(\mathbb C[nL]\) forces one orbit with no repeats.
Its \(s\) members have identical normalized support.
The exposed differences satisfy \(s(v_i-v_0)=n(u_i-u_0)\), and their classes modulo \(nL\) lie in the annihilator of the stabilizer, of order \(s\).
The kernel of the resulting map from \((\mathbb Z/s\mathbb Z)^k\) has order divisible by \(s^{k-1}\) and embeds by \(a\mapsto Ca/s\bmod C\mathbb Z^k\) for the chosen nonsingular minor \(C\).
This gives a uniform bound without an integrality or logarithmic hypothesis on \(f\).
Every factor retains the \(k\) independent differences up to scaling, and directions constant on the original support have width zero on each factor.
The same rank conclusion holds for intermediate factors by additivity of widths.
Maximizing the factor count at a finite stage therefore gives stable factors, also when \(K\) is divisible.

If \(\beta_b f=aX^z f\), then \(b\) permutes the support differences.
Condition (1) fixes these differences under \(b^m\), so this power translates the support while retaining each corresponding coefficient.
Iteration of the equality gives the same translation since no nonzero translation preserves a nonempty finite subset of \(K\).
Hence \(a^m=1\), exactly the ambiguity in assigning the value on translates of a stable representative.
For a binomial every further factorization takes place on one line up to monomials.
Its two endpoint coefficients multiply separately in a common orientation, and reversing the orientation exchanges them.
Their product to power \(m\) thus agrees under refinements and scales by the \(2m\)-th power of a scalar.
Unique Laurent factorization at a common finite stage now gives (4), including invariance, before passing to fractions.

A periodic vector generates with its orbit an invariant free abelian group of rank \(d\le r\) on which the automorphism has finite order.
For a prime-order element \(I+3^uM\) in the congruence kernel, with \(M\) nonzero modulo three, the linear increment has valuation \(u\) away from prime order three and \(u+1\) at three.
The higher terms have valuation at least \(2u\) in the first case and at least \(\min(2u+1,3u)>u+1\) in the second.
This excludes every nonidentity finite-order element by taking powers.
For attribution I checked [Morris, version 1.0, Theorem 4.8.2, proof of Case 1, pp. 66–67](https://deductivepress.ca/IntroArithGrps-FINAL.pdf#page=82) at the odd prime three, as in [R497](Yin_R_A0497_v1.md#torsion-in-the-triangular-quotient).
An integral invertible matrix congruent to the identity modulo three has determinant \(1\), so that special linear calculation applies.
The same entrywise estimate appears in [C377 v5, (P6)–(P8)](../../claims/Yin_C_A0377_v5.md#a-torsion-free-congruence-group-at-every-prime).
Thus the cyclic group generated by this finite-order automorphism acts faithfully after reduction and has order at most \(3^{r^2}\), giving the asserted factorial bound.
The zero vector is fixed.
Finitely many separating maps distinguish every pair in a prescribed finite set, and the image in their product has finite rational rank.
A free abelian quotient is separated by its coordinates, and a common bound on periods gives a common multiple by taking a factorial.

### Ordered degrees and finite lattices

The quotient and all its subgroups are locally indicable by the power comparison of C517.
A nontrivial finitely generated subgroup of \(G\) either has a nontrivial image there or is free abelian of positive finite rank in \(K\).
C567 thus supplies the actual division rings in the crossed series and C513 puts their nonzero elements and inverses in the logarithmic ring.
For a subgroup containing \(K\), disjoint quotient cosets give independence over its division ring.
I checked the passage to the larger series by expanding within the convex intervals of \(N_0\) in \(H_0\) and of \(H_0\) in \(\pi(J)\).
A least occupied interval and then a least term give well-ordered support.
Multiplication agrees by finite contributions of interval pairs and the section factors in C567 (6).
Thus least entire homogeneous terms multiply.
The normalizer preserves the maximal proper convex subgroup of \(H_0\), and comparison of integral multiples gives the positive dilation on \(\Lambda\).
It follows that \(d\) is invariant under \(J\), additive on products and zero on \(D^\times\) and \(H\).

For C526 and C550 the lifted basis of \(L\) gives successive Laurent variables acting by automorphisms, with independent powers even if two lifts fail to commute.
This proves the two-sided Noetherian and Ore assertions by the same skew polynomial argument.
The fractions of this ring exhaust \(F_L\) by generation.
A primitive direction gives an infinite cyclic quotient of \(H_L\) with kernel \(H_{\ker\psi}\), so C513 gives the skew expansion even when this direction disagrees with the given order.
After shifting the least degree to zero the constant of a nonzero polynomial is a unit of the logarithmic ring.
C513 (2) and the width reduction of C523, also applied to the opposite ring, therefore give nonnegativity on full Laurent matrices and zero on invertible changes of basis.
The two free covers of C526 give the additive weight, and localization uses common right denominators in the kernel ring.
A primitive functional can preserve any finite list of strict signs by rational perturbation.
The resulting weights are bounded on each fixed module by the finitely many possible initial subsums in annihilators of its generators.
All dilations from \(H_L\) are one, so the positive limit functional of C526 gives \(d\) on the principal quotients without any nontrivial averaging.

I checked the rest of C550 with these inputs.
A direction separating the degrees of the annihilators makes the module finite over the kernel ring by reduction at both ends.
On a subquotient vanishing in that direction, the shift difference in C550 (7) is an injection between two copies of the same induced torsion module with that subquotient as cokernel.
Every additive weight therefore vanishes there, including the dimensions for all other directions.
This gives detection and, by pulling back the graph of an isomorphism, identification of surviving simple classes.
The equal-rank free restriction of the shift difference in C550 (8) gives the square contribution plus the induced target minus the induced source on the torsion quotients.
Triangularization with left common multiples and induction on rank then give generation by principal classes.
Width is continuous in the real direction and agrees with scaled cyclic dimensions at rational directions.
At the injective direction it is locally evaluation on a single lattice vector, so vanishing would force this vector to be zero and give vanishing at a nearby separating direction.
Hence \(W_L(P)>0\) for every simple class.

For one extra free generator \(u\), the expansion in its powers exists by C513 on the enlarged kernel.
Conjugation by the old cyclic lift preserves these degrees, since its commutator with \(u\) is in \(N\).
Constant coefficients of shifted vectors recover the old simple module, and a lifted basis is independent by comparing least terms in a putative relation.
A nonzero coefficient at degree \(k\) of an intertwiner gives transport by \(u^{-k}\) with the right module convention.
At finite index the sum over kernel cosets is a division ring by finite dimension and injectivity of right multiplication.
The induced localization restricts to translates, and the character projections separate them in characteristic zero.
Thus the factors form a single orbit under twists with equal multiplicity, and a common factor gives conjugate original classes by restriction and the graph test.
These implications compose since conjugation by elements of \(H\) preserves the intermediate lattices.
The converse uses inner conjugation after enlargement.
Twists are implemented by multiplying the regular basis by characters pulled back through \(\chi\).
They preserve both weights, whose totals are unchanged by induction on principal classes.
Consequently each factor preserves the ratio, while transport by \(j\) divides it by \(r_j\).

### The integer count and its stabilizer

If integral characters separate \(\Lambda\), their restrictions span the rational dual of the finite lattice \(L\) by the annihilator test.
A finite rational combination realizing \(\psi\) has bounded denominators on \(\Lambda\), so its nonzero image is cyclic.
Induction to the last stage has finite dimension.
Restriction of a chosen constituent to any intermediate stage contains exactly one orbit of classes under the lifts from \(H\), by restriction of the induced module and translation of a nonzero summand.
The stabilizer of the starting simple permutes only finitely many final classes.

Otherwise \(\pi(M)\le H_0\le J_0\), so (4) kills the action and the monomial factors in the product of first coefficients on \(D'^\times\).
It also kills the monomial from changing a lift under conjugation by \(\widehat J_0\).
Thus (5) is multiplicative, invariant, one on \(M\), and takes the \(2m\)-th power on scalars.
For the semilinear matrix \(A_t\) of right multiplication by \(t\), a basis change gives \(U^{-1}A_t\beta_t^{-1}(U)\), whose two basis contributions cancel after (5).
Replacing \(t\) by \(th\) for \(h\in M\) contributes the class of \(h^{d_1}\), which also disappears.

In C549 restriction is a direct sum over the finite coset basis.
Averaging a splitting works since the order of the finite quotient is invertible in the complex scalars.
The character maps to twists of a simple quotient have joint kernel zero by finite character orthogonality.
The twists act transitively with equal multiplicity, giving \(re d_1=n d_0\).
The stabilizer of size \(n/r\) lies in the kernel of \(\zeta\mapsto\zeta^{2m d_1}\) on \(\mu_n\).
Each nonempty fiber on classes therefore has size \(\gcd(n,2m d_1)/(n/r)\le 2m d_0/e\).
This bounds both the multiplicity and the orbit under the starting stabilizer, uniformly by inducing directly from the starting stage.
Exact induction makes the selected multiplicities nondecreasing for a fixed input and the sum over its simple factors bounds them.
Any finite set of distinct transported counts can be distinguished on finitely many tests at a common stabilized stage.
This proves finiteness of the orbit of the function itself.

If \(aT_C\cap bT_C=arT_C\) for nonzero \(a\) and a denominator \(b\), then left multiplication by \(a\) injects \(T_C/rT_C\) into \(T_C/bT_C\).
This gives a count-zero denominator \(r\).
After localization finite sets generate principal right ideals by working at a common cyclic stage.
An element of least count in a nonzero ideal generates it, since a common left divisor generating its sum with any second principal ideal has the same count and the remaining right factor is a unit.
Clearing column denominators and triangularizing proves the full matrix inverse test.
No inequality for the count of a sum is used.

The two consecutive maps starting at \(S_{L'}\) first localize at a primitive direction and then extend coefficients, using powers of the same lift.
The latter step tensors right vector spaces with \(D'\), preserving finite dimension and exactness.
Compatibility of \(v_{L'}\) and its invariance under \(H\) follow on principal classes and then by generation.
Two positive classes have a common constituent at one late cyclic stage.
After adjoining the degree of its generator lift, adjoining the degrees from the finitely many change-of-basis and intertwining matrices and their inverses leaves the cyclic image unchanged.
The smaller division ring is preserved by the lift because \(H/N\) is abelian.
The two invariant flags for both powers \(t_C^{\pm1}\) and the quotient isomorphism descend by the same matrix identities.
The common nonzero subquotient there suffices for C550, without assuming simplicity survives arbitrary coefficient extension.

This proves that the positive support at each \(L'\) is one \(H\)-orbit, with constant count there and ratio \(a(P)\) by induction from \(P\).
The stabilizer of \(P\) permutes a finite list after the coefficient extension, and fixing its selected constituent leaves only finitely many transports of \(v\).
Inner invariance gives \(H\le J_v\), so \(J_v\) has finite index in the stabilizer \(J_{[P]}\) of \(H\cdot P\) inside \(\widehat J_0\).
A simple term of ratio \(a\) can contribute only for \(r_j=a/a(P)>0\).
At that dilation, passing to a common finite lattice leaves only transports by \(\widehat J_0\).
The stabilizer of the detected orbit there contains \(J_v\) and preserves its weight, hence also the original weight on \(L\).
It is therefore contained in \(J_{[P]}\), giving finite support on \(J_v\backslash J\).

### Ordered sites and the logarithmic inequality

The outer group \(J_v/H\) has the order from \(\pi(J_v)/H_0\).
For C549 (8) the coefficient ring is right Noetherian by the principal ideal argument.
Its count is invariant under the lifts and the section factors are units in \(H\).
In C526 finite lifts of a leading coefficient submodule permit reduction through an infinite cut because the corrections have well-ordered support and each accumulated multiplier is a single series.
Each restart strictly enlarges the coefficient submodule.
This gives maximal representatives and finite covers of the induced submodule filtrations.
Paired quotients at \(g\) and \(g^{-1}\) differ by conjugation and have equal weight.
Infinitely many nonzero pairs would yield a strictly increasing chain on one of the two Noetherian sides.
Maximal representatives exclude missing contributions at cuts.
The resulting additive weight on the Serre class agrees with the leading count on scalars and hence on full matrices by right common multiples and column reduction.

On \(G/H=B/H_0\) the left action preserves order, and the free right action of \(J_v/H\) preserves order in each variable.
Well-ordered input supports give finitely many pairs per output by taking successive nondecreasing subsequences.
Coefficients from \(E\) act at \(sH\) by conjugation by \(s^{-1}\) into \(E\subset D\), and a group element inserts only a unit in \(H\).
Thus \(E*B\) preserves the coefficient module.
The site diagonal of a positive presentation retains exactly the letters fixing that site and conjugates the constants as well.
Its invertible constant gives invertibility over \(F\) by elimination in the larger series division ring.
Away from finitely many \(J/H\)-orbits all retained letters are conjugated into \(N\), so the inverse is already over \(D\).
Within one such orbit, \(sj^{-1}H\) gives the block conjugated by \(j\), with its smaller orbit indexed by \(J_v j\).
Finite support and the count-zero test leave only finitely many exceptional smaller orbits.

In the complementary inverse every unmatched step of a longer path advances strictly and matching steps preserve strict inequalities.
The finite alphabet subsequence argument therefore excludes descending endpoints and infinitely many paths to one endpoint.
Elimination on the complement works on both modules, leaving a finite full matrix over the outer series ring.
Inverting each diagonal orbit block with invertible constant uses nonnegative outer degrees.
Corrections through another orbit advance strictly, so interleaving cannot change the site diagonals.
This gives the sum of their determinant counts.

For a rational scalar the image modulo the coefficient module is a subquotient of the presentation cokernel, since the endpoint matrices over \(E\) preserve the appropriate modules.
Applying this also to inverses gives commensurability.
The triple intersection gives additivity of the relative index, with nonnegative sign on \(A\) by inclusion.
Shears are conjugate to their inverses by a sign and group units and permutations preserve the module in both directions.
For a pivot the augmented matrix with last row \((-u,0)\) has invertible constant since \(uw\ne0\).
Subtracting the original index gives the count on the restriction of the normalized pivot, with both endpoint matrices conjugated at the site.
The omitted factors in (7) are in \(D^\times\), killed under every relevant conjugation.
Summation thus gives (8) for each chosen count.

Transporting each positive ratio \(a\) in one dilation class by \(j_a\) with \(r_{j_a}=a/a_*\) preserves the logarithmic weight.
Induction to the common lattice preserves the total and puts every factor at ratio \(a_*\).
For \(P\) in this signed support, only \(j=k j_a\) with \(k\in\widehat J_0\) can detect the original terms at \(a\).
The \(k\) taking a given class into \(H\cdot P\) form a single set \(J_{[P]}k_0\) if nonempty.
Thus (8) counts the signed multiplicity on \(\widehat J_0\cdot P\) with factor \(e_P[J_{[P]}:J_v]>0\).
Logarithmic weight is constant on this orbit.
Adding the resulting inequalities gives \(d(X)\ge0\), including empty support and zero ratios.

A product of nonnegative degrees dominates each factor.
Consequently deleting letters outside a convex subgroup gives exactly the normalized restriction, and changes occur only at the finitely many letter jumps.
The least \(N\)-coset of each factor in (7) is the corresponding lower restriction because the normalized series has nonzero constant.
Summation telescopes from \(E\) to the full pivot, proving (2).
For the finitely generated support subgroup the upper and lower jump subgroups are determined by comparison of powers and restrict by intersection.
A normalizer preserving the restricted upper subgroup preserves the ambient one by applying the power bounds to a positive element of the jump and its conjugate.
An ambient dilation fixing any nonzero restricted degree is one.
Thus both alternatives pass to the subgroup wherever used.
Compatible lifts preserve the series and right cosets preserve both logarithms.

### Equivariant quotients and the two examples

Localizing at all translates of finitely many denominators is sufficient.
Addition and multiplication of series use finite sums at each degree, and inversion needs only the extra inverse of the first coefficient and its translates.
Including the nonzero numerators of these coefficients and the pivots in the finite list makes all required inversions valid eventually.
Equivariance preserves the translates and the images of the lifts preserve the section factors.
The coefficient map can shrink supports but preserves all designated first terms and every zero relation.
The specialized matrix is therefore eventually full with the chosen expression for \(c(A_i)\).

For fixed \(f\) the support remains distinct eventually, so \(l,H_f\) are fixed.
At each finite lattice, a separating integer direction gives a Laurent polynomial with those same data on every translated circle.
I checked [Dobrowolski, 2017, Theorem 1.1, p. 484](../../literature/pdf/Dob17.pdf#page=1) for nonmonic complex polynomials.
After removal of a monomial the threshold \(H_f e^{-x}\) gives exponent \(1/(l-1)\) for \(l\ge2\) and constant bounded by \(6l\).
Above \(\log l\) the upper tail is empty, and below it the bound in C542 (4) exceeds one.
A single term has constant modulus.
Integration in the torus variables uses translation invariance.
This gives a uniformly integrable logarithm, so weak convergence on the common compact interval gives (9) by truncation, separately for numerator and denominator.

For a group-ring matrix the Gram moments agree eventually at each fixed order since nonidentity quotient degrees remain nonidentity and the other tests are on finite subsets of \(K\) including the identity.
Coefficient sums bound the spectra uniformly.
The infimum over continuous regularized logarithms gives upper semicontinuity of the ordinary logarithm in the required direction, with the factor \(1/2\) on Gram spectra.
No convergence of omitted-zero logarithms under specialization is required.
Left clearing now gives (2) for the finite crossed product by the homomorphism specified above.

For an integral matrix of rank \(r>0\), the absolute value of a full \(r\)-square submatrix on its spectral space for \([x,\infty)\) gives a lower norm bound \(x\) on the same input coordinates of the full matrix.
This space meets the full spectral space for \([0,x)\) trivially.
Subtracting the large masses from equal positive ranks and integrating proves the omitted-zero comparison with the minor.
C567 (5) gives the finite sum of prime losses.
Rank zero gives zero, and restriction to a subgroup of finite index multiplies every spectral trace and the omitted-zero integral by that index by right translation of the cosets.
Only the lower bound zero is asserted on the extension.

For the free group the different generators in adjacent syllables force exactly one letter from each in the indicated coefficient, also for negative powers.
Multiplication on either side by a series with constant one preserves the first nonzero homogeneous part of a difference.
Every finite-index subgroup contains powers of both lifts and meets \(K\) in a full lattice.
A bi-order would give the nonzero monotone character of C517 on that lattice, with largest proper convex kernel and hence a positive scaling under both powers.
The two unipotent powers have distinct left eigenlines, excluding this possibility.

For the translation example the displayed eigenvector is nonzero by distinct support and has eigenvalue \(\zeta\) under \(u\).
Conjugating \(u\) by the eigenvector thus gives \(\zeta^{-1}u\).
The \(n\) linear factors of \(u^n-2\) yield \(n\) isomorphic simple quotients, each of dimension one over \(E\).
Invariance of a multiplicative function taking a fixed positive integer power \(q\) on scalars would require \(\zeta^q=1\) for all these roots and all \(n\).
This disproves the uniform count bound in this example.
The inverse images of finitely generated subgroups of \(\mathbb Q\) still suffice for each input matrix and have cyclic or trivial quotient, so the determinant inequalities survive.
Inversion of a nonzero cyclic kernel likewise contradicts conjugation invariance of a bi-order and is allowed by the finite rank case.

### Source coverage and limits

I checked the project arguments at the substitutions above and used the cited reviews for unchanged supporting results at their recorded scopes.
In particular I used the [ordered series foundation](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification), the [Hughes-free comparison](../literature/JZLA20/Yin_U001.md#key-induction) with its [source clarifications](../literature/JZLA20/Yin_U001.md#source-corrections), the [affiliated logarithms](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the [Fourier conventions](../literature/Den09/Yin_U001.md#group-fourier-convention).
The direct check of Dobrowolski covered the statement and its parameters, and the Morris passage identifies the congruence calculation proved in C568.
I found no unresolved mathematical dependency or remaining attribution issue at this scope.
I did not re-audit the complete external proofs, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0568_v1.md#decision-initial) | Open decision of 2026-12-14T06:34 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0568_v1.md#statement) | Both alternatives at each jump, equivariant quotients, (2)–(3), three sufficient conditions and the finite-index consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0568_v1.md#argument) | Whole proof including (4)–(9), the order and coefficient changes, arbitrary cardinality, specialization and both examples. |
| [Finding](#finding) | [C567](../../claims/Yin_C_A0567_v1.md#statement) | Actual ranks, positive letters, lifts in (6), choice of first coefficients and the prime estimate (5) as in [R512](Yin_R_A0512_v1.md#finding). |
| [Finding](#finding) | [C566](../../claims/Yin_C_A0566_v1.md#several-independent-exponent-differences) | The complex proof of (7) and the [lattice reduction](../../claims/Yin_C_A0566_v1.md#argument) as in [R511](Yin_R_A0511_v1.md#finding). |
| [Finding](#finding) | [C525](../../claims/Yin_C_A0525_v1.md#finitely-many-jumps) | Real jump quotients, finite changes and telescoping as in [R468](Yin_R_A0468_v1.md#finding). |
| [Finding](#finding) | [C525 on orbits](../../claims/Yin_C_A0525_v1.md#the-orbit-argument-and-its-general-hypotheses) | Ordered sites, [elimination](../../claims/Yin_C_A0525_v1.md#solving-away-the-other-cosets) and [relative index](../../claims/Yin_C_A0525_v1.md#the-relative-index-of-a-full-matrix) with coefficients in \(E\) and right group \(J_v/H\). |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Finiteness and multiplicativity for the division rings, cyclic expansion and (2) there as in [R456](Yin_R_A0456_v1.md#finding). |
| [Finding](#finding) | [C523](../../claims/Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials) | Width reduction for the cyclic kernels as in [R466](Yin_R_A0466_v1.md#finding). |
| [Finding](#finding) | [C526](../../claims/Yin_C_A0526_v1.md#cosets-and-the-coefficient-domain) | Ore property, cyclic module weights and the limit over finite sign conditions as in [R469](Yin_R_A0469_v1.md#finding). |
| [Finding](#finding) | [C526 on series](../../claims/Yin_C_A0526_v1.md#reduction-of-series-modulo-a-submodule) | Maximal representatives, paired filtrations, additivity and the determinant calculation over the localized ring. |
| [Finding](#finding) | [C549](../../claims/Yin_C_A0549_v1.md#argument) | Induction, count stabilization, orbit index, localization and series weight as in [R492](Yin_R_A0492_v1.md#finding), with both new bounds checked here. |
| [Finding](#finding) | [C550](../../claims/Yin_C_A0550_v1.md#argument) | Simple classes, divisor generation, weights, induction and common factors as in [R493](Yin_R_A0493_v1.md#finding), with the changed coefficient inputs. |
| [Finding](#finding) | [C551](../../claims/Yin_C_A0551_v1.md#argument) | Rational direction, finite descent, stabilizers, orbit calculation, signed summation and subgroup arguments as in [R494](Yin_R_A0494_v1.md#finding), using the order on \(B\). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup laws and rational inverses as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C542](../../claims/Yin_C_A0542_v1.md#one-variable-in-a-determinant) | Estimate (4) for \(l\) separated exponents, with [R485](Yin_R_A0485_v1.md#finding) and [Dob17, Theorem 1.1](../../literature/pdf/Dob17.pdf#page=1). |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#stabilization-and-iteration) | Equal positive rank comparison with any full minor as in [R452](Yin_R_A0452_v1.md#finding). |
| [Finding](#finding) | [C517](../../claims/Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) | Nondecreasing character on the ordered lattice and local indicability as in [R460](Yin_R_A0460_v1.md#finding). |
| [Finding](#finding) | [C393](../../claims/Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) | Magnus coefficient calculation in the free group example as in [R334](Yin_R_A0334_v1.md#finding). |
| [Finding](#finding) | [C521](../../claims/Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Finite alphabet subsequence argument in C525 and C567 with the [source check in R464](Yin_R_A0464_v1.md#sources-and-limits). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed matrix trace, zero omitted and scope of the restricted conclusions. |
