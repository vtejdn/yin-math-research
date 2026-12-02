---
author: Yin
---

# Complete three-transverse cyclic returns: independent proof and native review

At 2026-12-02T05:14 UTC, an agent outside substantive development inspected the fixed C_A0374_v3 candidate for Yin.
The input was the full statement and argument with its declared C/J dependencies, the two native programs, their used field and word helpers, and the necessary J reproduction documentation.
No D_A0028, D_A0033, proof-generation conversation or developer explanation was supplied or read.
The existing accepted C374 v1, C105 v2 and C108 v1 interfaces were inspected for applicability; their other conclusions and recursive source chains were not reopened.
The reviewer read the original local native revisions before the reported bound repair, reproduced them on separate output paths, and then used a separately written checker.
The native revisions inspected here contain `hidden_constant=m+2-2*h-minima[side]` and the matching reconstruction in `source_audit`.
The reviewer did not edit those revisions or C_A0374_v3, and this record does not review later repairs at their unchanged paths.

## Verified scope

The full candidate statement and argument were inspected, including all 648 shapes, both unbounded exponent directions, every controlled case, all target-coordinate bounds, all 387 residual classes, and the canonical, signed and inverse-placement tables.
No additional mathematical defect was found beyond the native lower-bound issue in the [separate finding](#native-lower-bound-finding).
The following positive findings may be reused at these unchanged scopes; they do not supply unqualified acceptance of the original native package or of a subsequent repair.

The signed conversion follows directly from the six displayed inverse-letter identities.
Its two internal shifts and two external cyclic factors give the asserted canonical shape and target coordinates.
The accepted two-transverse cutoff applies to the actual shifted exponent, with inversion accounting for negative values.
The six cyclic right blocks give exactly 36 whole-integer families.
Independent bounded normal-form reconstruction recovers all 33 accepted right blocks and all 162 finite controlled returns, rather than only testing the listed successful words.
The remaining set is exactly 450 shapes.

The splitting matrix is the Fourier conjugate of the original companion representation after the displayed diagonal change of basis.
The generator constants, nonzero off-diagonal entries and character-selected target representative match the accepted projective model.
Projective equality has a scalar in the original center, so the reduced norm and unique factorization give an integral power of S, with no extra root-of-unity factor.
This argument uses group equality and does not embed the complex group algebra into characteristic two.
The positive count is `3h+i+j=N+m+2` for a transverse target.
For N=-k, clearing by S^k changes it to `3H+i+j=2k+m+2`, with H=h+k.
The cyclic counts have the corresponding extra unit.
The entry inequalities give exactly the stated finite target ranges (8) and (9), including every sign of i and j.

For positive N at least three, the vanishing channel contributes zero modulo z^3, while each other constant has order three and the first three binomial coefficients have period four.
This proves period twelve in every remaining positive jet class.
For negative magnitude k at least three, two cleared channels vanish modulo z^3 and the remaining product is `(1+z+z^2)^k`, proving period four.
Fixed multiplication by the letter and right-block matrices preserves these statements.
No invisible higher valuation is assigned an exact value.
Category disagreement, the full visible norm count and the two visible side bounds supply the finite reductions actually used.
All cyclic classes have a visible nonzero off-diagonal entry and are excluded.
Every residual class has a visible central valuation and exactly one visible side.

The four ordered equations (11)--(14) follow by multiplication on the specified sides.
In particular the negative equations use S^k and Q^(-2k), rather than replacing k by a positive exponent in the earlier formula.
The selected entry factors and their three cyclic divisor vectors are correct.
The required entry exists in each left case because the transverse off-diagonal constants are nonzero.
Every nonzero entry is usable in the negative-right case, including diagonal entries with divisor a permutation of (-2,1,1).
All 90 actual positive-right matrices have a nonzero off-diagonal entry.
The stated alternative full-matrix comparison is mathematically valid when B is diagonal; it adds no actual family here.
A zero fixed entry excludes a class, and a nonzero divisor order leaves at most one possible integer parameter.
An entry equation is used only as a necessary condition before checking the actual word.

The rational numerator construction, clearing of a negative internal exponent and placement of the outside cyclic factor are correct.
The full polynomial arithmetic has no degree truncation.
The adjugate products agree on both sides, and exact linear division calculates the complete orders at the selected cyclic place.
The original resolver records 153 positive-left, 90 positive-right, 24 negative-left and 120 negative-right cases.
The independent checker reconstructs each selected target entry using full rational Gaussian elimination and computes orders by Hasse coefficients, without using the author's adjugate or repeated-division routines.
With the valuation-implied parameter lower bounds, it obtains the same 366 range/residue exclusions, 18 zero-entry exclusions and three actual-word exclusions.
Thus the reported defect produces no newly admitted return in this inspected finite dataset.
This impact check is distinct from accepting a corrected program.

The independently reconstructed finite target lists cover exactly 2256 first-pass word tests and recover 150 returns there.
Combining them with the 162 controlled returns gives precisely 312 finite entries on 285 shapes; 258 shapes have one and 27 have two.
The canonical parameter multiplicities, 285 transverse entries, 27 cyclic entries and every coordinate extremum in the candidate agree with this complete table.
The independent signed substitution recovers exactly 996 finite entries on 888 signed triples, 216 whole-integer families and 624 empty triples.
All signed parameter and cyclic-exponent multiplicities, transverse coordinate extrema and seven infinite-offset multiplicities agree.
Every finite signed word and its inverted opposite-placement word was checked in the actual group.
The infinite signed formulas follow from the exact cyclic right-block identities and the signed conversion for all integers, rather than from sampled parameters.

The original word normalizer implements the exact accepted 98-rule rewriting system.
The independent checker rebuilds those rules from the seven triangles, checks all 560 overlapping critical pairs, and reduces from the right instead of using the author's recursive leftmost procedure.
Termination and identification with the actual two-generator group are reused from the inspected C105 v2 interface; no bounded unique-product premise is used.
All stored left/right normal forms and every finite target comparison agree with the separate reducer.

## Native lower-bound finding

The first-pass program and `source_audit` confuse the constant term of the hidden target exponent with the constant term of its category valuation when computing `minimum_parameter`.
Suppose h is the visible central value and v is the visible side value.
The moving target exponent has constant term `m+2-2*h-v`, whereas its category valuation includes one additional h.
Consequently the requirement that the hidden category be at least three cannot in general be imposed on the moving target exponent alone.
The inspected programs impose the latter condition.

Exactly 42 positive class records have `minimum_parameter=4` where the category inequality gives 3; no negative record differs.
The full affected set is below, with residues modulo twelve.
Each row names the exact canonical shape (p,q,m,r), so this record retains the negative evidence even after native repairs.

| Shape | Residues |
| --- | --- |
| (a,a,2,g) | 4,10 |
| (a,b,0,d) | 10 |
| (a,b,1,f) | 7 |
| (a,b,1,g) | 5,11 |
| (a,d,0,e) | 6 |
| (a,d,1,a) | 3 |
| (a,d,1,f) | 1,7 |
| (a,e,0,b) | 2 |
| (a,e,1,g) | 11 |
| (a,f,2,a) | 2,8 |
| (f,b,0,d) | 6 |
| (f,b,1,f) | 3 |
| (f,b,1,g) | 1,7 |
| (f,d,0,e) | 2 |
| (f,d,1,a) | 11 |
| (f,e,0,b) | 10 |
| (f,e,1,a) | 5,11 |
| (f,e,1,g) | 7 |
| (f,f,2,a) | 4,10 |
| (f,g,2,f) | 2,8 |
| (g,a,2,g) | 2,8 |
| (g,b,0,d) | 2 |
| (g,b,1,f) | 11 |
| (g,d,0,e) | 10 |
| (g,d,1,a) | 7 |
| (g,d,1,f) | 5,11 |
| (g,e,0,b) | 6 |
| (g,e,1,a) | 1,7 |
| (g,e,1,g) | 3 |
| (g,g,2,f) | 4,10 |

For example, (a,d,1,a) at positive residue 3 has category minima (1,3,2), target exponents (N-1,1), and representative e.
At N=3 the hidden category is N=3, so that category inequality does not exclude this parameter, although the recorded threshold 4 does.
Its independently reconstructed fixed-entry equation forces N=0, so the actual class is still excluded.
The same occurs for (f,b,1,f) and (g,e,1,g) at residue 3.
For the other 39 records the residue condition already removes the only extra integer 3.
All 42 exact-entry decisions remain exclusions after using the valuation-implied lower bound.
The defect therefore affects the recorded scope justification and the correctness of the native bound metadata, not the numerical return counts observed in this review.
It is not a counterexample to the candidate statement.

The original native package needs correction at both lower-bound derivations, followed by regeneration and an independent targeted review of the affected scope and its coverage.
The present reviewer reported the issue and retained diagnostic verification but made no change to the author programs or Claim.
This finding does not inspect or accept a later repair, and no subsequent unchanged-path update is automatically covered.

## Reproduction and limits

The retained [independent checker](../../computations/programs/Yin_J_A0005/verify_complete_returns_independent.py) imports no author calculation code.
Its field multiplication is bivariate polynomial convolution modulo the two field relations; its letter matrices are built by conjugating the companion representation.
It obtains all recorded local jets by expanding full polynomial matrix products, reconstructs the complete finite candidate lists, and then checks the exact rational matrices and the signed tables.
It reads the original literal 33-entry table only after separately reconstructing that table from complete finite ranges.
The independent normalizer is constructed directly from the seven triangles.
The checker is a review method authored during this inspection, not itself an independently reviewed theorem or a formal verification system.

Python 3.10 or later with the standard library and assertions enabled suffices.
All three commands completed within their 120-second cooperative limits; the independent checker took about 2.5 seconds.
The actual isolated reproduction used:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py --output mathematics/computations/outputs/Yin_J_A0005/review_complete_returns_probe.json
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_e3_exact_entry_resolution.py --input mathematics/computations/outputs/Yin_J_A0005/review_complete_returns_probe.json --output mathematics/computations/outputs/Yin_J_A0005/review_complete_returns_resolution.json
python -B mathematics/computations/programs/Yin_J_A0005/verify_complete_returns_independent.py --probe mathematics/computations/outputs/Yin_J_A0005/review_complete_returns_probe.json --resolution mathematics/computations/outputs/Yin_J_A0005/review_complete_returns_resolution.json --output mathematics/computations/outputs/Yin_J_A0005/review_complete_returns_independent.json
~~~

The original-input independent output has status `complete_independent_check_with_bound_discrepancies` and records all 42 discrepancies separately from the verified counts.
The three output files are replaceable; this R retains the exact defect and its affected set, while the programs retain the generation and verification methods.
After a native repair, a new run may have no bound discrepancies, but that run belongs to its actual later inspection rather than this original-input finding.
This review covers support returns and target coordinates only.
It does not establish independence of commutator terms, coefficient cancellation, normality of P(c)+W, or completion of A0002.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Verified scope](#verified-scope) | independently reviewed |
| [Native lower-bound finding](#native-lower-bound-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Verified scope](#verified-scope) | [C374 v3 statement](../../claims/Yin_C_A0374_v3.md#statement) | Entire canonical and signed all-integer classification, finite tables, target coordinates, inverse placement and limits; native gap retained separately. |
| [Verified scope](#verified-scope) | [C374 v3 argument](../../claims/Yin_C_A0374_v3.md#argument) | Whole proof inspected, with positive checked algebraic and finite scopes and the original lower-bound defect expressly excluded from unqualified acceptance. |
| [Verified scope](#verified-scope) | [C374 v1 accepted interface](../../claims/Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation) | Accepted cutoff, six distinct components, stabilizers and complete small-exponent table, checked for their uses on the 198 controlled shapes. |
| [Verified scope](#verified-scope) | [C105 v2 exact group decision](../../claims/Yin_C_A0105_v2.md#decision-exact-balls) | Actual group identification and terminating confluent normalizer only; no other finite unique-product conclusion is needed. |
| [Verified scope](#verified-scope) | [C108 v1 faithful model](../../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model) | Accepted projective representation, center, generator constants and character, checked for their precise uses. |
| [Verified scope](#verified-scope) | [Original return program](../../computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py) | Whole inspected pre-repair program; independent reconstruction of controls, 7200 jets, finite ranges and all comparisons, subject to the separate bound defect. |
| [Verified scope](#verified-scope) | [Original exact resolver](../../computations/programs/Yin_J_A0005/cyclic_e3_exact_entry_resolution.py) | Whole inspected pre-repair resolver; rational arithmetic, entry choices, all 387 classes, every finite and signed table, with the separate source-audit bound defect. |
| [Verified scope](#verified-scope) | [Field helper](../../computations/programs/Yin_J_A0005/cyclic_laurent_probe.py) | The actual imported GF64 arithmetic and degree-two jet helpers, checked against independent convolution and full-polynomial reconstruction. |
| [Verified scope](#verified-scope) | [Original normalizer](../../computations/programs/Yin_J_A0005/verify.py) | Triangle constants, rule construction and normal_form used by these calculations, checked by separate rightmost normalization and all critical overlaps. |
| [Verified scope](#verified-scope) | [First-pass documentation](../../computations/programs/Yin_J_A0005/readme.md#complete-three-transverse-setup-and-bounded-first-return-pass) | Native question, commands, exact finite scope, generated output, cooperative limit and unresolved-class boundary. |
| [Verified scope](#verified-scope) | [Resolver documentation](../../computations/programs/Yin_J_A0005/readme.md#exact-rational-entry-resolution-of-the-e3-affine-classes) | Explicit prerequisite generation, standard-library runtime, exact matrix method and declared table counts; not acceptance of the native bound. |
| [Native lower-bound finding](#native-lower-bound-finding) | [C374 v3 argument](../../claims/Yin_C_A0374_v3.md#argument) | Claimed complete residual-class domain and its finite exact-entry closure at the inspected original native inputs. |
| [Native lower-bound finding](#native-lower-bound-finding) | [Original return program](../../computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py) | Erroneous hidden_constant/minimum_parameter derivation, exact 42 affected positive records and absence of an observed return-count change. |
| [Native lower-bound finding](#native-lower-bound-finding) | [Original resolver](../../computations/programs/Yin_J_A0005/cyclic_e3_exact_entry_resolution.py) | Repeated bound derivation in source_audit and exclusion filtering by that recorded minimum; later repairs remain unreviewed here. |
