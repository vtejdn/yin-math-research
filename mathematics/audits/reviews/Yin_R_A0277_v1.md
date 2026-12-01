---
author: Yin
---
# Complete-alphabet normality and square certificates: independent review

## Whole finding

At 2026-12-01T21:38 UTC, an agent outside the development of C_A0095_v6 and generator_alphabet_probe.py independently reviewed the complete [statement](../../claims/Yin_C_A0095_v6.md#statement), [argument](../../claims/Yin_C_A0095_v6.md#argument), fixed native program and its J documentation for Yin.
No D12, D14, development messages, proposing-agent explanation or candidate assessment was read before forming the findings.
Earlier inspections supply only their unchanged normal-form and six-label coefficient interfaces.
The new trace proof, six selected full-alphabet identities, complete bounded outcomes and controls were checked separately here.

The genuine-adjoint theorem with exactly the two nonzero c/C hypotheses is supported, as are the complete square-certificate counts and their stated limitations.
No blocking mathematical error was found.
The native independent run finished within its configured certificate-phase limits, and a separate reconstruction verified all original rows, all target witnesses and every explicit extracted coefficient claim.
Failed independent-variable linear certificates neither refute the genuine-adjoint theorem nor supply noncommuting coefficient solutions.

### From six complete rows to the actual coefficient relation

The six H rows in the opening table were checked as complete polynomials against independently collected full-alphabet rows.
Each product \(z_c^2H_h\) was compared with the named original E row in every coefficient column.
All six equalities hold, including their signs and the distinction between uppercase and lowercase coefficient indices.
There are no omitted terms from the other twelve labels in those particular rows.

After the genuine-adjoint specialization, the triple relation makes every E coefficient zero.
Division by the common square is valid because \(z_c\ne0\).
The six resulting equations give \(\overline{z_{p^{-1}}}=\lambda z_p\) for each positive generator except c, where \(\lambda=\overline{z_C}/z_c\); the defining equality gives the c case as well.
Conjugating yields \(z_{p^{-1}}=t\overline{z_p}\) with \(t=z_C/\overline{z_c}\ne0\).
No other coefficient is divided by, and zero coefficients are forced to occur in matching inverse pairs by these equations and \(t\ne0\).
Thus the original element, without a change of its coefficients, is exactly \(D_z=X+tX^*\) with X the positive-generator part.
This step uses the actual adjoint and would not follow for an arbitrary independent w-vector.

### Grading and both trace identities

The actual type homomorphism sends the positive letters to one modulo three and respects every triangular relator.
It gives a direct grading of the group algebra; the identity-coefficient trace vanishes on nonzero homogeneous types.
For finite group-ring elements, cyclicity and \(\tau(UU^*)=\sum_g|U_g|^2\) follow directly by collecting the identity coefficient.
The proof therefore requires no quotient trace, analytic completion or domain argument.

Here X has type one, X* has type two, and \(K=[X,X^*]\) is selfadjoint of type zero.
The direct commutator calculation gives \([D_z,D_z^*]=(1-|t|^2)K\).
When \(|t|=1\), normality follows immediately.
Otherwise the triple relation gives \(\operatorname{ad}_{D_z}^2K=0\), after cancelling the nonzero scalar \(1-|t|^2\).

For \(A_0=[X,K]\), the adjoint is \(A_0^*=-[X^*,K]\), so \(B_0=[D_z,K]=A_0-tA_0^*\).
The squares of \(A_0\) and \(A_0^*\) have types two and one, respectively, and their traces vanish.
The ordered trace calculation was checked with its signs:
\[
 \tau([D_z,B_0]K)
 =\tau(B_0(KD_z-D_zK))=-\tau(B_0^2)
 =2t\tau(A_0A_0^*).
\]
The left side is zero by \(\operatorname{ad}_{D_z}^2K=0\).
Since \(t\ne0\), the complex scalar \(2t\) can be cancelled even when t is nonreal.
Faithful positivity then gives \(A_0=0\).

Finally cyclicity gives
\[
 \tau(K^2)=\tau(X^*(KX-XK))=-\tau(X^*A_0)=0.
\]
Since \(K=K^*\), this is \(\sum_g|K_g|^2=0\), so \(K=0\).
This proves normality in the remaining case.
Both nonzero coefficient assumptions are used precisely where stated, and the argument permits arbitrary zero values of the other twelve coefficients.
The sparse control \(c+C\) and the displayed full-support real control are selfadjoint and have \(t=1\), proving nonvacuity in both scopes.

### Native input, arithmetic and resource handling

The entire [new native file](../../computations/programs/Yin_J_A0005/generator_alphabet_probe.py) was inspected.
Its imports reuse the unchanged exact normalizer and only the six-label row constructors for specialization control; their guarded main routines are not invoked.
The fourteen literal labels are distinct and inverse-closed.
The integer construction collects all \(4\cdot14^4=153664\) E occurrences and all 392 H occurrences with the correct starred positions and coefficients.
It checks the complete result against three successive sparse commutators, preserving actual group order and the original starred variable index.
The monomial basis construction gives exactly 7840 and 196 columns.

The restriction to six labels maps bb and BB to the actual letters F and f, discards every monomial involving an omitted variable, and preserves the complete remaining exponent and starred-index data.
The restriction map is injective on the surviving monomial labels, so its dictionary construction loses no summands.
The full-support selfadjoint control is evaluated integrally on every original row, with no numerical tolerance.

Only squares of unstarred variables actually occurring in each H row are targeted.
The proportional-row normalization correctly retains its signed integer scale.
The two-row search compares normalized outside-target coordinates and inside-target coordinates modulo the target direction; whenever it succeeds, the recorded two-row combination is reconstructed exactly.
Its failure is only unresolved short search, not nonmembership.

The complete rational elimination preserves each echelon row's original-row combination, uses distinct normalized leading pivots, and processes every original row before setting its completion flag.
Target reduction preserves the target-equals-combination-plus-remainder invariant.
A zero remainder yields a reconstructed membership certificate.
For a nonzero remainder, reverse pivot substitution produces a rational functional, checked against every original row and the nonzero target pairing.
No nonmember is inferred from a failed short search or resource stop.
The cap exception leaves unfinished target statuses explicit and does not proceed from a partial basis to unsupported nonmembership conclusions.

### Bounded independent native execution

The unchanged program was run with assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/generator_alphabet_probe.py --output mathematics/computations/outputs/Yin_J_A0005/generator_alphabet_probe_independent.json
~~~

The configured certificate-phase caps were 120 seconds and 500000 accounted stored nonzero entries, including combinations.
The independent run reported 85.4389 seconds, conservative nonzero accounting of 307287, and no stop reason.
All 3564 E rows were processed by elimination, its completion flag was true, and every one of the 288 targets was resolved.
These are the observed native accounting and certificate-phase time, not a byte-memory bound or a promise for another machine.
The author's earlier approximately 82.02-second run was not substituted for this independent observation.

The run reproduced 3564 nonzero E rows, 98 nonzero H rows, no monomial E row and rank 3040.
There were 66 members and 222 certified nonmembers, with zero unresolved targets.
Exactly sixty members used one original row and six used the complete rational elimination; no additional two-row short-search certificate was found.
Eighteen H rows had all appearing-variable squares, 48 had at least one, and fifty had none.
This is the selected square test, not all quadratic monomials or the full nonlinear coefficient problem.

### Independent reconstruction of the entire finite evidence

A separate interactive implementation regenerated the triangle rules and used iterative rightmost reduction under the unchanged [C_A0105 theorem](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system).
It reconstructed the complete 153664-occurrence binomial expansion and 392-occurrence H expansion with separate integer dictionaries.
It also expanded all eight uncollected left/right commutator branches for every ordered input, giving 307328 signed occurrences with coefficients plus or minus one.
After normalization and collection, the two independent expansions agreed, and every E and H integer row matched the decoded native output.
All 40810 recorded normalizations were checked with the rightmost reducer.
No polynomial or linear-algebra routine from generator_alphabet_probe.py was imported by that checker.

The independent calculation regenerated both complete monomial bases, verified the full-support control on every row, and checked that no E row was a monomial.
Its six-label specialization matched the previously independently reconstructed six-label integer rows in both E and H, not just their dimensions.
The earlier normal-form and six-label proofs are reused at their exact fixed scopes, not reclassified as new complete word-ball or unique-product runs.

Every native echelon row was reconstructed against the independently collected original rows and checked for its distinct normalized leading pivot.
Every original row was then independently reduced to zero with that basis.
Together these checks certify rank 3040, rather than relying on a reported rank or completion flag.
The checker verified the exact target set from the appearing variables in each independent H row, with no missing or duplicate target.
All 66 successful combinations were summed against the original rows.
Every one of the 222 separating functionals was checked to annihilate all 3564 original rows and to have its recorded nonzero pairing with the actual target.
Thus all completed outcomes have their claimed evidence.
The checking summary is `mathematics/computations/outputs/Yin_J_A0005/generator_alphabet_probe_independent_checks.json`.
Both files are replaceable outputs of this review; the fixed native inputs and explicit identities are the retained reconstruction basis.

### The compact separating obstruction

The independent H expansion confirmed all four terms of \(H_{aE}=z_aw_e-z_cw_g-z_Ew_A+z_Gw_C\).
The relations \(af=G\), \(fc=E\), hence \(Gc=aE\), were checked in the exact normal form, so the two product descriptions refer to the same actual group element.
The coefficient extraction functional in (F4) has precisely the two stated monomials; the independent basis calculation put them in columns 3079 and 3758.
It annihilated every original E row and paired with \(z_E^2H_{aE}\) as \(-1\).
It also agrees exactly with the corresponding two-entry native separator.

The direct group-ring explanation was checked independently of elimination.
Since \(g=e^{-2}\) and \(G=e^2\), only the term with c in the innermost commutator survives in the coefficient of \(z_cz_e^2w_G\); the other positions have an innermost commuting e and \(e^{-2}\).
This gives \(\operatorname{ad}_e^2[c,e^{-2}]\), with no extra multiplicity.
The second monomial gives \(\operatorname{ad}_{e^{-1}}^2[c,e^2]\).
The four terms displayed for each expression have the stated signs and coefficients, and cancel pairwise in their sum.
This proves annihilation at every output group element directly.
The target's second selected monomial has coefficient \(-1\), while the first is absent.
Thus this is a genuine row-space obstruction, not a coefficient assignment or a counterexample to commutation or A0002.
The four aE square targets were all independently verified nonmembers, with separator sizes six, 21, two and two in the stated variable order.

### All positive rows and their pairings

The complete eighteen-row positive table was compared with the independently reconstructed H polynomials and the exact list of fully covered rows.
Every displayed polynomial and every all-needed-square status matched.
The check also verified exactly the negative partners among these eighteen, including the absence of such a partner where the table says None.
The nine inverse group-word pairs were checked by normal form as well.

Before the genuine-adjoint specialization, the pairs \((AF,fa)\), \((FG,gf)\) and \((GA,ag)\) are not exact negative polynomial pairs.
After specialization, \([D_z,D_z^*]\) is selfadjoint, so inverse coefficients are complex conjugates, with the sign stated in the candidate.
The zero-coefficient-safe argument applies individually to a fully covered row: if any appearing z coefficient is nonzero its square can be cancelled, and otherwise the H polynomial is itself zero.
It forces these eighteen polynomials to vanish under E=0, but does not by itself establish vanishing of the other eighty H rows.
The additional thirty partially covered rows and fifty uncovered rows retain precisely their individual certificate scopes.
The new genuine-adjoint theorem uses its six selected rows and the separate grading/trace proof to go further.

### Conclusion and limits

The entire statement and argument are supported at their actual mathematical and computational scopes.
The nonzero c and C hypotheses are sufficient for the new genuine-adjoint normality result with all other coefficients allowed to vanish; they were not replaced by a full-support assumption.
The independent-variable square-certificate failure remains valid, and supplies no independent-second-vector commutation theorem or counterexample.
The cases with c or C coefficient zero, other quadratic multipliers, nonlinear solving, enlarged supports and arbitrary finite annihilators are not decided here.
No old large default verifier or unrelated probe was run, and the new bounded computation required no prior output file.
This review makes no separate strategy or Task-completion adoption and is not formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0095_v6.md#statement) | Genuine-adjoint theorem under exactly nonzero c/C, arbitrary remaining coefficients, nonempty controls and complete square-test conclusions. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0095_v6.md#argument) | Whole argument, six coefficient identities, grading and both trace identities, all finite evidence, compact obstruction, eighteen positive rows and limits. |
| [Whole finding](#whole-finding) | [Six analytical inputs](../../claims/Yin_C_A0095_v6.md#six-retained-coefficient-identities) | Complete H formulas and single-original-row identities verified against independently reconstructed original rows, with exact genuine-adjoint coefficient deductions. |
| [Whole finding](#whole-finding) | [Complete square computation](../../claims/Yin_C_A0095_v6.md#complete-square-certificate-computation) | All 288 selected target outcomes, compact separator, fully covered rows, controls and observed resource distinction. |
| [Whole finding](#whole-finding) | [Native alphabet probe](../../computations/programs/Yin_J_A0005/generator_alphabet_probe.py) | Complete implementation inspection and separate-output capped run; independently verified original rows, rank, memberships, nonmemberships and all explicit extracted evidence. |
| [Whole finding](#whole-finding) | [Alphabet README](../../computations/programs/Yin_J_A0005/readme.md#complete-triangle-generator-alphabet) | Exact input, controls, output encoding, configured certificate-phase limits and completed versus unfinished status interpretation. |
| [Whole finding](#whole-finding) | [Normalizer implementation](../../computations/programs/Yin_J_A0005/verify.py) | Unchanged inverse and normal-form interface only; all currently used normalizations were independently checked, while older large default tests were not run. |
| [Whole finding](#whole-finding) | [Six-label control implementation](../../computations/programs/Yin_J_A0005/normality_symmetric_probe.py) | Only the unchanged direct H/E constructors used in the exact specialization control, not a new full multiplier search. |
| [Whole finding](#whole-finding) | [Earlier independent six-label reconstruction](Yin_R_A0271_v1.md#whole-finding) | Reused exact original six-label integer rows and their actual normal-form interpretation for the specialization comparison. |
| [Whole finding](#whole-finding) | [Actual group normal forms](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) | Established rule validity, termination and confluence supporting all fixed-alphabet word equalities. |
| [Whole finding](#whole-finding) | [Type homomorphism](../../claims/Yin_C_A0108_v1.md#statement) | Only the actual type map sending every positive triangle generator to one modulo three; no division-algebra or global torsion conclusion is substituted for the grading proof. |
