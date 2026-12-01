---
author: Yin
---

# Independent review of the fixed-order arbitrary-lift class

Review performed at 2026-12-01T23:06 UTC for Yin.
The target is the complete [Statement](../../claims/Yin_C_A0170_v3.md#statement) and [Argument](../../claims/Yin_C_A0170_v3.md#argument), the new classifier and fixed order input, the unchanged base certificate and imported helper interface, and the specified J README section.
The reviewer did not participate in developing the new predicate, selecting its order, the author-side classification run, or constructing the arbitrary-lift proof.
No draft or proof-generation discussion was read.
The fixed mathematics and native inputs were checked and initial findings formed before reading the candidate assessment.
This reviewer had independently checked v2 and recorded its all-s matching fact in [R284](Yin_R_A0284_v1.md#whole-argument-and-native-certificate).
That unchanged base fact and the exact v2 deformation interfaces are reused; the new classification and wider coefficient/support range are checked below rather than inherited from that review.

## Whole fixed classification and arbitrary-lift argument

The exact allowed class for the stated fixed predicate is \(I,\bar b,\bar a,\bar t\).
The full regular-rank and Schur-unit conclusions hold for every specified finite sum of arbitrary original lifts, with \(\beta,\kappa\ne0\).
The special case permits arbitrary \(\alpha,\gamma\), including zero.
The complete new argument and its native computation have been independently checked.
No correction or unresolved applicability issue was found at this scope.
Failure of the fixed predicate remains a failure of this sufficient certificate, with no conclusion that an original operator has a kernel.

### Exact predicate and zero entries

The phase, quotient indexing, cosets and weights are the unchanged v2 construction.
For a source column x and row dx, conjugation by W gives the quotient of the column and row phases, with exactly the signs in (1).
The exponent difference is integral and the root exponent is interpreted modulo 514.

A scalar factor in (1) is identically zero exactly when its Laurent exponent is zero and its root exponent is zero modulo 514.
Such a position must be discarded before assigning a leading degree.
For any remaining position its degree at infinity is the maximum of zero and the exponent difference.
When that difference is zero the combined coefficient is nonzero; otherwise the leading coefficient is a nonzero constant or root multiple.
Thus (2) is the correct gauged degree, without floating-point phase arithmetic.

Nonpositive gauged degree makes both Laurent monomials nonpositive powers of zeta and hence polynomial powers of z equal to zeta inverse.
A zero gauged degree contributes to the constant term.
After ordering a column by the row matched to it, the strict comparison of positions in (3) means exactly that this constant entry is above the selected diagonal.
The predicate deliberately rules out both diagonal and lower additions.
Negative gauged degree contributes no constant term.
It makes no requirement at an identically zero position.

### Native program, fixed inputs and complete enumeration

The full classifier source, fixed order JSON and current base JSON were read.
The classifier imports only the exact binary multiplication, binary invertibility, identity and shear helpers from the previously inspected verifier.
Importing that module does not run its main verification routine or invoke the search.
The helper definitions were reread at this interface.

The base reference is fixed to trial1.json.
The classifier reconstructs all binary invertible matrices in the declared order, the K-cosets, character phases, and matching inverse.
It checks that the fixed row order is a permutation, that every matched entry has label s, and that all original supported inequalities and matched equalities hold.
All 305 original tight entries are checked against the fixed order.
The program never modifies the order or dual potentials and uses no assignment solver.

The reviewer independently ran:

    python -B mathematics/computations/programs/Yin_J_A0012/classify_upper.py --seconds 120 --order-input mathematics/computations/programs/Yin_J_A0012/inputs/upper_order.json --output mathematics/computations/outputs/Yin_J_A0012/independent-c170-v3-upper-label-class.json

The run completed all 168 labels, with four allowed labels and two zero corners.
The observed command completed in less than one second, within the requested 120 seconds.
The deadline is cooperative and checked between quotient labels.
Setup, the current label's finite inner loop and report writing are not forcibly interrupted by an external watchdog.
The code rejects requested budgets above 120 seconds and reports an incomplete enumeration with a failing exit status when a deadline check interrupts the label loop.
This current completed run is distinct from the author's earlier reported run.

A separate interactive reconstruction imported neither J program.
It enumerated the group by determinant parity, reconstructed the K-cosets and phases, checked the fixed weights and representative indices, and evaluated every source position for every quotient label.
It compared every field of all 168 generated records with its own calculation, including each exclusion's first witness, violation count and reason.
All 164 excluded labels had valid concrete witnesses.
Of their first witnesses, 58 have positive gauged degree and 106 have a tight entry that is not strictly upper.
These counts concern first witnesses, not the number of all violating positions.

The exact named results are:

| Label | Fixed index | Nonzero positions | Tight positions | Violations |
| --- | ---: | ---: | ---: | ---: |
| I | 76 | 0 | 0 | 0 |
| b bar | 124 | 0 | 0 | 0 |
| a bar | 100 | 168 | 55 | 0 |
| t bar | 77 | 168 | 82 | 0 |
| s bar | 88 | 168 | 168 | 168 |

The allowed indices in enumeration order are 76, 77, 100 and 124.
The zero-corner indices are exactly 76 and 124.
All remaining 163 labels besides s are also excluded.
The complete output and independent reconstruction establish exact exclusion, rather than relying merely on the classifier's assertions that the four named labels pass.
This is a finite exhaustive check of this predicate and order only.
No alternative order, potentials, prime, or support cancellation was searched.

### Residue fibers and arbitrary original lifts

The kernel of reduction modulo two inside V is exactly Gamma(6).
Indeed membership imposes both entrywise congruences to the identity modulo two and modulo three, which are equivalent to the congruence modulo six.
This is a normal subgroup.
The inverse image of the four allowed quotient labels is therefore exactly the four cosets in (5).

The image of s is excluded and distinct from those four labels.
Consequently no term of X can cancel the specified original s term.
Each original lift h contributes its own regular group factor tensored with the quotient corner for its residue.
If the residue is I or b bar, that finite block is identically zero for every unit phase.
The original h need not be the identity or b, and no such equality is used.

For residues a bar and t bar the gauged scalar corner is polynomial with strictly upper constant term by the verified predicate.
Multiplication by any original group translation and complex coefficient changes the entry's coefficient, not its position or exponent.
Several lifts may occupy the same position.
Their finite sum can change or cancel that strictly upper coefficient but cannot introduce a lower or diagonal constant entry.
The same reasoning applies to every finite X in the four residue fibers.

All 168 base matched entries have original label s and nonzero leading scalars.
The unchanged base inequalities and order make its full constant matrix upper triangular.
Scaling by nonzero beta preserves every diagonal unit, while X has no diagonal constant contribution.
Thus the combined endpoint is a unit already in \(M_{168}(\mathbb CG)\).
Diagonal normalization and the finite inverse of a strictly upper triangular remainder are valid over this noncommutative ring.
No finite-quotient scalar rank is used to infer original regular rank.

Finite support is enough for the subsequent comparison.
Every original group translation is bounded, so finitely many complex coefficients give bounded coefficients of the polynomial matrix, regardless of word lengths or magnitudes.
For each fixed beta and X the accepted polynomial-rank interface therefore gives full first-corner rank outside a countable exceptional set of phases.
The phase is chosen after these data.
There is no assertion of a single phase working for the uncountable collection of all inputs.

### Return to the original Schur matrix

Only the unchanged actual group, finite unitary representation, known unit p, polynomial comparison and two-corner mechanism of v2 are reused.
The old v2 all-nonzero-coefficient conclusion is not itself invoked for the new inputs.

At the selected good phase, write Hf for the new full first corner and Aj for the original a corner in vertex j.
The same elementary row and column additions give first-vertex corner
\[
 \begin{pmatrix}A_1&-H_f\\0&-H_f\end{pmatrix}
\]
and second-vertex corner
\[
 \begin{pmatrix}A_2&0\\-\kappa A_2&-\kappa A_2\end{pmatrix}.
\]
Both have unnormalized rank 336.
Every term of \(L_2(b)\) has zero off-diagonal corner, including negative powers, because the two weight spaces reduce the cyclic edge representation.

The separate bending parameter gives genuine representations of the original amalgam for all unit values.
The regular twist has trace factor 336, and the two-corner inequality gives rank two for the original matrix.
Elimination at the unchanged actual unit p leaves precisely the Schur expression in (7), in its stated order and with its stated sign.
Full scalar regular rank makes this an actual affiliated unit.
No division property, universal-localization identification or Tor vanishing for the unknown closures enters this deduction.

### Zero coefficients and the exact scope

The residue of every integer power of b is I or b bar, including negative powers.
Hence every finite \(L_1(b)\) is allowed inside X.
The residues of a and t are in the strictly upper class, so their coefficients may be arbitrary and either term may be absent.
This proves the stated alpha and gamma zero cases while beta and kappa remain nonzero.

The argument permits arbitrary original lifts, not just the four displayed representatives.
It also permits arbitrary finite complex combinations within each allowed fiber, including cancellations among them.
It does not classify the supports of all full-rank original inputs.
An excluded label, a nonpassing order or a positive gauged degree is not an original kernel witness.
The possibility of another sufficient certificate or specially cancelling coefficients remains outside this review.

The accepted v2 decision is used only at its explicitly declared unchanged interface, with the prior review limits intact.
The new fixed classification, zero-corner treatment, arbitrary-lift summation, coefficient quantifiers and all steps transferring the resulting corner to the stated matrix were checked here.
No new group-integrality coverage or completion of A0001 is asserted.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole fixed classification and arbitrary-lift argument](#whole-fixed-classification-and-arbitrary-lift-argument) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole fixed classification and arbitrary-lift argument](#whole-fixed-classification-and-arbitrary-lift-argument) | [Statement](../../claims/Yin_C_A0170_v3.md#statement) | Entire fixed-predicate classification and actual mixed Schur rank/unit theorem for arbitrary finite lifts in the four residue fibers, including zero alpha or gamma and all stated quantifiers. |
| [Whole fixed classification and arbitrary-lift argument](#whole-fixed-classification-and-arbitrary-lift-argument) | [Argument](../../claims/Yin_C_A0170_v3.md#argument) | Whole exact predicate, 168-label enumeration, zero-corner cases, preserved diagonal, arbitrary sums of original lifts, phase quantifiers, two corners, Schur elimination and limitations. |
| [Whole fixed classification and arbitrary-lift argument](#whole-fixed-classification-and-arbitrary-lift-argument) | [Accepted original-corner decision](../../claims/Yin_C_A0170_v2.md#decision-reviewed-three-translation-corner) | Exact declared dependency: unchanged actual group and phase setup, base certificate, unit p and accepted polynomial-rank/two-corner interfaces only; no inherited arbitrary-lift or zero-coefficient conclusion. |
| [Whole fixed classification and arbitrary-lift argument](#whole-fixed-classification-and-arbitrary-lift-argument) | [Original phase representation](../../claims/Yin_C_A0170_v2.md#the-exact-fixed-representation) | Unchanged quotient, K character, graph spaces, original group factors, Ba unit and Bb zero, with the previous independent review scope retained. |
| [Whole fixed classification and arbitrary-lift argument](#whole-fixed-classification-and-arbitrary-lift-argument) | [Original mixed-matrix interface](../../claims/Yin_C_A0170_v2.md#returning-to-the-original-mixed-schur-matrix) | Known p, separate genuine amalgam bending, trace factor 336, two triangular corners and Schur factor order; application to the new Hf checked here. |
| [Whole fixed classification and arbitrary-lift argument](#whole-fixed-classification-and-arbitrary-lift-argument) | [New native classifier](../../computations/programs/Yin_J_A0012/classify_upper.py) | Entire source and independent completed execution; fixed predicate, all 168 records, all 164 excluded first witnesses, zero cases and cooperative deadline checked. |
| [Whole fixed classification and arbitrary-lift argument](#whole-fixed-classification-and-arbitrary-lift-argument) | [Fixed row order](../../computations/programs/Yin_J_A0012/inputs/upper_order.json) | Exact selected permutation, matching-induced column order, fixed base reference, and validity for all original tight entries; no optimization over orders. |
| [Whole fixed classification and arbitrary-lift argument](#whole-fixed-classification-and-arbitrary-lift-argument) | [Unchanged base certificate](../../computations/programs/Yin_J_A0012/inputs/trial1.json) | Exact phases, cosets, weights, matching and potentials, with all-s diagonal and original labels; previously reviewed facts reused and current classification interfaces rechecked. |
| [Whole fixed classification and arbitrary-lift argument](#whole-fixed-classification-and-arbitrary-lift-argument) | [Imported exact helpers](../../computations/programs/Yin_J_A0012/verify.py) | Binary multiplication, invertibility, identity and shear helpers imported by the classifier; their actual definitions and absence of main execution on import rechecked. |
| [Whole fixed classification and arbitrary-lift argument](#whole-fixed-classification-and-arbitrary-lift-argument) | [Fixed-order README scope](../../computations/programs/Yin_J_A0012/readme.md#fixed-order-arbitrary-lift-class) | New program's inputs, reproduction, exact finite results, arbitrary-lift use and sufficient-predicate limitation; this review supplies its own execution evidence. |
