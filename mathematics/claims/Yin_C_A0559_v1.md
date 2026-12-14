---
author: Yin
---

# A torsion-free nonsofic group satisfying both complex strong Atiyah and the determinant bound

The main agent for Yin developed this argument on 14 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S29](../strategies/Yin_S_A0029.md#mechanism).
The [finite test of C558](Yin_C_A0558_v1.md#statement) lets us retain complex rank constraints when separating the determinant bound from soficity.
A diagonal choice of machine also gives a finite presentation and a word with different implications for the two classes of groups.

## Statement

There is a **two-generator torsion-free nonsofic group** \(G\) such that, for every \(l\ge1\),
\[
 \begin{split}
       \mathcal P_{G^l}(A)&\ge0
                          &&(A\in M_k(\mathbb Z[G^l]),\ k\ge1),\\
       \operatorname{rk}_{G^l} T&\in\mathbb Z
                          &&(T\in M_{m,n}(\mathbb C[G^l]),\ m,n\ge1).
 \end{split}                                                       \tag{1}
\]
Use left convolution, the sum of the group traces on the matrix diagonal, the integral of the logarithm over **positive** singular values for \(\mathcal P\), and the trace of the range projection for rank.
Thus the omitted-zero determinant is at least one, including for singular integral matrices.
The division closure of \(\mathbb C[G^l]\) in the affiliated algebra is a division ring.

The following strengthenings hold simultaneously.

* The first conclusion in (1) holds on \(G^l\times H\) for any sofic group \(H\).
  Both conclusions hold there if every finite multiplication table in \(H\) embeds in some
  \[
                          U_d=I+3M_d(\mathbb Z_3),                  \tag{2}
  \]
  with the size \(d\) allowed to depend on the table.
  Here and below a finite table embedding means an injection on the specified finite set respecting all specified products, and the groups in (2) are taken as discrete.
* The word problem of \(G\) can be taken low, with Turing jump of degree \(0'\).
  Alternatively it can be of any given Turing degree at least \(0'\).
* One can specify by an algorithm a finite presentation on two letters and a word killed by **every sofic quotient**, with or without torsion, and surviving in a quotient satisfying (1) and the extra product conditions with low word problem.
  In particular the latter quotient can be selected using the halting set as oracle.

The finite presentation is for the source of the quotient map.
We do not claim a finite presentation or a computable word problem for the nonsofic group.
The proof gives neither a general positive answer to A0001 nor a general lower bound in A0006.

## Argument

### Polynomial tests for the two assertions

Write \(D(J)\) for the first inequality in (1) on an individual group \(J\).
Represent a marking by the bits of the normal subgroup in a free group, as in [C466](Yin_C_A0466_v1.md#statement).
A set is effectively closed when its complement is a computably enumerable union of finite patterns of bits.
The polynomial trace tests of [C466, (2)–(3)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) show that \(D(G^l)\) for every \(l\ge1\) is effectively closed.
A group word on a product is tested at the identity by testing its coordinates.
Each test uses finitely many bits and the trace inequality is rational.

If \(D(J)\) holds and \(H\) is sofic then \(D(J\times H)\) holds.
For a fixed matrix and a fixed polynomial test, replace the finitely many \(H\)-labels by permutation matrices from a sofic approximation, with unity for the identity and adjoints for inverses in taking the Gram matrix.
The result is an integral matrix over \(J\) and its operator norm is at most the original sum of absolute coefficients, since each replaced monomial has norm at most one.
Hence the same majorant from C466 is valid on its Gram spectrum.
Dividing the trace by the permutation set size gives a nonnegative test.
Each monomial trace tends to its original product trace because a word in the permutation matrices has normalized trace tending to the identity bit of its value in \(H\).
Taking limits and then applying all the polynomial tests proves the assertion.
Only finitely generated subgroups of \(H\) are needed.

On a group \(J\) with \(D(J)\), integrality of all complex ranks is also expressible by effective closed conditions.
Here are the details.
For a square integral word matrix \(A\) of size \(k\), take an integer \(M\ge1\) bounding the square of the sum of absolute coefficients, counted before evaluating the words.
Let \(X=A^*A\), let \(\nu\) be its nullity and put \(t_n=\operatorname{tr}(I-X/M)^n\).
For \(n,j\ge1\),
\[
   0\le t_n-\nu
           \le 2 k M/j+k(1-2^{-j}/M)^n .                          \tag{3}
\]
Indeed \(D(J)\) bounds the negative logarithmic integral of \(X\) on the positive spectrum by \(k\log M\), so the mass in \((0,2^{-j}]\) is at most \(k\log M/(j\log2)\).
On the remaining positive spectrum the integrand is bounded by the power on the right.
The rational intervals for \(\operatorname{rk} A=k-\nu\) obtained from (3) have arbitrarily small widths and their endpoints depend on finitely many word tests.
For any specified positive integer \(e\), require every interval to meet \(e\mathbb Z\).
This is an effective family of finite constraints and is equivalent to rank in that lattice under \(D(J)\).

Enumerate monic irreducible integer polynomials \(f\) of degrees \(e\ge1\).
Irreducibility can be tested by finite search, since any monic factor over the rationals has integer coefficients by the primitive polynomial lemma and their absolute values are bounded by the elementary symmetric sums in the common root bound \(1+\max_i |f_i|\).
For the integer assertion on factors one may take the minimum prime valuation of their coefficients.
It is additive under multiplication by reduction of the scaled polynomials modulo that prime and is nonpositive on monic factors, hence zero here.
For each square integral word matrix polynomial in one scalar variable replace the scalar by multiplication by \(x\) on \(\mathbb Z[x]/(f)\) in the power basis.
Require the rank of the resulting integral matrix to lie in \(e\mathbb Z\).
Over the complex numbers the change of basis at the \(e\) distinct roots gives the sum of the \(e\) ranks at those roots.
A constant invertible change of coordinates preserves regular rank.
By [C469, part 1](Yin_C_A0469_v1.md#statement) the summands are equal.
Thus the conditions hold precisely when the ranks over the algebraic numbers are integral.
Indeed take a primitive element of the number field of the entries, scale it to be integral, express the entries in its power basis, clear denominators and pad rectangular matrices by zeros.
The primitive element can be taken as an integer linear combination of generators separating the finitely many embeddings, as in [C426](Yin_C_A0426_v1.md#uniform-specialization-for-sparse-matrices).
Finally [C476, part 1](Yin_C_A0476_v1.md#statement) with constant zero transfers the closed rank lattice from algebraic to arbitrary complex coefficients.

### Testing all three-adic factors effectively

We verify that the finite patterns of word equalities and inequalities realizable on tuples in (2) can be enumerated uniformly in \(d\) and the tuple length.
This will let us impose the tests above even for products with factors having no computable marking.
We give the local field argument to specify the quantifier over these factors.

Write the tuple and its inverses as \(I+3Y\) with unknown entries of \(Y\) in \(\mathbb Z_3\) and require the inverse identities.
Word tests are polynomial equations and polynomial inequations over the integers in the unknown entries, after a finite choice of a nonzero entry for each required matrix inequality.
We need only recognize existence of a tuple \(\xi\in\mathbb Z_3^s\) satisfying a finite system of that kind.

Enumerate nonconstant \(f\in\mathbb Z[X]\), rational polynomials \(p_1,\ldots,p_s\) and integers \(a\).
Require each equation after substitution of \(p_i(X)\) to vanish modulo \(f\) over the rationals.
For an inequation write \(g(X)\) for its substituted polynomial.
If \(f(a)=0\), test integrality at three for the \(p_i(a)\) and nonvanishing of every \(g(a)\) directly.
Otherwise write \(v=v_3\), with \(v(0)=+\infty\), and require
\[
                  v(f'(a))<\infty,\qquad v(f(a))>2v(f'(a)).
\]
Put \(L=v(f(a))-v(f'(a))\).
For any polynomial \(b\in\mathbb Q[X]\) let \(c(b)\) be the minimum valuation of its coefficients, using \(+\infty\) for the zero polynomial.
Require \(p_i(a)\in\mathbb Z_3\), \(L+c(p_i)\ge0\), and \(v(g(a))<L+c(g)\) with \(g(a)\ne0\) for each inequation.

These finite checks suffice.
There is a root \(\alpha\in\mathbb Z_3\) with \(v(\alpha-a)\ge L\).
Indeed the Newton correction has valuation \(L>v(f'(a))\), so the derivative retains its valuation and the new function value has valuation at least \(2L\) by polynomial expansion.
Iteration either finds a root or converges to one by completeness as the correction valuations strictly increase.
For integral inputs \(a,\alpha\), \(v(b(\alpha)-b(a))\ge v(\alpha-a)+c(b)\).
This proves all the desired conditions at \((p_i(\alpha))\).

Conversely suppose there is a solution.
Choose a transcendence basis \(t\) from its coordinates over the rationals.
The field of the coordinates is a finite separable extension of \(\mathbb Q(t)\).
Take a primitive element \(\theta\) integral at three by scaling, using \(0\) for the trivial extension.
Write the coordinates as \(p_i(t,\theta)\), polynomial in \(\theta\) with coefficients rational functions of \(t\).
Let \(F(t,X)\) be its minimal polynomial in \(X\) cleared of denominators, with integer polynomial coefficients in \(t\).
Then \(F_X(t,\theta)\ne0\).
The substituted equation polynomials are divisible by \(F\) over \(\mathbb Q(t)\).
Keep the finitely many denominators in these identities nonzero.

Approximate \(t\) by rational integral-at-three tuples \(t'\) and \(\theta\) by integers \(a\), to arbitrarily high three-adic precision.
These approximations exist by truncating the expansions in base three.
The specialized coefficients of the \(p_i\) and the inequation polynomials stay bounded in the three-adic norm, the derivative valuation stays fixed and \(F(t',a)\) tends to zero.
Also \(p_i(t',a)\) stay integral eventually and the inequation values have fixed finite valuations eventually.
The divisibilities still hold, and after specializing one clears any rational denominators of \(F(t',X)\) by a positive integer prime to three, since the tuple \(t'\) is integral at three.
Hence at sufficient precision the exact root test or the preceding Newton test succeeds.
This proves the enumeration assertion.

### An effective class and a diagonal machine

Take \(\mathcal K\) to be the set of two-marked groups \(G\) satisfying torsion-freeness, \(D(G^l)\) for every \(l\ge1\) and the [rank condition in C558](Yin_C_A0558_v1.md#statement) for every \(H\le U_d\) in (2).
It is effectively closed.
Torsion-freeness excludes the finite patterns \(w^n=1,\ w\ne1\) for \(n\ge1\).
The groups \(U_d\) are residually finite by finite three-adic reduction, hence sofic.
Under the determinant constraints on \(G\), the rank tests (3) therefore apply to the indicated products by the first part of the proof.
For each finite test, enumerate the patterns of the required \(H\)-word bits realizable in a \(U_d\) by the preceding argument.
For each such pattern exclude exactly the finite \(G\)-patterns violating the test.
They concern just the finitely many \(G\)-words in the \(l\) coordinates.
This imposes all the desired conditions on \(H\le U_d\), since a matrix over such a product uses only a finite tuple in \(H\).
Conversely all patterns enumerated for \(H\) are realized by actual tuples, so this excludes no member of \(\mathcal K\).
In particular all the positive cases of C558 have solutions with markings in \(\mathcal K\).

Fix a computable numbering of one-input Turing machines.
For each \(e\) let \(M_e\) be the empty-input machine simulating machine \(e\) on input \(e\).
Use [C558](Yin_C_A0558_v1.md#statement) to produce \(R_e,w_e\).
Let \(\mathcal K_e\) be the members of \(\mathcal K\) satisfying \(R_e=1,\ w_e\ne1\).
The algorithm on input \(e\) which halts exactly if \(\mathcal K_e\) is empty is as follows.
Enumerate its constraints, including the normal subgroup axioms.
At each finite stage test by truth tables for an inconsistent conjunction on the finitely many bits used so far and halt upon finding one.
By [effective compactness in C466](Yin_C_A0466_v1.md#effective-compactness-and-radicals), emptiness is equivalent to such a finite inconsistency.

Take \(e_*\) to be the code of this very algorithm on its one input.
All parts of the algorithm, including construction of \(M_e\) and enumeration of the tests, were specified independently of \(e_*\).
Then
\[
           M_{e_*}\text{ halts}\quad\Longleftrightarrow\quad
                            \mathcal K_{e_*}=\varnothing .
\]
But halting implies nonemptiness by C558.
It follows that \(\mathcal K_{e_*}\) is nonempty, and that **no sofic group at all** realizes \(R_{e_*}=1,\ w_{e_*}\ne1\), by the other implication of C558.
This gives the advertised finite presentation \(\langle a,b\mid R_{e_*}\rangle\) with distinguished word \(w_{e_*}\).
It uses a program description, with no numerical search for an index having the desired nonsofic property.

Every marking in \(\mathcal K_{e_*}\) gives (1).
The [division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) gives the assertion about the actual division ring.
For a group \(H\) with the finite table property in the statement, restriction to any finite tuple gives a marked limit of subgroups of the groups in (2).
Indeed apply the property to word balls of increasing radius with the products expressing those words.
These subgroups have finite quotients separating each tested finite set, so \(H\) has local embeddings into finite groups and is sofic.
The determinant assertion for \(G^l\times H\) follows as before.
For ranks keep the \(G^l\) coordinates unchanged and approximate a fixed finite marking in \(H\) as just described.
All approximating products have the determinant bound and integral ranks.
Apply [C476, part 3](Yin_C_A0476_v1.md#statement) to the finitely many group names used in a matrix to obtain the integral ranks on the product.
The same reasoning by restriction to the support covers arbitrary cardinality.

### Selecting the marking and changing its degree

Apply the [low basis argument of C466](Yin_C_A0466_v1.md#word-problem-degrees) to \(\mathcal K_{e_*}\).
At each index use \(0'\) to test whether also requiring the oracle machine on its own index not to halt keeps the class nonempty.
Each requirement is effectively closed since a halting computation consults finitely many bits.
Keep the requirement whenever possible.
A common member exists by compactness, and its jump is determined by the choices.
If a specific member is desired, interleave the choices of successive bits, keeping zero when possible and one otherwise, with each choice again made by testing emptiness with \(0'\).
This gives a word problem computable in \(0'\) with jump of degree \(0'\).
Write \(G_0\) for this low group.

To change the degree take a set \(Y\) of the prescribed degree at least \(0'\) and use the [two-generator group \(H_Y\) in C466](Yin_C_A0466_v1.md#word-problem-degrees).
It has that word problem degree, is torsion-free with local embeddings in finite groups and is an extension of a group of nilpotency class at most two by the infinite cyclic group.
It is locally indicable.
Indeed a nontrivial finitely generated subgroup projects nontrivially to the shift, or lies in the base and projects nontrivially to the free abelian first coordinates, or lies in the remaining free abelian center.
A nonzero homomorphism to \(\mathbb Z\) in each case gives an infinite cyclic image.
The same property holds for every finite power by taking one nontrivial projection.

Put \(K=G_0\times H_Y\).
Its powers satisfy the integral determinant bound by the sofic factor argument.
For \(H\le U_d\) the group \(K^l\times H\) is an extension of \(G_0^l\times H\) by the locally indicable group \(H_Y^l\).
It has integral ranks by [C513, part 1](Yin_C_A0513_v1.md#statement) and the division criterion.
In detail the kernel has division closure a division ring, and every finitely generated subgroup with finite abelianization lies in the kernel.
Nonsoficity follows by restriction to \(G_0\).
The word problem of \(K\) has degree that of \(Y\) by direct product coordinates.

Use the [two-letter embedding of C555](Yin_C_A0555_v1.md#two-generators-suffice) on a finite generating tuple of \(K\).
The two wreath products there preserve torsion-freeness and \(D\) on every finite power by [the box argument of C555](Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree).
They also preserve the rank condition with the extra \(H\).
Indeed the [proof in C558](Yin_C_A0558_v1.md#two-generators-preserving-the-rank-condition) uses soficity for rank convergence only to obtain a common determinant bound on the projected products.
That bound holds here by \(D\) on all powers and the soficity of \(H\).
The remaining passage by infinite cyclic extensions in [C509, (1)](Yin_C_A0509_v1.md#statement) uses no soficity assumption.
Thus the resulting two-generator subgroup inherits all required rank and determinant conditions.
It contains \(K\), so is nonsofic, and has exactly its word problem degree by the interval computation of C555.
In both constructions two generators are necessary since cyclic groups are sofic.

### Scope and provenance

The separation rests on the [single finite test and source interfaces of C558](Yin_C_A0558_v1.md#sources-and-limits).
In particular it uses the game and expansion theorems at the scope stated there, with the [weak nonhalting threshold of BCV24](../audits/literature/BCV24/Yin_U001.md#bcv24-u001).
No full independent proof of those literature results is asserted.
For the arithmetic tests we use the exact Galois invariance and closed lattice assertions under the integral determinant inequality, not any implication from individual finiteness alone.
The lifting calculation above is the elementary Newton proof of [the strong form of Hensel's lemma in Conrad, Theorem 4.1, p. 6](../literature/pdf/ConND.pdf#page=6).
The derivative may be divisible by three.
For polynomial content and primitive elements see also [Hungerford, Lemmas III.6.11 and III.6.13](../literature/pdf/Hun74.pdf#page=188) and [Proposition V.6.15(i)](../literature/pdf/Hun74.pdf#page=313).
No decision procedure for the complete theory of the three-adic field is assumed.
The [low basis attribution in C466](Yin_C_A0466_v1.md#word-problem-degrees) applies to the marking chosen here.
The later degree change is an embedding, so the resulting group of a specified degree need not be the same marked quotient of the finite presentation.

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-bounds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T04:18 |
| status | open |
| reason | The separation with both inequalities, additional factors, finite source and word problem assertions awaits independent full-chain review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All powers, extra factors, the finite source and distinguished word, division conclusion and degrees. |
| argument | [Argument](#argument) | Whole argument including (1)–(3), the three-adic enumeration, diagonal program and both choices of degree. |
| dependency | [C558](Yin_C_A0558_v1.md#statement) | Both alternatives on two letters, including the powers with extra three-adic factors and the [source scope](Yin_C_A0558_v1.md#sources-and-limits). |
| dependency | [C466](Yin_C_A0466_v1.md#argument) | Polynomial trace constraints, compactness, low basis and the groups with prescribed word problem degree. |
| dependency | [C469](Yin_C_A0469_v1.md#statement) | Part 1 on all conjugate matrices. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Parts 1 and 3 for complex coefficients and marked limits with the determinant inequality. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence with integral complex ranks in the torsion-free case. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Part 1 for the locally indicable quotient. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Two shifts, word problem degree, products and determinant bounds. |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | Rank differences for the cyclic extensions in the two shifts. |
| support | [C426](Yin_C_A0426_v1.md#uniform-specialization-for-sparse-matrices) | Primitive element choice and power basis. |

### Decision reviewed-simultaneous-bounds

| Field | Value |
| --- | --- |
| date | 2026-12-14T04:41 |
| status | proved |
| reason | The determinant conditions give finite rank tests for algebraic coefficients and the transfer to complex coefficients. The local field calculation enumerates all needed auxiliary patterns. The diagonal program therefore yields a finite source whose distinguished word survives in a low quotient with both bounds and dies in every sofic quotient. The degree changes preserve the two bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All powers, extra factors, the finite source and distinguished word, division conclusion and degrees. |
| argument | [Argument](#argument) | Whole argument including (1)–(3), the three-adic enumeration, diagonal program and both choices of degree. |
| dependency | [C558](Yin_C_A0558_v1.md#statement) | Both alternatives on two letters, including the powers with extra three-adic factors and the [source scope](Yin_C_A0558_v1.md#sources-and-limits). |
| dependency | [C466](Yin_C_A0466_v1.md#argument) | Polynomial trace constraints, compactness, low basis and the groups with prescribed word problem degree. |
| dependency | [C469](Yin_C_A0469_v1.md#statement) | Part 1 on all conjugate matrices. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Parts 1 and 3 for complex coefficients and marked limits with the determinant inequality. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence with integral complex ranks in the torsion-free case. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Part 1 for the locally indicable quotient. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Two shifts, word problem degree, products and determinant bounds. |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | Rank differences for the cyclic extensions in the two shifts. |
| support | [C426](Yin_C_A0426_v1.md#uniform-specialization-for-sparse-matrices) | Primitive element choice and power basis. |
| review | [Independent finding R503](../audits/reviews/Yin_R_A0503_v1.md#finding) | Full chain including C556 to C558, the game threshold, the rank tests, the extra factors, the diagonal algorithm and the degree assertions. |
| review | [Independent finding R504](../audits/reviews/Yin_R_A0504_v1.md#finding) | A second complete inspection covering the chain from the game to the single presentation, the arithmetic tests, the extra factors and the two degree constructions. |
| support | [ConND](../literature/pdf/ConND.pdf#page=6) | Theorem 4.1 on p. 6 for the strong valuation form of the lifting calculation in the argument. |
| support | [Hun74 on polynomials](../literature/pdf/Hun74.pdf#page=188) | Lemmas III.6.11 and III.6.13 on pp. 162–163 for content and irreducibility. |
| support | [Hun74 on field generators](../literature/pdf/Hun74.pdf#page=313) | Proposition V.6.15(i) on pp. 287–288 for the primitive element of a finite separable extension. |
