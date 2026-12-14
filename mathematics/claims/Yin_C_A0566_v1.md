---
author: Yin
---

# Discrete valuations for the logarithmic Mahler measure on a torsion-free abelian group

This project deduction for Yin on 14 December 2026 UTC concerns the coefficient field in [S31](../strategies/Yin_S_A0031.md#mechanism) for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The main agent proposed bounding the splitting of a Laurent polynomial by exponent differences in several variables and products of roots in one variable.
The delegated researcher developed these arguments and the compatibility under subgroup inclusions.
The aim is to sum valuations over automorphism orbits without choosing an invariant order.

## Statement

Let \(K\) be any torsion-free abelian group, written additively, with group elements denoted by \(X^t\) in
\[
             R:=\mathbb ZK,\qquad F:=\mathbb Q(K):=\operatorname{Frac}R.
\]
Use the ordinary logarithmic Fuglede–Kadison determinant \(\ell_K\) in the left regular representation with group trace of mass one.
On a nonzero fraction it is the integral of the logarithm of the absolute value of the corresponding Fourier multiplier, which may be unbounded.
It is finite on \(F^\times\).

Let \(\mathscr P_K\) consist of the prime elements \(P\) of \(R\) with \(\ell_K(P)>0\), modulo multiplication by \(\pm X^t\).
Use the same letter for an associate class and a representative.
Put \(\omega_P:=\ell_K(P)\).
For \(0\ne f\in R\) define
\[
 v_P(f):=\max\{j\in\mathbb Z_{\ge0}: P^j\mid f\text{ in }R\},
 \qquad v_P(f/g):=v_P(f)-v_P(g)\quad(0\ne g\in R).
\]

1. Each \(v_P:F^\times\to\mathbb Z\) is a surjective discrete valuation, nonnegative on \(R\setminus\{0\}\) and zero on each \(X^t\) for \(t\in K\).
   Every fixed \(x\in F^\times\) has only finitely many nonzero values \(v_P(x)\), and
   \[
                       \ell_K(x)=\sum_{P\in\mathscr P_K}\omega_P v_P(x).
                                                                         \tag{1}
   \]
   The valuation ring \(\mathcal O_P:=\{0\}\cup\{x\in F^\times:v_P(x)\ge0\}\) equals the localization \(R_{(P)}\).
   It is a local principal ideal domain with maximal ideal \(P\mathcal O_P\) and residue field \(\operatorname{Frac}(R/PR)\).
   For every positive rational prime \(p\) the class of \(p\) occurs with weight \(\log p\), and
   \[
                  v_p\Big(\sum_t a_t X^t\Big)
                       =\min_{t:\,a_t\ne0}\operatorname{ord}_p(a_t)
                  \qquad(0\ne\textstyle\sum_t a_t X^t\in\mathbb QK).     \tag{2}
   \]
   Classes other than the rational prime classes have value zero on \(\mathbb Q^\times\).
2. For every \(\sigma\in\operatorname{Aut}K\),
   \[
       \sigma\mathscr P_K=\mathscr P_K,\qquad
       \omega_{\sigma P}=\omega_P,\qquad v_{\sigma P}(\sigma x)=v_P(x).
                                                                         \tag{3}
   \]
   In particular let any group \(J\) act by \(\beta:J\to\operatorname{Aut}K\), and put \(J_P:=\{j\in J:\beta_j P=P\text{ as classes}\}\).
   For any finite list \(x_1,\ldots,x_l\in F^\times\) one has
   \[
       \sum_i\ell_K(x_i)=
       \sum_{P\in J\backslash\mathscr P_K}\omega_P
          \sum_{J_P j\in J_P\backslash J}\sum_i v_P(\beta_j x_i),        \tag{4}
   \]
   taking one representative of each orbit.
   Only finitely many pairs of an orbit and a coset have a nonzero summand for any \(i\).
3. For every subgroup \(H\le K\), each \(p\in\mathscr P_H\) is a product up to a unit of finitely many **distinct** \(P\in\mathscr P_K\).
   These sets are disjoint for distinct classes of \(\mathscr P_H\), and
   \[
      \omega_p=\sum_{P\mid p}\omega_P,\qquad
      v_P|_{\mathbb Q(H)^\times}=v_p \quad(P\mid p).                    \tag{5}
   \]
   For all other \(P\) the restriction is zero.
4. Put \(\Sigma:=\{0\ne f\in R:\ell_K(f)=0\}\).
   The ring \(\Sigma^{-1}R=\bigcap_{P\in\mathscr P_K}\mathcal O_P\) is a unique factorization domain with prime classes represented exactly by \(\mathscr P_K\).

No countability, freeness or invariant order on \(K\) is required.

## Argument

### Logarithms on finitely generated subgroups

Every finitely generated subgroup \(L\le K\) is free abelian of finite rank by [Hungerford, Theorem II.2.1, p. 76](../literature/pdf/Hun74.pdf#page=102).
For a basis of \(L\) identify its group ring with the Laurent polynomial ring in the corresponding variables.
Over \(\mathbb Z,\mathbb Q\) or \(\mathbb C\) these rings have unique factorization by [Theorem III.6.14, p. 164](../literature/pdf/Hun74.pdf#page=190), since inverting the variables merely deletes those prime factors.
Units are monomials with unit coefficients, as the greatest and least exponents in each variable add under multiplication.
The same unit description and the domain property hold over \(K\), by taking the supports in any one identity inside a finitely generated subgroup.
We use no unique factorization assumption on \(R\).

Write a nonzero \(x=f/g\) using \(f,g\in\mathbb ZL\) and let \(r\) be the rank of \(L\).
The [Fourier formula of Den09](../audits/literature/Den09/Yin_U001.md#group-fourier-convention) identifies the logarithms of \(f,g\) with the integrals of their log moduli on \(\mathbb T^r\) for Haar probability.
In the left convolution convention the symbol of \(X^t\) is \(z^t\), and inversion of the torus coordinates preserves the source's integral.
Both logarithms are integrable by [the Laurent polynomial formula](../audits/literature/Den09/Yin_U001.md#mahler-measure), so the ratio is defined and nonzero almost everywhere.
This realizes \(x\) by multiplication by \(f/g\) with its natural domain.
Decomposition into right cosets of \(L\) gives the same multiplier on each copy and the group trace reads its spectral measure on the identity copy.
Thus
\[
                      \ell_K(x)=\ell_L(f)-\ell_L(g).
\]
In particular the value is independent of \(L\), is additive under multiplication and vanishes on every unit of \(R\).
An injective homomorphism of groups preserves the value by the same coset argument.

For \(0\ne f\in\mathbb ZL\) one has \(\ell_L(f)\ge0\).
Indeed, in one variable the [root formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) gives the logarithm of the absolute leading coefficient plus the sum of \(\log\max(1,|\lambda|)\) over the roots, after removing a Laurent monomial.
For several variables apply this formula in the last variable off the null set where its leading coefficient vanishes.
Integration bounds the result below by the logarithmic measure of that coefficient.
Iteration ends with a nonzero integer.

### Enlarging a finitely generated subgroup

Fix finitely generated \(L\le L'\le K\).
We need to bound the number of irreducible factors, counted with multiplicity, that an irreducible \(f\in\mathbb ZL\) of positive logarithm can have in \(\mathbb ZL'\), uniformly in \(L'\).
We also check positivity of the new factors, absence of repetitions and disjointness for distinct original primes.

Let \(D/L\) be the torsion subgroup of \(L'/L\).
By the structure theorem above, \(D/L\) is finite and \(L'/D\) is free abelian.
Lifting a basis of the latter splits off these extra variables.
Every divisor of \(f\) in \(\mathbb ZL'\) has width zero in each extra variable by additivity of widths, so up to a monomial it belongs to \(\mathbb ZD\).
Choose \(n\ge1\) such that \(nD\subseteq L\).
Multiplication by \(n\) embeds \(D\) into \(L\), sends \(f\) to \(f(X^n)\) and preserves nonunits and logarithms.
Here \(X^n\) means replacing every variable by its \(n\)-th power.
It therefore suffices to prove the assertions for
\[
                         S:=\mathbb Z[nL]\ \subseteq\ T:=\mathbb ZL,
               \qquad f(X^n)\in S .
\]
The case of an associate of a rational prime is immediate, since reduction at that prime still gives a domain.
In every other case \(f\) has at least two terms and is primitive, meaning its coefficients have greatest common divisor one.
It is irreducible over \(\mathbb Q\) in the Laurent ring.
Indeed clearing denominators and removing contents in a rational factorization would give a primitive integral factorization up to sign, since products of primitive Laurent polynomials are primitive by reduction modulo each prime.
This is the content argument of [Hungerford, Lemmas III.6.11–13, pp. 162–164](../literature/pdf/Hun74.pdf#page=188).

For \(h\in T\), let \(N(h)\) be the determinant over \(S\) of multiplication by \(h\) on the free module \(T\) with basis given by the \(n^r\) monomials representing \(L/nL\), where \(r:=\operatorname{rank}L\).
For \(h\ne0\),
\[
 N(h)(X)=\prod_{\zeta\in\mu_n^r} h(\zeta X),
 \qquad \ell_L(N(h))=n^r\ell_L(h),                                    \tag{6}
\]
where \(\mu_n\) is the group of complex \(n\)-th roots of unity and the first equality views \(S\) inside \(T\).
In fact at \(z\in\mathbb T^r\) specialize the basis multiplication matrix by sending \(X_j^n\) to \(z_j^n\).
The evaluations at \(\zeta z\) give left eigenvectors with eigenvalues \(h(\zeta z)\).
They are independent since their matrix is the finite character table times an invertible diagonal matrix.
Orthogonality follows by summing geometric series in each coordinate.
Taking determinants gives the equality on the torus and hence as Laurent polynomials, and integrating gives (6).

If \(h\) is any nonunit divisor of \(f(X^n)\) in \(T\), its norm is a nonunit, since otherwise the adjugate formula would make multiplication by \(h\) surjective on \(T\).
By multiplicativity \(N(h)\) divides \(f(X^n)^{n^r}\) in \(S\).
As \(L\to nL\), \(t\mapsto nt\), is an isomorphism, \(f(X^n)\) is prime in \(S\), so \(N(h)\) is associated there to a positive power of \(f(X^n)\).
This proves \(\ell_L(h)>0\) by (6) and excludes a common nonunit divisor of the images of two nonassociate primes.
Also \(h^2\) cannot divide \(f(X^n)\).
Shift the exponents of \(f\) so that in a variable \(X_j\) of positive width its least exponent is zero.
If \(h^2\) divides \(f(X^n)\), then \(h\) divides
\[
                    X_j\partial_j f(X^n)
                      =n(X_j\partial_j f)(X^n),
\]
where the derivative on the left acts after substitution.
Taking norms forces the prime \(f(X^n)\) of \(S\) to divide the right side in \(S\), as the norm of an element of \(S\) is its \(n^r\)-th power.
But this nonzero derivative has strictly smaller width in \(X_j\).
This proves the assertion on repetitions.

### Several independent exponent differences

The affine rank of a Laurent polynomial is the dimension over \(\mathbb Q\) of the span of differences of its support exponents.
Suppose \(f\) has affine rank at least two.
Every complex Laurent irreducible factor of \(f\) also has affine rank at least two.
Indeed a factor of affine rank one is up to a monomial a polynomial in \(X^u\) for a primitive lattice vector \(u\).
The Euclidean algorithm extends \(u\) to an integral basis by reducing its coordinates to a single one by invertible integer operations.
Using \(X^u\) as first variable, this complex irreducible is associated to \(X^u-\lambda\) for some \(\lambda\ne0\).
Every coefficient of \(f\) when expanded in the other variables is a rational Laurent polynomial in \(X^u\) vanishing at \(\lambda\).
Some such coefficient is nonzero, so \(\lambda\) is algebraic and its minimal polynomial divides all those coefficients.
Rational irreducibility would give affine rank one for \(f\), a contradiction.

Fix a complex irreducible factor \(g\) of affine rank \(k\ge2\).
Choose \(k+1\) affinely independent support exponents \(u_0,\dots,u_k\), each the unique maximizer of some real linear functional on the support.
For the first one use a generic functional.
At each subsequent step take a functional constant on the previous affine span and strictly larger at some other support point, then perturb it slightly to remove ties.
For any nonsingular \(k\)-by-\(k\) submatrix \(C\) of the matrix with columns \(u_i-u_0\) for \(1\le i\le k\), the number \(s\) of complex irreducible factors of \(g(X^n)\), counted with multiplicity, satisfies
\[
                               s^{k-1}\mid |\det C| .                  \tag{7}
\]

To prove this, use the [character argument of C528](Yin_C_A0528_v1.md#factoring-over-finite-sets-of-degrees) in the finite-rank lattice.
Normalize each Laurent polynomial up to associates by shifting its lexicographically least exponent to zero and making its coefficient one.
This normalization is multiplicative, and the characters \(\zeta\in\mu_n^r\) acting by \(X\mapsto\zeta X\) preserve it.
The normalized factors of the normalized \(g(X^n)\) form a single orbit without repetitions.
Indeed the product of one orbit of distinct factors is fixed, as is the complementary factor.
The invariant Laurent polynomials have exponents in \(nL\), so irreducibility of \(g(X^n)\) in \(\mathbb C[nL]\) forces the complementary factor to be a unit.

All factors have the same support after normalization.
The functional exposing \(u_i\) can be perturbed to have a unique maximizer \(v_i\) also on this common support, while still exposing \(u_i\).
A product has its unique maximizing exponent at the sum of the maximizing exponents.
The monomial used in normalization cancels in the differences, so
\[
                       s(v_i-v_0)=n(u_i-u_0)\qquad(1\le i\le k).
\]
The stabilizer of one normalized factor has order \(n^r/s\) and fixes every support monomial.
Its annihilator in \(L/nL\) has order \(s\).
Indeed sum the characters of the stabilizer over all residues, getting \(n^r\) from the trivial character and zero from every other one.
Summing in the other order gives the stabilizer size on the annihilator and zero elsewhere.

Consequently the map
\[
    (\mathbb Z/s\mathbb Z)^k\longrightarrow L/nL,\qquad
                a\longmapsto\sum_i a_i(v_i-v_0)\bmod nL
\]
is well defined with image of order dividing \(s\).
Its kernel has order divisible by \(s^{k-1}\).
For any integer lift of a kernel vector, \(\sum_i a_i(v_i-v_0)\in nL\).
Multiplying by \(s\) and cancelling \(n\) gives \(\sum_i a_i(u_i-u_0)\in sL\), so \(Ca\equiv0\bmod s\).
The kernel thus embeds into \(\mathbb Z^k/C\mathbb Z^k\) by \(a\mapsto Ca/s\bmod C\mathbb Z^k\) using integer lifts.
Changing the lift changes the output by a column combination of \(C\), and injectivity follows from nonsingularity.
The last quotient has order \(|\det C|\), as integer row operations reduce \(C\) to triangular form and successive reduction by the columns gives one residue range of length the absolute diagonal entry in each coordinate.
This proves (7).
Summing these bounds over the fixed complex factors of \(f\) with their multiplicities bounds the number of integral factors of \(f(X^n)\), since it stays primitive and each nonunit factor retains at least two terms over \(\mathbb C\).

### One independent exponent difference

For affine rank one, the same change of basis and a monomial shift give a primitive irreducible \(f\in\mathbb Z[T]\) of degree \(e\ge1\) with nonzero constant coefficient.
Here \(T\) denotes a single indeterminate.
Change sign if necessary so that its leading coefficient \(A\) is positive.
None of its roots is a root of unity.
Indeed otherwise irreducibility over \(\mathbb Q\) would give \(f\mid T^j-1\) over that field for some \(j\ge1\).
Primitivity puts the quotient in \(\mathbb Z[T]\) by the content argument.
Both factors have nonnegative logarithmic measure and \(T^j-1\) has logarithmic measure zero by the root formula.
This contradicts \(\ell_L(f)>0\).

For each root \(\lambda\) of \(f\), factor \(T^n-\lambda\) into monic irreducibles over \(\mathbb Q(\lambda)\).
For a factor of degree \(d\), the product \(\beta\) of its roots belongs to this field and satisfies
\[
                          \beta^n=\lambda^d,\qquad 1\le d\le n.       \tag{8}
\]
There are only finitely many possible values of \(A\beta\), uniformly in \(n\).
To see this, the numbers \(A\lambda_i\) for the roots \(\lambda_i\) of \(f\) are the roots of the monic integral polynomial \(A^{e-1}f(T/A)\).
Let \(C\) be its companion matrix.
Then \(A\beta\) is a root of the monic integer polynomial
\[
       \det(T^n I_e-A^{n-d}C^d)
               =\prod_{i=1}^e \big(T^n-A^{n-d}(A\lambda_i)^d\big).
\]
Its monic minimal polynomial is integral by the content argument and has degree at most \(e\) since \(A\beta\in\mathbb Q(\lambda)\).
All roots of that minimal polynomial have modulus at most \(A\max_i\max(1,|\lambda_i|)\).
The elementary symmetric sums therefore bound its integer coefficients in terms of \(f\) alone, proving finiteness.

For fixed \(\lambda,\beta\), (8) determines \(d/n\), since two different ratios would give a nonzero power of \(\lambda\) equal to one.
Thus \(d/n\) is bounded below by a positive constant depending only on \(f\).
Every irreducible rational factor of \(f(T^n)\) has a root \(\alpha\) with \(\alpha^n=\lambda\) for some root of \(f\).
It is divisible over \(\mathbb Q(\lambda)\) by the minimal polynomial of \(\alpha\) there, which is one of the factors in (8).
Its degree is therefore at least a constant times \(n\).
The total degree is \(en\), giving the required bound with multiplicities.
Extra independent Laurent variables do not introduce factors by the width argument.

### From finite factorizations to primes of the group ring

For an irreducible \(f\) of positive logarithm in \(\mathbb ZL\) with \(L\) finitely generated, choose a finitely generated overgroup inside \(K\) where the number of its irreducible factors is maximal.
Such an integer maximum is attained by the preceding bounds.
Every factor at that stage stays irreducible at every further finitely generated stage, since an additional splitting would increase the number and no nonunit can become a unit.
It is consequently prime in \(R\).
Indeed if it divides a product in \(R\), take a common finitely generated stage containing its original stage and the supports of the two terms and the quotient.
Primality there gives divisibility of one term in \(R\).
All factors have positive logarithm, occur only once and are disjoint from the factors of any distinct original prime class by the two-stage comparison, applied in a common stage.
If two elements supported in one stage are associates over \(K\), their monomial shift belongs to that stage by comparing any one pair of corresponding support points.

For any \(0\ne f\in R\), first factor it in one finitely generated stage.
The irreducibles of logarithm zero have no divisor of positive logarithm in \(R\) by nonnegativity and additivity.
Refine the finitely many remaining irreducibles as just proved.
This yields
\[
                    f=z\prod_{P\in\mathscr P_K}P^{a_P},
                  \qquad z\in\Sigma,\quad a_P\ge0,                   \tag{9}
\]
where the product has finite support.
Primality and the absence of these divisors in \(z\) imply \(a_P=v_P(f)\).
These exponents add under multiplication, so the definition on fractions is independent of the representation.
A sum of two elements divisible by \(P^j\) is again divisible by \(P^j\).
Clearing a common denominator gives \(v_P(x+y)\ge\min(v_P(x),v_P(y))\) for nonzero \(x,y,x+y\).
Together with \(v_P(P)=1\) this gives the discrete valuation.
Equation (9) gives (1) on nonzero integral elements and subtraction gives the finite sum for all fractions.

For any subgroup \(H\le K\), a prime of \(\mathbb ZH\) is irreducible in every finitely generated stage in \(H\) containing its support, since nonunits stay nonunits.
The same reasoning for one or two such primes of positive logarithm gives the finite distinct refinements and disjointness in part 3, using a common finitely generated stage inside \(H\).
Apply (9) over \(H\) to a numerator and denominator.
The elements of logarithm zero still have logarithm zero over \(K\), so the refinements give all the restricted valuations and the weights in (5).

### Localizations and the action

If \(v_P(f/g)\ge0\), cancel \(P^{v_P(g)}\) to obtain a denominator outside \(PR\).
This gives \(\mathcal O_P=R_{(P)}\), since every such fraction has nonnegative value.
Elements of valuation zero are precisely the units there.
Every nonzero ideal is generated by \(P^j\) for the least valuation \(j\) occurring in it, since division by \(P^j\) has nonnegative value on the ideal and gives a unit for a minimizer.
The unique maximal ideal is \(P\mathcal O_P\).
Reduction of numerator and denominator gives a surjection to \(\operatorname{Frac}(R/PR)\) with exactly this kernel.
For a rational prime \(p\), divisibility in \(R\) by \(p^j\) is coefficientwise divisibility, giving (2) after clearing integer denominators.
Only the rational prime classes divide nonzero integers by ordinary prime factorization and primality in \(R\).

By (9) a fraction with every valuation nonnegative has, after cancellation, a denominator in \(\Sigma\).
The converse follows from vanishing of every \(v_P\) on \(\Sigma\).
In this localization (9) is a factorization up to units.
Each \(P\) remains prime, since no element of \(\Sigma\) is divisible by it, and the valuations distinguish the classes and determine all exponents.
This proves part 4.

Finally an automorphism preserves the ring, the prime classes and the logarithm by relabeling the regular representation.
Divisibility is preserved in both directions, proving (3).
The stabilizer \(J_P\) is also the stabilizer of \(v_P\), since valuations of distinct classes are distinguished by evaluation on \(P\).
The classes \(\beta_j^{-1}P\) run over its orbit exactly once as \(J_P j\) runs through \(J_P\backslash J\).
Since \(v_P(\beta_j x)=v_{\beta_j^{-1}P}(x)\), grouping the finitely many contributions in (1) gives (4).

### Sources and scope

The algebraic inputs from Hungerford were checked in the local edition at the statements cited above.
We use the Fourier and Mahler formulas at the scope of [Den09, U001](../audits/literature/Den09/Yin_U001.md#den09-u001).
No height normalization is used.

A search on 14 December 2026 UTC for factorization in fractional powers and hereditary irreducibility located the following precedents.
The two bounds needed above were proved directly.
These references identify the existing results and the related calculation, without a new audit of their proofs.

* [Van der Poorten, Theorem, p. 287](../literature/pdf/vdP95.pdf#page=1) bounds factorization in fractional powers of a primary irreducible polynomial in characteristic zero which is not effectively univariate.
  The source uses separate degrees and permits separate power substitutions.
  In (7) the exponent is common and the estimate uses a minor of exponent differences, without assuming that the polynomial is primary.
* [Medvedev and Takloo-Bighash, arXiv v1, Proposition 32(2), p. 13](../literature/pdf/MTB16.pdf#page=13), with [Definitions 6](../literature/pdf/MTB16.pdf#page=4) and [25](../literature/pdf/MTB16.pdf#page=10), gives good heredity over \(\mathbb Q\).
  Thus if all roots of a polynomial over \(\mathbb Q\) are nonzero and none is a root of unity, some power substitution yields factors irreducible under all further power substitutions.
  This bounds the number of factors at every exponent by passing to a common multiple.
  The product of roots in (8) also occurs in the [proof of Proposition 16, p. 7](../literature/pdf/MTB16.pdf#page=7).
  Here the finite coefficient bound handles all the possible ratios in (8).

## Current assessment

[Selected decision](#decision-reviewed-abelian-primes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T06:14 |
| status | open |
| reason | The finite splitting bounds, the valuation formulas and their compatibility under arbitrary subgroup inclusions and actions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite weighted decomposition, local rings, prime valuations, orbit formula, subgroup restrictions and unique factorization after localization. |
| argument | [Argument](#argument) | Whole proof including (1)–(9), the finite norm, absence of repeated factors, both bounds and passage to arbitrary groups in the stated class. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#group-fourier-convention) | Trace and Fourier multiplier normalization on a finite-rank lattice. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Logarithmic integrability and the one-variable root formula, including roots on the circle. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1, p. 76, on finitely generated abelian groups and their quotients. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=190) | Theorem III.6.14, p. 164, on polynomial rings over unique factorization domains. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=188) | Lemmas III.6.11–13, pp. 162–164, on primitive polynomials and integer coefficients after division. |
| support | [C528](Yin_C_A0528_v1.md#factoring-over-finite-sets-of-degrees) | The orbit of the complex factors under multiplication of variables by roots of unity, verified here for the finite-rank lattice. |
| support | [vdP95](../literature/pdf/vdP95.pdf#page=1) | Theorem on p. 287 as the precedent for bounded factorization in fractional powers in several variables. |
| support | [MTB16](../literature/pdf/MTB16.pdf#page=13) | ArXiv v1, Proposition 32(2) with Definitions 6 and 25, for the precedent over the rationals. |
| support | [MTB16](../literature/pdf/MTB16.pdf#page=7) | Product of the roots of a binomial factor in the proof of Proposition 16, as in (8). |

### Decision reviewed-abelian-primes

| Field | Value |
| --- | --- |
| date | 2026-12-14T06:26 |
| status | proved |
| reason | Annihilators of the character stabilizers bound the number of multivariable factors. Products of roots give the separate bound in one variable. The finite refinements therefore stabilize at positive logarithm and give the equivariant valuations and localization stated here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite weighted decomposition, local rings, prime valuations, orbit formula, subgroup restrictions and unique factorization after localization. |
| argument | [Argument](#argument) | Whole proof including (1)–(9), the finite norm, absence of repeated factors, both bounds and passage to arbitrary groups in the stated class. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#group-fourier-convention) | Trace and Fourier multiplier normalization on a finite-rank lattice. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Logarithmic integrability and the one-variable root formula, including roots on the circle. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1, p. 76, on finitely generated abelian groups and their quotients. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=190) | Theorem III.6.14, p. 164, on polynomial rings over unique factorization domains. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=188) | Lemmas III.6.11–13, pp. 162–164, on primitive polynomials and integer coefficients after division. |
| support | [C528](Yin_C_A0528_v1.md#factoring-over-finite-sets-of-degrees) | The orbit of the complex factors under multiplication of variables by roots of unity, verified here for the finite-rank lattice. |
| support | [vdP95](../literature/pdf/vdP95.pdf#page=1) | Theorem on p. 287 as the precedent for bounded factorization in fractional powers in several variables. |
| support | [MTB16](../literature/pdf/MTB16.pdf#page=13) | ArXiv v1, Proposition 32(2) with Definitions 6 and 25, for the precedent over the rationals. |
| support | [MTB16](../literature/pdf/MTB16.pdf#page=7) | Product of the roots of a binomial factor in the proof of Proposition 16, as in (8). |
| review | [Independent finding R511](../audits/reviews/Yin_R_A0511_v1.md#finding) | All valuations, the two factor bounds, subgroup restrictions, source identification and separation of the proof from unrelated preprint errors. |
