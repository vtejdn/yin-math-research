---
author: Yin
---

# Independent review of the finite weighted spin controller

Review time: 2026-12-02T08:38 UTC.

## Arrangement and fixed inputs

This is an independent whole-proof and native-input review of [C379 v2](../../claims/Yin_C_A0379_v2.md), the [J14 entrance](../../computations/programs/Yin_J_A0014/readme.md), the [expanded table](../../computations/programs/Yin_J_A0014/inputs/controller.json), and the [author verifier](../../computations/programs/Yin_J_A0014/verify.py).
The reviewer did not develop or repair the controller or its proof and received no development draft, conversation, strategy summary or author explanation.
None was consulted.

[R309 v1](Yin_R_A0309_v1.md#whole-argument) is reused only for the unchanged C379 v1 model, rational source, finite-site partial isometries, endpoint Gram recovery and matrix inverse closure.
It supplies no review of this controller or its positive membership conclusion.
All new interfaces and the entire current chain were checked directly.
The C177 intrinsic binary nonmembership remains an accepted exact project input rather than a newly re-audited proof.

<a id="whole-controller-chain"></a>
## Finding: the recovery and strict intersection are supported

No unresolved mathematical gap was found in the complete C379 v2 statement and argument.
The specified globally bounded matrix inverse has the asserted scalar entries in the actual division closure.
Its Accept,Start entry restricted by the rational source has the exact positive weighted partial-isometry expansion.
The two actual Gram recoveries therefore place the original \(c\) and original spectral projection \(p\) in \(\mathcal D\).
Both witness the claimed strict intersection with the intrinsic binary affiliated algebra.

This conclusion uses the all-parameter proof and actual affiliated-ring arguments below.
Finite computations corroborate the literal input and its operator interpretation; they do not prove the universal conclusion.

### All rules and their operator interpretation

All 111 JSON entries agree with the expanded compact table, including every memory choice and displayed read alternative.
The family counts are exactly
\(1,2,6,16,12,8,16,16,16,8,4,4,2\)
for Start, SaveLeft, Scan, F, R, C, L, G, D, E, Z, O, W.
Their targets give precisely the stated 39 states.
Each state's reads have one common width and distinct words.
Unlisted reads contribute zero, and Accept has no outgoing rule.
This proves at most one next rule on a specified read without asserting global injectivity.

For a rule, \(\prod_j e_{\eta_j,\xi_j}^{(j)}\) has exactly the read and write cylinders as its initial and final projections.
It has norm one in the actual finite tensor algebra, including the empty identity product for Start.
The factor \(S^\delta\) is on the left, so writing precedes movement.
The site convention gives
\[
 S^\delta m_{\eta,\xi}S^hF
 =S^{h+\delta}(S^{-h}m_{\eta,\xi}S^h)F,
\]
where the conjugated matrix unit acts on absolute original sites \(h,\ldots,h+d-1\).
Thus the read/write indices, shift sign and multiplication order are consistent.

### Universal seed computation, including k=1

On \(a_k\), Start and SaveLeft store the arbitrary bit at \(-2\) and install the left \(00\) sentinel.
Scan crosses exactly the \(k\) data pairs \(11\), stores the arbitrary bit at \(2k+1\), installs the right sentinel at \(2k,2k+1\), and enters the returning L pass.
Every data pair is nonzero, so this pass reaches the left sentinel.

With \(L=10,U=11,R=01\), a complete marking round transforms
\(L^iU^{k-2i}R^i\) into the same form with \(i+1\).
F passes the left markers and marks the first U; R passes the remaining U's; C marks the last U; L returns to the left sentinel.
The hypothesis of such a round is at least two U's.
No data pair becomes \(00\) during marking, so no return or boundary test can stop at an internal pair.

For even \(k=2h\), the final F pass sees R after \(h\) complete rounds and enters G.
For odd \(k=2h+1\), F temporarily marks the sole remaining U.
The next R stop puts C on that same \(10\), and C restores \(11\) as the middle pair before entering G.
For \(k=1\), that R stop is immediately at the right sentinel and the same rule applies.
G returns to the left sentinel.
The pre-decoding words are exactly \(L^hR^h\) and \(L^hMR^h\), with \(M=11\).

D decodes the left L's to \(11\).
At the first R it writes \(00\) and switches to E; in the odd case it instead decodes M to \(10\) and switches to E.
E decodes the remaining R's to \(00\).
The newly written zeros are behind the moving head, so they cannot be mistaken for the right sentinel still ahead.
The data word is therefore exactly \(1^k0^k\).

The right-sentinel rule writes \(1b\), restoring the saved right exterior bit.
Z crosses the trailing zeros and enters O on the last one.
O crosses the remaining ones and the zero at \(-1\); W restores the saved bit at \(-2\) and returns the head to zero.
Every read/write stays in \([-2,2k+1]\), both used exterior bits are restored, and all other exterior sites are unused.
The final alteration is precisely the flip on sites \(k,\ldots,2k\).
Accept occurs only at the terminal time, and all later products on that control component vanish.

Setup costs \(2k+4\) transitions.
The round indexed by \(i=0,\ldots,\lfloor k/2\rfloor-1\) costs \(2k-2i+2\).
Final selection and return cost \(k+2\) for even \(k\) and \(k+3\) for odd \(k\).
Decoding and restoration cost \(3k+3\).
Their sum gives exactly the two claimed formulas for \(N(k)\), independent of both saved bits; in particular \(N(1)=16\) and \(N(2)=27\).

### Operator lifting and exact initial projections

The four \(a_{k,a,b}\) sectors fix every bit in the used interval.
For a path prefix \(S^hF a_{k,a,b}\), a next wrong-read matrix unit vanishes.
The unique correct one multiplies by
\(E_{\eta,\xi}E_{\xi,\zeta}=E_{\eta,\zeta}\)
at every affected site.
It changes the output row while preserving the original column.
The read projection fixes the entire preceding image, so the exact initial projection stays \(a_{k,a,b}\), without any additional tape condition.

Induction gives one coefficient-one partial isometry at each prefix.
At time \(N(k)\), the head displacement is zero and its tensor factors equal \(u_k a_{k,a,b}\).
There is no extra phase, multiplicity or shifted endpoint.
The Accept component is zero at all earlier times and at all later times.
These are finite tensor identities with untouched exterior factors, not assertions based only on a nonfaithful pure-state model.

### Full-ambient inverse and scalar descent

Each summand has norm one, so
\[
 \|\alpha\mathsf T\|\le111/256<1/2.
\]
This covers all tape and control inputs, including nonseed cycles and path collisions.
The norm geometric series is the actual two-sided inverse, with norm at most \(256/145\).

The previously reviewed scalar Gram and Schur mechanism applies to the actual invertible \(39\)-by-\(39\) matrix over \(\mathcal A\).
It puts every inverse entry in \(\mathcal D\) without assuming that \(\mathcal D\) is regular.
The series verifies one permitted inverse and its action; it is not closure of \(\mathcal D\) under arbitrary limits.
No internal copied target or conditional expectation is used.

### Weighted supports, unbounded inverse and the original target

Right multiplication of the norm series by a sector retains exactly its unique accepting coefficient.
Hence
\(Ya_{k,a,b}=\alpha^{N(k)}u_k a_{k,a,b}\).
Since \(Y\) is bounded and \(r\) is the strong sum of the initial projections, summing sectors proves the exact stated expansion of \(Y\).

Both initial and final families are orthogonal, so the squared-weight formulas in equation (13) have no cross terms.
Each weight is nonzero.
A vector in \(r\) killed by \(Y\) has zero component on every \(a_k\), hence is zero; the same reasoning gives left support \(c\).
No positive uniform lower bound on the weights is required.

Thus \(B_Y=Y^*Y+(1-r)\) has zero kernel and is an actual affiliated unit.
Its inverse has weight \(\alpha^{-2N(k)}\) on \(a_k\) and identity on the complement, so it is unbounded, as allowed.
In the closed affiliated product \(YB_Y^{-1}Y^*\), the weights cancel to one on every \(c_k\), and the product is zero on the complement.
This yields exactly \(c\), rather than merely an equal-trace projection.

The accepted C379 v1 endpoint formula then recovers the original \(p\) from this original \(c\), with its actual unit and factor order unchanged.
Both recovered projections lie in \(U(\mathcal N_{\mathcal B})\).
The accepted C177 input and the endpoint equivalence exclude both from \(\mathcal D_{\mathcal B}\).
The normal inclusion supplies \(\mathcal D_{\mathcal B}\subseteq\mathcal D\), completing the strict-intersection assertion.

## Native inspection and actual reproduction

The author verifier was read and rerun for \(1\le k\le64\) and all four exterior-bit choices.
All 256 sectors passed the terminal tape, restored exterior, head, range and transition-count checks.
The explicit range guard rejects any read beyond the two saved exterior bits.
The reported 91-rule seed coverage was reproduced.

A separate [independent matrix-unit checker](../../computations/programs/Yin_J_A0014/independent_matrix_unit_check.py) was retained and run.
It imports no code from the author verifier.
It independently expands the printed table, constructs exact tensor matrices for every local rule, checks the shift sign, and multiplies normal forms with actual matrix-unit indices.
An unknown exterior site introduces a new input restriction instead of an invented blank, so extra conditioning would fail its initial-support check.

The completed independent coverage was:

- All 111 primitive rules, with 1,684 exact dense-matrix column checks including spectator bits.
- 42,624 exact translated-basis checks of the declared shift convention.
- All four sectors for \(k=1,\ldots,64,97,128\): 264 sectors and 414,884 exact matrix-unit multiplication steps.
- Exact initial support at every prefix, a unique surviving path, both marking-stage invariants, terminal product \(u_k a_{k,a,b}\), head zero, no outgoing Accept transition, and agreement of the phase sum and the closed time formula.

Both seed checks traverse the same 91 rules.
The remaining IDs are
\(13,19,23,25,30,36,42,46,48,53,59,65,69,71,76,82,88,92,94,99\).
They were checked as literal table entries and local operators, but no seed-trajectory coverage of them is claimed.
No exhaustive global-trajectory check or finite proof of all-\(k\) termination is asserted.

The actual reproduction commands, from the repository root, are:

    python -B mathematics/computations/programs/Yin_J_A0014/verify.py --max-k 64 --seconds 60 --output mathematics/computations/outputs/Yin_J_A0014/reviewer_author_reproduction.json
    python -B mathematics/computations/programs/Yin_J_A0014/independent_matrix_unit_check.py

Only the Python standard library is required.
Outputs are replaceable under J14's output directory; the retained input and programs reproduce them.
The independent program and this R are additional review evidence.
The reviewer did not alter the author table, verifier or Claim, and supplied no mathematical repair.
The J entrance received only authorized links, reproduction facts and review-scope documentation for this added checker.

## Dependency and source boundaries

C379 v1 is accepted only for the previously reviewed exact interfaces, with applicability to the original \(S\), cylinders and targets checked.
Its former unconstructed-transition limitation supplies neither an obstacle nor evidence for the new controller; the present fixed table and proof supply the new mathematics.

C177 supplies the exact spectral target and intrinsic nonmembership.
Its separate periodic-specialization chain was not re-audited here.
The rational-source attribution to AG17 and the foundational affiliated/matrix conventions retain the source inspection boundaries already recorded in R301 and R309.
No new full source audit or proof-assistant verification is claimed.

The conclusion establishes this full-matrix lamp model and its strict binary affiliated intersection.
It does not establish a torsion-free group example, regularity of the entire enlarged division closure, or completion of A0003.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole controller chain](#whole-controller-chain) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole controller chain](#whole-controller-chain) | [C379 v2 statement](../../claims/Yin_C_A0379_v2.md#statement) | Entire statement, exact 39-state operator, every positive k and exterior configuration, both scalar recoveries and strict intersection. |
| [Whole controller chain](#whole-controller-chain) | [C379 v2 argument](../../claims/Yin_C_A0379_v2.md#argument) | Whole proof, exact dependencies, source boundaries and finite-native-corroboration subsection. |
| [Whole controller chain](#whole-controller-chain) | [Fixed model and seed](../../claims/Yin_C_A0379_v2.md#fixed-model-and-seed) | Actual rings, source, target, cylinders, finite-site partial isometries and intrinsic nonmembership inputs. |
| [Whole controller chain](#whole-controller-chain) | [Complete controller](../../claims/Yin_C_A0379_v2.md#complete-39-state-controller) | Every family and expansion, all memory cases, state count, read determinism and all 111 actual local operators. |
| [Whole controller chain](#whole-controller-chain) | [Universal seed proof](../../claims/Yin_C_A0379_v2.md#all-seed-invariant-and-termination) | All positive k, both parities, k=1, arbitrary exterior bits, read/write bounds, restoration, unique acceptance and exact counts. |
| [Whole controller chain](#whole-controller-chain) | [Actual rule operator](../../claims/Yin_C_A0379_v2.md#actual-rule-operator-and-global-inverse) | Actual matrix-unit/shift order, full-ambient contraction, bounded inverse and entrywise scalar division-closure membership. |
| [Whole controller chain](#whole-controller-chain) | [Path lifting and supports](../../claims/Yin_C_A0379_v2.md#exact-path-lifting-and-supports) | Exact initial support, operator telescoping, coefficient-one terminal products, weighted expansion and exact supports. |
| [Whole controller chain](#whole-controller-chain) | [Scalar recovery](../../claims/Yin_C_A0379_v2.md#actual-gram-recovery-and-strict-intersection) | Allowed unbounded Gram inverse, original c and p recovery, and both strict-intersection witnesses. |
| [Whole controller chain](#whole-controller-chain) | [C379 v1 accepted input](../../claims/Yin_C_A0379_v1.md#decision-reviewed-recovery-and-control) | Exact unchanged model, orientation, rational r, cylinders, finite-site identities, endpoint Gram formula and matrix inverse closure. |
| [Whole controller chain](#whole-controller-chain) | [C379 v1 endpoint formula](../../claims/Yin_C_A0379_v1.md#two-way-endpoint-recovery) | Actual original-target unit and reverse Gram recovery after the new c construction. |
| [Whole controller chain](#whole-controller-chain) | [C379 v1 matrix inverse closure](../../claims/Yin_C_A0379_v1.md#actual-matrix-self-similarity-and-descent) | General finite matrix inverse closure applied to size 39; no copied-target identity or new use of the control embedding. |
| [Whole controller chain](#whole-controller-chain) | [C177 accepted input](../../claims/Yin_C_A0177_v1.md#decision-spectral-atoms) | Exact H and p and accepted intrinsic nonmembership only; no new recursive C177 audit. |
| [Whole controller chain](#whole-controller-chain) | [Earlier C379 review](Yin_R_A0309_v1.md#whole-argument) | Reuse confined to the stated unchanged prerequisite interfaces, not the current controller or positive membership conclusion. |
| [Whole controller chain](#whole-controller-chain) | [J14 entrance](../../computations/programs/Yin_J_A0014/readme.md#files) | Fixed input, author program, added independent checker, reproduction, actual finite results and limits. |
| [Whole controller chain](#whole-controller-chain) | [Exact native rule table](../../computations/programs/Yin_J_A0014/inputs/controller.json) | All 39 states and 111 literal rules, metadata, complete expansion and actual local action. |
| [Whole controller chain](#whole-controller-chain) | [Author verifier](../../computations/programs/Yin_J_A0014/verify.py) | Source inspection and actual 256-sector reproduction at the stated bound. |
| [Whole controller chain](#whole-controller-chain) | [Independent matrix-unit checker](../../computations/programs/Yin_J_A0014/independent_matrix_unit_check.py) | Separate rule expansion, all-rule primitive tests and the exact 264-sector normal-form check, with its finite scope. |
