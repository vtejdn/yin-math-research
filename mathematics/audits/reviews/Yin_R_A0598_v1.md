---
author: Yin
---

# Independent review of the determinant tests with alternating groups

## Finding

At 2026-12-15T15:39 UTC I found the [statement](../../claims/Yin_C_A0647_v1.md#statement) and [argument](../../claims/Yin_C_A0647_v1.md#argument) of C647 v1 established at Git blob identifier `6feabc591d5923154f9effd3eb3a409c20dff1fc`.
I reviewed for Yin in an isolated agent context with no part in development or repair.
I received the fixed candidate, the [A0007 v4 contract](../../tasks/Yin_T_A0007_v4.md#contract) and the scope of review, without development dialogue, author defenses or a proposed verdict.
I checked the mathematics and necessary inputs and reported my initial findings before reading the earlier independent findings cited below.
The equivalences and the conditional construction leave open which side of the equivalences holds.
This finding covers C647 and does not assess Task completion.

### Embeddings and the common involution

I checked [Robinson, second edition, 3.2.1, pp. 71–72](../../literature/pdf/Rob96.pdf#page=88) and [6.4.1–2, pp. 186–188](../../literature/pdf/Rob96.pdf#page=203) for simplicity in degree seven, the transversal normal form and the injections of the factors.
In particular, moving a subgroup letter through an alternating string of letters outside the subgroup cannot remove any of those letters.
Thus the subgroup expectation of every such string vanishes.
Subtracting the subgroup terms gives centered polynomial approximants to each centered bounded factor in \(L^2\).
With the other factors fixed, multiplication on either side by bounded operators and the expectation are continuous in that norm.
This extends vanishing to each factor in turn without a joint norm bound on the approximants.
Generation and equality of traced words identify the trace Hilbert spaces and intertwine left multiplication, as in the trivial twist of [Chakraborty and Flores, v1, Lemma 5.13](../../literature/pdf/CF26.pdf#page=21).

For [Brown, Dykema and Jung, v5, Corollary 4.5](../../literature/pdf/BDJ08--arxiv.pdf#page=20), I checked the tracial setup on pp. 2 and 15 and the use of matching moments in Proposition 2.5 on p. 5.
The regular traces are faithful and normal, agree on the subgroup and give exactly the Fourier restrictions as conditional expectations.
The groups are countable, so their algebras have separable preduals.
For a finite subgroup the common algebra is finite dimensional.
For a finitely generated abelian subgroup it is approximated by the algebras of finite measurable partitions of the subgroup's compact metrizable dual.
Both cases are hyperfinite and the specified subgroup generators give finite generating sets for the common algebra.
One can use a common free ultrafilter by taking sequences of finite unitary models.
This gives the required tracial embedding, which is normal by faithfulness and normality of the traces.
I accept these established inputs at the stated scope without a new proof audit of the source theorems.

For finite \(d\ge2\), the off-diagonal entries exclude scalar classes for \(S\) and \(ST\), and the upper right entry of \(T^m\) is \(m\bmod d\).
Thus the orders are \(2,3,d\) even in characteristic two or over a nonfield.
For infinite order the positive powers of \(ab\) are reduced in \(C_2*C_3\).
The external \(C_2\) commutes with the whole middle group and survives independently of it.
The two edges inside \(H_w\) have orders four and six, and the next edge is \(C_2\times\langle w\rangle\) on both sides.
Iterated injections keep these identifications valid even for repeated entries.
All the middle groups are hyperlinear by finite regular models or the preceding amalgamation, with tensoring for the extra finite factor.
Finite presentations persist since it suffices to identify finite generating sets of the edge groups.

A nontrivial kernel on one table kills that entire copy by simplicity, then the common \(x\), all tables and all original generators.
Killing one tested word likewise kills its two factors because their orders divide two and three and their images are inverse.
This proves simultaneous survival and normal generation, also after any nontrivial quotient by composition.
Adding \(u^{-1}v\) for distinct elements in a prescribed finite set preserves injectivity there and allows all elements in the matrix support to be kept distinct.

### The certificate and the quantifiers

I compared the [polynomial argument of C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) with the candidate inspected in [R410](Yin_R_A0410_v1.md#finding).
That section agrees, and its coefficient bound works in every image by the triangle inequality for the matrix units times unitaries.
For \(l\ge M\) the new coefficient of the geometric power is nonpositive, the previous coefficients decrease weakly and the prefactor forces \(p_l(0)=0\).
The series gives the logarithm on \((0,M]\), including \(M=1\) at its endpoint.
Monotone convergence for \(p_M-p_l\) therefore gives twice the omitted-zero logarithm with the matrix trace summed, even for an infinite negative limit.
One finite rational value \(-2\epsilon<0\) suffices.
Preserving the identity bits of precisely its finite expansion fixes that upper bound for every nontrivial image, regardless of other collapses.
The trivial group cannot violate the bound by the characteristic coefficient argument, including the empty product.
Right cosets preserve the regular distribution on the finitely generated support subgroup.

The identity map gives condition 2 from 1, and condition 3 restricts 2 to groups generated by finitely many copies of \(A_7\) sharing \(x\).
Any violation gives the overgroup contradicting 3.
The list requires only rational arithmetic and finite word operations.
In a nontrivial image of a listed presentation, a failed nonidentity bit would kill all tables and hence all original generators, including those already assigned identity.
So unrealizable patterns contribute no such image.
Every nontrivial hyperlinear image yields a violation, and conversely the constructed overgroup is generated by its tables and is a quotient of the presentation from the violating marking.
The list requires no algorithm for element orders.

### Exact tables

I checked the countable group interface also reviewed in [R595](Yin_R_A0595_v1.md#unitary-tuples-and-source-scope) against [Pestov, v8, Definition 3.2](../../literature/pdf/Pes08.pdf#page=6), [Theorem 3.6](../../literature/pdf/Pes08.pdf#page=9), [Theorem 8.5](../../literature/pdf/Pes08.pdf#page=20) and [Ozawa, v2, Proposition 7.1](../../literature/pdf/Oza04--arxiv-v2.pdf#page=23).
[Rădulescu, v3, Proposition 2.5](../../literature/pdf/Rad08.pdf#page=4) alone assumes infinite nontrivial conjugacy classes.
Distance \(\sqrt2\) from the identity alone controls only the real part of the trace.
Ozawa's amplification replaces a limiting trace \(z\ne1\) by \((z+z^2)/2\) of modulus strictly less than one.
A fixed tensor power for each finite list followed by sufficiently accurate multiplication tests gives the full complex trace condition by telescoping.
This allows regular models for the countable marked subgroup even if the original map from the presentation has kernel.
In the other direction, vanishing relator errors give a homomorphism since every consequence is a finite product of conjugates, and \(x\) has squared distance two from the identity.
The countable image embeds in the metric ultraproduct.

For the converse construction the dimensions can be multiplied by all finitely many required group orders and by \(|A_7|\) at each index.
Fixed powers of the marked word and the finite model product have the same limiting traces, including exponent zero and negative powers.
For infinite order every fixed nonzero exponent eventually fails divisibility by \(d_j\).
For attribution, [Tao, 245C Notes 2, Exercises 25–26](../../literature/pdf/Tao09/fourier-transform-20090406.html) gives the probability circle convention, Fejér kernel and uniform convergence assertion as an exercise.
At \(z=e^{2\pi i t}\) the squared modulus of the geometric sum divided by \(r\) equals \(\sin^2(\pi rt)/(r\sin^2(\pi t))\) by the geometric sum formula, extending by continuity at integer \(t\).
The candidate proves the approximation directly by mass one, concentration and uniform continuity, independently of the partial sum notation in that exercise.

On arcs of diameter at most \(\eta\) with boundary of zero limiting mass, the unmatched fraction \(\alpha_j\) tends to zero by convergence of the two arc counts after normalization.
The squared normalized cost is at most \(\eta^2+4\alpha_j\).
Taking arbitrarily small \(\eta\) allows a separate conjugation for each word with errors tending to zero simultaneously.
Tensoring by the regular \(C_2\) space keeps those errors unchanged.
The two restrictions are regular multiples with multiplicities \(2N_j/4\) and \(2N_j/6\), exactly those obtained from \(2N_j/|A_7|\) regular copies of \(A_7\).
The extensions can be chosen independently since their only prescribed common matrix is \(x\).
Substitution changes each remaining fixed relator by a vanishing amount.
Thus the infimum is zero exactly when this presentation has a nontrivial hyperlinear image.
The alternative of a positive infimum in 5 concerns each presentation separately and carries no effectiveness assertion.

### Restrictions and source scope

I checked the [permutation argument of C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) against [R393](Yin_R_A0393_v1.md#determinants-and-center).
The product of the positive eigenvalues of each finite integral Gram matrix is a positive integer.
Continuous majorants of the logarithm truncated below at \(-L\) and set to zero at zero preserve nonnegativity in the limit.
Consequently the intersection of kernels for sofic targets is the whole presentation group.
I rechecked [C645, parts 1–2](../../claims/Yin_C_A0645_v1.md#statement) and compared [R596](Yin_R_A0596_v1.md#finding) at those parts.
The earlier candidate blob for C645 was unavailable locally, so this check used the v1 argument at `e66ae75ccc55` directly.
Finite quotients of the finitely generated projective block groups realize the moved or nonscalar weight on permutation fibres as checked there.
With solvable relator normal closure, the stabilizer estimate on a maximal decomposition bounds that weight by \((1/2+2)\varepsilon^2\) for relator error \(\varepsilon\).
Under either hypothesis the metric image is abelian since pairs act by scalars on common blocks of asymptotically full weight.
On any such subsequence perfectness would force a trivial image, contradicting the same \(x\).
This needs no regularity of longer words or common decomposition inferred from the individual tables.

I found no unresolved mathematical input or outstanding source identification at the uses above.
The earlier findings apply only to the indicated interfaces.
The comparisons with other constructions and the reported search supply no proof premise or priority conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0647_v1.md#statement) | All five conditions, uniform negative witness on nontrivial images, finite presentation, generation and finite set preservation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0647_v1.md#argument) | Whole argument including (1)–(3), both exact table directions, restrictions and source applicability. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#upgraded-question) | Matrix and trace conventions, arbitrary groups by finite support and countable hyperlinear models only. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational upper bounds on the full spectral interval and finite word expansion. |
| [Finding](#finding) | [Robinson 3.2.1](../../literature/pdf/Rob96.pdf#page=88) | Simplicity of the alternating group of degree seven. |
| [Finding](#finding) | [Robinson 6.4.1–2](../../literature/pdf/Rob96.pdf#page=203) | Reduced strings and embedded factors for the specified monomorphisms. |
| [Finding](#finding) | [Brown, Dykema and Jung](../../literature/pdf/BDJ08--arxiv.pdf#page=20) | Corollary 4.5 on the tracial amalgams with hyperfinite common algebra. |
| [Finding](#finding) | [Chakraborty and Flores](../../literature/pdf/CF26.pdf#page=21) | Attribution for the untwisted specialization of Lemma 5.13. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Sofic implication for the omitted-zero integral bound. |
| [Finding](#finding) | [C645](../../claims/Yin_C_A0645_v1.md#statement) | Parts 1–2 for arbitrary metric images under the projective count or solvability hypotheses. |
