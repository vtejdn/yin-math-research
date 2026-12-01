---
author: Yin
---
# Mixed twelve-label face and the full generator span: independent review

## Whole finding

At 2026-12-01T22:40 UTC, an agent outside the development of C_A0095_v8 and mixed_twelve_probe.py independently reviewed the complete [statement](../../claims/Yin_C_A0095_v8.md#statement), [argument](../../claims/Yin_C_A0095_v8.md#argument), fixed native program and its J documentation for Yin.
No D20 or development discussion was read, and the mathematical judgment was formed without consulting the candidate's assessment.
The unchanged exact normal-form and rational-helper interfaces were reused at their previously inspected scopes.
The entire new coefficient calculation, joint inverse-pair criterion and residual argument were independently checked here.

The mixed-face implication is proved for arbitrary complex coefficients, including zeros.
Together with exactly the accepted v7 complementary branch, it proves the conditional normality statement on the full fourteen-generator complex span.
No blocking mathematical error was found.
The proof depends on genuine-adjoint conjugacy and does not establish an independent-second-vector theorem or a finite-annihilator conclusion.

### Exact arrays, controls and native execution

The literal input is the inverse-closed alphabet `abdefgABDEFG`, with c and C absent from both independent coefficient vectors.
The coefficient dimensions are \(12\binom{14}{3}=4368\) for E and 144 for H.
The native direct construction collects all 82944 weighted triple-commutator occurrences and 288 commutator occurrences, and compares the complete integer arrays with recursive commutators.
The variable exponents commute while the actual group words retain their order and are normalized by the accepted exact word problem.
No finite quotient replaces the group product.

The full code was inspected, including the shared exact helper calls, target construction, residual parameters, cover construction and serialization.
Multiplication by a fixed square is injective on the monomial label, so no target coefficients are lost in dictionary construction.
The shared elimination and reconstruction routines preserve original-row combinations and use exact rational arithmetic.
Nonmembership is recorded only with a functional checked against all original rows and a nonzero target pairing.
Cap handling retains unfinished statuses rather than supplying a mathematical verdict from incomplete work.
The accounted original storage includes the retained residual rows and contributor evidence.

The separate bounded execution was:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/mixed_twelve_probe.py --output mathematics/computations/outputs/Yin_J_A0005/mixed_twelve_probe_independent.json --full-control-output mathematics/computations/outputs/Yin_J_A0005/generator_alphabet_probe_independent.json
~~~

Assertions were enabled, and the configured certificate-phase limits remained 120 seconds and 500000 accounted nonzero entries.
The run completed in 7.3693 seconds for that phase, with reported conservative accounting of 127460 and no stop reason.
All 3096 original E rows and all 192 targets completed.
The results were rank 2326, 150 members, 42 exact nonmembers and zero unresolved targets.
Exactly sixty memberships used one original row and ninety used complete rational elimination.
There were 80 nonzero H rows and no monomial E row.
These are this review's observations, not the author's approximately 8.18-second timing.

The optional full-alphabet control was explicitly supplied with the reviewer's previously generated independent output and returned `complete_integer_rows_equal`.
The selected indices were exactly \(0,1,3,4,5,6,7,8,10,11,12,13\).
The complete restriction of both variable vectors was independently compared as well.
The absent-input `not_available` branch was inspected but was not the branch taken in this run.
No full-alphabet search was silently regenerated, and that cross-control is not needed as an unproved premise for the separate direct and recursive twelve-label constructions.
The all-ones vector is selfadjoint on this inverse-closed support, and every independently reconstructed E/H row vanishes on it.

### Independent reconstruction of every original row and target

A separate interactive implementation regenerated the triangle rules and used iterative rightmost reduction under the unchanged C105 theorem.
It rebuilt all 82944 binomial E occurrences and all 288 H occurrences.
It also expanded all eight uncollected left/right branches, giving 165888 signed occurrences, and obtained the same complete E array after final normalization.
Every E and H integer coefficient then matched the decoded native output.
Both complete monomial bases and all 25982 recorded normalizations were checked.
The exact full-alphabet specialization matched these independent arrays, not only their sizes or ranks.

Every native echelon row was reconstructed as a combination of the independently collected original rows and checked for its distinct normalized leading pivot.
Every original row was independently reduced to zero by that basis, proving both spanning and rank 2326.
The complete target set was derived independently from the appearing unstarred variables in each H row, with no omission or duplication.
All 150 successful combinations were summed against the original rows, and every one of the 42 separating functionals was checked to annihilate all 3096 original rows and give its recorded nonzero pairing.
Thus every one of the 192 outcomes has its exact claimed evidence.
No arithmetic or elimination routine from the new native program was imported by this checker.

The independent checking summary is `mathematics/computations/outputs/Yin_J_A0005/mixed_twelve_probe_independent_checks.json`.
Both independent files are replaceable outputs of the performed checks; the fixed native inputs and explicit identities provide the formal reconstruction basis.
No old large default word-ball or unique-product run was performed.

### Genuine-adjoint joint coverage, including every displayed pair

For all 80 nonzero H outputs, the inverse normal word and the complete formal identity \(H_{h^{-1}}(z,w)=H_h(w,z)\) were independently verified.
After \(w=\overline z\), this is conjugacy of inverse coefficients, with no extra minus sign, because \([D,D^*]\) is selfadjoint.
There are forty disjoint inverse pairs.

For a pair, let T be the union of variables with successful square certificates at either output.
If some coefficient with index in T is nonzero, its certificate forces that output to vanish and conjugacy forces the other to vanish.
If all those coefficients are zero, any monomial \(z_jw_k\) with \(j\in T\) or \(k\in T\) is zero, using \(w_k=\overline{z_k}\) for the second alternative.
Thus meeting every monomial at either factor is a sufficient criterion even when neither output has all of its own unstarred-variable squares.
This argument permits arbitrary zero coefficients but does not apply to independent w without conjugacy.

All thirty rows in the first displayed table were compared with the independently reconstructed H polynomials, their actual inverse words and their exact certified variable sets.
They matched the native complete-side cover, and their pairs were distinct.
All nine polynomials in the second table were checked as well, together with every stated member set, nonmember set and the nine explicitly listed union sets.
The union in each case meets every monomial of its displayed row.
These nine pairs are disjoint from the first thirty.
The thirty failed targets displayed there, plus the twelve targets at C and c, exhaust all 42 nonmembers; no failed target is silently replaced by an independent-variable identity.

The native joint-cover records were also checked individually against the exact successful target keys and monomial coordinates.
The checker obtained exactly 39 covered pairs and the single remaining pair \((C,c)\).
Consequently all other 78 H coefficients vanish under the genuine-adjoint triple relation.
The completeness here concerns the actual full 80-row array, not a selected subset of displayed rows.

### The actual two-coefficient residual

The two remaining polynomials were independently checked as
\[
 \begin{split}
 H_C&=-z_aw_B+z_bw_A+z_dw_G+z_ew_F-z_fw_E-z_gw_D,\\
 H_c&=z_Aw_b-z_Bw_a-z_Dw_g-z_Ew_f+z_Fw_e+z_Gw_d.
 \end{split}
\]
They are the formal transposes at inverse group elements.
Thus after specialization \(\alpha=H_C\) and \(\beta=H_c=\overline\alpha\), and the previous coverage gives the actual group-ring equality \(H=\alpha C+\beta c\).
These parameters are coefficients of the commutator, not the absent c/C coefficients of D.

Since \(E=\operatorname{ad}_D^2H\), the original zero triple relation now gives \(\operatorname{ad}_D^2(\alpha C+\beta c)=0\).
This is a consequence at the same original coefficient vector; it does not assert an unconditional polynomial equality between E and its two-row projection.
In particular D still has exactly the same allowed twelve labels.
Using c and C as output words of H does not enlarge D's support or change the group.

### Complete residual calculation and all six unique contributors

The independent checker reconstructed all 864 weighted terms of the three-term residual expression and, separately, all four uncollected branches of two commutators.
The resulting complete arrays agreed.
They matched all 442 native nonzero rows and the entire 156-column basis for the two scalar parameters.
The checker also substituted the original H_C and H_c polynomials into every residual row and compared with two recursive commutators applied to precisely those two original H rows.
This verified the link to the original coefficient system, without assuming that all other H rows vanish identically as polynomials.

For each of the six selected outputs, the full list of contributors was independently enumerated among all 864 weighted raw terms.
There is exactly one such contributor for each, as follows:

| Actual output | Raw word | Complete coefficient |
| --- | --- | --- |
| aaC | aaC | \(\alpha z_a^2\) |
| beB | bCb | \(-2\alpha z_b^2\) |
| dbD | dCd | \(-2\alpha z_d^2\) |
| edE | eCe | \(-2\alpha z_e^2\) |
| ffC | ffC | \(\alpha z_f^2\) |
| ggC | ggC | \(\alpha z_g^2\) |

The nonliteral normalizations in the middle three rows were checked by the independent rightmost normalizer.
The coefficient minus two is the weight of the middle term of the three-term expression; it agrees with the two minus-one contributions in the separately expanded recursive branches.
There is no hidden beta term or other contribution at any selected output.
The native contributor records, parameter indices and complete direct rows all matched this independent calculation.

If \(\alpha\ne0\), vanishing of the residual group-ring element forces all six positive unstarred coefficients \(z_a,z_b,z_d,z_e,z_f,z_g\) to be zero.
Division by alpha and by two is valid in this case over \(\mathbb C\), and a zero square has zero base.
But every term of the original, independently verified H_C polynomial contains one of those six coefficients, so its value alpha would then be zero, a contradiction.
Hence \(\alpha=0\), and genuine-adjoint conjugacy gives \(\beta=0\).
The exact residual equality now proves H=0.
This argument uses no nonvanishing hypothesis on a coefficient of D and covers the zero vector as well.

### The compact independent-variable obstruction remains valid

The new two-coordinate functional was checked from its two monomials.
Their independent column indices are precisely 154 and 760, with coefficient one in each position.
It annihilates all 3096 independently reconstructed E rows and has value one on \(z_B^2H_{aF}\).
It agrees exactly with the corresponding native separator.

The direct group-ring explanation is correct: \(f=b^{-2}\), \(F=b^2\), and the two selected monomials give \(\operatorname{ad}_b^2[a,b^{-2}]\) and \(\operatorname{ad}_{b^{-1}}^2[a,b^2]\).
The other placements of a have an innermost commutator of powers of b and vanish.
Their displayed four-term expansions have opposite signs and sum to zero, proving annihilation at every output group element independently of elimination.
In the target, the second selected monomial has coefficient one and the first is absent.
This is an exact row-space nonmembership and does not supply a coefficient assignment or contradict the genuine-adjoint proof.

### The full-span corollary and exact limits

The declared [C105 decision](../../claims/Yin_C_A0105_v2.md#decision-exact-balls) is used only for actual word equality and distinctness; no bounded unique-product consequence is adopted.
The declared [v7 decision](../../claims/Yin_C_A0095_v7.md#decision-reviewed-sign-strata) is accepted and supplies exactly the complementary case \((z_c,z_C)\ne(0,0)\), as previously independently checked in R_A0279.
The new argument supplies the case \(z_c=z_C=0\) for every coefficient vector on the remaining twelve labels.
These cases exhaust the fourteen-generator span, so the aggregate conditional normality corollary follows without a new support assumption.
It is not the unconditional assertion that every element of that span is normal.

The proof relies on \(w=\overline z\) in the joint monomial hits, inverse-output vanishing and the final beta/alpha relation.
It therefore does not establish an independent-second-vector theorem.
It also supplies no normality implication for arbitrary longer group supports, no arbitrary finite-annihilator exclusion and no completion of A0002.
The fixed residual extraction is a consequence of this same bounded input, not a new nonlinear search or an enlarged alphabet for D.
The entire statement, argument, displayed tables and native scope were checked with these limits.
This is exact algebraic and computational proof review, without a strategy/Task-completion adoption or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0095_v8.md#statement) | Mixed twelve-label implication with arbitrary zeros and the precisely conditional full fourteen-generator corollary. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0095_v8.md#argument) | Whole proof, all original rows and targets, every displayed cover entry, actual residual coefficients, compact obstruction, controls and limits. |
| [Whole finding](#whole-finding) | [Joint inverse-pair deduction](../../claims/Yin_C_A0095_v8.md#combining-the-two-outputs-of-an-inverse-pair) | Genuine-adjoint union criterion, all thirty complete-side pairs, all nine additional pairs and the exact failure accounting. |
| [Whole finding](#whole-finding) | [Residual proof](../../claims/Yin_C_A0095_v8.md#six-residual-coefficients-close-the-proof) | Complete 864-term residual array, original-H substitution, six unique raw contributors and the alpha contradiction over complex coefficients. |
| [Whole finding](#whole-finding) | [Native mixed probe](../../computations/programs/Yin_J_A0005/mixed_twelve_probe.py) | Complete implementation and bounded independent run; original and residual arrays, all 192 certificates/separators, both covers and resource/control status. |
| [Whole finding](#whole-finding) | [Mixed-face README](../../computations/programs/Yin_J_A0005/readme.md#mixed-twelve-generator-face) | Exact input, encoding, fixed residual scope, optional full-control prerequisite, reproduction and bounded execution limits. |
| [Whole finding](#whole-finding) | [Shared helpers and full-control generator](../../computations/programs/Yin_J_A0005/generator_alphabet_probe.py) | Unchanged rational helper interface and generator for the optional full-alphabet input, reused at the earlier independently inspected scope. |
| [Whole finding](#whole-finding) | [Normalizer implementation](../../computations/programs/Yin_J_A0005/verify.py) | Unchanged inverse and normal-form interface only; every currently used normalization was independently checked without older large default runs. |
| [Whole finding](#whole-finding) | [Declared exact-word dependency](../../claims/Yin_C_A0105_v2.md#decision-exact-balls) | Only the adopted exact word-problem conclusion for equality and distinctness; no new use or review of ball, appendix or bounded unique-product conclusions. |
| [Whole finding](#whole-finding) | [Normal-form mathematics](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) | Established rule validity, termination and confluence supporting all actual original and residual word products. |
| [Whole finding](#whole-finding) | [Declared complementary theorem](../../claims/Yin_C_A0095_v7.md#decision-reviewed-sign-strata) | Exactly the accepted genuine-adjoint normality branch when at least one of c/C is nonzero, used only to combine with the new mixed-face proof. |
| [Whole finding](#whole-finding) | [Complementary statement](../../claims/Yin_C_A0095_v7.md#statement) | The precise complementary coefficient scope, without importing an independent-w result or assuming the mixed-face conclusion. |
| [Whole finding](#whole-finding) | [Earlier independent v7 finding](Yin_R_A0279_v1.md#whole-finding) | Reused acceptance evidence for that complementary theorem and its actual declared dependencies. |
| [Whole finding](#whole-finding) | [Earlier full-alphabet input inspection](Yin_R_A0277_v1.md#whole-finding) | Reused exact helper and full-alphabet generation evidence for the optional cross-control, not a substitute for the independently constructed new arrays. |
