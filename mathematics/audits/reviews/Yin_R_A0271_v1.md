---
author: Yin
---
# Symmetric six-label normality certificates: independent review

## Whole finding

At 2026-12-01T20:52 UTC, an agent outside the development of C_A0095_v4 and normality_symmetric_probe.py independently reviewed the complete [statement](../../claims/Yin_C_A0095_v4.md#statement), [argument](../../claims/Yin_C_A0095_v4.md#argument), fixed native program and its J documentation for Yin.
No D5, development messages or candidate assessment were consulted before forming the findings.
The exact C_A0105 presentation and normal-form interface were reused at their previously inspected scope.
The reviewer performed a complete bounded native run and independently reconstructed the coefficient arithmetic, all sixteen short certificates and all 336 multiplier outcomes.

The full-support normality implication is established, and its premise is nonempty.
No blocking mathematical error was found.
The sufficient criterion requires one successful quadratic multiplier for each nonzero H coefficient; the 176 individual nonmembers do not defeat that criterion and are not nonnormal genuine-adjoint solutions.
The result remains confined to the stated six labels, nonzero complex coefficients and usual adjoint.

### Exact support, adjoint and the sufficient implication

The six labels have the distinct actual normal forms \(a,A,b,B,F,f\), with \(F=b^2\) and \(f=b^{-2}\) following from \(bbf=1\).
Their inverse pairs are therefore exactly those used by the program, and the support is closed under inversion.
The polynomial variables \(z_g,w_g\) commute, but the group words keep their order and are normalized in the actual group.
At specialization, \(z_g=c_g\) and \(w_g=\overline{c_g}\) implement the genuine complex group-algebra adjoint; no additional independent choice of w is made.

The [C_A0095_v2 criterion](../../claims/Yin_C_A0095_v2.md#a-finite-certificate-without-characters) applies directly.
An identity \(m_hH_h=\sum_g q_gE_g\), with rational constants \(q_g\) and a degree-two monomial \(m_h\) in the z variables, gives zero on the right whenever the triple relation holds.
Every selected \(m_h(c)\) is nonzero on the exact full support, so division gives \(H_h(c,\bar c)=0\).
Checking this for every nonzero H row proves normality because all remaining H rows are identically zero.
No universal success of all candidate multipliers is needed.
The factors \(1/3\) in the table are legitimate over \(\mathbb C\), and the proof is not asserted in characteristic three.

The control \((1,1,2,2,3,3)\) assigns equal real coefficients to the three inverse pairs and has all six entries nonzero.
Thus its group-algebra element is selfadjoint with exactly the specified support, and H and E both vanish.
The independently reconstructed polynomial rows also evaluate to zero on it.
The premise is consequently nonempty, unlike the excluded five-label full-support candidate.
A nonzero single-monomial E row could not vanish at this control, so the absence of such a row is consistent with, and also forced by, this control.

### Complete coefficient construction and H rows

The four-term expansion of \(\operatorname{ad}_{D_z}^3(D_w^\dagger)\) has signs and multiplicities \(1,-3,3,-1\) in the displayed order.
Equivalently, the coefficients for a starred factor placed after zero, one, two or three unstarred factors are \(-1,3,-3,1\).
The complete enumeration is \(4\cdot6^4=5184\) occurrences, while H has \(2\cdot6^2=72\).
Repeated coefficient monomials must be collected without permuting the group factors; the implementation does this with exponent tuples and a retained starred index.
The monomial basis sizes are \(6\binom83=336\) and \(6^2=36\), respectively.

The native direct construction and its three successive sparse commutators were inspected in full.
The latter starts with \(D_w^\dagger\), multiplies on the left and right by every label with opposite signs, and adds one unstarred exponent at each step.
Its normalization of intermediate group words is justified by the exact normal form.
Equality is checked for the complete integer dictionaries, including every coefficient and zero cancellation.
The basis generation, sorted group-row serialization and original-row indices used in rational combinations are consistent.

The separate reconstruction below confirmed all 368 nonzero E rows and all sixteen nonzero H rows.
It also checked the eight displayed pairs of H polynomials and their negative partners directly, with the original variable indexing.
Those sixteen group words exhaust H; no omitted nonzero coefficient is assumed away.

### Native rational row-space implementation

The new program's rational operations use Fraction throughout the elimination, combination tracking, reconstruction and separating functionals.
There is no floating-point tolerance or modular inference.
Each echelon row is normalized at its smallest nonzero column and expressed as a rational combination of the original integer rows.
The subtraction operations update that combination with the same scalar, preserving the reconstruction invariant.
Distinct leading pivot columns make the nonzero echelon rows independent.
Every original row is subsequently reduced to zero, with its combination reconstructed, so the echelon system spans the full E row space.

Multiplication of an H monomial by a fixed \(z_rz_s\) is injective on its exponent-and-star-index label, so the target dictionary does not lose contributions through a key collision.
Reducing targets in increasing pivot order gives the exact decomposition into an original-row combination and a remainder with no pivot coordinates.
A zero remainder yields a membership certificate, which is independently summed against the original rows in the native checks.
For a nonzero remainder, the chosen free coordinate and reverse pivot substitution construct a linear functional annihilating the complete row space.
Its pairing with the target is exactly the selected nonzero remainder coordinate.
The program explicitly verifies both properties against every original row, so these are valid individual nonmembership certificates.
They are linear functionals on the monomial coefficient space, not coefficient evaluations or solutions of the original polynomial equations.

All 21 unordered degree-two monomials, including squares, are tested for each of the sixteen H rows.
The coverage is therefore exactly 336 questions.
The selection of one short successful certificate per H row is made only after this complete test and does not change the sufficient quantifier.

### Native run and independent full reconstruction

The native program was run with assertions enabled and a separate output:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/normality_symmetric_probe.py --output mathematics/computations/outputs/Yin_J_A0005/normality_symmetric_probe_independent.json
~~~

It reproduced 368 E rows, sixteen H rows, no monomial E row, 2110 recorded normalizations, rank 112, 160 memberships, 176 nonmembers and no uncovered H coefficient.
The output was generated independently of the author's default output and did not overwrite it.
The verifier's guarded main routine, older large unique-product tests and unrelated probes were not run.
Only its established inverse and normal-form functions are imported by the native probe.

For an independent reconstruction, the reviewer regenerated the 98 rules from the fixed seven triangles and used iterative rightmost reduction rather than the native leftmost recursion.
The termination, validity and complete critical-pair proof retain the exact [C_A0105 scope](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system), including the previously performed independent overlap checks recorded in [R_A0269](Yin_R_A0269_v1.md#whole-finding).
All 2110 normalizations used by the current native program were checked against this rightmost reducer.
The independent calculation imported no polynomial, matrix or elimination routine from the symmetric probe.

It reconstructed all 5184 binomial E occurrences and all 72 H occurrences with separate integer dictionaries.
It also retained all eight uncollected left/right branches for each of the \(6^4\) ordered inputs, giving 10368 signed commutator occurrences with coefficients \(\pm1\), and normalized only at the end of each branch.
After collection, that reconstruction agreed with the independently built four-term expansion.
The entire E and H dictionaries then matched the decoded native integer rows, and the separately generated monomial bases matched the complete encoded bases.

A separate rational elimination used largest pivot columns, the opposite ordering from the native algorithm, and again gave rank 112.
It independently determined membership for every one of the 336 targets, with no duplicate or missing H-row/multiplier pair.
All classifications agreed: 160 members and 176 nonmembers.
Every successful native combination was summed against the independently collected original rows and checked equal to its full target.
Each of the 176 separating functionals was checked to annihilate all 368 independently collected E rows and to pair nontrivially with its target, with the recorded rational value.
The native echelon rows and their original-row combinations were also reconstructed independently.
These checks validate both sides of the reported membership count, not only the successful cases.

The checking summary was written to `mathematics/computations/outputs/Yin_J_A0005/normality_symmetric_probe_independent_checks.json`.
The two generated files are replaceable outputs of this inspection, not separate formal input declarations.
The fixed native generator, explicit finite inputs and retained coefficient identities provide the reconstruction basis.

### All sixteen short certificates

Every entry of the [sixteen-certificate table](../../claims/Yin_C_A0095_v4.md#sixteen-exact-linear-certificates) was checked directly as an equality of complete coefficient vectors against the independently collected E and H polynomials.
The check included the multiplier variable, the actual output word, the sign, the rational coefficient and all coefficient columns, not just row-space membership.
The selected native certificates also matched that table exactly.

The representative positive identities use the eight E rows
\[
 E_{AAAF},\ E_{BAAA},\ E_{aaC},\ E_{aaG},\
 E_{aaaB},\ E_{aaaF},\ E_{bAAA},\ E_{cffB}.
\]
The corresponding multipliers and coefficients are exactly those displayed: \(z_A^2\), \(z_a^2\), or \(z_f^2\), with the factor \(1/3\) on the C row and its negative on the ab row.
The eight negative-partner identities were checked as well; they do not depend on an inferred adjoint symmetry of the independent z and w variables.
For example, the independent rows gave
\[
 E_{AAAF}=z_A^3w_f-z_A^2z_Fw_a,
 \qquad E_{aaC}=3z_a^2z_bw_A-3z_a^3w_B,
\]
as stated.
Thus all sixteen nonzero H coefficients have their required successful multipliers.

After genuine-adjoint specialization, vanishing of every E row forces vanishing of each selected multiplier times H.
The exact full-support assumption permits division by each multiplier, proving all sixteen H coefficients zero and hence \([D,D^*]=0\).
The successful criterion is nonvacuous by the selfadjoint control.
The independent control evaluation found every E and H row zero, with all six coefficients nonzero and no monomial E row.

### Scope and remaining limits

The complete proof and program support the stated normality implication on this exact support.
The 176 failed multiplier questions concern only those individual linear certificates and do not imply a nonnormal solution or failure of the overall sufficient criterion.
No coefficient face, nonlinear or Groebner problem, enlarged support, arbitrary finite annihilator or general domain conjecture was decided.
The proof requires the genuine complex adjoint and nonzero coefficients when dividing by the selected monomials.
The older five-label and flag computations retain their previous scopes and were not altered or used as substitute evidence.
This review establishes the assigned mathematical unit and its full finite computation, without making a strategy or Task-completion adoption.
It is exact algebraic and computational checking, not formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0095_v4.md#statement) | Exact full-support normality implication, genuine-adjoint scope, nonempty premise and conclusion limits. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0095_v4.md#argument) | Whole argument: actual row collection, all sixteen short identities, specialization, complete multiplier test, control and stopping boundary. |
| [Whole finding](#whole-finding) | [Certificate table](../../claims/Yin_C_A0095_v4.md#sixteen-exact-linear-certificates) | All sixteen identities checked directly against independently reconstructed complete integer rows, including signs and factors one third. |
| [Whole finding](#whole-finding) | [Native symmetric probe](../../computations/programs/Yin_J_A0005/normality_symmetric_probe.py) | Complete implementation and bounded rerun, rational echelon, all 336 outcomes, all success and separator witnesses, control and native selected certificates. |
| [Whole finding](#whole-finding) | [Probe documentation](../../computations/programs/Yin_J_A0005/readme.md#separate-symmetric-six-label-normality-probe) | Exact six-label input, coefficient basis, reproduction command, encoding, full reported counts and limitations. |
| [Whole finding](#whole-finding) | [Normalizer implementation](../../computations/programs/Yin_J_A0005/verify.py) | Existing inverse and normal-form interface and guarded main boundary; current used normalizations were independently checked, while older large default tests were not run. |
| [Whole finding](#whole-finding) | [Presentation identification](../../claims/Yin_C_A0105_v2.md#identifying-the-seven-triangle-presentation) | Exact actual-group correspondence and the identification of bb and BB with F and f. |
| [Whole finding](#whole-finding) | [Normal-form theorem](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) | Validity, termination and confluence of the retained actual-word equality test, reused at its established exact scope. |
| [Whole finding](#whole-finding) | [Earlier normalizer inspection](Yin_R_A0269_v1.md#whole-finding) | Only the earlier independent regeneration and complete overlap verification for the unchanged normalizer and its fixed presentation scope. |
| [Whole finding](#whole-finding) | [Sufficient certificate criterion](../../claims/Yin_C_A0095_v2.md#a-finite-certificate-without-characters) | One successful quadratic monomial per nonzero H row, full-support division and genuine-adjoint specialization; failure of individual multipliers remains inconclusive. |
