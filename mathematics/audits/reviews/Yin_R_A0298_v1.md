---
author: Yin
---
# Full cyclic Laurent normality: independent proof and projection review

## Whole finding

At 2026-12-02T05:52 UTC, an agent outside the development of C_A0095_v10 and cyclic_projected_degree_bounds.py independently reviewed the complete fixed statement, argument, all declared inputs, new native source, reproduction documentation and actual generated input for Yin.
No D28, development discussion or proposing-agent explanation was read.
The mathematical judgment was formed before consulting the candidate assessment.
Earlier independent findings on C95 v8/v9 and C374 v1/v3 were reused only at their exact unchanged interfaces.
The new coordinate selection, exact finite and affine bounds, four-factor projection, both degree comparisons and passage to every finite Laurent polynomial were checked here.

The entire stated implication is proved: for every finite complex cyclic Laurent polynomial P and every complex combination W of the twelve transverse letters, the genuine-adjoint equation \(\operatorname{ad}_{P+W}^3((P+W)^*)=0\) implies normality.
For M at least two and nonzero W, the stronger conclusion \(W^*=\eta W\), \(|\eta|=1\), and \(\eta P-P^\#\in\mathbb C\) is also supported.
No blocking mathematical or implementation error was found.
The low-degree input supplies normality only, and the proof does not extend the stronger scalar conclusion to it.
The result remains restricted to this Laurent family and does not settle arbitrary group support, finite annihilators or the all-group domain contract.

### Exact component coordinates and accepted inputs

The accepted C374 v1 theorem gives six distinct actual double cosets and injective coordinates \(c^itc^j\).
Their complex spans are free Laurent bimodules, and both a component and its complement are preserved by external cyclic translations.
Thus the coefficient projections commute with external Laurent multipliers.
The complete six-row table for W and W* agrees with the actual inverse-letter identities and genuine conjugation of the twelve coefficients.
For t in Y={a,f,g}, both coefficients are independent of x; for t in X={b,d,e}, both are independent of y.
Using x in the first case and y in the second therefore gives directional degree zero to every nonzero w or v component.
This is the new coordinate choice, rather than a consequence automatically supplied by the earlier one-coordinate argument.

The two-factor table is used with its exact signed conversion and all-integer cutoff.
The three-factor input is the accepted complete corrected C374 v3 classification, including all 216 signed infinite families and its finite target coordinates.
The first-placement family target \((i,t,n+\beta)\) inverts, with parameter changed to minus n, to \((n+l_t-\beta,t_0,r_t-i)\).
This verifies the order, sign and inverse-representative shifts in the opposite placement.
The finite parameter-zero entries are combined with the zero-parameter members of the infinite families before treating fixed triples.
No infinite family is dropped from the degree estimates.

All finite coordinate extrema and all four exact affine-offset sets displayed in the Claim were reconstructed for every individual representative, not merely after combining the three representatives in a component class.
In the selected coordinate, the exact fixed two-, three- and four-letter intervals are [-1,1], [-2,2] and [-3,3] in every component.
Internal two-factor returns have absolute selected coordinate at most two.
The finite three-factor returns have bound three, while an infinite family has selected coordinate zero or n plus an offset of absolute value at most one.
Some unselected coordinates have larger offsets, including two or four in the displayed tables; they are not incorrectly substituted into the selected-coordinate estimates.

The four-factor target universe is justified by the already proved coordinate argument of C95 v9, specifically its equation (4), not by that Claim's degree-nine normality conclusion.
Converting four signed letters into a positive word gives length between four and eight.
The polynomial norm and nonnegative entry orders then put both transverse target coordinates in [-7,7].
This applies to the full converted word, including its external cyclic letters.
Together with the accepted free-coordinate theorem and complete normalizer, it makes the 1350 distinct target labels exhaustive for every four-letter transverse return.
No observed word-search cutoff is promoted to a theorem.

### Full native inspection and independent reconstruction

The entire new source was inspected: literal alphabet, signed two-factor conversion, both inverse transformations, finite/infinite merger, proved target universe, all four-letter words, commuting scalar monomial collection, coefficient cross-check, extrema, resource checks and serialization.
The E4 cross-check calls only the accepted mixed-face direct construction, whose interface was inspected at its previously reviewed scope.
It does not run that older program's elimination search.
The full commutator array is checked even though the degree argument only needs its support bound.
The cooperative cap is checked during the bounded enumerations and before publishing a completed result.
The source does not silently regenerate a missing E3 prerequisite.

The actual input was the independent complete corrected E3 output already produced and checked in R296:
`mathematics/computations/outputs/Yin_J_A0005/cyclic_e3_exact_entry_resolution_repair_independent.json`.
It has complete_exact_resolution status and the corrected all-parameter provenance recorded by that finding together with R295's verified scope.
Its complete signed finite and affine tables, not a sampled parameter list, were used here.
No old E3 or unrelated native program was rerun merely to reuse this input.

The new native execution was:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_projected_degree_bounds.py --seconds 120 --input mathematics/computations/outputs/Yin_J_A0005/cyclic_e3_exact_entry_resolution_repair_independent.json --output mathematics/computations/outputs/Yin_J_A0005/cyclic_projected_degree_bounds_independent.json
~~~

With assertions enabled and the 120-second cooperative limit, it completed in 0.1731744 seconds with status complete_exact_projection.
Its output retained every declared finite object and affine family.
These are this review's observations, not the author's execution or an independent acceptance inferred from its assertions.

A separate interactive checker regenerated the 98 triangle rules and normalized by iterative rightmost reduction, reusing the accepted termination and confluence theorem at its actual scope.
It imported no new native or helper calculation code.
It reconstructed the 1350 target labels, checked their distinctness, and normalized all 20736 four-letter inputs.
All 4632 returning words and their exact target coordinates matched the native array.
It also independently checked all 720 signed two-factor input cases and obtained precisely the 144 recorded returns.
The transverse box used there contains the previously proved bound six; cyclic comparison exponents were bounded by the positive-conversion norm and external shifts, not by an unexplained search limit.

The two complete 996-entry finite three-factor tables and both 216-family affine tables were checked against the accepted actual input and independently inverted coordinates.
Every finite opposite-placement word was checked in the actual group.
Independent normalization of all 1728 fixed triples recovered all 690 recorded returns, including the infinite-family contributions.
All output extrema and selected-coordinate bounds matched these reconstructed data.
For each representative, the exact affine-offset sets matched the corresponding Cartesian products displayed in the fixed argument.
Their all-integer scope comes from the accepted classification and exact inversion identities, not from finite parameter tests.

For the coefficient array, the independent checker expanded three nested commutators into eight left/right branches for every ordered index quadruple.
This gives 165888 signed occurrences, of which 37056 project to the six components.
It then collected the commuting triple of unstarred indices and the conjugate index with integer arithmetic.
Every resulting coefficient matched the native four-term binomial construction: 186 nonzero group-label rows and 4878 nonzero monomial entries.
The native four-term counts are 82944 raw and 18528 projected occurrences; the latter also equals four times the number of returning words, as each insertion position parametrizes the entire inverse-closed four-letter alphabet.
The signs -1,3,-3,1 at the four starred positions, use of the inverse starred letter, and zero-row removal were checked.
The full raw-word and collected-coefficient coordinate extrema agree exactly, including their attainment in every component.

The separate checking summary is `mathematics/computations/outputs/Yin_J_A0005/cyclic_projected_degree_bounds_independent_checks.json`.
The new output and checking summary are replaceable evidence of these runs; the bound native source and accepted input generators provide the reproduction basis.
The old mixed-face direct array is a checked cross-control, not an unproved premise for the separate eight-branch reconstruction.

### First degree comparison, with every factor placement retained

The decomposition into E1,E2,E3,E4 follows by expanding the two remaining adjoint actions after \([D,D^*]=H_1+H_2\).
The ordered mixed operators and both signs in H1 are correct.
These counts concern uncollected transverse factors, not a group-algebra grading.
All four projected contributions remain in the equation.

In E2, both external Laurent factors contribute at most 2M to the selected coordinate and leave the fixed two-letter bound one.
With one internal factor, its complete returning coefficients are extracted using the two-factor cutoff before the external factor contributes at most M, giving M+2.
With both factors internal, their full product is formed first, giving the returning-coordinate bound two.
This includes P squared and P times P sharp: contributions from distant original exponents that sum to a small internal index are retained.
No truncation of the original Laurent coefficients is assumed.

In E3, an external factor contributes at most M and leaves the fixed triple bound two.
An internal finite return has bound three, while every internal infinite family gives at most M+1 in either direction of the selected coordinate.
The latter estimate uses the complete affine family with its actual signed parameter; no canonical-to-signed shift is omitted or counted twice.
E4 has selected degree at most three by the complete four-factor projection.
For M at least two, these give exactly the bounds 2M+1, M+2 and three in the argument.

Choose a direction epsilon with \(P_{\varepsilon M}\ne0\) and work, in each component, over the rational function field in the other Laurent variable.
Nonzero Laurent products have additive directional degrees there.
This uses a proved free component and an ordinary commutative Laurent domain, not an assumed domain property of the whole group algebra.
Since \(\deg_\varepsilon\Delta P=M\), the full equation forces every nonzero H1 component to have degree at most one.
Zero components cause no exception.

The leading coefficient of H1 is \(A v_t-Bw_t\) when the selected coordinate is x and its negative when it is y.
Thus the sign change gives the same scalar \(\eta=B/A\) in all six components.
As M is at least two, the degree-one bound forces \(W^*=\eta W\) in the actual complex group algebra.
If W is zero, D is already a cyclic Laurent polynomial and normal.
Otherwise applying the genuine adjoint yields \(W=|\eta|^2W\), so eta has modulus one and H2 vanishes.
This deals with arbitrary zero coefficients and the initially possible eta=0 or absent opposite extreme without dividing by them.

### Second comparison and the whole Laurent range

For nonzero W put \(K=\eta P-P^\#\).
The identity \(K^\#=-\overline\eta K\) is correct and pairs its nonconstant extreme exponents at plus and minus L, where \(1\le L\le M\).
In either selected variable and the already chosen direction, \(\Delta K\) has degree L.
A nonzero w component has degree zero in that selected variable, so E1 has exact degree \(2M+L\).

The same placement analysis with one P and one K gives E2 degree at most
\(\max(M+L+1,M+2,L+2,2)=M+L+1\).
The complete three-factor input gives E3 degree at most
\(\max(L+2,3,L+1)=L+2\).
E4 is now zero because H2 was proved zero, not because it was discarded during the first comparison.
The degree gaps are \(M-1\) and \(2M-2\), strictly positive for every M at least two, including M=2 and L=1.
The remaining terms therefore cannot cancel E1's leading coefficient.
K must be constant, proving both commutator vanishing and the stronger scalar conclusion.

For M at most one, subtracting P0 puts D in the full fourteen-generator complex span.
Subtracting a scalar changes neither the cubic adjoint equation nor the commutator, so the exact accepted C95 v8 corollary applies with arbitrary zero coefficients.
It supplies only normality in this branch.
These two branches cover every finite Laurent polynomial, including the zero or constant polynomial, without a restriction on coefficient number or magnitude.
All scalar and adjoint reasoning is over the complex group algebra; the characteristic-two model is used only through accepted actual-group support facts.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0095_v10.md#statement) | Entire arbitrary finite Laurent and twelve-transverse normality implication, all zero-coefficient cases, and exactly the stronger M-at-least-two/nonzero-W conclusion. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0095_v10.md#argument) | Whole new coordinate choice, all finite/affine bounds and projections, both degree comparisons, genuine-adjoint steps, low-degree branch and exact limitations. |
| [Whole finding](#whole-finding) | [Selected-coordinate evidence](../../claims/Yin_C_A0095_v10.md#the-coordinate-that-does-not-occur-in-the-transverse-coefficient) | Complete coefficient table, exact coordinate extrema and offset sets, all-integer families, exhaustive four-factor support and full E4 array. |
| [Whole finding](#whole-finding) | [First comparison](../../claims/Yin_C_A0095_v10.md#the-first-comparison-forces-a-common-adjoint-scalar) | Every ordered factor placement, both degree directions, full internal products, degree-one bound and common modulus-one scalar including degeneracies. |
| [Whole finding](#whole-finding) | [Second comparison](../../claims/Yin_C_A0095_v10.md#the-second-comparison-removes-the-remaining-cyclic-commutator) | Exact leading degree, refined P/K bounds, strict M-at-least-two inequalities, constant K and precise low-degree application. |
| [Whole finding](#whole-finding) | [Declared low-degree input](../../claims/Yin_C_A0095_v8.md#decision-reviewed-full-generator-span) | Accepted full fourteen-generator normality implication only for M at most one after removal of P0, with arbitrary zero coefficients. |
| [Whole finding](#whole-finding) | [Low-degree statement](../../claims/Yin_C_A0095_v8.md#statement) | Exact fourteen-generator corollary and genuine-adjoint hypothesis used in the final branch. |
| [Whole finding](#whole-finding) | [Declared finite target bound](../../claims/Yin_C_A0095_v9.md#decision-reviewed-large-cyclic-degree) | Only the adopted polynomial-entry four-letter coordinate bound, not the earlier degree-nine normality threshold. |
| [Whole finding](#whole-finding) | [Four-factor bound proof](../../claims/Yin_C_A0095_v9.md#coordinate-bounds-from-the-fixed-projective-model) | Equation (4) and its positive signed conversion/norm argument proving the exhaustive target box [-7,7] squared. |
| [Whole finding](#whole-finding) | [Declared two-factor and free-component input](../../claims/Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation) | Distinct cosets, trivial stabilizers, free complex Laurent coordinates, inverse rules, exact small table and all-integer two-factor cutoff. |
| [Whole finding](#whole-finding) | [Declared complete three-factor input](../../claims/Yin_C_A0374_v3.md#decision-reviewed-complete-three-transverse-returns) | Entire corrected all-integer classification, finite signed targets, all affine families and opposite-placement shifts at their exact accepted scope. |
| [Whole finding](#whole-finding) | [Complete signed-table interface](../../claims/Yin_C_A0374_v3.md#signed-tables-infinite-coordinates-and-the-opposite-placement) | Actual signed parameter and all target-coordinate conventions used by the new projections. |
| [Whole finding](#whole-finding) | [Declared actual-word input](../../claims/Yin_C_A0105_v2.md#decision-exact-balls) | Exact group equality/distinctness through the accepted complete normalizer only; no bounded unique-product premise. |
| [Whole finding](#whole-finding) | [Declared new native](../../computations/programs/Yin_J_A0005/cyclic_projected_degree_bounds.py) | Complete source, independent 120-second-capped run, every finite/affine projection, all four-letter inputs and complete collected coefficient array. |
| [Whole finding](#whole-finding) | [Declared reproduction entry](../../computations/programs/Yin_J_A0005/readme.md#exact-projected-degree-bounds) | Actual generated prerequisite, default paths, literal alphabet, monomial encoding, full output scope and standard-library reproduction. |
| [Whole finding](#whole-finding) | [Two-factor generator and signed helper](../../computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py) | Unchanged accepted table, inverse-coordinate rules and two_transverse interface; all currently used signed returns independently reconstructed. |
| [Whole finding](#whole-finding) | [Actual E3 input generator](../../computations/programs/Yin_J_A0005/cyclic_e3_exact_entry_resolution.py) | Generator of the complete corrected signed finite and infinite arrays used as the new native's actual input, reused at the independent R296 scope. |
| [Whole finding](#whole-finding) | [Normalizer helper](../../computations/programs/Yin_J_A0005/verify.py) | Exact normal_form and inverse interfaces; new four-factor and other comparisons checked by independent rightmost reduction. |
| [Whole finding](#whole-finding) | [Mixed-face coefficient control](../../computations/programs/Yin_J_A0005/mixed_twelve_probe.py) | direct_rows interface and exact projected E4 cross-control only; the new array independently reconstructed by eight nested-commutator branches. |
| [Whole finding](#whole-finding) | [Earlier low-degree review](Yin_R_A0282_v1.md#whole-finding) | Reused evidence for the accepted fourteen-generator theorem and unchanged mixed-face direct coefficient helper at their actual scope. |
| [Whole finding](#whole-finding) | [Earlier target-bound review](Yin_R_A0294_v1.md#whole-finding) | Reused independent verification of the four-factor target box, not automatic certification of either new degree comparison. |
| [Whole finding](#whole-finding) | [Corrected E3 input review](Yin_R_A0296_v1.md#targeted-repair-finding) | Complete corrected generation and actual reused output, together with its explicit reuse of R295's unchanged verified scope; no original faulty bound is used. |
| [Whole finding](#whole-finding) | [Earlier E3 verified scope](Yin_R_A0295_v1.md#verified-scope) | The unchanged all-parameter and finite-table coverage composed with R296, without treating this earlier finding as approval of the repaired bound. |
