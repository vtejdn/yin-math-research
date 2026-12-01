---
author: Yin
---
# Sharp cyclic Laurent separation: independent whole-proof review

## Whole finding

At 2026-12-01T23:22 UTC, an agent outside the development of C_A0374_v1 and cyclic_laurent_probe.py independently reviewed the complete fixed [statement](../../claims/Yin_C_A0374_v1.md#statement), [argument](../../claims/Yin_C_A0374_v1.md#argument), native program and its J documentation for Yin.
No D23, D26 or proposing-agent development discussion was read.
The mathematical judgment was formed from these fixed inputs and necessary dependencies before consulting the candidate assessment.
The reviewer reused the previously independently inspected exact normalizer and the accepted C108 projective-model interface only at their applicable scopes.
A further agent outside this development supplied a read-only logical cross-check of the fixed proof and those interfaces; the complete finite arithmetic reconstruction described below was performed by this reviewer.

The entire stated result is supported, with no blocking mathematical or implementation error found.
For all twelve transverse signed letters p,q and all integers with absolute value at least three, the stated two-transverse word lies outside the cyclic subgroup and all single-transverse cyclic double cosets.
The transverse cyclic stabilizers are trivial, the six distinct double cosets give the stated free complex Laurent bimodules, and the complete small-exponent classification and sharp cutoff N=2 are valid.
This review does not infer a normality theorem for the larger Laurent family or a statement about three or more transverse factors.

### Projective scalars, stabilizers and the complex group basis

The model is the actual group homomorphism into the projective multiplicative group of the nine-dimensional central division algebra over K=F2(s), with X cubed equal to s.
Its seven constants and the C7 character match the presentation, including the transverse exponents (4,3,5,6,1,2) in the order abdefg.
The adopted model and exact word-problem dependencies were read at these interfaces; no bounded unique-product premise or new finite-quotient conclusion is used.

For a proposed stabilizer equality, taking reduced norms gives kappa cubed equal to (1+s) to the power i-j.
The scalar is in K before any splitting-field extension.
The valuation at s+1 forces i-j=3k; all other rational places and unique factorization give kappa=(1+s)^k, since the only constant unit in F2 is one.
This argument permits negative powers and does not choose an arbitrary cube root in the larger splitting field.

Over F64(x), the eigenvalues of X+1 are 1+omega to the power r times x.
Their valuations at x=1 yield exactly the two multisets in equation (2).
The zero-exponent cases force all exponents to vanish, and otherwise the repeated valuation forces k=0 and i=j.
For a common nonzero exponent the three eigenvalues remain distinct, including for negative exponents, because their ratios have nonzero valuations at distinct zero places.
The split commutant therefore has dimension three; rank invariance of the linear commutator equations gives the same dimension over K.
It contains K[X], which has dimension three since t cubed minus s is irreducible over F2(s), so the centralizer is exactly K[X].
A positive transverse representative fails to commute with X by the displayed nonzero coefficient alpha squared plus alpha.
Commutation by an inverse would imply commutation by its positive inverse, proving the full signed stabilizer assertion.
In particular c has infinite order.

All six displayed inverse-letter relations hold in the triangle presentation.
Their representatives have six distinct nonzero character values, while c has character zero, so there are exactly six relevant double cosets, none equal to the cyclic subgroup.
Equality between two labels c^i p c^j reduces to the proved stabilizer equation and forces both indices to agree.
The free rank-one module conclusion follows from this injective indexing of an actual complex group basis, with commuting independent left and right Laurent actions.
No faithfulness of a characteristic-two representation as a complex algebra representation is assumed.

### Splitting, necessary valuations and unbounded coverage

The original splitting matrices satisfy the skew relation, and their diagonal and Fourier conjugations give equation (3) with the conjugates in the required order alpha, alpha to the fourth, alpha squared.
The determinant of each positive generator is s+1.
The Fourier inverse has no missing scalar because three equals one in characteristic two.
The off-diagonal constants are nonzero: expansion on the F8-basis 1,omega forces alpha=alpha squared if any one vanishes.
The character determines the unique possible positive representative with constant gamma=alpha beta, or the cyclic target when gamma=1.

Norms and central unique factorization give exactly equation (5), with 3h+a+b=n+1.
At each of the three zero places the six off-diagonal entries split into the three stated categories, with valuations h, h+a and h+b.
The diagonal entry at the distinguished index has the additional order delta=Tr(gamma): its local expression is 1+z+Tr(gamma).
Polynomiality forces all these orders to be nonnegative and yields both bounds in equation (7).
The diagonal inequality still applies when the central-category order cannot be read from a second-order jet.
For cyclic targets the off-diagonal matrix entries must vanish identically, giving the separate exclusion test.

For every n at least three, the distinguished diagonal power z^n vanishes modulo z cubed.
The other constant terms have order three in F4, and the retained binomial coefficients depend only on n modulo four.
Thus the entire second-order local matrix depends only on n modulo twelve throughout this unbounded range.
The surrounding linear matrices preserve that periodicity.
This proves coverage by 36 times 12 cases; it does not assert periodicity or a bound for an invisible higher valuation.
The native comparison with one additional period is a consistency check, not the reason for the all-exponent conclusion.

The complete independently reconstructed classification is 72 cyclic records, 342 transverse records with all three orders visible, and 18 with the central category invisible.
Every category has consistent observed orders; none of the records uses an inconsistent-order shortcut.
In the 18 invisible cases the two side orders are (1,0) or (0,1), and the diagonal bound gives n at most two regardless of the actual central order.
Among the visible cases, the norm and residue conditions leave exactly the three n=3 candidates with order tuple (1,1,2).
The actual normal-form comparisons are be versus D, ed versus B, and db versus E, respectively.
All are unequal under the complete original-group normalizer, closing every positive pair and every n at least three.

### Independent native execution and coefficient reconstruction

The full native source was inspected, including finite-field encoding, local polynomial multiplication, Lucas-parity powers, category assignment, unresolved-case handling, normalizer import, finite target bounds, serialization and output-path construction.
The default path resolves relative to the actual native J directory to the documented J_A0005 output location.
The normalizer import does not execute its large guarded default computation.
The partial-run status is preserved if the jet-loop time threshold is reached; this finding uses only the observed complete run with all expected records.
Optional jet orders other than the stated default are not promoted to the proved second-order result.

The separate execution was:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_laurent_probe.py --seconds 120 --output mathematics/computations/outputs/Yin_J_A0005/cyclic_laurent_probe_independent.json
~~~

Assertions were enabled and jet order remained the default two.
The run reported complete in 0.7417805 seconds, below its configured 120-second threshold, with 432 jet records, 108 base cases, three residual candidates, zero unresolved records and 33 base hits.
These are the independent run's observations, distinct from the author's retained timing.

A separate interactive implementation used polynomial long multiplication modulo theta cubed plus theta plus one and polynomial reduction by omega squared plus omega plus one, reconstructing all 4096 field multiplication entries.
It obtained the transverse matrices by direct Fourier conjugation of the diagonal coefficient matrix and cyclic permutation matrix.
It first formed the complete product polynomials in x by repeated multiplication, then substituted x=omega to the power minus i times (1+z) and extracted degrees zero through two using ordinary integer binomial coefficients modulo two.
This differs from the native construction of truncated local powers by bitwise Lucas parity.
No arithmetic or normalization function from the new program was imported.

All 23328 retained local coefficients in all 432 records matched, as did every category order, trace, norm-derived exponent, diagonal bound, consistency flag and residual candidate.
A separately regenerated set of 98 triangle rules, applied by iterative rightmost reduction, checked all currently needed normal forms.
The established termination and confluence theorem was reused at its exact previously inspected scope; no old word-ball or unique-product run was repeated.
The independent checking summary is `mathematics/computations/outputs/Yin_J_A0005/cyclic_laurent_probe_independent_checks.json`.
Both independent JSON files are replaceable outputs of the performed checks; the formal reproduction inputs are the bound native source, exact model and normalizer.

### Complete small exponents, signed endpoints and sharpness

For transverse targets, nonnegative h, h+a and h+b together with the diagonal order give exactly the finite range (8), including its endpoints and trace term.
For cyclic targets, the two non-distinguished diagonal orders give h nonnegative, and the distinguished order gives the upper bound in (9).
These are necessary bounds for every target, so comparison of every candidate is exhaustive rather than a bounded guess about possible Laurent exponents.

The independent checker reconstructed all 108 positive-endpoint cases and all 507 target comparisons prescribed by those ranges.
Every original and target normal form, equality flag and serialized successful target matched.
The entire displayed table was compared with this independently obtained complete set, giving exactly 18, 9 and 6 equalities at n=0,1,2, with no omitted or extra positive pair.
In particular ac squared e=b gives the asserted sharpness at exponent two.

The six inverse conversions were checked as actual group identities, with their left and right cyclic factors in the stated order.
For n at least three they only increase the middle positive exponent, and the target union is unchanged by the external cyclic factors.
For n at most minus three, inversion reverses the endpoints and preserves the target union, proving the other sign.
For all 720 signed endpoint choices with n between minus two and two, the independent normalizer also checked the exact conversion, including reversed order under inversion, and the resulting positive middle exponent lies between zero and four.
The table covers zero through two, while the proved separation covers three and four.
These finite conversion checks supplement the explicit all-sign argument; they do not replace it.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0374_v1.md#statement) | Entire sharp all-integer separation, signed stabilizers, six free complex Laurent components, complete small-exponent classification and stated limits. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0374_v1.md#argument) | Whole proof, projective scalars and centralizers, ordered splitting, norm and valuation bounds, unbounded periodicity, all finite records and residual comparisons, inverse cases and sharpness. |
| [Whole finding](#whole-finding) | [Finite certificate argument](../../claims/Yin_C_A0374_v1.md#exact-finite-certificate-and-the-three-residual-comparisons) | All 432 exact jet records and all three original-group exclusions, including the invisible central-order cases. |
| [Whole finding](#whole-finding) | [Small-exponent argument](../../claims/Yin_C_A0374_v1.md#complete-small-exponent-representatives) | Exhaustive target bounds, all 108 cases, all 507 comparisons, complete 33-entry equality set and signed endpoint reduction. |
| [Whole finding](#whole-finding) | [Native cyclic probe](../../computations/programs/Yin_J_A0005/cyclic_laurent_probe.py) | Complete source inspection, default second-order independent run and independent reconstruction of every finite record and comparison; no promotion of other optional jet orders. |
| [Whole finding](#whole-finding) | [Cyclic probe README](../../computations/programs/Yin_J_A0005/readme.md#cyclic-laurent-two-transverse-separation) | Exact field and input scope, actual relative output path, 432 and 108 coverage, valuation interpretation, reproduction and limits. |
| [Whole finding](#whole-finding) | [Declared exact-word dependency](../../claims/Yin_C_A0105_v2.md#decision-exact-balls) | Only the adopted actual presentation and exact word equality/distinctness; no ball or bounded unique-product premise. |
| [Whole finding](#whole-finding) | [Presentation identification](../../claims/Yin_C_A0105_v2.md#identifying-the-seven-triangle-presentation) | Exact identification with the original Gardam group and the seven ordered triangle relators. |
| [Whole finding](#whole-finding) | [Complete normal-form mathematics](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) | Rule validity, termination and confluence supporting every actual group-word comparison, reused at the previously independently checked scope. |
| [Whole finding](#whole-finding) | [Normalizer implementation](../../computations/programs/Yin_J_A0005/verify.py) | Unchanged rule generation and exact normal_form interface only; all currently used comparisons independently reconstructed without the large default run. |
| [Whole finding](#whole-finding) | [Declared skew-model dependency](../../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model) | Adopted projective group model, center, generator constants and C7 character; no complex algebra embedding or new finite-quotient theorem. |
| [Whole finding](#whole-finding) | [Model statement](../../claims/Yin_C_A0108_v1.md#statement) | Exact ordered representation into D multiplicative modulo K multiplicative, with the stated field, center and constants. |
| [Whole finding](#whole-finding) | [Division algebra and relations](../../claims/Yin_C_A0108_v1.md#the-skew-division-ring-and-the-triangular-products) | Nine-dimensional central division algebra, skew multiplication, character and central relator products supporting the new splitting and norm deductions. |
| [Whole finding](#whole-finding) | [Accepted model review](Yin_R_A0145_v1.md#whole-finding) | Reused independent evidence for the adopted projective-model and exact-normal-form interfaces only, without rerunning its finite quotient construction. |
