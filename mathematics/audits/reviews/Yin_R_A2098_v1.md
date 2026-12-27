---
author: Yin
---

# Prescribed lifts of short words and calculations with arbitrary powers

## Finding

At 2026-12-27T20:08 UTC I independently reviewed for Yin the entire statement and argument of [Yin_C_A2129_v1, initial decision of 2026-12-27T20:06 UTC](../../claims/Yin_C_A2129_v1.md#decision-initial).
I worked in a separate context and took no part in developing the proof.
I formed my judgment from the fixed mathematics, the relevant contracts and the necessary inputs without drafts, development discussion, author defenses or prior findings on C2129.
I then checked the selected decisions and review coverage of its five direct dependencies.

**The proof establishes (1) and the stated consequences.**
The fixed system may be infinite, and neither the unknowns nor the exponents require a length bound.
The numbers of variables, short inputs and operations are bounded in advance.
The argument gives no splitting of the presentation and leaves open the universal questions in [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Conjugacy tests

The events of C2128 include the short sections of C2118 and the diagonal events of C2125, which include the shortest relation bound of C2106.
If the uniform conclusion failed, one could choose a sequence of failures of increasing size.
There are finitely many patterns of operations, chosen slots, trivial tests, choices of auxiliary letters and numbers of distinct periods.
After passing to a subsequence the abstract system is fixed, even though its solutions and the words specifying the extensions can change.
The longest additional test for a short input \(h\) uses at most \(2|h|+1\) letters.
Cyclic reduction and taking a root do not increase length, so the distinct periods up to conjugacy and inversion satisfy C2128 (1).

For a nontrivial test the intended element is conjugate to a power of the image of one such period.
The two correspondingly conjugated generators of the free factor \(B\) commute with it and have nontrivial mutual commutator.
All equations, including the original ones with the coefficients treated as variables, define one finitely generated source.
C2128 lifts the given map, so this commutator remains nontrivial upstairs.
For the two retractions one has \(\pi\rho_F=\rho_G\widehat\pi\) on the base group and on each added factor, hence on the entire extension.
Consequently retracting preserves the specified projections of the original entries.

Before retracting, the test value \(z\) is nontrivial because C2118 fixes the short target word under a section on its cyclic image.
A translation in the coset tree has a unique axis by the minimum displacement argument in the proof.
A commuting isometry preserves that axis and cannot reverse its orientation.
The kernel of the resulting translation action fixes three consecutive edges and is trivial.
If \(z\) fixes vertices but only of the central type, convexity and alternation of types give a single fixed vertex.
Its centralizer then lies in a conjugate of the free group, where the free action on the ordinary tree gives cyclic centralizer for a nonidentity element.
Both alternatives contradict the surviving commutator.
Thus \(z\) lies in a conjugate of \(B_{j,P_j}\times P_j\), and \(\rho_F(z)\) is conjugate to \(a_j^k\) for some integer \(k\).
Writing \(h\) for the short target, we obtain \(\pi(h)=g\pi(a_j)^k g^{-1}\).
One section on \(\langle\pi(h),\pi(a_j),g\rangle\) fixes both short words, giving \(h=\sigma(g)a_j^k\sigma(g)^{-1}\).
This needs no prescribed matching of periods or bound on \(k\) or \(g\).

### Recovering the entries

Three distinct basis letters are available in the original law.
If two of the lifted axes were disjoint, the shortest connector \(t\) would leave the first axis and enter the second off their respective directions.
Thus the cyclic length of their product would be \(2+2|t|>2\), contrary to the product test.
The median of three pairwise intersection points belongs to all three axes.
Moving it to the identity makes each conjugate a letter, necessarily the prescribed one by abelianization.
The projected conjugator centralizes the first two projected letters.
A single C2118 section on these two elements and the projected conjugator sends the latter into \(\langle b_1\rangle\cap\langle b_2\rangle=\{1\}\).
The section is injective, so this simultaneous conjugation preserves the projection of every variable.

For any nonempty reduced \(u\), at most two of the three letters can cause cancellation at the two joins in the cyclic spelling of \(u b_j\).
Hence the maximum cyclic length is \(|u|+1\), also for empty \(u\).
The three product tests give \(|h'|=|h|\), including when one tested product is trivial.
The extra variable commuting with \(b\) lies in \(\langle b\rangle\) and its projection fixes its exponent uniquely by C2118 on the cyclic image.
For nonempty \(h\), the choice of \(b\) leaves the displayed run in \(h b^N\) maximal, and \(|h|<N\) makes it unique.
The full cyclic length of \(h'b^N\) rules out any cancellation.
A cyclic rotation identifying the two spellings must align the displayed runs, since a longer run in the second spelling would contradict conjugacy.
The complements therefore agree as words.
Empty inputs are fixed by their own equations.

At each power step with nontrivial projected base, the centralizer of the recovered base in \(F\) is cyclic.
Its image contains an infinite order element by the cyclic case of C2118, so the projection is injective on that centralizer.
The output and the intended power have the same image there, even for zero and negative exponents.
For a trivial projected base the added equations set both lifted entries to the identity, and induction identifies the base with the intended word in \(F\).
Products and inverses respect this induction, including reuse of earlier outputs.
The exponents never enter the defining relators.

A true identity downstairs can be imposed in (1), and projection preserves identities in the other direction and forces all true inequations downstairs to survive lifting.
For a fixed existential sentence with fixed coefficients, any fixed free witness has only finitely many nontrivial words to preserve in a satisfied disjunct.
Their lengths eventually lie below the C2106 relation threshold.
Lifting gives the converse, and negation gives the universal assertion.
The witness argument requires fixed coefficients.

### Common matrix comparisons

Along a convergent subsequence of combined markings let \(J\) be the marked limit.
C2125 gives a finite subsystem of its relations implying all of them simultaneously in the groups of this sequence.
The finite subsystem holds eventually, so (1) applies to the full fixed relation set, which includes \(E\) when the sampled tuples satisfy it.
The new free markings satisfy every relation of \(J\), and every nonrelation eventually survives by projection.
Thus both sequences have the same marked limit with the desired coefficient entries fixed upstairs.

These are precisely the hypotheses used for C2126 (6)–(9).
Fixed word matrices have convergent free ranks, the projection gives the upper bound on sampled ranks, and convergence of Gram moments gives the lower bound.
The common target then gives the uniform comparisons for all complex scalar choices and projection tests on the same lift.
The contradiction at any fixed positive tolerance applies to these prescribed lifts, and the same diagonal choice gives errors tending to zero.
The fixed radius test can be included among the word tests.
For defined rational expressions the nonnegative rank difference below one gives the ceiling, and integer sampled rank gives equality and the rationality conclusion of C2126.
For integral matrices with the stated bounds, the initial logarithm comparison and the uniform derivative difference bounded by twice the common error give the error of order \(\epsilon_n(1+s)\) after enlarging \(\epsilon_n\).
This gives no bound at infinite depth or general exact equality of sampled and free ranks.
With no unknowns the free comparison is evaluated on \(c\) itself.

### Source coverage

I checked the uses above against the selected versions and the independent findings [R2097](Yin_R_A2097_v1.md#finding), [R2087](Yin_R_A2087_v1.md#finding), [R2075](Yin_R_A2075_v1.md#finding), [R2094](Yin_R_A2094_v1.md#finding) and [R2095](Yin_R_A2095_v1.md#finding), respectively in the order of the dependencies below.
I reuse their coverage of the underlying proofs at the recorded scope.
The matrix comparison mentioned in C2128 is motivational only, so no reverse dependence enters the extension argument.
The additional tree and word arguments here are elementary and checked above.
I found no missing substantive source input and did not repeat the underlying literature audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2129_v1.md#statement) | All quantifiers of (1), bounded calculations with unrestricted nested powers, identities, sentences with fixed coefficients and simultaneous matrix conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2129_v1.md#argument) | Whole proof from the enlarged system through conjugacy, simultaneous recovery of the words, induction, logical consequences and common marked limit. |
| [Finding](#finding) | [C2128](../../claims/Yin_C_A2128_v1.md#decision-reviewed-centralizer-extensions) | Common events, changing periods, transport and retractions, coset tree and three-edge stabilizers, and lifting the fixed finitely generated source. |
| [Finding](#finding) | [C2118](../../claims/Yin_C_A2118_v1.md#decision-reviewed-short-sections) | Exact short lifts in sections on at most three generators, conjugacy of powers, simultaneous conjugator and infinite order in cyclic subgroups. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Original alphabet and matching law, shortest reduced relation bound for a fixed free witness. |
| [Finding](#finding) | [C2125](../../claims/Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Diagonal events and one finite subsystem for the marked limit relations across the sequence of coordinate groups. |
| [Finding](#finding) | [C2126](../../claims/Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | Common marked limit, (6)–(9), simultaneous comparisons (1)–(5), fixed radius, ceilings, rationality at equality and logarithm bounds. |
