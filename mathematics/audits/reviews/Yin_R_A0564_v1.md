---
author: Yin
---

# Independent review of growth forced by successive denominators

## Finding

At 2026-12-14T14:08 UTC I independently reviewed for Yin the entire [C614 v1 candidate](../../claims/Yin_C_A0614_v1.md#decision-initial) dated 2026-12-14T14:04 UTC.
Its unfiltered Git blob was `b3bdb5025cf3335b106c5ed6d7b5c8bc83f9488c`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the project arguments before consulting supporting reviews, R508 as a format example and the source units below.

Equations (4) and (5), the expansion estimate and all three conclusions hold with the stated quantifiers.
The two intrinsic growth hypotheses give their respective conclusions without a bound on distortion in \(G\).
Part 1 tests ambient intersections, whereas local finiteness of \(S\) supplies a containing finite subgroup separately for each ball.
The proof leaves open the unrestricted injectivity question under \(D(G)\) and both lower-bound questions of A0006 v2.

### Counting translates

For \(r=|\Omega|>0\), subtracting integer parts keeps representatives in the ring.
Two distinct classes in one of the \(r^r\) half-open boxes give a nonzero difference with coefficient sum of absolute values less than one.
Its convolution operator is nonzero on the identity vector, so its support has positive trace.
The logarithmic integral over positive singular values is strictly negative, also allowing the value \(-\infty\).
This gives the order bound, including the trivial quotient for \(r=1\).
The quotient is a finite \(p\)-group because every denominator is a power of \(p\).
On its subgroup killed by \(p^j\), multiplication of a representative by \(p^j\) and reduction give exactly \(V_j\).
The kernel consists of the classes killed by \(p^{j-1}\), proving the dimension sum by multiplication of successive indices.

Each eligible translate belongs to \(V_j\) since the denominator ring contains all group elements.
Fixing a label \(a\) of \(v\) gives distinct labels \(au\) in the union of the supports, even if some translated vectors coincide.
A basis chosen from these vectors covers that union since a coordinate vanishing on the basis vanishes on the whole span.
This costs at most \(s\) labels per basis vector, proving (4) without any independence assumption on the full family.
For \(\Omega=B_nT\) every \(t\in T\) qualifies for each of the first \(n\) precisions.
Thus \(n|T|\le s|B_nT|\log_p|B_nT|\), and the asserted estimate follows since \(C|T|\ge |B_nT|\ge1\).

For \(\Omega=B_n\) the \(j\)-th term counts at least \(b_{n-j}\) for \(1\le j\le n\).
Writing \(L_n=\log C_n\), we have \(C_n\ge n\) and \(b_n\log b_n\ge\gamma C_n\).
For large \(n\), \(b_n/C_n\ge\gamma/L_n\) by comparison of the logarithms when \(b_n\le C_n\), and by \(\gamma/L_n\le1\) otherwise.
Consequently \(L_{n+1}^2-L_n^2\ge 2L_n\log(1+\gamma/L_n)\), whose right side tends to \(2\gamma\).
Summation gives \(\liminf L_n^2/n\ge2\gamma\).
Monotonicity gives \(\log b_n\ge L_n-\log n\), so the constant in (5) is \(\sqrt{2\log p/s}\).

### The determinant input and the two choices of length

In C587, right multiplication of the pivot and numerator row by a lift of the modular inverse preserves the expression at both evaluations.
For \(A=I-pZ\), a zero residue gives \(BC=pD_0\) and the quotient by \(p\) is \(D_0+BA^{-1}ZC\) in the completion.
Its analytic value is zero if the original one was zero.
The least valuation of a nonzero coefficient exists, so iteration and left translation give a nonzero residue at the identity.
For the truncated polynomial \(h\) before restriction, \(h-x\in p^jR_p(G)\) by the same division rule.
Thus \(p^{-j}h\in O\) by evaluation, and restriction places \(p^{-j}h|_S\) in \(\mathcal A_S\).

I checked the use of C604 under the sole group hypothesis \(D(G)\).
The border estimate there uses C598 at one modulus \(p^j\), and clearing a denominator rescales just the positive singular values.
The restriction to \(S\) uses a product with a sofic factor, covered by the product argument in R553.
The fixed denominator of its projection contributes a constant to the logarithm of the compressed Gram powers, disappearing after division by the exponent.
For \(H\) the retained character projections commute with the retained labels and their discarded trace tends to zero.
Truncation of the integrable absolute logarithm after denominator clearing justifies that limit.
These arguments supply the scalar bounds on the generated rings, including products of different restrictions.
They require no multiplicativity of coefficient restriction.

Each term through \(i=j-1\) has at most \(j+1\le2j\) labels from the fixed ambient alphabet, as in C597 (7).
Restriction retains the identity coefficient modulo \(p\).
The sets \(S\cap(D_0^2)^j\) satisfy the product inclusion since \(S\) is a subgroup, giving the contradiction to (1) at the chosen prime.
This proof uses only the word length calculation of C597.

For part 2 the coefficient of a left multiplier \(f\) from \(tS\) to \(uS\) in the free right module is \((u^{-1}ft)|_S\).
Restriction to the finitely many occupied component and coset pairs preserves the fixed vector equation, since every omitted input coordinate is zero.
The residue map is onto because the evaluation domain contains \(\mathbb ZG\), so the residue of its evaluation kernel is a two-sided ideal.
C604 (1) at precision one applies before restriction and changing the subsequent lift adds an integral entry after division.
Thus \((Y_0/p)^j w_0\) has entries in \(\mathcal A_S\) and \(Y_0^jw_0\) reduces to the same fixed vector for all \(j\).
One nonzero component suffices in (3).
Here all \(j+1\) factors have labels in a single finite alphabet inside \(S\), making the intrinsic hypothesis sufficient.

For \(AB=I_m\) the lifted product is invertible in the affiliated algebra by C587.
The right inverse \(B_0(A_0B_0)^{-1}\) of \(A_0\) is also a left inverse since the two support traces agree and the matrix trace is faithful.
The completed defect therefore has entries in the kernel.
Its reduction \(I_m-BA\) is idempotent and any nonzero column would be fixed, proving stable finiteness over \(\mathbb F_p\).
For a putative failure over an extension field, form the algebra over \(\mathbb F_p\) generated by the finitely many coefficients and the inverse of one nonzero defect coefficient.
The chosen coefficient remains nonzero after reduction at a maximal ideal.
The resulting finite extension acts faithfully by multiplication matrices over \(\mathbb F_p\), contradicting the result in the enlarged size.
The growth assumption is independent of \(p\), so all positive characteristics are covered.

### The subgroup of an involution

C598 forces a nontrivial two-term difference at \(p=2\) to come from an involution by equality in the logarithmic norm bound for \(1-g\).
The quotient unit map makes \(K\) normal, and exponent two makes it abelian.
C587 excludes a singleton fibre for a nonzero kernel residue, so \(K\le S\).
The finite-rank differences defining \(H\) are preserved under composing and inverting the automorphisms, and \(K\le H\).
C604 gives \(P_g\in O\) and supplies \(b\) by lifting the residue of a preimage and dividing its difference by two.
For any such \(b\), restriction of \((P_g-b)/2\) places \((P_g-b|_H)/2\) in \(\mathcal A_H\).

For every generator \(r\) of \(F\) in the chosen finite symmetric set, the space spanned by \(g\) and the images of all the generator differences contains \((\operatorname{Ad}r-I)x\) for every \(x\in K\).
This proves its invariance and puts the entire orbit inside a finite vector space.
Thus \(A\) is finite and normal in \(F\), making \(Q\) central in \(\mathbb QF\).
The product of the averaging factors equals \(Q\) by equal fibres of the map from the product of the order-two groups onto \(A\).
Replacing factors in the same order gives \(Q-c\in2\mathcal A_H\).
Multiplying \((Q-c)/2\) on the right by \(Q\) and by \(-(1-Q)\) gives the two asserted divided elements.

The nontrivial character exists since \(g\ne1\) and \(A\) is elementary abelian.
Right multiplication of the two \(m\)-th powers by \(V\) and \(W\) uses \(QV=V\) and \(QW=0\).
Only commutation of \(Q\) with \(c\) is needed.
Multiplication by \(2^{m-j}\) then gives \(2^{-j}h_j\) in the ring.
Modulo two, \(V=W\) and the polynomial identity \((1-c)^m+c^m=1\) holds in the subring generated by \(c\), leaving all \(|A|\) distinct labels.
Since \(m+1\le2j\), the final character factor is included in the radius \(2aj\), even for \(j=1\).
For an arbitrary radius \(n\), taking \(j=\lfloor n/(2a)\rfloor\) in (5) yields a lower limit at least \(\sqrt{\log 2/(a|A|)}\) in (2).
As \(F\le H\le S\), the hypothesis for all finite symmetric sets inside \(H\) excludes every such \(g\).
Translation of any two-term residue over \(\mathbb F_2\) would give \(1-g\) with \(g\ne1\), proving the last assertion.

### Sources and limits

I found no unresolved dependency or source attribution issue for these uses.
I checked the applicability of the recorded source inspections below without a fresh audit of the original proofs.
The weak Nullstellensatz attribution in the reviewed C587 decision applies to a finitely generated commutative algebra over the prime field.
The bounded determinant product and triangular formulas enter the supporting results on their effective spaces with inherited traces.
The present counting proof uses only the sign of the omitted-zero logarithm.
This finding uses no computational premise and makes no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0614_v1.md#decision-initial) | Open decision of 2026-12-14T14:04 UTC and all selected inputs at their stated uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0614_v1.md#statement) | All three conclusions under the respective ambient and intrinsic growth hypotheses, including every admissible representative in part 3. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0614_v1.md#argument) | Whole proof including (3)–(5), finite set expansion, both word lengths, fixed columns, fields and complementary character sums. |
| [Finding](#finding) | [C473](../../claims/Yin_C_A0473_v1.md#a-bound-on-the-number-of-denominators) | Additive count (4) as in [R414](Yin_R_A0414_v1.md#finding), rechecked here under the scalar determinant bound. |
| [Finding](#finding) | [C604](../../claims/Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Equation (1), the bound on the generated rings, the finite column argument and the affiliated defect as in [R553](Yin_R_A0553_v1.md#finding). |
| [Finding](#finding) | [C604 involutions](../../claims/Yin_C_A0604_v1.md#the-case-of-an-involution) | Subgroups, bound on the ring for \(H\) and existence of representatives as in [R553](Yin_R_A0553_v1.md#finding). |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Evaluation, normalization and division as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C587 fibres](../../claims/Yin_C_A0587_v1.md#finite-cyclic-coordinates) | Singleton exclusion via a separating sofic homomorphism under \(D(G)\). |
| [Finding](#finding) | [C587 fields](../../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Passage from stable finiteness over the prime field to all fields of that characteristic. |
| [Finding](#finding) | [C598](../../claims/Yin_C_A0598_v1.md#bordered-matrices-and-two-term-residues) | Two-term classification and exponent two as in [R546](Yin_R_A0546_v1.md#finding). |
| [Finding](#finding) | [C597](../../claims/Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Label length in (7) as in [R545](Yin_R_A0545_v1.md#finding), independent of the Fourier assertions. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Definition 14.14 in arXiv v2 with the corrected distribution and zero omitted. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Theorem 7.2.8 of the inspected draft for affiliated operations in a finite tracial algebra. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Journal §§3–4, support projections, matrix regularity and relative inverses. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Proposition 2.24, author edition pp. 22–23, for bounded triangular operators in the supporting determinant estimates. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity with the finite tracial adaptation in those estimates. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Theorem 10.34.1(1), Tag 00FV, item 00FW, attribution for the finite type residue field argument in C587. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Sum trace, omitted-zero convention and limits of the growth criteria. |
