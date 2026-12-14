---
author: Yin
---

# Independent review of integer multiplicities for skew Laurent rings with rational degrees

## Finding

At 2026-12-14T02:55 UTC I independently reviewed for Yin the entire [C549 candidate](../../claims/Yin_C_A0549_v1.md#decision-initial) of 2026-12-14T02:50 UTC, unfiltered Git blob `911b6673163a09342aced152ea1b935e35f490cc`.
I worked in a separate agent context and took no part in developing the argument.
I received the locator, hash and review scope without development dialogue, defenses or prior findings on the proof.
I formed my initial findings from the candidate's mathematical text, the Task contract and the relevant arguments and source evidence before consulting the assessment tables and earlier project reviews.
I checked the substitutions in the earlier arguments directly.

**Verdict.** The proof establishes (1)–(4) for every stated \(P\) and establishes (8) under the additional convexity of \(H\) in \(J_v\).
In (3) the finite index is relative to the stabilizer of the \(H\)-orbit of \(P\).
The result gives neither an index bound in all of \(J\) nor an inequality for sums in \(F\).
It supplies module weights for the indicated stabilizer and leaves the [A0006 lower bounds](../../tasks/Yin_T_A0006_v2.md#contract) unresolved in their full scope.

### Cyclic stages and finite induction

In the restricted bi-order, series over \(N\) form a division subring of the series over \(H\).
Thus distinct degrees have disjoint supporting cosets even for nonconvex \(N\).
The lift of a generator normalizes \(K\), and the extreme terms multiply without cancellation, so widths add.
Right division follows from C523 over the opposite ring with inverse automorphism.
After shifting the divisor to exponents \(0,\ldots,l\), removing negative powers first and then powers at least \(l\) gives the claimed \(l\)-dimensional right quotient.
Independence follows since a nonzero multiple has width at least \(l\), and width zero means a unit.
The right Noetherian domain argument of C385 applies at each stage.
Every finite set of rational degrees generates a cyclic subgroup, so any two denominators have a common right multiple in \(S\).
The right fractions contain \(\mathbb CH\) and are contained in the division ring it generates, giving \(F\).
Elimination detects fullness over the smaller fraction ring, and clearing the denominators of the inverse on each coordinate vector makes the cokernel a sum of finitely many cyclic images of finite \(K\)-dimension.
The same dimension conclusion holds for every finite length torsion module by its cyclic simple factors.
Two distinct first simple submodules have zero intersection, so comparing through their direct sum proves independence of multiplicities by induction.

For \(A=S_C\subset S_B\), the copy \(P\otimes u\) has right action by \(\beta_u(a)\) on \(P\) for \(a\in A\).
This is transport by \(u^{-1}\), which gives the same list of translates as the representatives vary.
If \(f\) is an \(A\)-linear retraction onto an \(S_B\)-submodule, the maps \(y\mapsto f(yu)u^{-1}\) remain \(A\)-linear retractions and are unchanged by replacing \(u\) by \(u a\) for \(a\in A^\times\).
Left translation permutes the cosets, so their average commutes with right multiplication by each representative and splits the submodule over \(S_B\).
The scalar \(1/m\) is central.

A quotient map to a simple summand \(Q\) is injective on the generating copy of \(P\) and hence on each translate separately.
Scaling the summands of degree \(k\bmod m\) by \(\zeta^k\) intertwines the action with the character twist and preserves the isomorphism class of the induced module.
For a vector in every twisted kernel, summing the images against \(\zeta^{-h}\) over all \(m\)-th roots gives \(m\) times the image of its \(h\)-component, by the finite geometric sum.
Each component therefore vanishes.
This embeds the induction into the sum of twists of \(Q\), and twisting back proves transitivity and equality of multiplicities.
Restriction of a quotient contains every translate of \(P\) and has no other simple types.
Conversely transport by a representative is inner upstairs and commutes with induction up to isomorphism.
This proves the common-constituent test, including repeated translates.

### Scalar bound and stabilization

The least coefficient is multiplicative by bi-invariance and fixed by conjugation by \(J\), which preserves \(N\) and its order.
It thus evaluates the Dieudonné determinant on its abelianized target.
Writing \(\sigma=\beta_{t_B}^{-1}\), the basis change \(U^{-1}M\sigma(U)\) contributes two cancelling scalar factors.
For \(a\in N\), the new automorphism for \(t_B a\) is \(x\mapsto a^{-1}\sigma(x)a\) entrywise.
Left multiplication by \(M(aI)\) on this column gives exactly \(M\sigma(x)a\).
The extra determinant class is \(a^{d'}\), with least coefficient one.
Under transport by \(j\) the lift \(\beta_j(t_B)\) still has the same positive degree, and applying \(\beta_j\) to \(M\) leaves the scalar unchanged.

A character multiplying the action by \(\zeta\) contributes \(\zeta^{d'}\).
The stabilizer of a constituent has order \(m/r\) and lies in the kernel of this power map on the \(m\)-th roots.
Each nonempty scalar fiber therefore contains \(\gcd(m,d')/(m/r)\) classes.
Since \(\dim_K Y=md\), equation (5) makes this at most \(d/e\), proving (6) even for \(m=1\).
In particular \(e\le d\), and \(J_P\) moves a chosen class only within one such fiber.

Exhaustion by cyclic subgroups follows by adjoining one rational degree at a time.
Freeness on the left gives exact induction, so the multiplicities in (7) cannot decrease.
Applying (6) from the starting stage of each simple factor directly to the final stage bounds its contribution by its starting dimension, independently of the intervening indices.
This gives integer stabilization, additivity and compatibility by transitivity, including an eventually constant exhaustion.
For an intermediate \(C'\), decomposing the induction through \(C'\) supplies a \(P'\) contributing to the selected later \(P_i\).
Two positive weights eventually contribute to the same constituent, hence come from the same \(H\)-orbit.
Conversely the conjugating element belongs to a later stage, making the corresponding inductions isomorphic thereafter.
This proves the single common multiplier in (2), and only finitely many terms can contribute to each cokernel.

Left multiplication by \(a\) identifies the kernel of reduction modulo \(aS_D\) from \(S_D/abS_D\) with \(S_D/bS_D\).
This proves product additivity and the right fraction formula by common denominators.
Units at finite stages include \(K^\times\) and \(H\).
Column operations preserve the cokernel and have zero determinant count, including signs.
Right division decreases pivot widths, and projection to the first coordinate in a lower triangular presentation has kernel the smaller block cokernel by injectivity of the first pivot.
This proves the matrix formula.
Applying it to a scalar presentation of \(P\) forces \(J_v\le J_{[P]}\).
Inner invariance gives \(H\le J_v\), and \(J_{[P]}=H J_P\).
Any \(d+1\) different transports under \(J_P\) would differ on a finite separating list in \(S\).
One stage realizes the stabilized counts for all transformed tests, whereas the transported \(P_i\) have at most \(d\) classes there.
This contradiction proves (3) without interchanging an infinite orbit and a limit.

### Localization and ordered series

For \(aS_D\cap bS_D=arS_D\), the kernel of \(x\mapsto ax+bS_D\) is exactly \(rS_D\) by cancellation.
Hence \(v(b)=0\) forces \(v(r)=0\) by nonnegativity and additivity on submodules and quotients.
This proves the required right Ore condition, with regular denominators, and when \(a\) also has count zero both multipliers have count zero.
A nonzero element of \(S_v\) has zero count precisely when its numerator is also a denominator, equivalently when it is a unit.
Finite lists generate principal right ideals by removing their unit denominators and working at one stage.
A nonzero element of least count in an arbitrary right ideal generates it, since a generator for its sum with any second principal right ideal divides it with unit right multiplier.
The fractions still give \(F\).
Clearing each matrix column by a common denominator of count zero reduces (4) to the triangular calculation, where a zero sum forces unit diagonal entries.
The inverse gives the converse.

Projecting a submodule of a finite free module onto one coordinate splits off its nonzero principal image by lifting a generator.
For a torsion quotient the kernel contains a nonzero multiple of every basis vector, so its free basis gives a full square matrix over \(F\).
For two covers the combined kernel basis uses the first kernel basis and corrected lifts of the second free basis, giving an identity block.
For an extension, lifted relations of the quotient can be corrected through the submodule cover, yielding the two kernel blocks.
These calculations of C526 need only (4) on basis changes and determinant additivity, giving independence and additivity also for zero modules.
Transport by \(J_v\) preserves the count of each presentation.

With \(H\) convex and normal in \(J_v\), C523 gives the grouped division ring by first choosing the least coset and then its least term.
After normalizing a series at the identity, the inverse recursion uses only earlier cosets.
Twists preserve \(S_v\) and the factors in \(H\) are units of count zero, proving multiplicativity of the leading count.
For C526's reduction, the coefficient submodules \(J_g\subset S_v^a\) increase and admit finite sets of lifts.
At each stage the possible corrections lie in \(T^*U\) in C526's notation.
The inverse of \(1-\sum_{t\in T}t\) in \(\mathbb C((\Gamma))\) has positive coefficients throughout its support by the inverse recursion, so its support contains \(T^*\).
The ordered product with the indicator series of \(U\) gives well-ordered support and finite contributions at each coset.
Thus each accumulated multiplier is an actual nonnegative-degree series and the correction stays in the submodule even at a limit cut.
Each restart strictly enlarges \(J_g\), so Noetherianity gives a maximum for nonzero classes.
For a right \(R_v\)-submodule all \(J_g\) coincide by shifting, giving the finite generators at every cut in C526 (6) and right Noetherianity of \(R_v\).

Normalizing a right annihilator kills each identity-degree class by a nonzero constant.
The paired subquotients in C526 (7) are related by right translation by \(s_g^{-1}\), twisting scalars by \(\beta_{s_g}\), so their weights agree.
The maximum property exhausts both filtrations by jumps, and infinitely many jumps would give a strictly increasing chain on one of the two Noetherian sides by inversion of indices.
The weight therefore agrees for both covers.
The generators at every cut realize the intersection filtration on a submodule, giving the exact sequence at the identity and additivity.
The trivial quotient order gives the coefficient calculation directly.
Right Noetherianity and nonzero products of annihilators give the Serre property.
For a full matrix elimination already works over the right fractions of \(R_v\), so clearing the inverse on any column proves torsion without identifying those fractions with \(\mathcal F\).
Normalizing a scalar relation gives constant relations exactly \(bS_v\) for its first coefficient \(b\).
The product exact sequence then tracks column scalings by that scalar formula, and common right multiples give triangular reduction and (8).
This supplies the module conditions of C525 wherever its ambient hypotheses hold.
Convexity of \(N\) and an extension of \(v\) to a larger normalizer were not used.

### Source coverage

I found no unresolved mathematical input.
I reused the [ordered series statement](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) of Cohn, Theorem 4.1, p. 9, over \(\mathbb C\) with a two-sided order.
I checked [Cohn's determinant convention](../../literature/pdf/Coh06.pdf#page=518) directly, including pp. xvi–xvii, and accept the division-ring statement in §7.10, p. 494.
No analytic rank comparison is required.
The [JZLA20 passage](../literature/JZLA20/Yin_U001.md#universality) identifies the skew Laurent principal ideal ring in the proof of Lemma 8.3, and C523 gives the actual division steps.

For the textbook facts implicit in the candidate I checked the following statements and their applicability in the retained editions.
[Hungerford VIII.1](../../literature/pdf/Hun74.pdf#page=398) allows noncommutative rings on p. 372.
Theorems 1.8–1.11 on pp. 374–376 give the Noetherian module facts and identify the finite-length and Jordan–Hölder arguments, the latter proved directly here by comparison of simple submodules.
I accept [IX.3.6](../../literature/pdf/Hun74.pdf#page=463), p. 437, for splitting submodules of a direct sum of simples and its converse, using unital modules over the opposite rings.
[Cohn §0.7](../../literature/pdf/Coh06.pdf#page=62), Theorem 0.7.1, Proposition 0.7.3 and Corollary 0.7.7, pp. 38, 40–41, identify the regular right Ore fractions, finite denominators and right Noetherian domain argument checked above.
These checks supplement the candidate's attribution without a new audit of the original textbook proofs.
The finite averaging, character separation, scalar bound and choice of denominator set were checked directly.
The [abelian valuation](../../claims/Yin_C_A0528_v1.md#valuations-and-their-stabilizers) and [dyadic obstruction](../../ledger/Yin_L_A0107_v1.md#a-module-with-no-best-representative) are comparisons only.
This finding makes no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0549_v1.md#decision-initial) | Open proposal of 2026-12-14T02:50 UTC at the recorded blob and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0549_v1.md#statement) | All stated groups, characters, simple modules, cyclic overgroups, full square presentations, stabilizers and localization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0549_v1.md#argument) | Whole argument (1)–(8), finite induction, semilinear determinant, stabilization, Ore localization, module weights and ordered series. |
| [Finding](#finding) | [Series application](../../claims/Yin_C_A0549_v1.md#use-in-ordered-series) | Convexity in the count stabilizer, Serre class and (8) for every full square matrix. |
| [Finding](#finding) | [C517](../../claims/Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) | Division subrings generated inside ordered series and independence by disjoint subgroup supports. |
| [Finding](#finding) | [C517 conventions](../../claims/Yin_C_A0517_v1.md#statement) | Well-ordered series and determinant on invertible matrices over a division ring. |
| [Finding](#finding) | [C523](../../claims/Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials) | Width reduction on both sides by passage to the opposite ring. |
| [Finding](#finding) | [C523 cosets](../../claims/Yin_C_A0523_v1.md#coset-coefficients) | Division ring grouped by a normal convex subgroup. |
| [Finding](#finding) | [C385](../../claims/Yin_C_A0385_v1.md#why-the-central-parameter-ring-is-a-domain-and-is-ore) | Direct sum contradiction and common right denominators only. |
| [Finding](#finding) | [C526 covers](../../claims/Yin_C_A0526_v1.md#cyclic-comparisons-on-torsion-modules) | Full square presentation matrices, comparison and additivity over a right principal domain. |
| [Finding](#finding) | [C526 reduction](../../claims/Yin_C_A0526_v1.md#reduction-of-series-modulo-a-submodule) | Arbitrary cuts, maximum and Noetherianity with the localized coefficient ring. |
| [Finding](#finding) | [C526 comparison](../../claims/Yin_C_A0526_v1.md#comparing-the-filtrations) | Paired twisted quotients and independence of cover. |
| [Finding](#finding) | [C526 determinant](../../claims/Yin_C_A0526_v1.md#additivity-and-the-determinant) | Intersection filtration, scalar relations and full matrix reduction. |
| [Finding](#finding) | [C525](../../claims/Yin_C_A0525_v1.md#the-orbit-argument-and-its-general-hypotheses) | Required module closure and invariance only. |
| [Finding](#finding) | [Ordered series](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Coh06b, Theorem 4.1 and finite convolution. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#universality) | Lemma 8.3, pp. 43–44, attribution of the skew Laurent principal ideal ring calculation. |
| [Finding](#finding) | [Coh06 determinant](../../literature/pdf/Coh06.pdf#page=518) | Cambridge 2006, §7.10, p. 494, with pp. xvi–xvii. |
| [Finding](#finding) | [Coh06 fractions](../../literature/pdf/Coh06.pdf#page=62) | Theorem 0.7.1, Proposition 0.7.3 and Corollary 0.7.7 for right Ore sets and domains. |
| [Finding](#finding) | [Hun74 chain conditions](../../literature/pdf/Hun74.pdf#page=398) | Noncommutative scope of VIII.1, including right modules by passing to opposite rings. |
| [Finding](#finding) | [Hun74 composition series](../../literature/pdf/Hun74.pdf#page=401) | VIII.1.8–1.11, pp. 374–376, with the scope on p. 372. |
| [Finding](#finding) | [Hun74 splitting](../../literature/pdf/Hun74.pdf#page=463) | IX.3.6, p. 437, nonzero unitary modules over opposite rings. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Limits of this algebraic contribution to the lower-bound questions. |
