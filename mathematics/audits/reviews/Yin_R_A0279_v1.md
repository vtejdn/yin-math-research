---
author: Yin
---
# Positive and negative generator strata: independent review

## Whole finding

At 2026-12-01T22:13 UTC, an agent outside the development of C_A0095_v7 and positive_alphabet_probe.py independently reviewed the complete [statement](../../claims/Yin_C_A0095_v7.md#statement), [argument](../../claims/Yin_C_A0095_v7.md#argument), fixed native program and its responsible J section for Yin.
No D17, development messages, proposing-agent explanation or candidate assessment was read before forming the findings.
The unchanged exact normal-form interface and the previously checked full-alphabet rows were reused at their actual scopes.
The new positive-support proof, inverse-output cover, adjoint sign and c/C deductions were checked independently rather than inferred from the prior review.

The positive and negative generator conclusions hold with arbitrary zero coefficients, and the stated aggregate normality conclusion holds whenever at least one of the c/C coefficients is nonzero.
No blocking mathematical error was found.
The complete native run and a separately implemented coefficient and certificate reconstruction support every claimed finite outcome.
The optional full-alphabet specialization comparison was actually available and passed in this run, using the reviewer's previously generated full-alphabet output.

### Exact positive rows and their arithmetic

The literal input is precisely the seven positive letters, while the independent second polynomial element uses their inverses with the same coefficient indices.
The complete direct construction has \(4\cdot7^4=9604\) E occurrences and \(2\cdot7^2=98\) H occurrences, with starred-position coefficients \(-1,3,-3,1\).
Their monomial bases have sizes \(7\binom93=588\) and 49.
The native direct construction and three recursively normalized commutators were inspected, including the integer collection and zero cancellation.
They preserve group order and coefficient indices at every product.

The complete independently reconstructed arrays have 869 nonzero E rows and 36 nonzero H rows.
Every H row has the two distinct unstarred variables asserted in the candidate.
All rows vanish when the positive coefficient variables and their starred partners are one, and no nonzero E row is a monomial.
This verifies the full positive-support normal control by actual coefficients, without using convolution injectivity or adopting an uninspected C107 theorem as a premise for other coefficients.

### The inverse-output identity has no minus sign

For each of the 36 nonzero H outputs, the actual inverse word was checked by the exact normalizer.
The full coefficient polynomial at that inverse equals the polynomial obtained by interchanging every z and w index, with the original integer signs retained.
This is the displayed formal identity \(H_{h^{-1}}(z,w)=H_h(w,z)\), with no minus sign.
It is also consistent with applying group inversion and variable interchange to the anti-multiplicative involution: the interchange of the two commutator inputs cancels the reversal sign.

After \(w=\overline z\), the real integer polynomial coefficients give \(H_h(\overline z,z)=\overline{H_h(z,\overline z)}\).
Thus the inverse-output coefficients are complex conjugates, as required for the selfadjoint commutator \([D,D^*]\).
This step is unavailable for an arbitrary independent w-vector.
The proof does not identify inverse coefficients as independent-variable negatives.

### Every covering row and all zero cases

Each of the eighteen rows in the [cover table](../../claims/Yin_C_A0095_v7.md#a-complete-cover-by-inverse-output-pairs) was checked against its complete independently reconstructed H polynomial.
Both specified square multipliers were verified memberships by summing their exact rational combinations of original E rows.
The actual inverse output and the two square-variable indices matched the native cover for every row.
The eighteen pairs are disjoint, have two distinct words each, and their union is all 36 nonzero outputs.

For a representative \(H_h=z_iw_j-z_kw_l\), the two certificates give \(z_i^2H_h=z_k^2H_h=0\) under the triple relation.
If either of the two z coefficients is nonzero, its square is nonzero in \(\mathbb C\), so the corresponding equality forces H to vanish.
If both are zero, its displayed formula vanishes directly, with no restriction on the w coefficients.
Thus every selected representative vanishes, including all coefficient-boundary cases.
The genuine-adjoint conjugacy then makes its inverse coefficient zero.
Completeness of the cover proves normality for every positive-generator coefficient vector, including the zero vector.
No division by an omitted or potentially zero coefficient is used.

### Native inspection, helpers and actual run

The complete [positive probe](../../computations/programs/Yin_J_A0005/positive_alphabet_probe.py) was inspected.
Its target set consists only of the squares of appearing unstarred variables, and its coefficient/basis mapping is injective under multiplication by a fixed square.
Its exact rational reconstruction, elimination and separation helpers are the unchanged functions already inspected in [the full-alphabet review](Yin_R_A0277_v1.md#whole-finding).
The new caller correctly distinguishes an unresolved direct-row search, a completed membership and a verified nonmembership.
A resource cap does not turn a partial basis or an untested target into a negative verdict.
Its inverse-pair selection uses only rows with every needed target already certified, so the cover remains a certificate condition distinct from success of every independent-variable target.

The run was:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/positive_alphabet_probe.py --output mathematics/computations/outputs/Yin_J_A0005/positive_alphabet_probe_independent.json --full-control-output mathematics/computations/outputs/Yin_J_A0005/generator_alphabet_probe_independent.json
~~~

Assertions were enabled.
The certificate phase completed in 0.7069 seconds with configured limits of 120 seconds and 500000 accounted stored nonzero entries, a reported high water of 19328 and no stop reason.
All 869 original rows and all 72 targets completed, giving rank 513, sixty members, twelve exact nonmembers and zero unresolved targets.
Thirty H rows had both squares and six had neither; there was no uncovered genuine-adjoint inverse pair.
These are the observations from this separate-output run, not the author's approximately 0.79-second timing.

The optional comparison was supplied explicitly with the reviewer's earlier full-alphabet output.
Its recorded status was `complete_integer_rows_equal`, and its complete positive-variable restriction was independently checked again against the new rows.
The native restriction keeps only positive z and w indices, so the second element is correctly restricted to the inverses of those positive labels.
The code records `not_available` if the optional file is absent; that branch was inspected, but the present run used the available input and did perform the comparison.
The positive computation does not silently regenerate the full-alphabet output, and no full-alphabet certificate search was rerun here.
The actual README anchor is `positive-and-negative-seven-generator-strata`.

### Independent reconstruction and all seventy-two outcomes

A separate interactive implementation regenerated the triangle rules and used rightmost normalization under the unchanged exact C105 theorem.
It rebuilt all 9604 binomial E occurrences and 98 H occurrences, and also the 19208 uncollected signed branches of three successive commutators.
The independent constructions agreed after collection, and every E/H row matched the decoded native integer data.
Both monomial bases, all 10661 recorded normalizations, the all-ones normal control and absence of monomial E rows were checked.
The positive restriction of the previously independently reconstructed full-alphabet rows also matched every coefficient.

A separate rational elimination used largest pivot columns, opposite to the native algorithm, and gave rank 513.
It independently classified all 72 targets, with no omitted or duplicate appearing-variable square.
Every one of the sixty membership combinations was summed against the independent original rows.
All twelve separating functionals were checked against all 869 original E rows and their exact nonzero target pairings.
The native echelon rows and their original-row combinations were reconstructed as well.

Every formal inverse-output transpose was checked for all 36 H rows.
The checker compared all eighteen displayed covering polynomials and their successful variable pairs, and checked the six failed rows with all twelve failed square targets and their covered inverses.
The complete cover matched the native `genuine_adjoint_inverse_pair_cover` data.
The independent checking summary is `mathematics/computations/outputs/Yin_J_A0005/positive_alphabet_probe_independent_checks.json`.
These outputs remain replaceable evidence of the performed checks; the fixed native inputs, exact identities and reproduction specification are the formal reconstruction basis.

### The three-coordinate separator and its direct proof

The new functional was checked from its monomials, not inferred from column numbers.
Those monomials occupy precisely columns 176, 328 and 562 in the independently generated basis, with coefficients three, one and three.
The functional annihilates all 869 independently reconstructed E rows and has value \(-2\) on \(z_f^2H_{bG}\).
It is exactly three times the corresponding normalized native separator.
The other eleven nonmembers retain their separately verified witnesses; no failed membership is inferred from this one example alone.

The direct group-ring explanation was also checked.
The relations give \(f=b^{-2}\), \(g^{-1}=af\), \(c^{-1}=ba\) and \(bf=b^{-1}\), with f commuting with b and its inverse.
For \(T=\operatorname{ad}_f^2(a)\), the first selected monomial gives \([T,b^{-1}]\), because only the innermost a commutator survives.
Commutativity of the derivations for b and f makes the second monomial contribute \(3[b,T]f\); the repeated placement count is exactly three.
The third contributes \(b[f,T]\).
Applying the functional's weights gives
\[
 3\big([T,b^{-1}]+[b,T]f+b[f,T]\big)=0,
\]
by expansion and \(bf=b^{-1}\).
The target has coefficients one and minus one on the second and third selected monomials, giving \(1-3=-2\).
This proves the claimed coefficient-functional obstruction and does not produce a coefficient assignment or nonnormal solution.

### Negative support and the exact use of v6

The adjoint is anti-multiplicative, so \([D,Y]^*=-[D^*,Y^*]\).
Three iterations produce
\[
 \big(\operatorname{ad}_D^3(D^*)\big)^*
 =-\operatorname{ad}_{D^*}^3(D),
\]
with the negative sign stated in the candidate.
For negative-generator D, its adjoint is positive-supported, and this identity transfers the zero triple relation to that adjoint.
The positive theorem makes \([D^*,D]=0\), equivalently \([D,D^*]=0\).
This covers all zero coefficient cases on the negative stratum.

The declared [v6 decision](../../claims/Yin_C_A0095_v6.md#decision-reviewed-alphabet-normality) is accepted and selects the exact theorem and universal six-row identities previously independently inspected in R_A0277.
Those polynomial identities themselves have no support or nonvanishing hypothesis.
If \(z_c\ne0,z_C=0\), cancelling their common \(z_c^2\) gives \(z_c\overline{z_{p^{-1}}}=z_p\overline{z_C}=0\) for all six other positive letters.
Together with the already zero C coefficient, all negative coefficients vanish, so the new positive theorem applies.
If \(z_c=0,z_C\ne0\), the checked adjoint identity transfers the triple relation to \(D^*\), whose c coefficient is nonzero and whose C coefficient is zero.
The preceding case makes \(D^*\) positive and normal, hence D negative and normal.
When both coefficients are nonzero, the accepted v6 normality theorem supplies exactly that branch.
This is the stated aggregate conclusion for \((z_c,z_C)\ne(0,0)\), not a claim that the v6 theorem itself already covered the one-zero branches.

### Scope and conclusion

The entire statement and argument are supported at their declared scopes.
The twelve independent-variable failures coexist with the genuine-adjoint theorem because conjugacy supplies the missing inverse coefficients.
They neither refute nor establish a general independent-second-vector commutation theorem.
The positive and negative parts of the face \(z_c=z_C=0\) are covered, and earlier smaller-support results retain their own coverage, but the entire remaining mixed twelve-label face is not settled here.
No convolution-injectivity inference, nonlinear solver, larger alphabet or new mixed-face search is used.
The old ball and unique-product computations and external source audits were not rerun or expanded.
This is exact algebraic and computational proof review, without a strategy/Task-completion adoption or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0095_v7.md#statement) | Positive and negative supports with arbitrary zeros, genuine-adjoint scope and the precise c/C aggregate conclusion and residual-face limits. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0095_v7.md#argument) | Whole proof, original rows and all certificates, eighteen inverse pairs, formal transpose, separator, adjoint sign, controls and exact use of v6. |
| [Whole finding](#whole-finding) | [Inverse-pair cover](../../claims/Yin_C_A0095_v7.md#a-complete-cover-by-inverse-output-pairs) | Every complete representative polynomial, both successful squares, actual inverse word and coverage of all 36 outputs. |
| [Whole finding](#whole-finding) | [Native positive probe](../../computations/programs/Yin_J_A0005/positive_alphabet_probe.py) | Complete new implementation, separate bounded execution, all rows and 72 target outcomes, optional-control status and the genuine-adjoint cover. |
| [Whole finding](#whole-finding) | [Actual positive README section](../../computations/programs/Yin_J_A0005/readme.md#positive-and-negative-seven-generator-strata) | Exact input, output encoding, reproduction, controls, resource boundaries and recorded coverage. |
| [Whole finding](#whole-finding) | [Reused linear-algebra helpers and full input generator](../../computations/programs/Yin_J_A0005/generator_alphabet_probe.py) | Unchanged exact helper functions and generation of the optional full-alphabet comparison input, already inspected in R_A0277; its full search was not rerun. |
| [Whole finding](#whole-finding) | [Normalizer implementation](../../computations/programs/Yin_J_A0005/verify.py) | Unchanged inverse and normal-form interface; current used normalizations were independently compared, without running old large default tests. |
| [Whole finding](#whole-finding) | [Declared exact-word decision](../../claims/Yin_C_A0105_v2.md#decision-exact-balls) | Only the adopted exact word equality and distinctness interface used in this candidate; no new inspection of its ball, appendix or unique-product conclusions. |
| [Whole finding](#whole-finding) | [Normal-form mathematics](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) | Established rule validity, termination and confluence supporting the actual group normalizations. |
| [Whole finding](#whole-finding) | [Declared v6 decision](../../claims/Yin_C_A0095_v6.md#decision-reviewed-alphabet-normality) | Exactly its accepted universal six coefficient identities and normality theorem when both c/C coefficients are nonzero, with the new one-zero deductions checked here. |
| [Whole finding](#whole-finding) | [Universal v6 identities](../../claims/Yin_C_A0095_v6.md#six-retained-coefficient-identities) | The six full-alphabet polynomial rows remain valid with zeros and force the opposite-sign coefficients to vanish in the one-nonzero-pair cases. |
| [Whole finding](#whole-finding) | [v6 theorem scope](../../claims/Yin_C_A0095_v6.md#statement) | Only the both-nonzero c/C branch of genuine-adjoint normality, without importing an independent-w theorem or the unresolved face. |
| [Whole finding](#whole-finding) | [Earlier independent full-alphabet finding](Yin_R_A0277_v1.md#whole-finding) | Reused helper implementation, original full-alphabet comparison data, six coefficient identities and precisely the accepted v6 proof scope. |
