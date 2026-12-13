---
author: Yin
---
# Independent review of the fixed-group logarithmic bound and algebraic specializations

## Finding

At 2026-12-13T18:00 UTC I completed the independent review for Yin of the [initial C475 candidate](../../claims/Yin_C_A0475_v1.md#decision-initial) of 2026-12-13T17:57 UTC, unfiltered Git blob `6451995fc71d3f3e121339b7f9c1065b91d03f98`.
I worked in a separate Codex context and took no part in developing the argument.
I received the fixed input, open status and scope without the proposer's dialogue, defenses or prior conclusions on the proof.
I formed my first findings from the candidate, [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting the earlier assessments and the relevant parts of [R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support), [R241](Yin_R_A0241_v1.md#intrinsic-complementary-determinants-on-the-time-chains) and [R416](Yin_R_A0416_v1.md#finding).
I checked each dependency below directly at its actual use.

**Verdict.** The whole argument establishes (2) under (1) on the same discrete group, for every number field and tuple in the statement, with the sum trace and zeros omitted.
I use the usual nonnegative integer degree bound \(a\) in the ideal powers, including \(a=0\).
Padding preserves the positive singular values, and \(B=0\) gives zero at every embedding with \(H\ge0\).
This implication leaves existence of the constant in (1) open and makes no Task completion decision.

### Rank and logarithms

Each embedding preserves the nonzero coefficient list.
The specialization giving \((B_\sigma^*B_\sigma)^l\) attains the upper rank bound from the rightmost \(B_\sigma\).
For C128 in affine space, multiplication on polynomial inputs valued in the initial space at this maximizing point is injective by the lowest nonzero Taylor term.
If the sublevel at \(r_\sigma-\eta\) for any \(\eta>0\) were Zariski dense, one could select a basis of evaluations there for the dual of the output polynomial space.
This would bound \(h_n r_\sigma\) by \(h_{n+l}(r_\sigma-\eta)\) for every \(n\), impossible since \(h_n=\binom{n+m}{m}\) and \(l\) is fixed.
Taking \(\eta=1/j\) and applying the root bound and Fubini gives a full-measure set on the torus.
Its evaluations span the dual of the input polynomial space since a nonzero polynomial cannot vanish on that set.
All output exponents are at most \(q-l-1+l=q-1\) in each coordinate.
Thus evaluation after the finite shifts on those inputs gives the direct sum used in (3) after an invertible scalar change.
Neither evaluation nor restriction can increase rank.
In particular \(0\le r_\sigma-R_{\sigma,l}/b\le k m l/q\).

Starting on the initial space of the product, the successive range closures have nonincreasing dimensions with equal endpoints.
Continuity permits taking the closure at each stage.
Faithfulness and polar decomposition therefore give injective restrictions with dense range and actual partial isometries between successive supports.
These identifications transport the inherited traces to a common corner.
Ordinary multiplicativity there gives exactly the omitted-zero product logarithm, permitting \(-\infty\) without any subtraction of infinite terms.
Each shift factor costs at most \(R_{\sigma,l}\log s\).

For the other factors \(eXe\) adds \(\epsilon e\) to the Gram operator of the restriction.
The inverse of the complementary Schur pivot is bounded above by \(\epsilon^{-1}(1-e)\), so triangular elimination gives the lower contribution \((bk-R_{\sigma,l})\log\epsilon\) from that pivot.
The case of a zero complementary corner simply omits it.
Removing the kernel mass \(b(k-r_\sigma)\) from this estimate leaves precisely \((br_\sigma-R_{\sigma,l})|\log\epsilon|/2\) per repetition in (4).

### Denominators, embeddings and limits

The ideal \(J\) contains a common nonzero integer denominator.
A product of \(l\) polynomial terms consumes at most \(al\) factors of \(J\), leaving an integral coefficient after multiplication by any element of \(J^{al}\).
For \(J\ne O\), a local generator of \(J\) raised to power \(j\) identifies the localizations of \(O/J\) and \(J^j/J^{j+1}\) at every maximal ideal containing \(J\).
The finite ring decomposition gives equality of cardinalities and hence the index in C471 (6).
The unit ideal and exponent zero give index one directly.
This use is independent of the determinant hypothesis of C471.

The embedding matrix is invertible by the Vandermonde determinant in a primitive element basis followed by a fixed rational change of basis.
Taking real and imaginary parts for one place in each complex pair therefore gives a full real lattice.
For lengths \(c e^{lH}/\rho_\sigma^l\), repeated in the two directions of each complex place, the box volume is \(c^d[O:J]^{al}\).
Choosing \(c^d\) greater than the covolume of \(O\) makes the mean number of points of a translated lattice in this box greater than one, averaging over a fundamental domain of \(J^{al}\).
The difference of two distinct points from the same translate gives (5) with at most a further factor \(\sqrt2\).

Writing \(S\) for the embedding matrix, multiplication by a scalar \(x\) has matrix \(S^{-1}\operatorname{diag}(\sigma x)S\).
Its entry sum in absolute value is bounded by a fixed constant times \(\sum_\sigma|\sigma x|\).
The coefficient norm before collecting terms is submultiplicative, and a shift monomial gives a permutation with exactly \(b\) entries of modulus one.
Together with (5) this gives the stated \(O_K(bd e^{lH})\) norm bound.
For similarity, C347 bounds the absolute logarithmic change by the kernel trace times \(\log(\|S\|\|S^{-1}\|)\) when finite and preserves \(-\infty\).
Indeed the two projections defining the compressions in that formula have the same trace \(\nu\).
The half-log traces for \(S\) and \(S^{-*}\) are bounded above by \(\nu\log\|S\|\) and \(\nu\log\|S^{-1}\|\), respectively, with the reverse estimate from the inverse similarity.
Repeating \(S\) at all sites leaves the condition number fixed.
Hypothesis (1) thus excludes a divergent summand in (6).
The scalar logarithm contributes \(R_{\sigma,l}\log|\sigma u_l|\le bk(lH+\log C_K)\), since the upper bound on the scalar logarithm is nonnegative.

After division by \(bl\), the lower estimate has limit inferior at least \(-CkdH\) since \(m\) is fixed and \(\log b=o(l)\).
The basis costs vanish and so does the error in (4) at each fixed \(\epsilon\).
On the positive singular spectrum the regularized logarithms decrease to the desired integrand and are bounded above uniformly for \(0<\epsilon<1\).
Monotone convergence after subtraction from that upper bound gives (2) with finite summands.
This requires neither equality of ranks across embeddings nor a bound uniform in the field before taking the limit.
Individual finiteness alone supplies no quantitative lower estimate in this argument.

### Source coverage

I checked [FK52, pp. 521–524](../../literature/pdf/FK52.pdf#page=2) and [pp. 528–529](../../literature/pdf/FK52.pdf#page=9) against the cited finite-trace adaptation.
The traced derivative uses cyclicity and the positive approximants to \(HKH\) converge from above in norm as required by Lemma 5.
These steps apply in the finite support corner after normalizing its trace and multiplying logarithms back by the corner trace.
I checked [HS07, author edition, Proposition 2.24, pp. 22–23](../../literature/pdf/HS07--author.pdf#page=22) for the triangular factors.
Conjugating a unit shear by the diagonal sign inverts it, so bounded multiplicativity gives determinant one.
I accept these bounded inputs without using an unbounded extension.

I checked the official Stacks Project statements on 13 December 2026.
Finite separability over \(\mathbb Q\) gives a primitive element by [030N](https://stacks.math.columbia.edu/tag/030N) and finiteness of the integral closure of \(\mathbb Z\) by [032L](https://stacks.math.columbia.edu/tag/032L).
This torsion-free module spans \(K\), and every nonzero prime contains a nonzero integer and has finite quotient.
Thus normality and dimension one give local principality by [034X](https://stacks.math.columbia.edu/tag/034X), and [00JB](https://stacks.math.columbia.edu/tag/00JB) applies to the finite Artinian quotient.
I accept these background results after checking applicability without auditing their full proofs.
I verified the strict volume condition and the lattice difference conclusion in [Vaughan, Chapter 3, Theorem 3.8, p. 4](../../literature/pdf/VauND.pdf#page=4) for the locally proved box argument.
I found no missing substantive source input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0475_v1.md#decision-initial) | Open candidate of 2026-12-13T17:57 UTC and the stated dependencies and support. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0475_v1.md#statement) | All quantifiers, normalizations and constants in (1) and (2), including singular and padded matrices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0475_v1.md#argument) | Whole proof through (3)–(6), restriction of scalars, coefficient norm and successive limits. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Affine polynomial rank interpolation and maximum rank on the torus almost everywhere. |
| [Finding](#finding) | [C471 arithmetic](../../claims/Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Equation (6), the ring of integers and local ideal calculation independent of any determinant bound. |
| [Finding](#finding) | [C347](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Bounded similarity, kernel cost and preservation of a divergent logarithm. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded determinant on the identified supports, including zero determinant. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Unit shears and the trace weights for the Schur pivots of the positive regularization. |
| [Finding](#finding) | [VauND](../../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 as attribution for the lattice difference in (5). |
| [Finding](#finding) | [C471 adjoints](../../claims/Yin_C_A0471_v1.md#powers-retaining-their-full-initial-rank) | Provenance of the independent variables and specialization at each embedding. |
