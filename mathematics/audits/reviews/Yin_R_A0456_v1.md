---
author: Yin
---

# Independent review of the two reductions to subgroups with finite abelianization

## Finding

At 2026-12-13T23:23 UTC I independently reviewed for Yin the entire [C513 candidate](../../claims/Yin_C_A0513_v1.md#decision-initial) of 2026-12-13T23:20 UTC.
Its unfiltered Git blob was `2cd9fb19ecae5adc504e29f2830b4a0edb528339`.
I worked in a separate agent context and took no part in developing the argument.
I received the candidate locator, the requested checks and the source locations without the proposer's discussion, defenses or prior conclusions on C513.
I formed my findings from the candidate, the two Task contracts, the mathematical inputs and the cited source passages before consulting the reviews of the earlier project arguments.
I checked those arguments at the interfaces used below.

**Verdict.** Both reductions and all the stated consequences follow at the indicated external-input scope.
In particular every finite complex group-ring matrix on a virtually locally indicable group has finite omitted-zero logarithm.
The [general integer-rank question](../../tasks/Yin_T_A0001_v1.md#contract) and the [unrestricted determinant-class and uniform lower-bound questions](../../tasks/Yin_T_A0006_v2.md#contract) remain outside this finding.

### The first induction

Right cosets give copies of each subgroup operator, with the group trace read in the identity coset.
This preserves spectral laws, affiliated operations and invertibility in both directions.
Taking successive inverses gives \(D_H\subseteq D_G\), and every member of \(D_H\) invertible in \(D_G\) has inverse in \(D_H\) by division closure in \(U_H\).
These facts give the necessity in part 1 and justify the use of the global induction hypothesis inside \(H\).

I checked JZLA20, arXiv v4, pp. 17–32.
Theorem 4.4 gives a primitive minimizing expression after a right translation, which preserves the tree and the minimum by translating back.
The translating unit and its inverse are scalar multiples of unitaries.
For the image \(H\) of the source, this very expression gives \(T_H(y)\le T_G(y)\), while subgroup inclusion gives the reverse inequality.
The finite-abelianization hypothesis covers the trivial image too.
Otherwise the finitely generated abelianization has an infinite cyclic summand by Hun74, Theorem II.2.1, so a quotient \(H/J\cong\mathbb Z\) and a lift \(t\) exist.

Proposition 3.11 applies to this finitely generated \(H\), with no local indicability hypothesis on \(G\) and no finite generation hypothesis on \(J\).
For a matrix \(A\), basis inversion changes right row multiplication to left column multiplication by the transpose with all group elements inverted.
This latter matrix is the coefficientwise complex conjugate of \(A^*\), with the same rank as \(A\) by conjugation and polar decomposition.
The equality holds on both group rings with the summed matrix trace.
Conjugation stability of \(k\) gives the required involutions, and \(\operatorname{Ad}_t\) preserves the trace and the regular closure of \(kJ\).
The positive definite epic \(*\)-regular envelopes in (7) of JZLA20 therefore identify the actual envelope for \(kH\) inside the common ring with the polynomial map fixed.
The formal series embedding need only preserve ring operations.
Lemma 4.5 applies separately to the two regular closures, since \(xyx=x\) in a regular subring forces \(y=x^{-1}\) whenever \(x\) is invertible in the larger ring.
Thus the division closures and the inverse-or-zero evaluations agree in the two realizations before either division ring conclusion is known.

For Proposition 5.1 take \(E=k\), coefficient ring the regular closure of \(kJ\), automorphism \(\operatorname{Ad}_t\) and comparison element \(y\).
The lower-complexity premise holds since \(T_G(c)\le T_H(c)<T_H(y)=T_G(y)\) for every nonzero \(c\) in its scope.
Equality for even one nonzero homogeneous term would place every minimizing expression in \(\operatorname{Rat}(k^\times J)t^j\).
Theorem 4.4(iii) applied in \(k^\times G\) then forces the chosen source to project into \(J\), which contradicts its image \(H\).
This proves (1).
The leading term is consequently a unit by induction, and removing \(t^v\) gives a unit in \(D_J\).
The formal geometric inverse in the common ring belongs to \(D_H\) by division closure.
Only the finitely generated image of a single source enters this construction, including for uncountable \(G\).

### Logarithms and the polynomial inequality

I checked the new [HS07 passage](../literature/HS07/Yin_U001.md#affiliated-logarithms) against the author edition, pp. 3–7.
In Lemma 2.4 the preceding equality on p. 6 gives \(-2\log\Delta(B)\) in the last bound, correcting the printed \(-2\Delta(B)\) as recorded there.
In Proposition 2.6 the proof prints \(S,T\in M\) at the fraction step, where Lemma 2.4 supplies precisely those fractions for all \(S,T\in M^\Delta\).
Indeed \(C^{-1}D+AB^{-1}=C^{-1}(DB+CA)B^{-1}\), and both outside factors belong to the class by Lemma 2.3.
For the product, the intermediate fraction \(DAB^{-1}=E^{-1}F\) gives denominator \(EC\) and the determinant ratio \(\Delta(F)/\Delta(EC)\), including when a numerator determinant vanishes.
The [bounded product formula](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) applies to these finite tracial algebras.
Adjoints preserve the singular-value law, and the reciprocal law for an affiliated unit identifies the two positive logarithms with the two parts of its logarithm.
Matrix units isolate each entry with only extra zero singular values, and the normalized matrix logarithm scales by the matrix size.
Thus the ordinary logarithm of a unit of the logarithmic ring is finite, and a shear has logarithm zero by sign conjugation.

For (2), \(\log(1+s)\le\log 2+\log^+s\) on the positive half-line gives \(C^{-1}\in M^\Delta\) from \(S\in M^\Delta\).
The inequalities \(C L_j L_j^* C\le CSC\le I\) make all coefficients of \(P(z)=\sum_j C L_j t^j z^j\) bounded.
For \(F=P/\sqrt\epsilon\) the mixed derivative of \(\operatorname{tr}\log(I+FF^*)\) is the trace of \(WW^*\) with
\[
 W=(I+FF^*)^{-1/2}F'(I+F^*F)^{-1/2}.
\]
This verifies the [calculation underlying C509](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) for these coefficients.
The height characters fix the coefficients \(C L_j\) over \(M_J\) and preserve the trace.
Adding the same matrix size times \(\log\epsilon\) on both sides of the submean inequality gives the comparison for \(\operatorname{tr}\log(\epsilon I+PP^*)\), counting the whole kernel.
The integrands decrease from a bounded upper majorant as \(\epsilon\downarrow0\).
The value at zero has finite logarithm because \(C L_0\) is a unit of the logarithmic ring.
Multiplicativity cancels the finite \(\ell_J(C)\), proving both the bound and invertibility in that ring.

### The second induction

In this part the division hypothesis is available on every subgroup.
The common bounded multiplier from C158 separates distinct Fourier cosets over \(U_J\), hence also over \(D_J\).
Let \(V_m\) be the left \(D_J\)-space of skew polynomials of degree at most \(m\).
For nonzero \(f,g\in V_m\), the leading coefficient rule gives \(\dim V_m f=\dim V_m g=m+1\).
These subspaces intersect nontrivially in \(V_{2m}\) of dimension \(2m+1\).
Consequently common left denominators test equality in both realizations, and the fractions exhaust \(D_H\) by minimality.
For the finitely generated source group \(H\), Proposition 5.1 now applies to any comparison element \(b\) using \(D_J\) and \(D_J((t;\alpha))\), since the embedded \(D_H\) is already a division ring.

The ring \(R=D_J\cap\mathscr L_J\) is invariant under both twists.
At each allowed inverse in \(S\), the formal geometric expansion only uses the inverse of the constant in \(R\).
Subtracting \(a_0b_0\) from \(ab\) leaves \(a(b-b_0)+(a-a_0)b_0\).
Right division by \(t\) therefore gives the stated twist \(\alpha(b_0)\), and applying the product rule to \(aa^{-1}\) verifies (3) for inverses in the claimed order.
For a nonzero \(b=at^j\) with lowest degree \(v\), exactly \(v-j\ge0\) such divisions remove the initial zeros of \(a\).
Shifting sums to the lower exponent and conjugating coefficients in products proves closure of \(S t^{\mathbb Z}\).
Once the exposed constant is a unit of \(R\), left multiplication by \(t^{-v}\) after inversion gives (4).

For the Schur realization the upper right block of the product pivot inverse is \(-B_1^{-1}E_1C_2B_2^{-1}\), giving the positive mixed term of the product in order.
At an inverse the enlarged pivot at zero reduces by shears over \(R\) to \(\operatorname{diag}(B(0),a_0)\).
The bottom right entry of the full inverse is \(a^{-1}\) by the same elimination in the fraction ring.
Consequently (2) puts every evaluated pivot inverse over \(\mathscr L_H\), and each finite realization lies there.
This works without assuming all nonzero elements of \(R\) invertible in \(R\).
In the finite-abelianization case the constant realization uses only actual inverses after replacing inverse-or-zero operations on zero by zero.
Its group-ring pivot is an affiliated unit, so precisely the injective square hypothesis applies to it, also for a realization of \(y^{-1}\).

For the cyclic case, Lemma 4.3(iv), (vi) and (xii) give strict growth at each rational operation and no subsequent decrease in the chosen nonempty formal syntax.
A subexpression evaluating to zero still has its formal tree, and its rational operation contributes zero.
For each nonzero inverse input \(b\) with leading term \(d t^v\) this yields
\[
 T_G(d)\le T_H(d)=T_H(d t^v)\le T_H(b)<T_G(y).
\]
Induction thus gives both \(d\) and \(d^{-1}\) in \(\mathscr L_J\) by preservation of their spectral laws.
Starting with the homogeneous units, (4) now puts the expression in \(S t^{\mathbb Z}\).
At \(y\) itself the strict inequality supplied by (1) replaces the strict growth at an enclosing rational operation.
This proves the assertion for \(y^{-1}\) as well, without summing a formal series of affiliated operators.

### Singular matrices and consequences

Invertible row and column transformations preserve affiliated rank by the [polar decomposition of the module isomorphism](../../claims/Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
Eliminating the first selected pivot in the original selected rows and columns leaves the selected Schur complement, so induction gives an invertible original \(q\)-square submatrix \(U\) when the common rank \(q\) is positive.
Its inverse has entries in the logarithmic ring.
On the input subspace for \(|U|\ge u>0\) the full matrix \(A\) has output norm at least \(u\) times the input norm, excluding intersection with the subspace for \(|A|<u\).
The trace dimension inequality and subtraction from \(q\) give \(\mu_{|A|}((0,u))\le\mu_{|U|}((0,u))\).
Integration against \(du/u\) up to a common norm bound gives \(\mathcal P_G(A)\ge\mathcal P_G(U)>-\infty\).
Rank zero contributes zero, and restriction to actual subgroups supplies the remaining implication in part 2.

A nontrivial image of \(P\) in the locally indicable quotient would give an infinite cyclic quotient of its finite abelianization.
Thus both hypotheses descend from \(N\) to all required \(P\).
For \(N=1\) the hypotheses hold by finite-dimensional linear algebra over \(k\subseteq\mathbb C\).
At finite index the coset matrix stays over the same coefficient field and every diagonal coset contributes the same spectral trace, giving the factor \([G:H]\) even for a singular rectangular matrix.
Only determinant class is transferred in this last step.
For torsion-free \(G\), [LL18 v3, Theorem 2.3(3)](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) gives the division property under complex strong Atiyah.
Then every nonzero member of the smaller rational division closure is an affiliated unit and its inverse belongs to that closure.
The contrapositive of part 2 over \(\mathbb Q\) gives the required injective square witness, and clearing denominators changes the logarithm by its size times the logarithm of the positive multiplier.

### Source coverage

I found no missing substantive source input for these deductions.
I checked the hypotheses and cited statements of Hun74, LL18 and Luc22 and used them without a recursive proof audit.
For JZLA20 I checked the common ring and the three cases of Proposition 5.1 with the [recorded corrections](../literature/JZLA20/Yin_U001.md#source-corrections), accepting the [external foundations](../literature/JZLA20/Yin_U001.md#external-foundations) at their recorded scope.
In particular I did not reprove the source subgroup theorem, the tree well-order or the analytic rank extension theorem.
The earlier cyclic calculation in L98 supplies context for the logarithmic induction.
Its stronger hypothesis on the entire kernel division ring is never imported.
I make no priority claim or independent assessment of the breadth of the literature search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0513_v1.md#decision-initial) | Fixed proposal of 2026-12-13T23:20 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0513_v1.md#statement) | Both equivalences, coefficient fields, relative and virtual conclusions, and the conditional integral witness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0513_v1.md#argument) | Whole argument including (1)–(4), every inverse input, all matrix ranks and the group consequences. |
| [Finding](#finding) | [C373](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup embeddings, spectral laws and reflection of units. |
| [Finding](#finding) | [JZLA20 on rank](../literature/JZLA20/Yin_U001.md#natural-extensions) | Equation (7), regular envelopes, natural extension and the series embedding. |
| [Finding](#finding) | [Cyclic rank](../literature/JZLA20/Yin_U001.md#hughes-free) | Proposition 3.11 for the chosen finitely generated indicable subgroup. |
| [Finding](#finding) | [Analytical induction](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Theorem 6.1 and Proposition 6.5 at the cyclic step. |
| [Finding](#finding) | [JZLA20 on expressions](../literature/JZLA20/Yin_U001.md#rational-complexity) | Lemmas 4.1–4.3 and 4.5, Theorem 4.4 and the minimum over nonempty expressions with zero adjoined. |
| [Finding](#finding) | [Homogeneous terms](../literature/JZLA20/Yin_U001.md#key-induction) | Proposition 5.1 in the two ambient rings, weak inequality and equality for every minimizing expression. |
| [Finding](#finding) | [C158](../../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Cyclic coordinates and fraction embedding under the actual division hypothesis, extended to the stated field. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Author edition pp. 3–7, logarithmic ring, fractions, ordinary determinant, inverse and matrix conventions. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Submean inequality for bounded height polynomials and the comparison using an invertible submatrix of full rank. |
| [Finding](#finding) | [C12](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant Schur realization and ordered recursion for the skew polynomial pivots. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 on p. 76 for the finitely generated abelianization. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | ArXiv v2, Definition 14.14 and Theorem 14.18(4), pp. 23–24, omitted zero and index factor. |
| [Finding](#finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 v3, Definition 2.2 and Theorem 2.3(3), p. 10, for the torsion-free complex assertion. |
| [Finding](#finding) | [L98](../../ledger/Yin_L_A0098_v1.md#log-integrable-ring) | Earlier cyclic argument under integrability on the kernel, as a comparison only. |
