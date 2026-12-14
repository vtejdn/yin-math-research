---
author: Yin
---

# The integral determinant bound with an abelian kernel and a bi-ordered quotient

The main agent for Yin developed this comparison on 14 December 2026 UTC for [S31](../strategies/Yin_S_A0031.md#mechanism) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The [arithmetic comparison](Yin_C_A0567_v1.md#statement) applies to any action of the quotient on a torsion-free abelian kernel.
For the analytic comparison the difficulty is the [leading scalar in the count of C549](Yin_C_A0549_v1.md#the-leading-scalar-bound).
Conjugation may change that scalar if only the quotient is ordered.
In particular we cannot assume that the given order extends to the whole group.
Here we replace the scalar by a multiplicative function taking a fixed positive power on constants whenever the finite periods of the relevant action are bounded.
We also treat approximations for which no single power works throughout.

## Statement

Let \(K\) be torsion-free abelian and let
\[
             1\longrightarrow K\longrightarrow G
                    \xrightarrow{\pi} B\longrightarrow 1
\]
be an extension with \(B\) bi-ordered.
Use the regular trace and its sum over the diagonal, left convolution, the ordinary logarithmic determinant \(\ell_G\) on invertible matrices over the actual division ring \(D_G=D_{\mathbb C}(G)\), and [the omitted-zero logarithm](../tasks/Yin_T_A0006_v2.md#contract) \(\mathcal P_G\) for integral matrices.
Use [C567](Yin_C_A0567_v1.md#statement) for the series over \(B\), the action \(\beta\) on \(K\), and the first coefficient \(c(A)\) of the determinant of a full square matrix.
Here we allow complex coefficients as well, so \(c(A)\in\mathbb C(K)^\times\).
The number \(\ell_K(c(A))\) is well defined since \(\ell_K\) is additive on products, invariant under the action, and zero on signed monomials.

Consider the following hypothesis for \(B\) acting on \(K\).
At **each** [convex jump](Yin_C_A0525_v1.md#finitely-many-jumps) \(N_0<H_0\) in \(B\), let
\[
 \Lambda=H_0/N_0\ \subseteq\ \mathbb R,\qquad
 J_0=\{b\in N_B(H_0): b\text{ acts identically on }\Lambda\}.
\]
Require at least one of the following conditions at the jump.

* The homomorphisms \(\Lambda\to\mathbb Z\) separate the points of \(\Lambda\).
* There is a positive integer \(m\), allowed to depend on this jump, such that for every \(b\in J_0,\ z\in K\),
  \[
                 \beta_b^n(z)=z\text{ for some }n\ge1
                         \quad\Longrightarrow\quad \beta_b^m(z)=z.    \tag{1}
  \]
  There is no condition on the infinite orbits.

More generally, suppose that **for every finite subset of \(K\)** there is a \(B\)-invariant subgroup \(K'\le K\) such that \(K/K'\) is torsion-free, the quotient map is injective on the given set and the preceding hypothesis holds for the action on \(K/K'\).
This includes the hypothesis itself by taking \(K'=0\).

Then for every full square matrix \(A\) over the crossed product \(\mathbb C(K)*B\) of finite sums,
\[
                          \ell_G(A)\ \ge\ \ell_K(c(A)).              \tag{2}
\]
For every rectangular integral group-ring matrix \(T\) of positive rank \(r\) and any full square submatrix \(A\) of size \(r\),
\[
         \boxed{\displaystyle
          \mathcal P_G(T)\ \ge\ \ell_K(c(A))\
             \ge\ \sum_{p\ \mathrm{prime}}(r-r_p(T))\log p\
             \ge\ 0 .}                                             \tag{3}
\]
The ranks \(r_p(T)\) use the residue series in C567.
The integral bound \(\mathcal P\ge0\) includes rank zero and also holds on every finite extension of such a group \(G\).

In particular the conclusions on \(G\) hold under each of the following assumptions separately.

1. \(K\) has finite rational rank, with arbitrary action, or \(K\) is separated by equivariant maps into torsion-free abelian groups of finite rational rank.
2. Every convex jump quotient of the chosen order on \(B\) is free abelian, with arbitrary action on \(K\).
3. There is a common bound for finite periods on \(K\) under individual elements of \(B\), with no restriction on the convex jump quotients.

The extension may be nonsplit.
For instance inversion of a nontrivial cyclic kernel by an element of the quotient is allowed, even though no bi-order of \(G\) is possible then.
We do not assume any approximation of \(B\) by finite groups.

## Argument

### A scalar homomorphism

Let a group \(J'\) act on \(K\) satisfying (1) with \(J'\) in place of \(J_0\).
Use \(X^z\) for the monomial of \(z\in K\).
There is a \(J'\)-invariant homomorphism
\[
            \sigma:\mathbb C(K)^\times\longrightarrow\mathbb C^\times,
          \qquad \sigma(X^z)=1,\qquad
                   \sigma(a)=a^{2m}\quad(a\in\mathbb C^\times).      \tag{4}
\]

We give the construction, including the case of divisible \(K\).
A nonzero complex group polynomial factors over a finitely generated free abelian subgroup into a scalar times a monomial and irreducibles.
Every irreducible of affine support rank one there is a binomial up to a unit, by using a primitive direction as a basis vector.
The irreducibles of affine support rank at least two split into finitely many stable irreducibles on enlarging the subgroup.
Here stable means that they remain irreducible in every further finitely generated subgroup.
To check the last assertion for such an irreducible \(f\) over the lattice \(L\), adjoin finitely many elements.
Elements outside the rational span of \(L\) just adjoin independent variables after taking the intersection of the enlarged subgroup with that span.
Indeed this intersection is a direct summand because the quotient is finitely generated torsion-free abelian, as in [C566](Yin_C_A0566_v1.md#argument).
Its group of exponents lies in \(n^{-1}L\) for some \(n\).
The bound [C566, (7)](Yin_C_A0566_v1.md#several-independent-exponent-differences) on the number of complex factors of \(f(X^n)\) is uniform in \(n\).
It uses only complex irreducibility and the exposed exponents of \(f\).
Every factor at that larger lattice still has the same affine rank, by the scaled differences of the exposed exponents and the factor orbit there.
Consequently the number of factors has a finite maximum attained on one enlargement.
No factor there can split further.
This proves the assertion, including independence of the resulting stable classes by comparison in common finite rank subgroups.
The units are exactly scalar monomials, as follows also by factoring any putative inverse in a common subgroup.

Choose one polynomial from each \(J'\)-orbit of stable classes of affine rank at least two, where classes are modulo scalar monomials.
Give every translate \(aX^z\beta_b f\) of this choice the value \(a^{2m}\).
If \(\beta_b f=a X^z f\), the finite set of differences of support exponents is permuted by \(b\).
Its elements are fixed by \(b^m\) by (1).
Thus \(\beta_{b^m}\) acts on the support by a single translation and changes no coefficient at corresponding points.
Iterating the equation instead gives a translation and a scalar \(a^m\).
Two translations identifying the same nonempty finite support coincide, since \(K\) has no torsion.
Hence \(a^m=1\).
This proves that the value is well defined on all these translates.

Give each scalar monomial \(aX^z\) the value \(a^{2m}\).
On a two-term polynomial with nonzero coefficients \(a,b\), give it the value \((ab)^m\).
This rule agrees with scaling and does not require the choice of a positive direction.
It is multiplicative through splitting into smaller binomial factors and a scalar monomial, because the two endpoint coefficients multiply separately along the common line.
Every further splitting of a binomial takes this form, by adjoining a primitive direction and independent variables.
Define the value on any factored polynomial by multiplication.
Any two such choices agree in a common finitely generated subgroup after factoring the binomials there.
The stable factors remain irreducible and finite Laurent factorization is unique.
This proves invariance and multiplicativity and gives (4) by passing to fractions.

If \(K\) has finite rational rank \(r\), (1) holds for the entire action.
For any periodic element take the group generated by its orbit under a single automorphism.
This is free abelian of rank \(d\le r\), and the automorphism has finite order on it.
The kernel of reduction modulo three in \(\mathrm{GL}_d(\mathbb Z)\) has no nontrivial element of finite order.
Indeed one could otherwise take a prime order \(p\) element \(I+3^u M\), \(u\ge1\), some entry of \(M\) nonzero modulo three.
For \(p\ne3\) the first increment of its \(p\)-th power has order exactly \(u\) at three, and all later terms have higher order.
For \(p=3\) the first has order \(u+1\), and the other two have orders at least \(2u+1,3u\), both larger.
This contradiction proves the assertion.
The order of the automorphism on the orbit group is at most \(3^{r^2}\), so \(m=(3^{r^2})!\) suffices.
If a family of equivariant maps to finite rational rank groups separates points, the product of a finite subfamily is injective on any specified finite set.
The image is torsion-free of finite rational rank.

### Division rings along a jump of the quotient

First assume the jump hypothesis on \(K\) itself and take \(G\) countable.
Put \(E=\mathbb C(K)\).
For a subgroup \(L\le B\) write \(\widetilde L=\pi^{-1}L\).
The [series and rank calculation of C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) realizes \(D_{\widetilde L}\) in series on \(L\) with coefficients in \(E\).
Distinct cosets of a subgroup of \(L\) are independent with coefficients in its corresponding division ring, by disjoint supports.
All the logarithms on nonzero elements of these rings are finite and additive by [C513](Yin_C_A0513_v1.md#statement).
Conjugation transports the division rings and preserves their logarithms by unitary conjugation on the group bases.
It acts on series by conjugating the lifts and the coefficients, preserving the order of quotient degrees.

Fix a jump \(N_0<H_0\).
Use \(H=\widetilde H_0,\ N=\widetilde N_0,\ J=N_G(H)\) and write \(\widehat J_0=\widetilde{J_0}\).
Let \(\chi:H\to\Lambda\) be the quotient map with the order embedding in the statement.
By [C525 on convex jumps](Yin_C_A0525_v1.md#finitely-many-jumps), \(N_0\) is characteristic under order-preserving automorphisms of \(H_0\).
Therefore \(J\) normalizes \(N\) and acts on \(\Lambda\) by positive dilations \(r_j\), with kernel \(\widehat J_0\).
Indeed an order automorphism preserves the ratios of positive real numbers by comparison of integral multiples.

Let \(D=D_N,\ F=D_H\).
As in [C551](Yin_C_A0551_v1.md#a-convex-jump-and-finite-degree-subgroups), for each finitely generated \(L\le\Lambda\) put \(H_L=\chi^{-1}L,\ S_L=D*L,\ F_L=D_{H_L}\), and use
\[
  S=\bigcup_L S_L,\qquad
  d(x)=\ell_H(x)-\ell_H(\operatorname{in}_\chi x)
                           \quad(x\in F^\times).
\]
Here \(\operatorname{in}_\chi x\) is the entire term at the first occupied degree of \(\Lambda\).
We explain why this term and the finite degree arguments of [C550](Yin_C_A0550_v1.md#statement) apply with only the quotient ordered.

1. For the expansion on \(\Lambda\) use the series division ring with coefficients in \(D\) and representatives in \(H\).
   It embeds into the series on \(H_0\) over \(E\), by expanding each coefficient.
   The cosets of \(N_0\) are intervals and each coefficient has well-ordered support inside its interval.
   A nonempty support has a least occupied interval and then a least element there.
   Products agree by the finite contributions of quotient pairs at a fixed degree and the multiplication of representatives in [C567, (6)](Yin_C_A0567_v1.md#series-ranks-and-positive-letters).
   The image contains \(\mathbb CH\), hence \(F\).
   This works equally for \(H\) normal in \(J\), using the convexity of \(H_0\) in \(\pi(J)\), and on the corresponding subgroups.
   Least terms multiply, so \(d\) is a homomorphism, invariant under \(J\) and zero on \(D^\times\) and \(H\).

2. The rings \(S_L\) are iterated skew Laurent polynomial rings over \(D\), by lifting a basis of \(L\).
   Different powers at each step are independent by supports, and the next lift normalizes the earlier ring.
   Thus the [Noetherian and fraction arguments in C526](Yin_C_A0526_v1.md#cosets-and-the-coefficient-domain) give their two-sided Ore property and fraction division rings \(F_L\).
   Their union gives \(F=\bigcup_L F_L\) since any finite expression uses just finitely many degrees.
   For an arbitrary primitive direction \(\psi:L\to\mathbb Z\), the cyclic field over \(D_{H_{\ker\psi}}\) is obtained by the [cyclic realization of C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant), without needing any order on the kernel.
   The [cyclic module comparison of C526](Yin_C_A0526_v1.md#cyclic-comparisons-on-torsion-modules) only needs that realization, the nonnegativity on full Laurent matrices and the Ore property just verified.
   For the nonnegativity, row reduction over the cyclic ring gives diagonal polynomials up to invertible operations as in [C523](Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials).
   Dividing by a least homogeneous term leaves an invertible constant in the logarithmic ring of the cyclic kernel, so [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) gives the comparison.
   Omitting zero is unnecessary at these full pivots.
   Passing to integral directions preserving finitely many signs as in [C526](Yin_C_A0526_v1.md#invariance-under-the-ambient-group), with ambient group \(H_L\) acting trivially on \(L\), gives a nonnegative additive weight on finitely generated torsion right \(S_L\)-modules with value \(d(p)\) on \(S_L/pS_L\).
   In this case only a limit over signs is needed, since the finite dilations in that averaging argument are all one.

3. These facts give all the inputs for the [finite lattices of C550](Yin_C_A0550_v1.md#choosing-one-direction-for-a-finite-set-of-modules).
   In detail, finite presentations over \(S_L\), localization at a primitive direction and the characterization of negligible modules there use just the two-sided Ore rings and independence of their homogeneous terms.
   Thus the simple classes \(\mathscr P_L\) modulo modules vanishing in all those localizations give the additive divisor map \(\partial_L:F_L^\times\to\mathbb Z^{(\mathscr P_L)}\) of C550, (1).
   A simple class survives as an ordinary simple module at some primitive direction.
   The logarithmic weight \(d_L\) above and the width \(W_L\) of [C550, (2)](Yin_C_A0550_v1.md#the-two-weights) on these classes have \(d_L\ge0\), \(W_L>0\), with \(d=d_L\partial_L\).
   The proof for the width uses finite supports of degrees and cyclic dimensions, without any order on the coefficient group.
   For a character twist the multiplication of the group basis by the character pulled back through \(\chi\) still preserves the group trace and all rational operations.
   The enlargement by a free generator in [C550](Yin_C_A0550_v1.md#adjoining-free-generators) uses the cyclic expansion over the previous kernel, available by step 2 even when that generator has no prescribed position in the order.
   The [finite index enlargement](Yin_C_A0550_v1.md#finite-index-enlargement) uses lifts in \(H\), finite averaging and the same character twists.
   Therefore induction of a simple class to a larger finite lattice gives a nonempty finite multiset all of whose ratios \(a=d_L/W_L\) are unchanged.
   Two classes at one lattice acquire a common simple constituent at a larger lattice precisely when conjugate by a lift from the larger lattice, by [C550](Yin_C_A0550_v1.md#common-factors).
   Transport by \(j\in J\) preserves the logarithm and multiplies the width by \(r_j\), hence divides that ratio by \(r_j\).

### The count at a rational direction

Fix \(P\in\mathscr P_L\) with \(a(P)>0\).
Choose a primitive direction \(\psi:L\to\mathbb Z\) at which \(P\) survives.
Extend \(\psi\) to a homomorphism \(\varphi:\Lambda\to\mathbb Q\) by rational linear extension.
Put
\[
          \phi=\varphi\chi,\quad M=\ker\phi,\quad D'=D_M,
                 \quad\Xi=\phi(H),\quad T_C=D'*C\quad(C\le\Xi).
\]
All these degrees are preserved by \(\widehat J_0\).
At issue is the count of one simple constituent over a nonzero cyclic \(C\) after enlarging \(C\) through cyclic subgroups of \(\Xi\).

If homomorphisms to \(\mathbb Z\) separate \(\Lambda\), choose the extension to have cyclic image.
Indeed the restrictions of these homomorphisms span the rational dual of \(L\), since a proper span would annihilate a nonzero integral vector of \(L\).
A finite rational linear combination realizing \(\psi\) has bounded denominators on all of \(\Lambda\).
Now there is a largest cyclic stage \(T_\Xi\).
The construction in [C549, (7)](Yin_C_A0549_v1.md#an-increasing-sequence-of-stages) can use that final stage throughout after the initial induction.
Composition multiplicities are finite by finite dimension, and the stabilizer of the initial simple permutes a finite list at the final stage.
In the restriction to any intermediate stage, the simple constituents form one \(H\)-orbit by [C549 on induction](Yin_C_A0549_v1.md#cyclic-stages-and-induction), using the finite coset basis of group lifts.
Consequently no scalar estimate is needed for either finiteness assertion in this case.

In the other case apply (4) to \(J_0\).
On \(D'^\times\) use the homomorphism
\[
                            x\longmapsto\sigma(c(x)),                \tag{5}
\]
where the degree used to take \(c\) is in \(\pi(M)\le B\).
Here \(M\) contains \(K\).
Conjugation by \(\widehat J_0\) preserves the order on \(\pi(M)\) and changes the first coefficient only by the action of \(J_0\) and a monomial.
Thus (5) is invariant under \(\widehat J_0\), multiplicative by (6) of C567, and one on \(M\).
It takes each complex scalar to its \(2m\)-th power.

We spell out the altered estimates of [C549, (6)](Yin_C_A0549_v1.md#the-leading-scalar-bound).
In a cyclic enlargement of index \(n\), a simple module of dimension \(d_0\) over \(D'\) induces to \(r\) distinct classes of dimension \(d_1\) each with common multiplicity \(e\), where \(re d_1=n d_0\).
Indeed the restriction is semisimple by the group basis, and averaging a splitting over the finite quotient gives semisimplicity upstairs.
The character twists by the \(n\)-th roots of unity permute the classes transitively by the separation argument of C549.
For a constituent take the matrix of the semilinear action of a generator lift and apply (5) to its Dieudonné determinant.
Changing basis has no effect, since the change on the two sides is by inverse matrices up to the lift action.
Changing the lift contributes a group element in \(M\) on each coordinate.
Transport by \(\widehat J_0\) still preserves the value.
A twist by \(\zeta\in\mu_n\) multiplies the value by \(\zeta^{2m d_1}\).
Hence the number of distinct constituent classes with any prescribed value is at most
\[
                    \frac{\gcd(n,2m d_1)}{n/r}
                          \ \le\ \frac{2m d_0}{e}.                 \tag{6}
\]
In particular \(e\le2m d_0\) and the orbit of a constituent under the stabilizer of the original simple has size at most \(2m d_0\).
Both bounds are uniform through the entire tower, by inducing directly from the original stage.

Thus in both cases [C549](Yin_C_A0549_v1.md#an-increasing-sequence-of-stages) gives the integer count with finite stabilizer index.
Indeed in the second case the nondecreasing composition multiplicities for any one finite length input stabilize by (6), using the bound from each of its simple factors.
Distinct transports of the count under the stabilizer can be distinguished on finitely many test elements for any finite list of such transports.
Evaluation at a common late stage bounds the number by (6).
The proofs of the orbit description and [localization at this count](Yin_C_A0549_v1.md#the-ring-where-zero-counts-are-inverted) need only these two finiteness properties.
In particular the ring obtained by inverting the nonzero elements of count zero in \(D'*\Xi\) is right principal, contains \(S\), and detects invertibility of full matrices by zero determinant count.
The comparison of the [two filtrations on series modules in C549](Yin_C_A0549_v1.md#use-in-ordered-series) applies to it over any bi-ordered outer quotient by \(H\) stabilizing that count.
All its section factors belong to \(H\), and the ordered series over that quotient exist by step 1 above.

### From the count to the logarithm

We give the remaining substitutions in [C551](Yin_C_A0551_v1.md#argument) to isolate the role of the order on \(B\).
Use \(S_L\to D_{H_L\cap M}*\varphi(L)\to T_{\varphi(L)}\).
The first map is cyclic localization at the chosen direction, the second is extension of division ring coefficients.
The latter preserves finite dimension, by the basis of powers of one common lift, and is exact on the finite-dimensional modules by extension of vector spaces.
Choose a simple constituent of the image of \(P\) and its count \(v\) as above.
The [construction in C551, (6)](Yin_C_A0551_v1.md#an-integer-count-detecting-a-given-class) gives compatible nonnegative counts \(v_{L'}\) on simple classes for all finitely generated \(L'\supseteq L\) in \(\Lambda\).
Indeed the localizations for these lattices use the same coefficient extension with \(L'\) replacing \(L\).
The count on the cokernel of any scalar \(p\ne0\) in \(S_{L'}\) is \(v(p)\), by the defining composition multiplicities.
Thus \(v=v_{L'}\partial_{L'}\) on \(F_{L'}^\times\), and generation by principal classes gives compatibility and \(H\)-invariance.

At each \(L'\) exactly one \(H\)-orbit of simple classes has positive count.
To verify the [descent argument in C551](Yin_C_A0551_v1.md#descent-of-a-common-composition-factor), two positive classes give a common constituent over some \(T_C\) with \(C\supseteq\varphi(L')\) cyclic.
Adjoin to \(L'\) the degree under \(\chi\) of a lift \(t_C\) of a generator of \(C\).
The two spaces in question are obtained by extending scalars from the new lattice and carry the semilinear actions of \(t_C^{\pm1}\).
Adjoin also the \(\chi\)-degrees in the finite expressions over \(M\) for the changes of bases, the subquotient isomorphism and their inverses as in that proof.
The added degrees lie in \(\ker\varphi\), so the cyclic image remains \(C\).
Conjugation by \(t_C\) preserves the new coefficient division ring because \(H/N\) is abelian.
Both invariant flags and their isomorphic nonzero subquotients therefore descend by the same finite matrix identities.
The common factor criterion of step 3 above yields the one orbit.
Induction from \(P\) gives a positive class in this orbit, so all of it has ratio \(a(P)\).
At \(L\) it is \(H\cdot P\), with one common positive integer value \(e_P\).
The stabilizer \(J_v\) of the count in \(\widehat J_0\) has finite index in the stabilizer \(J_{[P]}\) there of \(H\cdot P\).
In fact the stabilizer of \(P\) permutes a finite list at \(T_{\varphi(L)}\), and the chosen constituent admits only finitely many transports of its count under its stabilizer by the preceding section.
Use \(H\le J_v\) as in C551, (5).

For every \(x\in F^\times\), only finitely many \(J_v j\) in \(J_v\backslash J\) have \(v(jxj^{-1})\ne0\).
Indeed the [proof of C551, (8)](Yin_C_A0551_v1.md#only-finitely-many-cosets-can-contribute) uses precisely the ratio and stabilizer conclusions just obtained.
A term of positive ratio \(a\) at a finite lattice containing the data for \(x\) can contribute only at dilation \(a/a(P)\).
A term of zero ratio never contributes.
At each possible dilation pass to a common finite lattice containing its transported lattice and \(L\).
The remaining transports act trivially on degrees and a nonzero contribution must map one of finitely many classes into the one detected orbit.
The stabilizer of that orbit contains \(J_v\) and preserves the count at \(L\) by restriction, so the index is finite.

For \(x\in D_G^\times\) and a convex \(L_0\le B\), write \(x[L_0]\) for the restriction of \(s^{-1}x\) to \(L_0\), where \(s\) is a lift of the least degree.
Use the same lift for all \(L_0\) for this \(x\).
These restrictions are in \(D_{\widetilde L_0}\) by (1) of C567.
Indeed delete every positive letter with degree outside \(L_0\).
A product of nonnegative degrees belongs to a convex subgroup exactly when all its factors do.
In particular there are just finitely many changes as \(L_0\) varies.
For a full matrix \(A\) over \(E*B\), fix the pivots \(x_i\) and put
\[
             X=\prod_{sJ\in G/J}\prod_i s^{-1}x_i[\pi(s)H_0\pi(s)^{-1}]s
                           \quad\text{in }F^\times,                 \tag{7}
\]
using only the finitely many cosets where some positive letter in the chosen presentations has jump the translate of \(N_0<H_0\).
In (7) the representatives \(s\) need not be the normalizing lifts for the \(x_i\).
Omitted terms would be in \(D^\times\) and killed by both \(v\) and \(d\).
The product may use any fixed order.

Apply the [module comparison of C551](Yin_C_A0551_v1.md#the-module-comparison-over-the-smaller-normalizer) with the ordered set of sites \(G/H=B/H_0\) and the right action of \(J_v/H\).
The comparison gives
\[
                        \sum_{J_v j\in J_v\backslash J}
                                 v(jXj^{-1})\ \ge\ 0 .               \tag{8}
\]
Here are the coefficient and support checks.

* The series module with coefficients in \(F\) on the ordered sites is inside the series on \(B\) by expanding coefficients in their convex intervals.
  The corresponding module over the localized ring of the count is preserved by left multiplication by \(E*B\).
  Indeed a group element permutes sites and contributes group elements of \(H\), while \(E\) acts by conjugate coefficients in \(E\subseteq D\).
  Both belong to the localized ring, and their nonzero scalar or group inverses do also.
* For a nonnegative presentation matrix with invertible constant over \(E\), at the site \(sH\) the diagonal block retains precisely the letters in \(sHs^{-1}\) and conjugates the entire matrix by \(s^{-1}\).
  It is invertible over \(F\) by its invertible constant in the ordered series on \(H_0\).
  Outside the finitely many original exceptional \(J/H\)-orbits its inverse already belongs to the matrix ring over \(D\).
  Inside such an orbit the representatives \(s j^{-1}\) give conjugate diagonal blocks.
  Only finitely many right \(J_v/H\)-orbits have a nonzero count of their block determinant, by the preceding finiteness for \(x\in F^\times\).
  At count zero the inverse is over the localized ring.
* All remaining moves go strictly forward on the site set, and the proof with [finite paths in C525](Yin_C_A0525_v1.md#solving-away-the-other-cosets) uses the subsequence comparison only for this ordered action.
  The complement can be eliminated, and on the remaining orbits the series module law from C549 applies.
  Thus the [relative index of C525](Yin_C_A0525_v1.md#the-relative-index-of-a-full-matrix) is nonnegative on \(A\).
  Its computation on each pivot uses (1) of C567 and the block with last column \(w\) and last row \((-u,0)\).
  The constant matrices in that calculation are now over \(E\), with entries and inverses in the indicated coefficient ring at every site.
  The pivot contribution is the count of its normalized restriction conjugated to \(F\), summed over the smaller orbits.
  This is (8) after multiplying the pivot terms in (7).

The [summation in C551, (11)–(12)](Yin_C_A0551_v1.md#summing-the-integer-inequalities) now gives \(d(X)\ge0\).
Explicitly take the finite signed divisor of \(X\) at one lattice.
Group its positive ratios modulo dilations, move the ratios in one class to a common representative by the corresponding conjugations and induce to a common finitely generated lattice.
This preserves the total logarithmic weight of that class.
For any \(P\) in the resulting signed support choose the count above **at this common lattice**.
By the unique contributing dilation, (8) is the sum of the signed multiplicities on \(\widehat J_0\cdot P\) times the positive integer \(e_P[J_{[P]}:J_v]\).
Indeed each member of this orbit can be carried to \(H\cdot P\) by one orbit of left multiplication by \(J_{[P]}\), and every member has the same logarithmic weight.
Thus the total weight of each orbit is nonnegative, giving the assertion after summing and ignoring the zero ratios.

The first \(N\)-coset term of each factor of (7) is the corresponding restriction to the conjugate of \(N_0\), with the same conjugation back by \(s^{-1}\).
Consequently \(d(X)\) is precisely the sum over the orbit of this jump of the differences of logarithms of the two normalized restrictions of each pivot.
Summing over all jump orbits telescopes by the finite presentations.
The restriction to the trivial subgroup of \(B\) gives the coefficient on \(K\), and the full restriction has the logarithm of the pivot.
This proves (2) by multiplicativity under Gaussian elimination.

To drop countability take a finitely generated subgroup \(G_1\) containing all group elements in an expression for the entries of \(A\), including numerators and denominators on the kernel.
Use \(K_1=K\cap G_1,\ B_1=\pi(G_1)\).
By [the subgroup argument of C551](Yin_C_A0551_v1.md#the-full-comparison-and-passage-to-subgroups), each jump of \(B_1\) comes from an ambient jump by intersecting with \(B_1\).
Its quotient is a subgroup of the ambient real quotient and inherits separation when present.
An element normalizing the upper subgroup in \(B_1\) normalizes its ambient upper subgroup by taking the power bounds for a positive element of the jump.
If its dilation is trivial on the smaller nonzero quotient, it is trivial on the larger one too.
Thus (1) also passes to the relevant subgroup when present.
Use compatible lifts on \(B_1\), so all pivot expansions agree under \(G_1\le G\).
Their two logarithms agree by [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
This proves (2) for the original jump hypothesis in any cardinality.

### Equivariant quotients of the kernel

For the more general hypothesis take the directed set of finite subsets of \(K\) and for each choose a quotient as in the statement.
Write \(K_i=K/K'_i,\ G_i=G/K'_i\).
The quotient degrees in \(B\) remain unchanged.
First consider a matrix \(A\) over \(\mathbb CG\).
Every fixed finite list of Gaussian pivots and inverse operations in the division ring survives eventually, including the first coefficient of each nonzero pivot.
To see this take a finite set of nonzero denominators from \(\mathbb CK\) and localize at those and all their \(B\)-translates.
This subring of \(E\) is invariant under \(B\).
Its series on \(B\) can be specialized coefficientwise in the series on the same degrees for \(G_i\) once the finitely many original denominators survive.
Indeed their translates survive automatically by equivariance, and the multiplication of lifts specializes by using their images.
One needs injectivity of \(K\to K_i\) on the support of each denominator only, so this holds eventually.

Starting with the entries, addition and multiplication of series need no new denominators.
When a nonzero series must be inverted, its first coefficient at that step is a fraction in the current localized ring.
Include its nonzero numerator in the finite set.
Then its inverse coefficient is available and the geometric inverse uses only that enlarged ring, since the degree action preserves it.
The same addition to the set for all nonzero pivots preserves their first degrees and specializes the coefficients exactly.
Zero expressions remain zero by the ring map.
In particular the image \(A_i\) is eventually full, with \(c(A_i)\) given by the image of the same single fraction as \(c(A)\).

For a fixed nonzero \(f\in\mathbb CK\) one has
\[
                        \ell_{K_i}(f_i)\longrightarrow\ell_K(f).
                                                                        \tag{9}
\]
The laws of the absolute values converge weakly on a common compact interval by convergence of moments, since the identity tests on each finite set of products eventually agree.
For uniform control at zero write \(l\) for the number of terms and \(H_f\) for the maximum absolute coefficient.
Both are unchanged eventually.
Work in the free abelian subgroup generated by the support in \(K_i\).
In its torus variables substitute \(z_j\mapsto z_j u^{n_j}\), with integers \(n_j\) separating the finitely many exponent vectors by their dot products, possible by avoiding finitely many proper hyperplanes.
For each fixed \(z\) this gives a one-variable Laurent polynomial of \(l\) terms and height \(H_f\).
Apply [C542, (4)](Yin_C_A0542_v1.md#one-variable-in-a-determinant) with respect to uniform \(u\), then integrate in \(z\).
The torus measure is unchanged and the tail probability for \(|\log(|f_i|/H_f)|>x\) is at most \(6l e^{-x/l}\) for \(x\ge0\).
A monomial is immediate.
The same bound for \(f\) and truncation of the logarithm prove (9).
Applying (9) separately to numerator and denominator gives convergence for the first coefficient.

All moments of \(A_i^*A_i\) converge to those of \(A^*A\) as well.
A group element of nonidentity degree cannot vanish in any quotient, and those of identity degree are tested in the kernel.
The ordinary logarithm is upper semicontinuous under this bounded spectral convergence, by taking the infimum of the integrals of the continuous functions \(\tfrac12\log(\epsilon+x)\), \(\epsilon>0\).
Consequently
\[
         \ell_G(A)\ge\limsup_i\ell_{G_i}(A_i)
                   \ge\lim_i\ell_{K_i}(c(A_i))=\ell_K(c(A)).
\]
For \(A\) over \(E*B\) clear the finitely many coefficients on the left by a nonzero \(z\in\mathbb CK\).
Each side of (2) changes by the size of \(A\) times \(\ell_K(z)\), on the first side by multiplicativity and on the second by applying the homomorphism \(x\mapsto\ell_K(c(x))\) to the Dieudonné determinant.
This proves (2) in full.

For (3) apply [the full minor inequality of C509](Yin_C_A0509_v1.md#stabilization-and-iteration) to \(T,A\), then (2) to \(A\) and [C567, (5)](Yin_C_A0567_v1.md#prime-characteristics-and-logarithms).
The zero matrix has omitted-zero logarithm zero by convention.
The [finite-index argument of C551](Yin_C_A0551_v1.md#the-full-comparison-and-passage-to-subgroups) multiplies the logarithm by the index when passing to the larger matrix over the subgroup, proving the last bound.

### Scope of the action hypothesis

There are examples here having no bi-orderable subgroup of finite index.
Let \(B\) be the free group on two generators acting on \(K=\mathbb Z^2\) by the two matrices
\[
                         \begin{pmatrix}1&1\\0&1\end{pmatrix},
                \qquad    \begin{pmatrix}1&0\\1&1\end{pmatrix}
\]
and take the semidirect product.
For the bi-order on the free group use the [Magnus expansion as in C393](Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) sending the generators to \(1+X,1+Y\) in noncommuting series with integral coefficients.
For a nonempty reduced word written as alternating nonzero powers, the coefficient of the word of single letters of the same successive types is the product of those exponents, since every syllable is needed to attain that many runs.
This gives an embedding.
Compare the first differing coefficient in degree and then lexicographic order, which is invariant under multiplication on either side by elements with constant coefficient one.
For any finite-index subgroup of \(G\), its intersection with \(K\) is a full lattice and invariant under positive powers of both displayed actions.
A bi-order on the subgroup would induce on the lattice a nonzero nondecreasing real character as in [C517](Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank).
Every order-preserving automorphism of that lattice scales this character by a positive scalar, since the kernel is the largest proper convex subgroup and the quotient embeds in \(\mathbb R\).
Indeed the kernel is convex and the image has no proper nonzero convex subgroup.
The linear extension of the character would thus be a common nonzero left eigenvector for the two powers, which their distinct fixed lines exclude.
This proves the assertion.

There is also a genuine obstruction to simply dropping (1) from the proof of (6).
Take \(B=\mathbb Q\) with the usual order and \(K=\mathbb Z^{(\mathbb Q/\mathbb Z)}\), with the translation action in the semidirect product.
Put \(E=\mathbb C(K)\) and let \(t_s\) denote the lift of \(s\in\mathbb Q\).
Use the rational direction equal to the identity.
Start with the one-dimensional simple right module given by \(t_1-2\) over the Laurent ring \(E*\mathbb Z\).
At degree group \(n^{-1}\mathbb Z\) use the lift \(u=t_{1/n}\).
The inducing polynomial is now \(u^n-2\).
A filtration by the products of its linear factors has \(n\) one-dimensional simple factors, since left multiplication by a nonzero polynomial is injective.
They are **all isomorphic**.
Indeed for each \(n\)-th root \(\zeta\) the coefficient
\[
                    \sum_{j=0}^{n-1}\zeta^{-j}X^{e_{j/n+\mathbb Z}}
\]
is nonzero and is multiplied by \(\zeta\) under conjugation by \(u\), where \(e_{\bar s}\) is the corresponding basis element of \(K\).
Conjugation by this coefficient therefore multiplies \(u\) by \(\zeta^{-1}\).
The linear factors are conjugate up to a scalar unit, so give isomorphic modules.
Thus the multiplicity in (6) is unbounded, and no homomorphism as in (4) with a fixed positive exponent can exist, by applying it to these eigenvectors.
Nevertheless (2) and (3) hold in this example by restricting the quotient to finitely generated subgroups, each cyclic or trivial, and using the second case of the statement.
The obstruction concerns the count itself.
The argument above does not decide the bound for all possible actions.

The search on 14 December 2026 UTC covered determinant bounds for group extensions, ordered series and division rings of crossed products.
The comparisons at jumps here use the indicated project arguments with the coefficient changes made explicit.

## Current assessment

[Selected decision](#decision-reviewed-abelian-kernel)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T06:34 |
| status | open |
| reason | The scalar homomorphism, altered cyclic counts, full comparison and passage through quotients of the kernel await independent proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both determinant inequalities for all the specified extensions and their integral consequence at finite index. |
| argument | [Argument](#argument) | Whole proof, including the two last examples, all substitutions in the ordered comparison, and specialization of the division ring expressions. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Series with the lifts in this extension, analytic ranks, positive letter presentations, first coefficients and (5) there. |
| dependency | [C566](Yin_C_A0566_v1.md#several-independent-exponent-differences) | Bounded number of factors at complex affine rank at least two by exposed differences, and the [finite lattice reduction](Yin_C_A0566_v1.md#argument). |
| dependency | [C525](Yin_C_A0525_v1.md#finitely-many-jumps) | Real quotients and telescoping, [elimination](Yin_C_A0525_v1.md#solving-away-the-other-cosets) and [relative index](Yin_C_A0525_v1.md#the-relative-index-of-a-full-matrix). |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Additivity and finiteness of the logarithms, cyclic fractions and the comparison at invertible constant term. |
| dependency | [C523](Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials) | Cyclic determinant reduction over division coefficients. |
| dependency | [C526](Yin_C_A0526_v1.md#cosets-and-the-coefficient-domain) | Ore property, cyclic module weights, invariance under conjugation and passage to the order on a finite lattice. |
| dependency | [C549](Yin_C_A0549_v1.md#argument) | Entire cyclic induction, integer counts, localization and series module argument with the finite bounds in (6) or a final cyclic stage. |
| dependency | [C550](Yin_C_A0550_v1.md#argument) | Finite lattice divisor groups, cyclic localization, weights, induction and common factors with the verified coefficient inputs. |
| dependency | [C551](Yin_C_A0551_v1.md#argument) | Rational direction, finite descent, stabilizers, ordered site calculation, summation and restriction to subgroups. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, regular traces and rational operations on affiliated operators. |
| dependency | [C542](Yin_C_A0542_v1.md#one-variable-in-a-determinant) | Estimate (4) applied after restricting to translates of a circle in a direction separating the support exponents, for (9). |
| dependency | [C509](Yin_C_A0509_v1.md#stabilization-and-iteration) | Full minor comparison, including the singular case. |
| dependency | [C517](Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) | Nondecreasing character on a finitely generated ordered subgroup in the first example. |
| support | [C393](Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) | Magnus expansion for the order in the first example. |

### Decision reviewed-abelian-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-14T06:44 |
| status | proved |
| reason | The multiplicative power on the kernel is enough to bound both multiplicity and stabilizer index. A cyclic terminal stage also suffices without that power. The comparison at each jump then uses only the ordered quotient, and specialization of the pivot coefficients passes the estimate to the stated approximations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both determinant inequalities for all the specified extensions and their integral consequence at finite index. |
| argument | [Argument](#argument) | Whole proof, including the two last examples, all substitutions in the ordered comparison, and specialization of the division ring expressions. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Series with the lifts in this extension, analytic ranks, positive letter presentations, first coefficients and (5) there. |
| dependency | [C566](Yin_C_A0566_v1.md#several-independent-exponent-differences) | Bounded number of factors at complex affine rank at least two by exposed differences, and the [finite lattice reduction](Yin_C_A0566_v1.md#argument). |
| dependency | [C525](Yin_C_A0525_v1.md#finitely-many-jumps) | Real quotients and telescoping, [elimination](Yin_C_A0525_v1.md#solving-away-the-other-cosets) and [relative index](Yin_C_A0525_v1.md#the-relative-index-of-a-full-matrix). |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Additivity and finiteness of the logarithms, cyclic fractions and the comparison at invertible constant term. |
| dependency | [C523](Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials) | Cyclic determinant reduction over division coefficients. |
| dependency | [C526](Yin_C_A0526_v1.md#cosets-and-the-coefficient-domain) | Ore property, cyclic module weights, invariance under conjugation and passage to the order on a finite lattice. |
| dependency | [C549](Yin_C_A0549_v1.md#argument) | Entire cyclic induction, integer counts, localization and series module argument with the finite bounds in (6) or a final cyclic stage. |
| dependency | [C550](Yin_C_A0550_v1.md#argument) | Finite lattice divisor groups, cyclic localization, weights, induction and common factors with the verified coefficient inputs. |
| dependency | [C551](Yin_C_A0551_v1.md#argument) | Rational direction, finite descent, stabilizers, ordered site calculation, summation and restriction to subgroups. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, regular traces and rational operations on affiliated operators. |
| dependency | [C542](Yin_C_A0542_v1.md#one-variable-in-a-determinant) | Estimate (4) applied after restricting to translates of a circle in a direction separating the support exponents, for (9). |
| dependency | [C509](Yin_C_A0509_v1.md#stabilization-and-iteration) | Full minor comparison, including the singular case. |
| dependency | [C517](Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) | Nondecreasing character on a finitely generated ordered subgroup in the first example. |
| support | [C393](Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) | Magnus expansion for the order in the first example. |
| support | [R513 on the congruence calculation](../audits/reviews/Yin_R_A0513_v1.md#the-scalar-and-the-period-bound) | Morris, Mor15 version 1.0, Theorem 4.8.2, proof of Case 1 on pp. 66–67 for the classical binomial argument. |
| review | [Independent finding R513](../audits/reviews/Yin_R_A0513_v1.md#finding) | Both inequalities, the substitutes for the scalar count, the checked chain of earlier inputs, limits, finite extensions and examples. The homomorphism in the denominator calculation has been made explicit as indicated. |
