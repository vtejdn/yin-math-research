---
author: Yin
---
# Complete cyclic returns: independent review of the hidden-category bound repair

## Targeted repair finding

At 2026-12-02T05:23 UTC, an agent outside the development and repair of the current C_A0374_v3 and its two native programs performed this targeted independent review for Yin.
The reviewer read the complete current statement and argument, both findings of R_A0295_v1, the current native sources and necessary J documentation, and the complete retained independent checker.
No D28 or proof-development discussion was read.
The original reviewer's [verified scope](Yin_R_A0295_v1.md#verified-scope) is reused only for its expressly checked unchanged mathematics and finite evidence.
The [original negative finding](Yin_R_A0295_v1.md#native-lower-bound-finding) remains evidence about the original inputs and does not itself accept this repair.

The repaired hidden-category lower bound is correct in the mathematical argument, the first-pass program and the resolver's source_audit.
All 387 current affine records were checked directly against that bound and through complete fresh reproduction.
The exact 42-record affected set, its boundary parameters and every subsequent exclusion were checked.
No blocking mathematical or implementation error remains in this repair scope.
Combined with the precisely reused positive scope of R295, this finding supports the entire current C374 v3 statement and argument, including every integer parameter, the canonical and signed tables, and the opposite placement.
It does not retroactively change the original negative finding or label R295 as an acceptance of the repaired programs.

### The corrected quantity and its domain

Let h denote the visible central category order, a the visible side order, and t the magnitude parameter, with slope d equal to one for positive N=t and two for negative N=-t after central clearing.
The norm equation gives
\[
 h+a+v_{\mathrm{hidden}}=dt+m+2.
\]
Therefore the hidden category order is \(dt+m+2-h-a\), whereas its target exponent is \(dt+m+2-2h-a\).
The zero second-order jet requires the former, not the latter, to be at least three.
Thus the necessary lower bound is exactly
\[
 t\ge\max\left(3,\left\lceil\frac{3-(m+2-h-a)}d\right\rceil\right).
\]
The recorded residue remains a separate condition.
For negative parameters h here is the cleared central order H; the original central exponent remains H-t.
No target coordinate or normalization exponent is changed by the repair.

Both native branches now use the hidden category constant `m+2-h-minima[side]`.
Their affine target constant remains `m+2-2*h-minima[side]`, implemented by the unchanged fixed-coordinate calculation.
The integer ceiling and the outer maximum with three agree with the displayed formula for both slopes.
The resolver derives the same corrected category constant from the retained jet entries before accepting the source metadata.
Its later range/residue filter uses the resulting lower bound.
The added paragraph in the fixed argument explicitly distinguishes the two constants and states the correct formula.

I separately recomputed the two affine coordinates, original central exponent, lower bound and residue period for every current unresolved record using only its mathematical category orders.
All 243 positive and 144 negative records have lower bound three.
The independent checker's bounded search for that least parameter is sufficient here: h and a lie between zero and two, m lies between zero and two, so the category inequality always admits a magnitude at most five before the residue condition.
It does not depend on an unexplained large-parameter cutoff.

### Exact impact of the 42 changed records

Applying the original erroneous constant to the current records gives 345 bounds equal to three and exactly 42 positive bounds equal to four.
Replacing it by the category constant changes precisely those 42 bounds to three and no negative bound.
I parsed the original negative finding's explicit shape/residue table and compared the full set of keys, not only its count; it is exactly the changed set.
The copies in both the first-pass record array and its unresolved array agree, and the resolver carries those same corrected coordinates and bounds into all class certificates.

Only the newly permitted integer three needs attention in the changed domains.
For 39 records the residue condition already rejects it.
The remaining records are the positive residue-three classes with shapes (a,d,1,a), (f,b,1,f), and (g,e,1,g).
Each has visible/hidden minima (1,3,2), so its hidden category is exactly three at N=3.
For each, the independently reconstructed fixed rational-entry equation forces the only possible parameter to be zero.
Hence all three are still excluded by the correct range, without suppressing their newly admitted boundary parameter.
All 42 affected class decisions remain range/residue exclusions.

The full 387-class closure was also rerun and independently reconstructed.
There remain 153 positive-left, 90 positive-right, 24 negative-left and 120 negative-right cases.
The complete outcomes remain 366 range/residue exclusions, 18 zero-fixed-entry exclusions and three actual-word exclusions.
There are no new finite returns, no new infinite families and no unprocessed class.
No positive-right matrix in the actual dataset is diagonal, so the unchanged full-matrix fallback creates no family.
The fixed-entry equations are necessary conditions only; the three surviving entry candidates are rejected using their unequal actual normal forms.

### Fresh executions and independent checking

The complete current sources were inspected, including both repaired derivations, source reconciliation, all finite/residue filters, exact rational-entry construction, and transfer into the canonical and signed tables.
The retained checker imports only standard-library modules, not either author calculation program or their field/normalization code.
It reads the author's literal 33-entry table only after reconstructing that table independently from proved target ranges.
Its field convolution, full-polynomial jets, rational Gaussian inverses, Hasse-order calculation and rightmost triangle reducer were inspected as checking methods.
They are not treated as a formal proof system or as a substitute for the all-parameter argument.

The three fresh runs used distinct review-owned output paths, assertions enabled and their standard 120-second cooperative limits:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py --seconds 120 --output mathematics/computations/outputs/Yin_J_A0005/cyclic_e3_return_probe_repair_independent.json
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_e3_exact_entry_resolution.py --seconds 120 --input mathematics/computations/outputs/Yin_J_A0005/cyclic_e3_return_probe_repair_independent.json --output mathematics/computations/outputs/Yin_J_A0005/cyclic_e3_exact_entry_resolution_repair_independent.json
python -B mathematics/computations/programs/Yin_J_A0005/verify_complete_returns_independent.py --seconds 120 --probe mathematics/computations/outputs/Yin_J_A0005/cyclic_e3_return_probe_repair_independent.json --resolution mathematics/computations/outputs/Yin_J_A0005/cyclic_e3_exact_entry_resolution_repair_independent.json --output mathematics/computations/outputs/Yin_J_A0005/cyclic_e3_complete_returns_repair_independent_check.json
~~~

The first pass completed in 5.2814602 seconds, the resolver in 0.2280767 seconds, and the independent checker in 2.2580246 seconds.
Their statuses were respectively `complete_bounded_pass`, `complete_exact_resolution`, and `complete_independent_finite_check`.
The independent checker reported zero lower-bound discrepancies.
It reconstructed all 7200 local-jet records, the complete set of 2256 finite exponent checks and their candidate targets, all 387 rational-entry exclusions, the controlled returns, and the canonical and signed tables.
Its regenerated 98-rule normalizer also joined all 560 critical overlaps.
No old large word-ball or unrelated native run was performed.

The original R295 reproduction outputs were still available at the exact paths recorded there.
A complete structural comparison with the fresh outputs found only the 42 minimum values, duplicated in the first-pass unresolved array, and the corresponding 42 resolver metadata values changed, apart from elapsed times and the selected input path.
After accounting for exactly those fields, the complete original and repaired data structures were equal.
Thus all local coefficients, affine target coordinates, finite candidate lists, selected entry expressions, divisor orders, necessary parameters, word comparisons and final table entries are unchanged.
This comparison supplements the fresh independent mathematical reconstruction; it is not the reason the corrected bound is accepted.
The three new JSON files are replaceable outputs of this performed review.

### Reconnection to the unchanged whole classification

R295's unchanged positive scope covers signed conversion, the 198 controlled shapes, all-parameter positive and negative jet dependence, correct norm counts and finite target ranges, the four ordered fixed-entry equations, and the actual-group interpretation of every comparison.
The current inspection confirms that the repair changes the hidden-category lower-bound domain only and reconnects each of the 387 classes to that already checked chain.
The required finite-check key set remains exactly 2250 base cases plus six bounded additional cases, with 150 returns.
Together with the 162 controlled finite returns it gives the same complete 312-entry canonical table.
The current statement's full canonical partition remains 36 all-integer families, 285 shapes with nonempty finite return sets and 327 empty shapes.
The finite multiplicities, parameter counts, cyclic counts and transverse coordinate extrema match the independently reconstructed table.

The complete signed table remains 996 finite entries on 888 triples, with 216 all-integer families and 624 empty triples.
All signed parameter and cyclic-exponent multiplicities, coordinate extrema and seven infinite-offset multiplicities were checked by the retained independent method and agree with the current statement and argument.
Its finite opposite-placement comparisons retain the required inversion and representative shifts.
The all-integer signed formulas still follow from the exact cyclic right-block identities and signed conversion, not from sampled exponents.

Accordingly the lower-bound defect recorded by R295 is resolved at these current fixed inputs, with complete coverage restored by this targeted finding together with R295's verified scope.
The characteristic-two calculations decide necessary group-word conditions; no characteristic-two scalar relation is transferred to the complex group algebra.
The result remains a support-return classification and supplies no independent-commutator-term, coefficient-cancellation, Laurent normality or A0002 completion conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Targeted repair finding](#targeted-repair-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Targeted repair finding](#targeted-repair-finding) | [Current C374 v3 statement](../../claims/Yin_C_A0374_v3.md#statement) | Current complete canonical and signed all-integer classification, covered by the independently checked repair and its explicit composition with R295's unchanged verified scope; all final tables reproduced unchanged. |
| [Targeted repair finding](#targeted-repair-finding) | [Current C374 v3 argument](../../claims/Yin_C_A0374_v3.md#argument) | Corrected hidden-category lower bound, all 387 repaired domains and complete reconnection to the previously checked all-parameter proof, finite targets, signed conversion and limits. |
| [Targeted repair finding](#targeted-repair-finding) | [Repaired all-parameter scope](../../claims/Yin_C_A0374_v3.md#finite-jets-and-their-exact-all-parameter-scope) | Explicit category-versus-target distinction and correct positive/negative ceiling, separate residue condition, every affected boundary and unchanged finite controls. |
| [Targeted repair finding](#targeted-repair-finding) | [Exact closure](../../claims/Yin_C_A0374_v3.md#fixed-entry-equations-for-every-affine-class) | Reused ordered rational equations with every current parameter decision independently reconstructed under the repaired domain. |
| [Targeted repair finding](#targeted-repair-finding) | [Earlier verified scope](Yin_R_A0295_v1.md#verified-scope) | Precisely the unchanged positive proof and finite-evidence scopes reused to complete the current whole chain; the original native lower-bound gap is supplied by this new finding. |
| [Targeted repair finding](#targeted-repair-finding) | [Original defect](Yin_R_A0295_v1.md#native-lower-bound-finding) | Exact original error and 42 shape/residue keys, compared directly with the repaired records; not retroactive acceptance or modification of that historical finding. |
| [Targeted repair finding](#targeted-repair-finding) | [Declared two-transverse dependency](../../claims/Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation) | Accepted actual stabilizers, distinct components, exact small-exponent table and all-integer cutoff at their uses in the 198 controlled shapes. |
| [Targeted repair finding](#targeted-repair-finding) | [Declared exact-word dependency](../../claims/Yin_C_A0105_v2.md#decision-exact-balls) | Actual group identification and complete normalizer only; all currently used comparisons and overlap controls reproduced without a bounded unique-product premise. |
| [Targeted repair finding](#targeted-repair-finding) | [Declared model dependency](../../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model) | Accepted projective model, original center, constants and character supporting the norm, valuation and entry equations, not a complex algebra embedding. |
| [Targeted repair finding](#targeted-repair-finding) | [Declared repaired return program](../../computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py) | Current corrected hidden category constant, all 7200 records, every affine coordinate and lower bound, finite/residue controls and complete fresh execution. |
| [Targeted repair finding](#targeted-repair-finding) | [Declared repaired resolver](../../computations/programs/Yin_J_A0005/cyclic_e3_exact_entry_resolution.py) | Current corrected source_audit, use of each repaired minimum in all 387 exact exclusions, retained candidate data and unchanged complete canonical/signed tables. |
| [Targeted repair finding](#targeted-repair-finding) | [Retained independent checker](../../computations/programs/Yin_J_A0005/verify_complete_returns_independent.py) | Complete method inspection and fresh execution on the repaired outputs, with no imported author calculation code and zero bound discrepancies; a checking method, not a formal proof system. |
| [Targeted repair finding](#targeted-repair-finding) | [Field and jet helpers](../../computations/programs/Yin_J_A0005/cyclic_laurent_probe.py) | Unchanged exact helper interface reused at the prior independent scope and compared through full independent field/polynomial reconstruction. |
| [Targeted repair finding](#targeted-repair-finding) | [Actual-word helper](../../computations/programs/Yin_J_A0005/verify.py) | Unchanged exact normalizer interface, checked against the separate triangle reducer in the fresh run. |
| [Targeted repair finding](#targeted-repair-finding) | [First-pass documentation](../../computations/programs/Yin_J_A0005/readme.md#complete-three-transverse-setup-and-bounded-first-return-pass) | Native reproduction parameters, finite scope, generated-output and unresolved-record boundaries; no development link was followed. |
| [Targeted repair finding](#targeted-repair-finding) | [Resolver documentation](../../computations/programs/Yin_J_A0005/readme.md#exact-rational-entry-resolution-of-the-e3-affine-classes) | Explicit generated prerequisite, exact arithmetic and output tables, standard-library runtime and 120-second cooperative limit. |
