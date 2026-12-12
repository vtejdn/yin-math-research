---
author: Yin
---

# Repeated products and conjugate pairs in Gardam's group

## Whole finding

At 2026-12-12T18:53 UTC a separate agent for Yin independently reviewed the [statement](../../claims/Yin_C_A0390_v2.md#statement) and [complete argument](../../claims/Yin_C_A0390_v2.md#argument) fixed by the [candidate decision](../../claims/Yin_C_A0390_v2.md#decision-square-supports).
The reviewer took no part in development and received the fixed input and scope without the development discussion, drafts or a verdict on this candidate.
The initial findings came from the proof and its mathematical inputs.
The earlier reviews cited below were consulted for the unchanged dependencies.
All three assertions hold at the stated scopes, including both linear tests, the four-label exclusion, its counterexample under weaker hypotheses, the entire \(476\)-element construction and the same-field equivalence.

### Two injections and the coefficient equations

In (2), conjugating \(bta\) by \(b'b^{-1}\) gives \(b'ta'\) because \(abb'^{-1}=a'\).
Replacing \(ab\) by \(a'b'\) inside \(bt(ab)ta\) gives the second ordered pair for the square.
For an arbitrary product, a different factorization of its middle element changes both middle indices by cancellation.
The first injection distinguishes the resulting labels and makes the blocks indexed by \(ab\) a genuine partition.
Each block lies in one conjugacy class, so the nonzero integer weights in the proof sum to zero on every class even if classes merge blocks.

The second injection recovers exactly the outside indices \(b,d\) and collected middle element \(k\).
Thus the representations in \(R^2\) are precisely the cells of the \(k\)-fiber in \(A_b\times B_d\).
When \(R\ne\varnothing\) has no singleton product, every nonempty row paired with every nonempty column must give a full rectangle by minimality.
One full row meets every column, forcing \(R=S\).

The same correspondence gives (3) with the row on the left and the column on the right.
A nonzero matrix has a nonzero row and a nonzero column, and every such pair has zero product if \(D^2=0\).
In reverse, the outer product of the two nonzero coefficient vectors is nonzero and the first injection prevents cancellation in \(\beta t\alpha\).
Its square has the factor \(\alpha\beta\).
This works in every field and for vectors with zero entries, without asserting preservation of exact support in passing to rank one.

### A common translating element

In the stated class of groups the centralizers of commuting nonidentity elements coincide by abelianness.
Torsion-freeness then gives \(C_G(z^h)=C_G(z)\) for \(z\ne1,\ h\ne0\).
Malnormality excludes a conjugacy to the inverse since the conjugator would centralize the element.
The quotient of two different \(r^i s\) in the order used in the proof is a nonidentity power of \(r\).
Commutation would therefore force both elements to commute with \(r\), contrary to the choice of \(s\).
Each forbidden abelian centralizer excludes at most one index.

For distinct pairs two collisions would force a forbidden nonidentity difference to commute with a nonzero power of \(z\).
Direct multiplication of the triple equality on the left by \(z^{-n}b'^{-1}\) and on the right by \(a^{-1}z^{-n}k^{-1}\) gives (4).
If both outside differences vanish, the middle elements must agree.
If just one vanishes, collisions at two indices again force commutation with a nonzero power.
For two nonidentity differences, comparing the translated equation with its conjugate by \(Z^{-1}\) yields (5) with \(L=VZV^{-1}Z\ne1\).
Thus \(w_n^{-1}w_m\) centralizes the same \(L\) for any two starts in \(E_h\).

A repeated positive difference \(\ell\) in \(E_h\) would give \(F=w_n^{-1}z^\ell w_nz^{-\ell}\ne1\) and its conjugate by \(z^{m-n}\) in \(C_G(L)\).
Malnormality first puts \(z^{m-n}\) in this centralizer, identifying it with \(C_G(z)\).
Since \(Fz^\ell=w_n^{-1}z^\ell w_n\) is then in it, a second application puts \(w_n\) there, contradicting the choice of \(z\) against \(Y\).
This reasoning allows overlapping pairs.
Consequently \(\binom{|E_h|}{2}\le N-1\), and summing \(|E_h|\) counts every pair in \(E\) once.
The resulting \(O(N^{3/4})\) bound per fixed triple pair and the finite union give both injections at the same \(n\).

### The group and the specified rectangle

The [faithfulness proof](../../claims/Yin_C_A0108_v1.md#argument) uses the triangle normal form and the [predecessor table](../../claims/Yin_C_A0106_v1.md#argument).
Its nonempty irreducibles have rank one or two after clearing inverse letters and evaluating at \(s=1\), whereas a central polynomial has rank zero or three.
The [splitting matrices](../../claims/Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity) apply to the entire division algebra.
As in [C390 v1](../../claims/Yin_C_A0390_v1.md#argument), the degree of a noncentral element divides nine, exceeds one and is at most three, hence equals three.
The separable cubic gives its field as ordinary centralizer, and the determinant forces a projective commuting scalar to have cube one, hence to be one in \(\mathbb F_2(s)\).
The differing \(X\)-coefficients for \(a,b\) therefore witness projective noncommutation too.

If \(gug^{-1}\) commutes with \(u\ne1\), the conjugate of a lift generates a cubic subfield of the original cubic field, hence the whole field.
The conjugating lift acts there with finite order because the image of the generator is one of at most three roots.
For \(g\ne1\), the resulting power \(g^j\) is nontrivial by [whole-group torsion-freeness](../../claims/Yin_C_A0383_v1.md#the-actual-faithful-model-and-torsion-freeness).
Both \(g\) and \(u\) lie in its abelian centralizer.
Applying this implication to a nonidentity \(v\) and its conjugate in \(C_\Gamma(u)\) proves malnormality.
The checked model, centralizer and torsion interfaces agree with [R145](Yin_R_A0145_v1.md#whole-finding), [R330 v1](Yin_R_A0330_v1.md#whole-finding) and [R317](Yin_R_A0317_v1.md#whole-finding).

I reran [J4](../../computations/programs/Yin_J_A0004/verify.py) and [J5](../../computations/programs/Yin_J_A0005/verify.py) with Python assertions enabled, using `--pair 0 0` for J5 to restrict the unrelated ball search.
The 98 rules joined all 560 overlaps and the exact 336 product fibers agreed cell by cell with the signature partition.
The three permitted rectangles in [C105 v1](../../claims/Yin_C_A0105_v1.md#exhaustion-of-support-choices) all use every column.
Neither alternative row set lies inside \(I_1\).
The [translation in C105 v3](../../claims/Yin_C_A0105_v3.md#argument) preserves these restrictions and all coefficient tests.
For \(I_1\), the three pair equations give \(x_0/x_3=-y_{20}/y_{13}=x_{26}/x_{31}=-y_1/y_6\), forcing \(x_7y_8=0\) in the triple on full support.
Every proper nonempty subrectangle already has a singleton.
Hence the two-set exclusion covers arbitrary nonzero factors over every field.
The first injection gives \(17\cdot28=476\) distinct labels and the second transfers both minimality and the coefficient exclusion.
The specified first choices terminate by the preceding existence proof and exact word equality.
This verifies the construction without evaluating the chosen exponents or enumerating its square.

### The linear tests and four labels

A varying character directly supplies the corresponding nonconstant additive solution.
For equal \(\psi\)-values, all signed word lifts at zero have the same nonzero constant coefficient.
Projective faithfulness and the hypothesis that the labels are not all equal force a first noncentral degree in the ratios to \(h\).
The lower truncations are central polynomials with constant term one, so division preserves the projective classes and retains the degree-\(m\) term of each remainder.
In \(f_i f_j h^{-2}\), conjugation by \(h\) multiplies the degree-\(m\) term by \(\kappa/\sigma^m(\kappa)\).
Any scalar relating two such products is a unit with constant term one, trivial below \(m\), with degree-\(m\) coefficient zero off multiples of three and binary otherwise.
In the latter case the multiplier is one and some coordinate survives modulo \(\mathbb F_2\).
If \(\kappa=1\), a nonconstant binary coordinate suffices in either case.

For equal types, the faithful semidirect representation at infinity places every ratio to \(s_0\) in \(U_1\).
In the first nonzero layer conjugation by a principal unit is trivial, and that by \(X\) acts by \(\sigma\).
Thus the single operator \(L=\sigma^{d(s_0)}\) works for the entire list.
Scalar extension to \(\mathbb F_4\) preserves the nonzero difference from the zero coordinate of \(s_0\), and \(t^3-1\) splits there with simple roots.
An eigenbasis gives a nonconstant coordinate with the required eigenvalue, with a binary coordinate already available for type zero.

For four distinct labels the omitted index is well defined by cancellation and unique square roots.
A repeated omission gives either equal cubes of distinct labels, excluded by unique cube roots, or \(bxb^{-1}=x^{-2}\) with \(x:=ab^{-1}\ne1\), excluded by [power separation](../../claims/Yin_C_A0383_v1.md#distinct-positive-and-negative-powers).
Inverting all labels reverses the products and covers both initial orientations.
For two transpositions the two squares of the opposite pair must use opposite orders.
Conjugacy of \(ab,ba\) and uniqueness of roots then give respectively \((ca^{-1})^2=1\) or \((ad)^2=a^4\), both forcing equal labels.

For a four-cycle the additive equations modulo seven give \(5(y_1-y_0)=0\), then equality of all four coordinates.
In characteristic two, reversing one product interchanges the two differences and inverts the multiplier.
The recursion for \(d_i\) propagates any zero to all indices.
Two steps and \(e_{i+2}=e_i\) therefore give (7) with legitimate division.
Equal adjacent signs would require \(1+\lambda^{2\epsilon_i}\) to equal one of its two nonzero summands.
Alternation instead gives \(\lambda^2+\lambda+1=0\), impossible in the group of order seven.
Together with the one-, two- and three-label argument in C390 v1 this covers all claimed sizes, including sets containing the identity.

In the last example the proposed multiplier is a unit of \(\mathbb Z[\mathrm i,1/2]\) with no nonzero power equal to one.
The displayed commutation equation makes the projection of each nontranslation centralizer injective, and every nonidentity translation has precisely the translations as centralizer.
Torsion-freeness and these abelian centralizers imply unique nonzero powers.
The four translation conjugates are distinct and \(1+\lambda=-1-\lambda\mathrm i=\mathrm i\) verifies all repeated squares.
The additive lexicographic order and the automorphism acting on the highest integer degree justify the two successive domain arguments.
The normal translation subgroup fails malnormality, so the example only refutes sufficiency of the weaker hypotheses.

### Source coverage and limits

The [presentation review](Yin_R_A0142_v2.md#whole-finding) verifies Gardam's Warwick slide 12 and Mian–Siddique arXiv v1, p. 2.
I used [R142 v1](Yin_R_A0142_v1.md#whole-finding) and [R142 v3](Yin_R_A0142_v3.md#whole-finding) for the unchanged Appendix A, p. 10 transcription and checked its use against the retained programs.
The inspection of the original pages belongs to those findings.
No new examination of their PDFs or of the authors' Lean proof is claimed.
I found no unresolved source dependency or applicable objection at the scopes used here.

For the comparison with [C95](../../claims/Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain), the free-product normal words distinguish \(t^2\) from two separated \(t\)-syllables, with absent outer factors determining identity endpoints.
A cyclically reduced word of length at least two has powers of increasing length, and the length-one case uses torsion-freeness of the factors.
The actual construction needs neither primeness nor a positive-characteristic counterexample.
It supplies exactly the [conjugators and alternative pairs asked for in L92](../../ledger/Yin_L_A0092_v1.md#a-falsifiable-group-basis-interface-before-further-family-solving).
Integral class balance does not impose the quadratic coefficient equations.
A genuine complex zero product would give a nonzero proper scalar kernel projection, hence trace strictly between zero and one as in the [Task relation](../../tasks/Yin_T_A0002_v1.md#relation-to-the-atiyah-task).
This review establishes no such product, global minimal cardinality or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0390_v2.md#statement) | All three assertions with their group and field quantifiers, both linear tests, sizes through four and the weaker-hypothesis counterexample, all simultaneous properties of the specified set and the equivalence on arbitrary finite pairs. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0390_v2.md#argument) | Whole argument including (1)–(7), the two injections with the same element, arithmetic model, finite rectangle, coefficient and minimality transfers, characteristic comparison, local series, every omission case and the final example. |
| [Whole finding](#whole-finding) | [Centralizers and roots](../../claims/Yin_C_A0390_v1.md#decision-reviewed-roots-and-collisions) | Ordinary and projective centralizers, unique nonzero powers and the diagonal conclusion through three labels. |
| [Whole finding](#whole-finding) | [Faithful model](../../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model) | Entire-group projective representation, character values, skew multiplication and faithful semidirect representation at infinity. |
| [Whole finding](#whole-finding) | [Torsion and powers](../../claims/Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Expansion at zero, torsion-freeness of the full group and power separation, without the class-trace premise. |
| [Whole finding](#whole-finding) | [Specified rectangle](../../claims/Yin_C_A0105_v3.md#decision-first-radius-sum) | Translated seventeen rows and all twenty-eight columns, multiplicities, proper subrectangles and all-field exclusion only. |
| [Whole finding](#whole-finding) | [Word equality](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) | Identification of presentations and the terminating confluent rules deciding every required word equality. |
| [Whole finding](#whole-finding) | [Support calculation](../../computations/programs/Yin_J_A0004/verify.py) | Appendix order, exact restrictions and coefficient certificates. |
| [Whole finding](#whole-finding) | [Word calculation](../../computations/programs/Yin_J_A0005/verify.py) | Presentation, overlap joins and equality of the actual product partition with the signature partition. |
