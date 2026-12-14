---
author: Yin
---

# Independent review of discrete valuations for logarithmic Mahler measure

## Finding

At 2026-12-14T06:20 UTC I independently reviewed for Yin the entire [C566 v1 candidate](../../claims/Yin_C_A0566_v1.md#decision-initial) dated 2026-12-14T06:14 UTC.
Its unfiltered Git blob hash was `5fdb4b9838fdd2ccc5d14fc48ed4a9e8c26fc3b5`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and review assignment without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting [R471](Yin_R_A0471_v1.md#finding) for the character argument and a format example.

The proof establishes all four parts for every torsion-free abelian \(K\).
In (5) the valuations with zero restriction are precisely those outside the union of the sets of divisors of all \(p\in\mathscr P_H\).
The result concerns nonzero scalar fractions with the group trace of mass one.
It leaves the general matrix and group questions in A0006 open.

### Integrability and the group trace

The supports of the numerator and denominator generate a finite-rank free abelian subgroup \(L\), including rank zero for constants.
On its torus \(\log|f|\) and \(\log|g|\) belong to \(L^1\), so the zero sets of \(f,g\) are null and \(\log|f/g|=\log|f|-\log|g|\) is integrable.
The multiplier on its maximal domain is densely defined, as seen by cutting off where the modulus of the denominator is less than \(1/m\) and letting \(m\) tend to infinity.
The same cutoffs converge in graph norm on this domain.
They identify the multiplier with the closure of multiplication by the numerator times the inverse denominator.
The spectral projections act on each right coset exactly as on the identity coset, where the trace vector transforms to the constant function one.
This proves the formula for the trace integral even for unbounded ratios and arbitrarily many cosets.
Cross multiplication at a common finitely generated stage shows independence of the fraction representation, and the same coset argument applies to every group embedding in use.

For the root formula in Den09-U001, the mean of \(\log|1-az|\) vanishes for \(|a|<1\) by integrating the uniformly convergent logarithm series in real part.
On the boundary, rotation reduces to \(a=1\), and the finite mean for \(1-z^2\) equals both that for \(1-z\) and twice that mean by factorization and Haar invariance.
Factoring out the larger modulus gives the exterior case.
Thus each root contributes the stated nonnegative term after the leading coefficient is extracted.
The leading coefficient in the last variable has integrable logarithm in the other variables and vanishes only on a null set.
Fubini's theorem applies to the full logarithm, so induction gives the lower bound zero for every nonzero integral element.

### Comparing two lattices

The torsion subgroup \(D/L\) of \(L'/L\) is finite and \(L'/D\) is free, so the lifted basis splits \(L'\) over \(D\).
Additivity of the two extreme exponents in each extra variable confines all factors to \(\mathbb ZD\) up to units.
The same extreme exponents give the unit description at every stage, and every proposed inverse or zero product can be checked in one stage.
The embedding \(D\rightarrow L\) by multiplication by \(n\) thus preserves nonunits.
Even if an image splits further in \(T\), its factor count can only increase, and any repeated or common nonunit divisor would survive the embedding.

In (6) the \(n^r\) evaluations specialize the scalars in \(S\) identically.
The monomial basis gives the full character matrix of \(L/nL\) with nonzero column scalings.
This diagonalizes the multiplication matrix even when eigenvalues coincide.
Equality on the torus determines all Laurent coefficients by integration against the corresponding characters.
Every rotated logarithm has the same integral, giving the factor \(n^r\) in (6).

A unit norm would make multiplication invertible over \(S\), putting one in its image.
For a nonunit divisor \(h\), the nonunit \(N(h)\) divides \(f(X^n)^{n^r}\) in \(S\) and thus equals a positive power of the prime \(f(X^n)\) up to a unit.
This gives positivity and excludes a common divisor for two distinct original prime classes.
For the repeated factor test, shifting \(f\) multiplies the substituted polynomial by a unit of \(S\), preserving divisibility by \(h^2\).
With the least exponent shifted to zero, \(X_j\partial_j\) kills the lowest layer and multiplies the highest layer by a positive integer.
If \(h^2\) divided the shifted polynomial, the product rule would give \(h\) as a divisor of the result.
Taking norms would force \(f(X^n)\) to divide the derivative itself in \(S\), contradicting the strict decrease in width.
Rational primes remain prime directly because reduction modulo each prime gives a domain at every finitely generated stage.

### Uniform bounds on splitting

For affine rank at least two, an irreducible complex factor of rank one would become linear in a primitive lattice direction after removing a unit.
The nonzero root annihilates each rational Laurent coefficient in that direction.
Clearing monomials shows that its minimal polynomial is a common nonunit divisor defined over \(\mathbb Q\).
The original primitive irreducible would then be associated to that polynomial over \(\mathbb Q\), contrary to its rank.

For a complex factor \(g\) of rank \(k\ge2\), the least exponent of \(g(X^n)\) belongs to \(nL\), so normalization preserves irreducibility in \(\mathbb C[nL]\).
Both the product over one orbit of distinct factors and the complementary product are invariant, and the orbit product is a nonunit.
Thus the complement is a unit, giving transitivity without repetitions.
The normalized factors have identical supports since only coefficients change.
At each choice of a new exposed point there is a strict gap above the previous affine span, retained under a sufficiently small perturbation on the finite support.
One can avoid ties on both supports.
The unique maximizing term of the product cannot cancel, so subtraction removes the normalization shift and gives \(s(v_i-v_0)=n(u_i-u_0)\).

Each character in the stabilizer takes value one on every support exponent.
Summing the character values in both orders shows that the annihilator of the stabilizer has order \(n^r/(n^r/s)=s\).
Since \(s(v_i-v_0)\in nL\), the map from \((\mathbb Z/s\mathbb Z)^k\) is well defined.
Its image lies in that annihilator, so the kernel has order divisible by \(s^{k-1}\).
For a lift \(a\) in the kernel write \(\sum_i a_i(v_i-v_0)=nb\) with \(b\in L\).
Cancelling \(n\) gives \(\sum_i a_i(u_i-u_0)=sb\), and projection to the chosen rows gives \(Ca/s\in\mathbb Z^k\).
Modulo \(C\mathbb Z^k\) this homomorphism has trivial kernel by nonsingularity.
Unimodular row operations and reduction in triangular coordinates give the target order \(|\det C|\), proving the divisibility in (7) also for composite \(s\).
The bound is independent of \(n\), and primitivity excludes integral nonunit monomials from the factorization after substitution.
Consequently the total complex factor count bounds the integral count with multiplicities.

In rank one the primitive direction extends to a basis, and the nonzero constant term excludes a zero root.
A root of unity would force divisibility of \(T^j-1\) in \(\mathbb Z[T]\) by primitivity, contradicting positivity.
In (8) the signed constant term gives \(\beta\in\mathbb Q(\lambda)\).
The polynomial \(A^{e-1}f(T/A)\) is monic integral even for \(A>1\).
Since \(d\le n\), the companion matrix expression has integral coefficients, and \((A\beta)^n=A^{n-d}(A\lambda)^d\) makes \(A\beta\) a root.
Every conjugate has modulus at most \(A\max_i\max(1,|\lambda_i|)\), and its minimal polynomial has degree at most \(e\).
The bounded integer coefficients therefore give a finite set of possible \(\beta\).
For the same pair \((\lambda,\beta)\) two choices would give \(\lambda^{dn'-d'n}=1\), hence a single ratio.
The least of the finitely many positive ratios is positive.
For any irreducible rational factor choose a root \(\alpha\) and take \(\lambda=\alpha^n\).
Over \(\mathbb Q(\lambda)\) the minimal polynomial of \(\alpha\) divides both the factor and \(T^n-\lambda\), so the factor has degree at least this minimum times \(n\).
The degree sum \(en\) gives the bound including multiplicities.

### Passage to arbitrary subgroups, localizations and actions

The bounded set of factor counts is a nonempty set of integers and attains its maximum.
In any larger finitely generated subgroup a splitting would strictly increase it.
A divisibility witness for a product needs only finitely many additional exponents, so primality at the larger finitely generated stage gives primality in \(R\).
Two elements in one stage associated in \(R\) already differ by a sign and a shift in that stage by comparing corresponding exponents.
The comparison for two lattices thus gives disjoint square-free refinements.
For two primes of positive logarithm in \(\mathbb ZH\) one starts in a common stage inside \(H\), where they must be irreducible since nonunits persist.
Each \(P\) above \(p\) occurs once in \(p\) and never in any other prime class of \(\mathscr P_H\).
The factor of logarithm zero in (9) retains logarithm zero under enlargement and cannot contain \(P\) by nonnegativity.
Hence \(v_P\) reads exactly the exponent of \(p\) in the numerator minus that in the denominator, and additivity gives the weight sum.
This proves the full restriction and weight formulas in (5) without a cofinal sequence.

After cancelling all displayed copies of \(P\) in (9), primality excludes a further copy.
The resulting exponents add, extend by subtraction to fractions and satisfy the valuation inequality by clearing a common denominator.
Powers of \(P\) realize every integer value, and each \(X^t\) is a unit.
Applying (9) to the numerator and denominator gives finite support and (1).
Coefficientwise divisibility after clearing rational denominators gives (2) and the weight of \(p\) is \(\log p\).
Ordinary prime factorization excludes every other class on nonzero rationals.

Cancellation at \(P\) gives the localization at \(PR\).
The least value in any nonzero ideal gives a generator up to a unit, and reduction inverts precisely all nonzero denominator classes in \(R/PR\), with kernel \(P\mathcal O_P\).
Simultaneous cancellation leaves a denominator in \(\Sigma\) exactly for fractions of nonnegative value everywhere.
Each \(P\in\mathscr P_K\) remains prime because \(PR\) misses \(\Sigma\), while the residual factors in (9) become units.
The valuations distinguish these prime classes and force uniqueness.

Relabeling preserves both the trace and divisibility, giving (3).
Equality of \(\beta_j^{-1}P\) and \(\beta_{j'}^{-1}P\) is equivalent to \(j'j^{-1}\in J_P\), which gives precisely the cosets in (4).
Distinct valuations are separated by their values on a prime representative.
The union of the valuation supports of a finite list is finite, justifying the regrouping for any action.

### Source scope

I checked the cited statements in the local Hungerford printing and the Fourier conventions and integrability in Den09 arXiv v1, pp. 1–2 and 4–5.
I accept those inputs at the scopes below without a new audit of the original proofs.
Den09 mentions Jensen's formula on p. 1, and U001 gives the explicit root formula checked above.
The height assertion plays no role.
The argument from C528 is verified here for lattices of finite rank and requires no order preserved by the action.

I checked the stated precedents and the product calculation at the cited passages.
The theorem of van der Poorten assumes that the polynomial is primary and allows separate powers.
MTB16 states good heredity for global fields, hence for \(\mathbb Q\), which gives a bound for every exponent by substitution to a common multiple.
I use this as attribution only.
In particular, the [proof of Theorem 24 in arXiv v1](../../literature/pdf/MTB16.pdf#page=10) invokes Proposition 16 for an element called “rootless modtor” where that proposition assumes the stronger [“very rootless modtor” condition](../../literature/pdf/MTB16.pdf#page=6).
In the sense of [Remark 20](../../literature/pdf/MTB16.pdf#page=8), \(4\) in \(\mathbb Q\) has only finitely many proper roots modulo torsion since the exponent must divide its \(2\)-adic valuation of two, yet \(T^2-4\) is reducible.
This objection to that implication does not affect the product identity in Proposition 16 or the independent proof of the bound using (8).
I found no unresolved dependency or missing attribution for the uses in C566.
I did not audit the complete source proofs, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0566_v1.md#decision-initial) | The open decision of 2026-12-14T06:14 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0566_v1.md#statement) | All four parts for arbitrary torsion-free abelian groups, all subgroups and all actions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0566_v1.md#argument) | Whole proof of (1)–(9), including the multiplier domains, norm, both uniform bounds, maximal factor count, restrictions and localizations. |
| [Finding](#finding) | [Den09-U001](../literature/Den09/Yin_U001.md#group-fourier-convention) | Left convolution, inversion of torus coordinates and the trace of mass one. |
| [Finding](#finding) | [Den09-U001](../literature/Den09/Yin_U001.md#mahler-measure) | Integrable logarithms of nonzero Laurent polynomials and the root formula including unit-circle zeros. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1, p. 76, on finitely generated abelian groups, applied also to the quotient of two stages. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=190) | Theorem III.6.14, p. 164, over the integers and fields, with localization at the variables. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=188) | Lemmas III.6.11–13, pp. 162–164, on content, associates and irreducibility, with the Laurent argument checked directly. |
| [Finding](#finding) | [C528](../../claims/Yin_C_A0528_v1.md#factoring-over-finite-sets-of-degrees) | Orbit product of normalized factors and its invariant complement, also checked in [R471](Yin_R_A0471_v1.md#finding). |
| [Finding](#finding) | [vdP95](../../literature/pdf/vdP95.pdf#page=1) | Theorem on p. 287 as a comparison for (7). |
| [Finding](#finding) | [MTB16](../../literature/pdf/MTB16.pdf#page=13) | Proposition 32(2) as a precedent under [Definition 6](../../literature/pdf/MTB16.pdf#page=4) and [Definition 25](../../literature/pdf/MTB16.pdf#page=10) in arXiv v1. |
| [Finding](#finding) | [MTB16](../../literature/pdf/MTB16.pdf#page=7) | Product of the roots in the proof of Proposition 16, also used in [Lemma 21](../../literature/pdf/MTB16.pdf#page=9), as a comparison for (8). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the scalar conclusion. |
