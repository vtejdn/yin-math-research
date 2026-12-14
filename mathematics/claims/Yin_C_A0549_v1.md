---
author: Yin
---

# Integer multiplicities for skew Laurent rings with rational degrees

The main agent for Yin developed this argument on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S26](../strategies/Yin_S_A0026.md#mechanism).
Over an increasing union of cyclic subgroups a factor can split indefinitely.
For an abelian upper subgroup [C528](Yin_C_A0528_v1.md#statement) follows a single factor by a discrete valuation.
Here the coefficient division ring can be noncommutative.
We count composition factors, using the leading complex coefficient of a semilinear determinant to bound both multiplicity and the number of choices moved by conjugation.
Inverting the elements with count zero then gives a right Noetherian ring suitable for [C526](Yin_C_A0526_v1.md#statement).

## Statement

Let \(J\) be a countable bi-ordered group, \(H\lhd J\), and \(\phi:H\to\Xi\) a surjection to a nonzero additive subgroup of \(\mathbb Q\).
Assume conjugation by \(J\) preserves \(\phi\).
No compatibility between \(\phi\) and the bi-order is needed.
Write \(N=\ker\phi\).
Use the [division rings in ordered series of C517](Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) with complex coefficients.
Put \(K=D_N,\ F=D_H\).
For a nonzero cyclic \(C\le\Xi\) let \(S_C=K*C\) be the subring of finite sums of terms \(a u\), with \(a\in K,\ u\in H,\ \phi(u)\in C\).
Write \(S=K*\Xi=\bigcup_C S_C\).
Conjugation \(\beta_j\) by \(j\in J\) acts on all these rings.
Its transport of a right module replaces scalar multiplication by \(a\) with the old multiplication by \(\beta_j^{-1}(a)\).
In particular a presented module is transported by applying \(\beta_j\) to its presentation matrix.

Take a simple right \(S_C\)-module \(P\) of finite positive dimension \(d\) over \(K\).
There is a homomorphism
\[
                          v:F^\times\to\mathbb Z                    \tag{1}
\]
vanishing on \(K^\times\) and \(H\), nonnegative on \(S\setminus\{0\}\), with the following properties.

* For each cyclic \(C'\supseteq C\), one can take a simple constituent \(P'\) of \(P\otimes_{S_C} S_{C'}\) and a positive integer \(e_{C'}\) such that, on every square \(B\) over \(S_{C'}\) invertible over \(F\),
  \[
               v(\operatorname{Det}_F B)
                      =e_{C'}\sum_{Q\in H\cdot P'}
                         [\operatorname{coker}_{S_{C'}} B:Q].       \tag{2}
  \]
  Here the orbit consists of distinct isomorphism classes under transport, the brackets count ordinary composition factors, and \(\operatorname{Det}\) is the Dieudonné determinant.
  For \(C'=C\) take \(P'=P\).
* Put \(J_v=\{j\in J:v\circ\beta_j=v\}\), and let \(J_{[P]}\) be the stabilizer of the \(H\)-orbit of \(P\).
  Then
  \[
                     H\le J_v\le J_{[P]},\qquad
                     [J_{[P]}:J_v]\le d .                          \tag{3}
  \]
* The subset \(\mathcal D=\{a\in S\setminus\{0\}:v(a)=0\}\) is a right denominator set.
  The ring \(S_v=S\mathcal D^{-1}\subset F\) is a right principal ideal domain with fraction division ring \(F\), invariant under \(J_v\).
  For each square matrix \(B\) over \(S_v\) invertible over \(F\),
  \[
              v(\operatorname{Det}_F B)\ge0,
       \qquad v(\operatorname{Det}_F B)=0
                   \quad\Longleftrightarrow\quad B\in{\rm GL}(S_v). \tag{4}
  \]
  The determinant count in (4) defines an invariant additive nonnegative weight on finitely generated torsion right \(S_v\)-modules by taking the cokernel.
  In particular the [ordered series construction of C526](Yin_C_A0526_v1.md#reduction-of-series-modulo-a-submodule) applies to \(S_v\) and any bi-ordered outer quotient acting as specified below.

The function \(v\) is used as a multiplicative count, written additively.
No inequality for \(v(a+b)\) is asserted.

## Argument

### Cyclic stages and induction

The homogeneous terms at distinct degrees are independent by their disjoint supports in the ordered series of \(H\).
For a lift \(t\) of the positive generator of \(C\) the ring \(S_C\) is the skew Laurent polynomial ring over \(K\) with \(t a t^{-1}=\beta_t(a)\).
The [division algorithm of C523](Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials) and its opposite-ring form give division with remainder on both sides by width in the powers of \(t\).
Thus the ring is principal on both sides.
Any quotient \(S_C/a S_C\) for \(a\ne0\) has right \(K\)-dimension the width of \(a\), since after multiplying by a power to start at zero one reduces to powers from zero through one less than the width, with independence by additivity of widths.
Right multiplication by a unit to shift the powers preserves the ideal.
The same division argument works for negative exponents by successively cancelling them at the low end and high exponents at the high end.

Such a ring has common nonzero right multiples by the [right Noetherian domain argument of C385](Yin_C_A0385_v1.md#why-the-central-parameter-ring-is-a-domain-and-is-ore).
Every finite subset of \(S\) lies in one such ring.
Its union \(S\) therefore has right fractions in \(F\), and those fractions give all of \(F\) since the fraction division ring contains \(\mathbb CH\) and lies in \(F\).
A square full matrix over \(S_C\) is already invertible over its own fraction division ring by elimination.
Its cokernel has finite \(K\)-dimension by clearing denominators on each of finitely many generators.
In particular it has a composition series, with multiplicities independent of the series by the finite length argument.
One can see independence by comparing distinct first simple submodules via their direct sum and then using induction on the quotient.
All simples here are quotients by nonzero principal right ideals, by taking a cyclic generator and using finite \(K\)-dimension.

Let \(C\subseteq B\) be cyclic with index \(m=[B:C]\).
The ring \(S_B\) is free on both sides over \(S_C\) on the representatives of \(B/C\), all of them group units.
For \(Y=P\otimes_{S_C} S_B\), restriction to \(S_C\) gives the direct sum of the \(m\) conjugates of \(P\), counting repeats.
In particular this restriction is semisimple.
The module \(Y\) is semisimple over \(S_B\) as well.
To split a submodule take an \(S_C\)-linear retraction onto it and average its conjugates by the right multiplications by those representatives.
The conjugated maps are still \(S_C\)-linear, since the representatives normalize \(S_C\).
Changing representatives only inserts multiplications already commuting with the retraction.
Right multiplication permutes the conjugates in the average, giving \(S_B\)-linearity.
This proves the assertion.

Every simple summand of \(Y\) is a twist of any fixed one by a character of \(B/C\) acting on the homogeneous terms.
Indeed choose a quotient map \(Y\to Q\) to a simple summand.
It is injective on the original \(P\) since that copy generates \(Y\), hence injective on each of the \(m\) translates separately.
Precomposing by all character scalings on these translates gives homomorphisms to character twists of \(Q\).
Their joint kernel is zero by finite character orthogonality.
Thus all constituents belong to this orbit, and since character twists preserve \(Y\) up to isomorphism they all have the same multiplicity \(e\).

Write \(r\) for the number of distinct constituents and \(d'\) for the dimension over \(K\) of each.
Then
\[
                            r e d'=m d .                           \tag{5}
\]
The restriction of each constituent to \(S_C\) contains \(P\), since a quotient map to it does not vanish on \(P\).
It has only the translates of \(P\) by elements in \(\phi^{-1}(B)\) as simple summands, and contains each of them by the action of these representatives.
In particular two simple modules over \(S_C\) have a common constituent on induction to \(S_B\) exactly when related by one of these conjugations.
The implication from conjugation also follows by transporting the induced module by an inner automorphism of \(S_B\).

### The leading scalar bound

For an element of \(K^\times\) let \(\operatorname{lc}\) be the nonzero complex coefficient of its first term in the ordered series.
The order on \(N\) is the one induced by the given bi-order throughout.
The first term of a product is the product of the first terms, so \(\operatorname{lc}\) is a homomorphism to \(\mathbb C^\times\).
It is invariant under conjugation by \(J\), since \(N\) is normal and conjugation preserves the order.
It is one on each element of \(N\).
In particular it acts on Dieudonné determinants over \(K\).

Choose \(t_B\) above the positive generator of \(B\).
On any simple constituent \(Q\) of \(Y\), multiplication on the right by \(t_B\) is an invertible semilinear transformation for \(\beta_{t_B}^{-1}\).
In a right \(K\)-basis write it on coordinate columns as \(x\mapsto M\beta_{t_B}^{-1}(x)\).
Define
\[
                              c(Q)=\operatorname{lc}(\operatorname{Det}_K M).
\]
Changing basis replaces \(M\) by \(U^{-1}M\beta_{t_B}^{-1}(U)\), which preserves this scalar.
For a change of lift one must keep track also of the semilinearity.
Replacing the lift by \(t_B a\) for \(a\in N\) changes the action to
\(x\mapsto M\beta_{t_B}^{-1}(x)a=(M a I)\beta_{t_B a}^{-1}(x)\).
The determinant changes by the class of \(a^{d'}\), killed by \(\operatorname{lc}\).
It follows likewise that transport by \(j\in J\) preserves \(c(Q)\).
In the transported basis one can use the lift \(\beta_j(t_B)\), and the matrix becomes \(\beta_j(M)\).

A character twist multiplying the action of \(t_B\) by \(\zeta\) changes \(c(Q)\) by the factor \(\zeta^{d'}\).
As the \(m\)-th roots of unity act transitively on the \(r\) classes of constituents, their stabilizer of size \(m/r\) is contained in the roots killing this factor.
In particular \(m/r\) divides \(d'\).
For any prescribed value of the leading scalar the number of distinct constituent classes with that value is at most
\[
                   \frac{\gcd(m,d')}{m/r}\le\frac{d'}{m/r}
                                =\frac{d}{e}.                       \tag{6}
\]
In particular \(e\le d\), independently of the index of the extension.
The same observation bounds by \(d\) the orbit of any selected constituent under the stabilizer of \(P\) in \(J\).
The bound concerns isomorphism classes.
It does not require the constituent itself to admit a preferred polynomial generator.

### An increasing sequence of stages

Choose cyclic subgroups \(C=C_0\subseteq C_1\subseteq\cdots\) exhausting \(\Xi\), possibly eventually constant.
Set \(P_0=P\) and at each step choose any simple constituent \(P_{i+1}\) of the induction of \(P_i\) to \(S_{C_{i+1}}\).
Induction is exact, since the larger rings are free as left modules over the smaller ones.
Thus \(P_j\) occurs on induction from each \(P_i\) with \(i\le j\).

For a finite length torsion module \(M\) over \(S_D\) with \(D\) a nonzero cyclic subgroup of \(\Xi\), set
\[
           w_D(M)=\lim_{i\to\infty}
                [M\otimes_{S_D} S_{C_i}:P_i] ,                    \tag{7}
\]
starting when \(D\subseteq C_i\).
The counts are nondecreasing by exactness and transitivity of induction.
For each simple factor of \(M\), its contribution at any later stage is at most its own \(K\)-dimension by (6) applied directly from \(D\) to that stage.
Thus the counts stabilize at a nonnegative integer bounded by \(\dim_K M\).
They are additive and unchanged by passage to larger cyclic rings using induction.

If \(C'\supseteq C\), choose \(i\) with \(C'\subseteq C_i\).
Inducing first from \(C\) to \(C'\) and then to \(C_i\) gives a constituent \(P'\) at \(C'\) which induces to a module containing \(P_i\).
It has positive weight (7).
Another simple at \(C'\) has positive weight exactly when it is related to \(P'\) by transport by some \(h\in H\).
Indeed if both weights are positive they contribute to the same \(P_j\) eventually, so this follows from restriction of that constituent.
Conversely any such \(h\) lies over \(C_j\) eventually, making the two induced modules isomorphic from then on.
Thus their positive weights are equal.
This proves the orbit form of the right side of (2) for the function \(w_{C'}\), with \(e_{C'}=w_{C'}(P')\).

On \(a\in S\setminus\{0\}\) put \(v(a)=w_D(S_D/aS_D)\) at any stage containing \(a\).
It is well defined by (7).
For \(a,b\ne0\) in a common stage the sequence
\[
          0\longrightarrow S_D/bS_D
             \xrightarrow{\,a\,} S_D/abS_D
             \longrightarrow S_D/aS_D\longrightarrow 0
\]
is exact, so \(v(ab)=v(a)+v(b)\).
This extends to (1) by \(v(a b^{-1})=v(a)-v(b)\), since any two right denominators admit a common right multiple and multiplication uses the same common multiple operation.
In particular \(v\) vanishes on \(K^\times\) and on group elements of \(H\), which are units at finite stages.

For a square full matrix \(B\) at any cyclic stage the same exact sequence for products gives additivity of \(w_D(\operatorname{coker} B)\).
Triangular reduction by elementary column operations and interchanges is available by the skew Laurent division algorithm.
In more detail, in the first row divide each entry by the current nonzero pivot with remainder, subtract the column multiple and use any nonzero remainder as the new pivot.
Widths decrease on replacement, and after clearing the row one proceeds to the lower block.
The determinant value and the weight are unchanged by these operations.
For a triangular matrix the weight is the sum of the weights for the diagonal, by projection onto the first coordinate and injectivity of the first diagonal entry in the lower triangular case.
This gives \(w_D(\operatorname{coker} B)=v(\operatorname{Det}_F B)\), proving (2).

### The finite orbit of the count

Let \(J_P\) denote the stabilizer of the class of \(P\).
We have \(J_{[P]}=H J_P\) and \(H\le J_v\) by inner invariance of (1).
Moreover \(J_v\le J_{[P]}\) by (2), since \(P\) has a scalar presentation over \(S_C\).

The orbit under \(J_P\) of each \(P_i\) has size at most \(d\) by (6), applied directly from the initial stage.
To see that this bounds the orbit of the **function** \(v\), suppose \(d+1\) transports of \(v\) by elements of \(J_P\) were distinct.
Choose finitely many test elements of \(S\setminus\{0\}\) distinguishing every pair, possible since the fraction extensions are determined there.
The stabilized counts for this finite list and the finitely many transports can be evaluated at the same \(C_i\), preserved by \(J_P\).
At that stage each transported count on these tests is the composition multiplicity at the corresponding transported \(P_i\), by functoriality of the presentations.
There are at most \(d\) such lists, a contradiction.
This proves (3).

### The ring where zero counts are inverted

For nonzero \(a,b\in S\) with \(b\in\mathcal D\), take a common cyclic stage \(S_D\).
There are nonzero \(r,s\in S_D\) with
\[
                   aS_D\cap bS_D=a r S_D,\qquad ar=bs,
\]
by principality and the common multiple property.
The map induced by left multiplication by \(a\) injects \(S_D/rS_D\) into \(S_D/bS_D\).
Its weight is zero by (7), giving \(r\in\mathcal D\).
This is precisely the right Ore condition with denominators in \(\mathcal D\).
The zero numerator is immediate.
There are no zero divisors.
This also gives common right multiples within \(\mathcal D\) for any two denominators, since then \(v(s)=0\).
It follows by usual addition and multiplication of right fractions that the displayed \(S_v\) is a subring of \(F\).
The count is nonnegative on its nonzero elements, and it vanishes precisely on its units by the fraction formula.
The stabilizer \(J_v\) preserves the ring by preservation of \(S\) and of \(\mathcal D\).

Every finitely generated right ideal of \(S_v\) is principal.
Remove the right denominators of the generators, which are units, and generate the ideal of their numerators first inside a single cyclic skew Laurent ring and then in \(S_v\).
In a nonzero right ideal choose a nonzero element \(a\) of least count.
For any other element \(b\), a generator \(x\) of \(aS_v+bS_v\) has \(v(x)\le v(a)\), hence equality.
The multiplier on the right of \(x\) giving \(a\) is therefore a unit.
Thus \(b\in a S_v\).
In particular \(S_v\) is right Noetherian.

For a square full \(B\) over \(S_v\), clear denominators by right multiplication by a diagonal matrix with entries in \(\mathcal D\).
This is invertible over \(S_v\) and has count zero.
At a common cyclic stage use the preceding triangular reduction.
Each diagonal count is nonnegative, and if the sum is zero then each diagonal is a unit in \(S_v\), proving invertibility over that ring.
The converse follows by applying nonnegativity also to the inverse.
This proves (4).

Every finitely generated torsion right module over this principal domain has a presentation by a full square matrix.
Here torsion means that every element is killed on the right by a nonzero ring element.
Indeed the kernel of a finite free cover is free of rank at most the initial rank, by splitting off one generator of its first coordinate image and proceeding on the remaining coordinates.
It has at least that rank because it contains a nonzero multiple of each basis vector, and passage to \(F\) checks independence and spanning by clearing right denominators.
The [two-cover proof of C526](Yin_C_A0526_v1.md#cyclic-comparisons-on-torsion-modules) compares any two presentations by a block triangular presentation for the sum of the covers.
It gives independence of \(v(\operatorname{Det} B)\) from the presentation by (4).
Lifting a free cover in a short exact sequence gives additivity by the same block formula there.
All these arguments use only the principal right ideals, the fraction division ring and the vanishing on invertible changes of basis proved above.
The weight is invariant under transport by \(J_v\) by (1).

### Use in ordered series

Suppose now \(H\) is convex in \(J_v\).
Write \(\Gamma=J_v/H\), with its quotient order, and use representatives in \(J_v\) with identity representative at the identity coset.
Write \(\mathcal F=F((\Gamma))\) for the ordered series division ring with conjugations and representative factors given by these lifts and \(R_v=S_v((\Gamma))\) for its subring.
The factors are in \(H\), hence are units of count zero.
The count of the first coefficient is a homomorphism
\[
            \rho:\mathcal F^\times\to\mathbb Z
\]
by (1), invariance under \(J_v\) and the multiplication formula for the first term.
The finitely generated torsion right \(R_v\)-modules form a Serre class with a nonnegative additive weight giving on every full square \(B\) over \(R_v\)
\[
                     w_{R_v}(\operatorname{coker} B)
                               =\rho(\operatorname{Det}_{\mathcal F} B).
                                                                         \tag{8}
\]

Here is the precise substitution in [C526](Yin_C_A0526_v1.md#reduction-of-series-modulo-a-submodule).
In the reduction modulo a submodule the only coefficient finiteness assumption is that submodules of free right modules of finite rank over the coefficient ring are Noetherian.
This holds for \(S_v\).
Its conjugations by \(J_v\) preserve \(S_v\), and the ordered series and the right actions used there are the ones just defined.
Thus that reduction proves right Noetherianity of \(R_v\) and the existence of the maximal representative for submodules of the indicated nonnegative series lattices.
The series division ring need not be the fraction ring of \(R_v\).
Right Noetherianity supplies common right multiples inside \(R_v\), and its right fractions embed in \(\mathcal F\).
In [the comparison of filtrations](Yin_C_A0526_v1.md#comparing-the-filtrations) replace \(w_S\) by the weight of (4).
Only additivity on finitely generated torsion modules and invariance under the conjugations are used for the paired subquotients.
This makes the weight on the quotient of the two consecutive filtration steps at the identity independent of the chosen free cover.
The [additivity and determinant calculation](Yin_C_A0526_v1.md#additivity-and-the-determinant) then uses the count of a nonzero coefficient \(x\) as the weight of \(S_v/x S_v\), which is precisely (4).
It proves (8), allowing all submodules and quotients as required for the [orbit argument of C525](Yin_C_A0525_v1.md#the-orbit-argument-and-its-general-hypotheses).
In this substitution \(\ker\phi\) does not need to be convex, since the ordered series are taken over \(\Gamma\), not over \(\Xi\).

### Source scope

The search of 14 December 2026 UTC covered simple modules under finite cyclic extensions, skew Laurent polynomial rings over division rings and localization at classes of irreducibles.
The finite averaging, character separation, scalar bound and localization have been proved above.
No general existence theorem for a noncommutative valuation or for localization at a specified collection of simple modules is assumed.
The [dyadic example in L107](../ledger/Yin_L_A0107_v1.md#a-module-with-no-best-representative) concerns arbitrary submodules before localization.
Here the integer bound (6) permits a Noetherian ring after localization at the chosen count.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-counts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:50 |
| status | open |
| reason | The bound on multiplicities and stabilizer indices, the localization and the series weight await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All counts, finite orbits, the localization, and the [series application](#use-in-ordered-series) with convex upper subgroup. |
| argument | [Argument](#argument) | Whole proof including (5)–(8), the finite-index extensions and the substitution in C526. |
| dependency | [C517](Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) | Ordered series, leading complex coefficient, Dieudonné determinants and subgroup division rings. |
| dependency | [C523](Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials) | Cyclic skew Laurent division. |
| dependency | [C385](Yin_C_A0385_v1.md#why-the-central-parameter-ring-is-a-domain-and-is-ore) | Common right multiples in right Noetherian domains. |
| dependency | [C526 on the coefficient ring](Yin_C_A0526_v1.md#cyclic-comparisons-on-torsion-modules) | The two-cover calculation for a right principal domain. |
| dependency | [C526 on series](Yin_C_A0526_v1.md#reduction-of-series-modulo-a-submodule) | Noetherian reduction, followed by [comparison of filtrations](Yin_C_A0526_v1.md#comparing-the-filtrations) and the [additivity and determinant formula](Yin_C_A0526_v1.md#additivity-and-the-determinant). |
| support | [C525](Yin_C_A0525_v1.md#the-orbit-argument-and-its-general-hypotheses) | Required module closure properties and normalizer action. |

### Decision reviewed-cyclic-counts

| Field | Value |
| --- | --- |
| date | 2026-12-14T03:19 |
| status | proved |
| reason | The leading coefficient of the semilinear determinant bounds the multiplicity throughout induction and the orbit of the stabilized count. Zero counts admit common right multiples of zero count. The localized coefficient ring is right Noetherian and has the claimed weight. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All counts, finite orbits, the localization, and the [series application](#use-in-ordered-series) with convex upper subgroup. |
| argument | [Argument](#argument) | Whole proof including (5)–(8), the finite-index extensions and the substitution in C526. |
| dependency | [C517](Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) | Ordered series, leading complex coefficient, Dieudonné determinants and subgroup division rings. |
| dependency | [C523](Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials) | Cyclic skew Laurent division. |
| dependency | [C385](Yin_C_A0385_v1.md#why-the-central-parameter-ring-is-a-domain-and-is-ore) | Common right multiples in right Noetherian domains. |
| dependency | [C526 on the coefficient ring](Yin_C_A0526_v1.md#cyclic-comparisons-on-torsion-modules) | The two-cover calculation for a right principal domain. |
| dependency | [C526 on series](Yin_C_A0526_v1.md#reduction-of-series-modulo-a-submodule) | Noetherian reduction, followed by [comparison of filtrations](Yin_C_A0526_v1.md#comparing-the-filtrations) and the [additivity and determinant formula](Yin_C_A0526_v1.md#additivity-and-the-determinant). |
| support | [C525](Yin_C_A0525_v1.md#the-orbit-argument-and-its-general-hypotheses) | Required module closure properties and normalizer action. |
| review | [Independent finding R492](../audits/reviews/Yin_R_A0492_v1.md#finding) | The whole argument including multiplicities, finite stabilizer index, the Ore condition and the ordered series application when H is convex. |
| support | [Hun74 on finite length](../literature/pdf/Hun74.pdf#page=401) | VIII.1.8–11 with opposite rings in the scope on p. 372. |
| support | [Hun74 on splitting](../literature/pdf/Hun74.pdf#page=463) | IX.3.6 on p. 437 applied to the restricted direct sum of simple right modules. |
| support | [Coh06](../literature/pdf/Coh06.pdf#page=62) | Theorem 0.7.1, Proposition 0.7.3 and Corollary 0.7.7 for right fractions and common multiples. |
